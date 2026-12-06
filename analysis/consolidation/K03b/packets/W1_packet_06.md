# Adjudication packet 06 (25 disputes)

## PR #552: Certify a rank-two parent has no eleventh lift
https://github.com/Samsen879/a303656/pull/552 | head 5e71acd8feba | created 2026-11-29 | disputed fields: status, polarity

Main document: `analysis/index22-one-rank-two-eleventh-veto/README.md`

```text
The frozen index-22 rank-two parent \(u=0,\ t_{\rm parent}=6,\ s=0\) has **\(12\cdot11^{30}=209392827226636887822705645045612\) roots modulo \(11^{10}\) and zero roots modulo \(11^{11}\)**. I checked all twelve conic branches. Row 31 vanishes at layer eleven on each branch, while original row 28 has a nonzero constant carry. The other 21 rank-two parents are outside this classification. [Tenth-layer classification in #526](https://github.com/Samsen879/a303656/pull/526)

| Conic \(e\) | Both values of \(T\) | \(F_{28}/11^{10}\bmod 11\) |
|---:|---|---:|
| 0 | 4, 7 | 2 |
| 2 | 4, 7 | 9 |
| 5 | 1, 10 | 4 |
| 6 | 5, 6 | 3 |
| 7 | 5, 6 | 8 |
| 8 | 1, 10 | 7 |

The literal parent modulo \(121\) is
```text
(1,45,81,16,3,81,0,11,85,56,15,61,100,60,0,44,
 71,56,35,103,15,97,0,55,20,87,82,60,34,46,44,66)
```

### Prefix and row correction

Let \(p=11\), and write \(R_i(h)\) for original row \(i\) restricted to the regular unit graph with seven free coordinates \(h\). The determinant potentials \(A_{16},B_{16},C_{16}\) vanish modulo \(p^2\) on this parent. The identity \(R_{31}=A_{16}B_{16}-C_{16}^2\) therefore gives a sufficient original prefix modulo \(p^9\) for evaluating row 31 modulo \(p^{11}\). The stronger \(p^4\) valuation used on the split rank-three parents fails here.

There is a shorter evaluation on the unit graph. On the **entire literal mod-\(p^2\) graph parent**, the replay certifies
\[
D_h\bigl(R_{28}-p(6R_{26}+R_{27})\bigr)\equiv0\pmod{p^3},
\qquad D_hR_{31}\equiv0\pmo
```

**pass1**
```json
{
 "route": "PADIC_LIFTS",
 "route_proposal": null,
 "subroute": "index-22 rank-two u=0 eleventh veto",
 "headline": "On the u=0, s=0 parent, every conic branch has a constant nonzero row-28 carry and vanishing row 31, so none lifts beyond ten.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPERSEDED",
 "depends_on_prs": [
  495,
  526
 ],
 "supersedes": [],
 "superseded_by": [
  561
 ],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "tenth roots in parent",
   "value": "209392827226636887822705645045612"
  },
  {
   "name": "branch support before digit reduction",
   "value": "1517"
  },
  {
   "name": "branch support after digit reduction",
   "value": "1515"
  }
 ],
 "verification": "INDEPENDENT_REPLAY",
 "verification_refs": [
  "#561"
 ],
 "confidence": "HIGH",
 "notes": "#561 explicitly replays both s=0 parents with the common compiled graph and includes the complete carry table for this parent.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/index22-one-rank-two-eleventh-veto/README.md",
   "quote": "I checked all twelve conic branches."
  },
  {
   "line": 1,
   "path": "analysis/index22-one-rank-two-eleventh-veto/README.md",
   "quote": "original row 28 has a nonzero constant carry."
  }
 ]
}
```

**pass2**
```json
{
 "route": "PADIC_LIFTS",
 "route_proposal": null,
 "subroute": "index-22 rank-two eleventh lift",
 "headline": "All twelve tenth-layer branches of one literal rank-two index-22 parent have nonzero eleventh carries, leaving no eleventh lift for that parent.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  526
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "tenth-layer roots",
   "value": "209392827226636887822705645045612"
  },
  {
   "name": "branches checked",
   "value": "twelve"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "This is a scoped exclusion in the lift census. The other rank-two parents are outside this PR.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/index22-one-rank-two-eleventh-veto/README.md",
   "quote": "zero roots modulo"
  },
  {
   "line": 35,
   "path": "analysis/index22-one-rank-two-eleventh-veto/README.md",
   "quote": "Independent pinned replay exited zero for all twelve branches."
  }
 ]
}
```

## PR #586: Close one native index-1 parent at 11¹¹ via a transverse cubic carry
https://github.com/Samsen879/a303656/pull/586 | head cf423621a0d9 | created 2026-11-29 | disputed fields: status, claim_type

Main document: `analysis/index1-single-parent-eleventh-closure/README.md`

```text
# A cubic transverse carry closes one index-1 parent at layer eleven

**The literal index-1 parent \((a,b)=(5,0)\) has zero roots modulo \(11^{11}\).** The simple and double singular strata both have zero lifts. One original equation gives the obstruction across both strata. On their entire lower-digit locus, the eleventh-layer row-28 carry is \(-r^3\bmod 11\), independent of every higher digit.

### Exact scope and proof

Set \(p=11\), use twist \(1\), gauge \(x_2=1\), and number rows and coordinates from zero. The free coordinates are \(x_{27},\ldots,x_{31}\). The unreduced chart is
\[
h=h_*+p^3u,\qquad h_*=(3139,6292,1009,1001,2585).
\]
Its parent has free coordinates \((477,968,1009,1001,1254)\bmod 1331\). All evaluations below use the original 27-unit-row graph in this chart.

Put \(K=(2,7,1,0,0)\), \(E=(7,4,0,1,0)\), \(W=(1,1,0,0,1)\). The tenth-layer row-29 veto leaves only the first-digit locus
\[
u_0=(6,10,0,0,0)+rK+sE+(3r+7)W\pmod p.
\]
The new coefficient identity, with **unreduced** \(3r+7\), is
\[
\boxed{
(F_{28},F_{29},F_{30},F_{31})
\big|_{u=(6,10,0,0,0)+rK+sE+(3r+7)W+pv}
\equiv p^{10}(-r^3,0,0,0)\pmod{p^{11}} .
}
\]
It holds for arbitrary \(v\). Reducing \(3r+7\) to its canonical digit only changes \(v\) by an integral multiple of \(W\).

The implicit graph has integral Taylor coefficients, since its pivot minor is a unit. At precision \(p^{11}\), the residual packet has degree at most three in \(u\). After substituting \(u=u_0+pv\), all tail polynomial coeffi
```

Claim-marker lines:
```text
analysis/index1-single-parent-eleventh-closure/README.md:3: **The literal index-1 parent \((a,b)=(5,0)\) has zero roots modulo \(11^{11}\).** The simple and double singular strata both have zero lifts. One original equation gives the obstruction across both strata. On their entire lower-digit locus,
```

**pass1**
```json
{
 "route": "PADIC_LIFTS",
 "route_proposal": null,
 "subroute": "index-1 a=5 b=0 eleventh veto",
 "headline": "At the pinned (5,0) parent the actual row-28 cubic veto covers both surviving tenth-layer strata independently of every higher digit.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPERSEDED",
 "depends_on_prs": [
  584
 ],
 "supersedes": [],
 "superseded_by": [
  590
 ],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "simple-stratum row-28 carry",
   "value": "6"
  },
  {
   "name": "double-stratum row-28 carry",
   "value": "3"
  }
 ],
 "verification": "INDEPENDENT_REPLAY",
 "verification_refs": [
  "#590"
 ],
 "confidence": "HIGH",
 "notes": "#590 independently certifies the same b=0 carry within a complete line-wide veto, via a shared graph built from #584.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/index1-single-parent-eleventh-closure/README.md",
   "quote": "The simple and double singular strata both have zero lifts."
  },
  {
   "line": 3,
   "path": "analysis/index1-single-parent-eleventh-closure/README.md",
   "quote": "independent of every higher digit."
  }
 ]
}
```

**pass2**
```json
{
 "route": "PADIC_LIFTS",
 "route_proposal": null,
 "subroute": "index-1 eleventh-layer closure",
 "headline": "A uniform cubic row-28 veto and the earlier discriminant obstruction rule out every eleventh-layer child of the single native index-1 parent (5,0).",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  584
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "parent",
   "value": "(5,0)"
  },
  {
   "name": "failure modulus",
   "value": "11^{11}"
  },
  {
   "name": "root count",
   "value": "zero"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Principal result is the native lift failure for a single parent, supported by a coefficientwise obstruction on both remaining strata. Other b parents stay open.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/index1-single-parent-eleventh-closure/README.md",
   "quote": "**The literal index-1 parent \\((a,b)=(5,0)\\) has zero roots modulo \\(11^{11}\\).** The simple and double singular strata both have zero lifts. One original equation gives the"
  },
  {
   "line": 33,
   "path": "analysis/index1-single-parent-eleventh-closure/README.md",
   "quote": "Together with the regular veto, this closes the specified mod-\\(1331\\) parent. The conclusion gives no coverage of the other \\(b\\)-parents."
  }
 ]
}
```

## PR #623: Prove the last native X8 rank-one head has no tenth-layer roots
https://github.com/Samsen879/a303656/pull/623 | head 29b42ceae97f | created 2026-11-30 | disputed fields: claim_type

Main document: `analysis/index1-x8-s9-tenth-closure/README.md`

```text
# Uniform original row-31 obstruction closes the last X8 rank-one head

**The literal \(X=8,s=9\) sibling first fails at \(11^{10}\).** Every ninth-layer root in that head has the same original row-31 carry, \(10\bmod 11\). Its \(11^{18}\) ninth-layer roots therefore have no tenth-layer children. The veto comes from this sibling’s own original evaluator.

### Uniform row-31 veto

Use frozen catalog index 1, twist \(1\), gauge \(x_2=1\), and the unreduced rank-one chart from the predecessor. Set \(p=11\). The earlier gates fix \((q,d,r)=(2,6,8)\). Write \(v_0(j)\) for the literal first-digit section, and write \(v=v_0(j)+pw+p^2z\), where \(z\) includes all higher free digits.

The new coefficient identity on the original-coordinate graph is
\[
F_{31}(v)\equiv
p^9\bigl(5+4j+(3,-4,-5,-5,1)\cdot w\bigr)
\pmod{p^{10}}.
\]
The coefficient check uses **126 degree-four Newton nodes** at fixed \(X=8,s=9\). The free-coordinate change is scaled by \(p^2\), so terms of degree five already vanish modulo \(p^{10}\). All row-31 coefficients are divisible by \(p^8\). After substituting \(v_0(j)+pw+p^2z\), the \(w\)-dependence is therefore linear and the \(z\)-dependence vanishes. Five \(j\)-nodes certify the constant term and four nodes per coordinate certify the slopes.

After the predecessor’s head and seventh-layer row-28 pivots, \(w=w_*(j)+lR+mE\). The displayed linear functional annihilates both \(R\) and \(E\). On the literal pivot section \(w_*(j)\), its value is \(5-4j\bmod p\) for e
```

Claim-marker lines:
```text
analysis/index1-x8-s9-tenth-closure/README.md:1: # Uniform original row-31 obstruction closes the last X8 rank-one head
```

**pass1**
```json
{
 "route": "PADIC_LIFTS",
 "route_proposal": null,
 "subroute": "index-1 X8 last rank-one tenth veto",
 "headline": "The uniform original row-31 carry eliminates every tenth-layer child above the sole X=8 ninth-positive parent.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  598,
  602,
  605,
  608,
  615
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "ninth roots in last parent",
   "value": "11^{18}"
  },
  {
   "name": "row-31 carry",
   "value": "10"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Uses the parent's own unreduced ninth-layer section. The X=3 line is separate.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/index1-x8-s9-tenth-closure/README.md",
   "quote": "Every ninth-layer root in that head has the same original row-31 carry"
  },
  {
   "line": 3,
   "path": "analysis/index1-x8-s9-tenth-closure/README.md",
   "quote": "have no tenth-layer children."
  }
 ]
}
```

**pass2**
```json
{
 "route": "PADIC_LIFTS",
 "route_proposal": null,
 "subroute": "index-one tenth-layer extinction",
 "headline": "A uniform nonzero original row-31 carry prevents all ninth-layer roots of the frozen X8,s9 rank-one head from lifting to layer ten.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  176,
  615
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "ninth-layer roots",
   "value": "11^{18}"
  },
  {
   "name": "row-31 carry",
   "value": "10"
  },
  {
   "name": "Newton nodes",
   "value": "126"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Coefficient identities prove whole-head extinction, with native finite controls; the other head and entire seed are outside scope.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/index1-x8-s9-tenth-closure/README.md",
   "quote": "**The literal \\(X=8,s=9\\) sibling first fails at \\(11^{10}\\).** Every ninth-layer root in that head has the same original row-31 carry, \\(10\\bmod 11\\). Its \\(11^{18}\\) ninth-layer"
  },
  {
   "line": 17,
   "path": "analysis/index1-x8-s9-tenth-closure/README.md",
   "quote": "After the predecessor’s head and seventh-layer row-28 pivots, \\(w=w_*(j)+lR+mE\\). The displayed linear functional annihilates both \\(R\\) and \\(E\\). On the literal pivot section \\(w_*(j)\\), its"
  },
  {
   "line": 23,
   "path": "analysis/index1-x8-s9-tenth-closure/README.md",
   "quote": "Run `python3 -B verify.py rankone9.py rankone8.py rankone7.py rankone56.py seed.py FROZEN_DIR` with the pinned [#615 ninth replay](https://github.com/Samsen879/a303656/blob/9e160c8db7bf3d11bcf82ab03851eadcb07746c9/analysis/index1-scoped-ninth-layer-rankone/verify.py) and its dependencies. The predecessor checks the frozen source"
  }
 ]
}
```

## PR #632: Verify four X=3 tenth-layer exclusions and one original root
https://github.com/Samsen879/a303656/pull/632 | head 6a9dfe1b970e | created 2026-11-30 | disputed fields: polarity

Main document: `analysis/r12-index1-x3-tenth-vetoes/proof.md`

```text
**Four of the eleven \(X=3\) ninth-layer subfibres have no tenth-layer lifts.** A uniform original row-30 carry excludes all their ninth-layer roots. A different subfibre, \((s,r,y)=(0,6,2)\), contains a verified full original-coordinate root modulo \(11^{10}\).

### Exact scope

This uses the frozen index-1, twist-one, \(x_2=1\) rank-one chart with \(X=3\) and the literal unreduced \(10X+28\) section. Here \(y\) is the eighth-layer quadratic’s derivative in the preceding replay. Set \(p=11\).

| Subfibre \((s,r,y)\) | Original row-30 carry \(F_{30}/p^9\bmod p\) | Tenth-layer result |
|---|---:|---|
| \((6,2,8)\) | \(10\) | Zero roots |
| \((8,0,5)\) | \(8\) | Zero roots |
| \((8,5,8)\) | \(7\) | Zero roots |
| \((9,5,0)\) | \(8\) | Zero roots |
| \((0,6,2)\) | \(0\) | One full root verified. Total open. |

Row 30 vanishes throughout the earlier sections of the other six subfibres, \((0,2,0),(5,4,1),(6,0,4),(6,8,2),(7,10,0),(9,7,0)\). Their full tenth-layer status remains open.

### Why the veto covers a whole subfibre

The **420 weighted Newton nodes** recover original row 30 modulo \(p^{10}\), with weights \((1,2,2,2,2,2)\) in \((s,v)\). The recovered coefficients are divisible by \(p^7\), and the raw values match the ninth-layer evaluator at these nodes.

Write \(v=v_0+pw+p^2z+\cdots\) in the predecessor’s chart. For \(A=F_{30}/p^7\), the expansion modulo \(p^3\) retains the first derivative on \(z\) and the second-order term on \(w\). At every literal first digit \(v_0\) 
```

**pass1**
```json
{
 "route": "PADIC_LIFTS",
 "route_proposal": null,
 "subroute": "index-1 X3 scoped tenth-layer vetoes",
 "headline": "Four complete X=3 ninth-layer subfibres fail at layer ten by a uniform row-30 carry, while a fifth subfibre has one verified original tenth-layer root.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  598,
  602,
  605,
  608,
  617
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "excluded subfibres",
   "value": "Four"
  },
  {
   "name": "first vetoed subfibre carry",
   "value": "10"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The finite vetoes and one existence check are supported. Seven full tenth-layer counts are left open here and completed in #636.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/r12-index1-x3-tenth-vetoes/proof.md",
   "quote": "A uniform original row-30 carry excludes all their ninth-layer roots."
  },
  {
   "line": 13,
   "path": "analysis/r12-index1-x3-tenth-vetoes/proof.md",
   "quote": "One full root verified. Total open."
  }
 ]
}
```

**pass2**
```json
{
 "route": "PADIC_LIFTS",
 "route_proposal": null,
 "subroute": "index-1 rank-one X=3 subfibres",
 "headline": "Four of eleven specified ninth-layer subfibres have no tenth lift, while a full original-coordinate root verifies survival in a different subfibre.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  598,
  602,
  605,
  608,
  617
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "excluded subfibres",
   "value": "Four"
  },
  {
   "name": "size of specified chart",
   "value": "eleven"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Only four vetoes are certified. A root in a fifth chart confirms its survival at layer ten.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/r12-index1-x3-tenth-vetoes/proof.md",
   "quote": "have no tenth-layer lifts"
  },
  {
   "line": 27,
   "path": "analysis/r12-index1-x3-tenth-vetoes/proof.md",
   "quote": "The replay evaluates all 33 original equations at it."
  }
 ]
}
```

## PR #649: Reduce the Gaussian displacement sector while retaining both parities
https://github.com/Samsen879/a303656/pull/649 | head f2dddbb69c5a | created 2026-11-30 | disputed fields: route

Main document: `analysis/r12-gaussian-sector-two-parities/proof.md`

