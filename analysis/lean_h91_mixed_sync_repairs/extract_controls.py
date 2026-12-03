#!/usr/bin/env python3
"""Extract five pinned controls and check only their three named Pell rows."""
import ast
import re
import sys
from hashlib import sha256
from pathlib import Path

PINS = {
    "ROOT_REPLAY.txt": "107c75dafb6824cfa2c4b7564f17bab569aef2371797d982990431963712f63a",
    "h91_compressed_odd_shell_union.py": "182d19ab7522036746fcbd3991986e6860d446158d550cdb5ed2f525e881cfa2",
}
LABELS = {
    "high restores": "highRestores",
    "unsynced veto survives": "unsyncedVeto",
    "common low odd veto": "commonLow",
    "third layer restores": "thirdLayer",
    "joint high repair": "jointHigh",
}


def pinned(root, name):
    payload = (root / name).read_bytes()
    if sha256(payload).hexdigest() != PINS[name]:
        raise ValueError(f"wrong pinned input: {name}")
    return payload.decode("ascii")


def pell_functions(root):
    name = "h91_compressed_odd_shell_union.py"
    nodes = ast.parse(pinned(root, name)).body
    selected = []
    for node in nodes:
        if isinstance(node, ast.FunctionDef) and node.name in {"mul", "pell", "W", "literal_w", "exact_depth"}:
            selected.append(node)
        if isinstance(node, ast.Assign) and any(getattr(t, "id", "") in {"R", "M", "B"} for t in node.targets):
            selected.append(node)
    env = {}
    exec(compile(ast.Module(body=selected, type_ignores=[]), name, "exec"), env)
    return env


def period(env, p):
    origin = env["pell"](2 * env["R"], p)
    jump = env["pell"](2 * env["M"], p)
    state = origin
    for n in range(1, p + 2):
        state = env["mul"](state, jump, p)
        if state == origin:
            return n
    raise ValueError(f"no period for {p}")


def emit(root):
    log = pinned(root, "ROOT_REPLAY.txt")
    header, *records = log.splitlines()
    match = re.fullmatch(r"width (\d+) exact synchronized depths (\{.*\})", header)
    if match is None:
        raise ValueError("missing synchronized width")
    width = int(match[1])
    caps = ast.literal_eval(match[2])
    env = pell_functions(root)
    periods = {p: period(env, p) for p in caps}
    for p, cap in caps.items():
        for depth in range(1, cap + 2):
            clock = periods[p] * p**(depth - 1)
            if env["pell"](2 * env["M"] * clock, p**depth) != (1, 0):
                raise ValueError(f"failed Pell period check for {p} at depth {depth}")
            if (width % clock == 0) != (depth <= cap):
                raise ValueError(f"wrong width divisibility for {p} at depth {depth}")

    print("-- Generated from frozen #3126 ROOT_REPLAY.txt and Pell definitions.")
    print("namespace MixedSync.NativeData\n")
    print(f"def width : Int := {width}")
    print("def clocks : List (Nat × Nat × Int) := [" +
          ", ".join(f"({p},{cap},{periods[p]})" for p, cap in caps.items()) + "]\n")
    print("structure Control where")
    print("  out : Int\n  enter : Int")
    print("  outgoing : List (Nat × Nat × Nat)\n  incoming : List (Nat × Nat × Nat)")
    print("  expected : Int\n")
    if len(records) != len(LABELS) + 1:
        raise ValueError("unexpected native transcript shape")
    for row, (name, lean_name) in zip(records[:-1], LABELS.items()):
        parts = re.fullmatch(re.escape(name) + r" outgoing (\d+) incoming (\d+) (.*)", row)
        if parts is None:
            raise ValueError(f"missing {name} row")
        out, enter = map(int, parts.groups()[:2])
        if enter - out != width:
            raise ValueError("incorrect width in native endpoint pair")
        marks_out, marks_in, ledger, _ = ast.literal_eval(
            "[" + re.sub(r"\) \(", "), (", parts[3]) + "]")
        for k, marks in ((out, marks_out), (enter, marks_in)):
            checked = []
            for p in sorted(set(caps) | {4519}):
                depth, digit = env["exact_depth"](p, k, 0)
                if depth:
                    checked.append((p, depth, digit))
            if tuple(checked) != marks:
                raise ValueError(f"wrong selected Pell rows at {k}")
        print(f"def {lean_name} : Control := "
              f"⟨{out}, {enter}, {list(marks_out)}, {list(marks_in)}, {ledger[-1]}⟩")
    print("\nend MixedSync.NativeData")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: extract_controls.py PINNED_3126_DIRECTORY")
    emit(Path(sys.argv[1]))
