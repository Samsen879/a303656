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

P = 114399845016951322909879911366867541743002035181
mid = 426470542843260637225950707197
u, v = 10027833173, 37227880075679
factors = [3, 37, 41, 1627, 67362697, P]

def prime_small(x):
    return x >= 2 and all(x % k for k in range(2, isqrt(x)+1))

def pocklington(x, certified):
    F = prod(certified)
    assert (x-1) % F == 0 and F*F > x
    assert pow(2, x-1, x) == 1
    assert all(gcd(pow(2, (x-1)//p, x)-1, x) == 1 for p in certified)

assert all(map(prime_small, factors[:-1] + [u, v]))
pocklington(mid, [u, v])
pocklington(P, [mid])
assert len(set(factors)) == 6 and prod(factors) == r

pool = [
    3,5,9,11,13,17,19,25,27,29,31,37,41,43,61,71,73,81,97,
    109,113,127,163,181,211,241,243,271,281,337,379,421,433,
    449,541,631,673,757,811,1009,2017,2161,2521,3361,4481,
    7561,15121,30241,45361,
]
periods = [12, 120, 360, 2520, 5040, 15120, 30240]
cases = [
    ((37, 41, P), [192,40256,198156,32734,13376,300,70],
     [13441,12097,8641,641,20161,3457,2689,4481]),
    ((37, 67362697, P), [104,11584,47676,20010,2593,138,19],
     [2689,13441,1153,449,641,20161,193,8641]),
    ((41, 67362697, P), [112,20880,24864,4129,1307,361,40],
     [641,8641,193,13441,4481,2689,577]),
]

def orbit(g, m, M):
    assert pow(g, M, m) == 1
    row = [1]
    x = g % m
    while x != 1:
        row.append(x)
        x = x*g % m
    assert M % len(row) == 0
    return row

def at(row, i):
    return row[i % len(row)]

def cover(bases, expected, last_moduli):
    p, q, s = bases
    residual = r//(p*q*s)
    D0 = [1]
    for f in factors:
        if f not in bases:
            D0 += [f*d for d in D0]
    D = sorted(p*d for d in D0 if d < residual//d)
    assert len(D) == 4

    def orbits(m, M):
        return [orbit(g, m, M) for g in
                (p % m, pow(q, -1, m), pow(s, -1, m))]

    old = 12
    A, B, Cc = orbits(112, old)
    preimage = {}
    for c in range(old):
        preimage.setdefault(at(Cc, c), []).append(c)
    rows = {}
    for d in D:
        target = (r//d)*pow(d, -1, 112) % 112
        assert target % 8 == 1 and target % 7 in (3, 5, 6)
        rows[d] = [
            (a, b, c)
            for a in range(old) for b in range(old)
            for c in preimage.get(
                target*pow(at(A, a)*at(B, b), -1, 112) % 112, ()
            )
        ]
    assert [len(rows[d]) for d in D] == [72]*4

    used = set()
    stages = []
    for M, count in zip(periods, expected):
        mods = [m for m in pool if m not in used
                and all(pow(f, M, m) == 1 for f in bases)]
        used.update(mods)
        stages.append((M, mods, count))
    stages.append((120960, last_moduli, 0))

    for M, moduli, count in stages:
        R, rem = divmod(M, old)
        assert R and rem == 0
        data = []
        for m in moduli:
            A, B, Cc = orbits(m, M)
            steps = [at(Cc, j*old) for j in range(R)]
            data.append((m, A, B, Cc, steps, {4*x*x % m for x in range(m)}))

        for d in D:
            if not rows[d]:
                continue
            e = r//d
            tests = []
            for m, A, B, Cc, steps, squares in data:
                dm, em, nm = d % m, e % m, 4*n % m
                good = [(nm*t-(dm*t-em)**2) % m in squares for t in range(m)]
                masks = [
                    sum(1 << j for j, step in enumerate(steps)
                        if good[t*step % m])
                    for t in range(m)
                ]
                tests.append((m, A, B, Cc, masks))

            out = []
            for a0, b0, c0 in rows[d]:
                for a in range(a0, M, old):
                    for b in range(b0, M, old):
                        mask = (1 << R)-1
                        for m, A, B, Cc, masks in tests:
                            t = at(A, a)*at(B, b)*at(Cc, c0) % m
                            mask &= masks[t]
                            if not mask:
                                break
                        while mask:
                            bit = mask & -mask
                            out.append((a, b, c0+(bit.bit_length()-1)*old))
                            mask ^= bit
            rows[d] = out
        assert sum(map(len, rows.values())) == count
        old = M

    assert not any(rows.values())
    print(bases, "closed at", old)

for case in cases:
    cover(*case)
