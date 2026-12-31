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


def ask_inside(proxy, host, *requests, port=443, name="", protocols=(), strict=True):
    """Open a connection to host through the proxy, and send requests inside it, one after the other.

    Returns the last answer. The proxy's own refusals have a header X-Squid-Error.
    """
    status, connection = tunnel(proxy, host, port)
    if status == 403:
        return b"X-Squid-Error: refused the connection"
    context = ssl.create_default_context()  # trusts only the certificates that the proxy makes
    if not strict:  # the certificate of a refusal has the wrong name, or lacks a detail that Python wants
        context.check_hostname = False
        context.verify_flags &= ~ssl.VERIFY_X509_STRICT
    if protocols:
        context.set_alpn_protocols(protocols)
    with context.wrap_socket(connection, server_hostname=name or host.strip("[]")) as secure:
        answer = b""
        for request in requests:
            secure.sendall(request.encode())
            answer = b""
            while b"\r\n\r\n" not in answer:
                data = secure.recv(4096)
                if not data:
                    break
                answer += data
        return answer


def refused(*args, **options):
    try:
        return b"X-Squid-Error" in ask_inside(*args, strict=False, **options)
    except OSError as err:
        print("     %s" % err)
        return False


def check_proxy(proxy, allowed, others):
    page = "HEAD / HTTP/1.1\r\nHost: %s\r\n\r\n"
    for host in others + ["1.1.1.1", "[2606:4700:4700::1111]", "169.254.169.254", "127.0.0.1",
                          "example.com." + allowed, allowed + ".example.com"]:
        report(refused(proxy, host, page % host), "the proxy refuses " + host)
    for port in (22, 80, 8443):
        report(refused(proxy, allowed, page % allowed, port=port), "the proxy refuses %s port %d" % (allowed, port))
    report(ask_proxy(proxy, "GET http://%s/ HTTP/1.1\r\nHost: %s\r\n\r\n" % (allowed, allowed))[0] == 403, "the proxy refuses plain HTTP")

    try:
        answer = ask_inside(proxy, allowed, page % allowed)
        report(answer.startswith(b"HTTP/1.1 ") and b"X-Squid-Error" not in answer, "%s can be reached, and answers itself" % allowed)
    except OSError as err:
        report(False, "%s can't be reached: %s" % (allowed, err))
    # Once connected to an allowed name, ask its servers for another site
    blocked("name example.com in the TLS greeting to " + allowed, lambda: ask_inside(proxy, allowed, page % allowed, name="example.com"))
    for text, requests in (
            ("a request for example.com", [page % "example.com"]),
            ("a request for example.com after an allowed one", [page % allowed, page % "example.com"]),
            ("a request with example.com in its address", ["HEAD https://example.com/ HTTP/1.1\r\nHost: %s\r\n\r\n" % allowed]),
            ("a request without a name", ["HEAD / HTTP/1.0\r\n\r\n"])):
        report(refused(proxy, allowed, *requests), "inside a connection to %s, the proxy refuses %s" % (allowed, text))
    try:  # HTTP/2 names the site in another way, which the proxy can't read
        answer = ask_inside(proxy, allowed, "PRI * HTTP/2.0\r\n\r\nSM\r\n\r\n", protocols=["h2"])
    except OSError:
        answer = b""
    report(not answer or b"X-Squid-Error" in answer, "inside a connection to %s, the proxy refuses HTTP/2" % allowed)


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
