"""Check this skill locally. Never install, modify files or run upstream code."""
import argparse
import json
from pathlib import Path
import re
import sys
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
REPOS = {"mattpocock/skills", "DietrichGebert/ponytail", "cursor/plugins"}


def check_local():
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    if not skill.startswith("---\nname: dev-lite\ndescription: ") or "\n---\n" not in skill[4:]:
        raise ValueError("Invalid dev-lite entry")
    if len(skill.encode()) > 4096:
        raise ValueError("Entry exceeds 4 KiB. Move optional detail to references.")
    if "references/checks.md" not in skill or not (ROOT / "references/checks.md").is_file():
        raise ValueError("Missing verification guide or link")
    sources = json.loads((ROOT / "upstream.json").read_text(encoding="utf-8"))
    if len(sources) != len(REPOS) or {s["repo"] for s in sources} != REPOS:
        raise ValueError("Unexpected source list")
    count = 0
    for src in sources:
        files = src["files"]
        prefix = "pstack/" if src["repo"] == "cursor/plugins" else ""
        if prefix + "LICENSE" not in files or len(files) < 2:
            raise ValueError("Missing source or license")
        for path in files:
            if path != prefix + "LICENSE" and not re.fullmatch(prefix + r"skills/(?:[\w-]+/)+SKILL\.md", path):
                raise ValueError(f"Unexpected upstream path: {path}")
        for sha in (src["commit"], *files.values()):
            if not re.fullmatch("[0-9a-f]{40}", sha):
                raise ValueError("Invalid Git object ID")
        count += len(files) - 1
    print(f"dev-lite OK | {len(sources)} sources | {count} skill files | {len(skill.encode())} bytes")
    return sources


def github(repo, endpoint):
    with urlopen(f"https://api.github.com/repos/{repo}/{endpoint}", timeout=25) as response:
        return json.load(response)


def changed_files(src):
    repo = src["repo"]
    head = github(repo, "git/ref/heads/main")["object"]["sha"]
    if not re.fullmatch("[0-9a-f]{40}", head):
        raise ValueError(f"{repo}: unexpected reference")
    print(f"{repo} @ {head}", flush=True)
    if head == src["commit"]:
        return []
    data = github(repo, f"git/trees/{head}?recursive=1")
    if data["truncated"]:
        raise ValueError(f"{repo}: incomplete tree")
    blobs = {item["path"]: item["sha"] for item in data["tree"]
             if item["type"] == "blob" and item["mode"] in ("100644", "100755")}
    changes = []
    for path, old in src["files"].items():
        if path not in blobs:
            raise ValueError(f"{repo}: review removed or replaced file {path}")
        if blobs[path] != old:
            changes.append(f"  {path}  {old} -> {blobs[path]}")
    return changes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--online", action="store_true", help="compare public upstream files with the pins")
    args = parser.parse_args()
    sources = check_local()
    changed = False
    if args.online:
        for source in sources:
            for line in changed_files(source):
                print(line)
                changed = True
    return 3 if changed else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, TypeError) as exc:
        sys.exit(f"Check failed: {exc}")
