# Adjudication packet 02 (25 disputes)

## PR #561: Close the complete frozen index-22 seed at 11^11
https://github.com/Samsen879/a303656/pull/561 | head dadd51ecf7bb | created 2026-11-29 | disputed fields: status, polarity | SPINE DISAGREEMENT

Main document: `analysis/index22-complete-eleventh-closure/README.md`

```text
**All 20 remaining rank-two parents close at \(11^{11}\).** The batch also replayed the two previously closed \(s=0\) parents. Across **22 parents and 264 conic branches**, original row 28 has a nonzero constant carry, and corrected rows 29–31 have zero carry. There are **zero nonconstant carry packets and zero branches with a zero row-28 carry**.

Together with the earlier rank-three exclusions, this gives the full finite count for the frozen index-22 seed and gauge:
\[
N_{10}=264\cdot11^{30}+14\cdot11^{23}
      =4\,606\,642\,211\,522\,034\,937\,672\,847\,402\,454\,898,
\qquad N_{11}=0.
\]
The replay matched both frozen tenth-layer coefficient ledgers. I independently checked a genuine original-coordinate tenth root and its eleventh-layer rejection in each new parent. [Rank-two tenth-layer partition](https://github.com/Samsen879/a303656/pull/526)

Each table entry lists the six row-28 carries in increasing conic \(e\) order. Both \(T\)-branches for that \(e\) have the listed carry.

| \(s\) | \(v=0,\ t_{\rm parent}=8\) | \(u=0,\ t_{\rm parent}=6\) |
|---:|---|---|
| 0 | 745836 | 294387 |
| 1 | 846573 | 798324 |
| 2 | 465783 | 847392 |
| 3 | 385476 | 293748 |
| 4 | 564387 | 974238 |
| 5 | 375648 | 492783 |
| 6 | 854763 | 472389 |
| 7 | 435687 | 839472 |
| 8 | 834567 | 943872 |
| 9 | 543876 | 493827 |
| 10 | 786534 | 327498 |

### Why the batch check is exact

On each literal mod-\(11^2\) parent, the verified derivative matrix makes the four corrected rows \(R_{28}-11\Lambda_
```

Claim-marker lines:
```text
analysis/index22-complete-eleventh-closure/README.md:37: Independent pinned replay exited zero for both components. Rank-three is already excluded by [#534](https://github.com/Samsen879/a303656/pull/534) and [#548](https://github.com/Samsen879/a303656/pull/548). The combined obstruction is for th
```

**pass1**
```json
{
 "route": "PADIC_LIFTS",
 "route_proposal": null,
 "subroute": "index-22 complete field-seed closure",
 "headline": "Nonzero row-28 carries close all rank-two branches at layer eleven, and the earlier rank-three vetoes give the complete frozen index-22 seed closure.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  495,
  526,
  534,
  540,
  548,
  555
 ],
 "supersedes": [
  552
 ],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "verified rank-two parents",
   "value": "22"
  },
  {
   "name": "verified rank-two conic branches",
   "value": "264"
  },
  {
   "name": "full tenth-layer roots",
   "value": "4\\,606\\,642\\,211\\,522\\,034\\,937\\,672\\,847\\,402\\,454\\,898"
  },
  {
   "name": "eleventh-layer roots",
   "value": "0"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Full seed-level terminal count and barrier. The earlier rank-three exclusions and parent-wide derivative bound are load-bearing for this finite closure.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/index22-complete-eleventh-closure/README.md",
   "quote": "Across **22 parents and 264 conic branches**, original row 28 has a nonzero constant carry"
  },
  {
   "line": 7,
   "path": "analysis/index22-complete-eleventh-closure/README.md",
   "quote": "N_{11}=0."
  },
  {
   "line": 37,
   "path": "analysis/index22-complete-eleventh-closure/README.md",
   "quote": "Rank-three is already excluded by"
  }
 ]
}
```

**pass2**
```json
{
 "route": "PADIC_LIFTS",
 "route_proposal": null,
 "subroute": "index-22 eleventh-layer closure",
 "headline": "The frozen index-22 gauge has no eleventh-layer roots after all 264 rank-two conic branches and the prior rank-three components are eliminated.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  534,
  548
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "rank-two parents",
   "value": "22"
  },
  {
   "name": "conic branches",
   "value": "264"
  },
  {
   "name": "tenth root count",
   "value": "264\\cdot11^{30}+14\\cdot11^{23}"
  },
  {
   "name": "eleventh root count",
   "value": "0"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Extinction covers the complete frozen seed and gauge. The rank-three components are imported.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/index22-complete-eleventh-closure/README.md",
   "quote": "Across **22 parents and 264 conic branches**, original row 28 has a nonzero constant carry, and corrected rows 29–31 have zero carry. There are **zero"
  },
  {
   "line": 7,
   "path": "analysis/index22-complete-eleventh-closure/README.md",
   "quote": "\\qquad N_{11}=0."
  },
  {
   "line": 37,
   "path": "analysis/index22-complete-eleventh-closure/README.md",
   "quote": "Rank-three is already excluded by [#534](https://github.com/Samsen879/a303656/pull/534) and [#548](https://github.com/Samsen879/a303656/pull/548). The combined obstruction is for the stated frozen seed and gauge, not every seed in the catalogue."
  }
 ]
}
```

## PR #661: Show a true cross-label absolute-sum barrier at the Boolean moment scale
https://github.com/Samsen879/a303656/pull/661 | head f307bfd85f6d | created 2026-11-30 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/r12-cross-label-absolute-boolean-barrier/proof.md`

```text
**在模 \(216\) 的真实标签对平均中，按模数块取绝对值会损失布尔二阶矩的主阶。** 对 \(3/5\) 和独立的 \(7/13\) 对照，我构造了正比例的原生标签对。在同一实际窗口、同一原 Selberg 截止下，选定的 \(pq\) 块给出负余项，\(11pq\) 块给出正余项。即使先在每个标签对内加总块中的全部根和模数，再取绝对值，两笔仍各有 \(1/\log X\) 量级。这里的结论限于这两个选定块。

### 量词与布尔接口

令 \(L=\log X\)，\(M_X=L^2/(\log A\log B)\)，其中 \((A,B)=(3,5)\) 或 \((7,13)\)。标签始终按指数对计数。取两族标签 \(s=A^c+B^d\)、\(t=A^{c'}+B^{d'}\)，指数范围为

| 标签 | \(\log A\) 轴除以 \(L\) | \(\log B\) 轴除以 \(L\) |
|---|---:|---:|
| \(s\) | \([1/2,3/4]\) | \([1/16,1/8]\) |
| \(t\) | \([1/4,3/8]\) | \([1/8,3/16]\) |

模 \(20\) 相位取

| 底数 | \((c,d)\) | \((c',d')\) |
|---|---:|---:|
| \(3/5\) | \((3,3)\) | \((7,3)\) |
| \(7/13\) | \((1,0)\) | \((5,0)\) |

两族标签数分别渐近于 \(M_X/25600\) 和 \(M_X/51200\)。对充分大的 \(X\)，每个跨族对都有 \(0<t<s<X\)，且 \(s,t\equiv8\bmod16,\ s,t\equiv2\bmod3\)。模 \(11\) 的两个值在 \(3/5\) 下为 \(9,2\)，在 \(7/13\) 下为 \(8,0\)，所以 \(11\nmid h=(t-s)/4\)。

令 \(N_{216}\) 统计 \((X,2X]\) 中 \(n\equiv4\bmod216\) 的目标。它分成 \(4,220\bmod432\) 两个实际单元。在 \(4\bmod432\) 上，\((n-s)/4\equiv(n-t)/4\equiv3\bmod4\)，所以两个真实两平方指示均为零。令 \(N_*\) 为 \(220\bmod432\) 的目标数，则 \(N_*/N_{216}\to1/2\)。布尔对和只在这个单元计数，归一化仍使用 **\(N_{216}\)**。

具体地，令 \(b_H(u)\) 为真实两平方布尔指示再加上规范惯性平方部分 \(m_3(u)\le H\)，取固定 \(1\le H\le5\)。在活动单元，令原最优 Selberg 系数使用好素数 \(\ell>5,\ \ell\equiv3\bmod4,\ (\ell,432h)=1\) 和硬截止 \(Z=X^{3/5}\)。则逐点有
\[
b_H(n-s)b_H(n-t)
\le
\left(\sum_{d\mid(n-s)(n-t)}\lambda_d\right)^2 .
\]
若左端为一，任何好素数都不能整除余量，否则 \(m_3\ge\ell>H\)，故右端的内和恰为 \(\lambda_1=1\)。下面估计的是这一个实际平方的带符号计数余项；未截断的布尔指示 \(b\) 仍是另一个对象。

### 跨标签对的同阶异号余项

对每个标签对，选不同好素数 \(p,q\equiv7
```

**pass1**
```json
{
 "route": "BOOLEAN_SIEVE",
 "route_proposal": null,
 "subroute": "cross-label absolute-sum obstruction",
 "headline": "Two fully grouped modulus blocks have opposite main-scale signs on positive proportions of actual pairs for both native bases and a separate control pair of bases.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  631,
  642
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Rules out discarding inter-block signs at the native Boolean second-moment scale for the stated truncated square sieve.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/r12-cross-label-absolute-boolean-barrier/proof.md",
   "quote": "即使先在每个标签对内加总块中的全部根和模数，再取绝对值"
  },
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "each of the 3/5 and 7/13 settings."
  },
  {
   "line": 29,
   "path": "analysis/r12-cross-label-absolute-boolean-barrier/proof.md",
   "quote": "带符号计数余项"
  }
 ]
}
```

**pass2**
```json
{
 "route": "BOOLEAN_SIEVE",
 "route_proposal": null,
 "subroute": "cross-label absolute-sum barrier",
 "headline": "For both native base pairs, two selected Selberg modulus blocks contribute opposite signs on the natural Boolean moment scale, so blockwise absolute errors cannot be treated as negligible.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  631,
  642
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "negative block multiplier",
   "value": "-2"
  },
  {
   "name": "positive block multiplier",
   "value": "\\frac4{11}"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Asymptotic barrier for the two specified blocks, with separate finite full-weight controls. No result on the jointly signed remainder as a whole.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/r12-cross-label-absolute-boolean-barrier/proof.md",
   "quote": "**在模 \\(216\\) 的真实标签对平均中，按模数块取绝对值会损失布尔二阶矩的主阶。** 对 \\(3/5\\) 和独立的 \\(7/13\\) 对照，我构造了正比例的原生标签对。"
  },
  {
   "line": 71,
   "path": "analysis/r12-cross-label-absolute-boolean-barrier/proof.md",
   "quote": "故在标签平均中把各个这样的块作为绝对小误差丢掉，会损失 \\(M_X^2/L\\) 的布尔二阶矩主阶。"
  }
 ]
}
```

## PR #769: Raise exact odd-valuation precision and prove CRT-mean saturation
https://github.com/Samsen879/a303656/pull/769 | head 92c2a50c4eb0 | created 2026-11-30 | disputed fields: status, polarity | SPINE DISAGREEMENT

Main document: `analysis/r12-boolean-sieve-growing-precision-mean-saturation/README.md`

```text
# Growing odd-valuation precision and saturation of the CRT main term

Compared literally to #553 within its shared-support and original low-modulus normalization. This yields the same main constant, now with a growing valuation depth and a small proved actual endpoint error. The saturation covers local mean under the same support, not an actual signed endpoint improvement or all possible sieve architectures.

**加到完整奇赋值后，#553 的实际 Boolean 上界仍是 \(\pi\mathcal H/32\)**。我复核了同一对族、同一活跃纤维和同一归一化。新结果是可以让奇赋值精度随 \(X\) 增长，同时把真实 CRT 端点误差压到低阶。另有一个饱和定理：在同一素数集支持下，即使允许任意局部函数、允许振幅在通过筛的集合上变号，或用多个平方，CRT 主项也不能再小。 [#553 的原对族与常数](https://github.com/Samsen879/a303656/pull/553/files)

## 移动精度与真实端点

保留 #553 的模 \(216\) 切片 \(4\) 和同模 \(16\) 支撑的有序奇指数对。令 \(t_+=\max(s,t)\)、\(h=|s-t|/4>0\)。每对只有一个活跃模 \(432\) 纤维。写 \(u=(n-t_+)/4\)，则两个布尔读数为 \(b(u),b(u+h)\)。实际区间是
\[
(X-t_+)/4<u\le(2X-t_+)/4,
\]
且 \(u\) 固定模 \(108\)；\(u,u+h\) 均为模 \(3\) 单位和模 \(4\) 的 \(1\) 类。筛只用 \(p\ge7,\ p\equiv3\bmod4\)。

设 \(v=v_p(h)\)。在素数 \(p\) 处禁止两个余量中任一出现 \(1,3,\dots,2r-1\) 的赋值。这个**精确并集**最多用 \(4r\) 条带符号等差进程表达：

- 低于 \(v\) 的赋值在两侧相同，只读一次。
- 若 \(v<2r\) 且为奇数，整个共享模 \(p^v\) 根都被禁止，因为两侧不可能同时超过 \(v\)。
- 若 \(v<2r\) 且为偶数，高于 \(v\) 的奇赋值分别在两侧读，互不重叠。

每个精确赋值用两条嵌套进程表示。这给出了线性于深度的系数成本，包含移动 \(h\) 的共根情况。全部奇赋值下，局部允许密度恰为
\[
D_p(h)=\frac{p-p^{-v}}{p+1},\qquad
\frac{D_p(h)}{D_p(1)}=\sum_{j=0}^{v}p^{-j}.
\tag{1}
\]
有限深度与完整密度之差至多 \(2p^{-2r}/(p+1)\)。

写 \(L=\log X\)，取
\[
r_p=\max\!\left(1,\left\lfloor\frac{\log L}{\log p}\right\rfloor\right),
\qquad K=\left\lfloor\frac{\s
```

**pass1**
```json
{
 "route": "BOOLEAN_SIEVE",
 "route_proposal": null,
 "subroute": "CRT local-mean saturation",
 "headline": "Growing odd-valuation depth retains the original Boolean upper constant, and local mean saturation precludes lowering it by varying local amplitudes on the same support.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  553
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "unchanged upper constant",
   "value": "\\pi\\mathcal H/32"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The barrier covers local CRT means on fixed support, with signed endpoint improvements still open.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/r12-boolean-sieve-growing-precision-mean-saturation/README.md",
   "quote": "\\pi\\mathcal H/32"
  },
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "no same-support local mean improvement even for sign-changing and multiple squared amplitudes."
  }
 ]
}
```

**pass2**
```json
{
 "route": "BOOLEAN_SIEVE",
 "route_proposal": null,
 "subroute": "Boolean valuation-depth saturation",
 "headline": "Growing exact odd-valuation depth preserves the Boolean CRT constant with a lower-order actual endpoint error, and the same support cannot lower the local mean.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  553
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "main constant",
   "value": "\\pi\\mathcal H/32"
  },
  {
   "name": "endpoint error",
   "value": "O(X/log^8 X)"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "Growing valuation precision is a new estimate. Saturation concerns the local main term with fixed shared support, even with signed amplitudes.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r12-boolean-sieve-growing-precision-mean-saturation/README.md",
   "quote": "Compared literally to #553 within its shared-support and original low-modulus normalization. This yields the same main constant, now with a growing valuation depth and a"
  },
  {
   "line": 5,
   "path": "analysis/r12-boolean-sieve-growing-precision-mean-saturation/README.md",
   "quote": "**加到完整奇赋值后，#553 的实际 Boolean 上界仍是 \\(\\pi\\mathcal H/32\\)**。我复核了同一对族、同一活跃纤维和同一归一化。新结果是可以让奇赋值精度随 \\(X\\) 增长，同时把真实 CRT 端点误差压到低阶。另有一个饱和定理：在同一素数集支持下，即使允许任意局部函数、允许振幅在通过筛的集合上变号，或用多个平方，CRT 主项也不能再小。 [#553 的原对族与常数](https://github.com/Samsen879/a303656/pull/553/files)"
  }
 ]
}
```

## PR #772: Rule out two direct Pell enrichments by rank-zero descent
https://github.com/Samsen879/a303656/pull/772 | head 6eea0e8bcfcd | created 2026-11-30 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/r12-pell-direct-fourth-positive-rank-zero-obstruction/README.md`

```text
# Two rank-zero obstructions to direct Pell parameter enrichment

Continues #770. For the direct norm-one conic, uniform +9 and +16 exclude both uniform +4 and uniform +13. A claim about actual isolated protected integers would need more. The same protected second Pell-29 progression does have whole-progression odd-valuation negative controls for +1 and +20.

**直接参数路线已对 \(+13\) 和 \(+4\) 全局排除。** 对任何有理数 \(\lambda>0\)，在 \(Y^2=1+\lambda Z^2\) 的函数域中，若 \(t+9,t+16\) 都是高斯范数，则 \(t+13,t+4\) 都不能再成为高斯范数。证明只需两个秩零椭圆商，与 47 个负门的见证素数无关。

这不决定新 Pell-29 指数类上的单个整数值。该类的 \(t+4,t+13\) 仍未判定，未取得第九项。另核得这条实际指数类上的 \(t+1,t+20\) 分别有固定惰性素数 31、47 的精确赋值一。

## 两个秩零障碍

直接同时给出 \(+9,+16\) 的选参条件为
\[
\lambda=\frac{30-x^2}{9},\qquad
0<x^2<30,\qquad x^2+15,\ x^2+120\in\mathbb Q^2.
\]
这个条件来自三个简单零点 \(Z^2=-3/10,-3/50,-1/5\)。在 \(Z^2=-q\) 处，若 \(1-\lambda q\ne0\)，必要条件是 \(\lambda q-1\) 在 \(\mathbb Q(\sqrt{-q})\) 中为平方。对实数 \(\lambda\)，低分支要求 \(1/q-\lambda\) 为有理平方，高分支要求 \(\lambda q-1\) 为有理平方。区间 \(10/3\le\lambda<50/3\) 被 3 进赋值排除：比较 \({50}/{3}-\lambda\) 与 \(3\lambda/10-1\)，而在 \(v_3(\lambda)=-1\) 时由 \(+16\) 排除。若 \(\lambda\ge50/3\)，写 \(\lambda=5(1+c^2)\)，第一因子要求 \((1+3c^2)/2\) 为平方，在 3 处不可能。因此三个条件都落在低分支。

**加 \(+13\)。** 因式分解
\[
t+13=(1+10Z^2)(13+50Z^2)
\]
的第一因子已要求 \(10-\lambda\) 为有理平方，即 \(x^2+60\) 为平方。于是 \(X=x^2>0\) 给出
\[
E_{13}\colon V^2=X(X+15)(X+60)
\]
上的有理点。下述下降证书证明其有理点只有无穷远点和三个二阶点，均不能给出 \(X>0\)。因此无需再使用 \(+13\) 的第二个条件 \(x^2+60/13\in\mathbb Q^2\)。

**加 \(+4\)。** 此处的两个零点平方值为 \(-q_\pm\)，其中 \(q_\pm=(9\pm\sqrt{61})/50\)。\(q_\pm\) 的二次
```

