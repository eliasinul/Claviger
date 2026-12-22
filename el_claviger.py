#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml>=6"]
# ///
"""el_claviger, the key-bearer: one place for API keys and what each one is for.

Key values are never printed. `run` hands a key to a program through its
environment, and `claviger_key()` returns it to Python code.
"""

from __future__ import annotations

import argparse
import getpass
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
from collections import defaultdict
from datetime import date, datetime
from functools import lru_cache
from pathlib import Path
from urllib.parse import urlsplit

import yaml

ROOT = Path(__file__).resolve().parent
KEYS = ROOT / "keys"
VAULT = ROOT / "vault.gpg"
WORK = Path(os.environ.get("EL_CLAVIGER_WORK", ROOT.parent))
SKIP = {".git", ".venv", "venv", "node_modules", "site-packages", "__pycache__", ".snakemake", "_build"}
TEXT = {".py", ".yaml", ".yml", ".json", ".toml", ".smk", ".md", ".ipynb", ".cfg", ".ini", ".txt", ".sh", ".env", ".r"}
MAX_BYTES = 20_000_000
URL = re.compile(r"https?://[^\s\"'<>)\]\\`]+")


@lru_cache(maxsize=1)
def registry() -> dict:
    return yaml.safe_load((ROOT / "registry.yaml").read_text(encoding="utf-8"))["services"]


def service(name: str) -> dict:
    services = registry()
    if name not in services:
        sys.exit(f"Unknown service '{name}'. Known: {', '.join(services)}")
    return services[name]


def key_path(name: str) -> Path:
    svc = service(name)
    if "external" in svc:
        return Path(svc["external"]).expanduser()
    if "file" not in svc:
        sys.exit(f"{name}: no key file is defined for this service.")
    return KEYS / svc["file"]


# --- reading keys ----------------------------------------------------------------
def secrets_in(path: Path, fmt: str) -> list[str]:
    """Return the secret strings in a key file, the default user's key first."""
    text = path.read_text(encoding="utf-8").strip()
    if fmt == "jsonkey":
        return [json.loads(text)["private_key"]]
    if fmt == "userkey":
        return [text.rsplit(":", 1)[1].strip()]
    if fmt == "licence":
        return re.findall(r"^C?KEY=(\S+)", text, re.M)
    if fmt == "giturl":
        return re.findall(r"://[^:/@]+:([^@]+)@", text)
    if fmt == "rclone":
        return re.findall(r"^(?:pass|key_file_pass|token|client_secret)\s*=\s*(\S+)", text, re.M)
    if fmt == "pem":
        return [text]
    data = yaml.safe_load(text)
    if fmt == "people":
        return [v.strip() for v in data.values()]
    if fmt == "cdsrc":
        return [data["key"]]
    if fmt == "bare":
        return [(data["api_key"] if isinstance(data, dict) else data).strip()]
    if fmt == "links":
        return [str(v) for v in data.values()]
    if fmt == "keymap":
        keys = data["api_keys"]
        if isinstance(keys, list):
            return [k.strip() for k in keys if k]
        first = data.get("Default_user")
        return [keys[u].strip() for u in sorted(keys, key=lambda u: u != first) if keys[u]]
    raise ValueError(f"unknown format {fmt}")


def claviger_key(name: str) -> str:
    """Return the key of a service, for use from Python. Do not print or log it."""
    svc = service(name)
    if "format" not in svc:
        sys.exit(f"{name}: no key file is defined for this service.")
    return secrets_in(key_path(name), svc["format"])[0]


def needles() -> dict[str, list[str]]:
    """Strings that reveal a leak: each key, or one line from inside a private key."""
    found = {}
    for name, svc in registry().items():
        path = KEYS / svc.get("file", "-")
        if path.is_file():
            values = secrets_in(path, svc["format"])
            found[name] = [v.splitlines()[len(v.splitlines()) // 2] for v in values if v]
    return found


# --- recognising -----------------------------------------------------------------
def match_host(host: str) -> str | None:
    host = host.lower()
    for name, svc in registry().items():
        if any(host == h or host.endswith("." + h) for h in svc.get("hosts", [])):
            return name
    return None


def identify(thing: str) -> str | None:
    """Recognise a URL, host, environment variable or key file."""
    if "://" in thing:
        return match_host(urlsplit(thing).hostname or "")
    base = Path(thing).name
    for name, svc in registry().items():
        if thing == svc.get("env") or base in svc.get("filenames", []):
            return name
    path = Path(thing).expanduser()
    if path.is_file():  # an unfamiliar name: look for a known address inside
        hits = {match_host(urlsplit(u).hostname or "") for u in URL.findall(path.read_text(errors="ignore"))}
        hits.discard(None)
        return hits.pop() if len(hits) == 1 else None
    return match_host(thing)


def text_files(root: Path):
    for folder, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP and Path(folder, d) != ROOT]
        for f in files:
            p = Path(folder, f)
            if (p.suffix.lower() in TEXT or f.startswith(".env")) and not p.is_symlink():
                try:
                    if p.stat().st_size <= MAX_BYTES:
                        yield p, p.read_text(encoding="utf-8", errors="ignore")
                except OSError:
                    print(f"  could not read {p}", file=sys.stderr)


def git(folder: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(folder), *args], capture_output=True, text=True)


