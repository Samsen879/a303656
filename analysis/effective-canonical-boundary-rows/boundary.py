"""Exact boundary records and inherited count reductions for canonical norm pairs."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt


@dataclass(frozen=True)
class Boundary:
    n: int
    first: tuple
    second: tuple
    chart: str
    reason: str


def representations(n):
    """Sorted nonnegative pairs of norm n."""
    if n<0:
        return
    for x in range(isqrt(n//2)+1):
        y=isqrt(n-x*x)
        if x*x+y*y==n:
            yield x,y


def difference_rows(product,parity=None):
    """Positive x>y with x*x-y*y=product, optionally pinning x-y modulo 2."""
    for p in range(1,isqrt(product)+1):
        if product%p:
            continue
        q=product//p
        if p<q and p%2==q%2 and (parity is None or p%2==parity):
            yield (q+p)//2,(q-p)//2


def in_cut(n,L,U,modulus,residue):
    return L<n<=U and (n-residue)%modulus==0


def boundaries(s,t,L,U,modulus=60,residue=8):
    """Tie and strict A=1 records for one even numerical shift gap."""
    h=t-s
    assert h>0 and h%2==0 and modulus>=1 and L<=U
    H=h//2
    if in_cut(t,L,U,modulus,residue):
        for u in representations(h):
            assert (u[0]-u[1])%2==0
            yield Boundary(t,u,(0,0),"O" if u[0]%2 else "E","zero tie")
    for x,y in difference_rows(H):
        n=t+2*y*y
        odd=(x-y)%2
        if in_cut(n,L,U,modulus,residue):
            yield Boundary(n,(x,x),(y,y),"O" if odd else "E",
                           "A=1" if odd else "diagonal tie")
    for x,y in difference_rows(h,0):
        n=t+y*y
        if in_cut(n,L,U,modulus,residue):
            yield Boundary(n,(0,x),(0,y),"E","A=1")


def proper_pair_count(n):
    return sum(n%p==0 and p*p<n for p in range(1,isqrt(n)+1))


def boundary_cap(s,t,L,U,modulus=60,residue=8):
    """Absolute cap before any original label/score weighting."""
    h=t-s
    assert h>0 and h%2==0
    zero=(1+isqrt(h//2)) if in_cut(t,L,U,modulus,residue) else 0
    return zero+proper_pair_count(h//2)+proper_pair_count(h)


def mod60_components(s,t,L,U,j):
    """Exact signed mod-15 or mod-60 components in the pinned pair proof.

    Each component is (sign, lower shift, upper shift, left, right, modulus, residue).
    Even shifted norm gaps are returned, including after odd-gap doubling.
    """
    h=t-s
    assert h>0 and h%2==0 and L<=U
    if h%4:
        return [(1,s,t,L,U,60,j%60)]
    offset=(j-t)%4
    parts=(((1,2),),((1,0),(-1,1)),((1,1),(-1,2)),())[offset]
    result=[]
    for sign,k in parts:
        step=2**k
        gap=h//step
        lower,upper=F(L-t,step),F(U-t,step)
        residue=((j-t)*pow(step,-1,15))%15
        if gap%2:
            gap,lower,upper,residue=2*gap,2*lower,2*upper,(2*residue)%15
        assert gap%2==0
        result.append((sign,-gap,0,lower,upper,15,residue))
    return result


def component_cap(s,t,L,U,j):
    """Bound the omitted actual records over the inherited signed components."""
    return sum(boundary_cap(a,b,left,right,m,r)
               for _,a,b,left,right,m,r in mod60_components(s,t,L,U,j))
