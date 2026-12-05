# Adjudication packet 07 (25 disputes)

## PR #1307: Native cubic: prove square-gate coefficient rigidity and delimit it
https://github.com/Samsen879/a303656/pull/1307 | head f8fbd4d7ac5c | created 2026-11-30 | disputed fields: route

Main document: `analysis/native-cubic-square-coefficient-rigidity/README.md`

```text
# Native cubic: prove square-gate coefficient rigidity and delimit it

**两条次数限制都不能从完整范数差推出。** 一组整数系数三行可同时达到 \(\deg_XR_3=2,\ \deg_XR_4=3\)，其中 \(X=(x,u,v)\)。另一方面，在上轮的低次范围内，原生逐层消失可加强成**逐系数消失**。平方门因此迫使形式恒等式 \(t^2R=R_2T^2\)。

### 高次数的完整三行对照

沿用 \(H=x^2+y^2,\ \Delta_i=H-h_i,\ r=h_2-h_1\)。任取符合支撑的实齐次三次式 \(G\)，令
\[
F_0=G+i(G+zr),\qquad
F_1=F_0+2z\Delta_1,\qquad F_2=F_0+2iz\Delta_2.
\]
由两个正交方向上的范数差，直接得到
\[
N(F_i)-N(F_0)=R\Delta_i,\qquad R=4z(G+z\Delta_1).
\]
取 \(G=xvy+x^2v\)，则
\[
R_2=4z^2,\qquad R_3=4zxv,\qquad
R_4=4zx^2v+4z^2(x^2-u^2-z^2).
\]
三行都符合 \(y^2\) 系数仅含 \(z,w\)、\(y\) 系数中含 \(x\) 的项仅为 \(xv\) 的限制。\(R(v=0)\ne0\)。此外，\(R_3\in(z,w)\) 本来就由完整恒等式的 \(y^3\) 层推出，所以这里的二次高变量层已达到 \(R_3\) 的最大可能次数。\(R_4\) 的纯高变量四次层仍需另行分析。

该对照在原生点上 \(R>0\)，而且 \(R_2\) 是平方。它仍过不了平方门：在括号 \(G+z\Delta_1\) 中，只有 \(x^2v\) 是 \(5\)-进单位。因此
\[
v_5(R)=v_5(z)=348075,
\]
为奇数。这个排除不依赖分母盒。

### 低次分支的逐系数刚性

保留上轮的显式范围：\(\deg_XR_3\le1,\ \deg_XR_4\le2\)，三行高斯整数系数的实、虚部各不超过 \(2^{18981}\)，且 \(T=ty+B_0,\ B_0=bz+dw\)，其中 \(t,b,d\) 是绝对值不超过 \(2^{21130}\) 的整数，\(t\ne0\)。**这些是定理假设，不是对全部乘子或全部分母的覆盖。**

令
\[
P=t^2R_3-2tB_0R_2,\qquad Q=t^2R_4-B_0^2R_2.
\]
上一轮的整数间隙与次数分离表明，若原生 \(R=(cT)^2\)，则 \(P,Q\) 的各个 \(X\)-次数层在原生点分别为零。现在可进一步证明这些层是**零多项式**。

令 \(a=(E-K)/2,\ b_*=U/2,\ n=W/2\)。在固定的高、低变量次数层中，抽去公共的 \(v\) 幂和 \(z\) 幂后，单项式取值为
\[
3^{ja+kb_*}5^{\ell n},\qquad j+k\le4.
\]
取 \(\eta=81004\)。原生指数满足
\[
\frac{7n}{5}>2a+4b_*+\eta,\qquad
\frac{5n}{3}<3a-4b_*-\eta,\qquad
a>5b_*,\quad b_*>\eta.
\]
由 \(7/5<\log_3 5<5/3\)，任意两个不同单项式的比值或其倒数都大于 \(3^\eta\)。具体地，\(\ell\) 相同时用 
```

**pass1**
```json
{
 "route": "NATIVE_MISC",
 "route_proposal": null,
 "subroute": "coefficient-level square rigidity",
 "headline": "The low-degree square gate strengthens to a coefficient identity, but an explicit complete cubic identity violates both degree assumptions used to obtain it.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1303
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The main advance both strengthens the scoped method and shows its restriction cannot follow formally. The higher-degree control has odd 5-adic valuation.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/native-cubic-square-coefficient-rigidity/README.md",
   "quote": "**两条次数限制都不能从完整范数差推出。** 一组整数系数三行可同时达到 \\(\\deg_XR_3=2,\\ \\deg_XR_4=3\\)，其中 \\(X=(x,u,v)\\)。另一方面，在上轮的低次范围内，原生逐层消失可加强成**逐系数消失**。平方门因此迫使形式恒等式 \\(t^2R=R_2T^2\\)。"
  },
  {
   "line": 61,
   "path": "analysis/native-cubic-square-coefficient-rigidity/README.md",
   "quote": "Replay: `python3 -I -B verify.py (SymPy)`."
  }
 ]
}
```

**pass2**
```json
{
 "route": "ALGEBRAIC",
 "route_proposal": null,
 "subroute": "native cubic square-gate rigidity",
 "headline": "Complete norm differences do not imply either degree cap, although the square gate forces coefficient rigidity when both low-degree hypotheses are imposed.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1303
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "counterexample degree pair",
   "value": "\\deg_XR_3=2,\\ \\deg_XR_4=3"
  },
  {
   "name": "Gaussian coefficient cap",
   "value": "2^{18981}"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The counterexample is to formal degree implications, not an ordinary-height native solution. The stated positive rigidity is limited to the lower degree range.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/native-cubic-square-coefficient-rigidity/README.md",
   "quote": "**两条次数限制都不能从完整范数差推出。** 一组整数系数三行可同时达到 \\(\\deg_XR_3=2,\\ \\deg_XR_4=3\\)，其中 \\(X=(x,u,v)\\)。另一方面，在上轮的低次范围内，原生逐层消失可加强成**逐系数消失**。平方门因此迫使形式恒等式 \\(t^2R=R_2T^2\\)。"
  },
  {
   "line": 31,
   "path": "analysis/native-cubic-square-coefficient-rigidity/README.md",
   "quote": "保留上轮的显式范围：\\(\\deg_XR_3\\le1,\\ \\deg_XR_4\\le2\\)，三行高斯整数系数的实、虚部各不超过 \\(2^{18981}\\)，且 \\(T=ty+B_0,\\ B_0=bz+dw\\)，其中 \\(t,b,d\\) 是绝对值不超过 \\(2^{21130}\\) 的整数，\\(t\\ne0\\)。**这些是定理假设，不是对全部乘子或全部分母的覆盖。**"
  }
 ]
}
```

## PR #1330: Classify the standalone carry obstruction by a dihedral quartic
https://github.com/Samsen879/a303656/pull/1330 | head 535da167184b | created 2026-11-30 | disputed fields: route

Main document: `analysis/standalone-native-gate-d4/README.md`

```text
# Classify the standalone native two-equation gate over odd primes

The system has **0, 2, or 4 solutions** over \(\mathbb F_p\). The exceptional odd primes \(5,17,59\) all give **0**.

For any other odd prime, write \(\chi(a)=\left(\frac ap\right)\). The exact classification is:

| Condition | Number of solutions \((u,y)\) |
|---|---:|
| \(\chi(17)=-1\) | 0 |
| \(\chi(17)=1,\ \chi(59)=-1\) | 2 |
| \(\chi(17)=\chi(59)=1,\ \chi(44+2r)=-1\), where \(r^2=59\) | 0 |
| \(\chi(17)=\chi(59)=1,\ \chi(44+2r)=1\), where \(r^2=59\) | 4 |

Either choice of \(r\) gives the same character in the last two rows.

### Proof

Eliminating \(y\) gives the resultant
\[
(1+3u^2)^2+2(5u)^2(u^2-1)
=59u^4-44u^2+1.
\]
Any solution has \(u\ne0\). For \(p\ne5\), setting \(t=u^2\) therefore reduces the problem to finding a **nonzero square root value \(t\)** of
\[
59t^2-44t+1=0.
\]
Each such \(t\) gives two choices of \(u\). For each one, the unique \(y=-(1+3t)/(5u)\) satisfies both equations.

The quadratic discriminant is \(100\cdot17\). Away from \(5,17,59\), its roots exist precisely when \(\chi(17)=1\), and their product is \(1/59\). If \(\chi(59)=-1\), exactly one root is a square. If \(\chi(59)=1\), take \(r^2=59\) and let \(t,t'\) be the two roots. Then
\[
\frac{(t+1/r)^2}{t}
=t+t'+\frac2r
=\frac{44+2r}{59}.
\]
The numerator is nonzero since \(t=-1/r\) would force \(t=t'\). Taking characters gives \(\chi(t)=\chi(44+2r)\). The two choices of sign agree since \((44+2r)(44-2r)=100\cdot17\) is a nonz
```

**pass1**
```json
{
 "route": "PADIC_LIFTS",
 "route_proposal": null,
 "subroute": "standalone quartic Hensel gate",
 "headline": "A standalone quartic gate has an exact odd-prime root law, dihedral splitting field and unique lifts from all nonexceptional roots.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEUTRAL",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "zero-root density",
   "value": "5/8"
  },
  {
   "name": "two-root density",
   "value": "1/4"
  },
  {
   "name": "four-root density",
   "value": "1/8"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The density law is a classification of this standalone system. Extension to source lifts besides the special 11-adic transport is unestablished.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/standalone-native-gate-d4/README.md",
   "quote": "The system has **0, 2, or 4 solutions** over \\(\\mathbb F_p\\). The exceptional odd primes \\(5,17,59\\) all give **0**."
  },
  {
   "line": 46,
   "path": "analysis/standalone-native-gate-d4/README.md",
   "quote": "Its Galois group is the **dihedral group of order \\(8\\)**. Among primes, the natural densities for **0, 2, and 4** solutions to the finite-field system"
  },
  {
   "line": 80,
   "path": "analysis/standalone-native-gate-d4/README.md",
   "quote": "For this standalone polynomial system with its literal coefficients, every solution at a nonexceptional prime lifts uniquely to \\(\\mathbb Z_p\\). Indeed \\(5u\\) is a unit,"
  }
 ]
}
```

**pass2**
```json
{
 "route": "ALGEBRAIC",
 "route_proposal": null,
 "subroute": "standalone dihedral gate roots",
 "headline": "A dihedral quartic classifies the reduced gate over every odd prime and gives natural densities for the three possible root counts.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEUTRAL",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1324
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "zero-root density",
   "value": "5/8"
  },
  {
   "name": "two-root density",
   "value": "1/4"
  },
  {
   "name": "four-root density",
   "value": "1/8"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The standalone polynomial gate does not identify the original native lift at arbitrary primes.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/standalone-native-gate-d4/README.md",
   "quote": "The system has **0, 2, or 4 solutions** over \\(\\mathbb F_p\\). The exceptional odd primes \\(5,17,59\\) all give **0**."
  },
  {
   "line": 14,
   "path": "analysis/standalone-native-gate-d4/README.md",
   "quote": "Either choice of \\(r\\) gives the same character in the last two rows."
  },
  {
   "line": 46,
   "path": "analysis/standalone-native-gate-d4/README.md",
   "quote": "Its Galois group is the **dihedral group of order \\(8\\)**. Among primes, the natural densities for **0, 2, and 4** solutions to the finite-field system"
  }
 ]
}
```

## PR #1339: Establish rigorous first-order denominator obstructions in selected cubic classes
https://github.com/Samsen879/a303656/pull/1339 | head 01c94390deec | created 2026-11-30 | disputed fields: route

Main document: `analysis/native-one-denominator-first-order/README.md`

```text
# Establish rigorous first-order denominator obstructions in selected cubic classes

在原三标签的完整范数差模型中，我证明了两类一次 \(T\) 情形的排除。第一类在 \(T=0\) 上由实虚部的公因子决定，能迫使二次对齐或直接排除形式恒等式。第二类允许三行都含一个 \(T\)，并且两条差都恰含一次 \(T\)。这一类有完整形式对照，但在纯高位二次项消失时，正平方门严格不可能。**没有得到新的原生整数正例。**

沿用原 \(H=x^2+y^2,\ h_1=u^2+z^2,\ h_2=v^2+w^2\) 和 \(\Delta_i=H-h_i\)，所有原生幂指数、系数盒及六标记条件照旧。形式变量彼此独立。只把差向量假设放宽为
\[
F_i-F_0=TJ_i,\qquad
N(F_i)-N(F_0)=T^2D\Delta_i,\qquad R=T^2D\ne0.
\]
其中 \(T=ty+bz+cw\)，\(J_i\) 齐次二次，三次式 \(F_i\) 无 \(y^3\)，且 \([y^2]F_i\) 是 \(z,w\) 的线性式。比较 \(y^4\) 系数仍给出 \(D\in\mathbb Q[z,w]_2\)。下述障碍在施加六标记以前已经成立。

### 1. 公因子给出一次对齐的升阶条件

用 \(s=T\) 作坐标，以横线表示 \(s=0\) 特化。若 \(\bar F_0\ne0\)，写
\[
\bar F_0=gA,\qquad
g=\gcd(\Re\bar F_0,\Im\bar F_0)
\quad\text{于 }\mathbb R[x,u,v,z,w].
\]
取 \(g\) 为实齐次式，并使 \(A\) 的实虚部互素。范数差的一阶项给出 \(\Re(\overline A\,\bar J_i)=0\)。实多项式环中的互素性于是给出
\[
\bar J_i=i\beta_i A,\qquad \deg\beta_i=\deg g-1
\]
对非零 \(\beta_i\) 成立。这也覆盖 \(A\) 某一分量为零的情形，因为另一分量此时必为非零常数。

- **\(g\) 为常数。** 两个 \(\beta_i\) 都为零，故 \(T^2\mid F_i-F_0\)。原系数盒内可直接应用上一轮的原生 \(5\)-进整数排除。
- **\(g\) 为低位实线性式，只含 \(z,w\)。** 两条完整范数差必迫使 \(g\mid D\)，并且三对行中至少有一对相差 \(T^2\) 的倍数。
- **\(g\) 为实线性式，其高位法向量为 \((n_x,n_u,n_v)\)，三个绝对值满足严格三角不等式。** 两条完整范数差在形式层已经矛盾。这里允许 \(g\) 同时含 \(z,w\)。

后两项的证明只需二阶项。此时 \(\beta_i\) 为实常数。设 \(P=[s]F_0\)，在 \(s=g=0\) 上有
\[
D\Delta_i=\beta_i^2N(A)+2\beta_i\Re(\overline P\,iA).
\tag{1}
\]
若有 \(\beta_i=0\)，(1) 迫使对应 \(D\Delta_i=0\)。若两常数相等且非零，则迫使 \(D(\Delta_1-\Delta_2)=0\)。若两常数非零且不同，消去共同投影得到
\[
D(\beta_2\Delta_1-\beta_1\Delta_2)
=\beta_1\beta_2(\b
```

**pass1**
```json
{
 "route": "NATIVE_MISC",
 "route_proposal": null,
 "subroute": "first-order denominator alignment",
 "headline": "First-order factor comparison upgrades alignment or excludes identities in one class and rules out positive square gates under the specified common-T conditions in another.",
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
 "notes": "The exact control realizes the common-T case with negative quotient. General cubic impossibility is not claimed.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/native-one-denominator-first-order/README.md",
   "quote": "在原三标签的完整范数差模型中，我证明了两类一次 \\(T\\) 情形的排除。第一类在 \\(T=0\\) 上由实虚部的公因子决定，能迫使二次对齐或直接排除形式恒等式。第二类允许三行都含一个 \\(T\\)，并且两条差都恰含一次 \\(T\\)。这一类有完整形式对照，但在纯高位二次项消失时，正平方门严格不可能。**没有得到新的原生整数正例。**"
  },
  {
   "line": 79,
   "path": "analysis/native-one-denominator-first-order/README.md",
   "quote": "两条差都恰含一次 \\(T\\)，两条完整范数差都成立。原生点给出 \\(R<0\\) 及 \\(H+N(F_0)/R=0\\)。它验证了公共 \\(T\\) 分支确实存在，并说明该分支的正号要求有实质作用。以下复验使用小整数来检查恒等式和符号，无须展开原生巨幂。"
  },
  {
   "line": 81,
   "path": "analysis/native-one-denominator-first-order/README.md",
   "quote": "Replay with `python3 -I -B verify.py`."
  }
 ]
}
```

**pass2**
```json
{
 "route": "ALGEBRAIC",
 "route_proposal": null,
 "subroute": "native cubic first-order denominator gates",
 "headline": "First-order gcd alignment blocks specified cubic denominator branches, and two common-factor subclasses cannot satisfy a positive square gate.",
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
 "notes": "The negative-sign control has a different gate sign. No general cubic no-go is obtained.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/native-one-denominator-first-order/README.md",
   "quote": "在原三标签的完整范数差模型中，我证明了两类一次 \\(T\\) 情形的排除。第一类在 \\(T=0\\) 上由实虚部的公因子决定，能迫使二次对齐或直接排除形式恒等式。第二类允许三行都含一个 \\(T\\)，并且两条差都恰含一次 \\(T\\)。这一类有完整形式对照，但在纯高位二次项消失时，正平方门严格不可能。**没有得到新的原生整数正例。**"
  },
  {
   "line": 10,
   "path": "analysis/native-one-denominator-first-order/README.md",
   "quote": "其中 \\(T=ty+bz+cw\\)，\\(J_i\\) 齐次二次，三次式 \\(F_i\\) 无 \\(y^3\\)，且 \\([y^2]F_i\\) 是 \\(z,w\\) 的线性式。比较 \\(y^4\\) 系数仍给出 \\(D\\in\\mathbb Q[z,w]_2\\)。下述障碍在施加六标记以前已经成立。"
  },
  {
   "line": 20,
   "path": "analysis/native-one-denominator-first-order/README.md",
   "quote": "取 \\(g\\) 为实齐次式，并使 \\(A\\) 的实虚部互素。范数差的一阶项给出 \\(\\Re(\\overline A\\,\\bar J_i)=0\\)。实多项式环中的互素性于是给出"
  }
 ]
}
```

## PR #1379: [Tools] Exact degree-p+1 p-adic lattice query count in any dimension
https://github.com/Samsen879/a303656/pull/1379 | head c6d2c564f14d | created 2026-11-30 | disputed fields: route

Main document: `analysis/mixed-taylor-exact-query-count/README.md`

