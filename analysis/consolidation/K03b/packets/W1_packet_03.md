# Adjudication packet 03 (25 disputes)

## PR #1771: Moving first moment: all fixed logarithmic conductor powers
https://github.com/Samsen879/a303656/pull/1771 | head da57c8c80206 | created 2026-12-01 | disputed fields: route, status | SPINE DISAGREEMENT

Main document: `analysis/analysis/moving_first_moment_all_fixed_log_powers/README.md`

```text
**移动首矩推进到任意固定 \(B>0\)**。在原 \(71/179\bmod216\) 对数短窗上，\(Z=(\log X)^B\) 的全部惯性本原频率都满足逐频平方误差 \(o(1)\)。关键是先在本原频率上合并主特征的单位类与非单位类。Ramanujan 和的精确相消让解析误差保留 \(1/m\)，因此无需再逐频支付同一份进程误差。

## 任意固定对数幂的估计

令 \(L=\log X\)、\(T=|I_r|\)，\(\mathcal D\) 为只含惯性素数 \(p\ge7\) 的导子集合。沿用固定谱系数 \(c_m(a)\)。对任意固定 \(A,B>0\)，一致于长度至少 \(X/L^A\) 的原窗口，
\[
\sum_{\substack{m\le L^B\\m\in\mathcal D}}
\ \sum_{\substack{a\bmod m\\(a,m)=1}}
\left|\left\langle R/L^{3/2},e(an/m)\right\rangle_{I_r}
-c_m(a)\right|^2
\ll_{A,B}
e^{-c\sqrt{\log L\,\log\log L}}+\frac{1+\log L}{L}.
\tag{1}
\]
对 \(R_H\)，右侧再加 \(O_A((\log L)^{-1/2})\)。以下内积采用共轭测试频率。

### 先合并主特征，再减实际端点

固定标签 \(s_0=3^c+5^d\)。正剩余 \(v=n-s_0\) 在每个字面进程类中，仍按上轮的规则抽取强制平方 \(g\)，得到模 \(Q'\mid216m\) 的单位类，并把两个实际端点同时除以 \(g\)。对于保留的偶 \(c\ge4\)，主特征与提升后的 \(\chi_4\) 同号。由此得到主特征的 Dirichlet 级数分量。

对 \(p^k\parallel m\)，先合并所有 \(v\bmod p^k\)。恰为偶数赋值 \(j<k\) 的类，每类在主分量中带因子
\[
\frac{p^{-js}(1-p^{-2s})}{\varphi(p^{k-j})}.
\]
零类的因子为 \(p^{-2\lceil k/2\rceil s}\)。在本原频率上，赋值 \(j\) 的类之和是 \(c_{p^{k-j}}(a_p)\)，其中 \(a_p\) 是 CRT 给出的单位频率。于是 \(k-j\ge2\) 的项全部消掉，留下
\[
B_{p^k}(s)=
\begin{cases}
p^{-ks},& k\text{ 偶},\\[2mm]
\dfrac{p\,p^{-(k+1)s}-p^{-(k-1)s}}{p-1},& k\text{ 奇}.
\end{cases}
\tag{2}
\]
尤其 \(B_{p^k}(1)=(-1)^k/p^k\)。这一步在复变量 \(s\) 上成立，因此也保留了首项之外的解析控制。

设 \(A_{216,d}(s)\) 为固定模 \(216\) 的主分量乘子。它是支撑有界的 Dirichlet 多项式，且 \(216A_{216,d}(1)=2w_d/3\)，其中 \(w_d\) 为原 \(3\) 进相位权。于是逐标签的本原主分量是两平方级数乘
\[
A_{216,d}(s)\prod_{p^k\parallel m}B_{p^k}(s),
\]
再乘标签平移相位。这个有限卷积的变量至多为 \(C m^2\)，在 \(s=1\) 的绝对权重至多为
\[
\frac{C}{m}\prod
```

Claim-marker lines:
```text
analysis/analysis/moving_first_moment_all_fixed_log_powers/README.md:78: Run `python3 -I -B verify.py`. Verifies exact finite local controls only; the analytic argument above is separate. This builds on #1765 and #1769; it does not establish the orthogonal second moment or improve the zero-rate bound. Independen
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "moving first-moment transfer to all log powers",
 "headline": "Exact Ramanujan cancellation extends the genuine moving first-moment squared coefficient convergence to every fixed logarithmic conductor power, before summing frequency errors.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  1765,
  1769
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Published arguments are invoked for analytic scope and the PR reports exact finite self-checks only. The analytic argument awaits external audit and the orthogonal second moment stays open.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/moving_first_moment_all_fixed_log_powers/README.md",
   "quote": "**移动首矩推进到任意固定 \\(B>0\\)**。在原 \\(71/179\\bmod216\\) 对数短窗上，\\(Z=(\\log X)^B\\) 的全部惯性本原频率都满足逐频平方误差 \\(o(1)\\)。关键是先在本原频率上合并主特征的单位类与非单位类。Ramanujan 和的精确相消让解析误差保留 \\(1/m\\)，因此无需再逐频支付同一份进程误差。"
  },
  {
   "line": 50,
   "path": "analysis/analysis/moving_first_moment_all_fixed_log_powers/README.md",
   "quote": "其中 \\(D\\) 任取固定大数。对全部本原频率平方求和，这笔解析误差为 \\(O_B((1+\\log L)^5/L^2)\\)。[Tenenbaum，§II.5 Selberg–Delange 方法](https://doi.org/10.1090/gsm/163)"
  },
  {
   "line": 56,
   "path": "analysis/analysis/moving_first_moment_all_fixed_log_powers/README.md",
   "quote": "每个锐端点可替换成对应半整数而保持整数和不变。因系数绝对值至多 \\(1\\)，截断 Perron 误差为 \\(O(y(\\log y)^2e^{-\\sqrt L})\\)，其中 \\(y\\) 是归约后的端点。矩形积分同样比任意逆对数幂小。随后对余数类、标签和频率求和只损失固定对数幂。这一论证适用于任意固定 \\(B\\)，阈值仍含 Siegel 输入的非有效性。[Siegel 原文](https://geodesic.mathdoc.fr/articles/10.4064/aa-1-1-83-86/)，[Tenenbaum，§II.8](https://doi.org/10.1090/gsm/163)"
  }
 ]
}
```

**pass2**
```json
{
 "route": "BOOLEAN_SIEVE",
 "route_proposal": null,
 "subroute": "moving Boolean first moment",
 "headline": "Ramanujan cancellation yields total squared first-moment error tending to zero over all inert primitive conductors up to any fixed logarithmic power.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1765,
  1769
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The analytic argument is given and awaits independent audit. The checker only verifies exact finite controls.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/moving_first_moment_all_fixed_log_powers/README.md",
   "quote": "**移动首矩推进到任意固定 \\(B>0\\)**。在原 \\(71/179\\bmod216\\) 对数短窗上，\\(Z=(\\log X)^B\\) 的全部惯性本原频率都满足逐频平方误差 \\(o(1)\\)。关键是先在本原频率上合并主特征的单位类与非单位类。Ramanujan 和的精确相消让解析误差保留 \\(1/m\\)，因此无需再逐频支付同一份进程误差。"
  },
  {
   "line": 5,
   "path": "analysis/analysis/moving_first_moment_all_fixed_log_powers/README.md",
   "quote": "令 \\(L=\\log X\\)、\\(T=|I_r|\\)，\\(\\mathcal D\\) 为只含惯性素数 \\(p\\ge7\\) 的导子集合。沿用固定谱系数 \\(c_m(a)\\)。对任意固定 \\(A,B>0\\)，一致于长度至少 \\(X/L^A\\) 的原窗口，"
  }
 ]
}
```

## PR #1819: Native κ: one Gaussian direction sieve gives natural-order true low-K pair support
https://github.com/Samsen879/a303656/pull/1819 | head 8c3b4a873d74 | created 2026-12-01 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/analysis/native_kappa_one_direction_natural_order/README.md`

```text
在原来的 \(71/179\bmod216\) 短窗和四指数矩形上，可以无条件得到**自然阶的真低 \(K\) 命中**。做法是在每枚小分裂素数上，每轴只允许一个高斯素因子方向。两轴合计只付一维筛损失，筛后每个整数目标的有序表示数有绝对上界，因而可以直接去重。

### 定理

固定 \(A>0,\ 0<\theta<1,\ 0<\eta<1/2\)。令 \(L=\log X\)，取实际窗 \(I=(N,N+Y]\subset[X/2,X]\)，其中 \(Y\ge X/L^A\)。沿用原生标签矩形
\[
\begin{aligned}
&s=3^c+5^d,\qquad t=3^{c'}+5^{d'},\\
&c,c'\equiv0\pmod8,\quad d\equiv8\pmod{216},\quad d'\equiv80\pmod{216},\\
&\log_X3^c\in[\theta/4,\theta/3],\qquad
\log_X3^{c'}\in[\theta/2,2\theta/3],\\
&\log_X5^d,\ \log_X5^{d'}\in[\theta/12,\theta/6].
\end{aligned}
\]
对其中固定正比例、即 \(\gg_{\theta} L^4\) 个有序指数对，以下结论对两个切片及所有上述物理窗同时成立。设 \(K(n)=\omega_1(n-s)+\omega_1(n-t)\)，其中 \(\omega_1\) 数不同的 \(1\bmod4\) 素因子。则
\[
\boxed{\displaystyle
\#\bigl\{n\in I:\ n\equiv r\pmod{216},\
\kappa(n-s)\kappa(n-t)=1,\
|K(n)-\log L|\le\eta\log L\bigr\}
\asymp_{A,\theta,\eta}\frac{Y}{L},
\quad r=71,179.}
\]
这是逐标签对的无权下估计。它没有给出带符号二点渐近或总体零率。

### 证明

**标签与实际窗。** 写 \(R=\sqrt X,\ h=t-s,\ H=h/4\)。矩形保证 \(0<h\le X^\theta\)（充分大的 \(X\)）、\(864\mid h\)，且
\[
r-s\equiv r-t\equiv1+y_r^2\pmod{216},
\qquad y_{71}=54,\quad y_{179}=0.
\]
取 \(a,b\in[R/16,R/8]\)，\(a\equiv1,\ b\equiv0,\ y\equiv y_r\bmod216\)，并要求 \((a,H)=(a,b)=1\)。用
\[
ax+by=H,\qquad
n=s+(x+a)^2+(y+b)^2=t+(x-a)^2+(y-b)^2
\]
构造目标。对固定 \(a,b\)，在 \(y>Hb/(a^2+b^2)\) 的支路上，
\[
n-s=S+2H+\frac{H^2}{S}+\frac{S}{a^2}\left(y-\frac{Hb}{S}\right)^2,
\qquad S=a^2+b^2.
\]
代入实际两端点得到长度 \(\asymp Y/R\) 的 \(y\) 区间。因 \(S\le X/32\)、\(H,s=o(X)\)，两条端点曲线对 \(b\) 的导数一致为 \(O(1)\)。把 \(b\) 轴切成宽度为足够小常数乘 \(Y/R\) 的区间，每段取全部端点区间的交集。得到 \(O(
```

Claim-marker lines:
```text
analysis/analysis/native_kappa_one_direction_natural_order/README.md:104: 另一方面，\(\sum_{a\equiv1(216),\,(a,H)=1}\phi(a)/a\gg_{C_0}R\)，求和仍限于原来的 \(a\) 区间。展开 \(\phi(a)/a=\sum_{e\mid a}\mu(e)/e\) 后用 CRT，主项包含 \(\prod_{p\mid H,p\nmid216}(1-1/p)\) 和一个正的平方倒数积。误差为 \(O(\tau(H)\log R)=o(R)\)。结合内接面积与筛积，得到 \(\gg Y/L\) 条通过小素数门的
```

**pass1**
```json
{
 "route": "BOOLEAN_SIEVE",
 "route_proposal": null,
 "subroute": "kappa natural-order true low-K support",
 "headline": "Restricting one Gaussian orientation at each small split prime gives bounded multiplicity and genuine low-K joint hits of order Y/log X on a positive fraction of native label pairs.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  1803,
  1810,
  1814
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "label-pair fraction scale",
   "value": "\\gg_{\\theta} L^4"
  },
  {
   "name": "pair-hit scale",
   "value": "Y/log X"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Claims an unconditional lower bound and requests independent analytic audit. This natural-order subset is used by #1823; it gives no signed asymptotic or overall zero-rate improvement.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/native_kappa_one_direction_natural_order/README.md",
   "quote": "在原来的 \\(71/179\\bmod216\\) 短窗和四指数矩形上，可以无条件得到**自然阶的真低 \\(K\\) 命中**。做法是在每枚小分裂素数上，每轴只允许一个高斯素因子方向。两轴合计只付一维筛损失，筛后每个整数目标的有序表示数有绝对上界，因而可以直接去重。"
  },
  {
   "line": 15,
   "path": "analysis/analysis/native_kappa_one_direction_natural_order/README.md",
   "quote": "对其中固定正比例、即 \\(\\gg_{\\theta} L^4\\) 个有序指数对，以下结论对两个切片及所有上述物理窗同时成立。设 \\(K(n)=\\omega_1(n-s)+\\omega_1(n-t)\\)，其中 \\(\\omega_1\\) 数不同的 \\(1\\bmod4\\) 素因子。则"
  },
  {
   "line": 52,
   "path": "analysis/analysis/native_kappa_one_direction_natural_order/README.md",
   "quote": "**只删一个分裂方向。** 对每枚 \\(5\\le p\\le z\\)、\\(p\\equiv1\\bmod4\\)，选 \\(i_p^2\\equiv-1\\bmod p\\)。在两轴分别禁止"
  }
 ]
}
```

**pass2**
```json
{
 "route": "BOOLEAN_SIEVE",
 "route_proposal": null,
 "subroute": "native low-K true pair support",
 "headline": "Restricting Gaussian factor directions gives natural-order genuine low-K pair counts for a positive proportion of a fixed native exponent box in two logarithmic short-window cells.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1803,
  1810,
  1814
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "count scale",
   "value": "\\frac{Y}{L}"
  },
  {
   "name": "first slice",
   "value": "71"
  },
  {
   "name": "second slice",
   "value": "179"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The historical proof claims an unconditional order bound. The replay covers exact local controls; the analytic steps were queued for independent audit.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/native_kappa_one_direction_natural_order/README.md",
   "quote": "在原来的 \\(71/179\\bmod216\\) 短窗和四指数矩形上，可以无条件得到**自然阶的真低 \\(K\\) 命中**。做法是在每枚小分裂素数上，每轴只允许一个高斯素因子方向。"
  },
  {
   "line": 15,
   "path": "analysis/analysis/native_kappa_one_direction_natural_order/README.md",
   "quote": "对其中固定正比例、即 \\(\\gg_{\\theta} L^4\\) 个有序指数对，以下结论对两个切片及所有上述物理窗同时成立。"
  },
  {
   "line": 21,
   "path": "analysis/analysis/native_kappa_one_direction_natural_order/README.md",
   "quote": "\\asymp_{A,\\theta,\\eta}\\frac{Y}{L},"
  },
  {
   "line": 115,
   "path": "analysis/analysis/native_kappa_one_direction_natural_order/README.md",
   "quote": "Run `python3 -I -B verify.py`. This verifies all exact local shared-modulus cases, both genuine low-count short-window fixtures, and four distinct exponent congruences. The argument invoking"
  }
 ]
}
```

## PR #1830: H91: any fixed rational norm cover can meet only finitely many frozen exponents
https://github.com/Samsen879/a303656/pull/1830 | head de991e477d96 | created 2026-12-01 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/analysis/h91_fixed_cover_finite_frozen_hits/README.md`

