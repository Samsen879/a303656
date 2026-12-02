"""Replay the new analytic allowance and its effect on the two-cut ledger."""

from contextlib import redirect_stdout
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from io import StringIO
from pathlib import Path
from sys import argv, path

from pair_budget import (
    analytic_controls, components, group_terms, native_controls, pair_count, prefix_count,
)

PINNED = {
    "a303656-shared-residual": (
        "SHA256SUMS.txt", "409e45bf351e5165c6242b242676e8e9b94c23eb874d8f991cce4394de1bcb76"),
    "a303656-effective-pair-ledger": (
        "SHA256SUMS", "99aba60ead982465d08b3905a41154486736b99f1d48d5c0b9d06b7d7e6327fc"),
    "a303656-class8-onset": (
        "SHA256SUMS", "58c06aea2d6d9d80279e88e1a6640b37951bbf4d7f736879dff1765c0ac7b7ea"),
}


def verify_pins(workspace):
    for name,(manifest,digest) in PINNED.items():
        root = workspace / name
        pinned = (root / manifest).read_bytes()
        assert sha256(pinned).hexdigest() == digest, root
        for line in pinned.decode().splitlines():
            check,file = line.split(maxsplit=1)
            assert sha256((root / file.strip()).read_bytes()).hexdigest() == check,(name,file)
    print("All three source manifests and contents verified.")


def native_allowances():
    from ledger import coefficient60, pair_ledger
    for L,U in ((0,180),(180,361)):
        old = pair_ledger(6,26,L,U).total()
        assert old > 0 and coefficient60(6,26,8)==0
        assert not group_terms(components(6,26,L,U))
        print(f"Gap 20 on ({L},{U}]: previous factored cost {old}; grouped exact cost 0.")
    assert coefficient60(4,8,8)>0

def native_signed_labels():
    from finite_arithmetic import powers
    from frozen_input import frozen_score
    from pair_input import STATES
    from transfer_input import phase_tag

    with redirect_stdout(StringIO()):
        _,_,score=frozen_score()
    for L,U,target in ((0,180,34),(180,361,52)):
        labels=[(a+b,STATES.index(phase_tag(c,d))) for c,a in enumerate(powers(3,U))
                for d,b in enumerate(powers(5,U)) if a+b<=U]
        terms = []
        direct = duplicate = F(0)
        for s,x in labels:
            for t,y in labels:
                if s==t:
                    continue
                a,b=sorted((s,t))
                coefficient=score[x][y]
                count=pair_count(a,b,L,U)
                direct+=coefficient*count
                if (a,b)==(28,target):
                    duplicate+=coefficient*count
                terms.extend((coefficient*w,k) for w,k in components(a,b,L,U))
        contracted=sum(w*prefix_count(k) for k,w in group_terms(terms).items())
        assert contracted==direct
        a,b=STATES.index(28),STATES.index(52)
        tag=next(y for t,y in labels if t==target)
        assert score[a][tag]==score[b][tag]
        assert duplicate==4*score[a][tag] and (duplicate>0)==(L==0)
        print(f"Window ({L},{U}]: actual signed contraction and four ordered occurrences at (28,{target}) verified.")



def carried_evaluator(workspace):
    from common_order import tail_block_rows
    from dyadic_support import q20_split
    from endpoint_budget import endpoint_budget
    from first_geometry import first_geometry_bound, geometry_constants
    from parity_row_order import baseline_order, parity_order, parity_order_rows
    from projected_prefix import projected_coefficients
    from signed_endpoint import conditional_rows, drop_prefix_cost, first_difference_cap
    from symmetric_linear_compare import mixed_linear_replacement
    from verify import ledger_inputs
    import re

    _,split = q20_split()
    with redirect_stdout(StringIO()):
        inputs,limit = ledger_inputs(geometry_block=18,with_weighted_prefix=True)
    weights,scores,bases,pinned,clocks = inputs
    clocks = projected_coefficients(clocks)
    geometry = geometry_constants(weights)
    rows = conditional_rows(scores[0])
    _,_,r1,_ = mixed_linear_replacement(scores[0],clocks[1])
    predecessor = (workspace/"a303656-shared-residual"/"ROOT_REPLAY.txt").read_text()
    k = re.search(r"Shared exponent residue modulo 120 r>1 linear upper coefficient "
                  r"\[([^,]+), ([^]]+)\]",predecessor)
    assert k is not None
    coefficient = F(k[2])
    assert F(k[1])==F("0.000018649700450623") and coefficient==F("0.000018649700450624")
    parity = tuple(parity_order_rows(s,r) for s,r in zip(scores,pinned))
    marked = tuple(tail_block_rows(s,r)[1] for s,r in zip(scores[:2],pinned[:2]))
    chosen = (*marked,parity[2])
    shift = tuple(sum(baseline_order(old).values())-sum(parity_order(32768,new)[0].values())
                  for old,new in zip(pinned,chosen))
    D,Z,V = bases
    adapted = weights,scores,(D+shift[0],Z-shift[1],V-shift[2]),pinned,clocks

    @cache
    def pay(B):
        assert 16384<=B<=24977
        costs = drop_prefix_cost(B,scores[0],clocks,rows)
        costs["signed raw linear"]=(r1+coefficient)/B
        finite = tuple(sum(parity_order(B,r)[1].values()) for r in chosen)
        return endpoint_budget(B,adapted,limit,split,drop_prefix=sum(costs.values()),
             first_difference=first_difference_cap(B,weights),
             support_first=first_geometry_bound(B,weights,geometry)[0],
             weighted_order=finite[2],comparison_order=finite[:2])
    return pay


def threshold(pay,field):
    lo,hi=16384,24977
    assert getattr(pay(lo),field)<0<getattr(pay(hi),field)
    while hi-lo>1:
        mid=(lo+hi)//2
        if getattr(pay(mid),field)>0:
            hi=mid
        else:
            lo=mid
    return lo,hi


def endpoint_replay(workspace):
    from adaptive_input import interval
    from bit_onset_verify import floor_controls

    floor_controls()
    pay = carried_evaluator(workspace)
    assert threshold(pay,"margin")== (17667,17668)
    assert threshold(pay,"slack") == (21245,21246)
    assert pay(21246).support > F("0.8680023171")
    assert pay(17668).support > F("0.8537681836")
    print("B: comparison margin / direct room at 86.8% / direct support")
    for B in (17667,17668,21245,21246,24976,24977):
        v=pay(B)
        print(f"{B}: {interval(v.margin)} / {interval(v.slack)} / {interval(v.support)}")
    # The predecessor certifies every B>=24977, separately preserving its later floors.
    assert F("0.875766643665681781") <= pay(24977).support < F("0.875766643665681782")
    print("Both literal cuts: strict comparison from X=2^17668 and joint 86.8% from X=2^21246.")
    print("All inherited class-8 support floors from X=2^24977 onward are retained.")


def main():
    assert __debug__
    workspace=Path(argv[1]).resolve() if len(argv)>1 else Path(__file__).resolve().parents[1]
    verify_pins(workspace)
    analytic_controls()
    native_controls()
    path[:0] = [str(workspace / name) for name in PINNED]
    native_allowances()
    native_signed_labels()
    endpoint_replay(workspace)


if __name__=="__main__":
    main()