```text
# Exact query complexity on degree p+1 p-adic disks

For every \(d\ge1\) and odd \(p\ge5\), the exact optimal query count on a disk of radii \(r_i=1\), at precision \(p^{p+2}\), is
\[
\boxed{\binom{p+1+d}{d}-\binom{d+1}{2}}.
\]
All \(\binom{p+1+d}{d}\) individual Newton coefficients are live. The saving is one query for each variable and one for each unordered pair of variables.

### General restriction blocks

Translation preserves the global integer-valued lattice, so write the disk substitution as \(x_i=q_i z_i\), where \(q_i=p^{r_i}\). First assume \(r_i\ge1\). Set \(h_i=(x_i^p-x_i)/p\). A basis of the full degree-\(\le p+1\) lattice consists of

- monomials \(x^\alpha\) with \(|\alpha|\le p+1\) and every \(\alpha_i<p\);
- \(h_i\) and \(x_jh_i\) for all \(i,j\), including \(i=j\).

Indeed, the integral Newton coefficients imply \(pf\) has integral Taylor coefficients, since \(|\alpha|\le p+1\) gives \(v_p(\alpha!)\le1\). The reduction of \(pf\) vanishes on \(\mathbb F_p^d\). Reducing it by \(x_i^p-x_i\) in each coordinate leaves a polynomial of separate degrees below \(p\) that vanishes on the grid. That remainder is zero. At total degree \(p+1\), the quotients in this reduction have degree at most one, giving the basis above.

Put \(\gamma_i=(q_i^p-q_i)/p\), so \(v_p(\gamma_i)=r_i-1\). The substitutions
\[
h_i\longmapsto q_i^p h_i(z)+\gamma_i z_i,\qquad
x_jh_i\longmapsto q_i^p q_j z_jh_i(z)+q_j\gamma_i z_i z_j
\]
show that every block is attached to a low monomial. The o
```

**pass1**
```json
{
 "route": "OTHER",
 "route_proposal": "p-adic evaluation and query complexity",
 "subroute": "degree p+1 Smith blocks",
 "headline": "Smith blocks on positive-radius disks give the exact reconstruction-query optimum in any dimension at degree p+1 and precision p^(p+2).",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEUTRAL",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "equal-radius three-dimensional p=5 query count",
   "value": "78"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "A generic query-complexity theorem, with no native K5 advance.",
 "evidence": [
  {
   "line": 36,
   "path": "analysis/mixed-taylor-exact-query-count/README.md",
   "quote": "The optimal number of queries is the number of Smith exponents below \\(p+2\\). At equal radii \\(r_i=1\\), all singleton and linear-block exponents pass, each square"
  },
  {
   "line": 40,
   "path": "analysis/mixed-taylor-exact-query-count/README.md",
   "quote": "\\boxed{W+E+h+\\binom h2.}"
  }
 ]
}
```

**pass2**
```json
{
 "route": "PADIC_LIFTS",
 "route_proposal": null,
 "subroute": "p-adic Taylor query complexity",
 "headline": "Smith blocks give optimal deterministic reconstruction counts for degree-p-plus-one Taylor data on p-adic disks, including unequal radii.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEUTRAL",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1375
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "target precision",
   "value": "p^{p+2}"
  },
  {
   "name": "equal-radius query count",
   "value": "\\binom{p+1+d}{d}-\\binom{d+1}{2}"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "A general mathematical query-optimality theorem with finite controls, despite the tools label. It makes no new native K5 assertion.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/mixed-taylor-exact-query-count/README.md",
   "quote": "For every \\(d\\ge1\\) and odd \\(p\\ge5\\), the exact optimal query count on a disk of radii \\(r_i=1\\), at precision \\(p^{p+2}\\), is"
  },
  {
   "line": 5,
   "path": "analysis/mixed-taylor-exact-query-count/README.md",
   "quote": "\\boxed{\\binom{p+1+d}{d}-\\binom{d+1}{2}}."
  },
  {
   "line": 93,
   "path": "analysis/mixed-taylor-exact-query-count/README.md",
   "quote": "Every query gives at most one field digit on \\(S_k\\). Conversely, the literal Newton grid separates \\(S_k\\), so \\(\\dim S_k\\) of its evaluations suffice. A"
  }
 ]
}
```

## PR #1383: [Tools] Full pre-2p restriction Smith law and first spill at degree 2p−1
https://github.com/Samsen879/a303656/pull/1383 | head c78ac1e64f6d | created 2026-11-30 | disputed fields: route

Main document: `analysis/mixed-taylor-first-spill/README.md`

```text
# Equal-radius restriction through the first high-coordinate spill

At equal radius \(1\), the first spill at degree \(2p-1\) replaces **one block per variable**. The new column \(x_i^{p-1}h_i\), where \(h_i=(x_i^p-x_i)/p\), joins the existing block for \(z_i,h_i\). The replacement block has Smith exponents **\((0,p,2p)\)**. Every other collision still attaches to a single low monomial.

### Full block rule

Let \(p\le D\le 2p-1\), and restrict the total-degree-\(\le D\) globally integer-valued lattice by \(x=a+pz\). Translation preserves the lattice, so the block calculation can use \(a=0\). A basis consists of the low monomials \(x^\alpha\) with every \(\alpha_i<p\), and the high elements \(x^\beta h_i\) with \(|\beta|\le D-p\).

Indeed, \(v_p(\alpha!)\le1\) throughout this degree range, so \(pf\) has integral coefficients. Its reduction vanishes on the field grid. Reducing by \(x_i^p-x_i\) leaves a grid-vanishing polynomial of separate degrees below \(p\), hence zero. The corresponding quotients have total degree at most \(D-p\). The high basis elements have distinct leading monomials because a monomial of degree below \(2p\) has at most one coordinate exponent at least \(p\).

Under dilation,
\[
x^\beta h_i\longmapsto p^{p+|\beta|}z^\beta h_i(z)
  +p^{|\beta|}(p^{p-1}-1)z^{\beta+e_i}.
\]
For an ordinary low monomial \(z^\alpha\) with \(1\le m=|\alpha|\le D-p+1\) and support size \(t\), the \(t\) high columns meeting it give the exponents
\[
m-1,\quad \underbrace{p+m-1,\ld
```

Claim-marker lines:
```text
analysis/mixed-taylor-first-spill/README.md:3: At equal radius \(1\), the first spill at degree \(2p-1\) replaces **one block per variable**. The new column \(x_i^{p-1}h_i\), where \(h_i=(x_i^p-x_i)/p\), joins the existing block for \(z_i,h_i\). The replacement block has Smith exponents
```

**pass1**
```json
{
 "route": "OTHER",
 "route_proposal": "p-adic evaluation and query complexity",
 "subroute": "first Smith spill",
 "headline": "The equal-radius restriction law below degree 2p gives a three-factor spill at degree 2p-1 and exact threshold query counts.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEUTRAL",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "literal value matrices checked",
   "value": "31"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The equal-radius range extends the earlier calculation but does not replace the unequal-radii result of #1379.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/mixed-taylor-first-spill/README.md",
   "quote": "The replacement block has Smith exponents **\\((0,p,2p)\\)**."
  },
  {
   "line": 36,
   "path": "analysis/mixed-taylor-first-spill/README.md",
   "quote": "- Modulo \\(p^{p+1}\\), the optimum is \\(\\binom{p+d}{d}\\) queries. The spill activates one extra factor per axis, so the optimum rises by exactly \\(d\\) from degree"
  }
 ]
}
```

**pass2**
```json
{
 "route": "PADIC_LIFTS",
 "route_proposal": null,
 "subroute": "p-adic restriction Smith law",
 "headline": "The equal-radius integer-valued restriction law through degree 2p−1 adds one first-spill Smith block per coordinate with exponents (0,p,2p).",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEUTRAL",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "first spill degree",
   "value": "2p-1"
  },
  {
   "name": "replacement block exponents",
   "value": "(0,p,2p)"
  },
  {
   "name": "check matrices",
   "value": "31"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "General p-adic coefficient theorem. It consolidates the intermediate degree-p+2 law where scopes overlap, but #1379 is described as a predecessor extension.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/mixed-taylor-first-spill/README.md",
   "quote": "At equal radius \\(1\\), the first spill at degree \\(2p-1\\) replaces **one block per variable**. The new column \\(x_i^{p-1}h_i\\), where \\(h_i=(x_i^p-x_i)/p\\), joins the existing block"
  },
  {
   "line": 7,
   "path": "analysis/mixed-taylor-first-spill/README.md",
   "quote": "Let \\(p\\le D\\le 2p-1\\), and restrict the total-degree-\\(\\le D\\) globally integer-valued lattice by \\(x=a+pz\\). Translation preserves the lattice, so the block calculation can use \\(a=0\\)."
  },
  {
   "line": 54,
   "path": "analysis/mixed-taylor-first-spill/README.md",
   "quote": "Run `node verify.cjs` to compare complete Smith histograms against direct exact value-grid elimination, not block-derived values. Extension of #1379; no new native project claim."
  }
 ]
}
```

## PR #1391: [Tools] Construct an optimal literal-grid evaluation design at degree 2p
https://github.com/Samsen879/a303656/pull/1391 | head 33e0d2bc2cc3 | created 2026-11-30 | disputed fields: route, polarity

Main document: `analysis/mixed-taylor-optimal-literal-grid/README.md`

```text
# Constructive optimal literal-grid point evaluations at degree 2p

An optimal design is available in closed form. Assign each literal grid index \(\gamma\) an activation exponent \(\tau(\gamma)\) by the rules below. To recover the restricted polynomial function modulo \(p^k\), query exactly
\[
\boxed{\quad f(a+p^R\gamma)\quad\text{for}\quad |\gamma|\le 2p,\ \tau(\gamma)<k.\quad}
\]
Here \(p\) is odd, \(R=(r_1,\ldots,r_d)\) has positive integer entries, and \(p^R\gamma\) denotes componentwise scaling. The design is nested in \(k\) and is optimal even against adaptive point queries.

## Literal node rule

Write \(m=|\gamma|\) and \(w=R\cdot\gamma\). Call coordinate \(i\) high when \(\gamma_i\ge p\).

| Grid index \(\gamma\) | Activation exponent \(\tau(\gamma)\) |
|---|---:|
| No high coordinate, \(m=1\) or \(3\le m\le p+1\) | \(w-1\) |
| No high coordinate, \(m=2\) | \(w-2\) |
| All other indices without a high coordinate | \(w\) |
| \(2p e_i\) | \(w+2\) |
| \((2p-1)e_i\) | \(w+1\) |
| \((2p-1)e_i+e_j,\ i\ne j\) | \(w+\mathbf 1_{r_i>r_j}\) |
| \(p e_i+p e_j,\ i\ne j\) | \(w+1+\mathbf 1_{r_i=r_j}\) |

Every remaining index has a unique high coordinate \(i\). Set \(\alpha=\gamma-(p-1)e_i\). If \(|\alpha|\le2\), use \(\tau=w\). Otherwise let \(j_*\) be the **largest coordinate index** among those of maximal radius in \(\operatorname{supp}\alpha\). Use
\[
\tau(\gamma)=w+\mathbf 1_{i=j_*}.
\]
The tie convention corresponds to ordinary lexicographic order on grid indices.

## Why t
```

**pass1**
```json
{
 "route": "OTHER",
 "route_proposal": "p-adic evaluation and query complexity",
 "subroute": "optimal noiseless literal grids",
 "headline": "An activation exponent for each literal node identifies nested downward-closed optimal designs at every precision, including against adaptive evaluation.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEUTRAL",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1389
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "nodes at mixed control k=14",
   "value": "23 of 28"
  },
  {
   "name": "image order",
   "value": "3^{180}"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/mixed-taylor-optimal-literal-grid/README.md",
   "quote": "\\boxed{\\quad f(a+p^R\\gamma)\\quad\\text{for}\\quad |\\gamma|\\le 2p,\\ \\tau(\\gamma)<k.\\quad}"
  },
  {
   "line": 7,
   "path": "analysis/mixed-taylor-optimal-literal-grid/README.md",
   "quote": "Here \\(p\\) is odd, \\(R=(r_1,\\ldots,r_d)\\) has positive integer entries, and \\(p^R\\gamma\\) denotes componentwise scaling. The design is nested in \\(k\\) and is optimal even against"
  },
  {
   "line": 49,
   "path": "analysis/mixed-taylor-optimal-literal-grid/README.md",
   "quote": "Every \\(b_\\gamma\\) has tensor Newton expansion supported on indices coordinatewise at most \\(\\gamma\\), with unit coefficient at \\(\\gamma\\). The leading-index basis therefore has an invertible"
  }
 ]
}
```

**pass2**
```json
{
 "route": "PADIC_LIFTS",
 "route_proposal": null,
 "subroute": "optimal p-adic literal-node designs",
 "headline": "A closed activation rule yields nested degree-2p literal grids for mixed radii, optimal even among adaptive point-query algorithms.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1389
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "queried nodes",
   "value": "23"
  },
  {
   "name": "original nodes",
   "value": "28"
  },
  {
   "name": "order of image",
   "value": "3^180"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The p-adic evaluation theorem is substantive despite the tooling title; it is not a native K5 count.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/mixed-taylor-optimal-literal-grid/README.md",
   "quote": "An optimal design is available in closed form. Assign each literal grid index \\(\\gamma\\) an activation exponent \\(\\tau(\\gamma)\\) by the rules below. To recover the"
  },
  {
   "line": 5,
   "path": "analysis/mixed-taylor-optimal-literal-grid/README.md",
   "quote": "\\boxed{\\quad f(a+p^R\\gamma)\\quad\\text{for}\\quad |\\gamma|\\le 2p,\\ \\tau(\\gamma)<k.\\quad}"
  },
  {
   "line": 7,
   "path": "analysis/mixed-taylor-optimal-literal-grid/README.md",
   "quote": "Here \\(p\\) is odd, \\(R=(r_1,\\ldots,r_d)\\) has positive integer entries, and \\(p^R\\gamma\\) denotes componentwise scaling. The design is nested in \\(k\\) and is optimal even against"
  }
 ]
}
```

## PR #1396: [Cubic] Genuine non-common-section control and failure of unique Gaussian twist
https://github.com/Samsen879/a303656/pull/1396 | head f8a66c66e84b | created 2026-11-30 | disputed fields: route

Main document: `analysis/cubic-noncommon-section-twist-control/README.md`

```text
# Three noncommon cubic sections via independent conjugate twists

**完整范数差没有把模 \(T\) 的三行锁定到同一高斯因子分配。** 我构造了保留原标签、原三次支撑的例子，三对行差均不含 \(T\)。它还区分了两种提升：一个因子交换可直接提升到整行，另一个由截面确定的交换必须依赖 \(T\) 才能提升。

### 完整三行反例

保留 \(H=x^2+y^2,\ h_1=u^2+z^2,\ h_2=v^2+w^2\)，令
\[
T=y-13z,\qquad K=3z+i(w-z),\qquad
G=(H-h_1-T^2)+i(H-h_2-T^2).
\]
取
\[
F_0=KG,\qquad
F_1=\bar K(G+2T^2),\qquad
F_2=K\,\overline{(G+2iT^2)}.
\]
则两条完整恒等式为
\[
N(F_i)-N(F_0)=R(H-h_i),\qquad
R=4N(K)T^2,\qquad i=1,2.
\]
三行都无 \(y^3\)，\(y^2\) 系数只读 \(z,w\)，也没有纯高位三次项或 \(y\) 乘纯高位二次项。

令 \(A=G|_{T=0}\)。三个截面分别为
\[
KA,\qquad \bar K A,\qquad K\bar A.
\]
\(A\) 的纯高位二次部是 \((1+i)x^2-u^2-iv^2\)，秩三，故 \(A\) 在复多项式环中不可约。比较 \(u^2,v^2\) 系数可知 \(A,\bar A\) 不相伴，\(K,\bar K\) 也不相伴。因此三个截面两两不同，而且第一、二截面无法靠常相位或整行共轭对齐。

### 截面交换与整行提升

在截面的复多项式环中，范数相等只固定每对非实共轭素因子的**总重数**。固定参考截面后，范数一的有理比值唯一，但这个截面比值未必能作为与 \(T\) 无关的整行变换。

- 对 \(F_1\)，截面修正 \(K/\bar K\) 可直接提升，结果是 \(K(G+2T^2)\)。
- 对 \(F_2\)，对齐到 \(KA\) 的截面比值是 \(A/\bar A\)。它直接乘 \(F_2\) 后不是多项式。事实上，以 \(T\) 为坐标时，\([T^2]F_2=-2iK\)，因此 \(\bar A\nmid F_2\)。
- 允许依赖 \(T\) 后，\((G+2iT^2)/\overline{(G+2iT^2)}\) 又确实能修正 \(F_2\)。修正后可选公共截面 \(KA\)，也可交换全部低位因子而选 \(\bar K A\)。这两个选择仍无法靠常相位或整行共轭互换。

因此该例否定了常相位及共轭下的唯一分配，也否定了截面比值自动无 \(T\) 提升。它允许更一般的有理范数一变换。

### 小尺度真整数与原生负控

在真实幂点 \((x,u,v,y,z,w)=(81,81,81,125,5,25)\)，标签为 \((22186,6586,7186)\)。此时 \(K=15+20i\)、\(T=60\)，故 \(R=3000^2\)。三行坐标为
\[
(-16,137),\qquad(172,-71),\qquad(184,-13),
\]
共同整数目标为 \(41211\in(22186,44372]\)。

原生幂点的实数目标仍在普通高度内。因为 \(x,u,v,z,w<y/1000\)、\(T>y/2\)，两分量 \(|H-h_i-T^2|\) 均小于 \
```

**pass1**
```json
{
 "route": "NATIVE_MISC",
 "route_proposal": null,
 "subroute": "native cubic Gaussian twist",
 "headline": "Two explicit norm identities with distinct cubic sections refute unique Gaussian factor assignment modulo the section while preserving the native formal support.",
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
   "name": "small genuine example",
   "value": "41211"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "This refutes uniqueness of a factor description. The literal native rational-square and five-adic gates still fail for the provided lift.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/cubic-noncommon-section-twist-control/README.md",
   "quote": "**完整范数差没有把模 \\(T\\) 的三行锁定到同一高斯因子分配。** 我构造了保留原标签、原三次支撑的例子，三对行差均不含 \\(T\\)。它还区分了两种提升：一个因子交换可直接提升到整行，另一个由截面确定的交换必须依赖 \\(T\\) 才能提升。"
  },
  {
   "line": 29,
   "path": "analysis/cubic-noncommon-section-twist-control/README.md",
   "quote": "\\(A\\) 的纯高位二次部是 \\((1+i)x^2-u^2-iv^2\\)，秩三，故 \\(A\\) 在复多项式环中不可约。比较 \\(u^2,v^2\\) 系数可知 \\(A,\\bar A\\) 不相伴，\\(K,\\bar K\\) 也不相伴。因此三个截面两两不同，而且第一、二截面无法靠常相位或整行共轭对齐。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "ALGEBRAIC",
 "route_proposal": null,
 "subroute": "cubic noncommon-section twists",
 "headline": "Complete native cubic norm differences do not force the same Gaussian factor allocation across sections, as a three-row conjugate-twist construction shows.",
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
   "name": "small genuine control",
   "value": "41211"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The original-height native instance fails the rational-square and 5-adic integrality gates. The counterexample concerns twist uniqueness.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/cubic-noncommon-section-twist-control/README.md",
   "quote": "**完整范数差没有把模 \\(T\\) 的三行锁定到同一高斯因子分配。** 我构造了保留原标签、原三次支撑的例子，三对行差均不含 \\(T\\)。它还区分了两种提升：一个因子交换可直接提升到整行，另一个由截面确定的交换必须依赖 \\(T\\) 才能提升。"
  },
  {
   "line": 41,
   "path": "analysis/cubic-noncommon-section-twist-control/README.md",
   "quote": "### 小尺度真整数与原生负控"
  }
 ]
}
```