```text
**可以把所有真分解推入同一个窄扇区，前提是保留两种位移奇偶。** 完整扇区是 \(K>0,\ 2|J|\le K\)。两个精确整数反控表明，只保留其中一种奇偶，会漏掉确有坐标的例子。这一结果缩小 [#640 的整数圆](https://github.com/Samsen879/a303656/pull/640/files) 的搜索范围，复杂度指数不变。第十个冻结正项仍未取得。

### 最小角差与精确回代

设 \(N(g)=A,\ N(w)=B=5A-4\)，其中 \(N\) 为高斯范数。令
\[
\pi=1+2i,\quad X=\pi g,\quad d=w-X,\quad H=N(d)/2,\quad
K+iJ=X\bar w .
\]
由于 \(A,B\) 都是奇数，\(d\) 的两坐标同奇偶，故 \(H\) 是整数。直接计算得到
\[
K=5A-2-H,\qquad J^2+(H+2)^2=10AH,\qquad K^2+J^2=5AB.
\]
旧的整数半位移 \(E=N(d/2)\) 对应偶数 \(H=2E\)。若 \(d\) 的两坐标都奇，则 \(H\) 为奇数。

对任意一对**已经固定**的真分解，可独立使用单位和共轭，使两者的辐角先落在 \([0,\pi/4]\)。令两角之差的绝对值为 \(s\)，用共轭选取差 \(+s\)。再将 \(w\) 转过 \(\pi/2\)，相对角就变成 \(s-\beta\)，其中 \(\beta=\arctan(1/2)>\pi/8\)。由于 \(0\le s\le\pi/4<2\beta\)，有 \(|s-\beta|\le\beta\)，即 **\(K>0,\ 2|J|\le K\)**。若要计算固定分解的精确最小位移，只需遍历两个独立共轭，并取点积实部、虚部绝对值的最大者作为 \(K_{\max}\)。最小 \(H\) 即 \(5A-2-K_{\max}\)。

在原冻结指数满足 \(v_{79}(A)=2h\) 时，令 \(q=79^h,\ a=A/q^2\)。惰性迫使 \(q\mid K,J,H+2\)。因此只需查
\[
C^2+D^2=5aB,\qquad C>0,\qquad 0\le2D\le C,
\quad\text{其中 } C=K/q,\ D=|J|/q .
\]
横坐标 \(D\) 的上限可取 \(\lfloor\sqrt{aB}\rfloor\)，相比原第一八分之一的 \(\lfloor\sqrt{5aB/2}\rfloor\) 是常数级缩小。每个命中都给出 \(H=5A-2-qC\)。

**奇数 \(H\) 的回代也能直接给整数坐标。** 给定正整数 \(H\) 和整数 \(J\) 满足平方式，若 \(H\) 为奇数，取 \(r=J/2\bmod H\) 并令
\[
e=\gcd_{\mathbb Z[i]}(H,r-i),\qquad d=(1+i)e .
\]
平方式给出 \(r^2\equiv-1\bmod H\)。映射 \(i\mapsto r\bmod H\) 的核有指数 \(H\)，故 \(N(e)=H\)。设 \(V=-(H+2)+iJ\)。在 \(\bar e\) 的商环里 \(i\mapsto-r\)，所以 \(V\equiv-2-2r^2=0\)。又因 \(H,J\) 都奇，\(1-i\mid V\)，且该因子与 \(\bar e\) 互素。于是 \(X=V/\bar d\) 是高斯整数。若 \(H\) 为偶数，改用 \(e=\gcd(H/
```

**pass1**
```json
{
 "route": "NATIVE_MISC",
 "route_proposal": null,
 "subroute": "Gaussian displacement parity sector",
 "headline": "A uniform Gaussian angle reduction sends all norm-pair decompositions into a common narrow sector once both displacement parities are retained.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  640
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "frozen valuation at 79",
   "value": "v_{79}(A)=2"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The sector reduction is primary; parity examples preclude narrowing it by dropping a parity.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/r12-gaussian-sector-two-parities/proof.md",
   "quote": "完整扇区是 \\(K>0,\\ 2|J|\\le K\\)。"
  },
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "neither parity may be discarded inside the reduced sector."
  }
 ]
}
```

**pass2**
```json
{
 "route": "PELL_JR",
 "route_proposal": null,
 "subroute": "Gaussian displacement on frozen Pell track",
 "headline": "Unit and conjugation symmetries reduce all Gaussian norm pairs to a narrow sector, with exact recovery in both displacement parities and controls showing both are necessary.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  640
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "narrow sector",
   "value": "2|J|\\le K"
  },
  {
   "name": "odd-only control parameter",
   "value": "364"
  },
  {
   "name": "even-only control parameter",
   "value": "848"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The principal output is the sector reduction and recovery, not a tenth frozen norm. The parity countercontrols are genuine ambient pairs off the frozen orbit.",
 "evidence": [
  {
   "line": 16,
   "path": "analysis/r12-gaussian-sector-two-parities/proof.md",
   "quote": "即 **\\(K>0,\\ 2|J|\\le K\\)**。若要计算固定分解的精确最小位移，只需遍历两个独立共轭，并取点积实部、虚部绝对值的最大者作为 \\(K_{\\max}\\)。"
  },
  {
   "line": 25,
   "path": "analysis/r12-gaussian-sector-two-parities/proof.md",
   "quote": "**奇数 \\(H\\) 的回代也能直接给整数坐标。** 给定正整数 \\(H\\) 和整数 \\(J\\) 满足平方式，若 \\(H\\) 为奇数，取 \\(r=J/2\\bmod H\\) 并令"
  },
  {
   "line": 37,
   "path": "analysis/r12-gaussian-sector-two-parities/proof.md",
   "quote": "| 364 | \\((1015,1716)\\)、\\((401,4440)\\) | 只有奇数 |"
  },
  {
   "line": 38,
   "path": "analysis/r12-gaussian-sector-two-parities/proof.md",
   "quote": "| 848 | \\((1665,4336)\\)、\\((10215,1876)\\) | 只有偶数 |"
  }
 ]
}
```

## PR #662: Charge adaptive period absorption by physical and effective row depth
https://github.com/Samsen879/a303656/pull/662 | head b2d88010ce2c | created 2026-11-30 | disputed fields: polarity

Main document: `analysis/r12-adaptive-depth-weighted-period/proof.md`

```text
**#657 的额外 \(p\) 因子可以按实际行深收费。** 若物理行没有深度二，高度上界中的模数指数从 \(1/2\) 降为 \(1/3\)。若连**有效深度二**也没有，则降为 \(1/4\)。这两个说法有实质区别，因为惰性行的深度三与深度二在所有整数标签上的否决集合完全相同。固定 \(K\) 时，这些是有限窗口界，而完整证书没有可用来实现锐指数的无界高度族。 [#657 的吸收与原统一收费](https://github.com/Samsen879/a303656/pull/657/files)

### 按实际支付收费

沿用 #657 的 \(\rho=\min(c-e_3,d)\)、头步长 \(G_0\) 和棋盘边长 \(T=2KJ^2\)。在吸收行 \(p\) 时，令 \(b\) 为补足模 \(p\) 相对阶并修正旧行奇偶后，新行的最早提升深度。令 \(s=\min(v_p(a_p-H),e_p)\)，零余量取 \(s=e_p\)。只有在
\[
b\ \text{为奇数},\qquad b<e_p,\qquad s\ge b
\]
时才需要额外乘 \(p\)。若 \(s<b\)，原来的可见偶赋值支配整个棋盘。若 \(b\ge e_p\)，整行读数恒定。若 \(b\) 为偶数，则保留原来的仿射避类。

因此，对完整证书，沿任一合法吸收路径走到第一次超出指数边界，有
\[
\rho<G_0T^{4K+1}\prod_{\text{这条路径实际支付的 }p}p.
\]
否则每轮都能放下棋盘，吸收终止后就有一个较早标签通过全部物理行。每个实际支付的因子恰为 \((p^{e_p})^{1/e_p}\)。若 \(M_2,M_3,M_{\ge4}\) 分别为三组 reserve 行的物理模数乘积，就得到
\[
\boxed{\rho<G_0T^{4K+1}M_2^{1/2}M_3^{1/3}M_{\ge4}^{1/4}.}
\]
端点剩余量为单位的行可以从右边各乘积中剔除，因为它们不会支付额外 \(p\)。

对奇惰性素数，深度 \(2j+1\) 与 \(2j\) 的拒绝判据完全一致。低于 \(2j\) 的赋值两边都可见。整除 \(p^{2j}\) 时，较深一边只会看见偶赋值 \(2j\) 或零余量，两者均通过。由此可先把每条行截到偶数的有效深度。若只禁止**物理**深度二，精确优化问题等价于在这个偶深目录中对每条有效深度二行额外收费一个 \(p\)。若禁止**有效**深度二，则这样的行必须从目录中删除。

**锐性的范围。** #633 已对任意头深、任意 reserve 深度证明，完整证书必须满足 \(\log_5^* d\le K+\log_5^*(72576K)\)。所以固定 \(K\) 时 \(d\) 有统一上界，\(\rho\le d\) 无法趋于无穷。上述 \(1/2,1/3,1/4\) 不是可由固定 \(K\) 完整证书族实现的渐近锐指数。这不限制 \(d\) 固定而 \(c\) 增长时的全部整数高度。 [#633 的任意深度指数上界](https://github.com/Samsen879/a303656/pull/633/files)

### 完整证书的价格控制

在固定整数 \(n=610802\) 和 \(H=2312=3^7+5^3\) 上，\(n-H=69^2+777^2\)。同一证书覆盖全部 37 个更早数值标签。头取 \(2^{10},3^4\)，reserve primes 为 \(7,11,23,59\)
```

**pass1**
```json
{
 "route": "NATIVE_MISC",
 "route_proposal": null,
 "subroute": "depth-weighted absorption costs",
 "headline": "Charging only the paid prime at its physical depth improves the sufficient survivor window and distinguishes physical depth three from effective depth two.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  633,
  657
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "general exponent",
   "value": "1/2"
  },
  {
   "name": "without physical depth-two rows",
   "value": "1/3"
  },
  {
   "name": "without effective depth-two rows",
   "value": "1/4"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The sharper necessary costs do not furnish asymptotically sharp fixed-reserve exponents; the scalar single-step pressure fixture has different quantifiers.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/r12-adaptive-depth-weighted-period/proof.md",
   "quote": "高度上界中的模数指数从 \\(1/2\\) 降为 \\(1/3\\)。"
  },
  {
   "line": 23,
   "path": "analysis/r12-adaptive-depth-weighted-period/proof.md",
   "quote": "无法趋于无穷。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "NATIVE_MISC",
 "route_proposal": null,
 "subroute": "adaptive native modulus charging",
 "headline": "Charging period absorption at actual paid depths improves survivor-height exponents when physical or effective depth-two rows are absent.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  657
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "previous exponent",
   "value": "1/2"
  },
  {
   "name": "no physical depth two",
   "value": "1/3"
  },
  {
   "name": "no effective depth two",
   "value": "1/4"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The bound concerns a finite window, with no sharp global fixed-K exponent or integer witness asserted.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/r12-adaptive-depth-weighted-period/proof.md",
   "quote": "**#657 的额外 \\(p\\) 因子可以按实际行深收费。** 若物理行没有深度二，高度上界中的模数指数从 \\(1/2\\) 降为 \\(1/3\\)。若连**有效深度二**也没有，则降为 \\(1/4\\)。这两个说法有实质区别，因为惰性行的深度三与深度二在所有整数标签上的否决集合完全相同。固定 \\(K\\) 时，这些是有限窗口界，而完整证书没有可用来实现锐指数的无界高度族。 [#657 的吸收与原统一收费](https://github.com/Samsen879/a303656/pull/657/files)"
  },
  {
   "line": 15,
   "path": "analysis/r12-adaptive-depth-weighted-period/proof.md",
   "quote": "否则每轮都能放下棋盘，吸收终止后就有一个较早标签通过全部物理行。每个实际支付的因子恰为 \\((p^{e_p})^{1/e_p}\\)。若 \\(M_2,M_3,M_{\\ge4}\\) 分别为三组 reserve 行的物理模数乘积，就得到"
  },
  {
   "line": 17,
   "path": "analysis/r12-adaptive-depth-weighted-period/proof.md",
   "quote": "\\boxed{\\rho<G_0T^{4K+1}M_2^{1/2}M_3^{1/3}M_{\\ge4}^{1/4}.}"
  }
 ]
}
```

## PR #761: Prove saturation of the native inverse-difference energy
https://github.com/Samsen879/a303656/pull/761 | head 33e20b645068 | created 2026-11-30 | disputed fields: route

Main document: `analysis/r12-balanced-literal-collision-energy-saturation/README.md`

```text
# Saturation of the physical inverse-difference energy

Continues #757. There is a lower bound at original hard support for the unweighted cross-modulus collision energy, plus a contrasting mean-square result for explicit quadratic twists. The actual untwisted sum is not bounded by the twist average.

**原始跨 \(Q\) 碰撞矩的 \(T^2\) 项不能省掉一个幂。** 在完整辅素数硬边界上，即使要求四个大素数互异、四个辅素数互异，且两个有理逆差相隔至少 \(X^{-\kappa}/(UP)\)，仍有 \(\gg T^2/(\log X)^{10}\) 个真正同时模 \(q,w\) 的碰撞。这里 \(T=(UP)^2\)。我也验证了一个 Gauss 加权均方界。它能控制明确的二次相位族中的绝大多数成员，原生无附加相位的成员仍未解决。

## 1. 远离有理重合的原生碰撞

沿用 \(Q=qw\asymp N\)、\(U,V,q,w\asymp X^{\sigma/4}\)，其中 \(16/15<\sigma<12/11\)。取辅素数完整硬边界 \(P\asymp X^{3/5-\sigma/2}\)，记 \(B=UP\)。用四个互不相交的固定比例核心区间，使 \(xy<Q\)，并取原匹配 \(\{xy,Q\}\)。可取 \(p\in[0.65,0.70]X^{3/5-\sigma/2}\)，使每项满足 \(1\le Z/(xyp)<2\) 且 \(Z/Q\ge1\)。因此原第一硬系数精确等于 \(1\)。

设 \(m=xp,m'=x'p'\)，对固定 \(Q\) 取原大差、本原地址
\[
\Delta_Q(m,m')=\bar m-\bar m'\pmod Q.
\]
保留 \(x\ne x'\)、\(p\ne p'\)、\(\gcd(m'-m,Q)=1\) 及上一轮的大差截断。对任意固定充分小的 \(\kappa>0\)，有
\[
\#\left\{(Q,m,m',n,n'):
\begin{array}{l}
\Delta_Q(m,m')=\Delta_Q(n,n'),\\
\text{四个大素数互异，四个辅素数互异},\\
\big|(1/m-1/m')-(1/n-1/n')\big|>X^{-\kappa}/B
\end{array}\right\}
\gg \frac{B^4}{(\log X)^{10}}.
\tag{1}
\]
这也可落实到原加权行。固定合法的 \(y\) 和一个小常数倍自然频带中的素数 \(j\)，使 \(j>p,p'\)。将 \(m\) 限在一个实际模 \(M\) 余类，使原低模相位在该行共同保留。两个真实窗变换的相位都很小，原归一化幅度有固定正下界。因此 (1) 中的碰撞在该加权行里仍给同阶正实部。 [原双非主谱设置](https://github.com/Samsen879/a303656/pull/753) · [固定模素数定理](https://www.cambridge.org/core/books/abs/multiplicative-number-theory-i/primes-in-arithm
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "inverse-difference collision energy",
 "headline": "The native cross-modulus collision energy attains the quadratic scale up to logarithms even away from rational equality, while quadratic-twist averaging leaves the untwisted member open.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  753,
  757
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The hard-weight collision lower bound is the main barrier. The mean-square cancellation is confined to most twists.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r12-balanced-literal-collision-energy-saturation/README.md",
   "quote": "Continues #757. There is a lower bound at original hard support for the unweighted cross-modulus collision energy, plus a contrasting mean-square result for explicit quadratic"
  },
  {
   "line": 5,
   "path": "analysis/r12-balanced-literal-collision-energy-saturation/README.md",
   "quote": "**原始跨 \\(Q\\) 碰撞矩的 \\(T^2\\) 项不能省掉一个幂。** 在完整辅素数硬边界上，即使要求四个大素数互异、四个辅素数互异，且两个有理逆差相隔至少 \\(X^{-\\kappa}/(UP)\\)，仍有 \\(\\gg T^2/(\\log X)^{10}\\) 个真正同时模 \\(q,w\\) 的碰撞。这里 \\(T=(UP)^2\\)。我也验证了一个 Gauss 加权均方界。它能控制明确的二次相位族中的绝大多数成员，原生无附加相位的成员仍未解决。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "BOOLEAN_SIEVE",
 "route_proposal": null,
 "subroute": "native inverse-difference collisions",
 "headline": "Unweighted inverse-difference energy saturates the hard-support collision bound away from rational equality, even with distinct primes on both pairs.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  757
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "A secondary weighted Gauss mean-square result works for most explicit twists and leaves the actual zero twist open.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r12-balanced-literal-collision-energy-saturation/README.md",
   "quote": "unweighted cross-modulus collision energy"
  },
  {
   "line": 66,
   "path": "analysis/r12-balanced-literal-collision-energy-saturation/README.md",
   "quote": "多数结论没有控制"
  }
 ]
}
```

## PR #853: Count every surviving index14 j9 hyperbola branch at 11^18
https://github.com/Samsen879/a303656/pull/853 | head 97287deacad4 | created 2026-11-30 | disputed fields: polarity

Main document: `analysis/index14_j9_p18_hyperbola_branches/README.md`

```text
**交点 \((6,2)\) 的十条双曲线分支全部通过 \(11^{18}\)。每条恰有 \(11^{43}\) 个原坐标根，合计 \(10\cdot11^{43}\)。** 稀疏与密集展开独立得到同一份第十八层系数账本，SHA-256 为 `871990a2dcae546c7fa7a008a26e4c9737775b2e5f54bdda80346039ff8697f3`。

范围是冻结 index 14、\(j=9\)、twist one、\(x_0=1\)、标签 \((1740,1722,1688,1362)\)，以及 #839 源图中 \(\alpha=(1,47,9,0)\)、首位键 \((8,10,3,0,5)\)、未约化中心 \(X=(41,32,3,0,5)\) 的交点。交点截面索引为 \((4,6,1,0,\ldots,0)\)。计数仅适用于该源图的交点。 [#839 冻结截面](https://github.com/Samsen879/a303656/blob/dd794f641d1804f32b78d16e15cf6cea6e12ca3d/analysis/index14_j9_p17_two_blocks/replay9_p17.py)

### 公共消元与精确计重

记 \(p=11\)。在第十七层，令 \(\lambda=A\cdot t+3\in\mathbb F_p^\times\)。固定 \(\lambda\) 后，原第 28 行的双曲线给出两个仿射条件
\[
A\cdot t=\lambda-3,\qquad B\cdot t=8/\lambda-8.
\]
前两列的行列式为 \(-2\)，唯一解出 \(t_0,t_1\)。旧单位门再唯一解出 \(t_{20}\)。以 \(z_0,\ldots,z_{17}\) 表示余下的 18 个参数，并加入四个下一 \(\theta\) 位，得到 22 参数第十八层截面。

在十张截面上均逐系数核对到原 \(F_{29},F_{30},F_{31}\equiv0\pmod{p^{18}}\)。投影门只剩 \(7z_{21}+R_\lambda\) 和原 \(H_\lambda=F_{28}/p^{17}\bmod p\)。\(R_\lambda,H_\lambda\) 均不含 \(z_{21}\)。原第 28 行的公共消元判据为
\[
\begin{aligned}
H_\lambda(z+h(4e_0+e_1))-H_\lambda(z)
 &=9(\lambda-3/\lambda)h &&(\lambda\ne5,6),\\
H_5(z+he_0)-H_5(z)&=h,\\
H_6(z+he_0)-H_6(z)&=-h.
\end{aligned}
\]
第一式通过检查二次 Hessian 杀掉 \(4e_0+e_1\)，再核对线性斜率得到。其余两支的二次部分为零。因此每支先沿所示方向唯一解原第 28 行，再唯一解 \(z_{21}\)，恰有 \(p^{20}\) 个场参数解。

计算在 \(Q=F_{\rm tail}/p^4\bmod p^{14}\) 中完成。五个自由输入以 \(p^2v\) 进入原坐标，正规单位块唯一恢复其余 27 个坐标。因此固定图在 \(v\) 中只需总次数至 8 的 Newton 项。写 \(v=X+pu\) 后，次数 \(d\ge2\) 的系数含 \(p^{3d-4}\)。五次项必须保留到 \(p^{14}\)，六次项从 \(p^{14}
```

