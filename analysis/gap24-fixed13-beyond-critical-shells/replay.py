"""Exact proof controls at the longer primitive dyad beta=17/45."""
from fractions import Fraction as F
from itertools import product
from math import gcd,isqrt,prod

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



def powerful_part(n):
    x = n
    out = 1
    p = 2
    while p*p <= x:
        factor = 1
        while x%p == 0:
            x //= p
            factor *= p
        if factor >= p*p:
            out *= factor
        p += 1
    return out


# Check the exact grouping by powerful divisor used in the reusable moment.
for upper in (127,511,2048):
    values = [powerful_part(q) for q in range(1,upper+1)]
    for d in set(values):
        count = values.count(d)
        assert count <= upper//d
        assert powerful_part(d)==d
    assert all(gcd(q//d,d)==1 for q,d in enumerate(values,1))
print("Exact powerful-part grouping checked on three modulus ranges.")

slots = {73:{1:47,3:69,4:70},181:{1:37,3:15,4:16}}
for kind,q in (("squarefree",squarefree_native_modulus()),("squarefull",217**78)):
    assert q%2808 == 1
    root = iroot(q**11,34)
    for phase,d,sign in product((73,181),(1,3,4),(-1,1)):
        h,k = slots[phase][d],24//d
        a = sign*4*root
        a += (k+h-a)%216
        b = a*q-k
        C,E = d,d*q
        assert a*E-b*C==24 and gcd(C,E)==d
        assert (a-E)%2==(b+C)%2==0
        m = ((a-E)//2)**2+((b+C)//2)**2
        assert m%216==phase and (1+q*q)%13!=0
        T = iroot(2*m,3)
        X,H = T**3,T*T
        v = iroot(X,128)
        assert 5**4<=v<5**8 and 13<=v
        assert q**45 < X**17 < (4*q)**45
        assert q**8 > X**3
        Z=F(m)-F(H,2)+F(3,10)
        assert F(X,3)<=Z<=X and Z+F(H,3)<m<Z+F(2*H,3)
        assert (X+H)*(X+H+24)<9*X*X and F(H,9*X)>F(H,100*X)
        Q=q*q+1
        z=F(b)+F(k,Q)
        def boundary_square(y):
            return F(q*q,Q)*(4*y+48-d*d*Q-F(k*k,Q))
        assert sign*z>0 and z*z==boundary_square(m)
        assert boundary_square(Z)<z*z<boundary_square(Z+H)
        assert F(X,3)<=m-H<=m<=X
        assert boundary_square(m-H)<z*z==boundary_square(m)<boundary_square(m+H)
    print(f"{kind}: true beyond-critical rows, both phases and branches, d=1,3,4 and endpoint atoms.")

b = F(17,45)
tau = F(11,7)*b + F(1,14)
kappa = 2*b-tau
sigma = 2*kappa
assert F(2,3)-tau==F(1,630)
assert 2*b-kappa==2*b-sigma/2==F(7,4)*b+(kappa+sigma+F(1,2)-2*b)/4
assert F(11,7)*F(25,66)+F(1,14)==F(2,3)
assert F(41,12)*F(31,82)-F(5,8)==F(2,3)
assert kappa+F(1,6)-b == -F(38,315)
print("Balanced budget, both frontiers, and paired-frequency scale verified.")

