"""Replay the shared signed residuals and the two-cut analytic boundary."""

from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from pathlib import Path
import re

from bit_onset_verify import floor_controls, report
from common_order import tail_block_rows
from dyadic_support import q20_split
from endpoint_budget import TARGET, endpoint_budget
from first_geometry import first_geometry_bound, geometry_constants
from parity_row_order import baseline_order, parity_order, parity_order_rows
from projected_prefix import projected_coefficients
from shared_residual import coefficients, exact_conflict, native_controls
from signed_endpoint import conditional_rows, drop_prefix_cost, first_difference_cap
from symmetric_linear_compare import mixed_linear_replacement
from verify import ledger_inputs, show

START_B=24977


def audit_pins():
    root=Path(__file__).resolve().parent
    sources=root/"sources"
    manifest=(sources/"COMMON_ORDER_SHA256SUMS.txt").read_bytes()
    assert sha256(manifest).hexdigest()=="bcfc48b12b26dfac48b7d13a2f3711585696730b1537222a170af23f714b6ee8"
    renamed={"PROOF.md","ROOT_REPLAY.txt","SOURCES.md","endpoint_budget.py","first_geometry.py","repeat_uniform.py"}
    for line in manifest.decode().splitlines():
        digest,name=line.split("  ")
        path=sources/f"COMMON_ORDER_{name}" if name in renamed else root/name
        assert sha256(path.read_bytes()).hexdigest()==digest,name
    old=(sources/"COMMON_ORDER_ROOT_REPLAY.txt").read_text()
    names=("New uniform early support floor","Retained support floor from B=55669",
           "Retained support floor from B=116355","Retained support floor from B=182299")
    return tuple(F(re.search(re.escape(name)+r" \[([^,]+)",old)[1]) for name in names)


def analytic_floor():
    # In the first subblock, B+1<=13^4, B+9<2^15.
    assert 13**4==28561 and 28560+9<2**15
    exponent=54+5*15+104*13
    assert exponent==1481
    assert F(START_B,16)-exponent==80+F(1,16)
    assert F(START_B-1,16)-exponent==80
    assert F(32,31)**16<2
    # In the next subblock, root <=14 and B+9<2^16.
    assert 14**4>=2**15 and F(28561,16)-(54+5*16+104*14)>=81
    assert F(START_B,6)-(53+16)>=85
    assert F(START_B,6)-29>=80 and F(START_B,2)-19>=80
    assert START_B//2>=99


def main():
    assert __debug__
    floors=audit_pins()
    analytic_floor()
    floor_controls()
    _,split=q20_split()
    inputs,limit=ledger_inputs(geometry_block=18,with_weighted_prefix=True)
    weights,scores,bases,pinned,clocks=inputs
    clocks=projected_coefficients(clocks)
    g=geometry_constants(weights)
    raw_caps=conditional_rows(scores[0])
    total,old_r1,new_r1,_=mixed_linear_replacement(scores[0],clocks[1])
    native_controls(scores[0])
    coefs,conflict=coefficients(scores[0])
    individual,merged,shared=coefs
    assert 0<=shared<=merged<=individual<total-old_r1
    native_gain=exact_conflict(scores[0],conflict)
    print(f"Typed shared-period conflict: axis={3 if conflict[0]==0 else 5}, r={conflict[1]}, s={conflict[2]}, order={conflict[3]}.",flush=True)
    show("Exact loss-coefficient saving for this native pair before axis scaling",native_gain)
    show("Old r>1 mixed linear coefficient",total-old_r1)
    for tag,c in zip(("Per-divisor ordered remainders","Merged equal periods","Shared exponent residue modulo 120"),coefs):
        show(tag+" r>1 linear upper coefficient",c)
    print("Independent cyclic correlation checks, marked heads and both physical endpoints PASS.",flush=True)

    parity=tuple(parity_order_rows(s,r) for s,r in zip(scores,pinned))
    marked=tuple(tail_block_rows(s,r)[1] for s,r in zip(scores[:2],pinned[:2]))
    chosen=(*marked,parity[2])
    shift=tuple(sum(baseline_order(old).values())-sum(parity_order(2**15,new)[0].values())
                for old,new in zip(pinned,chosen))
    D,Z,V=bases
    adapted=weights,scores,(D+shift[0],Z-shift[1],V-shift[2]),pinned,clocks

    @cache
    def evaluate(B,mode="shared"):
        raw=drop_prefix_cost(B,scores[0],clocks,raw_caps)
        assert raw["signed raw linear"]*B==total
        residual={"old":total-old_r1,"individual":individual,"merged":merged,"shared":shared}[mode]
        raw["signed raw linear"]=(new_r1+residual)/B
        finite=tuple(sum(parity_order(B,r)[1].values()) for r in chosen)
        return endpoint_budget(B,adapted,limit,split,drop_prefix=sum(raw.values()),
                               first_difference=first_difference_cap(B,weights),
                               support_first=first_geometry_bound(B,weights,g)[0],
                               weighted_order=finite[2],comparison_order=finite[:2])

    old_f,old_p=evaluate(50771,"old"),evaluate(50772,"old")
    assert F("-0.000000000790162380")<=old_f.margin<=F("-0.000000000790162379")
    assert F("0.000000000335957302")<=old_p.margin<=F("0.000000000335957303")
    for b in (START_B,32768,65536,50772):
        old=evaluate(b,"old")
        new=evaluate(b)
        assert new.weighted_first==old.weighted_first and new.slack==old.slack and new.weighted_charges==old.weighted_charges
        assert new.margin-old.margin==(total-old_r1-shared)/b
        assert new.margin>0 and new.support>TARGET
        report(b,new)
    b=START_B
    for mode in ("old","individual","merged","shared"):
        show(f"Finite comparison margin at B={b}, {mode}",evaluate(b,mode).margin)
    early=min(evaluate(START_B).support,evaluate(32768).support,evaluate(65536).support,floors[0])
    assert early<floors[0]
    show("New uniform early support floor",early)
    for B,x in zip((50772,55669,116355,182299),floors):
        show(f"Retained support floor from B={B}",x)
    print("Analytic allowance boundary: B=24976 not certified by this dyadic bound, B=24977 certified.",flush=True)
    print("Both literal cuts pass the finite comparison and the early support floor for every real X >= 2^24977.",flush=True)


if __name__=="__main__":
    main()
