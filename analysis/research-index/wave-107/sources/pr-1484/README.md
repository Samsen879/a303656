# Uniform seven-marker capacity certificate with already-paid 379 row

**379 可以提前纳入。** 它跨过的九个惯性行都不读取 \(u\) 的第三个三进位，因此可以沿用这些行的原条件逆矩界，并从续段预算中恰好移出 379 的原因子。用一个在计算赢家之前即可求出的相位容量界，我核验了全部 36 个相位。对 #1464 的每个冻结赢家都能保证扣除同一个整数下限，无需重跑选择器。

| 实际整数无表示比例上极限 | 本次认证上界 |
|---|---:|
| \(X<n\le 2X\) 全窗 | **224.448233498001 ppm** |
| 任一固定模 216 切片 | **227.140728090878 ppm** |

这是对冻结 #1464 基线的统一扣量，约 **0.435526792293 ppm**。最坏切片仍是 35、143。只使用 \(D=0\) 的七行证书，整数转移沿用固定的 #208/#212 输入。没有有限 \(X_0\)。[冻结 #1464 基线](https://github.com/Samsen879/a303656/pull/1464) · [实际整数转移与因子证书 #238](https://github.com/Samsen879/a303656/pull/238/files)

### 前移判据与正反控

如果待前移的普通行所需的新指数位在所有跨过行中均未被读取，可以在这些行的原条件纤维上再分解该新位。只要待移行的其余读坐标已在提前位置可用，跨过行的私人位分布和原逐纤维界就保持有效。恢复到原先已揭示的目标行集合后，继续沿用原证书。

本例在已付的六行之后加入 379。它的两轴阶为 \((189,7)\)，新增读位是 \(u\bmod27\) 相对于 \(u\bmod9\) 的三点提升。跨过的行是
\[
34651,\ 23,\ 67,\ 199,\ 331,\ 463,\ 991,\ 2311,\ 2971.
\]
它们的 \(u\) 阶均不含 \(27\)。在原生种子 `566731091`、相位 \((0,5)\) 的活点 \((u,v)=(0,0)\) 上，三个提升 \(u=0,315,630\) 的 379 读值是 **94、41、144**。379 原条件因子是 \(1+188/143641=143829/143641\)，故
\[
K_7=K_6\,\frac{143641}{143829},\qquad
K_6=K_5\,\frac{73441}{73575}.
\]
271 的因子只移出一次。2971 留在续段中并保留原 \(q=2\)，4159 到达时的已揭示行集合也与冻结证书相同。[原 \(K_5\) 预算 #367](https://github.com/Samsen879/a303656/pull/367/files)

**反控是单独前移 2971。** 同一个种子和相位，固定 \(u=0,\ v\equiv0\bmod105\)。11 个提升 \(v=105j\) 在 2971 和 23 都分别读到 11 个不同值。前两个提升在 2971 读到 \(155,1015\)，在 23 读到 \(21,11\)。若把 2971 提到 23 之前并揭示目标 155，就会删去 23 的一个私人值。在这个真实纤维中，23 的一个剩余读值质量变成 \(1/10\)，原 \(1/11\) 的逐纤维界无法原样搬用。这个反控针对保留原因子的独立前移判据。

### 相位容量门

只需冻结赢家活质量的原下限 \(\rho=1095/1575\)。对每个相位和每个标记，从该行真实两轴周期计算先验标签容量 \(h_t\)。后验标签概率 \(w_t\) 满足 \(w_t\le h_t/\rho\)。按容量从大到小填满总质量 \(\rho\)，再除以 \(\rho\)，所得向量 majorize 所有可行后验。于是得到最大原子上界 \(B_i\) 和碰撞能量上界 \(e_i\ge\sum_t w_t^2\)，无需读取种子、两行交集或联合目标格。

令 \(U=\prod_i p_i/(p_i-1)\)，\(\ell=U(1-\sum_i B_i)\)。对两个独立抽取的**完整后验标签**，记 \(I_i\) 为它们在第 \(i\) 行读值相等的指示。真实二阶矩的行因子是 \(p_i(p_i-2+I_i)/(p_i-1)^2\)。展开后，每个非空行集的同时碰撞概率至多为其中最小的 \(e_i\)。将 \(e_i\) 递增排序，并按集合中第一个下标归组，得到
\[
V\le
\prod_i\frac{p_i(p_i-2)}{(p_i-1)^2}
\left(1+\sum_i\frac{e_i}{p_i-2}
              \prod_{j>i}\left(1+\frac1{p_j-2}\right)\right)-1 .
\]
这里没有假设行标签独立。用此 \(V\) 和 \(\ell\) 代入原尖锐逆矩界，所有 36 相位都满足
\[
\frac{V}{\ell(1+V/(1-\ell))}
\le \frac{926977884}{10^{12}}
<\frac{188}{143641}.
\]
因此七行续段的无量纲逆矩输入统一至多
\(a_1=K_7(1+926977884/10^{12})<K_6\)。最紧的容量上界来自相位 \((1,0)\)。[原尖锐逆矩与两点包络 #1174](https://github.com/Samsen879/a303656/pull/1174/files)

最后，设 \(A=1+\alpha,\ U_0=7/4,\ r=\beta/(Am)\) 和 \(t(a)=(U_0-1)/(U_0a-1)\)。把原两点包络化简，从 \(a_0\) 换到 \(a_1<a_0\) 的未舍入分数降幅恰为
\[
\frac{\beta(U_0-1)\,[t(a_1)-t(a_0)]}
 {A^2m(r+U_0)(r+t(a_0))(r+t(a_1))}.
\]
分别用 \(m\le1/d_0\)、\(r\le\beta d_0/(A\rho)\) 得到统一下界。以 \(10^{20}\) 为网格向下取整，对 \(a_0=K_5\) 是 `43552679229342` 个单位，对 \(a_0=K_6\) 是 `7528989729041` 个单位。#1464 每个旧分数都至少是同种子的 \(K_5\) 包络分数，所以每格从旧整数和扣除 \(3\,220\,063\times43552679229342\) 即可。脚本逐格检查，没有使用预计赢家重数，也没有把局部带符号扣量计入。

### 复验

保存为 `paid379.py`，从原工作区运行。两个冻结输入的 SHA-256 都在脚本内校验。

```bash
python3 -I -B paid379.py \
  .r12_228/frozen/sf35803_extension_certificate.json.gz \
  a303656-codex-audit/updates/wave-103/slice-totals.json
```

实跑输出：

```text
phase cap (1, 0) 926977884
uniform gap ticks 43552679229342 7528989729041
new 224448233498001 227140728090878
```


## Immutable input and scope

Run `python3 -I -B paid379.py sf35803_extension_certificate.json.gz slice-totals.json`. Get the first file from [#166 pinned certificate](https://github.com/Samsen879/a303656/blob/e758a42be8f61cc3ee5091f3ee6e2b04a195aefe/analysis/squarefree_zero_665/sf35803_extension_certificate.json.gz) and the second from [Wave 103 exact native totals](https://github.com/Samsen879/a303656/blob/14aa03a1f2be322adbd3214c199a748c341468c8/analysis/research-index/wave-103/slice-totals.json). The frozen chooser's `best.min()>=1095` assertion is in #367 `replay.py`, preserved by #1464. Root standalone replay exited 0. #1482 is the preceding sparse six-row transfer; this independent overlay restarts from #1464 and does not double-count #1482. Worst slices 35 and 143. No effective finite threshold or pointwise claim.
