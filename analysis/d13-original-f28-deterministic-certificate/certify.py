"""Independent exact replay of the archived D13 f[28] elliptic certificate."""
from argparse import ArgumentParser
import ast
from copy import deepcopy
from hashlib import sha256
from io import BytesIO
import json
from math import gcd, isqrt
from pathlib import Path
from zipfile import ZipFile


HERE = Path(__file__).resolve().parent
PINS = json.loads((HERE / "SOURCE-PINS.json").read_bytes())
TOP_HEX = "1b989d2e3831d7c133e7481f0d205e8e3ecf50e5da8f20c794558ff71c93e41cfbaf0ff3f13b50ce1"
TOP = int(TOP_HEX, 16)
LEAF = 201233


def require(condition, message):
    if not condition:
        raise ValueError(message)


def pinned(raw, expected, label):
    require(sha256(raw).hexdigest() == expected, f"SHA-256 mismatch: {label}")
    return raw


def member(raw, path):
    for name in path:
        with ZipFile(BytesIO(raw)) as archive:
            require(archive.namelist().count(name) == 1, f"ambiguous archive member: {name}")
            raw = archive.read(name)
    return raw


def archived(ancestry):
    spec = PINS["ancestry"]
    raw = pinned(ancestry.read_bytes(), spec["sha256"], ancestry.name)
    spec = spec["members"]
    stock = pinned(member(raw, spec["compact_stock"]["path"]),
                   spec["compact_stock"]["sha256"], "compact stock")
    literal = ast.literal_eval(stock.decode())
    require(len(literal) == 37 and literal[28] == (TOP_HEX, 1),
            "block 28 or its multiplicity changed")
    script = pinned(member(raw, spec["prime_source"]["path"]),
                    spec["prime_source"]["sha256"], "elliptic certificate source")
    module = ast.parse(script)
    calls = [node.value for node in module.body if isinstance(node, ast.Assign)
             and any(isinstance(t, ast.Name) and t.id == "chain" for t in node.targets)]
    require(len(calls) == 1, "ambiguous certificate assignment")
    call = calls[0]
    require(isinstance(call, ast.Call) and isinstance(call.func, ast.Attribute)
            and isinstance(call.func.value, ast.Name) and call.func.value.id == "json"
            and call.func.attr == "loads" and len(call.args) == 1 and not call.keywords,
            "expected JSON literal in pinned source")
    return json.loads(ast.literal_eval(call.args[0]))


def point_add(n, a, p, q, record=None):
    if p is None:
        return q
    if q is None:
        return p
    x, y = p
    u, v = q
    if x == u:
        if (y+v) % n == 0:
            return None
        require(y == v, "equal-abscissa points are neither equal nor opposite")
        num, den = 3*x*x+a, 2*y
    else:
        num, den = v-y, u-x
    require(gcd(den, n) == 1, "nonunit chord/tangent denominator")
    inv = pow(den, -1, n)
    require(den*inv % n == 1, "invalid modular inverse")
    if record is not None:
        record.append(inv)
    slope = num*inv % n
    z = (slope*slope-x-u) % n
    return z, (slope*(x-z)-y) % n


def scalar_mul(n, a, scalar, point):
    # Right-to-left scalar multiplication. Lean uses a different recurrence.
    acc = None
    while scalar:
        if scalar & 1:
            acc = point_add(n, a, acc, point)
        scalar >>= 1
        if scalar:
            point = point_add(n, a, point, point)
    return acc


def fourth_root_upper(n):
    floor = isqrt(isqrt(n))
    return floor + (floor**4 < n)


def check_step(row):
    require(isinstance(row, list) and len(row) == 6
            and all(type(k) is int for k in row), "invalid certificate row schema")
    n, a, b, x, y, q = row
    require(1 < q < n and gcd(n, 6) == 1, "invalid modulus or order")
    bound = fourth_root_upper(n)
    require(n <= bound**4 and (bound+1)**2 < q, "Hasse size bound failed")
    require(gcd(4*a**3+27*b*b, n) == 1, "singular reduction")
    require(0 <= x < n and 0 <= y < n and (y*y-x**3-a*x-b) % n == 0,
            "invalid affine point")
    require(scalar_mul(n, a, q, (x,y)) is None, "scalar did not reach infinity")


def verify(rows):
    require(isinstance(rows, list) and len(rows) == 11, "expected 11 archived rows")
    wanted = TOP
    for row in rows:
        check_step(row)
        require(row[0] == wanted, "broken prime-order chain")
        wanted = row[-1]
    require(wanted == LEAF and LEAF > 1
            and all(LEAF % divisor for divisor in range(2, isqrt(LEAF)+1)),
            "terminal trial division failed")


def mutation(rows):
    candidate = deepcopy(rows)
    row = candidate[0]
    n, a, b, x, _, _ = row
    # Preserve the original point equation while changing its curve.
    row[1], row[2] = (a+1) % n, (b-x) % n
    try:
        verify(candidate)
    except ValueError as error:
        return str(error)
    raise ValueError("curve-preserving mutation was accepted")


def lean_data(rows):
    print("-- Generated from the exact archived f[28] chain by certify.py.")
    print("import CertKernel\n\nnamespace D13TopCert\n")
    print(f"def top : Nat := {TOP}")
    print(f"def leaf : Nat := {LEAF}")
    print("def rows : List Row := [")
    print(",\n".join("  ⟨" + ", ".join(map(str, [*row, fourth_root_upper(row[0])])) + "⟩"
                    for row in rows))
    print("]\n\nend D13TopCert")


def lean_inverses(rows):
    print("-- Derived inverse witnesses. Every witness is checked in Lean.")
    print("import CertData\n\nset_option maxRecDepth 8000\nset_option maxHeartbeats 2500000\n\nnamespace D13TopCert\n")
    print("noncomputable def inverseRows : List (List Nat) := [")
    lines = []
    for n, a, _, x, y, q in rows:
        inverses = []
        point = (x, y)

        def product(k):
            if not k:
                return None
            half = product(k // 2)
            twice = point_add(n, a, half, half, inverses)
            return point_add(n, a, twice, point, inverses) if k & 1 else twice

        require(product(q) is None, "inverse transcript does not reach infinity")
        chunks = ["[" + ", ".join(map(str, inverses[i:i+8])) + "]"
                  for i in range(0, len(inverses), 8)]
        lines.append("  (List.flatten [\n    " + ",\n    ".join(chunks) + "\n  ])")
    print(",\n".join(lines))
    print("]\n\nend D13TopCert")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--ancestry", type=Path)
    parser.add_argument("--emit", choices=("json", "lean", "inverses"))
    args = parser.parse_args()
    rows = archived(args.ancestry) if args.ancestry else json.loads((HERE / "chain.json").read_bytes())
    verify(rows)
    rejected = mutation(rows)
    if args.emit == "json":
        print(json.dumps(rows, separators=(",", ":")))
    elif args.emit == "lean":
        lean_data(rows)
    elif args.emit == "inverses":
        lean_inverses(rows)
    else:
        bits = [row[0].bit_length() for row in rows] + [LEAF.bit_length()]
        print(f"f[28] = {TOP}")
        print(f"Verified {len(rows)} elliptic rows and trial division at {LEAF}. Chain bits {bits}.")
        print(f"Curve-preserving mutation rejected: {rejected}.")


if __name__ == "__main__":
    main()