**pass1**
```json
{
 "route": "PADIC_LIFTS",
 "route_proposal": null,
 "subroute": "index 14 j9 specified chart",
 "headline": "Every hyperbola branch of the fixed intersection block lifts to eighteenth precision with the same exact weight.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEUTRAL",
 "status": "SUPPORTING",
 "depends_on_prs": [
  839,
  833,
  823,
  771,
  845
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "roots per branch",
   "value": "11^{43}"
  },
  {
   "name": "total roots",
   "value": "10\\cdot11^{43}"
  }
 ],
 "verification": "INDEPENDENT_REPLAY",
 "verification_refs": [
  "#876 dense eighteenth-layer coefficient readback"
 ],
 "confidence": "HIGH",
 "notes": "",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/index14_j9_p18_hyperbola_branches/README.md",
   "quote": "**交点 \\((6,2)\\) 的十条双曲线分支全部通过 \\(11^{18}\\)。每条恰有 \\(11^{43}\\) 个原坐标根，合计 \\(10\\cdot11^{43}\\)。** 稀疏与密集展开独立得到同一份第十八层系数账本，SHA-256 为 `871990a2dcae546c7fa7a008a26e4c9737775b2e5f54bdda80346039ff8697f3`。"
  },
  {
   "line": 3,
   "path": "analysis/index14_j9_p18_hyperbola_branches/README.md",
   "quote": "范围是冻结 index 14、\\(j=9\\)、twist one、\\(x_0=1\\)、标签 \\((1740,1722,1688,1362)\\)，以及 #839 源图中 \\(\\alpha=(1,47,9,0)\\)、首位键 \\((8,10,3,0,5)\\)、未约化中心 \\(X=(41,32,3,0,5)\\) 的交点。交点截面索引为 \\((4,6,1,0,\\ldots,0)\\)。计数仅适用于该源图的交点。 [#839 冻结截面](https://github.com/Samsen879/a303656/blob/dd794f641d1804f32b78d16e15cf6cea6e12ca3d/analysis/index14_j9_p17_two_blocks/replay9_p17.py)"
  }
 ]
}
```

**pass2**
```json
{
 "route": "PADIC_LIFTS",
 "route_proposal": null,
 "subroute": "index-14 j9 hyperbola intersection",
 "headline": "All ten branches of a frozen index-14 j9 intersection lift through layer eighteen and each contributes exactly the stated power of 11.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  839,
  845
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "intersection coordinates",
   "value": "(6,2)"
  },
  {
   "name": "total roots",
   "value": "10\\cdot11^{43}"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The source-chart intersection is the full scope. Other blocks are handled by the cited earlier exclusion.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/index14_j9_p18_hyperbola_branches/README.md",
   "quote": "**交点 \\((6,2)\\) 的十条双曲线分支全部通过 \\(11^{18}\\)。每条恰有 \\(11^{43}\\) 个原坐标根，合计 \\(10\\cdot11^{43}\\)。** 稀疏与密集展开独立得到同一份第十八层系数账本，SHA-256 为 `871990a2dcae546c7fa7a008a26e4c9737775b2e5f54bdda80346039ff8697f3`。"
  },
  {
   "line": 3,
   "path": "analysis/index14_j9_p18_hyperbola_branches/README.md",
   "quote": "范围是冻结 index 14、\\(j=9\\)、twist one、\\(x_0=1\\)、标签 \\((1740,1722,1688,1362)\\)，以及 #839 源图中 \\(\\alpha=(1,47,9,0)\\)、首位键 \\((8,10,3,0,5)\\)、未约化中心 \\(X=(41,32,3,0,5)\\) 的交点。交点截面索引为 \\((4,6,1,0,\\ldots,0)\\)。计数仅适用于该源图的交点。 [#839 冻结截面](https://github.com/Samsen879/a303656/blob/dd794f641d1804f32b78d16e15cf6cea6e12ca3d/analysis/index14_j9_p17_two_blocks/replay9_p17.py)"
  }
 ]
}
```

## PR #969: Classify all fourteenth-layer lifts for the fixed native K9(1) key
https://github.com/Samsen879/a303656/pull/969 | head 0c806e49fafc | created 2026-11-30 | disputed fields: polarity

Main document: `analysis/native-j9-k91-p14-complete/README.md`

```text
# Native fixed key K9(1): complete fourteenth-layer partition

**\(K_9(1)\) 的第十四层已完整分类。** 在冻结的 index 14、\(j=9\)、twist one、\(x_0=1\) 原式中，键 \(K_9(1)=(1,4,0,8,9)\) 的第十三层根全部来自同一四次祖系。该祖系的十一张子图中，只有 \(s=6\) 能升到 \(11^{14}\)。精确原坐标根数是
\[
N_{14}\bigl(K_9(1)\bigr)=231\cdot11^{38}
=864040333574268170839705887938941208893311.
\]
原四标签为 \((1740,1722,1688,1362)\)。范围限于这个首位键的固定规范，不涉及其余键、第十五层或整数 Gram 点。

### 共享进位与计重

令 \(p=11\)。从冻结的原 33 行重建 27 个单位枢轴的图。计算原式用模 \(p^{14}\)，计算除过 \(p^4\) 的六行尾门 \(Q\) 用模 \(p^{10}\)。在实际整数截面 \(v=X+pU\)、\(X=(463,257,44,8,9)\) 上，保留原 \(v\) 多项式至六次再平移。平移后 \(U\) 的五次及更高项被 \(p^{10}\) 整除。复验使用 1,848 个加权 Newton 节点。

以下用零起算原行号，写 \(R_i=F_i/p^{13}\pmod p\)。在全部 \(11\cdot121=1,331\) 个旧仿射块上核对了系数，得到：

| 子图 | 块数 | 原行条件 | 每块场参数解数 |
|---|---:|---|---:|
| \(s\ne6\) | 1,210 | \(R_{15}=10(s-6)^2\ne0\) | 0 |
| \(s=6,\ \ell(q)\ne0\) | 110 | 一条平方条件和一条独立仿射条件 | \(p^{13}\) |
| \(s=6,\ \ell(q)=0\) | 11 | 仅一条平方条件 | \(p^{14}\) |

其中 \(q\) 是旧块的原整数截面参数，\(\ell(q)=q_0+q_1+3q_2+1\pmod p\)。在 \(s=6\) 的 15 维场参数 \(t\) 中，
\[
R_{15}=4\bigl(t_0+8t_1+10t_2+10t_3+4t_4+h(q)\bigr)^2,
\qquad h(q)=7[t_0]R_{15}.
\]
用括号内的线性式解出 \(t_0\) 后，\(R_{14}\) 变成仿射式，\(t_5\) 的系数为 \(6\ell(q)\)。当 \(\ell=0\) 时，该仿射式逐系数为零。原行 28–31 在全部块上逐系数为零。

计重来自真实坐标。每个场参数解固定五条自由方向的 \(\theta\) 到 \(p^4\) 位，实际 \(\theta\) 取模 \(p^{10}\)。从 \(p^5\) 位起，五个方向各有五个自由高位。整数图对这五个方向是仿射的，改变其 \(p^5\) 位使 \(U\) 的变化落在 \(p^6\)，二次反馈落在 \(p^{12}\)。脚本在五个基方向上逐系数核对其整个尾门变化为零模 \(p^{10}\)。27 个单位枢轴唯一确定其余坐标，因此每个场参数解恰重 \(p^{25}\)，得到 \((110p^{13}+11p^{14})p^{25}\)。

可迁移的判据是先保留整数截面，再检查**原尾行的
```

**pass1**
```json
{
 "route": "PADIC_LIFTS",
 "route_proposal": null,
 "subroute": "index 14 K9 key censuses",
 "headline": "The exact partition for K9(1) leaves only chart s=6 at the fourteenth layer, with a shared tail-row coefficient test and full chart receipt.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEUTRAL",
 "status": "SUPPORTING",
 "depends_on_prs": [
  771,
  756,
  205
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "old blocks checked",
   "value": "1,331"
  },
  {
   "name": "surviving chart",
   "value": "6"
  },
  {
   "name": "roots",
   "value": "231\\cdot11^{38}"
  }
 ],
 "verification": "INDEPENDENT_REPLAY",
 "verification_refs": [
  "#986 independent two-key dense replay"
 ],
 "confidence": "HIGH",
 "notes": "",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/native-j9-k91-p14-complete/README.md",
   "quote": "**\\(K_9(1)\\) 的第十四层已完整分类。** 在冻结的 index 14、\\(j=9\\)、twist one、\\(x_0=1\\) 原式中，键 \\(K_9(1)=(1,4,0,8,9)\\) 的第十三层根全部来自同一四次祖系。该祖系的十一张子图中，只有 \\(s=6\\) 能升到 \\(11^{14}\\)。精确原坐标根数是"
  },
  {
   "line": 5,
   "path": "analysis/native-j9-k91-p14-complete/README.md",
   "quote": "N_{14}\\bigl(K_9(1)\\bigr)=231\\cdot11^{38}"
  }
 ]
}
```

**pass2**
```json
{
 "route": "PADIC_LIFTS",
 "route_proposal": null,
 "subroute": "index-14 native K9(1) lifts",
 "headline": "Only the s=6 chart of one fixed native K9(1) key reaches the fourteenth layer, yielding its exact original-coordinate root count.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  205,
  756,
  771
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "old affine blocks",
   "value": "1,331"
  },
  {
   "name": "fourteenth-layer root count",
   "value": "231\\cdot11^{38}"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The replay spans the named old blocks in one gauge. Other keys and layer fifteen are open here.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/native-j9-k91-p14-complete/README.md",
   "quote": "**\\(K_9(1)\\) 的第十四层已完整分类。** 在冻结的 index 14、\\(j=9\\)、twist one、\\(x_0=1\\) 原式中，键 \\(K_9(1)=(1,4,0,8,9)\\) 的第十三层根全部来自同一四次祖系。该祖系的十一张子图中，只有 \\(s=6\\) 能升到 \\(11^{14}\\)。精确原坐标根数是"
  },
  {
   "line": 5,
   "path": "analysis/native-j9-k91-p14-complete/README.md",
   "quote": "N_{14}\\bigl(K_9(1)\\bigr)=231\\cdot11^{38}"
  },
  {
   "line": 14,
   "path": "analysis/native-j9-k91-p14-complete/README.md",
   "quote": "以下用零起算原行号，写 \\(R_i=F_i/p^{13}\\pmod p\\)。在全部 \\(11\\cdot121=1,331\\) 个旧仿射块上核对了系数，得到："
  }
 ]
}
```

## PR #977: Give exact Gaussian division and ordinary-height denominator obstructions
https://github.com/Samsen879/a303656/pull/977 | head 4224b8303d2d | created 2026-11-30 | disputed fields: polarity

Main document: `analysis/native-coupled-gaussian-denominator-obstruction/README.md`

```text
# Coupled Gaussian division for two actual native early labels

联立两个原生早标签后，得到一个**精确的高斯除法判据**和两个普通高度排除结果。

- 对任何满足六标记的原生三组整数坐标，两个差向量不能共线。在 \(H<n\le2H\) 内，约分后的高斯方向比分母至少为 \(119\)，所以整数高斯倍数全部排除。
- 在上一轮保留 \(h_1\) 精确估值 \(2\) 的短切向格族内，进一步排除普通高度下的全部分母 \(m\le6000\)。最后一个候选通过模 \(9,127,19427\) 的筛选，却与同一个端点的模 \(16\) 读数冲突。

### 两条原生方程的精确消元

记 \(D_i=(H-h_i)/G\)，把三个归一化高斯坐标写成 \(z,z+2v,z+w\)。六标记中的二进读数保证第一个位移确为 \(2v\)。令
\[
w/v=(r+is)/m,\qquad m>0,\qquad \gcd(m,r,s)=1,\qquad N=\|v\|^2.
\]
写 \(z\bar v=x+iy\)，两个范数差逐式给出
\[
x=D_1/4-N,\qquad
2ms\,y=m^2D_2-mrD_1/2+(2mr-r^2-s^2)N.
\]
当 \(s\ne0\) 时，定义
\[
F=msD_1/2+i(m^2D_2-mrD_1/2),\qquad
A=-2ms+i(2mr-r^2-s^2).
\]
**实际整数坐标的充要条件**是 \(m\mid(r+is)v\) 且
\[
2ms\,\bar v\mid F+AN\quad\text{于 }\mathbb Z[i].
\]
两个商分别给出 \(w,z\)，随后在这个 \(z\) 上检查六标记和高度。行列式同时确定为 \(\det(2v,w)=2sN/m\)。初筛 \(\bar v\mid F\) 较弱，不能代替完整除法。

独立对照采用实际 \(3,5\) 标签 \((206,2,14)\)。在普通高度目标 \(274\)，取 \(v=(1,4)\)、\((r,s,m)=(30,-18,17)\)，重建出的三组坐标为 \((2,8),(4,16),(8,14)\)。同一组标签和比例换成 \(v=(-20,-12)\) 后，\(w\) 仍为整数，\(\bar v\mid F\) 仍通过，但完整除法不给整数 \(z\)。

### 共同端点带来的原生排除

对 \(q=103,131,151\)，端点零标记及惰性给出 \(z\equiv0\bmod q\)，而 \(D_1\) 在这些素数处是单位。所以 \(v\) 可逆、\(q\nmid m\)，并且
\[
r^2+s^2\equiv78706\,m^2\pmod{2037443}.
\]
\(78706\) 在 \(131\) 处是二次非剩余，直接排除 \(s=0\)。二进标记还给出 \(m\) 为奇数、\(r^2+s^2\equiv1\bmod4\)。设 \(X=H/G\)。两个早标签均小于 \(H/100\)，故普通高度下两条位移长度都在 \(0.41\sqrt X\) 与 \(2.45\sqrt X\) 之间，从而 \(r^2+s^2<144m^2\)。在这些必要条件下，首个分母是 \(119\)，筛选正控为 \((m,r,s)=(119,19,272)\)。

短切向格还给出 \(z=-v\bmod9\)、\(z=-2v\bmod19427\)，以及固定的 \(z,v\bmo
```

**pass1**
```json
{
 "route": "NATIVE_MISC",
 "route_proposal": null,
 "subroute": "coupled Gaussian denominator tests",
 "headline": "Two coupled Gaussian divisibilities characterize integer reconstruction and force an ordinary-height denominator of at least 119, with a stronger cutoff in a named family.",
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
   "name": "general denominator floor",
   "value": "119"
  },
  {
   "name": "short-tangent exclusion cutoff",
   "value": "6000"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The denominator 6000 result is scoped to the short-tangent family. Passing the weaker division alone can be a false positive.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/native-coupled-gaussian-denominator-obstruction/README.md",
   "quote": "- 对任何满足六标记的原生三组整数坐标，两个差向量不能共线。在 \\(H<n\\le2H\\) 内，约分后的高斯方向比分母至少为 \\(119\\)，所以整数高斯倍数全部排除。"
  },
  {
   "line": 52,
   "path": "analysis/native-coupled-gaussian-denominator-obstruction/README.md",
   "quote": "Run `python3 -I -S -B verify.py`. This checks actual labels, exact coordinates for a smaller actual-label control, the weaker-divisibility false positive, and the finite denominator"
  }
 ]
}
```

**pass2**
```json
{
 "route": "NATIVE_MISC",
 "route_proposal": null,
 "subroute": "coupled ordinary-height denominators",
 "headline": "Two coupled Gaussian divisibilities enforce a denominator lower bound of 119 at native ordinary height, and the specified short-tangent family excludes denominators through 6000.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "general lower bound",
   "value": "119"
  },
  {
   "name": "short-tangent excluded cutoff",
   "value": "6000"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Principal scope is the low-denominator obstruction for six marked native triples. The stronger cutoff additionally needs the named tangent family.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/native-coupled-gaussian-denominator-obstruction/README.md",
   "quote": "- 对任何满足六标记的原生三组整数坐标，两个差向量不能共线。在 \\(H<n\\le2H\\) 内，约分后的高斯方向比分母至少为 \\(119\\)，所以整数高斯倍数全部排除。"
  },
  {
   "line": 6,
   "path": "analysis/native-coupled-gaussian-denominator-obstruction/README.md",
   "quote": "- 在上一轮保留 \\(h_1\\) 精确估值 \\(2\\) 的短切向格族内，进一步排除普通高度下的全部分母 \\(m\\le6000\\)。"
  },
  {
   "line": 52,
   "path": "analysis/native-coupled-gaussian-denominator-obstruction/README.md",
   "quote": "Run `python3 -I -S -B verify.py`. This checks actual labels, exact coordinates for a smaller actual-label control, the weaker-divisibility false positive, and the finite denominator"
  }
 ]
}
```

## PR #983: Obstruct a split-only denominator family using both original early labels
https://github.com/Samsen879/a303656/pull/983 | head ddf8096c9a11 | created 2026-11-30 | disputed fields: polarity

Main document: `analysis/native-split-only-direction-joint-mod23-veto/README.md`

