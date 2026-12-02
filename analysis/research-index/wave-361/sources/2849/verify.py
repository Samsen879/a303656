"""Finite conductor-average certificate for the pinned unequal-shift pair error."""
from bisect import bisect_right
from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt

from arithmetic import interval
from completion import divisors
from finite_arithmetic import powers
from frozen_input import frozen_score, small_labels
from ledger import ceil_root_integer, ceil_sqrt_rational
from pair_input import STATES
from transfer_input import phase_tag

SCORE_K=2**77
CLASS_CAP=8*16*2880
TAU_CAP=2**707
PRECISION=2**32


def prime_support(cap):
    """Successive primes through the first one excluded by the primorial cap."""
    primes=[]
    primorial=1
    candidate=2
    while True:
        if all(candidate%p for p in primes if p*p<=candidate):
            if primorial*candidate>cap:
                return primes,primorial,candidate
            primes.append(candidate)
            primorial*=candidate
        candidate+=1


def inverse_three_fourths_upper(n):
    # Integer floor of the fourth root of (PRECISION**4 / n**3), plus one.
    u=isqrt(isqrt(PRECISION**4//n**3))
    assert u**4*n**3<=PRECISION**4<(u+1)**4*n**3
    return F(u+1,PRECISION)


def divisor_envelope(cap):
    primes,primorial,next_prime=prime_support(cap)
    dep=F(1)
    reciprocal=F(1)
    for p in primes:
        x=inverse_three_fourths_upper(p)
        dep*=(1+x)/(1-x)**4
        reciprocal*=F(p,p-1)
    return dep,reciprocal,len(primes),primorial,next_prime


def log_plus_one_upper(n):
    """1+log(n) bounded using ceil(log2(n)) and log(2)<3/4."""
    return 1+F(3*(n-1).bit_length(),4)


def pair_caps(U,initial,dep,reciprocal):
    """Ordered stages, before label weights and the physical W normalization."""
    ell=1 if initial else 2
    c=12 if initial else 20
    radius=ceil_sqrt_rational(F(2*U))
    radius_power=ceil_root_integer(radius**7,4)
    assert 0<U<=2**2049+1 and (U-2)<=2**2049
    assert U//2<=2**2048
    assert radius**2>=2*U and (radius-1)**2<2*U
    assert radius_power**4>=radius**7>(radius_power-1)**4
    mark=min(SCORE_K**2,100*SCORE_K+64)
    conductor_scale=(
        5+3240*12**2*log_plus_one_upper(60*radius)**2*log_plus_one_upper(radius)**3
    )
    return (
        ell*CLASS_CAP*(SCORE_K+mark)*conductor_scale*radius_power*dep,
        ell*CLASS_CAP*F(4*mark,SCORE_K**2)*(2*U)*reciprocal,
        CLASS_CAP*c*radius*(2*log_plus_one_upper(radius)+1)*TAU_CAP,
        128*radius*TAU_CAP,
        2+6*ceil_sqrt_rational(F(U-2)),
        F(TAU_CAP,4),
    )


def tag_counts(U):
    """Full original label counts from monotone power rows with parity tags."""
    fives=powers(5,U)
    counts=Counter()
    for c,first in enumerate(powers(3,U)):
        row=bisect_right(fives,U-first)
        counts[phase_tag(c,0)]+=(row+1)//2
        counts[phase_tag(c,1)]+=row//2
    return tuple(counts[tag] for tag in STATES)


def score_mass(counts,score):
    N=sum(counts)
    return sum(a*b*abs(score[i][j])
               for i,a in enumerate(counts) for j,b in enumerate(counts))/N**2


def tau(n):
    return len(tuple(divisors(n)))


def native_control():
    # The canonical vectors are the pinned (2,652; n=2828) control.
    s,t,n=2,652,2828
    u,v=(15,51),(24,40)
    assert 3**0+5**0==s and 3**3+5**4==t
    assert n%60==8
    for X in (F(n)+F(3,4),F(n,2)+F(1,4)):
        lower,upper=X//1,(2*X)//1
        assert (0<n<=lower) == (X>n)
        assert (lower<n<=upper) == (X<n)
    assert sum(a*a for a in u)==n-s and sum(a*a for a in v)==n-t
    d=(u[0]-v[0],u[1]-v[1])
    w=(u[0]+v[0],u[1]+v[1])
    a,b,c,e=(d[0]+d[1])//2,(d[0]-d[1])//2,(w[1]-w[0])//2,(w[0]+w[1])//2
    assert e==max(map(abs,(a,b,c,e))) and e>0
    # Rotate the actual maximal entry to the positive pivot.
    a,b,c,e=e,-c,-b,a
    g=gcd(a,b)
    A=a//g
    J=a*e-b*c
    Q=gcd(A,15)*A
    # The actual native pivot is both conductor-lifted and singular.
    assert (g,A,J,Q,gcd(A,J//g))==(13,5,325,25,5)
    assert tau(Q)>tau(A) and gcd(A,J//g)>1

    # Divisor weights can be regrouped exactly with any multiplicative weight.
    # Use 1/(gd) in this arithmetic control to preserve exact rational values.
    first=sum(F(tau(f)**2,g*f) for g in divisors(J) for f in divisors(J//g))
    second=sum(F(sum(tau(f)**2 for f in divisors(k)),k) for k in divisors(J))
    assert first==second>1

    # Directed tests of the summed gcd majorant in four nonempty ranges.
    # The fourth-root enclosures make both sides rational.
    for z in (1,5,25,64):
        direct=sum(tau(a)**2*F(gcd(a,J),1)*inverse_three_fourths_upper(gcd(a,J))
                   for a in range(1,z+1))
        h=sum(F(1,a) for a in range(1,z+1))
        envelope=z*h**3*sum(tau(d)**2*inverse_three_fourths_upper(d) for d in divisors(J))
        assert direct<=envelope
    print(f"native singular pivot (g,A,J,Q)=({g},{A},{J},{Q}); divisor regrouping {first}")


def main():
    native_control()
    for U in (28,32,64,128):
        reference=Counter(STATES[x] for _,_,_,x in small_labels(U))
        assert tag_counts(U)==tuple(reference[t] for t in STATES)
    duplicate=[(c,d,x) for c,d,s,x in small_labels(128) if s==28]
    assert [(c,d) for c,d,_ in duplicate]==[(1,2),(3,0)]
    assert duplicate[0][2]!=duplicate[1][2]
    _,_,score=frozen_score()
    B=max(abs(s) for row in score for s in row)
    assert B>1
    X=F(2**2048)+F(3,4)
    cuts=((0,X//1),(X//1,2*X//1))
    assert tuple(U-L for L,U in cuts)==(2**2048,2**2048+1)
    dep,reciprocal,count,primorial,pnext=divisor_envelope(max(U//2 for L,U in cuts))
    assert count==233 and pnext==1481
    assert primorial<=2**2048<primorial*pnext
    assert dep<2**39 and reciprocal<16
    print("233-prime support cap; double-gcd envelope < 2^39, reciprocal envelope < 16")
    b=(4/F(1,32)).__ceil__()
    assert b==128 and (2*b).bit_length()-1==8
    assert 2048*F(31,32)-2049==-65
    for initial,(L,U) in enumerate(cuts):
        counts=tag_counts(U)
        N=sum(counts)
        mass=score_mass(counts,score)
        assert 0<mass<=B
        charges=pair_caps(U,initial==0,F(2**39),F(16))
        contracted=tuple(mass*c/(U-L) for c in charges)
        result=sum(contracted)
        assert result<F(1,2**40)
        assert result<F("0.000031255556441")
        print(f"{'initial' if initial==0 else 'dyadic'} cut: N={N}, tag counts={counts}")
        print("  absolute frozen-score mass",interval(mass,mass,15))
        print("  completion",interval(contracted[0],contracted[0],23))
        print("  wedge cover",interval(contracted[1],contracted[1],23))
        print("  total unequal-shift allowance",interval(result,result,23))
        print("  published uniform allowance > 2^(32*2^128-65)")


if __name__=="__main__":
    main()
