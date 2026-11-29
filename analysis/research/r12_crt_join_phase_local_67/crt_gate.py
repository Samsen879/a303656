"""Exact weighted joins of CRT rectangles, with immutable row-guard states."""
from dataclasses import dataclass
from functools import cache
from itertools import product
from math import gcd


@dataclass(frozen=True)
class Gate:
    shape: tuple[int, int]
    blocked: int = 0

    def __post_init__(self):
        a, b = self.shape
        if min(a, b) < 1 or not 0 <= self.blocked < 1 << (a*b):
            raise ValueError("mask does not fit the rectangle")

    @property
    def allowed(self):
        a, b = self.shape
        return ((1 << (a*b)) - 1) ^ self.blocked

    def extend(self, row_mask):
        # Validate even a mask that would have no effect on the union.
        row = Gate(self.shape, row_mask)
        return Gate(self.shape, self.blocked | row.blocked)

    def verify_child(self, row_mask, child):
        if child != self.extend(row_mask):
            raise ValueError("child is not the exact union with its frozen parent")
        return child

    def children(self, row_masks):
        for row_mask in row_masks:
            yield self.extend(row_mask)


def separator(A, B):
    return tuple(gcd(a,b) for a,b in zip(A,B))


@cache
def stripes(shape, sep):
    a,b = shape
    r,s = sep
    if min(r,s)<1 or a%r or b%s:
        raise ValueError("separator must divide the grid on each axis")
    out=[0]*(r*s)
    for x,y in product(range(a),range(b)):
        out[(x%r)*s+y%s] |= 1 << (x*b+y)
    return tuple(out)


def profile(mask, bins, weights=None):
    if weights is None:
        return tuple((mask&t).bit_count() for t in bins)
    def mass(bits):
        result=0
        while bits:
            low=bits&-bits
            result+=weights[low.bit_length()-1]
            bits^=low
        return result
    return tuple(mass(mask&t) for t in bins)

def lift(shape, mask, box):
    """Pull a predicate back to a componentwise multiple of its periods."""
    Gate(shape,mask)
    a,b=shape
    A,B=box
    if min(A,B)<1 or A%a or B%b:
        raise ValueError("box must carry both periods")
    return sum(1<<(x*B+y) for x,y in product(range(A),range(B))
               if (mask >> ((x%a)*b+y%b))&1)


def join(A, mask_a, B, mask_b, weights_a=None, weights_b=None):
    """Count compatible pairs with optional product weights on the rectangles."""
    sep=separator(A,B)
    for shape,mask,w in ((A,mask_a,weights_a),(B,mask_b,weights_b)):
        Gate(shape,mask)
        if w is not None and (len(w)!=shape[0]*shape[1] or min(w)<0):
            raise ValueError("weights do not describe this rectangle")
    return dot(profile(mask_a,stripes(A,sep),weights_a),
               profile(mask_b,stripes(B,sep),weights_b))


def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))


@cache
def row(shape,p,c,d):
    """Literal row on a rectangle carrying both actual power periods."""
    a,b=shape
    if pow(9,a,p)!=1 or pow(5,18*b,p)!=1 or min(c,d)<0:
        raise ValueError("row is not periodic on this rectangle")
    A=[pow(3,c+2*x,p) for x in range(a)]
    B=[pow(5,d+18*y,p) for y in range(b)]
    out=[0]*p
    for x,y in product(range(a),range(b)):
        out[(A[x]+B[y])%p] |= 1 << (x*b+y)
    return tuple(out)


def regression():
    P=(125,125)
    g=Gate(P).extend(row(P,11,1,6)[6]).extend(row(P,151,1,6)[0])
    g=g.extend(row(P,251,1,6)[11])
    last=row(P,2251,1,6)
    # Exercise the actual late child from the corrected 66 replay.
    k0,k1=1398,1399
    first,second=g.children((last[k0],last[k1]))
    assert first==g.extend(last[k0]) and second.blocked.bit_count()==2560
    f=lambda p,x,y:(pow(3,1+2*x,p)+pow(5,6+18*y,p))%p
    targets=((11,6),(151,0),(251,11),(2251,1399))
    literal=sum(1<<(125*x+y) for x,y in product(range(125),repeat=2)
                if any(f(p,x,y)==t for p,t in targets))
    assert second.blocked==literal

    # Fault injection matching the old recurrence: a score replaces the parent.
    mutated=Gate(P,757557).extend(last[k1])
    assert mutated!=second
    try:
        g.verify_child(last[k1],mutated)
    except ValueError:
        pass
    else:
        raise AssertionError("score substituted for anchor was accepted")
    assert g.verify_child(last[k1],second)==second

    # Same real stripe, incompatible assertion of conditional independence.
    bins=stripes(P,(5,1))
    a,b=row(P,11,1,0)[10],row(P,151,1,0)[0]
    stripe=bins[1]
    assert ((a&stripe).bit_count(),(b&stripe).bit_count(),
            (a&b&stripe).bit_count())==(625,125,0)
    assert (stripe&~(a|b)).bit_count()==2375
    assert (3125-625)*(3125-125)==3125*2400

    # A cyclic design: each pair of bags joins, the three together do not.
    factors=((6,lambda x:x%2==x%3),
             (15,lambda x:x%3==x%5 and x%3<2),
             (10,lambda x:x%2!=x%5 and x%5<2))
    from itertools import combinations
    for ((a,u),(b,v)) in combinations(factors,2):
        A=sum(1<<x for x in range(a) if u(x))
        B=sum(1<<x for x in range(b) if v(x))
        assert join((a,1),A,(b,1),B)==2
    common=(1<<30)-1
    for a,f in factors:
        m=sum(1<<x for x in range(a) if f(x))
        common &= lift((a,1),m,(30,1))
    assert common==0
    assert join((6,1),63,(4,1),15,[1,2,3,4,5,6],[7,8,9,10])==sum(
        (1+x%6)*(7+x%4) for x in range(12))
    print('Regression: literal late child 2560; score overwrite rejected; stripe 2375 vs 2400')

if __name__=='__main__':
    regression()