```text
# A joint local veto on split-only Gaussian directions

构造了一族**只含分裂素数的约分分母**。上一轮的两个内容门在整族上自动通过。用原生两个幂差构造时，整族保留六个物理标记和 \(19427\) 处 \(h_1\) 的精确估值 \(2\)，并有普通实高度的有理解和两条整数位移。然而，**模 \(23\) 排除了这些比例的所有整数共同端点**。不需要增加分母搜索上限。

### 两条差方程的联合排除

写端点为 \(z,z+2v,z+w\)，比例为 \(\rho=w/v\)。设 \(q\) 为奇惰性素数，且 \(\rho\equiv b\in\mathbb F_q\)。若整数坐标存在，消去共同内积后必有
\[
D_2-\frac b2D_1=(b^2-2b)|v|^2\pmod q.
\]
所以，当 \(D_1\ne0\bmod q\) 且 \(b=2D_2/D_1\notin\{0,2\}\bmod q\) 时，这个比例不可能给出整数解。因为右侧强制 \(|v|^2\equiv0\)，惰性又强制 \(v\equiv0\)，与第一条差方程冲突。

原生幂差给出
\[
(D_1,D_2)\equiv(17,4)\pmod{23},\qquad b=14,\qquad b^2-2b\equiv7\pmod{23}.
\]
因此，任何模 \(23\) 可读且等于实数 \(14\) 的比例都被排除。这个结论同时使用两个原生旧标签，对该比例下的所有高斯因子选择成立。

### 分裂分母族与普通高度

取 \(\lambda=a+i\)，其中 \(a\) 为偶数，令 \(\beta=(2+i)\lambda+\epsilon\)，其中固定的 \(\epsilon\) 由 CRT 选定。脚本给出一个等差类，使
\[
\gcd_{\mathbb Z[i]}(\lambda,\bar\lambda)
=\gcd_{\mathbb Z[i]}(\lambda,\beta)=1,\qquad
\gcd(\Re\beta,\Im\beta)=1.
\]
第一项由共同因子必须整除 \(2i\) 得到。第二项由 \(a\) 是 \(|\epsilon|^2\) 的倍数得到。第三项只需处理固定整数 \(\Re\beta-2\Im\beta\) 的素因子，脚本用 gcd 剥离和一次 CRT 完成。

于是 \(\rho=\beta/\lambda=(r+is)/m\) 的约分有理分母恰为 \(m=a^2+1\)。其奇素因子全部分裂，且 \(\gcd(m,r^2+s^2)=m\)、\(\gcd(r,s)=1\)，所以两个内容门都化为除以 \(1\)。CRT 同时固定上一轮的六标记正对照、模 \(19427^2\) 正对照和新的 \(\rho\equiv14\bmod23\)。

对脚本的参数 \(100\le t\le2^{\lfloor C/4\rfloor}\)，可取 \(v=\lambda u\)，使 \(v\) 保持指定剩余类且接近 \((\sqrt{D_1}/2,0)\)。取整误差至多 \(2M\cdot23|\lambda|+2\)，小于原生实尺度的千分之一。因此 \(w=\beta u\) 也是整数位移，且 \(0.99D_1/4<|v|^2<1.01D_1/4\)。代入两条原生差方程，联立有理端点满足 \(0<|z|^2<H/G\)。但选定的 \(v\equiv1\bmod23\) 使 \(z\) 在 \(
```

**pass1**
```json
{
 "route": "NATIVE_MISC",
 "route_proposal": null,
 "subroute": "split-only direction veto",
 "headline": "A joint congruence at 23 eliminates every integer endpoint for a split-only denominator family that still passes the earlier content, mark and rational-height gates.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  978,
  981
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "veto modulus",
   "value": "23"
  },
  {
   "name": "vetoed ratio residue",
   "value": "14"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The exact local veto affects the genuine joint integer endpoint of this family. The independent smaller norm triple is a control.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/native-split-only-direction-joint-mod23-veto/README.md",
   "quote": "构造了一族**只含分裂素数的约分分母**。上一轮的两个内容门在整族上自动通过。用原生两个幂差构造时，整族保留六个物理标记和 \\(19427\\) 处 \\(h_1\\) 的精确估值 \\(2\\)，并有普通实高度的有理解和两条整数位移。然而，**模 \\(23\\) 排除了这些比例的所有整数共同端点**。不需要增加分母搜索上限。"
  },
  {
   "line": 29,
   "path": "analysis/native-split-only-direction-joint-mod23-veto/README.md",
   "quote": "于是 \\(\\rho=\\beta/\\lambda=(r+is)/m\\) 的约分有理分母恰为 \\(m=a^2+1\\)。其奇素因子全部分裂，且 \\(\\gcd(m,r^2+s^2)=m\\)、\\(\\gcd(r,s)=1\\)，所以两个内容门都化为除以 \\(1\\)。CRT 同时固定上一轮的六标记正对照、模 \\(19427^2\\) 正对照和新的 \\(\\rho\\equiv14\\bmod23\\)。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "NATIVE_MISC",
 "route_proposal": null,
 "subroute": "split-denominator common endpoint veto",
 "headline": "A joint mod-23 condition on both original norm differences rules out every integer common endpoint for the split-only direction family.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "veto modulus",
   "value": "23"
  },
  {
   "name": "forbidden real ratio",
   "value": "14"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The constructed rational-height family and smaller actual integer control do not remove the original direction veto.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/native-split-only-direction-joint-mod23-veto/README.md",
   "quote": "构造了一族**只含分裂素数的约分分母**。上一轮的两个内容门在整族上自动通过。用原生两个幂差构造时，整族保留六个物理标记和 \\(19427\\) 处 \\(h_1\\) 的精确估值 \\(2\\)，并有普通实高度的有理解和两条整数位移。然而，**模 \\(23\\) 排除了这些比例的所有整数共同端点**。不需要增加分母搜索上限。"
  },
  {
   "line": 11,
   "path": "analysis/native-split-only-direction-joint-mod23-veto/README.md",
   "quote": "所以，当 \\(D_1\\ne0\\bmod q\\) 且 \\(b=2D_2/D_1\\notin\\{0,2\\}\\bmod q\\) 时，这个比例不可能给出整数解。因为右侧强制 \\(|v|^2\\equiv0\\)，惰性又强制 \\(v\\equiv0\\)，与第一条差方程冲突。"
  },
  {
   "line": 17,
   "path": "analysis/native-split-only-direction-joint-mod23-veto/README.md",
   "quote": "因此，任何模 \\(23\\) 可读且等于实数 \\(14\\) 的比例都被排除。这个结论同时使用两个原生旧标签，对该比例下的所有高斯因子选择成立。"
  }
 ]
}
```

## PR #1022: Prove uniform rank-seven Gaussian-coordinate exclusion bands
https://github.com/Samsen879/a303656/pull/1022 | head 93b5ea772051 | created 2026-11-30 | disputed fields: claim_type, polarity

Main document: `analysis/evidence/r12/rank7-uniform-gaussian-lanes/README.md`

```text
**原 rank‑7 的 \(C\) 仍是 UNKNOWN。** 上一轮只认证了系数 \(t=1\) 附近的两个窗口。本轮认证了 \(t=2,3\) 的三个新窗口，并得到两个统一排除区：一个覆盖 **\(1\le |t|\le32768\)**，另一个覆盖**任意非零 \(t\)** 的比例带。三种检查都没有枚举 \(C\) 的候选素因子。

### 字面排除范围

令 \(F=5^{90}\)、\(D=F^2\)。若 \(p\mid C\) 是一个 \(h=90\) 零权重奇素因子，其高斯坐标中有一个轴向或对角线性量被 \(F\) 整除，因此
\[
\kappa p=Dt^2+u^2,\qquad
\kappa=1\ \text{（轴向）},\quad \kappa=2\ \text{（对角）}.
\]
这里 \(t\ne0,\ u\ne0\)。对角型的 \(t\) 必为奇数，因为奇素数的两个高斯坐标奇偶相反。

实算以下三个闭区间都**不含 \(C\) 的任何整数因子**：

| 系数与方向 | 区间左端 \(B\) | 右端 |
|---|---:|---:|
| \(t=2\)，轴向 | \(4D+1\) | \(B+2^{176}\) |
| \(t=3\)，轴向 | \(9D+1\) | \(B+2^{176}\) |
| \(t=3\)，对角 | \((9D+1)/2\) | \(B+2^{176}\) |

因此这三个分支中 \(|u|\le2^{88}\) 的零权重素因子全部排除。\(t=2\) 的对角分支由奇偶性直接排除。

**连续系数范围。** 一个齐次格同时排除了
\[
1\le |t|\le2^{15},\qquad |u|\le2^{73}
\]
中的两种方向。它只做一次行约化，不逐一处理 \(32768\) 个系数。

**任意系数的比例带。** 对所有 \(t\ne0\)，另有独立排除
\[
|u|\le256|t|.
\]
这条不依赖格约化。

### 两个统一证书

齐次格使用
\[
P_i(U,T)=C^{\max(4-i,0)}(DT+U)^iT^{7-i},\qquad 0\le i\le7.
\]
在 \(U=u^2,T=t^2\) 处，若 \(p\mid C\) 且 \(p\mid DT+U\)，每行求值都被 \(p^4\) 整除。按 \(|u|\le2^{72}, |t|\le2^{14}\) 加权后，约化最大行和为 **1644 位**。同时将两个坐标界翻倍，行和至多乘 \(2^{14}\)，仍小于 \(((D+1)/2)^4\le p^4\)。于是所有约化行都得求值为零，与它们张成 \(C^4T^7\ne0\) 矛盾。

比例带令 \(K=C/p,\ J=Kt^2\)。若 \(|u/t|\le256\)，则
\[
J\in I_\kappa=
\left[
\left\lceil\frac{\kappa C}{D+256^2}\right\rceil,\,
\left\lfloor\frac{\kappa C}{D}\right\rfloor
\right].
\]
字面 \(I_1,I_2\) 分别有 **3864、7727** 个整数，且都不含平方。一次计算得到
\[
\gcd\!\left(C,\prod_{J\in I_2}J\right)=1.
\]
由于 \(2I_1\subset I_2\) 且 \(C\) 为奇数，这也证明 \(I_1\) 中每个整数与 \(C\) 互素。又因 
```

Claim-marker lines:
```text
analysis/evidence/r12/rank7-uniform-gaussian-lanes/README.md:1: **原 rank‑7 的 \(C\) 仍是 UNKNOWN。** 上一轮只认证了系数 \(t=1\) 附近的两个窗口。本轮认证了 \(t=2,3\) 的三个新窗口，并得到两个统一排除区：一个覆盖 **\(1\le |t|\le32768\)**，另一个覆盖**任意非零 \(t\)** 的比例带。三种检查都没有枚举 \(C\) 的候选素因子。
analysis/evidence/r12/rank7-uniform-gaussian-lanes/README.md:152: print("positive and odd-inert controls verified; literal C UNKNOWN")
```

**pass1**
```json
{
 "route": "RANK7",
 "route_proposal": null,
 "subroute": "uniform Gaussian coordinate lanes",
 "headline": "Exact lattice and batch-gcd checks exclude three more literal intervals, a contiguous coefficient box and a ratio band covering every nonzero coefficient.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "coefficient maximum",
   "value": "32768"
  },
  {
   "name": "ratio multiplier",
   "value": "256"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The universal statement about the ratio band is certified by a finite arithmetic reduction.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/evidence/r12/rank7-uniform-gaussian-lanes/README.md",
   "quote": "**原 rank‑7 的 \\(C\\) 仍是 UNKNOWN。** 上一轮只认证了系数 \\(t=1\\) 附近的两个窗口。本轮认证了 \\(t=2,3\\) 的三个新窗口，并得到两个统一排除区：一个覆盖 **\\(1\\le |t|\\le32768\\)**，另一个覆盖**任意非零 \\(t\\)** 的比例带。三种检查都没有枚举 \\(C\\) 的候选素因子。"
  },
  {
   "line": 12,
   "path": "analysis/evidence/r12/rank7-uniform-gaussian-lanes/README.md",
   "quote": "实算以下三个闭区间都**不含 \\(C\\) 的任何整数因子**："
  }
 ]
}
```

**pass2**
```json
{
 "route": "RANK7",
 "route_proposal": null,
 "subroute": "literal C Gaussian-coordinate exclusions",
 "headline": "Lattice and exact gcd certificates exclude zero-weight split prime factors of the literal cofactor across three new boxes, a contiguous coefficient box and a uniform ratio band.",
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
   "name": "contiguous coefficient cutoff",
   "value": "32768"
  },
  {
   "name": "contiguous coordinate cutoff",
   "value": "2^{73}"
  },
  {
   "name": "ratio multiplier",
   "value": "256"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Excludes specified candidate factors, which is progress on the obstruction search. The literal cofactor's two-square status stays UNKNOWN.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/evidence/r12/rank7-uniform-gaussian-lanes/README.md",
   "quote": "**原 rank‑7 的 \\(C\\) 仍是 UNKNOWN。** 上一轮只认证了系数 \\(t=1\\) 附近的两个窗口。"
  },
  {
   "line": 24,
   "path": "analysis/evidence/r12/rank7-uniform-gaussian-lanes/README.md",
   "quote": "1\\le |t|\\le2^{15},\\qquad |u|\\le2^{73}"
  },
  {
   "line": 30,
   "path": "analysis/evidence/r12/rank7-uniform-gaussian-lanes/README.md",
   "quote": "|u|\\le256|t|."
  }
 ]
}
```

## PR #1034: Remove native zero-frequency slots by averaging genuine companions
https://github.com/Samsen879/a303656/pull/1034 | head 7edc36e21adc | created 2026-11-30 | disputed fields: route

Main document: `analysis/evidence/r12/native-zero-frequency-companion-balance/README.md`

```text
**单槽零频在真实读素数和伴侣一起求和后，可以取得任意对数幂节省。** 条件是原乘积同余给出 \(pr\equiv a\bmod W\)，其中 \(4\mid W\) 且 \((a,W)=1\)，伴侣的允许余类具有零 \(\chi_4\) 总和。在所选原单位线路中，若另有原读与伴侣同 mod 4 号的门，非空分支必有 \(a\equiv1\pmod4\)；此时该门自动满足，全部约化伴侣类满足平衡条件。若冻结单个伴侣，读素数符号反而被同余锁定，确实会留下带符号主项。

这一结论与已证的双低频截断合用，可以在同一选定两槽中同时扣除**零频和 \(0<|h|\le X^{.090}\)**。比较后留下两条高频的乘积，#367 的全局界仍未改变。

### 真零频的两次素数进程平均

固定原生外层 \(D,e_i\)、真实地址 \((Z,Z+k)\)、其余读槽及其实际伴侣。写 \(p\) 为所选旁读素数，\(r\) 为它的实际伴侣。去掉与这两枚素数冲突的有限点和长关系删点后，原零频核心为
\[
\mathcal Z_{\mathcal C}=
\sum_{\substack{p,r\ {\rm prime}\\(p,r)\in\mathcal R\\
                  pr\equiv a\bmod W\\ r\bmod W\in\mathcal C}}
 \frac{\chi_4(p)}{pr}.
\]
这里 \(p,r\in[X^\epsilon,X^{O(1)}]\)，\(W\) 固定，\(\mathcal R\) 保留两条素数轴的区间、\(p<r\)、原目标硬端点以及 \(pr\) 的上下界。固定任一变量后，另一轴的实截面是有界个区间。端点可以依赖实际地址和其他读槽。原目标 \(4cpr+s\) 的低模门由 \(pr\bmod W\) 保留，外层目标 \(4De_i+t\) 独立保留。 [原生内外地址和硬窗](https://github.com/Samsen879/a303656/pull/948/files)

对任意 \(A>0\)，一致地有
\[
\boxed{\displaystyle
\mathcal Z_{\mathcal C}=
\frac{\chi_4(a)}{\varphi(W)^2}
\left(\sum_{\gamma\in\mathcal C}\chi_4(\gamma)\right)
\iint_{\mathcal R}\frac{du\,dv}{uv\log u\log v}
+O_A((\log X)^{-A}).}
\tag{1}
\]
固定 \(r\equiv\gamma\)，则 \(p\equiv a\bar\gamma\bmod W\)，读符号恒为 \(\chi_4(a)\chi_4(\gamma)\)。对 \(p\) 的真实区间作固定模素数定理和分部求和，把 \(1/p\) 加权计数替换成相应积分除以 \(\varphi(W)\)。误差是对数负幂的**绝对误差**，对短区间、空区间和移动端点一致。先把误差指数提高以支付 \(\sum_r1/r\ll\log X\)，再交换主项积分与 \(r\) 和。对每个积分变量，\(r\) 仍在原截面中，第二次使用固定模素数定理即得 (1)。没有使用短区间相对误差或增长模数结论。 [Walfisz 的素数进程估计](https://doi.org/10.1007/BF01218882)

全体约化类的 \(\chi_4\) 和为零。若只保留 \(r\e
```

**pass1**
```json
{
 "route": "NATIVE_MISC",
 "route_proposal": null,
 "subroute": "companion-averaged zero frequency",
 "headline": "With balanced reduced companion classes, the true zero-frequency contributions cancel to arbitrary logarithmic order. Together with the low bands, this leaves two high-frequency slots.",
 "claim_type": "CONDITIONAL",
 "conditions": [
  "Fixed W with 4 dividing W and the unit product congruence pr=a mod W.",
  "Allowed reduced companion classes have zero chi_4 sum on the actual interval and product gates."
 ],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  367,
  1032
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "finite pairs enumerated",
   "value": "10,197"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "A fixed companion can retain a signed main term. The selected two-slot reduction gives no new global bound.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/evidence/r12/native-zero-frequency-companion-balance/README.md",
   "quote": "**单槽零频在真实读素数和伴侣一起求和后，可以取得任意对数幂节省。** 条件是原乘积同余给出 \\(pr\\equiv a\\bmod W\\)，其中 \\(4\\mid W\\) 且 \\((a,W)=1\\)，伴侣的允许余类具有零 \\(\\chi_4\\) 总和。在所选原单位线路中，若另有原读与伴侣同 mod 4 号的门，非空分支必有 \\(a\\equiv1\\pmod4\\)；此时该门自动满足，全部约化伴侣类满足平衡条件。若冻结单个伴侣，读素数符号反而被同余锁定，确实会留下带符号主项。"
  },
  {
   "line": 3,
   "path": "analysis/evidence/r12/native-zero-frequency-companion-balance/README.md",
   "quote": "这一结论与已证的双低频截断合用，可以在同一选定两槽中同时扣除**零频和 \\(0<|h|\\le X^{.090}\\)**。比较后留下两条高频的乘积，#367 的全局界仍未改变。"
  },
  {
   "line": 28,
   "path": "analysis/evidence/r12/native-zero-frequency-companion-balance/README.md",
   "quote": "全体约化类的 \\(\\chi_4\\) 和为零。若只保留 \\(r\\equiv1\\bmod4\\)，(1) 的系数变成 \\(\\chi_4(a)/(2\\varphi(W))\\)，立刻显出固定伴侣类的偏差。对任意依赖地址的伴侣筛选，所需的附加条件是：在积分交换后得到的每个真实截面上，带 \\(1/r\\) 的伴侣 \\(\\chi_4\\) 和有一致节省。仅知道读素数在各约化类中分布均匀无法处理这种筛选。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "BOOLEAN_SIEVE",
 "route_proposal": null,
 "subroute": "native companion zero-frequency average",
 "headline": "A balanced average over genuine companion primes yields arbitrary log savings in the selected zero-frequency slots, leaving a two-high-frequency product.",
 "claim_type": "CONDITIONAL",
 "conditions": [
  "A fixed modulus W divisible by four with a reduced product class",
  "The allowed reduced companion classes have zero total chi_4",
  "The stated genuine product and interval gates apply"
 ],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "literal pairs replayed",
   "value": "10,197"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The chosen two slots are local to the decomposition. The global #367 bound does not improve.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/evidence/r12/native-zero-frequency-companion-balance/README.md",
   "quote": "**单槽零频在真实读素数和伴侣一起求和后，可以取得任意对数幂节省。** 条件是原乘积同余给出 \\(pr\\equiv a\\bmod W\\)，其中 \\(4\\mid W\\) 且 \\((a,W)=1\\)，伴侣的允许余类具有零 \\(\\chi_4\\) 总和。在所选原单位线路中，若另有原读与伴侣同 mod 4 号的门，非空分支必有 \\(a\\equiv1\\pmod4\\)；此时该门自动满足，全部约化伴侣类满足平衡条件。若冻结单个伴侣，读素数符号反而被同余锁定，确实会留下带符号主项。"
  },
  {
   "line": 3,
   "path": "analysis/evidence/r12/native-zero-frequency-companion-balance/README.md",
   "quote": "这一结论与已证的双低频截断合用，可以在同一选定两槽中同时扣除**零频和 \\(0<|h|\\le X^{.090}\\)**。比较后留下两条高频的乘积，#367 的全局界仍未改变。"
  }
 ]
}
```