**pass1**
```json
{
 "route": "PELL_JR",
 "route_proposal": null,
 "subroute": "direct Pell enrichment rank-zero barrier",
 "headline": "Two exact rank-zero descents rule out adjoining uniform offset four or thirteen to simultaneous offsets nine and sixteen on any positive rational direct Pell conic.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  766
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The admissibility bridge comes from #766, which is supporting for its constructive family. The barrier closes the full direct-conic parameter route. Isolated values stay open.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/r12-pell-direct-fourth-positive-rank-zero-obstruction/README.md",
   "quote": "**直接参数路线已对 \\(+13\\) 和 \\(+4\\) 全局排除。** 对任何有理数 \\(\\lambda>0\\)，在 \\(Y^2=1+\\lambda Z^2\\) 的函数域中，若 \\(t+9,t+16\\) 都是高斯范数，则 \\(t+13,t+4\\) 都不能再成为高斯范数。证明只需两个秩零椭圆商，与 47 个负门的见证素数无关。"
  },
  {
   "line": 54,
   "path": "analysis/r12-pell-direct-fourth-positive-rank-zero-obstruction/README.md",
   "quote": "两条同源曲线都只有非负横坐标，所以其表中类取正。第三行的 3 也必须删除：平方类像是群，且包含 \\(-5=[-1125]\\)，若含 3 就必须含已被排除的 \\(-15\\)。于是两个秩均为零。良好约化点数分别为 \\(E_{13}(\\mathbb F_7),E_{13}(\\mathbb F_{13})\\) 的 \\(8,12\\) 和 \\(E_4(\\mathbb F_7),E_4(\\mathbb F_{11})\\) 的 \\(4,10\\)，扭点上界恰由已知二阶点达到。"
  },
  {
   "line": 7,
   "path": "analysis/r12-pell-direct-fourth-positive-rank-zero-obstruction/README.md",
   "quote": "这不决定新 Pell-29 指数类上的单个整数值。该类的 \\(t+4,t+13\\) 仍未判定，未取得第九项。另核得这条实际指数类上的 \\(t+1,t+20\\) 分别有固定惰性素数 31、47 的精确赋值一。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "PELL_JR",
 "route_proposal": null,
 "subroute": "rank-zero direct enrichment barrier",
 "headline": "Rank-zero elliptic quotients exclude uniform +4 and +13 Gaussian norms on direct Pell parameter families already carrying uniform +9 and +16.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  770
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "first ruled-out offset",
   "value": "+4"
  },
  {
   "name": "second ruled-out offset",
   "value": "+13"
  },
  {
   "name": "native +1 veto prime",
   "value": "31"
  },
  {
   "name": "native +20 veto prime",
   "value": "47"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Function-field no-go for the direct route. Isolated protected Pell-29 values for +4 and +13 remain unclassified.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r12-pell-direct-fourth-positive-rank-zero-obstruction/README.md",
   "quote": "Continues #770. For the direct norm-one conic, uniform +9 and +16 exclude both uniform +4 and uniform +13. A claim about actual isolated protected integers"
  },
  {
   "line": 5,
   "path": "analysis/r12-pell-direct-fourth-positive-rank-zero-obstruction/README.md",
   "quote": "**直接参数路线已对 \\(+13\\) 和 \\(+4\\) 全局排除。** 对任何有理数 \\(\\lambda>0\\)，在 \\(Y^2=1+\\lambda Z^2\\) 的函数域中，若"
  }
 ]
}
```

## PR #925: Make the rank-seven C² congruence a complete norm witness certificate
https://github.com/Samsen879/a303656/pull/925 | head f747a34bf056 | created 2026-11-30 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/rank7-c-squared-isotropy-certificate/README.md`

```text
# Complete C² congruence certificate for two-square isotropy

For the odd literal C and the available unit A with a square root of -A modulo C, the certificate is both sound and complete. Checking and recovering a witness from a supplied pair does not require factoring C. Finding the pair is still open. Run `python3 -I -S -B verify.py`.

**A solution to one congruence modulo \(C^2\) is a complete, factor-free certificate of rational isotropy.** It also yields integer two-square coordinates by Gaussian Euclid. For the literal \(C\), I verified the local conditions away from primes dividing \(C\), but found no solution to that congruence. The natural lift using the known Gram identity requires a stronger square-root oracle and can fail even on a true positive. **\(C\) remains UNKNOWN.**

### Exact certificate and recovery

Use the original reduced Gram form \((A,B,H)\) with \(AH-B^2=C\). The replay verifies \(\gcd(C,ABH)=1\) and reconstructs a root \(\rho^2\equiv-A\bmod C\). The certificate is a pair of integers \(X,Z\) satisfying
\[
\boxed{X^2-AZ^2\equiv-C\pmod{C^2}.}
\]

Given such a pair, put \(d=\gcd(C,X,Z)\). For each \(p^e\parallel C\), the congruence forces \(v_p(X^2-AZ^2)=e\). Thus \(2v_p(d)\le e\), so \(d^2\mid C\). Put \(M=C/d^2\). After division by \(d^2\),
\[
(X/d)^2\equiv A(Z/d)^2\pmod M.
\]
For \(p\mid M\), at least one of \(X/d,Z/d\) is a unit modulo \(p\). The congruence forces both to be units. Consequently
\[
r_A=(X/d)(Z/d)^{-1}\pmod M,\qquad
r=\rho r_A^{-1}\p
```

Claim-marker lines:
```text
analysis/rank7-c-squared-isotropy-certificate/README.md:5: **A solution to one congruence modulo \(C^2\) is a complete, factor-free certificate of rational isotropy.** It also yields integer two-square coordinates by Gaussian Euclid. For the literal \(C\), I verified the local conditions away from 
analysis/rank7-c-squared-isotropy-certificate/README.md:33: The real place passes as \(A>0\). The remaining places are precisely the divisor primes of \(C\), and their individual obstruction is exactly odd inert valuation. The accessible aggregate \((A/C)=(-1/C)=1\) does not decide those individual 
```

**pass1**
```json
{
 "route": "RANK7",
 "route_proposal": null,
 "subroute": "complete C-squared certificate",
 "headline": "One congruence modulo the square of the cofactor is necessary and sufficient for the norm test and recovers integral coordinates from any supplied certificate.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The congruence and coordinate recovery are the certificate interface used in #930, #982 and #994. The literal certificate was not found.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/rank7-c-squared-isotropy-certificate/README.md",
   "quote": "For the odd literal C and the available unit A with a square root of -A modulo C, the certificate is both sound and complete."
  },
  {
   "line": 11,
   "path": "analysis/rank7-c-squared-isotropy-certificate/README.md",
   "quote": "\\boxed{X^2-AZ^2\\equiv-C\\pmod{C^2}.}"
  },
  {
   "line": 25,
   "path": "analysis/rank7-c-squared-isotropy-certificate/README.md",
   "quote": "Conversely, whenever \\(C\\) is a two-square norm the displayed congruence has a solution. At an odd \\(p\\mid C\\), the known root of \\(-A\\) gives \\((A/p)=(-1/p)\\)."
  }
 ]
}
```

**pass2**
```json
{
 "route": "RANK7",
 "route_proposal": null,
 "subroute": "literal C squared certificate",
 "headline": "A congruence pair modulo the square of literal C is a complete certificate of isotropy and supports factor-free recovery of integer norm coordinates.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The theorem is complete in its stated Gram setting. The anchored shortcut has a counterexample, and no literal certificate was found.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/rank7-c-squared-isotropy-certificate/README.md",
   "quote": "complete, factor-free certificate of rational isotropy"
  },
  {
   "line": 25,
   "path": "analysis/rank7-c-squared-isotropy-certificate/README.md",
   "quote": "Thus the certificate is complete as well as sound."
  }
 ]
}
```

## PR #1099: Close the bounded cubic common-cY0-squared model for the native three labels
https://github.com/Samsen879/a303656/pull/1099 | head 7ffba9f06f75 | created 2026-11-30 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/native-triple-close-common-square-denominator/README.md`

```text
**同一 \(cY_0^2\)、系数 \(2^{18981}\) 的模型现已闭合。** 对原生 \(H,h_1,h_2\)，不存在三组总次数至多 3 的 Gaussian 整分子，使其范数除以 \(c^2Y_0^4\) 后给出同一个整数目标。这里 \(c\) 是任意非零整数，分子的实虚系数绝对值各至多 \(2^{18981}\)。结论覆盖普通高度与六处物理读数同时施加的情形。其他分母形状和原生三标签的普通高度整数存在性仍未判定。

| 分子在 \(Y_0=0\) 的情形 | 使用的证明 |
|---|---|
| 非零首项，总次数恰 3 | 上轮完整分类，已达到 \(2^{18981}\) |
| 非零首项，总次数至多 2 | 同一系数界下的逐权重赋值，或四次齐次系数刚性 |
| 全部可约去一层 \(Y_0\)，但不能全部约去两层 | 逐权重赋值，或本轮新验的三维铅笔关系格 |
| 全部可约去至少两层 \(Y_0\) | 两条秩四范数差排除共同的秩二 Gram 矩阵 |

以下低次排除均直接使用当前系数界。旧的 \(2^{18000}\) 排除不承担扩大后的结论。

## 从共同整数到形式范数差

沿用原参数
\[
\begin{gathered}
C=20186395111860173428050,\quad U=696150,\quad W=156026934144900,\\
K=C-U(127\cdot103\cdot131\cdot151+1)/2,\\
H=3^C+5^C,\quad h_1=3^{K+U}+5^U,\quad h_2=3^K+5^{U+W}.
\end{gathered}
\]
记 \(Y=Y_0=5^{C/2}\)，其余半幂仍记为 \(X_0,X_1,Y_1,X_2,Y_2\)。令 \(q_i=X_0^2-X_i^2-Y_i^2\)。由上轮精确核验的 924 个单项式间距，字面共同目标推出形式等式
\[
F_i\bar F_i-F_0\bar F_0=c^2Y^4(Y^2+q_i),\qquad i=1,2.
\]
具体地，每个分子至多 84 项，\(H-h_1>Y^2/2\) 先给出 \(c^2<2^{2B+15}\)，其中 \(B=18981\)。清分母后的系数绝对值和小于 \(2^{2B+26}=2^{37988}\)，低于已验的相邻单项式比 \(2^{38000}\)。

右边从 \(Y^4\) 开始，所以在共同消失阶低于 2 时，三个分子具有同一消失阶和同一首项范数。

## 非零低次首项

写 \(F_j=A_j+YB_j+Y^2C_j+Y^3D_j\)。若 \(A_0\) 的次数至多 2，只有一种情形超出上轮的直接赋值法，即 \(A_0\) 是非自共轭的不可约 Gaussian 二次式。

对其余情形，上轮的十维格逐权重引理控制 Gaussian 一次因子的范数、自共轭二次因子的范数和常数内容。系数估计仍为 \(2^{2(B+516)+6}=2^{39000}\)。因此 \(v_5(A_0\bar A_0)<C/2\)。加上含 \(Y\) 的各项后赋值不变，除以 \(c^2Y^4\) 给出负赋值。

对非自共轭不可约二次，逐行共轭和乘单位后可令 \(A_j=A\)。比较一次范数系数，通过 \(\gcd(A,\bar A)=1\) 得
\[
B_j-B_0=it_jA,\qquad t_j\in\mathbb Q.
\]
在二次范数系数中，\(\Re(\bar A\,\Delta C)\) 的总次数至多
```

**pass1**
```json
{
 "route": "ALGEBRAIC",
 "route_proposal": null,
 "subroute": "bounded common-square model closure",
 "headline": "The full bounded cubic common cY0 squared model is excluded by combining the exact cubic leading-pole barrier with lower-layer lattice and Gram obstructions.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  1090,
  1093
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "original coefficient cap",
   "value": "2^{18981}"
  },
  {
   "name": "added pencil-lattice modulus",
   "value": "5^60000"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "This closes the entire named denominator model. #1093 supplies the exact cubic leading case and #1090 supplies the lattice, with neither earlier input a full closure.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/native-triple-close-common-square-denominator/README.md",
   "quote": "**同一 \\(cY_0^2\\)、系数 \\(2^{18981}\\) 的模型现已闭合。** 对原生 \\(H,h_1,h_2\\)，不存在三组总次数至多 3 的 Gaussian 整分子，使其范数除以 \\(c^2Y_0^4\\) 后给出同一个整数目标。这里 \\(c\\) 是任意非零整数，分子的实虚系数绝对值各至多 \\(2^{18981}\\)。结论覆盖普通高度与六处物理读数同时施加的情形。其他分母形状和原生三标签的普通高度整数存在性仍未判定。"
  },
  {
   "line": 34,
   "path": "analysis/native-triple-close-common-square-denominator/README.md",
   "quote": "对其余情形，上轮的十维格逐权重引理控制 Gaussian 一次因子的范数、自共轭二次因子的范数和常数内容。系数估计仍为 \\(2^{2(B+516)+6}=2^{39000}\\)。因此 \\(v_5(A_0\\bar A_0)<C/2\\)。加上含 \\(Y\\) 的各项后赋值不变，除以 \\(c^2Y^4\\) 给出负赋值。"
  },
  {
   "line": 48,
   "path": "analysis/native-triple-close-common-square-denominator/README.md",
   "quote": "设 \\(F_j=Y G_j\\)，写 \\(G_j=A_j+YB_j+Y^2D_j\\)。约去后的形式差为 \\(c^2Y^2(Y^2+q_i)\\)。若非零 \\(A_0\\) 可用逐权重赋值法处理，同样得到 \\(v_5(G_0\\bar G_0)<C/2\\)，而分母范数含 \\(Y^2\\)，故不能整值。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "ALGEBRAIC",
 "route_proposal": null,
 "subroute": "bounded cubic shared denominator",
 "headline": "The native three-label formula model with common cY0-squared denominator and Gaussian numerators of degree at most three is closed at the larger coefficient bound.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1090,
  1093
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "coefficient cap",
   "value": "2^{18981}"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The larger closure explicitly does not use the old 2^18000 exclusion. Other denominators and unrestricted integer triples remain open.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/native-triple-close-common-square-denominator/README.md",
   "quote": "**同一 \\(cY_0^2\\)、系数 \\(2^{18981}\\) 的模型现已闭合。** 对原生 \\(H,h_1,h_2\\)，不存在三组总次数至多 3 的 Gaussian 整分子，使其范数除以 \\(c^2Y_0^4\\) 后给出同一个整数目标。这里 \\(c\\) 是任意非零整数，分子的实虚系数绝对值各至多 \\(2^{18981}\\)。结论覆盖普通高度与六处物理读数同时施加的情形。其他分母形状和原生三标签的普通高度整数存在性仍未判定。"
  },
  {
   "line": 8,
   "path": "analysis/native-triple-close-common-square-denominator/README.md",
   "quote": "| 全部可约去至少两层 \\(Y_0\\) | 两条秩四范数差排除共同的秩二 Gram 矩阵 |"
  },
  {
   "line": 10,
   "path": "analysis/native-triple-close-common-square-denominator/README.md",
   "quote": "以下低次排除均直接使用当前系数界。旧的 \\(2^{18000}\\) 排除不承担扩大后的结论。"
  }
 ]
}
```

## PR #1121: Identify integral reflection lengths with an ideal-class order and certify a 2^35 lower bound
https://github.com/Samsen879/a303656/pull/1121 | head 95d073c507a5 | created 2026-11-30 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/rank7-reflection-class-order-bsgs-bound/README.md`

```text
原 rank‑7 字面 \(C\) 的首次非回头回路长度 **严格大于 \(2^{35}=34\,359\,738\,368\)**。这是用 \(262\,143\) 次二次型合成覆盖整个长度区间得到的，未逐步走反射路径。全局长度仍未确定模 \(4\) 的哪一类，**\(C\) 的二平方状态仍是 UNKNOWN**。

## 首次回归恰等于理想类的阶

设 \(v\in\mathbb Z^3\) 本原，\(D=v\cdot v\equiv5\bmod12\)。沿用四个法线 \(h=(1,\pm1,\pm1)\) 和合法反射 \(R_h(v)=v-2(v\cdot h)h/3\)。令
\[
t=2\sqrt{-D},\qquad \mathcal O=\mathbb Z[t],\qquad
\mathfrak p=(3,1+t).
\]
判别式是 \(-16D\)。由于 \(t^2\equiv1\bmod3\)，\(3\) 在这个阶中分裂为两个互异的可逆素理想。对**任意本原见证、任一初始方向**，有
\[
\boxed{\text{长度 }L>0\text{ 时精确回到 }v
\iff [\mathfrak p]^L=1\text{ 于 }\operatorname{Pic}(\mathcal O).}
\]
因此不同见证所处的反射分量可以不同，首次回归长度却相同。此结论也适用于非平方自由 \(D\)。

**正向。** 每步使三个坐标都增加 \(2\bmod4\)，故 \(L\) 偶。回路四元数积与 \(v\) 交换，写作 \(Q=a+bv\)。非回头保证 \(Q\not\equiv0\bmod3\)，而模 \(2\) 有 \(Q\equiv1\)，所以 \(b\) 偶。于是 \(\alpha=a+(b/2)t\in\mathcal O\) 的范数为 \(3^L\)，且 \(\alpha\notin3\mathcal O\)。其主理想只能是 \(\mathfrak p^L\) 或共轭素理想的 \(L\) 次幂。两类互逆，结果相同。

**反向。** 若 \(\mathfrak p^L=(a+ct)\)，取 \(Q=a+2cv\)。其范数为 \(3^L\)，且它模 \(3\) 非零。范数式模 \(4\) 给出 \(L\) 偶、\(a\) 奇。模 \(3\) 把四元数表示为 \(2\times2\) 矩阵时，四个法线各为秩一幂零矩阵，核线恰好遍历四条射影线。因此当前 \(Q\) 的右核唯一选出一个 \(h\)，使 \(Qh\equiv0\bmod3\)。右除 \(h\) 仍为整数四元数，范数除以 \(3\)，且仍模 \(3\) 非零。重复右除得到 \(Q=\epsilon h_L\cdots h_1\)，相邻法线不同，否则原积可被 \(3\) 整除。最后的整数单位 \(\epsilon\) 为 \(\pm1\)，因为 \(Q\equiv1\bmod2\)，且偶数个法线的乘积模 \(2\) 为 \(1\)。

把右端的 \(h_1\) 共轭移到左端时，乘积仍为整数，虚部变成 \(-2cR_{h_1}(v)\)。因 \(3\nmid2c\)，反射合法。依次循环移动各因子，得到完整合法路径。偶长且 \(Q\) 与 \(v\) 交换，所以终点为 \(v\)。共轭主理想给出另一条初始边，因为其生成元在模 \(3\) 的矩阵表示中交换了核线与像线。

## 长度压缩与字面验收

用正定二次型 \((3,2,(1+4D)/3)\) 表示 \([\mathfrak
```

Claim-marker lines:
```text
analysis/rank7-reflection-class-order-bsgs-bound/README.md:1: 原 rank‑7 字面 \(C\) 的首次非回头回路长度 **严格大于 \(2^{35}=34\,359\,738\,368\)**。这是用 \(262\,143\) 次二次型合成覆盖整个长度区间得到的，未逐步走反射路径。全局长度仍未确定模 \(4\) 的哪一类，**\(C\) 的二平方状态仍是 UNKNOWN**。
```

