"""Regenerate the original (1,1) modulo-19 data without running archived code."""
from argparse import ArgumentParser
from ast import literal_eval
from functools import cache
from hashlib import sha256
from io import BytesIO
import json
from math import isqrt, prod
from pathlib import Path
import re
from zipfile import ZipFile


PINS = json.loads(Path(__file__).with_name("SOURCE-PINS.json").read_bytes())


def require(condition, label):
    if not condition:
        raise ValueError(label)


def digest(raw):
    return sha256(raw).hexdigest()


def pinned(raw, expected, label):
    require(digest(raw) == expected, f"{label}: SHA-256 mismatch")
    return raw


def member(raw, name):
    with ZipFile(BytesIO(raw)) as z:
        require(z.namelist().count(name) == 1, f"{name}: absent or ambiguous ZIP member")
        return z.read(name)


def raw_members(path):
    entry = PINS["raw"]
    raw = pinned(path.read_bytes(), entry["sha256"], path.name)
    return {name: pinned(member(raw, name), h, name) for name, h in entry["members"].items()}


def nested(root, path):
    for name in path:
        root = member(root, name)
    return root


def decoded_ancestry(path):
    entry = PINS["ancestry"]
    raw = pinned(path.read_bytes(), entry["sha256"], path.name)
    return {label: pinned(nested(raw, spec["path"]), spec["sha256"], label)
            for label, spec in entry["members"].items()}


def literal_direct(source, pattern):
    m = re.search(pattern, source.decode(), flags=re.MULTILINE)
    require(m is not None, f"absent pinned literal {pattern}")
    return tuple(map(int, m.groups()))