```text
**任何一张固定有限覆盖，若在其函数域上把原 \(W\) 写成两平方，就只能接住有限个冻结指数。** 反过来，能接住无限多个冻结指数的固定覆盖，在 \(\mathbb Q(\sqrt{10})\) 上必是幂覆盖。它的实际覆盖范围是一个精确同余类，但其上仍没有原 \(W\) 的有理两平方恒等式。

此外，我构造并复验了一张在有限位置分歧的二次覆盖，**恰好接住一个实际冻结相位**。那个相位的 \(W\) 在 1439 处赋值为 1，因此该覆盖上的实际点不能给出整数范数。这次没有找到冻结 \((g,k)\) 证书或第十个正项。

### 固定有限覆盖的精确边界

记 \(K=\mathbb Q(\sqrt{10})\)、\(\gamma=39480499+2496966\sqrt{250}\)，并以 \(T=U+\sqrt{250}Z\) 为原 Pell 曲线参数。冻结点就是 \(T=\gamma^{E+St}\)。

设 \(C/K\) 为光滑几何整曲线，\(T:C\to\mathbb P^1\) 为固定的有限非恒定态射。若有无限多个冻结值拥有 \(K\)-点原像，则这些原像是
\[
C\setminus T^{-1}\{0,\infty\}
\]
上某个固定有限素位集合之外的整点。理由是其坐标环有限整于 \(K[T,T^{-1}]\)。取有限个整生成元，只须在有限多个素位放开其首一方程的系数分母。之后对每个原像代入单位 \(T=\gamma^{E+St}\)，整性自动成立。

由 [Siegel 整点定理（在有限生成整数环上的表述）](https://link.springer.com/article/10.1007/s00209-022-03030-7)，\(C\) 的亏格必须为零，且去掉的几何点至多两个。零点和极点各至少一个，所以恰各有一个，两者都在 \(K\) 上有理。取其为 \(u=0,\infty\)，即得
\[
T=c\,u^n,\qquad n=\deg T.
\]
若该幂覆盖接住一个实际相位 \(t_0\)，重标 \(u\) 后可令 \(c=\gamma^{E+St_0}\)。由于 \(\gamma=(3+\sqrt{10})^{10}\)，而 \(3+\sqrt{10}\) 生成 \(K\) 的单位群模符号，所有实际相位的覆盖条件恰是
\[
\boxed{t\equiv t_0\pmod{\,n/\gcd(n,10S)}}.
\]
确切地说，若 \(u^n=\gamma^{S(t-t_0)}\)，则 \(u\) 本身是整数单位，比较基本单位指数即可得到必要条件。满足整除时直接取正基本单位的相应整数次幂。

这些幂覆盖仍无法给出两平方恒等式。原式为
\[
W=\frac{P(T^2)}{10^4T^4},\qquad
P(X)=X^4+356X^3+49286X^2+356X+1 .
\]
代入 \(T=\gamma^{E+St_0}u^n\)，就是上一轮已证的全斜率障碍：分子 \(P(\gamma^{2(E+St_0)}u^{2n})\) 有一个单零，其剩余域不含 \(i\)。该点上的奇赋值不能来自两个平方。因而任何真正提供两平方恒等式的固定覆盖，只能有有限个冻结命中。**该有限性本身没有给出有效的最大命中指数。** 对有限张固定覆盖取并，结论仍成立。

### 两个有精确命中范围的原坐标控制

**真正分歧且恰好一个冻结命中。** 固定 \(t_0=712015\)、\(T_0=\gamma^{E+St_0}\)，取
\[
C
```

**pass1**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "fixed algebraic-cover norms",
 "headline": "Any fixed finite cover supporting a two-square identity for the frozen target can meet only finitely many actual exponents.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  1763,
  1770,
  1828
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Siegel forces a cover meeting infinitely many actual phases to be a power cover, where the previous obstruction applies. The bound is noneffective. #1828 is a load-bearing supporting result: it treats all power maps but does not classify fixed covers.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/h91_fixed_cover_finite_frozen_hits/README.md",
   "quote": "**任何一张固定有限覆盖，若在其函数域上把原 \\(W\\) 写成两平方，就只能接住有限个冻结指数。** 反过来，能接住无限多个冻结指数的固定覆盖，在 \\(\\mathbb Q(\\sqrt{10})\\) 上必是幂覆盖。它的实际覆盖范围是一个精确同余类，但其上仍没有原 \\(W\\) 的有理两平方恒等式。"
  },
  {
   "line": 56,
   "path": "analysis/analysis/h91_fixed_cover_finite_frozen_hits/README.md",
   "quote": "The general proof uses Siegel and is non-effective. Depends on #1717, #1763, #1770, #1828. No tenth frozen positive."
  }
 ]
}
```

**pass2**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "fixed finite-cover norm barrier",
 "headline": "Siegel's theorem forces any fixed finite cover with infinitely many frozen H91 lifts to be a power cover, where the original rational norm identity is still impossible.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1717,
  1763,
  1770,
  1828
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Non-effective barrier for a fixed cover over the stated field. Branched examples distinguish one hit and zero hits without settling isolated integer norms.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/h91_fixed_cover_finite_frozen_hits/README.md",
   "quote": "**任何一张固定有限覆盖，若在其函数域上把原 \\(W\\) 写成两平方，就只能接住有限个冻结指数。"
  },
  {
   "line": 9,
   "path": "analysis/analysis/h91_fixed_cover_finite_frozen_hits/README.md",
   "quote": "设 \\(C/K\\) 为光滑几何整曲线，\\(T:C\\to\\mathbb P^1\\) 为固定的有限非恒定态射。若有无限多个冻结值拥有 \\(K\\)-点原像，则这些原像是"
  },
  {
   "line": 56,
   "path": "analysis/analysis/h91_fixed_cover_finite_frozen_hits/README.md",
   "quote": "The general proof uses Siegel and is non-effective. Depends on #1717, #1763, #1770, #1828. No tenth frozen positive."
  }
 ]
}
```

## PR #1838: Candidate strict native pair-moment decrement below π/2
https://github.com/Samsen879/a303656/pull/1838 | head 30d41dffaf2a | created 2026-12-01 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/analysis/native-selberg-strict-pair-decrement/README.md`

```text
# Candidate strict native pair-moment decrement below π/2

A half-dimensional lower sieve on actual primes and a switched two-linear-form upper sieve exhibit a positive natural-scale mass of single-mark false positives, in fixed open native cells. Exact fixtures replayed; independent analytic proof review pending. A decrement is not numerically certified; no signed residual or zero-rate conclusion.

**The original \(\pi/2\) upper bound admits an unconditional strict decrement on the native short-window pair average.** The subtraction comes from actual single-marked false positives: one remainder is \(mpP\), with \(m\) split-only and \(p,P\) inert primes, while the other remainder passes the true \(\kappa\) test. The proof holds in both original \(71/179\bmod216\) slices and in fixed open CRT cells. It gives a positive decrement, without a certified decimal value or a new zero-rate bound.

## Statement

Use the original two exponent rectangles of [#1819](https://github.com/Samsen879/a303656/pull/1819). Let \(L=\log X\), \(I=(x,x+Y]\subset[X/2,X]\), and \(Y\ge X/L^A\). Fix a cell \(C\) given by \(n\equiv r\bmod216\) and \(n\equiv a\bmod Q\), with \(r=71,179\) and \(Q\) fixed and supported on inert primes at least \(7\). Write \(M=216Q\), \(T=|I\cap C|\), \(h=t-s\), and retain label pairs open at \(Q\).

For every fixed \(C_0\), there are fixed \(0<\beta_-<\beta_+<1/2\) and \(c_*>0\) such that, uniformly over the actual windows and open pairs with \(\sum_{\ell\mid h}1/\ell\le C_
```

**pass1**
```json
{
 "route": "BOOLEAN_SIEVE",
 "route_proposal": null,
 "subroute": "strict native single-mark pair decrement",
 "headline": "A semilinear lower sieve and switched upper sieve give a positive strict decrement below pi/2 in the actual native pair upper bound for fixed open cells.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  1823
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The README explicitly claims an unconditional existence decrement and presents a proof, despite Candidate in the title. Exact fixtures only; independent analytic audit and a numerical decrement were pending.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/analysis/native-selberg-strict-pair-decrement/README.md",
   "quote": "**The original \\(\\pi/2\\) upper bound admits an unconditional strict decrement on the native short-window pair average.** The subtraction comes from actual single-marked false positives: one"
  },
  {
   "line": 99,
   "path": "analysis/analysis/native-selberg-strict-pair-decrement/README.md",
   "quote": "Summing the true lower bound over \\(m,p\\) now gives \\(\\gg T/L\\). There is no multiplicity loss: the two inert primes in \\(n-s\\) uniquely identify the"
  },
  {
   "line": 101,
   "path": "analysis/analysis/native-selberg-strict-pair-decrement/README.md",
   "quote": "In the full native rectangles, a fixed positive proportion of open pairs obey the budget for sufficiently large fixed \\(C_0\\), by the averaged reciprocal-prime bound"
  }
 ]
}
```

**pass2**
```json
{
 "route": "BOOLEAN_SIEVE",
 "route_proposal": null,
 "subroute": "strict native Selberg pair decrement",
 "headline": "A positive natural-scale mass of true single-mark false positives gives an existential strict decrement in the native short-window pair upper moment.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1819,
  1823
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The analytic proof is supplied and independent review is pending. Controls do not assign a numerical decrement.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/analysis/native-selberg-strict-pair-decrement/README.md",
   "quote": "**The original \\(\\pi/2\\) upper bound admits an unconditional strict decrement on the native short-window pair average.** The subtraction comes from actual single-marked false positives: one"
  },
  {
   "line": 11,
   "path": "analysis/analysis/native-selberg-strict-pair-decrement/README.md",
   "quote": "For every fixed \\(C_0\\), there are fixed \\(0<\\beta_-<\\beta_+<1/2\\) and \\(c_*>0\\) such that, uniformly over the actual windows and open pairs with \\(\\sum_{\\ell\\mid h}1/\\ell\\le C_0\\), at"
  },
  {
   "line": 99,
   "path": "analysis/analysis/native-selberg-strict-pair-decrement/README.md",
   "quote": "Summing the true lower bound over \\(m,p\\) now gives \\(\\gg T/L\\). There is no multiplicity loss: the two inert primes in \\(n-s\\) uniquely identify the"
  },
  {
   "line": 101,
   "path": "analysis/analysis/native-selberg-strict-pair-decrement/README.md",
   "quote": "In the full native rectangles, a fixed positive proportion of open pairs obey the budget for sufficiently large fixed \\(C_0\\), by the averaged reciprocal-prime bound"
  }
 ]
}
```

## PR #1897: Prove exact native sieve restriction optimality for arbitrary sums of squares
https://github.com/Samsen879/a303656/pull/1897 | head fa852fcda120 | created 2026-12-01 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/analysis/native-sieve-sos-restriction-optimality/README.md`

```text
# Prove exact native sieve restriction optimality for arbitrary sums of squares

Full near-square-root frequency space including prime powers and two-root contrasts has exact restriction norm G(B). Any sum-of-squares majorant of congruence-avoiding addresses still pays the π/2 main scale. Does not cover arithmetic exclusions on true Boolean addresses. Root exact fixtures passed; independent proof queued.

**The original Selberg main term is optimal within a broader near-square-root class than the earlier signed-test bound covered.** Even if a certificate uses arbitrary sums of squares, distinguishes the two roots at each prime, and reads higher prime powers, it still pays the original \(\pi/2\) main term if it dominates one on the congruence-avoiding addresses. The proof gives the exact restriction norm for this class and a physical-window error bound.

This rules out a new weight architecture at the same cutoff scale. It does not rule out a certificate that uses the actual Boolean arithmetic to exclude some of those addresses, and it gives no new exception bound.

### Exact restriction norm

Keep the native pair \(s,t\) and its actual target row \(n=r+Mj\), with \(T\) consecutive indices in the physical window. At an available inert prime \(p\), let \(I_p\) indicate a hit on either root, \(g_p=(2-\mathbf1_{p\mid t-s})/p\), and
\[
 Z_p=\frac{g_p-I_p}{1-g_p},\qquad w_p=\frac{g_p}{1-g_p}.
\]
Use the squarefree products \(Z_d,w_d\) over available primes, and write \(G(B)=\sum_{d
```

**pass1**
```json
{
 "route": "BOOLEAN_SIEVE",
 "route_proposal": null,
 "subroute": "Selberg sum-of-squares restriction optimality",
 "headline": "The exact CRT restriction norm forces any near-square-root sum-of-squares majorant of congruence-avoiding addresses to keep the pi/2 main scale, even with prime powers and root contrasts.",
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
 "notes": "This extends the method barrier to arbitrary sums of squares in the stated frequency space. Genuine Boolean arithmetic exclusions are outside the barrier.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/analysis/native-sieve-sos-restriction-optimality/README.md",
   "quote": "**The original Selberg main term is optimal within a broader near-square-root class than the earlier signed-test bound covered.** Even if a certificate uses arbitrary sums"
  },
  {
   "line": 7,
   "path": "analysis/analysis/native-sieve-sos-restriction-optimality/README.md",
   "quote": "This rules out a new weight architecture at the same cutoff scale. It does not rule out a certificate that uses the actual Boolean arithmetic"
  },
  {
   "line": 25,
   "path": "analysis/analysis/native-sieve-sos-restriction-optimality/README.md",
   "quote": "**Proof.** Work on a finite CRT period containing all denominators through \\(B\\). At an available prime, split the conductor-\\(p\\) space into the \\(Z_p\\) direction and"
  }
 ]
}
```

**pass2**
```json
{
 "route": "BOOLEAN_SIEVE",
 "route_proposal": null,
 "subroute": "native sieve SOS restriction floor",
 "headline": "The exact frequency restriction norm forces any near-square-root sum-of-squares majorant of congruence avoidance to pay the original main-term scale.",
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
   "name": "main-term scale",
   "value": "π/2"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "Includes prime powers and two-root contrasts; actual Boolean support exclusions remain outside the majorant class.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/analysis/native-sieve-sos-restriction-optimality/README.md",
   "quote": "**The original Selberg main term is optimal within a broader near-square-root class than the earlier signed-test bound covered.** Even if a certificate uses arbitrary sums"
  },
  {
   "line": 19,
   "path": "analysis/analysis/native-sieve-sos-restriction-optimality/README.md",
   "quote": "\\boxed{\\ \\nu(|H|^2)\\le G(B)\\,\\|H\\|_{2,\\rm CRT}^2"
  },
  {
   "line": 48,
   "path": "analysis/analysis/native-sieve-sos-restriction-optimality/README.md",
   "quote": "If \\(W\\ge1\\) on all avoidance addresses, the right side is at least \\((1-\\eta_B)/G(B)\\)."
  }
 ]
}
```

## PR #1903: Reduce literal rank-7 norm search to a certified 426-bit imaginary donor
https://github.com/Samsen879/a303656/pull/1903 | head 00e018667dad | created 2026-12-01 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/analysis/rank7-426bit-imaginary-norm-donor/README.md`

```text
# Reduce literal rank-7 norm search to a certified 426-bit imaginary donor

Certifies P=(floor√C+452)²−C as a 426-bit prime and proves two-square equivalence with odd definite norm witness 3≤j<2^222. All-height exponent one impossible. New portable prime certificate and strict controls replayed; actual C/T unresolved.

**The literal \(C\) and genus-16 \(T\) remain UNKNOWN.** I certified a new **426-bit prime \(P\)** with
\[
s=\lfloor\sqrt C\rfloor+452,\qquad P=s^2-C,\qquad P\equiv7\bmod8.
\]
This moves the norm search from an 832-bit real field to a 426-bit **imaginary** quadratic field. The resulting equation is positive definite and needs no Pell regulator. I also proved that its exponent-one branch is impossible for the literal \(C\), even in the maximal order.

### Exact norm reduction

The literal \(C\) is a two-square norm **if and only if** there are integers \(x,y\) and an odd \(j\) satisfying
\[
x^2+Py^2=C^j,\qquad 3\le j<2^{222}.
\]

For recovery, put \(W=C^{(j-1)/2}\). The Gaussian integers \(x+isy\) and \(W+iy\) have norm ratio \(C\). Divide both by their Gaussian gcd, giving coprime \(U,V\). Then \(U\bar U=CV\bar V\) implies \(\bar V\mid U\). The quotient \(U/\bar V\) gives the actual two-square coordinates.

For the converse, \(p\mid C\) implies \(-P\equiv-s^2\bmod p\) and \(\gcd(s,C)=1\). Thus the inert primes of \(C\) in \(\mathbb Q(\sqrt{-P})\) are precisely the primes \(3\bmod4\). If \(C\) is a two-square norm, their even valuations give an integral ideal of
```

Claim-marker lines:
```text
analysis/analysis/rank7-426bit-imaginary-norm-donor/README.md:5: **The literal \(C\) and genus-16 \(T\) remain UNKNOWN.** I certified a new **426-bit prime \(P\)** with
```

**pass1**
```json
{
 "route": "RANK7",
 "route_proposal": null,
 "subroute": "imaginary prime norm donor",
 "headline": "A certified 426-bit imaginary donor makes representability of C equivalent to a bounded odd definite norm exponent, and proves the exponent-one branch impossible at all heights.",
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
   "name": "donor length",
   "unit": "bits",
   "value": "426"
  },
  {
   "name": "donor root offset",
   "value": "452"
  },
  {
   "name": "odd witness exponent range",
   "value": "3≤j<2^222"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Certifies the field used by the ensuing even-norm, cubic and oriented ideal branches. The bound is on the exponent of an equivalent certificate, not a search finding one.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/analysis/rank7-426bit-imaginary-norm-donor/README.md",
   "quote": "odd definite norm witness 3≤j<2^222."
  },
  {
   "line": 9,
   "path": "analysis/analysis/rank7-426bit-imaginary-norm-donor/README.md",
   "quote": "its exponent-one branch is impossible for the literal \\(C\\), even in the maximal order."
  }
 ]
}
```

