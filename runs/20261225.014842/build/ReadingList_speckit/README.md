<!-- drydock: generated README -->
# ReadingList_speckit

Reading List

## Setup and Running

**Before first run:**

- Confirm the repository has the expected remote with `git remote -v`; add `origin` if the startup guard requires it.
- Run `git status --short` and commit or intentionally stash local changes before deployment-oriented runs.

**Install dependencies:**

```bash
pip install -e .
```

## Verification

```bash
python -m pytest
```

## Next Steps

- Complete the first-run checks above.
- Run `python -m pytest` before making release or deployment changes.
