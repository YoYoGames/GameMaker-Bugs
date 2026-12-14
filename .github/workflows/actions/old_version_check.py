#!/usr/bin/env python3
"""Decide whether a new issue was reported from an old GameMaker IDE.

The current releases come from the release notes front page (docs/index.md):
the first entry under the LTS heading is the current stable line and the first
entry under the Beta heading is the current beta line. A report is old when its
IDE version is on an older line than the current one of the same kind (stable
or beta). For a few days after a new line reaches the front page on the default
branch, reports from the line it replaced still count as current, so people
have time to update.

Only the version line the IDE's bug reporter writes ("IDE v2026.1.1.34 ...")
is read. Reports filed through the web templates, and internal builds, are
left alone.

Needs the repository checked out with full history (the front page's history
on the default branch gives when each line went up). Writes `old=true|false`
to $GITHUB_OUTPUT and the decision to the job summary.
"""

import json
import os
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone


INDEX_PATH = "docs/index.md"
HISTORY_DEPTH = 30

VERSION_SECTION = re.compile(r"^###\s+Which version[^\n]*\n((?:[ \t]*\n)*)([^\n]*)", re.MULTILINE)
IDE_VERSION = re.compile(r"^\s*IDE v?(\d+)\.(\d+)\.(\d+)\.(\d+)\b")
INDEX_HEADING = re.compile(r"^##\s+(.*?)\s*$")
INDEX_ENTRY = re.compile(r"^####\s+\[(\d{4})\.(\d+)[\].]")


def git(*args):
    return subprocess.run(
        ["git", *args], check=True, capture_output=True, text=True, encoding="utf-8"
    ).stdout


def reported_version(body):
    """Return the IDE version (four ints) from the bug reporter's version line, or None."""
    section = VERSION_SECTION.search(body or "")
    if not section:
        return None
    match = IDE_VERSION.match(section.group(2))
    return tuple(int(part) for part in match.groups()) if match else None


def skip_reason(version):
    """Return why a report is left alone without looking at the releases, or None."""
    if version is None:
        return "no IDE version line from the bug reporter"
    if version[0] < 2000:
        return "internal build"
    return None


def parse_index(text):
    """Return {"stable": (year, minor), "beta": (year, minor)} from the release notes front page.

    The first entry under each heading ending in "LTS" (or "Monthly", for the
    years there were monthly releases) or "Beta" is that kind's current line.
    Missing kinds are left out.
    """
    lines = {}
    kind = None
    for line in text.splitlines():
        heading = INDEX_HEADING.match(line)
        if heading:
            title = heading.group(1)
            if title.endswith("LTS") or title.endswith("Monthly"):
                kind = "stable"
            elif title.endswith("Beta"):
                kind = "beta"
            else:
                kind = None
            continue
        entry = INDEX_ENTRY.match(line)
        if kind and entry:
            version = (int(entry.group(1)), int(entry.group(2)))
            lines[kind] = max(lines.get(kind, version), version)
            kind = None
    return lines


def release_history(ref="HEAD"):
    """Read the current lines, when each went up, and which line each replaced.

    Walks the front page's first-parent history from `ref`, so a change merged
    from a pull request is dated by its merge commit (when it reached the
    branch), not by when it was committed on the pull request's branch.
    Returns a dict per kind: {"current": line, "since": datetime, "previous": line or None}.
    """
    log = git(
        "log", "--first-parent", f"-n{HISTORY_DEPTH}", "--format=%H %cI", ref, "--", INDEX_PATH
    ).split()
    commits = list(zip(log[0::2], log[1::2]))
    if not commits:
        raise RuntimeError(f"No commits found for {INDEX_PATH} at {ref}")

    history = {}
    for sha, committed in commits:
        lines = parse_index(git("show", f"{sha}:{INDEX_PATH}"))
        date = datetime.fromisoformat(committed.replace("Z", "+00:00"))

        if not history:
            for kind in ("stable", "beta"):
                if kind not in lines:
                    raise RuntimeError(f"{INDEX_PATH} at {ref} lists no current {kind} release")
                history[kind] = {"current": lines[kind], "since": date, "previous": None, "done": False}
            continue

        for kind, entry in history.items():
            if entry["done"]:
                continue
            if lines.get(kind) == entry["current"]:
                entry["since"] = date
            else:
                entry["previous"] = lines.get(kind)
                entry["done"] = True

        if all(entry["done"] for entry in history.values()):
            break

    return history


def classify(version, history, now, grace):
    """Return (old, reason) for a reported IDE version that skip_reason() let through."""
    year, minor = version[0], version[1]
    kind = "beta" if minor >= 100 else "stable"
    line = (year, minor)
    entry = history[kind]
    current = entry["current"]
    shown = f"{year}.{minor}"
    current_shown = f"{current[0]}.{current[1]}"

    if line >= current:
        return False, f"{kind} line {shown} is current (current {kind} is {current_shown})"
    if line == entry["previous"] and now - entry["since"] < grace:
        ends = (entry["since"] + grace).strftime("%Y-%m-%d")
        return False, f"{kind} line {shown} was replaced by {current_shown}, still in its grace period until {ends}"
    return True, f"{kind} line {shown} is older than the current {kind} line {current_shown}"


def main():
    grace = timedelta(days=int(os.environ.get("GRACE_DAYS", "5")))
    mode = os.environ.get("UPDATE_GM_AUTO_MODE") or "dry-run"

    with open(os.environ["GITHUB_EVENT_PATH"], encoding="utf-8") as event_file:
        issue = json.load(event_file)["issue"]

    version = reported_version(issue.get("body"))
    reason = skip_reason(version)
    old = False
    if reason is None:
        old, reason = classify(version, release_history(), datetime.now(timezone.utc), grace)

    shown = ".".join(str(part) for part in version) if version else "none"
    if old:
        action = "adding update_gm" if mode == "on" else "would add update_gm (dry run)"
    else:
        action = "leaving it"
    summary = f"#{issue['number']}: IDE {shown}: {reason}; {action}."
    print(summary)

    if "GITHUB_STEP_SUMMARY" in os.environ:
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as out:
            out.write(summary + "\n")
    if "GITHUB_OUTPUT" in os.environ:
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as out:
            out.write(f"old={'true' if old else 'false'}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
