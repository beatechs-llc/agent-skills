"""Finds the mistakes that make a skill fail silently.

python scripts/check_skills.py [skills folder]
"""

import re
import sys
from pathlib import Path

import yaml

MAX_DESCRIPTION = 1024
MAX_LINES = 500
# Some Markdown editors escape characters, which breaks the frontmatter.
ESCAPED = re.compile(r"&#x[0-9a-fA-F]+;|^\\(?:---|#)", re.MULTILINE)
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def check(folder: Path) -> list[str]:
    """Returns what is wrong with one skill folder."""
    file = folder / "SKILL.md"
    # Windows ignores case, so compare the real file name.
    if "SKILL.md" not in {path.name for path in folder.iterdir()}:
        return ["SKILL.md is missing (the name must match exactly)"]
    text = file.read_text(encoding="utf-8")
    problems = []
    if ESCAPED.search(text):
        problems.append("an editor escaped some characters, use a plain text editor")
    if len(text.splitlines()) > MAX_LINES:
        problems.append(f"longer than {MAX_LINES} lines, move details to references/")
    problems += [
        f"{path.relative_to(folder).as_posix()} is empty"
        for path in sorted(folder.rglob("*"))
        if path.is_file() and path.stat().st_size == 0
    ]

    parts = re.match(r"---\r?\n(.*?)\r?\n---\r?\n(.*)", text, re.DOTALL)
    if not parts:
        return [*problems, "no frontmatter between two --- lines"]
    try:
        meta = yaml.safe_load(parts[1])
    except yaml.YAMLError:
        return [*problems, "the frontmatter isn't valid YAML, try quoting the description"]
    if not isinstance(meta, dict):
        return [*problems, "the frontmatter has no fields"]

    name, description = str(meta.get("name", "")), str(meta.get("description", ""))
    if not NAME.fullmatch(name) or len(name) > 64:
        problems.append("name must be lowercase words joined by hyphens, 64 characters at most")
    if name != folder.name:
        problems.append(f"name {name!r} differs from the folder {folder.name!r}")
    if not 0 < len(description) <= MAX_DESCRIPTION:
        problems.append(f"description must have 1 to {MAX_DESCRIPTION} characters")
    for phrase in ("use when", "do not use"):
        if phrase not in description.lower():
            problems.append(f'description has no "{phrase}" part')
    if not parts[2].strip():
        problems.append("there are no instructions below the frontmatter")
    return problems


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "skills")
    folders = sorted(path for path in root.iterdir() if path.is_dir()) if root.is_dir() else []
    if not folders:
        print(f"No skills found in {root}")
        return 1
    failed = False
    for folder in folders:
        problems = check(folder)
        failed |= bool(problems)
        print(f"{'FAIL' if problems else 'ok  '} {folder.name}")
        for problem in problems:
            print(f"     - {problem}")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
