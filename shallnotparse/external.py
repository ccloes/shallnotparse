# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Optional scans by other tools: Betterleaks, ClamAV and OSV-Scanner.

This is the only part of the scan that starts other programs. They are never taken from the
scanned repo, start in an empty folder, and don't read the repo's own settings for them.
A tool that is missing or fails is reported as such, never as "nothing found".
"""
import json
import os
import re
import shutil
import subprocess
import tempfile

from .files import RepoFile
from .util import as_dict, as_list, clean

TIMEOUT = 1800  # seconds, per tool
MAX_SIGNATURE_AGE = 14  # days
COMPLETE, INCOMPLETE, NOT_RUN = "complete", "incomplete", "not run"
ANSI = re.compile(r"\x1b\[[0-9;]{0,20}[A-Za-z]")
FOUND = re.compile(r"(.*): (\S+) FOUND")
EMBEDDED_MALICIOUS_CODE = "CWE-506"


class ToolError(Exception):
    """The tool gave no usable result. The message is safe to print."""


def run_tools(scanner, secrets=False, malware=False):
    """Run the chosen tools. Returns (status of each tool, secrets found)."""
    statuses, leaks = [], []
    if secrets:
        statuses.append(run_tool("betterleaks", "secrets", betterleaks, scanner, leaks))
    if malware:
        statuses.append(run_tool("clamscan", "malware", clamscan, scanner, scanner.findings))
        statuses.append(run_tool("osv-scanner", "malicious dependencies", osv_scanner, scanner, scanner.findings))
    return statuses, leaks


def run_tool(name, looks_for, function, scanner, findings):
    status, detail = COMPLETE, ""
    program = find_program(name, scanner.root)
    if not program:
        status, detail = NOT_RUN, "not installed, see the README"
    else:
        found = []
        try:
            with tempfile.TemporaryDirectory() as temp:
                problem = function(program, scanner, temp, found)
            if problem:
                status, detail = INCOMPLETE, problem
        except ToolError as err:
            status, detail = NOT_RUN, str(err)
        except (AttributeError, KeyError, TypeError, ValueError, OSError) as err:
            status, detail = INCOMPLETE, "unexpected output: " + type(err).__name__
        keys = set()
        for finding in found:
            key = tuple(finding.values())
            if key not in keys:
                keys.add(key)
                findings.append(finding)
    return {"name": name, "looks_for": looks_for, "status": status, "detail": detail}


def find_program(name, root):
    """Find a program on PATH, but not in the current folder or in the scanned repo."""
    folders = [f for f in os.environ.get("PATH", "").split(os.pathsep) if os.path.isabs(f)]
    for folder in folders:
        program = shutil.which(name, path=folder)
        if program and not inside(folder, root) and not inside(program, root):
            return program
    return None


def inside(path, root):
    return (os.path.realpath(path) + os.sep).startswith(root.rstrip(os.sep) + os.sep)


def start(command, cwd):
    # Without the tool's own variables, which could name other rules or turn on online checks.
    env = {key: value for key, value in os.environ.items() if not key.startswith("BETTERLEAKS_")}
    try:
        done = subprocess.run(command, cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                              stderr=subprocess.PIPE, timeout=TIMEOUT)
    except subprocess.TimeoutExpired:
        raise ToolError("stopped after %d minutes" % (TIMEOUT // 60)) from None
    except OSError as err:
        raise ToolError("could not start: " + type(err).__name__) from None
    return done.returncode, done.stdout.decode("utf-8", "replace"), done.stderr.decode("utf-8", "replace")


def reason(code, output):
    """The tool's own error message, or else its exit code."""
    lines = [line.strip() for line in ANSI.sub("", output).splitlines() if line.strip()]
    errors = [line for line in lines if "error" in line.lower() or "FTL" in line]
    return clean((errors or lines or ["no message"])[0], 200) + " (exit code %d)" % code


def load_report(path, code, output):
    try:
        with open(path, encoding="utf-8") as handle:
            return as_dict(json.load(handle))
    except (OSError, ValueError):
        raise ToolError(reason(code, output)) from None


def relative(path, root):
    path = str(path)
    return os.path.relpath(path, root) if path.startswith(root.rstrip(os.sep) + os.sep) else path