**pass1**
```json
{
 "route": "RANK7",
 "route_proposal": null,
 "subroute": "reflection class order",
 "headline": "The first integral reflection return equals the order of the prime-above-three ideal class for every primitive basepoint, and an exact search lifts the literal lower bound past two to the thirty-fifth.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "strict return-length lower bound",
   "value": "2^{35}"
  },
  {
   "name": "binary quadratic form compositions",
   "value": "262\\,143"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The equality underlies #1123 and #1126. #1115's loop certificate is an application; the old length bound is subsumed, while the parity obstruction remains.",
 "evidence": [
  {
   "line": 10,
   "path": "analysis/rank7-reflection-class-order-bsgs-bound/README.md",
   "quote": "判别式是 \\(-16D\\)。由于 \\(t^2\\equiv1\\bmod3\\)，\\(3\\) 在这个阶中分裂为两个互异的可逆素理想。对**任意本原见证、任一初始方向**，有"
  },
  {
   "line": 12,
   "path": "analysis/rank7-reflection-class-order-bsgs-bound/README.md",
   "quote": "\\boxed{\\text{长度 }L>0\\text{ 时精确回到 }v"
  },
  {
   "line": 13,
   "path": "analysis/rank7-reflection-class-order-bsgs-bound/README.md",
   "quote": "\\iff [\\mathfrak p]^L=1\\text{ 于 }\\operatorname{Pic}(\\mathcal O).}"
  },
  {
   "line": 1,
   "path": "analysis/rank7-reflection-class-order-bsgs-bound/README.md",
   "quote": "原 rank‑7 字面 \\(C\\) 的首次非回头回路长度 **严格大于 \\(2^{35}=34\\,359\\,738\\,368\\)**。这是用 \\(262\\,143\\) 次二次型合成覆盖整个长度区间得到的，未逐步走反射路径。全局长度仍未确定模 \\(4\\) 的哪一类，**\\(C\\) 的二平方状态仍是 UNKNOWN**。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "RANK7",
 "route_proposal": null,
 "subroute": "reflection ideal-class order",
 "headline": "The first nonbacktracking reflection return equals an ideal-class order, and an exact baby-step giant-step search rules out lengths through two to the thirty-fifth.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1115
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "strict lower bound",
   "value": "2^{35}"
  },
  {
   "name": "quadratic form compositions",
   "value": "262\\,143"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The exact equivalence is the main advance. Neither the order parity nor the literal C two-square verdict is determined.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/rank7-reflection-class-order-bsgs-bound/README.md",
   "quote": "原 rank‑7 字面 \\(C\\) 的首次非回头回路长度 **严格大于 \\(2^{35}=34\\,359\\,738\\,368\\)**。这是用 \\(262\\,143\\) 次二次型合成覆盖整个长度区间得到的，未逐步走反射路径。全局长度仍未确定模 \\(4\\) 的哪一类，**\\(C\\) 的二平方状态仍是 UNKNOWN**。"
  },
  {
   "line": 15,
   "path": "analysis/rank7-reflection-class-order-bsgs-bound/README.md",
   "quote": "也适用于非平方自由"
  },
  {
   "line": 39,
   "path": "analysis/rank7-reflection-class-order-bsgs-bound/README.md",
   "quote": "verify exact class compositions and the literal no-collision bound"
  }
 ]
}
```

## PR #1192: Rule out infinitely many protected +10 targets from any fixed sparse formula
https://github.com/Samsen879/a303656/pull/1192 | head 494dd8a07496 | created 2026-11-30 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/pell250-sparse-exponent-norm-obstruction/README.md`

```text
# Effective sparse exponent rigidity for fixed Pell +10 formulas

This extends the independent full-grid result [#1191](https://github.com/Samsen879/a303656/pull/1191) without claiming that a rational stitch is globally Laurent on a sparse set. The constants in the finite list may depend on the proposed formula. No isolated target is classified. The argument bounding the gap uses the **actual** nonzero partial sum of a minimal vanishing block, not any signed approximation.

**对原保护 Pell-250 的 \(+10\)，任意固定的有理坐标公式，即使只要求在任意稀疏、耦合的指数集上成立，也只能覆盖有限多个不同的保护目标。** 这里允许任意有限个参数和任意次数的分母。结论用的是单单位幂上的有限抵消定理，无需整张网格上的整数性。没有新增第十项，也没有否定孤立的 \(+10\) 整数范数。

### 稀疏指数定理

设 \(K\) 是实二次域，\(\lambda>1\) 是范数一的代数整数单位。对任何固定的 Laurent 多项式 \(P\in K[X_1^{\pm1},\ldots,X_d^{\pm1}]\)，集合
\[
\{n\in\mathbb Z^d:P(\lambda^{n_1},\ldots,\lambda^{n_d})=0\}
\]
是**可有效列出的有限个仿射整数格的并**。有限个此类方程可联合处理。允许负指数，且不对所关注的稀疏子集施加密度或形状条件。

先清系数分母。设 \(s\) 为项数，\(B\ge1\) 同时界住每个系数在两个实嵌入下的绝对值。在任一零点，把项分成极小消失组。对一组，按指数值 \(E_1\ge E_2\ge\cdots\) 排序。将前 \(j\) 项除以 \(\lambda^{E_j}\)，所得非零代数整数 \(S_j\) 的共轭绝对值至多 \(sB\)，因为其各幂次非负，而共轭单位是 \(\lambda^{-1}\)。于是 \(|S_j|\ge1/(sB)\)。剩余项的绝对值至多 \(sB\lambda^{-(E_j-E_{j+1})}\)，故
\[
\lambda^{E_j-E_{j+1}}\le(sB)^2.
\]
所以每组内的指数差只有有限种。枚举项划分和这一有界差值，精确验算每组是否消失，再解对应的整数线性方程，即得上述仿射格。算法有效，但这个证明不给任意大公式一个低成本保证。

### 对 \(+10\) 的严格应用

取 \(\lambda=\beta^M\)，把输出写成 \(\theta=\beta^R Y\)，其中 \(Y=\lambda^k\)、\(k\ge0\)。允许两平方坐标 \(A,B\) 是输入变量和 \(Y\) 的任意固定 \(K\)-有理函数。对每个实际接受的指数元组，只要求分母非零且 \(A^2+B^2=t(\theta)+10\)。清分母后，所有接受元组都在上述有限个仿射格中。若还有拼接的图方程，也可一
```

**pass1**
```json
{
 "route": "PELL_JR",
 "route_proposal": null,
 "subroute": "sparse fixed Pell +10 formulas",
 "headline": "Any fixed rational formula on Pell powers covers only finitely many protected +10 targets, even when its accepted exponents lie in an arbitrary sparse coupled set.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  938
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The effective lattice decomposition closes the broad fixed-formula approach beyond full grids and fixed curves. Isolated integer targets remain open.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/pell250-sparse-exponent-norm-obstruction/README.md",
   "quote": "**对原保护 Pell-250 的 \\(+10\\)，任意固定的有理坐标公式，即使只要求在任意稀疏、耦合的指数集上成立，也只能覆盖有限多个不同的保护目标。** 这里允许任意有限个参数和任意次数的分母。结论用的是单单位幂上的有限抵消定理，无需整张网格上的整数性。没有新增第十项，也没有否定孤立的 \\(+10\\) 整数范数。"
  },
  {
   "line": 25,
   "path": "analysis/pell250-sparse-exponent-norm-obstruction/README.md",
   "quote": "假设其中一个格含有实际接受点，而且在某个格方向上 \\(k\\) 变化。通过该接受点沿这个方向代入，各变量就变成常数乘 \\(U\\) 的整数次幂。接受点处的分母非零，保证特化分母不恒为零。清分母后的恒等式在 \\(U=\\lambda^j\\) 的无限多个点上成立，因此在函数域中成立。此时输出 \\(\\theta\\) 是一条非恒定平移幂映射。#938 已排除它的 \\(+10\\) 有理函数范数公式。故**每个含有效接受点的格上，\\(k\\) 必须是常数**。有限格只给有限多个不同的保护目标。若提供一套具体坐标公式，保留上述分解中 \\(k\\) 恒定的格，就得到可审核的有限候选表。 [#938 的一参数障碍](https://github.com/Samsen879/a303656/pull/938/files)"
  }
 ]
}
```

**pass2**
```json
{
 "route": "PELL_JR",
 "route_proposal": null,
 "subroute": "Pell-250 sparse +10 formulas",
 "headline": "Every fixed rational formula covers only finitely many protected plus-ten targets, even on arbitrary sparse coupled exponents of a single quadratic unit.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The affine-lattice decomposition is effective; isolated integer norm targets remain open.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/pell250-sparse-exponent-norm-obstruction/README.md",
   "quote": "**对原保护 Pell-250 的 \\(+10\\)，任意固定的有理坐标公式，即使只要求在任意稀疏、耦合的指数集上成立，也只能覆盖有限多个不同的保护目标。** 这里允许任意有限个参数和任意次数的分母。结论用的是单单位幂上的有限抵消定理，无需整张网格上的整数性。没有新增第十项，也没有否定孤立的 \\(+10\\) 整数范数。"
  },
  {
   "line": 13,
   "path": "analysis/pell250-sparse-exponent-norm-obstruction/README.md",
   "quote": "是**可有效列出的有限个仿射整数格的并**。有限个此类方程可联合处理。允许负指数，且不对所关注的稀疏子集施加密度或形状条件。"
  },
  {
   "line": 19,
   "path": "analysis/pell250-sparse-exponent-norm-obstruction/README.md",
   "quote": "所以每组内的指数差只有有限种。枚举项划分和这一有界差值，精确验算每组是否消失，再解对应的整数线性方程，即得上述仿射格。算法有效，但这个证明不给任意大公式一个低成本保证。"
  }
 ]
}
```

## PR #1252: Classify all fixed rational-formula positives on the 47-protected Pell curve
https://github.com/Samsen879/a303656/pull/1252 | head 521aa06d2c35 | created 2026-11-30 | disputed fields: route, status | SPINE DISAGREEMENT

Main document: `analysis/r12_pell2_seven_rational_positives/README.md`

```text
# Classify all fixed rational-formula positives on the 47-protected Pell curve

同一条 \(D=2396217167350200\) 替代曲线现在有 **7 个指定正项和全部 47 条原负门**。从 #213 直接继承的六项是 \(0,5,17,18,26,29\)，加上本曲线已有的 \(+2\)。我也重跑了旧负门证书，\(e=73\) 仍满足 \(2t+73\equiv17108403\pmod{4259^2}\)。[原 #213](https://github.com/Samsen879/a303656/pull/213)

原十六正项中的其余九项
\[
1,4,8,9,10,13,16,20,25
\]
在这条曲线上**都不存在一对固定的有理函数坐标**，即使允许任意次数和分母。此结论也排除了用同一对有理函数覆盖受保护进程的任意无限子集。单个受保护指数上的整数表示仍待判定。

### 坐标与障碍

令 \(Z=2yw,\ U=w^2,\ t=500Z^4+180Z^2\)。六个继承项的坐标只用 \(Z\)，因此更换 Pell 系数后仍是原来的整数恒等式。

| 偏移 | 一对坐标 |
|---:|---|
| 0 | \(20Z^2-6Z,\ 10Z^2+12Z\) |
| 5 | \(20Z^2-4Z+2,\ 10Z^2+8Z+1\) |
| 17 | \(20Z^2+4,\ 10Z^2+1\) |
| 18 | \(20Z^2+3,\ 10Z^2+3\) |
| 26 | \(20Z^2+5,\ 10Z^2-1\) |
| 29 | \(20Z^2+2,\ 10Z^2+5\) |

对余下九项，把 \(y^2-Dw^2=1\) 写成
\[
y=\frac{1+Ds^2}{1-Ds^2},\qquad w=\frac{2s}{1-Ds^2}.
\]
逐项找到 \(p\equiv3\bmod4\) 和一个整数类 \(s\bmod p^2\)，使 \(v_p(t(s)+a)=1\)。这个类有无穷多个整数 \(s\)。若有固定有理函数坐标，可以取一个避开全部有限极点的 \(s\) 来特化。然而任意两个有理数的平方和若非零，在 \(p\equiv3\bmod4\) 处的赋值必为偶数。矛盾。若有理公式只声称在无穷多个受保护 Pell 点成立，清分母后得到的单变量多项式仍会有无穷多个零点，因此也必须是恒等式。

### 最短标准库复验



Replay both sides on the same family: `python3 -I -S -B verify_negative.py && python3 -I -S -B verify.py`. The nine excluded offsets concern fixed rational identities, not possible isolated protected integers.
```

**pass1**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "protected alternative Pell positives",
 "headline": "The alternative protected Pell curve realizes seven specified positive shifts and all 47 negatives, and excludes fixed rational formulas for the other nine shifts.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  213,
  1231,
  1249
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "proved required positives",
   "value": "7"
  },
  {
   "name": "certified negative gates",
   "value": "47"
  },
  {
   "name": "remaining fixed-formula offsets",
   "value": "1,4,8,9,10,13,16,20,25"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The complete fixed-formula classification on this protected curve both fixes its positive coverage and bounds its use. The earlier gate constructions supply the protected progression.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r12_pell2_seven_rational_positives/README.md",
   "quote": "同一条 \\(D=2396217167350200\\) 替代曲线现在有 **7 个指定正项和全部 47 条原负门**。从 #213 直接继承的六项是 \\(0,5,17,18,26,29\\)，加上本曲线已有的 \\(+2\\)。我也重跑了旧负门证书，\\(e=73\\) 仍满足 \\(2t+73\\equiv17108403\\pmod{4259^2}\\)。[原 #213](https://github.com/Samsen879/a303656/pull/213)"
  },
  {
   "line": 7,
   "path": "analysis/r12_pell2_seven_rational_positives/README.md",
   "quote": "1,4,8,9,10,13,16,20,25"
  },
  {
   "line": 9,
   "path": "analysis/r12_pell2_seven_rational_positives/README.md",
   "quote": "在这条曲线上**都不存在一对固定的有理函数坐标**，即使允许任意次数和分母。此结论也排除了用同一对有理函数覆盖受保护进程的任意无限子集。单个受保护指数上的整数表示仍待判定。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "PELL_JR",
 "route_proposal": null,
 "subroute": "47-protected Pell rational formula classification",
 "headline": "One 47-protected Pell curve supports seven fixed rational-formula positive shifts, and each of the remaining nine candidates is excluded even on an infinite subset.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  213
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "curve parameter",
   "value": "2396217167350200"
  },
  {
   "name": "positive count",
   "value": "7"
  },
  {
   "name": "preserved negative gates",
   "value": "47"
  },
  {
   "name": "excluded formula offsets",
   "value": "1,4,8,9,10,13,16,20,25"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The positive and negative results give a complete formula classification on this curve. Exclusion of a fixed identity does not settle isolated integer values.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r12_pell2_seven_rational_positives/README.md",
   "quote": "同一条 \\(D=2396217167350200\\) 替代曲线现在有 **7 个指定正项和全部 47 条原负门**。"
  },
  {
   "line": 7,
   "path": "analysis/r12_pell2_seven_rational_positives/README.md",
   "quote": "1,4,8,9,10,13,16,20,25"
  },
  {
   "line": 9,
   "path": "analysis/r12_pell2_seven_rational_positives/README.md",
   "quote": "在这条曲线上**都不存在一对固定的有理函数坐标**，即使允许任意次数和分母。此结论也排除了用同一对有理函数覆盖受保护进程的任意无限子集。单个受保护指数上的整数表示仍待判定。"
  }
 ]
}
```

## PR #1400: [H91] Exact square-direction lattice for the literal +25 target
https://github.com/Samsen879/a303656/pull/1400 | head 97e535952ed0 | created 2026-11-30 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/h91-pell250-square-direction-plane/README.md`

```text
# Exact integer square-direction plane for the literal H91 +25 target

**原 #213 的 \(+25\) 可等价改写为一个显式整数格中的平方问题。** 新格同时覆盖此前未处理的较大联合平方类 \(D\)，并给出无需分解目标的坐标回收。对冻结族上的任何本原平方方向，格范数首项的平方自由核与 \(10\) 互素，所以它无法与原 Pell 域 \(\mathbb Q(\sqrt{10})\) 对齐。若首项本身是平方，还得到全高度下界和一个精确除数判据。

原九正和 47 个负式已重跑，\(e=73\) 仍为 \(4259\cdot4017\bmod4259^2\)。尚无冻结目标上的第十个正项。

### 从三平方平面回收整数坐标

沿用 \(m=R+Mk\)、\(Z=w_{2m}\)。令 \(W=(t+25)/5\)。有一个固定小坐标的三平方锚：
\[
W=100Z^4+36Z^2+5=(10Z^2+1)^2+(4Z)^2+2^2.
\]
记 \(v=(10Z^2+1,4Z,2)\)。它的整数正交平面恰由
\[
u=(2b,\ a-5Zb,\ -2Za-b),\qquad a,b\in\mathbb Z
\]
给出。因此
\[
Q_Z(a,b)=\|u\|^2
=(4a^2+25b^2)Z^2-6abZ+a^2+5b^2.
\]

**精确等价：** \(t+25\) 是整数两平方和，当且仅当存在本原非零 \((a,b)\) 使 \(Q_Z(a,b)\) 为平方。首先，乘除范数 \(5\) 的高斯素元连接 \(W\) 与 \(t+25\)。若 \(W\) 有两平方坐标，有理反射可将 \(v\) 送入坐标平面。逆像中的单位法向量清分母后就是一个平方方向。反过来，若 \(\|u\|=H\)，沿 \(u-He_3\) 反射 \(v\)，会给出一个有理平面坐标对。

最后一步可以**不分解分母**。设约去三元公因子后，有理坐标为 \((x/d,y/d)\)，于是 \(x^2+y^2=Wd^2\)、\(\gcd(x,y,d)=1\)。任何 \(p\mid d\) 都必须是分裂奇素数，且 \(x+iy\) 只采用其一个高斯方向。因此
\[
N\gcd_{\mathbb Z[i]}(x+iy,d^2)=d^2.
\]
精确除去这个高斯 gcd 就得到 \(W\) 的整数坐标，再乘 \(2+i\) 即得 \(t+25\) 的坐标。

### 首项的全进程限制

令 \(L=4a^2+25b^2,\ C=a^2+5b^2\)，并取本原 \((a,b)\)。

- 冻结族有 \(4\mid Z\)。由 \(Q_Z\bmod8\) 可知，若 \(b\) 奇，则 \(a\equiv2\bmod4\)，从而 \(L\) 奇。若 \(b\) 偶，则 \(4\mid b\)、\(a\) 奇，从而 \(L\equiv4\bmod16\)。所以 \(v_2(L)\) 为偶数。
- 冻结族有 \(Z\equiv3\bmod5\)。若 \(5\nmid a\)，则 \(5\nmid L\)。若 \(a=5c\)，则 \(b\) 是模 \(5\) 单位，且
  \[
  Q_Z/5\equiv b^2+2cb\bmod5.
  \]
  平方条件强制 \(c/b\equiv2\bmod5\)，故 \(L/25=4c^2+b^2\) 为模 \(5\) 单位。于是 \(v_5(L)=2\)。

此外，任何整除 \(L\) 
```

