# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Downloads the published source of every locked dependency, without running any of it.

npm, pip, cargo and go are never started, because an install can run a package's own code, and so can
"pip download". This reads the lockfiles itself, downloads from the public registries only, checks each
archive against the hash in the lockfile, and unpacks plain files.
"""
import base64
import hashlib
import json
import os
import re
import shutil
import stat
import tarfile
import urllib.parse
import urllib.request
import zipfile
from collections import namedtuple

try:
    import tomllib
except ImportError:  # before Python 3.11
    tomllib = None

MAX_LOCKFILE, MAX_ARCHIVE, MAX_UNPACKED, MAX_FILES, MAX_LEVELS = 100_000_000, 200_000_000, 500_000_000, 50_000, 100
HOSTS = {"registry.npmjs.org", "pypi.org", "files.pythonhosted.org", "static.crates.io", "proxy.golang.org"}
UNREAD = {"yarn.lock", "pnpm-lock.yaml", "bun.lock", "bun.lockb", "gemfile.lock", "composer.lock", "pipfile.lock", "pdm.lock", "npm-shrinkwrap.yaml"}
MANIFESTS = {"package.json": "package-lock.json", "cargo.toml": "Cargo.lock", "go.mod": "go.sum"}
INSTALLED = {".git", "node_modules", ".venv", "venv", "vendor", ".tox"}  # copies, not what the repo asks for
REQUIREMENT = re.compile(r"([A-Za-z0-9][\w.-]{0,200})\s*(?:\[[^\]]{0,200}\])?\s*==\s*([\w.!+-]{1,100})\s*(?:;[^#]{0,500}?)?((?:\s+--hash=\S{1,200})*)")
ALGORITHMS = ("sha512", "sha384", "sha256", "sha1")  # strongest first

# lockfile: where it was first seen. url: None for PyPI, which is asked. hashes: accepted ones, as in the lockfile.
Package = namedtuple("Package", "ecosystem name version lockfile url hashes")


class FetchError(Exception):
    """This package could not be fetched. The message is safe to print after clean()."""


# ---- lockfiles -------------------------------------------------------------
def collect(root, files):
    """Read the lockfiles among these files. Returns (packages, [(lockfile, what was left out)])."""
    found, notes, folders = {}, [], {}
    for path in sorted(files):
        rel = os.path.relpath(path, root)
        parts = rel.lower().split(os.sep)
        if INSTALLED.intersection(parts[:-1]):
            continue
        folders.setdefault(os.path.dirname(rel), set()).add(parts[-1])
        reader = reader_for(parts[-1])
        if parts[-1] in UNREAD:
            notes.append((rel, "this kind of lockfile can't be read yet, so its dependencies were not checked"))
        if not reader:
            continue
        try:
            entries = list(reader(read_text(path)))
        except (ValueError, TypeError, AttributeError, KeyError, RecursionError, OSError, FetchError) as err:
            notes.append((rel, "lockfile not read: " + (str(err) if isinstance(err, FetchError) else type(err).__name__)))
            continue
        for entry in entries:
            if isinstance(entry, str):
                notes.append((rel, entry))
                continue
            ecosystem, name, version, url, hashes = entry
            key = (ecosystem, str(name), str(version), url)
            old = found.get(key)
            found[key] = Package(*key[:3], old.lockfile if old else rel, url, (old.hashes if old else frozenset()) | frozenset(hashes))
    for folder, names in sorted(folders.items()):
        for manifest, lock in MANIFESTS.items():
            if manifest in names and not has_lock(folders, folder, lock):
                notes.append((os.path.join(folder, manifest), "has no lockfile, so its dependencies were not checked"))
    return sorted(found.values(), key=lambda p: (p.ecosystem, p.name, p.version, p.url or "")), notes


def has_lock(folders, folder, lock):
    """A lockfile may be in a folder above, as in a workspace. One of another kind has its own note."""
    wanted = {lock.lower(), "npm-shrinkwrap.json"} | UNREAD
    while True:
        if wanted & folders.get(folder, set()):
            return True
        if not folder:
            return False
        folder = os.path.dirname(folder)


def reader_for(name):
    if name in ("package-lock.json", "npm-shrinkwrap.json"):
        return read_npm
    if name in ("uv.lock", "poetry.lock"):
        return read_python
    if re.fullmatch(r"requirements[\w.-]{0,100}\.txt", name):
        return read_requirements
    return {"cargo.lock": read_cargo, "go.sum": read_go}.get(name)


def read_text(path):
    fd = os.open(path, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0))
    with os.fdopen(fd, "rb") as handle:
        if not stat.S_ISREG(os.fstat(handle.fileno()).st_mode):
            raise FetchError("not a regular file")
        data = handle.read(MAX_LOCKFILE + 1)
    if len(data) > MAX_LOCKFILE:
        raise FetchError("too big")
    return data.decode("utf-8-sig")


def parse_toml(text):
    if not tomllib:
        raise FetchError("needs Python 3.11 or newer")
    return tomllib.loads(text)


def read_npm(text):
    lock = json.loads(text)
    if "packages" not in lock:
        raise FetchError("format 1 is too old, run npm install --package-lock-only with a newer npm")
    for place, entry in lock["packages"].items():
        if "node_modules/" not in place or entry.get("link") or entry.get("inBundle"):  # a bundled one is in its parent's archive
            continue
        name = entry.get("name") or place.rpartition("node_modules/")[2]
        url = entry.get("resolved")
        if isinstance(url, str) and url.startswith("https://registry.npmjs.org/"):
            yield "npm", name, entry["version"], url, str(entry.get("integrity") or "").split()
        else:
            yield "%s was not fetched: it comes from %s" % (name, url or "an address that the lockfile doesn't give")


def read_python(text):
    for entry in parse_toml(text).get("package", []):
        name, source = entry["name"], entry.get("source", {})
        if "virtual" in source or "editable" in source:  # the repo itself
            continue
        registry = source.get("registry")
        if (source and not registry) or (registry and registry.rstrip("/") != "https://pypi.org/simple"):
            yield "%s was not fetched: it comes from %s" % (name, registry or source.get("url") or source.get("git") or "outside PyPI")
            continue
        files = [*entry.get("wheels", []), *entry.get("files", []), *([entry["sdist"]] if entry.get("sdist") else [])]
        yield "pypi", name, entry["version"], None, [f["hash"] for f in files if f.get("hash")]


def read_requirements(text):
    for line in text.replace("\\\r\n", " ").replace("\\\n", " ").splitlines():
        line = re.sub(r"(^|\s)#.*", "", line).strip()
        match = REQUIREMENT.fullmatch(line)
        if match:
            yield "pypi", match.group(1), match.group(2), None, re.findall(r"--hash=(\S+)", match.group(3))
        elif line:
            yield "not fetched, no exact version from PyPI: " + line


def read_cargo(text):
    for entry in parse_toml(text).get("package", []):
        source = entry.get("source")
        if source in ("registry+https://github.com/rust-lang/crates.io-index", "sparse+https://index.crates.io/"):
            name, version = (urllib.parse.quote(entry[key], safe="") for key in ("name", "version"))
            yield ("crates", entry["name"], entry["version"], "https://static.crates.io/crates/%s/%s-%s.crate" % (name, name, version),
                   ["sha256:" + entry["checksum"]] if entry.get("checksum") else [])
        elif source:
            yield "%s was not fetched: it comes from %s" % (entry["name"], source)


def read_go(text):
    def escape(part):  # the proxy's own rule for capitals
        return urllib.parse.quote(re.sub("[A-Z]", lambda m: "!" + m.group(0).lower(), part), safe="/!")

    for line in text.splitlines():
        words = line.split()
        if len(words) == 3 and not words[1].endswith("/go.mod"):
            yield "go", words[0], words[1], "https://proxy.golang.org/%s/@v/%s.zip" % (escape(words[0]), escape(words[1])), [words[2]]
        elif len(words) != 3 and words:
            raise FetchError("unexpected line")


# ---- download --------------------------------------------------------------
def check_address(url):
    parts = urllib.parse.urlsplit(url)
    if parts.scheme != "https" or parts.netloc not in HOSTS:
        raise FetchError("not a public registry: %s" % parts.netloc)


class StayOnRegistries(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        check_address(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def download(url, path, limit=MAX_ARCHIVE):
    check_address(url)
    request = urllib.request.Request(url, headers={"User-Agent": "shallnotparse"})
    size = 0
    with urllib.request.build_opener(StayOnRegistries).open(request, timeout=60) as answer, open(path, "wb") as handle:
        for block in iter(lambda: answer.read(1 << 20), b""):
            size += len(block)
            if size > limit:
                raise FetchError("download is too big")
            handle.write(block)


def fetch(package, folder):
    """Download and unpack one package. Returns the folders with its files, for PyPI the source and one wheel,
    and what was left out, as (path, reason)."""
    try:
        os.makedirs(folder)
        archive, unpacked, left_out = os.path.join(folder, "archive"), [], []
        for name, url, is_zip, hashes in archives(package, archive):
            download(url, archive)
            check_hash(package.ecosystem, archive, hashes)
            target = os.path.join(folder, name)
            os.mkdir(target)
            left_out += unpack(archive, target, is_zip)
            os.remove(archive)
            unpacked.append(target)
        return unpacked, left_out
    except FetchError:
        raise
    except (OSError, ValueError, KeyError, TypeError, EOFError, RuntimeError, NotImplementedError,
            tarfile.TarError, zipfile.BadZipFile) as err:  # RuntimeError: a zip with a password
        raise FetchError("%s: %s" % (type(err).__name__, err)) from None


def archives(package, temp):
    """(folder name, address, is it a zip, accepted hashes) of each archive to read."""
    if package.ecosystem != "pypi":
        return [("package", package.url, package.ecosystem == "go", package.hashes)]
    quoted = [urllib.parse.quote(part, safe="") for part in (package.name, package.version)]
    download("https://pypi.org/pypi/%s/%s/json" % tuple(quoted), temp)
    with open(temp, encoding="utf-8") as handle:
        files = json.load(handle)["urls"]
    if package.hashes:  # only what the lockfile allows
        files = [f for f in files if "sha256:" + f["digests"]["sha256"] in package.hashes]
        if not files:
            raise FetchError("no file on PyPI has a hash from the lockfile")
    # The source and a wheel can differ, and the wheel is what gets installed. Prefer one without compiled code.
    wheels = sorted((f for f in files if f["packagetype"] == "bdist_wheel"), key=lambda f: ("-none-any." not in f["filename"], f["size"], f["filename"]))
    sources = [f for f in files if f["packagetype"] == "sdist"]
    chosen = [(name, f["url"], f["filename"].endswith((".whl", ".zip")), frozenset(["sha256:" + f["digests"]["sha256"]])) for name, kind in (("source", sources), ("wheel", wheels)) for f in kind[:1]]
    if not chosen:
        raise FetchError("no source or wheel on PyPI")
    return chosen


def check_hash(ecosystem, path, hashes):
    """Like npm, go by the strongest kind of hash only."""
    if not hashes:
        return
    if ecosystem == "go":
        if go_hash(path) not in hashes:
            raise FetchError("the hash is not the one in the lockfile")
        return
    for algorithm in ALGORITHMS:
        wanted = {h[len(algorithm) + 1:].partition("?")[0] for h in hashes if h.startswith((algorithm + "-", algorithm + ":"))}
        if wanted:
            digest = hash_file(path, algorithm)
            if digest.hex() in wanted or base64.b64encode(digest).decode() in wanted:
                return
            raise FetchError("the hash is not the one in the lockfile")
    raise FetchError("the lockfile has no hash of a known kind")


def hash_file(path, algorithm):
    digest = hashlib.new(algorithm, usedforsecurity=False)  # sha1 is all that some old lockfiles have
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.digest()


def go_hash(path):
    """Go's "h1:" hash: of a list with the hash and name of each file."""
    total, listing = 0, hashlib.sha256()
    with zipfile.ZipFile(path) as archive:
        entries = archive.infolist()
        total = sum(entry.file_size for entry in entries)
        if total > MAX_UNPACKED or len(entries) > MAX_FILES:
            raise FetchError("unpacks to too much")
        for entry in sorted(entries, key=lambda e: e.filename.encode()):
            digest = hashlib.sha256()
            with archive.open(entry) as handle:
                for block in iter(lambda: handle.read(1 << 20), b""):  # noqa: B023
                    digest.update(block)
            listing.update(("%s  %s\n" % (digest.hexdigest(), entry.filename)).encode())
    return "h1:" + base64.b64encode(listing.digest()).decode()


