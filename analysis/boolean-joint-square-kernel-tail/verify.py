from math import gcd

def factor(n):
    out, d = [], 2
    while d*d <= n:
        k = 0
        while n%d == 0:
            n //= d
            k += 1
        if k:
            out.append((d, k))
        d = 3 if d == 2 else d+2
    return out + ([(n, 1)] if n > 1 else [])

X, A, p = 80_000_000_000_000, 968, 80039
assert A == 22**2 + 22**2 and factor(p) == [(p, 1)] and p%4 == 3
assert X**7 <= (9*A)**25 and (9*A)**250 <= X**71
assert X**351 <= p**1000 <= X**355

for d0 in (0, 1):
    h, t = 3**4 + 5**d0, 3**12 + 5**d0
    delta = (h-t)//9
    assert h <= X//2 and t <= X//2 and h-t == 9*delta
    for q in (116239, 116579, 125219):
        n, m = h+9*A*p*q, A*p*q+delta
        assert X < n <= 2*X and n%24 == 10+4*d0
        assert q > p and q%4 == 3 and factor(q) == [(q, 1)]
        assert gcd(A*p*q, abs(delta)) == 8 and m%32 == 8 and m%3
        f = factor(m//8)
        truth = all(r%4 == 1 or e%2 == 0 for r, e in f)
        if q in (116239, 125219):
            assert (m//8)%449 == 0
        if q == 116239:
            assert m == 33878**2 + 3000798**2
        print(10+4*d0, q, f, int(truth))
