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

def centered(t, p):
    return (t+p//2) % p-p//2

X, A, p = 80_000_000_000_000, 872, 80039
assert factor(A//8) == [(109, 1)]
assert factor(p) == [(p, 1)] and p%4 == 3
assert X**7 <= (9*A)**25 and (9*A)**250 <= X**71
assert X**351 <= p**1000 <= X**355
assert X < 2**47                    # sqrt(log X) < 7

rows = [
    (127403, 13, 85499672521, +1, (11746, 28833, 2, 3)),
    (192007, 119, 14076615583, -1, (-3425, 6392, -5, 4)),
    (127591, None, None, None, None),
]
for d0 in (0, 1):
    h, t = 3**4+5**d0, 3**12+5**d0
    delta = (h-t)//9
    assert h <= X//2 and t <= X//2 and h-t == 9*delta
    for q, C, D, sign, expected in rows:
        n, z = h+9*A*p*q, (A*p*q+delta)//8
        assert p < q and q%4 == 3 and factor(q) == [(q, 1)]
        assert X < n <= 2*X and n%24 == 10+4*d0
        assert gcd(A*p*q, abs(delta)) == 8 and z%4 == 1
        f = factor(z)
        assert all(e == 1 for r, e in f)
        assert any(r >= 7 and r%4 == 1 for r, e in f)
        truth = all(r%4 == 1 for r, e in f)
        if D is None:
            assert truth and f == [(461, 1), (2414611501, 1)]
            print(n%24, q, "norm")
            continue
        assert not truth and C*D == z and D**40 >= X**29
        fd = factor(D)
        assert all(r%4 == 3 and e == 1 for r, e in fd)
        assert (-1)**len(fd) == sign
        j, k = centered(D, p), centered(D, q)
        assert 4*abs(j) <= p and 4*abs(k) <= q
        x, y = C*j-delta//8, C*k-delta//8
        assert x%p == y%q == 0 and x and y
        assert (j, k, x//p, y//q) == expected
        print(n%24, q, sign, j, k, x//p, y//q)