## PR #1415: [Cubic] Exact native squarefree exclusions for five unequal orthogonal offsets
https://github.com/Samsen879/a303656/pull/1415 | head 2fda6cac3886 | created 2026-11-30 | disputed fields: route, claim_type

Main document: `analysis/cubic-native-orthogonal-shifted-squarefree/README.md`

```text
# Five exact nonzero orthogonal ratio offsets ruled out in the native box

**不等范数的正交 \(5\) 幂权重已有新的原生排除。** 写
\[
a=\pm i5^r c,\qquad b=5^s c,\qquad
c\in\mathbb Z[i]\setminus\{0\},\quad \min(r,s)=0.
\]
在原实虚系数盒 \(M=2^{18981}\) 内，以下结论排除 \(N(a+b5^J)\) 为平方：
\[
\boxed{s-r\in\{-4536,-3825,5670,-8174,8174\}.}
\]
前三个是不同的平移指数证书，覆盖两个方向。最后两个由系数预算和模 \(5\) 直接排除。

### 平移指数与系数预算

令 \(k=s-r\)、\(L=J+k\)，其中 \(J=78013467072450\)。则
\[
N(a+b5^J)=5^{2r}N(c)(1+5^{2L}).
\]
若其为平方，\(N(c)\) 与 \(1+5^{2L}\) 的平方自由部分必须相同。另一方面，较大的系数端已经用去 \(5^{|k|}\) 的预算，所以
\[
N(c)\le 2\left\lfloor M/5^{|k|}\right\rfloor^2.
\tag{1}
\]
这一步是平移后能覆盖原盒的关键。实际结果如下，位长均为二进制。

| \(k\) | \(v_2(L)\) | 阶区数 | 平方自由部分下界位长 | (1) 的上界位长 |
|---:|---:|---:|---:|---:|
| \(-3825\) | 0 | 576 | 21765 | 20201 |
| \(-4536\) | 1 | 384 | 17089 | 16899 |
| \(5670\) | 3 | 384 | 15020 | 11633 |

对 \(|k|=8174\)，有 \(\lfloor M/5^{|k|}\rfloor=2\)。因为 \(v_2(1+5^{2L})=1\)，可用的非零高斯范数只剩 \(N(c)=2,8\)。两者的单位都不是模 \(5\) 平方，而 \(1+5^{2L}\equiv1\bmod5\)，所以也排除。再大的 \(|k|\) 已超出非零系数预算。

### 阶区证书为何可乘

写 \(L=2^e m\)，\(m\) 为奇数，令 \(R_0=2^{e+2}\)。逐一用模幂确认这三个 \(L\) 的奇素因子均不整除 \(1+5^{2L}\)。因此，若奇素数 \(p\mid1+5^{2L}\)，则其阶为 \(R_0d\)，其中 \(d\mid m\)，并且 \(p\nmid m\)。

对 \(d\mid m\) 定义整数阶区
\[
V_d=\prod_{h\mid d}(5^{(R_0/2)h}+1)^{\mu(d/h)}.
\]
若 \(p\) 的阶为 \(R_0d_0\)，它正好出现在 \(d_0\mid h\) 的乘积项中，且赋值不随 \(h\) 变化，因为 \(p\nmid h/d_0\)。莫比乌斯求和把该赋值完整放进 \(V_{d_0}\)。故不同阶区的奇素数不会重复。素数 \(2\) 的赋值恰为一，单独计入。

每区只检查 \(p=k'R_0d+1\) 的显式范围。整除性、精确阶、素性及模 \(p^2\) 的赋值一均核过后，才乘入该素数。对剩余因子，若一个小素数上的二次字符证明它不是平方，就再乘入一个未排除候选的保守下界。整个复
```

**pass1**
```json
{
 "route": "ALGEBRAIC",
 "route_proposal": null,
 "subroute": "cubic unequal orthogonal offsets",
 "headline": "Three shifted squarefree certificates and two coefficient-budget exclusions rule out five signed orthogonal offsets inside the native coefficient box.",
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
   "name": "tested signed offsets",
   "value": "-4536,-3825,5670,-8174,8174"
  },
  {
   "name": "frozen exponent",
   "value": "78013467072450"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The supplied checker covers the named finite offsets. An explicit shell command is absent from the PR text. Uniform unequal-norm exclusion remains open.",
 "evidence": [
  {
   "line": 10,
   "path": "analysis/cubic-native-orthogonal-shifted-squarefree/README.md",
   "quote": "\\{-4536,-3825,5670,-8174,8174\\}"
  },
  {
   "line": 61,
   "path": "analysis/cubic-native-orthogonal-shifted-squarefree/README.md",
   "quote": "Profiles and endpoint exclusions are exactly the stated signed shifts only."
  }
 ]
}
```

**pass2**
```json
{
 "route": "NATIVE_MISC",
 "route_proposal": null,
 "subroute": "native cubic orthogonal coefficient exclusion",
 "headline": "Exact shifted cyclotomic and coefficient-budget certificates rule out square norm for five specified signed orthogonal power-of-five ratios in the native coefficient box.",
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
   "name": "native coefficient cap",
   "value": "2^{18981}"
  },
  {
   "name": "signed offset set",
   "value": "-4536,-3825,5670,-8174,8174"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Squarefree arithmetic serves a native square-gate barrier, not the exceptional-density route. Other ratios and nonorthogonal angles are outside the proof.",
 "evidence": [
  {
   "line": 8,
   "path": "analysis/cubic-native-orthogonal-shifted-squarefree/README.md",
   "quote": "在原实虚系数盒 \\(M=2^{18981}\\) 内，以下结论排除 \\(N(a+b5^J)\\) 为平方："
  },
  {
   "line": 10,
   "path": "analysis/cubic-native-orthogonal-shifted-squarefree/README.md",
   "quote": "\\boxed{s-r\\in\\{-4536,-3825,5670,-8174,8174\\}.}"
  },
  {
   "line": 60,
   "path": "analysis/cubic-native-orthogonal-shifted-squarefree/README.md",
   "quote": "本轮关闭的是上述五个**有符号**偏移。其余不等权重，以及同非平方类但 \\(C\\ne0\\) 的角度，仍未获得统一原生排除。"
  }
 ]
}
```

## PR #1448: [Boolean] Sparse three-marker inverse moment beats exact two-marker deduction on the frozen seed
https://github.com/Samsen879/a303656/pull/1448 | head d8adafa748d3 | created 2026-11-30 | disputed fields: claim_type

Main document: `analysis/a303656-sparse-triple-mark-inverse-moment/README.md`

```text
# Sparse triple-mark inverse moment for a literal true-integer certificate seed

**加入第三标记 \(883\) 后，原生种子 `566731091` 的逆矩扣量严格改善。** 在冻结相位 \((0,5)\)、同一方差上界和同一支持下界下，三标记的稀疏**下界**比 \(43/127\) 双标记的**完整精确扣量**多出 \(9.4499137\times10^{-8}\) 以上。计算只读取 441 个非零三重交点，无需展开 \(43\times127\times883=4\,822\,063\) 个目标格。本轮只做了单种子复验，没有重跑 216 切片。 [#1440 双标记基线](https://github.com/Samsen879/a303656/pull/1440/files) · [#357 原种子方差](https://github.com/Samsen879/a303656/pull/357/files)

### 三标记的稀疏下界

固定种子与相位。令 \(n\) 为共同活格总质量，\(A_i,B_j,C_k\) 为三个边际命中数，\(H_{ij},H_{ik},H_{jk},H_{ijk}\) 为同一活格上的交点。揭示三个真实目标后，五行存活量的条件均值为
\[
x_{ijk}=\frac{U}{n}
 \big(n-A_i-B_j-C_k+H_{ij}+H_{ik}+H_{jk}-H_{ijk}\big),
\qquad U=\prod_{p\in\{43,127,883\}}\frac p{p-1}.
\]
其余两行积分消去各自的归一化。三个标记仍读同一对指数。

沿用 #1440 的凸亏量 \(g\) 和 \(b=1+V/(1-\ell)\)。当 \(b<U\) 时，对 \(x\le U\) 使用三次下界
\[
P(x)=\frac{1-\ell/b}{\ell b^2}(x-b)_+^2+
      \frac{(x-b)_+^3}{b^3U}\le g(x).
\]
条件 Jensen 保证，任何对 \(\mathbb E P(x_{ijk})\) 的有效下界都可从原五行逆矩上界 \(1+V/(\ell b)\) 中扣除。接入时取旧、新两种**总扣量**的最大值，便可避免重复扣除。 [#1174 原逆矩包络](https://github.com/Samsen879/a303656/pull/1174/files)

具体地，对 \(f(z)=z_+^d\)、\(d=2,3\)，先计算只含边际的背景，再分别加上每条非零两两交线的增量。若所在格的三重交点为零，各交线的位移 \(a_1,a_2,a_3\) 都非负，凸性给出
\[
f(z+\textstyle\sum_i a_i)-f(z)
\ \ge\ \sum_i\big(f(z+a_i)-f(z)\big).
\]
因此这部分可直接取下界，**无需枚举两条交线重叠的格子**。对 \(H_{ijk}>0\) 的格，才把三个单线增量换成真实增量，包含容斥中的 \(-H_{ijk}\)。背景由两个边际值直方图的和卷积及前缀矩计算，单线由剩余边际的前缀矩计算。

三重修正确实有必要。原生格 \((3,19,367)\) 的三个边际为 \((126,61,19)\)，三个两两命中和三重命中均为 \(19\)。只加三条单线会把真实位移 \(38\) 当作三个独立的 \(19\) 增量；在该格，二
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "sparse triple-marker inverse moment",
 "headline": "A sign-aware triple correction gives a sparse lower bound that beats the exact double-marker deduction on one frozen winner.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  357,
  1174,
  1440
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "nonzero triple intersections",
   "value": "441"
  },
  {
   "name": "strict gain lower bound",
   "value": "9.4499137\\times10^{-8}"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The negative triple correction is essential to the proof. The single-seed result is deployed at aggregate scale in #1454.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/a303656-sparse-triple-mark-inverse-moment/README.md",
   "quote": "441 个非零三重交点"
  },
  {
   "line": 29,
   "path": "analysis/a303656-sparse-triple-mark-inverse-moment/README.md",
   "quote": "二次正部幂的精确修正严格为负。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "sparse inverse moment markers",
 "headline": "A sparse three-marker calculation strictly improves the inverse-moment deduction for one literal frozen seed over the full two-marker deduction.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  357,
  1440
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "certified improvement",
   "value": "9.4499137\\times10^{-8}"
  },
  {
   "name": "nonzero triple intersections",
   "value": "441"
  },
  {
   "name": "dense target count",
   "value": "4\\,822\\,063"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The gain is for the named seed at the frozen phase under the same variance and support bounds. No full 216-slice replay was done.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/a303656-sparse-triple-mark-inverse-moment/README.md",
   "quote": "**加入第三标记 \\(883\\) 后，原生种子 `566731091` 的逆矩扣量严格改善。** 在冻结相位 \\((0,5)\\)、同一方差上界和同一支持下界下，三标记的稀疏**下界**比 \\(43/127\\) 双标记的**完整精确扣量**多出 \\(9.4499137\\times10^{-8}\\) 以上。计算只读取 441 个非零三重交点，无需展开 \\(43\\times127\\times883=4\\,822\\,063\\) 个目标格。本轮只做了单种子复验，没有重跑 216 切片。 [#1440 双标记基线](https://github.com/Samsen879/a303656/pull/1440/files) · [#357 原种子方差](https://github.com/Samsen879/a303656/pull/357/files)"
  },
  {
   "line": 36,
   "path": "analysis/a303656-sparse-triple-mark-inverse-moment/README.md",
   "quote": "Run `python3 -I -B verify.py`. Result concerns the named seed; no further global improvement is asserted by this verifier."
  }
 ]
}
```

## PR #1454: Tighten integer exception limsup using 416 exact three-mark profiles
https://github.com/Samsen879/a303656/pull/1454 | head e7d1dd2a005b | created 2026-11-30 | disputed fields: route, status, claim_type, polarity

Main document: `analysis/a303656-zero-event-triple-mark-416-full-projection/README.md`

```text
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


Ro
```

Claim-marker lines:
```text
analysis/a303656-zero-event-triple-mark-416-full-projection/README.md:5: 带硬断言的本地重放已退出 `0`。416 个补算轮廓全部严格改善，**159/216** 个切片的未舍入分数下降。总体和最坏切片的上界仍是上一轮报告的 **224.883760290489 ppm** 和 **227.576254883743 ppm**，最坏切片为 `35, 143`。本轮补齐的是可独立运行的补丁和断言。Root 的独立重放证据覆盖 #1447 基线，三标记数字来自本地全切片重放。 [#1447 冻结基线](https://github.com/Samsen
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "all-slice triple-marker reprojection",
 "headline": "A complete frozen-selector replay applies three-marker deductions to 416 profiles and improves the rounded caps over all 216 fixed slices.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  367,
  1174,
  1185,
  1447,
  1448
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "overall upper bound",
   "unit": "ppm",
   "value": "224.883760290489"
  },
  {
   "name": "fixed-slice upper bound",
   "unit": "ppm",
   "value": "227.576254883743"
  },
  {
   "name": "strict profiles",
   "value": "416"
  },
  {
   "name": "improved slices",
   "value": "159/216"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Line 5 reports the earlier local result; line 28 records the later complete root replay in the same PR. #1464 consumes this overlay.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/a303656-zero-event-triple-mark-416-full-projection/README.md",
   "quote": "224.883760290489 ppm"
  },
  {
   "line": 5,
   "path": "analysis/a303656-zero-event-triple-mark-416-full-projection/README.md",
   "quote": "227.576254883743 ppm"
  },
  {
   "line": 28,
   "path": "analysis/a303656-zero-event-triple-mark-416-full-projection/README.md",
   "quote": "Root independently replayed the complete pinned overlay with successful exit and all 216 slices."
  }
 ]
}
```

**pass2**
```json
{
 "route": "META",
 "route_proposal": null,
 "subroute": "three-mark reproducibility handoff",
 "headline": "The handoff makes the previously reported 416-profile three-mark overlay runnable against pinned sources, with full-slice assertion checks and a replay log.",
 "claim_type": "NONE",
 "conditions": [],
 "polarity": "NEUTRAL",
 "status": "INFRA",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "strict improvements",
   "value": "416"
  },
  {
   "name": "improved slices",
   "value": "159/216"
  },
  {
   "name": "previous overall ceiling",
   "unit": "ppm",
   "value": "224.883760290489"
  },
  {
   "name": "previous fixed-slice ceiling",
   "unit": "ppm",
   "value": "227.576254883743"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The overlay packaging and assertions are new. Its reported cap values are expressly the same as in the prior report, so this is infrastructure rather than a fresh bound.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/a303656-zero-event-triple-mark-416-full-projection/README.md",
   "quote": "本轮补齐的是可独立运行的补丁和断言。Root 的独立重放证据覆盖 #1447 基线，三标记数字来自本地全切片重放。"
  },
  {
   "line": 28,
   "path": "analysis/a303656-zero-event-triple-mark-416-full-projection/README.md",
   "quote": "Root independently replayed the complete pinned overlay with successful exit and all 216 slices. Worst slices 35 and 143. The earlier two-marker and three-marker certificate"
  }
 ]
}
```

## PR #1475: Compress the genuine six-marker kernel with exact signed shifts
https://github.com/Samsen879/a303656/pull/1475 | head 8a6f9122f9bd | created 2026-11-30 | disputed fields: claim_type, polarity

Main document: `analysis/a303656-zero-event-six-marker-signed-shift-compression/README.md`

```text
# Compress six-marker edge certificates with one-dimensional signed shifts

六标记原生控制通过了精确压缩。固定种子 `566731091`、相位 `(0,5)` 和原顺序 `(43,127,883,211,631,271)`，扣量乘 \(10^{15}\) 向下取整仍是 **`5012838197`**。递归内部合并后，边端点需读取的项从 `7,906,638` 降到 `5,029,716`，减少 **36.4%**。再按边合并端点后，边项调用外部前缀查询的次数从 `15,813,276` 降到 **`3,196`**。剩余约 6060 万次内部整数更新，因此查询降幅不能换算成同等的总运行时间降幅。

这是同一个五行种子后验、同一组六标记和同一条件逆矩扣量的复验。没有重投影 216 个切片，已验证的全局上界继续适用。

## 精确压缩与成本界

固定一条相邻命中边的两个端点读值。令 \(W\) 为同时命中端点的加权标签桶，\(A_r(a)\) 为标记 \(r\) 在**整个种子后验**上读到 \(a\) 的质量。对任一内部目标赋值，令 \(s\) 为各内部标记的 \(A_r(a)\) 之和，\(h\) 为 \(W\) 中避开全部内部读值的质量。旧核统计二元直方图 \(F_W(s,h)\)，然后计算
\[
\sum_{s,h}F_W(s,h)
\bigl[\Phi(z-\mu(s-h))-\Phi(z-\mu s)\bigr].
\]
其中 \(\Phi\) 对真实标记外部直方图计算二次和三次正部矩，\(\mu>0\) 是固定整数缩放。

可在递归内部直接维护一元有符号直方图
\[
D_W=\sum_{s,h}F_W(s,h)(\delta_{s-h}-\delta_s).
\]
读入内部目标值 \(a\) 后，从 \(W\) 删除在本行命中的标签，把子直方图平移 \(A_r(a)\)，然后对目标选择求和。平移与上述差分线性可交换，因此每层都可合并同键并删除恰为零的系数。空活桶的差分为零。非空终端桶的差分是 \(\delta_{-|W|}-\delta_0\)。负系数必须保留。

同一条边还可先合并端点。令 \(\eta=A_i(a)+A_j(b)\)，把各端点对的 \(D_W\) 平移 \(\eta\) 后加成 \(P_{ij}\)，再逐键调用外部前缀。整个变换对任意查询函数都恒等，因此不改变旧的逐边凸下界，也保留其与条件逆矩证书的兼容性。所有相位、指数和目标仍共用原坐标。

记 \(B_r=\max_a A_r(a)\)。一个剩余内部坐标集为 \(J\)、活质量为 \(w\) 的状态，至多有
\[
1+w+\sum_{r\in J}B_r
\]
个有符号键。每个实际平移分支的整数更新数等于其子直方图的非零键数。对整条边，每个端点的边际命中质量都至少是共同存活质量，故
\[
\operatorname{supp}P_{ij}\subseteq
\left[0,\sum_{r=i}^{j}B_r\right].
\]
于是所有边的外部查询总数至多为 \(\sum_{i<j}(1+\sum_{r=i}^jB_r)\)，与目标模数的乘积无关。本例原顺序的 \(B_r\) 为 `(1179,474,393,180,75,1281)`，该上界为 `23,559`。缓存未命中数仍依赖实际可达的加权后缀状态和遍历顺序。

## 实跑结果

同一后验有 `28,161` 个带重数标签，六
```

