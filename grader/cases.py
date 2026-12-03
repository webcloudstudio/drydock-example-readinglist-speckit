"""ReadingList_speckit cases: SQLite reading list and the R01 status filter. Hand-authored.

Every case uses a private store through DATABASE_PATH; the published store is touched only by
persist.py. Expected bytes are fixed here and never admitted as build input.
"""

from harness import PRESERVE

ENTRY = "readinglist.py"


def _store(o, name):
    root = o.scratch(name)
    return root, {"DATABASE_PATH": str(root / "store" / "app.db")}


def baseline(o):
    root, env = _store(o, "baseline")

    def expect(case, args, code, stdout):
        o.expect(case, args, cwd=root, env=env, code=code, stdout=stdout)

    expect("B01", ["list"], 0, b"")
    expect("B02", ["add", "Dune"], 0, b"1\n")
    expect("B03", ["add", "  Emma  "], 0, b"2\n")
    expect("B04", ["read", "2"], 0, b"")
    expect("B05", ["list"], 0, b"1\tunread\tDune\n2\tread\tEmma\n")
    expect("B06", ["read", "9"], 4, b"")
    expect("B07", ["add", "   "], 3, b"")
    expect("B08", [], 2, b"")
    expect("B09", ["add", "Café ☕"], 0, b"3\n")
    expect("B10", ["list"], 0,
           b"1\tunread\tDune\n2\tread\tEmma\n3\tunread\tCaf\xc3\xa9 \xe2\x98\x95\n")


def delta(o):
    root, env = _store(o, "delta")
    if not o.listing:
        for args in (["add", "A"], ["add", "B"], ["add", "C"], ["read", "2"]):
            o.run(args, cwd=root, env=env)
    o.expect("D01", ["list", "--status", "read"], cwd=root, env=env, code=0,
             stdout=b"2\tread\tB\n")
    o.expect("D02", ["list", "--status", "unread"], cwd=root, env=env, code=0,
             stdout=b"1\tunread\tA\n3\tunread\tC\n")
    unread_root, unread_env = _store(o, "all-unread")
    if not o.listing:
        o.run(["add", "Only"], cwd=unread_root, env=unread_env)
    o.expect("D03", ["list", "--status", "read"], cwd=unread_root, env=unread_env, code=0,
             stdout=b"")
    o.expect("D04", ["list"], cwd=root, env=env, code=0,
             stdout=b"1\tunread\tA\n2\tread\tB\n3\tunread\tC\n", kind=PRESERVE)
    o.expect("D05", ["list", "--status", "done"], cwd=root, env=env, code=2, stdout=b"",
             kind=PRESERVE)
