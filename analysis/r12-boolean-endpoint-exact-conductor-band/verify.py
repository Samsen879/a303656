from fractions import Fraction as F
from math import isqrt

p = 4003
assert p % 4 == 3 and all(p % d for d in range(2, isqrt(p)+1))
q, a = p*p, 220
s, t = 3**3+5**3, 3**5+5**5
assert s % 16 == t % 16 == 8
roots = [((v-a)*pow(432,-1,q)) % q for v in (s,t)]
assert len({r % p for r in roots}) == 2

def count(lo, hi, r, m):
    return (hi-1-r)//m - (lo-1-r)//m

for z in (q//864, roots[0]//2+1):
    Z = (q//432)*q+z
    X = 432*Z
    assert t < X < a+432*Z <= a+432*(2*Z-1) <= 2*X
    np = sum(count(Z,2*Z,r,p) for r in roots)
    nq = sum(count(Z,2*Z,r,q) for r in roots)
    pp = qq = 0
    for v in (s,t):
        r = ((v-a)*pow(432,-1,p)) % p
        first = r+(Z-r+p-1)//p*p
        for k in range(first,Z+z,p):
            assert (a+432*k-v) % p == 0
            pp += 1
            qq += (a+432*k-v) % q == 0
    cycles = Z//q
    assert (np,nq) == (pp+2*p*cycles,qq+2*cycles)
    print(p,q,X,roots,pp,qq,F(p*nq-np,p))
