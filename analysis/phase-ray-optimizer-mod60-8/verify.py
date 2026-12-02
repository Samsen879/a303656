"""Transfer the joint eight-phase method to exactly one new physical class."""
from fractions import Fraction as F
from itertools import product
from math import isqrt
import argparse

from arithmetic import interval, lower_upper_mu
from pair_input import STATES, joint_counts, kernel_numerator
from phase_model import DIRECTED_SCALE, center, first_profile, kernel_tables, prefix_matrix
from ray_optimizer import contract, lower_contraction, optimize_ray, sym_outer, upper_margin
from tail_reference import TAIL_ENVELOPES, recheck_envelopes

CLASS = 8
COARSE_CAP = F("0.002315202")
EVEN_EVEN = frozenset((34,106))
EVEN_ODD = frozenset((14,86))
ODD_ODD = frozenset((8,32))
ODD_EVEN = frozenset((28,52))
RAW_SCORES = {
    "even-even": tuple(F(x in EVEN_EVEN) for x in STATES),
    "even-even versus even-odd": tuple(F(int(x in EVEN_EVEN)-int(x in EVEN_ODD)) for x in STATES),
}


def norm_count(k):
    if k<0:
        return 0
    return sum((b:=isqrt(rest:=k-a*a))**2==rest and b>=a for a in range(isqrt(k//2)+1))


def phase_tag(c,d):
    return (3**((c-1)%4+1)+5**((d-1)%2+1))%120


def native_controls(tables, proportions, weights):
    assert proportions[STATES.index(8)]/proportions[STATES.index(32)]==F(9,4)
    eo=[STATES.index(x) for x in EVEN_ODD]
    ee=[STATES.index(x) for x in EVEN_EVEN]
    old_a=[STATES.index(x) for x in ODD_ODD]
    old_b=[STATES.index(x) for x in ODD_EVEN]
    assert all(M[x][y]==0 for M in tables.values() for x,y in product(eo,ee))
    assert any(M[x][y]>0 for M in tables.values() for x,y in product(old_a,old_b))

    counts,den=joint_counts(25)
    joint=F(sum(a*b for a,b in zip(counts[8],counts[28])),den**2)
    marginals=[sum(counts[x][r] for x in STATES) for r in range(25)]
    factorized=F(sum(a*a for a in marginals),64*den**2)
    assert joint==F(1,320) and factorized==F(1,1280)
    assert kernel_numerator(0,0,2,CLASS,8,28)>0
    print("Mod-25 split-prime control at tags (8,28): joint 1/320, factored 1/1280.")

    X=F(301,4)
    U=(2*X).__floor__()
    labels=[(c,d,3**c+5**d) for c,d in product(range(6),repeat=2) if 3**c+5**d<=U]
    assert 3**6+1>U and 5**6+1>U
    tags=[STATES.index(phase_tag(c,d)) for c,d,_ in labels]
    dup=[(c,d,STATES[t]) for (c,d,s),t in zip(labels,tags) if s==28]
    assert dup==[(1,2,28),(3,0,52)]
    target=[]
    count_pairs_at_28=0
    score=tuple(tuple(1-x*y for x in weights) for y in weights)
    for lower,upper in ((F(0),X),(X,2*X)):
        for n in range(lower.__floor__()+1,upper.__floor__()+1):
            if n%60!=CLASS and n!=28:
                continue
            residues=[norm_count(n-s) for _,_,s in labels]
            if n==28:
                count_pairs_at_28 += sum(residues[p]*residues[q] for p,q in product(range(len(labels)),repeat=2)
                                         if {labels[p][2],labels[q][2]}=={26,28})
                continue
            target.append(n)
            by_phase=[0]*len(STATES)
            for x,count in zip(tags,residues):
                by_phase[x]+=count
            A=sum(by_phase)
            weighted=sum(a*w for a,w in zip(by_phase,weights))
            assert (weighted>0)==(A>0)
            assert all(not by_phase[x]*by_phase[y] for x,y in product(eo,ee))
            outer=tuple(tuple(a*b for a in by_phase) for b in by_phase)
            assert A*A-weighted**2==contract(outer,score)
            if n==8:
                assert A==3 and sum(by_phase[t] for t in eo)==1
            if n==68:
                assert sum(by_phase[t] for t in ee)>0 and not any(by_phase[t] for t in eo)
    assert count_pairs_at_28==4 and target==[8,68,128]
    print("Both physical cuts, shifted zero block and distinct phase tags of shift 28 checked.")


def exact_ray_controls():
    M=((F(2),F(0)),(F(0),F(1)))
    g=(F(1),F(-1))
    assert optimize_ray(M,{}, {},g,F(1,2),1)==(F(1,3),F(1,3),1)
    # Two alternative loss types meet at t=1/8. The maximum is at the join.
    M=((F(5),F(0)),(F(0),F(1)))
    g=(F(1),F(-2))
    tables={(0,0,0):((0,3),(3,0)),(0,0,2):((0,0),(0,1))}
    assert optimize_ray(M,tables,{(0,0):F(1)},g,F(1,2),1)==(F(3,64),F(1,8),2)
    print("Ray controls: interior stationary point and a loss-envelope switch.")


def main(check_order=False):
    if not __debug__:
        raise SystemExit("Run without -O so all exact controls execute.")
    exact_ray_controls()
    if check_order:
        recheck_envelopes()
        print("Pinned order-envelope recurrence and four directed bounds verified.")
    mlo,mhi=lower_upper_mu()
    f,pi=first_profile(CLASS)
    assert f==F(7,480)
    tabs=kernel_tables(CLASS)
    matrix=prefix_matrix(tabs)
    one=tuple(F(1) for _ in STATES)
    ones=tuple(one for _ in STATES)
    assert matrix==tuple(zip(*matrix))
    zlo=contract(matrix,ones)
    zhi=zlo+upper_margin(tabs,TAIL_ENVELOPES,ones,DIRECTED_SCALE)
    assert zhi<COARSE_CAP
    print("Directed total second-moment interval:",interval(zlo,zhi,12))

    bounds={}
    for name,raw in RAW_SCORES.items():
        g=center(raw,pi)
        assert sum(a*b for a,b in zip(g,pi))==0
        hlo=lower_contraction(matrix,tabs,TAIL_ENVELOPES,sym_outer(g,one),DIRECTED_SCALE)
        var=sum(a*x*x for a,x in zip(pi,g))
        assert hlo>0 and var>0
        drop,step,pieces=optimize_ray(matrix,tabs,TAIL_ENVELOPES,g,1/(2*max(g)),DIRECTED_SCALE)
        assert 0<drop<zlo and 0<step<1/(2*max(g))
        weights=tuple(1-step*x for x in g)
        assert min(weights)>F(1,2) and sum(a*b for a,b in zip(weights,pi))==1
        bounds[name]=hlo,var,drop,weights
        print(name)
        print("  Exact optimum step bracket:",interval(step,step,12))
        print("  Piece count:",pieces)
        print("  Lower bound for centered mixed moment:",interval(hlo,hlo,15))
        print("  Lower bound for second-moment drop:",interval(drop,drop,15))
        print("  Lower third surplus:",interval(hlo**2/(f*mhi*var),hlo**2/(f*mlo*var),15))

    first=bounds["even-even"]
    h,var,d,weights=bounds["even-even versus even-odd"]
    assert d>first[2] and h*h/var>first[0]**2/first[1]
    native_controls(tabs,pi,weights)
    coarse=f*f/COARSE_CAP
    increment=f*f*d/(COARSE_CAP*(COARSE_CAP-d))
    print("Class coarse support floor on the full denominator:",interval(coarse*mlo**2,coarse*mhi**2,15))
    print("Certified support increment:",interval(increment*mlo**2,increment*mhi**2,15))
    print("Improved class support floor on the full denominator:",
          interval((coarse+increment)*mlo**2,(coarse+increment)*mhi**2,15))
    print("Improved support floor within the class (divide by class mass):",
          interval(60*(coarse+increment)*mlo**2,60*(coarse+increment)*mhi**2,15))


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--recheck-order",action="store_true",help="replay the pinned envelope arithmetic")
    args=parser.parse_args()
    main(args.recheck_order)