**pass2**
```json
{
 "route": "RANK7",
 "route_proposal": null,
 "subroute": "426-bit imaginary donor",
 "headline": "A certified 426-bit prime donor makes the literal norm problem equivalent to an odd-exponent definite norm witness in an explicit range.",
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
   "name": "donor size",
   "unit": "bits",
   "value": "426"
  },
  {
   "name": "exponent range",
   "value": "3≤j<2^222"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Exponent one is excluded at all heights. The reduction itself does not decide C or T.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/analysis/rank7-426bit-imaginary-norm-donor/README.md",
   "quote": "Certifies P=(floor√C+452)²−C as a 426-bit prime and proves two-square equivalence with odd definite norm witness 3≤j<2^222. All-height exponent one impossible. New portable prime certificate and"
  },
  {
   "line": 5,
   "path": "analysis/analysis/rank7-426bit-imaginary-norm-donor/README.md",
   "quote": "I certified a new **426-bit prime \\(P\\)** with"
  },
  {
   "line": 11,
   "path": "analysis/analysis/rank7-426bit-imaginary-norm-donor/README.md",
   "quote": "### Exact norm reduction"
  }
 ]
}
```

## PR #1944: Reduce the original genus-16 Picard condition to one rational Kummer class
https://github.com/Samsen879/a303656/pull/1944 | head 6a56d019fded | created 2026-12-01 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/analysis/original_genus16_kummer_trace_wave201/theorem.md`

```text
**The original genus-16 Picard condition is equivalent to one specific rational Kummer class being realized by a rational Jacobian point.** I removed both the sign ambiguity in the rational trace and the 2-torsion ambiguity when lifting the trace back to a Picard preimage. I obtained no literal factor or Gaussian coordinates. **\(T\) and \(C\) remain UNKNOWN.**

### Exact descent on the original curve

Use \(d=X-5^{10}\), \(g(d)=G(5^{10}+d)\), and the fixed sextic \(J(d)\). Set \(F=gJ\), \(a=-F(0)\), \(K=\mathbb Q(i)\), and write \(\mathcal A\) for the Jacobian of \(y^2=-dF(d)\). The original class is \(T=[B-I_+]\), where \(B\) is the branch point \(d=0\). In the monic odd-degree chart \(z=a/d\), let \(\theta\) be the branch-coordinate element, and let \(\tau\) be the rational 2-torsion class from the six roots of \(J\). [Original definition of \(T\) and its Picard condition](https://github.com/Samsen879/a303656/pull/1642/files)

The resulting equivalence is
\[
\boxed{\quad
T\in(1-\sigma)\mathcal A(K)
\iff
[\theta]\in\delta_{\mathbb Q}\bigl(\mathcal A(\mathbb Q)\bigr).
\quad}
\]
Here \(\delta\) is the ordinary odd-degree \(x-\theta\) descent. The right side requires a point in the **actual Mordell–Weil image**. [Schaefer’s odd-degree Jacobian descent](https://doi.org/10.1006/jnth.1995.1044)

**The obstruction that resolves the half-lift.** The rational branch algebra has factors of degrees \(27\) and \(6\), both still fields over \(K\). If \(W=(1-\sigma)E\), then \(\delta_K(W
```

Claim-marker lines:
```text
analysis/analysis/original_genus16_kummer_trace_wave201/theorem.md:1: **The original genus-16 Picard condition is equivalent to one specific rational Kummer class being realized by a rational Jacobian point.** I removed both the sign ambiguity in the rational trace and the 2-torsion ambiguity when lifting the
analysis/analysis/original_genus16_kummer_trace_wave201/theorem.md:17: **The obstruction that resolves the half-lift.** The rational branch algebra has factors of degrees \(27\) and \(6\), both still fields over \(K\). If \(W=(1-\sigma)E\), then \(\delta_K(W)\) is the restriction of the relative norm of \(\del
analysis/analysis/original_genus16_kummer_trace_wave201/theorem.md:29: **Any rational Jacobian point realizing the original genus-16 target \([\theta]\) must reduce to a point with 2-primary order exactly \(32\) at \(29\) and exactly \(4\) at \(37\).** Both constraints come from exact good-reduction computatio
```

**pass1**
```json
{
 "route": "ALGEBRAIC",
 "route_proposal": null,
 "subroute": "genus-16 rational Kummer trace",
 "headline": "The original Picard condition is equivalent to realizing one rational Jacobian Kummer class, with the trace sign and the rational two-torsion half-lift ambiguity both resolved.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  1642
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "required 2-primary order at 29",
   "value": "32"
  },
  {
   "name": "required 2-primary order at 37",
   "value": "4"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "This exact bridge supplies the designated class used later in B31. Auxiliary good-reduction point counts were supplied by the originating run.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/original_genus16_kummer_trace_wave201/theorem.md",
   "quote": "**The original genus-16 Picard condition is equivalent to one specific rational Kummer class being realized by a rational Jacobian point.** I removed both the sign"
  },
  {
   "line": 15,
   "path": "analysis/analysis/original_genus16_kummer_trace_wave201/theorem.md",
   "quote": "Here \\(\\delta\\) is the ordinary odd-degree \\(x-\\theta\\) descent."
  },
  {
   "line": 23,
   "path": "analysis/analysis/original_genus16_kummer_trace_wave201/theorem.md",
   "quote": "The exact multiplication determinant gives **\\(\\operatorname{Res}(g,J)\\equiv3\\pmod4\\)**."
  }
 ]
}
```

**pass2**
```json
{
 "route": "ALGEBRAIC",
 "route_proposal": null,
 "subroute": "genus-16 Picard–Kummer descent",
 "headline": "The original genus-16 Picard condition holds exactly when one specified Kummer class lies in the rational Jacobian image, with sign and 2-torsion ambiguities eliminated.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1642
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "first good reduction prime",
   "value": "29"
  },
  {
   "name": "first necessary 2-primary order",
   "value": "32"
  },
  {
   "name": "second good reduction prime",
   "value": "37"
  },
  {
   "name": "second necessary 2-primary order",
   "value": "4"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The main proof is an exact target reduction. The separate PARI count is not described as independently run by root. Neither T nor C is decided.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/original_genus16_kummer_trace_wave201/theorem.md",
   "quote": "**The original genus-16 Picard condition is equivalent to one specific rational Kummer class being realized by a rational Jacobian point.** I removed both the sign"
  },
  {
   "line": 12,
   "path": "analysis/analysis/original_genus16_kummer_trace_wave201/theorem.md",
   "quote": "[\\theta]\\in\\delta_{\\mathbb Q}\\bigl(\\mathcal A(\\mathbb Q)\\bigr)."
  },
  {
   "line": 23,
   "path": "analysis/analysis/original_genus16_kummer_trace_wave201/theorem.md",
   "quote": "Consequently both **\\(\\tau\\)** and **\\(T+\\tau\\)** are outside \\((1-\\sigma)\\mathcal A(K)\\). If a rational point \\(S\\) realizes \\([\\theta]\\), then \\(S+T=2E\\) over \\(K\\). The error \\((1-\\sigma)E-T\\) is \\(0\\)"
  }
 ]
}
```

## PR #1968: Classify the exact H91 cyclotomic address partition and its limit
https://github.com/Samsen879/a303656/pull/1968 | head b234c75775f7 | created 2026-12-01 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/analysis/h91_complete_cyclotomic_address_limit_wave207/theorem.md`

```text
**There is an exact limit to what cyclotomic Fourier refinements can distinguish, even if \(N\) is allowed to reach \(10n\).** On the frozen H91 orbit, I found two different prime ideals, over **3041 and 4561**, that remain in the same block at every refinement order where both primes are good. At \(t=0\), the original square congruence admits opposite signs at those two components. No single Fourier assignment, or combination of block labels from several refinement orders, can encode that local choice without an exception.

### The exact partition at a fixed height

Let \(n=E+St\), \(M=10n\), \(\eta=19+6\sqrt{10}\), and \(K=\mathbb Q(\sqrt{10})\). Consider the prime ideals \(\mathfrak p\mid(\eta^M-1)\) whose residue characteristic is prime to \(10M\). Write \(r_{\mathfrak p}\) for the order of \(\eta\bmod\mathfrak p\).

The complete address of \(\mathfrak p\) is its order \(r_{\mathfrak p}\), together with one extra sign label when \(40\mid r_{\mathfrak p}\). That label is the factor containing \(\eta^{r_{\mathfrak p}/40}\bmod\mathfrak p\) among
\[
f_\pm(T)=T^8+5T^6+7T^4+5T^2+1
 \ \pm\sqrt{10}(T^7+2T^5+2T^3+T).
\]
For any finite set of these prime ideals with \(c\) distinct complete addresses, the number of sign patterns realizable by the Fourier construction is **exactly \(2^c\)**. In particular,
\[
c\le \tau(M)+\tau(M/40)
\]
on the frozen orbit. The same bound applies if the order and all block labels may depend on \(t\), or if several refinements are combined.

**Proof.**
```

Claim-marker lines:
```text
analysis/analysis/h91_complete_cyclotomic_address_limit_wave207/theorem.md:27: ### Frozen obstruction and replay
```

**pass1**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "complete cyclotomic address barrier",
 "headline": "At good primes, every Fourier refinement is determined by the order and its possible conductor sign. Two frozen components share this address while allowing opposite local signs.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  1967
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "first matching prime",
   "value": "3041"
  },
  {
   "name": "second matching prime",
   "value": "4561"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The proof gives a structural ceiling for this whole refinement method. The opposite signs are locally admissible, not a global square.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/h91_complete_cyclotomic_address_limit_wave207/theorem.md",
   "quote": "**There is an exact limit to what cyclotomic Fourier refinements can distinguish, even if \\(N\\) is allowed to reach \\(10n\\).** On the frozen H91 orbit,"
  },
  {
   "line": 7,
   "path": "analysis/analysis/h91_complete_cyclotomic_address_limit_wave207/theorem.md",
   "quote": "The complete address of \\(\\mathfrak p\\) is its order \\(r_{\\mathfrak p}\\), together with one extra sign label when \\(40\\mid r_{\\mathfrak p}\\). That label is the"
  },
  {
   "line": 12,
   "path": "analysis/analysis/h91_complete_cyclotomic_address_limit_wave207/theorem.md",
   "quote": "For any finite set of these prime ideals with \\(c\\) distinct complete addresses, the number of sign patterns realizable by the Fourier construction is **exactly"
  }
 ]
}
```

**pass2**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "cyclotomic address limitation",
 "headline": "Cyclotomic Fourier refinements cannot separate all literal split components because the complete order-and-conductor address allows opposite local signs.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1967
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "paired prime ideals over",
   "value": "3041 and 4561"
  },
  {
   "name": "refinement ceiling",
   "value": "10n"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "This is an information limit for the refinement method. Opposite local signs do not produce a global integral square.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/h91_complete_cyclotomic_address_limit_wave207/theorem.md",
   "quote": "At \\(t=0\\), the original square congruence admits opposite signs at those two components. No single Fourier assignment, or combination of block labels from several refinement"
  },
  {
   "line": 1,
   "path": "analysis/analysis/h91_complete_cyclotomic_address_limit_wave207/theorem.md",
   "quote": "3041 and 4561**, that remain in the same block at every refinement order where both primes are good. At \\(t=0\\), the original square congruence admits"
  },
  {
   "line": 35,
   "path": "analysis/analysis/h91_complete_cyclotomic_address_limit_wave207/theorem.md",
   "quote": "Root exact controls passed; independent proof audit pending. Builds on #1967 for the carry."
  }
 ]
}
```

## PR #2056: A303656: independently verified strict 224.201827084073 ppm asymptotic bound
https://github.com/Samsen879/a303656/pull/2056 | head adbde2cf4290 | created 2026-12-01 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/analysis/pro_all43_strict_asymptotic/README.md`

```text
# A303656: strict all-43 refund above the actual asymptotic bound

For actual integers in the window X<n≤2X the exception proportion for the original equation has limsup **<224.201827084073 ppm**. Per fixed slice mod 216 the sharp uniform upper bounds proved here are **225.001625411569 ppm** for even residues and **226.886806759915 ppm** for odd residues. The worst slices are still 71 and 179. The improvement over #1529 is 0.000200215105 ppm. It is not a pointwise representation or zero-density result.

This is an asymptotic result only. The separate Pro candidate effective finite-start proof is not included or asserted here. We use the exact unchanged [#1529 baseline](https://github.com/Samsen879/a303656/pull/1529) and the existing #208/#212 actual-integer bridge. The #1592 exact score input is compared byte for byte with pinned head 27496280c675f3af9ed72a1aeb078505c6a8a8a2; SHA256 7e588e3f8970a4279108586fc69b68e03690e377eec666512beba5e809665be8. #1529 uses mod 43 for support/variance but does not deduct the Jensen slack. We deduct from the original unrefunded score exactly once. See all43-proof.md, projection-gate.md and independent-audit.md.

Root rebuilt all 36 projection-marker minima (124,960 states per phase) with a separate exact C++ implementation and re-enumerated all 695,533,608 physical slice-address occurrences without using the delivered Pro code. The independent Codex lane additionally rechecked the support/variance gates and all physical addresses.

```sh
g++ 
```

Claim-marker lines:
```text
analysis/analysis/pro_all43_strict_asymptotic/README.md:3: For actual integers in the window X<n≤2X the exception proportion for the original equation has limsup **<224.201827084073 ppm**. Per fixed slice mod 216 the sharp uniform upper bounds proved here are **225.001625411569 ppm** for even resid
analysis/analysis/pro_all43_strict_asymptotic/README.md:14: The replay uses NumPy for bounded integer grids; final score arithmetic is exact. Controls do not replace the analytical zero-event transfer.
analysis/analysis/pro_all43_strict_asymptotic/all43-proof.md:166: The worst slices remain 71 and179. In ppm these are respectively
analysis/analysis/pro_all43_strict_asymptotic/all43-proof.md:171: whole half-open window X<n<=2X is strictly below 224.201827084073 ppm;
analysis/analysis/pro_all43_strict_asymptotic/independent-audit.md:1: **Audit passed for the P6 asymptotic refund above frozen #1529.** I independently reconstructed the physical winner weights, verified both strict mod-43 refunds, and reproduced the strict whole-window cap **224.201827084073 ppm**. I found n
analysis/analysis/pro_all43_strict_asymptotic/independent-audit.md:33: Its gap below the claimed ceiling, expressed in this common numerator, is **629,720,476**. The fixed-slice ceilings also replayed strictly: **225.001625411569 ppm** for even residues, worst at 118, and **226.886806759915 ppm** for odd resid
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "asymptotic Jensen refund",
 "headline": "An all-43 conditioned refund on the frozen physical scorer gives a strict actual-window limsup below 224.201827084073 ppm.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPERSEDED",
 "depends_on_prs": [
  208,
  212,
  1529,
  1592
 ],
 "supersedes": [],
 "superseded_by": [
  2059
 ],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "strict global limsup upper bound",
   "unit": "ppm",
   "value": "<224.201827084073"
  },
  {
   "name": "strict even-slice upper bound",
   "unit": "ppm",
   "value": "225.001625411569"
  },
  {
   "name": "strict odd-slice upper bound",
   "unit": "ppm",
   "value": "226.886806759915"
  }
 ],
 "verification": "INDEPENDENT_REPLAY",
 "verification_refs": [
  "#3725 wave3 X5"
 ],
 "confidence": "HIGH",
 "notes": "The per-profile computation in #2059 explicitly subsumes the uniform refund. It does not stack the two deductions.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/analysis/pro_all43_strict_asymptotic/README.md",
   "quote": "the exception proportion for the original equation has limsup **<224.201827084073 ppm**."
  },
  {
   "line": 7,
   "path": "analysis/analysis/pro_all43_strict_asymptotic/README.md",
   "quote": "Root rebuilt all 36 projection-marker minima"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "strict ppm chain",
 "headline": "A mod-43 conditioned convex inverse refund lowers the strict actual asymptotic exception ceiling globally and in both parities of fixed mod-216 slices.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  208,
  212,
  1529
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "strict global ceiling",
   "unit": "ppm",
   "value": "<224.201827084073"
  },
  {
   "name": "even fixed slice ceiling",
   "unit": "ppm",
   "value": "225.001625411569"
  },
  {
   "name": "odd fixed slice ceiling",
   "unit": "ppm",
   "value": "226.886806759915"
  },
  {
   "name": "physical occurrences",
   "value": "695,533,608"
  }
 ],
 "verification": "INDEPENDENT_REPLAY",
 "verification_refs": [
  "#3725 wave3 X5"
 ],
 "confidence": "HIGH",
 "notes": "Uses the exact unchanged #1529 baseline and existing transfer. The separate effective onset is outside scope.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/analysis/pro_all43_strict_asymptotic/README.md",
   "quote": "For actual integers in the window X<n≤2X the exception proportion for the original equation has limsup **<224.201827084073 ppm**. Per fixed slice mod 216 the sharp"
  },
  {
   "line": 5,
   "path": "analysis/analysis/pro_all43_strict_asymptotic/README.md",
   "quote": "This is an asymptotic result only. The separate Pro candidate effective finite-start proof is not included or asserted here. We use the exact unchanged [#1529"
  },
  {
   "line": 7,
   "path": "analysis/analysis/pro_all43_strict_asymptotic/README.md",
   "quote": "Root rebuilt all 36 projection-marker minima (124,960 states per phase) with a separate exact C++ implementation and re-enumerated all 695,533,608 physical slice-address occurrences without using"
  },
  {
   "line": 1,
   "path": "analysis/analysis/pro_all43_strict_asymptotic/independent-audit.md",
   "quote": "**Audit passed for the P6 asymptotic refund above frozen #1529.** I independently reconstructed the physical winner weights, verified both strict mod-43 refunds, and reproduced the"
  }
 ]
}
```

## PR #2059: Tighten the true-window asymptotic bound with per-profile mod-43 slack
https://github.com/Samsen879/a303656/pull/2059 | head 60f7891f82f3 | created 2026-12-01 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/profiled-mod43-global-224201585006408/README.md`

