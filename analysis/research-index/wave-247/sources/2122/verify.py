from math import gcd, isqrt, prod

def prime(r):
    return r >= 2 and all(r % d for d in range(2, isqrt(r)+1))

W = 216 * prod((7, 19, 31, 11, 71))
a = 1339546211 % W
g, q, D = 65, 43, 500
X, Y = 10**15, 100000 * W
S = [3**c + 5**8 for c in (10, 12, 16)]
physical = range(X+1+(a-X-1) % W, X+Y+1, W)
assert a % 216 == 179
assert all((a-s) % 4 == 1 and gcd(a-s, W) == 1 for s in S)

results = {}
for b in (1, 5, 13):
    tested = dead = live = hits = 0
    h = gcd(b, g)
    G, B = g//h, W*(g//h)
    for s in S:
        for t in S:
            if s == t:
                continue
            delta = t-s
            assert delta % q
            right = [n for n in physical if (n-t) % (g*q) == 0]
            for r in range(D//b+1, 2*D//b+1):
                if r % 4 != 3 or not prime(r) or gcd(r, W*g*q) != 1:
                    continue
                tested += 1
                u = b*r
                direct = sum((n-s) % u == 0 for n in right)
                if delta % h:
                    dead += 1
                    assert direct == 0
                    continue
                live += 1
                jW = (a-s)*pow(u, -1, W) % W
                j0 = jW
                if G > 1:
                    jG = (delta//h)*pow(u//h, -1, G) % G
                    j0 += W*((jG-jW)*pow(W, -1, G) % G)
                k0 = (delta*pow(u, -1, q)-j0)*pow(B, -1, q) % q
                rho, period = s+u*(j0+B*k0), B*u*q
                count = (X+Y-rho)//period - (X-rho)//period
                assert count == direct
                hits += count
    results[b] = tested, dead, live, hits

assert results == {1: (222, 0, 222, 7),
                   5: (66, 44, 22, 5),
                   13: (18, 12, 6, 4)}
