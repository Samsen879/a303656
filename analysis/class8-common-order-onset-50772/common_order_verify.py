"""Offline common-order comparison ablation with pinned support guarantees."""

from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from pathlib import Path
import re

from bit_onset_verify import floor_controls, report
from common_order import native_blocks, synthetic_controls, tail_block_rows
from dyadic_support import q20_split
from endpoint_budget import TARGET, endpoint_budget
from first_geometry import first_geometry_bound, geometry_constants
from parity_row_order import baseline_order, parity_order, parity_order_rows
from projected_prefix import projected_coefficients
from signed_endpoint import conditional_rows, drop_prefix_cost, first_difference_cap
from symmetric_linear_compare import geometry15, mixed_linear_replacement, native_prefix_controls
from symmetric_linear_compare_verify import comparator_threshold
from verify import ledger_inputs, show


def audit_pins():
    root=Path(__file__).resolve().parent
    sources=root/"sources"
    manifest=(sources/"SYMMETRIC_LINEAR_SHA256SUMS.txt").read_bytes()
    assert sha256(manifest).hexdigest()=="43fa37538afdb6849c5747eac02593eb812b308fc3544ca4ec1dfdeff2bcf3c0"
    renamed={"PROOF.md","ROOT_REPLAY.txt","SOURCES.md"}
    for line in manifest.decode().splitlines():
        digest,name=line.split("  ")
        path=sources/f"SYMMETRIC_LINEAR_{name}" if name in renamed else root/name
        assert sha256(path.read_bytes()).hexdigest()==digest,name
    replay=(sources/"SYMMETRIC_LINEAR_ROOT_REPLAY.txt").read_text()
    labels=("Uniform early support floor","Pinned support floor from B=116355","Pinned support floor from B=182299")
    return tuple(F(re.search(re.escape(label)+r" \[([^,]+)",replay)[1]) for label in labels)


def main():
    assert __debug__
    floors=audit_pins()
    geometry15()
    floor_controls()
    synthetic_controls()
    _,split=q20_split()
    inputs,limit=ledger_inputs(geometry_block=18,with_weighted_prefix=True)
    weights,scores,bases,pinned,clocks=inputs
    clocks=projected_coefficients(clocks)
    geometry=geometry_constants(weights)
    row_caps=conditional_rows(scores[0])
    full,orig,exact,rows=mixed_linear_replacement(scores[0],clocks[1])
    native_prefix_controls(rows)
    native_blocks(scores[0])
    print("Native exact signed block directions, unequal availability, marked endpoints and opposite-direction countercontrols PASS.",flush=True)

    parity=tuple(parity_order_rows(s,r) for s,r in zip(scores,pinned))
    pair=tuple(tail_block_rows(s,r) for s,r in zip(scores[:2],pinned[:2]))
    leading=lambda table:sum(parity_order(2**15,table)[0].values())
    original=tuple(sum(baseline_order(r).values()) for r in pinned)
    assert bases[2]==limit+original[2]
    modes={
        "old":parity,
        "mixed":(pair[0][1],parity[1],parity[2]),
        "plain":(pair[0][0],pair[1][0],parity[2]),
        "joint":(pair[0][1],pair[1][1],parity[2]),
    }
    for i,name in enumerate(("mixed drop","unweighted second")):
        old,plain,joint=(leading(modes[mode][i]) for mode in ("old","plain","joint"))
        assert 0<joint<=plain<old
        gain=old-joint-sum(parity_order(2**15,modes["joint"][i])[1].values())
        assert gain>0
        show(name+" saving from row-and-column common order",old-plain)
        show(name+" extra limiting saving from compulsory marked mask",plain-joint)
        show(name+" uniform saving over the old parity order",gain)

    @cache
    def evaluate(B,mode="joint"):
        chosen=modes[mode]
        shift=tuple(a-leading(r) for a,r in zip(original,chosen))
        D,Z,V=bases
        adapted=weights,scores,(D+shift[0],Z-shift[1],V-shift[2]),pinned,clocks
        finite=tuple(sum(parity_order(B,r)[1].values()) for r in chosen)
        prefix=drop_prefix_cost(B,scores[0],clocks,row_caps)
        assert prefix["signed raw linear"]*B==full
        prefix["signed raw linear"]=(full-orig+exact)/B
        return endpoint_budget(B,adapted,limit,split,drop_prefix=sum(prefix.values()),
                               first_difference=first_difference_cap(B,weights),
                               support_first=first_geometry_bound(B,weights,geometry)[0],
                               weighted_order=finite[2],comparison_order=finite[:2])

    old_fail,old_start=evaluate(55668,"old"),evaluate(55669,"old")
    assert F("-0.000000000780890520")<=old_fail.margin<=F("-0.000000000780890519")
    assert F("0.000000000144469166")<=old_start.margin<=F("0.000000000144469167")
    fail,start=comparator_threshold(evaluate,2**15,55669)
    assert start<55669 and evaluate(fail).margin<0<evaluate(start).margin
    print(f"Adjacent joint threshold: fail={fail}, pass={start} (comparison).",flush=True)
    for B in (fail,start,55669,65536):
        new,old=evaluate(B),evaluate(B,"old")
        assert new.weighted_first==old.weighted_first and new.slack==old.slack
        assert new.weighted_charges==old.weighted_charges and new.support>TARGET
        if B>=start:
            assert new.margin>0
        report(B,new)
    for B in (start,55669):
        for mode in ("old","mixed","plain","joint"):
            show(f"Comparison margin at B={B}, {mode}",evaluate(B,mode).margin)
    show("Mixed raw linear charge at new passing bit length",(full-orig+exact)/start)
    show("Mixed raw linear charge from r>1 at new passing bit length",(full-orig)/start)
    early=min(evaluate(start).support,floors[0])
    assert early<floors[0]<floors[1]<floors[2]
    show("New uniform early support floor",early)
    for B,x in zip((55669,116355,182299),floors):
        show(f"Retained support floor from B={B}",x)
    print(f"Both literal cuts pass the weighted comparison for every real X >= 2^{start}.",flush=True)


if __name__=="__main__":
    main()