**pass1**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "original +25 square-direction lattice",
 "headline": "An integer square-direction lattice characterizes original +25 witnesses, recovers Gaussian coordinates and forces the leading squareclass away from the Pell field.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  213
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The all-squareclass equivalence and coordinate recovery underpin later height and local determinant results. No square direction on the frozen orbit is exhibited.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/h91-pell250-square-direction-plane/README.md",
   "quote": "**原 #213 的 \\(+25\\) 可等价改写为一个显式整数格中的平方问题。** 新格同时覆盖此前未处理的较大联合平方类 \\(D\\)，并给出无需分解目标的坐标回收。对冻结族上的任何本原平方方向，格范数首项的平方自由核与 \\(10\\) 互素，所以它无法与原 Pell 域 \\(\\mathbb Q(\\sqrt{10})\\) 对齐。若首项本身是平方，还得到全高度下界和一个精确除数判据。"
  },
  {
   "line": 9,
   "path": "analysis/h91-pell250-square-direction-plane/README.md",
   "quote": "沿用 \\(m=R+Mk\\)、\\(Z=w_{2m}\\)。令 \\(W=(t+25)/5\\)。有一个固定小坐标的三平方锚："
  }
 ]
}
```

**pass2**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "literal plus-25 square directions",
 "headline": "The protected plus-25 target reduces exactly to an integer-lattice square condition with factorization-free coordinate recovery and a leading squareclass restriction.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  213
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "earlier negative conditions",
   "value": "47"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The reduction reaches beyond earlier bounded direction classes; a tenth native positive is open.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/h91-pell250-square-direction-plane/README.md",
   "quote": "**原 #213 的 \\(+25\\) 可等价改写为一个显式整数格中的平方问题。** 新格同时覆盖此前未处理的较大联合平方类 \\(D\\)，并给出无需分解目标的坐标回收。对冻结族上的任何本原平方方向，格范数首项的平方自由核与 \\(10\\) 互素，所以它无法与原 Pell 域 \\(\\mathbb Q(\\sqrt{10})\\) 对齐。若首项本身是平方，还得到全高度下界和一个精确除数判据。"
  },
  {
   "line": 11,
   "path": "analysis/h91-pell250-square-direction-plane/README.md",
   "quote": "W=100Z^4+36Z^2+5=(10Z^2+1)^2+(4Z)^2+2^2."
  },
  {
   "line": 15,
   "path": "analysis/h91-pell250-square-direction-plane/README.md",
   "quote": "u=(2b,\\ a-5Zb,\\ -2Za-b),\\qquad a,b\\in\\mathbb Z"
  }
 ]
}
```

## PR #1422: [Boolean] Genuine prime plus P3 via moving CRT residue/conductor averaging
https://github.com/Samsen879/a303656/pull/1422 | head 8247f3b26f73 | created 2026-11-30 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/boole-native-bilinear-p3-lower-bound/README.md`

```text
# True prime plus P3 via actual moving complementary-conductor averaging

**按 \(M=168Aq\,\ell d\) 重组，再对实际移动的 \(R=Sr_1\) 作全余类均方，可以无条件越过 #1417 的单纤维障碍。** 在 #1402 的完整原生盒上，额外筛除数水平可取 \(D=X^\kappa\)，任意固定 \(\kappa<.481\)。取 \(\kappa=.470\)，原窗口和原权 \(2\log q/\log X\) 下的「真素数 \(r_2\) 加 \(\Omega(p)\le3\)」计数为 \(\asymp X\log X\)。素因子按重数计。此结果属于 #1402 的放宽计数，原双真素数扇区、Boolean 协方差和例外率仍开放。 [#1402 原盒与参考量](https://github.com/Samsen879/a303656/pull/1402/files) · [#1417 单纤维障碍](https://github.com/Samsen879/a303656/pull/1417/files)

### 1. 实际 CRT 地址与双线性预算

固定一对原生标签 \(s,t\)，令 \(h=(s-t)/9\ne0\)、\(C=Aq\)，保留干净门 \((C,R)=(CR,h)=1\)。将单标记项的额外除数写成 \(e=\ell d\)，普通下筛则直接用 \(e=d\)。原方程和实际端点为
\[
Rr_2-Cp=h,\qquad
\frac{X-t}{9R}<r_2\le\frac{2X-t}{9R}.
\]
原低模地址 \(p_*\bmod168\) 是单位。若 \((e,168R)>1\)，干净门与低模地址排除 \(e\mid p\)。其余情形取 \(P_e\equiv p_*\pmod{168}\)、\(P_e\equiv0\pmod e\)，则原素数进程恰为
\[
M=168Ce,\qquad a\equiv(h+CP_e)R^{-1}\pmod M.
\]
若 \((a,M)>1\)，窗内无命中，因为 \(r_2>M\) 在下述整个应用范围成立。对约化地址，关键是
\[
Ra\equiv h\pmod{Ce}.
\tag{1}
\]
因此，在任意 \(R\asymp Z\) 的二进箱中，**同一个 \(M,a\) 至多读到 \(O(1+Z/M)\) 个实际 \(R\)**。这对同一 \(M\) 下所有 \(A,q,\ell,d\) 分解同时成立，因为投影模数总是 \(Ce=M/168\)。每个 \(R\) 的 \(Sr_1\) 分解唯一，\(S\) 只含分裂素因子。无需估计这些 \(R\) 在进程中的均匀性。 [#1398 原低模地址](https://github.com/Samsen879/a303656/pull/1398/files)

令 \(T\asymp X/Z\) 并取足够大的常数，使实际素数窗含于 \([1,T]\)。设
\[
E_M(a)=\max_{v\le T}\left|\vartheta(v;M,a)-\frac{v}{\varphi(M)}\right|.
\]
同一 \(M\) 的全部 \(C,e\) 分解及标记选择至多贡献 \(\tau(M)^{O(1)}\) 条，允许原筛系数和权随纤维变化。先按 \(M,R\) 取所有相容地址中的最大误差，再作 Cauchy–Schwarz。由 (1)，在 \(M\
```

**pass1**
```json
{
 "route": "BOOLEAN_SIEVE",
 "route_proposal": null,
 "subroute": "moving conductor prime plus P3",
 "headline": "A moving complementary-conductor mean square extends the usable divisor level and yields a main-order native count of one true prime plus a three-almost-prime.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  1398,
  1402,
  1405
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "strict divisor level ceiling",
   "value": ".481"
  },
  {
   "name": "P3 divisor level",
   "value": ".470"
  },
  {
   "name": "maximum number of factors",
   "value": "3"
  },
  {
   "name": "Richert penalty",
   "value": "38/53"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Best proved relaxed count on the same original box. Its moving-conductor remainder also underlies the later P2 work.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/boole-native-bilinear-p3-lower-bound/README.md",
   "quote": "无条件越过 #1417 的单纤维障碍。"
  },
  {
   "line": 56,
   "path": "analysis/boole-native-bilinear-p3-lower-bound/README.md",
   "quote": "保留 #1405 的单标记权形式"
  },
  {
   "line": 60,
   "path": "analysis/boole-native-bilinear-p3-lower-bound/README.md",
   "quote": "这两项都在新余项预算内。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "BOOLEAN_SIEVE",
 "route_proposal": null,
 "subroute": "moving-conductor prime-plus-P3 bound",
 "headline": "A joint CRT mean-square estimate gives a true prime and almost-prime count of order X log X in the original relaxed native box at the stated sieve level.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1398,
  1402,
  1405
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "strict level ceiling",
   "value": ".481"
  },
  {
   "name": "chosen level",
   "value": ".470"
  },
  {
   "name": "maximum prime factors with multiplicity",
   "value": "3"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "#1417 is the comparison single-fiber barrier. The advance uses moving-conductor averaging for the relaxed prime-plus-P3 count.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/boole-native-bilinear-p3-lower-bound/README.md",
   "quote": "取 \\(\\kappa=.470\\)，原窗口和原权 \\(2\\log q/\\log X\\) 下的「真素数 \\(r_2\\) 加 \\(\\Omega(p)\\le3\\)」计数为 \\(\\asymp"
  },
  {
   "line": 21,
   "path": "analysis/boole-native-bilinear-p3-lower-bound/README.md",
   "quote": "因此，在任意 \\(R\\asymp Z\\) 的二进箱中，**同一个 \\(M,a\\) 至多读到 \\(O(1+Z/M)\\) 个实际 \\(R\\)**。"
  },
  {
   "line": 76,
   "path": "analysis/boole-native-bilinear-p3-lower-bound/README.md",
   "quote": "Run `python3 -I -B verify.py` for exact constants and native CRT endpoint controls. This is a relaxed prime-plus-P3 lower bound, not a true prime-pair bound."
  }
 ]
}
```

## PR #1484: Use already-paid 379 and a uniform capacity gate to improve all 216 integer slices
https://github.com/Samsen879/a303656/pull/1484 | head 07fae0785f49 | created 2026-11-30 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/a303656-zero-event-paid-seven-marker-capacity/README.md`

```text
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

**反控是单独前移 2971。** 同一个种子和相位，固定 \(u=0,\ v\equiv0\bmod105\)。11 个提升 \(v=105j\) 在 2971 和 23 都分别读到 11 个不同值。前两个提升在 2971 读到 \(155,1015\)，在 23 读到 \(21,11\)。若把 2971 提到 23 之前并揭示目标 155，就会删去 23 的一个私人值。在这个真实纤维中，23 的一个剩余读值质量变成 \(1/10\)，原 \(1/11\) 的逐纤维界无法原样搬用。这个反
```

Claim-marker lines:
```text
analysis/a303656-zero-event-paid-seven-marker-capacity/README.md:7: | \(X<n\le 2X\) 全窗 | **224.448233498001 ppm** |
analysis/a303656-zero-event-paid-seven-marker-capacity/README.md:8: | 任一固定模 216 切片 | **227.140728090878 ppm** |
analysis/a303656-zero-event-paid-seven-marker-capacity/README.md:10: 这是对冻结 #1464 基线的统一扣量，约 **0.435526792293 ppm**。最坏切片仍是 35、143。只使用 \(D=0\) 的七行证书，整数转移沿用固定的 #208/#212 输入。没有有限 \(X_0\)。[冻结 #1464 基线](https://github.com/Samsen879/a303656/pull/1464) · [实际整数转移与因子证书 #238](https://github.com/Samsen879/a303656/pull/23
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "paid 379 seven-marker transfer and K7",
 "headline": "An independently movable exponent digit permits row 379 to be paid once, establishing the reusable seven-row tail factor and a uniform all-slice improvement.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  166,
  208,
  212,
  238,
  367,
  1174,
  1464,
  1482
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "overall upper bound",
   "unit": "ppm",
   "value": "224.448233498001"
  },
  {
   "name": "fixed-slice upper bound",
   "unit": "ppm",
   "value": "227.140728090878"
  },
  {
   "name": "paid row factor",
   "value": "143829/143641"
  },
  {
   "name": "uniform variance-envelope increment",
   "value": "926977884/10^{12}"
  },
  {
   "name": "phases",
   "value": "36"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The paid-379 K7 factor is load-bearing for the later projection chain. #1482 supplies the prior paid-271 argument; #1464 supplies the earlier aggregate only. The 2971 countercontrol preserves the scope.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/a303656-zero-event-paid-seven-marker-capacity/README.md",
   "quote": "它跨过的九个惯性行都不读取"
  },
  {
   "line": 22,
   "path": "analysis/a303656-zero-event-paid-seven-marker-capacity/README.md",
   "quote": "K_7=K_6\\,\\frac{143641}{143829}"
  },
  {
   "line": 7,
   "path": "analysis/a303656-zero-event-paid-seven-marker-capacity/README.md",
   "quote": "224.448233498001 ppm"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "seven-marker uniform capacity ppm",
 "headline": "A compatible movement of already paid rows and a uniform phase capacity bound sharpen the actual asymptotic exception cap on all 216 slices.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  208,
  212,
  1464
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "overall exceptional limsup",
   "value": "224.448233498001 ppm"
  },
  {
   "name": "fixed-slice exceptional limsup",
   "value": "227.140728090878 ppm"
  },
  {
   "name": "uniform phase bounds",
   "value": "36"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "This tightens the #1464 numeric cap using its frozen winners, with no double use of #1482 and no finite threshold.",
 "evidence": [
  {
   "line": 7,
   "path": "analysis/a303656-zero-event-paid-seven-marker-capacity/README.md",
   "quote": "| \\(X<n\\le 2X\\) 全窗 | **224.448233498001 ppm** |"
  },
  {
   "line": 8,
   "path": "analysis/a303656-zero-event-paid-seven-marker-capacity/README.md",
   "quote": "| 任一固定模 216 切片 | **227.140728090878 ppm** |"
  }
 ]
}
```

## PR #1491: Sharpen every actual seven-marker winner type with correlated two-row capacity
https://github.com/Samsen879/a303656/pull/1491 | head 8fc36471b3d8 | created 2026-11-30 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/a303656-zero-event-paid-seven-two-row-capacity/README.md`

```text
# Two-row actual-label capacity bounds for the seven-marker global certificate

**两行联合容量把实际整数无表示比例上极限降至 224.241204457099 ppm。** 任一固定模 216 切片的上界降至 **226.929032918468 ppm**，最坏格仍为 **23、131**。相对于上一轮，分别下降约 **0.001404 ppm** 和 **0.001427 ppm**。全部 **4,232** 个实际赢家类型的向上舍入分数都严格下降。

只重算了 36 个相位的两行阶盒和这 4,232 个类型的容量界。旧单行方法在同一压缩直方图上逐整数复现。七行面板、\(K_7\)、冻结赢家和实际整数转移沿用原证书。[冻结选择器 #367](https://github.com/Samsen879/a303656/pull/367/files) · [整数转移 #238](https://github.com/Samsen879/a303656/pull/238/files)

### 两行约束

对任意两行 \(i,j\)，令 \(h_{ij}(a,b)\) 是**同一对 Haar 指数**产生联合标签 \((a,b)\) 的先验容量。在两轴分别取实际乘法阶的最小公倍数，直接构造这个联合分布。给定冻结种子和赢家相位，若活质量为 \(\rho=k/1575\)，则联合后验满足
\[
\rho\,w_{ij}(a,b)\le h_{ij}(a,b).
\]
将联合容量降序填满 \(\rho\)，再归一化，得到碰撞能量上界 \(e_{ij}\ge\sum_{a,b}w_{ij}(a,b)^2\)。

对任一非空行集 \(S\)，两份独立抽取的**完整后验指数**在 \(S\) 上同时撞标签的概率，至多是
\[
\min\bigl(\{e_i:i\in S\}\ \cup\
          \{e_{ij}:i,j\in S,\ i<j\}\bigr).
\]
因为 \(S\) 上同时撞标签蕴含每一个所列的单行和两行事件。二阶矩展开中，这些概率的系数均为正，可以逐项替换。七行只需 21 张联合容量表和 127 个非空子集。实现将各能量向上舍入至 \(10^{-18}\)，再与原单行方差上界取较小值。支持下界 \(\ell\) 沿用原单行原子界。

### 原生正反控

取种子 `566731091`、赢家相位 `(0,5)`，在 \(315\times35\) 盒上直接计数 43、127 两行，得到 `9387` 个带重数活标签。

| 量 | 精确值 |
|---|---:|
| 43 的真实后验碰撞能量 | \(84295/3263547\) |
| 127 的真实后验碰撞能量 | \(262319/29371923\) |
| 43、127 的真实联合后验碰撞能量 | \(23641/9790641\) |
| 联合容量给出的上界 | \(250769/88115769\) |

正控是联合容量界严格低于两条旧单行容量能量界。负控是**真实联合碰撞严格大于两个真实边际碰撞的乘积**。同一种子的七行方差上界乘 \(10^{18}\) 向上取整，从 `392539760464490` 降至 `386413895743302`。

### 复验

以下覆盖层使用上一轮的 `phase379.py`。它复用该脚本中已锁定 SHA-256 的 `replay.py` 
```

Claim-marker lines:
```text
analysis/a303656-zero-event-paid-seven-two-row-capacity/README.md:3: **两行联合容量把实际整数无表示比例上极限降至 224.241204457099 ppm。** 任一固定模 216 切片的上界降至 **226.929032918468 ppm**，最坏格仍为 **23、131**。相对于上一轮，分别下降约 **0.001404 ppm** 和 **0.001427 ppm**。全部 **4,232** 个实际赢家类型的向上舍入分数都严格下降。
analysis/a303656-zero-event-paid-seven-two-row-capacity/README.md:54: Use pinned [`phase379.py`](https://github.com/Samsen879/a303656/blob/52a45c62a70c9ea889cac0c9e3dbee2237d4671d/analysis/a303656-zero-event-paid-seven-actual-phase-winner/phase379.py) and immutable `replay.py` from #367. Root complete replay 
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "seven-marker pair capacity",
 "headline": "True pair-order capacity tables tighten every frozen winner type, establish the two-row variance baseline and improve both asymptotic caps.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  208,
  212,
  367,
  1488
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "overall upper bound",
   "unit": "ppm",
   "value": "224.241204457099"
  },
  {
   "name": "fixed-slice upper bound",
   "unit": "ppm",
   "value": "226.929032918468"
  },
  {
   "name": "strict winner types",
   "value": "4,232"
  },
  {
   "name": "joint capacity tables",
   "value": "21"
  },
  {
   "name": "nonempty row subsets",
   "value": "127"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The pair-capacity argument and pinned driver remain load-bearing in #1529. #1488 provides the frozen selector and the exact minimum live count.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/a303656-zero-event-paid-seven-two-row-capacity/README.md",
   "quote": "224.241204457099 ppm"
  },
  {
   "line": 3,
   "path": "analysis/a303656-zero-event-paid-seven-two-row-capacity/README.md",
   "quote": "226.929032918468 ppm"
  },
  {
   "line": 13,
   "path": "analysis/a303656-zero-event-paid-seven-two-row-capacity/README.md",
   "quote": "再归一化，得到碰撞能量上界"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "ppm seven-marker joint capacities",
 "headline": "Correlation-aware pair capacities improve all 4232 winner types and give a genuine integer exception limsup of 224.241204457099 ppm.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  238,
  367,
  1488
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "overall ceiling",
   "unit": "ppm",
   "value": "224.241204457099"
  },
  {
   "name": "per-slice ceiling",
   "unit": "ppm",
   "value": "226.929032918468"
  },
  {
   "name": "winner types",
   "value": "4,232"
  },
  {
   "name": "worst classes",
   "value": "23、131"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The direct global score replaces earlier overlays as scores. The workflow reuses phase379.py and earlier transfer/certificate inputs, so recomputation alone is not basis to supersede the dependency.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/a303656-zero-event-paid-seven-two-row-capacity/README.md",
   "quote": "**两行联合容量把实际整数无表示比例上极限降至 224.241204457099 ppm。** 任一固定模 216 切片的上界降至 **226.929032918468 ppm**，最坏格仍为 **23、131**。相对于上一轮，分别下降约 **0.001404 ppm** 和 **0.001427 ppm**。全部 **4,232** 个实际赢家类型的向上舍入分数都严格下降。"
  },
  {
   "line": 5,
   "path": "analysis/a303656-zero-event-paid-seven-two-row-capacity/README.md",
   "quote": "只重算了 36 个相位的两行阶盒和这 4,232 个类型的容量界。旧单行方法在同一压缩直方图上逐整数复现。七行面板、\\(K_7\\)、冻结赢家和实际整数转移沿用原证书。[冻结选择器 #367](https://github.com/Samsen879/a303656/pull/367/files) · [整数转移 #238](https://github.com/Samsen879/a303656/pull/238/files)"
  },
  {
   "line": 54,
   "path": "analysis/a303656-zero-event-paid-seven-two-row-capacity/README.md",
   "quote": "Root complete replay exited 0; the direct global score replaces rather than combines with earlier overlays."
  }
 ]
}
```