## PR #1035: Complete K9(4) at p14 and show a genuine same-block split at p15
https://github.com/Samsen879/a303656/pull/1035 | head a47c6d020559 | created 2026-11-30 | disputed fields: polarity

Main document: `analysis/evidence/r12/fixed-j9-k94-p14-p15-probes/README.md`

```text
\(K_9(4)\) 的完整第十四层已复验。在固定 **index 14、\(j=9\)、twist \(=1\)、\(x_0=1\)** 下，键 \(K_9(4)=(4,1,10,10,9)\) 的 11 张第十三层非空图中，只有 \(s=1\) 能提升，且
\[
\boxed{N_{14}(K_9(4))=231\cdot11^{38}}.
\]
126 节点低缓存与原式高精度重算的逐图系数散列和计数一致。三槽标号和两类坐标环正规形都能复用。同一退化块中还找到了两个真实 \(11^{14}\) 父点，其第十五层子点数分别是 \(0\) 和 \(11^5\)。

### 完整覆盖与跨键正规形

[#972 的冻结分类器](https://github.com/Samsen879/a303656/blob/496b2ef5fb8feb2979b846988f9d0d0327e3fef0/analysis/native-j9-p13-complete-key-partition/remaining20.py) 对本键给出 1,221 张候选图、11 张非空图和 \(N_{13}=21p^{36}\)。这里 \(p=11\)。11 张图的未约化公共祖系及其末地址为

```text
((565,309,54,10,9), (1,0,0), (15,6,1,0,0),
 (3,3,0,0,0,0), (4,5,0,0), (10,5,0,0,0,0,0))
(s, (8+6s) mod 11, 0^8), 0 <= s < 11
```

原自由坐标的变化带 \(p^3U\)，单位主元截面按 \(3\to6\to9\to11\) 修正。总次数至少 5 的项含 \(p^{15}\)，所以五变量六行包只需 126 个四阶 Newton 节点。每个节点核对了旧模 \(p^9\) 包，以及行 28、29 的模 \(p^{10}\) 修正读数与更深截面的一致性。在全部 1,331 个互异块上，末位的行 28–31 逐系数为零。省略的五个高位方向经系数校验，约化域点到原坐标的权重仍为 \(p^{25}\)。

原行号从零开始。\(s\ne1\) 时，行 15 末位恒为 \(10(s-1)^2\)，直接否决。\(s=1\) 时，记旧块地址前三槽为 \(u,v,w\)，行 15 为 \(3\ell^2\)，其中
\[
\ell=t_0+4t_1+t_2+5t_3+4t_4+1+6u+3v+2w.
\]
代入 \(\ell=0\) 后，行 14 是仿射式，\(t_5\) 系数为 \(\alpha=10+6u+4v+9w\)。逐块验证 \((\alpha,\beta)\) 恰遍历 \(\mathbb F_{11}^2\)，其中沿用 \(K_9(10)\) 的 \(\beta=u+6v+3w\)。省掉 \(3w\) 后只有 66 个互异配对。

- \(\alpha\ne0\) 的 110 块中，模掉 \(\ell^2\) 后，行 14 关于 \(t_5\) 的系数是单位 \(\alpha+c\ell\)。用该行替换 \(t_5\)，理想化为 \((\ell^2,y)\)，每块有 \(p^{13}\) 个域点。
- \(\alpha=0\) 的 11 块中，行 14 模 \(\ell^2\) 为 \(\ell W\)。逐块核对 \(W\) 的线性部分恒为 \(7t_1+9t_2+4t_3+8t_4\)。用 \(W\) 替换 \(t_1\)，理想化为 \((\ell^2,\e
```

Claim-marker lines:
```text
analysis/evidence/r12/fixed-j9-k94-p14-p15-probes/README.md:66: src = src.replace(old, new)
```

**pass1**
```json
{
 "route": "PADIC_LIFTS",
 "route_proposal": null,
 "subroute": "index 14 K9 key censuses",
 "headline": "The full fourteenth-layer K9(4) count is accompanied by two same-block parents at the next lift with different exact child counts.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEUTRAL",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1021,
  972
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "fourteenth-layer roots",
   "value": "231\\cdot11^{38}"
  },
  {
   "name": "surviving chart",
   "value": "1"
  },
  {
   "name": "opposing fifteenth-layer child count",
   "value": "11^5"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The two p15 controls do not constitute a p15 ledger.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/evidence/r12/fixed-j9-k94-p14-p15-probes/README.md",
   "quote": "\\boxed{N_{14}(K_9(4))=231\\cdot11^{38}}."
  },
  {
   "line": 5,
   "path": "analysis/evidence/r12/fixed-j9-k94-p14-p15-probes/README.md",
   "quote": "126 节点低缓存与原式高精度重算的逐图系数散列和计数一致。三槽标号和两类坐标环正规形都能复用。同一退化块中还找到了两个真实 \\(11^{14}\\) 父点，其第十五层子点数分别是 \\(0\\) 和 \\(11^5\\)。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "PADIC_LIFTS",
 "route_proposal": null,
 "subroute": "index-14 j9 K9(4) lifts",
 "headline": "The full four-key fourteenth-layer count is certified, and two parents in one degenerate block have different fifteenth-layer child counts.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  972
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "fourteenth-layer roots",
   "value": "231\\cdot11^{38}"
  },
  {
   "name": "child-count controls",
   "value": "0 and 11^5"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The next-layer probes demonstrate a genuine split and give no complete fifteenth-layer count.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/evidence/r12/fixed-j9-k94-p14-p15-probes/README.md",
   "quote": "\\boxed{N_{14}(K_9(4))=231\\cdot11^{38}}."
  },
  {
   "line": 5,
   "path": "analysis/evidence/r12/fixed-j9-k94-p14-p15-probes/README.md",
   "quote": "126 节点低缓存与原式高精度重算的逐图系数散列和计数一致。三槽标号和两类坐标环正规形都能复用。同一退化块中还找到了两个真实 \\(11^{14}\\) 父点，其第十五层子点数分别是 \\(0\\) 和 \\(11^5\\)。"
  }
 ]
}
```

## PR #1048: Close the coalescing real-linear-factor quadratic pole stratum
https://github.com/Samsen879/a303656/pull/1048 | head 108ec1be95ac | created 2026-11-30 | disputed fields: route

Main document: `analysis/evidence/r12/coalescent-real-factor-quadratic-pole/README.md`

```text
**\(L,\bar L\) 在 \(R=0\) 上相伴或降常的退化分支也已排除。** 因此，对原 \(H,h_1,h_2\)，公分母 \(cY_0^2\)、分子次数至多三、系数绝对值至多 \(2^{18000}\) 的公式中，**共同极点为实仿射一次因子 \(R\) 乘非实一次因子 \(L\)** 的二次极点类已经闭合。排除发生在形式范数恒等式层，因此覆盖要求六标记的普通高度解。

### 退化分支的支撑界

令 \(Y=Y_0\)。将三个高斯分子对齐后写成
\[
F_i=RL+YB_i+Y^2C_i+Y^3D_i.
\]
本节所处理的退化允许对 \(L\) 旋转，使
\[
L=S+i\beta R,\qquad S\ \text{为实仿射式},\quad
\beta\ne0,\quad S\bmod R\ne0.
\]
这里 \(S\bmod R\) 可以是一次式，也可以是非零常数。原生间距把两条实际范数差提升为形式恒等式，所以三个 \(F_i\bar F_i\) 模 \(Y^4\) 相同。比较 \(Y,Y^2\) 层得到
\[
B_i=B_0+iM_iL,\qquad
R\Re\bigl(\bar L(C_i-C_0)\bigr)
+M_iT+\tfrac12 M_i^2|L|^2=0,
\qquad T=\Im(\bar L B_0).
\]

若三个 \(B_i\) 完全相同，比较 \(Y^2,Y^3\) 层给出
\(F_i-F_0=t_i(iY^2L+Y^3D_*)\)，其中 \(D_*\) 是同一常数。于是 \(Y^4\) 层的两条差式存在一个秩至多二的非零线性组合。原生差式铅笔的最小非零秩为三，排除这种情况。

设 \(B_i\) 有变化。模 \(R\) 后，\(M_i\) 至多有两个剩余类，分别为零和由 \(2T+M_i|L|^2=0\) 确定的非零类。可以选出同一剩余类内、且 \(M\) 相差 \(tR\) 的一对，其中 \(t\ne0\)：

- 有两个剩余类时，同组的一对若有相同 \(B_i\)，比较 \(Y^2,Y^3\) 层会给出
  \[
  \Delta C=isL,\qquad R\Re(\bar L\Delta D)+s\Im(\bar L B_i)=0.
  \]
  此时 \(\Im(\bar L B_i)\bmod R\ne0\)，所以 \(s=\Delta D=0\)，两个不同标签的完整分子反而相同。
- 只有一个剩余类时，所有 \(M_i=t_iR\)，直接取两个不同的 \(B_i\)。此外，除以 \(R\) 后比较二层式的最高三次项，至多有一个非零 \(t_i\) 值。因此必有另一对 \(B_i\) 完全相同。由上面的同组比较可知，这时 \(T\equiv0\bmod R\)。

以所选非零差 \(tR\) 的一端为基准。二层式除以 \(R\) 后，利用 \(L,\bar L\) 在原多项式环中互素，得到
\[
B_0=L(A-itR/2)+E,\qquad E=E_1+iE_2,
\]
其中 \(A,E_1,E_2\) 都是实仿射式。模 \(R\) 有 \(T\equiv S E_2\)。因此：

| 在 \(R=0\) 上的读数 | 对分子支撑的约束 |
|---|---|
| 只有一个 \(M\) 剩余类 | \(T\equiv0\)，所以 \(E_2\) 是 \(R\) 的倍数 |
| 有第二类，且 \(S\bmod R\) 非恒定 | \(2E_2+MS\equiv0\) 迫使 \(M\b
```

**pass1**
```json
{
 "route": "NATIVE_MISC",
 "route_proposal": null,
 "subroute": "native bounded pole formulas",
 "headline": "Coalescent or constant restrictions on the real-factor quadratic pole are also impossible, completing this subclass of the bounded native formula route.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "coefficient cap",
   "value": "2^{18000}"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Complements the noncoalescent case #1046. The result excludes formulas in its stated class and leaves unrestricted triples open.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/evidence/r12/coalescent-real-factor-quadratic-pole/README.md",
   "quote": "**\\(L,\\bar L\\) 在 \\(R=0\\) 上相伴或降常的退化分支也已排除。** 因此，对原 \\(H,h_1,h_2\\)，公分母 \\(cY_0^2\\)、分子次数至多三、系数绝对值至多 \\(2^{18000}\\) 的公式中，**共同极点为实仿射一次因子 \\(R\\) 乘非实一次因子 \\(L\\)** 的二次极点类已经闭合。排除发生在形式范数恒等式层，因此覆盖要求六标记的普通高度解。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "ALGEBRAIC",
 "route_proposal": null,
 "subroute": "native triple quadratic poles",
 "headline": "The coalescent and constant restrictions are excluded for bounded cubic formulas with a shared real-times-nonreal quadratic pole.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "coefficient cap",
   "value": "2^{18000}"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "This is a barrier for the specified formal norm formula model. The pure real pole class and unrestricted ordinary-height integer triples are outside scope.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/evidence/r12/coalescent-real-factor-quadratic-pole/README.md",
   "quote": "**\\(L,\\bar L\\) 在 \\(R=0\\) 上相伴或降常的退化分支也已排除。** 因此，对原 \\(H,h_1,h_2\\)，公分母 \\(cY_0^2\\)、分子次数至多三、系数绝对值至多 \\(2^{18000}\\) 的公式中，**共同极点为实仿射一次因子 \\(R\\) 乘非实一次因子 \\(L\\)** 的二次极点类已经闭合。排除发生在形式范数恒等式层，因此覆盖要求六标记的普通高度解。"
  }
 ]
}
```

## PR #1050: Pay the small reduced-cofactor determinant cell of genuine four-read energy
https://github.com/Samsen879/a303656/pull/1050 | head 88c2911a9942 | created 2026-11-30 | disputed fields: route

Main document: `analysis/evidence/r12/native-small-reduced-cofactor-determinant/README.md`

```text
**小 \(\ell\)、四素数互异的分离二阶项中，可以扣除约化余商行列式 \(|D_c|\le X^{.550}\) 的部分。** 在下述正肩部子域，代价为 \(O_\varepsilon(VH\mathcal B^2X^{-.0152+\varepsilon})\)。关键计数是整数直线上的约数配平：同根两个余商的公因子越大，每条直线上的候选越多，但可取的非零行列式值按同一因子减少。

### 约化余商的直线计数

固定原外层 \(D,e_i\) 和真实地址 \((z,z+k)\)。记两槽在位移 \(h\) 上的原生本原式为
\[
L_i(h)=A_i+B_i(z+\epsilon_i k-h),\qquad i=1,2.
\]
只考虑已保留的 \(\ell\) 小、四素数互异、\(|h'-h|>V\) 的项。取 \(T<|h|,|h'|\le 2T\)，并限制到
\[
|L_i(h)|,\ |L_i(h')|\asymp B_iT,\qquad
\Theta(k)=B_1A_2-B_2A_1+(\epsilon_2-\epsilon_1)B_1B_2k\ne0.
\tag{1}
\]
估计保留原硬窗、原伴侣、Vaughan 权和核符号。平移只用于读取候选根，外层目标继续用原 \(D\) 检验。 [原生提升与真实窗](https://github.com/Samsen879/a303656/pull/948/files)

设四枚实际读素数依次为 \(p,q,p',q'\)，并用真正的 \(g_i=(L_i(h),L_i(h'))\) 定义
\[
\alpha=\frac{|L_1(h)|}{g_1p},\quad
\beta=\frac{|L_2(h)|}{g_2q},\quad
\alpha'=\frac{|L_1(h')|}{g_1p'},\quad
\beta'=\frac{|L_2(h')|}{g_2q'},\qquad
D_c=\alpha\beta'-\beta\alpha'.
\]
固定 \(h,p,q\) 后，\(g_1,g_2\) 分别是两个字面整数的因子，总选法为 \(X^{o(1)}\)。固定这一组后，令 \(d=(\alpha,\beta)\)、\(\Gamma=P_{\max}/P_{\min}\)。条件 (1) 给出 \(\alpha'\ll\Gamma\alpha,\ \beta'\ll\Gamma\beta\)。

对每个非零 \(D_c\)，整数解沿步长 \((\alpha/d,\beta/d)\) 排列，因此每条直线最多有 \(O(\Gamma d)\) 对候选。另一方面，\(d\mid D_c\)，所以 \(0<|D_c|\le D_0\) 内只有 \(O(D_0/d)\) 条可用直线。**合计只有 \(O(\Gamma D_0)\) 对候选余商，不损失 \(d\)。**

零行列式也可支付。因为 \((\alpha,\alpha')=(\beta,\beta')=1\)，\(D_c=0\) 强制 \(\alpha=\beta,\ \alpha'=\beta'\)。于是 \(\alpha'\) 整除同根两个原生值，从而整除非零的 \(\Theta(k)\)。这只给出 \(X^{o(1)}\) 种可能。

### 从候选余商恢复真实根

给定 \(\alpha',\beta'\) 后，必须同时满足
\[
g_1\alpha'\mid L_1(h'),\qquad g_2\beta'\mid L_2(h').
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "signed four-prime determinants",
 "headline": "Divisor balancing on integer lines gives a power saving for small reduced-cofactor determinants within the positive-shoulder four-read energy.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  945
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "determinant cutoff",
   "value": "X^{.550}"
  },
  {
   "name": "saving exponent",
   "value": "-.0152"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The estimate applies in the small-content and stated root-width box. Large determinants remain open.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/evidence/r12/native-small-reduced-cofactor-determinant/README.md",
   "quote": "**小 \\(\\ell\\)、四素数互异的分离二阶项中，可以扣除约化余商行列式 \\(|D_c|\\le X^{.550}\\) 的部分。** 在下述正肩部子域，代价为 \\(O_\\varepsilon(VH\\mathcal B^2X^{-.0152+\\varepsilon})\\)。关键计数是整数直线上的约数配平：同根两个余商的公因子越大，每条直线上的候选越多，但可取的非零行列式值按同一因子减少。"
  },
  {
   "line": 52,
   "path": "analysis/evidence/r12/native-small-reduced-cofactor-determinant/README.md",
   "quote": "在原盒 \\(B_i\\ge e_i\\gg X^{.3748}\\)、\\(P_{\\max}\\le X^{.4282}\\)、\\(T\\gg X^{.5656}\\) 下，它比 \\(T\\) 大至少 \\(X^{.0188}\\) 倍。每对候选余商因此至多恢复一个 \\(h'\\)。用 \\(1\\) 替代 (3) 中最后的括号，取 \\(\\Gamma\\le X^{.0004}\\)、\\(D_0=X^{.550}\\)，得到 \\(.550+.0004-.5656=-.0152\\)。 [#945 的原指数盒](https://github.com/Samsen879/a303656/pull/945/files)"
  }
 ]
}
```