```text
# A303656 Per-profile mod-43 slack improves the genuine window bound

This audit rebuilds the per-profile refund from literal native powers and the exact frozen #1529 totals. This independently reproduced asymptotic improvement supersedes #2056, not the effective #2057 result. The staged P6 package was used as research evidence. Downloaded code was never run.

## Upper support and variance gates

The old inverse input continues to use its exact support parameter ell and pair-aware variance V. Verified against the pinned #1529 scorer and the P6 proof, the new ell and variance bounds are used only to bound the inverse-moment slack from below. In particular, an upper bound for ell cannot safely replace the original support lower bound in the old inverse envelope.

The old support expression is U times one minus the sum of single-row peaks. The checker builds the common postseed exponent histogram at 43, 127 and 271. Each first period divides 315, and the corresponding second periods 7, 7 and 3 are coprime to the seed period 5. Thus the old seed live count k gives denominator k times the corresponding second period, without independent resampling across the row primes. For the other four rows it uses the old prior capacity. The descending fill maximizes the sum of squares for the available mass because moving mass to a larger occupied coordinate, up to capacity, increases the sum of squares. The peak bound is the largest capacity divided by that mass.

For the variance, every sub
```

Claim-marker lines:
```text
analysis/profiled-mod43-global-224201585006408/README.md:1: # A303656 Per-profile mod-43 slack improves the genuine window bound
analysis/profiled-mod43-global-224201585006408/README.md:3: This audit rebuilds the per-profile refund from literal native powers and the exact frozen #1529 totals. This independently reproduced asymptotic improvement supersedes #2056, not the effective #2057 result. The staged P6 package was used a
analysis/profiled-mod43-global-224201585006408/README.md:7: The old inverse input continues to use its exact support parameter ell and pair-aware variance V. Verified against the pinned #1529 scorer and the P6 proof, the new ell and variance bounds are used only to bound the inverse-moment slack fro
analysis/profiled-mod43-global-224201585006408/README.md:31: | Scope | Upper numerator before final ceiling | Denominator before the 10^-18 scale | Strict cap (ppm) | Gap in numerator units |
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "asymptotic Jensen refund",
 "headline": "Address-by-address mod-43 refunding replaces the uniform deduction and gives a strict actual-window limsup below 224.201585006408 ppm.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPERSEDED",
 "depends_on_prs": [
  1529,
  1592
 ],
 "supersedes": [
  2056
 ],
 "superseded_by": [
  2060
 ],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "strict global limsup upper bound",
   "unit": "ppm",
   "value": "224.201585006408"
  },
  {
   "name": "strict even-slice upper bound",
   "unit": "ppm",
   "value": "225.001345387602"
  },
  {
   "name": "strict odd-slice upper bound",
   "unit": "ppm",
   "value": "226.886602299471"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The independent recomputation is described in the PR. #2060 explicitly replaces the deduction from the same frozen score.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/profiled-mod43-global-224201585006408/README.md",
   "quote": "This independently reproduced asymptotic improvement supersedes #2056"
  },
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "Improves the whole-window strict limsup bound to 224.201585006408 ppm;"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "per-address mod-43 asymptotic ppm",
 "headline": "Per-profile Jensen refunds sharpen the true-window exception limsup overall and in each parity class by recomputing each original physical address refund once.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  1529
 ],
 "supersedes": [
  2056
 ],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "strict whole-window ppm cap",
   "value": "224.201585006408"
  },
  {
   "name": "strict even-slice ppm cap",
   "value": "225.001345387602"
  },
  {
   "name": "strict odd-slice ppm cap",
   "value": "226.886602299471"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The rebuilt cap is a load-bearing frozen head for #2336. It explicitly replaces #2056 and carries no revision to #2057’s effective bound.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/profiled-mod43-global-224201585006408/README.md",
   "quote": "supersedes #2056"
  },
  {
   "line": 33,
   "path": "analysis/profiled-mod43-global-224201585006408/README.md",
   "quote": "| Whole window | 155939737338825054521745 | 695533608 | 224.201585006408 | 604838319 |"
  },
  {
   "line": 34,
   "path": "analysis/profiled-mod43-global-224201585006408/README.md",
   "quote": "| Every fixed even slice | 724518507232836995665 | 3220063 | 225.001345387602 | 863261 |"
  },
  {
   "line": 35,
   "path": "analysis/profiled-mod43-global-224201585006408/README.md",
   "quote": "| Every fixed odd slice | 730589153260238940927 | 3220063 | 226.886602299471 | 2545746 |"
  }
 ]
}
```

## PR #2063: Prove a literal Boolean two-norm lower bound for moving native shifts
https://github.com/Samsen879/a303656/pull/2063 | head ade80b3df008 | created 2026-12-01 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/native-boolean-split-smooth-moving-shift/README.md`

```text
# A direct Boolean lower bound for moving native shifts

**The P1 theorem holds for fixed \(M\), with a correction to the sieve cutoff.** The level \(D=x^{0.505}\) cannot support Ambrose’s lower sieve at \(z=x+1\), where \(s=\log D/\log z<1\). Use \(z=\sqrt{x}+1\). Since \(m-h\equiv1\bmod4\), the absence of inert primes below \(z\) excludes **all** inert primes from \(m-h\). This gives \(\gg H/\log x\) distinct targets and applies in both specified native odd slices.

### Analytic audit

Fix \(C,c_0,\rho,M\) as in the request, with \(0<\rho<1/2\) and \(M\) independent of \(x\). Write \(f(n)=1\) if every prime factor of \(n\) is \(1\bmod4\) and at most \(x^\eta\), and \(f(n)=0\) otherwise. Choose \(\eta>0\) small enough that \(1/2-2\eta>\rho\) and that \(2\eta\) is permitted in GS Theorem 1.9 for some fixed \(\delta>0\) with \(0.505<20/39-\delta\).

**Input mass.** On every stipulated \(I_0\), \(\sum_{m\in I_0}f(m)\gg H/\sqrt{\log x}\). Here are explicit choices for the factor construction. Take \(k>2/\eta\), put \(\beta=1/k\) and \(\tau=1/(20k^2)\), and choose \(k-1\) split primes in \([x^{\beta-\tau},x^\beta]\). Choose \(v\le x^{\beta/10}\) squarefree with only split prime factors at most \(x^\gamma\), for a sufficiently small fixed \(\gamma<\beta/10\). Their reciprocal mass is \(\gg\sqrt{\log x}\). Indeed, the Euler product before the size restriction has that order, and under its normalized weights the mean of \(\log v\) is \(O(\gamma\log x)\), so the size restriction reta
```

Claim-marker lines:
```text
analysis/native-boolean-split-smooth-moving-shift/README.md:7: Fix \(C,c_0,\rho,M\) as in the request, with \(0<\rho<1/2\) and \(M\) independent of \(x\). Write \(f(n)=1\) if every prime factor of \(n\) is \(1\bmod4\) and at most \(x^\eta\), and \(f(n)=0\) otherwise. Choose \(\eta>0\) small enough that
analysis/native-boolean-split-smooth-moving-shift/README.md:11: **Progressions and exceptional characters.** For squarefree moduli \(q\) made of inert primes coprime to \(Mh\), apply GS to \(f\chi\), where \(\chi\bmod M\). This is \(1\)-bounded and completely multiplicative, hence in the GS class \(\mat
analysis/native-boolean-split-smooth-moving-shift/README.md:18: There is one detail about the exceptional sets worth making explicit. One cannot insert the principal character into an arbitrary set furnished by the bare theorem statement. Use the sets from Proposition 1.5 as in the proofs in §§6.2 and 7
analysis/native-boolean-split-smooth-moving-shift/README.md:26: **Sieve cutoff.** Apply Ambrose’s Theorem 2 to the positive integers \(m-h\) with \(m\in I_0\), \(m\equiv a\bmod M\) and \(f(m)=1\). The dimension condition follows from Mertens in the class \(3\bmod4\), since \(g(p)=1/p+O(p^{-2})\). Omitti
```

**pass1**
```json
{
 "route": "BOOLEAN_SIEVE",
 "route_proposal": null,
 "subroute": "literal moving-shift two-norm lower bound",
 "headline": "A corrected square-root half-dimensional sieve gives a uniform true two-norm lower bound for moving native shifts on fixed admissible progressions.",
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
   "name": "divisor level exponent",
   "value": "0.505"
  },
  {
   "name": "upper shift exponent boundary",
   "value": "1/2"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The literal fixed-progression pair lower bound is used uniformly in #2065. Its scope is fixed M, with no global exception-rate claim.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/native-boolean-split-smooth-moving-shift/README.md",
   "quote": "The P1 theorem holds for fixed"
  },
  {
   "line": 3,
   "path": "analysis/native-boolean-split-smooth-moving-shift/README.md",
   "quote": "distinct targets and applies in both specified native odd slices."
  },
  {
   "line": 11,
   "path": "analysis/native-boolean-split-smooth-moving-shift/README.md",
   "quote": "Orthogonality imposes"
  }
 ]
}
```

**pass2**
```json
{
 "route": "BOOLEAN_SIEVE",
 "route_proposal": null,
 "subroute": "moving-shift two-norm lower sieve",
 "headline": "A valid square-root cutoff gives a uniform lower bound on distinct native targets hitting both actual norm conditions for fixed M and moving shifts.",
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
   "name": "corrected sieve cutoff",
   "value": "\\sqrt{x}+1"
  },
  {
   "name": "discarded sieve cutoff",
   "value": "x+1"
  },
  {
   "name": "native rectangle fraction",
   "value": "1/51{,}883{,}209"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The theorem is a distinct-target Boolean lower bound for fixed M; weighted counts and the terminal joint zero event are outside its scope.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/native-boolean-split-smooth-moving-shift/README.md",
   "quote": "Use \\(z=\\sqrt{x}+1\\). Since \\(m-h\\equiv1\\bmod4\\), the absence of inert primes below \\(z\\) excludes **all** inert primes from \\(m-h\\). This gives \\(\\gg H/\\log x\\) distinct targets and"
  },
  {
   "line": 3,
   "path": "analysis/native-boolean-split-smooth-moving-shift/README.md",
   "quote": "This gives \\(\\gg H/\\log x\\) distinct targets and applies in both specified native odd slices."
  },
  {
   "line": 54,
   "path": "analysis/native-boolean-split-smooth-moving-shift/README.md",
   "quote": "This neither proves the frozen mixed-packet first moment nor bounds the selector's terminal joint zero event. No finite numerical \\(X_0\\) is claimed."
  }
 ]
}
```

## PR #2111: Prove a pi-over-two obstruction for native pair density Selberg squares
https://github.com/Samsen879/a303656/pull/2111 | head aeeab7e11c47 | created 2026-12-01 | disputed fields: route, status | SPINE DISAGREEMENT

Main document: `analysis/native-pair-selberg-square-level-obstruction/README.md`

```text
**There is a sharp \(\pi/2\) obstruction at level \(X\) for pairwise Selberg-square certificates that replace intersection counts by local densities and charge the errors in absolute value.** This holds after averaging over the native full fiber. It holds even if the certificate is given exact parity at every projected prime and the exact joint odd-valuation density at every remaining prime.

### Certificate class and result

Keep the fixed native visible cell, its full retained label set, and the near-linear window. Write \(B\) for the raw true-hit count and \(\mu=\mathbb E_a B\). For each ordered pair of distinct shifts \(s,t\), first grant the certificate the exact joint norm condition at all omitted inert primes \(p\le Z\), where \(Z\to\infty\) and \(Z=O(\log\log X)\).

At the remaining primes, permit any Selberg square with squarefree indices \(d\le R=X^\theta\), \(0<\theta\le1/2\), supported on the omitted inert primes \(p>Z\). The coefficients can depend on the shift pair and the projected address. Also permit nonnegative sums of these squares, normalized to majorize one when all the remaining odd-valuation tests pass. The intersection indices \([d,e]\) are at most \(R^2\). This defines the level here. It is optimistic for the physical sieve, since the actual valuation tests can require higher prime-power moduli.

Let \(\mathcal P_Z\) be the empirical off-diagonal average of the product of the normalized local pair kernels at the projected primes. Then the **optimal de
```

Claim-marker lines:
```text
analysis/native-pair-selberg-square-level-obstruction/README.md:1: **There is a sharp \(\pi/2\) obstruction at level \(X\) for pairwise Selberg-square certificates that replace intersection counts by local densities and charge the errors in absolute value.** This holds after averaging over the native full 
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "pairwise Selberg-square barrier",
 "headline": "The optimal density main term for separate pairwise Selberg squares with absolute endpoint charges has a pi-over-two loss at level X on the native fibre.",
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
   "name": "benchmark factor at level X",
   "value": "\\(\\pi/2\\)"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The scope is this certificate class. The sharp loss does not assess signed endpoint cancellation.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/native-pair-selberg-square-level-obstruction/README.md",
   "quote": "charge the errors in absolute value."
  },
  {
   "line": 13,
   "path": "analysis/native-pair-selberg-square-level-obstruction/README.md",
   "quote": "it is asymptotically \\(\\pi/2\\) times the projected pair benchmark."
  }
 ]
}
```

**pass2**
```json
{
 "route": "BOOLEAN_SIEVE",
 "route_proposal": null,
 "subroute": "native pairwise Selberg square ceiling",
 "headline": "The optimal pairwise density Selberg square with absolute endpoint charges retains a sharp pi-over-two gap at maximal allowed level.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "sharp gap",
   "value": "\\pi/2"
  },
  {
   "name": "maximum level",
   "value": "R=X^{1/2}"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "A route-limiting theorem for separate pairwise density-form squares. True pair counts, signed endpoint corrections and coupled methods lie outside the barrier.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/native-pair-selberg-square-level-obstruction/README.md",
   "quote": "obstruction at level"
  },
  {
   "line": 13,
   "path": "analysis/native-pair-selberg-square-level-obstruction/README.md",
   "quote": "Signed cancellation in the actual intersection-count errors lies outside the class."
  },
  {
   "line": 11,
   "path": "analysis/native-pair-selberg-square-level-obstruction/README.md",
   "quote": "\\left(\\frac{\\pi}{4\\theta}+o(1)\\right)\\mathcal P_Z\\mu^2 ."
  }
 ]
}
```

## PR #2213: Prove a positive-order native gap-24 Boolean window entrance
https://github.com/Samsen879/a303656/pull/2213 | head 279becedc20f | created 2026-12-01 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/native-gap24-boolean-long-window-entrance/README.md`

