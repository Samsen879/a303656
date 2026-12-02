"""One-sided prefix charges from exact positive and negative fibre masses."""

from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product
from math import lcm,prod

from finite_arithmetic import axis_clock, integer_availability, powers
from pair_input import STATES, compatible, divisor_weight, kernel_numerator, valuations
from phase_model import PREFIX_CUTOFF
from projected_prefix import BASES, HIGHER_SUBSETS, axis_laws, surviving_period
from signed_endpoint import native_signed_checks
from signed_tail import TYPES
from transfer_input import CLASS, phase_tag

SCALE = {3:F(5,3),5:F(5,2)}
HEIGHT_SCALE = 2**32
INDEX = {x:i for i,x in enumerate(STATES)}
RECORDS = {
    (phase_tag(c,d),(3**c+5**d)%120)
    for c,d in product(range(5),range(3))
}


def signed_kernel(typ,score,left,right):
    x,s=left
    y,t=right
    if not compatible(*typ,s,t):
        return F(0)
    return score[INDEX[x]][INDEX[y]]*F(kernel_numerator(*typ,CLASS,s,t),720)


def heights(typ,score):
    values=[signed_kernel(typ,score,x,y) for x,y in product(RECORDS,repeat=2)]
    true = max(F(0),-min(values)),max(F(0),max(values))
    rounded = tuple(F((HEIGHT_SCALE*x).__ceil__(),HEIGHT_SCALE) for x in true)
    assert all(0<=b-a<F(1,HEIGHT_SCALE) for a,b in zip(true,rounded))
    return rounded


def masses(h,p,heads,m,k,j):
    """Positive and negative mass numerators in units of the period p."""
    width=h+j
    return heads*p+k*max(0,p-width),(m-k)*width+k*max(0,width-p)


def fibre_vertices(base,r):
    """All corners needed to maximize either sign-weighted mass on one fibre."""
    h,p=axis_clock(base,lcm(120,r))
    heads=Counter()
    stable=defaultdict(list)
    z=1%r
    for e in range(h+p):
        if e<h:
            heads[z]+=1
        else:
            stable[z].append(e-h+1)
        z=z*base%r
    vertices={(0,0)}
    for z in heads.keys()|stable.keys():
        hits=stable[z]
        start=0
        for k,stop in enumerate(hits+[p]):
            if start<stop:
                candidates=(start,stop-1)
                if start<p-h<stop-1:
                    candidates+=(p-h,)
                vertices.update(masses(h,p,heads[z],len(hits),k,j) for j in candidates)
            start=stop
    return h,p,vertices


def charges(base,r,negative,positive):
    """Directed cost for each external sign, and a one-sided comparison ablation."""
    h,p,vertices=fibre_vertices(base,r)
    den=lcm(negative.denominator,positive.denominator)
    u=int(den*negative)
    v=int(den*positive)
    forward=max(u*x+v*y for x,y in vertices)
    reverse=max(v*x+u*y for x,y in vertices)
    absolute=max(u,v)*max(x+y for x,y in vertices)
    beta=SCALE[base]
    return (2*beta*(h+F(p,4)), beta*F(forward+reverse,2*p*den),
            beta*F(absolute,p*den))


def coefficient_table(score):
    """(range and absolute fibre, sign-balanced exact directed fibre), by degree."""
    bounds={typ:heights(typ,score) for typ in TYPES}
    absolute=[F(0)]*3
    balanced=[F(0)]*3
    for r in range(1,PREFIX_CUTOFF+1):
        b,i,k=valuations(r)
        weight=divisor_weight(r,b)
        if not weight or i==1 or k==1:
            continue
        typ=min(b,4),min(i,2),min(k,2)
        u,v=bounds[typ]
        rows=[charges(base,r,u,v) for base in (3,5)]*2
        periods=[axis_clock(base,r)[1] for base in BASES]
        for degree,subsets in HIGHER_SUBSETS.items():
            for indices in subsets:
                variation=prod(rows[i][0] for i in indices)
                divisor=surviving_period(indices,periods)
                a=max(u,v)*variation/divisor
                d=F(u+v,2)*variation/divisor
                for i in indices:
                    remaining=prod(rows[j][0] for j in indices if j!=i)
                    a=min(a,rows[i][2]*remaining)
                    d=min(d,rows[i][1]*remaining)
                absolute[degree-2]+=weight*a
                balanced[degree-2]+=weight*d
    assert all(0<=b<=a for a,b in zip(absolute,balanced))
    return tuple(absolute),tuple(balanced),bounds


