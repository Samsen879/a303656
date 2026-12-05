# K01-B20 · B20 pass 1

逐条核对冻结清单的 126 个 PR。每条 ledger row 保留原 seed 字段，按 PR 本身的证据记录主结论、范围、依赖和引用。摘要截断或需要确认引用时，读取固定 `head_sha` 的文件。严格 validator 结果为 **0 errors、0 warnings**。

| 字段 | 精确计数 |
|---|---|
| `status` | `SUPPORTING` 115，`INFRA` 9，`SPINE_CANDIDATE` 2，`SUPERSEDED`、`DUPLICATE`、`DRIFT`、`ABANDONED` 各 0 |
| `claim_type` | `FINITE` 103，`PROVED` 8，`CONDITIONAL` 6，`NONE` 9，`OBSERVATIONAL`、`HEURISTIC`、`UNKNOWN` 各 0 |
| `polarity` | `POSITIVE` 116，`NEUTRAL` 9，`NEGATIVE` 1 |
| `route` | `D13` 113，`META` 8，`LEAN` 4，`TOOLING` 1 |
| `verification` | `SELF_CHECK` 116，`INDEPENDENT_REPLAY` 10 |

## Spine candidates

- #3153 完成固定 receiver 的 j=9、low-s、74-key ledger，封闭最后两个 signed keys。#3156 独立检查全部 14,572 个终端 stock gcd。
- #3230 在原 fixed-U mixed qp3 j=9 chart 前提下，单独排除 pure-stock 情形并合成 low-s 与 high-s 的完整覆盖。

## 供 K03 核对的替代项和 route proposals

- 跨批替代候选 0 条。#2954 审计 #2947，#3230 复用先前的 stock certificates；这些关系分别记为 audit 和 dependency。
- 批内 #3214 将 #3210 和 #3211 的单 stock 成员判据推广到六个 stocks。#3210 和 #3211 保留原控制样例。
- `route_proposal` 0 条。#2951 的主要交付是 phase-bound checker，归入 `TOOLING`。8 个独立审计各自归入 `META`。

## 难判条目和已知问题

- #2841、#2846、#2850、#2852 与 #2861 至 #2943 的 guarded-clip 记录只给出各自已覆盖区间的 gcd；未覆盖段与空的 whole gcd 仍影响原窗口结论。#2865 在时间 guard 下提前停止，#2869 补接该段。#2858 封闭 sign 1，#2954 回读的是 #2947 的终止证据。部分 PR 的 raw receipts 和 native harness 由外部归档提供，尤其是 #2937、#2943；GitHub 文件仅提供其中的 pins 和回读源码。
- #2876 的普通数学证明使用经典 elliptic-curve reduction 和 Hasse bound。Lean 层保留 `AffineHasseTransfer`。#2982 和 #2987 的定理覆盖形式化算术，实际 C++/GMP buffer 与生产 receipt 还需相应的执行证据。
- #2957 的主 reduction 依赖归档中的 prime floor 与 multiplicity certificate；自己的 finite 检查只封闭第一段。#2959 的 degree-32768 尝试触发 memory cap。#2971 的历史审计只有 digest-bound seed，缺公开 Lean marker。#2991 的 degree-16384 probe 未执行算术，degree-8192 的六段完成。
- #2968 与 #2984 分别封闭 block 31 与 block 30 的 smaller-factor branches。#3016 合并三个完整单位乘积覆盖，封闭 j=9 的单一 signed window，并被后续 transfer 使用。#3021 的 14 个新排除依赖这些已封存的覆盖。#2973 和 #2990 核对 receipt folds，复验范围以各自声明为准。
- #3024 只排除 singleton，#3027 再加入 pair 结论。#3031、#3041 与 #3052 的额外 projected 或 count-only 控制不计为新排除。#3048、#3052 与 #3186 有可复用的局部论证，其主交付仍是 finite 排除。
- #3134 记录旧 mod-97 unit gate 在实际 nonunit 情形的 false acceptance。#3140 也核对 false rejection 及修正 trace。#3133、#3140、#3151 审计历史快照，保留当时开放数；#3156 从封存的 terminal indices 复验 #3153。
- #3158 的 j=1 class 与更深 phases 的 class 不同。#3163 的 exact capacity 是上界；#3167 使用该输入完成真实 stock exclusion。#3188 与 #3190 分别处理 j=1 和 j=2–8。#3200、#3203、#3206 的 full-cyclotomic 命中是原 stock 或整数整除的 adverse controls。
- #3160 证明有明确前提的 SourceCoverage 接口，较宽的 source bridge 仍缺。#3165 给出 conditional normal form；#3169、#3173、#3176、#3180、#3183、#3187、#3191、#3194、#3197、#3201、#3204 是按 owner 和 sign 的 finite stock checks。#3209 合成全部 12 个 sectors，仍依赖 exact quotient、prime floor 和 pure-stock exclusion。其 Wave 448 audit 位于同一 PR。
- #3214 的 cofactor guard 对 owners 29 和 32 有实质作用。#3217 证明 authentic allocated divisors 的 gcd 分离，附带的 projected pair 未达到 stock 成员条件。#3216 的 485 行是必要投影，mixed qp3 的 high-s cap 与独立的 p3-only chart 分别记录。
- #3220、#3222、#3224、#3229 按真实 stock 和 multiplicity 消去部分 p3-only triple rows，最后仍有 366 行。#3223、#3226、#3227、#3231、#3233 都限于特定 shared-order、reciprocal 或 diagonal subcases，保留其余 shallow cases。
- #3230 文档引用 #3209 的较早 SHA `835630dd9a1ac080bf4c58fe7262fc4a609f73d5`。它是冻结 head 的祖先，`HIGH-S-COVERAGE.receipt.json` 的 Git blob 在两版相同。
- #3236 的 #2577 与 #3230 文档 commit 字符串各为 39 位，均未在 checkout 中解析。该 PR verifier 的 #3230 script SHA-256 与冻结脚本字节相同。原有 exact-square anchors 表明 high-t 和 `H|d` chart entry 需另证；独立的 p3-only row 仅取得每个 genuine prefix 至多一个末因子的结论。

=== TASK CARD ===

Task: K01-B20 / B20 ledger pass 1
Result (one sentence): 完成全部 126 条冻结 B20 ledger rows，识别 2 条 spine candidates。
Exact scope (which PRs or files, how many): `_seed/seed/batches.json` 中 B20 的 126 个 PR，#2841 至 #3236 间的冻结子集。
Validator result (errors / warnings): 0 / 0，严格模式。
Mismatches / failures / UNKNOWN items: 无缺行，`UNKNOWN` 0。以上列出历史存档缺口、guard 终止、nonunit gate 修正、已核对祖先引用及两项未解析的文本 commit 字符串。
How to verify (one command): 在按 `REPLAY.md` 准备固定 Git objects 后从仓库根目录运行 `python3 -B analysis/consolidation/_seed/tools/validate_ledger.py --seed analysis/consolidation/_seed/seed/ledger_seed.jsonl.xz --digests analysis/consolidation/_seed/seed/digests.jsonl.xz --batches analysis/consolidation/_seed/seed/batches.json --batch B20 --repo . --strict analysis/consolidation/K01-B20/rows.jsonl`。
Out-of-scope leads (at most 3 lines): #2947 是 #2954 的 j=10 终止证据来源。#3230 与 #3236 均保留 broader SourceCoverage 的独立义务。

=== END CARD ===
