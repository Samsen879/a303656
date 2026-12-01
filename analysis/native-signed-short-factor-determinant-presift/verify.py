from math import gcd, prod

W = 216 * prod((7, 19, 31, 11, 71))
a = 1339546211 % W
X, Y, D, g, q = 10**14, 20000 * W, 173, 65, 43
P = 23 * 47
S = [3**c + 5**8 for c in (10, 12, 16)]

assert a % 216 == 179
assert all(gcd(a-s, W) == 1 and (a-s) % 4 == 1 for s in S)
physical = range(X+1+(a-X-1) % W, X+Y+1, W)
rows = {}

for i, s in enumerate(S):
    for j, t in enumerate(S):
        if i == j:
            continue
        delta = t-s
        right = [n for n in physical if (n-t) % (g*q) == 0]
        for u in range(D+1, 2*D+1):
            if gcd(u, W*q) != 1:
                continue
            h = gcd(u, g)
            direct = sum((n-s) % u == 0 for n in right)
            if delta % h:
                assert direct == 0
                continue
            G = g//h
            B = W*G
            jW = (a-s)*pow(u, -1, W) % W
            jG = (delta//h)*pow(u//h, -1, G) % G if G > 1 else 0
            j0 = jW + W*((jG-jW)*pow(W, -1, G) % G) if G > 1 else jW
            k0 = (delta*pow(u, -1, q)-j0)*pow(B, -1, q) % q
            r = s+u*(j0+B*k0)
            m = B*u*q
            count = (X+Y-r)//m - (X-r)//m
            assert count == direct
            if count:
                row = rows.setdefault((i, j, h), [0, 0])
                row[0] += count
                row[1] += count * (gcd(u, P) == 1)

assert rows == {
    (0, 2, 1): [1, 1], (0, 2, 13): [2, 1],
    (1, 0, 1): [1, 1], (1, 2, 1): [1, 1],
    (1, 2, 5): [1, 1], (2, 1, 1): [1, 1],
}
