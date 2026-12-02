"""Finite signed-tail surcharge, using active rows and divisor types."""
from bisect import bisect_right
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd

from finite_arithmetic import axis_clock, ceil_root, powers
from pair_input import STATES, compatible, kernel_numerator
from transfer_input import phase_tag


TYPES=tuple(product((0,4),(0,2),(0,2)))


def largest_three(losses):
    ordered=sorted(range(len(losses)),key=lambda i:(losses[i],i),reverse=True)
    a,b,c=ordered[:3]
    return a,b,losses[a],losses[b],losses[c]


def bounded_row(losses,total_cap,component_caps):
    """Bound a nonnegative loss row on jointly capped residue masses."""
    a,b,L1,L2,L3=largest_three(losses)
    return L3*total_cap+(L1-L3)*component_caps[a]+(L2-L3)*component_caps[b]


def features(grid):
    U,N=grid.U,grid.size
    p3,p5=powers(3,U-1),powers(5,U-1)
    ds,cs={},{}
    for c,d in product(range(1,5),range(1,3)):
        x=phase_tag(c,d)
        dmax=bisect_right(p5,U-3**c)-1
        cmax=bisect_right(p3,U-5**d)-1
        ds[x]=max(0,(dmax-d)//2+1)
        cs[x]=max(0,(cmax-c)//4+1)
    # An endpoint feature records its original tag and its actual shift mod 120.
    transients=Counter((phase_tag(0,d),(1+b)%120) for d,b in enumerate(p5))
    transients.update((phase_tag(c,0),(a+1)%120) for c,a in enumerate(p3) if c)
    assert sum(transients.values())==grid.transients
    masses={x:F(n,N) for x,n in zip(STATES,grid.good_counts)}
    return (masses,tuple(F(ds[x],N) for x in STATES),tuple(F(cs[x],N) for x in STATES),
            F(len(p5),N),F(len(p3),N),{key:F(n,N) for key,n in transients.items()})


def loss_value(typ, physical_class, score, left, right):
    x,s=left
    y,t=right
    val=kernel_numerator(*typ,physical_class,s,t) if compatible(*typ,s,t) else 0
    return max(F(0),-score[STATES.index(x)][STATES.index(y)]*F(val,720))


def loss_parts(typ,physical_class,score,masses,per_d,e,transients):
    """Return the old pinned numerator, extra order numerator, harmonic coefficient."""
    delta={x:max(F(0),masses[x]-F(1,8)) for x in STATES}
    pinned=overflow=harmonic=F(0)
    for y in STATES:
        losses=tuple(loss_value(typ,physical_class,score,(x,x),(y,y)) for x in STATES)
        a,b,L1,L2,L3=largest_three(losses)
        pinned+=(L1+L2)/16
        overflow+=delta[y]*(L1+L2)/2
        overflow+=4*masses[y]*((L1-L3)*delta[STATES[a]]+(L2-L3)*delta[STATES[b]])
        harmonic+=masses[y]*(L3*e+(L1-L3)*per_d[a]+(L2-L3)*per_d[b])
    endpoints=set(transients)|{(x,x) for x in STATES if masses[x]}
    transient=F(0)
    for endpoint,mass in transients.items():
        row=max(loss_value(typ,physical_class,score,endpoint,target) for target in endpoints)
        col=max(loss_value(typ,physical_class,score,target,endpoint) for target in endpoints)
        transient+=mass*(row+col)
    return pinned,overflow+transient,harmonic+e*transient


def both_fiber_bound(r,masses,per_d,per_c,e_d,e_c):
    ell3,ell5=axis_clock(3,r)[1],axis_clock(5,r)[1]
    cap=min(1/F(ell3)+e_d,1/F(ell5)+e_c)
    tag_caps=tuple(min(gcd(4,ell3)*masses[x]/ell3+ed,
                       gcd(2,ell5)*masses[x]/ell5+ec)
                   for x,ed,ec in zip(STATES,per_d,per_c))
    return cap,tag_caps


def progression_harmonic_bound(R,T,divisor):
    lo,hi=R//divisor,T//divisor
    if hi<=lo:
        return F(0)
    if lo==0:
        return F(1+(hi-1).bit_length(),divisor)
    factor=(hi+lo-1)//lo
    return F((factor-1).bit_length(),divisor)


def finite_tail_budget(grid,physical_class,score,R,T,k,envelopes):
    masses,per_d,_,e,_,transients=features(grid)
    parts={typ:loss_parts(typ,physical_class,score,masses,per_d,e,transients) for typ in TYPES}
    extra_order=sum(envelopes[b,i]*max(parts[b,i,k5][1] for k5 in (0,2))
                    for b,i in envelopes)
    harmonic=F(0)
    for b,i,k5 in TYPES:
        divisor=(16 if b else 1)*(9 if i else 1)*(25 if k5 else 1)
        weight=F(3,8) if b else F(1,16)
        harmonic+=parts[b,i,k5][2]*weight*progression_harmonic_bound(R,T,divisor)
    # The old high-divisor bound is deliberately held fixed.
    B=max(abs(x) for row in score for x in row)
    if T>=grid.U:
        far=F(0)
    else:
        far=2*B*F(3,8*T)*(2*k)**(2**k)*ceil_root(grid.U,k)
    return extra_order,harmonic,far
