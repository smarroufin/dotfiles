#!/usr/bin/env python3
"""List and delete Claude Code threads (session transcripts).

  threads.py list --current <session-id>
  threads.py delete --current <session-id> <n> [<n> ...]

`list` prints every thread with a number and saves the number -> file map.
`delete` reads that map, checks each thread still has the title it was listed
with, then removes its .jsonl and the folder of the same name.
"""
import argparse
import json
import os
import shutil
import sys
import tempfile
from pathlib import Path

ROOTS = [Path.home() / ".claude" / "projects", Path.home() / ".claude-az" / "projects"]
REMOVE_TITLE = "to remove"


def map_file(session):
    return Path(tempfile.gettempdir()) / f"janitor-threads-{session}.json"


def read_thread(path):
    title, cwd, ended = None, None, False
    with open(path, errors="replace") as fh:
        for line in fh:
            if '"custom-title"' not in line and '"cwd"' not in line and '"ended-by-model"' not in line:
                continue
            try:
                entry = json.loads(line)
            except ValueError:
                continue
            kind = entry.get("type")
            if kind == "custom-title":
                title = entry.get("customTitle")
            elif kind == "ended-by-model":
                ended = True
            if entry.get("cwd"):
                cwd = entry["cwd"]
    project = Path(cwd.rstrip("/")).name if cwd else path.parent.name
    return title, project, ended


def cmd_list(session):
    groups = {"to-remove": [], "ended": [], "open": []}
    for root in ROOTS:
        for path in sorted(root.glob("*/*.jsonl")):
            title, project, ended = read_thread(path)
            current = path.stem == session
            if (title or "").strip() == REMOVE_TITLE and not current:
                group = "to-remove"
            elif ended:
                group = "ended"
            else:
                group = "open"
            groups[group].append({"file": str(path), "title": title, "project": project, "current": current})

    numbered, n = {}, 0
    for group, label in (("to-remove", "TO REMOVE"), ("ended", "ENDED"), ("open", "OPEN")):
        print(f"## {label} ({len(groups[group])})")
        for t in groups[group]:
            n += 1
            numbered[n] = t
            line = f"{n}. [{t['project']}] {t['title'] or '(untitled)'}"
            if t["current"]:
                line += "  <- CURRENT SESSION"
            print(line)
    map_file(session).write_text(json.dumps(numbered, indent=1))


def cmd_delete(session, numbers):
    path = map_file(session)
    if not path.exists():
        sys.exit("No list for this session. Run `list` first.")
    numbered = json.loads(path.read_text())
    missing = [n for n in numbers if n not in numbered]
    if missing:
        sys.exit(f"Unknown numbers: {', '.join(missing)}. Nothing deleted.")
    for n in numbers:
        t = numbered[n]
        f = Path(t["file"])
        if not f.exists():
            print(f"{n}. SKIPPED: file is already gone")
            continue
        title, _, _ = read_thread(f)
        if title != t["title"]:
            print(f"{n}. SKIPPED: title changed from {t['title']!r} to {title!r}")
            continue
        f.unlink()
        folder = f.with_suffix("")
        extra = ""
        if folder.is_dir():
            shutil.rmtree(folder)
            extra = " + folder"
        print(f"{n}. DELETED [{t['project']}] {t['title'] or '(untitled)'}{extra}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["list", "delete"])
    parser.add_argument("--current", required=True, help="current session id")
    parser.add_argument("numbers", nargs="*")
    args = parser.parse_args()
    if args.command == "list":
        cmd_list(args.current)
    else:
        if not args.numbers:
            sys.exit("Give the numbers to delete.")
        cmd_delete(args.current, args.numbers)


if __name__ == "__main__":
    main()
