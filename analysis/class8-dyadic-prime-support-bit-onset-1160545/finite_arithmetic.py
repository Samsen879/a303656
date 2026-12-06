"""Exact arithmetic costs for the two original finite windows."""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt, lcm
from itertools import product

from arithmetic import lower_upper_mu
from pair_input import STATES, divisor_weight, valuations
from transfer_input import phase_tag

RHO_MAX=F(max(sum((a*a+b*b)%60==j for a,b in product(range(60),repeat=2))
              for j in range(60)),60**2)


def powers(base, U):
    result=[1]
    while result[-1]*base<=U:
        result.append(result[-1]*base)
    return result


@dataclass(frozen=True)
class LabelGrid:
    U: int
    C: int
    D: int
    size: int
    deleted: int
    shift_sum: int
    transients: int
    good_counts: tuple

    @property
    def deleted_fraction(self):
        return F(self.deleted,(self.C+1)*(self.D+1))

    @property
    def repeat_pairs(self):
        return self.size+self.D*(self.D+1)

    @property
    def transient_fraction(self):
        return F(self.transients,self.size)

    @property
    def overflow(self):
        return sum(max(F(0),F(n,self.size)-F(1,8)) for n in self.good_counts)


def label_grid(U):
    assert U>=2
    threes,fives=powers(3,U),powers(5,U)
    C,D=len(threes)-1,len(fives)-1
    prefix=[0]
    for value in fives:
        prefix.append(prefix[-1]+value)
    size=shift_sum=transients=0
    good=dict.fromkeys(STATES,0)
    d=D
    for c,left in enumerate(threes):
        while d>=0 and left+fives[d]>U:
            d-=1
        if d<0:
            break
        size+=d+1
        shift_sum+=(d+1)*left+prefix[d+1]
        if c==0:
            transients+=d+1
        else:
            transients+=1
            good[phase_tag(c,1)]+=(d+1)//2
            good[phase_tag(c,2)]+=d//2
    removed=(C+1)*(D+1)-size
    assert 0<=removed<=C+D+1 and sum(good.values())+transients==size
    return LabelGrid(U,C,D,size,removed,shift_sum,transients,tuple(good[x] for x in STATES))


def prime_divisors(n):
    p=2
    while p*p<=n:
        if n%p==0:
            yield p
            while n%p==0:
                n//=p
        p+=1
    if n>1:
        yield n


@lru_cache(maxsize=None)
def axis_clock(base, modulus):
    head=0
    while modulus%base==0:
        modulus//=base
        head+=1
    period=modulus
    for p in prime_divisors(modulus):
        period-=period//p
    for p in prime_divisors(period):
        while period%p==0 and pow(base,period//p,modulus)==1:
            period//=p
    return head,period


def axis_tv(length, head, period):
    q,r=divmod(max(0,length-head),period)
    return 1-r*min(F(q+1,length),F(1,period))-(period-r)*min(F(q,length),F(1,period))


def phase_tv(grid, modulus):
    mod=lcm(modulus,120)
    h3,p3=axis_clock(3,mod)
    h5,p5=axis_clock(5,mod)
    assert p3%4==0 and p5%2==0
    a=axis_tv(grid.C+1,h3,p3)
    b=axis_tv(grid.D+1,h5,p5)
    return min(F(1),grid.deleted_fraction+a+b-a*b)


def square_sum_bound(U):
    R=isqrt(U)
    harmonic_bound=1+(R-1).bit_length()
    return (R+1)**2+8*U*(1+harmonic_bound)


def pair_prefix_cost(grid,L,R):
    """Bound normalized prefix error for every pair score with absolute entries <= 1."""
    W=grid.U-L
    availability=min(F(1),F(2*grid.shift_sum,W*grid.size))
    equal=F(grid.repeat_pairs,grid.size**2)
    total=F(0)
    for r in range(1,R+1):
        b,i,k=valuations(r)
        a=divisor_weight(r,b)
        if not a or i==1 or k==1:
            continue
        tv=phase_tv(grid,r)
        total+=2*a*(availability+equal+2*(2*tv-tv*tv))
    return total


def first_moment_cost(grid,L,max_weight):
    U,W=grid.U,grid.U-L
    root=isqrt(U)
    ceil_root=root+(root*root<U)
    # Per-coset boundary error comes from the 60-unit tubular neighborhood.
    boundary=60**2*RHO_MAX*(F(ceil_root,3)+12)
    mu_upper=lower_upper_mu()[1]
    return max_weight*(2*boundary/W+mu_upper*RHO_MAX*(F(grid.shift_sum,W*grid.size)+phase_tv(grid,1)))


def ceil_root(n,k):
    lower,upper=0,1<<((n.bit_length()+k-1)//k)
    while upper-lower>1:
        mid=(lower+upper)//2
        if mid**k>=n:
            upper=mid
        else:
            lower=mid
    return upper


def tail_surcharge(grid,R,T,k,order_envelope):
    """Add to the signed pinned tail for a pair score of absolute entries <= 1."""
    assert k>=2 and T>=R
    b=grid.transient_fraction
    delta=grid.overflow
    e=F(grid.D+1,grid.size)
    blocks=((T+R-1)//R-1).bit_length()
    near=(5*delta+2*b)*order_envelope+(5+2*b)*e*F(3,8)*blocks
    if T>=grid.U:
        far=F(0)
    else:
        divisor_bound=(2*k)**(2**k)*ceil_root(grid.U,k)
        far=F(3*divisor_bound,8*T)
    return 2*(near+far)


def integer_availability(L,U,q):
    return max(0,U-q+1)-max(0,L-q+1)


def moment_certificate(first_low, asymptotic_upper, drop_low, error_Z, error_D):
    """Lower support bound from finite first/second-moment perturbations."""
    denominator=asymptotic_upper-drop_low+error_Z+error_D
    assert first_low>0 and denominator>0 and error_Z>=0 and error_D>=0
    return first_low**2/denominator
