"""Independent exact comparisons for G2. Run from the Lake project root."""
import argparse
from ast import literal_eval
from fractions import Fraction
from math import isqrt, pi, sqrt
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parents[1] / "acp_wave2_2026_11_16/source/acp_packet/src"))
import model

XS = (2, 64, 125, 256, 1024, 4096, 16384, 65536, 262144)


def squares(Y):
    counts = [0] * (Y + 1)
    for a in range(-isqrt(Y), isqrt(Y) + 1):
        bmax = isqrt(Y - a * a)
        for b in range(-bmax, bmax + 1):
            counts[a * a + b * b] += 1
    return counts


def powers(b, Y):
    out = []
    p = 1
    while p <= Y:
        out.append(p)
        p *= b
    return out


def weight_data(Y, r):
    # Each exponent pair contributes even when its sum collides with another.
    values, sizes = [0] * (Y + 1), [0] * (Y + 1)
    for x in powers(3, Y):
        for y in powers(5, Y):
            s = x + y
            if s <= Y:
                sizes[s] += 1
                for m in range(Y + 1 - s):
                    values[m + s] += r[m]
    for n in range(1, Y + 1):
        sizes[n] += sizes[n - 1]
    return sizes, values


def rect(X):
    a, b = [max(0, len(powers(d, 2 * X)) - 3) for d in (3, 5)]
    return a, b, a * b, (a + 3) * (b + 3) - a * b


def document():
    Y = 2 * max(XS)
    r = squares(Y)
    m, v = weight_data(Y, r)
    run = subprocess.run(["lake", "env", "lean", "code/WindowEval.lean"], cwd=HERE,
                         text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if run.returncode:
        raise SystemExit(run.stdout[:1200])
    # Lean pretty-printing may break a list across lines.
    raw = run.stdout.strip().replace("\n ", " ")
    lines = [literal_eval(line) for line in raw.splitlines()]
    assert lines == [r[:65], list(zip(m[:33], v[:33])), [list(rect(X)) for X in XS]]
    assert v[2:5] == [1, 4, 5] and m[2:5] == [1, 1, 2] and r[0] == 1
    text = ["## G2 · 原始 W、闭窗口与局部均值", "",
            "在项目目录运行 `python3 -I -B code/window_sample.py --check`。"
            "用带符号有序整数对直接枚举圆盘，按指数对累加贡献，保留相同平移的重数。"
            "与 `code/WindowEval.lean` 的 #eval 核对 m=0…64 的 r₂、n=0…32 的"
            " (domain.card, totalR) 和九组矩形数据。"
            "所有闭窗口都含 X+1 项而除以 X。", "",
            "|X|内矩形|外层点数|分母范围|W 窗口均值|W² 窗口均值|",
            "|---:|---:|---:|---:|---:|---:|"]
    for X in XS:
        a, b, inner, extra = rect(X)
        assert inner <= m[X] <= m[2*X] <= inner + extra
        if inner:
            assert 2 * (3**(a - 1) + 5**(b - 1)) <= X and extra <= 9 * (b + 3)
        W = [Fraction(v[n], m[n]) for n in range(X, 2*X + 1)]
        first, second = sum(W) / X, sum(t*t for t in W) / X
        text.append(f"|{X}|{a}×{b}|{extra}|{m[X]}–{m[2*X]}|"
                    f"{float(first):.8f}|{float(second):.8f}|")
    text += ["", "对每个 q 检查全部剩余类。圆盘的数值误差取九个窗口、每个窗口"
             "所有内矩形平移 s 及两个端点 2X−s、X−s−1 的最大值。"
             "末列为 X=262144 时 maxₐ |q·empirical(progression W q a)−πF_q(a)|，"
             "F_q 用仓库的 ACP model.py 求取。", "",
             "|q|检查的圆盘余数项|最大绝对偏差|偏差 / 显式误差上界的最大值|一阶矩差|",
             "|---:|---:|---:|---:|---:|"]
    X = max(XS)
    for q in (1, 3, 5, 8, 9, 12, 25, 35, 120):
        h = [0] * q
        for u in range(q):
            for w in range(q):
                h[(u*u+w*w) % q] += 1
        ends = {}
        for Z in XS:
            a, b, *_ = rect(Z)
            for i in range(a):
                for j in range(b):
                    s = 3**i + 5**j
                    for e in [2*Z-s, Z-s-1]:
                        ends.setdefault(e, []).append(Z)
        prefix = [0] * q
        nc = 0
        err = ratio = 0.0
        for n, z in enumerate(r):
            prefix[n % q] += z
            for Z in ends.get(n, ()):
                d = max(abs(prefix[a] - n*pi*h[a]/q**2) for a in range(q))
                cap = pi*(4*q*sqrt(2*Z) + 4*q*q)
                assert d <= cap
                err, ratio, nc = max(err, d), max(ratio, d/cap), nc+q
        p = [Fraction(0) for _ in range(q)]
        for n in range(X, 2*X+1):
            p[n % q] += Fraction(v[n], m[n])
        assert sum(p)/X == first
        local = [model.F_q(q, a) if q != 1 else Fraction(1) for a in range(q)]
        assert sum(local) == q
        diff = max(abs(float(q*p[a]/X)-pi*float(local[a])) for a in range(q))
        text.append(f"|{q}|{nc}|{err:.6f}|{ratio:.6f}|{diff:.6f}|")
    text += ["", "计数与 W 的平均用整数或分数核算，含 π、根号的比较和表格展示用浮点数。"
             "有限数据不能推出极限，模数始终先固定。"]
    return "\n".join(text) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    output = HERE / "code/window-output.md"
    result = document()
    if args.check:
        if output.read_text(encoding="utf-8") != result:
            raise SystemExit("Stale window samples")
    else:
        output.write_text(result, encoding="utf-8")
    print("Verified signed counts, full domains, nine closed windows and nine moduli.")