# --- commands --------------------------------------------------------------------
def cmd_list(_):
    for name, svc in registry().items():
        print(f"{name:<13}{svc['access']:<6}{svc['title']}")


def cmd_status(_):
    for name, svc in registry().items():
        if svc["access"] == "open":
            continue
        if "file" not in svc and "external" not in svc:
            print(f"{name:<12}no key stored")
            continue
        path = key_path(name)
        state = "missing"
        if path.is_file():
            mode = path.stat().st_mode & 0o777
            state = "ok" if not mode & 0o077 else f"readable by others (mode {mode:o}); run chmod 600"
            expiry = re.search(r"^EXPIRATION=(\d{4}-\d\d-\d\d)", path.read_text(), re.M) if svc.get("format") == "licence" else None
            if expiry:
                days = (date.fromisoformat(expiry[1]) - date.today()).days
                state += f", EXPIRED {expiry[1]}" if days < 0 else f", expires {expiry[1]} ({days} days)"
            original = next((p for p in (WORK / Path(s).expanduser() for s in svc.get("sources", [])) if p.is_file()), None)
            if original and original.read_bytes() != path.read_bytes():
                state += ", differs from its source; check, then collect --force"
        print(f"{name:<12}{state:<36} {path}")


def cmd_guide(a):
    name = a.service if a.service in registry() else identify(a.service)
    if not name:
        sys.exit(f"'{a.service}' is not recognised. Add it to registry.yaml.")
    svc = service(name)
    print(f"{svc['title']}  [{name}]")
    print(f"  access    {'needs a key' if svc['access'] == 'key' else 'open, no key'}")
    if "file" in svc or "external" in svc:
        path = key_path(name)
        print(f"  key file  {path}{'' if path.is_file() else '  (missing)'}")
    for field, label in [("env", "variable"), ("env_path", "path var"), ("how_sent", "sent as"), ("get_key", "get a key"), ("docs", "docs")]:
        if field in svc:
            print(f"  {label:<10}{svc[field]}")
    for field, label in [("use", "How to use"), ("data", "Data used"), ("used_by", "Used by"), ("notes", "Notes")]:
        if field in svc:
            print(f"  {label}")
            rows = svc[field]
            for row in [f"{k}: {v}" for k, v in rows.items()] if isinstance(rows, dict) else rows:
                print(f"    - {row}")


