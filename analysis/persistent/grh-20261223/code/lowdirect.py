# Replay from the GRH directory: bash code/lowdirect.sh build && bash code/lowdirect.sh check
from collections import defaultdict
from fractions import Fraction as F
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import resource
import subprocess
import sys

RECEIPTS = Path("code/receipts")
S = 1 << 54
R = 1155
UNIT = 1 << 44
PRIMES = [p for p in range(3, 252, 2)
          if all(p % d for d in range(3, isqrt(p)+1, 2))]
TOPS = [p for p in PRIMES if 31 < p <= 241]


def ceil(x):
    return -(-x.numerator // x.denominator)


def upper_root(x, scale=10**24):
    a = x.numerator * scale**2
    b = x.denominator
    z = isqrt(a//b)
    return F(z + (z*z*b < a), scale)


def step(p):
    return (p**16).bit_length()


def factors(n):
    result = {}
    d = 3
    while d*d <= n:
        if n % d == 0:
            v = 0
            while n % d == 0:
                n //= d
                v += 1
            result[d] = v
        d += 2
    if n > 1:
        result[n] = 1
    return result


def divisors(n):
    result = [1]
    for p, v in factors(n).items():
        result = [a*p**i for a in result for i in range(v+1)]
    return result


def I(n):
    return prod((F(4, 3) if p <= 31 else F(2)) for p in factors(n))


def jordan(e):
    s = F(1)
    for p, v in factors(e).items():
        s *= F(p**v, I(p))-F(p**(v-1), I(p**(v-1)))
    return s


def gamma(h, g):
    d = lcm(h, g)
    k = d // gcd(h, g)
    if 16*k*k <= d:
        return F(1)
    t = 0
    while t**3 * d < 41**3 * k*k:
        t += 1
    return min(F(d, max(h, g)), F(t, 16))


def threshold(q, J):
    # Rebuild from the old tables, retaining the H rows already visited.
    t = [[UNIT * (gcd(2*a+1, R) == 1) for a in range(R)]]
    t += [[0]*R for _ in range(16*J)]
    for p in PRIMES:
        if p > q:
            break
        b = step(p)
        perm = [p*a % R for a in range(R)]
        f = [1 if p == q or (R % p == 0 and a % p == 0)
             else 2 if p > 31 else 0 for a in range(R)]
        init = (max(t[0])+p-2)//(p-1)
        y = [init]*R

        def shift(u, v, p=p, perm=perm):
            return [(u[i]+v[i]+p-1)//p for i in perm]
        for _ in range(52):
            y = shift(t[0], y)
        h = [y]
        for j in range(1, len(t)):
            i = max(0, j-b)
            h.append(shift(t[i], h[i]))
        t = [[z + (mul*v if mul else (4*v+2)//3)
              for z, v, mul in zip(row, hh, f)] for row, hh in zip(t, h)]
    return t


def low(q, lo, hi):
    return subprocess.check_output(
        [".work/lowdirect", str(q), str(lo), str(hi)],
        text=True, timeout=2400).strip()


def small(q, lo, hi, full):
    sys.path.insert(0, str(Path("../../wave4/tools").resolve()))
    import fibrekit as fk
    mask = prod(p for p in PRIMES if p <= 97)
    voxels = defaultdict(int)
    exact = defaultdict(F)
    leaves = adds = candidates = tests = passes = labels = 0
    common_index = large_gamma = readdress = 0
    rows = []
    # L(n) <= 32 hi - ceil(32 lg q) implies n < 2^(hi+1)/q here.
    for n in range(1, (1 << (hi+1))//q + 1, 2):
        ff = factors(n)
        if max(ff, default=1) >= q:
            continue
        if sum(v*((p**32).bit_length()-1) for p, v in ff.items()) > \
                32*hi - (q**32).bit_length():
            continue
        leaves += 1
        adds += len(ff)
        m = n
        while (m := m*q) <= 1 << hi:
            if m < 1 << lo:
                continue
            candidates += 1
            p = 2*m+1
            good = gcd(p, mask) == 1
            tests += good
            euler = good and pow(2, m, p) == (p-1 if p % 8 == 3 else 1)
            # These tiny examples have no surviving composites.
            actual = all(p % t for t in range(3, isqrt(p)+1, 2))
            assert euler == actual == fk.is_inert(p)
            if not actual:
                continue
            passes += 1
            h, g = fk.periods(p)
            d = lcm(h, g)
            assert max(factors(d)) == fk.top_prime(p)
            if fk.top_prime(p) != q:
                continue
            labels += 1
            common_index += d != m
            r = d
            while r % q == 0:
                r //= q
            G = gamma(h, g)
            large_gamma += G > 1
            readdress += r != n
            w = G*I(r)/d
            rows.append((r, w))
            for e in divisors(r):
                voxels[e] += ceil(S*w)
                exact[e] += w
    price = sum(ceil((1 << 16)*jordan(e))*x*x for e, x in voxels.items())
    exact_price = sum(jordan(e)*x*x for e, x in exact.items())
    assert exact_price <= F(price, 1 << 124)
    if full:
        # Check both directions and the diagonal by a separate double loop.
        assert exact_price == sum(
            x*y*gcd(r, t)/I(gcd(r, t)) for r, x in rows for t, y in rows)
    actual = low(q, lo, hi).split()
    assert actual[0] == "low"
    expected = [q, lo, hi, leaves, adds, candidates, tests, passes, labels,
                common_index, large_gamma, readdress, len(voxels), voxels[1], price]
    assert expected == [int(a) for a in actual[1:-1]]
    if full:
        t = threshold(q, hi)
        mix = 0
        for e, x in voxels.items():
            i = sum(step(p)*v for p, v in factors(e).items())
            mix += ceil(x*jordan(e)*I(e)/e)*t[max(0, 16*hi-i-step(q))][e*q % R]
        assert int(actual[-1]) == mix
    print("small", "all" if full else "low", *expected, actual[-1] if full else "-")


def counts(q, J):
    # Independent cumulative counts for the length cutoff and all divisibility edges.
    lim = 32*J-(q**32).bit_length()
    degree = [(p**32).bit_length()-1 for p in PRIMES if p < q]
    a = [1]*(lim+1)
    for b in degree:
        for j in range(b, lim+1):
            a[j] += a[j-b]
    return a[-1], sum(a[lim-b] for b in degree if b <= lim)


def check():
    small(41, 10, 19, True)
    small(101, 10, 22, False)
    small(241, 10, 22, False)
    t = [counts(q, 46) for q in TOPS]
    print("planned", len(TOPS), sum(n for n, _ in t), max(n for n, _ in t),
          sum(k for _, k in t))


def read_rows(which):
    result = {}
    fn = RECEIPTS / ("lowdirect_" + which + ".txt")
    for line in fn.read_text().splitlines():
        name, q, *rest = line.split()
        q = int(q)
        assert name == which and q not in result
        result[q] = tuple(map(int, rest))
    assert sorted(result) == TOPS
    return result


def price():
    L = read_rows("low")
    H = read_rows("high")
    old = list(map(int, next(s for s in (
        RECEIPTS / "close_15015_251_16_4.csv").read_text().splitlines()
        if s.startswith("46,")).split(",")))
    assert sum(H[q][2] for q in TOPS if q <= 97) == old[1]
    assert sum(H[q][2] for q in TOPS if q > 97) <= old[2]
    values = {}
    net = {}
    rebate = {}
    for line in (RECEIPTS / "lowdirect_floor.txt").read_text().splitlines():
        if line.startswith("discount "):
            q, a, b = map(int, line.split()[1:])
            assert q not in rebate and 0 < b <= a
            rebate[q] = a, b
    assert sorted(rebate) == TOPS
    scale = 10**21
    print("scale", scale)
    print("q L H X twice_X combined simple")
    for q in TOPS:
        lo, hi, nodes, adds, candidates, tests, passes, labels, common, big, \
            redirected, nonzero, maxweight, A, B = L[q]
        J, y, z = H[q]
        assert (lo, hi, J) == (40, 46, 46)
        assert counts(q, J) == (nodes, adds)
        assert candidates >= tests >= passes >= labels >= common >= redirected >= 0
        assert labels >= big >= 0 and nodes >= nonzero > 0 and maxweight > 0
        assert y <= z and min(A, B, y) > 0
        l = F(A, 1 << 124)
        h = F(y, 1 << 150)
        x = F(B, (1 << 98)*q)
        t = upper_root(l*h)
        cross = min(x, t)
        values[q] = l, h, x, 2*cross, l+h+2*cross, l+h+2*t
        print(q, *(ceil(v*scale) for v in values[q]))
        a, b = rebate[q]
        row = []
        for eta in (F(1,2), F(1)):
            hp = h-eta*(2*a-eta*b)/10**24
            assert 0 < hp < h
            total = l+hp+2*min(x, upper_root(l*hp))
            assert total <= values[q][4]
            row.extend((hp, total))
        net[q] = row
    print("ranges lo hi L H X twice_X combined simple sqrt_combined")
    for a, b in [(37, 97), (101, 149), (151, 199), (211, 241), (101, 241), (37, 241)]:
        sub = [v for q, v in values.items() if a <= q <= b]
        total = list(map(sum, zip(*sub)))
        print("range", a, b, *(ceil(x*scale) for x in total),
              ceil(upper_root(total[4])*scale))
    print("net_columns lo hi H_half P_half H_all P_all sqrt_P_half sqrt_P_all")
    for a, b in ((37,97), (101,241), (37,241)):
        total = list(map(sum, zip(*(row for q, row in net.items() if a<=q<=b))))
        print("net", a, b, *(ceil(x*scale) for x in total),
              *(ceil(upper_root(total[i])*scale) for i in (1,3)))
    print("mixed_improved", sum(v[4] < v[5] for v in values.values()))
    print("totals nodes edges candidates tests passes labels C_gt_1 gamma_gt_1 redirects nonzero")
    print("counts", *map(sum, zip(*(v[2:12] for v in L.values()))))


if __name__ == "__main__":
    assert __debug__
    if sys.argv[1] == "check":
        check()
    elif sys.argv[1] == "price":
        price()
    elif sys.argv[1] == "low":
        first, last = map(int, sys.argv[2:]) if len(sys.argv) == 4 else (37, 241)
        assert 37 <= first <= last <= 241
        for q in TOPS:
            if first <= q <= last:
                print(low(q, 40, 46), flush=True)
        print("peak child KiB", resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss,
              file=sys.stderr)
    else:
        raise SystemExit("use check, price or low [first last]")