**pass2**
```json
{
 "route": "BOOLEAN_SIEVE",
 "route_proposal": null,
 "subroute": "four-read determinant cell",
 "headline": "An absolute bound removes the small reduced-cofactor determinant sector of four-read energy in the native shoulder and width box.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  948
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "determinant cap",
   "value": "X^{.550}"
  },
  {
   "name": "bound",
   "value": "O_\\varepsilon(VH\\mathcal B^2X^{-.0152+\\varepsilon})"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The literal large-determinant controls do not settle the complementary energy, and the global result of #367 is unchanged.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/evidence/r12/native-small-reduced-cofactor-determinant/README.md",
   "quote": "**小 \\(\\ell\\)、四素数互异的分离二阶项中，可以扣除约化余商行列式 \\(|D_c|\\le X^{.550}\\) 的部分。** 在下述正肩部子域，代价为 \\(O_\\varepsilon(VH\\mathcal B^2X^{-.0152+\\varepsilon})\\)。关键计数是整数直线上的约数配平：同根两个余商的公因子越大，每条直线上的候选越多，但可取的非零行列式值按同一因子减少。"
  },
  {
   "line": 54,
   "path": "analysis/evidence/r12/native-small-reduced-cofactor-determinant/README.md",
   "quote": "这支付了一个新的行列式子域。大行列式区及 (1) 之外的根仍待估计，#367 的全局结论没有变化。"
  }
 ]
}
```

## PR #1064: Certify multidirectional 3/5/7 Gaussian norm slices with reduced lattice lines
https://github.com/Samsen879/a303656/pull/1064 | head 2be0c8fe8afd | created 2026-11-30 | disputed fields: claim_type

Main document: `analysis/evidence/r12/rank7-multidirection-lattice-slices/README.md`

```text
**把单坐标的两根同余推广成了多素数、不同方向的平方范数截面。** 每个截面可以用短基后的整条格线做精确判定。原字面 \(N\) 上，两个新截面分别只验 **178** 和 **10,156** 条格线，均无解。第二个截面的 \(5\)-深度为 \(70\)。这两项排除都附带明确的 \(3,7\) 条件，**没有重跑 \(h=81\) 整层，原 \(C\) 仍是 UNKNOWN**。

### 多方向提升与格线判定

设 \(n=N/441=39929C\)。若原 \(N\) 是两平方和，模 \(3,7\) 迫使两个坐标都被 \(21\) 整除。以下 \(x,y\) 是归一化后的坐标。

在不同奇素数 \(p_i\) 处，给定 \(q_i=p_i^{e_i}\) 和一个方向，要求 \(q_i\mid L_i=a_ix+b_iy\)。令
\[
T_i=-b_ix+a_iy,\qquad g_i=a_i^2+b_i^2,
\]
并假设 \(p_i\nmid ng_i\)。因为 \(L_i^2+T_i^2=g_in\)，精确的局部条件是
\[
L_i\equiv0\pmod{q_i},\qquad T_i\equiv\pm u_i\pmod{q_i^2},
\quad u_i^2\equiv g_in\pmod{q_i^2}.
\]
若某一地无根，整个截面为空。有根时，旋转矩阵在该素数处可逆，每个符号条件的指数为 \(q_i^3\)。CRT 给出共同的齐次格 \(\Lambda\)，其行列式为 \(\Delta=\prod_i q_i^3\)。单位根的两个符号互异，所以各陪集不交。整体变号把陪集成对配合，只需枚举 \(2^{s-1}\) 个。

取 Gauss 约化基 \(u,v\)，令 \(\det(u,v)=\Delta>0\)、\(B=\|u\|^2\)。在陪集 \(c+\Lambda\) 中，格线 \(c+jv+\mathbb Zu\) 能与圆相交的必要条件是
\[
|\det(u,c)+j\Delta|\le \lfloor\sqrt{nB}\rfloor.
\]
每条入围线只做一次整数开平方，再检验
\[
\bigl(Bk+u\cdot(c+jv)\bigr)^2
=nB-\bigl(\det(u,c)+j\Delta\bigr)^2
\]
是否给出整数 \(k\)。约化满足 \(\|v\|\ge\|u\|\) 和 \(2|u\cdot v|\le B\)，所以 \(B\le2\Delta/\sqrt3\)。因此每个陪集至多要验
\[
1+2\sqrt{2/\sqrt3}\,\frac{\sqrt n}{(\prod_i q_i)^{3/2}}
\]
条格线。下表使用更紧的**实际基与实际陪集端点**计数。该方法只需要给定截面的素数，无需分解 \(C\)。

| 字面归一化条件 | 单独施加 \(5^h\mid y\) 的格线数 | 再施加 \(3^j\mid x\) | 再施加 \(7^k\mid x+y\) | 真解 |
|---|---:|---:|---:|---:|
| \((h,j,k)=(81,20,4)\) | 370,176,438,568,939 | 212,332 | 178 | 0 |
| \((h,j,k)=(70,45,6)\) | 882,569,405,004,832,972,005,079,058,786 | 597,478,664 | 10,156 | 0 |

两组同尺度正控均改变 \(n\)，保留相同
```

Claim-marker lines:
```text
analysis/evidence/r12/rank7-multidirection-lattice-slices/README.md:1: **把单坐标的两根同余推广成了多素数、不同方向的平方范数截面。** 每个截面可以用短基后的整条格线做精确判定。原字面 \(N\) 上，两个新截面分别只验 **178** 和 **10,156** 条格线，均无解。第二个截面的 \(5\)-深度为 \(70\)。这两项排除都附带明确的 \(3,7\) 条件，**没有重跑 \(h=81\) 整层，原 \(C\) 仍是 UNKNOWN**。
```

**pass1**
```json
{
 "route": "RANK7",
 "route_proposal": null,
 "subroute": "literal C multidirectional slices",
 "headline": "Reduced lattice lines exactly exclude two explicit mixed-prime slices of the literal norm search under extra 3-adic and 7-adic restrictions.",
 "claim_type": "FINITE",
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
   "name": "first slice lines",
   "value": "178"
  },
  {
   "name": "second slice lines",
   "value": "10,156"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "Finite exclusions narrow possible literal representations. Neither the whole h=81 layer nor the literal C verdict is decided.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/evidence/r12/rank7-multidirection-lattice-slices/README.md",
   "quote": "**把单坐标的两根同余推广成了多素数、不同方向的平方范数截面。** 每个截面可以用短基后的整条格线做精确判定。原字面 \\(N\\) 上，两个新截面分别只验 **178** 和 **10,156** 条格线，均无解。第二个截面的 \\(5\\)-深度为 \\(70\\)。这两项排除都附带明确的 \\(3,7\\) 条件，**没有重跑 \\(h=81\\) 整层，原 \\(C\\) 仍是 UNKNOWN**。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "RANK7",
 "route_proposal": null,
 "subroute": "multidirectional cofactor slices",
 "headline": "A lattice-line reduction certifies two empty literal norm slices under specified directional congruences, with same-scale constructive controls.",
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
   "name": "first slice lines",
   "value": "178"
  },
  {
   "name": "second slice lines",
   "value": "10,156"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Exact slice tests use extra 3-adic and 7-adic conditions. The full layer and literal C remain UNKNOWN.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/evidence/r12/rank7-multidirection-lattice-slices/README.md",
   "quote": "**把单坐标的两根同余推广成了多素数、不同方向的平方范数截面。** 每个截面可以用短基后的整条格线做精确判定。原字面 \\(N\\) 上，两个新截面分别只验 **178** 和 **10,156** 条格线，均无解。第二个截面的 \\(5\\)-深度为 \\(70\\)。这两项排除都附带明确的 \\(3,7\\) 条件，**没有重跑 \\(h=81\\) 整层，原 \\(C\\) 仍是 UNKNOWN**。"
  },
  {
   "line": 16,
   "path": "analysis/evidence/r12/rank7-multidirection-lattice-slices/README.md",
   "quote": "若某一地无根，整个截面为空。有根时，旋转矩阵在该素数处可逆，每个符号条件的指数为 \\(q_i^3\\)。CRT 给出共同的齐次格 \\(\\Lambda\\)，其行列式为 \\(\\Delta=\\prod_i q_i^3\\)。单位根的两个符号互异，所以各陪集不交。整体变号把陪集成对配合，只需枚举 \\(2^{s-1}\\) 个。"
  },
  {
   "line": 18,
   "path": "analysis/evidence/r12/rank7-multidirection-lattice-slices/README.md",
   "quote": "取 Gauss 约化基 \\(u,v\\)，令 \\(\\det(u,v)=\\Delta>0\\)、\\(B=\\|u\\|^2\\)。在陪集 \\(c+\\Lambda\\) 中，格线 \\(c+jv+\\mathbb Zu\\) 能与圆相交的必要条件是"
  }
 ]
}
```

## PR #1069: Close triple real-linear poles and transfer the short-relation lattice to a cubic stratum
https://github.com/Samsen879/a303656/pull/1069 | head ace280f9017d | created 2026-11-30 | disputed fields: route

Main document: `analysis/evidence/r12/native-cubic-real-pole-short-lattice-transfer/README.md`

```text
**二次首极点已经全部覆盖；三次首极点尚未。** 本轮关闭了三重实线性极点 \(R^3\)，并把短关系格迁移到一类三次共同实极点。另从原分子系数推出了 \(c^2\) 的界，因此这些结论不需要另设公分母常数 \(c\) 的上限。

### 先固定系数口径

设六个整系数分子总次数至多三，系数绝对值至多 \(2^B\)，\(B=18000\)，公分母为非零整数 \(c\) 乘 \(Y_0^2\)。记 \(Y=Y_0\)。

在做逐项提升之前，原生 \(H-h_1>Y^2/2\)，每个分子至多有 \(84\) 项，且每项的半幂单项式至多为 \(Y^3\)。因此从数值范数差先得
\[
c^2\le4\cdot84^2\,2^{2B}<2^{2B+15}.
\]
这与原来的 \(2^{38000}\) 单项式间距足以完成逐项提升。随后比较原式的 \(X_1^2Y^4\) 系数：每个平方至多贡献三个有序乘积，共四个平方，故
\[
\boxed{c^2\le12\cdot2^{2B}.}
\]
这个顺序避免了用尚未证明的形式等式来建立提升所需的系数界。

### 新关闭的三次分支

**一、三重实线性极点 \(R^3\)。** 对齐后写
\[
F_i=R^3+Y(U+iV_i)+Y^2(S_i+iT_i)+Y^3(a_i+ib_i).
\]
前两条约束是
\[
2R^3\Delta S+\Delta(V^2)=0,\qquad
R^3\Delta a+U\Delta S+\Delta(VT)=0.
\]
按 \(V_i\) 的 \(R\)-整除性分类：

- **\(R\nmid V_i\)**：在模 \(R^3\) 的平方等式中，和、差不能都含 \(R\)。共轭对齐后所有 \(V_i\) 相同。第二式迫使 \(\Delta a=\Delta T=0\)，两条差的二次项成比例。
- **恰含一个 \(R\)**：共轭后 \(V_i=R(L+t_iR)\)，其中 \(R\nmid L\)。有重复 \(t_i\) 时，重复对满足 \(R^2\Delta a+(L+t_iR)\Delta T=0\)，故该对的二次差正比于 \(R^{[1]}(L+t_iR)^{[1]}\)，秩至多二。若三个 \(t_i\) 互异，则 \(R\mid U\)，写 \(U=RM\)。以一个合适的标签为基准，使另外两个 \(L+t_iR\) 都非恒定。第二式除以 \(R\) 后模 \(L+t_iR\)，给出
  \[
  T_0+\tfrac12t_iM+(\Delta a/t_i)R\equiv0\pmod{L+t_iR}.
  \]
  两个不同的 \(t_i\) 使 \(M,T_0,T_i\) 都只使用 \(R,L\) 的方向，差式至多再使用公共的 \(S_0\) 方向。
- **\(R^2\mid V_i\)**：写 \(V_i=v_iR^2\)。若 \(v_i^2\) 全相同，共轭对齐后，差式秩至多二，或其铅笔含秩一的 \(R^{[1]2}\)。若平方不同，则 \(R\mid U\)。重复平方仍给出低秩差；三个平方互异时，写 \(U=RM\)，各非零 \(v_i\) 的 \(T_i\) 只使用 \(R,M,T_0\)。若有零 \(v_i\)，该行先把 \(T_0\) 限制在 \(R,M\) 内，自己至多带进一个方向。计入 \(S_0\) 后总支撑仍至多四维。

这些结论都与原生差式铅笔冲突：它的最小非零秩是三，且有秩五成员。

**二、公共实一次因子乘本原非实二次因子，且三组取
```

**pass1**
```json
{
 "route": "NATIVE_MISC",
 "route_proposal": null,
 "subroute": "native bounded pole formulas",
 "headline": "A coefficient-derived denominator bound closes triple real-linear poles and transfers the native short-relation argument to another shared cubic-pole stratum.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "coefficient bit bound",
   "value": "18000"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The result closes a bounded formula class. Other cubic strata and the ordinary integer problem remain open.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/evidence/r12/native-cubic-real-pole-short-lattice-transfer/README.md",
   "quote": "**二次首极点已经全部覆盖；三次首极点尚未。** 本轮关闭了三重实线性极点 \\(R^3\\)，并把短关系格迁移到一类三次共同实极点。另从原分子系数推出了 \\(c^2\\) 的界，因此这些结论不需要另设公分母常数 \\(c\\) 的上限。"
  },
  {
   "line": 5,
   "path": "analysis/evidence/r12/native-cubic-real-pole-short-lattice-transfer/README.md",
   "quote": "设六个整系数分子总次数至多三，系数绝对值至多 \\(2^B\\)，\\(B=18000\\)，公分母为非零整数 \\(c\\) 乘 \\(Y_0^2\\)。记 \\(Y=Y_0\\)。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "ALGEBRAIC",
 "route_proposal": null,
 "subroute": "native cubic leading pole strata",
 "headline": "Triple real-linear leading poles are excluded in the native cubic model; the short-relation lattice also transfers to a different cubic stratum.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "coefficient bit exponent",
   "value": "18000"
  },
  {
   "name": "denominator squared cap",
   "value": "12\\cdot2^{2B}"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The coefficient bound removes a separate denominator cutoff. Other cubic strata and the integer problem remain open.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/evidence/r12/native-cubic-real-pole-short-lattice-transfer/README.md",
   "quote": "**二次首极点已经全部覆盖；三次首极点尚未。** 本轮关闭了三重实线性极点 \\(R^3\\)，并把短关系格迁移到一类三次共同实极点。另从原分子系数推出了 \\(c^2\\) 的界，因此这些结论不需要另设公分母常数 \\(c\\) 的上限。"
  },
  {
   "line": 9,
   "path": "analysis/evidence/r12/native-cubic-real-pole-short-lattice-transfer/README.md",
   "quote": "c^2\\le4\\cdot84^2\\,2^{2B}<2^{2B+15}."
  },
  {
   "line": 13,
   "path": "analysis/evidence/r12/native-cubic-real-pole-short-lattice-transfer/README.md",
   "quote": "\\boxed{c^2\\le12\\cdot2^{2B}.}"
  }
 ]
}
```

## PR #1172: Tighten the actual zero-event cap by grouped winner integration
https://github.com/Samsen879/a303656/pull/1172 | head cebc85a9a834 | created 2026-11-30 | disputed fields: status, claim_type

Main document: `analysis/zero-event-grouped-winner-refund/README.md`

```text
**按 #367 的实际赢家存活数分组后，得到更紧的零事件上界。** 复验覆盖全部 216 个模 \(216\) 切片，每片恰好计入原来的 \(3\,220\,063\) 个种子地址。计算沿用原选择器和五行方差证书，只重新积分可证明的两点包络扣减。[#367 原证书](https://github.com/Samsen879/a303656/pull/367)

| 渐近整数例外上界 | #367 原界（ppm） | 上轮统一扣减后（ppm） | 本轮分组扣减后（ppm） |
|---|---:|---:|---:|
| 全局 | 224.885250841757 | 224.884420841757 | **224.884171609803** |
| 每个固定模 \(216\) 切片 | 227.577731963248 | 227.576901963248 | **227.576683615499** |

本轮从 #367 原界扣除的精确有理量，全局为 \(1079231954/10^{18}\)，逐切片统一为 \(1048347749/10^{18}\)。第二行使用**各片扣减量的最小值**，因此不需要假定扣减后仍是原来的切片最坏。这是原零阈值的渐近上界，不是有限 \(X\) 保证。

### 为什么只按赢家存活数分组就够

设赢家有 \(n\) 个种子格点存活。其条件均值为 \(m=n/(1575\delta_B)\)，其中 \(\delta_B=2268000/3220063\)。记 #367 对该种子的逆矩上界为 \(J\)。它的两种方差证书都满足 \(J\ge K_5/m\)。上轮已核对，在同一真实支持上可取 \(U=(7/4)m\)。

令 \(A=1+\alpha,\ k=\beta/A,\ c=(U-m)/(UJ-1)\)。原 Jensen 分数相对于两点包络可扣减
\[
\Delta(m,J,U)=
\frac{\beta k(mJ-1)}
{A^2(1+kJ)(c+k)(U+k)}.
\]
固定 \(m,U\) 后，\((mJ-1)/(1+kJ)\) 随 \(J\) 增加，而 \(c\) 随 \(J\) 减少。因此
\[
\Delta(m,J,U)\ \ge\ \Delta(m,K_5/m,U).
\]
这里用 \(K_5/m\) **下界扣减量**，原方差表给出的 \(J\) 仍是实际使用的逆矩上界。两者角色分开，也没有二次移除任何五行因子。[#340 的五行预算与原逆矩接口](https://github.com/Samsen879/a303656/pull/340)

复验独立重建了种子分数。左侧 \((7,19)\) 读取 \(u\bmod9\)，右侧 \((31,11,71)\) 读取 \((u\bmod105,v\bmod5)\)。二者按共同的 \(u\bmod3\) 接合，每个兼容对唯一恢复 \(u\bmod315\)。把右侧目标按**全部 36 个相位**的三分量分数分组，恢复了 #367 的 \(7552\) 类。每类携带实际地址重数，最后对每个切片的原可用相位取最大存活数。并列赢家有相同的 \(n\)，因此按 \(n\) 分组不改变所扣的分数。原生控制也恢复了 \(r=11\)、五个种子目标均为 \(3\) 时的原赢家 \((0,5)\) 和 \(1341\) 个存活格点。

### 完整复验

Run `OPENBLAS_NUM_THREADS=1 python3 -B verify.py`.每组
```

