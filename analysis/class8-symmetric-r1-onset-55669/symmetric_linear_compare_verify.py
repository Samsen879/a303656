"""Exact signed r=1 replacement, adjacent comparator and support tradeoffs."""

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
from signed_endpoint import conditional_rows, drop_prefix_cost, first_difference_cap
from signed_parity_compare import algebra_controls, geometry16
from symmetric_linear_compare import geometry15, mixed_linear_replacement, native_prefix_controls
from verify import ledger_inputs, show


def audit_pins():
    root=Path(__file__).resolve().parent
    sources=root/"sources"
    manifest=(sources/"SIGNED_PARITY_SHA256SUMS.txt").read_bytes()
    assert sha256(manifest).hexdigest()=="089483615bfd95fc023647c152bfd44a46cbd18fd7e039c6a14e95325e2fde83"
    renamed={"PROOF.md","ROOT_REPLAY.txt","SOURCES.md","endpoint_budget.py","first_geometry.py","repeat_uniform.py"}
    for line in manifest.decode().splitlines():
        digest,name=line.split("  ")
        path=sources/f"SIGNED_PARITY_{name}" if name in renamed else root/name
        assert sha256(path.read_bytes()).hexdigest()==digest,name
    earlier=(sources/"SIGNED_PARITY_ROOT_REPLAY.txt").read_text()
    from16=F(re.search(r"Uniform support floor from the new passing integer \[([^,]+)",earlier)[1])
    parity=(sources/"PARITY_ORDER_ROOT_REPLAY.txt").read_text()
    blocks=re.split(r"^Exact integer B floor (\d+), q=\d+\n",parity,flags=re.M)
    floors={int(b):F(re.search(r"Certified class-8 support lower bound \[([^,]+)",part)[1])
            for b,part in zip(blocks[1::2],blocks[2::2],strict=True)}
    bridge=F(re.search(r"All later inherited 86.8% support certificates after the order saving \[([^,]+)",parity)[1])
    later=min(bridge,*(floors[b] for b in (182299,2**18,2**19,2**20)))
    return from16,later


def comparator_threshold(evaluate,lo,hi):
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
    support16,later=audit_pins()
    geometry15()
    geometry16()
    algebra_controls()
    floor_controls()
    _,split=q20_split()
    inputs,limit=ledger_inputs(geometry_block=18,with_weighted_prefix=True)
    weights,scores,bases,pinned,clocks=inputs
    clocks=projected_coefficients(clocks)
    geometry=geometry_constants(weights)
    row_caps=conditional_rows(scores[0])
    raw,old,new,rows=mixed_linear_replacement(scores[0],clocks[1])
    native_prefix_controls(rows)
    for label,seq in zip(("3-axis conditional","5-axis conditional"),rows):
        for j,x in enumerate(seq):
            show(f"{label} state {j}",x)
    show("Old mixed linear coefficient at r=1",old)
    show("Exact symmetric mixed linear coefficient at r=1",new)
    show("New whole mixed raw linear coefficient",raw-old+new)
    print("Native marked head, ordered signed remainders, exact symmetry, and both original integer cuts PASS.",flush=True)

    changed=tuple(parity_order_rows(s,r) for s,r in zip(scores,pinned))
    old_order=tuple(sum(baseline_order(r).values()) for r in pinned)
    new_order=tuple(sum(parity_order(2**15,r)[0].values()) for r in changed)
    D,Z,V=bases
    assert V==limit+old_order[2]
    adapted=weights,scores,(D+old_order[0]-new_order[0],Z-old_order[1]+new_order[1],
                             V-old_order[2]+new_order[2]),pinned,clocks

    @cache
    def evaluate(B,use_symmetry=True):
        costs=drop_prefix_cost(B,scores[0],clocks,row_caps)
        assert costs["signed raw linear"]*B==raw
        if use_symmetry:
            costs["signed raw linear"]=(raw-old+new)/B
        finite=tuple(sum(parity_order(B,r)[1].values()) for r in changed)
        first=first_geometry_bound(B,weights,geometry)[0]
        difference=first_difference_cap(B,weights)
        return endpoint_budget(B,adapted,limit,split,drop_prefix=sum(costs.values()),
                               first_difference=difference,support_first=first,
                               weighted_order=finite[2],comparison_order=finite[:2])

    old_f,old_p=evaluate(116354,False),evaluate(116355,False)
    assert F("-0.000000000069721332")<=old_f.margin<=F("-0.000000000069721331")
    assert F("0.000000000355698471")<=old_p.margin<=F("0.000000000355698472")
    fail,start=comparator_threshold(evaluate,2**15,2**16-1)
    assert (fail,start)==(55668,55669)
    assert evaluate(fail).margin<0<evaluate(start).margin
    print(f"Adjacent joint threshold: fail={fail}, pass={start} (finite comparison).",flush=True)
    for B in (fail,start,2**16,116355):
        old_b,new_b=evaluate(B,False),evaluate(B)
        assert old_b.weighted_first==new_b.weighted_first and old_b.slack==new_b.slack
        assert old_b.weighted_charges==new_b.weighted_charges
        assert new_b.margin-old_b.margin==(old-new)/B
        assert new_b.support>TARGET
        if B>=start:
            assert new_b.margin>0
        report(B,new_b)
    early=min(evaluate(start).support,evaluate(2**16).support,support16)
    assert early<support16<later
    show("Old finite comparison margin at the new passing integer",evaluate(start,False).margin)
    show("Uniform early support floor",early)
    show("Pinned support floor from B=116355",support16)
    show("Pinned support floor from B=182299",later)
    print(f"Both original cuts pass the finite comparison and the early support floor for every real X >= 2^{start}.",flush=True)


if __name__=="__main__":
    main()
