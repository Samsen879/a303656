from math import isqrt

X = 4096
N = 2 * X

def powers(base):
    p = 1
    while p <= X // 2:
        yield p
        p *= base

core = [(c, d, a + b)
        for c, a in enumerate(powers(3))
        for d, b in enumerate(powers(5)) if a + b <= X // 2]
primes = [p for p in range(2, N + 1)
          if all(p % j for j in range(2, isqrt(p) + 1))]
norms = {a*a + b*b for a in range(isqrt(N) + 1)
         for b in range(isqrt(N - a*a) + 1)}
assert [(c, d) for c, d, h in core if h == 28] == [(1, 2), (3, 0)]
print(len(core), len({h for _, _, h in core}))

odd = [[] for _ in range(N + 1)]
for p in primes:
    if p % 4 != 3:
        continue
    for m in range(p, N + 1, p):
        a, parity = m, 0
        while a % p == 0:
            a //= p
            parity ^= 1
        if parity:
            odd[m].append(p)

for z in (512, X // 2):
    assert z*z > N
    if z == 512:
        assert z**4 == X**3
    bad = {}
    for q in primes:
        if q > z and q % 4 == 3:
            for a in range(1, N // q + 1):
                if a in norms:
                    assert q*a not in bad
                    bad[q*a] = q, a
    if z == X // 2:
        assert {a for _, a in bad.values()} == {1, 2}
    for m in range(1, N + 1):
        assert (not odd[m]) == (m in norms)
        survive = all(q > z for q in odd[m])
        assert survive == (m in norms or m in bad)
        if survive:
            assert ((m // (m & -m)) % 4 == 1) == (m in norms)
    data = {}
    for n in range(X, N + 1):
        r = sum(n-h in norms for _, _, h in core)
        b = sum(n-h in bad for _, _, h in core)
        data[n] = (r, r+b, b)
    print(z, *(sum(col) for col in zip(*data.values())))
    for n in (4189, 4429):
        print(n, *data[n])
    print([(c, d, *bad[4429-h]) for c, d, h in core if 4429-h in bad])