Claim-marker lines:
```text
analysis/zero-event-grouped-winner-refund/README.md:3: | 渐近整数例外上界 | #367 原界（ppm） | 上轮统一扣减后（ppm） | 本轮分组扣减后（ppm） |
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "winner-grouped Jensen reprojection",
 "headline": "An exact winner-count histogram across the frozen slices integrates the two-point refund with directed rounding and improves the two asymptotic caps.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPERSEDED",
 "depends_on_prs": [
  340,
  367,
  1170
 ],
 "supersedes": [],
 "superseded_by": [
  1174
 ],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "overall upper bound",
   "unit": "ppm",
   "value": "224.884171609803"
  },
  {
   "name": "fixed-slice upper bound",
   "unit": "ppm",
   "value": "227.576683615499"
  },
  {
   "name": "seed addresses per slice",
   "value": "3,220,063"
  },
  {
   "name": "right classes",
   "value": "7552"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The grouped replay applies #1170. #1174 identifies its exact old caps in the comparison table and replaces this aggregate with a fresh per-seed proof and replay.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/zero-event-grouped-winner-refund/README.md",
   "quote": "224.884171609803"
  },
  {
   "line": 6,
   "path": "analysis/zero-event-grouped-winner-refund/README.md",
   "quote": "227.576683615499"
  },
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "3,220,063 original seed addresses each"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "grouped winner refund ppm",
 "headline": "Grouping exact original winner counts against an inherited envelope sharpens the limiting zero-event bound overall and in each fixed mod-216 slice.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  340,
  367,
  1170
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "overall ppm cap",
   "value": "224.884171609803"
  },
  {
   "name": "fixed-slice ppm cap",
   "value": "227.576683615499"
  },
  {
   "name": "compressed classes",
   "value": "7552"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "This is a quantitative refinement that still uses the predecessor envelope and original selector.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/zero-event-grouped-winner-refund/README.md",
   "quote": "| 全局 | 224.885250841757 | 224.884420841757 | **224.884171609803** |"
  },
  {
   "line": 6,
   "path": "analysis/zero-event-grouped-winner-refund/README.md",
   "quote": "| 每个固定模 \\(216\\) 切片 | 227.577731963248 | 227.576901963248 | **227.576683615499** |"
  }
 ]
}
```

## PR #1216: Classify p18 lifts of simple and double corner roots in two native balls
https://github.com/Samsen879/a303656/pull/1216 | head b35cc15c491b | created 2026-11-30 | disputed fields: polarity

Main document: `analysis/k57-p18-simple-double-fibre-precision/README.md`

```text
# Classify p18 lifts of simple and double corner roots in two native balls

Uses fixed #1208 p16.py and #1213 predecessor. This covers only s=0,3 and their literal old scalar branches.

**\(s=3\) 的两个简单支和 \(s=0\) 的二重支都到达 \(11^{18}\)，但决定提升的位不同。** 在 \(s=3\)，原第 28 行唯一决定一个新的法向位，尾行判定严格需要 \(v\bmod 11^7\)。在 \(s=0\)，同一新位完全退出方程，余下的是旧平面内的一条仿射限制。在已知属于该 \(11^{17}\) 支的前提下，尾行判定只需 \(v\bmod 11^5\)。

范围沿用固定的 index 14、\(j=9\)、twist \(=1\)、\(x_0=1\)、K5(7) 角球 \(v=v_s+p^4z\)，\(p=11\)。以下只分类 \(s=0,3\) 两球的三个互斥旧支。行号从零开始。

### 精确第十八层门

消去原行 14、15，保持上一层的物理自由坐标
\[
(z_1,z_2,z_3)=(a,-a-2b+ph,b),\qquad Y=a+8b+2h .
\]
设 \(y=Y\bmod p\) 是指定的旧根，使用未约化整数截面
\[
h=6(y-a-8b)+pk.
\]
复验得到下表。每行恒等式均在整条指定旧支成立，原行 29、30、31 的 \(p^{17}\) 进位全为零。

| 角球 \(s\) | 旧根 \(y\) | 类型 | 原行 \(R_{28}/p^{17}\bmod p\) | 模 \(p^{18}\) 原坐标根数 |
|---:|---:|---|---|---:|
| 0 | 0 | 二重 | \(3+10a+4b\) | \(p^{41}\) |
| 3 | 5 | 简单 | \(2+6a+8b+5k\) | \(p^{41}\) |
| 3 | 8 | 简单 | \(1+9a+9b+6k\) | \(p^{41}\) |

可迁移的检查是先沿真实正规截面计算其他尾行，再用旧门的一阶系数处理下一位。若旧标量门为 \(f(Y)\)，上面的截面中 \(k\mapsto k+1\) 使 \(Y\) 增加 \(2p\)，故新进位的 \(k\) 系数为 \(2f'(y)\bmod p\)。这里三个系数分别为 \(0,5,6\)。简单支的这个系数足以唯一解出 \(k\bmod p\)，而原行 29–31 的消失是独立的系数检查。二重支的系数为零，常数和切向项仍须核对。

**精度和计重。** 模 \(p^{18}\) 的共同源 Taylor 多项式仍是总次数至多 5，六次项已含 \(p^{18}\)。未加权的 \(d\) 次系数需模 \(p^{18-3d}\)。在球内，归一后的两正规行只需解到模 \(p^3\) 即可判尾行。原行 28 除以 \(p^{14}\) 的五个环境偏导在旧平面上模 \(p\) 全零，因此 \(z\mapsto z+p^3\delta\) 不改其模 \(p^{18}\) 值。原行 29–31 的系数分别整除 \(p^{15},p^{16},p^{16}\)，也允许相同截断。复验另外用模 \(p^4\) 的正规截面逐系数重算，结果一致。

计数时 \(z\bmod p^{12}\)，两正规行分别约束 9、7
```

**pass1**
```json
{
 "route": "PADIC_LIFTS",
 "route_proposal": null,
 "subroute": "index 14 K5(7) corner balls",
 "headline": "Two simple scalar branches and one double branch all reach eighteenth precision, with different dependencies on the new normal digit.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEUTRAL",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1213,
  1208
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "ambient input modulus on simple branches",
   "value": "11^7"
  },
  {
   "name": "input modulus on the specified double branch",
   "value": "11^5"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The sharp precision at the simple branches is ambient, whereas the reduced precision at the double branch presupposes the specified old branch.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/k57-p18-simple-double-fibre-precision/README.md",
   "quote": "Uses fixed #1208 p16.py and #1213 predecessor. This covers only s=0,3 and their literal old scalar branches."
  },
  {
   "line": 5,
   "path": "analysis/k57-p18-simple-double-fibre-precision/README.md",
   "quote": "**\\(s=3\\) 的两个简单支和 \\(s=0\\) 的二重支都到达 \\(11^{18}\\)，但决定提升的位不同。** 在 \\(s=3\\)，原第 28 行唯一决定一个新的法向位，尾行判定严格需要 \\(v\\bmod 11^7\\)。在 \\(s=0\\)，同一新位完全退出方程，余下的是旧平面内的一条仿射限制。在已知属于该 \\(11^{17}\\) 支的前提下，尾行判定只需 \\(v\\bmod 11^5\\)。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "PADIC_LIFTS",
 "route_proposal": null,
 "subroute": "index-57 eighteenth-layer roots",
 "headline": "The two simple s=3 branches and double s=0 branch all reach layer eighteen in the two selected native balls, with different precision requirements.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1208,
  1213
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "simple branch precision",
   "value": "v\\bmod 11^7"
  },
  {
   "name": "double branch precision",
   "value": "v\\bmod 11^5"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The lower precision for the double branch presupposes membership in its known seventeenth-layer branch.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/k57-p18-simple-double-fibre-precision/README.md",
   "quote": "Uses fixed #1208 p16.py and #1213 predecessor. This covers only s=0,3 and their literal old scalar branches."
  },
  {
   "line": 5,
   "path": "analysis/k57-p18-simple-double-fibre-precision/README.md",
   "quote": "**\\(s=3\\) 的两个简单支和 \\(s=0\\) 的二重支都到达 \\(11^{18}\\)，但决定提升的位不同。** 在 \\(s=3\\)，原第 28 行唯一决定一个新的法向位，尾行判定严格需要 \\(v\\bmod 11^7\\)。在 \\(s=0\\)，同一新位完全退出方程，余下的是旧平面内的一条仿射限制。在已知属于该 \\(11^{17}\\) 支的前提下，尾行判定只需 \\(v\\bmod 11^5\\)。"
  }
 ]
}
```

## PR #1250: Certify an exact single-fiber death in the native retained panel
https://github.com/Samsen879/a303656/pull/1250 | head 47da158be9d5 | created 2026-11-30 | disputed fields: claim_type

Main document: `analysis/r12_haar_unselected_fiber_extinction/README.md`

```text
# Certify an exact single-fiber death in the native retained panel

**可选桥不能保证任意固定活纤维承接完整面板的下一行。** 在真实保留面板从 \(Y=34650\) 到 \(34651\) 的一步中，我构造了一个正概率目标事件：此前完整的 **788** 个新增保留行都允许某个受保护纤维存活，唯一新增的 **34651** 行把它全部杀光，而完整后验仍在另一个纤维存活。该行属于完整面板，却不属于已选的两条纯阶链或 \(v_7\ge2\) 的 Chebotarev 桥族。 [原五行种子](https://github.com/Samsen879/a303656/pull/367) · [原生阶盒与私人阶剥除](https://github.com/Samsen879/a303656/pull/1202)

### 两个见证足以补齐真实前缀

这个构造不需要求出其余旧行的联合分布。设一组实际旧目标使某纤维内的所有活地址在候选行 \(p\) 上读取同一个值 \(t\)。若有一个纤维内见证 \(x\) 和一个纤维外见证 \(y\)，两者都通过这些旧目标，且 \(\lambda_p(y)\ne t\)，那么：

- 每条尚未指定的实际旧行，只需选一个同时不同于其在 \(x,y\) 上读取的目标。每行至多排除两个选择。
- 补齐所有旧行后，\(x,y\) 各自仍给出正 Haar 质量的活柱集，因为只加了有限个周期约束。
- 揭示 \(p\) 的目标 \(t\) 后，原纤维全灭，\(y\) 仍存活。

这个论证也适用于事先加入的任意有限个可选桥，只要它们不是候选行 \(p\)。若桥目标已经给定，只有通过它们的见证才能使用；再加任何桥约束都无法恢复已被 \(p\) 删除的纤维。

### 完整面板上的实际一步

固定种子 `566731091` 和原胜出相位 \((0,5)\)。取受保护纤维
\[
C:\ (u,v)\equiv(0,10)\pmod{(10395,15)}
\]
以及两个地址 \(x=(0,100)\)、\(y=(945,100)\)。先指定六行：

| 行 | 43 | 127 | 211 | 379 | 631 | 883 |
|---|---:|---:|---:|---:|---:|---:|
| 目标 | 30 | 55 | 124 | 26 | 134 | 243 |

六行都在 \(34650\) 的实际保留面板中。它们在 \(C\) 的七个 \(v\bmod105\) 提升中恰好留下 `100`，且 \(x,y\) 都通过这六行及种子。候选行 34651 的实际阶为 \((693,35)\)，故它在 \(C\) 的所有余下地址上读取 `4022`。地址 \(y\) 则读取 `6657`。

对其余实际旧行，令目标为 `0,1,2` 中第一个避开 \(x,y\) 两个读取的值。这样得到**完整旧保留面板**的目标记录。在 \(34651\) 揭示目标 `4022` 后，\(C\) 的活质量为零，而 \(y\) 仍给出全后验的活柱集。复验确认此时只新增 34651 一行。其两轴阶也表明它不在上述选定桥族中。

这不是孤立的手选记录。在原种子条件下，固定六个表中目标及 `34651=4022`，只要求其它旧行的随机目标同时避开 \(x,y\)。此事件概率至少为
\[
\frac{1}{34651\prod_{r\in K}r}
\prod_{n=7}^{34650
```

**pass1**
```json
{
 "route": "LOCAL_POSITIVITY",
 "route_proposal": null,
 "subroute": "unselected-row fibre extinction",
 "headline": "An actual new retained row at 34651 can exhaust a previously live protected fibre under a positive-probability target event while the full posterior survives.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  367,
  1202
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "old retained rows",
   "value": "788"
  },
  {
   "name": "new row",
   "value": "34651"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "This refutes extending every fixed live fibre using selection-only bridge bounds, without witnessing full posterior extinction.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r12_haar_unselected_fiber_extinction/README.md",
   "quote": "**可选桥不能保证任意固定活纤维承接完整面板的下一行。** 在真实保留面板从 \\(Y=34650\\) 到 \\(34651\\) 的一步中，我构造了一个正概率目标事件：此前完整的 **788** 个新增保留行都允许某个受保护纤维存活，唯一新增的 **34651** 行把它全部杀光，而完整后验仍在另一个纤维存活。该行属于完整面板，却不属于已选的两条纯阶链或 \\(v_7\\ge2\\) 的 Chebotarev 桥族。"
  },
  {
   "line": 45,
   "path": "analysis/r12_haar_unselected_fiber_extinction/README.md",
   "quote": "Replay with `node verify.js`. This is not full posterior extinction; the second witness remains."
  }
 ]
}
```

**pass2**
```json
{
 "route": "LOCAL_POSITIVITY",
 "route_proposal": null,
 "subroute": "retained-panel fiber extinction",
 "headline": "An actual retained prime kills one protected fiber on an event of positive probability while another fiber preserves a live full posterior.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "retained rows before death",
   "value": "788"
  },
  {
   "name": "killing prime",
   "value": "34651"
  },
  {
   "name": "probability lower bound",
   "value": "\\frac{30}{10122636018096802972123609950}"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "This refutes a per-fiber selection-only extension guarantee. It does not show full posterior extinction.",
 "evidence": [
  {
   "line": 29,
   "path": "analysis/r12_haar_unselected_fiber_extinction/README.md",
   "quote": "完整旧保留面板"
  },
  {
   "line": 45,
   "path": "analysis/r12_haar_unselected_fiber_extinction/README.md",
   "quote": "the second witness remains"
  }
 ]
}
```

## PR #1253: Give sharp reserve counts for one retained-panel release
https://github.com/Samsen879/a303656/pull/1253 | head 356e2e8f5490 | created 2026-11-30 | disputed fields: route

Main document: `analysis/r12_haar_layer_reserve/README.md`

```text
# Give sharp reserve counts for one retained-panel release

**一次实际同时新增 \(m\) 行时，若这些行都读取同一个新轴层，最少需要 \(m+1\) 个预先选定的备选类别。** 这里的「类别」固定了这批新增行的全部实际读取。原生完整保留面板在 \(Y=120\to121\) 时同时新增 23、67 两行，恰需 **3 个**这样的备选。34651 的单行反控则恰需 **2 个**。 [原五行种子](https://github.com/Samsen879/a303656/pull/367) · [原生私人阶剥除](https://github.com/Samsen879/a303656/pull/1202)

### 最小备选数的判据

先固定一个通过旧目标的粗纤维。在新目标揭示前，从它的实际 CRT 提升中选择若干等体积、正质量的类别，并固定每个类别在全部 \(m\) 个新增行上的读取。

- **至少需要 \(m+1\) 个。** 若类别数不超过 \(m\)，可给每个类别分配一个不同的新行，并把该行的目标设成这个类别的读取。不同素数上的这些目标可由 CRT 同时实现。
- **共同轴上有 \(m+1\) 个不同读值就足够。** 固定另一轴，在共同轴上取 \(m+1\) 个提升，使每条新增行都单射。每行至多删掉一个类别，至少留下一个。对所选等体积备选的并，存活比例至少为 \(1/(m+1)\)。

这一定义很重要。若允许把仍包含所有新坐标的整个粗纤维称为一个类别，计数问题就不同了。

对一般实际保留截止 \(Y=\ell^{e+1}\)，同刻新增的每行至少在一条轴上读取 \(\ell^e\)，旧行则不读取该层。先冻结其它周期因子和低层，得到真实的 \(\ell\times\ell\) 提升格。每个新行素数 \(p\equiv1\bmod 2\ell^e\)，所以 \(m\le(\ell-1)/2\)。若没有共同读取轴，仍有一个统一的备选数上界：取任意满足
\[
(\ell^2+1)^m(m/\ell)^r<1
\]
的整数 \(r\)。每个目标组合最多覆盖格点的 \(m/\ell\)，每行在格上至多有 \(\ell^2\) 个实际读值，外加一种「读不到」情况。取 \(r\) 个均匀格点并对目标组合做并集界，即得一个至多 \(r\) 类的备选集。这个一般上界未断言 \(m+1\) 在所有混合轴情形都可达。

### 原生的三类最小证书

固定种子 `566731091`、胜出相位 \((0,5)\)，并令旧保留行 43 的目标为 3。截止 120，除种子外只有 43 在完整保留面板中。截止 121 恰新增 23、67。两行的两轴实际阶均为 11。

粗纤维 \((u,v)\equiv(0,0)\bmod(315,35)\) 通过所有旧目标。选三个类别
\[
(u,v)\equiv(0,0),\ (315,0),\ (630,0)\pmod{(3465,385)}.
\]

| 类别 | 23 读取 | 67 读取 |
|---|---:|---:|
| 第一类 | 21 | 44 |
| 第二类 | 1 | 16 |
| 第三类 | 13 | 35 |

两行各自单射，故任意目标保留至少一类。目标 `23=21, 67=16` 恰杀掉前两类，第三类存活。与种子条件合在一起，这是同一个 CRT 余类 `44919518202947 mod 46088143466904`。

**只有数
```

**pass1**
```json
{
 "route": "LOCAL_POSITIVITY",
 "route_proposal": null,
 "subroute": "single-release Haar reserves",
 "headline": "A common injective fresh axis gives a sharp reserve of m+1 classes for m simultaneously released rows; the native double release needs three.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  367,
  1202
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "double release reserve",
   "value": "3"
  },
  {
   "name": "single release reserve",
   "value": "2"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The sharp control concerns one release and a fixed parent fibre.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r12_haar_layer_reserve/README.md",
   "quote": "**一次实际同时新增 \\(m\\) 行时，若这些行都读取同一个新轴层，最少需要 \\(m+1\\) 个预先选定的备选类别。** 这里的「类别」固定了这批新增行的全部实际读取。原生完整保留面板在 \\(Y=120\\to121\\) 时同时新增 23、67 两行，恰需 **3 个**这样的备选。34651 的单行反控则恰需 **2 个**。"
  },
  {
   "line": 44,
   "path": "analysis/r12_haar_layer_reserve/README.md",
   "quote": "Replay: `node verify.js`."
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "Haar fresh-axis reserves",
 "headline": "One retained-panel release with a common injective fresh-axis read needs exactly m plus one preselected classes, with a native two-row sharp example.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  367,
  1202
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "sharp reserve size",
   "value": "m+1"
  },
  {
   "name": "native cutoff change",
   "value": "Y=120\\to121"
  },
  {
   "name": "native reserve",
   "value": "3"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "Finite native release controls support a general combinatorial rule under a common injective axis. Multiple simultaneous stages and posterior positivity are not established.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r12_haar_layer_reserve/README.md",
   "quote": "**一次实际同时新增 \\(m\\) 行时，若这些行都读取同一个新轴层，最少需要 \\(m+1\\) 个预先选定的备选类别。** 这里的「类别」固定了这批新增行的全部实际读取。原生完整保留面板在 \\(Y=120\\to121\\) 时同时新增 23、67 两行，恰需 **3 个**这样的备选。34651 的单行反控则恰需 **2 个**。 [原五行种子](https://github.com/Samsen879/a303656/pull/367) · [原生私人阶剥除](https://github.com/Samsen879/a303656/pull/1202)"
  },
  {
   "line": 22,
   "path": "analysis/r12_haar_layer_reserve/README.md",
   "quote": "固定种子 `566731091`、胜出相位 \\((0,5)\\)，并令旧保留行 43 的目标为 3。截止 120，除种子外只有 43 在完整保留面板中。截止 121 恰新增 23、67。两行的两轴实际阶均为 11。"
  },
  {
   "line": 35,
   "path": "analysis/r12_haar_layer_reserve/README.md",
   "quote": "两行各自单射，故任意目标保留至少一类。目标 `23=21, 67=16` 恰杀掉前两类，第三类存活。与种子条件合在一起，这是同一个 CRT 余类 `44919518202947 mod 46088143466904`。"
  }
 ]
}
```

