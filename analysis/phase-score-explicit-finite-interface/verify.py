"""Finite perturbations of the frozen class-8 mixed witness score."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt

from arithmetic import interval, lower_upper_mu
from finite_arithmetic import (
    axis_clock, first_moment_cost, integer_availability, label_grid, moment_certificate,
    pair_prefix_cost, phase_tv, powers, square_sum_bound, tail_surcharge,
)
from pair_input import STATES, divisor_weight, joint_counts, kernel_numerator, valuations
from phase_model import DIRECTED_SCALE, center, first_profile, kernel_tables, prefix_matrix
from polygon_certificate import active_tail, add_matrix, coefficients, inner, weights
from ray_optimizer import lower_contraction
from tail_reference import TAIL_ENVELOPES, recheck_envelopes
from transfer_input import CLASS, RAW_SCORES, norm_count, phase_tag

PREFIX=4096


def frozen_score():
    f,pi=first_profile(CLASS)
    dims=tuple(center(raw,pi) for raw in RAW_SCORES.values())
    tables=kernel_tables(CLASS)
    P=prefix_matrix(tables)
    seed=(F(-3,20),F(9,20))
    v0=weights(dims,seed)
    loss=tuple(tuple(a*b-1 for a in v0) for b in v0)
    T,_=active_tail(tables,TAIL_ENVELOPES,DIRECTED_SCALE,loss)
    h,j,a,b,c=coefficients(add_matrix(P,T),dims)
    det=a*c-b*b
    assert a>0 and det>0
    # Published stationary point, computed algebraically from the pinned branch.
    point=((c*h-b*j)/det,(a*j-b*h)/det)
    v=weights(dims,point)
    assert min(v)>0 and inner(pi,v)==1
    score=tuple(tuple(1-a*b for a in v) for b in v)
    d=lower_contraction(P,tables,TAIL_ENVELOPES,score,DIRECTED_SCALE)
    assert F("0.000031255556441")<d<F("0.000031255556442")
    assert d==inner((h,j),point)
    print("Frozen published square drop:",interval(d,d,15))
    return f,v,score


def small_labels(U):
    return [(c,d,a+b,STATES.index(phase_tag(c,d))) for c,a in enumerate(powers(3,U))
            for d,b in enumerate(powers(5,U)) if a+b<=U]


def finite_pair_controls(L,U,v,score):
    grid=label_grid(U)
    labels=small_labels(U)
    N,W=len(labels),U-L
    multiplicity=Counter(s for _,_,s,_ in labels)
    assert N==grid.size and sum(s for _,_,s,_ in labels)==grid.shift_sum
    assert [STATES[i] for _,_,s,i in labels if s==28]==[28,52]
    assert sum(n*n for n in multiplicity.values())<=grid.repeat_pairs
    actual_r2=sum(norm_count(k)**2 for k in range(U+1))
    assert actual_r2<=square_sum_bound(U)
    B=max(abs(x) for row in score for x in row)
    for r in (1,16,25,27,32):
        d,i,k=valuations(r)
        typ=min(d,4),min(i,2),min(k,2)
        if not divisor_weight(r,d) or i==1 or k==1:
            continue
        raw=Counter((s%r,s%120,STATES[tag]) for _,_,s,tag in labels)
        orbit,den=joint_counts(r)
        cycle={(e,x,x):F(orbit[x][e],den) for e,x in product(range(r),STATES)}
        finite={key:F(n,N) for key,n in raw.items()}
        tv=sum(abs(finite.get(key,0)-cycle.get(key,0)) for key in finite.keys()|cycle.keys())/2
        tau=phase_tv(grid,r)
        assert tv<=tau
        prior=F(0)
        for e,x,y in product(range(r),range(len(STATES)),range(len(STATES))):
            u,w=STATES[x],STATES[y]
            prior+=F(orbit[u][e]*orbit[w][e]*kernel_numerator(*typ,CLASS,u,w),den**2*720)*score[x][y]
        actual=loss=F(0)
        for (_,_,s,x),(_,_,t,y) in product(labels,repeat=2):
            if s==t or (s-t)%r:
                continue
            value=F(kernel_numerator(*typ,CLASS,s,t),720)*score[x][y]/N**2
            actual+=value*F(integer_availability(L,U,max(s,t)),W)
            loss+=max(0,-value)
        av=min(F(1),F(2*grid.shift_sum,W*N))
        budget=2*B*(av+F(grid.repeat_pairs,N**2)+2*(2*tau-tau*tau))
        assert abs(prior-actual)<=budget

        # Native single-modulus test of the directed tail correction.
        ell=axis_clock(3,r)[1]
        baseline=F(0)
        for y,z in enumerate(STATES):
            losses=sorted((max(0,-score[x][y]*F(kernel_numerator(*typ,CLASS,u,z),720))
                           for x,u in enumerate(STATES)
                           if (not typ[0] or (u-z)%8==0)
                           and (not typ[1] or (u-z)%3==0)
                           and (not typ[2] or (u-z)%5==0)),reverse=True)
            baseline+=sum(losses[:2])/(16*ell)
        b=grid.transient_fraction
        correction=2*B*((5*grid.overflow+2*b)/ell+(5+2*b)*F(grid.D+1,N))
        assert loss<=baseline+correction
    exact=sum(v[i]*norm_count(n-s) for n in range(L+1,U+1) if n%60==CLASS
              for _,_,s,i in labels)/(W*N)
    f=F(7,480)
    mlo,mhi=lower_upper_mu()
    error=first_moment_cost(grid,L,max(v))
    assert f*mlo-error<=exact<=f*mhi+error
    print(f"Native ({L},{U}] checks: {N} original labels, two at 28, W={W}.")


def synthetic():
    # A=1,3 on two atoms of mass 1/4 each and zero elsewhere.
    atoms=((0,0,F(1,2)),(1,2,F(1,4)),(3,2,F(1,4)))
    assert sum(m*a for a,v,m in atoms)==sum(m*v for a,v,m in atoms)==1
    assert sum(m*a*a for a,v,m in atoms)==F(5,2)
    assert sum(m*(a*a-v*v) for a,v,m in atoms)==F(1,2)
    p=moment_certificate(F(39,40),F(5,2),F(1,2),F(1,20),F(1,20))
    assert p==F(507,1120) and F(2,5)<p<F(1,2)
    print(f"Synthetic perturbed support {p} exceeds its coarse 2/5.")


def run(check_order=False):
    if not __debug__:
        raise SystemExit("Run without -O so the exact controls execute.")
    synthetic()
    if check_order:
        recheck_envelopes()
        print("Pinned order-envelope recurrence verified.")
    f,v,S=frozen_score()
    X=F(301,4)
    cuts=((0,X.__floor__()),(X.__floor__(),(2*X).__floor__()))
    for L,U in cuts:
        finite_pair_controls(L,U,v,S)
    # Modest address computation at a large actual cut, with no norm scan.
    X=F(2**2048)+F(3,4)
    cuts=((0,X.__floor__()),(X.__floor__(),(2*X).__floor__()))
    mu_lo=lower_upper_mu()[0]
    for name,(L,U) in zip(("initial","dyadic"),cuts):
        grid=label_grid(U)
        print(f"Actual {name} window at X=2^2048+3/4, {grid.size} labels.")
        first=first_moment_cost(grid,L,max(v))
        assert first < f*mu_lo/8
        print("  Terminal-strip label TV:",interval(grid.deleted_fraction,grid.deleted_fraction,12))
        tv=phase_tv(grid,25)
        print("  Joint mod-25 label TV upper:",interval(tv,tv,12))
        print("  Weighted first-moment error upper:",interval(first,first,12))
        repeat=F(grid.repeat_pairs*square_sum_bound(U),(U-L)*grid.size**2)
        print("  Repeated-shift moment error per unit score:",interval(repeat,repeat,12))
        prefix=pair_prefix_cost(grid,L,PREFIX)
        print("  Complete fixed-prefix error per unit score:",interval(prefix,prefix,12))
        near=tail_surcharge(grid,PREFIX,isqrt(U)+1,4,sum(TAIL_ENVELOPES.values()))
        print("  Signed tail surcharge per unit score (k=4):",interval(near,near,12))
    assert cuts[1][1]-cuts[1][0]==2**2048+1
    print("Pinned uniform unequal-shift error gives rate, with its constant left as a parameter.")


if __name__=="__main__":
    parser=ArgumentParser()
    parser.add_argument("--recheck-order",action="store_true",help="Replay the pinned order-envelope arithmetic")
    run(parser.parse_args().recheck_order)
