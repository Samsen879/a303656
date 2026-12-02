from math import prod

Q = 25000
C, rem = divmod(
    3**540 + 5**270 + 7986363 - 3**113 - 5**200, 441*39929
)
assert rem == 0 and C.bit_length() == 832
n = Q*Q*49*39929*C
r, rem = divmod(Q*Q*(3**113-7986363) + 8*5**70 + 1, 9)
assert rem == 0

p, q = 41, 67362697
factors = [3, 37, p, 1627, q,
           114399845016951322909879911366867541743002035181]
assert prod(factors) == r
assert p % 16 == q % 16 == 9 and r % 16 == 1
assert pow(p, 3, 7) == pow(q, 3, 7) == 6
D = [1]
for f in factors:
    D += [f*d for d in D]
D = sorted(d for d in D if d % p == 0 and d % q and d*d % 16 == 9)
assert len(D) == 8

def powers(base, m, M):
    out = [1]
    for _ in range(1, M):
        out.append(out[-1]*base % m)
    assert out[-1]*base % m == 1
    return out

def tables(M, moduli):
    return [
        (m, powers(p, m, M), powers(q, m, M),
         {4*v*v % m for v in range(m)}, 4*n % m)
        for m in moduli
    ]

def accepts(a, b, tests):
    for m, pp, qq, sq, nn, d, e in tests:
        x, y = pp[a], qq[b]
        if (nn*x*y - (d*x-e*y)**2) % m not in sq:
            return False
    return True

M = 2520
mods = [9, 25, 49, 11, 13, 31, 19, 29, 37, 43, 61, 71, 73,
        127, 181, 211, 281, 421, 631, 2521]
data = tables(M, mods)
xp, yp = powers(p, 112, 12), powers(q, 112, 12)
S = {}
for d in D:
    e = r//d
    tests = [row + (d % row[0], e % row[0]) for row in data]
    seeds = [(a, b) for a in range(12) for b in range(12)
             if (a+b) % 2 and (d*xp[a]-e*yp[b]) % 112 == 0]
    S[d] = [(a, b) for a0, b0 in seeds
            for a in range(a0, M, 12) for b in range(b0, M, 12)
            if accepts(a, b, tests)]
assert [len(S[d]) for d in D] == [15, 2, 18, 3, 3, 18, 2, 15]

for next_M, moduli, expected in [
    (5040, [17, 113, 241, 1009], [0, 0, 3, 0, 0, 3, 0, 0]),
    (15120, [109], [0]*8),
]:
    data = tables(next_M, moduli)
    for d in D:
        e = r//d
        tests = [row + (d % row[0], e % row[0]) for row in data]
        S[d] = [(a+i, b+j) for a, b in S[d]
                for i in range(0, next_M, M)
                for j in range(0, next_M, M)
                if accepts(a+i, b+j, tests)]
    assert [len(S[d]) for d in D] == expected
    print(next_M, sum(expected))
    M = next_M
