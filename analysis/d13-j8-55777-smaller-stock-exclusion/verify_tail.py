#!/usr/bin/env python3
"""Independently check the final native tile and omit precisely that tile."""
from argparse import ArgumentParser
from json import loads
from math import gcd, prod
from pathlib import Path
from runpy import run_path

HERE = Path(__file__).resolve().parent
R = run_path(str(HERE / "replay.py"))


def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,required=True)
    p.add_argument("--receiver",type=Path,default=HERE.parent/"D13_j9_951473_two_gates"/"replay.py")
    p.add_argument("--engine",type=Path,default=HERE/"products")
    a = p.parse_args()
    cap,stocks,_ = R["native"](a.inputs,a.receiver)
    work = R["build_plan"](cap,stocks)
    w = work[-1]
    received = loads((HERE/"receipt.json").read_bytes())
    seal = received["lanes"][-1]
    cut = R["TILE"]*((w["count"]-1)//R["TILE"])
    end = w["count"]
    lengths = ((end-cut+1)//2,(end-cut)//2)
    stride = R["M"]
    first = w["first"]+stride*cut
    last = w["first"]+stride*(end-1)
    if [cut,end,first,last,*lengths] != seal["shortened"]:
        raise ValueError("wrong actual clipped tile")
    mod = w["modulus"]
    # Independently multiply each parity class using Python integers in
    # small contiguous groups with a third multiplication schedule.
    pieces=[]
    for bit,length in enumerate(lengths):
        v=1
        for lo in range(0,length,128):
            hi=min(lo+128,length)
            v=v*prod(first+stride*(bit+2*k) for k in range(lo,hi))%mod
        pieces.append(v)
    exact=prod(pieces)%mod
    exe=a.engine.resolve()
    tail=R["engine_records"](exe,w,cut,end,"forward")
    if tail != R["engine_records"](exe,w,cut,end,"retile"):
        raise ValueError("cold tail retiling differs")
    terms=tail.split()
    if list(map(int,terms[:4])) != [cut,end,first,last] or int(terms[4],16)!=exact:
        raise ValueError("shortened Python multiplication differs")
    prefix=R["engine_records"](exe,w,0,cut,"forward")
    if prefix != R["engine_records"](exe,w,0,cut,"retile"):
        raise ValueError("cold prefix retiling differs")
    tail_prefix_product=1
    for record in prefix.splitlines():
        tail_prefix_product=tail_prefix_product*int(record.split()[4],16)%mod
    combined=tail_prefix_product*exact%mod
    if R["digest"]((prefix+tail).encode("ascii"))!=seal["stream_sha256"] or combined!=int(seal["product_hex"],16):
        raise ValueError("retiled prefix and shortened tile do not rejoin the full receipt")
    rest=R["fold"](work,received["lanes"][:-1])
    if rest["gaps"] != [[w["id"],0,end]] or rest["excluded"] is not None:
        raise ValueError("tail omission needs a closed predecessor partition")
    # The rechecked prefix covers [0,cut) of the only missing lane.
    remaining=[[w["id"],cut,end]]
    if len(prefix.splitlines())*R["TILE"]!=cut or int(prefix.splitlines()[-1].split()[1])!=cut:
        raise ValueError("last prefix seam disagrees")
    print(R["canonical"](dict(last_tile=[w["id"],cut,end,first,last,*lengths],
          tile_product_sha256=R["digest"](format(exact,"x").encode("ascii")),
          tile_gcd=gcd(exact,mod), full_lane_stream_sha256=seal["stream_sha256"],
          omission=dict(gaps=remaining,terms=rest["terms"]+cut,whole_excluded=None))).decode("ascii"),end="")


if __name__=="__main__":
    main()