```text
# Native gap-24 actual Boolean positive-order entrance

This fixes the original mod-216 phases and proves for every fixed theta>5/6, every sufficiently large X, every Z in [X/3,X], and every X^theta<=H<=X, at least c_theta H/log X actual pairs of sums of two squares (m,m+24) in each of the phases 73 and 181. It follows for the native labels s=3^c+1, t=3^c+25 and target phases 71 and 179 under the stated native range. The proof uses Tolev's arithmetic-progression circle estimate and Hooley's published lower Brun sieve. It explicitly converts weighted representation counts to a pointwise Boolean minorant, then controls the squarefree-split truncation using the actual window length H.

See long_window_entrance.md for exact hypotheses and complete proof, long_window_arithmetic_audit.md for the included independent Web audit. The two finite checkers run with `python3 -I -B verify_core.py` and `python3 -I -B verify_long_window.py`; their output validates finite arithmetic only, not the analytic theorems or an explicit numerical asymptotic threshold. Original M4 ZIP SHA-256 57668b80cb134e83956fdf7cfbe7c8b4915da234c80ccc58385050bfda87d958; archive manifest verified and the native finite replays passed during coordination. The complete sharp centered covariance, shorter intervals and broader growing gaps remain open; this draft does not claim them or novelty in the published literature.

The original companion [M4-source.zip](M4-source.zip), 339015 bytes, SHA-256 `57668b80cb134e83956f
```

Claim-marker lines:
```text
analysis/native-gap24-boolean-long-window-entrance/long_window_arithmetic_audit.md:7: **Verdict: ACCEPT for the stated positive-order lower bound at every fixed
analysis/native-gap24-boolean-long-window-entrance/long_window_arithmetic_audit.md:14: of S_{q,a}(x), eta_a(q), and Theorem(10), and viewed the original printed Hooley
analysis/native-gap24-boolean-long-window-entrance/long_window_entrance.md:3: Status: PROVED using the two identified published inputs below. The full chain was independently audited by the root researcher and a separate arithmetic auditor; the latter's record is `../audits/long_window_arithmetic_audit.md`. The body 
analysis/native-gap24-boolean-long-window-entrance/long_window_entrance.md:10: **Theorem.** For every real `theta` with
analysis/native-gap24-boolean-long-window-entrance/long_window_entrance.md:50: Source: D. I. Tolev, *On the remainder term in the circle problem in an arithmetic progression*, Proc. Steklov Inst. Math. 276 (2012), 261–274, Theorem (10). DOI `10.1134/S0081543812010233`. The identical statement is reproduced as Lemma A.
analysis/native-gap24-boolean-long-window-entrance/long_window_entrance.md:64: Source: C. Hooley, *On the intervals between numbers that are sums of two squares. III*, J. reine angew. Math. 267 (1974), 207–218, Lemma 1(ii), printed p.212, together with (2),(3), p.210. DOI `10.1515/crll.1974.267.207`. These pages were 
analysis/native-gap24-boolean-long-window-entrance/long_window_entrance.md:82: **Lemma 1.** For every epsilon>0, uniformly for `AB<=Y^(1/8)` and large Y,
analysis/native-gap24-boolean-long-window-entrance/long_window_entrance.md:308: The interval exponents between the existing logarithmic bad-window constructions and 5/6 remain unclassified by these arguments. The exponent 5/6 comes from summing Tolev's individual circle errors in Lemma 1; no optimality claim is made. T
```

**pass1**
```json
{
 "route": "GAP24",
 "route_proposal": null,
 "subroute": "actual Boolean long-window entrance",
 "headline": "A published-input sieve argument gives a positive-order count of actual simultaneous two-square pairs at gap 24 in both native phases for each fixed exponent above five-sixths.",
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
   "name": "strict window exponent threshold",
   "value": "5/6"
  },
  {
   "name": "shift",
   "value": "24"
  },
  {
   "name": "phase modulus",
   "value": "216"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The audit and finite controls accompany the proof. The theorem is a lower bound with a phase/window restriction. A sharp covariance constant is open.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/native-gap24-boolean-long-window-entrance/README.md",
   "quote": "at least c_theta H/log X actual pairs of sums of two squares (m,m+24)"
  },
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "Does not claim the sharp covariance constant."
  }
 ]
}
```

**pass2**
```json
{
 "route": "GAP24",
 "route_proposal": null,
 "subroute": "actual long-window entrance",
 "headline": "For every fixed window exponent above five-sixths, both original gap-24 phases contain a positive-order count of genuine two-square pairs in all sufficiently large windows.",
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
   "name": "open window exponent threshold",
   "value": "5/6"
  },
  {
   "name": "first residual phase",
   "value": "73"
  },
  {
   "name": "second residual phase",
   "value": "181"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The theorem establishes actual reachability and gives no sharp covariance constant or explicit numerical onset.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/native-gap24-boolean-long-window-entrance/README.md",
   "quote": "This fixes the original mod-216 phases and proves for every fixed theta>5/6, every sufficiently large X, every Z in [X/3,X], and every X^theta<=H<=X, at least"
  },
  {
   "line": 5,
   "path": "analysis/native-gap24-boolean-long-window-entrance/README.md",
   "quote": "See long_window_entrance.md for exact hypotheses and complete proof, long_window_arithmetic_audit.md for the included independent Web audit. The two finite checkers run with `python3 -I -B verify_core.py`"
  },
  {
   "line": 7,
   "path": "analysis/native-gap24-boolean-long-window-entrance/long_window_arithmetic_audit.md",
   "quote": "**Verdict: ACCEPT for the stated positive-order lower bound at every fixed"
  },
  {
   "line": 13,
   "path": "analysis/native-gap24-boolean-long-window-entrance/long_window_entrance.md",
   "quote": "5/6<\\theta\\le1,"
  },
  {
   "line": 20,
   "path": "analysis/native-gap24-boolean-long-window-entrance/long_window_entrance.md",
   "quote": "\\ge c_\\theta H/\\log X.                                      \\tag{T}"
  }
 ]
}
```

## PR #2214: Prove the actual whole-window A303656 bound from s=70
https://github.com/Samsen879/a303656/pull/2214 | head 538f323a0cb4 | created 2026-12-01 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/actual-weighted-raw-m1-effective-s70/README.md`

```text
# Earlier effective whole-window bound for A303656

For every real X≥2^(2^70), the actual fraction of exceptional integers in (X,2X], with denominator floor(2X)−floor(X), is strictly below **224.202350191918 ppm**. For the later half-line X≥2^(2^71), the separate gate gives **224.202254723318 ppm**. These are sufficient starts, not asserted minimal or a pointwise proof. Frozen main: 21ca85cc4eb2058ea165ceedabeb60425532a54d.

The proof derives congruence-weighted shifted Gaussian correlation, keeps the adaptive weight inside the raw square, pays complete mixed conductors and exact low history, and transfers to the actual finite set of integers. The attached audit reviews the analytical bridge and the exact original histogram replays, not merely the final rationals. The independent review places emphasis on s=70. The s=71 gate has separate numeric replay and more demanding threshold constants described in the full report.

Use `python3 -I -B verify_m1_s70.py` and `python3 -I -B verify_m1_s71.py` for the fast outward arithmetic. These do not by themselves prove the theorem. See A303656_round3_report_zh.md, INDEPENDENT_AUDIT.md and REPLAY.md for proof, analytic inputs, and complete input archive. Initial original source ZIP SHA-256: 02be91f7e76103346812abc443721ae5b8983769c0c2aefc780e23940ee6ad55.

Full [M1-source.zip](M1-source.zip), 2334993 bytes, SHA-256 `02be91f7e76103346812abc443721ae5b8983769c0c2aefc780e23940ee6ad55`. Unpack in a clean directory and follow its REPLAY.md. Th
```

Claim-marker lines:
```text
analysis/actual-weighted-raw-m1-effective-s70/README.md:3: For every real X≥2^(2^70), the actual fraction of exceptional integers in (X,2X], with denominator floor(2X)−floor(X), is strictly below **224.202350191918 ppm**. For the later half-line X≥2^(2^71), the separate gate gives **224.20225472331
analysis/actual-weighted-raw-m1-effective-s70/A303656_round3_report_zh.md:16: =224.202350191918\ \mathrm{ppm}.}
analysis/actual-weighted-raw-m1-effective-s70/A303656_round3_report_zh.md:23: =224.202254723318\ \mathrm{ppm}.}
analysis/actual-weighted-raw-m1-effective-s70/A303656_round3_report_zh.md:29: | 结果 | 对每个实数 X 的充分起点 | 严格 ppm 上界 |
analysis/actual-weighted-raw-m1-effective-s70/A303656_round3_report_zh.md:428: - Rosser–Schoenfeld (1962), *Approximate formulas for some functions of prime numbers*：https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf 。Theorem 15 统一使用 2.51，包含唯一例外式 (3.42)。
analysis/actual-weighted-raw-m1-effective-s70/A303656_round3_report_zh.md:429: - Bennett–Martin–O'Bryant–Rechnitzer (2018), *Explicit bounds for primes in arithmetic progressions*：https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf 。Theorem 1.2 与 Corollary 1.7 的实际适用范围分别核对。
analysis/actual-weighted-raw-m1-effective-s70/A303656_round3_report_zh.md:430: - Cochrane–Pinner, *Explicit bounds on monomial and binomial exponential sums*：https://math.k-state.edu/about/personal/pinner/binsumRevised.pdf 。Theorem 2.1 的显式 16/3 子群能量常数。
analysis/actual-weighted-raw-m1-effective-s70/INDEPENDENT_AUDIT.md:5: The audited bound is **strictly below 224.202350191918 ppm** for every real \(X\ge2^{2^{70}}\), with denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\). The supplied ZIP has SHA-256 02be91f7e76103346812abc443721ae5b8983769c0c2aefc780e23940ee
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "congruence-weighted whole-window onset",
 "headline": "Congruence-weighted shifted Gaussian correlation with adaptive raw-square weight and a full mixed tail gives an actual whole-window cap from the sufficient exponent 70.",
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
   "name": "sufficient onset",
   "value": "2^(2^70)"
  },
  {
   "name": "strict cap",
   "unit": "ppm",
   "value": "224.202350191918"
  },
  {
   "name": "second sufficient onset",
   "value": "2^(2^71)"
  },
  {
   "name": "second strict cap",
   "unit": "ppm",
   "value": "224.202254723318"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Independent Wave 261 analytical audit is attached. #2219 inherits the weighted AP and raw-square inputs, so the onset improvement does not make this proof replaceable.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/actual-weighted-raw-m1-effective-s70/README.md",
   "quote": "For every real X≥2^(2^70), the actual fraction of exceptional integers in (X,2X], with denominator floor(2X)−floor(X), is strictly below **224.202350191918 ppm**. For the"
  },
  {
   "line": 5,
   "path": "analysis/actual-weighted-raw-m1-effective-s70/README.md",
   "quote": "keeps the adaptive weight inside the raw square"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "effective whole-window M1",
 "headline": "Exact mixed-tail payment and weighted Gaussian transfer give a strict actual whole-window bound from s70 and a tighter cap from s71.",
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
   "name": "earlier onset",
   "value": "2^(2^70)"
  },
  {
   "name": "earlier cap",
   "unit": "ppm",
   "value": "224.202350191918"
  },
  {
   "name": "later onset",
   "value": "2^(2^71)"
  },
  {
   "name": "later cap",
   "unit": "ppm",
   "value": "224.202254723318"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "This contains the producer proof and in-PR independent audit. It is a historical M1 effective result. #2401 reports tighter bounds from earlier onsets using Q1; dependency and replacement scope need reconciliation.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/actual-weighted-raw-m1-effective-s70/README.md",
   "quote": "For every real X≥2^(2^70), the actual fraction of exceptional integers in (X,2X], with denominator floor(2X)−floor(X), is strictly below **224.202350191918 ppm**. For the later half-line X≥2^(2^71),"
  },
  {
   "line": 5,
   "path": "analysis/actual-weighted-raw-m1-effective-s70/README.md",
   "quote": "The proof derives congruence-weighted shifted Gaussian correlation, keeps the adaptive weight inside the raw square, pays complete mixed conductors and exact low history, and transfers"
  },
  {
   "line": 7,
   "path": "analysis/actual-weighted-raw-m1-effective-s70/README.md",
   "quote": "These do not by themselves prove the theorem. See A303656_round3_report_zh.md, INDEPENDENT_AUDIT.md and REPLAY.md for proof, analytic inputs, and complete input archive. Initial original source ZIP"
  }
 ]
}
```

## PR #2219: Advance independently audited whole-window bounds to s=68 and s=69
https://github.com/Samsen879/a303656/pull/2219 | head 829974319f71 | created 2026-12-01 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/actual-window-s68-bandwise-signed-clipping/README.md`

```text
# Earlier actual finite integer windows via signed clipping and bandwise control

For every real X≥2^(2^68), the exceptional integer proportion in (X,2X] with denominator floor(2X)−floor(X) is strictly below **224.202340770387 ppm**. For every real X≥2^(2^69), the separate optimized fixed parameter choice gives **224.202035273588 ppm**. These are effective sufficient starts, not optimal-threshold claims or the pointwise conjecture.

This separate draft extends #2214's audited weighted AP and raw-square inputs. The main addition is a conditional two-copy clipping bound on the literal history, weighted variance in the whole enlarged inert modulus, and nested band pooling with positive external-prime tail. The remaining band includes all added targets. Wave 262 independently verified the relevant conditional and monotonicity arguments, the numeric envelopes, and the physical denominator. Run `python3 -I -B verify.py` (not -O). Payments are 755763977 and 450267178 ticks. A tested s=67 allocation runs as a diagnostic only; it is above the benchmark.

The initial standalone transcript used a nested numerical square-root enclosure whose inner scale was too coarse. This release uses a direct fourth-root integer enclosure, still rounding outward; a separate higher-precision nested computation reproduces exactly the same three payment totals. Neither the old inflated total nor an unverified s=67 claim is used.
```

Claim-marker lines:
```text
analysis/actual-window-s68-bandwise-signed-clipping/README.md:3: For every real X≥2^(2^68), the exceptional integer proportion in (X,2X] with denominator floor(2X)−floor(X) is strictly below **224.202340770387 ppm**. For every real X≥2^(2^69), the separate optimized fixed parameter choice gives **224.202
analysis/actual-window-s68-bandwise-signed-clipping/PROOF.md:3: | \(s\) | Fixed parameters \((Z,\sqrt{H_3},\sqrt{H_5})\) | Total payment in \(10^{-18}\) ticks | Strict cap in ppm, using the verified M1 inputs |
analysis/actual-window-s68-bandwise-signed-clipping/PROOF.md:29: [Rosser–Schoenfeld, Theorem 15](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf) · [Excluded-low Euler product certificate](/workspace/shared/a303656_web3/M1/evidence/A303656_round3/agent_tail_new/verify_high_complement_tail.py)
analysis/actual-window-s68-bandwise-signed-clipping/PROOF.md:41: For the lower-domain test, impose \(44\le\log Z<52\) and \(Z>2^{64}\). BMOR gives the required ordinary prime estimate \(0.9999y<\theta(y)<1.0001y\) for every \(y\ge Z\), since \(1/(420\cdot44)+2^{-64}<10^{-4}\). The higher prime powers cos
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "bandwise clipping whole-window onset",
 "headline": "Two-copy clipping and nested band pooling with the actual inert history certify the independently audited strict whole-window bounds at exponents 68 and 69.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  2214
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "earliest sufficient onset",
   "value": "2^(2^68)"
  },
  {
   "name": "strict s=68 cap",
   "unit": "ppm",
   "value": "224.202340770387"
  },
  {
   "name": "second sufficient onset",
   "value": "2^(2^69)"
  },
  {
   "name": "strict s=69 cap",
   "unit": "ppm",
   "value": "224.202035273588"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Earliest audited whole-window onset shown in B09. The s=67 follow-ups do not close their budget. This classification is relative to the frozen batch.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/actual-window-s68-bandwise-signed-clipping/README.md",
   "quote": "is strictly below **224.202340770387 ppm**."
  },
  {
   "line": 5,
   "path": "analysis/actual-window-s68-bandwise-signed-clipping/README.md",
   "quote": "a conditional two-copy clipping bound on the literal history"
  },
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "after independent Wave 262 verification."
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "signed-clipping effective windows",
 "headline": "Signed clipping and nested band bounds yield two strict actual-window caps at double-exponential onsets 68 and 69, with outward-rounded exact payment checks.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2214
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "s68 strict ceiling",
   "unit": "ppm",
   "value": "224.202340770387"
  },
  {
   "name": "s69 strict ceiling",
   "unit": "ppm",
   "value": "224.202035273588"
  },
  {
   "name": "s68 payment ticks",
   "value": "755763977"
  },
  {
   "name": "s69 payment ticks",
   "value": "450267178"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Wave 262 independent review is named without an identified PR. The s=67 trial is diagnostic and does not clear the benchmark.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/actual-window-s68-bandwise-signed-clipping/README.md",
   "quote": "For every real X≥2^(2^68), the exceptional integer proportion in (X,2X] with denominator floor(2X)−floor(X) is strictly below **224.202340770387 ppm**. For every real X≥2^(2^69), the separate optimized"
  },
  {
   "line": 5,
   "path": "analysis/actual-window-s68-bandwise-signed-clipping/README.md",
   "quote": "This separate draft extends #2214's audited weighted AP and raw-square inputs. The main addition is a conditional two-copy clipping bound on the literal history, weighted"
  },
  {
   "line": 7,
   "path": "analysis/actual-window-s68-bandwise-signed-clipping/README.md",
   "quote": "The initial standalone transcript used a nested numerical square-root enclosure whose inner scale was too coarse. This release uses a direct fourth-root integer enclosure, still"
  }
 ]
}
```

## PR #2284: Prove a finite-group convolution interface and independent s=69 window bound
https://github.com/Samsen879/a303656/pull/2284 | head 2652960b5d2e | created 2026-12-01 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/web4-o1-convolution-joint-tail/README.md`

```text
# Fourth Web Pro round O1

All nine portable gates independently replayed, 224.202274000000 ppm for every true X≥2^(2^69) on a different proof route. The earliest existing window result remains s=68 (#2219).

Frozen main 21ca85cc4eb2058ea165ceedabeb60425532a54d. [Original Pro result and reproduction bundle](https://chatgpt.com/g/g-p-6a44ad9acd008191a2070bebdc60b616-malun-wen/c/6b0ecef2-5470-83e8-819d-cfc8e38f3281). Archive filename: `A303656_round4_research_package.zip`, SHA-256 `b515e30221eb09bdeebf78700b4a321ffaf2522840e417399af163a7dd525b99` (verified in a safe archive extraction). Wall-clock evidence is not independently verified net research time. See accompanying proof for exact quantifiers and scope of finite controls.
```