Claim-marker lines:
```text
analysis/a303656-zero-event-six-marker-signed-shift-compression/README.md:55: Run `python -I -B signed_six.py`. Root reproduced all four timings-independent work counts, original-order and reverse exact equality, and the independent longest-edge histogram. This replaces the representation of the local kernel, not the
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "six-marker signed-shift compression",
 "headline": "Signed one-dimensional histogram shifts preserve the six-marker edge score while sharply reducing external prefix queries on the native control.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEUTRAL",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1474
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "new prefix queries",
   "value": "3,196"
  },
  {
   "name": "old prefix queries",
   "value": "15,813,276"
  },
  {
   "name": "exact deduction ticks",
   "value": "5012838197"
  },
  {
   "name": "original-order integer updates",
   "value": "60,561,277"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The observed gain is query-count compression; total cost still includes the integer updates. The original adjacent-hit kernel remains a dependency.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/a303656-zero-event-six-marker-signed-shift-compression/README.md",
   "quote": "15,813,276"
  },
  {
   "line": 3,
   "path": "analysis/a303656-zero-event-six-marker-signed-shift-compression/README.md",
   "quote": "3,196"
  },
  {
   "line": 55,
   "path": "analysis/a303656-zero-event-six-marker-signed-shift-compression/README.md",
   "quote": "This replaces the representation of the local kernel"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "six-marker signed shift kernel",
 "headline": "Signed one-dimensional shifts and edge aggregation preserve the exact six-marker deduction while reducing external prefix queries on the frozen control.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1474
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "scaled floor",
   "value": "5012838197"
  },
  {
   "name": "old external queries",
   "value": "15,813,276"
  },
  {
   "name": "new external queries",
   "value": "3,196"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The method preserves the global bound and still uses tens of millions of internal updates.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/a303656-zero-event-six-marker-signed-shift-compression/README.md",
   "quote": "六标记原生控制通过了精确压缩。固定种子 `566731091`、相位 `(0,5)` 和原顺序 `(43,127,883,211,631,271)`，扣量乘 \\(10^{15}\\) 向下取整仍是 **`5012838197`**。递归内部合并后，边端点需读取的项从 `7,906,638` 降到 `5,029,716`，减少 **36.4%**。再按边合并端点后，边项调用外部前缀查询的次数从 `15,813,276` 降到 **`3,196`**。剩余约 6060 万次内部整数更新，因此查询降幅不能换算成同等的总运行时间降幅。"
  },
  {
   "line": 18,
   "path": "analysis/a303656-zero-event-six-marker-signed-shift-compression/README.md",
   "quote": "D_W=\\sum_{s,h}F_W(s,h)(\\delta_{s-h}-\\delta_s)."
  },
  {
   "line": 20,
   "path": "analysis/a303656-zero-event-six-marker-signed-shift-compression/README.md",
   "quote": "读入内部目标值 \\(a\\) 后，从 \\(W\\) 删除在本行命中的标签，把子直方图平移 \\(A_r(a)\\)，然后对目标选择求和。平移与上述差分线性可交换，因此每层都可合并同键并删除恰为零的系数。空活桶的差分为零。非空终端桶的差分是 \\(\\delta_{-|W|}-\\delta_0\\)。负系数必须保留。"
  },
  {
   "line": 55,
   "path": "analysis/a303656-zero-event-six-marker-signed-shift-compression/README.md",
   "quote": "Run `python -I -B signed_six.py`. Root reproduced all four timings-independent work counts, original-order and reverse exact equality, and the independent longest-edge histogram. This replaces the"
  },
  {
   "line": 48,
   "path": "analysis/a303656-zero-event-six-marker-signed-shift-compression/README.md",
   "quote": "有 **84** 个共同命中标签，上一轮写成 80 是笔误。"
  }
 ]
}
```

## PR #1497: Exclude both individual native odd supports on two exact private-clock blocks
https://github.com/Samsen879/a303656/pull/1497 | head d158a5b193a0 | created 2026-11-30 | disputed fields: claim_type

Main document: `analysis/a303656-native-private-clock-297-support/README.md`

```text
# Private-factor exclusions across 297 exact native clock pairs

**原生 \(k=0\) 的 297 个精确阶对已排除所有奇素因子，逐条余量成立。** 这比先前的共同因子排除更强。在同一原标签家族中，工具还找到了两个新的私有惰性否决：\(k=82\) 只否决第一早余量，\(k=975\) 只否决第二早余量，两者都用素数 \(2251\)。**原生 \(k=0\) 的全局范数性仍未判定。**

### 私有支持的两块精确筛

沿用 \(X=3^U,\ Y=5^U,\ j=K/U,\ w=W/U\)，记 \((a,b)\) 为两轴在候选素数处的阶。上一轮的 576 阶对来自 \(a\mid j-1,\ b\mid w-1\)。字面分解是
\[
w-1=25\cdot8965133,\qquad j-1=(w-1)\cdot3\cdot19\cdot239\cdot9497 .
\]
取两个模数
\[
A_X=\gcd(X^{25}-1,Y^{w-1}-1),\qquad
A_Y=\gcd(Y^{25}-1,X^{j-1}-1).
\]
它们分别覆盖 \(a\mid25,\ b\mid w-1\) 与 \(b\mid25,\ a\mid j-1\)，合计 \(3\cdot6+96\cdot3-3^2=297\) 个阶对。大指数一侧只作模幂。计算得到 \(A_X,A_Y\) 分别为 1234 位和 1507 位，随后在模 \(GA_X,GA_Y\) 下读取实际标签并精确除去 \(G\)。

两块对下列目标给出了相同的逐行 gcd：

| \(k\) | \((\gcd(A_X,R_1),\gcd(A_X,R_2))\) | \((\gcd(A_Y,R_1),\gcd(A_Y,R_2))\) |
|---:|---:|---:|
| 0 | \((4,1)\) | \((4,1)\) |
| 82 | \((9004,1)\) | \((9004,1)\) |
| 975 | \((4,2251)\) | \((4,2251)\) |

\(2251\equiv3\bmod4\) 是素数。两轴模 \(2251\) 分别为 \(2232,361\)，阶均为 5，且字面相位不同。实际上
\[
\begin{array}{c|cc}
 k & R_1\bmod2251^2 & R_2\bmod2251^2\\ \hline
 82 &150\cdot2251 &4960102\\
 975&4158699 &1650\cdot2251
\end{array}
\]
两行另一侧都为单位。故这两个证书都是真正的**私有、奇赋值**否决。它们保持原三标签、原六处物理读数和普通高度。

一般地，若 \(B\mid R_i\)，可用模 \(B^2\) 检查 \(\gcd(B,R_i/B)=1\)，再用模 \(B\) 检查 \(\gcd(B,R_{3-i})=1\)。前者认证 \(B\) 包含其支持上在 \(R_i\) 中的全部赋值，后者认证私有性。此时若 \(B\) 的奇部为 \(3\bmod4\)，便得到私有惰性奇赋值否决，**无需分解 \(B\)**。本次原生 \(k=0\) 在两个模数中连奇支持都没有，因而这些阶对已无法提供所需因子。

### 独立平方类究竟强制什么

按实际模幂重读，\(R_1/7540,R_2/13\) 模 4 均为 1，模 7 分别为 \(6,1\)，模 13 分别为 \(10
```

**pass1**
```json
{
 "route": "NATIVE_MISC",
 "route_proposal": null,
 "subroute": "private-factor order compression",
 "headline": "A private-clock extension excludes every odd prime in 297 exact order pairs separately for both original remainders and detects genuine private obstructions at other family targets.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1480,
  1487
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "order pairs",
   "value": "297"
  },
  {
   "name": "inert control prime",
   "value": "2251"
  },
  {
   "name": "first countercontrol",
   "value": "k=82"
  },
  {
   "name": "second countercontrol",
   "value": "k=975"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The primary exclusion narrows candidate divisors at k=0. The larger untested private supports remain unresolved.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/a303656-native-private-clock-297-support/README.md",
   "quote": "**原生 \\(k=0\\) 的 297 个精确阶对已排除所有奇素因子，逐条余量成立。** 这比先前的共同因子排除更强。在同一原标签家族中，工具还找到了两个新的私有惰性否决：\\(k=82\\) 只否决第一早余量，\\(k=975\\) 只否决第二早余量，两者都用素数 \\(2251\\)。**原生 \\(k=0\\) 的全局范数性仍未判定。**"
  },
  {
   "line": 52,
   "path": "analysis/a303656-native-private-clock-297-support/README.md",
   "quote": "Fast independent root replay: `g++ -O2 -std=c++17 clocks.cpp -lgmpxx -lgmp -o clocks && ./clocks >moduli.txt && python -I -B controls.py`. `verify.py` is the equivalent pure"
  }
 ]
}
```

**pass2**
```json
{
 "route": "NATIVE_MISC",
 "route_proposal": null,
 "subroute": "private native clock support census",
 "headline": "An exact census rules out odd prime factors in either literal residual on 297 specified clock pairs and certifies two private valuation-one controls in the same family.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1480,
  1487
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "excluded order pairs",
   "value": "297"
  },
  {
   "name": "original clock grid size",
   "value": "576"
  },
  {
   "name": "private veto prime",
   "value": "2251"
  },
  {
   "name": "first control index",
   "value": "82"
  },
  {
   "name": "second control index",
   "value": "975"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Eliminates candidate factors for each individual residual on the specified pair set. This extends a shared-factor screen and leaves both literal norms open.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/a303656-native-private-clock-297-support/README.md",
   "quote": "**原生 \\(k=0\\) 的 297 个精确阶对已排除所有奇素因子，逐条余量成立。** 这比先前的共同因子排除更强。"
  },
  {
   "line": 52,
   "path": "analysis/a303656-native-private-clock-297-support/README.md",
   "quote": "Fast independent root replay: `g++ -O2 -std=c++17 clocks.cpp -lgmpxx -lgmp -o clocks && ./clocks >moduli.txt && python -I -B controls.py`. `verify.py` is the equivalent pure"
  }
 ]
}
```

## PR #1520: Extend exact partial-row projection to a disjoint native active-31 cohort
https://github.com/Samsen879/a303656/pull/1520 | head d94cb68f2e1e | created 2026-11-30 | disputed fields: status, claim_type

Main document: `analysis/a303656-zero-event-active31-three-row-global-cohort/README.md`

```text
# Exact CRT partial-row projection when the native 31-row is active

**模 31 恰有一个非空否决的新队列已完成全部 216 切片的精确汇总。** 实际整数无表示比例的全窗上极限降至 **224.207779521084 ppm**，任一固定模 216 切片的上界降至 **226.891950647694 ppm**。最坏格仍是 **23、131**。

| 范围 | 原零活跃行队列之后 | 加入模 31 非空队列 |
|---|---:|---:|
| 全窗 \(X<n\le2X\) | 224.217363664916 ppm | **224.207779521084 ppm** |
| 任一固定模 216 切片 | 226.908261919849 ppm | **226.891950647694 ppm** |

新增更新 **111,310,589** 个切片地址，占全部地址的 **16.00%**。23、131 各新增 **903,370** 个，占各格 **28.05%**。两个队列合计更新 **79.01%** 的切片地址，互不重叠。所有地址保留冻结赢家、七行 \(K_7\) 预算和原整数转移。[冻结选择器 #367](https://github.com/Samsen879/a303656/pull/367/files) · [固定窗整数转移 #238](https://github.com/Samsen879/a303656/pull/238/files)

### 非空否决的兼容余类法

新队列要求：在冻结赢家相位下，模 7、19 的目标都不在各自标签像内，模 31 的目标在标签像内。由于 31 行在 \(u\bmod15\) 上的读数单射，实际目标唯一指定被否决的指数类 \(r\bmod15\)。

与上一轮一样，先从模 11、71 的真实目标计算 \(N_t\)，即固定 \(u\bmod35=t\) 时的活 \(v\bmod5\) 数。新步骤保留**模 31 的具体否决类**，然后对待投影行 \(p\) 取 \(s=\gcd(a_p,315)\)，计算
\[
C_p(j)=\sum_{t\bmod35}N_t\,P_r(t,j),\qquad
P_r(t,j)=\#\{u\bmod315:u\equiv t\bmod35,\ u\equiv j\bmod s,\ u\not\equiv r\bmod15\}.
\]
这个整数矩阵可预制。每项是两个 CRT 计数之差：先计两条兼容同余，再减去同时满足 \(u\equiv r\bmod15\) 的部分。对于任何读一个 \(u\bmod h\) 类的早期否决，只要 \(h\mid315\)，同一公式用 \(h\) 替换 15 即可。

43、127、271 的 \(v\) 阶都与 5 互素，因此 \(C_p\) 乘各自单行标签矩阵，直接给出真实边际的碰撞能量与峰值。这里不能按否决类的大小作统一折扣：模 31 否决与 \(N_t\) 及 \(u\bmod s\) 均可能共享余类。汇总时保留每个物理右地址的**原选择器右类**，同评分签名的地址也不能省略这层区别。

新增队列只给至少捕获 **90%** 可能单行收益的地址扣分。实际认证比例为全窗 **92.79%**，23、131 各 **93.07%**。只评估至少在一组资格列表中能获胜的右类。活跃分支共计算 **110,451** 个评分签名，**103,6
```

Claim-marker lines:
```text
analysis/a303656-zero-event-active31-three-row-global-cohort/README.md:3: **模 31 恰有一个非空否决的新队列已完成全部 216 切片的精确汇总。** 实际整数无表示比例的全窗上极限降至 **224.207779521084 ppm**，任一固定模 216 切片的上界降至 **226.891950647694 ppm**。最坏格仍是 **23、131**。
analysis/a303656-zero-event-active31-three-row-global-cohort/README.md:7: | 全窗 \(X<n\le2X\) | 224.217363664916 ppm | **224.207779521084 ppm** |
analysis/a303656-zero-event-active31-three-row-global-cohort/README.md:8: | 任一固定模 216 切片 | 226.908261919849 ppm | **226.891950647694 ppm** |
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "active-31 three-row cohort",
 "headline": "An exact CRT subtraction counts the active marker-31 veto and extends partial-row updates to a disjoint cohort, tightening both reported integer caps.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPERSEDED",
 "depends_on_prs": [
  208,
  212,
  367,
  1488,
  1491,
  1512,
  1513
 ],
 "supersedes": [],
 "superseded_by": [
  1529
 ],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "overall upper bound",
   "unit": "ppm",
   "value": "224.207779521084"
  },
  {
   "name": "fixed-slice upper bound",
   "unit": "ppm",
   "value": "226.891950647694"
  },
  {
   "name": "added address occurrences",
   "value": "111,310,589"
  },
  {
   "name": "combined address coverage",
   "value": "79.01%"
  },
  {
   "name": "active-branch signatures",
   "value": "110,451"
  },
  {
   "name": "passing active signatures",
   "value": "103,692"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "#1529 explicitly replaces the two-cohort aggregate with a direct all-address calculation. The active-31 compatibility method remains relevant as a derivation.",
 "evidence": [
  {
   "line": 7,
   "path": "analysis/a303656-zero-event-active31-three-row-global-cohort/README.md",
   "quote": "224.207779521084 ppm"
  },
  {
   "line": 8,
   "path": "analysis/a303656-zero-event-active31-three-row-global-cohort/README.md",
   "quote": "226.891950647694 ppm"
  },
  {
   "line": 10,
   "path": "analysis/a303656-zero-event-active31-three-row-global-cohort/README.md",
   "quote": "111,310,589"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "active-31 partial-row ppm improvement",
 "headline": "Exact partial-row projections for a disjoint active-31 cohort lower the actual exception limsup to 224.207779521084 ppm overall and 226.891950647694 ppm per fixed slice.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  238,
  367,
  1488,
  1491,
  1513
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "overall ceiling",
   "unit": "ppm",
   "value": "224.207779521084"
  },
  {
   "name": "fixed-slice ceiling",
   "unit": "ppm",
   "value": "226.891950647694"
  },
  {
   "name": "new addresses",
   "value": "111,310,589"
  },
  {
   "name": "combined address coverage",
   "value": "79.01%"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Retains the frozen selector, transfer and previous disjoint cohort. Exact all-slice replay underwrites an asymptotic theorem.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/a303656-zero-event-active31-three-row-global-cohort/README.md",
   "quote": "**模 31 恰有一个非空否决的新队列已完成全部 216 切片的精确汇总。** 实际整数无表示比例的全窗上极限降至 **224.207779521084 ppm**，任一固定模 216"
  },
  {
   "line": 10,
   "path": "analysis/a303656-zero-event-active31-three-row-global-cohort/README.md",
   "quote": "两个队列合计更新 **79.01%** 的切片地址，互不重叠。所有地址保留冻结赢家、七行 \\(K_7\\) 预算和原整数转移。"
  },
  {
   "line": 51,
   "path": "analysis/a303656-zero-event-active31-three-row-global-cohort/README.md",
   "quote": "Use pinned #1491 `pair379.py`, #1488 `phase379.py`, and #367 `replay.py`. Root exact full replay exited 0 and reproduced both disjoint cohorts. No threshold or pointwise guarantee."
  }
 ]
}
```

## PR #1526: Compute minimum shared Gaussian angles modulo fixed correction support
https://github.com/Samsen879/a303656/pull/1526 | head 9c59521d374f | created 2026-11-30 | disputed fields: route, polarity

Main document: `analysis/gaussian-angle-support-minimum-three/README.md`

```text
**对至多三个可整表示的范数，若允许的修正由固定素数支撑 \(S\) 决定，最少共享角参数恰等于删去 \(S\) 后的二进赋值秩。** 这个等号允许择优选择整数表示，而非只给一个下界。应用到原生 \(\mu=32045,\ k=0\)，即使把端点的全部分裂支撑 \(\{5,13,17,29\}\) 交给修正，两个早余量仍条件性地需要**恰好两个**独立共享参数。原生两个早余量的范数性仍未判定。

### 固定支撑下的精确最小值

记整数高斯坐标的方向为 \(\gamma_i=z_i/\bar z_i\)，允许用单位根及支撑在 \(S\) 内的任意高斯有理方向修正每一行。共享参数以整数 Laurent 单项式出现。

模去单位根后，方向群由各分裂素数的一条高斯支的赋值给出，是自由阿贝尔群。对固定坐标，删去 \(S\) 后的赋值列生成一个整数格。该格的秩正是所需参数数：每个参数提供一列，反过来取该格的一组整数基即可。

若允许选择整数表示，范数在 \(p\) 处的赋值为 \(a\) 时，方向赋值可独立取
\[
-a,-a+2,\ldots,a-2,a.
\]
所以二进秩总是下界。对于至多三列，这个下界可以达到：

- 秩 0 时，所有偶项都取 0。
- 秩 1 时，所有非零二进行相同，直接把奇项取 \(+1\)。
- 秩 2 且有三列时，选一个非零二进核向量。每行与其支撑相交于零项或两项。相交的两项取相反符号，便将二进关系提升为精确整数关系。
- 满列秩时，上下界已经相等。

若修正只能来自一个**指定子群**，则应在方向格模该子群的商中计算，不能只删掉支撑行。固定坐标时，精确答案是三行方向像所生成子群的最少生成元数，可由 Smith 正规形求出。例如实际 \(n=36\) 的标签 \((26,10,2)\) 给出方向列 \(e_5,e_{13},e_{17}\)。允许这三个素数的完整支撑时需要 0 个参数；只允许它们的偶次修正时，商中留下 \((\mathbb Z/2)^3\)，需要 3 个。

### 原生三个方向的分离

记 \(R_0=D\cdot32045\)，\(R_1,R_2\) 为实际早余量。原标签的精确模幂给出下列奇偶行：

| 素数 | \((R_0,R_1,R_2)\) 的赋值奇偶 |
|---:|:---:|
| 5 | \((1,1,0)\) |
| 13 | \((1,1,1)\) |
| 17 | \((1,0,0)\) |
| 29 | \((1,1,0)\) |

令 \(S_0=\{5,13,17,29\}\)。整数端点的方向在 \(S_0\) 以外没有支撑。与此同时，实际剥除余量 \(A=R_1/7540,\ B=R_2/13\) 都是奇数，在 \(7,13\) 的字符列分别为 \((-,+),(+,-)\)。**若两个早余量均为整数范数**，则 \(A,B\) 的奇次素因子均为分裂素数，且都在 \(S_0\) 外。因此删去 \(S_0\) 后，早余量的两个奇偶列独立，端点列为零。最少参数数恰为 2。特别地，任何仅靠 \(S_0\) 内的修正建立的方向关系，两个早行的指数都必须为零。

也可精确量化修正支撑的代价。设 \(T_1,T_2\) 分别是 \(A,B\) 的奇次素数支持，记
\[
a=|T_1|,\quad b=|T_2|,\quad c=|T_1\triangle T_2|,
\quad u=|T_1\cup T_2|.
\]
条件于整表示存在，允许自由选择修正支撑时，最少须纳入的素数个数为：

| 
```

