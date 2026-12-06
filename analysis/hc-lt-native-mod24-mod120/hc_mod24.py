from math import isqrt

X = 4096
Y = 2 * X

def powers(a):
    u = 1
    while u <= X // 2:
        yield u
        u *= a

H = [(c, d, u + v)
     for c, u in enumerate(powers(3))
     for d, v in enumerate(powers(5))
     if u + v <= X // 2]
P = [p for p in range(3, Y + 1, 4)
     if all(p % k for k in range(2, isqrt(p) + 1))]
norms = {a*a + b*b for a in range(isqrt(Y) + 1)
         for b in range(isqrt(Y - a*a) + 1)}

def odd_valuation(m, p):
    parity = 0
    while m % p == 0:
        m //= p
        parity ^= 1
    return parity

survivors = {m for m in range(1, Y + 1)
             if all(not odd_valuation(m, p) for p in P if p <= X // 2)}
bad = {a*q: (q, a) for q in P if q > X // 2
       for a in (1, 2) if a*q <= Y}
assert survivors - norms == bad.keys()
assert norms - {0} <= survivors

R = U = 0
totals = [0] * 24
controls = {}
for n in range(X, Y + 1):
    r = n % 24
    hits = [(c, d, *bad[n-h]) for c, d, h in H if n-h in bad]
    if r in (10, 14) or n % 120 == 116:
        assert not hits
    if r in (16, 20):
        assert all(c == 0 and d % 2 == (r == 20) for c, d, q, a in hits)
    if n % 120 == 16:
        assert len(hits) <= 1
        assert all((c, d) == (0, 0) for c, d, q, a in hits)
    assert all(a != 2 or 3**c + 5**d < n-X for c, d, q, a in hits)
    R += sum(n-h in norms for c, d, h in H)
    U += sum(n-h in survivors for c, d, h in H)
    totals[r] += len(hits)
    if n in (4168, 4172, 4576):
        controls[n] = hits

assert U - R == sum(totals)
print(len(H), len({h for c, d, h in H}), R, U, sum(totals))
print([totals[r] for r in (10, 14, 16, 20)])
print(controls)
