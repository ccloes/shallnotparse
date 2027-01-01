# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Optional scans by other tools: Betterleaks, ClamAV, OSV-Scanner and GuardDog.

This is the only part of the scan that starts other programs. They are never taken from the
scanned repo, start in an empty folder, and don't read the repo's own settings for them.
A tool that is missing, fails or leaves a file unread is reported as such, never as "nothing found".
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
MAX_DEPTH = 4096  # folders in folders. No system opens a path with more: Linux stops at 4096 bytes
COMPLETE, INCOMPLETE, NOT_RUN = "complete", "incomplete", "not run"
ANSI = re.compile(r"\x1b\[[0-9;]{0,20}[A-Za-z]")
FOUND = re.compile(r"(.*): (\S+) FOUND")
READ = re.compile(r"(.*): (?:OK|Empty file)")  # what ClamAV prints for the other files that it has read
NOT_READ = re.compile(r" WRN ((?:skipping|could not|error reading) .*)")  # Betterleaks goes on, and calls the scan complete
# Betterleaks and OSV-Scanner pass over these folders. They go by the whole path, so also when the repo itself is in one.
BETTERLEAKS_SKIPS = re.compile(
    r"/(?:node_modules|bower_components|(?:v?env|virtualenv)/lib(?:64)?|lib(?:64)?/python[23][.\d]*|python/[23][.\d]*/lib(?:64)?"
    r"|vendor/(?:github\.com|golang\.org/x|google\.golang\.org|gopkg\.in|istio\.io|k8s\.io|sigs\.k8s\.io|bundle|ruby))/", re.I)
OSV_SCANNER_SKIPS = re.compile("/node_modules/")
EMBEDDED_MALICIOUS_CODE = "CWE-506"


class ToolError(Exception):
    """The tool gave no usable result. The message is safe to print."""


def run_tools(scanner, secrets=False, malware=False):
    """Run the chosen tools. Returns (status of each tool, secrets found)."""
    statuses, leaks = [], []
    if not (secrets or malware):
        return statuses, leaks
    scanner.files, closed = list_files(scanner.root)
    if secrets:
        statuses.append(run_tool("betterleaks", "secrets", betterleaks, scanner, leaks))
    if malware:
        statuses.append(run_tool("clamscan", "malware", clamscan, scanner, scanner.findings))
        statuses.append(run_tool("osv-scanner", "malicious dependencies", osv_scanner, scanner, scanner.findings))
    for tool in statuses:
        if closed and tool["status"] == COMPLETE:  # the tools can't open these either, and not all of them say so
            tool.update(status=INCOMPLETE, detail="%d file(s) or folder(s) can't be opened" % len(closed))
    listed = {item["path"] for item in scanner.unscanned}
    for path in closed:
        path = relative(path, scanner.root)
        if clean(path, 300) not in listed:
            scanner.skip(path, "can't be opened")
    return statuses, leaks


def list_files(root):
    """All regular files, also in dependency folders and .git, and the files and folders that can't be opened."""
    files, closed, folders = set(), [], [root]
    while folders:  # no recursion: a repo can have more levels than Python allows
        folder = folders.pop()
        try:
            with os.scandir(folder) as entries:
                for entry in entries:
                    if entry.is_dir(follow_symlinks=False):
                        folders.append(entry.path)
                    elif entry.is_file(follow_symlinks=False):
                        files.add(entry.path)
                        if not os.access(entry.path, os.R_OK):
                            closed.append(entry.path)
        except OSError:
            closed.append(folder)
    return files, sorted(closed)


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
            finding["tool"] = name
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
        if program and not inside(folder, root) and not inside(program, root) and not from_current(folder, program):
            return program
    return None


def from_current(folder, program):
    """True for the current folder itself, and for a link in a folder elsewhere that leads into the current one.

    Folders below it are fine: people often start this in their home folder, with ~/.local/bin on PATH.
    """
    try:
        here = os.getcwd()
        return os.path.samefile(folder, here) or (inside(program, here) and not inside(folder, here))
    except OSError:  # the current folder is gone, so nothing can come from it
        return False


def inside(path, root):
    return (os.path.realpath(path) + os.sep).startswith(root.rstrip(os.sep) + os.sep)