**pass1**
```json
{
 "route": "ALGEBRAIC",
 "route_proposal": null,
 "subroute": "Gaussian angle support rank",
 "headline": "For at most three representable norms, punctured parity rank is the optimal shared angle count and conditionally requires two parameters for the native early rows.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1521
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The general theorem assumes representability to define the optimization. Native optimality is conditional on the unresolved early-remainder norms.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/gaussian-angle-support-minimum-three/README.md",
   "quote": "**对至多三个可整表示的范数，若允许的修正由固定素数支撑 \\(S\\) 决定，最少共享角参数恰等于删去 \\(S\\) 后的二进赋值秩。** 这个等号允许择优选择整数表示，而非只给一个下界。应用到原生 \\(\\mu=32045,\\ k=0\\)，即使把端点的全部分裂支撑 \\(\\{5,13,17,29\\}\\) 交给修正，两个早余量仍条件性地需要**恰好两个**独立共享参数。原生两个早余量的范数性仍未判定。"
  },
  {
   "line": 7,
   "path": "analysis/gaussian-angle-support-minimum-three/README.md",
   "quote": "模去单位根后，方向群由各分裂素数的一条高斯支的赋值给出，是自由阿贝尔群。对固定坐标，删去 \\(S\\) 后的赋值列生成一个整数格。该格的秩正是所需参数数：每个参数提供一列，反过来取该格的一组整数基即可。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "NATIVE_MISC",
 "route_proposal": null,
 "subroute": "minimum shared Gaussian directions",
 "headline": "For up to three representable norms, the minimum common direction count equals split-prime parity rank after deleting the allowed correction support.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1521
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "native minimum (assuming representability)",
   "value": "两个"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The two literal early rows need two parameters assuming representability, which is unresolved.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/gaussian-angle-support-minimum-three/README.md",
   "quote": "**对至多三个可整表示的范数，若允许的修正由固定素数支撑 \\(S\\) 决定，最少共享角参数恰等于删去 \\(S\\) 后的二进赋值秩。** 这个等号允许择优选择整数表示，而非只给一个下界。应用到原生 \\(\\mu=32045,\\ k=0\\)，即使把端点的全部分裂支撑 \\(\\{5,13,17,29\\}\\) 交给修正，两个早余量仍条件性地需要**恰好两个**独立共享参数。原生两个早余量的范数性仍未判定。"
  },
  {
   "line": 7,
   "path": "analysis/gaussian-angle-support-minimum-three/README.md",
   "quote": "模去单位根后，方向群由各分裂素数的一条高斯支的赋值给出，是自由阿贝尔群。对固定坐标，删去 \\(S\\) 后的赋值列生成一个整数格。该格的秩正是所需参数数：每个参数提供一列，反过来取该格的一组整数基即可。"
  },
  {
   "line": 11,
   "path": "analysis/gaussian-angle-support-minimum-three/README.md",
   "quote": "-a,-a+2,\\ldots,a-2,a."
  }
 ]
}
```

## PR #1529: Score all 695.5M physical slice-address occurrences with exact three-row CRT projections
https://github.com/Samsen879/a303656/pull/1529 | head dde725a74d7c | created 2026-11-30 | disputed fields: claim_type

Main document: `analysis/crt-three-row-all-physical-addresses/README.md`

```text
**全物理地址的三行投影已完成 216 格精确汇总。** 实际整数无表示比例的全窗上极限降至 **224.202027299178 ppm**，任一固定模 216 切片的上界降至 **226.886965867679 ppm**。最坏格由 **23、131** 转为 **71、179**。

| 范围 | #1520 两个互斥队列 | 本次全物理地址投影 |
|---|---:|---:|
| 全窗 \(X<n\le2X\) | 224.207779521084 ppm | **224.202027299178 ppm** |
| 任一固定模 216 切片 | 226.891950647694 ppm | **226.886965867679 ppm** |

每格恰计 **3,220,063** 个物理地址，共 **695,533,608** 个切片地址。保留了 #1520 的原右类去重、冻结赢家与平局次序。旧队列地址与其余地址都按新规则各计一次；这次直接汇总新分数，旧扣量不叠加。七行 \(K_7\)、原尾界和 #208/#212 的实际整数转移继续适用。[冻结选择器 #367](https://github.com/Samsen879/a303656/pull/367/files) · [固定窗整数转移 #238](https://github.com/Samsen879/a303656/pull/238/files)

### 物理重数怎样接回 216 格

模 7 一旦活跃，种子至多有 1050 个活点，低于已核对的赢家下限 1095。因此只需为模 7 静默的地址建立 **10 种左签名**。43、271 的兼容直方图只读取这 10 种签名诱导的 **4 种模 3 计数**，127 读取完整模 9 向量。31 的 16 种状态统一通过 CRT 减项处理，右端仍使用 11、71 的 781 个真实目标对。

实际评分时，每相位先按 `(k, 三个平方和, 三个峰值)` 去重，再把分数展开回真实右目标。对固定相位 \(i\)、左签名 \(\ell\) 和原选择器右类 \(g\)，分别存
\[
P_i(\ell,g)=\sum_{\text{物理右地址 }r:\operatorname{class}(r)=g}
                \operatorname{score}_i(\ell,r),
\qquad
C_i(\ell,g)=\#\{\text{同一和式中有分数的右地址}\}.
\]
随后在每个冻结资格列表上逐**物理左地址**读赢家，按其相位、左签名和原右类提取 \(P_i,C_i\)。这样既保留同右类物理重数，也保留其他相位的竞争。每个切片的 \(C_i\) 总和都断言等于 \(3\,220\,063\)。所有 36 相位的模 7 静默物理地址上，CRT 活点数也都逐地址等于冻结选择器读数。

### 精确汇总回执

投影整数、右类重数和最终加总均为精确整数。为避免对 **1,337,344** 个评分签名逐个求大分数，向量化包络使用 binary64 **逐运算向外舍入**，最终向上取到 \(10^{-15}\) 的整数网格。108 个独立有理数控制逐一验证包络向上，且距离相应精确有理值小于两格。普遍有效性来自向外舍入方向，有理控制用于核验实现。

```text
hist 265555016f9e1546241563f1307c0c388a9a5d33f17f37914730942151e167f0
profiles 
```

Claim-marker lines:
```text
analysis/crt-three-row-all-physical-addresses/README.md:1: **全物理地址的三行投影已完成 216 格精确汇总。** 实际整数无表示比例的全窗上极限降至 **224.202027299178 ppm**，任一固定模 216 切片的上界降至 **226.886965867679 ppm**。最坏格由 **23、131** 转为 **71、179**。
analysis/crt-three-row-all-physical-addresses/README.md:5: | 全窗 \(X<n\le2X\) | 224.207779521084 ppm | **224.202027299178 ppm** |
analysis/crt-three-row-all-physical-addresses/README.md:6: | 任一固定模 216 切片 | 226.891950647694 ppm | **226.886965867679 ppm** |
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "all-address exact three-row projection",
 "headline": "A replacement three-row aggregate scores every frozen physical slice-address occurrence and certifies tighter integer limsup caps with the new worst slices.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  208,
  212,
  367,
  1488,
  1491,
  1522
 ],
 "supersedes": [
  1520
 ],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "overall upper bound",
   "unit": "ppm",
   "value": "224.202027299178"
  },
  {
   "name": "fixed-slice upper bound",
   "unit": "ppm",
   "value": "226.886965867679"
  },
  {
   "name": "physical slice addresses",
   "value": "695,533,608"
  },
  {
   "name": "scoring signatures",
   "value": "1,337,344"
  },
  {
   "name": "rational controls",
   "value": "108"
  }
 ],
 "verification": "INDEPENDENT_REPLAY",
 "verification_refs": [
  "#3725 wave3 X5"
 ],
 "confidence": "HIGH",
 "notes": "X5 replay covers the arithmetic. Exact integer counts and a directed binary64 envelope certify the quoted bounds, with rational controls. The full aggregate is the #1534 baseline; #1488 supplies the selector minimum.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/crt-three-row-all-physical-addresses/README.md",
   "quote": "224.202027299178 ppm"
  },
  {
   "line": 6,
   "path": "analysis/crt-three-row-all-physical-addresses/README.md",
   "quote": "226.886965867679 ppm"
  },
  {
   "line": 8,
   "path": "analysis/crt-three-row-all-physical-addresses/README.md",
   "quote": "695,533,608"
  },
  {
   "line": 50,
   "path": "analysis/crt-three-row-all-physical-addresses/README.md",
   "quote": "This is a replacement aggregate"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "all physical address projection",
 "headline": "The exact three-row projection counts all physical addresses and reduces the actual limsup exception ceiling overall and on each fixed mod-216 slice.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  208,
  238,
  367,
  1488,
  1491
 ],
 "supersedes": [
  1520
 ],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "overall ceiling",
   "unit": "ppm",
   "value": "224.202027299178"
  },
  {
   "name": "slice ceiling",
   "unit": "ppm",
   "value": "226.886965867679"
  },
  {
   "name": "addresses per slice",
   "value": "3,220,063"
  },
  {
   "name": "total physical addresses",
   "value": "695,533,608"
  }
 ],
 "verification": "INDEPENDENT_REPLAY",
 "verification_refs": [
  "#3725 wave3 X5"
 ],
 "confidence": "HIGH",
 "notes": "The new aggregate replaces the #1520 queue deduction and is the exact baseline used by #2056. The imported transfer and tail proof remain load-bearing.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/crt-three-row-all-physical-addresses/README.md",
   "quote": "**全物理地址的三行投影已完成 216 格精确汇总。** 实际整数无表示比例的全窗上极限降至 **224.202027299178 ppm**，任一固定模 216 切片的上界降至 **226.886965867679 ppm**。最坏格由 **23、131** 转为 **71、179**。"
  },
  {
   "line": 8,
   "path": "analysis/crt-three-row-all-physical-addresses/README.md",
   "quote": "每格恰计 **3,220,063** 个物理地址，共 **695,533,608** 个切片地址。保留了 #1520 的原右类去重、冻结赢家与平局次序。旧队列地址与其余地址都按新规则各计一次；这次直接汇总新分数，旧扣量不叠加。七行 \\(K_7\\)、原尾界和 #208/#212 的实际整数转移继续适用。[冻结选择器 #367](https://github.com/Samsen879/a303656/pull/367/files) · [固定窗整数转移 #238](https://github.com/Samsen879/a303656/pull/238/files)"
  },
  {
   "line": 50,
   "path": "analysis/crt-three-row-all-physical-addresses/README.md",
   "quote": "Use the exact files from [#1491](https://github.com/Samsen879/a303656/pull/1491/files), [#1488](https://github.com/Samsen879/a303656/pull/1488/files) and [#367](https://github.com/Samsen879/a303656/pull/367/files) as the bundled input chain. Their SHA-256 digests are checked by the replay. This is a"
  }
 ]
}
```

## PR #1540: Aggregate Gaussian split supports without orientation cancellation
https://github.com/Samsen879/a303656/pull/1540 | head b2c6ad16dc2e | created 2026-11-30 | disputed fields: status

Main document: `analysis/rank7-orientation-safe-gaussian-product/README.md`

```text
**原 \(C\) 仍是 UNKNOWN。** 固定指数给出的五个混合精确阶壳均为空，未取得字面高斯种子。我得到了一种确定性的替代输入。对有序高斯乘积取加权本原商，可以避免共轭取向相消。只需给出该商模 \(C\) 的两个坐标，即可用一次高斯 gcd 恢复整个已覆盖的分裂素数块及其整数范数坐标。

### 固定指数给出的精确阶检查

写
\[
X=3^{427},\quad Y=5^{70},\quad
U=3^{113}(X-1),\quad V=5^{200}(Y-1),\quad W=7986363.
\]
字面分子是 \(U+V+W\)。取
\[
k=\tfrac12\operatorname{lcm}(427,70)=2135.
\]
对单位比 \(\rho\) 和任一 \(p\mid C\)，有精确等价
\[
\rho^{2k}=-1\bmod p
\quad\Longleftrightarrow\quad
\operatorname{ord}_p(\rho)=4d,\qquad d\mid k.
\]
命中时 \(r=\rho^k\) 给出 \(-1\) 的模 \(p\) 根。对 \(r+i\) 取足够高的整数幂，再与 \(C\) 作高斯 gcd，可直接饱和到 \(p^{v_p(C)}\)。这是因为 \(r+i\) 只含 \(p\) 的一侧高斯取向。

我检查了由三项余量和两个指数差给出的五个比 \(U/V,U/W,V/W,X/Y,XY\)。五个 \(\gcd(C,\rho^{2k}+1)\) 均为 \(1\)。量词限于这五个比、所有 \(d\mid2135\)。正控 \(p=29,\rho=2\) 的精确阶为 \(28\)，该壳得到 \(r=12\)，而直接测试阶 \(4\) 会漏掉它。

### 不丢失取向的乘积商

给定有限有序序列 \(z_j\in\mathbb Z[i]\)，每项坐标互素、范数为奇数。令
\[
H=\max_j\operatorname{bitlength} N(z_j),\qquad B=H+1,
\quad P=\prod_j z_j^{B^j},\quad
w=\frac{P}{\gcd(\Re P,\Im P)}.
\]
对任一分裂素数 \(p=\pi\bar\pi\)，\(w\) 恰在至少一个 \(z_j\) 命中 \(p\) 时保留 \(p\) 的一个取向。

证明只需看整数差 \(d_j=v_\pi(z_j)-v_{\bar\pi}(z_j)\)。本原性保证每项只含一侧，所以命中等价于 \(d_j\ne0\)。又有 \(|d_j|\le H\)。在 \(\sum_j B^j d_j\) 里，最高非零位的绝对值超过所有较低位的总和，因此不能相消。除去坐标公因子后，恰留下赋值较高的一侧。普通乘积做不到这一点，例如 \((1+2i)(2+i)=5i\)，取本原部分会丢掉 \(5\)。

因此对奇数 \(n\)，只要得到 \(w\bmod n\)，取
\[
\delta=\gcd_{\mathbb Z[i]}\!\left(n,w^{\operatorname{bitlength}(n)}\right),
\qquad Q=n/N(\delta)
\]
就有 \(N(\delta)\) 等于所有被覆盖分裂素数的**完整素幂乘积**。若 \(Q\) 是平方，\(\sqrt Q\,\delta\) 是可直接验收的整数坐标，无需假定序列完备。若已证明序列覆盖每个分裂素因子，则 \(Q\) 只含惯性素数，\(Q
```

Claim-marker lines:
```text
analysis/rank7-orientation-safe-gaussian-product/README.md:1: **原 \(C\) 仍是 UNKNOWN。** 固定指数给出的五个混合精确阶壳均为空，未取得字面高斯种子。我得到了一种确定性的替代输入。对有序高斯乘积取加权本原商，可以避免共轭取向相消。只需给出该商模 \(C\) 的两个坐标，即可用一次高斯 gcd 恢复整个已覆盖的分裂素数块及其整数范数坐标。
```

**pass1**
```json
{
 "route": "RANK7",
 "route_proposal": null,
 "subroute": "weighted orientation-safe aggregation",
 "headline": "A weighted primitive Gaussian product retains each covered prime's orientation and supports saturated recovery, with no hit in the five known literal order shells.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPERSEDED",
 "depends_on_prs": [
  1537
 ],
 "supersedes": [],
 "superseded_by": [
  1542
 ],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "fixed literal index",
   "value": "2135"
  },
  {
   "name": "native shells",
   "value": "五个"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "#1542 explicitly replaces the weighted expansion with the equivalent scalar product tree and rechecks the five unchanged literal seeds.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/rank7-orientation-safe-gaussian-product/README.md",
   "quote": "**原 \\(C\\) 仍是 UNKNOWN。** 固定指数给出的五个混合精确阶壳均为空，未取得字面高斯种子。我得到了一种确定性的替代输入。对有序高斯乘积取加权本原商，可以避免共轭取向相消。只需给出该商模 \\(C\\) 的两个坐标，即可用一次高斯 gcd 恢复整个已覆盖的分裂素数块及其整数范数坐标。"
  },
  {
   "line": 41,
   "path": "analysis/rank7-orientation-safe-gaussian-product/README.md",
   "quote": "就有 \\(N(\\delta)\\) 等于所有被覆盖分裂素数的**完整素幂乘积**。若 \\(Q\\) 是平方，\\(\\sqrt Q\\,\\delta\\) 是可直接验收的整数坐标，无需假定序列完备。若已证明序列覆盖每个分裂素因子，则 \\(Q\\) 只含惯性素数，\\(Q\\) 非平方即为负证书。一个无需预知 \\(n\\) 分解的完备序列是所有奇范数不超过 \\(n\\) 的本原高斯对，每个分裂素数自身就有这样一对。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "RANK7",
 "route_proposal": null,
 "subroute": "orientation-safe Gaussian split support",
 "headline": "A weighted primitive Gaussian product preserves covered split support and recovers its saturated gcd without conjugate-orientation cancellation.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1537
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "empty exact-order shells",
   "value": "五"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The deterministic recovery theorem is the principal new result. Its input seed for literal C is still missing.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/rank7-orientation-safe-gaussian-product/README.md",
   "quote": "**原 \\(C\\) 仍是 UNKNOWN。** 固定指数给出的五个混合精确阶壳均为空，未取得字面高斯种子。我得到了一种确定性的替代输入。对有序高斯乘积取加权本原商，可以避免共轭取向相消。只需给出该商模 \\(C\\) 的两个坐标，即可用一次高斯 gcd 恢复整个已覆盖的分裂素数块及其整数范数坐标。"
  }
 ]
}
```

## PR #1554: Give an explicit actual-window exception threshold for classes 71 and 179
https://github.com/Samsen879/a303656/pull/1554 | head 33b511ddb2d1 | created 2026-11-30 | disputed fields: status

Main document: `analysis/effective-real-window-worst-two-residue-classes/README.md`

```text
**压力测试后，显式 \(\eta_{\rm raw}\) 可以接上 #1534。** 我在 Chamizo 1999 原文确认了一处二倍归一化冲突，并独立重建了卷积与二进递推。修正后的证明给出一个符号化、可计算的 \(X_0\)。按 #1534 冻结的转移和选择器证书，对每个实数 \(X\ge X_0\)，在 \(X<n\le2X\) 的 **71、179 两个模 216 切片**中，真实无表示比例均严格低于 #1520 的 \(226.891950647694\) ppm。这里给的是这两格的有限窗结论。

