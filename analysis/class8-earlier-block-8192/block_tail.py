"""Exact block-uniform analytic and typed Rankin allowances."""

from fractions import Fraction as F
from functools import cache
from math import isqrt,prod

# The support is tiny compared with the integers it certifies.
PRECISION = 2**24
EXPONENTS = ((1,3),(2,5))


def floor_root(n,k):
    assert n>=0 and k>0
    lo,hi=0,1<<((n.bit_length()+k-1)//k)
    while hi-lo>1:
        m=(hi+lo)//2
        if m**k<=n:
            lo=m
        else:
            hi=m
    return lo


@cache
def inverse_power_upper(n,a,b):
    """Directed dyadic upper rounding of n^(-a/b), for n>=1."""
    assert n>=1 and 0<a<b
    x=floor_root(PRECISION**b//n**a,b)
    assert x**b*n**a<=PRECISION**b<(x+1)**b*n**a
    if x**b*n**a==PRECISION**b:
        return F(x,PRECISION)
    return F(x+1,PRECISION)


@cache
def sieve():
    n=2**16
    flags=bytearray(b"\1")*n
    flags[:2]=b"\0\0"
    for d in range(2,isqrt(n)+1):
        if flags[d]:
            flags[d*d::d]=b"\0"*(1+(n-1-d*d)//d)
    return tuple(p for p in range(7,n) if flags[p])


@cache
def prime_pool(gap_bits,f):
    """Use the mandatory factor before allocating optional prime support."""
    maximum=2**gap_bits
    assert 1<=f<maximum
    current=f
    primes=[]
    for p in sieve():
        if current*p>=maximum:
            return tuple(primes),p,current
        primes.append(p)
        current*=p
    raise ValueError("The exact optional-prime sieve is too short for this bit cap")


@cache
def rankin_product(gap_bits,f,a,b):
    """Prefix product for exponent 1-theta=(b-a)/b."""
    primes,_,_=prime_pool(gap_bits,f)
    factor=F(1) if f==1 else inverse_power_upper(f,b-a,b)
    xs=[inverse_power_upper(p,b-a,b) for p in primes]
    xs.extend(inverse_power_upper(p,b-a,b) for p in (2,3,5) if f%p==0)
    numerator=factor.numerator*prod(x.denominator for x in xs)
    denominator=factor.denominator*prod(x.denominator-x.numerator for x in xs)
    # Round the whole directed product only once to a compact factor.
    return F(-((-PRECISION*numerator)//denominator),PRECISION)


def collision_split(gap_bits,f,slope,constant,far_height):
    """Minimize the affine near plus geometric far bound on two exponent grids."""
    assert gap_bits>15 and min(slope,constant,far_height)>=0
    candidates=[]
    for a,b in EXPONENTS:
        L=b*((12+b-1)//b)
        far=far_height*rankin_product(gap_bits,f,a,b)/2**(a*(L//b))
        increment=b*slope
        shrink=F(1,2**a)
        # Exact forward differences increase as the far term decays.
        # A finite L always suffices if slope>0. For zero slope use L>=gap_bits
        # to make the far range actually empty.
        if slope==0:
            L=b*((gap_bits+b-1)//b)
            far=F(0)
        else:
            while increment<(1-shrink)*far and L+b<gap_bits:
                L+=b
                far*=shrink
            # At the first grid point above the full gap cap the far term is zero.
            stop=b*((gap_bits+b-1)//b)
            if constant+slope*(stop-12)<constant+slope*(L-12)+far:
                L,far=stop,F(0)
        near=constant+slope*(L-12)
        candidates.append((near+far,near,far,L,a,b))
    return min(candidates)


def analytic_bound(floor,ceiling,D_power):
    """First, repeat, pair-completion and other pair allowances on a B-block."""
    assert floor>=40 and ceiling>=floor and D_power>=0
    # Work with the actual B+9 polynomial at the worst integer B.
    step=F(floor+10,floor+9)
    assert step**80<2 and step**6<2
    return (
        F(2**19,2**(floor//2)),
        F(2**29,2**(floor//6)),
        F(2**(53+D_power)*(floor+9)**5,2**(floor//16)),
        F(2**53*(floor+9),2**(floor//6)),
    )


def primitive_controls():
    # Ensure both exact endpoints of the far range are priced and no type
    # pays a forbidden small prime. On this test h=2^5*3^2*7^2*11*17.
    from itertools import product
    p=(2,3,7,11,17)
    h=2**5*3**2*7**2*11*17
    support=[prod(q**x for q,x in zip(p,e)) for e in product(
        range(6),range(3),range(3),range(2),range(2))]
    assert max(support)==h
    for f in (1,9,16,144):
        def admits(r):
            return r%f==0 and all(r%p for p in (2,3,5) if f%p)
        for a,b in EXPONENTS:
            for L in (b,2*b,3*b):
                actual=sum(F(1,r) for r in support if admits(r) and r>2**L)
                assert actual<=rankin_product(h.bit_length(),f,a,b)/2**(a*(L//b))
    # Independent minimization validates the direction of the step test.
    score=F(1,3)
    slope=F(1,2**23)
    trial=collision_split(80,16,slope,F(1,77),score)
    options=[]
    for a,b in EXPONENTS:
        for L in range(b*((12+b-1)//b),b*((80+b-1)//b)+1,b):
            near=F(1,77)+slope*(L-12)
            far=score*rankin_product(80,16,a,b)/2**(a*(L//b)) if L<80 else F(0)
            options.append((near+far,near,far,L,a,b))
    assert trial==min(options)
    print("Exact typed Rankin divisor and forward-difference controls PASS.")
