#!/usr/bin/env python3
"""R01 delta grader: python grader/delta.py [--against-baseline] APP_DIR"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cases import ENTRY, delta  # noqa: E402
from harness import main  # noqa: E402

raise SystemExit(main(delta, ENTRY, rejection_codes=(2,)))
