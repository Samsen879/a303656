"""Finite checks on the elementary estimates in G5. No Lean input."""
import argparse
from array import array
from fractions import Fraction
from math import fsum, isqrt, log
from pathlib import Path

LIMIT = 10**6


def sieve():
    # Store any prime divisor. Walking this table with repeated division
    # gives the complete factorization, including multiplicities.
    divisor = array("I", [0]) * (LIMIT + 1)
    primes = []
    for p in range(2, LIMIT + 1):
        if divisor[p]:
            continue
        primes.append(p)
        for m in range(p, LIMIT + 1, p):
            divisor[m] = p
    assert len(primes) == 78498
    return primes, divisor


def factor(n, divisor):
    result = {}
    while n != 1:
        l = divisor[n]
        assert l > 1 and n % l == 0
        result[l] = result.get(l, 0) + 1
        n //= l
    return result


def orders(primes, divisor):
    values = []
    for p in primes:
        if p == 5:
            continue
        t = p - 1
        for l in factor(t, divisor):
            while t % l == 0 and pow(5, t // l, p) == 1:
                t //= l
        assert pow(5, t, p) == 1
        fac = factor(t, divisor)
        assert all(pow(5, t // l, p) != 1 for l in fac)
        values.append((p, t, max(fac, default=1)))
    return values


def mu(n, divisor):
    fac = factor(n, divisor)
    if any(e > 1 for e in fac.values()):
        return 0
    return (-1) ** len(fac)


def quadratic(h, l, z, N, divisor):
    levels = [r for r in range(1, z+1) if r % l and mu(r, divisor)]
    G = sum(Fraction(1, r) for r in levels)
    assert G >= 1 and 8 * G >= log(z+1)
    weights = [(r, d, Fraction(mu(r, divisor) * mu(r//d, divisor) * d, r))
               for r in levels for d in range(1, r+1) if r % d == 0]
    assert all(abs(w) <= 1 for _, _, w in weights)
    lhs, middle = 0, 0
    for j in range(N):
        n = h*j+1
        value = sum(w for _, d, w in weights if n % d == 0)
        if n > z and divisor[n] == n:
            assert value == G
            lhs += 1
        middle += value**2
    assert lhs * G**2 <= middle <= N*G + z**4
    return lhs, G, middle, N*G + z**4


def progressions(x, primes, divisor):
    # Direct enumeration in each progression, independent of order data.
    result = {}
    for l in primes:
        if l > isqrt(x):
            break
        h = l
        while h <= isqrt(x):
            count = sum(divisor[q] == q for q in range(1+h, x+1, h))
            assert count * h * log(x) <= 264*x
            result[h] = count
            h *= l
    return result


def document():
    primes, divisor = sieve()
    values = orders(primes, divisor)
    lines = [
        "## G5 · 逐层核对筛法与弱计数界",
        "",
        "运行 `python3 -I -B code/sieve_sample.py --check`。先用有理数直接展开每个平方权。"
        "记 S={j<N | hj+1 是大于 z 的素数}，G 为保留水平的倒数和。"
        "逐项检查 |S|G²≤∑ⱼ(∑ᵣ row(r,hj+1))²≤NG+z⁴。",
        "",
        "|h|z|N|比 z 大的素数个数|G|平方和|NG+z⁴|",
        "|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for h, l, z, N in [(4, 2, 6, 13), (9, 3, 12, 140), (5, 5, 20, 1000)]:
        count, G, total, bound = quadratic(h, l, z, N, divisor)
        lines.append(f"|{h}|{z}|{N}|{count}|{G}|{total}|{bound}|")
    lines += [
        "", "对所有 2≤ℓ^k≤√x 的素数幂 h=ℓ^k，逐条扫描 1+h, 1+2h, …。"
        "下表列出 π(x;h,1) h log x/x 最大的模数，Lean 上界为 264。",
        "", "|x|模数个数|达到最大值的 h|对应计数|最大比值|", "|---:|---:|---:|---:|---:|",
    ]
    tests = []
    for x in (17, 49, 1000, 10000, LIMIT):
        counts = progressions(x, primes, divisor)
        h = max(counts, key=lambda m: m*counts[m])
        lines.append(f"|{x}|{len(counts)}|{h}|{counts[h]}|{counts[h]*h*log(x)/x:.8f}|")
        for y in sorted({2, 3, 5, isqrt(x), x}):
            good = [(p, t) for p, t, b in values if p <= x and b <= y]
            cut = isqrt(isqrt(x))
            small = sum(t <= cut for p, t in good)
            moment = fsum(log(t) for p, t in good)
            ratio = len(good) * log(x)**2 / (x*log(y))
            assert ratio <= 12800 and small <= 3*cut**2
            if x == 17 and y == 2:
                assert good == [(2, 1), (3, 2), (13, 4), (17, 16)]
            if y <= isqrt(x):
                # Truncate the p-1 valuations, checking every claimed
                # inequality before summing over p and the prime bases.
                for p, t in good:
                    for l, e in factor(t, divisor).items():
                        h0, k = l, 0
                        while h0 <= isqrt(x) and (p-1) % h0 == 0:
                            h0 *= l
                            k += 1
                        assert e <= 3*k
                scaled = moment * log(x) / (x*log(y))
                assert scaled <= 3168
                scaled_text = f"{scaled:.8f}"
            else:
                scaled_text = "直接估计"
            tests.append(f"|{x}|{y}|{cut}|{small}|{len(good)-small}|{scaled_text}|{ratio:.8f}|")
    lines += [
        "", "独立分解 p−1，求 5 的阶并核对所有极大真因子。共检查 78497 个阶。"
        "小阶指 t≤⌊x^(1/4)⌋。M 是入选各阶 log t 之和乘以 log x/(x log y)，"
        "当 y≤√x 时上界为 3168。R=L₅(x,y) log²x/(x log y) 的统一上界为 12800。",
        "", "|x|y|截断|小阶|大阶|M|R|", "|---:|---:|---:|---:|---:|---:|---:|",
        *tests,
        "", "计数和分解均使用整数。表中的对数用双精度近似。另见 G1 对 p≤10⁷ 的倒数和表，"
        "十组和均小于 1，也就小于 3·12800=38400。无穷范围的证明独立于本脚本。",
    ]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    path = Path(__file__).with_name("sieve-output.md")
    result = document()
    if args.check:
        if path.read_text(encoding="utf-8") != result:
            raise SystemExit("Stale G5 sample data")
    else:
        path.write_text(result, encoding="utf-8")
    print("Checked Selberg sums, prime-power progressions and 78497 orders.")