Claim-marker lines:
```text
analysis/web4-o1-convolution-joint-tail/README.md:3: All nine portable gates independently replayed, 224.202274000000 ppm for every true X≥2^(2^69) on a different proof route. The earliest existing window result remains s=68 (#2219).
analysis/web4-o1-convolution-joint-tail/A303656_round4_report_zh.md:20: =224.202274000000\ \mathrm{ppm}.\quad}                 \tag{T}
analysis/web4-o1-convolution-joint-tail/A303656_round4_report_zh.md:23: 这是充分起点 s=69；不声称最优，不声称每个整数都可表示，也不讨论正在由另一条路线审查的 s=68。相对于 #2214 的 s=70、224.202350191918 ppm，起点降低一个双指数层参数，比例界也严格减小。两套不同有理区间实现得到相同总付款向上取整 `688477655`，从而还证明更紧的分子 `224202273484065`；(T) 留出了额外余量。
analysis/web4-o1-convolution-joint-tail/A303656_round4_report_zh.md:412: 没有采用尚未证明的通用因子 1。作为可核验的保守对照，不使用 (5.5)、只用 (5.4) 的原门仍独立证明 s=69、224.202340000000 ppm。
analysis/web4-o1-convolution-joint-tail/A303656_round4_report_zh.md:566: - M. A. Bennett, G. Martin, K. O'Bryant, A. Rechnitzer, *Explicit bounds for primes in arithmetic progressions*，`https://arxiv.org/pdf/1802.00085`。使用 q=4 的显式 θ 界及 Corollary 1.7 的小起点版本。
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "finite-group convolution interface",
 "headline": "A finite-group two-axis convolution estimate controls incomplete periodic prefixes and supplies an independent physical whole-window bound from s=69.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  2214
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "convolution coefficient",
   "value": "3/2"
  },
  {
   "name": "onset",
   "value": "2^(2^69)"
  },
  {
   "name": "stated strict cap",
   "unit": "ppm",
   "value": "224.202274000000"
  },
  {
   "name": "tighter strict probability numerator",
   "value": "224202273484065"
  },
  {
   "name": "directed payment",
   "unit": "ticks",
   "value": "688477655"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The 3/2 interface is a substantive input of #2288, #2336 and #2342. The s=68 onset in #2219 is an earlier comparison only.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/web4-o1-convolution-joint-tail/README.md",
   "quote": "224.202274000000 ppm for every true X≥2^(2^69) on a different proof route."
  },
  {
   "line": 3,
   "path": "analysis/web4-o1-convolution-joint-tail/README.md",
   "quote": "All nine portable gates independently replayed"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "convolution finite-window threshold",
 "headline": "A finite-group convolution and joint-tail route independently proves a strict actual integer exception ceiling from the specified real s=69 onset.",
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
   "name": "sufficient onset",
   "value": "2^(2^69)"
  },
  {
   "name": "overall ceiling",
   "unit": "ppm",
   "value": "224.202274000000"
  },
  {
   "name": "exact payment ceiling",
   "value": "688477655"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The prior s=68 onset remains earlier; this separate argument improves on the historical s=70 bounds.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/web4-o1-convolution-joint-tail/README.md",
   "quote": "All nine portable gates independently replayed, 224.202274000000 ppm for every true X≥2^(2^69) on a different proof route. The earliest existing window result remains s=68 (#2219)."
  },
  {
   "line": 20,
   "path": "analysis/web4-o1-convolution-joint-tail/A303656_round4_report_zh.md",
   "quote": "=224.202274000000\\ \\mathrm{ppm}.\\quad}                 \\tag{T}"
  },
  {
   "line": 23,
   "path": "analysis/web4-o1-convolution-joint-tail/A303656_round4_report_zh.md",
   "quote": "这是充分起点 s=69；不声称最优，不声称每个整数都可表示，也不讨论正在由另一条路线审查的 s=68。相对于 #2214 的 s=70、224.202350191918 ppm，起点降低一个双指数层参数，比例界也严格减小。两套不同有理区间实现得到相同总付款向上取整 `688477655`，从而还证明更紧的分子 `224202273484065`；(T) 留出了额外余量。"
  }
 ]
}
```

## PR #2339: Certify two original D=13 seven-row integers at distinct middle phases
https://github.com/Samsen879/a303656/pull/2339 | head 541339a9b57c | created 2026-12-01 | disputed fields: status, claim_type | SPINE DISAGREEMENT

Main document: `analysis/r5-p6-original-d13-seven-two-middle-witnesses/README.md`

```text
# Two literal D=13 seven-row witnesses

With frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d` and the original #1912 contract, two distinct positive integers exist in the actual D=13 middle-plus family. This is an existence result, not a classification and not a proof of A303656.

Take B=3^92378, C=3^22610, A=(B−C)/2 and S=(B+C)/2. The actual integer axes satisfy a|A and d|S, with ternary valuation pairs (0,19486) and (22610,21179). For both, retain the original orientation z=3−2i, the two literal Gaussian representations of n=25+U², the two heads, the original ordinary height, all 49 exact valuation cells, and all 42 inert tests. The distinct positive U have tags 1694572635 and 337744603 modulo 2^32.

Run `python3 -I -B compact_origin_certificate.py` for the original compact factor reconstruction. Run `python3 -I -B verify_axes.py` for the separate root verifier: literal minus axes, independent Möbius reconstruction of the plus axes, integer evaluation of both representations, and verification at the exact square precision. Both were replayed offline. No finite search count or floating point is needed for the claim.

Source: [round 5 P6](https://chatgpt.com/g/g-p-6a44ad9acd008191a2070bebdc60b616-malun-wen/c/6b0eeb2c-51e0-83e8-b84c-f9300a0e6231). Original broader archive SHA-256: `31b1f2e6764dc36ea7f1b47557000b5b22001070ebc30e086d0c318c206afdc8`. This draft does not certify the broader archive's finite-slice completeness or other transfer statements.
```

**pass1**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "Literal seven-row middle-plus witnesses",
 "headline": "Two distinct native middle-plus integers realize all seven exact marked rows, both original representations, both heads and the complete inert checklist.",
 "claim_type": "FINITE",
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
   "name": "first U mod 2^32",
   "value": "1694572635"
  },
  {
   "name": "second U mod 2^32",
   "value": "337744603"
  },
  {
   "name": "exact valuation cells",
   "value": "49"
  },
  {
   "name": "inert conditions",
   "value": "42"
  }
 ],
 "verification": "INDEPENDENT_REPLAY",
 "verification_refs": [
  "#2416",
  "#2427"
 ],
 "confidence": "HIGH",
 "notes": "Full row count for the original #1912 chart on literal integer coordinates; a baseline used by subsequent fixed-axis and carry results.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r5-p6-original-d13-seven-two-middle-witnesses/README.md",
   "quote": "With frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d` and the original #1912 contract, two distinct positive integers exist in the actual D=13 middle-plus family. This is an existence"
  },
  {
   "line": 5,
   "path": "analysis/r5-p6-original-d13-seven-two-middle-witnesses/README.md",
   "quote": "The distinct positive U have tags 1694572635 and 337744603 modulo 2^32."
  },
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "Two actual integer witnesses for the #1912 D=13 family. Both representations, both heads, ordinary height, all 49 exact valuations and all 42 inert tests"
  }
 ]
}
```

**pass2**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "original seven-row integer witnesses",
 "headline": "Two distinct integers in the original D=13 family realize seven rows with literal Gaussian representations, ordinary height, and all specified valuation and inertness checks.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1912
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "first U tag modulo 2^32",
   "value": "1694572635"
  },
  {
   "name": "second U tag modulo 2^32",
   "value": "337744603"
  },
  {
   "name": "checked valuation cells",
   "value": "49"
  },
  {
   "name": "checked inert tests",
   "value": "42"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Exact explicit witnesses give a proved existence result, independent of a finite census. The broader archive and classification are outside this PR.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r5-p6-original-d13-seven-two-middle-witnesses/README.md",
   "quote": "two distinct positive integers exist in the actual D=13 middle-plus family. This is an existence result, not a classification and not a proof of A303656."
  },
  {
   "line": 5,
   "path": "analysis/r5-p6-original-d13-seven-two-middle-witnesses/README.md",
   "quote": "Take B=3^92378, C=3^22610, A=(B−C)/2 and S=(B+C)/2. The actual integer axes satisfy a|A and d|S, with ternary valuation pairs (0,19486) and (22610,21179). For both, retain the"
  },
  {
   "line": 7,
   "path": "analysis/r5-p6-original-d13-seven-two-middle-witnesses/README.md",
   "quote": "Run `python3 -I -B compact_origin_certificate.py` for the original compact factor reconstruction. Run `python3 -I -B verify_axes.py` for the separate root verifier: literal minus axes, independent"
  }
 ]
}
```

## PR #2341: Certify the critical-window obstruction to a Brun convolution minorant
https://github.com/Samsen879/a303656/pull/2341 | head 02375213fdf2 | created 2026-12-01 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/r5-p4-actual-brun-critical-window-obstruction/README.md`

```text
# Actual critical-window Brun progress and a same-quantifier obstruction

The literal phases remain 73 and 181 mod 216 and the fixed physical gap is 24. R5 P4 proves an every-window counterexample to using the normalized convolution power of the true finite Brun operator as a pointwise minorant. In each eligible physical window H=C X^(2/3), the determinant-24 seeds and CRT produce an actual paired sum-of-two-squares integer where the proposed normalized power is too large, for the stated v=X^β, 0<β<1/3 and contraction threshold. This refutes that proof method, not the Boolean counting conjecture.

The signed zero-frequency contribution with true endpoints is affordable for fixed 0<β<1/87. The difference of the two phases descends to a cuspidal four-orbit character sector. Neither observation removes the unresolved signed nonzero-frequency estimate required for the every-window Boolean H/log X claim. The independent C3 audit rederived the exact finite Brun contraction, seed/CRT, zero-frequency estimate and phase descent. Run `python3 -I -B verify_p4_minimal.py` for exact arithmetic controls, not an asymptotic proof by experiment.

Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`; original verified archive SHA-256 `4d99cf6dd0ed57737f671e7d5d2b49481ad8e88670fa70f51589c5db0d0e4bed` and [source chat](https://chatgpt.com/g/g-p-6a44ad9acd008191a2070bebdc60b616-malun-wen/c/6b0eeb0d-7c98-83e8-b475-2cb8c13f0a1a).
```

Claim-marker lines:
```text
analysis/r5-p4-actual-brun-critical-window-obstruction/README.md:1: # Actual critical-window Brun progress and a same-quantifier obstruction
analysis/r5-p4-actual-brun-critical-window-obstruction/README.md:3: The literal phases remain 73 and 181 mod 216 and the fixed physical gap is 24. R5 P4 proves an every-window counterexample to using the normalized convolution power of the true finite Brun operator as a pointwise minorant. In each eligible 
analysis/r5-p4-actual-brun-critical-window-obstruction/P4_round5_report.md:635: 仅用 Python 标准库，不导入项目或代理实现。它独立枚举四轨道矩阵并与平方坐标逐整数比较，验证实际负 Brun 权、卷积幂反控和 $X=10^6$ 的两原相位 Boolean 控制。它明确输出高频门槛 UNKNOWN。
analysis/r5-p4-actual-brun-critical-window-obstruction/P4_round5_report.md:662: **最终状态：已证的新归约、实际谱路线障碍和整数控制已交付；(A)、(B) 以及临界 $H/\log X$ Boolean 每窗口下界仍为 UNKNOWN。**
```

**pass1**
```json
{
 "route": "GAP24",
 "route_proposal": null,
 "subroute": "true Brun convolution minorant barrier",
 "headline": "In every eligible critical gap-24 window an actual two-square pair defeats the normalized true Brun convolution-power minorant under the stated contraction threshold.",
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
 "notes": "A load-bearing barrier for the attempted pointwise convolution minorant. The paid zero mode and cuspidal phase difference are separate advances.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r5-p4-actual-brun-critical-window-obstruction/README.md",
   "quote": "R5 P4 proves an every-window counterexample to using the normalized convolution power of the true finite Brun operator as a pointwise minorant."
  },
  {
   "line": 5,
   "path": "analysis/r5-p4-actual-brun-critical-window-obstruction/README.md",
   "quote": "The difference of the two phases descends to a cuspidal four-orbit character sector."
  }
 ]
}
```

**pass2**
```json
{
 "route": "GAP24",
 "route_proposal": null,
 "subroute": "critical-window Brun minorant obstruction",
 "headline": "Each eligible gap-24 critical window contains an actual paired sum of two squares refuting the proposed pointwise normalized Brun convolution minorant.",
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
   "name": "fixed gap",
   "value": "24"
  },
  {
   "name": "critical-window expression",
   "value": "H=C X^(2/3)"
  },
  {
   "name": "zero-mode exponent range",
   "value": "0<β<1/87"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Same-quantifier counterexample to a named proof strategy. C3 independently reviewed the report, while signed nonzero modes and the every-window Boolean order remain open.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r5-p4-actual-brun-critical-window-obstruction/README.md",
   "quote": "The literal phases remain 73 and 181 mod 216 and the fixed physical gap is 24. R5 P4 proves an every-window counterexample to using the"
  },
  {
   "line": 5,
   "path": "analysis/r5-p4-actual-brun-critical-window-obstruction/README.md",
   "quote": "The signed zero-frequency contribution with true endpoints is affordable for fixed 0<β<1/87. The difference of the two phases descends to a cuspidal four-orbit character sector."
  }
 ]
}
```

## PR #2349: Certify the literal H91 two-trace scalar contraction and depth
https://github.com/Samsen879/a303656/pull/2349 | head e0e5c24c3a21 | created 2026-12-01 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/r5-p5-native-two-trace-thickening/README.md`

```text
# Canonical two-trace scalar contraction at the true H91 origin

For each positive divisor m of the literal B=S/g, use the native lattice and reciprocal Dickson ring in the report. Let H_m=gcd(Z_(gm), W(Z_E)) and C_m=2000·5^[5 divides m]. The exact scalar contractions of the original three-trace ideal and canonical two-trace ideal are C_m H_m Z and C_m K_m Z respectively. Specifically, K_m=gcd(Z_(gm)^2,W(Z_E)^2,R_m), with the exact original-depth integer R_m of the proof, and H_m divides K_m, which divides H_m².

Thus H_m=1 is equivalent to four integer coefficients attaining the target C_m in the two-trace ring. The literal full B target is exactly 10000. No such full witness is provided; H_B is UNKNOWN. A small modular gcd is not a full Bézout identity. A separately identified surrogate with the same Pell base exhibits H=113 and K=113², so equal-depth thickening cannot be discarded.

The independent C5 audit rebuilt the original three-trace ideal, both-trace depths and the coefficient 8 in R_m; it also reproduced native full-B low residues, the modified 113 example and the protected nine positives, 47 negatives and e=73. Root ran the condensed native and three depth controls. Run `python3 -B canonical_gate_guard.py`, `python3 -B full_canonical_depth_guard.py`, and `python3 -B physical_thickening_control.py` to replay the exact finite controls; the universal theorem is in the proof.

Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. [R5 original P5](https://chatgpt.com
```

Claim-marker lines:
```text
analysis/r5-p5-native-two-trace-thickening/README.md:5: Thus H_m=1 is equivalent to four integer coefficients attaining the target C_m in the two-trace ring. The literal full B target is exactly 10000. No such full witness is provided; H_B is UNKNOWN. A small modular gcd is not a full Bézout ide
```

