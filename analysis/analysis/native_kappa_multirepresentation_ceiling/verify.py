from math import gcd, isqrt

def kappa(n):
    assert n > 0
    p = 2
    while p*p <= n:
        if n % p == 0 and p % 4 == 3:
            return False
        while n % p == 0:
            n //= p
        p += 1
    return n % 4 != 3

cases = [
    (71, 390706, 391354, 44520479, 200000, (3, 3, 1, [1,5])),
    (179, 82, 6562, 85080144491, 2000000, (2, 2, 1, [1])),
]
for r,s,t,N,Y,expected in cases:
    h = t-s
    direct, switched = set(), set()
    for q in range(1,14):
        Q = q*q
        for B in range(isqrt(Q*h)+1):
            A = isqrt(Q*h-B*B)
            if A*A+B*B != Q*h or gcd(gcd(A,B),q) != 1:
                continue
            assert gcd(A,q) == 1
            lo = isqrt(Q*(N-Y-s)-B*B-1)+1
            hi = isqrt(Q*(N+Y-s)-B*B)
            for a in range(lo,hi+1):
                x = a*a+B*B
                if x%Q == 0 and (s+x//Q)%216 == r:
                    direct.add((q,s+x//Q))
            for z in range(Q):
                if (z*z-A*A)%Q:
                    continue
                for a in range(lo+(z-lo)%Q,hi+1,Q):
                    n = s+(a*a+B*B)//Q
                    if n%216 == r:
                        switched.add((q,n))
    assert direct == switched
    ns = {n for q,n in direct}
    assert N in ns
    assert (len(direct),len(ns),
            sum(kappa(n-s) and kappa(n-t) for n in ns),
            sorted({q for q,n in direct})) == expected

def vp(n,p):
    assert n
    n, v = abs(n), 0
    while n%p == 0:
        n //= p
        v += 1
    return v

labels = [(d,3**c+5**d) for c in range(8,26,2)
          for d in range(0,36,2)]
total = pass3 = pass37 = 0
for d,s in labels:
    for e,t in labels:
        if d == e:
            continue
        total += 1
        assert vp(t-s,3) == 1+vp(e-d,3)
        if vp(t-s,3)%2 == 0:
            assert (e-d)%6 == 0
            pass3 += 1
            pass37 += vp(t-s,7)%2 == 0
assert (total,pass3,pass37) == (24786,5832,4076)

for k in range(1,4):
    m = 7**k
    assert {pow(9,i,m) for i in range(3*7**(k-1))} == {
        x for x in range(m) if x%7 in (1,2,4)}

print('native rational denominators and exact 3,7 supports replayed')
