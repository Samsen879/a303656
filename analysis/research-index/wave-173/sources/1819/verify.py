from collections import Counter
from math import gcd

X = 10**12
R = 10**6
s = 3**8 + 5**8
t = 3**16 + 5**8
H = (t-s)//4
lo, hi = 6*X//10, 8*X//10
P = (5, 7, 11, 13, 17, 19, 23, 29)
roots = {
    p: next(i for i in range(p) if (i*i+1) % p == 0)
    for p in P if p % 4 == 1
}

def bad(p, a, b, x, y):
    if p in roots:
        i = roots[p]
        return ((x+a-i*(y+b)) % p == 0
                or (x-a-i*(y-b)) % p == 0)
    return ((x+a) % p == (y+b) % p == 0
            or (x-a) % p == (y-b) % p == 0)

for p, a, expected in (
    (5, 1, (25, 13)), (13, 1, (169, 24)), (13, 13, (156, 24)),
    (7, 1, (49, 2)), (7, 7, (42, 2)), (11, 1, (121, 4)),
):
    pts = [(b,x,y) for b in range(p) for x in range(p) for y in range(p)
           if (a*x+b*y-H) % p == 0 and (a % p or b)]
    assert (len(pts), sum(bad(p,a,b,x,y) for b,x,y in pts)) == expected

def phi(q):
    return sum(gcd(j,q) == 1 for j in range(q))

for d, expected in ((65, 1404), (55, 1296)):
    a, m = 1729, 216*d
    g = gcd(a,d)
    q = a*g
    assert a % 216 == 1 and gcd(a,H) == 1
    c = H-2*a
    y0 = c % m
    count = 0
    for j in range(a):
        b = 1+m*j
        if gcd(b,q) == 1:
            y = c*pow(b,-1,q) % q
            # Exactly one lift to y mod lcm(q,m) if compatible.
            count += (y-y0) % g == 0
    assert count == expected and count*phi(g) == phi(a)*g

# Four-distinct-exponent control for the literal modulo-216 phases.
macro = (3**8+5**8, 3**16+5**80)
assert (macro[1]-macro[0]) % 864 == 0
for label in macro:
    for r, phase in ((71,54), (179,0)):
        assert (r-label-1-phase*phase) % 216 == 0

def kappa(n):
    assert n > 0 and n % 2
    p = 3
    while p*p <= n:
        if n % p == 0:
            if p % 4 == 3:
                return False
            while n % p == 0:
                n //= p
        p += 2
    return n == 1 or n % 4 == 1

def replay(r, phase):
    grid = passed = 0
    hits = Counter()
    for a in range(216*290+1, 216*386+1, 216):
        if gcd(a,H) != 1:
            continue
        for b in range(216*290, 216*386, 216):
            if gcd(a,b) != 1:
                continue

            def val(y):
                return (H-b*y+a*a)**2 + a*a*(y+b)**2

            def last(endpoint):
                left, right = 0, 2*R
                bound = a*a*(endpoint-s)
                assert val(left) <= bound < val(right)
                while right-left > 1:
                    mid = (left+right)//2
                    if val(mid) <= bound:
                        left = mid
                    else:
                        right = mid
                return left

            lower, upper = last(lo), last(hi)
            y0 = H*pow(b,-1,a) % a
            y0 += a*((phase-y0)*pow(a,-1,216) % 216)
            step = 216*a
            y0 += step*((lower-y0)//step+1)
            for y in range(y0, upper+1, step):
                x = (H-b*y)//a
                n = s+(x+a)**2+(y+b)**2
                assert a*x+b*y == H
                assert n == t+(x-a)**2+(y-b)**2
                assert lo < n <= hi and n % 216 == r
                grid += 1
                if any(bad(p,a,b,x,y) for p in P):
                    continue
                passed += 1
                if kappa(n-s) and kappa(n-t):
                    hits[n] += 1
    return grid, passed, sum(hits.values()), len(hits)

for r, phase, expected in (
    (71,54,(55,9,9,9)), (179,0,(50,5,5,5)),
):
    result = replay(r,phase)
    assert result == expected
    print(r,result)