def cmd_book(_):
    """Write GUIDE.md from registry.yaml, so the two never disagree."""
    services = registry()
    out = ["# Guide to my data services", "", "Written by `./el_claviger.py book` from `registry.yaml`. Edit that file, not this one.", ""]
    out += ["| Service | Key | Data |", "|---|---|---|"]
    for name, svc in services.items():
        key = "none needed" if svc["access"] == "open" else f"`keys/{svc['file']}`" if "file" in svc else f"`{svc['external']}`" if "external" in svc else "not held"
        out.append(f"| [{name}](#{name}) | {key} | {'; '.join(svc['data'])} |")
    for name, svc in services.items():
        out += ["", f"## {name}", "", f"{svc['title']}. Documentation: <{svc['docs']}>"]
        if "get_key" in svc:
            out += ["", f"Get or replace the key: <{svc['get_key']}>"]
        if "how_sent" in svc:
            out += ["", f"Key is sent as: {svc['how_sent']}".replace("<key>", "`<key>`")]
        for field, label in [("use", "How to use"), ("data", "Data used"), ("used_by", "Used by"), ("notes", "Notes")]:
            rows = svc.get(field)
            if rows:
                rows = [f"{k}: {v}" for k, v in rows.items()] if isinstance(rows, dict) else rows
                out += ["", f"**{label}**", ""] + ["- " + re.sub(r"<[^>]+>", r"`\g<0>`", row) for row in rows]
    (ROOT / "GUIDE.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"GUIDE.md written, {len(services)} services")


def cmd_identify(a):
    name = identify(a.thing)
    if not name:
        sys.exit("Not recognised. Add the host or file name to registry.yaml.")
    print(f"{name}: {service(name)['title']}")


def cmd_scan(a):
    known, unknown = defaultdict(set), defaultdict(set)
    root = Path(a.path).expanduser().resolve()
    for path, text in text_files(root):
        for url in URL.findall(text):
            try:
                host = urlsplit(url).hostname or ""
            except ValueError:
                continue
            name = match_host(host)
            if name:
                known[name].add(path)
            elif re.search(r"(^|[./])api([./]|$)|[?&](api_?)?key=", url, re.I):
                unknown[host].add(path)
        name = next((n for n, s in registry().items() if path.name in s.get("filenames", [])), None)
        if name:
            known[name].add(path)
    for title, group in [("Recognised", known), ("API-like, not in the registry", unknown)]:
        print(title)
        for name, paths in sorted(group.items(), key=lambda kv: -len(kv[1])):
            example = min(paths, key=lambda p: (len(p.parts), str(p))).relative_to(root)
            print(f"  {name:<32}{len(paths):>5} files, e.g. {example}")


def cmd_collect(a):
    KEYS.mkdir(mode=0o700, exist_ok=True)
    for name, svc in registry().items():
        if "sources" not in svc:
            continue
        found = [p for p in (WORK / Path(s).expanduser() for s in svc["sources"]) if p.is_file()]
        target = KEYS / svc["file"]
        if not found:
            print(f"{name:<13}no source file found")
            continue
        data = found[0].read_bytes()
        if target.exists() and target.read_bytes() != data and not a.force:
            print(f"{name:<13}kept: vault copy differs from {found[0]} (--force replaces it)")
        else:
            fd = os.open(target, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
            with os.fdopen(fd, "wb") as out:
                out.write(data)
            target.chmod(0o600)
            print(f"{name:<13}copied from {found[0]}")
        ours = set(secrets_in(target, svc["format"]))
        for other in found[1:]:
            same = set(secrets_in(other, svc["format"])) <= ours
            print(f"{'':<13}{'same key in' if same else 'DIFFERENT key in'} {other}")


def cmd_link(a):
    svc, source = service(a.service), key_path(a.service)
    if "deploy" not in svc:
        sys.exit(f"{a.service} is not used through a project file.")
    if not source.is_file():
        sys.exit(f"{source} is missing.")
    project = Path(a.project).expanduser().resolve()
    target = project / svc["deploy"]
    if git(project, "check-ignore", "-q", svc["deploy"]).returncode != 0:
        sys.exit(f"Stopped: git does not ignore {target}. Add it to .gitignore first.")
    if target.is_symlink() and target.resolve() == source.resolve():
        print("Already linked.")
        return
    if target.exists() or target.is_symlink():
        if not a.replace:
            sys.exit(f"{target} exists. Use --replace; the old file is kept in keys/replaced/.")
        backup = KEYS / "replaced"
        backup.mkdir(mode=0o700, exist_ok=True)
        moved = backup / f"{project.name}_{datetime.now():%Y%m%dT%H%M%S}_{target.name}"
        shutil.move(target, moved)
        if not moved.is_symlink():
            moved.chmod(0o600)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.symlink_to(source)
    print(f"{target} -> {source}")


def cmd_run(a):
    svc = service(a.service)
    if "env" not in svc and "env_path" not in svc:
        sys.exit(f"{a.service} has no environment variable in the registry.")
    command = a.command[1:] if a.command[:1] == ["--"] else a.command
    if not command:
        sys.exit("Give a command after --")
    if not key_path(a.service).is_file():
        sys.exit(f"{key_path(a.service)} is missing.")
    extra = {svc["env"]: claviger_key(a.service)} if "env" in svc else {svc["env_path"]: str(key_path(a.service))}
    os.execvpe(command[0], command, {**os.environ, **extra})


def cmd_leaks(a):
    """Report files that contain a vault key and whether git tracks them."""
    wanted, count = needles(), 0
    for path, text in text_files(Path(a.path).expanduser().resolve()):
        for name, values in wanted.items():
            if any(v in text for v in values):
                tracked = bool(git(path.parent, "ls-files", "--", path.name).stdout.strip())
                if tracked or a.all:
                    count += tracked
                    print(f"{name:<13}{'TRACKED ' if tracked else 'ignored '} {path}")
    print(f"{count} tracked file(s) contain a key. Git history is not searched.")
    return 1 if count else 0


def cmd_guard(_):
    """Pre-commit check: refuse staged key files or staged key values."""
    names = [n for n in git(ROOT, "diff", "--cached", "--name-only", "--diff-filter=d", "-z").stdout.split("\0") if n]
    bad = [n for n in names if n.startswith("keys/") and n != "keys/README.md"]
    values = [v.encode() for vs in needles().values() for v in vs]
    for n in names:
        blob = subprocess.run(["git", "-C", str(ROOT), "show", f":{n}"], capture_output=True).stdout
        if any(v in blob for v in values):
            bad.append(n)
    if bad:
        print("Commit refused, these contain keys: " + ", ".join(sorted(set(bad))), file=sys.stderr)
        return 1


def ask_passphrase(new: bool) -> str:
    """Ask in the terminal; gpg's own prompt often fails in web terminals."""
    if not sys.stdin.isatty():
        sys.exit("No terminal to ask for the passphrase; use --passphrase-file.")
    phrase = getpass.getpass("Passphrase: ")
    if not phrase:
        sys.exit("Empty passphrase; nothing was changed.")
    if new and getpass.getpass("Repeat it: ") != phrase:
        sys.exit("The two entries differ; nothing was changed.")
    return phrase


def gpg(args: list[str], passphrase_file: str | None, data: bytes | None = None, new: bool = False) -> bytes:
    phrase = Path(passphrase_file).read_text().splitlines()[0] if passphrase_file else ask_passphrase(new)
    # A pipe keeps the passphrase off the disk and out of the process list.
    read_end, write_end = os.pipe()
    os.write(write_end, phrase.encode() + b"\n")
    os.close(write_end)
    options = ["--batch", "--quiet", "--no-symkey-cache", "--pinentry-mode", "loopback", "--passphrase-fd", str(read_end)]
    done = subprocess.run(["gpg", *options, *args], input=data, stdout=subprocess.PIPE, pass_fds=[read_end])
    os.close(read_end)
    if done.returncode:
        sys.exit("gpg failed, usually a wrong passphrase; nothing was changed.")
    return done.stdout


def cmd_lock(a):
    files = sorted(p for p in KEYS.iterdir() if p.is_file() and p.name != "README.md")
    if not files:
        sys.exit("keys/ is empty.")
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode="w") as tar:
        for p in files:
            tar.add(p, arcname=p.name)
    VAULT.write_bytes(gpg(["--symmetric", "--cipher-algo", "AES256", "--output", "-"], a.passphrase_file, buffer.getvalue(), new=True))
    print(f"{len(files)} files encrypted to {VAULT.name}. Keep a copy in a private place.")


def cmd_unlock(a):
    if not VAULT.is_file():
        sys.exit(f"{VAULT} does not exist. Copy your vault.gpg there, or run lock to make one.")
    data = gpg(["--decrypt", str(VAULT)], a.passphrase_file)
    KEYS.mkdir(mode=0o700, exist_ok=True)
    with tarfile.open(fileobj=io.BytesIO(data)) as tar:
        for m in tar.getmembers():
            if not m.isfile() or Path(m.name).name != m.name:
                sys.exit(f"Unexpected entry in the vault: {m.name}")
            target, content = KEYS / m.name, tar.extractfile(m).read()
            if target.exists() and target.read_bytes() != content and not a.force:
                print(f"kept      {m.name} (differs; --force replaces it)")
                continue
            fd = os.open(target, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
            with os.fdopen(fd, "wb") as out:
                out.write(content)
            print(f"restored  {m.name}")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="el_claviger", description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)

    def add(name, func, text):
        p = sub.add_parser(name, help=text)
        p.set_defaults(func=func)
        return p

    add("list", cmd_list, "every known service")
    add("status", cmd_status, "which keys are present and private")
    add("guide", cmd_guide, "what a service supplies and how to use it").add_argument("service", help="name, URL or file")
    add("book", cmd_book, "write GUIDE.md, all services on one page")
    add("identify", cmd_identify, "recognise a URL, host, variable or key file").add_argument("thing")
    add("scan", cmd_scan, "find the services a project uses").add_argument("path")
    add("collect", cmd_collect, "copy key files from the work folder").add_argument("--force", action="store_true")
    p = add("link", cmd_link, "point a project's key file at the vault")
    p.add_argument("service")
    p.add_argument("project")
    p.add_argument("--replace", action="store_true")
    p = add("run", cmd_run, "run a command with the key in its environment")
    p.add_argument("service")
    p.add_argument("command", nargs=argparse.REMAINDER)
    p = add("leaks", cmd_leaks, "find tracked files that contain a key")
    p.add_argument("path")
    p.add_argument("--all", action="store_true", help="also list untracked files")
    add("guard", cmd_guard, "pre-commit check")
    add("lock", cmd_lock, "encrypt keys/ to vault.gpg").add_argument("--passphrase-file")
    p = add("unlock", cmd_unlock, "restore keys/ from vault.gpg")
    p.add_argument("--passphrase-file")
    p.add_argument("--force", action="store_true")
    args = parser.parse_args(argv)
    return args.func(args) or 0


if __name__ == "__main__":
    sys.exit(main())
