"""Exact finite and exponent controls for the negative-tail divisor average."""
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod


R, gap = 216, 24


def crt(*pairs):
    x, modulus = 0, 1
    for residue, m in pairs:
        if m > 1:
            assert gcd(modulus,m) == 1
            x += modulus*((residue-x)*pow(modulus,-1,m) % m)
            modulus *= m
    assert all(x % m == r % m for r,m in pairs)
    return x,modulus


def in_interval(a,b,closed_a,closed_b):
    lo = a.__ceil__() if closed_a else a.__floor__()+1
    hi = b.__floor__() if closed_b else b.__ceil__()-1
    return lo,hi


def progression(a,b,closed_a,closed_b,r,q):
    lo,hi = in_interval(a,b,closed_a,closed_b)
    return range(lo+(r-lo)%q,hi+1,q)


def factor(n):
    powers = {}
    p = 2
    while p*p <= n:
        while n%p == 0:
            powers[p] = powers.get(p,0)+1
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        powers[n] = 1
    return powers


def t3_exponent(e):
    return (e+1)*(e+2)//2


def tau3(n):
    return prod(t3_exponent(e) for e in factor(n).values())


def F3(n):
    powers = factor(n)
    if any(p%4 == 3 and e%2 for p,e in powers.items()):
        return 0
    return prod(t3_exponent(e) for p,e in powers.items() if p%4 == 1)


def r2(n):
    count = 0
    for a in range(-isqrt(n),isqrt(n)+1):
        b = isqrt(n-a*a)
        if a*a+b*b == n:
            count += 2 if b else 1
    return count


def negative_kernel(M,p):
    a,b,c,e = M
    ip = next(j for j in range(p) if j*j%p == p-1)
    S = sum((c+s*f*b+ip*(s*e-f*a))%p == 0 for s,f in product((-1,1),repeat=2))
    assert S <= 2
    return F(S,p-1)-int(S == 2)-F(2,p*(p-1)),S


tests = [
    (73,25,169,426025,(100,645),(455,468)),
    (73,169,25,190801,(260,351),(40,435)),
    (181,25,169,2707525,(225,1630),(715,1482)),
    (181,169,25,2472301,(845,1326),(735,1390)),
]
for alpha,U,V,m,left,right in tests:
    x,y = left
    s,t = right
    assert x*x+y*y == m and s*s+t*t == m+gap
    A,B,C,E = M = (s+x,y+t,y-t,s-x)
    assert A*E-B*C == 24 and m%R == alpha
    assert m%U == (m+gap)%V == 0
    n = (A-E)**2+(B+C)**2
    assert n == 4*m and (A+E)**2+(B-C)**2 == n+96
    assert n%(4*R) == 4*alpha
    assert gcd(m,R*U*V) > 1 and gcd(m//U,R*V) == gcd((m+gap)//V,R*U) == 1
    gamma = F(1)
    for p in (5,13):
        km,S = negative_kernel(M,p)
        assert S == 2
        assert km == -F(p-2,p)
        assert abs(km) > F(2,p)+F(3,p*p)
        assert int(m%p**2 == 0) + int((m+gap)%p**2 == 0) == 1
        gamma *= 1+F(S,2)
    assert r2(m)*r2(m+gap)*gamma <= 16*F3(m)*F3(m+gap)
    print("native",alpha,U,V,m,"norm representations",r2(m),r2(m+gap))

interval_controls = 0
for alpha in (73,181):
    for e5,e13 in product(range(3),repeat=2):
        local_powers = [p**e for p,e in zip((5,13),(e5,e13)) if e]
        seen = set()
        for left in product((False,True),repeat=len(local_powers)):
            U = prod(pe for pe,gate in zip(local_powers,left) if gate)
            V = prod(pe for pe,gate in zip(local_powers,left) if not gate)
            residue,Q = crt((alpha,R),(0,U),(-gap,V))
            assert residue not in seen
            seen.add(residue)
            k_r,k_q = crt((alpha*pow(U,-1,R),R),(-gap*pow(U,-1,V),V))
            j_r,j_q = crt(((alpha+gap)*pow(V,-1,R),R),(gap*pow(V,-1,U),U))
            assert gcd(k_r,k_q) == gcd(j_r,j_q) == 1
            assert k_q == R*V and j_q == R*U
            anchor = residue+2*Q
            for lo,hi in ((F(anchor-Q),F(anchor)),(F(anchor)-F(1,3),F(anchor+Q)+F(1,5))):
                for lc,rc in product((False,True),repeat=2):
                    actual = set(progression(lo,hi,lc,rc,residue,Q))
                    by_phase = {n for n in progression(lo,hi,lc,rc,alpha,R)
                                if n%U == (n+gap)%V == 0}
                    by_k = {U*k for k in progression(lo/U,hi/U,lc,rc,k_r,k_q)}
                    by_j = {V*j-gap for j in progression((lo+gap)/V,(hi+gap)/V,lc,rc,j_r,j_q)}
                    assert actual == by_phase == by_k == by_j
                    interval_controls += 1
        assert len(seen) == 2**len(local_powers)
print("literal open/closed CRT and quotient-interval comparisons:",interval_controls)

for alpha in (73,181):
    m,q_excess = crt((alpha,R),(0,5**4),(-gap,13**3))
    if m == 0:
        m += q_excess
    U,V = 5**2,13**2
    assert m//U % 5**2 == (m+24)//V % 13 == 0
    assert tau3(m) <= tau3(U)*tau3(m//U)
    assert tau3(m+24) <= tau3(V)*tau3((m+24)//V)
    assert F3(m) <= tau3(U)*F3(m//U)
    assert F3(m+24) <= tau3(V)*F3((m+24)//V)
assert F3(3**2) == 1 and F3(3) == 0
assert F3(5**4) == 15 <= tau3(5**2)*F3(5**2)
assert F3(13**3) == 10 <= tau3(13**2)*F3(13)
print("forced-factor excess powers and inert parity checked")

for p in (5,13,17,29):
    assert F(1,p-1) <= F(9,p)
    assert F(3,p*p)+F(2,p)*2*tau3(p)/p+F(2*tau3(p*p),p*p) == F(27,p*p)
lam, theta, a, b = F(2,3),F(29,64),F(1,3),F(3,4)
for t in (F(0),theta):
    assert lam-t-a*(1-t) >= F(1,32)
    assert b*(lam-t)-(theta-t) >= F(3,64)
assert F(2)+F(7,2)+1 == F(13,2)
assert F(7)-F(13,2) == F(1,2)
assert F(12)-(2+8+1) == 1
assert F(2,3)-F(85,128) == F(1,384)
print("Euler weights 3+12+12, full large-modulus margins, and log^7/log^12 thresholds checked")
