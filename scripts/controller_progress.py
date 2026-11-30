#!/usr/bin/env python3
"""Credit only substantive literature-research changes as Kilo progress."""
from __future__ import annotations

import argparse
import re
import subprocess
from pathlib import PurePosixPath
from typing import Sequence

_TASK_CYCLE_RE = re.compile(r"^TASK_CYCLE_\\d+\\.md$")
_BACKUP_RE = re.compile(r"\\.bak(?:\\.|$)", re.IGNORECASE)


def is_meaningful_path(path: str) -> bool:
    """Exclude controller bookkeeping, workflow changes and task-cycle churn."""
    normalized = path.replace("\\\\", "/")
    if normalized == "LITERATURE_CRYPTO_HYPOTHESIS_RESEARCH_PROMPT.txt":
        return True
    parsed = PurePosixPath(normalized)
    if len(parsed.parts) != 2 or parsed.parts[0] != "research" or parsed.suffix.lower() != ".md":
        return False
    name = parsed.name
    if name in {"HANDOFF.md", "SEARCH_LOG.md.bak"}:
        return name == "SEARCH_LOG.md.bak" and False
    if _TASK_CYCLE_RE.fullmatch(name) or name == "HANDOFF.md" or _BACKUP_RE.search(name):
        return False
    return True


def changed_paths(base_sha: str, head_sha: str) -> list[str]:
    result = subprocess.run(
        ["git", "diff", "--name-only", f"{base_sha}..{head_sha}"],
        check=True,
        capture_output=True,
        text=True,
    )
    return [line.strip() for line in result.stdout.splitlines() if line.strip()]


def remote_matches(head_sha: str, verified_remote_sha: str | None) -> bool:
    return verified_remote_sha is None or head_sha == verified_remote_sha


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-sha", required=True)
    parser.add_argument("--head-sha", required=True)
    parser.add_argument("--verified-remote-sha")
    args = parser.parse_args(argv)

    if not remote_matches(args.head_sha, args.verified_remote_sha):
        return 1
    try:
        paths = changed_paths(args.base_sha, args.head_sha)
    except subprocess.CalledProcessError:
        return 1
    meaningful = [path for path in paths if is_meaningful_path(path)]
    if meaningful:
        print("Meaningful research changes: " + ", ".join(meaningful))
        return 0
    print("No substantive literature-research changes in this session.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
