"""Exact replay of the adaptive Rankin and class-8 onset budget."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt, lcm, prod

from arithmetic import lower_upper_mu
from finite_arithmetic import (
    axis_clock, axis_tv, ceil_root, label_grid, prime_divisors, square_sum_bound,
)
from frozen_input import frozen_score, small_labels
from native_tail import TYPES, type_info, typed_harmonic
from pair_input import divisor_weight, valuations
from phase_model import DIRECTED_SCALE, PREFIX_CUTOFF, kernel_tables, prefix_matrix
from ray_optimizer import contract, negated, upper_margin
from signed_tail import features
from tail_reference import TAIL_ENVELOPES
from transfer_input import CLASS, COARSE_CAP

OLD_FLOOR=F("0.86825158351209355")
DROP_LO=F("0.000031255556441")
DROP_HI=F("0.000031255556442")
TARGET=F(217,250)
TINY=F(1,2**80)


def interval(q,places=18):
    scale=10**places
    lo,hi=(q*scale).__floor__(),(q*scale).__ceil__()
    def fmt(n):
        x,y=divmod(abs(n),scale)
        return f"{'-' if n<0 else ''}{x}.{y:0{places}d}"
    return f"[{fmt(lo)}, {fmt(hi)}]"


def show(name,value):
    print(name,interval(value),flush=True)


def cutoff_power(q):
    return (q+2)*(5*q+8)


def clock_charge(r):
    M=lcm(120,r)
    h,p=axis_clock(3,M)
    j,k=axis_clock(5,M)
    for base,head,period,tag in ((3,h,p,4),(5,j,k,2)):
        reduced=M//base**head
        assert reduced%base and period%tag==0
        assert pow(base,period,reduced)==1
        assert all(pow(base,period//a,reduced)!=1 for a in prime_divisors(period))
    return 5+F(5,3)*(h+F(p,4))+F(5,2)*(j+F(k,4))


def prefix_charges():
    weight=coefficient=F(0)
    count=0
    for r in range(1,PREFIX_CUTOFF+1):
        b,i,k=valuations(r)
        a=divisor_weight(r,b)
        if not a or i==1 or k==1:
            continue
        weight+=a
        coefficient+=a*(24+4*clock_charge(r))
        count+=1
    assert count==1506 and clock_charge(1)==F(145,12)
    assert F(221)<coefficient<F(222) and weight<F(1)
    show("Exact prefix total divisor weight",weight)
    show("Exact prefix coefficient before 2 B_S",coefficient)
    return weight,coefficient


def root_rankin_upper(p,q):
    M=2**32
    d=q+2
    up=ceil_root(M**d//p**(d-1)+1,d)
    assert (up-1)**d*p**(d-1)<=M**d<up**d*p**(d-1)
    return F(up,M)


def rankin_controls():
    # A real native gap with a nonempty tail, and a shorter cutoff
    # to test the same fractional power outside its asymptotic regime.
    for s,t in ((28,268),(28,15628),(8,567772)):
        h=t-s
        B=t.bit_length()-1
        q=B.bit_length()-1
        P=prod(1/(1-root_rankin_upper(p,q)) for p in prime_divisors(h))
        assert P<4*(B+2)**4
        short=2**(q+2)
        divisors=set()
        for d in range(1,isqrt(h)+1):
            if h%d==0:
                divisors.update((d,h//d))
        direct=sum(F(1,r) for r in divisors if r>short)
        assert direct>0 and direct<=P/2
    assert 3+5**2==28 and 3**5+5**2==268 and 3+5**6==15628
    assert 3**11+5**8==567772
    print("Three native nonempty reciprocal tails and directed fractional powers PASS.",flush=True)


def finite_controls():
    for r in (1,16,25,27,4093):
        M=lcm(120,r)
        for base in (3,5):
            h,p=axis_clock(base,M)
            for n in (1,2,h+1,h+p//2,h+p,h+2*p+1):
                assert axis_tv(n,h,p)<=F(h+F(p,4),n)
    for X in (F(2**40)+F(1,4),F(2**40)+F(3,4),F(2**43-1)+F(3,4)):
        L=X//1
        for lo,U in ((0,L),(L,(2*X)//1)):
            g=label_grid(U)
            B=U.bit_length()-1
            W=U-lo
            assert W>=F(U,2)
            assert g.size>=F(6*B*B,25)
            assert g.deleted_fraction<=F(5,B) and g.transient_fraction<=F(5,B)
            assert F(g.shift_sum,W*g.size)<=F(12,B)
            labels=small_labels(U)
            assert len(labels)==g.size
            repeats=sum(n*n for n in Counter(s for _,_,s,_ in labels).values())
            assert F(repeats,g.size**2)<=F(8,B**2)
            assert square_sum_bound(U)<=5*B*U
            f,ds,_,e,_,_=features(g)
            assert e<=F(2,B) and max(ds)<=F(1,B)
            assert max(max(F(0),p-F(1,8)) for p in f.values())<=F(11,B)
    print("Exact cycle remainders, native fiber capacities, repeats and both integer widths PASS.",flush=True)


def growth_controls():
    # Extends the old conductor product argument to all q >= 26.
    q=26
    assert q+1<=4*(q//2)
    assert 104*2**(q//2)<=2**(q-6)
    assert 54+5*(q+2)<=2**(q-6) and 53+q+2<=2**(q-6)
    assert 2**(q-6)>=5 and 2**q//32>=81 and 2**q//2>=99
    assert 2**q-1>=46
    # L(q)=5q^2+18q+16, so 2(L(q)-12)-(L(q+1)-12)
    # =5q^2+8q-19, positive and increasing for q>=2.
    for j in (2,q,28,29,30):
        assert 2*(cutoff_power(j)-12)-(cutoff_power(j+1)-12)==5*j*j+8*j-19
        assert 5*j*j+8*j>19
    assert 3**5<2**8 and 5**3<2**7 and 5>2**2
    assert F(15,8)*F(25,6)<8
    assert 3*F(17,16)*F(5,3)+F(5,2)*F(25,24)*F(5,2)<12
    assert 8*3600*13<2**19 and PREFIX_CUTOFF==4096
    assert sum(TAIL_ENVELOPES.values())<1
    print("All-block growth inequalities, first-moment constants and conductor start PASS.",flush=True)


def score_caps(score,tables):
    B_S=max(abs(x) for row in score for x in row)
    M={}
    for typ in TYPES:
        highest=[]
        for weights,kernels in zip(score,tables[typ]):
            adverse=sorted(max(F(0),-s*k/720) for s,k in zip(weights,kernels))
            highest.append(sum(adverse[-2:]))
        M[typ]=max(highest)
    return B_S,M


def errors(q,cap,weight,coefficient):
    B=2**q
    B_S,M=cap
    H=sum((M[typ]/B+40*B_S/B**2)*type_info(typ)[2]*
          typed_harmonic(typ,12,cutoff_power(q)) for typ in TYPES)
    return {
        "prefix":2*B_S*(coefficient/B+8*weight/B**2),
        "physical repeat":80*B_S/B,
        "finite order surplus":372*B_S*sum(TAIL_ENVELOPES.values())/B,
        "typed harmonic":H,
        "far reciprocal":3*B_S/B,
        "unequal-shift analytic":TINY,
    }


def compare(q,f,bases,caps,weightsum,coefficient):
    B=2**q
    first=2*(12+clock_charge(1))/B+TINY
    mu_lo,mu_hi=lower_upper_mu()
    mlo,mhi=f*mu_lo-first,f*mu_hi+first
    assert mlo>0
    eD,eZ,eV=(errors(q,cap,weightsum,coefficient) for cap in caps)
    D,Z,V=bases
    Dlo,Zhi,Vhi=D-sum(eD.values()),Z+sum(eZ.values()),V+sum(eV.values())
    relative_room=Dlo-Zhi*(1-(mlo/mhi)**2)
    floor=mlo**2/Vhi
    class_floor=60*floor/(1+F(1,2**40))
    historic_top=(f*mu_hi)**2/(COARSE_CAP-DROP_HI)
    budget=60*mlo**2/(TARGET*(1+F(1,2**40)))-V
    assert q>=26
    print(f"Block floor q={q}, B>=2^{q}, adaptive cutoff exponent {cutoff_power(q)} at its first block.",flush=True)
    show("  Uniform first-moment absolute allowance",first)
    for what,val in eV.items():
        show(f"  Weighted {what} allowance",val)
    show("  Room for the total weighted finite budget at 86.8%",budget)
    show("  Room left at 86.8% after all costs",budget-sum(eV.values()))
    show("  Remaining actual finite relative-quotient margin",relative_room)
    show("  Full-denominator support lower certificate",floor)
    show("  Class-8 support lower certificate",class_floor)
    assert eV["prefix"]==max(eV.values())
    assert relative_room>0 and floor>historic_top
    return class_floor


def main():
    assert __debug__ and COARSE_CAP==F("0.002315202")
    finite_controls()
    rankin_controls()
    growth_controls()
    weight,coefficient=prefix_charges()
    f,v,S=frozen_score()
    assert f==F(7,480) and 0<min(v)<=max(v)<2
    Z=tuple(tuple(F(-1) for _ in v) for _ in v)
    V=tuple(tuple(-a*b for b in v) for a in v)
    tables=kernel_tables(CLASS)
    P=prefix_matrix(tables)
    scores=(S,Z,V)
    comparisons=[contract(P,s)-upper_margin(tables,TAIL_ENVELOPES,negated(s),DIRECTED_SCALE)
                 for s in scores]
    assert DROP_LO<=comparisons[0]<=DROP_HI
    D,Z0,V0=comparisons
    bases=(D,-Z0,-V0)
    caps=tuple(score_caps(score,tables) for score in scores)
    assert all(B_S<=4 for B_S,_ in caps)
    show("Limiting weighted second-moment cap",bases[2])
    at28=compare(28,f,bases,caps,weight,coefficient)
    at29=compare(29,f,bases,caps,weight,coefficient)
    at30=compare(30,f,bases,caps,weight,coefficient)
    assert at28<TARGET<at29<OLD_FLOOR<at30
    assert at30>F(1737,2000)
    print("Every real X >= 2^(2^29) clears 86.8% on both cuts.",flush=True)
    print("Every real X >= 2^(2^30) clears 86.85% and the prior 86.82515% guarantee.",flush=True)
    print("The q=28 budget falls short of 86.8%; the current prefix allowance is the largest line.",flush=True)


if __name__=="__main__":
    main()