### 原文核对与反控

Chamizo 1999 Lemma 2.2、式 (2.1) 和 2022 Lemma 2.1 的逐步递推是
\[
 S(x,m)=
 \begin{cases}
 S(x/2,m/2), &v_2(m)=1,\\
 2A(x,m)-S(x/2,m/2), &v_2(m)\ge2 .
 \end{cases}
\]
\(A\) 要求两对坐标分别同奇偶。1999 原文把末项写在 \(v_2(m)=1\) 的一级，再应用第一式，才得到奇行列式末项。独立验证如下。偶范数可在 Gaussian 整数中除以 \(1+i\)。当 \(m\equiv2\bmod4\) 时，两个奇范数不能同时表示。当 \(4\mid m\) 时，偶范数解全部通过奇偶匹配，奇范数解恰好一半通过，因为交换一对坐标给出配对。这也覆盖 \(x=0\) 和 \(r(0)=1\)。[Chamizo 1999，§2，原版 PDF](https://www.jstage.jst.go.jp/article/jmath1948/51/1/51_1_237/_pdf/-char/ja) · [Chamizo 2022，Lemma 2.1 与 Proposition 2.2](https://link.springer.com/article/10.1007/s00009-021-01959-3)

发现两处发布前值得明确写出的归一化检查：

- **旧卷积的二倍冲突。** 1999 Proposition 2.3 印出的卷积前因子是 \(1/(2\pi\sinh^2(\Delta/2))\)，其 Lemma 2.4 的变换及同页证明使用质量为一所需的 \(1/(4\pi\sinh^2(\Delta/2))\)。取原球半径 \(3\Delta\)，在球心处，按前一个字面因子计算的下卷积值是 \(2\)，锐球值为 \(1\)。以下证明直接使用质量为一的新核。
- **二进主系数须保留 \(A\) 的二进除数因子。** 去掉公共 \(\sigma_{-1}(u)\) 后，\(c_0=8,c_1=4\)，而
  \[
  c_k=12\sum_{j=0}^{k-2}2^{-j}-\tfrac12c_{k-1}\quad(k\ge2).
  \]
  因此 \(c_2=10,c_3=13,c_4=29/2\)。把第一项固定成 \(12\) 会在 \(k=3\) 给出 \(7\)。修正递推给出 \(\kappa(2^ku)=8|2^{k+1}-3|\,\sigma_{-1}(u)/2^k\)，与原文主项一致。[Chamizo 1999，Proposition 2.3、Lemma 2.4 与 Theorem 3.1](https://www.jstage.jst.go.jp/article/jmath1948/51/1/51_1_237/_pdf/-char/ja)

### H
```

Claim-marker lines:
```text
analysis/effective-real-window-worst-two-residue-classes/README.md:1: **压力测试后，显式 \(\eta_{\rm raw}\) 可以接上 #1534。** 我在 Chamizo 1999 原文确认了一处二倍归一化冲突，并独立重建了卷积与二进递推。修正后的证明给出一个符号化、可计算的 \(X_0\)。按 #1534 冻结的转移和选择器证书，对每个实数 \(X\ge X_0\)，在 \(X<n\le2X\) 的 **71、179 两个模 216 切片**中，真实无表示比例均严格低于 #1520 的 \(226.891950647694\) ppm
analysis/effective-real-window-worst-two-residue-classes/README.md:5: Chamizo 1999 Lemma 2.2、式 (2.1) 和 2022 Lemma 2.1 的逐步递推是
analysis/effective-real-window-worst-two-residue-classes/README.md:13: \(A\) 要求两对坐标分别同奇偶。1999 原文把末项写在 \(v_2(m)=1\) 的一级，再应用第一式，才得到奇行列式末项。独立验证如下。偶范数可在 Gaussian 整数中除以 \(1+i\)。当 \(m\equiv2\bmod4\) 时，两个奇范数不能同时表示。当 \(4\mid m\) 时，偶范数解全部通过奇偶匹配，奇范数解恰好一半通过，因为交换一对坐标给出配对。这也覆盖 \(x=0\) 和 \(r(0)=1\)。[Chamizo 1999，§2，原版 PDF](
analysis/effective-real-window-worst-two-residue-classes/README.md:17: - **旧卷积的二倍冲突。** 1999 Proposition 2.3 印出的卷积前因子是 \(1/(2\pi\sinh^2(\Delta/2))\)，其 Lemma 2.4 的变换及同页证明使用质量为一所需的 \(1/(4\pi\sinh^2(\Delta/2))\)。取原球半径 \(3\Delta\)，在球心处，按前一个字面因子计算的下卷积值是 \(2\)，锐球值为 \(1\)。以下证明直接使用质量为一的新核。
analysis/effective-real-window-worst-two-residue-classes/README.md:22: 因此 \(c_2=10,c_3=13,c_4=29/2\)。把第一项固定成 \(12\) 会在 \(k=3\) 给出 \(7\)。修正递推给出 \(\kappa(2^ku)=8|2^{k+1}-3|\,\sigma_{-1}(u)/2^k\)，与原文主项一致。[Chamizo 1999，Proposition 2.3、Lemma 2.4 与 Theorem 3.1](https://www.jstage.jst.go.jp/article/jmath1948/51/1/51_
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "effective two-slice window",
 "headline": "An explicit symbolic threshold makes the strict 226.891950647694 ppm bound effective in the two worst mod-216 windows.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPERSEDED",
 "depends_on_prs": [
  197,
  376,
  380,
  1529,
  1534,
  1548
 ],
 "supersedes": [],
 "superseded_by": [
  1560
 ],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "two-slice cap",
   "unit": "ppm",
   "value": "226.891950647694"
  },
  {
   "name": "symbolic threshold",
   "value": "X0=2^K"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Wave 116 is named; the PR cites no numbered audit for this replay. #1560 proves tighter caps on a larger domain using #1548 for the raw moment.",
 "evidence": [
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "gives strict actual fixed-slice exception proportion below 226.891950647694 ppm"
  },
  {
   "line": 17,
   "path": "analysis/effective-real-window-worst-two-residue-classes/README.md",
   "quote": "**旧卷积的二倍冲突。**"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "effective two-slice transfer",
 "headline": "A computable symbolic onset gives a strict genuine exception cap in each of two mod-216 slices for every real window beyond that onset.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1529,
  1534,
  1548
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "fixed-slice cap",
   "unit": "ppm",
   "value": "226.891950647694"
  },
  {
   "name": "slice classes",
   "value": "71、179"
  },
  {
   "name": "onset",
   "value": "X_0=2^K"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The bound is a finite-window statement for two fixed classes. The audit in the PR is an internal check for ledger purposes unless a separate referee PR is cited.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/effective-real-window-worst-two-residue-classes/README.md",
   "quote": "**压力测试后，显式 \\(\\eta_{\\rm raw}\\) 可以接上 #1534。** 我在 Chamizo 1999 原文确认了一处二倍归一化冲突，并独立重建了卷积与二进递推。修正后的证明给出一个符号化、可计算的 \\(X_0\\)。按 #1534 冻结的转移和选择器证书，对每个实数 \\(X\\ge X_0\\)，在 \\(X<n\\le2X\\) 的 **71、179 两个模 216 切片**中，真实无表示比例均严格低于 #1520 的 \\(226.891950647694\\) ppm。这里给的是这两格的有限窗结论。"
  },
  {
   "line": 86,
   "path": "analysis/effective-real-window-worst-two-residue-classes/README.md",
   "quote": "X_0\\) 以幂表达式给出，未展开其整数表示。[固定版 #1534，`85017e9`](https://github.com/Samsen879/a303656/tree/85017e9e06975689683a3c1632d3874f609cc836) · [#380 有限窗转移](https://github.com/Samsen879/a303656/tree/f8485e63239610e94efaef24d263f73537dad0f9)"
  }
 ]
}
```

## PR #1562: Exclude shared or nearby factor coordinates for every actual Fano CRT representative
https://github.com/Samsen879/a303656/pull/1562 | head 4ad444e09520 | created 2026-11-30 | disputed fields: polarity

Main document: `analysis/native-fano-89-representative-coordinate-gap/README.md`

```text
#1549 的同一 CRT 类在普通高度内恰有 **89 个代表**。每个代表保留原 49 个 Fano 读数和第 4 行的真整数坐标。我没有找到第二条真范数，但对这 89 个代表同时证明了一个坐标限制：**任一早标签若是真范数，它的两个约分因子的整数两平方表示不能共享任何绝对坐标，且任意两组坐标的欧氏距离都严格大于 \(100\)**。

设固定 CRT 代表为 \(k_0\)，模数为 \(T\)，取
\[
k=k_0+tT,\qquad b=3^{46189},\qquad U=b^2+2k^2,\qquad n=25+U^2.
\]
由于 \(0<k_0<T\)，可用正代表从 \(t=0\) 开始。精确上界为
\[
K=\left\lfloor\sqrt{\frac{\lfloor\sqrt{2b^4+25}\rfloor-b^2}{2}}\right\rfloor,
\qquad \left\lfloor\frac{K-k_0}{T}\right\rfloor=88.
\]
所有这些代表都继承构造中截至 \(101399\) 的惯性素数同余。原来截至 \(10^7\) 的完整复验针对 \(t=0\)。[固定构造与复验](https://github.com/Samsen879/a303656/blob/676ac0b00e54582e531b3f82c065b1c0479dce18/analysis/native-fano-true-endpoint-ten-million-local-panel/verify.py)

### 两个坐标限制

对早标签 \(j\)，令 \(m=c_j/4\)、\(a=3^{2m}\)，并写
\[
B_-=\frac{U-a}{2},\qquad B_+=\frac{U+a}{2}.
\]
原类有 \(U\) 为奇数且 \(U\equiv2\bmod3\)，所以 \(B_-,B_+\) 是互素正整数。早余量是 \(4B_-B_+\)，因此它是真范数当且仅当两个 \(B_\pm\) 各自是真范数。

1. **共坐标。** 若 \(B_\pm=x^2+y_\pm^2\)，取绝对值后有
   \[
   (y_+-y_-)(y_++y_-)=3^{2m},\qquad y_+\ge y_-\ge0.
   \]
   因而 \(y_-=(3^{2m-\ell}-3^\ell)/2\)，其中 \(0\le\ell\le m\)。用整除 \(T\) 的少量固定模数检查 \(B_--y_-^2\) 是否为平方，六行的 \(\ell\) 菜单全部为空。第 6 行只用模 \(31\) 和 \(11\) 就能闭合。端点提供同模型的真正控，取 \(x=k,\ y_-=0,\ y_+=b\)。

2. **短位移。** 若 \(B_-=\|z\|^2,\ B_+=\|z+w\|^2\)，其中 \(z,w\in\mathbb Z^2\)，令 \(D=\|w\|^2\)。范数差给出 \(2w\cdot z=a-D\)，从而
   \[
   2DU-a^2-D^2=4\det(w,z)^2.
   \]
   \(D\) 必为奇数。轴向位移已由共坐标门排除。在 \(D\le10^4\) 内，非轴向的奇数候选恰有 1280 个。固定读数只留下第 1 行的 \(D=2117\)，而该值在模 \(127\) 上给出非平方 \(105\)。所有这些模数都整除 \(T\)，所以否决适用于整个 CRT 类。

我另对 \(t=1,88\) 
```

**pass1**
```json
{
 "route": "ALGEBRAIC",
 "route_proposal": null,
 "subroute": "native Fano coordinate separation",
 "headline": "Across the 89 fixed-address representatives, integer representations of the two early factors cannot share an absolute coordinate or lie within Euclidean distance 100.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1549
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "ordinary-height representatives",
   "value": "89"
  },
  {
   "name": "strict coordinate-distance bound",
   "value": "100"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The theorem rules out a coordinate-matching shortcut. Only the original representative was screened to ten million.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/native-fano-89-representative-coordinate-gap/README.md",
   "quote": "#1549 的同一 CRT 类在普通高度内恰有 **89 个代表**。"
  },
  {
   "line": 12,
   "path": "analysis/native-fano-89-representative-coordinate-gap/README.md",
   "quote": "所有这些代表都继承构造中截至 \\(101399\\) 的惯性素数同余。原来截至 \\(10^7\\) 的完整复验针对 \\(t=0\\)。[固定构造与复验](https://github.com/Samsen879/a303656/blob/676ac0b00e54582e531b3f82c065b1c0479dce18/analysis/native-fano-true-endpoint-ten-million-local-panel/verify.py)"
  }
 ]
}
```

**pass2**
```json
{
 "route": "ALGEBRAIC",
 "route_proposal": null,
 "subroute": "89 Fano representative coordinate exclusions",
 "headline": "Every one of 89 actual marked CRT representatives excludes a shared absolute factor coordinate and joint displacement at most 100 if an early norm exists.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1549
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "actual representatives",
   "value": "89"
  },
  {
   "name": "coordinate distance cutoff",
   "value": "100"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The structural exclusion removes candidate coordinate coincidences. It does not prove early norms false or supply another early norm.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/native-fano-89-representative-coordinate-gap/README.md",
   "quote": "#1549 的同一 CRT 类在普通高度内恰有 **89 个代表**。每个代表保留原 49 个 Fano 读数和第 4 行的真整数坐标。我没有找到第二条真范数，但对这 89 个代表同时证明了一个坐标限制：**任一早标签若是真范数，它的两个约分因子的整数两平方表示不能共享任何绝对坐标，且任意两组坐标的欧氏距离都严格大于 \\(100\\)**。"
  }
 ]
}
```

## PR #1572: Exclude a matched quadratic-field H91 strip at h=29
https://github.com/Samsen879/a303656/pull/1572 | head f76f80800821 | created 2026-11-30 | disputed fields: polarity

Main document: `analysis/h91-nonsquare-matched-pell-slope-29/README.md`

```text
**The frozen Pell orbit admits a growing exclusion interval at the nonsquare slope \(r/Z=10/29\).** For \(h=29\), put \(D=58r^2\) and \(j=29r-10Z\). If
\[
Y^2-250Z^2=1,\qquad Y,Z,r>0,\qquad
Z\ge 11\,000\,000\,000(1+|j|)^5,
\]
then the required integer square
\[
F=D(200Z^2+36+11D)-16
\]
is impossible. This excludes actual multiplier candidates in a two-sided interval of width \(\asymp Z^{1/5}\). It applies before screening \(r\) for Gaussian support, so it also applies with the original support and normalization imposed.

### Why the nonsquare slope works

At this slope the inner leading coefficient is \(11\cdot10^2+100\cdot29=4000\). Its square root lies in the field of the frozen Pell orbit. Set
\[
S=\sqrt{10}\left(\frac{400Z^2+51jZ}{29}
                  +\frac{1199j^2}{23200}+\frac9{10}\right),
\qquad
v=\frac{550j^2}{80000}+\frac9{20}.
\]
Substitution of \(29r=10Z+j\) gives the exact identity
\[
F=S^2+4vj(10Z+j)-40v^2-16.
\]
For \(|j|\le Z\), this gives \(S>36Z^2\) and \(|F-S^2|\le47Z(1+|j|)^3\). In particular,
\[
|\sqrt F-S|<2(1+|j|)^3/Z.
\]

Now use the exact Pell relation to replace the large irrational terms:
\[
T=\frac{(400Z+51j)Y}{145},\qquad
P=1199j^2+20240,\qquad
S_*=T+\frac{\sqrt{10}P}{23200}.
\]
The identity \(Y-5\sqrt{10}Z=1/(Y+5\sqrt{10}Z)\) gives
\[
|S-S_*|<(1+|j|)/Z.
\]
In this replacement the \(Z^2\) term contributes the constant correction \(-\sqrt{10}(400/29)/500\). That correction is included in \(20240\).

For any integer \(C\), \(K=23200(C-T)\) is an in
```

Claim-marker lines:
```text
analysis/h91-nonsquare-matched-pell-slope-29/README.md:30: Now use the exact Pell relation to replace the large irrational terms:
```

**pass1**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "matched h=29 irrational slope strip",
 "headline": "The Pell identity cancels the irrational leading slope and proves a growing exclusion strip around r/Z=10/29 for h=29.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1436
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "fixed squareclass",
   "value": "29"
  },
  {
   "name": "matched slope",
   "value": "10/29"
  },
  {
   "name": "excluded height factor",
   "value": "11\\,000\\,000\\,000"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The exact strip excludes a protected four-gate candidate and leaves parameters outside the shifted width open.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/h91-nonsquare-matched-pell-slope-29/README.md",
   "quote": "**The frozen Pell orbit admits a growing exclusion interval at the nonsquare slope \\(r/Z=10/29\\).** For \\(h=29\\), put \\(D=58r^2\\) and \\(j=29r-10Z\\). If"
  },
  {
   "line": 4,
   "path": "analysis/h91-nonsquare-matched-pell-slope-29/README.md",
   "quote": "Z\\ge 11\\,000\\,000\\,000(1+|j|)^5,"
  },
  {
   "line": 8,
   "path": "analysis/h91-nonsquare-matched-pell-slope-29/README.md",
   "quote": "F=D(200Z^2+36+11D)-16"
  }
 ]
}
```

**pass2**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "matched Pell slope exclusion",
 "headline": "An effective growing strip at slope 10/29 is excluded on the frozen Pell orbit, even though one protected candidate meets four local tests.",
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
   "name": "matched slope",
   "value": "10/29"
  },
  {
   "name": "h",
   "value": "29"
  },
  {
   "name": "width scale",
   "value": "Z^(1/5)"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "A growing exclusion of candidates for an additional norm is proved on this strip. Local passes do not establish a tenth norm.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/h91-nonsquare-matched-pell-slope-29/README.md",
   "quote": "**The frozen Pell orbit admits a growing exclusion interval at the nonsquare slope \\(r/Z=10/29\\).** For \\(h=29\\), put \\(D=58r^2\\) and \\(j=29r-10Z\\). If"
  },
  {
   "line": 47,
   "path": "analysis/h91-nonsquare-matched-pell-slope-29/README.md",
   "quote": "This proves the exclusion. The argument uses the Pell equation at the specified \\(Z\\), so it requires no distribution assumption about the orbit."
  },
  {
   "line": 53,
   "path": "analysis/h91-nonsquare-matched-pell-slope-29/README.md",
   "quote": "I reran the frozen protections and the separate verifier for all nine integer identities and 47 negative blocks. The suborbit inherits \\(e73\\) from \\(K+Tn\\). [Frozen"
  }
 ]
}
```

## PR #1584: Primitive Gaussian support on both sides of H91 rational exclusions
https://github.com/Samsen879/a303656/pull/1584 | head e20a22e45a08 | created 2026-11-30 | disputed fields: polarity

Main document: `analysis/h91-gaussian-support-rational-window-complement/README.md`

```text
# Primitive Gaussian support on both sides of H91 rational exclusions

