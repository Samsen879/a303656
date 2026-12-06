from math import gcd, isqrt, prod

W = 216 * prod((7, 19, 31, 11, 71))
a = 1339546211 % W
S = [3**c + 5**d for c, d in ((6, 2), (10, 8), (10, 12))]
q, g = 431, 43*67
X, Y = 10**21, 10**10 * W

def prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p)+1))

assert a % 216 == 179 and len({s % q for s in S}) == 3
assert all((a-s) % 4 == 1 and gcd(a-s, W) == 1 for s in S)
P = [
    [p for p in range(1, 3*isqrt(q)+2)
     if j*j*q < p*p <= (j+1)**2*q
     and prime(p) and p % 4 == 3 and gcd(p, W*g*q) == 1]
    for j in (1, 2)
]
assert P == [[23], [47, 59]]

out = {}
for b, mu in ((1, 1), (43, -1), (67, -1)):
    h = gcd(b, g)
    G, B = g//h, W*(g//h)
    dead = hits = 0
    for s in S:
        for t in S:
            if s == t:
                continue
            step = W*g*q
            right = a+W*((t-a)*pow(W, -1, g*q) % (g*q))
            physical = range(X+1+(right-X-1) % step, X+Y+1, step)
            for r1 in P[0]:
                for r2 in P[1]:
                    u = b*r1*r2
                    direct = sum((n-s) % u == 0 for n in physical)
                    if (t-s) % h:
                        dead += 1
                        assert direct == 0
                        continue
                    jW = (a-s)*pow(u, -1, W) % W
                    jG = ((t-s)//h)*pow(u//h, -1, G) % G
                    j0 = jW + W*((jG-jW)*pow(W, -1, G) % G)
                    k0 = ((t-s)*pow(u, -1, q)-j0)*pow(B, -1, q) % q
                    r, period = s+u*(j0+B*k0), B*u*q
                    count = (X+Y-r)//period - (X-r)//period
                    assert count == direct
                    hits += count
    out[b] = dead, hits, mu*hits

assert out == {1: (0, 81, 81), 43: (8, 27, -27), 67: (8, 27, -27)}
