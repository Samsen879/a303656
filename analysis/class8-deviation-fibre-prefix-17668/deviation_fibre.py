"""Prefix tensor bounds that retain the collision on a deviation axis."""

from fractions import Fraction as F
from itertools import product
from math import lcm,prod

from finite_arithmetic import axis_clock, integer_availability, powers
from mass_prefix import native_controls as retained_controls
from pair_input import STATES, compatible, divisor_weight, kernel_numerator, valuations
from phase_model import PREFIX_CUTOFF
from projected_prefix import BASES, HIGHER_SUBSETS, axis_laws, surviving_period
from transfer_input import CLASS, phase_tag


def fibre_numerator(base,r):
    """Bound n times the absolute deviation mass at a single r-residue."""
    h,p = axis_clock(base,lcm(120,r))
    head,ell = axis_clock(base,r)
    assert h==max(1,head) and p%ell==0
    stable = F(p+h-1,ell)
    # The head projects to distinct nonunit residues if the base divides r.
    return max(F(1),stable) if head else 1+stable


def coefficient_table():
    """Return the min per term, with a chosen stable or deviation axis."""
    bound = [F(0)]*3
    counts = [0]*3
    for r in range(1,PREFIX_CUTOFF+1):
        b,i,k = valuations(r)
        scalar = divisor_weight(r,b)
        if not scalar or i==1 or k==1:
            continue
        norm,fibre,periods = [],[],[]
        for base,factor in ((3,F(5,3)),(5,F(5,2))):
            h,p = axis_clock(base,lcm(120,r))
            norm.append(2*factor*(h+F(p,4)))
            fibre.append(factor*fibre_numerator(base,r))
            periods.append(axis_clock(base,r)[1])
        norm,fibre,periods = norm*2,fibre*2,periods*2
        for degree,subsets in HIGHER_SUBSETS.items():
            for indices in subsets:
                l1 = prod(norm[i] for i in indices)
                old = l1/surviving_period(indices,periods)
                constrained = min(fibre[i]*prod(norm[j] for j in indices if i!=j)
                                  for i in indices)
                bound[degree-2] += scalar*min(old,constrained)
                counts[degree-2] += (constrained<old)
    return tuple(bound),tuple(counts)


def controls(weights):
    retained_controls(weights)
    by_tag = dict(zip(STATES,weights))
    # At base 5, M=840 and n=6 the two atoms over projected residue 1
    # cancel as signed masses but have different local kernel marks.
    r,M,n = 7,840,6
    _,deviation=axis_laws(5,M,n)
    fibre=[(d,a) for d,a in deviation if pow(5,d,r)==1]
    assert fibre == [(0,F(1,6)),(6,F(-1,6))]
    assert sum(a for d,a in fibre)==0 and sum(abs(a) for d,a in fibre)==F(1,3)
    assert 3+1==4 and (3+5**6)%120==28 and (27+5-4)%r==0
    assert phase_tag(1,0)==phase_tag(1,6)==28
    marks=[kernel_numerator(0,0,0,CLASS,(3+5**d)%120,32) for d,a in fibre]
    assert marks == [8,18] and sum(a*k for (_,a),k in zip(fibre,marks))==F(-5,3)
    assert n*sum(abs(a) for d,a in fibre)==fibre_numerator(5,r)
    # Nonunit heads for base 3 project to separate physical fibres.
    assert [pow(3,c,9) for c in range(3)]==[1,3,0]

    X = F(723,4)
    for L,U in ((0,X//1),(X//1,(2*X)//1)):
        assert U-L in (180,181) and integer_availability(L,U,U)==1
        assert integer_availability(L,U,U+1)==0
        for r in (7,9,16,25):
            M=lcm(120,r)
            lengths=[len(powers(base,U)) for base in BASES]
            laws=[axis_laws(base,M,n) for base,n in zip(BASES,lengths)]
            remaining=[axis_clock(base,r)[1] for base in BASES]
            l1=[sum(abs(a) for _,a in dev) for _,dev in laws]
            f=[fibre_numerator(base,r)/n for base,n in zip(BASES,lengths)]
            for axis,((_,dev),base) in enumerate(zip(laws,BASES)):
                bins=[sum(abs(a) for e,a in dev if pow(base,e,r)==z) for z in range(r)]
                assert max(bins)<=f[axis]

            b,i,k=valuations(r)
            typ=min(b,4),min(i,2),min(k,2)
            maximum=2*max(weights)**2
            seen_fourth=False
            for degree,subsets in HIGHER_SUBSETS.items():
                for indices in subsets:
                    factors=[laws[i][i in indices] for i in range(4)]
                    signed = F(0)
                    for (c,a),(d,b),(e,x),(g,y) in product(*factors):
                        s=pow(3,c,M)+pow(5,d,M)
                        t=pow(3,e,M)+pow(5,g,M)
                        if (s-t)%r or not compatible(*typ,s%120,t%120):
                            continue
                        K=F(kernel_numerator(*typ,CLASS,s%120,t%120),720)
                        signed+=a*b*x*y*K*by_tag[phase_tag(c,d)]*by_tag[phase_tag(e,g)]
                    cap=min(
                        prod(l1[i] for i in indices)/surviving_period(indices,remaining),
                        *(f[i]*prod(l1[j] for j in indices if j!=i) for i in indices),
                    )
                    assert abs(signed)<=maximum*cap
                    if degree==4:
                        seen_fourth = signed!=0
            if r==7:
                assert seen_fourth
    print("Both literal cuts, retained positive energy, all three tensor degrees and the lifted-head countercontrol PASS.")