def start(command, cwd):
    # Without the tool's own variables, which could name other rules or turn on online checks.
    env = {key: value for key, value in os.environ.items() if not key.startswith(("BETTERLEAKS_", "GUARDDOG_"))}
    try:
        done = subprocess.run(command, cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                              stderr=subprocess.PIPE, timeout=TIMEOUT)
    except subprocess.TimeoutExpired:
        raise ToolError("stopped after %d minutes" % (TIMEOUT // 60)) from None
    except OSError as err:
        raise ToolError("could not start: " + type(err).__name__) from None
    # Bytes that aren't UTF-8 come out as in Python's own file names, so that paths can be compared.
    return done.returncode, done.stdout.decode("utf-8", "surrogateescape"), done.stderr.decode("utf-8", "surrogateescape")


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
    # Not with --redact: it also blanks the secret where it is part of a path or a rule name, so a
    # password like "app" would hide where it was found. The report is in a private folder, soon deleted.
    out = os.path.join(temp, "report.json")
    code, _, errors = start([program, "filesystem", scanner.root, "--output", out, "--exit-code", "0", "--silent",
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
    if BETTERLEAKS_SKIPS.search(scanner.root + "/"):
        return "it skips dependency folders, and the repo is in one: scan a copy somewhere else"
    unread = NOT_READ.findall(ANSI.sub("", errors))
    if unread:
        return "%d file(s), folder(s) or archive(s) not read, such as: %s" % (len(unread), clean(unread[0], 200))
    return None


def clamscan(program, scanner, temp, found):
    """Files that match a known malware signature, also inside archives."""
    code, output, errors = start([
        program, "--recursive", "--no-summary", "--stdout", "--allmatch=yes",
        "--max-dir-recursion=%d" % MAX_DEPTH,
        "--follow-dir-symlinks=0", "--follow-file-symlinks=0",
        "--alert-exceeds-max=yes",  # otherwise a file that is too big counts as clean
        "--fail-if-cvd-older-than=%d" % MAX_SIGNATURE_AGE, scanner.root], temp)
    hits, too_big, unread, messages = 0, set(), set(scanner.files), [errors]
    for line in output.split("\n"):
        match = FOUND.fullmatch(line) or READ.fullmatch(line)
        if not match:
            messages.append(line)
            continue
        unread.discard(match.group(1))
        if match.re is READ:
            continue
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
    messages = "\n".join(line for line in messages if not line.startswith(scanner.root + os.sep)).strip()  # not on one file
    if "No supported database" in messages:
        raise ToolError("no signatures yet: run freshclam")
    if "Virus database is older" in messages:
        raise ToolError("signatures are missing or over %d days old: run freshclam" % MAX_SIGNATURE_AGE)
    # ClamAV can pass over a file without a word, so go by the files that it names, not by its exit code.
    for path in sorted(unread):
        scanner.skip(relative(path, scanner.root), "not read by ClamAV, so not checked for malware")
    if too_big:
        return "%d file(s) over a ClamAV limit" % len(too_big)
    if code not in (0, 1) or (code == 1 and not hits):
        return reason(code, messages or "%d file(s) not read" % len(unread))
    if unread:
        return "%d file(s) not read" % len(unread)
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
    # After a lockfile that it can't read, it still ends with 1 if another one has a vulnerable package.
    if code not in (0, 1) or re.search(r"^Error running ", errors + "\n" + output, re.M):
        return reason(code, errors + output)
    if OSV_SCANNER_SKIPS.search(scanner.root + "/"):
        return "it skips node_modules, and the repo is in one: scan a copy somewhere else"
    return None


def guarddog(program, ecosystem, folder):
    """Findings on the unpacked source of one dependency. It goes by what the code does, so it can be wrong."""
    with tempfile.TemporaryDirectory() as temp:
        code, output, errors = start([program, ecosystem, "scan", folder, "--output-format", "json"], temp)
    start_of_json = output.find("{")
    try:
        report = as_dict(json.loads(output[start_of_json:] if start_of_json >= 0 else ""))
        if code != 0 or report["errors"]:
            raise ToolError(clean(str(next(iter(as_dict(report["errors"]).values()), "")) or reason(code, errors), 200))
        label = report["risk_score"]["label"]
        if label in ("no_risks_detected", "low"):
            return []
        # Its opinion is about the package as a whole. Even high risk is often a normal package, so this is never critical.
        severity = {"suspicious": "medium"}.get(label, "high")
        found = {}
        for risk in as_list(report["risks"]):
            path = str(risk["file_path"])
            found.setdefault((risk["threat_rule"], path), RepoFile(path).flag(
                severity, "acts-like-malware", clean("GuardDog: " + str(risk["threat_description"]), 200), risk["threat_rule"]))
        findings = list(found.values()) or [RepoFile(".").flag(severity, "acts-like-malware", "GuardDog calls this package " + clean(label, 40))]
    except (ValueError, KeyError, TypeError, AttributeError):
        raise ToolError(reason(code, errors)) from None
    for finding in findings:
        finding["tool"] = "guarddog"
    return findings


def is_malicious(vulnerability):
    ids = [vulnerability["id"], *as_list(vulnerability.get("aliases"))]
    return any(str(i).startswith("MAL-") for i in ids) or (
        EMBEDDED_MALICIOUS_CODE in as_list(as_dict(vulnerability.get("database_specific")).get("cwe_ids")))
