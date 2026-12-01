from math import gcd, isqrt, prod

Q = 25000
C, rem = divmod(
    3**540 + 5**270 + 7986363 - 3**113 - 5**200, 441*39929
)
assert rem == 0 and C.bit_length() == 832
n = Q*Q*49*39929*C
r, rem = divmod(Q*Q*(3**113-7986363) + 8*5**70 + 1, 9)
assert rem == 0 and gcd(n, r) == 1
assert n % 128 == 64 and n % 49 == 0 and (n//49) % 7 == 2
assert r % 8 == 1 and r % 7 == 3

def trial_prime(x):
    return x >= 2 and all(x % j for j in range(2, isqrt(x)+1))

def pocklington(x, certified):
    F = prod(certified)
    assert (x-1) % F == 0 and F*F > x
    assert pow(2, x-1, x) == 1
    assert all(gcd(pow(2, (x-1)//p, x)-1, x) == 1 for p in certified)

s, t = 10027833173, 37227880075679
mid = 426470542843260637225950707197
P = 114399845016951322909879911366867541743002035181
small = [3, 37, 41, 1627, 67362697]
assert all(map(trial_prime, small + [s, t]))
pocklington(mid, [s, t])
pocklington(P, [mid])
factors = small + [P]
assert len(set(factors)) == 6 and prod(factors) == r

divisors = [1]
for f in factors:
    divisors += [f*d for d in divisors]

pool = []
for ell in range(2, 3001):
    if trial_prime(ell):
        m = ell
        while m <= 3000:
            pool.append(m)
            m *= ell
pool.sort()

def powers(base, m, M):
    out = [1]
    for _ in range(1, M):
        out.append(out[-1]*base % m)
    assert out[-1]*base % m == 1
    return out

def seed_ok(p, q, d, a, b):
    x, y = pow(p, a, 112), pow(q, b, 112)
    return (
        x*y % 8 == 1
        and x*y % 7 in (3, 5, 6)
        and (d*x-(r//d)*y) % 112 == 0
    )

def cover(p, q, stages, want, extra=()):
    S = {}
    for d in divisors:
        if d % p == 0 and d % q:
            rows = [(a, b) for a in range(12) for b in range(12)
                    if seed_ok(p, q, d, a, b)]
            if rows:
                S[d] = rows
    assert sum(map(len, S.values())) == (192 if (p,q)==(41,67362697) else 96)
    assert pow(p, 12, 112) == pow(q, 12, 112) == 1

    old = 12
    used = set()
    for M, expected in zip(stages, want):
        assert M % old == 0
        mods = [m for m in pool if m not in used
                and pow(p, M, m) == pow(q, M, m) == 1]
        used.update(mods)
        data = [(m, powers(p, m, M), powers(q, m, M),
                 {4*v*v % m for v in range(m)}, 4*n % m)
                for m in mods]
        for d, rows in S.items():
            e = r//d
            tests = [(m, pp, qq, sq, nn, d % m, e % m)
                     for m, pp, qq, sq, nn in data]

            def passes(a, b):
                for m, pp, qq, sq, nn, dm, em in tests:
                    x, y = pp[a], qq[b]
                    if (nn*x*y-(dm*x-em*y)**2) % m not in sq:
                        return False
                return True

            S[d] = [(a+i, b+j) for a, b in rows
                    for i in range(0, M, old) for j in range(0, M, old)
                    if passes(a+i, b+j)]
        assert sum(map(len, S.values())) == expected
        old = M

    for m in extra:
        assert pow(p, old, m) == pow(q, old, m) == 1
        sq = {4*v*v % m for v in range(m)}
        for d, rows in S.items():
            e = r//d
            keep = []
            for a, b in rows:
                x, y = pow(p, a, m), pow(q, b, m)
                if (4*n*x*y-(d*x-e*y)**2) % m in sq:
                    keep.append((a, b))
            S[d] = keep
    assert not any(S.values())

q = 67362697
cover(37, 41, (120, 360, 2520, 7560), (624, 330, 16, 0))
cover(37, q, (120, 360), (24, 0))
cover(37, P, (120, 360, 2520, 5040), (612, 888, 20, 0))
cover(41, P, (120, 360, 2520, 5040), (544, 256, 2, 0))
cover(q, P, (120,), (0,))
cover(41, q, (120, 360, 2520), (688, 64, 0))

# Alternate covers dividing the common period 7560.
cover(37, P, (120, 360, 2520, 7560), (612, 888, 20, 2), (15121,))
cover(41, P, (120, 360, 2520, 7560), (544, 256, 2, 0))

# Persistent class for every compatible modulus at period 5040.
p, q, M, d, a, b = 37, 41, 5040, 2492419789, 4796, 2387
assert r % d == 0 and d % p == 0 and d % q != 0
assert seed_ok(p, q, d, a, b)
A = p**M - 1
G = gcd(A, pow(q, M, A)-1)
assert G == 1133297802769575799594508314805942729104635848370261460800
x, y = pow(p, a, G), pow(q, b, G)
v = 438333408131360475578840071258765470863069075319865438912
assert (4*n*x*y-(d*x-(r//d)*y)**2-4*v*v) % G == 0
print("PASS all six periodic covers and the 5040 limitation")
