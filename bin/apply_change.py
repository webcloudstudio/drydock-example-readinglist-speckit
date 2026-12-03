"""Apply a kit change overlay to a run-local Spec Kit tree. Hand-authored.

    python apply_change.py R01 SPECKIT_ROOT

Copies every file under ``<kit>/changes/<ID>/`` to the same relative path under SPECKIT_ROOT.
Refuses a root inside this kit outside ``runs/`` (the published baseline tree is never edited)
and a root that is not a Spec Kit tree. Prints one ``sha256 before -> after path`` line per
file. Idempotent.
"""

from __future__ import annotations

import hashlib
import shutil
import sys
from pathlib import Path

KIT = Path(__file__).resolve().parents[1]


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16] if path.is_file() else "absent"


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    overlay = KIT / "changes" / argv[0]
    root = Path(argv[1]).resolve()
    if not overlay.is_dir():
        print(f"ERROR unknown change {argv[0]}: {overlay}", file=sys.stderr)
        return 2
    # A UAT run lives at <kit>/runs/<run>/ and binds its own copy there. Any other tree
    # inside the kit, the published baseline included, is refused.
    if root.is_relative_to(KIT) and not root.is_relative_to(KIT / "runs"):
        print(f"ERROR refusing to edit a tree inside the kit: {root}", file=sys.stderr)
        return 2
    if not (root / "specs").is_dir():
        print(f"ERROR not a Spec Kit tree (no specs/): {root}", file=sys.stderr)
        return 2
    for source in sorted(p for p in overlay.rglob("*") if p.is_file()):
        relative = source.relative_to(overlay)
        destination = root / relative
        before = digest(destination)
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)
        print(f"{before} -> {digest(destination)} {relative.as_posix()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
