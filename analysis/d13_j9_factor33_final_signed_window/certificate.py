#!/usr/bin/env python3
"""Verify the final lane receipt and fold the authenticated eight-lane cover."""
from argparse import ArgumentParser
from copy import deepcopy
from json import loads
from math import gcd, prod
from pathlib import Path

from checkpoint import CURSOR, PIN, authenticate, canonical, digest, emit, need

LO, HI = 1275068416, 1338978632
TOTAL = 10711829063
DEPS = ("prior", "round24", "next32", "after3001", "last", "clipped")


def scalar(x, step, lo, hi, modulus):
    value = 1
    for start in range(lo, hi, 64):
        value = value*prod(x+step*i for i in range(start,min(start+64,hi))) % modulus
    return value


def check_side(x, step, n, degree, modulus, recorded):
    groups, tail = divmod(n, degree)
    need((recorded["groups"], recorded["tail"]) == (groups,tail), "wrong clipped group or tail")
    seams = []
    for lo,hi in ((0,degree), (n-tail-degree,n)):
        residue=scalar(x,step,lo,hi,modulus)
        seams.append(dict(indices=[lo,hi],first=x+step*lo,last=x+step*(hi-1),
                          product_sha256=digest(format(residue,"x").encode())))
    need(recorded["seams"]==seams, "independent scalar seam differs")
    return dict(addresses=n,groups=groups,tail=tail,first=x,last=x+step*(n-1),seams=seams)


def shortened(state, row):
    modulus, slot = state[3], state[-1]["slots"][0]
    x,s,n,d = (slot[k] for k in ("first","step","addresses","degree"))
    main = check_side(x,s,n,d,modulus,row["primary"])
    parts = []
    for j,q in enumerate(row["quarters"]):
        count=len(range(j,n,4))
        need(j==q["index_mod4"] and count==q["addresses"], "wrong clipped class")
        parts.append(dict(index_mod4=j,**check_side(x+j*s,4*s,count,d//2,modulus,q)))
    need(len(parts)==4 and main["tail"]==4424 and sum(p["addresses"] for p in parts)==n
         and max(p["last"] for p in parts)==slot["last"]
         and all((p["addresses"],p["tail"])==(15977554,3154) for p in parts),
         "wrong final shortened geometry")
    need(prod(int(q["product_hex"],16) for q in row["quarters"])%modulus
         ==int(row["primary"]["product_hex"],16), "independent retile product differs")
    return dict(primary=main,quarters=parts)


def fold(old, state, paths):
    need(len(paths)<=1, "duplicate final receipt")
    modulus, domain, carry, product, plan = state[3], state[4], state[5], state[6], state[-1]
    rows = {r: list(entry["receipts"]) for r,entry in carry["lanes"].items()}
    final_sha, geometry = None, None
    if paths:
        raw=paths[0].read_bytes()
        row=loads(raw)
        need(canonical(row)==raw and row["tile"]==0, "noncanonical final receipt")
        product=product*old.inspect(state,row)%modulus
        geometry=shortened(state,row)
        final_sha=digest(raw)
        rows["14"].append(dict(indices=row["indices"],receipt_sha256=final_sha))

    covered, pins, lanes, gaps = 0, set(), {}, []
    for lane in domain["lanes"]:
        r, count = str(lane["x_mod17"]),lane["count"]
        edge = 0
        entries = sorted(rows[r],key=lambda q:q["indices"])
        for entry in entries:
            lo,hi=entry["indices"]
            sha=entry["receipt_sha256"]
            need(edge==lo<hi<=count and sha not in pins, "receipt gap, overlap or duplicate")
            pins.add(sha)
            covered+=hi-lo
            edge=hi
        gap=[[edge,count]] if edge<count else []
        lanes[r]=dict(lane_count=count,coverage=[[0,edge]],gaps=gap,receipts=entries)
        if gap:
            gaps.append((r,gap))
    remaining=domain["lane_total"]-covered
    need(domain["lane_total"]==TOTAL and gcd(product,modulus)==1 and
         len(pins)==159+bool(paths),"wrong full product or receipt count")
    if paths:
        need(covered==TOTAL and not gaps and remaining==0, "cannot close a cover with gaps")
    else:
        need(lanes==carry["lanes"] and covered==10647918847 and remaining==63910216
             and gaps==[("14",[[LO,HI]])], "omission changed more than the final lane")
        need(digest(format(product,"x").encode())==carry["covered_product_sha256"],"omission changed carry product")
    return dict(phase=9,key=[1,17],block=33,carry_fold_sha256=PIN["fold.json"],
                plan_sha256=digest(canonical(plan)),lanes=lanes,covered_count=covered,
                remaining_addresses=remaining,covered_gcd=1,
                whole_branch_gcd=1 if paths else None,receipt_count=len(pins),
                covered_product_sha256=digest(format(product,"x").encode()),
                covered_product_hex=format(product,"x"),final_receipt_sha256=final_sha,
                next_cursor=None if paths else CURSOR,shortened=geometry)


def rejection(run,message):
    try:
        run()
    except ValueError as error:
        need(str(error)==message,f"wrong rejection: {error}")
        return message
    raise ValueError(f"accepted {message}")


def controls(old, state, path):
    full=fold(old,state,[path])
    missing=fold(old,state,[])
    need(full["covered_count"]-missing["covered_count"]==HI-LO and missing["whole_branch_gcd"] is None,
         "omission did not reopen final gap")
    bad=deepcopy(loads(path.read_bytes()))
    bad["quarters"][0]["addresses"]+=1
    padding=rejection(lambda:old.inspect(state,bad),"wrong exact class endpoints")
    bad=deepcopy(loads(path.read_bytes()))
    bad["primary"]["seams"][1]["product_sha256"]="0"*64
    counterfeit=rejection(lambda:old.inspect(state,bad),"wrong scalar seam")
    duplicate=rejection(lambda:fold(old,state,[path,path]),"duplicate final receipt")
    return dict(omitted_receipt_sha256=full["final_receipt_sha256"],
                omitted_fold_sha256=digest(canonical(missing)),reopened=dict(x_mod17=14,indices=[LO,HI]),
                reopened_addresses=HI-LO,whole_branch_gcd_after_omission=None,
                padded_retile_rejection=padding,counterfeit_rejection=counterfeit,
                duplicate_rejection=duplicate)


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("mode",choices=("fold","controls"))
    for name in DEPS:
        parser.add_argument("--"+name,type=lambda p:Path(p).resolve(),required=True)
    parser.add_argument("--receipt",type=Path)
    args=parser.parse_args()
    old,state=authenticate(args)
    if args.mode=="fold":
        emit(fold(old,state,[] if args.receipt is None else [args.receipt]))
    else:
        need(args.receipt is not None,"controls need the actual final receipt")
        emit(controls(old,state,args.receipt))


if __name__=="__main__":
    main()
