#!/usr/bin/env python3
"""Idempotently inject T3 Code MCP subagent overrides into pstack skills.

Run from the repository root:
  python3 t3-overlay/patch-t3.py          # apply/update overrides
  python3 t3-overlay/patch-t3.py --check  # verify overrides are up to date (exit 1 if stale)
  python3 t3-overlay/patch-t3.py --strip  # remove managed overrides
"""

from __future__ import annotations

import pathlib
import re
import sys

START_MARK = "<!-- t3-code:start (managed by t3-overlay/patch-t3.py; do not edit manually) -->"
END_MARK = "<!-- t3-code:end -->"
BLOCK_RE = re.compile(
    r"\n*" + re.escape(START_MARK) + r".*?" + re.escape(END_MARK) + r"\n*",
    re.DOTALL,
)

OVERLAY_DIR = pathlib.Path("t3-overlay")
SKILLS_DIR = pathlib.Path("skills")

SPECIAL_TEMPLATES: dict[str, str] = {
    "poteto-mode": "t3-poteto-mode-override.md",
    "setup-pstack": "t3-setup-override.md",
}

EXPLICIT_SUBAGENT_SKILLS: set[str] = {
    "arena",
    "automate-me",
    "figure-it-out",
    "how",
    "interrogate",
    "no-comments",
    "show-me-your-work",
    "swarm",
}

EXCLUDE_AUTO_DETECT: set[str] = {
    "poteto-help",
    "ketchup",
    "ketchup-video",
    "recall",
    "reflect",
}

SPAWN_PATTERNS: list[re.Pattern[str]] = [
    re.compile(r"\bsubagent_type\b"),
    re.compile(r"\bspawn_agent\b"),
    re.compile(r"\brun_in_background\b"),
    re.compile(r"Pick each subagent's reasoning level", re.IGNORECASE),
    re.compile(r"\bspawn\b.{0,40}\bsubagent", re.IGNORECASE),
    re.compile(r"\bpstack-models\.md\b"),
]


def strip_block(text: str) -> str:
    cleaned = BLOCK_RE.sub("\n", text).rstrip("\n")
    return cleaned + "\n"


def should_patch(skill_name: str, base_text: str) -> str | None:
    if skill_name in SPECIAL_TEMPLATES:
        return SPECIAL_TEMPLATES[skill_name]
    if skill_name in EXPLICIT_SUBAGENT_SKILLS:
        return "t3-subagent-override.md"
    if skill_name in EXCLUDE_AUTO_DETECT or skill_name.startswith("principle-"):
        return None
    if any(pat.search(base_text) for pat in SPAWN_PATTERNS):
        return "t3-subagent-override.md"
    return None


def render_block(template_name: str, cache: dict[str, str]) -> str:
    if template_name not in cache:
        path = OVERLAY_DIR / template_name
        if not path.is_file():
            sys.exit(f"Missing template: {path}")
        cache[template_name] = path.read_text(encoding="utf-8").strip()
    return f"\n\n{START_MARK}\n{cache[template_name]}\n{END_MARK}\n"


def main() -> int:
    args = set(sys.argv[1:])
    check = "--check" in args
    strip_only = "--strip" in args

    if not SKILLS_DIR.is_dir() or not OVERLAY_DIR.is_dir():
        sys.exit("Run this script from the repository root.")

    template_cache: dict[str, str] = {}
    patched: list[tuple[str, str]] = []
    stale: list[pathlib.Path] = []

    for skill_md in sorted(SKILLS_DIR.glob("*/SKILL.md")):
        skill_name = skill_md.parent.name
        original = skill_md.read_text(encoding="utf-8")
        base = strip_block(original)

        if strip_only:
            desired = base
        else:
            template_name = should_patch(skill_name, base)
            if template_name is not None:
                patched.append((skill_name, template_name))
                desired = base.rstrip("\n") + render_block(template_name, template_cache)
            else:
                desired = base

        if desired != original:
            stale.append(skill_md)
            if not check:
                skill_md.write_text(desired, encoding="utf-8")

    for path in stale:
        action = "stale" if check else ("stripped" if strip_only else "updated")
        print(f"{action}: {path}")

    if not strip_only:
        names = ", ".join(name for name, _ in patched)
        print(f"Targeted {len(patched)} skills: {names}")
    print(f"{len(stale)} file(s) {'stale' if check else 'changed'}.")
    return 1 if check and stale else 0


if __name__ == "__main__":
    sys.exit(main())
