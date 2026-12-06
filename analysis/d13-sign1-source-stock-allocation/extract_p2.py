#!/usr/bin/env python3
"""Extract the archived p2 certificate inputs and regenerate binary power data."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
import re
import sys

CAPS_SHA = "0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957"
MIXED_SHA = "233f99a625f591e7f742f6304b6245c0c87a4733733f77f13960cabc82f215b6"
CHAIN = ("D13_fixed_U_mixed_p2p3_low_complete.zip", "D13_fixed_U_interpolated_phases.zip",
         "D13_fixed_U_mixed_and_phase49.zip", "verify_mixed_and_phase49.py")


def verify(data, digest):
    if sha256(data).hexdigest() != digest:
        raise ValueError("pinned source digest mismatch")
    return data


def power_row(name, n, k):
    bits = ",".join("true" if b == "1" else "false" for b in f"{k:b}")
    print(f"def {name} : PowerRow := ⟨[{bits}], {pow(2,k,n)}⟩")


def main():
    data = verify(Path(sys.argv[1]).read_bytes(), CAPS_SHA)
    for member in CHAIN:
        with ZipFile(BytesIO(data)) as archive:
            if archive.namelist().count(member) != 1:
                raise ValueError(f"missing or duplicate pinned member: {member}")
            data = archive.read(member)
    source = verify(data, MIXED_SHA).decode()
    n = int(re.search(r"^p2,p3=(\d+),\d+$",source,re.MULTILINE)[1])
    q, r = map(int,re.search(r"^prove_prime\(p2,\((\d+),(\d+)\)\)$",source,re.MULTILINE).groups())
    if (n,q,r) != (18989666581892763852612577,14022781,7717664509):
        raise ValueError("archived p2 row mismatch")
    print("import BinaryCertificate\n\nnamespace D13StockSource\n\nopen PrimewiseOrder\n")
    for name, p, factors in [("aux233713",233713,(541,)), ("auxQ",q,(233713,)),
                              ("auxR",r,(5691493,)), ("nativeP2",n,(q,r))]:
        power_row(name+"Full",p,p-1)
        for index, factor in enumerate(factors,1):
            if (p-1) % factor:
                raise ValueError("inexact certificate exponent")
            power_row(name+f"Small{index}",p,(p-1)//factor)
        print()
    print("end D13StockSource")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: python3 extract_p2.py ORDER_CAPS.zip")
    main()
