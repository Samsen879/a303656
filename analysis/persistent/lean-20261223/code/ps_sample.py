"""Finite diagnostics for Lane A2 Lemma 8. No certificate is used by Lean."""
from array import array
from math import ceil, exp, fsum, log, sqrt
from pathlib import Path
import argparse

MAX_X = 10**7
HERE = Path(__file__).resolve().parent


def factors(n, spf):
    while n > 1:
        p = spf[n]
        yield p
        while n % p == 0:
            n //= p


def samples():
    # Smallest prime divisors, including for the p-1 and order factorizations.
    spf = array("I", range(MAX_X + 1))
    for d in range(2, 1 + int(sqrt(MAX_X))):
        if spf[d] == d:
            for n in range(d * d, MAX_X + 1, d):
                if spf[n] == n:
                    spf[n] = d
    rows = []
    for p in range(2, MAX_X + 1):
        if spf[p] != p or p == 5:
            continue
        t = p - 1
        for l in factors(p - 1, spf):
            while t % l == 0 and pow(5, t // l, p) == 1:
                t //= l
        # Check the order and all maximal proper divisors independently.
        assert pow(5, t, p) == 1 and (p - 1) % t == 0
        ls = list(factors(t, spf))
        assert all(pow(5, t // l, p) != 1 for l in ls)
        if p <= 1000:
            v, j = 5 % p, 1
            while v != 1:
                v, j = 5 * v % p, j + 1
            assert j == t
        rows.append((p, max(ls, default=1)))
    assert (2, 1) in rows and (7, 3) in rows
    assert len(rows) + 1 == 664579
    return rows


def document(rows):
    lines = [
        "## G1 · PS02 的范围与有限倒数和",
        "",
        "运行 `python3 -I -B code/ps_sample.py --check`。对 p≤10⁷ 且 p≠5，"
        "由 p−1 的分解求阶 t，复验 5ᵗ≡1 和每个素数 ℓ∣t 下 5^(t/ℓ)≢1。"
        "p≤1000 时另用逐次乘法比对。规定 P⁺(1)=1，π(x) 计入 5，L₅ 不计 5。"
        "共检查 664578 个阶。表中 y 从修正下端向上取整，另列 x=y 的边界。"
        "除 x=7、y=5 的 Lean 实例外，这些都是 Python 数值核对。",
        "",
        "|x|y|u|π(x)|L₅(x,y)|L₅ / psMain|",
        "|---:|---:|---:|---:|---:|---:|",
    ]
    for x in (7, 100, 10000, 10**6, MAX_X):
        low = exp(sqrt(log(x) * log(log(x))))
        prefix = [l for p, l in rows if p <= x]
        for y in sorted({ceil(low), x} | ({5} if x == 7 else set())):
            u = log(x) / log(y)
            assert low <= y <= x and 0 < u / 2 <= 2
            rho = 1 if u / 2 <= 1 else 1 - log(u / 2)
            pi = len(prefix) + 1
            count = sum(l <= y for l in prefix)
            main = u * rho * pi / log(2 * u)
            assert 0 < count <= 2 * main
            lines.append(f"|{x}|{y}|{u:.6f}|{pi}|{count}|{count / main:.8f}|")
    lines += [
        "", "这些点均有 u/2≤2，直接使用初值与 ρ(v)=1−log v（1≤v≤2）。"
        "试取 A=2，表中每一行均满足不等式。这不确定论文隐常数。下表固定上端 10⁷。",
        "", "|y|满足 p>y 且阶为 y-smooth 的素数个数|倒数和|", "|---:|---:|---:|",
    ]
    for y in (5, 7, 10, 50, 100, 500, 1000, 10000, 100000, 1000000):
        good = [p for p, l in rows if l <= y < p]
        mass = fsum(1 / p for p in good)
        lines.append(f"|{y}|{len(good)}|{mass:.10f}|")
    lines += ["", "计数为整数，实函数和倒数和为双精度近似。这些样本不能验证无穷尾部、"
              "任意实参数的一致估计或任何数值证书。"]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = document(samples())
    output = HERE / "ps-output.md"
    if args.check:
        if output.read_text(encoding="utf-8") != result:
            raise SystemExit("Stale PS02 sample data")
    else:
        output.write_text(result, encoding="utf-8")
    print("Verified 664578 orders, the PS02 samples and truncated harmonic sums.")