## PR #1273: Use an exact Lucas trace to control two missing shifts on the protected Pell family
https://github.com/Samsen879/a303656/pull/1273 | head 229f13dc8374 | created 2026-11-30 | disputed fields: route

Main document: `analysis/r12_pell_lucas_two_shifts/README.md`

```text
# Use an exact Lucas trace to control two missing shifts on the protected Pell family

在**替代七正曲线的原保护进程**上，找到了一个新的 Lucas 原始素因子证书：1483 排除 \(+4\) 的一整条子进程。另一个由同一迹多项式选出的素数 41，是 \(+8\) 在整条进程上的确切高斯范数因子。两项都在实际 Pell 指数上计算。

### 原生 \(+4\) 否决

沿用上一轮的共同指数
\[
m=m_0+Pr,\qquad
m_0=n+66(T/67)+67T\cdot21513,\qquad
P=67T\cdot479^2\cdot3559^2 .
\]
令 \(\delta=\gamma^4\)。模 1483，\(\delta\) 的阶恰为 \(371=7\cdot53\)。因此 1483 首次整除固定 Lucas 序列
\[
U_j=\frac{\delta^j-\delta^{-j}}{\delta-\delta^{-1}}
\]
的第 371 项。这里分母模 1483 可逆，且阶为奇数，所以 \(U_j\equiv0\) 当且仅当 \(371\mid j\)。

发现阶段使用了七阶迹多项式。若 \(V=\operatorname{Tr}(\delta^m)\)，则
\[
4D^2(t+4)=125(V-2)^2+180D(V-2)+16D^2.
\]
把右端与七阶迹多项式 \(V^3+V^2-2V-1\) 取结式，得到候选因子 1483。回到原进程，模 1483 的步长阶为 53，完整轨道只有 \(r=10\bmod53\) 命中。提升到平方模得到
\[
\frac{t(m_0+P(10+53u))+4}{1483}
\equiv430+431u\pmod{1483}.
\]
所以除 \(u\equiv319\bmod1483\) 外，这一根类全部有确切奇赋值一。特别地，
\[
\boxed{r\equiv10\pmod{78599}\quad\Longrightarrow\quad
t+4\equiv637690=1483\cdot430\pmod{1483^2}.}
\]
1483 是 \(3\bmod4\) 的素数，故此子进程没有 \(+4\) 两平方表示。它仍保留原七正、47 负和 \(e=73\)。\(r=0\) 给出严格反控，\(1483\nmid t+4\)，所以该素数无法排除整条父进程。

对 \(+8\)，同一七阶迹选出了 41。原进程上 \(\delta^m\equiv(7,5)\bmod41\)，等价于 \(50Z^2+9\equiv0\bmod41\)。由
\[
5(t+8)=(50Z^2+9)^2-41
\]
可知整条进程上 \(v_{41}(t+8)=1\)。因 \(41=5^2+4^2\) 且 \(v_2(t+8)=3\)，\(+8\) 精确归约到判断 \((t+8)/(8\cdot41)\) 是否为两平方和。该余因子仍未判定。

### 标准库复验

使用此前同一份 `verify47.py`。以下重建单位、复验结式因子、走完 53 个浅相位，并检查模 \(1483^2\) 的完整重复周期。



Replay: `python3 -I -S -B verify.py`. The exact 1483 obstruction concerns one progressional slice; the 41 n
```

Claim-marker lines:
```text
analysis/r12_pell_lucas_two_shifts/README.md:47: Replay: `python3 -I -S -B verify.py`. The exact 1483 obstruction concerns one progressional slice; the 41 norm factor concerns the full rephased progression. Neither yields a new positive.
```

**pass1**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "Lucas trace controls at +4 and +8",
 "headline": "A Lucas-rank prime vetoes +4 on one protected slice, and the same trace sieve finds an exact split Gaussian factor at +8 on the whole parent.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1254
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "Lucas rank",
   "value": "371"
  },
  {
   "name": "inert veto prime",
   "value": "1483"
  },
  {
   "name": "split norm factor",
   "value": "41"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The +4 veto is the principal obstruction. The secondary +8 extraction leaves its cofactor unresolved.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r12_pell_lucas_two_shifts/README.md",
   "quote": "在**替代七正曲线的原保护进程**上，找到了一个新的 Lucas 原始素因子证书：1483 排除 \\(+4\\) 的一整条子进程。另一个由同一迹多项式选出的素数 41，是 \\(+8\\) 在整条进程上的确切高斯范数因子。两项都在实际 Pell 指数上计算。"
  },
  {
   "line": 47,
   "path": "analysis/r12_pell_lucas_two_shifts/README.md",
   "quote": "Replay: `python3 -I -S -B verify.py`. The exact 1483 obstruction concerns one progressional slice; the 41 norm factor concerns the full rephased"
  }
 ]
}
```

**pass2**
```json
{
 "route": "PELL_JR",
 "route_proposal": null,
 "subroute": "protected Pell Lucas trace gates",
 "headline": "A rank-371 Lucas prime blocks plus four along a protected subprogression; another exact trace factor contributes to plus eight on the parent progression.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "inert veto prime",
   "value": "1483"
  },
  {
   "name": "Lucas rank",
   "value": "371"
  },
  {
   "name": "split norm factor",
   "value": "41"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The split factor leaves a plus-eight cofactor unresolved.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r12_pell_lucas_two_shifts/README.md",
   "quote": "在**替代七正曲线的原保护进程**上，找到了一个新的 Lucas 原始素因子证书：1483 排除 \\(+4\\) 的一整条子进程。另一个由同一迹多项式选出的素数 41，是 \\(+8\\) 在整条进程上的确切高斯范数因子。两项都在实际 Pell 指数上计算。"
  },
  {
   "line": 13,
   "path": "analysis/r12_pell_lucas_two_shifts/README.md",
   "quote": "令 \\(\\delta=\\gamma^4\\)。模 1483，\\(\\delta\\) 的阶恰为 \\(371=7\\cdot53\\)。因此 1483 首次整除固定 Lucas 序列"
  },
  {
   "line": 47,
   "path": "analysis/r12_pell_lucas_two_shifts/README.md",
   "quote": "Replay: `python3 -I -S -B verify.py`. The exact 1483 obstruction concerns one progressional slice; the 41 norm factor concerns the full rephased progression. Neither yields"
  }
 ]
}
```

## PR #1285: Reduce the protected +8 norm lift to two denominators and two ellipses
https://github.com/Samsen879/a303656/pull/1285 | head 6c76bf27b325 | created 2026-11-30 | disputed fields: route

Main document: `analysis/r12_pell_plus8_two_denominator/README.md`

```text
# Reduce the protected +8 norm lift to two denominators and two ellipses

**三分母可以严格缩成 \(\{1,3\}\)**。对原保护进程上的同一个 \(W=(t+8)/328\)，这给出两条有限二元椭圆，再加一个精确的高斯除数提升条件。尚未找到受保护指数上的命中，\( +8 \) 状态仍为未知。

### 去掉分母 5 的全局关系

沿用 \(\theta=\sqrt{41}\)、\(F=\mathbb Q(\theta)\)、\(L=F(i)\) 及 \(\alpha=A+B\theta\)。关键整数是
\[
\lambda=\frac{7+\theta+i(5+\theta)}2\in\mathcal O_L,\qquad
N_{L/F}(\lambda)=39+6\theta,\qquad
N_{L/\mathbb Q}(\lambda)=45.
\]
因此 \((\lambda)=\mathfrak p_5\mathfrak q_3\)，其中两个素理想的范数分别为 5 和 9。5 在 \(L/\mathbb Q\) 完全分裂，取 \(\lambda\) 的四个共轭就覆盖 5 上的每一种取向。3 在 \(F\) 惰性、在 \(L/F\) 分裂，因此 \((3)=\mathfrak q_3\bar{\mathfrak q}_3\)。这给出
\[
[\mathfrak p_5]=[\bar{\mathfrak q}_3].
\]

上一轮的 Minkowski 分母证明中，范数小于 25 的代表若含 5 上的素理想，就只能含一个，且不能同时含 3 上的素理想。用上面的类关系把该因子换成 3 上的代表即可。2 上的因子仍在 \(\mathfrak J/\bar{\mathfrak J}\) 中抵消。所以在**原 \(W\)** 上，
\[
W\text{ 是两个整数平方之和}
\iff
\exists\,d\in\{1,3\},\quad U,V\in\mathcal O_F,\quad U^2+V^2=d^2\alpha.
\]
而且此时取 \((U+iV)/d\) 到 \(\mathbb Q(i)\) 的相对范数，直接得到高斯整数坐标。所得高斯有理数的分母只能含 2、3，而整数范数禁止约分后的分母含这两个素数。

### 原目标的有限椭圆接口

写 \(U=(x+y\theta)/2,\ V=(z+w\theta)/2\)。整数环奇偶性推出 \(H=y^2+w^2\) 和 \(zy-xw\) 均为偶数。取 \(h=H/2,\ l=(zy-xw)/2\)，得到
\[
\boxed{X^2+41l^2=d^4 W,\qquad X=41h-d^2A.}
\]
原范数直线恒有 \(A\equiv-1\bmod41\)、\(W\equiv2\bmod3\)。故可直接限制 \(X\equiv d^2\bmod41\)，并在 \(d=1\) 支再要求 \(3\mid X\)。

椭圆点的提升也有充要条件。由 \(X\) 恢复 \(H=2(X+d^2A)/41>0\)，令 \(F_g=2d^2B+2il\)。只需存在高斯除数 \(G\mid F_g\)，使
\[
N(G)=H,\qquad F_g/G\equiv\bar G\pmod2.
\]
若命中，直接取 \(x+iz=F_g/G,\ y+iw=\bar G\)，即可复原四个整数。该接口把原四坐标问题降为**两个二元椭圆及一个
```

**pass1**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "protected +8 two-denominator lift",
 "headline": "A norm-45 ideal relation removes denominator five, leaving two finite ellipses and an exact Gaussian lift test for the same protected +8 cofactor.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1281
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "remaining denominators",
   "value": "\\{1,3\\}"
  },
  {
   "name": "protected quotient denominator",
   "value": "328"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The previous denominator bound and the failure of the integral-only test remain part of the argument. No native ellipse hit is known.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r12_pell_plus8_two_denominator/README.md",
   "quote": "**三分母可以严格缩成 \\(\\{1,3\\}\\)**。对原保护进程上的同一个 \\(W=(t+8)/328\\)，这给出两条有限二元椭圆，再加一个精确的高斯除数提升条件。尚未找到受保护指数上的命中，\\( +8 \\) 状态仍为未知。"
  },
  {
   "line": 7,
   "path": "analysis/r12_pell_plus8_two_denominator/README.md",
   "quote": "沿用 \\(\\theta=\\sqrt{41}\\)、\\(F=\\mathbb Q(\\theta)\\)、\\(L=F(i)\\) 及 \\(\\alpha=A+B\\theta\\)。关键整数是"
  }
 ]
}
```

**pass2**
```json
{
 "route": "PELL_JR",
 "route_proposal": null,
 "subroute": "protected Pell plus-eight norm lift",
 "headline": "An ideal-class relation eliminates denominator five and reduces the protected plus-eight norm lift to two binary ellipses with an exact Gaussian lift test.",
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
   "name": "remaining denominators",
   "value": "\\{1,3\\}"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The reduction is proved for the protected progression. Its literal norm status remains open.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r12_pell_plus8_two_denominator/README.md",
   "quote": "**三分母可以严格缩成 \\(\\{1,3\\}\\)**。对原保护进程上的同一个 \\(W=(t+8)/328\\)，这给出两条有限二元椭圆，再加一个精确的高斯除数提升条件。尚未找到受保护指数上的命中，\\( +8 \\) 状态仍为未知。"
  },
  {
   "line": 10,
   "path": "analysis/r12_pell_plus8_two_denominator/README.md",
   "quote": "N_{L/F}(\\lambda)=39+6\\theta,\\qquad"
  }
 ]
}
```

## PR #1286: Give a denominator-free class-number-one norm criterion for the original Pell +25
https://github.com/Samsen879/a303656/pull/1286 | head c40f61c0e117 | created 2026-11-30 | disputed fields: route

Main document: `analysis/r12_pell_nine_plus25_class_one/README.md`

```text
# Give a denominator-free class-number-one norm criterion for the original Pell +25

替代曲线的 \(+8\) 仍未判定。两分母接口把问题缩到了两个椭圆，但原 Pell 数据只给出 \(+41\) 的模根。尚未得到可用的平方内容、\(-41\) 根或奇赋值否决。我转查了 **#213 原九正曲线的 \(+25\)**，得到一个适用于原保护进程的**无分母整数范数判据**。[原 #213](https://github.com/Samsen879/a303656/pull/213)

### 原 \(+25\) 的无分母判据

沿用 #213 的实际 \(Z=2yw\)，令
\[
C=\frac{t+25}{5}=100Z^4+36Z^2+5,\qquad
\theta=\sqrt{-11},\quad \omega=\frac{1+\theta}{2}.
\]
在 \(F=\mathbb Q(\theta)\) 中取
\[
\alpha=(-2-4Z^2)+(1+6Z^2)\omega
      =\frac{-(3+2Z^2)+(1+6Z^2)\theta}{2}.
\]
则 \(N_{F/\mathbb Q}(\alpha)=C\)。两半整数坐标的奇数分子互素，因为 \(3(3+2Z^2)-(1+6Z^2)=8\)。原进程上又有 \(11\mid Z\)，因此 \(11\nmid C\)。于是 \(C\) 的每个素因子都在 \(F\) 分裂，且只整除 \(\alpha\) 的一个取向。

设 \(L=F(i)\)。对原保护进程的每一个指数，
\[
\boxed{t+25\text{ 是两个整数平方之和}
\iff \exists\,U,V\in\mathbb Z[\omega]\ :\ U^2+V^2=\alpha.}
\]
右侧命中后，取 \(U+iV\) 到 \(\mathbb Q(i)\) 的相对范数，直接取得 \(C\) 的高斯整数坐标。再乘 \(2+i\)，即得同一个 \(t+25\) 的整数坐标。

证明的关键是 **\(L\) 的普通类数为 1**。其判别式绝对值为 \(44^2\)，Minkowski 界为 \(66/\pi^2<7\)。2 在 \(F\) 惰性，在 \(L/F\) 分歧，其唯一素理想由 \(1+i\) 生成，范数为 4。3 在 \(\mathbb Q(i)\) 惰性，因此没有范数 3 的素理想。5 完全分裂，而且
\[
N_{L/F}(\omega+i)=\omega^2+1=\omega-2,\qquad
N_{F/\mathbb Q}(\omega-2)=5 .
\]
所以 5 上的四个素理想也都是主理想，覆盖了 Minkowski 界内的所有候选。

若 \(C\) 是高斯范数，奇素数处的相对范数条件由上述本原分裂和偶赋值保证。在 2 处，原 \(4\mid Z\) 给出 \(\alpha/(\omega-2)\equiv1\bmod16\)，故该比值为局部平方，而 \(\omega-2\) 已有显式相对范数。循环扩张 \(L/F\) 的 Hasse 范数定理先给出域中的解。随后把其主理想改为满足 \(\mathfrak A\bar{\mathfrak A}=(\alpha)\) 的整理想。两者之比形如 \(\mathfrak B/\bar{\mathfrak B}\)，类数 1 使 \(\mathfrak B=(b)
```

**pass1**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "original +25 class-number-one norm",
 "headline": "The original nine-positive Pell progression has a denominator-free integral norm criterion for +25 over the class-number-one biquadratic extension.",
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
   "name": "imaginary quadratic radicand",
   "value": "-11"
  },
  {
   "name": "class number",
   "value": "1"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "This switches from the alternative +8 curve to the original #213 progression and produces a criterion without a new protected witness.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r12_pell_nine_plus25_class_one/README.md",
   "quote": "得到一个适用于原保护进程的**无分母整数范数判据**。[原 #213](https://github.com/Samsen879/a303656/pull/213)"
  },
  {
   "line": 9,
   "path": "analysis/r12_pell_nine_plus25_class_one/README.md",
   "quote": "C=\\frac{t+25}{5}=100Z^4+36Z^2+5,\\qquad"
  }
 ]
}
```

**pass2**
```json
{
 "route": "PELL_JR",
 "route_proposal": null,
 "subroute": "protected Pell +25 norm criterion",
 "headline": "The original nine-positive Pell family has a denominator-free integral norm criterion for +25 using the class-number-one field of discriminant negative eleven.",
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
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "This equivalence is on the original protected progression. Neither a new +25 witness nor the alternative curve's +8 is established.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r12_pell_nine_plus25_class_one/README.md",
   "quote": "我转查了 **#213 原九正曲线的 \\(+25\\)**，得到一个适用于原保护进程的**无分母整数范数判据**。[原 #213](https://github.com/Samsen879/a303656/pull/213)"
  },
  {
   "line": 17,
   "path": "analysis/r12_pell_nine_plus25_class_one/README.md",
   "quote": "则 \\(N_{F/\\mathbb Q}(\\alpha)=C\\)。两半整数坐标的奇数分子互素，因为 \\(3(3+2Z^2)-(1+6Z^2)=8\\)。原进程上又有 \\(11\\mid Z\\)，因此 \\(11\\nmid C\\)。于是 \\(C\\) 的每个素因子都在 \\(F\\) 分裂，且只整除 \\(\\alpha\\) 的一个取向。"
  }
 ]
}
```

