"""Authoring self-test for this kit's graders, controls and change overlay. Hand-authored.

    python grader/selftest.py        exit 0 only when every check passes

Runs every grader from a temporary working directory against the controls under
``grader/controls/`` (never admitted as build input), proves an absent application is an
error rather than a pass, maps every README case ID to an executable assertion, applies the R01
overlay to a temporary copy of the Spec Kit tree, and confirms the kit's own files are
unchanged afterwards. Uses no model, network or Drydock workspace.
"""

from __future__ import annotations

import hashlib
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
KIT = HERE.parent
CONTROLS = HERE / "controls"
failures: list[str] = []


def tree_digest(root: Path) -> str:
    digest = hashlib.sha256()
    for path in sorted(p for p in root.rglob("*") if p.is_file() and "__pycache__" not in p.parts):
        digest.update(path.relative_to(root).as_posix().encode())
        digest.update(path.read_bytes())
    return digest.hexdigest()


def run(script: str, *args, cwd: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(HERE / script), *map(str, args)],
        capture_output=True, text=True, cwd=cwd,
    )


def check(name: str, ok: bool, detail: str = "") -> None:
    print(f"{'PASS' if ok else 'FAIL'} {name}{'' if ok else ': ' + detail}")
    if not ok:
        failures.append(name)


def expect_exit(name: str, script: str, args: list, code: int, cwd: Path) -> None:
    result = run(script, *args, cwd=cwd)
    check(name, result.returncode == code,
          f"exit {result.returncode}, want {code}\n{result.stdout[-1500:]}{result.stderr[-500:]}")


def readme_ids() -> set[str]:
    text = (KIT / "README.md").read_text(encoding="utf-8")
    return set(re.findall(r"(?m)^\|\s*([BDP]\d{2})\s*\|", text))


def main() -> int:
    before = tree_digest(KIT)
    with tempfile.TemporaryDirectory(prefix="ddk-selftest-") as temp:
        work = Path(temp)
        empty = work / "empty-app"
        empty.mkdir()
        base, revised, regressed = (CONTROLS / n for n in ("baseline", "revised", "regressed"))
        expect_exit("S01 baseline grader passes baseline control", "baseline.py", [base], 0, work)
        expect_exit("S02 baseline control rejects delta for intended reason", "delta.py",
                    ["--against-baseline", base], 0, work)
        expect_exit("S03 delta grader fails baseline control", "delta.py", [base], 1, work)
        expect_exit("S04 baseline grader passes revised control", "baseline.py", [revised], 0, work)
        expect_exit("S05 delta grader passes revised control", "delta.py", [revised], 0, work)
        expect_exit("S06 baseline grader fails regressed control", "baseline.py", [regressed], 1,
                    work)
        expect_exit("S07 revised control is not mistaken for baseline", "delta.py",
                    ["--against-baseline", revised], 1, work)
        for script in ("baseline.py", "delta.py"):
            expect_exit(f"S08 {script} absent application is an error", script, [empty], 2, work)
        expect_exit("S08 against-baseline absent application is an error", "delta.py",
                    ["--against-baseline", empty], 2, work)

        listed = set()
        for script in ("baseline.py", "delta.py", "persist.py"):
            if (HERE / script).is_file():
                listed |= set(run(script, "--list", cwd=work).stdout.split())
        documented = readme_ids()
        check("S09 README case IDs map to executable assertions", listed == documented and listed,
              f"README only {sorted(documented - listed)}, grader only {sorted(listed - documented)}")

        if (HERE / "persist.py").is_file():
            sys.path.insert(0, str(HERE))
            import persist

            for name, ok, detail in persist.selftest(work):
                check(name, ok, detail)

        copy = work / "speckit"
        shutil.copytree(KIT / "speckit", copy)
        changed = subprocess.run(
            [sys.executable, str(KIT / "bin/apply_change.py"), "R01", str(copy)],
            capture_output=True, text=True, cwd=work,
        )
        overlay = [p.relative_to(KIT / "changes/R01") for p in (KIT / "changes/R01").rglob("*")
                   if p.is_file()]
        check("S10 R01 overlay applies to a run-local copy",
              changed.returncode == 0 and overlay and all(
                  (copy / p).read_bytes() == (KIT / "changes/R01" / p).read_bytes()
                  for p in overlay),
              changed.stderr)
        refused = subprocess.run(
            [sys.executable, str(KIT / "bin/apply_change.py"), "R01", str(KIT / "speckit")],
            capture_output=True, text=True, cwd=work,
        )
        check("S11 R01 overlay refuses the kit's own tree", refused.returncode == 2,
              refused.stdout + refused.stderr)

        try:
            sys.path.insert(0, str(KIT.parents[1] / "src"))
            from drydock import speckit
        except ImportError:
            print("SKIP S12 Spec Kit admission (drydock not importable)")
        else:
            for label, root in (("baseline", KIT / "speckit"), ("R01", copy)):
                try:
                    tree = speckit.admit(root)
                    stories = sum(len(f.stories) for f in tree.features)
                    marked = [c for f in tree.features for c in f.clarifications]
                    check(f"S12 {label} tree admits with stories and no clarification markers",
                          stories > 0 and not marked and not tree.governing_clarifications,
                          f"stories={stories} clarifications={marked}")
                except Exception as exc:  # noqa: BLE001 - report any admission failure
                    check(f"S12 {label} tree admits", False, repr(exc))
    check("S13 kit files unchanged by the self-test", tree_digest(KIT) == before)
    print(f"selftest: {len(failures)} failed")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