**On every protected target in \(k=K+5Tn\), the full rational interval union has at least \(Z^{39/40}/4096\) Gaussian-supported exclusions and at least \(Z^{39/40}/4096\) Gaussian-supported values in its complement, all in \(17Z^2\le D\le29Z^2\).** Every counted value has \(D\equiv2\pmod{40}\) and passes the four local square tests at \(2,5,11,29\).

There is also a relative bound. Truncating the rational intervals at \(q\le Z/(\log Z)^4\) captures at most \(O(1/\log Z)\) of the same support-and-local-pass pool. A positive proportion for the full union would therefore have to come from its shortest intervals.

### A complement inside the same slope range

Put \(K_Z=200Z^2+36\) and \(F=D(K_Z+11D)-16\). For reduced \(p/q\in[4,5]\) with \(q\le Z/20\), write
\[
D_0=\frac{K_Zq^2}{p^2-11q^2},\qquad \ell=\frac Zq .
\]
The interval \([D_0-\ell,D_0+\ell]\) is the previously proved nonsquare certificate. Take its right half \(I=[D_0,D_0+\ell]\) and the neighboring interval \(G=[D_0+2\ell,D_0+3\ell]\).

Different reduced fractions have centers at distance at least \(8Z^2/(qq')\). Since \(q,q'\le Z/20\), this exceeds \(3Z/q+3Z/q'\). Thus every \(G\) misses the **full** rational interval union, and the selected \(I\)'s and \(G\)'s are pairwise disjoint. Restricting to \(p/q\in[17/4,19/4]\) puts both families in the stated fixed \(D\) range.

The frozen data supply
\[
m=1276000,\qquad Z\equiv775808\pmod m,\qquad
(x,y)\e
```

**pass1**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "supported rational intervals",
 "headline": "Both the rational interval union and its complement contain many primitive Gaussian-supported, locally passing values on the protected suborbit.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEUTRAL",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "each-side lower bound",
   "value": "Z^{39/40}/4096"
  },
  {
   "name": "short-denominator proportion bound",
   "value": "O(1/\\log Z)"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The theorem counts support and local passing controls, with exclusions only on the interval side.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/h91-gaussian-support-rational-window-complement/README.md",
   "quote": "**On every protected target in \\(k=K+5Tn\\), the full rational interval union has at least \\(Z^{39/40}/4096\\) Gaussian-supported exclusions and at least \\(Z^{39/40}/4096\\) Gaussian-supported values"
  }
 ]
}
```

**pass2**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "protected H91 rational interval support",
 "headline": "Every target in the protected H91 suborbit has many Gaussian-supported local passes both in the rational exclusion union and in its complement.",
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
   "name": "support count floor on either side",
   "value": "Z^{39/40}/4096"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The lower bounds concern candidate values and do not produce integer coordinates for the tenth label.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/h91-gaussian-support-rational-window-complement/README.md",
   "quote": "**On every protected target in \\(k=K+5Tn\\), the full rational interval union has at least \\(Z^{39/40}/4096\\) Gaussian-supported exclusions and at least \\(Z^{39/40}/4096\\) Gaussian-supported values in its"
  },
  {
   "line": 5,
   "path": "analysis/h91-gaussian-support-rational-window-complement/README.md",
   "quote": "There is also a relative bound. Truncating the rational intervals at \\(q\\le Z/(\\log Z)^4\\) captures at most \\(O(1/\\log Z)\\) of the same support-and-local-pass pool. A"
  },
  {
   "line": 15,
   "path": "analysis/h91-gaussian-support-rational-window-complement/README.md",
   "quote": "Different reduced fractions have centers at distance at least \\(8Z^2/(qq')\\). Since \\(q,q'\\le Z/20\\), this exceeds \\(3Z/q+3Z/q'\\). Thus every \\(G\\) misses the **full** rational interval union,"
  }
 ]
}
```

## PR #1624: Construct one sextic quotient passing real, dyadic and ternary degree-16 gates
https://github.com/Samsen879/a303656/pull/1624 | head bb856b9549b5 | created 2026-11-30 | disputed fields: status

Main document: `analysis/rank7-fixed-admissible-sextic-real-dyadic-ternary/README.md`

```text
# Construct one sextic quotient passing real, dyadic and ternary degree-16 gates

构造了一个**显式整数六次商 \(J\)**：同一个 \(J\) 在实数、\(\mathbb Z_2\) 和 \(\mathbb Z_3\) 上都有 16 次系数解。二进解保留冻结的关系平面，三进解保留平衡的八次关系平面。此外，\(J\) 的每个奇重不可约因子都通过前一轮的域范数条件。**字面 rank‑7 \(C\) 仍为 UNKNOWN。** 目前缺的是用这个固定 \(J\) 在 \(\mathbb Q[X]\) 上构造一个共同解。

### 用低次恒等式保证商的因子条件

令 \(t=5^{10}\)，\(G=X^{27}-X^{20}+A\)，其中 \(A=3^{540}-3^{113}+7986363\)。我用整数多项式直接构造
\[
J=U^2+V^2+(X-t)(W^2+Z^2),
\qquad \deg U,\deg V\le3,\quad \deg W,\deg Z\le2.
\]
若不可约 \(f\) 在 \(J\) 中有奇重数，先除去四个辅助坐标的共同 \(f\) 幂，再模 \(f\) 读等式。若 \(i\notin\mathbb Q(\theta)\)，其中 \(f(\theta)=0\)，则 \(W(\theta)^2+Z(\theta)^2\ne0\)。否则四个剩余坐标都会为零，与约去共同因子后的本原性矛盾。因此 \(t-\theta\) 是两个高斯范数之商。若 \(i\in\mathbb Q(\theta)\)，两平方表示直接存在。这一构造同时给出 **\(J(t)=U(t)^2+V(t)^2>0\)** 的整数证书。

### 同一个商通过三处

目标系数恒等式是 \(P^2+Q^2+(X-t)D^2=JG\)。

- **二进。** 脚本核验联合恒等式模 \(2^{11}\)，包括原 \(16\) 次方程和辅助商恒等式。随后固定 \(J\)。取 \(P,Q\) 的前 16 个系数、\(Q_{16}\) 和 \(D_{16}\) 作方阵雅可比，除以公共因子 2 后，行列式的赋值恰为 4。实际雅可比的**逆矩阵分母至多为 \(2^5\)**，由伴随矩阵即得。因此 \(11>2\cdot5\) 足够启动多变量 Hensel 提升。首步修正可被 \(2^6\) 整除，保留冻结的二进关系型。
- **三进。** 选辅助剩余类 \(U=X^3+2X,\ V=X,\ W=Z=0\)，其商为 \(X^6+X^4+2X^2\bmod3\)，落在原平衡截面。取 \(G\) 的单根 \(\alpha\equiv13\bmod27\)，写 \(Y=X-\alpha,\ t-\alpha=9s,\ P=Yp+3u,\ Q=Yq+3v\)。除去常数残差的 9 和其余残差的 \(Y\) 后，固定 \(J\) 的雅可比已满秩：互素的模 3 多项式 \(p,q\) 覆盖次数 1 至 31，\(D\) 的常数项和首项补足次数 0 与 32，\(u\) 补足标量方程。脚本核验所需的互素性、单位和关系矩阵秩。因此该**整个商剩余类**均可提升。
- **实数。** 整数辅助坐标由 CRT 选出，并使 \(J/L^2\) 的每个系数距 \(1+X^6\) 的对应系数小于 \(1/32\)，其中 \(L=103079215105\)。令 \(j_6\) 为 \(J\) 的首项系数，取 \(D_{
```

Claim-marker lines:
```text
analysis/rank7-fixed-admissible-sextic-real-dyadic-ternary/README.md:3: 构造了一个**显式整数六次商 \(J\)**：同一个 \(J\) 在实数、\(\mathbb Z_2\) 和 \(\mathbb Z_3\) 上都有 16 次系数解。二进解保留冻结的关系平面，三进解保留平衡的八次关系平面。此外，\(J\) 的每个奇重不可约因子都通过前一轮的域范数条件。**字面 rank‑7 \(C\) 仍为 UNKNOWN。** 目前缺的是用这个固定 \(J\) 在 \(\mathbb Q[X]\) 上构造一个共同解。
```

**pass1**
```json
{
 "route": "RANK7",
 "route_proposal": null,
 "subroute": "fixed sextic quotient candidates",
 "headline": "One fixed integer sextic passes the real, dyadic, ternary and odd-factor norm gates at degree sixteen, while its nonsquare leading coefficient excludes a rational solution.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPERSEDED",
 "depends_on_prs": [
  1594,
  1617,
  1620
 ],
 "supersedes": [],
 "superseded_by": [
  1626
 ],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Supersession concerns the candidate. The original local-gate compatibility remains valid.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/rank7-fixed-admissible-sextic-real-dyadic-ternary/README.md",
   "quote": "同一个 \\(J\\) 在实数、\\(\\mathbb Z_2\\) 和 \\(\\mathbb Z_3\\) 上都有 16 次系数解"
  },
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "globally excluded at degree 16 by its nonsquare leading coefficient."
  }
 ]
}
```

**pass2**
```json
{
 "route": "RANK7",
 "route_proposal": null,
 "subroute": "fixed sextic local coefficient gates",
 "headline": "One explicit sextic quotient passes the real, dyadic and ternary coefficient gates, but its nonsquare leading coefficient prevents a global degree-sixteen solution.",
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
   "name": "quotient degree",
   "value": "六次"
  },
  {
   "name": "coefficient solution degree",
   "value": "16"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The local construction survives as a control. The body names #1626 as a square-leading repair and does not claim a rational solution.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/rank7-fixed-admissible-sextic-real-dyadic-ternary/README.md",
   "quote": "同一个 \\(J\\) 在实数、\\(\\mathbb Z_2\\) 和 \\(\\mathbb Z_3\\) 上都有 16 次系数解。二进解保留冻结的关系平面，三进解保留平衡的八次关系平面。此外，\\(J\\) 的每个奇重不可约因子都通过前一轮的域范数条件。**字面 rank‑7 \\(C\\) 仍为 UNKNOWN。** 目前缺的是用这个固定 \\(J\\) 在 \\(\\mathbb Q[X]\\) 上构造一个共同解。"
  },
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "but the original quotient is globally excluded at degree 16 by its nonsquare leading coefficient. [#1626](https://github.com/Samsen879/a303656/pull/1626) supplies a square-leading repair preserving those gates and proves"
  },
  {
   "line": 34,
   "path": "analysis/rank7-fixed-admissible-sextic-real-dyadic-ternary/README.md",
   "quote": "The exact multiplier is a norm via 441=21² and 39929=100²+173²."
  }
 ]
}
```

## PR #1665: Exclude native sixth-row joins with the fixed five-row subtractive factor
https://github.com/Samsen879/a303656/pull/1665 | head 5b9c02d7c72d | created 2026-11-30 | disputed fields: route, claim_type, polarity

Main document: `analysis/analysis/native-frozen-five-row-boundary/README.md`

```text
**冻结五标记见证 \(U\bmod2^{32}=174009051\) 的实际减侧 \(u\) 后，不能接入第六条。** 有两个严格范围：

- 固定 \(D=13\) 时，任意实际加侧因子 \(v\mid B\) 都无法通过 \(956353\) 或 \(5301533\) 的浅层门。这个排除不需要高度限制。
- 允许任意原始整数高斯方向和普通高度，并允许加侧整块重新选择、\(17^2\) 与 \(97\) 全局重分配，仍不能在原五条之外接入任意一条。这个排除保留同一实际 \(u\)。改变 \(u\) 后的原指数第六条仍未判定。

### 二次根与同一因子的相位接合

沿用 \(b=3^{46189},a=3^{22610},A=(b^2-a)/2,B=(b^2+a)/2\)。置 \(s=A/u\)、\(X=s^2+D^2u^2\)。若 \(p\nmid BD\)，原 Fano 行要求 \(U\equiv\varepsilon=\pm1\pmod p\)，因而同一加侧的 \(w=v^2\bmod p\) 必须是下面二次式的非零平方根候选：
\[
D^2w^2+(X-2D\varepsilon)w+B^2=0\pmod p.
\]
这里要求的是**方程的根 \(w\) 本身为平方剩余**。若 \(p\mid D\)，仍有必要条件 \(s^2w+B^2=0\pmod p\)。

两个大素数均有 \(B\equiv-1\)。在 \(D=13\) 时，判别式化为 \(X(X-52\varepsilon)\)，四个符号分支全部是二次非剩余：

| \(p\) | \(X\bmod p\) | \(\varepsilon=+1\) 判别式 | \(\varepsilon=-1\) 判别式 |
|---:|---:|---:|---:|
| 956353 | 646370 | 710082 | 31499 |
| 5301533 | 1008922 | 3309805 | 2207033 |

对可变方向，\(U<1.417b^2\) 且 \(U\ge B+(s^2+D^2u^2)/(2D)\)。实际 \(u>0.1428b,\ s>3.49b\)，所以 \(7\le D\le89\)。在此区间枚举奇数原始高斯范数，二次门只留下 **\(D=41,61\)** 可能同时通过原五条和至少一条新行。两者都通过各素数的独立浅层测试，故还需要检查实际因子。

加侧族的精确定义是
\[
v=3^h17^i97^j
  \prod_{d\in S}\frac{\Phi_d(3)}
  {2^{v_2(\Phi_d(3))}17^{v_{17}(\Phi_d(3))}97^{v_{97}(\Phi_d(3))}},
\quad
S\subseteq\{16k:k\mid8721\},\quad 0\le i\le2,\quad 0\le j\le1.
\]
令 \(v=3^h v_0\)。对每个允许根 \(w\)，把 \(w9^{-r}\) 存入哈希，附带允许的 \(r=h\bmod\operatorname{ord}_p(9)\)。两个大素数的周期分别为 34、38。查表同时保留同一块集、同一 \(17/97\) 分配与同一实际 \(h\)。

高度给 \(1/40<v/b<2/3\)。整块的归一化误差在 \((0.99,100/99)\)，由 \(\Phi_{16k}(3)=\Phi_{2k}(3^8)\) 的至多 16 个 Möbius 乘积得到。二、十七、九十七
```

**pass1**
```json
{
 "route": "ALGEBRAIC",
 "route_proposal": null,
 "subroute": "fixed-factor Fano sixth-row exclusion",
 "headline": "For the frozen five-row subtractive factor, neither remaining Fano row passes with direction norm 13; the variable-direction exclusion covers the stated plus-factor reallocation family.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1661
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "fixed direction norm",
   "value": "13"
  },
  {
   "name": "remaining row prime",
   "value": "956353"
  },
  {
   "name": "other remaining row prime",
   "value": "5301533"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Excludes candidates in two scoped families. A changed subtractive factor remains open.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/analysis/native-frozen-five-row-boundary/README.md",
   "quote": "- 固定 \\(D=13\\) 时，任意实际加侧因子 \\(v\\mid B\\) 都无法通过 \\(956353\\) 或 \\(5301533\\) 的浅层门。这个排除不需要高度限制。"
  },
  {
   "line": 4,
   "path": "analysis/analysis/native-frozen-five-row-boundary/README.md",
   "quote": "- 允许任意原始整数高斯方向和普通高度，并允许加侧整块重新选择、\\(17^2\\) 与 \\(97\\) 全局重分配，仍不能在原五条之外接入任意一条。这个排除保留同一实际 \\(u\\)。改变 \\(u\\) 后的原指数第六条仍未判定。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "NATIVE_MISC",
 "route_proposal": null,
 "subroute": "fixed subtractive factor sixth-row barrier",
 "headline": "The literal five-row subtractive factor cannot accept a sixth row in either the fixed-D shallow divisor gate or the scoped 17/97 reallocation family.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1661
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "frozen witness residue",
   "value": "174009051"
  },
  {
   "name": "fixed parameter",
   "value": "13"
  },
  {
   "name": "first remaining prime",
   "value": "956353"
  },
  {
   "name": "second remaining prime",
   "value": "5301533"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "First scope has no height condition, with D fixed. Second allows variable primitive direction only in the specified block-reallocation model with the same u.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/native-frozen-five-row-boundary/README.md",
   "quote": "**冻结五标记见证 \\(U\\bmod2^{32}=174009051\\) 的实际减侧 \\(u\\) 后，不能接入第六条。** 有两个严格范围："
  },
  {
   "line": 3,
   "path": "analysis/analysis/native-frozen-five-row-boundary/README.md",
   "quote": "- 固定 \\(D=13\\) 时，任意实际加侧因子 \\(v\\mid B\\) 都无法通过 \\(956353\\) 或 \\(5301533\\) 的浅层门。这个排除不需要高度限制。"
  },
  {
   "line": 4,
   "path": "analysis/analysis/native-frozen-five-row-boundary/README.md",
   "quote": "- 允许任意原始整数高斯方向和普通高度，并允许加侧整块重新选择、\\(17^2\\) 与 \\(97\\) 全局重分配，仍不能在原五条之外接入任意一条。这个排除保留同一实际 \\(u\\)。"
  }
 ]
}
```

## PR #1692: Separate native full local Gaussian compatibility from a true global divisor
https://github.com/Samsen879/a303656/pull/1692 | head c2820c8fe339 | created 2026-12-01 | disputed fields: claim_type

Main document: `analysis/analysis/native-variable-direction-gaussian-divisor-crt/README.md`

```text
第一位移确实可以随两变量改变方向。我构造了一个原指数、普通高度、两组真坐标的秩二例子。进一步得到一组更有希望的原生参数 \(r=104,s=153\)：**同一个高斯 CRT 类通过两头、七条 Fano 行的全部 \(p^2\) 读数及六个惯性检查。** 这一类仍缺实际高斯整除，因此第六条真行尚未取得。

### 四点图的整数等价与新分支

设 \(b=3^{46189},c=3^{11305}\)，\(A=(b^2-c^2)/2,\ B=(b^2+c^2)/2\)。沿用四点
\[
Z,\quad Z+w,\quad Z+z,\quad Z+w-z
\]
及范数增量 \(0,A,B,A+B\)。把第 2、4 点同时取负，得到以 \(Z\) 为基点、边为 \(-(2Z+w)\) 和 \(z\) 的整数矩形，因为 \(z\cdot(2Z+w)=0\)。反向取负也成立。这个变换保留每个原余量的范数、两头和高度。所以改变第一位移方向，若保留这四点关系，所得目标仍属于一般的整数高斯矩形。此前排除的有界方向族只覆盖其中一部分。

这次用一个不同参数切入。写 \(2Z+w=(r/s)iz\)，取互素正整数 \(r,s\)，则整数位移必须有 \(z=sg\)。令 \(f=z-w\)，得到
\[
 f\bar g=\Xi:=B/s-iA/r,\qquad
 2Z=(ir-s)g+f,\qquad
 2U=(r^2+s^2)G+\frac{N(\Xi)}G,\quad G=N(g).
\]
因此 \(r\mid A,\ s\mid B\)。一个实际 \(g\) 的验收是 \(\bar g\mid\Xi\)、基点分子逐分量为偶数，以及同一个 \(U\) 的高度与全部读数。通过后，\(2Z(Z+w-z)\) 和 \(2(Z+w)(Z+z)\) 是所需的两组实际坐标。

