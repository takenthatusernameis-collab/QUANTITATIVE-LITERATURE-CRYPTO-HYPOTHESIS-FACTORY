#!/usr/bin/env python3
"""Fail-closed activation gate for the literature-only Kilo worker."""
from __future__ import annotations

import argparse
import re
from pathlib import Path

_ACTIVE_RE = re.compile(r"(?im)^\s*Project status:\s*ACTIVE\s*$")
_CLOSED_RE = re.compile(r"(?im)^\s*Project status:\s*CLOSED(?:\s*/\s*STANDBY)?\s*$")
_LEGACY_CLOSED_RE = re.compile(r"(?i)Project remains CLOSED\s*/\s*STANDBY")


def is_research_active(handoff_text: str) -> bool:
    """Only an explicit ACTIVE marker enables research; ambiguous state is closed."""
    if _CLOSED_RE.search(handoff_text) or _LEGACY_CLOSED_RE.search(handoff_text):
        return False
    return bool(_ACTIVE_RE.search(handoff_text))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--handoff", type=Path, default=Path("research/HANDOFF.md"))
    parser.add_argument("--github-output", type=Path)
    args = parser.parse_args()

    try:
        handoff_text = args.handoff.read_text(encoding="utf-8")
    except OSError as exc:
        active = False
        reason = f"activation state unavailable ({type(exc).__name__}); failing closed"
    else:
        active = is_research_active(handoff_text)
        reason = "explicit ACTIVE marker found" if active else "no explicit ACTIVE marker; worker disabled"

    value = "true" if active else "false"
    if args.github_output:
        with args.github_output.open("a", encoding="utf-8") as handle:
            handle.write(f"active={value}\n")
            handle.write(f"reason={reason}\n")
    print(f"research_active={value}: {reason}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
