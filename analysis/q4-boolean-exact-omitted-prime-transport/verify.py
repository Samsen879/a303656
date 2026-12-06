from itertools import combinations, permutations, product
from math import comb, isqrt

def factors(n):
    out = {}
    for p in range(2, isqrt(n) + 1):
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        if n == 1:
            break
    if n > 1:
        out[n] = 1
    return out

def odd_inert(n):
    return {p for p, e in factors(n).items() if p % 4 == 3 and e % 2}

def norm(n):
    return any(isqrt(n - x*x)**2 == n - x*x for x in range(isqrt(n)+1))

def crt_moment(lo, hi, alpha, panel, rank):
    total = 0
    for ps in combinations(panel, rank):
        choices = []
        for p in ps:
            q, sign, options = p, 1, []
            while q <= hi + 24:
                options.extend((q, -s, sign) for s in (0, 24))
                q, sign = p*q, -sign
            choices.append(options)
        for term in product(*choices):
            a, M, sign = alpha, 216, 1
            for q, r, c in term:
                a += M * ((r-a)*pow(M, -1, q) % q)
                M, sign = M*q, sign*c
            total += sign * ((hi-a)//M - (lo-a)//M)
    return total

c = [1]
for j in range(1, 5):
    c.append(-sum(comb(2*j, 2*i)*v for i, v in enumerate(c)))
assert c == [1, -1, 5, -61, 1385]
for k in (2, 4, 6, 8):
    for J in range(k//2):
        wanted = tuple(range(2, 2*J+1, 2))
        count = sum(tuple(j for j in range(1, k) if p[j-1] > p[j])
                    == wanted for p in permutations(range(k)))
        assert sum(c[j]*comb(k, 2*j) for j in range(J+1)) == (-1)**J*count

for alpha, m in ((73, 2881), (181, 1477)):
    panel = sorted(odd_inert(m) | odd_inert(m+24))
    assert m % 216 == alpha and len(panel) == 4
    assert norm(alpha) and norm(alpha+24)
    assert [crt_moment(m-1, m, alpha, panel, j) for j in (0,2,4)] == [1,6,1]
    assert [crt_moment(m, m+1, alpha, panel, j) for j in (0,2,4)] == [0,0,0]
assert crt_moment(504, 505, 73, (23,), 1) == 0

def flags(n, y):
    assert n < y**3
    panel = not any(p <= y for p in odd_inert(n))
    ps = [p for p, e in factors(n).items() if p > y and p % 4 == 3 and e == 1]
    omitted = len(ps) == 2 and norm(n//(ps[0]*ps[1]))
    return panel, omitted

for alpha, m, y, want in (
    (73, 2449, 14, (1,1,0,0)),
    (181, 1909, 13, (1,1,0,0)),
    (181, 2989, 15, (1,0,1,0)),
    (181, 10981, 23, (1,1,1,1)),
    (73, 505, 9, (1,0,0,0)),
):
    assert m % 216 == alpha
    F, E = flags(m, y)
    G, D = flags(m+24, y)
    assert (F*G, E*G, F*D, E*D) == want
    assert F*G - E*G - F*D + E*D == norm(m)*norm(m+24)

print("descent, half-open CRT, and parity corrections passed")
