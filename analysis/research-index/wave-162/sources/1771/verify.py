from fractions import Fraction
from math import prod

Q = 216 * 49 * 11
s = 3**4 + 5**3

def factor(b, p, k):
    v = 0
    while v < k and b % p**(v+1) == 0:
        v += 1
    if v == k:
        return k+k%2, 0
    if v % 2:
        return None
    return v, k-v

def norm(n):
    p = 2
    while p*p <= n:
        v = 0
        while n % p == 0:
            n //= p
            v += 1
        if p % 4 == 3 and v % 2:
            return False
        p += 1
    return n % 4 != 3

for r, expected in [(71, (473,66,281)), (179, (473,66,282))]:
    allowed = forbid = passed = 0
    for j in range(49*11):
        b = (r + 216*j - s) % Q
        data = [(p, factor(b,p,k)) for p,k in ((3,3),(7,2),(11,1))]
        active = all(f is not None for p,f in data)
        allowed += active
        forbid += not active
        if active:
            g = prod(p**v for p,(v,k) in data)
            phi = 4*prod(p**(k-1)*(p-1) for p,(v,k) in data if k)
            w = Fraction(Q,g*phi)*prod(
                Fraction(p*p-1,p*p) for p,(v,k) in data if k)
            want = Fraction(2,3)*(1 if b%49==0 else Fraction(8,7))
            want *= Fraction(1 if b%11==0 else 12,11)
            assert w == want
        for j2 in (1,2,3):
            v = b + j2*Q
            assert (v+s) % 216 == r
            exact = norm(v)
            passed += exact
            reduced = False
            if active and v % g == 0:
                t = v//g
                for p,(j3,k) in data:
                    if k:
                        assert (t*(g//p**j3)-b//p**j3) % p**k == 0
                        assert t % p
                reduced = norm(t)
            assert exact == reduced
    assert (allowed,forbid,passed) == expected
    print(r,allowed,forbid,passed)

def ramanujan(p, h):
    return p-1 if h == 1 else (-1 if h == -1 else 0)

def local(p,k,s):
    zero=Fraction(1,p**((k+k%2)*s))
    terms=[Fraction(1,p**(j*s))*(1-Fraction(1,p**(2*s)))*ramanujan(p,-1 if k-j==1 else 0)/((p-1)*p**(k-j-1))
           for j in range(0,k,2)]
    return zero+sum(terms)
for p in (7,11,19,23):
    for k in range(1,10):
        for s in (1,2,3):
            expected=Fraction(1,p**(k*s)) if k%2==0 else (Fraction(p,p**((k+1)*s))-Fraction(1,p**((k-1)*s)))/(p-1)
            assert local(p,k,s)==expected
            if s==1: assert expected==Fraction((-1)**k,p**k)
print("PASS: 108 exact local Ramanujan checks")
