"""Exact controls for the smaller finite signed-tail surcharge."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import isqrt

from arithmetic import interval
from finite_arithmetic import axis_clock, integer_availability, label_grid, tail_surcharge
from frozen_input import frozen_score, small_labels
from pair_input import STATES, divisor_weight, valuations
from signed_tail import (
    TYPES, both_fiber_bound, bounded_row, features, finite_tail_budget, loss_parts,
    loss_value, progression_harmonic_bound,
)
from tail_reference import TAIL_ENVELOPES, recheck_envelopes
from transfer_input import CLASS, EVEN_EVEN

R=4096


def synthetic_controls():
    losses=(5,3,2,0)
    mass=(F(3,25),F(11,100),F(3,100),F(0))
    caps=(F(3,25),F(11,100),F(1,10),F(1,10))
    total=F(13,50)
    ideal=bounded_row(losses,F(1,5),(F(1,10),)*4)
    exact=sum(x*y for x,y in zip(losses,mass))
    assert sum(mass)==total and all(x<=y for x,y in zip(mass,caps))
    assert ideal==F(4,5) and exact==bounded_row(losses,total,caps)==F(99,100)
    # Dropping the excess of the shared total-cap term fails at these masses.
    assert bounded_row(losses,F(1,5),caps)==F(87,100)<exact
    print("Shared row control: 99/100 is attained, compared with ideal 4/5 and incomplete correction 87/100.")

    for typ in TYPES:
        b,i,k=typ
        divisor=(16 if b else 1)*(9 if i else 1)*(25 if k else 1)
        scalar=F(3,8) if b else F(1,16)
        exact=F(0)
        for r in range(51,301):
            v2,v3,v5=valuations(r)
            if v3==1 or v5==1 or 0<v2<4:
                continue
            if (min(v2,4),min(v3,2),min(v5,2))==typ:
                exact+=divisor_weight(r,v2)
        assert exact<=scalar*progression_harmonic_bound(50,300,divisor)
    print("All eight progression-weight allowances checked against exact small sums.")


def native_controls(score):
    # Both shifts are genuine nontransient labels in the adverse odd-c group.
    s,t=3+5,3**11+5**8
    r=(t-s)//4
    assert (s,t,r)==(8,567772,141941) and r>R and t-s==4*r
    assert valuations(r)==(0,0,0) and axis_clock(3,r)[1]==141940
    X=F(2*t)+F(3,4)
    cuts=((0,X.__floor__()),(X.__floor__(),(2*X).__floor__()))
    for L,U in cuts:
        grid=label_grid(U)
        labels=small_labels(U)
        assert len(labels)==grid.size
        assert [STATES[x] for _,_,z,x in labels if z==28]==[28,52]
        masses,per_d,per_c,e_d,e_c,tr=features(grid)
        endpoints=set(tr)|{(x,x) for x in STATES if masses[x]}
        for p,q in product(endpoints,repeat=2):
            if p[0] in EVEN_EVEN or q[0] in EVEN_EVEN:
                assert all(loss_value(typ,CLASS,score,p,q)==0 for typ in TYPES)
        # The simultaneous two-fiber cap can improve even on a native rectangle.
        ell3=axis_clock(3,13)[1]
        total,components=both_fiber_bound(13,masses,per_d,per_c,e_d,e_c)
        assert total<1/F(ell3)+e_d
        cells=defaultdict(Counter)
        for c,d,z,x in labels:
            cells[z%13][x if c and d else -1]+=1
        for counts in cells.values():
            assert F(sum(counts.values()),grid.size)<=total
            assert all(F(counts[i],grid.size)<=cap for i,cap in enumerate(components))
        print(f"Native ({L},{U}] fiber cap mod 13: {1/F(ell3)+e_d} -> {total}.")

        # Check the full finite adverse contraction with its physical availability.
        cells=defaultdict(list)
        for label in labels:
            cells[label[2]%r].append(label)
        actual=witness=F(0)
        for cell in cells.values():
            for (_,_,a,x),(_,_,b,y) in product(cell,repeat=2):
                if a==b:
                    continue
                weight=loss_value((0,0,0),CLASS,score,(STATES[x],a%120),(STATES[y],b%120))
                term=weight*F(integer_availability(L,U,max(a,b)),(U-L)*grid.size**2)
                actual+=term
                if {a,b}=={s,t}:
                    witness+=term
        parts=loss_parts((0,0,0),CLASS,score,masses,per_d,e_d,tr)
        other=loss_parts((0,0,2),CLASS,score,masses,per_d,e_d,tr)
        ell=axis_clock(3,r)[1]
        ideal=max(parts[0],other[0])/ell
        assert 4*ideal<witness<=actual<=(parts[0]+parts[1])/ell+parts[2]
        print("  Native mod-141941 pair / max limiting row allowance:",
              interval(witness/ideal,witness/ideal,12))
    assert cuts[1][1]-cuts[1][0]==2*t+1


def compare_actual_scale(score):
    B=max(abs(x) for row in score for x in row)
    X=F(2**2048)+F(3,4)
    cuts=((0,X.__floor__()),(X.__floor__(),(2*X).__floor__()))
    for name,(L,U) in zip(("initial","dyadic"),cuts):
        grid=label_grid(U)
        T=isqrt(U)+1
        old=B*tail_surcharge(grid,R,T,4,sum(TAIL_ENVELOPES.values()))
        extra_order,harmonic,far=finite_tail_budget(grid,CLASS,score,R,T,4,TAIL_ENVELOPES)
        blocks=(((T+R-1)//R)-1).bit_length()
        old_harmonic=2*B*(5+2*grid.transient_fraction)*F(grid.D+1,grid.size)*F(3,8)*blocks
        Bnew=extra_order+harmonic+far
        assert F("0.000031255556442")<Bnew and Bnew*4700<old
        print(f"Actual {name} cut at X=2^2048+3/4, W={('2^2048' if L==0 else '2^2048+1')}.")
        print("  Old harmonic allowance:",interval(old_harmonic,old_harmonic,12))
        print("  New harmonic allowance:",interval(harmonic,harmonic,12))
        print("  Old total surcharge:",interval(old,old,12))
        print("  New total surcharge:",interval(Bnew,Bnew,12))
        print("  Old divided by new:",interval(old/Bnew,old/Bnew,8))
    assert cuts[1][1]-cuts[1][0]==2**2048+1


def main(check_order=False):
    if not __debug__:
        raise SystemExit("Run without -O so exact checks execute.")
    synthetic_controls()
    if check_order:
        recheck_envelopes()
        print("Pinned weighted order recurrence verified.")
    _,_,score=frozen_score()
    native_controls(score)
    compare_actual_scale(score)
    print("The unequal-shift analytic remainder remains a separate parameter.")


if __name__=="__main__":
    parser=ArgumentParser()
    parser.add_argument("--recheck-order",action="store_true",help="Replay the pinned order-envelope arithmetic")
    main(parser.parse_args().recheck_order)
