#!/usr/bin/env python3
"""Independently check the scoped archival inputs used by CandidateSector."""
from ast import literal_eval
from hashlib import sha256
from io import BytesIO
from math import gcd, prod
from pathlib import Path
import re
import sys
from zipfile import ZipFile

CAPS_SHA = "0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957"
MIXED_PROOF_SHA = "7c680d14767288dd7883d4fcb0405cceac367447c5290a95e0785f9995f2b46a"
MIXED_CODE_SHA = "233f99a625f591e7f742f6304b6245c0c87a4733733f77f13960cabc82f215b6"
STOCK_SHA = "5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6"
MIXED = ("D13_fixed_U_mixed_p2p3_low_complete.zip", "D13_fixed_U_interpolated_phases.zip",
         "D13_fixed_U_mixed_and_phase49.zip")
COMPACT = ("D13_fixed_U_residual_classes.zip", "D13_fixed_U_inverse_square_axis.zip",
           "D13_fixed_U_signed_height_phase.zip", "D13_fixed_U_weighted_complement.zip",
           "D13_fixed_U_192bit_order_factors.zip", "D13_fixed_U_primitive_divisor_gap.zip",
           "D13_fixed_U_common_order_bridge.zip", "D13_fixed_U_linked_slopes_13adic.zip",
           "compact_stock.txt")


def insist(flag, message):
    if not flag:
        raise ValueError(message)


def pinned(data, pin):
    insist(sha256(data).hexdigest() == pin, f"archive SHA-256 mismatch against {pin}")
    return data


def nested(data, names):
    for name in names:
        with ZipFile(BytesIO(data)) as z:
            insist(z.namelist().count(name) == 1,f"missing or duplicate archive member {name}")
            data = z.read(name)
    return data


def constants(path):
    text = path.read_text()
    return {key: int(value,0) for key, value in
            re.findall(r"^def (\w+) : Nat := (0x[0-9a-f]+|[0-9]+)$",text,re.MULTILINE)}


def main(archive, stage):
    root = pinned(archive.read_bytes(), CAPS_SHA)
    mixed = nested(root,MIXED)
    proof = pinned(nested(mixed,("PROOF.md",)),MIXED_PROOF_SHA)
    insist(b"where blocks 34 and 36 are absent from k" in proof,
           "exact archived source sector missing")
    code = pinned(nested(mixed,("verify_mixed_and_phase49.py",)),MIXED_CODE_SHA).decode()
    words = literal_eval(pinned(nested(mixed,COMPACT),STOCK_SHA).decode())
    powers = [int(base,16)**exponent for base,exponent in words]
    h = powers[34]*powers[36]
    n, rem = divmod(prod(powers),h)
    a = constants(stage/"AnchorData.lean")
    row = constants(stage/"StockData.lean")
    insist(rem == 0 and a["H"] == h and a["originalN"] == n, "complementary stock mismatch")
    c = 3**22610
    insist(a["C"] == c and a["S"] == h*c*n and gcd(h,c*n) == 1,
           "archived axis allocation identity failed")
    insist(a["d"]*a["t"] == a["S"] and a["d"] % h and gcd(a["t"],h) != 1,
           "saved anchor must fail sector")
    q = int(re.search(r"^q=(\d+)$",code,re.MULTILINE)[1])
    p3 = int(re.search(r"^p2,p3=\d+,(\d+)$",code,re.MULTILINE)[1])
    scale = q*p3
    j = 10
    ternary = 3**(2*j+1)
    sigma = 26*(a["U"]-a["B"])
    target = (sigma-3**(2*j))*pow((13*h)**2,-1,ternary)%ternary
    r, step = 1,3
    for _ in range(2*j):
        insist((r*r-target)%step == 0,"invalid archived simple-root lift")
        digit = ((target-r*r)//step*pow(2*r,-1,3)) % 3
        r += step*digit
        step *= 3
    residue = r+step*((1-r)*pow(step,-1,32)%32)
    first, stride = row["rowFirst"], row["rowStep"]
    insist(step == ternary and (r*r-target)%step == 0 and residue%96 == 1 and
           stride == 32*step and residue == row["signedResidue"] and scale == a["F"] and
           gcd(scale,stride) == 1, "archived full sign-1 residue mismatch")
    insist(scale*(first-stride) < row["eLower"] <= scale*first <= a["upper"]
           and scale*first % stride == residue, "closed source endpoints changed")
    print(f"Archived H=f[34]*f[36], signed (j,sign)=({j},1), residue={residue}, step={stride}")
    print("Original saved anchor is outside the complementary sector despite the exact axis product")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: python3 audit_archives.py ORDER_CAPS.zip STAGED_LEAN_DIRECTORY")
    main(*map(Path,sys.argv[1:]))
