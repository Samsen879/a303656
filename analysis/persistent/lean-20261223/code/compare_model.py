"""From the Lake root run python3 -I -B code/compare_model.py [--check]."""
import argparse
from ast import literal_eval
from fractions import Fraction
from math import prod
from pathlib import Path
import subprocess
import sys

here = Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(here.parents[1] / "acp_wave2_2026_11_16/source/acp_packet/src"))
import model

parser = argparse.ArgumentParser()
parser.add_argument("--check", action="store_true")
args = parser.parse_args()
run = subprocess.run(["lake", "env", "lean", "code/ModelEval.lean"], cwd=here,
                     text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
if run.returncode:
    raise SystemExit(run.stdout[:2000])
lines = iter(run.stdout.splitlines())


def read(prefix, expected):
    line = next(lines)
    if not line.startswith(prefix + " "):
        raise ValueError((line, prefix))
    actual = literal_eval(line[len(prefix)+1:])
    if actual != expected:
        raise ValueError((prefix, actual, expected))
    return actual


text = ["## F7 · 与 ACP model.py 的精确对照", "",
        "在项目目录运行 `python3 -I -B code/compare_model.py --check`。"
        "`code/ModelEval.lean` 直接对 Local.number、Local.term、Small.tab120 和 Small.num120 执行 #eval。"
        "参考实现为 `analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py`。"
        "本节是额外的定义核对，不进入 Lean 证明。", "",
        "|p|k|模数|逐项匹配的解数|无解余数个数|逐项匹配的幂项|", "|---|---|---|---|---|---|"]
measures = terms = 0
tables = {}
for p, exponents in [(2, range(7)), (3, range(5)), (5, [1, 2]), (7, [1, 2]), (19, [1])]:
    for k in exponents:
        n = p**k
        counts = read(f"B {p} {k}", model.beta_table(n))
        tables[n] = counts
        if sum(counts) != n*n:
            raise ValueError((n, "mass"))
        for a, c in enumerate(counts):
            if (c == 0) != model.beta_zero_rule(p, k, a):
                raise ValueError((p, k, a, c))
        if n == 1:
            series = [[0], [0]]
        else:
            series = model.s_residues(n)[2][n]
        for b, seq in zip([3, 5], series, strict=True):
            read(f"T {b}", [seq[i % len(seq)] for i in range(56)])
            terms += 56
        measures += n
        text.append(f"|{p}|{k}|{n}|{n}|{counts.count(0)}|112|")

n3, n5, residues = model.s_residues(120)
if (n3, n5) != (4, 2):
    raise ValueError("q=120 periods")
for x in range(n3):
    for y in range(n5):
        expected = []
        for a in range(120):
            count = prod(tables[n][(a-u[x]-v[y]) % n] for n, (u, v) in residues.items())
            if count % 8:
                raise ValueError("tab120 scaling")
            expected.append(count//8)
        read(f"S {x} {y}", expected)
values = [model.F_q(120, a) for a in range(120)]
read("F", [v*120 for v in values])
if next(lines, None) is not None:
    raise ValueError("extra Lean output")
avg = sum(values)/120
avg2 = sum(x*x for x in values)/120
minima = [a for a, v in enumerate(values) if v == min(values)]
if (min(values), minima, avg, avg2) != (Fraction(7, 15), [50, 70, 80, 100], 1, Fraction(107, 96)):
    raise ValueError("benchmark")
text.extend(["", f"全部 {measures} 个解数及零判定、{terms} 个幂项匹配。"
             "每个素数幂对底数 3、5 各检验指数 0 至 55，模 1 采用唯一剩余类。",
             "", "模 120 的 4×2 个指数对和全部 120 个目标共有 960 个乘积项。"
             "逐项比较 tab120 / 15 和参考实现的解数乘积除以 120。"
             "全部 960 个乘积项、120 个 F 值一致。"
             f"最小值 {min(values)}，取等余数 {minima}，均值 {avg}，二阶矩 {avg2}。"])
out = here / "code/model-output.md"
expected = "\n".join(text) + "\n"
if args.check:
    if out.read_text() != expected:
        raise SystemExit(f"Stale {out}")
else:
    out.write_text(expected)
print(f"Verified {measures} counts, {terms} terms, 960 summands and 120 full profiles.")
