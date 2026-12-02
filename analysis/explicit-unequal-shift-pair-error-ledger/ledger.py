"""Rational finite ledger for the unequal-shift chart errors."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import gcd, isqrt

from boundary import boundary_cap, mod60_components
from completion import ceil_fourth, divisors


D15=24*120
SECTORS=8


def reciprocal_sum(n):
    return sum((F(1,d) for d in divisors(n)),F(0))


def remove_power(n,p):
    exponent=0
    while n%p==0:
        n//=p
        exponent+=1
    return n,exponent


def norm_fiber(p,x):
    return (1 if p==3 else 9) if x%p==0 else 4


def local_weight(p,h,s,t,j):
    _,e=remove_power(h,p)
    fibers=norm_fiber(p,j-s)*norm_fiber(p,j-t)
    if (j-s)%p==(j-t)%p==0:
        assert e>=1
        fibers+=-1+(p*p-1)*sum(F(1,p**i) for i in range(1,e))
    return F(fibers,p*(p*p-1))


def dyadic_class_weight(v,r):
    if v==1:
        return F(1,32) if r in (0,2) else F(0)
    if v==2:
        return (F(1,32),F(1,8),F(0),F(0))[r]
    return (F(1,16)-F(3,8*2**v),F(1,8),F(1,16),F(0))[r]


def coefficient60(s,t,j):
    h=t-s
    assert h>0 and h%2==0
    odd,v=remove_power(h,2)
    reduced=remove_power(remove_power(odd,3)[0],5)[0]
    return (dyadic_class_weight(v,(j-t)%4)*reciprocal_sum(reduced)
            *local_weight(3,h,s,t,j)*local_weight(5,h,s,t,j))


def ceil_root_integer(n,k):
    assert n>=1 and k>=1
    if n==1:
        return 1
    low,high=0,1<<((n.bit_length()+k-1)//k)
    while high-low>1:
        mid=(high+low)//2
        if mid**k>=n:
            high=mid
        else:
            low=mid
    return high


def ceil_sqrt_rational(n):
    assert n>0
    floor=isqrt(n.__floor__())
    return floor+(floor*floor<n)


def rectangle_bound(g,A,J,odd,refined):
    # Q is the actual modulus bound from the pinned chart, including its lift.
    D=gcd(A,15)
    lift=1
    if odd and A%2==0:
        lift=4 if refined else 2
    Q=lift*D*A
    tau=sum(1 for _ in divisors(Q))
    return 5*g+3240*g*tau**2*(1+Q.bit_length())**2*ceil_fourth(A**3*gcd(A,J//g))


def totient_error_bound(Z):
    count=Z.__floor__()
    H=0 if count==0 else 1+(count-1).bit_length()
    return Z*(2*H+1)


@dataclass(frozen=True)
class Ledger:
    completion: F=F(0)
    area: F=F(0)
    totient: F=F(0)
    exceptional_weight: F=F(0)
    actual_boundary: F=F(0)
    availability: F=F(0)

    def as_tuple(self):
        return (self.completion,self.area,self.totient,self.exceptional_weight,
                self.actual_boundary,self.availability)

    def __add__(self,other):
        return Ledger(*(a+b for a,b in zip(self.as_tuple(),other.as_tuple())))

    def total(self):
        return sum(self.as_tuple())


def chart_cost(H,upper_time,nonempty_cuts,odd,refined):
    assert upper_time>=0 and nonempty_cuts in (1,2)
    assert odd or H%2==0
    J=H if odd else H//2
    radius_sq=(2 if odd else 1)*(upper_time+H)
    R=ceil_sqrt_rational(F(radius_sq))
    K=ceil_root_integer(R,8)
    marks=min(K*K,100*K+64)
    G=F(4*marks,K*K)
    g_values=[g for g in divisors(J) if not odd or g%2]
    classes=D15*(16 if refined else 1)
    prefactor=SECTORS*classes
    rect=sum(rectangle_bound(g,A,J,odd,refined) for g in g_values
             for A in range(2,R//g+1))
    area=sum(F(radius_sq,g) for g in g_values)
    totient=sum(g*totient_error_bound(F(R,g)) for g in g_values)
    exceptional=32*(F(1,4) if odd else 1)*sum(g for g in g_values if g<=R)
    return Ledger(
        completion=nonempty_cuts*prefactor*(K+marks)*rect,
        area=nonempty_cuts*prefactor*G*area,
        totient=prefactor*(12 if nonempty_cuts==1 else 20)*totient,
        exceptional_weight=exceptional,
    )


def pair_ledger(s,t,L,U,j=8):
    """Bound the absolute pair error at the original integer cuts."""
    assert isinstance(L,int) and isinstance(U,int) and 0<=L<=U and 2<=s<t and (t-s)%2==0
    total=Ledger()
    if t>U:
        return total
    for _,a,b,lo,hi,m,r in mod60_components(s,t,L,U,j):
        if hi<b:
            continue
        H=(b-a)//2
        cuts=1+(lo>=b)
        total+=chart_cost(H,hi-b,cuts,True,m==60)
        if H%2==0:
            total+=chart_cost(H,hi-b,cuts,False,False)
        total+=Ledger(actual_boundary=boundary_cap(a,b,lo,hi,m,r))
    total+=Ledger(availability=coefficient60(s,t,j)*(L<t<=U))
    return total


def score_allowance(L,U,labels,score,j=8):
    """Price the unequal numerical shifts from all eligible (c,d,shift,tag) labels."""
    labels=tuple(labels)
    assert U>L and labels and all(2<=entry[2]<=U for entry in labels)
    weights={}
    for _,_,s,x in labels:
        for _,_,t,y in labels:
            if s==t:
                continue
            pair=(min(s,t),max(s,t))
            weights[pair]=weights.get(pair,F(0))+abs(score[x][y])
    total=sum(weight*pair_ledger(s,t,L,U,j).total()
              for (s,t),weight in weights.items())
    return F(total,(U-L)*len(labels)**2)
