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

def prime_small(x):
    return x >= 2 and all(x % j for j in range(2, isqrt(x)+1))

def pocklington(x, primes):
    F = prod(primes)
    assert (x-1) % F == 0 and F*F > x
    assert pow(2, x-1, x) == 1
    assert all(gcd(pow(2, (x-1)//p, x)-1, x) == 1 for p in primes)

p, q, s = 37, 41, 67362697
u, v = 10027833173, 37227880075679
mid = 426470542843260637225950707197
tail = 114399845016951322909879911366867541743002035181
assert all(map(prime_small, [3, p, q, 1627, s, u, v]))
pocklington(mid, [u, v])
pocklington(tail, [mid])
assert prod([3, p, q, 1627, s, tail]) == r

D0 = [1]
for f in (3, 1627, tail):
    D0 += [f*d for d in D0]
D = sorted(p*d for d in D0)

def orbit(g, m, M):
    assert pow(g, M, m) == 1
    row = [1]
    x = g % m
    while x != 1:
        row.append(x)
        x = x*g % m
    assert M % len(row) == 0
    return row

def generators(m):
    return p % m, pow(q, -1, m), pow(s, -1, m)

def at(row, i):
    return row[i % len(row)]

old = 12
A, B, Cc = [orbit(g, 112, old) for g in generators(112)]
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
assert [len(rows[d]) for d in D] == [72]*8

stages = [
    (12, [2,3,4,5,7,8,9,13,16], 224),
    (120, [11,25,31,32,61], 41920),
    (360, [19,27,73,181], 247680),
    (2520, [29,43,49,71,127,211,281,337,379,421,631,2521], 43720),
    (5040, [17,64,113,241,1009], 9138),
    (15120, [81,109,271,433,541,757,2161,7561,15121], 1030),
    (30240, [97,128,673,2017,3361,30241], 220),
    (151200, [1801,6301,401,701,1051,12601,1201,601,101,151], 0),
]

for M, moduli, expected in stages:
    R, rem = divmod(M, old)
    assert R > 0 and rem == 0
    data = []
    for m in moduli:
        A, B, Cc = [orbit(g, m, M) for g in generators(m)]
        steps = [at(Cc, j*old) for j in range(R)]
        data.append((m, A, B, Cc, steps, {4*x*x % m for x in range(m)}))

    for d in D:
        e = r//d
        tests = []
        for m, A, B, Cc, steps, sq in data:
            dm, em, nm = d % m, e % m, 4*n % m
            good = [(nm*t-(dm*t-em)**2) % m in sq for t in range(m)]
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
    count = sum(map(len, rows.values()))
    assert count == expected
    print(M, count)
    old = M

assert not any(rows.values())
