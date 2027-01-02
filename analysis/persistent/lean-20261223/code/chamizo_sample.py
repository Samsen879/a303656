"""Finite tests of the four Chamizo ranges, normalization and endpoints."""
from fractions import Fraction
from math import isqrt
from pathlib import Path
import argparse

HERE = Path(__file__).resolve().parent
LIMIT = 8192
MS = 1024
EPS = 1/96
A = 64


def reps(Y):
    out = [0] * (Y + 1)
    for a in range(-isqrt(Y), isqrt(Y) + 1):
        b = isqrt(Y - a*a)
        for z in range(-b, b+1):
            out[a*a+z*z] += 1
    return out


def coeff(m):
    assert m > 0
    p2 = m & -m
    odd = m // p2
    ds = [d for d in range(1, m+1) if m % d == 0]
    sigma = sum(d for d in ds if d % 2)
    original = Fraction(8 * abs(2*p2-3) * sigma, m)
    # Audit against the signed divisor formula and the reciprocal sum.
    assert original == Fraction(8*sum((-1)**(d+m)*d for d in ds), m)
    kappa = 1 if p2 == 1 else 2-Fraction(3, p2)
    assert original == 8*kappa*sum(Fraction(1,d) for d in ds if d % 2)
    assert sigma == sum(d for d in range(1, odd+1) if odd % d == 0)
    return original


def branch(x, m):
    # The boundaries are compared as integers, so ties are exact.
    if m**117 <= x**64:
        return 0, x**(2/3)
    if m**89 <= x**64:
        return 1, m**(39/128)*x**0.5
    if m <= x:
        return 2, m**(7/96)*x**(2/3)
    return 3, m**(13/32)*x**(1/3)


def powers(b, x):
    p = 1
    while p <= x:
        yield p
        p *= b


def document():
    r = reps(LIMIT + MS)
    assert r[0] == 1 and r[1] == 4
    xs = sorted(set([1 << j for j in range(14)] + [3, 7, 11, 12, 31, 127, 511]))
    worst = [(0.0, 0, 0, 0)] * 4
    counts = [0] * 4
    best = (0.0, 0, 0)
    small = {}
    main = {}
    for m in range(1, MS + 1):
        c = main[m] = coeff(m)
        if m <= 128:
            small[m] = []
        last = -1
        acc = 0
        for x in xs:
            for t in range(last+1, x+1):
                acc += r[t]*r[t+m]
                if m <= 128 and t <= 512:
                    small[m].append(acc)
            last = x
            err = abs(acc-x*c)
            j, z = branch(x, m)
            ratio = float(err)*m**(-EPS)/z
            assert 0 <= ratio <= A
            counts[j] += 1
            worst[j] = max(worst[j], (ratio, x, m, acc))
            if m <= x:
                assert z <= (1+1e-12) * x**(71/96)
                ratio2 = float(err)/x**0.75
                assert ratio2 <= A
                best = max(best, (ratio2, x, m))
    assert all(counts) and sum(counts) == MS*len(xs)
    assert small[1][1] == 20 and (small[2][3], small[2][12]) == (20, 52)
    checks = 0
    for X in range(4, 257):
        shifts = [a+b for a in powers(3, X//2) for b in powers(5, X//2) if 2*(a+b) <= X]
        for s in shifts:
            for t in shifts:
                if s <= t:
                    continue
                m = s-t
                lo, hi = X-s-1, 2*X-s
                assert 1 <= m <= lo < hi and hi-lo == X+1
                actual = sum(r[n-s]*r[n-t] for n in range(X, 2*X+1))
                assert actual == small[m][hi]-small[m][lo]
                assert abs(actual-(X+1)*main[m]) <= 2*A*(2*X)**0.75
                checks += 1
    lines = ["## G3 · Chamizo 四段、等号与主项", "",
             "运行 `python3 -I -B code/chamizo_sample.py --check`。"
             "带符号有序格点直接枚举至 9216，计入 t=0。"
             "对 1≤m≤1024，逐个比对 |2^(k+1)−3|σ(m₀)/m、带符号除数和除以 m、"
             "κ₂ 乘奇除数倒数和这三种有理数，主项另乘 8。"
             "取 ε=1/96、试验 A=64。x 取 1 到 8192 的 2 的幂以及 3、7、11、12、31、127、511。"
             "分界用整数幂精确比较，R 表示当前分支右端（不含 A）。", "",
             "|分段|样本数|最大 m^(−ε)·\\|E\\|/R|对应 (x,m)|S(x,m)|",
             "|---|---:|---:|---:|---:|"]
    labels = ("m^(117/64)≤x", "m^(89/64)≤x<m^(117/64)", "m≤x<m^(89/64)", "x<m")
    for label, n, (value, x, m, s) in zip(labels, counts, worst, strict=True):
        lines.append(f"|{label}|{n}|{value:.8f}|({x},{m})|{s}|")
    lines += ["", f"在 m≤x 的样本中，|E|/x^(3/4) 最大为 {best[0]:.8f}，"
              f"位于 ({best[1]},{best[2]})。对每个 4≤X≤256 和所有 2≤t<s≤X/2 的实际幂和"
              f"（保留指数重数），另验 {checks} 组前缀差和端点范围。"
              "X=8、s=4、t=2 对应 S(12,2)−S(3,2)=52−20=32。"
              "全部计数及有理主项精确，分数次幂和比值的展示用双精度。"
              "这些样本不决定文献常数，也不证明统一估计。"]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = document()
    path = HERE / "chamizo-output.md"
    if args.check:
        if path.read_text(encoding="utf-8") != result:
            raise SystemExit("Stale Chamizo samples")
    else:
        path.write_text(result, encoding="utf-8")
    print("Verified all four Chamizo branches and the integer window endpoints.")
