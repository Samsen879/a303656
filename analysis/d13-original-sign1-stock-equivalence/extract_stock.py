"""Replay the pinned block split and two named archived controls, without native scanning."""

from argparse import ArgumentParser
from ast import literal_eval
from hashlib import sha256
from math import gcd, prod
from pathlib import Path
import json
import re
import sys


BASE = Path(__file__).resolve().parent
PINS = json.loads((BASE / "SOURCE-PINS.json").read_bytes())


def main(old, ancestry, verifier_path, row_path):
    sys.path.insert(0, str(old))
    from extract_anchor import captures, check_bytes, nested, require

    root = check_bytes(ancestry.read_bytes(), PINS["ancestry"]["sha256"], ancestry.name)
    inputs = {key: check_bytes(nested(root, item["path"]), item["sha256"], key)
              for key, item in PINS["ancestry"]["members"].items()}
    verifier = check_bytes(verifier_path.read_bytes(), PINS["native_verifier"]["sha256"],
                           verifier_path.name)
    require(b"assert R1*q*p2*p3==R" in verifier and b"gcd(e,R)==F*u" in verifier,
            "original stock or exact support line missing")
    raw = check_bytes(row_path.read_bytes(), PINS["row"]["sha256"], row_path.name)
    records = {name: check_bytes(nested(raw, [name]), h, name)
               for name, h in PINS["row"]["members"].items()}
    rank = json.loads(records["rank.json"])
    plan = json.loads(records["evidence/main_plan.json"])
    matches = [item for item in rank["windows"] if item["key"] == [1, 1]]
    require(rank["phase"] == plan["phase"] == 10 and len(matches) == 1
            and matches == plan["whole_windows"]
            and plan["rank_sha256"] == sha256(records["rank.json"]).hexdigest(),
            "original (1,1) row changed")

    def assigned(source, var):
        tag = re.search(rf"^{var}=(.+)$", source.decode(), re.MULTILINE)
        require(tag is not None, f"absent source literal: {var}")
        return literal_eval(tag[1])

    powers = [int(p, 16)**k for p, k in literal_eval(inputs["compact_stock"].decode())]
    require(len(powers) == 37, "invalid compact inventory")
    weighted = inputs["weighted_source"]
    orders = assigned(weighted, "orders")
    small = assigned(weighted, "small")
    extra = assigned(weighted, "extra")
    e_lower, upper = captures(weighted, r"^assert ez==\((\d+),\s*(\d+)\)$")
    require(tuple(orders) == (29, 30, 31, 32, 33, 35), "wrong original stock block labels")
    top = powers[28]
    known = prod(powers[:28]) * prod(extra)
    reduced = []
    for i in orders:
        value, r = divmod(powers[i], prod(small.get(i, ())))
        require(r == 0, f"inexact reduction of block {i}")
        reduced.append(value)

    mixed = inputs["mixed_source"]
    q, = captures(mixed, r"^q=(\d+)$")
    p2, p3 = captures(mixed, r"^p2,p3=(\d+),(\d+)$")
    f = q*p3
    block_product = prod(reduced)
    r1, rem = divmod(block_product, f*p2)
    mods = [block // gcd(block, f*p2) for block in reduced]
    require(rem == 0 and prod(mods) == r1 and gcd(r1, known*f*p2) == 1,
            "reduced stock relationship failed")
    H = powers[34]*powers[36]
    N, rem = divmod(prod(powers), H)
    require(rem == 0 and N == top*known*block_product and gcd(top*known, block_product) == 1,
            "original N decomposition failed")
    require(b"assert pr==f[28]>ez[1]" in inputs["prime_source"] and upper < top,
            "expected archived top-block certificate or upper relation missing")

    values = (old / "AnchorData.lean").read_text()
    for key, value in [("F", f), ("H", H), ("originalN", N), ("upper", upper)]:
        require(re.search(rf"^def {key} : Nat := {hex(value)}$", values, re.MULTILINE) is not None,
                f"native constants differ from original Gaussian anchor namespace: {key}")

    row = matches[0]
    first, step, size = row["native"]
    signed = 290568067681
    lo_u, hi_u = row["physical"]
    require([lo_u, hi_u] == [(e_lower+f-1)//f, upper//f] and step == 32*3**21
            and size > 0 and first-step < lo_u <= first <= first+step*(size-1) <= hi_u
            < first+step*size and f*first % step == signed and signed % 96 == 1,

            "native rank or signed exponent differs")

    control, = captures(mixed, r"^control_e=(\d+)$")
    repeated_control, = captures(inputs["mixed_caps"], r"^\s+e = (\d+)$")
    sign_one = PINS["sign1_control"]
    require(control == repeated_control and re.search(
        rb"\(" + str(sign_one).encode() + rb",305,\(1,-1\),", inputs["signed_source"]),
        "archived control identity differs")

    control_u, rem = divmod(control, f)
    require(rem == 0 and N % control == 0 and e_lower <= control <= upper and control % 96 == 17
            and gcd(control, known) == control_u > 1 and gcd(control, block_product) == f
            and gcd(control, top) == 1,
            "mixed signed control differs")
    require(N % sign_one == 0 and (N//sign_one) % 864 == 305
            and e_lower <= sign_one <= upper and sign_one % 96 == 1 and sign_one % f != 0,
            "saved sign-1 control differs")

    print("-- Exact original block data and saved controls, generated by extract_stock.py.")
    print("namespace D13Gaussian.Native\n")
    for name, value in [("topBlock",top), ("knownP",known), ("stockR",block_product), ("stockR1",r1)]:
        print(f"def {name} : Nat := {hex(value)}")
    print("def reducedBlocks : List Nat := [")
    print(",\n".join(f"  {hex(value)}" for value in mods))
    print("]")
    for name, value in [("p2",p2), ("eLower",e_lower), ("rowFirst",first), ("rowStep",step),
                        ("signedResidue",signed), ("controlE",control), ("controlU",control_u),
                        ("signOneE",sign_one)]:
        print(f"def {name} : Nat := {value}")
    print("\nend D13Gaussian.Native")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    for key in ("old", "ancestry", "verifier", "row"):
        parser.add_argument(key, type=Path)
    main(*vars(parser.parse_args()).values())
