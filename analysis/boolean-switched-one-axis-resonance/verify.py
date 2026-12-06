from math import gcd

def factor(n):
    out, r = [], 2
    while r*r <= n:
        e = 0
        while n % r == 0:
            n //= r
            e += 1
        if e:
            out.append((r, e))
        r = 3 if r == 2 else r+2
    return out + ([(n, 1)] if n > 1 else [])

def centered(x, p):
    return (x+p//2) % p-p//2

X, A, p = 80_000_000_000_000, 872, 80039
assert factor(A//8) == [(109, 1)]
assert factor(p) == [(p, 1)] and p%4 == 3
assert X**7 <= (9*A)**25 and (9*A)**250 <= X**71
assert X**351 <= p**1000 <= X**355
assert X < 2**47                       # sqrt(log X) < 7

rows = [
    (127583, 257, 4330996529, +1, (6200, -62694, 20)),
    (130127, 119, 9540005063, -1, (-3425, 21560, -5)),
]
for d0 in (0, 1):
    h, t = 3**4 + 5**d0, 3**12 + 5**d0
    delta = (h-t)//9
    assert h <= X//2 and t <= X//2 and h-t == 9*delta
    assert delta % 96 == 0
    Delta = delta//8
    for q, C, D, sign, expected in rows:
        n, z = h+9*A*p*q, (A*p*q+delta)//8
        assert p < q and q%4 == 3 and factor(q) == [(q, 1)]
        assert X < n <= 2*X and n%24 == 10+4*d0
        assert gcd(A*p*q, abs(delta)) == 8 and z%4 == 1
        assert C*D == z and D**20 >= X**13 and D**40 < X**29
        assert all(e == 1 for r, e in factor(z))
        assert any(r >= 7 and r%4 == 1 for r, e in factor(C))
        fd = factor(D)
        assert all(r%4 == 3 and e == 1 for r, e in fd)
        assert (-1)**len(fd) == sign
        j, k = centered(D, p), centered(5*D, q)
        assert 20*abs(j) <= 3*p and 10*abs(k) > q
        assert (C*j-Delta)%p == 0
        assert (j, k, (C*j-Delta)//p) == expected

        g = C
        j0 = centered(g*D, p)
        assert g**5 <= X and 20*abs(j0) <= 3*p
        assert j0 == -7380 and C*j0-g*Delta == 0
        print(n%24, q, sign, j, k, (C*j-Delta)//p, j0)
