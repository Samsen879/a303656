"""Read-only original D13 (1,1) provenance replay for the ordinary mod-17 gate."""

from argparse import ArgumentParser
from ast import literal_eval
from math import prod
from pathlib import Path
import json
import re

from extract_gate19 import (
    PINS, decoded_ancestry, digest, gate_inputs, list_text, literal_direct, member,
    old_gate_data, pinned, raw_members, require, source_text,
)


ROOT = Path(__file__).resolve().parent
COMPLETED_GATE19 = "640500f23392129885081dfbdae4bb8a6b940d0565e9012ef3b8ff7ce1321eca"


def assigned_literal(source, name):
    found = re.search(rf"^{name}=(.+)$", source.decode(), flags=re.MULTILINE)
    require(found is not None, f"missing literal: {name}")
    return literal_eval(found[1])


def original_stock(old, n, f):
    # The weighted ancestor removes the listed known factors from each indexed
    # block; the mixed verifier takes R to be the product of these six reductions.
    weighted = old["weighted_source"]
    orders = assigned_literal(weighted, "orders")
    small = assigned_literal(weighted, "small")
    extra = assigned_literal(weighted, "extra")
    require(b'R=prod(red.values())' in old["mixed_source"], "original stock format differs")
    powers = [int(p, 16)**e for p, e in literal_eval(old["compact_stock"].decode())]
    blocks = []
    for i in orders:
        block, rem = divmod(powers[i], prod(small.get(i, ())))
        require(rem == 0, f"inexact original block reduction at {i}")
        blocks.append(block)
    r = prod(blocks)
    known_product = prod(powers[:28])*prod(extra)
    require(n == powers[28]*known_product*r and r % f == 0, "original quotient split differs")
    return list(orders), blocks, r


def sign_root(h, sigma):
    m = 3**21
    square = (sigma-3**20)*pow((13*h)**2, -1, m) % m
    r = 1
    modulus = 3
    for _ in range(20):
        lifts = [r + digit*modulus for digit in range(3)
                 if ((r+digit*modulus)**2-square) % (3*modulus) == 0]
        require(len(lifts) == 1, "signed root does not lift uniquely")
        r = lifts[0]
        modulus *= 3
    require(modulus == m, "unexpected signed depth")
    signed = r + m*((1-r)*pow(m, -1, 32) % 32)
    require(signed % 96 == 1 and (r*r-square) % m == 0, "signed root verification failed")
    return m, signed, r, square


def main():
    parser = ArgumentParser(description=__doc__)
    for arg in ("raw", "ancestry", "native_verifier", "phase10_wrapper",
                "route_bundle", "gate19_bundle"):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()

    upstream = pinned(args.gate19_bundle.read_bytes(), COMPLETED_GATE19, args.gate19_bundle.name)
    for name in ("GateTable.lean", "Kernel.lean", "NativeData.lean", "Native.lean",
                 "SOURCE-PINS.json", "extract_gate19.py", "lean-toolchain"):
        require((ROOT/name).read_bytes() == member(upstream, name), f"mod-19 source differs: {name}")

    raw, old = raw_members(args.raw), decoded_ancestry(args.ancestry)
    public_inputs = raw["PUBLIC_INPUTS.txt"]
    require(PINS["ancestry"]["sha256"].encode() in public_inputs, "missing ancestral archive pin")
    proof = source_text(args.native_verifier, "native_verifier", public_inputs)
    wrapper = source_text(args.phase10_wrapper, "phase10_wrapper", public_inputs)
    require(PINS["native_verifier"]["sha256"].encode() in wrapper
            and rb'body.replace("PHASE=12\n","PHASE=10\n")' in wrapper,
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
    prior17, _, _ = old_gate_data(args.route_bundle, first, step)

    ids, blocks, r = original_stock(old, n, f)
    modulus = 17
    lift = modulus**3
    require(f % modulus == 1 and r % modulus != 0 and
            n % lift == (sigma+52*a) % lift == modulus**2,
            "wrong native valuation or stock support at 17")
    m, signed, root, square = sign_root(h, sigma)
    require(step == 32*m and f*first % step == signed, "wrong phase-1 exponent")

    squares = {i*i % modulus for i in range(modulus)}

    def control(u):
        e = f*u
        # This row has valuation zero in F. For unit u the original
        # inverse term is zero because N is 0 modulo 17. The zero row
        # retains the literal height/read data but rejects the denominator.
        t = ((g*n*pow(e, -1, modulus) if u % modulus else 0) - 13*h*e) % modulus
        left, right = (sigma-t*t) % modulus, (sigma+52*a-t*t) % modulus
        return t, left, right, u % modulus != 0 and left in squares and right in squares

    require([u for u in range(1, modulus) if control(u)[3]] == prior17,
            "independent physical reads differ from prior mod-17 gate")
    controls = []
    for x in [0, 2, 8, 11]:
        require(x < size, "control is outside the original row")
        u = first + step*x
        controls.append((x, u % modulus, *control(u)))
    require([entry[-1] for entry in controls] == [True, False, False, True],
            "native control decisions differ")

    print("-- Generated from the pinned original (1,1) inputs by extract_gate17.py.")
    print("import Native\n\nnamespace D13Gate17\nopen RouteKernel\n")
    print(f"def stockIds : List Nat := {list_text(ids)}")
    print(f"def stockBlockResidues17 : List Nat := {list_text(b%modulus for b in blocks)}")
    for name, value in [("stockResidue17", r % modulus), ("numeratorLift", n % lift),
                        ("rightLift", (sigma+52*a) % lift), ("rawH17", h % modulus),
                        ("rawSigma17", sigma % modulus)]:
        print(f"def {name} : Nat := {value}")
    fields = [modulus, g*n*pow(f,-1,modulus) % modulus, 13*h*f % modulus,
              sigma % modulus, (sigma+52*a) % modulus]
    print("def gate17 : Gate := ⟨" + ", ".join(map(str, fields))
          + ", " + list_text(pow(i,-1,modulus) for i in range(1, modulus)) + "⟩\n")
    print("def exponentModulus : Nat := 3^21")
    for name, value in [("signedExponent", signed), ("signedRoot", root), ("signedSquare", square),
                        ("phaseH", h % m), ("phaseSigma", sigma % m)]:
        print(f"def {name} : Nat := {value}")
    print("\n-- index, residue of u, height, both reads, and ordinary gate decision")
    print("def nativeControls17 : List (Nat × Nat × Nat × Nat × Nat × Bool) :=")
    print("  " + list_text(controls).replace("True", "true").replace("False", "false"))
    print("\nend D13Gate17")


if __name__ == "__main__":
    main()