def native_controls(weights,score,bounds):
    native_signed_checks(weights,score)
    # Equality of signs is essential on the external product, and a signed
    # projected cancellation can hide distinct marked kernel contributions.
    f=(F(1),F(-1))
    kernel=(-2,0)
    total=sum(x*y for x,y in zip(f,kernel))
    assert total==-2 < -F(1)
    fibre=[(e,w) for e,w in axis_laws(5,840,6)[1] if pow(5,e,7)==1]
    assert sum(w for e,w in fibre)==0
    calculated=sum(w*signed_kernel((0,0,0),score,(28,(3+5**e)%120),(32,32))
                   for e,w in fibre)
    assert calculated>0

    # Independent exhaustive ordered remainders validate the corner maxima.
    for r,base in product((1,7,9,13,16,25),(3,5)):
        M=lcm(120,r)
        h,p,corners=fibre_vertices(base,r)
        checks=set()
        for n in range(h,h+p):
            pos,neg=Counter(),Counter()
            for e,w in axis_laws(base,M,n)[1]:
                bin=pos if w>0 else neg
                scaled=abs(w)*p*n
                assert scaled.denominator==1
                bin[pow(base,e,r)]+=int(scaled)
            checks.update((pos[z],neg[z]) for z in pos.keys()|neg.keys())
        assert corners-{(0,0)} <= checks
        for u,v in ((0,1),(1,0),(1,4),(4,1),(2,3),(3,2)):
            assert max(u*x+v*y for x,y in checks)==max(u*x+v*y for x,y in corners)

    X=F(723,4)
    signs=set()
    for L,U in ((0,X//1),(X//1,(2*X)//1)):
        assert U-L in (180,181)
        assert integer_availability(L,U,U)==1 and integer_availability(L,U,U+1)==0
        for r in (7,9,16):
            M=lcm(120,r)
            ns=[len(powers(b,U)) for b in BASES]
            laws=[axis_laws(b,M,n) for b,n in zip(BASES,ns)]
            periods=[axis_clock(b,r)[1] for b in BASES]
            variation=[sum(abs(w) for _,w in law[1]) for law in laws]
            b,i,k=valuations(r)
            typ=min(b,4),min(i,2),min(k,2)
            u,v=bounds[typ]
            f=[charges(base,r,u,v)[1]/(SCALE[base]*n) for base,n in zip(BASES,ns)]
            for subsets in HIGHER_SUBSETS.values():
                for indices in subsets:
                    choices=[laws[i][i in indices] for i in range(4)]
                    result=F(0)
                    for (c,a),(d,b),(e,x),(g,y) in product(*choices):
                        s,t=pow(3,c,M)+pow(5,d,M),pow(3,e,M)+pow(5,g,M)
                        if (s-t)%r==0:
                            result+=a*b*x*y*signed_kernel(
                                typ,score,(phase_tag(c,d),s%120),(phase_tag(e,g),t%120))
                    cap=min(F(u+v,2)*prod(variation[i] for i in indices)
                        /surviving_period(indices,periods),
                        *(f[i]*prod(variation[j] for j in indices if i!=j) for i in indices))
                    assert -cap<=result<=cap
                    if result:
                        signs.add(1 if result>0 else -1)
    assert signs=={-1,1}
    print("Exact corner maxima, two physical cuts, signed directions and the missing-balance control PASS.")
