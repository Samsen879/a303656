"""Exact signed-parity comparator threshold with unchanged physical semantics."""

from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from pathlib import Path
import re

from bit_onset_verify import floor_controls, report
from dyadic_support import q20_split
from endpoint_budget import TARGET, endpoint_budget
from first_geometry import first_geometry_bound, geometry_constants
from parity_row_order import baseline_order, parity_order, parity_order_rows
from projected_prefix import projected_coefficients
from rankin_bound import short_split
from signed_endpoint import conditional_rows, drop_prefix_cost, first_difference_cap
from signed_parity_compare import algebra_controls, geometry16, native_signed_rows
from verify import ledger_inputs, show


def audit_pins():
    root=Path(__file__).resolve().parent
    sources=root/"sources"
    manifest=(sources/"PARITY_ORDER_SHA256SUMS.txt").read_bytes()
    assert sha256(manifest).hexdigest()=="d8625d9d578ebed2bc55db08dcf5a9ba8617320b849966c27706232461b7a285"
    renamed={"PROOF.md","ROOT_REPLAY.txt","SOURCES.md","endpoint_budget.py","first_geometry.py","repeat_uniform.py"}
    for line in manifest.decode().splitlines():
        digest,name=line.split("  ")
        path=sources/f"PARITY_ORDER_{name}" if name in renamed else root/name
        assert sha256(path.read_bytes()).hexdigest()==digest,name
    text=(sources/"PARITY_ORDER_ROOT_REPLAY.txt").read_text()
    cuts=re.split(r"^Exact integer B floor (\d+), q=\d+\n",text,flags=re.M)
    later={}
    for b,part in zip(cuts[1::2],cuts[2::2],strict=True):
        if int(b) in (2**17,2**18,2**19,2**20):
            later[int(b)]=F(re.search(r"Certified class-8 support lower bound \[([^,]+)",part)[1])
    assert set(later)=={2**17,2**18,2**19,2**20}
    bridge=F(re.search(r"All later inherited 86.8% support certificates after the order saving \[([^,]+)",text)[1])
    return min(bridge,*later.values())


def first_comparison(evaluate,lo,hi):
    assert evaluate(lo).margin<0<evaluate(hi).margin
    while hi-lo>1:
        mid=(lo+hi)//2
        if evaluate(mid).margin>0:
            hi=mid
        else:
            lo=mid
    return lo,hi


def main():
    assert __debug__
    inherited_support=audit_pins()
    geometry16()
    algebra_controls()
    floor_controls()
    _,split=q20_split()
    inputs,limit=ledger_inputs(geometry_block=18,with_weighted_prefix=True)
    weights,scores,bases,pinned,clocks=inputs
    clocks=projected_coefficients(clocks)
    geometry=geometry_constants(weights)
    signed_rows=conditional_rows(scores[0])
    native_signed_rows(scores[0])
    print("Native mixed signs, wrong source parity, original tags and endpoints, and quotient algebra controls PASS.",flush=True)
    rows=tuple(parity_order_rows(s,r) for s,r in zip(scores,pinned))
    earlier=tuple(sum(baseline_order(r).values()) for r in pinned)
    newer=tuple(sum(parity_order(2**16,r)[0].values()) for r in rows)
    savings=tuple(a-b for a,b in zip(earlier,newer))
    uniform=tuple(s-sum(parity_order(2**16,r)[1].values()) for s,r in zip(savings,rows))
    assert bases[2]==limit+earlier[2] and all(s>0 for s in uniform)
    for name,s,u in zip(("mixed drop","unweighted second","weighted support"),savings,uniform):
        show(name+" limiting order saving",s)
        show(name+" uniform order saving from B=65536",u)

    @cache
    def evaluate(B,mode="both",higher=False):
        changed=(mode in {"mixed","both"},mode=="both")
        D,Z,V=bases
        adapted=weights,scores,(D+savings[0]*changed[0],Z-savings[1]*changed[1],V-savings[2]),pinned,clocks
        finite=tuple(sum(parity_order(B,r)[1].values()) for r in rows)
        order=tuple(finite[i] if changed[i] else None for i in range(2))
        drop=sum(drop_prefix_cost(B,scores[0],clocks,signed_rows).values())
        diff=first_difference_cap(B,weights)
        first=first_geometry_bound(B,weights,geometry)[0]
        return endpoint_budget(B,adapted,limit,short_split() if higher else split,
                               drop_prefix=drop,first_difference=diff,support_first=first,
                               weighted_order=finite[2],comparison_order=order)

    old_f,old_p=evaluate(182298,"old"),evaluate(182299,"old")
    assert F("-0.000000000107071196")<=old_f.margin<=F("-0.000000000107071195")
    assert F("0.000000000065214903")<=old_p.margin<=F("0.000000000065214904")
    fail,start=first_comparison(evaluate,2**16,2**17-1)
    assert evaluate(fail).margin<0<evaluate(start).margin
    print(f"Adjacent joint threshold: fail={fail}, pass={start} (finite comparison).",flush=True)
    for B in (fail,start,2**17,2**18,2**19,2**20):
        new,old=evaluate(B),evaluate(B,"old")
        assert new.weighted_first==old.weighted_first and new.slack==old.slack
        assert new.margin-old.margin>=uniform[0]
        assert new.support>TARGET
        if B>=start:
            assert new.margin>0
        report(B,new)
    for mode in ("old","mixed","both"):
        show(f"Finite comparison margin at B={start}, {mode}",evaluate(start,mode).margin)
    assert evaluate(start,"old").margin<evaluate(start,"mixed").margin<evaluate(start).margin
    higher=evaluate(2**21,higher=True)
    assert higher.margin>0
    show("q=21 finite comparison margin",higher.margin)
    floor=min(evaluate(start).support,inherited_support)
    show("Uniform support floor from the new passing integer",floor)
    assert floor>F("0.89")
    print(f"Both original cuts exceed 89% support and the finite comparison for every real X >= 2^{start}.",flush=True)


if __name__=="__main__":
    main()
