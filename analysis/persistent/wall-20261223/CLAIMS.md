# 结论卡

```text
=== RESULT CARD ===
Claim ID: P-WALL-01
Lane / sub-task / target: A / 范围和量词 / P196
Headline (one sentence): 固定比例与密度一分记，P196 对保留原价的判据给出开端点 .7735。
Claim type: MEMO
Polarity: NEUTRAL
Exact statement(s): 在 (W0) 的范围内每个固定 a<.7735 均有 E₁(a)，不声称端点或最优性。
Hypotheses / conditions (verbatim): P193–195 的非例外参数及 T 或 (C6)，或每个标签在支撑末轮付费、含自项同轮每个有序项至少 1/(H_p H_q)、总预算至多 0.044。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P193–196、R01/S1 §§2–5、10。
Proof location (section numbers of this report): WALL.md §§1–4，引用 SMOOTH.md §4。
Most fragile step: 对单个子窗数支撑位，在并面板内仅保留子窗自己的项。
Numerical checks done (what, code location, result): 复跑 wave4/tools/test_fibrekit.py 全通过。原 P196 数值检验归原卡，未重做。
What this does NOT show: 没有把 .7735 当作实际 req 的上界，没有把 (W0) 强加给五类变体。
Inputs still missing for the target: 非守恒报价及 (N) 本身的独立测试。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验按目标的价格和无条件阶分布基线。
=== END CARD ===
```