# ---- unpack ----------------------------------------------------------------
def unpack(path, folder, is_zip):
    """Write the plain files of an archive: no links, no devices, nothing outside the folder.

    Returns what was left out, as (path, reason).
    """
    size = count = 0
    left_out = []
    for name, length, opened in members(path, is_zip):
        size, count = size + length, count + 1
        if size > MAX_UNPACKED or count > MAX_FILES:
            raise FetchError("unpacks to too much")
        if not opened:
            left_out.append((name, "link or special file, not unpacked"))
            continue
        parts = name.replace("\\", "/").split("/")
        if name.startswith("/") or ".." in parts or "\0" in name:
            raise FetchError("an archive path leaves its folder")
        parts = [part for part in parts if part not in ("", ".")]
        if not parts or len(parts) > MAX_LEVELS:
            raise FetchError("an archive has too many folders in folders, or a file without a name")
        target = os.path.join(folder, *parts)
        os.makedirs(os.path.dirname(target), exist_ok=True)
        while os.path.lexists(target):  # the same name twice, also in capitals on macOS: keep both
            target += "~"
        with opened() as source, open(target, "xb") as handle:
            shutil.copyfileobj(source, handle, 1 << 20)
    return left_out


def members(path, is_zip):
    """(name, size, function that opens it) of each file. The function is None for a link or a special file.

    The kind comes from the name, as for the package manager: one file can be both a zip and a tar.
    """
    if is_zip:
        with zipfile.ZipFile(path) as archive:
            for entry in archive.infolist():
                if not entry.is_dir():
                    link = stat.S_ISLNK(entry.external_attr >> 16)
                    yield entry.filename, entry.file_size, None if link else lambda entry=entry: archive.open(entry)
    else:
        with tarfile.open(path) as archive:
            for entry in archive:
                if not entry.isdir():
                    yield entry.name, entry.size, (lambda entry=entry: archive.extractfile(entry)) if entry.isreg() else None
