# Full three-mark reprojection of the true integer zero-event asymptotic cap

## 416 个三标记轮廓的交接

带硬断言的本地重放已退出 `0`。416 个补算轮廓全部严格改善，**159/216** 个切片的未舍入分数下降。总体和最坏切片的上界仍是上一轮报告的 **224.883760290489 ppm** 和 **227.576254883743 ppm**，最坏切片为 `35, 143`。本轮补齐的是可独立运行的补丁和断言。Root 的独立重放证据覆盖 #1447 基线，三标记数字来自本地全切片重放。 [#1447 冻结基线](https://github.com/Samsen879/a303656/pull/1447/files) · [#1448 三标记证明](https://github.com/Samsen879/a303656/pull/1448/files)

```text
新增扣量                 318483976772193280
三标记总体整数和   15641421317545057914472705
三标记最高切片和       73280987802970795973267
分母 10^18 的分子       224883760290489 227576254883743
```

把下列补丁保存为 `triple_overlay.py`，在四个冻结输入旁运行：

```bash
OPENBLAS_NUM_THREADS=1 python3 -u -B triple_overlay.py \
  screen.py replay.py refine.py two_buckets.py
```

`screen.py` 来自 [#1447 固定提交](https://github.com/Samsen879/a303656/blob/c51fd9b/analysis/a303656-full-sparse-zero-bound-v2/screen.py)。后三个输入分别是 [#367 `replay.py`](https://github.com/Samsen879/a303656/blob/71d8af2349acfc9cd77a1e15d98aafa6a711441b/analysis/.r12_weighted_integration/replay.py)、[#1174 `refine.py`](https://github.com/Samsen879/a303656/blob/4cdf769f052c159a84baeed12cc673a5a8f04725/analysis/zero-event-conditional-marker-43/refine.py) 和 [#1185 `two_buckets.py`](https://github.com/Samsen879/a303656/pull/1185/files)。冻结驱动原有的赢家、并列规则、重数校验和两张表的哈希检查都保留。



无重复扣量的检查在 `s2 = out[r] - cuts[r]`。`s2` 已经含旧双标记收益，`more[r]` 仅记录它与**完整三标记分数**的正差。旧扣量从第 9 列得到第 10 列，新增差额只从第 10 列扣一次。聚合前的 `M * max(d3)` 检查覆盖固定格中非负重数的 `int64` 点积。


Root independently replayed the complete pinned overlay with successful exit and all 216 slices. Worst slices 35 and 143. The earlier two-marker and three-marker certificate are compared as complete scores; the old deduction is never paid twice. Neither a finite threshold nor a pointwise guarantee follows. Four-mark experiments are outside this result.