## PR #1548: Make the actual Gaussian shift and raw second moment bounds fully explicit
https://github.com/Samsen879/a303656/pull/1548 | head 635fd6d6e473 | created 2026-11-30 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/actual-gaussian-shift-effective-raw-moment/README.md`

```text
**真实 Gaussian 原始二阶矩的 \(\eta_{\rm raw}\) 可以显式给出。** 不必从 Chamizo 2022 的 \(X^{3/4}\) 证明中提取一个数值乘数。改用紧支撑的双曲球卷积，可以用较弱的 \(X^{31/32}\) 幂节省换取全程显式的常数。这个版本仍使用真 Gaussian 重数、原标签重数和实际窗口的两个端点。

下面的常数刻意取宽。它们没有实用的计算尺度。本轮给出的是 **原始二阶矩的有效上误差**，没有认证一个数值 \(X_0\)，也没有更新渐近上界。

### 1. Chamizo 常数追踪

| 文献步骤 | 进入 #197 的未指定量 | 本轮处理 |
|---|---|---|
| Proposition 2.2、式 (2.1) | 锐球的平滑宽度误差和球变换包络常数，证明回溯到 1999 年论文 §2 | 直接构造上下卷积核，并显式估计变换 |
| Lemma 3.1、式 (3.3)–(3.5) | 局部谱质量、加 Hecke 热核及行列式点计数的常数 | 只用未加 Hecke 的正热核质量，并用显式 Satake 界控制 Hecke 值 |
| Lemma 3.3 | 常数谱误差、高频 Eisenstein 二阶积分及低频紧区间的界 | 常数谱由卷积质量精确给出；其余离散谱和连续谱一起由正热核质量控制 |
| Propositions 3.4、3.5 与末尾二进递推 | 分段优化和拼接后仍没有报出统一乘数 | 用同一个宽度 \(Y^{-1/16}\) 覆盖整个 \(0\le x\le Y,\ 1\le m\le Y\)，二进递推用几何级数结算 |

原证明的四段指数可以解释 #197 的幂节省，但不能单凭文献所写的 \(\ll\) 恢复一个数值乘数。本轮保留的谱输入是精确前迹公式、显式双曲热核以及 Kim–Sarnak 的 Satake 和无穷处参数界。Theorem 1.4 的进一步优化不进入这里的证明。[Chamizo 2022](https://link.springer.com/article/10.1007/s00009-021-01959-3) · [Chamizo 1999](https://doi.org/10.2969/jmsj/05110237) · [Kim–Sarnak，附录 2，命题 2](https://doi.org/10.1090/S0894-0347-02-00410-1)

### 2. 显式移位估计

令 \(r(n)\) 为有符号有序两平方数，\(r(0)=1\)。取
\[
D=1024^{\,2^{257}},\qquad
S(x,m)=\sum_{0\le n\le x}r(n)r(n+m).
\]
对于实数 \(Y\ge1,\ 0\le x\le Y\) 及整数 \(1\le m\le Y\)，得到
\[
\boxed{\left|S(x,m)-\kappa(m)x\right|
       \le 10^{28}D\,Y^{31/32}},
\qquad
\kappa(2^k u)=\frac{8|2^{k+1}-3|}{2^k}\sigma_{-1}(u)
\quad(u\text{ 奇}).
\]

**几何归一化。** 四个坐标 \((a,b,c,d)\) 对应矩阵
\[
\begin{pmatrix}a+c&b+d\\d-b&a-c\end{pmatrix}.
\]
行列式为 \(m=a^2+b^2-c^2-d^2\)，在 \(i\)
```

Claim-marker lines:
```text
analysis/actual-gaussian-shift-effective-raw-moment/README.md:9: | Proposition 2.2、式 (2.1) | 锐球的平滑宽度误差和球变换包络常数，证明回溯到 1999 年论文 §2 | 直接构造上下卷积核，并显式估计变换 |
analysis/actual-gaussian-shift-effective-raw-moment/README.md:10: | Lemma 3.1、式 (3.3)–(3.5) | 局部谱质量、加 Hecke 热核及行列式点计数的常数 | 只用未加 Hecke 的正热核质量，并用显式 Satake 界控制 Hecke 值 |
analysis/actual-gaussian-shift-effective-raw-moment/README.md:11: | Lemma 3.3 | 常数谱误差、高频 Eisenstein 二阶积分及低频紧区间的界 | 常数谱由卷积质量精确给出；其余离散谱和连续谱一起由正热核质量控制 |
analysis/actual-gaussian-shift-effective-raw-moment/README.md:14: 原证明的四段指数可以解释 #197 的幂节省，但不能单凭文献所写的 \(\ll\) 恢复一个数值乘数。本轮保留的谱输入是精确前迹公式、显式双曲热核以及 Kim–Sarnak 的 Satake 和无穷处参数界。Theorem 1.4 的进一步优化不进入这里的证明。[Chamizo 2022](https://link.springer.com/article/10.1007/s00009-021-01959-3) · [Chamizo 1999](https://doi.org
analysis/actual-gaussian-shift-effective-raw-moment/proof-audit.md:19: For each \(ad=m\) with \(m\) odd, the Hermite upper entry has one even representative in every residue class modulo odd \(d\). These Hermite matrices lie in the identity class mod 2. If a matrix and its chosen Hermite form both reduce to th
analysis/actual-gaussian-shift-effective-raw-moment/proof-audit.md:49: The original #367, #356, #693 and #765–774 priority scopes are preserved. The #1529 asymptotic caps are **224.202027299178 ppm** overall and **226.886965867679 ppm** in each fixed mod-216 class. This receipt was independently produced befor
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "effective actual raw Gaussian moment",
 "headline": "An explicit uniform Gaussian shift error and divisor budgets supply the effective actual raw second-moment input needed by the finite-window transfer.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  197,
  376
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "divisor constant",
   "value": "1024^{\\,2^{257}}"
  },
  {
   "name": "uniform shift error",
   "value": "10^{28}D\\,Y^{31/32}"
  },
  {
   "name": "raw shift error term",
   "value": "10^{30}D X^{-1/32}"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The bundled Wave 115 proof audit supplies the dyadic, spectral regularity and divisor details. This is the analytic input left open in #1534; a concrete representation cutoff remains separate.",
 "evidence": [
  {
   "line": 26,
   "path": "analysis/actual-gaussian-shift-effective-raw-moment/README.md",
   "quote": "10^{28}D\\,Y^{31/32}"
  },
  {
   "line": 69,
   "path": "analysis/actual-gaussian-shift-effective-raw-moment/README.md",
   "quote": "10^{30}D X^{-1/32}"
  },
  {
   "line": 101,
   "path": "analysis/actual-gaussian-shift-effective-raw-moment/README.md",
   "quote": "This PR closes the effective raw-moment input"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "effective actual Gaussian raw moment",
 "headline": "Explicit hyperbolic smoothing bounds the Gaussian shift error and supplies a numerical raw second-moment error on actual windows with the original label multiplicities.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  197,
  376,
  1534
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "explicit shift error",
   "value": "10^{28}D Y^{31/32}"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "An effective ingredient for later onset work. The historical Wave 115 audit is in this PR and the proof supplies analytic scope; the executable replay is finite.",
 "evidence": [
  {
   "line": 56,
   "path": "analysis/actual-gaussian-shift-effective-raw-moment/README.md",
   "quote": "由此非恒定项至多 \\(10^{24}\\tau(m)Y^{1/2+7/64}\\delta^{-2}\\log(2Y)\\)，两侧常数谱与锐球主项的差至多 \\(144\\tau(m)Y\\delta\\)。使用 \\(\\tau(m)\\le Dm^{1/256}\\) 和 \\(\\log(2Y)\\le32Y^{1/16}\\) 后，每个原始球的总误差至多 \\(10^{26}D Y^{31/32}\\)。除数界可逐素数验证：\\(p\\ge2^{256}\\) 时 \\(j+1\\le p^{j/256}\\)，其余素数每个付至多 \\(1024^2\\)。最后按原精确二进递推，把原始球误差在 \\(Y/2^j\\) 上求几何和，即得到所报的 \\(10^{28}D Y^{31/32}\\)。这里保留了上下两侧，因此实际窗口相减和二进交替号都能使用。"
  },
  {
   "line": 63,
   "path": "analysis/actual-gaussian-shift-effective-raw-moment/README.md",
   "quote": "\\le \\frac L{\\pi^2}+\\eta_{\\rm raw}^*(X),"
  }
 ]
}
```

## PR #1550: Reduce the original Rank-7 norm gate to an exact degree-27 relative norm equation
https://github.com/Samsen879/a303656/pull/1550 | head c2f2ce3f426a | created 2026-11-30 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/rank7-equivalent-degree27-relative-norm-conic/README.md`

```text
**原 \(C\) 有一个精确等价的 27 次域范数方程。** 我在两个二进分量上构造了显式模 \(8\) 证书，并证明若取得域中的有理解，只需一次域范数和一次高斯 gcd 就能恢复原 \(C\) 的整数两平方坐标。这个归约未找到域中的全局点，也未找到奇赋值惯性素因子，所以 **\(C\) 仍为 UNKNOWN**。

### 从字面余因子得到等价判据

设
\[
A=3^{540}-3^{113}+7986363,\quad t=5^{10},\quad
G(Y)=Y^{27}-Y^{20}+A,\quad D=441\cdot39929.
\]
则 \(G(t)=DC\)。模 \(2\) 的因子次数为 \(8,19\)，模 \(5\) 为 \(10,17\)，非平凡因子次数不可能同时满足两组约束。因此 \(E=\mathbb Q(\beta)\)、\(G(\beta)=0\) 是 27 次域，且 \(E(i)/E\) 为二次扩张。精确判据是
\[
\boxed{\,C\text{ 是整数两平方和}
\quad\Longleftrightarrow\quad
\exists\,x,y\in E:\ x^2+y^2=t-\beta.\,}
\]

**原 26 次余因子在这里给出赋值隔离。** 字面复验得到 \(\gcd(G(t),G'(t))=1\)。因此对每个 \(p\mid DC\)，模 \(p\) 的已知线性因子 \(Y-t\) 与 26 次余因子互素。前者提升成唯一一个满足 \(v(t-\beta)>0\) 的次数一分量，其赋值恰为 \(v_p(DC)\)。其余分量上的 \(t-\beta\) 都是单位。

在奇素数处，加入 \(i\) 的局部扩张要么分裂，要么是非分歧二次扩张。单位均为范数，非分歧分量只要求赋值为偶数。于是对每个奇惯性 \(p\mid C\)，这个次数一分量**恰好读取** \(v_p(C)\) 的奇偶性。\(D=21^2(100^2+173^2)\) 的贡献已知为范数。

在 \(2\)，模 \(8\) 的显式多项式证书见下。因为 \(t-\beta\) 在两个分量中都是单位，每处分量至少有一个坐标是单位，故模 \(8\) 解可由 Hensel 提升。唯一实根 \(\beta\) 为负，实处也通过。现在对二次扩张 \(E(i)/E\) 应用 Hasse–Minkowski，得到所述等价。 [Hasse 关于任意代数数域上二次型的原文](https://doi.org/10.1515/crll.1924.153.113)

### 从域点恢复原坐标

若取得 \(x,y\in E\)，计算
\[
z=N_{E(i)/\mathbb Q(i)}(x+iy),\qquad N_{\mathbb Q(i)/\mathbb Q}(z)=DC.
\]
第一步是一个 27 次乘法矩阵的行列式。清分母得 \(Z=mz\in\mathbb Z[i]\)，并取
\[
d=21m(100+173i),\qquad h=\gcd_{\mathbb Z[i]}(Z,d).
\]
则
\[
\boxed{\quad Z\big/\bigl(h\,\overline{d/h}\bigr)\in\mathbb Z[i],
\qquad N\!\left(Z\big/\bigl(h\,\overline{d/h}\bigr)\right)=C.\quad}
\]
这里的共轭处理了取向不一致的情形。在任一分裂素数处，\(h\) 先取两侧赋值的交集。若 
```

Claim-marker lines:
```text
analysis/rank7-equivalent-degree27-relative-norm-conic/README.md:1: **原 \(C\) 有一个精确等价的 27 次域范数方程。** 我在两个二进分量上构造了显式模 \(8\) 证书，并证明若取得域中的有理解，只需一次域范数和一次高斯 gcd 就能恢复原 \(C\) 的整数两平方坐标。这个归约未找到域中的全局点，也未找到奇赋值惯性素因子，所以 **\(C\) 仍为 UNKNOWN**。
```

**pass1**
```json
{
 "route": "RANK7",
 "route_proposal": null,
 "subroute": "degree-27 relative norm equivalence",
 "headline": "The literal Gaussian norm question is equivalent to one relative norm equation in a degree-27 field, and a field point would recover the integer coordinates by norm and gcd.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "number-field degree",
   "value": "27"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Base equivalence and reduction used by #1552, #1557 and #1561. Neither a global field point nor an odd inert support witness is supplied.",
 "evidence": [
  {
   "line": 10,
   "path": "analysis/rank7-equivalent-degree27-relative-norm-conic/README.md",
   "quote": "则 \\(G(t)=DC\\)。模 \\(2\\) 的因子次数为 \\(8,19\\)，模 \\(5\\) 为 \\(10,17\\)，非平凡因子次数不可能同时满足两组约束。因此 \\(E=\\mathbb Q(\\beta)\\)、\\(G(\\beta)=0\\) 是 27 次域，且 \\(E(i)/E\\) 为二次扩张。精确判据是"
  },
  {
   "line": 12,
   "path": "analysis/rank7-equivalent-degree27-relative-norm-conic/README.md",
   "quote": "\\boxed{\\,C\\text{ 是整数两平方和}"
  },
  {
   "line": 21,
   "path": "analysis/rank7-equivalent-degree27-relative-norm-conic/README.md",
   "quote": "在 \\(2\\)，模 \\(8\\) 的显式多项式证书见下。因为 \\(t-\\beta\\) 在两个分量中都是单位，每处分量至少有一个坐标是单位，故模 \\(8\\) 解可由 Hensel 提升。唯一实根 \\(\\beta\\) 为负，实处也通过。现在对二次扩张 \\(E(i)/E\\) 应用 Hasse–Minkowski，得到所述等价。 [Hasse 关于任意代数数域上二次型的原文](https://doi.org/10.1515/crll.1924.153.113)"
  },
  {
   "line": 44,
   "path": "analysis/rank7-equivalent-degree27-relative-norm-conic/README.md",
   "quote": "复验通过。应用缺口现在是具体的域方程 \\(x^2+y^2=t-\\beta\\) 的一个全局有理点，或者原 \\(C\\) 的一个奇赋值惯性素因子。已验证的固定局部证书足以证明归约等价，但尚未填上这个缺口。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "RANK7",
 "route_proposal": null,
 "subroute": "degree-27 relative norm equivalence",
 "headline": "Representability of literal C is equivalent to a relative norm equation over a degree-27 field, with dyadic controls and Gaussian coordinate recovery from a field point.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "field degree",
   "value": "27"
  },
  {
   "name": "dyadic test modulus",
   "value": "8"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The reduction is complete. A global point or an odd inert obstruction has not been found.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/rank7-equivalent-degree27-relative-norm-conic/README.md",
   "quote": "**原 \\(C\\) 有一个精确等价的 27 次域范数方程。** 我在两个二进分量上构造了显式模 \\(8\\) 证书，并证明若取得域中的有理解，只需一次域范数和一次高斯 gcd 就能恢复原 \\(C\\) 的整数两平方坐标。这个归约未找到域中的全局点，也未找到奇赋值惯性素因子，所以 **\\(C\\) 仍为 UNKNOWN**。"
  },
  {
   "line": 23,
   "path": "analysis/rank7-equivalent-degree27-relative-norm-conic/README.md",
   "quote": "### 从域点恢复原坐标"
  }
 ]
}
```

## PR #1588: Prove fixed-trace screen indistinguishability for opposite norm outcomes
https://github.com/Samsen879/a303656/pull/1588 | head c8d13f87c616 | created 2026-11-30 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/rank7-fixed-trace-gate-indistinguishability/README.md`

```text
# Prove fixed-trace screen indistinguishability for opposite norm outcomes

**固定迹筛存在严格的判定边界。** 任意有限组固定二次范数一元与多项式指数迹比较，在同一个指定同余类中，都有无穷多个真两平方半素数和无穷多个真非两平方半素数，使所有非恒等比较的 gcd 都为 1。字面 rank‑7 \(C\) 仍为 **UNKNOWN**。

### 定理与证明

固定有限个无限阶范数一元 \(w_i\in\mathbb Q[s]/(s^2-d_i)\)，其中 \(d_i\ne0\)。对每个元固定有限组 \(f,g\in\mathbb Z[X]\)，检验
\[
\gcd\!\left(N,\operatorname{Re}(w_i^{f(N)})-\operatorname{Re}(w_i^{g(N)})\right).
\]
有理坐标在分母可逆时按模 \(N\) 计算。迹乘积树可以把任意有限批这样的差合成一次 gcd。省去 \(f\equiv g\) 或 \(f\equiv-g\) 的恒等比较，它们总返回 \(N\)。

设 \(4\mid L\)、\(\gcd(\rho,L)=1\)、\(\rho\equiv1\bmod4\)。对每个 \(\epsilon\in\{1,3\}\)，存在无穷多个 \(N=pq\equiv\rho\bmod L\)，其中 \(p,q\) 为不同素数、均为 \(\epsilon\bmod4\)，且上述每个非恒等比较都返回 1。

取不整除 \(2d_i\) 的好素数 \(r\)，排除坐标分母。模 \(r\) 的范数一群阶为 \(r-1\) 或 \(r+1\)。设 \(w_i\) 的阶为 \(o_{i,r}\)。两个幂的迹相等，当且仅当 \(o_{i,r}\) 整除其指数之差或之和。这来自
\[
z+z^{-1}-y-y^{-1}=\frac{(z-y)(z-y^{-1})}{z}.
\]
在分裂情形可在一个域分量检查，另一分量由范数一条件确定。对任何固定的 \(K\)，只有有限多个好素数 \(r\) 满足任一 \(o_{i,r}\le K\)，因为对每个 \(1\le j\le K\)，\(w_i^j-1\) 至少有一个非零有理坐标。

1. 选素数 \(\ell\ge5\)，使 \(\ell\equiv\epsilon\bmod4\)、\(\ell\nmid L\)，并避开所有非零多项式 \(f\pm g\) 在 \(\ell\) 和 \(-\ell\) 处的零点。
2. 选素数 \(p\equiv\rho\ell^{-1}\bmod L\)、\(p\equiv2\bmod\ell\)。排除有限多个例外，使各 \(o_{i,p}\) 都大于相应的全部 \(|(f\pm g)(\pm\ell)|\)，且 \((f\pm g)(\pm p)\ne0\)。
3. 选素数 \(q>p\)，使 \(q\equiv\ell\bmod\operatorname{lcm}(L,p-1,p+1)\)。此剩余类与模量互素。再排除有限多个例外，使各 \(o_{i,q}\) 都大于相应的全部 \(|(f\pm g)(\pm p)|\)。这些素数选择由互素算术级数中的 Dirichlet 定理保证。 [Dirichlet 原文英译](https://arxiv.org/abs/0808.1408)

对 \(N=pq\)，模 \(o_{i,p}\) 有 \(N\equi
```

