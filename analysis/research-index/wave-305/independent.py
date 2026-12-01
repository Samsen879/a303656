"""Independent prime panel, directed group factors, Abel check and pinned window comparison."""
from array import array
from collections import defaultdict
from fractions import Fraction
from math import factorial, gcd, isqrt
from pathlib import Path
import sys

F = Fraction
BASE = Path(__file__).resolve().parent
END = 1 << 24
CLOCK_SCALE = 10**24
FACTOR_SCALE = 10**12


def ceiling(x):
    return -((-x.numerator) // x.denominator)


def panel():
    spf = array("I", [0]) * (END // 2)
    for p in range(3, isqrt(END) + 1, 2):
        if spf[p // 2]:
            continue
        for q in range(p * p, END, 2 * p):
            if spf[q // 2] == 0:
                spf[q // 2] = p

    def factor(n):
        while n > 1:
            p = spf[n // 2] or n
            v = 0
            while n % p == 0:
                n //= p
                v += 1
            yield p, v

    def clock(base, q, factors):
        k = (q - 1) // 2
        for p, _ in reversed(factors):
            while k % p == 0 and pow(base, k // p, q) == 1:
                k //= p
        assert pow(base, k, q) == 1
        assert all(pow(base, k // p, q) != 1 for p, _ in factors if k % p == 0)
        return k

    tables = [defaultdict(lambda: defaultdict(lambda: F(1))) for _ in range(3)]
    primes = [0, 0]
    example = None
    for q in range(35803, END, 4):
        if spf[q // 2]:
            continue
        small = q < 1 << 20
        primes[0] += small
        primes[1] += 1
        factors = list(factor((q - 1) // 2))
        for base, indices in ((9, (0, 1) if small else (1,)), (pow(5, 18, q), (2,))):
            k = clock(base, q, factors)
            if q == 39367 and base == 9:
                example = k
            if k == 1:
                continue
            r, exponent = max(factor(k))
            for index in indices:
                tables[index][r][exponent] *= F(q - 2, q - 1)
    assert example == 3**9
    assert primes == [39158, 537193]
    assert [len(table) for table in tables] == [10932, 122724, 122724]
    print("panel", primes, [len(table) for table in tables], flush=True)
    return tables


def valuations(r, absent):
    top = max(absent)
    cumulative = [F(1)] * (top + 1)
    for threshold in range(top - 1, -1, -1):
        cumulative[threshold] = cumulative[threshold+1] * absent.get(threshold + 1, 1)
    probability = [cumulative[0]] + [
        cumulative[i] - cumulative[i - 1] for i in range(1, top + 1)
    ]
    return [
        sum(mass / r**max(i - sold, 0) for i, mass in enumerate(probability))
        for sold in range(top + 1)
    ]


def log_bounds(x):
    terms = sum(x**j / j for j in range(1, 5))
    return terms, terms + x**5 / (5 * (1 - x))


def directed(table, limits):
    cap = max(limits)
    cost_bins = defaultdict(list)
    base = 0
    for r, absent in table.items():
        values = valuations(r, absent)
        lo, _ = log_bounds(1 - values[0])
        base += (lo * CLOCK_SCALE).__floor__()
        cost = (r**32).bit_length() - 1
        if cost <= cap:
            for prev, cur in zip(values, values[1:]):
                assert 0 < prev <= cur <= 1
                _, hi = log_bounds(1 - prev / cur)
                cost_bins[cost].append(ceiling(CLOCK_SCALE * hi))

    # Bounded knapsack on a batch of equal costs. The cumulative sorted
    # weights are the exact optimal refund for taking that number in a batch.
    dp = [0] * (cap + 1)
    for cost, values in sorted(cost_bins.items()):
        previous = dp.copy()
        refund = 0
        for count, value in enumerate(sorted(values, reverse=True)[: cap // cost], 1):
            refund += value
            spend = count * cost
            for i in range(spend, cap + 1):
                dp[i] = max(dp[i], previous[i - spend] + refund)
    answer = {}
    for c in limits:
        residual = F(base - dp[c], CLOCK_SCALE)
        assert residual > 0
        answer[c] = ceiling(FACTOR_SCALE / sum(residual**j / factorial(j) for j in range(9)))
    assert list(answer.values()) == sorted(answer.values())
    return answer


def proof_controls():
    certs = {
        5835553: (5, (2, 2, 2, 2, 2, 3, 89, 683)),
        23342213: (2, (2, 2, 5835553)),
        192153584101141051: (2, (2, 3, 5, 5, 23, 37, 64489, 23342213)),
        1152921504606846307: (2, (2, 3, 192153584101141051)),
    }

    def prime(p):
        if p not in certs:
            return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))
        a, factors = certs[p]
        product = 1
        for q in factors:
            assert prime(q)
            product *= q
        return (product == p - 1 and pow(a, p - 1, p) == 1 and
                all(gcd(pow(a, (p - 1) // q, p) - 1, p) == 1 for q in set(factors)))

    q, p = 39367, 1152921504606846307
    assert prime(q) and p % 4 == 3 and prime(p)
    assert (p - 1) % 3 == 0 and (p - 1) % 9 != 0
    assert pow(9, (p - 1) // 3, p) != 1
    assert valuations(3, {9: F(q - 2, q - 1)})[1] == F(129136883, 129140163)
    assert 2**24 < 2**60 and (2**30)**32 == 2**960
    assert 2**904 <= (17947**2)**32 < 2**905

    # Use irregular real windows to exercise shifted counts, duplicate labels
    # and the fact that physical interval length and integer count can differ.
    for X in (F(401, 4), F(403, 4), F(79, 1)):
        den = (2 * X).__floor__() - X.__floor__()
        labels = (2, 4, 6, 28, 28)
        for shift in labels:
            shifted = list(range((X-shift).__floor__()+1, (2*X-shift).__floor__()+1))
            assert len(shifted) == den
            assert [u+shift for u in shifted] == list(range(X.__floor__()+1, (2*X).__floor__()+1))
    assert F(401, 4) / 100 == F(401, 400)
    print("prime, singleton clock, reservoir budgets and physical-floor controls", flush=True)


def cutoff_table(A):
    out = {}
    # Exact positive Abel decomposition, with a separate frozen low panel.
    for first in range(20, 51):
        end = 23 if first < 24 else 50
        current = A[first] * WEIGHTS[first]
        for t in range(first + 1, end + 1):
            diff = WEIGHTS[t] - WEIGHTS[t-1]
            assert diff >= 0
            current += A[t] * diff
        out[first] = current
    assert all(out[j] >= out[j+1] for j in range(20, 50))

    masses = {j:F((j % 7)+1, 263) for j in range(20, 55)}
    tails = {j:sum(v for k,v in masses.items() if k >= j) for j in A}
    for first in A:
        end = 23 if first < 24 else 50
        direct = sum(masses[t] * WEIGHTS[min(t,end)] for t in range(first,55))
        through_tails = tails[first] * WEIGHTS[first] + sum(
            tails[t] * (WEIGHTS[t]-WEIGHTS[t-1]) for t in range(first+1,end+1))
        assert direct == through_tails
    return out


if __name__ == "__main__":
    proof_controls()
    table20, table24, table5 = panel()
    short = directed(table20, [32*j-1 for j in range(20,24)])
    long = directed(table24, sorted([32*j-1 for j in range(24,60)] + [960]))
    five = directed(table5, [904])
    terminal = long[1887], long[960], five[904]
    assert terminal == (802131219569, 798423334454, 798364172054)
    WEIGHTS = {j:F((short if j<24 else long)[32*j-1], FACTOR_SCALE) for j in range(20,50)}
    WEIGHTS[50] = F(max(terminal), FACTOR_SCALE)
    assert WEIGHTS[23] >= WEIGHTS[50]
    print("terminal", *terminal)
    print("weights", *(int(WEIGHTS[j]*FACTOR_SCALE) for j in range(20,51)), flush=True)

    # The new arithmetic and the Abel map above are independent. Invoke
    # the same immutable endpoint inputs now using these group factors.
    root = BASE/'sources'/'2447'/'replay.py'
    scalar = root.read_text().split('\nimport contextlib\n', 1)[1]
    prior = BASE/'sources'/'wave295'/'sources'
    sys.argv = [str(root), str(prior/'wave290'/'window.py'), str(prior/'posterior.json')]
    exec(compile("import contextlib\n"+scalar, str(root), "exec"), globals())