**pass1**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "canonical two-trace scalar contraction",
 "headline": "The native three-trace and canonical two-trace ideals have exact scalar contractions at every divisor, reducing the unit condition to a bounded-form coefficient identity.",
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
   "name": "full scalar target",
   "value": "10000"
  },
  {
   "name": "thickening control prime",
   "value": "113"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The exact criterion underlies later native lattice certificates. H_B remains unknown here; the surrogate shows doubled depth can be real.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r5-p5-native-two-trace-thickening/README.md",
   "quote": "For each positive divisor m of the literal B=S/g, use the native lattice and reciprocal Dickson ring in the report. Let H_m=gcd(Z_(gm), W(Z_E)) and C_m=2000·5^[5"
  },
  {
   "line": 5,
   "path": "analysis/r5-p5-native-two-trace-thickening/README.md",
   "quote": "Thus H_m=1 is equivalent to four integer coefficients attaining the target C_m in the two-trace ring. The literal full B target is exactly 10000. No"
  }
 ]
}
```

**pass2**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "native two-trace contraction",
 "headline": "Exact ideal contraction reduces the native true-origin H91 problem to a four-coefficient two-trace certificate with full target 10000.",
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
   "name": "full target",
   "value": "10000"
  },
  {
   "name": "surrogate thickness example",
   "value": "H=113 and K=113²"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The universal contraction and equivalence are proved. The full B gcd or witness remains unknown and modular residues do not decide it.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r5-p5-native-two-trace-thickening/README.md",
   "quote": "The exact scalar contractions of the original three-trace ideal and canonical two-trace ideal are C_m H_m Z and C_m K_m Z respectively. Specifically, K_m=gcd(Z_(gm)^2,W(Z_E)^2,R_m), with"
  },
  {
   "line": 5,
   "path": "analysis/r5-p5-native-two-trace-thickening/README.md",
   "quote": "Thus H_m=1 is equivalent to four integer coefficients attaining the target C_m in the two-trace ring. The literal full B target is exactly 10000. No"
  },
  {
   "line": 7,
   "path": "analysis/r5-p5-native-two-trace-thickening/README.md",
   "quote": "The independent C5 audit rebuilt the original three-trace ideal, both-trace depths and the coefficient 8 in R_m; it also reproduced native full-B low residues, the"
  }
 ]
}
```

## PR #2401: A303656: independently verified tighter s64 and s65 Web Pro caps
https://github.com/Samsen879/a303656/pull/2401 | head 68329d678204 | created 2026-12-01 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/r6_webq1_tighter_s64_s65_whole_window/README.md`

```text
# A303656 independent audit, Wave 291

The three Web Pro Q1 whole-window bounds pass as separate results. All are strict, apply to every real \(X\) from the stated onset, and use the original integer count \(\lfloor2X\rfloor-\lfloor X\rfloor\).

| Q1 route | Half-line onset | Exact payment ticks | Strict cap, ppm |
|---|---:|---:|---:|
| Conservative | \(2^{2^{65}}\) | 688,923,188 | 224.202273929598 |
| Enhanced signed and diagonal | \(2^{2^{65}}\) | 527,435,287 | 224.202112441697 |
| Enhanced with Fourier endpoints | \(2^{2^{64}}\) | 746,693,290 | 224.202331699700 |

The enhanced \(s=65\) row improves the existing #2384 cap at \(s=65\). The enhanced \(s=64\) row improves the Sol \(s=64\) cap on its own half-line. Wave 290’s \(s=63\) bound, 224.203038063908 ppm, remains an earlier independently checked onset at the indicated looser cap. The tighter Q1 caps are not transferred to \(s=63\). [Priority scope](indices/scope.json)

The received archive has SHA-256 c43e6c4451055a4295dde1adcd0738eeff4ccc2240a75573fe06483ed852e4ee. All 110 manifest files authenticated and all 27 final checks passed in an isolated extraction. Exact replay keeps the inherited low-history enumeration and weighted shifted-window inputs pinned. It regenerates the claimed continuation and invoice components without treating the historical physical address and cube counts as newly enumerated. [Final replay](receipts/package-final.raw.txt) · [Independent local checks](receipts/independent.txt)

## Conservativ
```

Claim-marker lines:
```text
analysis/r6_webq1_tighter_s64_s65_whole_window/README.md:5: | Q1 route | Half-line onset | Exact payment ticks | Strict cap, ppm |
analysis/r6_webq1_tighter_s64_s65_whole_window/README.md:11: The enhanced \(s=65\) row improves the existing #2384 cap at \(s=65\). The enhanced \(s=64\) row improves the Sol \(s=64\) cap on its own half-line. Wave 290’s \(s=63\) bound, 224.203038063908 ppm, remains an earlier independently checked o
analysis/r6_webq1_tighter_s64_s65_whole_window/README.md:43: ## Scope of the cofactor obstruction
analysis/r6_webq1_tighter_s64_s65_whole_window/producer/A303656_Q1_R6_report_zh.md:26: =224.202273929598\ {\rm ppm}.}\tag{W65}
analysis/r6_webq1_tighter_s64_s65_whole_window/producer/A303656_Q1_R6_report_zh.md:37: | 每个实数 \(X\ge2^{2^{65}}\) | \(224202112441697/10^{18}=224.202112441697\) ppm |
analysis/r6_webq1_tighter_s64_s65_whole_window/producer/A303656_Q1_R6_report_zh.md:38: | 每个实数 \(X\ge2^{2^{64}}\) | \(224202331699700/10^{18}=224.202331699700\) ppm |
analysis/r6_webq1_tighter_s64_s65_whole_window/producer/PROVENANCE.md:42: The user's latest verification status for #2336 supersedes the older
analysis/r6_webq1_tighter_s64_s65_whole_window/producer/PROVENANCE.md:45: The final s64 cap improves that number by12784909 units of10^-18 and has
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "Q1 signed and Fourier window bridge",
 "headline": "Independent audit and exact archive replay certify two stronger physical window caps and a reusable literal posterior moment for later transfers.",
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
   "name": "strict enhanced s=65 cap",
   "unit": "ppm",
   "value": "224.202112441697"
  },
  {
   "name": "strict enhanced s=64 cap",
   "unit": "ppm",
   "value": "224.202331699700"
  },
  {
   "name": "strict conservative s=65 cap",
   "unit": "ppm",
   "value": "224.202273929598"
  },
  {
   "name": "archive gates",
   "value": "27"
  }
 ],
 "verification": "INDEPENDENT_REPLAY",
 "verification_refs": [
  "#787 Wave 291 independent exact archive and whole-window replay"
 ],
 "confidence": "HIGH",
 "notes": "Wave 291 audits the signed, diagonal and Fourier improvements and supplies the literal K42 input consumed by later transfers. Old physical address and histogram enumerations remain pinned.",
 "evidence": [
  {
   "line": 8,
   "path": "analysis/r6_webq1_tighter_s64_s65_whole_window/README.md",
   "quote": "224.202112441697"
  },
  {
   "line": 9,
   "path": "analysis/r6_webq1_tighter_s64_s65_whole_window/README.md",
   "quote": "224.202331699700"
  },
  {
   "line": 13,
   "path": "analysis/r6_webq1_tighter_s64_s65_whole_window/README.md",
   "quote": "all 27 final checks passed in an isolated extraction."
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "effective whole-window Q1",
 "headline": "The enclosed Q1 proof delivers stricter true-window caps at distinct s64 and s65 onsets with signed, diagonal and Fourier endpoint payments.",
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
   "name": "s64 onset",
   "value": "2^{2^{64}}"
  },
  {
   "name": "s64 strict cap",
   "unit": "ppm",
   "value": "224.202331699700"
  },
  {
   "name": "s65 onset",
   "value": "2^{2^{65}}"
  },
  {
   "name": "s65 enhanced strict cap",
   "unit": "ppm",
   "value": "224.202112441697"
  },
  {
   "name": "s65 conservative strict cap",
   "unit": "ppm",
   "value": "224.202273929598"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The PR carries the new producer proof and its audit, rather than a stand-alone referee note. It explicitly improves #2384 at s=65, with no implication for s=63.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r6_webq1_tighter_s64_s65_whole_window/README.md",
   "quote": "The three Web Pro Q1 whole-window bounds pass as separate results. All are strict, apply to every real \\(X\\) from the stated onset, and use"
  },
  {
   "line": 8,
   "path": "analysis/r6_webq1_tighter_s64_s65_whole_window/README.md",
   "quote": "| Enhanced signed and diagonal | \\(2^{2^{65}}\\) | 527,435,287 | 224.202112441697 |"
  },
  {
   "line": 9,
   "path": "analysis/r6_webq1_tighter_s64_s65_whole_window/README.md",
   "quote": "| Enhanced with Fourier endpoints | \\(2^{2^{64}}\\) | 746,693,290 | 224.202331699700 |"
  },
  {
   "line": 11,
   "path": "analysis/r6_webq1_tighter_s64_s65_whole_window/README.md",
   "quote": "The enhanced \\(s=65\\) row improves the existing #2384 cap at \\(s=65\\). The enhanced \\(s=64\\) row improves the Sol \\(s=64\\) cap on its own half-line. Wave"
  }
 ]
}
```

## PR #2487: A303656: extend the marked deep-power tail and certify whole-window onset L=1
https://github.com/Samsen879/a303656/pull/2487 | head 714e8cba2162 | created 2026-12-02 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/whole-window-deep-power-onset-1/README.md`

```text
# Effective whole-window onset L=1 with the complete marked deep-power tail

**The \(3^{31}\) barrier is removed.** The marked deep-power theorem holds for every \(Z\ge1\) with its original constants. It also admits a bound in terms of the actual retained depth at each prime. With that extension, the full physical replay passes at **\(L=1\)**. Using the frozen physical inputs, for every real \(X\ge 2^{2^{50}}\) the exception density on \((X,2X]\), with denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\), is strictly below:

| Moment input | Cap |
|---|---:|
| Safe \(K_{42}<2/3\) | **224.617400530436 ppm** |
| Physical \(K_{42}<277/1000\) | **224.602960745765 ppm** |

These are earlier-onset bounds with looser caps than the \(L=2\) bounds. The replay retains the full \(Q\) and \(Q_I\).

### A depth-dependent bound for the complete mixed tail

Let \(\mathcal P=\{p:7\le p\le35801,\ p\equiv3\bmod4,\ p\text{ prime}\}\). At each marked prime choose any retained depth \(e_p\ge0\) and write \(N_p=e_p+1\). Use the original marked multiplicity \(\sum_p\mathbf1_{v_p(d)\ge N_p}\), the original Gaussian weights \(1,0,4\), and the original raw-correlation weights \(4,0,24\) divided by \(\pi^2\).

For \(p\in\mathcal P\), put \(k_p=\operatorname{ord}_p3\), \(b_p=v_p(3^{k_p}-1)\), and \(u_p=p^{b_p}/k_p\). Use \(u_2=4\). With \(r=p^{-2}\), define
\[
 D_p(N)=u_p r^N
 \left[
 \frac{(6/5)N\log p+8/5}{1-r}
 +\frac{(6/5)\log p\,r}{(1-r)^2}
 \right],
 \qquad D_3(N)=\frac{1107}{400}\,3^{-2N}.
\]
If \(G
```

Claim-marker lines:
```text
analysis/whole-window-deep-power-onset-1/README.md:7: | Safe \(K_{42}<2/3\) | **224.617400530436 ppm** |
analysis/whole-window-deep-power-onset-1/README.md:8: | Physical \(K_{42}<277/1000\) | **224.602960745765 ppm** |
analysis/whole-window-deep-power-onset-1/README.md:74: This is an effective density bound, not a pointwise resolution. The previous later-onset bounds remain tighter. The old L=1 obstruction uses the old domain restriction and does not apply to this tail formula.
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "complete marked deep-power tail",
 "headline": "A depth-dependent prime-power bound extends the complete marked tail down to all cutoffs and certifies the original physical window from L=1.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  2401,
  2485
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "onset parameter",
   "value": "L=1"
  },
  {
   "name": "safe cap",
   "unit": "ppm",
   "value": "224.617400530436"
  },
  {
   "name": "physical cap",
   "unit": "ppm",
   "value": "224.602960745765"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Removing the cutoff restriction and using actual retained depths supplies the marked tail for lower-onset work; the cap itself is looser than L=2.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/whole-window-deep-power-onset-1/README.md",
   "quote": "The marked deep-power theorem holds for every \\(Z\\ge1\\) with its original constants."
  },
  {
   "line": 3,
   "path": "analysis/whole-window-deep-power-onset-1/README.md",
   "quote": "for every real \\(X\\ge 2^{2^{50}}\\)"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "effective onset and marked tail",
 "headline": "A marked prime-power tail valid for every positive cutoff gives a strict whole-window bound from the earlier L=1 onset using the full physical inputs.",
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
   "name": "onset",
   "value": "2^{2^{50}}"
  },
  {
   "name": "safe cap",
   "unit": "ppm",
   "value": "224.617400530436"
  },
  {
   "name": "physical-moment cap",
   "unit": "ppm",
   "value": "224.602960745765"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The bound has an earlier onset and looser constants than #2485, so those results do not dominate one another. The marked tail applies to every Z>=1.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/whole-window-deep-power-onset-1/README.md",
   "quote": "The marked deep-power theorem holds for every \\(Z\\ge1\\) with its original constants. It also admits a bound in terms of the actual retained depth at"
  },
  {
   "line": 7,
   "path": "analysis/whole-window-deep-power-onset-1/README.md",
   "quote": "| Safe \\(K_{42}<2/3\\) | **224.617400530436 ppm** |"
  },
  {
   "line": 8,
   "path": "analysis/whole-window-deep-power-onset-1/README.md",
   "quote": "| Physical \\(K_{42}<277/1000\\) | **224.602960745765 ppm** |"
  }
 ]
}
```

## PR #2529: A303656: certify sharp coefficient one for all two-level periodic prefixes
https://github.com/Samsen879/a303656/pull/2529 | head 3954415a46f0 | created 2026-12-02 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/whole-window-L20-uniform-factor-one/ONE_THEOREM.md`

```text
# Coefficient one for two-level periodic-prefix convolutions

This general finite-additive-group theorem, sharp already in the native finite test, is used solely in two circular-prefix terms of the original whole-window proof. It does not absorb transient payments and gives no pointwise claim. Antecedent #2526 exact head 9c6256023abadb4b874075004bc69ee6884b20ba.

**系数 \(1\) 可以覆盖所有真实循环前缀，包括一轴或两轴已经走完整圈的情形。** 证明适用于任意有限加法群上的两值前缀律。将它代入冻结整窗证明后，同一起点 \(X\ge2^{2^{30}}\) 的物理矩候选上界降到 **\(13.5020091662540089\%\)**，比 \(9/8\) 版低约 **0.700555 个百分点**。两套标尺已完整重放，系数和数值以所附复验为准。

| 付款或上界分子 | 原 \(9/8\) | 系数 \(1\) |
|---|---:|---:|
| 光滑遗漏主行 | `83029278338860035` | `81861333272489094` |
| 保留导子前缀平方 | `52543370829943592` | `46705769302484277` |
| 安全矩整窗分子 | `142057755979009377` | `135052209385179120` |
| 物理矩整窗分子 | `142025638256370346` | **`135020091662540089`** |

各数均以 \(10^{18}\) 为刻度。完整 \(Q,Q_I\)、AP 余量、signed 终段、全尾付款和低段扫描沿用冻结输入。每个标签仍按原重数保留两端 \(X-\sigma,2X-\sigma\)，实际分母仍为 \(\lfloor2X\rfloor-\lfloor X\rfloor\)。

### 首圈旧断点的修补

在旧式 (1) 的 \(r=n/m\) 处，把最后的最小值用 \(r\) 上包后，差值其实是
\[
(n-r)A,\qquad A=1/n-2+mn .
\]
对称取 \(m\ge n\)。若 \(A\ge0\)，该上包已经足够。若 \(A<0\)，则 \(1/2<n\le m\)。改用最后一个最小值的线性上包 \(r(1-m)+(1-n)\)，差值乘 \(m\) 后至多为
\[
-\big[(1-2m)(1-2n)+mn(m+n-3mn)\big].
\]
括号关于 \(m\) 凹，在 \(m=1/2,1\) 的值分别为 \(n(1-n)/4\) 和 \((1-n)(2n-1)\)，均非负。根线程给的例子中，粗上包为 \(42/125\)，保留实际最小值后为 \(21/125<1/3\)。

其余断点也通过正确差值核对。在 \(m+n\le1,\ r=1\) 可取 \(n\le m\)，故 \(n\le1/2\)，使用 \((n-r)A\le0\)。在 \(r=(1-n)/m\)，若 \(n\le1/2\) 同理；若 \(n>1/2\)，第一个最小值取 \(r
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "sharp two-level prefix convolution",
 "headline": "Matching capacities, a finite Bernstein certificate and convex reduction give sharp coefficient one for two-level periodic prefixes in every finite additive group.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  2526
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "sharp coefficient",
   "value": "1"
  },
  {
   "name": "Bernstein cells",
   "value": "16"
  },
  {
   "name": "checked coefficients",
   "value": "1,652"
  },
  {
   "name": "safe cap",
   "unit": "%",
   "value": "13.5052209385179120"
  },
  {
   "name": "physical cap",
   "unit": "%",
   "value": "13.5020091662540089"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The Bernstein enumeration certifies an ingredient of a theorem over all two-level laws. Transients are separate; the theorem is carried into #2535, #2540 and #2545.",
 "evidence": [
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "a complete 16-cell Bernstein check (1,652 coefficients), and convex radial reduction."
  },
  {
   "line": 3,
   "path": "analysis/whole-window-L20-uniform-factor-one/ONE_THEOREM.md",
   "quote": "This general finite-additive-group theorem, sharp already in the native finite test,"
  },
  {
   "line": 12,
   "path": "analysis/whole-window-L20-uniform-factor-one/ONE_THEOREM.md",
   "quote": "135020091662540089"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "sharp circular-prefix coefficient",
 "headline": "A sharp coefficient-one convolution inequality for two-level prefixes on finite additive groups improves two explicit payments in the existing whole-window certification.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2526
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "coefficient",
   "value": "1"
  },
  {
   "name": "Bernstein coefficients",
   "value": "1,652"
  },
  {
   "name": "safe whole-window numerator",
   "value": "135052209385179120"
  },
  {
   "name": "physical whole-window numerator",
   "value": "135020091662540089"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The complete Bernstein check supports a general mathematical inequality. The window application reuses the older onset and remaining payments.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/whole-window-L20-uniform-factor-one/ONE_THEOREM.md",
   "quote": "**系数 \\(1\\) 可以覆盖所有真实循环前缀，包括一轴或两轴已经走完整圈的情形。** 证明适用于任意有限加法群上的两值前缀律。将它代入冻结整窗证明后，同一起点 \\(X\\ge2^{2^{30}}\\) 的物理矩候选上界降到 **\\(13.5020091662540089\\%\\)**，比 \\(9/8\\) 版低约 **0.700555 个百分点**。两套标尺已完整重放，系数和数值以所附复验为准。"
  },
  {
   "line": 7,
   "path": "analysis/whole-window-L20-uniform-factor-one/ONE_THEOREM.md",
   "quote": "| 付款或上界分子 | 原 \\(9/8\\) | 系数 \\(1\\) |"
  },
  {
   "line": 12,
   "path": "analysis/whole-window-L20-uniform-factor-one/ONE_THEOREM.md",
   "quote": "| 物理矩整窗分子 | `142025638256370346` | **`135020091662540089`** |"
  },
  {
   "line": 57,
   "path": "analysis/whole-window-L20-uniform-factor-one/ONE_THEOREM.md",
   "quote": "这是 \\(r\\) 的分段线性式。除 \\(0,+\\infty\\) 外，断点只有 \\(v,n/m\\)，以及 \\(v\\le m\\) 时的 \\(v/m,n/d\\)，或 \\(v\\ge m\\) 时的 \\(1\\)。在相应参数区间代入正确分支，得到下方驱动中的 16 行。每行乘正因子 \\(mnd(1+m)^4\\)，再把三个参数区间映射到单位立方，得到多项式。驱动精确核查了 **1,652 个 Bernstein 系数**，全部非负。此处是有限代数证书，不是对连续参数取样。"
  }
 ]
}
```