@cache
def cyclotomic3(n):
    # Independently evaluate 3^n - 1 = product of Phi_d(3), d | n.
    divisors = {d for i in range(1, isqrt(n) + 1) if n % i == 0 for d in (i, n // i)}
    value, remainder = divmod(3**n - 1, prod(cyclotomic3(d) for d in divisors if d < n))
    require(remainder == 0, "inexact cyclotomic division")
    return value


def gate_inputs(old, anchors):
    big_exp, g_exp = literal_direct(old["top_source"], r"^B, C = 3\*\*(\d+), 3\*\*(\d+)$")
    big_b, g = 3**big_exp, 3**g_exp
    norm_a, stock_full = (big_b - g) // 2, (big_b + g) // 2

    # Evaluate only the literal first anchor and check its archived commitment.
    f = json.loads(old["axes"])[0]
    az = int(f["a_hex"], 16)
    dz = f["q"] * 3**f["ell"] * prod(cyclotomic3(j) for j in f["J"])
    bz, rem_a = divmod(norm_a, az)
    tz, rem_d = divmod(stock_full, dz)
    require(rem_a == rem_d == 0, "anchor divisor mismatch")
    left, right = bz - 13 * az, tz - 13 * dz
    x, rem_x = divmod(3 * left + 2 * right, 26)
    y, rem_y = divmod(3 * right - 2 * left, 26)
    require(rem_x == rem_y == 0, "anchor coordinates are nonintegral")
    u_anchor = big_b + 2 * (x*x + y*y)
    require(digest(format(u_anchor, "x").encode()) == f["expected_U_hex_sha256"]
            and u_anchor % 2**32 == anchors[0], "first anchor commitment mismatch")
    sigma = 26 * (u_anchor - big_b)

    powers = [int(p, 16)**e for p, e in literal_eval(old["compact_stock"].decode())]
    n0 = stock_full // g
    require(len(powers) == 37 and prod(powers) == n0, "original stock product mismatch")
    h = powers[34] * powers[36]
    q, = literal_direct(old["mixed_source"], r"^q=(\d+)$")
    _, p3 = literal_direct(old["mixed_source"], r"^p2,p3=(\d+),(\d+)$")
    lo_e, hi_e = literal_direct(old["weighted_source"], r"^assert ez==\((\d+),\s*(\d+)\)$")
    return g, n0 // h, h, norm_a, sigma, q, p3, lo_e, hi_e


def list_text(values):
    return "[" + ", ".join(map(str, values)) + "]"


def old_gate_data(path, first, step):
    spec = PINS["previous_bundle"]
    blob = pinned(path.read_bytes(), spec["sha256"], path.name)
    native = member(blob, "NativeData.lean").decode()
    require(literal_direct(native.encode(), r"^def firstU : Nat := (\d+)$") == (first,)
            and literal_direct(native.encode(), r"^def stepU : Nat := (\d+)$") == (step,),
            "prior Lean row differs from pinned physical progression")
    raw_gates = re.search(r"^def expectedGates : List \(List Nat\) := (\[.*\])$",
                          native, re.MULTILINE)
    require(raw_gates is not None, "prior Lean gate list absent")
    gates = literal_eval(raw_gates[1])
    require(len(gates) == 5, "prior Lean gate list shape")
    kernel = member(blob, "RouteKernel.lean").decode()
    gate = kernel[kernel.index("namespace RouteKernel"):kernel.index("structure Route where")]
    gates_at = kernel[kernel.index("def gatesAt"):kernel.index("def routeAt")]
    expected_kernel = ("import Std\n\n"
                       "-- Gate and gatesAt copied verbatim from the prior route certificate.\n"
                       + gate + gates_at + "end RouteKernel\n")
    return gates[3], gates[4], expected_kernel


def source_text(path, index, public_inputs):
    spec = PINS[index]
    raw = pinned(path.read_bytes(), spec["sha256"], spec["name"])
    public_pin = f"{spec['pr']}  {spec['name']}  {spec['sha256']}".encode()
    require(public_pin in public_inputs.splitlines(), f"absent upstream pin for {spec['name']}")
    return raw


def main():
    parser = ArgumentParser(description=__doc__)
    for arg in ("raw", "ancestry", "native_verifier", "phase10_wrapper", "previous_bundle"):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    raw, old = raw_members(args.raw), decoded_ancestry(args.ancestry)
    public_inputs = raw["PUBLIC_INPUTS.txt"]
    require(PINS["ancestry"]["sha256"].encode() in public_inputs, "missing ancestral archive pin")
    proof = source_text(args.native_verifier, "native_verifier", public_inputs)
    wrapper = source_text(args.phase10_wrapper, "phase10_wrapper", public_inputs)
    require(PINS["native_verifier"]["sha256"].encode() in wrapper
            and b'body.replace("PHASE=12\\n","PHASE=10\\n")' in wrapper,
            "phase 10 wrapper does not inherit the pinned verifier")
    rank = json.loads(raw["rank.json"])
    plan = json.loads(raw["evidence/main_plan.json"])
    rows = [row for row in rank["windows"] if row["key"] == [1, 1]]
    require(rank["phase"] == plan["phase"] == 10 and len(rows) == 1
            and rows == plan["whole_windows"]
            and plan["rank_sha256"] == digest(raw["rank.json"]), "wrong original rank row")
    row = rows[0]
    first, step, size = row["native"]
    g, n, h, a, sigma, q, p3, low, high = gate_inputs(old, rank["anchors"])
    f = q*p3
    original_f, = literal_direct(proof, r"^assert \(F,B,lo_s,hi_s\)==\((\d+),\d+,\d+,\d+\)$")
    require(f == original_f and row["physical"] == [(low+f-1)//f, high//f],
            "wrong physical multiplier or bounds")

    prior17, prior19, gate_kernel = old_gate_data(args.previous_bundle, first, step)
    require(Path(__file__).with_name("GateTable.lean").read_text() == gate_kernel,
            "GateTable.lean differs from the previous checker definitions")

    modulus = 19
    inv_f = pow(f, -1, modulus)
    squares = {t*t % modulus for t in range(modulus)}

    def physical_read(u):
        e = f*u
        inv_e = pow(e, -1, modulus)
        t = (g*n*inv_e - 13*h*e) % modulus
        return inv_e, t, (sigma-t*t) % modulus, (sigma+52*a-t*t) % modulus

    previous_crosscheck = [u for u in range(1, modulus)
                           if all(r in squares for r in physical_read(u)[2:])]
    require(previous_crosscheck == prior19, "direct physical residues differ from prior gate")
    controls = []
    for index, expected in [(11, True), (0, False)]:
        require(0 <= index < size, "control is outside the original row")
        u = first + step*index
        inv_e, t, left, right = physical_read(u)
        require(((left in squares) and (right in squares)) == expected,
                "original control has changed gate result")
        controls.append((index, u % modulus, inv_e, t, left, right))

    print("-- Generated by extract_gate19.py; see SOURCE-PINS.json.\nimport GateTable\n")
    print("namespace D13Gate19\nopen RouteKernel\n")
    for name, value in [("nativeF", f), ("firstU", first), ("stepU", step),
                        ("rawG", g % modulus), ("rawN", n % modulus),
                        ("rawH", h % modulus), ("rawSigma", sigma % modulus),
                        ("rawA", a % modulus), ("inverseF19", inv_f)]:
        print(f"def {name} : Nat := {value}")
    coeffs = [modulus, g*n*inv_f % modulus, 13*h*f % modulus,
              sigma % modulus, (sigma+52*a) % modulus]
    print("def gate19 : Gate := ⟨" + ", ".join(map(str, coeffs)) + ",")
    print("  " + list_text(pow(u, -1, modulus) for u in range(1, modulus)) + "⟩")
    print("def previousResidues17 : List Nat := " + list_text(prior17))
    print("def previousResidues19 : List Nat := " + list_text(prior19))
    print("\n-- index, reduced u, inverse of physical e, reduced height, and both reduced square reads.")
    print("def nativeControls : List (Nat × Nat × Nat × Nat × Nat × Nat) :=")
    print("  " + list_text(controls))
    print("\nend D13Gate19")


if __name__ == "__main__":
    main()