Claim-marker lines:
```text
analysis/rank7-fixed-trace-gate-indistinguishability/README.md:3: **固定迹筛存在严格的判定边界。** 任意有限组固定二次范数一元与多项式指数迹比较，在同一个指定同余类中，都有无穷多个真两平方半素数和无穷多个真非两平方半素数，使所有非恒等比较的 gcd 都为 1。字面 rank‑7 \(C\) 仍为 **UNKNOWN**。
```

**pass1**
```json
{
 "route": "RANK7",
 "route_proposal": null,
 "subroute": "fixed trace screen barrier",
 "headline": "Any permitted fixed residue contains infinitely many semiprimes of opposite Gaussian norm status on which every nonidentity test in a fixed polynomial trace panel returns gcd one.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "A structural indistinguishability theorem for the fixed trace method. The stated family allows fixed polynomial exponents and does not cover adaptive screens.",
 "evidence": [
  {
   "line": 13,
   "path": "analysis/rank7-fixed-trace-gate-indistinguishability/README.md",
   "quote": "存在无穷多个 \\(N=pq\\equiv\\rho\\bmod L\\)"
  },
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "with every nonidentity comparison returning gcd 1"
  }
 ]
}
```

**pass2**
```json
{
 "route": "RANK7",
 "route_proposal": null,
 "subroute": "fixed trace screen indistinguishability",
 "headline": "Finite nonadaptive fixed-trace comparisons fail to distinguish infinitely many two-square norms from nonnorm semiprimes even inside one permitted residue class.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "This is a barrier to a fixed screen. Adaptive algorithms and literal C are outside the claim.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/rank7-fixed-trace-gate-indistinguishability/README.md",
   "quote": "**固定迹筛存在严格的判定边界。** 任意有限组固定二次范数一元与多项式指数迹比较，在同一个指定同余类中，都有无穷多个真两平方半素数和无穷多个真非两平方半素数，使所有非恒等比较的 gcd 都为 1。字面 rank‑7 \\(C\\) 仍为 **UNKNOWN**。"
  },
  {
   "line": 9,
   "path": "analysis/rank7-fixed-trace-gate-indistinguishability/README.md",
   "quote": "\\gcd\\!\\left(N,\\operatorname{Re}(w_i^{f(N)})-\\operatorname{Re}(w_i^{g(N)})\\right)."
  }
 ]
}
```

## PR #1607: Prove a finite compressed-proxy transfer and the native mod-7 energy floor
https://github.com/Samsen879/a303656/pull/1607 | head a55201f05515 | created 2026-11-30 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/compressed-actual-transfer-native-mod7-floor/README.md`

```text
# Prove a finite compressed-proxy transfer and the native mod-7 energy floor

**#1592 的同一有限窗证书可在 \(X\ge 2^{2^{1209}}\) 停机。** 这个下降来自独立重算停机算术，沿用冻结的原始二阶矩、遗漏能量和逐格分数。压缩轮廓也接入了实际整数转移，但在 71 和 179 两格上，仅保留模 \(7\) 的零／非零位会留下精确的 \(1/567\) 平方能量。这笔损失已经超过现有证书的余量，不能靠更精确的 Gaussian 混合项消掉。

### 有限窗转移与两格预算

沿用 \(V_X=(\pi M_X)^{-1}\sum_{c,d}r_2(n-3^c-5^d)\)，保留标签重数。固定模 \(216\) 的切片 \(r\)，设其中有 \(N_r>0\) 个整数，记 \(\gamma_r=X/(216N_r)\)。选一个包含参考轮廓所需坐标的模数 \(Q\)，写 \(H=H_Q\)。对压缩切片，取上一轮的 \(F=F_k\)，要求其使用的模数整除 \(Q\)。其余切片可取 \(F=H_Q\)。

写
\[
m_r=\mathbb E_{H,r}F^2,\qquad
o_r=\mathbb E_{H,r}(H-F)^2.
\]
精确投影关系给出 \(\mathbb E_{H,r}HF=m_r\)，故 \(\mathbb E_{H,r}H^2=m_r+o_r\)。这一关系同时计入**面板内删掉的交互**和**参考模数中没有读取的坐标**。设实际混合与实际代理二阶矩分别有证书
\[
\left|\mathbb E_{X,r}V_XF-\gamma_r m_r\right|\le e_r,\qquad
\left|\mathbb E_{X,r}F^2-\gamma_r m_r\right|\le d_r.
\]
压缩切片可直接使用上一轮的混合项和 CRT 二阶矩界，后者另加 \(|1-\gamma_r|m_r\)。

用按 \(X\) 归一化的原始矩预算 \(X^{-1}\sum_{X<n\le2X}V_X(n)^2\le\mathcal M+\eta\)，令 \(\mathcal E_Q=\mathcal M-216^{-1}\sum_r\mathbb E_{H,r}H^2\)。展开真实平方并按 \(N_r/X\) 加权，得到
\[
\frac1X\sum_{X<n\le2X}(V_X-F)^2
\le
R=\mathcal E_Q+\eta+\frac1{216}\sum_r o_r
       +\sum_r\frac{N_r}{X}(2e_r+d_r).
\]
这里没有把全窗原始矩硬套到单格。单格平方误差可取 \(D_r=(X/N_r)R\)，也可用另有证明的更小单格值。

若参考轮廓有冻结的线性低尾包络 \(\mathbb P_{H,r}(H\le v)\le\mathcal B_r+A_rv\)，则对任意 \(t,u>0\)，
\[
\boxed{\;
\mathbb P_{X,r}(V_X=0)
\le\mathcal B_r+\mathrm{TV}_{F,r}
+A_r(t+u)+\frac{D_r}{t^2}+\frac{o_r}{u^2}.
\;}
\]
在 \(V_X=0,\ F>t\) 上，实际平方至少为 \(t^2\)。对 \(F\le t\)，只把**代理事件本身**转到 Haar，再用 \(H\le t+u\) 或 \(|H
```

Claim-marker lines:
```text
analysis/compressed-actual-transfer-native-mod7-floor/README.md:56: =3(1/1134)^{1/3}>1/4000>226.89\ {\rm ppm}.
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "finite-window stopping refinement",
 "headline": "Exact stopping arithmetic lowers the threshold for the existing finite-window certificate. Separately, a one-bit mod-7 proxy incurs an unavoidable mean-square penalty in two native cells.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  380,
  1589,
  1592
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "improved stopping threshold",
   "value": "2^{2^{1209}}"
  },
  {
   "name": "within-bit energy floor",
   "value": "1/567"
  },
  {
   "name": "affected slices",
   "value": "71 和 179"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The candidate is the same-method quantitative stopping improvement, supported by the explicit tail arithmetic. It preserves and depends on the original certificate inputs.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/compressed-actual-transfer-native-mod7-floor/README.md",
   "quote": "**#1592 的同一有限窗证书可在 \\(X\\ge 2^{2^{1209}}\\) 停机。** 这个下降来自独立重算停机算术，沿用冻结的原始二阶矩、遗漏能量和逐格分数。压缩轮廓也接入了实际整数转移，但在 71 和 179 两格上，仅保留模 \\(7\\) 的零／非零位会留下精确的 \\(1/567\\) 平方能量。这笔损失已经超过现有证书的余量，不能靠更精确的 Gaussian 混合项消掉。"
  },
  {
   "line": 47,
   "path": "analysis/compressed-actual-transfer-native-mod7-floor/README.md",
   "quote": "-\\mathbb E_{H,r}[H_{1512}\\mid\\mathbf1_{7\\mid n}]\\bigr)^2&=1/567 ."
  },
  {
   "line": 62,
   "path": "analysis/compressed-actual-transfer-native-mod7-floor/README.md",
   "quote": "在 #1592 的显式 \\(\\eta_X\\) 公式中保留 \\(w=3\\cdot2^{364}\\)、原模数、所有尾常数及冻结低尾参数，只改取 \\(U=2^{427}\\)。当 \\(X\\ge2^{2^{1209}}\\) 时，\\(C=\\log X\\ge 2^{1208}\\)。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "effective-window threshold and mod-7 floor",
 "headline": "Exact stopping arithmetic lowers the threshold of the existing finite-window certificate to 2^(2^1209), while a mod-7 within-bit energy floor rules out one compressed proxy.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  380,
  1589,
  1592
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "same-certificate onset",
   "value": "2^{2^{1209}}"
  },
  {
   "name": "within-bit energy floor",
   "value": "1/567"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The onset uses the original certificate inputs. Proxy compression supplies a distinct obstruction and is not the source of the numerical improvement.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/compressed-actual-transfer-native-mod7-floor/README.md",
   "quote": "**#1592 的同一有限窗证书可在 \\(X\\ge 2^{2^{1209}}\\) 停机。** 这个下降来自独立重算停机算术，沿用冻结的原始二阶矩、遗漏能量和逐格分数。"
  },
  {
   "line": 62,
   "path": "analysis/compressed-actual-transfer-native-mod7-floor/README.md",
   "quote": "于是原停机门 \\(\\eta_X<2^{-400}\\) 仍成立，原来的偶格、奇格、全窗三个上界可在较小阈值下原样使用。这个改动仍属双指数级。"
  },
  {
   "line": 76,
   "path": "analysis/compressed-actual-transfer-native-mod7-floor/README.md",
   "quote": "因此可交接的是较小的**同证书阈值**和一个精确的压缩准入门。若要由压缩本身进一步降低阈值，必须保留 \\(7\\) 的纤维内分量，或证明直接避开全局均方损失的实际低事件估计。"
  }
 ]
}
```

## PR #1629: Reduce the finite-window threshold with an Euler-weighted actual-period budget
https://github.com/Samsen879/a303656/pull/1629 | head f1834f55f37f | created 2026-11-30 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/euler-weighted-physical-window-smaller-double-exponential-threshold/README.md`

```text
# Reduce the finite-window threshold with an Euler-weighted actual-period budget

**同一组实际整数例外上界现在可在 \(X\ge 2^{2^{328}}\) 认证。** 上一轮的充分阈值是 \(2^{2^{1209}}\)。这次把参考模数的阶截点从 \(3\cdot2^{364}\) 降到 \(2^{140}\)，同时把分裂核和真实混合项对模数的依赖改为素因子倒数质量。仍保留完整的低惯性面板、冻结的 216 格分数和两个实际窗口端点。

| 范围 | 对每个实数 \(X\ge 2^{2^{328}}\) 的上界 |
|---|---:|
| 每个偶数模 \(216\) 切片 | 225.002196400802 ppm |
| 每个奇数模 \(216\) 切片 | 226.887315867680 ppm |
| 实际全窗 \(X<n\le2X\) | 224.202377299180 ppm |

阈值仍是双指数。证明中的参考模数对数上界缩小超过 \(2^{451}\) 倍，例外上界沿用上一轮的数值。 [冻结分数与投影条件](https://raw.githubusercontent.com/Samsen879/a303656/376fa9986285fa1a6bc3cbc0725478ebe3096f89/analysis/effective-real-window-all-216-class-bounds/README.md) · [#1592 实际窗输入](https://github.com/Samsen879/a303656/pull/1592/files)

### 同一个素因子预算支付两项

取 \(w=2^{140}\) 和
\[
q=\operatorname{lcm}(1,\ldots,40000,\,3^w,\,3^j-1:1\le j\le w),
\qquad Q=2^{2w^2}.
\]
仍有 \(q<Q\)。前 \(40000\) 项保留冻结选择器及完整必要惯性行。令 \(y=4w^2\)。因 \(\log q\le2w^2\)，\(p>y\) 的素因子对 \(\log\prod_{p\mid q}(1-1/p)^{-1}\) 的贡献至多 \(2/\log y\)。用显式 Mertens 界及 \(e^\gamma<9/5\)，得到
\[
S:=\sum_{d\mid q}\frac1d\le\prod_{p\mid q}(1-1/p)^{-1}
<\frac{15}{8}\log(4w^2)<368.
\]
对分裂素数乘积，可从同一上界删除 \(2,3\) 和全部 \(7\le p\le40000,\ p\equiv3\bmod4\) 的 Euler 因子。后者的逆因子乘积经整数复验小于 \(13/32\)。因此
\[
C_{\rm sp}:=\prod_{\substack{p\mid q\\p\equiv1(4)}}(1-1/p)^{-1}
<\frac58\log(4w^2)\frac{13}{32}<50.
\]
每个分裂素幂的格点核至少为 \(1-1/p\)，所以 \(H_q\ge H_q^-/C_{\rm sp}\) 逐点成立。这给出全 216 格可用的线性低尾斜率 \(A=2(11/10)216\cdot50\)。这里无需使用随 \(w\) 幂增长的旧分裂核预算。 [显式 Mertens 输入](https://do
```

Claim-marker lines:
```text
analysis/euler-weighted-physical-window-smaller-double-exponential-threshold/README.md:7: | 每个偶数模 \(216\) 切片 | 225.002196400802 ppm |
analysis/euler-weighted-physical-window-smaller-double-exponential-threshold/README.md:8: | 每个奇数模 \(216\) 切片 | 226.887315867680 ppm |
analysis/euler-weighted-physical-window-smaller-double-exponential-threshold/README.md:9: | 实际全窗 \(X<n\le2X\) | 224.202377299180 ppm |
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "Euler-weighted effective stopping",
 "headline": "An Euler-weighted period budget certifies the same strict all-slice and overall actual-window caps at X at least 2^(2^328).",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  380,
  1560,
  1592,
  1616,
  1625
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "threshold",
   "value": "2^(2^328)"
  },
  {
   "name": "order cutoff",
   "value": "2^{140}"
  },
  {
   "name": "overall cap",
   "unit": "ppm",
   "value": "224.202377299180"
  },
  {
   "name": "odd cap",
   "unit": "ppm",
   "value": "226.887315867680"
  },
  {
   "name": "even cap",
   "unit": "ppm",
   "value": "225.002196400802"
  },
  {
   "name": "omitted energy bound",
   "value": "557/w"
  },
  {
   "name": "logarithmic modulus reduction",
   "value": "2^{451}"
  }
 ],
 "verification": "INDEPENDENT_REPLAY",
 "verification_refs": [
  "#787 Wave 131"
 ],
 "confidence": "HIGH",
 "notes": "B08’s strongest supported stopping threshold for this envelope. Supporting inputs are retained for the all-slice transfer, period estimates, signed test and omitted-energy decomposition.",
 "evidence": [
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "Strict rates for every real X ≥ 2^(2^328)"
  },
  {
   "line": 9,
   "path": "analysis/euler-weighted-physical-window-smaller-double-exponential-threshold/README.md",
   "quote": "224.202377299180 ppm"
  },
  {
   "line": 37,
   "path": "analysis/euler-weighted-physical-window-smaller-double-exponential-threshold/README.md",
   "quote": "\\frac{557}{w}"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "effective actual-window onset",
 "headline": "Euler-weighted period estimates lower the sufficient threshold for the existing strict actual-window rates across the full window and every fixed mod-216 slice.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  208,
  1592
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "sufficient onset",
   "value": "2^{2^{328}}"
  },
  {
   "name": "previous onset",
   "value": "2^{2^{1209}}"
  },
  {
   "name": "global ceiling",
   "unit": "ppm",
   "value": "224.202377299180"
  },
  {
   "name": "odd slice ceiling",
   "unit": "ppm",
   "value": "226.887315867680"
  },
  {
   "name": "even slice ceiling",
   "unit": "ppm",
   "value": "225.002196400802"
  }
 ],
 "verification": "INDEPENDENT_REPLAY",
 "verification_refs": [
  "#787 Wave 131"
 ],
 "confidence": "HIGH",
 "notes": "The improvement is an effective onset, still double exponential, with rates inherited from the frozen projection.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/euler-weighted-physical-window-smaller-double-exponential-threshold/README.md",
   "quote": "**同一组实际整数例外上界现在可在 \\(X\\ge 2^{2^{328}}\\) 认证。** 上一轮的充分阈值是 \\(2^{2^{1209}}\\)。这次把参考模数的阶截点从 \\(3\\cdot2^{364}\\) 降到 \\(2^{140}\\)，同时把分裂核和真实混合项对模数的依赖改为素因子倒数质量。仍保留完整的低惯性面板、冻结的 216 格分数和两个实际窗口端点。"
  },
  {
   "line": 7,
   "path": "analysis/euler-weighted-physical-window-smaller-double-exponential-threshold/README.md",
   "quote": "| 每个偶数模 \\(216\\) 切片 | 225.002196400802 ppm |"
  },
  {
   "line": 8,
   "path": "analysis/euler-weighted-physical-window-smaller-double-exponential-threshold/README.md",
   "quote": "| 每个奇数模 \\(216\\) 切片 | 226.887315867680 ppm |"
  },
  {
   "line": 9,
   "path": "analysis/euler-weighted-physical-window-smaller-double-exponential-threshold/README.md",
   "quote": "| 实际全窗 \\(X<n\\le2X\\) | 224.202377299180 ppm |"
  }
 ]
}
```

## PR #1661: Construct native double norms retaining five Fano rows and six inert controls
https://github.com/Samsen879/a303656/pull/1661 | head 5c78cde0401c | created 2026-11-30 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/analysis/native-gaussian-five-fano-rows/README.md`

```text
找到原指数 \(s=1\) 的**第五条完整 Fano 行 \(5501\)**。同一个新目标 \(n=25+U^2\) 同时保留 \(73,1181,29,5501,53\)，七个实际余量都不被六个惯性素数 \(7,11,19,23,31,101399\) 整除。

\[
U\bmod 2^{32}=174009051,\qquad
(U\bmod p^2)_{p=73,1181,29,5501,53}
=(4965,183054,523,20243681,531).
\]

实际坐标仍使用同一 \(n\) 和原标签 \(H=25+3^{184756}\)、\(h_2=25+3^{45220}\)。有 \(H<n\le2H\)、\(U\equiv2\pmod3\)、\(U\equiv27\pmod{64}\)。完整行 \(956353,5301533\) 仍未通过。

### 真因子重分配

设 \(b=3^{46189}\)、\(a=3^{22610}\)、\(A=(b^2-a)/2\)、\(B=(b^2+a)/2\)。新见证的减侧从实际整块乘积中移出一个 \(7\)，加侧从实际余因子中移入一个 \(97\)。对应变化是
\[
(u,A/u)\mapsto(u/7,\,7A/u),\qquad
(v,B/v)\mapsto(97v,\,B/(97v)).
\]
整数整除由复验逐项检查。拼接始终保留同一因子和余因子的读数。若移动的素数本身就是受保护的模数，例如这里的 \(7\)，先剥离各块中的实际素幂，再按分配指数乘回，避免在该模数下做非单位除法。

取 \(\gamma=3-2i\)、\(D=13\)。令 \(s=A/u,\ t=B/v\)，则基点和两组实际坐标分别是
\[
Z=\frac{\gamma}{26}\bigl(s+it-13(u+iv)\bigr),\qquad
2Z(Z+u\gamma+iv\gamma),\quad 2(Z+u\gamma)(Z+iv\gamma).
\]
复验检查 \(Z\in\mathbb Z[i]\)，以及后两式的范数确为 \(n-H,n-h_2\)。

真坐标反控 \(U\bmod2^{32}=2682968731\) 也通过这五条完整行和两头，但第 3 个实际余量模 \(23^2\) 等于 \(460=23\cdot20\)，因此失败于 \(23\) 的一次赋值。

### 原四标记减侧的全方向排除

冻结上一见证 \(U\bmod2^{32}=608661275\) 的减侧 \(u\)，允许加侧取全部 \(3^h\prod_{d\in S}\operatorname{oddpart}\Phi_d(3)\)，其中 \(S\subseteq\{16k:k\mid8721\}\)，并允许任意原始整数高斯方向。对于 \(C=u^2+v^2,\ F=s^2+t^2\)，有
\[
U=\frac{F+CD^2}{2D}\ge B+\frac{s^2+D^2u^2}{2D}.
\]
原减侧满足 \(u>b/4,\ s>1.99b\)。普通高度给 \(U<1.417b^2\)，故 \(D\le29\) 且排除 \(D=1\)。奇数原始高斯范数只含 \(1\bmod4\) 的素因子，所以 \(D\ge5\)。

在 \(5\le D\le29\) 下，单独限制加侧的 \((B/v)^2+D^2v^2\)，得 \(0.055<v/b<0.753\)。整块归一化误差在 \((0.99,100/99)\)，且最多剥去一个
```

