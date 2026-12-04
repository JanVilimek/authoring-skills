#!/usr/bin/env python3
"""Validate Agent Skills SKILL.md frontmatter (open-standard core fields)."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.S)


def parse_simple_yaml(block: str) -> dict[str, str]:
    """Parse flat or folded description frontmatter used by skills."""
    data: dict[str, str] = {}
    key: str | None = None
    folded: list[str] = []
    for raw in block.splitlines():
        if key == "description" and (raw.startswith("  ") or raw.startswith("\t")):
            folded.append(raw.strip())
            continue
        if key == "description" and folded:
            data["description"] = " ".join(folded)
            folded = []
            key = None
        if ":" not in raw:
            continue
        k, v = raw.split(":", 1)
        k, v = k.strip(), v.strip()
        if k == "description" and v in (">-", "|", ">"):
            key = "description"
            folded = []
            continue
        if k in {"name", "description", "license", "compatibility"}:
            data[k] = v.strip("\"'")
            key = None
        elif k == "metadata":
            key = None
        elif raw.startswith("  author:"):
            data["metadata.author"] = raw.split(":", 1)[1].strip().strip("\"'")
    if key == "description" and folded:
        data["description"] = " ".join(folded)
    return data


def validate(
    path: Path,
    require_author: bool = False,
    max_lines: int | None = None,
) -> list[str]:
    errors: list[str] = []
    text = path.read_text(encoding="utf-8")
    for ch, label in (("\u2014", "em dash U+2014"), ("\u2013", "en dash U+2013")):
        if ch in text:
            errors.append(f"contains {label}")
    if max_lines is not None:
        line_count = text.count("\n") + (0 if text.endswith("\n") or not text else 1)
        if line_count > max_lines:
            errors.append(f"SKILL.md line count {line_count} > {max_lines}")
    m = FRONTMATTER_RE.match(text)
    if not m:
        return ["missing YAML frontmatter delimited by ---"]
    data = parse_simple_yaml(m.group(1))
    name = data.get("name", "")
    desc = data.get("description", "")
    folder = path.parent.name
    if not name:
        errors.append("missing name")
    else:
        if not NAME_RE.match(name):
            errors.append("name must be lowercase a-z0-9 with single hyphens")
        if len(name) > 64:
            errors.append("name longer than 64 chars")
        if name != folder:
            errors.append(f"name '{name}' does not match folder '{folder}'")
    if not desc:
        errors.append("missing description")
    else:
        if len(desc) > 1024:
            errors.append(f"description length {len(desc)} > 1024")
        if re.search(r"<[^>]+>", desc):
            errors.append("description must not contain XML/HTML tags")
        low = desc.lower()
        if low.startswith("i ") or low.startswith("you "):
            errors.append("description should be third person (not I/you)")
        if "use when" not in low and "when the" not in low and "when " not in low:
            errors.append("description should include WHEN / trigger phrasing")
    if require_author and not data.get("metadata.author"):
        errors.append("missing metadata.author (--require-author)")
    return errors


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(
        description="Validate Agent Skills SKILL.md frontmatter"
    )
    parser.add_argument("path", help="Path to SKILL.md")
    parser.add_argument(
        "--require-author",
        action="store_true",
        help="Fail if metadata.author is missing",
    )
    parser.add_argument(
        "--max-lines",
        type=int,
        default=None,
        metavar="N",
        help="Fail if SKILL.md has more than N lines (e.g. 500)",
    )
    args = parser.parse_args(argv[1:])
    path = Path(args.path)
    if not path.is_file():
        print(f"ERROR: file not found: {path}", file=sys.stderr)
        return 2
    errors = validate(
        path,
        require_author=args.require_author,
        max_lines=args.max_lines,
    )
    if errors:
        print(f"FAIL {path}")
        for e in errors:
            print(f"- {e}")
        return 1
    print(f"OK {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
