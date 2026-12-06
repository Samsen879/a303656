from fractions import Fraction
from math import gcd, isqrt

X, A, p = 80_000_000_000_000, 968, 80039
C = 9*A*p

def prime_table(u):
    f = bytearray(b'\1') * (u+1)
    f[:2] = b'\0\0'
    for j in range(2, isqrt(u)+1):
        if f[j]:
            f[j*j::j] = b'\0' * ((u-j*j)//j+1)
    return f

for d0 in (0, 1):
    h, t = 3**4 + 5**d0, 3**12 + 5**d0
    D = (h-t)//9
    lo, hi = (X-h)//C + 1, (2*X-h)//C
    q0 = lo + (3-lo)%4
    qs = range(q0, hi+1, 4)
    cap = isqrt((A*p*qs[-1]+D)//8)
    f = prime_table(max(hi, cap))
    assert A == 22**2 + 22**2 and f[p] and p%4 == 3
    assert h <= X//2 and t <= X//2 and D%96 == 0
    assert X**7 <= (9*A)**25 and (9*A)**250 <= X**71
    assert X**351 <= p**1000 <= X**355

    first = [0] * len(qs)
    for ell in range(3, cap+1, 4):
        if not f[ell]:
            continue
        if (A*p)%ell == 0:
            assert D%ell
            continue
        j0 = (-(A*p*q0+D)*pow(4*A*p, -1, ell)) % ell
        for j in range(j0, len(qs), ell):
            if not f[qs[j]] or first[j]:
                continue
            m, k = A*p*qs[j]+D, 0
            while m%ell == 0:
                m //= ell
                k += 1
            if k%2:
                first[j] = ell

    halves = []
    for half in (0, 1):
        count = low = high = truth = 0
        for j, q in enumerate(qs):
            n, m = h+C*q, A*p*q+D
            if not f[q] or (2*n > 3*X) != bool(half):
                continue
            assert p < q and X < n <= 2*X and n%24 == 10+4*d0
            assert gcd(A*p*q, abs(D)) == 8 and m%32 == 8 and m%3
            count += 1
            low += first[j] == 0 or first[j] > 127
            high += first[j] == 0 or first[j] > 1024
            truth += first[j] == 0
        halves.append((low, truth))
        print(10+4*d0, half, count, low, high, truth, low-high,
              Fraction(7*low, 8)-truth)

    (s0, t0), (s1, t1) = halves
    assert Fraction(abs(s0*t1-s1*t0), s0+s1) == Fraction(40782,1547)
    assert first[(114799-q0)//4] == 383
    assert first[(116239-q0)//4] == 0
    assert A*p*116239+D == 33878**2 + 3000798**2
