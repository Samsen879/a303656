# Paid 271 row: native six-marker transfer and exact 216-slice reprojection

**已完成一轮基于 #1464 冻结基线的 216 切片精确重投影。** 只重算三条物理种子地址，全部使用便宜的 \(D=0\) 六行证书。216 格均有严格扣量，最坏格仍为 **35、143**。

| 实际整数无表示比例上极限 | #1464 基线 | 本次证书 |
|---|---:|---:|
| \(X<n\le 2X\) 全窗 | 224.883760290295 ppm | **224.883759935741 ppm** |
| 任一固定模 216 切片 | 227.576254883171 ppm | **227.576254529890 ppm** |

这是在已审计的 #1464 切片总表上逐格扣除**有证明的下限差额**。没有重算旧逐地址分数，因此所得上界比直接取新旧逐地址最小值可能略保守。带符号邻边核已独立复验，未计入这两个全局数字。它在原生进程 \(n\equiv566731091\bmod695533608\) 上给出条件上极限 **\(23233606479743827/10^{20}\)**。

### 因子与重投影账本

- 冻结因子表的第 6–10 个因子正好是旧 \(K_5\) 已移出的五个标记。271 原来是第 19 个因子，\(q=3\)，其因子为 \(73575/73441\)。本次只从 \(K_5\) 再除一次这个因子。
- 271 只读 \(u\bmod15,v\bmod3\)。旧种子、旧五标记和跨过的八行的 \(v\) 周期均与 3 互素。按新增 \(v\bmod3\) 分纤维后，跨过行原有私人 11 位的条件界继续成立。
- 2971 留在原位置，保留 \(q=2\) 和原预算。其 \(v\) 阶是 165，确实依赖三进位。到达 2971 时已揭示的行集合与原证书相同。[冻结因子 #238](https://github.com/Samsen879/a303656/pull/238/files) · [原 \(K_5\) #367](https://github.com/Samsen879/a303656/pull/367/files)

逐种子记 \(m=S_B\)。#1464 的基线各候选都使用 \(K_5\) 乘一个均值为 1 的五行归一化质量的逆矩上界，再除以 \(m\)。因此它们的两点包络输入至少为 \(K_5/m\)。包络对逆矩输入单调，向上舍入也单调。对每一条选中物理地址，在每格按原相位资格、最大活点数和字典序平局规则重选冻结赢家，然后只扣
\[
\max\{0,\ \mathrm{score}(K_5/m)-\mathrm{score}(J_6)\}.
\]
这三条地址在模 \(3\,220\,063\) 下互异，每格各计一次。脚本按原 \(10^{20}\) 分数网格结算，再把全局和逐格上界向上舍入至 \(10^{-18}\)。固定同余与全窗的整数转移沿用 #208/#212 的 \(o(1)\) 输入。[两点包络 #1174](https://github.com/Samsen879/a303656/pull/1174/files) · [全切片基线 #1464](https://github.com/Samsen879/a303656/pull/1464)

### 复验

将下列保存为 `paid271.py`，从原工作区根目录运行。两个冻结输入均在脚本内校验 SHA-256。无须 NumPy，也无需重跑 #1464 的长扫描。

```bash
python3 -I -B paid271.py \
  .r12_228/frozen/sf35803_extension_certificate.json.gz \
  a303656-codex-audit/updates/wave-103/slice-totals.json
```

实跑退出码为 0。主要输出如下。`totals` 依次是扣量和、严格下降切片数、新总和、最大切片和、最坏切片。

```text
fiber SHA256 e730fae7b89fdaee212d937fd7663e5cdd42af06441dc2f593c07ee28f355ee6
native AP 566731091 695533608 23233606479743827
totals 24660368756839258 216 15641421292871175450719141 73280987689027847178456 [35, 143]
bounds 224883759935741 227576254529890
```


## Immutable input downloads

- `sf35803_extension_certificate.json.gz`: [#166 immutable input](https://github.com/Samsen879/a303656/blob/e758a42be8f61cc3ee5091f3ee6e2b04a195aefe/analysis/squarefree_zero_665/sf35803_extension_certificate.json.gz), SHA-256 `3700141f7ecac7b7cc20e4e4f0a1e304e841a0b994e347ec8b8975cead04e540`.
- `slice-totals.json`: [#787 Wave 103 immutable audited total](https://github.com/Samsen879/a303656/blob/14aa03a1f2be322adbd3214c199a748c341468c8/analysis/research-index/wave-103/slice-totals.json), SHA-256 `3c2c5010f978435028031d830a1f1a34a7d7812ef95d45864f00291ef6805e95`.

Run `python3 -I -B paid271.py sf35803_extension_certificate.json.gz slice-totals.json`. Root independently replayed with exit 0. The sparse signed local proof uses the stronger deduction only for the one explicitly named progression, not in the global summary. No pointwise or effective finite threshold claim.