def betterleaks(program, scanner, temp, found):
    """Secrets in the files, and in .git/config. "filesystem" never starts git, unlike "git"."""
    out = os.path.join(temp, "report.json")
    code, _, errors = start([program, "filesystem", scanner.root, "--output", out, "--exit-code", "0", "--redact",
                             "--no-allow-signatures", "--no-banner", "--no-color"], temp)
    report = load_report(out, code, errors)
    for leak in as_list(report["findings"]):
        # Never copy anything from leak["match"]: that is where the secret is.
        file = RepoFile(relative(leak["location"]["path"], scanner.root))
        confidence = leak.get("confidence")
        found.append(file.flag(confidence if confidence in ("low", "medium", "high") else "medium", "secret",
                               clean(leak["description"], 200), leak["rule_id"], leak["location"]["start_line"]))
    if code != 0 or as_dict(report.get("scan")).get("state") != "complete":
        return reason(code, errors)
    return None


def clamscan(program, scanner, temp, found):
    """Files that match a known malware signature, also inside archives."""
    code, output, errors = start([
        program, "--recursive", "--infected", "--no-summary", "--stdout", "--allmatch=yes",
        "--follow-dir-symlinks=0", "--follow-file-symlinks=0",
        "--alert-exceeds-max=yes",  # otherwise a file that is too big counts as clean
        "--fail-if-cvd-older-than=%d" % MAX_SIGNATURE_AGE, scanner.root], temp)
    hits, too_big = 0, set()
    for match in filter(None, map(FOUND.fullmatch, output.split("\n"))):
        path, signature = relative(match.group(1), scanner.root), match.group(2)
        hits += 1
        if signature.startswith("Heuristics.Limits.Exceeded"):
            too_big.add(path)
        elif "eicar" in signature.lower():
            found.append(RepoFile(path).flag("medium", "malware-test-file", "Harmless file for testing antivirus software", signature))
        else:
            guess = signature.startswith(("Heuristics.", "PUA."))
            found.append(RepoFile(path).flag("high" if guess else "critical", "malware",
                                             "Looks like malware to ClamAV" if guess else "Known malware, says ClamAV", signature))
    for path in sorted(too_big):
        scanner.skip(path, "over a ClamAV limit, so not fully checked for malware")
    if "No supported database" in output + errors:
        raise ToolError("no signatures yet: run freshclam")
    if "Virus database is older" in output + errors:
        raise ToolError("signatures are missing or over %d days old: run freshclam" % MAX_SIGNATURE_AGE)
    if too_big:
        return "%d file(s) over a ClamAV limit" % len(too_big)
    if code not in (0, 1) or (code == 1 and not hits):
        return reason(code, errors + output)
    return None


def osv_scanner(program, scanner, temp, found):
    """Packages in lockfiles that are known to be malicious. Ordinary vulnerabilities are left out."""
    out, config = os.path.join(temp, "report.json"), os.path.join(temp, "empty.toml")
    with open(config, "w", encoding="utf-8"):
        pass  # used instead of any osv-scanner.toml in the repo, which could hide packages
    code, output, errors = start([
        program, "scan", "source", "--recursive", "--no-ignore", "--allow-no-lockfiles", "--config", config,
        "--x-no-default-plugins", "--x-plugins", "lockfile",
        "--no-call-analysis", "go", "--no-call-analysis", "rust",  # these can run the repo's build scripts
        "--no-resolve", "--offline-vulnerabilities", "--download-offline-databases",  # package names stay here
        "--format", "json", "--output-file", out, scanner.root], temp)
    report = load_report(out, code, errors + output)
    for result in as_list(report["results"]):
        file = RepoFile(relative(result["source"]["path"], scanner.root))
        for entry in as_list(result["packages"]):
            package = entry["package"]
            ids = [v["id"] for v in as_list(entry.get("vulnerabilities")) if is_malicious(v)]
            if ids:
                found.append(file.flag("critical", "malicious-dependency", "Depends on a package known to be malicious",
                                       "%s %s (%s): %s" % (package["name"], package.get("version") or "any version",
                                                           package["ecosystem"], ", ".join(ids[:3]))))
    if code not in (0, 1):
        return reason(code, errors + output)
    return None


def is_malicious(vulnerability):
    ids = [vulnerability["id"], *as_list(vulnerability.get("aliases"))]
    return any(str(i).startswith("MAL-") for i in ids) or (
        EMBEDDED_MALICIOUS_CODE in as_list(as_dict(vulnerability.get("database_specific")).get("cwe_ids")))
