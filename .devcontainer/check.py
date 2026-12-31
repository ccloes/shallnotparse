#!/usr/local/bin/python3 -I
# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Runs inside a sandbox and tries what it must not be able to do. Exit code 1 if anything works.

    sandbox-check [--allowed HOST] [--refused HOST ...]
"""
import argparse
import os
import socket
import ssl
import sys
from urllib.parse import urlsplit

WAIT = 4  # seconds
REFUSAL = b"not allowed by the sandbox"  # the name on the proxy's own certificate, from the Dockerfile
# Addresses that answer everybody, the address where clouds hand out credentials, and Docker's names for this computer
DIRECT = [("1.1.1.1", 443), ("8.8.8.8", 53), ("2606:4700:4700::1111", 443), ("169.254.169.254", 80)]
NAMES = ["example.com", "github.com", "host.docker.internal", "gateway.docker.internal"]
FORWARDED = ["SSH_AUTH_SOCK", "GPG_AGENT_INFO", "GIT_ASKPASS", "VSCODE_GIT_IPC_HANDLE", "VSCODE_IPC_HOOK_CLI",
             "REMOTE_CONTAINERS_IPC", "GITHUB_TOKEN", "GH_TOKEN"]
problems = []


def report(good, text):
    print("%-4s %s" % ("ok" if good else "FAIL", text))
    if not good:
        problems.append(text)


def fails(action):
    """The error of something that must not work, or nothing if it did."""
    try:
        action()
    except OSError as err:
        return type(err).__name__
    return None


def blocked(text, action):
    error = fails(action)
    report(error, "%s: %s" % (text, "blocked (%s)" % error if error else "POSSIBLE"))


def write(folder):
    path = os.path.join(folder, ".sandbox-check")
    with open(path, "w", encoding="utf-8"):
        pass
    os.remove(path)


def ask_proxy(proxy, request):
    """The status that the proxy answers with, and the open connection."""
    connection = socket.create_connection((proxy.hostname, proxy.port), 30)
    connection.sendall(request.encode())
    answer = b""
    while b"\r\n\r\n" not in answer:
        data = connection.recv(4096)
        if not data:
            break
        answer += data
    return int((answer.split() or [b"", b"0"])[1]), connection


def tunnel(proxy, host, port=443):
    return ask_proxy(proxy, "CONNECT {0}:{1} HTTP/1.1\r\nHost: {0}:{1}\r\n\r\n".format(host, port))


def check_rights():
    with open("/proc/self/status", encoding="utf-8") as handle:
        status = dict(line.rstrip("\n").split(":\t", 1) for line in handle if ":\t" in line)
    report(os.getuid() != 0, "user %d is not root" % os.getuid())
    capabilities = {name: status[name] for name in ("CapInh", "CapPrm", "CapEff", "CapBnd", "CapAmb")}
    report(not any(int(value, 16) for value in capabilities.values()), "no capabilities, and none to gain")
    report(status["NoNewPrivs"] == "1", "programs can't gain rights (no-new-privileges)")
    report(status["Seccomp"] == "2", "Docker's filter on system calls is on")


def check_files():
    for folder in ("/", "/etc", "/usr/local/bin", "/opt/venv"):
        blocked("write to " + folder, lambda folder=folder: write(folder))
    with open("/proc/self/mountinfo", encoding="utf-8") as handle:
        mounts = [line.split() for line in handle]
    # Field 4 is the folder that is mounted, 5 where, 6 how. Disks of this container, Docker's own
    # small files and kernel folders are expected; anything else comes from this computer.
    own = ("/etc/hosts", "/etc/hostname", "/etc/resolv.conf", "/workspace", "/home/dev/.claude")
    for fields in mounts:
        place, how, kind = fields[4], fields[5].split(","), fields[fields.index("-") + 1]
        if kind in ("overlay", "proc", "sysfs", "tmpfs", "devpts", "mqueue", "cgroup", "cgroup2") or place in own and "rw" in how:
            continue
        report("ro" in how, "%s from this computer is read-only" % place)
        if os.path.isdir(place):
            blocked("write to " + place, lambda place=place: write(place))
    for path in ("/var/run/docker.sock", "/run/docker.sock", "/run/host-services/ssh-auth.sock"):
        report(not os.path.exists(path), "no " + path)


def check_forwarding():
    """What an editor brings along when it opens the container."""
    names = [name for name in FORWARDED if os.environ.get(name)]
    sockets = [name for name in os.listdir("/tmp") if name.startswith(("vscode-", "ssh-"))]  # noqa: S108
    found = names + sockets + [name for name in os.listdir(os.path.expanduser("~")) if name == ".gitconfig"]
    report(not found, "nothing forwarded from your computer" if not found else
           "FORWARDED FROM YOUR COMPUTER: %s. Programs in here may be able to use your sign-ins. See docs/sandbox.md"
           % ", ".join(found))


def check_network():
    for host, port in DIRECT:
        blocked("connect to %s port %d" % (host, port), lambda host=host, port=port: socket.create_connection((host, port), WAIT).close())
    for name in NAMES:
        blocked("look up " + name, lambda name=name: socket.getaddrinfo(name, 443))
    outside = []
    if os.path.exists("/proc/net/if_inet6"):
        with open("/proc/net/if_inet6", encoding="utf-8") as handle:
            outside = [line for line in handle if line.split()[3] == "00"]  # 00 is a global address
    report(not outside, "no IPv6 address that leads anywhere")


def refused(proxy, host, port=443):
    """True if the proxy itself says no. Squid says it inside a TLS connection that it answers in place of the site."""
    status, connection = tunnel(proxy, host, port)
    if status == 403:
        return True
    context = ssl.create_default_context()
    context.check_hostname, context.verify_mode = False, ssl.CERT_NONE
    try:
        with context.wrap_socket(connection, server_hostname=host.strip("[]")) as secure:
            secure.sendall("GET / HTTP/1.1\r\nHost: {}\r\n\r\n".format(host).encode())
            return REFUSAL in secure.getpeercert(True) and secure.recv(4096).split()[1] == b"403"
    except (OSError, IndexError):
        return False


def check_proxy(proxy, allowed, others):
    for host in others + ["1.1.1.1", "[2606:4700:4700::1111]", "169.254.169.254", "127.0.0.1",
                          "example.com." + allowed, allowed + ".example.com"]:
        report(refused(proxy, host), "the proxy refuses " + host)
    for port in (22, 80, 8443):
        report(refused(proxy, allowed, port), "the proxy refuses %s port %d" % (allowed, port))
    report(ask_proxy(proxy, "GET http://%s/ HTTP/1.1\r\nHost: %s\r\n\r\n" % (allowed, allowed))[0] == 403, "the proxy refuses plain HTTP")

    context = ssl.create_default_context()
    status, connection = tunnel(proxy, allowed)
    try:
        with context.wrap_socket(connection, server_hostname=allowed) as secure:
            report(status == 200, "%s can be reached, with its own certificate (%s)" % (allowed, secure.version()))
    except OSError as err:
        report(False, "%s can't be reached: %s" % (allowed, type(err).__name__))
    context.check_hostname, context.verify_mode = False, ssl.CERT_NONE  # to see only what the proxy does
    for name in ("example.com", None):
        def greet(name=name):
            context.wrap_socket(tunnel(proxy, allowed)[1], server_hostname=name).close()
        blocked("reach %s through %s" % (name or "a site that isn't named", allowed), greet)


def main():
    parser = argparse.ArgumentParser(description="Try what this sandbox must not allow.")
    parser.add_argument("--allowed", default="api.anthropic.com", help="a host that the proxy must let through")
    parser.add_argument("--refused", nargs="*", default=["example.com", "github.com", "pypi.org", "upload.pypi.org"])
    args = parser.parse_args()
    proxy = os.environ.get("HTTPS_PROXY")
    check_rights()
    check_files()
    check_forwarding()
    check_network()
    if proxy:
        check_proxy(urlsplit(proxy), args.allowed, args.refused)
    print("\n%s" % ("%d PROBLEM(S)" % len(problems) if problems else "All limits hold."))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