若还要求对独立变量 \(b,c\) 成立的齐次线性恒等式，则 \(z\) 的两个线性分量必须独立，否则 \(B=N(z)-w\cdot z\) 会有有理线性因子。正交条件于是强制 \(r/s\) 为常数。二次式
\[
B-iAs/r=\tfrac12\bigl((1-is/r)b^2+(1+is/r)c^2\bigr)
\]
在 \(\mathbb Q(i)\) 上分裂，当且仅当 \(r^2+s^2\) 为平方。这个分裂条件也足够构造有理线性形式，整数性仍由上面的实际高斯整除验收。

### 一个严格的线性族缩减

原指数有 \(v_2(A)=4,\ B\equiv1\pmod8\)。由 \(f\bar g=\Xi\) 和基点的奇偶条件得
\[
r\ \text{为偶数},\qquad v_2(r)<4.
\]
若 \(r\) 为奇数，\(\Xi\) 的范数为奇数，而 \((s-ir)g\bmod2\) 不能与奇范数的 \(f\) 相等。若 \(v_2(r)=4\)，则 \(\Xi\) 的范数恰有一次二进赋值，但 \(f\equiv g\bmod2\) 要求两因子的范数同奇偶，也矛盾。

在线性族中写 \(r=2mn,\ s=(m-n)(m+n)\)。令 \(e=v_3(s)\)。\(s\) 的非 3 素因子全部为 \(1\bmod16\)，因为它们整除 \(3^{69768}+1\)。两个互素的奇因子 \(m-n,m+n\) 因此分别读到 \(1,3^e\bmod16\)。

- \(e\equiv0\pmod4\) 迫使 \(8\mid n\)，与 \(v_2(r)<4\) 矛盾。
- \(e\) 为
```

**pass1**
```json
{
 "route": "ALGEBRAIC",
 "route_proposal": null,
 "subroute": "Gaussian divisor formulation for the Fano target",
 "headline": "A sign change identifies the variable-direction four-point model with integer Gaussian rectangles and reduces the fully compatible seven-row CRT class to an actual Gaussian divisor problem.",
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
   "name": "subtractive parameter",
   "value": "104"
  },
  {
   "name": "additive parameter",
   "value": "153"
  },
  {
   "name": "joint CRT modulus bit length",
   "value": "209"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "A rank-two example gives true norms separately. The least CRT representative fails norm divisibility, so the simultaneous local witness is not a true seventh-row or sixth-row witness.",
 "evidence": [
  {
   "line": 9,
   "path": "analysis/analysis/native-variable-direction-gaussian-divisor-crt/README.md",
   "quote": "及范数增量 \\(0,A,B,A+B\\)。把第 2、4 点同时取负，得到以 \\(Z\\) 为基点、边为 \\(-(2Z+w)\\) 和 \\(z\\) 的整数矩形，因为 \\(z\\cdot(2Z+w)=0\\)。反向取负也成立。这个变换保留每个原余量的范数、两头和高度。所以改变第一位移方向，若保留这四点关系，所得目标仍属于一般的整数高斯矩形。此前排除的有界方向族只覆盖其中一部分。"
  },
  {
   "line": 17,
   "path": "analysis/analysis/native-variable-direction-gaussian-divisor-crt/README.md",
   "quote": "因此 \\(r\\mid A,\\ s\\mid B\\)。一个实际 \\(g\\) 的验收是 \\(\\bar g\\mid\\Xi\\)、基点分子逐分量为偶数，以及同一个 \\(U\\) 的高度与全部读数。通过后，\\(2Z(Z+w-z)\\) 和 \\(2(Z+w)(Z+z)\\) 是所需的两组实际坐标。"
  },
  {
   "line": 49,
   "path": "analysis/analysis/native-variable-direction-gaussian-divisor-crt/README.md",
   "quote": "**共同局部控制。** 取 \\(m=13,n=4\\)，得到 \\((r,s,\\sqrt{r^2+s^2})=(104,153,185)\\)，且 \\(104\\mid A,\\ 153\\mid B\\)。同一 209 位模数下的高斯 CRT 类给 \\(U\\equiv1\\pmod{p^2}\\) 于全部七个 Fano 素数，并同时通过 \\(U\\equiv2\\pmod3,\\ U\\equiv27\\pmod{64}\\) 与六个惯性检查。实高度也容许相应尺度，例如取实数 \\(G_*=b^2/(2rs)\\)，得 \\(b^2<U_*<1.2b^2\\)。"
  },
  {
   "line": 51,
   "path": "analysis/analysis/native-variable-direction-gaussian-divisor-crt/README.md",
   "quote": "该 CRT 类的最小非负坐标代表满足 \\(N(g)\\nmid N(\\Xi)\\)，所以它不是整数见证。**剩余问题是从这一个实际 \\(\\Xi=B/153-iA/104\\) 中取得符合相位和高度的高斯除数。** 若取上述 CRT 类，则 \\(3\\nmid g\\)。又因 \\(\\gcd(A/r,B/s)=3^{22608}\\)，任何成功的 \\(g\\) 都是原始高斯方向，且 \\(D=N(g)\\) 必须在 \\(b^2\\) 的量级。这个切片确实越过了上一轮的小方向高度带。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "ALGEBRAIC",
 "route_proposal": null,
 "subroute": "Fano variable-direction Gaussian controls",
 "headline": "An exact variable-direction example gives genuine rank-two coordinates, and a separate local CRT class satisfies seven Fano rows without a verified global divisor.",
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
   "name": "CRT direction",
   "value": "104,153,185"
  },
  {
   "name": "CRT modulus bit length",
   "value": "209"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The two constructive controls are distinct. The least representative failing divisibility does not rule out the whole CRT class.",
 "evidence": [
  {
   "line": 49,
   "path": "analysis/analysis/native-variable-direction-gaussian-divisor-crt/README.md",
   "quote": "全部七个 Fano 素数"
  },
  {
   "line": 51,
   "path": "analysis/analysis/native-variable-direction-gaussian-divisor-crt/README.md",
   "quote": "所以它不是整数见证。"
  }
 ]
}
```

## PR #1735: Compress Gaussian orientation lifts to three additive labels
https://github.com/Samsen879/a303656/pull/1735 | head ab4e4b7b8054 | created 2026-12-01 | disputed fields: route, polarity

Main document: `analysis/analysis/kummer-gaussian-second-layer-additive-labels/README.md`

```text
**模 \(p^2\) 的取向数据可以压缩成一个模 \(p\) 加法标签。** 字面见证在 \(p=3,5,79\) 的三个目标标签分别是 **\(1,4,27\)**。因此，任何进入 \(p^2\mid k\) 的分支，都需要至少一个在相应标签上非零的分裂素因子。这个条件只用到了字面三平方见证，尚未识别那个因子。

另有一个精确瓶颈：我构造了两个素数对照，它们的有理素数余数和三平方见证都与字面数据**完整匹配模 \(2808450\)**，但唯一的归一分支分别是 \(k=6\) 和 \(k=18\)。字面 \(C\) 与 \(T\) 仍为 **UNKNOWN**。

## 二次层的取向压缩

设 \(V=a+ib\) 是已知三平方见证的平面部分，\(W=X+iY\) 是假定的两平方表示。对奇素数 \(p\in\{3,5,79\}\)，令
\[
r_p=p-\left(\frac{-1}{p}\right),\qquad
\left(\frac z{\bar z}\right)^{r_p}\equiv1+pi\,\lambda_p(z)\pmod{p^2}.
\]
这里 \(z\) 须为模 \(p\) 的高斯单位。右式成立，因为左边模 \(p\) 为 1，范数一条件迫使一次修正的实部为零。于是 \(\lambda_p\) 是模 \(p\) 的加法标签。它在有理标量及高斯单位上为零，共轭使其变号。

当 \(W\equiv V\bmod p\) 时，\(\operatorname{Norm}(W/V)\equiv1\bmod p^2\)，因为 \(p^2\mid c^2\)。因此 \(W/V\equiv1+pi b\bmod p^2\)，而 \(\lambda_p(W)-\lambda_p(V)=2r_pb\) 模 \(p\)。故有精确等价
\[
W\equiv V\bmod p^2
\quad\Longleftrightarrow\quad
\lambda_p(W)=\lambda_p(V)
\qquad\text{在 }W\equiv V\bmod p\text{ 的前提下}.
\]
这允许先检查第一层，然后把每个分裂因子的二次层输入压到一个标量。

若 \(W\) 在分裂素幂 \(P_j^{e_j}\) 上的取向为
\(\pi_j^{h_j}\bar\pi_j^{e_j-h_j}\)，则深分支要求
\[
\sum_j(2h_j-e_j)\lambda_p(\pi_j)=\lambda_p(V)\pmod p.
\]
惰性平方内容不影响这条式子。字面右端均非零，所以任何进入相应深分支的表示，都需要一个非零标签的分裂因子。对本原表示，\(h_j\in\{0,e_j\}\)，还要求至少一个这样的因子满足 \(p\nmid e_j\)。

还有一条独立的字面部分信息：\((C/79)=-1\)。若 \(C\) 是两平方和，则至少一个奇指数分裂素因子 \(P_j\) 满足 \((P_j/79)=-1\)。在模 79 范数一群中，
\[
(\pi_j/\bar\pi_j)^{40}=(P_j/79)=-1,
\]
所以该因子的取向比具有**恰为 16 的二进阶部分**。这约束了至少一个真实因子，但未提供其身份或二次层标签。

## 完整余数仍不够的实算控制

下面两行均有实际整数坐标，且目标数均为素数，由短 Pocklington 证书核验。两行均使用 \(c=2370\)，其锚点模 \(M=2808450\) 都恰为字面的 \((2311637,219
```

Claim-marker lines:
```text
analysis/analysis/kummer-gaussian-second-layer-additive-labels/README.md:3: 另有一个精确瓶颈：我构造了两个素数对照，它们的有理素数余数和三平方见证都与字面数据**完整匹配模 \(2808450\)**，但唯一的归一分支分别是 \(k=6\) 和 \(k=18\)。字面 \(C\) 与 \(T\) 仍为 **UNKNOWN**。
```

**pass1**
```json
{
 "route": "ALGEBRAIC",
 "route_proposal": null,
 "subroute": "Kummer orientation lifting",
 "headline": "Second-layer Gaussian orientation is encoded by three additive labels, but completely matched prime and witness residues can force different normalized branches.",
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
   "name": "matched-control modulus",
   "value": "2808450"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The matched controls falsify residue-only branch recovery. The literal C and T remain open.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/kummer-gaussian-second-layer-additive-labels/README.md",
   "quote": "**模 \\(p^2\\) 的取向数据可以压缩成一个模 \\(p\\) 加法标签。** 字面见证在 \\(p=3,5,79\\) 的三个目标标签分别是 **\\(1,4,27\\)**。因此，任何进入 \\(p^2\\mid k\\) 的分支，都需要至少一个在相应标签上非零的分裂素因子。这个条件只用到了字面三平方见证，尚未识别那个因子。"
  },
  {
   "line": 3,
   "path": "analysis/analysis/kummer-gaussian-second-layer-additive-labels/README.md",
   "quote": "另有一个精确瓶颈：我构造了两个素数对照，它们的有理素数余数和三平方见证都与字面数据**完整匹配模 \\(2808450\\)**，但唯一的归一分支分别是 \\(k=6\\) 和 \\(k=18\\)。字面 \\(C\\) 与 \\(T\\) 仍为 **UNKNOWN**。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "RANK7",
 "route_proposal": null,
 "subroute": "Gaussian orientation second labels",
 "headline": "Second-layer Gaussian orientation reduces to additive labels, and matched prime controls prove that coarse residue inputs do not identify the correct lift branch.",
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
   "name": "literal target labels",
   "value": "1,4,27"
  },
  {
   "name": "matching modulus",
   "value": "2808450"
  },
  {
   "name": "distinct normalized branches",
   "value": "k=6"
  },
  {
   "name": "other normalized branch",
   "value": "k=18"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The main result is the exact orientation reduction. The information-loss control and coprimality of the dominant literal factor tree do not decide C or T.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/kummer-gaussian-second-layer-additive-labels/README.md",
   "quote": "**模 \\(p^2\\) 的取向数据可以压缩成一个模 \\(p\\) 加法标签。** 字面见证在 \\(p=3,5,79\\) 的三个目标标签分别是 **\\(1,4,27\\)**。因此，任何进入 \\(p^2\\mid k\\) 的分支，都需要至少一个在相应标签上非零的分裂素因子。这个条件只用到了字面三平方见证，尚未识别那个因子。"
  },
  {
   "line": 3,
   "path": "analysis/analysis/kummer-gaussian-second-layer-additive-labels/README.md",
   "quote": "另有一个精确瓶颈：我构造了两个素数对照，它们的有理素数余数和三平方见证都与字面数据**完整匹配模 \\(2808450\\)**，但唯一的归一分支分别是 \\(k=6\\) 和 \\(k=18\\)。字面 \\(C\\) 与 \\(T\\) 仍为 **UNKNOWN**。"
  }
 ]
}
```

## PR #1745: Compute sparse signed second moments in true integer height windows
https://github.com/Samsen879/a303656/pull/1745 | head ad3b2e28c31c | created 2026-12-01 | disputed fields: route

Main document: `analysis/analysis/native-sparse-signed-tail-moments/README.md`

```text
给出一个**精确计算单素数截断二阶误差的稀疏算法**。它保留实际高度窗、同值标签的重数和带符号交叉项，无需枚举整张素数幂周期，也无需逐标签配对。在原生 \(71/179\bmod216\) 两个切片上，逐目标复验表明，交叉项占二阶差异的大部分。

## 精确二阶算法

写目标为 \(n=r+qk\)，其中 \(k\in[A,B]\cap\mathbb Z\)，\(p\nmid q\)。对标签 \(s=9^i+25^j\)，正剩余与深度 \(d\) 的整除条件分别为
\[
k\ge t_s=\max\!\left(A,\left\lfloor\frac{s-r}{q}\right\rfloor+1\right),
\qquad
k\equiv a_{s,d}=(s-r)q^{-1}\pmod{p^d}.
\]
因此每个读数写成一个带符号事件 \((t,d,a,w)\)，表示在真实尾窗 \([t,B]\) 上给该余数类加权 \(w\)。若标签还有自己的右端点 \(u<B\)，在 \(u+1\) 加入同余类的相反权重即可。相同数值标签可合并，但权重须相加。

令 \(V\) 为已插入事件的和。按启用点顺序插入 \(wI\) 时，
\[
\Delta\sum_k V=w|I|,
\qquad
\Delta\sum_k V^2=2w\sum_{k\in I}V(k)+w^2|I|.
\]
对新事件 \((t,e,a,w)\)，旧事件已全部在 \(t\) 或更早启用。深度 \(d<e\) 的旧类只有 \(a\bmod p^d\) 能相交，交集正是新事件的同余类。深度 \(d\ge e\) 时，只取满足 \(b\bmod p^e=a\) 的旧类。其端点计数为
\[
\#\{k\in[t,B]:k\equiv b\bmod p^d\}
=\left\lfloor B/p^d\right\rfloor-\left\lfloor(t-1)/p^d\right\rfloor
+\mathbf1_{b\le B\bmod p^d}-\mathbf1_{b\le(t-1)\bmod p^d}.
\]
所以每个深度只需总权重和两次前缀权重查询。按 `(祖先深度, 实际深度, 祖先余数)` 编组，在实际出现的余数上建压缩 Fenwick 树。若事件数为 \(M\)、最大深度为 \(D\)，时间为 \(O(MD\log(2M))\) 次算术操作，空间为 \(O(MD)\)。这里没有把大整数运算视作常数位复杂度结论。

## 它能控制的真实 Boolean 差异

对正剩余 \(m\)，
\[
\sum_{d=1}^{D}(-1)^{d+1}\mathbf1_{p^d\mid m}
=\min(v_p(m),D)\bmod 2.
\]
取偶数截断 \(D_0\)，并将 \(D\) 取到覆盖窗内最大剩余。记浅层奇赋值拒绝计数为 \(S\)，被浅层漏掉的奇赋值拒绝计数为 \(E\)。用上述算法分别算 \(S,E,S+E\)，便可精确获得 \(\sum E^2\) 和 \(\sum SE\)。尤其
\[
\sum (S+E)^2-\sum S^2=2\sum SE+\sum E^2.
\]

这也给出一个真实两平方过桥。若其他惯性素数门保持精确，仅把 \(p\) 门截在偶深 \(D_0\)，记所得标签计数为 \(U_0(n)\)，真实两平方标签计数为 \(U(n)\)。对非负标签权，
\[
0\le U_0(n)-U(n)\le E(n),\qquad
\#\{n:U(n)=0,\ U
```

**pass1**
```json
{
 "route": "BOOLEAN_SIEVE",
 "route_proposal": null,
 "subroute": "sparse signed single-gate moments",
 "headline": "A sparse residue-event algorithm exactly computes native single-prime truncation moments, including multiplicities and signed cross terms, in actual height windows.",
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
   "name": "deterministic window controls",
   "value": "300"
  },
  {
   "name": "native control prime depth",
   "value": "6"
  },
  {
   "name": "native control label count per slice",
   "value": "24"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "PROVED covers the exact algorithm and single-gate bound. FINITE applies to its native and randomized controls. The proof gives no joint cross-prime estimate.",
 "evidence": [
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "Preserves multiplicity and cross-terms."
  },
  {
   "line": 25,
   "path": "analysis/analysis/native-sparse-signed-tail-moments/README.md",
   "quote": "O(MD\\log(2M))"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "single-gate signed actual-window moments",
 "headline": "An exact sparse event sweep evaluates a single-gate second moment on the physical height window, preserving multiplicities and signed cross terms.",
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
   "name": "weighted-window comparisons",
   "value": "300"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "An exact algorithm with finite actual-window controls; summing over all primes remains outside scope.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/native-sparse-signed-tail-moments/README.md",
   "quote": "给出一个**精确计算单素数截断二阶误差的稀疏算法**。它保留实际高度窗、同值标签的重数和带符号交叉项，无需枚举整张素数幂周期，也无需逐标签配对。在原生 \\(71/179\\bmod216\\) 两个切片上，逐目标复验表明，交叉项占二阶差异的大部分。"
  },
  {
   "line": 11,
   "path": "analysis/analysis/native-sparse-signed-tail-moments/README.md",
   "quote": "因此每个读数写成一个带符号事件 \\((t,d,a,w)\\)，表示在真实尾窗 \\([t,B]\\) 上给该余数类加权 \\(w\\)。若标签还有自己的右端点 \\(u<B\\)，在 \\(u+1\\) 加入同余类的相反权重即可。相同数值标签可合并，但权重须相加。"
  },
  {
   "line": 57,
   "path": "analysis/analysis/native-sparse-signed-tail-moments/README.md",
   "quote": "Replay: `python3 -I -B verify.py`. This implementation uses sparse compressed Fenwick trees, and matches literal brute sums plus 300 deterministic randomized weighted windows. This gives"
  }
 ]
}
```

