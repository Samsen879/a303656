from fractions import Fraction as F
from functools import lru_cache
from math import gcd, isqrt, lcm, prod

X, J, S = 2**22, 432*49, (11, 19)
C = prod(S)
ds = (1, *S, C)
prime = lambda n: n > 1 and all(n%d for d in range(2,isqrt(n)+1))

def fixture(p,q,s,t,n,near):
    B = n % J
    assert p<q and all(prime(v) and v%12==7 for v in (p,q))
    assert (p**40>X**19) == near
    assert X<8*p*q and p*q<X
    assert n%216==4 and (n-s)%16==(n-t)%16==4
    assert all((n-u)%7 or (n-u)%49==0 for u in (s,t))
    assert gcd((t-s)//4,p*q*C)==1
    window = range(B+J*((X-B)//J+1),2*X+1,J)
    def hit(s,t):
        return [v for v in window if (v-s)%p==(v-t)%q==0]
    assert hit(s,t)==[n] and hit(t,s)==[]
    print("fixture",p,q,B,near,n)
    return window

p,q = 211,2503
s,t = 3**3+5**7,3**9+5
window = fixture(p,q,s,t,5536300,False)
assert 6*p*q<=X and all((n-u)%(p*q) for n in window for u in (s,t))
h = (t-s)//4
support = [r for r in range(11,q*C//p+1,4) if prime(r) and h%r]
divs = set(ds) | {u*d for u in (p,q) for d in ds}

def test(Z):
    assert isqrt(X)<Z<p*q and q*q>Z
    @lru_cache(None)
    def w(n):
        if n>Z:
            return F(0)
        fac = [r for r in (p,q,*S) if n%r==0]
        vals = {1:F(1)}
        for r in support:
            if n%r:
                for d,v in tuple(vals.items()):
                    if d*r<=Z//n:
                        vals[d*r] = v*F(2,r-2)
        return prod(F(-r,r-2) for r in fac)*sum(vals.values())
    W, counts = [], []
    for d in ds:
        raw = sum(w(u)*w(v) for u in divs for v in divs
                  if lcm(u,v)==p*q*d)
        terms = [w(p*u)*w(q*v) for u in ds for v in ds if lcm(u,v)==d]
        assert raw==2*sum(terms)
        W.append(raw)
        counts.append(sum(bool(v) for v in terms))
    refund = sum(F(2**i,d)*v for i,d,v in zip((0,1,1,2),ds,W))
    return tuple(counts), refund==W[0]*prod(1-F(2,r) for r in S)

for d in ds:
    print(d, test(q*d-1), test(q*d))
fixture(1483,1543,3**3+5,3**9+5**7,4905796,True)

