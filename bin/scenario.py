"""Manifest assertions for a Spec Kit Refit phase. Hand-authored.

    python scenario.py scheduled NODE [NODE? ...]   pending work is exactly these nodes
    python scenario.py nothing-owed                 no node is pending

NODE is a Spec Kit node id (``<feature-slug>-us<N>``, ``<feature-slug>-foundation``,
``<feature-slug>`` or ``database``). A trailing ``?`` marks a node that may be scheduled.
Reads ``$UAT_TARGET_DIR/MANIFEST.md``, or ``--target-dir DIR`` when given first.
"""

from __future__ import annotations

import os
import re
import sys
from pathlib import Path


EXPECTED_STORIES = {
    "database",
    "001-reading-list-us1",
    "001-reading-list-us2",
    "001-reading-list-us3",
}


def pending(text: str) -> set[str]:
    states = {}
    for section in re.split(r"(?m)^## ", text)[1:]:
        if not section.startswith("story "):
            continue
        fields = dict(re.findall(r"(?m)^(id|state):[ \t]*([^\n]+)$", section))
        owner, state = fields.get("id", "").strip(), fields.get("state", "").strip()
        if owner in states or state not in {"pending", "closed/verified", "closed/implemented"}:
            raise ValueError(f"duplicate or incomplete story {owner!r}, state {state!r}")
        states[owner] = state
    if states.keys() != EXPECTED_STORIES:
        raise ValueError(f"missing {sorted(EXPECTED_STORIES - states.keys())}, "
                         f"unexpected {sorted(states.keys() - EXPECTED_STORIES)}")
    return {owner for owner, state in states.items() if state == "pending"}


def main(argv: list[str]) -> int:
    target = os.environ.get("UAT_TARGET_DIR", "")
    if argv[:1] == ["--target-dir"]:
        target, argv = argv[1], argv[2:]
    if not argv or argv[0] not in {"scheduled", "nothing-owed"} or not target:
        print(__doc__, file=sys.stderr)
        return 2
    manifest = Path(target) / "MANIFEST.md"
    if not manifest.is_file():
        print(f"FAIL: no Manifest at {manifest}", file=sys.stderr)
        return 1
    try:
        found = pending(manifest.read_text(encoding="utf-8"))
    except (ValueError, OSError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    if argv[0] == "nothing-owed":
        if found:
            print(f"FAIL: work is scheduled: {sorted(found)}", file=sys.stderr)
            return 1
        print("PASS nothing to build")
        return 0
    required = {item for item in argv[1:] if not item.endswith("?")}
    optional = {item[:-1] for item in argv[1:] if item.endswith("?")}
    missing, extra = required - found, found - required - optional
    if missing or extra:
        print(f"FAIL: missing {sorted(missing)}, unexpected {sorted(extra)}", file=sys.stderr)
        return 1
    print(f"PASS scheduled exactly {sorted(found)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
