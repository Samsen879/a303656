# Replay here: ulimit -v 921600 && TMPDIR="$PWD/.work" python3 -I -B -S code/lowdirect_extra.py
from collections import defaultdict
from fractions import Fraction as F
from math import gcd, isqrt, lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path("code").resolve()))
sys.path.insert(0, str(Path("../../wave4/tools").resolve()))
import fibrekit as fk
from lowdirect import I, divisors, factors, gamma, jordan


def witness():
    q, c = 37, 41
    primes = [2, 3, 5, 7, 11, 13, 17, q, c]
    assert all(all(t % a for a in range(2, isqrt(t)+1)) for t in primes)
    assert all(any(t % a == 0 for a in range(2, isqrt(t)+1)) for t in range(q+1, c))
    d = q*3*5*7**4*11**4*13**2*17**3
    p = 2*c*d+1

    def order_test(base, n):
        assert pow(base, n, p) == 1
        tests = [pow(base, n//t, p) for t in primes if n % t == 0]
        assert 1 not in tests
        print("order", base, n, *tests)
    order_test(7, p-1)
    order_test(9, d)
    order_test(25, d//3)
    assert 2**46 < d and 2**41 < p <= 2**256 and p % 4 == 3
    assert gcd(2*d+1, 15015) == 1 and (2*d+1) % 73 == 0 and 2*d+1 > 73
    assert gcd(2*d+1, 111546435) == 1
    assert gamma(d, d//3) == 1
    print("witness", p, q, c, d, d//3, (2*d+1)//73)


def small(q, W, strong=False):
    limit, Y = 1 << 20, 1 << 10
    low = defaultdict(F)
    rows = []
    for p in W:
        if fk.top_prime(p) != q:
            continue
        m = (p-1)//2
        h, g = fk.periods(p)
        D = lcm(h, g)
        G = gamma(h, g)
        a, r = 0, D
        while r % q == 0:
            r //= q
            a += 1
        value = G*I(r)/D
        own = max(factors(m)) == q
        if own and m <= Y:
            for d in divisors(r):
                low[d] += value
            continue
        w = m
        while w % q == 0:
            w //= q
        rho = I(w)/(m*value) if own else F(0)
        assert 0 <= rho <= 1
        rows.append((p, m, h, g, a, r, D, G, value, rho, G*(1-rho)))
    k = len(rows)
    used = {t[1] for t in rows if t[9]}
    remaining = {t[5] for t in rows if t[10]}
    B = defaultdict(F)
    sharp = defaultdict(F)
    cash = defaultdict(F)
    collisions = 0
    free = 0
    for m in range((Y//2)*2+1, limit+1, 2):
        if m % q or max(factors(m)) != q or gcd(2*m+1, 15015) != 1:
            continue
        b, w = 0, m
        while w % q == 0:
            w //= q
            b += 1
        marked = gcd(2*m+1, 111546435) == 1
        for d in divisors(w):
            B[d] += F(I(w), m)
            if marked:
                sharp[d] += F(I(w), m)
        if strong and (not marked or all((2*m+1) % t for t in range(29, 998, 2))):
            continue
        if m in used:
            continue
        owners = [r for r in remaining if w % r == 0 and w//r <= 31]
        if owners:
            free += 1
            collisions += len(owners) > 1
            r = max(owners)
            cash[r, b] += F(I(w), I(r)*(w//r))
    bonus = [F(0)]*k
    for i in sorted(range(k), key=lambda i: (
            rows[i][7] > 1, rows[i][9] > 0, rows[i][0])):
        a, r, need = rows[i][4], rows[i][5], rows[i][10]
        bonus[i] = min(need, cash[r, a])
        cash[r, a] -= bonus[i]
    pooled = defaultdict(F)
    for (r, b), rest in cash.items():
        pooled[r] += rest/q**b
    demand = defaultdict(F)
    for i, t in enumerate(rows):
        demand[t[5]] += (t[-1]-bonus[i])/q**t[4]
    paid = defaultdict(F)
    gain = full = pooled_count = 0
    by_d = defaultdict(list)
    credits = {}
    for i, (p, m, h, g, a, r, D, G, value, rho, need) in enumerate(rows):
        theta = min(F(1), pooled[r]/demand[r]) if demand[r] else F(0)
        credit = rho + (bonus[i]+theta*(need-bonus[i]))/G
        assert rho <= credit <= 1
        credits[p] = credit
        gain += credit > rho
        full += credit == 1 and rho < 1
        pooled_count += credit > rho + bonus[i]/G
        for d in divisors(r):
            paid[d] += credit*value
            by_d[d].append(i)
    assert all(v <= B[d] for d, v in paid.items())

    def z(t, e):
        h, g, D, G = t[2], t[3], t[6], t[7]
        H = max(h//gcd(h,e), g//gcd(g,e))
        return min(F(1), F(D, e*H)/G)
    if strong:
        assert all(v <= sharp[d] for d, v in paid.items())
    P = xi = delta = cost = F(0)
    alt = d_alt = F(0)
    free_rows = 0
    for d in set(by_d) | set(low) | set(B):
        group = [rows[i] for i in by_d[d]]
        j, u, b = jordan(d), low[d], B[d]
        P += j*(u+b)**2
        actual = F(0)
        for t in group:
            for s in group:
                e = gcd(t[5], s[5])
                actual += t[8]*s[8]*min(z(t,e), z(s,e))
        average = square = excess = F(0)
        spare = b-sharp[d] if strong else F(0)
        ex2 = ex1 = de = F(0)
        points = sorted({F(0), F(1)} | {z(t,d) for t in group})
        for x,y in zip(points, points[1:]):
            A = sum(t[8] for t in group if z(t,d) >= y)
            E = sum(t[8]*(1-credits[t[0]]) for t in group if z(t,d) >= y)
            assert A <= b-spare+E
            ex2 += (y-x)*(E-spare)**2
            ex1 += (y-x)*(E-spare)
            de += (y-x)*max(0, E-spare)**2
            average += (y-x)*A
            square += (y-x)*A**2
            excess += (y-x)*max(0, A-b)**2
        diag = sum(t[8]**2*(z(t,d)-1/t[7]) for t in group)
        assert actual <= square-diag <= square
        cost += j*(u*u+2*u*average+actual)
        xi += j*max(0, square-diag-b*b+2*u*(average-b))
        delta += j*excess
        subdiag = sum(t[8]**2*(z(t,d)-1/t[7]) for t in group if credits[t[0]] < 1)
        alt += j*max(0, ex2+2*(u+b)*ex1-subdiag)
        d_alt += j*de
        if group and spare > 0 and not de:
            free_rows += 1
    assert cost <= P+xi
    assert max(0, xi-delta)**2 <= 4*P*delta
    assert xi <= alt and delta <= d_alt
    assert max(0, alt-d_alt)**2 <= 4*P*d_alt
    print("sharp" if strong else "toy", q, k, len(remaining), free, collisions, gain,
          full, pooled_count, len(by_d), sum(len(v)**2 for v in by_d.values()), free_rows)


if __name__ == "__main__":
    assert __debug__
    witness()
    W = fk.inert_primes(2**7+1, 2**16)
    for q in (37, 41, 101):
        small(q, W)
        small(q, W, True)