**pass1**
```json
{
 "route": "ALGEBRAIC",
 "route_proposal": null,
 "subroute": "native Fano integer double norms",
 "headline": "One exact ordinary-height target realizes two original integer norms, five complete Fano rows and all six inert unit checks, raising the verified row count.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  1654
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "complete row primes",
   "value": "73,1181,29,5501,53"
  },
  {
   "name": "open row primes",
   "value": "956353,5301533"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The current five-row result uses the original double-norm construction and four-row input of #1654. Rows 956353 and 5301533 remain open together with the five.",
 "evidence": [
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "Extends #1654 to complete 73,1181,29,5501,53 at the same actual original s=1 target, with two exact norms and all six inert checks."
  },
  {
   "line": 1,
   "path": "analysis/analysis/native-gaussian-five-fano-rows/README.md",
   "quote": "找到原指数 \\(s=1\\) 的**第五条完整 Fano 行 \\(5501\\)**。"
  },
  {
   "line": 4,
   "path": "analysis/analysis/native-gaussian-five-fano-rows/README.md",
   "quote": "U\\bmod 2^{32}=174009051,\\qquad"
  },
  {
   "line": 25,
   "path": "analysis/analysis/native-gaussian-five-fano-rows/README.md",
   "quote": "复验检查 \\(Z\\in\\mathbb Z[i]\\)，以及后两式的范数确为 \\(n-H,n-h_2\\)。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "ALGEBRAIC",
 "route_proposal": null,
 "subroute": "native five Fano rows",
 "headline": "Two exact Gaussian norms at one actual native target support five Fano rows and preserve six inert-prime tests.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1654
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "completed rows",
   "value": "73,1181,29,5501,53"
  },
  {
   "name": "inert primes",
   "value": "7,11,19,23,31,101399"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The finite native witness retains five rows at one common target, with two original rows left open.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/native-gaussian-five-fano-rows/README.md",
   "quote": "找到原指数 \\(s=1\\) 的**第五条完整 Fano 行 \\(5501\\)**。同一个新目标 \\(n=25+U^2\\) 同时保留 \\(73,1181,29,5501,53\\)，七个实际余量都不被六个惯性素数 \\(7,11,19,23,31,101399\\) 整除。"
  },
  {
   "line": 43,
   "path": "analysis/analysis/native-gaussian-five-fano-rows/README.md",
   "quote": "Run `python3 -I -B check.py` for the two exact Gaussian witnesses and the fixed-side all-direction box."
  }
 ]
}
```

## PR #1664: Prove polynomial L2 tail bounds for the complete local conditional-mean profile
https://github.com/Samsen879/a303656/pull/1664 | head ac355b91da74 | created 2026-11-30 | disputed fields: route, status | SPINE DISAGREEMENT

Main document: `analysis/analysis/native-complete-local-l2-projection/README.md`

```text
两条实际切片 \(r=71,179\bmod216\) 的条件均值轮廓有一个可求和的 \(L^2\) 极限。**对任意 \(\rho<1/5\)，省略全部 \(p>Y\) 的惰性素数所损失的平方 \(L^2\) 能量为 \(O_\rho(Y^{-\rho})\)**，包含任意深度的混合项。证明只用原生标签的一条轴来控制联合碰撞，允许 \(3/5\) 的指数相位在不同素数间共享。另可证明，每个固定模数之外仍有严格正的条件均值能量。

### 条件均值极限及尾界

沿用 \(I_r(X)=\{X<n\le2X:n\equiv r\bmod216\}\)、\(s_{c,d}=3^c+5^d\)，以及真实加权归一化
\[
U_X(n)=\frac{\sqrt{\log X}}{M_X}
 \sum_{c,d}w_X(s_{c,d})\,b(n-s_{c,d}),\qquad
M_X=\frac{(\log X)^2}{\log3\log5},\quad
w_X(s)=\frac{(2X-s)_+-(X-s)_+}{X}.
\]
这里 \(b\) 是正整数两平方指示，指数对保留重数。设 \(\mathcal P=\{p\ge7:p\equiv3\bmod4\}\)。取
\[
Q(Y,\mathbf k)=8\cdot3^{k_3}\!\!\!\prod_{\substack{p\in\mathcal P\\p\le Y}}\!\!\!p^{k_p},
\qquad k_3\ge3,\quad k_p\ge1.
\]
令 \(m_{Y,\mathbf k}\) 为固定 \(Q(Y,\mathbf k)\) 时真实整数条件均值的逐格极限。在各目标坐标的 Haar 概率空间上，有 \(m_\infty\in L^2\) 满足
\[
\boxed{\quad
\|m_\infty-m_{Y,\mathbf k}\|_2^2
\ll_\rho Y^{-\rho}+3^{3-k_3}
       +\sum_{\substack{p\in\mathcal P\\p\le Y}}p^{-k_p}
\qquad(0<\rho<1/5).
\quad}
\tag{1}
\]
例如 \(Y=2^j,\ k_3=3+j,\ k_p=2+j\) 时，平方误差随 \(j\) 可求和。这里的顺序是先对每个固定模数取实际整数极限，再控制投影尾。

**固定模数识别。** 令 \(\ell_p(v)=(1+1/p)\mathbf1_{v_p(v)\ {\rm 偶}}\)，\(\ell_{p,k}\) 为其模 \(p^k\) 条件均值。令 \(c=2i\)，以同一对均匀 profinite 指数 \(i,d\) 读取全部素数。则
\[
m_{Y,\mathbf k}(x)
=K\,\mathbb E_{i,d}\!\left[
 \ell_{3,k_3}(x_3-5^d)
 \prod_{\substack{p\in\mathcal P\\ p\le Y}}
 \ell_{p,k_p}(x_p-9^i-5^d)\right],
\tag{2}
\]
其中 \(x_3\) 均匀于 \(17+27\mathbb Z_3\)，其余目标坐标按 CRT 取均匀分布。这里 \(K\) 是 Landau–Ramanujan 常数。模 \(8\) 恰要求 \(c\) 偶，其 \(1/2\) 频率抵消允许的奇余量密度因子 \(2\)。对固定 \(k_3\)，删去 \(c<k_3\) 后 \(3^c\equ
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "fixed-modulus conditional mean L2 limit",
 "headline": "Actual fixed-modulus conditional means on the two mod-216 slices converge to a profinite L2 profile with polynomial squared energy tails and nonzero omitted energy at every fixed modulus.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "squared tail exponent condition",
   "value": "0<\\rho<1/5"
  }
 ],
 "verification": "NONE",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The complete local-profile limit quantifies fixed-projection loss. The limit first takes the true-integer asymptotic for each fixed modulus.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/native-complete-local-l2-projection/README.md",
   "quote": "**对任意 \\(\\rho<1/5\\)，省略全部 \\(p>Y\\) 的惰性素数所损失的平方 \\(L^2\\) 能量为 \\(O_\\rho(Y^{-\\rho})\\)**，包含任意深度的混合项。证明只用原生标签的一条轴来控制联合碰撞，允许 \\(3/5\\) 的指数相位在不同素数间共享。另可证明，每个固定模数之外仍有严格正的条件均值能量。"
  },
  {
   "line": 23,
   "path": "analysis/analysis/native-complete-local-l2-projection/README.md",
   "quote": "\\qquad(0<\\rho<1/5)."
  },
  {
   "line": 38,
   "path": "analysis/analysis/native-complete-local-l2-projection/README.md",
   "quote": "其中 \\(x_3\\) 均匀于 \\(17+27\\mathbb Z_3\\)，其余目标坐标按 CRT 取均匀分布。这里 \\(K\\) 是 Landau–Ramanujan 常数。模 \\(8\\) 恰要求 \\(c\\) 偶，其 \\(1/2\\) 频率抵消允许的奇余量密度因子 \\(2\\)。对固定 \\(k_3\\)，删去 \\(c<k_3\\) 后 \\(3^c\\equiv0\\bmod3^{k_3}\\)。其余局部系数由剥去偶赋值、在固定约化余类中计数得到。两个实际端点都可保留到最后：先删去任一幂超过 \\(X/(2\\log X)\\) 的活标签，共"
  }
 ]
}
```

**pass2**
```json
{
 "route": "BOOLEAN_SIEVE",
 "route_proposal": null,
 "subroute": "complete local Boolean projection",
 "headline": "The joint conditional-mean profile on two actual Boolean slices has a polynomial squared L2 tail and strictly positive energy outside every fixed modulus.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "NONE",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The object is the Boolean conditional mean, including shared mixed terms. The covariance remainder outside the whole profile is open.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/native-complete-local-l2-projection/README.md",
   "quote": "两条实际切片 \\(r=71,179\\bmod216\\) 的条件均值轮廓有一个可求和的 \\(L^2\\) 极限。**对任意 \\(\\rho<1/5\\)，省略全部 \\(p>Y\\) 的惰性素数所损失的平方 \\(L^2\\) 能量为 \\(O_\\rho(Y^{-\\rho})\\)**，包含任意深度的混合项。证明只用原生标签的一条轴来控制联合碰撞，允许 \\(3/5\\) 的指数相位在不同素数间共享。另可证明，每个固定模数之外仍有严格正的条件均值能量。"
  },
  {
   "line": 5,
   "path": "analysis/analysis/native-complete-local-l2-projection/README.md",
   "quote": "沿用 \\(I_r(X)=\\{X<n\\le2X:n\\equiv r\\bmod216\\}\\)、\\(s_{c,d}=3^c+5^d\\)，以及真实加权归一化"
  }
 ]
}
```

## PR #1674: Characterize extinction of the native even-exponent local profile
https://github.com/Samsen879/a303656/pull/1674 | head d424a6f1c642 | created 2026-11-30 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/analysis/native-even-profile-extinction-criterion/README.md`

```text
把偶 \(c,d\) 子族的进入条件化成了两个精确障碍：**有限步灭绝只能发生在同时对底数 \(3,5\) 为 Wieferich 的素数上；在未有限灭绝的路径上，零极限等价于真实后验的模 \(p\) 碰撞亏量加权和发散。** 更深赋值对这个发散判据的直接贡献可一致求和。模 \(p\) 的后验仍必须用此前的完整原生历史计算。

以下结论对 \(71/179\bmod216\) 的同一个偶指数局部模型成立。固定任意完整零位序列 \(z\)，沿用上一轮的归一鞅 \(V_Y\)。结论针对局部轮廓，实际整数 \(U_X\) 的零密度仍未判定。

### 每一步实际需要读取多少位

按素数递增读取。设第 \(p\) 步之前仍有正质量，\(\nu_{p-}\) 是读取此前完整目标坐标后的真实共享指数后验，标签为 \(s=9^i+25^j\)。记
\[
w_p=\min\!\left(v_p(9^{p-1}-1),\,v_p(25^{p-1}-1)\right).
\]
则这一步的真实比率 \(R_p=V_p/V_{p-}\) 只依赖 \(x_p\bmod p^{w_p}\)。具体地，可以在保持真实后验的同时，把局部因子换为其模 \(p^{w_p}\) 的投影，得到同一个 \(R_p\)。

原因是每个旧素数 \(q<p\) 的任意深度只读取指数模数的因子 \(q^{k-1}(q-1)\)。这些模数均与 \(p\) 互素，所以两个指数的 \(p\)-进坐标在旧后验下仍是独立的均匀坐标。固定两个指数在模 \(p\) 乘法阶上的相位后，达到最小 \(w_p\) 的那一轴在其模 \(p^{w_p}\) 类的全部提升上均匀。这里用到奇素数的阶提升：若 \(v_p(u-1)=w\)，则 \(u\) 生成 \(1+p^w\mathbb Z_p\) 的稠密子群，可由二项式展开逐级验证。另一轴的变动留在它自己的模 \(p^{w_p}\) 类，故标签和也均匀铺满全部提升。

当 \(w_p=1\) 且 \(z_p=0\) 时，设
\[
b_p=1-\frac1{p(p-1)},\qquad
m_{p,a}=\nu_{p-}(s\equiv a\bmod p),\quad a\in\mathbb F_p^\times.
\]
直接得到
\[
R_p(x_p)=\frac{1+1/p-m_{p,x_p\bmod p}}{b_p}\ \ge\ \frac{1}{p b_p}>0.
\tag{1}
\]
若 \(z_p=1\)，则 \(R_p=1\)。因此有限灭绝需要同时满足 \(w_p\ge2,\ z_p=0\)，且全部旧后验质量落在同一个模 \(p\) 标签类。条件于旧历史，这类候选步骤的灭绝概率至多 \(1/(p-1)\)。对奇 \(p\)，\(w_p\ge2\) 恰是两个同余 \(3^{p-1}\equiv5^{p-1}\equiv1\bmod p^2\) 同时成立。

### 原生进入条件的精确判据

令
\[
T_p=\frac{\mathbf1_{z_p=0}}{b_p^2(p-1)}
       \left(\sum_{a\ne0}m_{p,a}^2-\frac1{p-1}\right)
\]
为真实后验的首位方差，有限灭绝后定义 \(T_p=0\)。则对每个固定 \(z\)，几乎处处有
\[
\boxed{\quad
V_\infty>0
\ \Longleftrightarrow\
\bigl(\text{从未有限灭绝且 }\sum_p T_p<\infty\bi
```

**pass1**
```json
{
 "route": "LOCAL_POSITIVITY",
 "route_proposal": null,
 "subroute": "even-profile extinction criteria",
 "headline": "In the native even-exponent profile, only simultaneous Wieferich rows can cause finite extinction, and surviving paths have positive limit exactly when the first-digit collision variance is summable.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "uniform deep-digit variance error",
   "value": "\\frac{4}{p^2-1}"
  }
 ],
 "verification": "NONE",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The finite-extinction reduction is the basis for the native ancestry and threshold results in B05. The more general collision test still leaves the two obstructions open in this PR. A prior local martingale and tail bound are invoked without a PR number.",
 "evidence": [
  {
   "line": 25,
   "path": "analysis/analysis/native-even-profile-extinction-criterion/README.md",
   "quote": "因此有限灭绝需要同时满足"
  },
  {
   "line": 39,
   "path": "analysis/analysis/native-even-profile-extinction-criterion/README.md",
   "quote": "\\text{从未有限灭绝且 }\\sum_p T_p<\\infty"
  }
 ]
}
```

**pass2**
```json
{
 "route": "LOCAL_POSITIVITY",
 "route_proposal": null,
 "subroute": "even-exponent profile positivity criterion",
 "headline": "The even-exponent local profile is positive exactly on paths without finite extinction and with summable true posterior first-digit collision variance, modulo null paths.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "deep-digit variance bound",
   "value": "\\frac{4}{p^2-1}"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Scoped to local profiles in 71/179 mod 216 for each fixed zero-bit sequence. Joint-Wieferich extinction and unweighted posterior summability are unresolved.",
 "evidence": [
  {
   "line": 25,
   "path": "analysis/analysis/native-even-profile-extinction-criterion/README.md",
   "quote": "因此有限灭绝需要同时满足 \\(w_p\\ge2,\\ z_p=0\\)，且全部旧后验质量落在同一个模 \\(p\\) 标签类。条件于旧历史，这类候选步骤的灭绝概率至多 \\(1/(p-1)\\)。"
  },
  {
   "line": 37,
   "path": "analysis/analysis/native-even-profile-extinction-criterion/README.md",
   "quote": "V_\\infty>0"
  },
  {
   "line": 39,
   "path": "analysis/analysis/native-even-profile-extinction-criterion/README.md",
   "quote": "\\bigl(\\text{从未有限灭绝且 }\\sum_p T_p<\\infty\\bigr)."
  },
  {
   "line": 47,
   "path": "analysis/analysis/native-even-profile-extinction-criterion/README.md",
   "quote": "\\le \\frac{4}{p^2-1}."
  }
 ]
}
```

## PR #1684: Pay the complete unweighted collision budget in the native even local profile
https://github.com/Samsen879/a303656/pull/1684 | head 0e4be2b37fc4 | created 2026-12-01 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/analysis/native-even-complete-collision-summability/README.md`

```text
无权碰撞障碍可以完整付掉。对 \(71/179\bmod216\) 的偶指数局部模型，**每个固定零位序列 \(z\)** 都有
\[
\sum_{p>Y}\mathbb E[T_p\mid z]\ll(\log(2Y))^{-2/5}.
\]
因此 \(V_\infty=0\) 几乎处处等价于某个有限步已经灭绝。特别地，任何固定 \(0<\beta<1/3\) 的进入条件 \(V_Y\ge Y^{-\beta}\) 无穷多次，在所有未有限灭绝的路径上几乎处处成立。剩余问题缩成了是否存在一个真正灭绝的有限原生 CRT 子类。

### 深指数块的删门与恢复

仍用标签 \(s=9^i+25^j\) 和原目标概率。固定活步 \(p\)，设轴 \(9\) 的阶含 \(\ell^k\)，令
\[
j=\lfloor3k/4\rfloor,\qquad M=\ell^{k-j},\qquad H=\ell^{j+1}.
\]
变化该轴从深度 \(j\) 到 \(k\) 的整块，固定其余指数位及另一轴。先删掉自身门 \(\ell\)（若活跃），和所有 \(q\ne\ell\) 且 \(H\mid\operatorname{ord}_q(9)\) 的旧活门。剩余真实旧门在块上恒定，模 \(p\) 的标签在块上单射，所以删门后每条有质量的纤维有 \(M\) 个等权选项。

**自身门的深根质量可随深度付掉。** 设
\[
w=v_\ell(9^{\operatorname{ord}_\ell(9)}-1),\qquad J=w+j.
\]
块内变化保留整个标签的模 \(\ell^J\) 地址。因此恢复 \(\ell\) 门时，只在 \(x_\ell\equiv s\bmod\ell^J\) 的深根中可能破坏块均匀性。下面的估计适用于删门后得到的任意标签概率 \(\nu\)，包括其他旧门造成的集中。

记 \(u_v=\nu(s\equiv x_\ell\bmod\ell^v)\)，\(u_0=1\)，并令 \(P=\sum_{0\le v<J,\ v\text{ 偶}}(u_v-u_{v+1})\)。\(P\) 是深根之外通过自身门的质量。恢复门后，深根内的后验比例至多
\[
\frac{u_J}{P+u_J}
\le \prod_{\substack{2\le v<J\\v\text{ 偶}}}\frac{u_{v+1}}{u_v}.
\tag{1}
\]
在 \(u_J=0\) 时取左边为零。否则，展开所选倒数比的乘积。每项 \((u_v-u_{v+1})/u_{v+1}\) 乘以后续所选倒数比，至多为 \((u_v-u_{v+1})/u_J\)，这就证明了不等式。删门后的 \(\nu\) 与 \(x_\ell\) 无关。每次均匀读取一个目标提升位时，右边相应子质量比的条件均值至多 \(1/\ell\)，所以 (1) 的期望至多 \(\ell^{-\lfloor(J-1)/2\rfloor}\)。深根外恢复后的各存活纤维仍然均匀，故最大模 \(p\) 原子的期望至多 \(M^{-1}+\ell^{-\lfloor j/2\rfloor}\)。也可以整条删除再恢复自身门，付 \(O(1/\ell)\)。取两种界中较小的一个。

**恢复其余旧读者。** 在恢复这些门之前，当前后验与它们全部目标地址无关。每个 \(q\) 的潜在损失是命中它的模 \(q\) 根的后验质量，期望为 \(1/(q-1)\)。这是因为偶指数标签在每个惰性 \(q\) 下非零，而活步的
```

