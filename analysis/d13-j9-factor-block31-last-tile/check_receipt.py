#!/usr/bin/env python3
"""Verify the sealed j=9 shortened factor receipt without running an engine."""
from argparse import ArgumentParser
from math import gcd
from pathlib import Path
from runpy import run_path
from types import SimpleNamespace

RECEIPT = "c734c1d8e50eb1325b3dec8b597d819174a1e8a7e97365e6510f70289693461f"
m = SimpleNamespace(**run_path(str(Path(__file__).with_name("calibrate.py"))))


def check(args):
    args.degree = 16384
    w, window, lanes, modulus, choices, jobs = m.get_input(args)
    p = choices[31]
    prefix = jobs["full"][0]
    last_start, total = jobs["last"]
    covered = [[0, prefix]]
    if args.receipt:
        raw = args.receipt.read_bytes()
        m.require(m.digest(raw) == RECEIPT, "shortened receipt SHA mismatch")
        r = m.loads(raw)
        m.require(w.canonical(r) == raw, "noncanonical receipt")
        m.require(r["physical"] == list(window.physical) and r["phase"] == 9 and r["key"] == [1,17]
                  and r["projection_sha256"] == m.MASK and r["block_sha256"] == w.BLOCK31,
                  "receipt does not match original signed window or stock")
        m.require(r["indices"] == [last_start, total] and r["addresses"] == total-last_start
                  and r["degree"] == args.degree and r["step"] == p["step"]
                  and r["factor_first"] == p["first"]+last_start*p["step"]
                  and r["factor_last"] == p["last"], "incorrect shortened endpoint")
        size = r["addresses"]
        groups, tail = divmod(size, args.degree)
        m.require((r["groups"],r["tail"]) == (groups,tail) and 0 < tail < args.degree,
                  "incorrect final tail")
        product = int(r["product_hex"],16)
        m.require(0 <= product < modulus and gcd(product,modulus) == r["gcd"] == 1
                  and r["hits"] == [] and m.digest(r["product_hex"].encode()) == r["product_sha256"],
                  "product and unit gcd do not agree")
        intervals = [(0,args.degree),((groups-1)*args.degree,size)]
        m.require(len(r["seams"]) == 2, "missing scalar seam")
        for seam, (lo,hi) in zip(r["seams"], intervals):
            scalar = m.scalar_product(modulus,r["factor_first"],p["step"],lo,hi)
            m.require(seam["indices"] == [lo,hi]
                      and seam["first"] == r["factor_first"]+lo*p["step"]
                      and seam["last"] == r["factor_first"]+(hi-1)*p["step"]
                      and m.digest(format(scalar,"x").encode()) == seam["product_sha256"],
                      "independent scalar seam does not match")
        m.require(r["native_packed"] == m.native_cost(w,window,lanes), "packed clip count differs")
        covered.append([last_start,total])
    gaps = [[prefix,covered[-1][0] if len(covered)==2 else total]]
    m.require(all(lo < hi for lo,hi in gaps), "coverage claims exceed the verified parts")
    next_two = [[prefix+j*args.degree**2,prefix+(j+1)*args.degree**2] for j in range(2)]
    m.require(next_two[-1][1] <= gaps[0][1], "proposed tile overlaps a seal")
    print(w.canonical(dict(covered=covered,gaps=gaps,whole_branch_gcd=None,
                           native_window_status="unresolved",next_two=next_two)).decode(),end="")


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--predecessor",required=True,type=Path)
    parser.add_argument("--prior",required=True,type=lambda s:Path(s).resolve())
    parser.add_argument("--projection",required=True,type=Path)
    parser.add_argument("--stock-seal",required=True,type=Path)
    parser.add_argument("--receipt",type=Path)
    check(parser.parse_args())
