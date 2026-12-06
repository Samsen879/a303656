from math import gcd, isqrt

S = 39929

def square_mod(n, p, depth):
    n %= p**depth
    if not n:
        return True
    valuation = 0
    while n % p == 0:
        n //= p
        valuation += 1
    return valuation % 2 == 0 and pow(n, (p-1)//2, p) == 1

def dual(C, e, h, kappa, depth3, depth5):
    assert 1 <= e < h <= 2*e and depth5 >= 2*h
    n = kappa*kappa*S*C
    D, Q = 5**(2*e), 5**(2*(h-e))
    R = isqrt(n)
    roots = [r for r in range(1, 5) if (r*r-n) % 5 == 0]
    assert n % 5 and len(roots) == 2
    r, m = roots[0], 5
    inv = pow(2*r, -1, 5)
    while m < D:
        r += m * (((n-r*r)//m)*inv % 5)
        m *= 5

    counts = [0]*4
    hits = []
    for r0 in (r, D-r):
        for w in range(r0, R+1, D):
            if kappa == 2 and w % 2 == 0:
                continue
            T0, rem = divmod(n-w*w, D)
            assert rem == 0
            a = -T0 * pow(2*w, -1, Q) % Q
            if a % 5 == 0:
                continue
            if kappa == 2 and a % 2 == 0:
                a += Q
            step, J = kappa*Q, (R-w)//D
            for j in range(-J+(a+J) % step, J+1, step):
                counts[0] += 1
                T = T0-D*j*j
                A, B = T+2*w*j, T-2*w*j
                assert min(A, B) >= 0 and A % Q == 0 and B % 5
                A //= Q
                if not (square_mod(A, 3, depth3)
                        and square_mod(B, 3, depth3)):
                    continue
                counts[1] += 1
                if not (square_mod(A, 5, depth5-2*h)
                        and square_mod(B, 5, depth5-2*e)):
                    continue
                counts[2] += 1
                x, y = isqrt(A), isqrt(B)
                aa, bb = x*x == A, y*y == B
                counts[3] += aa or bb
                if aa and bb:
                    hits.append((w, j, x, y))
    return counts, hits

C0, C1, Cneg = 641*881, 313*457, 641*11
assert C0 == 300**2 + 689**2
assert 149197**2 + 17000**2 == 147053**2 + 30400**2 == S*C0
assert 75533**2 + 2500**2 == 75092**2 + 8525**2 == S*C1
assert all(all(p % d for d in range(2, isqrt(p)+1))
           for p in (11, 313, 641))
assert S*Cneg % 11 == 0 and S*Cneg % 121 != 0

for c, k, witness in (
    (C0, 1, (1072, -237, 136, 1216)),
    (C1, 2, (441, -241, 40, 682)),
    (Cneg, 1, None),
):
    counts, hits = dual(c, 2, 3, k, 8, 12)
    assert (witness in hits) if witness else not hits
    print("control", c, k, counts, len(hits))

N = 3**540 + 5**270 - 3**113 - 5**200 + 7986363
C, rem = divmod(N, 441*S)
assert rem == 0 and C.bit_length() == 832 and gcd(C, 210*S) == 1
for k in (1, 2):
    counts, hits = dual(C, 89, 90, k, 111, 200)
    assert counts[-1] == 0 and not hits
    print("literal", k, counts, len(hits))
