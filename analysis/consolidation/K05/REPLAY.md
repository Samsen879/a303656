# Replay

以下命令从包含 K05 的干净 checkout 的仓库根目录运行。快速复算只需 Git、Python 3.11+ 和 `sha256sum`。源程序重跑另需 NumPy 和支持 C++17 的 `g++`。

## 数值、引文及文件哈希

```bash
set -euo pipefail
task=analysis/consolidation/K05
seed=0edeb6280e93a646435948b27e6ac60c786fc49a
git fetch --no-tags origin $(python3 -c '
import json, sys
d = json.load(open(sys.argv[1]))
print(d["seed"], *d["source_heads"].values())
' "$task/premises.json")
git merge-base --is-ancestor "$seed" HEAD
git diff --exit-code "$seed" -- analysis/consolidation/_seed
(cd "$task" && sha256sum --check --strict SHA256SUMS)
test "$(wc -c < "$task/W3_packet.md")" -le 60000
python3 -I -B "$task/assemble.py" --check-quotes .
python3 -I -B "$task/assemble.py" --terms
python3 -I -B "$task/assemble.py" --json > /tmp/K05-exact-terms.json
```

`--terms` 显示 ppm 和 share。 `--json` 中每项的 `value` 和 `share` 均为 Fraction 的精确字符串，`raw` 是发表舍入前的有理数。每条引文比对固定 blob 的完整指定行，并校验每个 proof location 的行号有效。

K05 的 ledger 范围为 0 行。下面的原始输出单独保留，实际 premise 引文由上一段的 K05 校验器检查。

```bash
python3 -I -B analysis/consolidation/_seed/tools/validate_ledger.py --strict \
  --seed analysis/consolidation/_seed/seed/ledger_seed.jsonl.xz \
  --digests analysis/consolidation/_seed/seed/digests.jsonl.xz --repo . /dev/null
```

```text
{"claim_type": {}, "errors": 0, "rows": 0, "status": {}, "warnings": 0}
K05 premise validator: 40 verbatim statements; 0 errors; 0 quote warnings.
```

## 重跑固定源输入

这一节在临时目录解包固定对象。X5 的 input lock 同时校验读取的文件哈希，覆盖 #166、#238、#1529 与 #2056 的源复算。其余三支各用固定源脚本。#327 的 `audit_d.py` 包含 #326 的删除账重建。#2091 的两个 s 复用相同脚本。

```bash
set -euo pipefail
repo=$(pwd)
checks=$(mktemp -d)
export OPENBLAS_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1

git archive 9d78cf8cc177790d847ec9266b3ff837cdcc1cef analysis/wave3/X5 | tar -x -C "$checks"
X5_SOURCE_REPO="$repo" bash "$checks/analysis/wave3/X5/make_ppm.sh"
git archive e758a42be8f61cc3ee5091f3ee6e2b04a195aefe analysis/squarefree_zero_665 | tar -x -C "$checks"
git archive 2fb236f820e5e9cea70e4fa71f9f661f1abf6f4a analysis/r12_joint_phase_228ppm | tar -x -C "$checks"
git archive 1fb41d9aaa02ae0846f49dac903a61c83c8bdd8b analysis/r12_fully_fresh_second_moment | tar -x -C "$checks"
git archive 27496280c675f3af9ed72a1aeb078505c6a8a8a2 analysis/multiplicative-order-double-exponential-threshold | tar -x -C "$checks"
git archive adbde2cf4290dd8c2b7bee74fcd436da6edc9ccc analysis/analysis/pro_all43_strict_asymptotic | tar -x -C "$checks"
git archive 997ba505b28b4379bc48152b0cb01557d4a26d4d analysis/selected-marked-primes-reference-effective-window-117 | tar -x -C "$checks"

python3 -I -B "$checks/analysis/squarefree_zero_665/explicit_native_tail_independent.py" \
  --limit 10000000 > "$checks/166.json"
python3 -I -B "$checks/analysis/r12_fully_fresh_second_moment/verify_fresh.py"
python3 -I -B "$checks/analysis/r12_fully_fresh_second_moment/audit_d.py"
python3 -I -B "$checks/analysis/multiplicative-order-double-exponential-threshold/verify.py"
python3 -I -B "$checks/analysis/selected-marked-primes-reference-effective-window-117/verify.py"

python3 -I -B - "$repo" "$checks" <<'PY'
from fractions import Fraction
import json
from pathlib import Path
import runpy
import sys

repo, scratch = map(Path, sys.argv[1:])
frozen = json.loads((repo / "analysis/consolidation/K05/inputs.json").read_bytes())
scan = json.loads((scratch / "166.json").read_bytes())
assert int(scan["integer_rounding_denominator"]) == frozen["166"]["scale"]
assert int(scan["finite_cost_upper_integer"]) == frozen["166"]["finite_tail"]
assert int(scan["r_T_upper_integer"]) == frozen["166"]["split_product"]

paths = scratch / "analysis"
old_scores = (paths / "multiplicative-order-double-exponential-threshold/slice-totals.json").read_bytes()
new = paths / "analysis/pro_all43_strict_asymptotic"
assert old_scores == (new / "slice-totals.json").read_bytes()
assert [int(row["score"]) for row in json.loads(old_scores)] == frozen["1529_slice_scores"]
assert json.loads((new / "winner-counts.json").read_bytes()) == frozen["2056_even_counts"]

source = runpy.run_path(str(paths / "r12_joint_phase_228ppm/verify_228.py"))
k = source["inverse"](str(repo))
captured = []

def capture(frame, event, arg):
    if event == "return":
        local = frame.f_locals
        scale = local["C"] * local["K"]
        for choices in dict.fromkeys(local["sets"]):
            q = local["bounds"][choices]
            residues = [r for r, choices_r in enumerate(local["sets"]) if choices_r == choices]
            captured.append([str(q / (1 - q) / scale), residues])
    return capture

def trace(frame, event, arg):
    if event == "call" and frame.f_code is source["seed"].__code__:
        frame.f_trace_lines = False
        return capture
    return None

sys.settrace(trace)
try:
    source["seed"](k, Fraction(273, 10**6))
finally:
    sys.settrace(None)
assert captured == frozen["238"]
print("K05 frozen input check: #166 enclosures, #238 K_r, #1592 scores, #2056 counts MATCH")
PY
```

#2060 的 joint refund 是已发表的整数回执 `371429358573806366`。快速复算将它代入原 #1529 总分，独立检查 strict head 及 #2091 最终上界。源 #2060 另有全量整数枚举脚本。 [#2060 固定输入及原始复验](https://github.com/Samsen879/a303656/blob/33075aeebf44e6392d59cb35d9ada86ae17f3936/analysis/shared-43-127-actual-window-224201493278458/README.md#L38-L49)

#2091 原始 verifier 输出

```text
direct two-base subgroup collision controls 59
117 error components 817791309 878555 charge 818669863 cap 224202311948323
118 error components 528430338 621233 charge 529051570 cap 224202356135645
```

两个 `error components` 各自是向上取整的诊断值。原式对精确误差和取整一次，所以两行分别逐项相加会各多 1 tick。发表 `cap` 另含 2 个 normalization ticks。
