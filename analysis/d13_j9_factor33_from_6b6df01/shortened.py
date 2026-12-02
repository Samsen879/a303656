#!/usr/bin/env python3
"""Replay the actual scalar seams and four index residues of clipped lane ends."""
from argparse import ArgumentParser
from json import loads
from math import gcd, prod
from pathlib import Path

from checkpoint import authenticate, canonical, digest, emit, need


def scalar(x, step, lo, hi, modulus):
    value = 1
    for start in range(lo, hi, 64):
        stop = min(start+64, hi)
        value = value*prod(x+step*i for i in range(start, stop)) % modulus
    return value


def side(x, step, terms, degree, modulus, result):
    groups, tail = divmod(terms, degree)
    spans = ([0, degree], [(groups-1)*degree, terms])
    expected = [dict(indices=[lo, hi], first=x+step*lo, last=x+step*(hi-1))
                for lo, hi in spans]
    proof = dict(terms=terms, groups=groups, tail=tail, first=x,
                 last=x+step*(terms-1), seams=expected)
    if result is not None:
        need((groups, tail) == (result["groups"], result["tail"]), "clipped engine shape differs")
        for seam in expected:
            first, last = seam["indices"]
            residue = scalar(x, step, first, last, modulus)
            seam["product_sha256"] = digest(format(residue,"x").encode())
        need(expected == result["seams"], "clipped scalar seam differs from execution")
        value = int(result["product_hex"], 16)
        need(0 <= value < modulus and gcd(value, modulus) == result["gcd"] == 1
             and result["product_sha256"] == digest(format(value,"x").encode()),
             "clipped product evidence differs")
        proof["product_sha256"] = result["product_sha256"]
    return proof


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("prior", "round24", "next32", "after3001", "last"):
        parser.add_argument("--"+name, type=Path, required=True)
    parser.add_argument("--receipts", type=Path, nargs="*", default=[])
    args = parser.parse_args()
    _, state = authenticate(args)
    modulus, domain, carry, plan = state[3], state[4], state[5], state[-1]
    lanes = {lane["x_mod17"]:lane for lane in domain["lanes"]}
    receipts={}
    for path in args.receipts:
        raw=path.read_bytes()
        row=loads(raw)
        i=row["tile"]
        need(i not in receipts and canonical(row)==raw, "duplicate or noncanonical receipt")
        receipts[i]=row
    result=[]
    cursors={int(r):entry["coverage"][0][1] for r,entry in carry["lanes"].items()}
    for s in plan["slots"]:
        i,r,n,d=s["tile"],s["x_mod17"],s["addresses"],s["degree"]
        lo,hi=s["indices"]
        lane=lanes[r]
        need(cursors[r]==lo and hi-lo==n and hi==min(lo+d*d,lane["count"]),
             "clipped plan changed a lane seam")
        cursors[r]=hi
        if n==d*d:
            continue
        x,step,z=s["first"],s["step"],s["last"]
        need(hi==lane["count"] and z==lane["last"], "clipped plan misses the real last factor")
        row=receipts.get(i)
        if row is not None:
            need(all(row[k]==v for k,v in s.items()), "clipped receipt identifies a different tile")
        primary=side(x,step,n,d,modulus,None if row is None else row["primary"])
        parts=[]
        for j in range(4):
            terms=len(range(j,n,4))
            need(j+4*(terms-1)<n<=j+4*terms, "bad clipped retile endpoint")
            recorded=None if row is None else row["quarters"][j]
            if recorded is not None:
                need(recorded["index_mod4"]==j and recorded["addresses"]==terms,
                     "wrong clipped class or its length")
            parts.append(dict(index_mod4=j, **side(x+j*step,4*step,terms,d//2,modulus,recorded)))
        need(sum(q["terms"] for q in parts)==n and max(q["last"] for q in parts)==z,
             "clipped retiles lose the final address")
        if row is not None:
            product=prod(int(q["product_hex"],16) for q in row["quarters"]) % modulus
            need(product==int(row["primary"]["product_hex"],16), "clipped products disagree")
        result.append(dict(tile=i,x_mod17=r,indices=[lo,hi],sealed=row is not None,
                           primary=primary,quarters=parts))
    gaps={r:[lo,lane["count"]] for r,lane in lanes.items()
          if (lo:=cursors[r])<lane["count"]}
    need(len(result)==7 and sum(s["addresses"] for s in plan["slots"])==2125093119
         and gaps=={14:[1275068416,1338978632]}, "wrong clipped plan scope")
    emit(dict(plan_sha256=digest(canonical(plan)),shortened_tiles=result,planned_gaps=gaps,
              planned_addresses=2125093119,
              sealed_shortened_tiles=sum(q["sealed"] for q in result)))


if __name__ == "__main__":
    main()
