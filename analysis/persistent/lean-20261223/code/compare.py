"""From the Lake root run python3 -I -B code/compare.py [--check]."""
import argparse
from fractions import Fraction
from pathlib import Path
from ast import literal_eval
import subprocess
import sys

here = Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(here.parents[1] / "wave4/tools"))
import fibrekit as ref

parser = argparse.ArgumentParser()
parser.add_argument("--check", action="store_true")
args = parser.parse_args()
run = subprocess.run(["lake", "env", "lean", "code/FibreEval.lean"], cwd=here,
                     text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
if run.returncode:
    raise SystemExit(run.stdout[:2000])
lines = iter(run.stdout.splitlines())

def read(prefix, expected=None):
    actual = next(lines)
    if expected is None:
        if actual != prefix:
            raise ValueError((actual, prefix))
    elif not actual.startswith(prefix + " ") or literal_eval(actual[len(prefix)+1:]) != expected:
        raise ValueError((actual, prefix, expected))

rows = []
parts = []
nf = ns = 0
odds = [2, 3, 5, 7, 15, 19, 27, 31, 37, 43]
for p in odds:
    inert = ref.is_inert(p)
    read(f"I {p} {str(inert).lower()}")
    if not inert:
        continue
    h, g = ref.periods(p)
    assert h == ref.oddpart(ref.order(3, p)) and g == ref.oddpart(ref.order(5, p))
    support = ref.support(p)
    top = ref.top_prime(p)
    read(f"G {p} {h} {g} {max(h,g)} {top}", list(support))
    for c in [(0, 0), (0, 1), (1, 0), (1, 1)]:
        row = f"{p} {c[0]} {c[1]}"
        counts = ref.fibre_counts(p, c)
        read(f"W {row} {max(counts)} {h*g}")
        w = Fraction(max(counts), h*g)
        assert float(w) == ref.weight(p, c)
        per = 0
        for z in range(p):
            pts = ref.fibre(p, c, z)
            read(f"F {row} {z} {counts[z]}", pts)
            assert counts[z] == len(pts)
            nf += 1
            for k in support:
                _, e, f = ref.slice_count(p, c, z, k, 0, 0)
                s, t = k**e, k**f
                m, n = h//s, g//t
                total = 0
                for a in range(m):
                    for b in range(n):
                        count, _, _ = ref.slice_count(p, c, z, k, a, b)
                        read(f"N {row} {z} {k} {a} {b} {m} {n} {s} {t} {count}")
                        assert count <= min(s, t)
                        total += count
                        ns += 1
                        per += 1
                assert total == len(pts)
        rows.append(f"|{p}|{c[0]}{c[1]}|{h}, {g}|{max(h,g)}|{list(support)}|{top}|"
                    f"{counts[0]}|{max(counts)}|{w}|{p}|{per}|")
        parts.append(f"- {p} / {c[0]}{c[1]}　{counts}")
if next(lines, None) is not None:
    raise SystemExit("Unexpected unverified Lean output")
notes = [
    "## F4 · fibrekit 逐项核对",
    "执行 `python3 -I -B code/compare.py --check`。程序调用 `lake env lean code/FibreEval.lean`，"
    "再逐行与 [fibrekit.py](../../wave4/tools/fibrekit.py#L111-L255) 独立计算的结果比较，缺行、多行、次序或数值不符均报错。",
    "Lean 通过 HasOrder 搜索正指数。其最小性等价式见 AC.hasOrder_iff，四组实际 orderOf 另有内核证明。"
    "表中逐点运行的 fibreOn、fibreSize、largest、sliceCard 正是正式定义的可执行部分。"
    "权重以精确整数分子、分母核对后另查 fibrekit.weight 的浮点结果。#eval 仅用于对照，不参与任何定理证明。",
    f"Inert 在 {odds} 上全部一致。四个惰性素数的全部 {nf} 个 (p,c,z) 点集、"
    f"各自的基数与 {ns} 个 (p,c,z,ℓ,a₀,b₀) 切片均一致。ℓ 遍历全部支撑，逐项核对 m、n、s、t 和 N。",
    "|p|c|h, g|H|支撑|top|零目标点数|最大点数|w|核对点集数|核对切片数|\n"
    "|---|---|---|---|---|---|---|---|---|---|---|\n" + "\n".join(rows),
    "按 z 从 0 到 p−1 排列的纤维基数如下。\n\n" + "\n".join(parts),
    "实际点集示例为 p=7、c=01、z=0 的 " + str(ref.fibre(7, (0, 1), 0)) +
    "。p=31 在 ℓ=5 的第二条轴长度为 1。p=43 在 ℓ=7 时低位环面为 3 × 3。",
]
doc = here / "code/fibrekit-output.md"
output = "\n\n".join(notes) + "\n"
if args.check:
    if doc.read_text() != output:
        raise SystemExit(f"Stale {doc}")
else:
    doc.write_text(output)
print(f"Matched {nf} fibres and {ns} slices.")