## PR #2556: A303656: actual maximum-order layers expose deterministic lcm gaps
https://github.com/Samsen879/a303656/pull/2556 | head cf7ba210a0b9 | created 2026-12-02 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/whole-window-L20-actual-lcm-gaps/ORDER_GAP_THEOREM.md`

```text
# Actual lcm gaps improve the finite early-window order payment

The cutoff on the actual maximum axial order imposes the joint-order intervals; this excludes the unrealistic perfect comonotone coupling without using any independence model. Both original integer scalers, both physical endpoints, and the true original denominator were independently verified. Only the same omitted nonzero shift payment is changed. Exact antecedent #2550 head a504a6f23a88e01c62ad47e672f1009bacb872a4.

固定 \(X_0=2^{2^{30}}\)，保留实际 \(m=\max(a,b)\) 后，联合阶的整除约束严格排除了上一轮的一部分最坏同向重排。两套整窗标尺的严格复跑均通过。新的物理矩上界为 **\(9.8421962104715835\%\)**，较上一轮低 **\(0.0293628939477127\) 个百分点**。

| 账项 | 上一轮 | 本轮 |
|---|---:|---:|
| 完整遗漏尾的非零位移项，\(10^{-24}\) 刻度 | 673005679032534044 | **668428397122488758** |
| 完整遗漏尾付款，\(10^{-24}\) 刻度 | 705083970703979172 | **700506688793933886** |
| 高导子整窗付款，\(10^{-18}\) 刻度 | 52820878593286794 | **52527249653809667** |
| 安全矩整窗上界分子，分母 \(10^{18}\) | 98747708766831993 | **98454079827354866** |
| 物理矩整窗上界分子，分母 \(10^{18}\) | 98715591044192962 | **98421962104715835** |

结论沿用冻结三容量证书，覆盖每个实数 \(X\ge X_0\)。完整 \(Q,Q_I\)、每个带原重数标签的实际端点 \(X-\sigma,2X-\sigma\)、整数分母 \(\lfloor2X\rfloor-\lfloor X\rfloor\)、signed 尾及原余因子和高幂的覆盖全部保留。数值变化只来自同一个非零位移项。 See original three-capacity proof #2550.

### 按真实最大轴阶分层

对未保留素数，设 \(a=\operatorname{ord}_p3,\ b=\operatorname{ord}_p5,\ m=\max(a,b),\ h=[a,b]\)，并记 \(H=27225\)。原余因子核满足
\[
\frac{\log a+3}{(mh)^{2/3}}\le G(m)h^{-2/3},
\qquad G(s)=\frac{\log s+3}{s^{2/3}}.
\]
\(G\) 在此域递减。用 \(G(m)=
```

Claim-marker lines:
```text
analysis/whole-window-L20-actual-lcm-gaps/ORDER_GAP_THEOREM.md:1: # Actual lcm gaps improve the finite early-window order payment
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "maximum-order joint-clock gaps",
 "headline": "Divisibility gaps in true joint-order bands rule out a worst-case coupling and lower the full early-window tail at the existing real onset.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  2550
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "safe cap",
   "unit": "%",
   "value": "9.8454079827354866"
  },
  {
   "name": "physical cap",
   "unit": "%",
   "value": "9.8421962104715835"
  },
  {
   "name": "omitted tail at 10^-24",
   "value": "700506688793933886"
  },
  {
   "name": "omitted nonzero shift at 10^-24",
   "value": "668428397122488758"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "This is the tightest stated cap in B10 for the fixed onset. The improvement is in the inherited #2550 nonzero shift payment, and prime controls check two admissible layers.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/whole-window-L20-actual-lcm-gaps/ORDER_GAP_THEOREM.md",
   "quote": "The cutoff on the actual maximum axial order imposes the joint-order intervals;"
  },
  {
   "line": 5,
   "path": "analysis/whole-window-L20-actual-lcm-gaps/ORDER_GAP_THEOREM.md",
   "quote": "9.8421962104715835"
  },
  {
   "line": 13,
   "path": "analysis/whole-window-L20-actual-lcm-gaps/ORDER_GAP_THEOREM.md",
   "quote": "98421962104715835"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "actual lcm gaps at early-window onset",
 "headline": "Deterministic joint order intervals from the true maximum axial order sharpen both exact exception caps on the original early real-window range.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2550
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "safe cap numerator at 10^-18",
   "value": "98454079827354866"
  },
  {
   "name": "physical cap numerator at 10^-18",
   "value": "98421962104715835"
  },
  {
   "name": "common onset",
   "value": "2^{2^{30}}"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "This refinement keeps #2550’s three-capacity proof and literal endpoint normalization. The joint order bands require no independence model.",
 "evidence": [
  {
   "line": 12,
   "path": "analysis/whole-window-L20-actual-lcm-gaps/ORDER_GAP_THEOREM.md",
   "quote": "| 安全矩整窗上界分子，分母 \\(10^{18}\\) | 98747708766831993 | **98454079827354866** |"
  },
  {
   "line": 13,
   "path": "analysis/whole-window-L20-actual-lcm-gaps/ORDER_GAP_THEOREM.md",
   "quote": "| 物理矩整窗上界分子，分母 \\(10^{18}\\) | 98715591044192962 | **98421962104715835** |"
  },
  {
   "line": 26,
   "path": "analysis/whole-window-L20-actual-lcm-gaps/ORDER_GAP_THEOREM.md",
   "quote": "h\\in\\bigcup_{j\\ge1}[jH,jM]."
  }
 ]
}
```

## PR #2560: Use a weighted hexagon to lower the exact L20 safe cap below 8.760%
https://github.com/Samsen879/a303656/pull/2560 | head f325c17cc9fb | created 2026-12-02 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/l20-weighted-hexagon-joint-order/WEIGHTED_HEXAGON.md`

```text
# Weighted hexagon capacity for the joint order of two integers

The **$1.967$ Jensen bound** passes both frozen replays. It gives a physical-moment whole-window ceiling of **$8.8580348295401756\%$**. A separate weighted-hexagon argument gives a stronger common-order coefficient of **$1.818$**. Its two frozen replays also pass, giving a physical-moment ceiling of **$8.7562214522717250\%$**.

| Exact payment or numerator | $1.967$ Jensen | $1.818$ hexagon |
|---|---:|---:|
| Nonzero-displacement bound before the maximum-order credit, $10^{-24}$ units | 519331355844550462 | 503610246420658671 |
| Maximum-order credit, rounded down | 2946847237837954 | 2783566399380387 |
| Net nonzero-displacement payment | 516384508606712508 | 500826680021278284 |
| Complete omitted-tail payment | 548462800278157636 | 532904971692723412 |
| Safe whole-window numerator, denominator $10^{18}$ | 88612466018040787 | **87594332245356281** |
| Physical whole-window numerator, denominator $10^{18}$ | 88580348295401756 | **87562214522717250** |

Both bounds apply to every real $X\ge 2^{2^{30}}$. They preserve the original head, full $Q,Q_I$, both endpoints $X-\sigma,2X-\sigma$ with the original label multiplicities, and the actual integer denominator $\lfloor2X\rfloor-\lfloor X\rfloor$. The signed tail, all mixed cofactors and high powers, and the other three complete-tail payments remain covered by the frozen certificate.

### Jensen and rectangle rounding

For multiplicatively independent integers $u
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "L20 weighted hexagon order capacity",
 "headline": "A weighted-hexagon capacity bound improves the joint-order coefficient to 1.818 and certifies smaller safe and physical L20 whole-window ceilings at the frozen onset.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  2556,
  2558
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "Jensen coefficient",
   "value": "1.967"
  },
  {
   "name": "weighted hexagon coefficient",
   "value": "1.818"
  },
  {
   "name": "safe numerator",
   "unit": "1/10^18",
   "value": "87594332245356281"
  },
  {
   "name": "physical numerator",
   "unit": "1/10^18",
   "value": "87562214522717250"
  },
  {
   "name": "onset",
   "value": "2^{2^{30}}"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Best comparable safe and physical L20 caps in B05. #2749 reuses the weighted-hexagon lemma, which is independently valuable. The pinned prior driver and workspace layout supply the inherited window interface.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/l20-weighted-hexagon-joint-order/WEIGHTED_HEXAGON.md",
   "quote": "a stronger common-order coefficient"
  },
  {
   "line": 11,
   "path": "analysis/l20-weighted-hexagon-joint-order/WEIGHTED_HEXAGON.md",
   "quote": "87594332245356281"
  },
  {
   "line": 14,
   "path": "analysis/l20-weighted-hexagon-joint-order/WEIGHTED_HEXAGON.md",
   "quote": "Both bounds apply to every real"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "joint-order hexagon and early cap",
 "headline": "A weighted logarithmic hexagon gives a sharper joint-order capacity coefficient and lowers both true whole-window caps at the frozen L20 onset.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2556,
  2558
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "joint-order coefficient",
   "value": "1.818"
  },
  {
   "name": "Jensen baseline coefficient",
   "value": "1.967"
  },
  {
   "name": "safe cap",
   "value": "8.7594332245356281%"
  },
  {
   "name": "physical cap",
   "value": "8.7562214522717250%"
  },
  {
   "name": "onset",
   "value": "2^(2^30)"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "This proves both a reusable capacity estimate and effective bounds with literal endpoints. Earlier smaller onsets and later tighter constants are separate comparisons.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/l20-weighted-hexagon-joint-order/WEIGHTED_HEXAGON.md",
   "quote": "A separate weighted-hexagon argument gives a stronger common-order coefficient of **$1.818$**. Its two frozen replays also pass, giving a physical-moment ceiling of **$8.7562214522717250\\%$**."
  },
  {
   "line": 63,
   "path": "analysis/l20-weighted-hexagon-joint-order/WEIGHTED_HEXAGON.md",
   "quote": "Use exact frozen maximum-order driver from [#2556](https://github.com/Samsen879/a303656/pull/2556), head `cf7ba210a0b9397fb3a311e0e6f4c9e3b0d9b95c`. The same byte-pinned upstream directories and drivers as the [#2558 replay](https://github.com/Samsen879/a303656/pull/2558) are required. With all replicated"
  }
 ]
}
```

## PR #2605: Exclude the full marked H91 progression for every rational offset
https://github.com/Samsen879/a303656/pull/2605 | head 9424aa427fd1 | created 2026-12-02 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/h91-complete-marked-progression-moving-offset/PROOF.md`

```text
# Moving-offset square equivalence and exact full progression exclusion in H91

Extends #2602. The obstruction applies to the entire indicated t progression, not to the other H91 branches.

**The entire original $j=100,\ n=35100037+Lt$ progression is excluded, even if $w$ may vary over $\mathbb Q$.** This includes the true $D$ fibre and the exact $k=T$ fixture. The obstruction is $v_{11}(V)=1$ throughout the progression. The previous density bounds still count passes of their specified gates. The isolated rational $w_1$ question outside this progression remains open.

### A global criterion for the moving offset

For a primitive integer pair $(a,b)$ with $d=a^2-250b^2>0$, put
$
H=100b^2+18d,\qquad V=100b^4+36db^2+5d^2,\qquad u=ab+wd.
$
The original identity is
$
(11u+H)^2-11F_w(a,b)=100V=H^2+176d^2.
$
**Some rational $w$ gives a rational ordinate if and only if $V$ is a sum of two integer squares.** On the oriented family $d=31^{2j}$, $a\equiv8b\pmod{31}$, this is also equivalent to the existence of an **integer** offset with $F_w(a,b)$ an integer square.

For necessity, the two norm identities force even valuation at every prime $p\equiv3\pmod4$ other than $11$. At $11$, $H=18a^2-4400b^2$, so $11\mid V$ exactly when $11\mid a$. Primitivity then makes $d$ a unit, and the identity forces $v_{11}(V)=1$. If $u$ is $11$-adically integral, $F_w\equiv-16d^2\pmod{11}$ is a nonsquare unit. If $v_{11}(u)<0$, the term $11u^2$ has strictly smallest valuation, which is odd.

For sufficie
```

Claim-marker lines:
```text
analysis/h91-complete-marked-progression-moving-offset/PROOF.md:3: Extends #2602. The obstruction applies to the entire indicated t progression, not to the other H91 branches.
analysis/h91-complete-marked-progression-moving-offset/PROOF.md:5: **The entire original $j=100,\ n=35100037+Lt$ progression is excluded, even if $w$ may vary over $\mathbb Q$.** This includes the true $D$ fibre and the exact $k=T$ fixture. The obstruction is $v_{11}(V)=1$ throughout the progression. The p
```

**pass1**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "moving-offset norm criterion and progression veto",
 "headline": "A rational moving offset exists exactly when an offset-independent positive integer is a sum of two squares, and valuation one at 11 excludes the entire marked progression.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  2602
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "excluded progression index",
   "value": "j=100"
  },
  {
   "name": "base progression address",
   "value": "35100037"
  },
  {
   "name": "obstruction",
   "value": "v_{11}(V)=1"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The exact moving-offset equivalence is reused by #2610 and later gates. The progression veto is independent of every rational offset, while other branches remain open.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/h91-complete-marked-progression-moving-offset/PROOF.md",
   "quote": "**The entire original $j=100,\\ n=35100037+Lt$ progression is excluded, even if $w$ may vary over $\\mathbb Q$.** This includes the true $D$ fibre and the exact"
  },
  {
   "line": 17,
   "path": "analysis/h91-complete-marked-progression-moving-offset/PROOF.md",
   "quote": "**Some rational $w$ gives a rational ordinate if and only if $V$ is a sum of two integer squares.** On the oriented family $d=31^{2j}$, $a\\equiv8b\\pmod{31}$,"
  },
  {
   "line": 29,
   "path": "analysis/h91-complete-marked-progression-moving-offset/PROOF.md",
   "quote": "v_{11}(V)=1\\quad\\Longleftrightarrow\\quad j-n\\equiv3\\pmod6."
  }
 ]
}
```

**pass2**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "marked H91 arbitrary moving offsets",
 "headline": "An offset-independent norm criterion and the exact Pell period exclude the entire indicated j=100 progression even when the moving offset is rational.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2602
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "progression seed",
   "value": "35100037"
  },
  {
   "name": "fixed case",
   "value": "j=100"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "This is a no-go for the marked construction on its full named progression. Other H91 branches are outside the result.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/h91-complete-marked-progression-moving-offset/PROOF.md",
   "quote": "the entire indicated t progression"
  },
  {
   "line": 5,
   "path": "analysis/h91-complete-marked-progression-moving-offset/PROOF.md",
   "quote": "even if $w$ may vary over $\\mathbb Q$."
  }
 ]
}
```