**pass1**
```json
{
 "route": "LOCAL_POSITIVITY",
 "route_proposal": null,
 "subroute": "complete unweighted local collision tail",
 "headline": "For every fixed zero-bit sequence the complete even-profile collision tail is summable, reducing almost-sure zero of the limit to finite extinction on a native CRT history.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "full expected tail exponent",
   "value": "-2/5"
  },
  {
   "name": "entry exponent condition",
   "value": "0<\\beta<1/3"
  }
 ],
 "verification": "NONE",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Finite extinction remains open. Earlier deep-digit variance is invoked without a numbered PR reference in the cited text.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/analysis/native-even-complete-collision-summability/README.md",
   "quote": "\\sum_{p>Y}\\mathbb E[T_p\\mid z]\\ll(\\log(2Y))^{-2/5}."
  },
  {
   "line": 5,
   "path": "analysis/analysis/native-even-complete-collision-summability/README.md",
   "quote": "因此 \\(V_\\infty=0\\) 几乎处处等价于某个有限步已经灭绝。特别地，任何固定 \\(0<\\beta<1/3\\) 的进入条件 \\(V_Y\\ge Y^{-\\beta}\\) 无穷多次，在所有未有限灭绝的路径上几乎处处成立。剩余问题缩成了是否存在一个真正灭绝的有限原生 CRT 子类。"
  },
  {
   "line": 60,
   "path": "analysis/analysis/native-even-complete-collision-summability/README.md",
   "quote": "确实，给定旧历史，只有最大模 \\(p\\) 原子为一时才可能灭绝，且当前目标最多一个候选非零类。使用 \\(\\mathbf1_{\\max m=1}\\le\\max m\\) 即可。上一轮的深位方差本来就可求和，所以预测方差判据现在只留下有限灭绝。有限灭绝仍须通过同时 Wieferich 的步骤和全后验集中两个检验。本轮未发现这样的原生例子，也未排除其存在。结论针对局部轮廓，实际整数 \\(U_X\\) 的零率仍未判定。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "LOCAL_POSITIVITY",
 "route_proposal": null,
 "subroute": "native finite-extinction reduction",
 "headline": "A uniform complete collision-tail sum shows almost every terminal zero of the even native local profile is explained by finite extinction.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "tail exponent",
   "value": "-2/5"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Existence of an extinct finite CRT history is unresolved. This is a statement about the local model.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/native-even-complete-collision-summability/README.md",
   "quote": "无权碰撞障碍可以完整付掉。对 \\(71/179\\bmod216\\) 的偶指数局部模型，**每个固定零位序列 \\(z\\)** 都有"
  },
  {
   "line": 3,
   "path": "analysis/analysis/native-even-complete-collision-summability/README.md",
   "quote": "\\sum_{p>Y}\\mathbb E[T_p\\mid z]\\ll(\\log(2Y))^{-2/5}."
  },
  {
   "line": 5,
   "path": "analysis/analysis/native-even-complete-collision-summability/README.md",
   "quote": "因此 \\(V_\\infty=0\\) 几乎处处等价于某个有限步已经灭绝。特别地，任何固定 \\(0<\\beta<1/3\\) 的进入条件 \\(V_Y\\ge Y^{-\\beta}\\) 无穷多次，在所有未有限灭绝的路径上几乎处处成立。剩余问题缩成了是否存在一个真正灭绝的有限原生 CRT 子类。"
  }
 ]
}
```

## PR #1694: Raise the native local extinction threshold to 152 simultaneous-Wieferich rows
https://github.com/Samsen879/a303656/pull/1694 | head 78c71d3165ae | created 2026-12-01 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/analysis/native-ancestor-extinction-threshold-152/README.md`

```text
**有限灭绝门槛从 11 条提高到 152 条活跃的同时 Wieferich 行。** 对 \(71/179\bmod216\) 的偶指数局部模型，任意多条普通门、任意目标地址，只要同时 Wieferich 活门至多 **151 条**，整个有限面板就有严格正的存活质量。这个结论适用于任意大的候选素数。

### 全素数容量证书

令 \(c(q)\) 为共享均匀指数下 \(9^i+25^j\bmod q\) 的最大原子。取 \(R=1001\)。若任一轴的阶超过 \(R\)，因两轴阶均为奇数，有 \(c(q)\le1/1003\)。若两轴阶都不超过 \(R\)，则 \(q\) 必出现在以下有限整数中：
\[
\gcd\!\left(9^d-1,\ \prod_{\substack{1\le e\le1001\\e\ {\rm odd}}}(25^e-1)\right),
\qquad d=1,3,\ldots,1001 .
\]
因此只需精确分解这些公因子，并对两轴确实都是小阶的素数计算联合标签容量。这个枚举按**阶**截断，覆盖任意大的目标素数。

复验找到 192 枚两轴均为小阶的相关惰性素数，其中 97 枚容量超过 \(1/1003\)。把每项正超额 \((1003c(q)-1)_+\) 向上舍入到 \(10^{-9}\)，整数总和为 `831517184916`。于是对任意 \(171\) 条不同的避根行，
\[
\sum_q c(q)
\le
\frac{171\cdot10^9+831517184916}{1003\cdot10^9}
=1-\frac{482815084}{1003000000000}<1.
\tag{1}
\]
这 192 枚素数还逐一通过了同时 Wieferich 排除检验。因此，若存在同时 Wieferich 候选，至少一轴的阶须不小于 \(1003\)。该项排除不需要假定候选素数的总数。

### 祖先压缩如何使用这笔预算

先把所有同时 Wieferich 活门改为指定避根要求。再把不超过 \(171\) 的活跃普通门也改成避根要求。这一区间只有 **20** 枚相关惰性素数，所以至多 \(151\) 条同时 Wieferich 行时，开始至多有 \(171\) 条指定要求。更一般地，只需“两类实际指定行数之和 \(\le171\)”。

接着取最大的剩余普通门 \(q\)。其余普通门均小于 \(q\)，所以不读取两个指数的 \(q\)-进坐标。设有 \(d_q\) 条指定避根行读取该坐标。

- \(d_q=0\) 时，平均 \(q\) 的私有指数坐标。普通门至少一轴的自身提升深度为一，在根内仍有至少 \(1/(q+1)\) 的通过比例。因此剥除它后，每个可行外部地址都有正质量延拓。
- \(d_q>0\) 时，用“在 \(q\) 避根”替换这 \(d_q\) 条要求。对替换后每个可行的外部地址，\(q\) 的坐标可自由变化，每条恢复的行至多删去 \(1/q\) 的比例。因 \(q>171\ge d_q\)，联合延拓比例至少 \(1-d_q/q>0\)。

指定行数从不增加。普通门处理完后，式 (1) 支付全部终端行。反向延拓也给出一个有限面板的显式 Haar 存活下界：将式 (1) 的余量乘上各次删除或替换相应的通过比例即可。

结合此前无权碰撞和的收敛定理，**任何整个路径上至多有 151 条活跃同时 Wieferich 行的固定零位序列，其偶指数局部极限几乎处处为正**。有 152 条及以上时，有
```

**pass1**
```json
{
 "route": "LOCAL_POSITIVITY",
 "route_proposal": null,
 "subroute": "native finite-extinction threshold",
 "headline": "An all-prime capacity certificate and shared-ancestor compression establish that finite extinction in the native even-exponent profile requires at least 152 active simultaneous Wieferich rows.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  1691
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "first possible active special row count",
   "value": "152"
  },
  {
   "name": "guaranteed active special rows",
   "value": "151"
  },
  {
   "name": "capacity catalogue size",
   "value": "192"
  },
  {
   "name": "terminal specified rows paid",
   "value": "171"
  },
  {
   "name": "positive excess sum",
   "value": "831517184916"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "This is the strongest unconditional threshold in the B05 chain. It uses the #1691 ancestor compression, which is supporting because its separate ten-row threshold is now subsumed numerically. Larger thresholds in the batch need extra structure.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/native-ancestor-extinction-threshold-152/README.md",
   "quote": "从 11 条提高到 152 条活跃的同时 Wieferich 行"
  },
  {
   "line": 31,
   "path": "analysis/analysis/native-ancestor-extinction-threshold-152/README.md",
   "quote": "指定行数从不增加。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "LOCAL_POSITIVITY",
 "route_proposal": null,
 "subroute": "native simultaneous-Wieferich extinction",
 "headline": "For the native even-exponent model in two slices, any finite panel with at most 151 active simultaneous-Wieferich rows has strictly positive surviving mass.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "extinction threshold",
   "value": "152"
  },
  {
   "name": "prior threshold",
   "value": "11"
  },
  {
   "name": "native slices",
   "value": "71/179\\bmod216"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The all-prime finite-order exception list supports an unbounded-prime theorem within the specified local model. The main positivity route needs additional scope before treating this as load-bearing.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/native-ancestor-extinction-threshold-152/README.md",
   "quote": "**有限灭绝门槛从 11 条提高到 152 条活跃的同时 Wieferich 行。** 对 \\(71/179\\bmod216\\) 的偶指数局部模型，任意多条普通门、任意目标地址，只要同时 Wieferich 活门至多 **151 条**，整个有限面板就有严格正的存活质量。这个结论适用于任意大的候选素数。"
  },
  {
   "line": 22,
   "path": "analysis/analysis/native-ancestor-extinction-threshold-152/README.md",
   "quote": "### 祖先压缩如何使用这笔预算"
  }
 ]
}
```

## PR #1760: Certify the literal 832-bit rank-7 companion N by exact ECPP
https://github.com/Samsen879/a303656/pull/1760 | head b45635ee6732 | created 2026-12-01 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/analysis/kummer-companion-832-bit-ecpp-certificate/README.md`

```text
# Exact primality of the rank-7 companion N

The exact companion N=C−2370², not C itself, is an 832-bit prime. This standalone bundle contains a readable 38-row ECPP certificate and standard-library verifier. Run `python3 -I -B verify.py`. The last subproblem is proved by Pocklington, and each elliptic-curve step checks nonzero discriminant, affine inverses and a finite nonzero point of certified prime order; Hasse's bound excludes any factor at most sqrt(n) at that step.

This confirms the prime input in the original-order class-group approach. It does not supply a new 2-torsion class, a factor of C, a two-square verdict for C, or a decision of T.
```

**pass1**
```json
{
 "route": "RANK7",
 "route_proposal": null,
 "subroute": "companion ECPP certificate",
 "headline": "A 38-row ECPP chain with a terminal Pocklington check certifies primality of the actual 832-bit companion C minus 2370 squared.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "companion bit length",
   "unit": "bits",
   "value": "832"
  },
  {
   "name": "ECPP rows",
   "value": "38"
  }
 ],
 "verification": "INDEPENDENT_REPLAY",
 "verification_refs": [
  "#1850"
 ],
 "confidence": "HIGH",
 "notes": "The certified companion is an explicit load-bearing input to numerous subsequent descent and factor tests. #1850 independently reran the same 38-row companion certificate.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/analysis/kummer-companion-832-bit-ecpp-certificate/README.md",
   "quote": "is an 832-bit prime."
  },
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "38-row companion-prime certificate and its terminal Pocklington step."
  }
 ]
}
```

**pass2**
```json
{
 "route": "RANK7",
 "route_proposal": null,
 "subroute": "literal companion primality",
 "headline": "An exact ECPP certificate terminated by Pocklington proves primality of the 832-bit rank-seven companion N and supplies the prime input to the class-group route.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "companion size",
   "unit": "bits",
   "value": "832"
  },
  {
   "name": "certificate steps",
   "unit": "rows",
   "value": "38"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The fixed-integer certificate proves primality. The companion is N=C−2370², and its primality does not give a two-square decision for C.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/analysis/kummer-companion-832-bit-ecpp-certificate/README.md",
   "quote": "The exact companion N=C−2370², not C itself, is an 832-bit prime. This standalone bundle contains a readable 38-row ECPP certificate and standard-library verifier. Run `python3"
  },
  {
   "line": 5,
   "path": "analysis/analysis/kummer-companion-832-bit-ecpp-certificate/README.md",
   "quote": "This confirms the prime input in the original-order class-group approach. It does not supply a new 2-torsion class, a factor of C, a two-square verdict"
  }
 ]
}
```

## PR #1765: Sum fixed local energies over every inert conductor and depth
https://github.com/Samsen879/a303656/pull/1765 | head 5b6f9b991066 | created 2026-12-01 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/analysis/native-all-inert-conductor-spectral-tail/README.md`

```text
**任意支撑大小、任意素数幂深度的惯性导子能量都可一起求和。** 按整个乘积 \(m>Z\) 截断，遗漏的局部首矩能量至多
\[
O\!\left(\exp\{-c\sqrt{\log Z\,\log\log Z}\}\right).
\]
这不要求标签指数在不同素数上独立，也无需固定支撑大小。它控制的是固定 CRT 首矩的联合极限。真实移动窗口还差一项可明确写出的首矩估计。

## 任意惯性导子的谱块

沿用 \(71/179\bmod216\) 的真实对数短窗，\(L=\log X\)，\(F=R\) 或 \(R_H\)，\(\mu=5K/(6\log3\,\log5)\)。令 \(\mathcal D\) 为所有素因子均为 \(p\ge7,\ p\equiv3\bmod4\) 的整数。对固定 \(m\in\mathcal D\)，以完整共同周期
\[
i\bmod\operatorname{ord}_m(9),\qquad
d\bmod[18,\operatorname{ord}_m(5)]
\]
及原 \(3\) 进权 \(w_d\)，构造 \(9^i+5^d\bmod m\) 的概率分布 \(\rho_m\)。每个联合地址使用同一个指数对。

记 \(E_m\) 为 \(F/L^{3/2}\) 固定模条件首矩中恰有本原导子 \(m\) 的极限能量。对 \(m>1\)，
\[
E_m=\frac{\mu^2}{m^2}
\sum_{\substack{a\bmod m\\(a,m)=1}}|\widehat{\rho_m}(a)|^2
\le \frac{\mu^2}{m\,\operatorname{ord}_m(9)}.
\tag{1}
\]
上轮的一维计算给出，惯性 \(p^k\) 的每个本原局部密度系数为 \((-1)^k/p^k\)。目标密度经 CRT 相乘，标签平移由一个联合 \(\widehat{\rho_m}\) 表示。固定 \(d\) 后，每个余数最多由一个 \(i\bmod\operatorname{ord}_m(9)\) 命中，故 \(\max\rho_m\le 1/\operatorname{ord}_m(9)\)，再用 Parseval 即得 (1)。固定模首矩仍在两个真实平移端点相减，\(R_H\) 由已证高阶截断误差转移。[Tenenbaum，§II.5 与 §II.8](https://doi.org/10.1090/gsm/163)

## 对整个乘积域求和

有两个统一尾界，常数均不依赖 \(\omega(m)\)：
\[
\begin{aligned}
\sum_{\substack{m\in\mathcal D\\\exists\,p^k\parallel m,\ p^k>Y}} E_m
&\ll \mu^2Y^{-1/2},\\
\sum_{\substack{m\in\mathcal D\\m>Z}} E_m
&\ll \mu^2\exp\{-c\sqrt{\log Z\,\log\log Z}\}.
\end{aligned}
\tag{2}
\]

第一条先按最大底素数 \(p\) 归属。写 \(h_p=\operatorname{ord}_p(9)\)。由 (1)，该组除去 \(\mu^2\) 的总账至多
\[
\frac{1}{(p-1)h_p}\prod_{\substack{q<p\\q\in\mathcal D\ {\rm prime}}}(1-1/q)^{-1}.
\]
乘积为 
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "complete inert conductor spectrum",
 "headline": "The fixed local first-moment spectrum over inert conductors of arbitrary support and depth is summable, with a stretched-exponential product tail and a moving-window Gram criterion.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "NONE",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The general conductor theorem is used in the arbitrary fixed logarithmic-power transfer. Its Gram criterion alone gives no moving true first moment.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/native-all-inert-conductor-spectral-tail/README.md",
   "quote": "**任意支撑大小、任意素数幂深度的惯性导子能量都可一起求和。** 按整个乘积 \\(m>Z\\) 截断，遗漏的局部首矩能量至多"
  },
  {
   "line": 3,
   "path": "analysis/analysis/native-all-inert-conductor-spectral-tail/README.md",
   "quote": "O\\!\\left(\\exp\\{-c\\sqrt{\\log Z\\,\\log\\log Z}\\}\\right)."
  },
  {
   "line": 5,
   "path": "analysis/analysis/native-all-inert-conductor-spectral-tail/README.md",
   "quote": "这不要求标签指数在不同素数上独立，也无需固定支撑大小。它控制的是固定 CRT 首矩的联合极限。真实移动窗口还差一项可明确写出的首矩估计。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "all inert conductor spectral tail",
 "headline": "Fixed local first-moment energies sum jointly over arbitrary inert support and prime-power depths with a stretched-exponential tail in the product cutoff.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The true moving-window first moment and orthogonal residual still require estimates.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/native-all-inert-conductor-spectral-tail/README.md",
   "quote": "**任意支撑大小、任意素数幂深度的惯性导子能量都可一起求和。** 按整个乘积 \\(m>Z\\) 截断，遗漏的局部首矩能量至多"
  },
  {
   "line": 3,
   "path": "analysis/analysis/native-all-inert-conductor-spectral-tail/README.md",
   "quote": "O\\!\\left(\\exp\\{-c\\sqrt{\\log Z\\,\\log\\log Z}\\}\\right)."
  },
  {
   "line": 5,
   "path": "analysis/analysis/native-all-inert-conductor-spectral-tail/README.md",
   "quote": "这不要求标签指数在不同素数上独立，也无需固定支撑大小。它控制的是固定 CRT 首矩的联合极限。真实移动窗口还差一项可明确写出的首矩估计。"
  }
 ]
}
```

