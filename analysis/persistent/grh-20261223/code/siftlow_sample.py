# Replay: TMPDIR="$PWD/.work" python3 -I -B -S code/siftlow_sample.py
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import isqrt, lcm, prod, ceil, gcd
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[3]/"wave4"/"tools"))
import fibrekit as fk
from siftlow import direct, angular

N = 1 << 19
start = 1 << 40
start += (3-start) % 6
top = start+6*(N-1)


def sieve():
    limit = isqrt(2*top+1)
    ps = bytearray([1])*(limit+1)
    for p in range(2, isqrt(limit)+1):
        if ps[p]:
            n = 1+(limit-p*p)//p
            ps[p*p::p] = bytes(n)
    primes = [p for p in range(5, limit+1, 2) if ps[p]]
    a = bytearray([1])*N
    for p in primes:
        r = (-(2*start+1)*pow(12, -1, p)) % p
        if r < N:
            a[r::p] = bytes(1+(N-1-r)//p)
    remain = {i: start+6*i for i, y in enumerate(a) if y}
    fac = defaultdict(dict)
    for i in remain:
        while remain[i] % 3 == 0:
            remain[i] //= 3
            fac[i][3] = 1+fac[i].get(3, 0)
    for p in primes:
        if p*p > top:
            break
        r = (-start*pow(6, -1, p)) % p
        for i in range(r, N, p):
            if a[i]:
                assert not remain[i] % p
                while not remain[i] % p:
                    remain[i] //= p
                    fac[i][p] = 1+fac[i].get(p, 0)
    for i, rem in remain.items():
        if rem != 1:
            fac[i][rem] = 1
        assert prod(p**k for p, k in fac[i].items()) == start+6*i
    return fac


def order(p, m, factors, base):
    h = m
    for s in factors:
        while h % s == 0 and pow(base, h//s, p) == 1:
            h //= s
    assert pow(base, h, p) == 1 and not m % h
    return h


# Exhaust only the two charts of primitive generators at a single prime power.
def common_line(m, n, s):
    p, t = 2*m+1, 2*n+1
    assert m % s == n % s == 0
    for a, b in ((9, 25), (25, 9)):
        x, y = pow(a, m//s, p), pow(a, n//s, t)
        z, w = pow(b, m//s, p), pow(b, n//s, t)
        r = u = 1
        for _ in range(s):
            if x == r and y == u:
                return True
            r, u = r*z % p, u*w % t
    return False


def I(s):
    return F(4, 3) if s <= 31 else 2


def Iv(m):
    return prod((I(s) for s in fk.factorize(m)), start=F(1))


def direction(m, n, q):
    d = gcd(m//q, n//q)
    assert d <= (top-start)//q
    c = 1
    divs = [(1, F(1))]
    for s, b in fk.factorize(d).items():
        inc = divs.copy()
        for a in range(1, b+1):
            j = F(s, I(s))-1 if a == 1 else F(s**(a-1)*(s-1), I(s))
            inc += [(e*s**a, j*w) for e, w in divs]
            if common_line(m, n, s**a):
                c *= s
        divs = inc
    J = d/Iv(d)
    assert sum(w for e, w in divs) == J and d % c == 0
    return d, c, J, divs


def incidence(sources):
    positive = [0 for _ in angular]
    val = [0 for _ in angular]
    tried = [0 for _ in angular]
    checks = 0
    witness = set()
    for q, z in sources.items():
        for i, (m, r) in enumerate(z):
            for n, s in z[:i]:
                j = q.bit_length()
                wanted = [k for k, (_, end, lo, u, B, H) in enumerate(angular) if
                          j <= end and min(r, s) > max(lo, j-13) and r+s > u]
                if not wanted:
                    continue
                d, c, J, divs = direction(m, n, q)
                checks += 1
                factor = None
                for k in wanted:
                    tried[k] += 2
                    B, H = angular[k][-2:]
                    if c <= B or d >= c*H:
                        continue
                    if factor is None:
                        factor = 0 if common_line(m, n, q) else F(q-1, q)
                    cost = (factor*c/Iv(d)-(sum(w for e, w in divs if e <= B)*(H-1)+J)/H)
                    if cost > 0:
                        witness.add((2*m+1, 2*n+1, q, r, s, d, c))
                        positive[k] += 2
                        val[k] += ceil(10**30*2*cost*Iv(m//q)*Iv(n//q)/(m*n))
    print("direction_checks_unordered", checks)
    for point in sorted(witness):
        print("positive_unordered", *point)
    return list(zip(tried, positive, val))

def main():
    fac = sieve()
    tested = labels = repeated = 0
    rows = defaultdict(Counter)
    sources = defaultdict(list)
    paid = [[0, 0] for _ in direct]
    for i, factors in fac.items():
        m = start+6*i
        p = 2*m+1
        q = max(factors)
        if q <= 241 or q >= 2**24:
            continue
        h = order(p, m, factors, 9)
        g = order(p, m, factors, 25)
        good = lcm(h, g) == m
        assert good == all(pow(9, m//s, p) != 1 or pow(25, m//s, p) != 1 for s in factors)
        if tested < 100 or i % 97 == 1:
            assert fk.is_inert(p) and fk.is_prime(p) and fk.periods(p) == (h, g)
            tested += 1
        if not good:
            continue
        labels += 1
        assert m < q**10 and m < 2**160
        score = sum((1+(s > 7))*k for s, k in factors.items() if s != q)-1
        if factors[q] > 1:
            repeated += 1
            score = -1
        rows[q][score] += 1
        sources[q].append((m, score))
        j = q.bit_length()
        L = m*m//(h*g)
        for r, (k, end, x, d, bonus, _) in enumerate(direct):
            if j > end or score <= max(x, j-d+int(j >= bonus)):
                paid[r][0] += 1
                paid[r][1] += L <= k
    print("M_bounds", start, top, "odd_multiples_of_3", N, "prime_labels", len(fac))
    print("crosschecks", tested, "in_C1", labels, "tops", len(rows), "repeated", repeated)
    for r, (a, b) in enumerate(paid, 1):
        print("D"+str(r), "full_zero", a, "both_full", b)
    count = 0
    credit = [0]*len(angular)
    for q, hist in rows.items():
        j = q.bit_length()
        for r, n in hist.items():
            for s, m in hist.items():
                z = n*(m-int(r == s))
                count += z
                for i, (_, end, low, total, _, _) in enumerate(angular):
                    if j > end or min(r, s) <= max(low, j-13) or r+s <= total:
                        credit[i] += z
    print("ordered_offdiag", count)
    tests = incidence(sources)
    for i, x in enumerate(credit, 1):
        n, r, v = tests[i-1]
        assert n == count-x
        print("A"+str(i), "paid_by_score_or_edge", x, "tested", n, "positive", r, "up30", v)


if __name__ == "__main__":
    main()
