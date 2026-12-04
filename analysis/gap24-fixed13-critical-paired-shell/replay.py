"""Exact controls for the critical-dyad differenced inverse method."""
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt


def prime(n):
    return n >= 2 and all(n % p for p in range(2,isqrt(n)+1))


def iroot(n,k):
    lo,hi = 0,1 << ((n.bit_length()+k-1)//k)
    while lo+1<hi:
        mid = (lo+hi)//2
        if mid**k <= n:
            lo = mid
        else:
            hi = mid
    return lo


checks = 0
for q,k,h,s in product((35,72,85,13**2*17),(1,8,24),(1,13,17,39),(1,7,13,26)):
    for c in range(q):
        if gcd(c*(c+s),q)!=1:
            continue
        lhs = -h*k*(pow(c+s,-1,q)-pow(c,-1,q))
        rhs = h*k*s*pow(c*(c+s),-1,q)
        assert (lhs-rhs)%q == 0
        checks += 1
print(f"{checks} exact shifted inverse identities, including shared primes and powers.")

# The two exact floors are retained as a pair, including actual endpoint atoms.
def count_strips(q,k,c,lo,hi,closed):
    fraction = F((-k*pow(c,-1,q))%q,q)
    a,b = lo/q-fraction,hi/q-fraction
    first = a.__ceil__() if closed else a.__floor__()+1
    integer_count = max(0,b.__floor__()-first+1)
    paired = b.__floor__()-a.__floor__()+int(closed and a.denominator==1)
    assert integer_count == paired
    assert integer_count-F(hi-lo,q) == a%1 - b%1 + int(closed and a.denominator==1)


atoms = 0
for q in (12,35,72,81):
    for c in range(-q,q+1):
        if gcd(c,q)!=1:
            continue
        b = (-24*pow(c,-1,q))%q
        for lo,hi in ((F(b),F(b+1,1)),(F(b)-F(3,7),F(b)+F(7,3)),
                      (F(b-q),F(b)),(F(b),F(b))):
            for closed in (False,True):
                count_strips(q,24,c,lo,hi,closed)
                atoms += int((lo-b)%q==0 or (hi-b)%q==0)
assert atoms>0
print(f"Exact paired-floor arithmetic checked at {atoms} endpoint atoms.")


def squarefree_native_modulus():
    p, value = 19, 1
    factors = []
    while value < 10**175:
        if prime(p):
            value *= p
            factors.append(p)
        p += 1
    correction = pow(value,-1,2808)
    while correction < p or not prime(correction):
        correction += 2808
    factors.append(correction)
    assert len(set(factors)) == len(factors) and all(prime(p) for p in factors)
    return value*correction


slots = {73:{1:47,3:69,4:70},181:{1:37,3:15,4:16}}
for kind,q in (("squarefree",squarefree_native_modulus()),("squarefull",217**78)):
    assert q%2808 == 1
    root = iroot(q,3)
    for phase,d,sign in product((73,181),(1,3,4),(-1,1)):
        h,k = slots[phase][d],24//d
        a = sign*4*root
        a += (k+h-a)%216
        b = a*q-k
        C,E = d,d*q
        assert a*E-b*C==24 and gcd(C,E)==d
        assert (a-E)%2==(b+C)%2==0
        m = ((a-E)//2)**2 + ((b+C)//2)**2
        assert m%216==phase and (1+q*q)%13!=0
        T = iroot(2*m,3)
        X,H = T**3,T*T
        v = iroot(X,128)
        assert 5**4 <= v < 5**8  # a true box-2 positive prime is available
        assert 13<=v and q**8<X**3<(8*q)**8  # the critical primitive dyad
        assert H**3==X**2
        Z=F(m)-F(H,2)+F(3,10)
        assert F(X,3)<=Z<=X and Z+F(H,3)<m<Z+F(2*H,3)
        assert (X+H)*(X+H+24)<9*X*X and F(H,9*X)>F(H,100*X)
        Q = q*q+1
        z = F(b)+F(k,Q)
        def boundary_square(y):
            return F(q*q,Q)*(4*y+48-d*d*Q-F(k*k,Q))
        assert sign*z>0 and z*z==boundary_square(m)
        assert boundary_square(Z)<z*z<boundary_square(Z+H)
        assert F(X,3)<=m-H<=m<=X
        assert boundary_square(m-H)<z*z==boundary_square(m)<boundary_square(m+H)
    print(f"{kind}: true critical rows, both phases and branches, d=1,3,4 and endpoint atoms.")

kappa, sigma, delta = F(19,216), F(19,108), F(1,108)
saving = F(1,216)
assert F(2,3)-(F(3,4)-kappa)==saving
assert F(2,3)-(F(3,4)-sigma/2)==saving
assert F(2,3)-(F(21,32)+delta/4+(kappa+sigma-F(1,4))/4)==saving
assert delta/2==saving
assert kappa+F(1,6)-F(3,8)==-F(13,108)
print("Critical cutoff, lag, squarefull threshold, and exact paired-frequency gain verified.")

