"""Exact arithmetic for effective totient sums in pinned progressions."""
from fractions import Fraction as F
from math import gcd


def factors(n):
    p=2
    while p*p<=n:
        if n%p==0:
            e=0
            while n%p==0:
                e+=1
                n//=p
            yield p,e
        p+=1
    if n>1:
        yield n,1


def phi(n):
    assert n>=1
    result=n
    for p,_ in factors(n):
        result-=result//p
    return result


def mobius(n):
    sign=1
    for _,e in factors(n):
        if e>1:
            return 0
        sign=-sign
    return sign


def reduce_pin(scale,residue,modulus):
    """Solve scale*x = residue mod modulus, including a nonunit scale."""
    assert modulus>=1
    d=gcd(scale,modulus)
    if residue%d:
        return None
    q=modulus//d
    a=0 if q==1 else (residue//d)*pow(scale//d,-1,q)%q
    return a,q


def merge_pins(first,second):
    """Intersect two residue classes, or return None if inconsistent."""
    a,m=first
    b,n=second
    lifted=reduce_pin(m,b-a,n)
    if lifted is None:
        return None
    step,q=lifted
    return (a+m*step)%(m*q),m*q


def integer_sum(residue,modulus,upper):
    assert modulus>=1 and upper>=0
    first=(residue-1)%modulus+1
    length=max(0,(upper-first)//modulus+1)
    return length*first+modulus*length*(length-1)//2


def totient_prefix(scale,modulus,residue,upper):
    """Exact sum of phi(scale*n) over positive n <= upper in the class."""
    assert scale>=1 and modulus>=1 and upper>=0
    total=0
    upto=upper.__floor__()
    for d in range(1,upto+1):
        if gcd(d,scale)!=1:
            continue
        mu=mobius(d)
        if not mu:
            continue
        pin=reduce_pin(d,residue,modulus)
        if pin is not None:
            total+=mu*integer_sum(*pin,upto//d)
    return phi(scale)*total


def density_factor(scale,modulus,residue):
    """Rational multiplier of 1/zeta(2) for the linear-density coefficient."""
    assert scale>=1 and modulus>=1
    result=F(phi(scale),modulus)
    for p,_ in factors(scale):
        result*=F(p*p,p*p-1)
    for p,_ in factors(modulus):
        if scale%p:
            result*=F(p,p+1) if residue%p==0 else F(p*p,p*p-1)
    return result


def arctan_sum(x,n):
    return sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(n))


def inverse_zeta2():
    pi_low,pi_high=(4*(arctan_sum(F(1,2),n)+arctan_sum(F(1,3),n)) for n in (24,25))
    return 6/pi_high**2,6/pi_low**2


def error_bound(scale,upper):
    assert upper>=0
    n=upper.__floor__()
    harmonic=0 if n==0 else 1+(n-1).bit_length()
    return phi(scale)*upper*(2*harmonic+1)
