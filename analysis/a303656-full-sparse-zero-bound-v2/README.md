# Verified all-216-slice sparse double-marker integer zero-event limsup

**全覆盖证书已重放通过。** #1440 的稀疏双标记扣量给出更低的 A303656 真实整数零事件渐近上界。补算了 2,080 个真实轮廓，其余轮廓沿用 #1185 的旧上界。原赢家、并列顺序、种子重数和整数转移均沿用冻结证书。 [#1185 冻结重放](https://github.com/Samsen879/a303656/pull/1185/files) · [#1440 稀疏扣量](https://github.com/Samsen879/a303656/pull/1440/files) · [#212 整数转移](https://github.com/Samsen879/a303656/pull/212)

| \(X<n\le2X\) 内例外比例的上极限 | #1185 上界 | 新上界 |
|---|---:|---:|
| 总体 | 224.883775765992 ppm | **224.883764869477 ppm** |
| 任一固定模 216 切片 | 227.576280560369 ppm | **227.576261407869 ppm** |

最坏切片仍是 **23、131**。这是本地认证结果，未发布。它保留渐近上极限的原量词，未给出有限 \(X_0\)。

### 筛选与证书

设 \(M=3\,220\,063\)，\(S_r\) 是 #1185 在切片 \(r\) 的未舍入整数和，单种子分数的分母为 \(10^{20}\)。若目标切片上界为 \(t/10^{18}\)，**严格候选恰是 \(S_r>100Mt\) 的切片**。其余格可直接用旧界。对候选只需取得足够的已认证扣量 \(D_r\)，使 \(S_r-D_r\le100Mt\)。总体则另验 \(\sum_r(S_r-D_r)\le216\cdot100Mt_{\rm avg}\)。

若只要求比旧最坏上界低一个舍入单位，严格候选确为 23、131。实际取得的降幅更大，**旧次高切片已高于新上界**，所以只重验这两个旧赢家不足以认证最终数字。本次将同一批稀疏补算按冻结选择器重投影到全部 216 格，逐格比较未舍入整数和。159 格获得扣量，其余 57 格沿用旧和。精确汇总为：

```text
旧总体整数和       15641422393918328298680785
认证总体扣量               757889293612014800
新总体整数和       15641421636029034686665985

旧最高切片整数和       73280996071006191054645
旧次高切片整数和       73280993619009639742620
新最高切片整数和       73280989903780501662171
23、131 各自扣量              6167225689392474
```

总体和最大切片分别除以 \(216\cdot100M\) 和 \(100M\)，向上取整，得到分母 \(10^{18}\) 下的新分子 `224883764869477`、`227576261407869`。补算优先级只使用 23、131、11 三格的冻结赢家重数，每个活跃相位补算前 160 个轮廓。优先级影响计算量；证书的覆盖则来自每个轮廓取旧、新两个有效向上分数的较小值。

### 复验入口

以下覆盖层在内存中载入 #1185 的冻结驱动。把三个冻结输入按顺序传入 `replay.py refine.py two_buckets.py`，运行 `OPENBLAS_NUM_THREADS=1 python3 -u -B screen.py replay.py refine.py two_buckets.py`。本地实跑退出码为 0，旧分数表及两桶表哈希均与 #1185 清单一致。 [冻结 `replay.py`](https://github.com/Samsen879/a303656/blob/71d8af2349acfc9cd77a1e15d98aafa6a711441b/analysis/.r12_weighted_integration/replay.py) · [冻结 `refine.py`](https://github.com/Samsen879/a303656/blob/4cdf769f052c159a84baeed12cc673a5a8f04725/analysis/zero-event-conditional-marker-43/refine.py) · [冻结 `two_buckets.py`](https://github.com/Samsen879/a303656/pull/1185/files)


Run the hash-pinned three inputs with `OPENBLAS_NUM_THREADS=1 python3 -u -B screen.py replay.py refine.py two_buckets.py`. This is a true integer asymptotic limsup bound only.

## Independent full replay
Root reran all 216 slices with the three SHA-256 pinned input blobs. Exit 0; both frozen hashes reproduced (score tables `53e7b48081218b6e9afd8dce5751cbe88f0dec2b2b292ceddc29c900213d71dc`, bucket tables `68014fc60d9299642cb51427d05ebd9b9345c7bb8f11debe2bfa471c15d12e95`). Exact final output `new 224883764869477 227576261407869`. No finite threshold or pointwise claim.
