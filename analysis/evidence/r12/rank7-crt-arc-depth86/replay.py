from math import isqrt

S = 39929

def values(a, b, c, lo, hi, moduli):
    residues, step = [0], 1
    for m in moduli:
        squares = {x*x % m for x in range(m)}
        local = [t for t in range(m) if (a+b*t+c*t*t) % m in squares]
        inv = pow(step, -1, m)
        residues = [r+step*((t-r)*inv % m)
                    for r in residues for t in local]
        step *= m
    for r in residues:
        for t in range(lo+(r-lo) % step, hi+1, step):
            yield t, a+b*t+c*t*t

def high(n, h):
    F = 5**h
    M, R = F*F, isqrt(n)
    assert h >= 1 and n % 5
    roots = [r for r in range(1, 5) if (r*r-n) % 5 == 0]
    if not roots:
        return 0, 0, []
    r, m = roots[0], 5
    inv = pow(2*r, -1, 5)
    while m < M:
        r += m*(((n-r*r)//m)*inv % 5)
        m *= 5
    raw = tested = 0
    hits = []
    for r0 in (r, M-r):
        hi = (R-r0)//M
        raw += hi+1
        for t, A in values((n-r0*r0)//M, -2*r0, -M, 0, hi, (81, 125)):
            tested += 1
            y = isqrt(A)
            if y*y == A:
                hits.append((r0+M*t, F*y))
    return raw, tested, hits

def pairs(n, h, e, kappa):
    assert 1 <= e < h and kappa in (1, 2)
    G = 5**e
    D, R = G*G, isqrt(kappa*kappa*n)
    for x, y in high(n, h)[2]:
        X, Y = kappa*x, kappa*y
        lo, hi = -((R+X)//(2*D)), (R-X)//(2*D)
        for j, B in values(Y*Y//D, -4*X, -4*D, lo, hi, (5, 81)):
            if j % 5 == 0 or (kappa == 2 and j % 2 == 0):
                continue
            b = isqrt(B)
            if b*b == B:
                assert b % 5 and (G*b) % kappa == 0
                yield x, y, (X+2*D*j)//kappa, G*b//kappa

for n, e, k, witness in (
    (S*641*881, 2, 1, (149197, 17000, -147053, 30400)),
    (S*313*457, 2, 2, (75533, 2500, -75092, 8525)),
    (S*29*169,  1, 1, (13477, 3750, -7173, 12010)),
):
    x, y, u, v = witness
    assert x*x+y*y == u*u+v*v == n
    assert witness in set(pairs(n, 3, e, k))

neg = S*641*11
assert neg % 11 == 0 and neg % 121 != 0
assert not high(neg, 3)[2]

N = 3**540 + 5**270 + 7986363 - 3**113 - 5**200
C, rem = divmod(N, 441*S)
assert rem == 0 and C.bit_length() == 832
n = S*C
s81 = {x*x % 81 for x in range(81)}
assert sum((n-x*x) % 81 in s81 for x in range(81)) == 35
assert len({x*x % 125 for x in range(125)}) == 53
for h in (90, 89, 88, 87, 86):
    raw, tested, hits = high(n, h)
    assert not hits
    print(h, raw, tested, len(hits))
