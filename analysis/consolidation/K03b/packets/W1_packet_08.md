# Adjudication packet 08 (25 disputes)

## PR #1748: Prove the sharp unmasked tail threshold and exact mixed native moments
https://github.com/Samsen879/a303656/pull/1748 | head 5cf7e896c21e | created 2026-12-01 | disputed fields: route

Main document: `analysis/analysis/native-sharp-tail-threshold-and-mixed-moments/README.md`

```text
对完整 \(3^c+5^d\) 标签族，得到了一个**尖锐的单素数未中心化二阶阈值**，以及不同素数尾误差的**真实混合矩公式**。前者不需要挑选重复类。后者直接数实际窗口中的 CRT 交集，保留跨标签共现。

## 1. 完整标签族的深位占用

固定 \(r=71\) 或 \(179\)。取目标窗
\[
\mathcal I_X=\{X/2<n\le X:n\equiv r\bmod216\},
\qquad T=|\mathcal I_X|.
\]
标签取所有 \(s=3^c+5^d<X\)，\(c,d\ge0\)，保留指数对重数。记标签总数为 \(M\)，目标 \(n\) 下已启用的标签数为 \(M(n)=\#\{s<n\}\)。对固定惯性素数 \(p\ge7\) 和奇数 \(e\ge1\)，令
\[
E_{p,e}(n)=\#\{s<n:v_p(n-s)\ge e,\ v_p(n-s)\text{ 为奇数}\}.
\]
这是把 \(p\) 门截在偶数深度 \(e-1\) 时漏掉的拒绝计数。

设包含标签的指数矩形两轴长度为 \(I,J\)，两底数模 \(p^e\) 的阶为 \(o_3,o_5\)。每个深余数类的标签重数至多
\[
W_{\max}\le
\min\!\left(I\left\lceil J/o_5\right\rceil,\,
J\left\lceil I/o_3\right\rceil\right).
\tag{1}
\]
固定 \(c\) 后，若有解，\(5^d\equiv a-3^c\bmod p^e\) 只给一个指数同余类。交换两轴得到另一界。此证明对三角高度条件 \(s<X\) 仍成立，并且计入同值标签。

点态上 \(E_{p,e}\) 受模 \(p^e\) 的整除占用支配。每条标签在实际窗内至多贡献 \(T/p^e+1\) 个目标，因此
\[
\frac1T\sum_n E_{p,e}(n)^2
\le M W_{\max}(p^{-e}+T^{-1}).
\tag{2}
\]
对固定 \(p\)，二项式提升给 \(o_3,o_5\gg_p p^e\)，常数包含可能的保阶层。于是 \(W_{\max}\ll_p(\log X)^2/p^e+\log X\)。

**阈值是尖锐的。** 对任意随 \(X\) 变动的奇数深度 \(e\)，
\[
\frac1T\sum_n E_{p,e}(n)^2=o((\log X)^3)
\quad\Longleftrightarrow\quad
\frac{p^e}{\sqrt{\log X}}\longrightarrow\infty.
\tag{3}
\]
充分性由 (2) 得到。必要性只需沿 \(p^e\ll\sqrt{\log X}\) 的子序列计恰好 \(e\) 阶的拒绝。取 \(3^c,5^d\le X/4\) 的矩形，里面有 \(\asymp(\log X)^2\) 条对整个目标窗启用的标签。每条在模 \(p^e\) 命中数减去模 \(p^{e+1}\) 命中数，得到 \(T(1-1/p)p^{-e}+O(2)\)。故平均漏拒绝数 \(\gg_p(\log X)^2/p^e\)，再用 Jensen 得到二阶下界。

(3) 衡量的是**未施加其他素数门的实际漏拒绝计数**。它给真实 Boolean 修正一个充分预算，但不能推出经其他门筛过后的修正也必有同样的下限。

## 2. 两枚素数的实际混合矩

取互异惯性素数 \(p,q\ge7\)，奇数起始深度 \(
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "moving single-inert-prime truncation",
 "headline": "For a fixed inert prime and moving odd depth, the unmasked second moment is negligible precisely beyond the square-root-log threshold; an exact mixed CRT identity retains endpoints and label multiplicity.",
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
   "name": "negligibility condition",
   "value": "p^e/sqrt(log X)→∞"
  }
 ],
 "verification": "NONE",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The upper bound and mixed formula advance the truncation route. The necessary threshold is a limit on this unmasked estimate.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/native-sharp-tail-threshold-and-mixed-moments/README.md",
   "quote": "对完整 \\(3^c+5^d\\) 标签族，得到了一个**尖锐的单素数未中心化二阶阈值**，以及不同素数尾误差的**真实混合矩公式**。前者不需要挑选重复类。后者直接数实际窗口中的 CRT 交集，保留跨标签共现。"
  },
  {
   "line": 35,
   "path": "analysis/analysis/native-sharp-tail-threshold-and-mixed-moments/README.md",
   "quote": "\\frac1T\\sum_n E_{p,e}(n)^2=o((\\log X)^3)"
  },
  {
   "line": 37,
   "path": "analysis/analysis/native-sharp-tail-threshold-and-mixed-moments/README.md",
   "quote": "\\frac{p^e}{\\sqrt{\\log X}}\\longrightarrow\\infty."
  },
  {
   "line": 58,
   "path": "analysis/analysis/native-sharp-tail-threshold-and-mixed-moments/README.md",
   "quote": "对每个**有序标签对** \\(s,t\\)，先把窗口截到 \\(n>\\max(s,t)\\)。每对指定的精确赋值 \\(d,\\ell\\) 展开为四个带符号的整除交集。因 \\(p,q,216\\) 两两互素，每个交集在目标索引上恰有一个 CRT 余数类。其实际整数计数与该窗的长度除以模数相差至多 \\(1\\)。四项相加，主项为 \\((1-1/p)p^{-d}(1-1/q)q^{-\\ell}\\) 乘实际启用窗长度。最后对标签对求和，窗长度之和恰为 \\(\\sum_n M(n)^2\\)。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "BOOLEAN_SIEVE",
 "route_proposal": null,
 "subroute": "native valuation tail moments",
 "headline": "The unmasked one-prime valuation tail has a sharp moving-depth second-moment threshold, and exact cross-prime moments retain actual CRT endpoints and label multiplicity.",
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
   "name": "tail threshold",
   "value": "p^e/sqrt(log X)→∞"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The sharp threshold is unmasked. The same lower bound after other prime gates and any global zero-rate improvement remain open.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/native-sharp-tail-threshold-and-mixed-moments/README.md",
   "quote": "对完整 \\(3^c+5^d\\) 标签族，得到了一个**尖锐的单素数未中心化二阶阈值**，以及不同素数尾误差的**真实混合矩公式**。前者不需要挑选重复类。后者直接数实际窗口中的 CRT 交集，保留跨标签共现。"
  },
  {
   "line": 33,
   "path": "analysis/analysis/native-sharp-tail-threshold-and-mixed-moments/README.md",
   "quote": "**阈值是尖锐的。** 对任意随 \\(X\\) 变动的奇数深度 \\(e\\)，"
  },
  {
   "line": 42,
   "path": "analysis/analysis/native-sharp-tail-threshold-and-mixed-moments/README.md",
   "quote": "(3) 衡量的是**未施加其他素数门的实际漏拒绝计数**。它给真实 Boolean 修正一个充分预算，但不能推出经其他门筛过后的修正也必有同样的下限。"
  }
 ]
}
```

## PR #1749: Prove the quadratic half-class fourth-power obstruction in every dyadic conductor
https://github.com/Samsen879/a303656/pull/1749 | head b36529d15875 | created 2026-12-01 | disputed fields: route

Main document: `analysis/analysis/kummer-dyadic-conductor-fourth-power-veto/README.md`

```text
**原 rank-7 的 \(C\) 和 \(T\) 仍为 UNKNOWN。** 这轮得到一个适用于每一层二进导子的四次幂障碍。令 \(c=2370,\ N=C-c^2\)，则对每个 \(j\ge1\)，在判别式 \(-4C\,2^{2j}N\) 的二次阶中，
\[
[C,0,2^{2j}N]\ \text{不属于类群的四次幂像}.
\]
同一个类是否为平方，仍等价于 \(C\) 是否有**本原**两平方表示。普通表示可能含有平方公因子，须另看下文的 \(s\) 分支。

### 四次幂障碍

更一般地，设 \(C\equiv1\bmod8,\ c\equiv2\bmod4,\ N=C-c^2>0,\ \gcd(c,C)=1\)，且 \(N\) 有本原两平方表示。取 \(s^2\mid C,\ n=C/s^2>1,\ f=2^j\)。在判别式 \(-4nf^2N\) 的阶中，设 \(H^2=[n,0,f^2N]\)。选 \(H\) 的本原代表，使其正首系数 \(m\) 与 \(2s nN\) 互素。平方理想在这些素数之外保持本原，因而给出
\[
m^2=nx^2+f^2Ny^2,\qquad \gcd(x,y)=1.
\]
这里 \(x\) 必为奇数。关键分解是
\[
(sm-cx)(sm+cx)=N(x^2+s^2f^2y^2).
\]

右边没有奇惰性素因子。对 \(N\) 这由本原两平方表示保证。若某个 \(p\equiv3\bmod4\) 整除第二因子，则 \(p\mid x\) 且 \(p\mid sfy\)。由本原性及 \(f=2^j\) 可知 \(p\mid s\)。此时 \(N\equiv-c^2\pmod p\)，平方表示便给出 \(m^2\equiv-(cfy)^2\pmod p\)，与 \(p\nmid m\) 矛盾。

因此左边两个正奇因子都为 \(1\bmod4\)，从而 \(sm\equiv3\bmod4\)。在此判别式下，\(\chi_{-4}(H)=(-1/m)\) 是类字符。确切地说，若代表为 \([m,2r,h]\)，则
\[
m(mx_0^2+2rx_0y_0+hy_0^2)=(mx_0+ry_0)^2+nf^2Ny_0^2.
\]
对奇表示值模 4 即得代表无关性，理想范数相乘给出乘法性。所以**每个半元**都满足
\[
\chi_{-4}(H)=-(-1/s).
\]
当 \(s\equiv1\bmod4\) 时，任何半元都不能再是平方。这包括字面 \(s=1\) 和全部 \(j\ge1\)。当 \(s\equiv3\bmod4\) 时，此字符为 \(+1\)，这条障碍不适用。字面 \(N\) 的本原坐标已通过整数平方和 gcd 核验，两个坐标各为 416 位，此处无需假定 \(N\) 的素性。

### 为什么平方层仍保留

若有上述平方表示，则模 \(n\) 有 \((m/(cfy))^2=-1\)，可用高斯 gcd 恢复 \(n\) 的本原坐标。反过来，给定 \(X^2+Y^2=n\) 的本原表示，可先作有理范数一旋转，使 \(Y\) 在 2 进处被 \(f\) 整除。因为 \(n\equiv1\bmod8\)，在 \(\mathbb Q_2(i)\) 中可先把 \(X+iY\) 旋到 \(\sqrt n\)，再以有理旋转逼近。用参数 \((r+it)^2/(r^2+t^2)\) 时，2 进本原参数的分母赋值至多为 1，故参数模 \(2^{j+2}\) 的逼近足够。奇素数处仍可以通过 CRT 选择以
```

Claim-marker lines:
```text
analysis/analysis/kummer-dyadic-conductor-fourth-power-veto/README.md:1: **原 rank-7 的 \(C\) 和 \(T\) 仍为 UNKNOWN。** 这轮得到一个适用于每一层二进导子的四次幂障碍。令 \(c=2370,\ N=C-c^2\)，则对每个 \(j\ge1\)，在判别式 \(-4C\,2^{2j}N\) 的二次阶中，
analysis/analysis/kummer-dyadic-conductor-fourth-power-veto/README.md:40: Replay: `python3 -I -B verify.py`. The result does not descend to a fourth-power obstruction in the original conductor or decide literal two-square representability.
```

**pass1**
```json
{
 "route": "ALGEBRAIC",
 "route_proposal": null,
 "subroute": "Kummer dyadic half-class",
 "headline": "A uniform fourth-power obstruction holds for the literal quadratic half-class at every positive dyadic conductor, leaving its square status unresolved.",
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
 "notes": "The obstruction is to a stronger class-group predicate. The equivalence concerns primitive norm representations and leaves the literal C and T UNKNOWN.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/kummer-dyadic-conductor-fourth-power-veto/README.md",
   "quote": "**原 rank-7 的 \\(C\\) 和 \\(T\\) 仍为 UNKNOWN。** 这轮得到一个适用于每一层二进导子的四次幂障碍。令 \\(c=2370,\\ N=C-c^2\\)，则对每个 \\(j\\ge1\\)，在判别式 \\(-4C\\,2^{2j}N\\) 的二次阶中，"
  },
  {
   "line": 5,
   "path": "analysis/analysis/kummer-dyadic-conductor-fourth-power-veto/README.md",
   "quote": "同一个类是否为平方，仍等价于 \\(C\\) 是否有**本原**两平方表示。普通表示可能含有平方公因子，须另看下文的 \\(s\\) 分支。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "RANK7",
 "route_proposal": null,
 "subroute": "dyadic conductor fourth-power obstruction",
 "headline": "The literal rank-seven half-class cannot be a fourth power in the quadratic order at any positive dyadic conductor, leaving its square status open.",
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
   "name": "literal coefficient",
   "value": "2370"
  },
  {
   "name": "positive dyadic depths",
   "value": "j\\ge1"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "A class-group lifting obstruction specific to positive dyadic conductor and the literal s=1 branch. The original conductor is a separate case.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/kummer-dyadic-conductor-fourth-power-veto/README.md",
   "quote": "**原 rank-7 的 \\(C\\) 和 \\(T\\) 仍为 UNKNOWN。** 这轮得到一个适用于每一层二进导子的四次幂障碍。"
  },
  {
   "line": 3,
   "path": "analysis/analysis/kummer-dyadic-conductor-fourth-power-veto/README.md",
   "quote": "[C,0,2^{2j}N]\\ \\text{不属于类群的四次幂像}."
  },
  {
   "line": 5,
   "path": "analysis/analysis/kummer-dyadic-conductor-fourth-power-veto/README.md",
   "quote": "同一个类是否为平方，仍等价于 \\(C\\) 是否有**本原**两平方表示。普通表示可能含有平方公因子，须另看下文的 \\(s\\) 分支。"
  }
 ]
}
```

## PR #1783: Native second moment: higher dyadic projection vanishes jointly
https://github.com/Samsen879/a303656/pull/1783 | head 20ef1457706d | created 2026-12-01 | disputed fields: polarity

Main document: `analysis/analysis/native_high_dyadic_joint_projection_vanishes/README.md`

```text
**固定模 \(8\) 后，高 \(2\) 进位没有留下主阶投影能量。** 这在真实 \(71/179\bmod216\) 短窗上成立，并且可以同时读取增长的 \(3\) 进位和惯性导子。关键是每个高 \(2\) 进本原频率只保留 \(2\) 部导子至少为 \(16\) 的非实乘法特征，因此可以用无例外实零点的零点自由区。

## 真实窗上的联合结论

令 \(L=\log X\)，取原窗口 \(I\subset[X/2,X]\)、\(|I|\ge X/L^A\)，目标为 \(n=r+216u\)，\(r=71,179\)。内积按实际目标数 \(T\) 归一化。令 \(P_{J,K,Z}\) 为目标索引上联合本原导子 \(2^j3^k m\) 的实际窗正交投影，其中 \(0\le j\le J,\ 0\le k\le K\)，\(m\le Z\) 为原惯性导子。\(P_{0,K,Z}\) 保留相同的奇数坐标。

存在绝对常数 \(\eta,c>0\)，使得只要
\[
2^J3^K Z\le \exp(\eta\sqrt L),
\]
就有
\[
\sum_{s,t}
\left|
\left\langle
(P_{J,K,Z}-P_{0,K,Z})J_s,\,
(P_{J,K,Z}-P_{0,K,Z})J_t
\right\rangle
\right|
\ll_A e^{-c\sqrt L}.
\tag{1}
\]
这里 \(J_s(n)=\mathbf1_{n>s}b_2(n-s)\) 是真实两平方指示，和遍历完整指数标签并保留同值重数。因而 (1) 也限制**任意大间距异值对掩码**上的扣量。它控制加读高 \(2\) 进位引起的真实投影变化，仍留下投影外的配对问题。

## 为什么联合高位也消失

标签 \(s=3^c+5^d\) 总为偶数，实际正剩余 \(v=n-s\) 总为奇数。固定一个奇数目标索引模 \(d=3^k m\) 的余数类后，\(v\) 落在模 \(27d\) 的一个字面类。按惯性赋值抽出强制奇平方 \(g\)，得到商 \(y=v/g\) 的一个奇模单位类。若原类强制奇赋值则整类为空。抽取 \(g\) 时严格保留原正值截止，并在两个实际端点分别除以 \(g\)。由于 \(g\equiv1\bmod8\)，商仍处在固定模 \(8\) 的奇数类。

考虑本原目标测试 \(e(au/2^j)\)，\(j\ge1\)，\(a\) 为奇数。在商的固定模 \(8\) 类上，把模 \(2^{j+3}\) 的单位余数配成
\[
y,\quad y+2^{j+2}.
\]
此配对使 \(u\bmod2^j\) 增加 \(2^{j-1}\) 的奇数倍，测试恰好变号。所有经模 \(2^{j+2}\) 因子化的乘法特征因此精确消失。这也消去了主特征和 \(\chi_4\) 主分量。奇数目标坐标在配对中固定，所以同样的消去适用于与全部已选 \(3\) 进位及惯性坐标的联合测试。

剩下的特征在 \(2\) 部都是本原的。因为 \(5^{2^j}\equiv1+2^{j+2}\bmod2^{j+3}\)，它们在 \(5\) 上的值的 \(2^j\) 次幂为 \(-1\)，所以不是实特征。乘上 \(\chi_4\) 后仍然如此。

## 锐端点和实际二阶

对保留下来的特征，真实两平方扭曲级数仍为
\[
L(s,\chi)^{1/2}L(s,\chi\chi_4)^{1/2}G_\chi(s),
\]
其中 \(G_\chi\) 在 \(\Re s\ge3
```

**pass1**
```json
{
 "route": "BOOLEAN_SIEVE",
 "route_proposal": null,
 "subroute": "joint dyadic projection cancellation",
 "headline": "After fixing mod 8, higher dyadic modes contribute only an exponentially small actual nested projection, even jointly with growing odd conductors.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1771,
  1774,
  1782
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "NEGATIVE concerns the lack of recoverable leading energy in higher dyadic modes. The residual outside the projection is still open.",
 "evidence": [
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "including odd panels and every ordered pair mask"
  },
  {
   "line": 20,
   "path": "analysis/analysis/native_high_dyadic_joint_projection_vanishes/README.md",
   "quote": "\\ll_A e^{-c\\sqrt L}."
  }
 ]
}
```

**pass2**
```json
{
 "route": "BOOLEAN_SIEVE",
 "route_proposal": null,
 "subroute": "higher dyadic Boolean projection",
 "headline": "Above fixed mod eight, higher dyadic primitive frequencies give exponentially small actual short-window projection energy jointly with triadic and odd inert panels.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1771,
  1774,
  1782
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "This rules out an extra local projection-energy component. It does not bound the nonlocal second-moment remainder.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/native_high_dyadic_joint_projection_vanishes/README.md",
   "quote": "**固定模 \\(8\\) 后，高 \\(2\\) 进位没有留下主阶投影能量。** 这在真实 \\(71/179\\bmod216\\) 短窗上成立，并且可以同时读取增长的 \\(3\\) 进位和惯性导子。关键是每个高 \\(2\\) 进本原频率只保留 \\(2\\) 部导子至少为 \\(16\\) 的非实乘法特征，因此可以用无例外实零点的零点自由区。"
  },
  {
   "line": 9,
   "path": "analysis/analysis/native_high_dyadic_joint_projection_vanishes/README.md",
   "quote": "2^J3^K Z\\le \\exp(\\eta\\sqrt L),"
  }
 ]
}
```

## PR #1794: Rank 7: exact cross-domain continued-fraction square-class pairing
https://github.com/Samsen879/a303656/pull/1794 | head 311135957071 | created 2026-12-01 | disputed fields: polarity

Main document: `analysis/analysis/rank7_cross_domain_cf_squareclass_pairs/README.md`

```text
**原 832 位 \(C\) 和 genus-16 的 \(T\) 仍为 UNKNOWN。** 我在字面 \(C\) 上完成了一次跨二次域的平方类配对计算，并用相同的两个乘子在另一个 832 位整数上实际提取了互素的 413 位和 419 位因子。字面计算中，511 个真实配对全部是同一有理逼近经 21 倍缩放产生的，精确 gcd 都是平凡的。

### 因子提取与字面覆盖

设模数 \(C\) 为奇数。对每个乘子 \(M\)，连分数 \(\sqrt{MC}\) 的收敛分数给出精确等式
\[
p_i^2-MCq_i^2=\sigma_iQ_i,\qquad \sigma_i\in\{-1,1\}.
\]
若两个完整分母满足 \(Q_i=g a^2,\ Q_j=g b^2\)，且均与 \(C\) 互素，则
\[
(p_i b)^2\equiv \sigma_i\sigma_j(p_j a)^2\pmod C.
\]
同号时，两条和差 gcd 直接给出一对饱和块。异号时，商给出 \(\sqrt{-1}\bmod C\)，再以高斯 gcd 恢复整数两平方坐标。配对只需整数 gcd 和 `isqrt`，无需分解完整分母。

字面测试取 \(M=1,441,39929,441\cdot39929\)，每条取前 1024 项。按赋值奇偶和单位字符分桶，任何同平方类的两项必在同一桶中。4096 项均与 \(C\) 互素，也没有单项完整分母为平方。3506 个桶内进行了 608 次精确比较，命中 511 对，其中：

- \(1\) 与 \(441\) 之间有 265 对。
- \(39929\) 与 \(441\cdot39929\) 之间有 246 对。
- 每对都满足整数等式 \(p_2 q_1=21p_1 q_2\)。因此它们都是缩放后的同一逼近，和差 gcd 为 \(1,C\)。

这覆盖了给定四条前缀中的全部两项配对。它没有排除更长前缀、三项以上关系或其他乘子。

**因子正控**用相同的 \(M=1,39929\)，两条首项完整分母为非平方的 \(d,4d\)。和差 gcd 实际提取了两个互素真因子，代码逐整数核对其乘积。另一个 832 位对照用异号配对恢复了真实本原高斯坐标。
## Reproduce

Run `python3 -I -B verify.py`. It checks the exact identities and all 608 matching-bucket comparisons over the specified literal prefixes. The two unrelated 832-bit positive controls recover exact factors or a genuine Gaussian representation. No nontrivial factor, rank-7 or T conclusion for the literal C. Dependencies: #1760, #1768, #1772.
```

Claim-marker lines:
```text
analysis/analysis/rank7_cross_domain_cf_squareclass_pairs/README.md:1: **原 832 位 \(C\) 和 genus-16 的 \(T\) 仍为 UNKNOWN。** 我在字面 \(C\) 上完成了一次跨二次域的平方类配对计算，并用相同的两个乘子在另一个 832 位整数上实际提取了互素的 413 位和 419 位因子。字面计算中，511 个真实配对全部是同一有理逼近经 21 倍缩放产生的，精确 gcd 都是平凡的。
```

**pass1**
```json
{
 "route": "RANK7",
 "route_proposal": null,
 "subroute": "continued-fraction square-class pairs",
 "headline": "Two-domain square-class matching finds exactly 511 matches in the frozen continued-fraction prefixes and every match is a trivial scaling pair for literal C.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1760,
  1768,
  1772
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "prefix rows",
   "value": "4096"
  },
  {
   "name": "tested pairs",
   "value": "608"
  },
  {
   "name": "scaling matches",
   "value": "511"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Separate controls recover genuine factors or Gaussian coordinates. The literal pair computation yields neither.",
 "evidence": [
  {
   "line": 15,
   "path": "analysis/analysis/rank7_cross_domain_cf_squareclass_pairs/README.md",
   "quote": "3506 个桶内进行了 608 次精确比较，命中 511 对"
  },
  {
   "line": 19,
   "path": "analysis/analysis/rank7_cross_domain_cf_squareclass_pairs/README.md",
   "quote": "和差 gcd 为 \\(1,C\\)。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "RANK7",
 "route_proposal": null,
 "subroute": "cross-domain continued-fraction pairing",
 "headline": "All 511 matched pairs in the specified literal continued-fraction prefixes are scaling duplicates, while separate controls exercise true factor and Gaussian-coordinate recovery.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEUTRAL",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1760,
  1768,
  1772
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "literal matching-bucket comparisons",
   "value": "608"
  },
  {
   "name": "literal exact matches",
   "value": "511"
  },
  {
   "name": "control factor bits",
   "value": "413"
  },
  {
   "name": "second control factor bits",
   "value": "419"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The exact pairing and gcd method is reusable, but the principal literal result is a completed finite census with no new factor.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/rank7_cross_domain_cf_squareclass_pairs/README.md",
   "quote": "**原 832 位 \\(C\\) 和 genus-16 的 \\(T\\) 仍为 UNKNOWN。"
  },
  {
   "line": 26,
   "path": "analysis/analysis/rank7_cross_domain_cf_squareclass_pairs/README.md",
   "quote": "Run `python3 -I -B verify.py`. It checks the exact identities and all 608 matching-bucket comparisons over the specified literal prefixes. The two unrelated 832-bit positive"
  }
 ]
}
```

## PR #1802: Rank 7: exact graph obstruction for correlated literal norm relations
https://github.com/Samsen879/a303656/pull/1802 | head 29807973411a | created 2026-12-01 | disputed fields: claim_type

Main document: `analysis/analysis/rank7_correlated_three_square_edge_obstruction/README.md`

```text
**原 \(C,T\) 仍为 UNKNOWN。** 我在字面 \(C\) 上从三个整数三平方见证主动构造了 **36 条相关关系**，并与原来的 4096 条连分数行做了联合审计，前缀长度保持不变。新的关系空间恰好是一个 28 维的图环空间。所有这些环都只给出统一的模 \(C\) 符号，无法分出因子。

### 相关构造及其严格边界

对三平方见证中的单位坐标 \(v_i\)，取 \(L_i=C-v_i^2\)。任意两个坐标给出一条边关系
\[
L_iL_j-(v_iv_j)^2=C(C-v_i^2-v_j^2).
\]
这既适用于同一个见证内的坐标，也适用于不同见证之间的坐标。字面以已知 \((a,b,2370)\) 为起点，取两次固定的整反射，得到九个绝对值互异的单位坐标。完全图有 36 条边。84 个三角形都实际重放了精确平方乘积。

关键计算是把九个 \(L_i\) 加到旧的 3585 个本原连分数平方类上。对全部 **3594** 行做联合批量 gcd，并剥去 \(10^5\) 以下素数的支持后，每行仍有一个非平方的私有部分，位宽为 348 至 832。故九个顶点类与旧类联合独立。任一边集合的乘积若为平方，每个顶点的出现次数就必须为偶数，旧的本原连分数类也不能参与。完全图的环空间维数为 \(36-9+1=28\)。

若选中边集的顶点度数为 \(2e_i\)，相关关系的模 \(C\) 根商为
\[
\frac{\prod_{ij}v_iv_j}{\sqrt{\prod_{ij}L_iL_j}}
=\prod_i\left(\frac{v_i^2}{L_i}\right)^{e_i}
\equiv(-1)^{\sum_i e_i}\pmod C .
\]
因此这些环只能给出平凡 gcd。这个停止结论覆盖这九个顶点所生成的全部边关系和旧前缀的任意合成。若要继续使用这套构造，需要一个**破坏联合顶点独立性的真实新种子**。

两个对照证明该工具能在独立性破裂时提取因子。\(21=1^2+2^2+4^2\) 的坐标 \(1,4\) 给出饱和块 \(3,7\)，且 \(v_7(21)=1\)。\(221\) 的两组见证 \((3,4,14)\)、\((6,8,11)\) 之间，坐标 \(14,11\) 给出饱和块 \(13,17\)，并且 \(221=5^2+14^2\)。


## Reproduce

Run `python3 -I -B verify.py`. All 84 literal triangle products and combined private-part independence are checked. The exact controls exhibit two outcomes when independence fails. Dependencies: #1760, #1794 and #1797. No literal factor or true norm conclusion for C.
```

Claim-marker lines:
```text
analysis/analysis/rank7_correlated_three_square_edge_obstruction/README.md:1: **原 \(C,T\) 仍为 UNKNOWN。** 我在字面 \(C\) 上从三个整数三平方见证主动构造了 **36 条相关关系**，并与原来的 4096 条连分数行做了联合审计，前缀长度保持不变。新的关系空间恰好是一个 28 维的图环空间。所有这些环都只给出统一的模 \(C\) 符号，无法分出因子。
```

**pass1**
```json
{
 "route": "RANK7",
 "route_proposal": null,
 "subroute": "graph of correlated norm relations",
 "headline": "The joint private-support test leaves only a 28-dimensional cycle space for the added correlated relations, and all cycles yield trivial roots modulo literal C.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1760,
  1794,
  1797
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "joint generators",
   "value": "3594"
  },
  {
   "name": "new edges",
   "value": "36"
  },
  {
   "name": "cycle dimension",
   "value": "28"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "",
 "evidence": [
  {
   "line": 11,
   "path": "analysis/analysis/rank7_correlated_three_square_edge_obstruction/README.md",
   "quote": "完全图的环空间维数为 \\(36-9+1=28\\)。"
  },
  {
   "line": 19,
   "path": "analysis/analysis/rank7_correlated_three_square_edge_obstruction/README.md",
   "quote": "因此这些环只能给出平凡 gcd。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "RANK7",
 "route_proposal": null,
 "subroute": "correlated rank-seven square relations",
 "headline": "For the frozen rank-seven graph and continued-fraction prefix, all square combinations reduce to its cycle space and give only trivial roots modulo C.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1760,
  1794,
  1797
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "edge relations",
   "value": "36"
  },
  {
   "name": "cycle dimension",
   "value": "28"
  },
  {
   "name": "audited generators",
   "value": "3594"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The certified independence applies to the frozen generator family; original C and T remain UNKNOWN.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/rank7_correlated_three_square_edge_obstruction/README.md",
   "quote": "**原 \\(C,T\\) 仍为 UNKNOWN。** 我在字面 \\(C\\) 上从三个整数三平方见证主动构造了 **36 条相关关系**，并与原来的 4096 条连分数行做了联合审计，前缀长度保持不变。新的关系空间恰好是一个 28 维的图环空间。所有这些环都只给出统一的模 \\(C\\) 符号，无法分出因子。"
  },
  {
   "line": 11,
   "path": "analysis/analysis/rank7_correlated_three_square_edge_obstruction/README.md",
   "quote": "关键计算是把九个 \\(L_i\\) 加到旧的 3585 个本原连分数平方类上。对全部 **3594** 行做联合批量 gcd，并剥去 \\(10^5\\) 以下素数的支持后，每行仍有一个非平方的私有部分，位宽为 348 至 832。故九个顶点类与旧类联合独立。任一边集合的乘积若为平方，每个顶点的出现次数就必须为偶数，旧的本原连分数类也不能参与。完全图的环空间维数为 \\(36-9+1=28\\)。"
  },
  {
   "line": 19,
   "path": "analysis/analysis/rank7_correlated_three_square_edge_obstruction/README.md",
   "quote": "因此这些环只能给出平凡 gcd。这个停止结论覆盖这九个顶点所生成的全部边关系和旧前缀的任意合成。若要继续使用这套构造，需要一个**破坏联合顶点独立性的真实新种子**。"
  }
 ]
}
```

## PR #1816: H91: exact dual-inert veto across 5483 frozen affine maps
https://github.com/Samsen879/a303656/pull/1816 | head 651b675f3526 | created 2026-12-01 | disputed fields: polarity

Main document: `analysis/analysis/h91_frozen_affine_slot_mismatch/README.md`

```text
在保持冻结轨道的映射
\[
e\longmapsto E+(1+89\,447\,053j)(e-E),\qquad 0\le j<5483,
\]
上，得到了一个**全高度、逐相位的整批否决**。固定原相位 \(t=(e-E)/S\)。若
\[
t\bmod2741\in\{1790,2695\},\qquad
t\bmod32633\in\{8118,24010\},
\]
则这 5483 个受保护指数中，**至多一个**的 \(W\) 可能是两平方数。在上述四个 CRT 类的每一类中，恰有
\[
\boxed{1-\frac{5482}{357929712}}
\]
比例的整数相位，整批 5483 项都被惰性素数 5483 或 65267 否决。剩余比例精确计数的是至少一项同时通过这两个素数的奇偶赋值条件。第十个受保护整数坐标仍未知。

### 全高度证明

记 \(W(t)=100Z_{E+St}^4+36Z_{E+St}^2+5\)，\(a_j=1+Dj\)，其中 \(D=2741\cdot32633\)。对两个惰性素数 \(\ell\)，复验直接遍历 \(\gamma^E\langle\gamma^S\rangle\bmod\ell\) 的**完整实际周期**。表中 \(r\) 是根地址，\(L\) 是周期，\(c=W(r)/\ell\bmod\ell\)，\(s=(W(r+L)-W(r))/\ell\bmod\ell\)。最后一列是提升根在 **\(t\) 坐标**中的第一位。

| \(\ell\) | \(L\) | \(r\) | \(c\) | \(s\) | 提升根 \(\theta_r\bmod\ell\) |
|---:|---:|---:|---:|---:|---:|
| 5483 | 2741 | 1790 | 2806 | 4992 | 2580 |
| 5483 | 2741 | 2695 | 4895 | 491 | 461 |
| 65267 | 32633 | 8118 | 55953 | 37887 | 50618 |
| 65267 | 32633 | 24010 | 38406 | 27380 | 43679 |

在每个根地址内写 \(t=r+Ln\)。原 Pell 步长形如 \(\gamma^{SL}\equiv1+\ell b\sqrt{250}\pmod{\ell^2}\)。二项式展开给出，对任意 \(k\ge0\)，把 \(n\) 改为 \(n+\ell^k h\) 时，\(W\) 的变化模 \(\ell^{k+2}\) 恰为 \(\ell^{k+1}hs\)。这里 \(s\) 是表中同一个单位，因为每次变化前的坐标模 \(\ell\) 固定。因此每一位都有唯一提升，且对该地址内的每个整数 \(t\)，
\[
v_\ell(W(t))=1+v_\ell(t-\theta_r),\qquad
\theta_r\equiv r-Lc/s\pmod\ell.
\]
这里的 \(\theta_r\) 是唯一的完整 \(\ell\) 进提升，不是表中的整数首位代表。这是全深度赋值公式。它只需原坐标的模 \(\ell^2\) 证书来启动。

所有 \(a_jt\) 保持同一根地址。若 \(\ell\mid t\)，表中 \(\theta_r\bmod\ell\ne0\) 保证每项赋值恰为 1。否则，只有满足 \(a_jt\equiv\theta_r\bmod\ell\) 的 \(j\) 才可能有偶赋
```

**pass1**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "affine two-prime slots",
 "headline": "All but at most one of the protected affine slots are rejected on each specified native root phase, with exact full-depth local passage densities.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1717,
  1791,
  1813
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "tested slots",
   "value": "5483"
  },
  {
   "name": "first gate prime",
   "value": "5483"
  },
  {
   "name": "second gate prime",
   "value": "65267"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The densities are phasewise for two parity tests. They give no full-trajectory norm density.",
 "evidence": [
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "Within four specified true root phase classes, at most one of 5483 protected exponent images passes both prime parity gates; full-depth local densities"
  }
 ]
}
```

**pass2**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "frozen affine two-prime veto",
 "headline": "On four stated frozen phase classes, at most one of 5483 affine images passes both inert-prime parity gates, with exact gate densities.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1717,
  1791,
  1813
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "affine maps",
   "value": "5483"
  },
  {
   "name": "phase classes",
   "value": "four"
  },
  {
   "name": "unit-slot density",
   "value": "5482/(5484\\cdot65268)"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Scoped exclusion of candidate images is positive evidence. Exact gate density is neither true two-square density nor a global trajectory assertion.",
 "evidence": [
  {
   "line": 10,
   "path": "analysis/analysis/h91_frozen_affine_slot_mismatch/README.md",
   "quote": "则这 5483 个受保护指数中，**至多一个**的 \\(W\\) 可能是两平方数。在上述四个 CRT 类的每一类中，恰有"
  },
  {
   "line": 50,
   "path": "analysis/analysis/h91_frozen_affine_slot_mismatch/README.md",
   "quote": "The proportion is exact for these two prime parity gates on each of the four specified phase classes, not for true two-square density. Depends on"
  }
 ]
}
```

## PR #1886: Exclude all rank-7 first-power witnesses in a 428-bit exact strip
https://github.com/Samsen879/a303656/pull/1886 | head 9253c77f012a | created 2026-12-01 | disputed fields: status, polarity

Main document: `analysis/analysis/rank7-first-power-real-norm-strip/README.md`

```text
# Exclude all rank-7 first-power witnesses in a 428-bit exact strip

A continued-fraction bracket and residue enumeration covers literal X=c±Nt for t≤c floor√N using 2,855,855 residual steps, no first norm witness or factor. Larger t and higher odd exponent open. Root exact controls replayed.

**The literal \(C\) and genus-16 \(T\) remain UNKNOWN.** I completed an exact search for first-power norm witnesses \(X^2-NY^2=C\) in the range \(X=c\pm Nt\), \(1\le t\le c\lfloor\sqrt N\rfloor\), with \(c=2370\). A continued-fraction bracket reduced this **428-bit range** to 2,855,855 residue steps and 1,404,520 exact norm tests. The run took about eight seconds and found no witness. A batched gcd of both signed norm residuals with \(C\) was **1**, so the same computation gave no factor.

### Why the search is complete in this range

Since \(N\) is the certified prime and \(C=N+c^2\), every first-power witness can be signed so that \(X\equiv c\bmod N\). Writing \(X=c\pm Nt\) gives
\[
Y^2-Nt^2=\pm2ct-1 .
\]
The case \(t=0\) is impossible. Reduction modulo \(8\) gives \(4\mid Y\) and \(t\) odd.

Let \(s=\lfloor\sqrt N\rfloor\) and \(s_0=\lfloor\sqrt{\max(0,N-2c-1)}\rfloor\). For \(Y\ge0\), the equation gives \(Y/t\ge s_0\), hence
\[
|Y-t\sqrt N|\le \frac{2c+1}{s+s_0}.
\]
Choose rational endpoints \(p/q,P/Q\) bracketing \(\sqrt N\) with \(|Pq-pQ|=1\) and \(Q>T\), where \(T=c s\). The code constructs them as a convergent and a truncated next step, then checks the bracket by squaring. Every
```

Claim-marker lines:
```text
analysis/analysis/rank7-first-power-real-norm-strip/README.md:5: **The literal \(C\) and genus-16 \(T\) remain UNKNOWN.** I completed an exact search for first-power norm witnesses \(X^2-NY^2=C\) in the range \(X=c\pm Nt\), \(1\le t\le c\lfloor\sqrt N\rfloor\), with \(c=2370\). A continued-fraction brack
```

**pass1**
```json
{
 "route": "RANK7",
 "route_proposal": null,
 "subroute": "first-power real norm strip",
 "headline": "A rational bracket and exact residue enumeration exclude first-power norm witnesses over the complete original 428-bit parameter strip.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPERSEDED",
 "depends_on_prs": [
  1760,
  1878
 ],
 "supersedes": [],
 "superseded_by": [
  1888
 ],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "residue steps",
   "value": "2,855,855"
  },
  {
   "name": "exact norm tests",
   "value": "1,404,520"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "#1888 covers the entire interval by a different lattice-line check and enlarges it.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/analysis/rank7-first-power-real-norm-strip/README.md",
   "quote": "2,855,855 residue steps and 1,404,520 exact norm tests."
  },
  {
   "line": 5,
   "path": "analysis/analysis/rank7-first-power-real-norm-strip/README.md",
   "quote": "1\\le t\\le c\\lfloor\\sqrt N\\rfloor"
  }
 ]
}
```

**pass2**
```json
{
 "route": "RANK7",
 "route_proposal": null,
 "subroute": "first-power literal norm strip",
 "headline": "Exact continued-fraction and residue search excludes every first-power literal norm witness in a prescribed 428-bit strip.",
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
   "name": "strip width bits",
   "value": "428"
  },
  {
   "name": "residual steps",
   "value": "2,855,855"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The bounded search removes a specific witness strip. Larger parameters, higher odd powers and both literal verdicts remain open.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/analysis/rank7-first-power-real-norm-strip/README.md",
   "quote": "2,855,855 residual steps"
  },
  {
   "line": 5,
   "path": "analysis/analysis/rank7-first-power-real-norm-strip/README.md",
   "quote": "I completed an exact search for first-power norm witnesses"
  }
 ]
}
```

## PR #1900: Prove a growing-depth crossover for actual native two-square hits
https://github.com/Samsen879/a303656/pull/1900 | head 7b7fadd2f387 | created 2026-12-01 | disputed fields: route

Main document: `analysis/analysis/native-b2-growing-7-adic-crossover/README.md`

```text
# Prove a growing-depth crossover for actual native two-square hits

Uniformly through 7^(2k)≤(log X)^(1−ε), two same-prefix target cells have opposite true b₂ behavior for one exact native label family; κ vanishes in both. Positive proportion of original-window targets exhibit genuine hits at ≫log log X distinct even depths. No global zero-rate or signed covariance claim. Root exact controls passed; independent proof queued.

I proved a **growing-depth crossover for the true two-square indicator** on the native labels. For every \(7^{2k}\le(\log X)^{1-\varepsilon}\), two target cells agreeing modulo \(216\cdot7^{2k}\) have opposite behavior on the same selected label family. The odd cell has no \(b_2\) hits from those labels. In the even cell, a uniformly positive proportion of actual targets have \(\gg(\log X)^{3/2}/7^{2k}\) genuine hits. The primitive indicator \(\kappa\) vanishes on both cells for these labels.

Summing over the refinements shows that a positive proportion of targets in each original \(71/179\bmod216\) window have genuine native representations at \(\gg\log\log X\) **distinct even \(7\)-adic depths**. This is an actual integer result. It does not establish a zero-rate bound for the full label family or a sign for the projected covariance.

### Moving native cells

Use either [original native exponent rectangle](https://github.com/Samsen879/a303656/pull/1819). Write \(L=\log X\), fix \(0<\varepsilon<1\), and take \(k\ge1\) with \(W=7^{2k}\le L^{1-\varepsil
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "growing 7-adic depth genuine b2 crossover",
 "headline": "Two cells with the same 7-adic prefix have different true b2 hit behavior on the same native label family, yielding genuine hits at many even depths for a positive fraction of targets.",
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
   "name": "uniform depth scale",
   "value": "7^{2k}\\le(\\log X)^{1-\\varepsilon}"
  },
  {
   "name": "distinct depth scale",
   "value": "\\gg\\log\\log X"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Both cells reject the primitive indicator for this family. The true even-depth representation statement governs polarity.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/analysis/native-b2-growing-7-adic-crossover/README.md",
   "quote": "I proved a **growing-depth crossover for the true two-square indicator** on the native labels. For every \\(7^{2k}\\le(\\log X)^{1-\\varepsilon}\\), two target cells agreeing modulo \\(216\\cdot7^{2k}\\) have"
  },
  {
   "line": 7,
   "path": "analysis/analysis/native-b2-growing-7-adic-crossover/README.md",
   "quote": "Summing over the refinements shows that a positive proportion of targets in each original \\(71/179\\bmod216\\) window have genuine native representations at \\(\\gg\\log\\log X\\) **distinct even"
  },
  {
   "line": 24,
   "path": "analysis/analysis/native-b2-growing-7-adic-crossover/README.md",
   "quote": "Every retained remainder has valuation \\(2k\\) or \\(2k+1\\), respectively. The odd cell therefore has no true \\(b_2\\) hit from the retained labels. On the even"
  }
 ]
}
```

**pass2**
```json
{
 "route": "BOOLEAN_SIEVE",
 "route_proposal": null,
 "subroute": "native growing-depth crossover",
 "headline": "Actual targets in two same-prefix cells exhibit opposite true two-square behaviour on a native label family through growing depth, while kappa vanishes in both.",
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
   "name": "uniform depth gate",
   "value": "7^(2k)≤(log X)^(1−ε)"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The exact indicator separation is local to the chosen cells and labels. No global zero-rate or signed covariance estimate follows.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/analysis/native-b2-growing-7-adic-crossover/README.md",
   "quote": "I proved a **growing-depth crossover for the true two-square indicator** on the native labels. For every \\(7^{2k}\\le(\\log X)^{1-\\varepsilon}\\), two target cells agreeing modulo \\(216\\cdot7^{2k}\\) have"
  },
  {
   "line": 3,
   "path": "analysis/analysis/native-b2-growing-7-adic-crossover/README.md",
   "quote": "Positive proportion of original-window targets exhibit genuine hits at ≫log log X distinct even depths. No global zero-rate or signed covariance claim. Root exact controls"
  }
 ]
}
```

## PR #1902: Prove square-root growth of actual frozen H91 squareclass rank
https://github.com/Samsen879/a303656/pull/1902 | head 6a1657b22ef0 | created 2026-12-01 | disputed fields: polarity

Main document: `analysis/analysis/h91-multishift-squareclass-rank/README.md`

```text
# Prove square-root growth of actual frozen H91 squareclass rank

A multishift integer-trace gap excludes square products of k distinct Pell values when n≥8kD+2k+1. In the frozen orbit it gives floor(√H/4) independent squareclasses in [0,H), not just distinct kernels. Root strict repeated-shift countercontrol and literal rank-four fixture passed. No tenth positive; independent proof queued.

**冻结 H91 的 \([0,H)\) 内，平方类秩至少为 \(\lfloor\sqrt H/4\rfloor\)（\(H\ge16\)）。** 这一下界由一段连续的真实参数达到。在这段内，任意非空子集的 \(W\) 值乘积都不是平方。因此结论排除任意长度的乘积关系，强于逐对异核，而且不依赖素数面板。

我还直接复验了四个冻结参数 \(18207168,18396826,18586484,18776142\)。它们具有完全相同的旧二进深度和奇相位标签，但原 \(W\) 的四个素数行给出秩 **4**。九个受保护整数正项、全部 47 个负门和 \(e=73\) 原否决均已重跑。第十个受保护整数正项仍未知。

### 多点整数障碍

记 \(\gamma=39480499+2496966\sqrt{250}\)，\(\gamma^n=X_n+Z_n\sqrt{250}\)，\(W_n=100Z_n^4+36Z_n^2+5\)。对任意 \(k\ge1\) 和两两不同的整数 \(d_j\in[0,D]\)，有
\[
\boxed{\quad n\ge 8kD+2k+1
\quad\Longrightarrow\quad
\prod_{j=1}^k W_{n+d_j}\text{ 不是平方。}\quad}
\]

设 \(w=\gamma^{-2n}\)、\(\alpha_j=\gamma^{2d_j}\)、\(\alpha=\prod_j\alpha_j\)，并定义
\[
f(z)=\sqrt{(1+178z+z^2)^2+17600z^2},\qquad f(0)=1.
\]
令 \(a=1+178z+z^2\)，写 \(f=a+2z^2g\)，则 \(g(a+z^2g)=4400\)。逐阶求解可见 \(f\in\mathbf Z[[z]]\)。由 \(625W_n=(X_n^2+44)^2+1100\)，得
\[
100^k\sqrt{\prod_j W_{n+d_j}}=w^{-k}\sum_{m\ge0}B_m w^m,\qquad
\sum_{m\ge0}B_m w^m=\alpha\prod_j f(w/\alpha_j).
\]
所有 \(B_m\in\mathbf Z[\sqrt{250}]\)。把正幂部分换成整数迹
\[
I=\sum_{m<k}\operatorname{Tr}\bigl(B_m\gamma^{2n(k-m)}\bigr).
\]
则左端与 \(I+B_k\) 的差恰是 \(w^{-k}R(w)\)，其中
\[
R(w)=\alpha\pro
```

**pass1**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "native squareclass rank",
 "headline": "A multishift Pell trace gap gives square-root growth in actual squareclass rank by excluding every nonempty subset product on a suitable consecutive block.",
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
   "name": "initial-window rank",
   "value": "floor(√H/4)"
  },
  {
   "name": "initial window threshold",
   "value": "16"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The initial-window bound and the previous uniform translated-window results have different scope. Independent proof review is queued.",
 "evidence": [
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "A multishift integer-trace gap excludes square products of k distinct Pell values when n≥8kD+2k+1. In the frozen orbit it gives floor(√H/4) independent squareclasses"
  }
 ]
}
```

**pass2**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "frozen H91 squareclass rank",
 "headline": "The frozen H91 orbit has at least floor square-root H over four independent square classes in the initial window by a multishift trace gap.",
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
   "name": "rank bound",
   "value": "\\lfloor\\sqrt H/4\\rfloor"
  },
  {
   "name": "window threshold",
   "value": "H\\ge16"
  },
  {
   "name": "trace threshold",
   "value": "n≥8kD+2k+1"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The independent square classes are a rank conclusion, without an additional positive norm.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/analysis/h91-multishift-squareclass-rank/README.md",
   "quote": "**冻结 H91 的 \\([0,H)\\) 内，平方类秩至少为 \\(\\lfloor\\sqrt H/4\\rfloor\\)（\\(H\\ge16\\)）。** 这一下界由一段连续的真实参数达到。在这段内，任意非空子集的 \\(W\\) 值乘积都不是平方。因此结论排除任意长度的乘积关系，强于逐对异核，而且不依赖素数面板。"
  },
  {
   "line": 3,
   "path": "analysis/analysis/h91-multishift-squareclass-rank/README.md",
   "quote": "A multishift integer-trace gap excludes square products of k distinct Pell values when n≥8kD+2k+1. In the frozen orbit it gives floor(√H/4) independent squareclasses in [0,H),"
  }
 ]
}
```

## PR #1905: Compute the exact common gcd of three arithmetic-progression H91 values
https://github.com/Samsen879/a303656/pull/1905 | head bb6c34ab1330 | created 2026-12-01 | disputed fields: polarity

Main document: `analysis/analysis/h91-arithmetic-progression-gcd/README.md`

```text
# Compute the exact common gcd of three arithmetic-progression H91 values

For all frozen t≥0,d≥1, gcd(F_t,F_(t+d),F_(t+2d))=gcd(F_t,Z_(Sd)), including every prime power. A scalar exception is rejected by the actual orbit; genuine local examples distinguish two hits from three. Root exact phase/valuation controls and 9/47/e73 replayed. No tenth positive, independent proof queued.

**冻结 H91 上，三个等差位置的整数公因子有精确公式。** 令 \(F_t=W(Z_{E+St})\)，则对每个 \(t\ge0,\ d\ge1\)，
\[
\boxed{\gcd(F_t,F_{t+d},F_{t+2d})=\gcd(F_t,Z_{Sd}).}
\]
所以，若一个素数同时整除这三个目标，它在实际平方 Pell 轨道中的步长阶必整除 \(d\)。公式还给出共同素数幂的确切指数。证明覆盖所有素数与所有冻结参数，无须扩大素数面板。

已重跑九个受保护整数正项、全部 47 个负门及 \(e=73\) 原否决。第十个受保护整数正项仍未知。

### 三次命中为何强制回到同一轨道点

令 \(\gamma=39480499+2496966\sqrt{250}\)。在模 \(p\) 的代数闭包中取 \(x=\gamma^{2n}\)。由原式恒等式，
\[
P(x)=(x^2+178x+1)^2+17600x^2=16\cdot625\,x^2W(Z_n).
\]
三个等差指数若同时命中，便在四次多项式 \(P\) 的根中形成一条等比列。以下穷尽这条等比列的三种情况。

- **三个根互异。** \(P\) 的根分成两对互逆根，两个迹 \(u=x+x^{-1}\) 满足 \(u^2+356u+49284=0\)。若两端互逆，中项只能是 \(\pm1\)，而 \(P(\pm1)\) 的素因子都在 \(\{2,3,5,11,23\}\)。这些素数在冻结轨道上均不命中。若两端分属两对，中项记为 \(z\)，其中一端必是 \(z^{-1}\)，另一端便是 \(z^3\)，其迹必须是另一对的迹。因此 \(u^3-2u+356=0\)。模迹二次式化简为 \(77450u+17545460=0\)。取范数得到
  \[
  119706431609600=2^8\,5^2\,11\cdot1700375449.
  \]
  唯一还需检查的素数 \(1700375449\) 在扩大后的标量根集中**确有三个互异根成等比列**。但实际冻结陪集的阶为 \(70848977\)，四根的陪集幂测试依次为 \(504337616,1196037833,1196037833,504337616\)，均异于一。因此该素数在真实冻结轨道上没有命中。
- **恰好两个根互异。** 两根必为 \(z,-z\)。相应两迹或者都为零，或者互为相反数，所以 \(p\mid49284\cdot356\)。除去已排除的 \(2,3\)，只剩 \(37,89\)，而这两处的实际平方步长已经是单位元，不能交替。
- **三个根相同。*
```

**pass1**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "exact orbit gcd identities",
 "headline": "The common gcd of three equally spaced frozen targets is exactly the gcd of the first target with the Pell step value, including every prime power.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEUTRAL",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The exceptional scalar case is excluded using the actual orbit. Independent proof review is queued.",
 "evidence": [
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "For all frozen t≥0,d≥1, gcd(F_t,F_(t+d),F_(t+2d))=gcd(F_t,Z_(Sd)), including every prime power. A scalar exception is rejected by the actual orbit; genuine local examples distinguish two"
  }
 ]
}
```

**pass2**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "frozen progression triple gcd",
 "headline": "The common gcd of every three consecutive points of a frozen H91 arithmetic progression is exactly the gcd of the first value and its Pell-step coordinate, including prime powers.",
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
 "notes": "Exact scope includes all primes and frozen nonnegative starting indices. A two-hit control cannot be used as a three-hit result.",
 "evidence": [
  {
   "line": 7,
   "path": "analysis/analysis/h91-arithmetic-progression-gcd/README.md",
   "quote": "\\boxed{\\gcd(F_t,F_{t+d},F_{t+2d})=\\gcd(F_t,Z_{Sd}).}"
  },
  {
   "line": 9,
   "path": "analysis/analysis/h91-arithmetic-progression-gcd/README.md",
   "quote": "所以，若一个素数同时整除这三个目标，它在实际平方 Pell 轨道中的步长阶必整除 \\(d\\)。公式还给出共同素数幂的确切指数。证明覆盖所有素数与所有冻结参数，无须扩大素数面板。"
  }
 ]
}
```

## PR #1919: Count normalized H91 determinant certificates via unit-orbit uniqueness
https://github.com/Samsen879/a303656/pull/1919 | head 664dae5462ab | created 2026-12-01 | disputed fields: polarity

Main document: `analysis/analysis/h91_canonical_count_wave194/theorem.md`

```text
**有界行列式判据可以精确计数。** 对任意非零偶数 \(Z\)，每一个无序正整数两平方表示，恰对应一个满足下列条件的整数对 \((D,J)\)：
\[
T=50Z^2+9,\qquad
\frac T{11}<D\le\left\lfloor\frac T2\right\rfloor,\qquad
J>0,\quad J^2=11D^2-TD-1,\quad
D\equiv2,\ J\equiv0\pmod5.
\]
原有区间已经选出了唯一代表，无需再加约化剪枝。

在一条真实冻结子轨道上，我复验了 \((6829,7793,9421)\) 的原 \(W\) 赋值恒为 \((3,1,1)\)。因此这条子轨道上，**规范 \((D,J)\) 的数量必为零或八的正倍数**。这给任何声称完整的有界搜索提供了计数校验。九个受保护整数正项、全部 47 个负门和 \(e=73\) 原否决均已重跑。第十个受保护整数正项仍未知。

### 唯一代表的证明

沿用行列式 \(-11\) 的形式，将整数表示 \(W=a^2+b^2\) 写成
\[
M=\tfrac12\begin{pmatrix}T+5a&5b\\5b&T-5a\end{pmatrix}
 =U^T\operatorname{diag}(-1,11)U,\qquad U\in\mathrm{SL}_2(\mathbf Z),
\]
其中 \(a\) 奇、\(b\) 偶。上轮的整同余下降和模 \(8\) 排除给出这个负号类。\(U\) 的两行范数及内积依次为 \(R,D,J\)，满足 \(R=11D-T,\ RD-J^2=1\)。标量条件 \(M\equiv2I\bmod5\) 恰是 \(D\equiv2,\ J\equiv0\bmod5\)。

这个形式的保行列式整自同构由 \(-I\) 与
\[
H=\begin{pmatrix}10&33\\3&10\end{pmatrix}
\]
生成。事实上，自同构的第一列 \((a,b)\) 满足 \(a^2-11b^2=1\)，正交和行列式一把第二列唯一确定为 \((11b,a)\)。最小大于一的正单位是 \(10+3\sqrt{11}\)，因为 \(b=1,2\) 分别要求 \(a^2=12,45\)，而 \(b=3\) 给出 \(a=10\)。除以它的幂即可约化任意正单位。

沿 \(H^k U\)，底行范数具有形式 \(A\varepsilon^{2k}+B\varepsilon^{-2k}+T/22\)，其中 \(A,B>0\)、\(\varepsilon=10+3\sqrt{11}\)，所以是严格凸序列。两个相邻范数为 \(199D\pm60J-9T\)。在有界判据的区间内，\(198D-9T>0\)，且
\[
(198D-9T)^2-3600J^2
=(T-2D)(198D+81T)+3600>0.
\]
因此两个相邻范数均严格大于 \(D\)。上轮的平衡构造保证每个表示都能进入这个区间，严格凸性则保证只能进入一次。

右乘整正交矩阵保留行 Gram 矩阵。若右乘矩阵的行列式为 \(-1\)，可用左侧反射恢复行列式一，这只改变 \(J\) 的符号并反转单位轨道。故取 \(J>0\) 精确消去该二义性。反过来，相同的 \(R,D,J\) 使两个 \(U\) 只差一个右侧整正交矩阵，因而给出同一个无序绝对值表示。任一合格 \((D,J)\) 都能用 \(\gcd_{\mathbf Z[i]}(D,J-i)\) 重构 \(U\)，而模 \(5\)
```

**pass1**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "canonical determinant counts",
 "headline": "Negative Pell-unit orbit uniqueness gives a normalized determinant certificate count, and any nonzero count in the exhibited frozen phase is divisible by eight.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEUTRAL",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1911
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "valuation vector",
   "value": "(3,1,1)"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "Finite fixtures confirm the arithmetic; the general correspondence awaits independent proof audit.",
 "evidence": [
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "Proposes an exact normalized determinant-certificate count from the negative Pell-unit orbit and verifies a native CRT class where every nonzero output count is"
  },
  {
   "line": 10,
   "path": "analysis/analysis/h91_canonical_count_wave194/theorem.md",
   "quote": "因此这条子轨道上，**规范 \\((D,J)\\) 的数量必为零或八的正倍数**。这给任何声称完整的有界搜索提供了计数校验。九个受保护整数正项、全部 47 个负门和 \\(e=73\\) 原否决均已重跑。第十个受保护整数正项仍未知。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "normalized determinant certificate count",
 "headline": "Negative Pell-unit orbit uniqueness gives a one-to-one count of normalized determinant certificates and a multiple-of-eight constraint on a native suborbit.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1911
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "multiplicity",
   "value": "八"
  },
  {
   "name": "negative gates",
   "value": "47"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The arithmetic theorem is supplied and its proof audit is pending. The tenth positive remains open.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/h91_canonical_count_wave194/theorem.md",
   "quote": "**有界行列式判据可以精确计数。** 对任意非零偶数 \\(Z\\)，每一个无序正整数两平方表示，恰对应一个满足下列条件的整数对 \\((D,J)\\)："
  },
  {
   "line": 5,
   "path": "analysis/analysis/h91_canonical_count_wave194/theorem.md",
   "quote": "J>0,\\quad J^2=11D^2-TD-1,\\quad"
  },
  {
   "line": 10,
   "path": "analysis/analysis/h91_canonical_count_wave194/theorem.md",
   "quote": "在一条真实冻结子轨道上，我复验了 \\((6829,7793,9421)\\) 的原 \\(W\\) 赋值恒为 \\((3,1,1)\\)。因此这条子轨道上，**规范 \\((D,J)\\) 的数量必为零或八的正倍数**。这给任何声称完整的有界搜索提供了计数校验。九个受保护整数正项、全部 47 个负门和 \\(e=73\\) 原否决均已重跑。第十个受保护整数正项仍未知。"
  }
 ]
}
```

## PR #1933: Prove known-support uniqueness for the accepted five-row Fano slope
https://github.com/Samsen879/a303656/pull/1933 | head 56f1af701666 | created 2026-12-01 | disputed fields: route, polarity

Main document: `analysis/analysis/fano_known_support_uniqueness_wave198/theorem.md`

```text
**The accepted \(D=13\) target is the only target on its slope that keeps the five physical rows and uses only the known outgoing primes.** Every nonidentity ordinary-height exchange retaining those rows needs an incoming prime and an outgoing prime, each greater than **3,104,876**.

I also verified three distinct \(D=13\) companion slopes at ordinary height. Each has both exact integer norm coordinates, the original two heads, and all six inert tests. Their physical row sets are different.

| \(U\bmod 2^{32}\) | Physical Fano rows |
|---:|---|
| 1411479835 | 73, 29, 53 |
| 2492174555 | 73, 1181, 29 |
| 518975259 | 1181, 29, 53 |

The accepted five-row target remains \(U\equiv174009051\bmod2^{32}\). The companions use different slopes. Fixed \(\Xi\) is outside both results, and no sixth row was verified.

### The height-derived support obstruction

Orient the accepted trace pair \(XY=M\) with \(X\equiv1\pmod3\). An exchange \(a/b\) in lowest terms must satisfy \(a\mid Y,\ b\mid X,\ 3\nmid ab\). Put \(V=\lfloor\sqrt{2B^2+25}\rfloor\) and \(L,H=V\mp\lfloor\sqrt{V^2-M}\rfloor\). Ordinary height requires \(L\le Xa/b\le H\).

Put \(P=5\cdot13\cdot41\cdot8017\cdot92737=1981354289785\). The largest possible numerator for \(b\mid P\) is \(\lfloor PH/X\rfloor=9640257718011\). Its integer square root is \(R=3104876\). This is the bound relevant to whether that numerator can have two prime factors, counted with multiplicity.

The exact gcd certificate gives
\[
\gcd(Y/3^{43318},R!)=1,\qq
```

Claim-marker lines:
```text
analysis/analysis/fano_known_support_uniqueness_wave198/theorem.md:13: ### The height-derived support obstruction
```

**pass1**
```json
{
 "route": "ALGEBRAIC",
 "route_proposal": null,
 "subroute": "Fano known-support uniqueness",
 "headline": "The accepted five-row target is unique on its slope among exchanges using known outgoing factors, with any nontrivial row-preserving exchange requiring large primes on both sides.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1931
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "strict exchange prime threshold",
   "value": "3,104,876"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Three companion slopes independently supply different three-row profiles. The stronger threshold is scoped to retaining all five rows.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/fano_known_support_uniqueness_wave198/theorem.md",
   "quote": "**The accepted \\(D=13\\) target is the only target on its slope that keeps the five physical rows and uses only the known outgoing primes.** Every"
  },
  {
   "line": 3,
   "path": "analysis/analysis/fano_known_support_uniqueness_wave198/theorem.md",
   "quote": "I also verified three distinct \\(D=13\\) companion slopes at ordinary height."
  }
 ]
}
```

**pass2**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "five-row known-support uniqueness",
 "headline": "A nonidentity exchange on the accepted D=13 slope preserving five rows needs both incoming and outgoing primes above the explicit height threshold.",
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
   "name": "required prime threshold",
   "value": "3,104,876"
  },
  {
   "name": "companion slopes",
   "value": "three"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The principal result bars same-slope exchange from known support. Companion slopes have different three-row sets and do not supply a sixth row.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/fano_known_support_uniqueness_wave198/theorem.md",
   "quote": "**The accepted \\(D=13\\) target is the only target on its slope that keeps the five physical rows and uses only the known outgoing primes.** Every"
  },
  {
   "line": 3,
   "path": "analysis/analysis/fano_known_support_uniqueness_wave198/theorem.md",
   "quote": "I also verified three distinct \\(D=13\\) companion slopes at ordinary height. Each has both exact integer norm coordinates, the original two heads, and all six"
  }
 ]
}
```

## PR #1934: Exclude bounded rational anchors on the entire frozen H91 orbit
https://github.com/Samsen879/a303656/pull/1934 | head 0ccf77044913 | created 2026-12-01 | disputed fields: claim_type

Main document: `analysis/analysis/h91_rational_anchor_denominator_gate_wave198/theorem.md`

```text
**真实冻结轨道上的所有有理锚定参数 \(k\)，若既约分母不超过 \(26129\)，则全部排除。** 这里的锚定条件是 \(Q_k(1)\) 为有理平方，冻结提升条件是 \(Q_k(\gamma^{2(E+St)})\) 在 \(\mathbf Q(\sqrt{10})\) 中为平方。结论对每个整数 \(t\ge0\) 成立。

四个分裂素数的联合门有**精确**分母下界 \(26129\)。达到下界的唯一参数是 \(k=-44240/26129\)。它以分母含 \(53\) 的方式通过前四门，却在模 \(151\) 的两个分量同时失败。九个受保护整数正项、全部 47 个负门和 \(e=73\) 原否决均已重跑。第十个正项仍未知。

### 从实嵌入到完整分母枚举

记 \(V(x)=x^2+178x+1\)、\(P(x)=V(x)^2+17600x^2\)，则
\[
Q_k(x)= P(x)-(k+V(x))^2,\qquad Q_k(1)=50000-(k+180)^2.
\]
在真实冻结点 \(X=\gamma^{2(E+St)}\)，另一实嵌入把 \(X\) 送到 \(X^{-1}\)。若 \(Q_k(X)\) 在原实二次数域中为平方，便有 \(Q_k(X^{-1})\ge0\)。用
\[
0<\sqrt{P(z)}-V(z)\le8800z^2,\qquad z=X^{-1},
\]
得到
\[
-2-\frac{365}{X}<k<\frac{8800}{X^2}.
\]
冻结轨道上 \(X>10^{15}\)，所以既约分母不超过 \(26129\) 的候选只能在 \([-2,0]\)。两个端点均不满足锚定条件，故只需检查 \(-2<k<0\)。

圆 \((k+180)^2+y_0^2=50000\) 的有理参数化给出
\[
k=\frac{20(b^2-10ab-19a^2)}{a^2+b^2},\qquad
y_0=\frac{100(b^2+4ab-a^2)}{a^2+b^2},\qquad \gcd(a,b)=1.
\]
参数无穷远给出 \(k=-380\)，已在实区间外。令 \(q=a^2+b^2\)，\(N=20(q-10a(2a+b))\)。关键的完整性界是 **\(\gcd(N,q)\mid250\)**：

- 若素数 \(\ell\nmid10\) 同时整除 \(N,q\)，则 \(b\equiv-2a\bmod\ell\)，进而 \(q\equiv5a^2\not\equiv0\)，矛盾。
- \(v_2(q)\le1\)。若 \(v_5(q)\ge3\)，由 \(b\equiv\pm2a\bmod5\)，结合 \(q=(b+2a)(b-2a)+5a^2\)，可知 \(v_5(b+2a)\) 为零或一。因此 \(v_5(N)\le3\)。

所以对分母上界 \(B\)，枚举 \(a^2+b^2\le250B\) 即覆盖全部有理候选。

### 同一个 \(k\) 必须通过全部分量

对每个分裂素数，代码分别检查圆的锚值以及冻结 \(X\) 的两个分量。四个素数上 \(\gamma^{2S}\equiv1\)，所以门在全冻结轨道固定。对分母含 \(p\) 的参数，\(Q_k(X)/k^2\equiv-1\bmod p\)。因此这种分母在 \(p=53\) 可通过两个分量，在 \(79,83,107\) 则不可行。

| 累计门 | 最小既约分母 | 达到下界的唯一 \(k\) |
|---|---:|---:
```

**pass1**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "bounded rational anchor census",
 "headline": "A complete finite enumeration excludes every rational anchor up to the stated denominator on every frozen phase, including the unique four-gate extremizer.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1930
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "denominator cutoff",
   "value": "26129"
  },
  {
   "name": "last anchor",
   "value": "-44240/26129"
  },
  {
   "name": "extra veto prime",
   "value": "151"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The enumeration bounds anchor denominators, not orbit indices. Independent review is pending.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/analysis/h91_rational_anchor_denominator_gate_wave198/theorem.md",
   "quote": "四个分裂素数的联合门有**精确**分母下界 \\(26129\\)。达到下界的唯一参数是 \\(k=-44240/26129\\)。它以分母含 \\(53\\) 的方式通过前四门，却在模 \\(151\\) 的两个分量同时失败。九个受保护整数正项、全部 47 个负门和 \\(e=73\\) 原否决均已重跑。第十个正项仍未知。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "protected rational anchor denominators",
 "headline": "Every anchored rational parameter with reduced denominator at most 26129 fails on the full frozen H91 orbit, using four denominator gates and a fifth-prime veto.",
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
   "name": "denominator cutoff",
   "value": "26129"
  },
  {
   "name": "unique four-gate parameter",
   "value": "-44240/26129"
  },
  {
   "name": "fifth-prime veto",
   "value": "151"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The theorem uses a finite parameter enumeration and excludes the bounded rational construction at every frozen index.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/h91_rational_anchor_denominator_gate_wave198/theorem.md",
   "quote": "**真实冻结轨道上的所有有理锚定参数 \\(k\\)，若既约分母不超过 \\(26129\\)，则全部排除。** 这里的锚定条件是 \\(Q_k(1)\\) 为有理平方，冻结提升条件是 \\(Q_k(\\gamma^{2(E+St)})\\) 在 \\(\\mathbf Q(\\sqrt{10})\\) 中为平方。结论对每个整数 \\(t\\ge0\\) 成立。"
  },
  {
   "line": 3,
   "path": "analysis/analysis/h91_rational_anchor_denominator_gate_wave198/theorem.md",
   "quote": "四个分裂素数的联合门有**精确**分母下界 \\(26129\\)。达到下界的唯一参数是 \\(k=-44240/26129\\)。它以分母含 \\(53\\) 的方式通过前四门，却在模 \\(151\\) 的两个分量同时失败。九个受保护整数正项、全部 47 个负门和 \\(e=73\\) 原否决均已重跑。第十个正项仍未知。"
  }
 ]
}
```

## PR #1941: Remove one common root and bound the native all-inert projection change
https://github.com/Samsen879/a303656/pull/1941 | head bfe6fb818e04 | created 2026-12-01 | disputed fields: route

Main document: `analysis/analysis/native_common_root_selector_wave200/theorem.md`

```text
A native target restriction gives a **provably smaller, still positive all-inert projection**. On the original divided cell, discard the single residue \(n\equiv14\bmod43\) and keep the same labels. This retains \(42/43\) of the physical targets. The normalized limiting mixed projection decreases by **more than \(0.023248\)** and remains **greater than \(0.024035\)**. The comparison includes every omitted conductor and every prime-power digit.

The restriction also gives an exact reduction of the true residual covariance to the nonroot targets and 43 square-divided root branches. The sign of that residual remains open.

## Removing a common root without changing the other label laws

Keep the selected labels
\[
s=3^{1176i}+5^{d_0+10584j},\qquad d_0=8,\ 3536,
\]
in the two native height rectangles. Let \(C\) be the original short window on \(n\equiv r\bmod216\), \(r=71,179\), and \(n\equiv341\bmod343\). The counts \(U,V\) use the true Boolean tests \(b_2((n-s)/49)\). The argument also works when \(C\) is already restricted to any fixed \(19^a\)-cell. [Native height rectangles](https://github.com/Samsen879/a303656/pull/1819/files)

Both label families are identically \(14\bmod43\). Put \(p=43\) and
\[
 C^\times=C\cap\{n\not\equiv14\bmod p\}.
\]
On each retained residue the true one-label first moment is multiplied by \(1+1/p\), since the remainder is a \(p\)-unit. This multiplier is the same for every label in both families, so **normalizing by the new means leaves the other co
```

Claim-marker lines:
```text
analysis/analysis/native_common_root_selector_wave200/theorem.md:77: The projection comparison takes the physical-window limit for each fixed panel first, then the all-inert limit using the summable kernel tails. The finite residual identity needs no such interchange. Neither result determines the true cente
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "common-root deletion in all-inert projection",
 "headline": "Removing one common root at 43 retains 42/43 of targets while decreasing the limiting all-inert projected covariance; an exact decomposition isolates the 43 true divided root branches.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1938
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "retained target fraction",
   "value": "42/43"
  },
  {
   "name": "minimum covariance decrease",
   "value": "0.023248"
  },
  {
   "name": "retained covariance lower bound",
   "value": "0.024035"
  }
 ],
 "verification": "NONE",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The real residual sign on the retained cells is open. The comparison takes fixed-panel physical limits first.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/native_common_root_selector_wave200/theorem.md",
   "quote": "A native target restriction gives a **provably smaller, still positive all-inert projection**. On the original divided cell, discard the single residue \\(n\\equiv14\\bmod43\\) and keep the"
  },
  {
   "line": 3,
   "path": "analysis/analysis/native_common_root_selector_wave200/theorem.md",
   "quote": "The restriction also gives an exact reduction of the true residual covariance to the nonroot targets and 43 square-divided root branches. The sign of that"
  },
  {
   "line": 43,
   "path": "analysis/analysis/native_common_root_selector_wave200/theorem.md",
   "quote": "G_\\times>\\frac{21151}{880000}>0.024035,\\qquad"
  },
  {
   "line": 44,
   "path": "analysis/analysis/native_common_root_selector_wave200/theorem.md",
   "quote": "G_C-G_\\times>0.023248."
  }
 ]
}
```

**pass2**
```json
{
 "route": "BOOLEAN_SIEVE",
 "route_proposal": null,
 "subroute": "all-inert projected covariance restriction",
 "headline": "Removing one common-root residue preserves 42/43 of the native physical targets and strictly reduces the normalized limiting all-inert projection, which remains positive.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  1938
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "retained proportion",
   "value": "42/43"
  },
  {
   "name": "projection decrease exceeds",
   "value": "0.023248"
  },
  {
   "name": "remaining projection exceeds",
   "value": "0.024035"
  },
  {
   "name": "removed root residue",
   "value": "14"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Takes fixed-panel physical limits before the all-inert limit. The true residual sign is separately open.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/native_common_root_selector_wave200/theorem.md",
   "quote": "A native target restriction gives a **provably smaller, still positive all-inert projection**. On the original divided cell, discard the single residue \\(n\\equiv14\\bmod43\\) and keep the"
  },
  {
   "line": 3,
   "path": "analysis/analysis/native_common_root_selector_wave200/theorem.md",
   "quote": "The restriction also gives an exact reduction of the true residual covariance to the nonroot targets and 43 square-divided root branches. The sign of that"
  }
 ]
}
```

## PR #1981: Exclude one H91 anchor across a compressed 10^100-height window
https://github.com/Samsen879/a303656/pull/1981 | head a94ccbec67d7 | created 2026-12-01 | disputed fields: status

Main document: `analysis/analysis/h91_anchor_pell_orbit_integer_crossings_wave209/theorem.md`

```text
**The anchor \(172/181\) is excluded at every frozen height \(0\le t\le10^{100}\).** This includes \(t=0\) and all twenty heights in the previous spacing result. The original component tests at 79 pass for this anchor, but the required integer norm root cannot occur anywhere in this finite window.

The certificate reduces the norm equation to finitely many Pell orbits, encloses the required exponent in each orbit, and counts integer crossings by Euclidean floor sums. It neither expands the frozen Pell coordinates nor visits the heights individually.

### Reduction to finitely many Pell orbits

For \((a,b,H)=(172,181,24244)\), take
\[
 A=576655864,\qquad B=32680,\qquad C=11082992,
 \qquad P=AB,\quad J=C(A+B),\quad Q=(A-B)^2+C^2.
\]
Let \(\lambda=(19+6\sqrt{10})^{10}\), \(n=E+St\), and \(T=\lambda^n+\lambda^{-n}\). A square in the anchored equation requires
\[
 \nu^2=PT^2+JT+Q,\qquad \nu\in\mathbb Z.
\]
Completing the square gives
\[
 X^2-D\nu^2=N,\qquad
 X=\frac{2PT+J}{16}=8DT+\frac J{16},
\]
where
\[
 D=294454900555,\qquad N=61631268920033516934134736384.
\]

Choose a positive integral norm-one unit \(\epsilon=u+v\sqrt D>1\). Divide \(X+|\nu|\sqrt D\) by its integer content \(g\), so \(g^2\mid N\) and the remaining norm is \(m=N/g^2\). Multiplying by a power of \(\epsilon\) and allowing conjugation gives a primitive representative \(x+y\sqrt D\) in \([\sqrt m,\sqrt{m\epsilon}]\). Hence \(0<y\le\lfloor\sqrt{m(2u+1)}\rfloor\). The zero case would make \(N\) a square.

For each 
```

**pass1**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "anchored Pell height exclusion",
 "headline": "Generalized Pell orbit representatives and rational floor-sum crossing counts exclude the anchor 172/181 at every frozen height through 10^100.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPERSEDED",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [
  1985
 ],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "anchor",
   "value": "172/181"
  },
  {
   "name": "last height",
   "value": "10^{100}"
  },
  {
   "name": "candidate representatives",
   "value": "216"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The same-batch #1985 explicitly includes this anchor and excludes every frozen height by a different proof.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/h91_anchor_pell_orbit_integer_crossings_wave209/theorem.md",
   "quote": "**The anchor \\(172/181\\) is excluded at every frozen height \\(0\\le t\\le10^{100}\\).** This includes \\(t=0\\) and all twenty heights in the previous spacing result. The original"
  },
  {
   "line": 33,
   "path": "analysis/analysis/h91_anchor_pell_orbit_integer_crossings_wave209/theorem.md",
   "quote": "The fraction is reduced, so it is a continued-fraction convergent. This gives a complete finite enumeration by the denominator bound. The replay covers all 432"
  }
 ]
}
```

**pass2**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "bounded anchor Pell-orbit exclusion",
 "headline": "A complete generalized Pell representative list and rigorous log-crossing counts exclude the frozen anchor 172/181 at every integer height from zero through 10^100.",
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
   "name": "anchor",
   "value": "172/181"
  },
  {
   "name": "maximum frozen height",
   "value": "10^{100}"
  },
  {
   "name": "modular roots checked",
   "value": "432"
  },
  {
   "name": "candidate representatives",
   "value": "216"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Complete interval certificate for one named anchor. Root replay checks arithmetic while independent analytic proof review is pending.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/analysis/h91_anchor_pell_orbit_integer_crossings_wave209/theorem.md",
   "quote": "**The anchor \\(172/181\\) is excluded at every frozen height \\(0\\le t\\le10^{100}\\).** This includes \\(t=0\\) and all twenty heights in the previous spacing result. The original"
  },
  {
   "line": 3,
   "path": "analysis/analysis/h91_anchor_pell_orbit_integer_crossings_wave209/theorem.md",
   "quote": "The certificate reduces the norm equation to finitely many Pell orbits, encloses the required exponent in each orbit, and counts integer crossings by Euclidean floor"
  },
  {
   "line": 33,
   "path": "analysis/analysis/h91_anchor_pell_orbit_integer_crossings_wave209/theorem.md",
   "quote": "The fraction is reduced, so it is a continued-fraction convergent. This gives a complete finite enumeration by the denominator bound. The replay covers all 432"
  }
 ]
}
```

## PR #1990: Correct the native packet resonance for actual low progressions
https://github.com/Samsen879/a303656/pull/1990 | head a6d04a54a591 | created 2026-12-01 | disputed fields: polarity

Main document: `analysis/analysis/native-det-progression-scaled-resonance/README.md`

```text
# Correct the native packet resonance for actual low progressions

The simultaneous resonance survives the native low progressions. Expressed in the coordinates that actually enumerate those progressions, the line is **\(G=0,\ B=\Delta\)** for the base divisor term. The apparent restriction \(M\mid k_0\) from the unscaled frequency coordinates disappears. I verified a native packet hit with a nonzero completed coefficient on this line and \(k_0\not\equiv0\bmod M\).

The line can nevertheless be bounded below main order. With smooth cutoffs inside the original direction box, both original packet bands, and the same physical endpoint weight, I obtain the following bounds for the part of the exact coprimality expansion with progression multipliers at most \(X^{.01}\), uniformly over \(2\le f\le X^{.19}\):

| Completed terms | Absolute bound |
|---|---:|
| Simultaneous resonance | \(O_\epsilon(X^{.880+\epsilon})\) |
| Two one-resonance terms | \(O_\epsilon(X^{.860+\epsilon})\) |
| Term from both unit exclusions | \(O_\epsilon(X^{.840+\epsilon})\) |

These bounds concern signed sums of the completed terms. They give a power saving against \(Y/\log X\) in the original window range. The remaining coprimality terms prevent a bound for the full conductor interval.

### Progression-aware resonance

Write \(a=fg\), \(k=gk_0\), \(D=pq\) and \(A=aM\), with \((k_0,f)=1\). Keep \(p\in(X^{.27},X^{.28}]\), \(q\in(X^{.28},X^{.29}]\), and \((D,fMJ)=1\). The determinant phase in \(b\) has conduc
```

Claim-marker lines:
```text
analysis/analysis/native-det-progression-scaled-resonance/README.md:49: The three Kloosterman factors have unit inverse coefficients, so their combined bound is \(X^\epsilon\sqrt{fD}\). After the two completion normalizations and the packet factor \(1/D\), the bound per frequency, before the resonance multiplie
```

**pass1**
```json
{
 "route": "BOOLEAN_SIEVE",
 "route_proposal": null,
 "subroute": "progression-scaled simultaneous resonance correction",
 "headline": "Actual progression coordinates give a simultaneous resonance with k0 not divisible by M, refuting the apparent extra divisibility requirement and giving a small-multiplier signed bound.",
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
   "name": "maximum progression multiplier",
   "value": "X^{.01}"
  },
  {
   "name": "small-conductor endpoint",
   "value": "X^{.19}"
  },
  {
   "name": "literal nonzero resonance",
   "value": "Delta=B=1,G=0"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The counterexample to the old frequency restriction takes precedence over the accompanying scoped power savings.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/analysis/native-det-progression-scaled-resonance/README.md",
   "quote": "The simultaneous resonance survives the native low progressions. Expressed in the coordinates that actually enumerate those progressions, the line is **\\(G=0,\\ B=\\Delta\\)** for the base"
  },
  {
   "line": 36,
   "path": "analysis/analysis/native-det-progression-scaled-resonance/README.md",
   "quote": "This follows by converting the two dual frequencies back to the \\(g,b\\) coordinates, which multiplies them by \\(\\overline{Mj_0},\\overline{Me}\\), respectively, before applying the local resonance condition."
  },
  {
   "line": 43,
   "path": "analysis/analysis/native-det-progression-scaled-resonance/README.md",
   "quote": "the sum of squares is less than \\(D\\) if \\(Tej_0\\ll\\sqrt D\\) with a power margin. Thus simultaneous resonance forces \\(G=0,\\ B=e\\Delta\\). For \\(f\\le X^{.19}\\), \\(e,j_0\\le"
  }
 ]
}
```

**pass2**
```json
{
 "route": "BOOLEAN_SIEVE",
 "route_proposal": null,
 "subroute": "native low-progression packet resonance",
 "headline": "Correct progression coordinates recover a genuine simultaneous resonance line and permit signed savings for completed packets with small coprimality multipliers.",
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
   "name": "simultaneous bound exponent",
   "value": ".880"
  },
  {
   "name": "one-resonance exponent",
   "value": ".860"
  },
  {
   "name": "double exclusion exponent",
   "value": ".840"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The exact resonance correction is primary; analytic savings are argued on a truncated scope and await independent audit.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/analysis/native-det-progression-scaled-resonance/README.md",
   "quote": "The simultaneous resonance survives the native low progressions. Expressed in the coordinates that actually enumerate those progressions, the line is"
  },
  {
   "line": 13,
   "path": "analysis/analysis/native-det-progression-scaled-resonance/README.md",
   "quote": "These bounds concern signed sums of the completed terms. They give a power saving against \\(Y/\\log X\\) in the original"
  },
  {
   "line": 66,
   "path": "analysis/analysis/native-det-progression-scaled-resonance/README.md",
   "quote": "where \\(e,j_0\\le E\\). Here \\(\\tau(J)\\) and \\(\\sum_{e\\le E}1/e\\) enter \\(X^\\epsilon\\). The packet sums used are \\(\\sum D^{-1/2}\\ll X^{.285}\\), \\(\\sum(p+q)/\\sqrt D\\ll"
  }
 ]
}
```

## PR #2003: Certify four literal D=1 five-row Fano witnesses
https://github.com/Samsen879/a303656/pull/2003 | head 0f47fd9bc0de | created 2026-12-01 | disputed fields: status

Main document: `analysis/analysis/d1-literal-five-row-factor-exchange/README.md`

```text
# Certify four literal D=1 five-row Fano witnesses

**Four original-exponent \(D=1\) targets now pass five complete physical rows** \(\{73,1181,29,53,956353\}\). Each independently replays at \(H<n\le 2H\), with both heads, all 42 inert checks, and two actual integer Gaussian norm certificates at the original labels.

| \(U\bmod 2^{32}\) | Minus addresses | Plus exchange \((i,j,k)\) | Certified \(n/H\) interval |
|---:|---:|---:|---:|
| 2097339163 | 3294714, 17702807 | 13, 16, 20205 | \([1.9670,1.9671)\) |
| 4139063835 | 2383320, 19545621 | 3, 17, 20488 | \([1.1018,1.1019)\) |
| 3103411675 | 3734748, 2972934 | 3, 17, 20488 | \([1.0272,1.0273)\) |
| 3545903195 | 6650278, 9522086 | 3, 17, 20488 | \([1.3220,1.3221)\) |

These are new \(D=1\) witnesses. The earlier \(D=13\) five-row target and fixed \(\Xi\) remain separate.

### What guided the exchange

I checked each missing row at the 107 four-row addresses, allowing a unit-ratio change on one axis and freezing the other. The table counts addresses where the added row is attainable at its full \(p^2\) read on that axis, before requiring an actual divisor or height.

| Missing row | Addresses missing it | Minus axis | Plus axis |
|---:|---:|---:|---:|
| 73 | 11 | 11 | 2 |
| 1181 | 87 | 87 | 56 |
| 53 | 9 | 9 | 7 |
| 5501 | 107 | 7 | 78 |
| 956353 | 7 | 7 | 7 |
| 5301533 | 100 | 100 | 76 |

For an axis with factors \(x,y\) and frozen contribution \(T\), a unit ratio \(r\) changes the total to \(2U(r)=x^2r^2+y^2r^{-2}+T\). I solv
```

**pass1**
```json
{
 "route": "ALGEBRAIC",
 "route_proposal": null,
 "subroute": "D=1 physical Fano rows",
 "headline": "Exact factor exchanges construct four ordinary-height D=1 integers with the specified five physical rows, two Gaussian norms and all forty-two inert checks.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPERSEDED",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [
  2058
 ],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "verified witnesses",
   "value": "Four"
  },
  {
   "name": "inert checks per witness",
   "value": "42"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "#2058 explicitly supersedes the five-row existence record. The supplied checker verifies witness existence and controls but does not rerun the full six-shelf search.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/analysis/d1-literal-five-row-factor-exchange/README.md",
   "quote": "\\(\\{73,1181,29,53,956353\\}\\)"
  },
  {
   "line": 3,
   "path": "analysis/analysis/d1-literal-five-row-factor-exchange/README.md",
   "quote": "with both heads, all 42 inert checks"
  }
 ]
}
```

**pass2**
```json
{
 "route": "ALGEBRAIC",
 "route_proposal": null,
 "subroute": "D=1 literal five-row Fano witnesses",
 "headline": "Four original-exponent D=1 integer targets pass five full physical rows, both Gaussian norm conditions, both heads and all 42 inert checks.",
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
   "name": "complete physical rows",
   "value": "five"
  },
  {
   "name": "inert checks",
   "value": "42"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The standalone checker certifies the actual witnesses. The six-shelf discovery search is separate.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/analysis/d1-literal-five-row-factor-exchange/README.md",
   "quote": "**Four original-exponent \\(D=1\\) targets now pass five complete physical rows** \\(\\{73,1181,29,53,956353\\}\\). Each independently replays at \\(H<n\\le 2H\\), with both heads, all 42 inert checks, and"
  },
  {
   "line": 12,
   "path": "analysis/analysis/d1-literal-five-row-factor-exchange/README.md",
   "quote": "These are new \\(D=1\\) witnesses. The earlier \\(D=13\\) five-row target and fixed \\(\\Xi\\) remain separate."
  },
  {
   "line": 51,
   "path": "analysis/analysis/d1-literal-five-row-factor-exchange/README.md",
   "quote": "Run `python3 -I -B replay.py`. The standalone script verifies the four literal witnesses and inert-failing controls. It does not rerun the six-shelf search. Compare #1995."
  }
 ]
}
```

## PR #2011: Exclude a cubic integral part for the signed original word at 7
https://github.com/Samsen879/a303656/pull/2011 | head d6864085c29f | created 2026-12-01 | disputed fields: route, polarity

Main document: `analysis/analysis/septic-cubic-integral-signed-veto-seven/README.md`

```text
# Exclude a cubic integral part for the signed original word at 7

**The forced negative \(G\)-word excludes every septic with four nonintegral roots at \(7\).** The integral part would be cubic. The sign at the rational \(G\)-root near \(t\) forces that cubic’s reduction to contain \(X-2\), and none of the resulting reductions passes the three corrected character tests. This rules out the joint pattern of four nonintegral roots at both \(7\) and \(11\), even though a cubic integral part can pass the signed test at \(11\).

I verified two irreducible rational supports with the **same exact coefficient denominator** \(7^6 11^{12}\). Both pass the signed test at \(11\) and have ordinates and square sextic resultants at both primes. At \(7\), the support with two outer roots passes the signed tests, while the one with four fails. **The original \(T\) and \(C\) remain UNKNOWN.**

### Cubic exclusion at \(7\)

Strip the negative slopes and let \(B\) be the monic integral part. The outer components contribute principal units to every branch ratio. For the rational \(G\)-root \(\gamma_0\) with \(v_7(\gamma_0-t)=2\), the forced sign requires \(B(\gamma_0)/B(t)\) to be **negative square** in \(\mathbb Q_7\). If \(X-2\nmid \bar B\), that ratio is a principal unit. Since \(-1\) is nonsquare, this forces \(X-2\mid\bar B\).

If \(B\) is cubic, write
\[
\bar B=(X-2)^m U,\qquad 1\le m\le3,\quad U(2)\ne0.
\]
Any irreducible factor \(f\) of \(U\) at which \(\bar H\) is a nonsquare unit must o
```

Claim-marker lines:
```text
analysis/analysis/septic-cubic-integral-signed-veto-seven/README.md:5: I verified two irreducible rational supports with the **same exact coefficient denominator** \(7^6 11^{12}\). Both pass the signed test at \(11\) and have ordinates and square sextic resultants at both primes. At \(7\), the support with two
```

**pass1**
```json
{
 "route": "RANK7",
 "route_proposal": null,
 "subroute": "signed septic cubic reduction at seven",
 "headline": "Exhaustive corrected character tests at 7 eliminate the cubic integral parts of septics with four nonintegral roots; equal-denominator controls separate the surviving configurations.",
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
   "name": "common control denominator",
   "value": "7^6 11^{12}"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "This rules out part of the candidate septic support, not a global rational T or C.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/analysis/septic-cubic-integral-signed-veto-seven/README.md",
   "quote": "**The forced negative \\(G\\)-word excludes every septic with four nonintegral roots at \\(7\\).** The integral part would be cubic. The sign at the rational \\(G\\)-root"
  },
  {
   "line": 5,
   "path": "analysis/analysis/septic-cubic-integral-signed-veto-seven/README.md",
   "quote": "I verified two irreducible rational supports with the **same exact coefficient denominator** \\(7^6 11^{12}\\). Both pass the signed test at \\(11\\) and have ordinates and"
  },
  {
   "line": 34,
   "path": "analysis/analysis/septic-cubic-integral-signed-veto-seven/README.md",
   "quote": "Run `python3 -B replay.py` with SymPy and the included pinned input. Exact exhaustive reductions at 7 eliminate every cubic integral part required by four nonintegral"
  }
 ]
}
```

**pass2**
```json
{
 "route": "ALGEBRAIC",
 "route_proposal": null,
 "subroute": "septic integral-part signed obstruction",
 "headline": "Exhaustive local reductions show that the original signed septic condition at 7 forbids four outer roots, with matched examples separating this gate from the one at 11.",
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
   "name": "maximum outer roots at 7",
   "value": "two"
  },
  {
   "name": "maximum outer roots at 11",
   "value": "four"
  },
  {
   "name": "matched denominator",
   "value": "7^6 11^{12}"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The finite normalized cubic screen underlies a local obstruction to a named genus-16 support pattern. The global target is open.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/analysis/septic-cubic-integral-signed-veto-seven/README.md",
   "quote": "**The forced negative \\(G\\)-word excludes every septic with four nonintegral roots at \\(7\\).** The integral part would be cubic. The sign at the rational \\(G\\)-root"
  },
  {
   "line": 5,
   "path": "analysis/analysis/septic-cubic-integral-signed-veto-seven/README.md",
   "quote": "I verified two irreducible rational supports with the **same exact coefficient denominator** \\(7^6 11^{12}\\). Both pass the signed test at \\(11\\) and have ordinates and"
  },
  {
   "line": 34,
   "path": "analysis/analysis/septic-cubic-integral-signed-veto-seven/README.md",
   "quote": "Run `python3 -B replay.py` with SymPy and the included pinned input. Exact exhaustive reductions at 7 eliminate every cubic integral part required by four nonintegral"
  }
 ]
}
```

## PR #2028: Quantify exact periodic character savings for H91 collision chains
https://github.com/Samsen879/a303656/pull/2028 | head cb6a98d686a7 | created 2026-12-01 | disputed fields: claim_type, polarity

Main document: `analysis/analysis/h91-periodic-character-capacity/README.md`

```text
# Quantify exact periodic character savings for H91 collision chains

**A periodic character panel can remove at most one starting index from each frozen collision capacity when its period is at most \(R(E)+1\).** A literal four-prime panel attains that saving at the first pair and triple boundaries. It moves the first panel-admissible pair from \(B=F(0)\) to \(B+12\), and moves the first panel-admissible triple terminal by a 171-digit amount. Independent original-\(W\) checks exclude both new boundary candidates.

### Why a periodic panel has limited capacity savings

Use the exact successor lower bound from the spacing theorem:
\[
n_t=E+St,\qquad R(n)=\left\lfloor
\frac{\lfloor\sqrt{n/800}\rfloor-5}{6}\right\rfloor,\qquad
F(t)=t+1+\left\lfloor\frac{n_tR(n_t)}S\right\rfloor .
\]
Since \(R\) is nondecreasing and \(n_{t+1}-n_t=S\), we have
\[
F(t+1)-F(t)\ge D,\qquad D=R(E)+1.
\]

Consider any comparison panel of period \(P\le D\) that accepts pairs with identical residues modulo \(P\). This includes periodic character signatures with unknown entries. Let \(\Phi(t)\) be the first integer at least \(F(t)\) congruent to \(t\bmod P\). Then
\[
F(t)\le \Phi(t)\le F(t)+P-1\le F(t+1)-1.
\]
By induction, \(\Phi^j(t)\le F^j(t+1)-1\). All vertices of this chain have the same residue modulo \(P\), so all its comparisons pass.

Thus if spacing alone permits \(A_j(H)\) starting vertices for chains with \(j\) later members in \([0,H)\), **every one except possibly the last survives the panel
```

**pass1**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "periodic collision capacities",
 "headline": "Under the quadratic spacing cutoff, a short periodic panel saves at most one start per capacity and two original-value checks rule out the new boundary pair and triple.",
 "claim_type": "CONDITIONAL",
 "conditions": [
  "Quadratic spacing cutoff in #2022"
 ],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2022
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "joint period",
   "value": "182561435173"
  },
  {
   "name": "first pair shift",
   "value": "B+12"
  },
  {
   "name": "triple shift length",
   "unit": "digits",
   "value": "171"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The two boundary separators are arithmetic controls; the capacity conclusion still uses the spacing premise.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/analysis/h91-periodic-character-capacity/README.md",
   "quote": "**A periodic character panel can remove at most one starting index from each frozen collision capacity when its period is at most \\(R(E)+1\\).** A literal"
  },
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "Assuming earlier quadratic spacing #2022, a short-period panel can save at most one starting vertex per capacity. The exact four-prime panel and two independent separators"
  }
 ]
}
```

**pass2**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "periodic collision-capacity savings",
 "headline": "Given the earlier spacing theorem, a short-period character panel saves at most one starting index per capacity and extends two exact native exclusion boundaries.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2022
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "panel period",
   "value": "182561435173"
  },
  {
   "name": "new pair cutoff increment",
   "value": "12"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The proved spacing theorem is a dependency. Neither the new pair nor triple boundary shows recurrence at its successor.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/analysis/h91-periodic-character-capacity/README.md",
   "quote": "**A periodic character panel can remove at most one starting index from each frozen collision capacity when its period is at most \\(R(E)+1\\).** A literal"
  },
  {
   "line": 18,
   "path": "analysis/analysis/h91-periodic-character-capacity/README.md",
   "quote": "Consider any comparison panel of period \\(P\\le D\\) that accepts pairs with identical residues modulo \\(P\\). This includes periodic character signatures with unknown entries. Let"
  },
  {
   "line": 47,
   "path": "analysis/analysis/h91-periodic-character-capacity/README.md",
   "quote": "Therefore **all kernels are distinct through \\(B_1\\), inclusive**, and **maximum kernel multiplicity is at most two through \\(C_1\\), inclusive**. These conclusions use genuine arithmetic beyond"
  }
 ]
}
```

## PR #2097: Characterize optimal weighted prime selection and the next exact finite target
https://github.com/Samsen879/a303656/pull/2097 | head 1a0ee0292d76 | created 2026-12-01 | disputed fields: polarity

Main document: `analysis/weighted-mark-optimal-selection-and-conditional-107/README.md`

```text
# Exact fractional marked-prime selection with a genuine lattice budget

The exact prime-selection problem identifies what an advance beyond the \(2/3\) marked-tail exponent requires. It also gives a tighter Euler bound for asymmetric moduli. **I did not certify a lower onset than \(2^{2^{108}}\).** For \(s=107\), the exact finite gate would pass if the unselected marked sum were bounded by \(20.3\,x^{-2/3}\), where \(x=2^{107}\). The proved coefficient is \(26.3\) under the same modulus and soft-threshold budgets.

### Exact selection theorem

For each prime \(p>Z\), use its actual mixed-cofactor weight and log-modulus cost
\[
w_p=\frac{I(D_p)}{p-1},\qquad c_p=\log p,\qquad h_p=\frac{c_p}{w_p}.
\]
The factor \(I(D_p)\) retains the entire odd cofactor. Define \(A_Z(H)=\sum_{p>Z,\ h_p\le H}c_p\). With a log-modulus budget \(B\), the minimum residual over **fractional** prime selections is exactly
\[
\boxed{\displaystyle
E_Z^{\rm frac}(B)=\int_0^\infty\frac{(A_Z(H)-B)_+}{H^2}\,dH.}
\tag{1}
\]
Indeed, \(w_p=c_p\int_{h_p}^\infty H^{-2}\,dH\). Every selection leaves at least \((A_Z(H)-B)_+\) unselected log mass below \(H\). Selecting in increasing order of \(h_p\), with a fractional last prime if needed, realizes this bound at every \(H\). Rounding the last prime out preserves the modulus budget and adds at most its own weight.

In particular, every integer selection satisfies
\[
E_Z(B)\ge \frac{(A_Z(H)-B)_+}{H}.
\]
At \(H=\lambda B^{5/3}\), an exponent \(2/3+\epsilon\) therefore 
```

Claim-marker lines:
```text
analysis/weighted-mark-optimal-selection-and-conditional-107/README.md:31: Conversely, a uniform bound \(A_Z(H)\ll H^a\) with \(a<3/5\) is sufficient to improve the marked-tail exponent to \((1-a)/a>2/3\), by cutting at \(H\asymp B^{1/a}\) and applying (1). The current two-base estimate gives \(a=3/5\) even in thi
analysis/weighted-mark-optimal-selection-and-conditional-107/README.md:46: For example, \(Z=x/(\log x)^A\) with fixed \(A>0\) and \(B\asymp x\) makes this Euler charge \(O(\log\log x/\log x)\). The two LCM factors then use \(o(x)\) log budget. With \(W=\lfloor Z^\gamma\rfloor\), \(1/2<\gamma<1\), the valuation cha
analysis/weighted-mark-optimal-selection-and-conditional-107/README.md:54: would give a finite payment of **873,848,143 ticks**, including **30,971,482** for the signed mixed term. The resulting strict cap would be **224.202367126603 ppm**, below #2057’s original whole-window cap. I replayed this **conditional** g
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "weighted prime selection",
 "headline": "A fractional selection theorem expresses the optimal tail in terms of an integrated excess-cost profile. A separate exact 107 gate needs an unproved coefficient bound.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEUTRAL",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2057,
  2094
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "necessary input for tested 107 gate",
   "value": "20.3"
  },
  {
   "name": "conditional total payment",
   "unit": "ticks",
   "value": "873,848,143"
  },
  {
   "name": "conditional strict cap",
   "unit": "ppm",
   "value": "224.202367126603"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The proved fractional optimization is the main reusable result. The s=107 gate remains conditional on the missing unselected marked-tail estimate, and actual arithmetic need not saturate the packing bound.",
 "evidence": [
  {
   "line": 11,
   "path": "analysis/weighted-mark-optimal-selection-and-conditional-107/README.md",
   "quote": "the minimum residual over **fractional** prime selections is exactly"
  },
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "Independent conditional 107 gate specifies missing coefficient 20.3."
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "weighted mark selection and onset gate",
 "headline": "An exact fractional cost-profile formula characterizes optimal marked-prime selection and gives a separate conditional ledger for the next real onset.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2057
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "required coefficient",
   "value": "20.3"
  },
  {
   "name": "conditional payment ticks",
   "value": "873,848,143"
  },
  {
   "name": "conditional ceiling",
   "unit": "ppm",
   "value": "224.202367126603"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The optimization theorem is unconditional. The s=107 window conclusion requires the missing 20.3 marked-tail bound.",
 "evidence": [
  {
   "line": 11,
   "path": "analysis/weighted-mark-optimal-selection-and-conditional-107/README.md",
   "quote": "The factor \\(I(D_p)\\) retains the entire odd cofactor. Define \\(A_Z(H)=\\sum_{p>Z,\\ h_p\\le H}c_p\\). With a log-modulus budget \\(B\\), the minimum residual over **fractional** prime selections is"
  },
  {
   "line": 14,
   "path": "analysis/weighted-mark-optimal-selection-and-conditional-107/README.md",
   "quote": "E_Z^{\\rm frac}(B)=\\int_0^\\infty\\frac{(A_Z(H)-B)_+}{H^2}\\,dH.}"
  },
  {
   "line": 54,
   "path": "analysis/weighted-mark-optimal-selection-and-conditional-107/README.md",
   "quote": "would give a finite payment of **873,848,143 ticks**, including **30,971,482** for the signed mixed term. The resulting strict cap would be **224.202367126603 ppm**, below #2057’s"
  }
 ]
}
```

## PR #2098: Exclude a seventh physical D=1 row on 30 literal 36-block charts
https://github.com/Samsen879/a303656/pull/2098 | head 7ade767e53f5 | created 2026-12-01 | disputed fields: route, polarity

Main document: `analysis/d1-parity-coupled-seven-row-sieve-36-binary-stock/README.md`

```text
# A parity-coupled exact seven-row sieve on new D=1 divisor charts

**A parity-coupled product sieve excludes a seventh row in 30 new D=1 divisor charts covering \(2{,}061{,}584{,}302{,}080\) assignments.** The two large rows reduced the catalogue to 4,165 records. The remaining rows eliminated all of them before full integer reconstruction was needed. A separate exact pass found four integers satisfying both large prime-square rows. Two also satisfied all 42 inert conditions, and the better of those had three physical rows.

The charts use the ten #2058 minus cuts and the three literal #2058 plus divisors at the boundary phase. On the minus side I varied the **last 36 binary blocks** of the frozen 48-block stock, keeping every outside factor fixed. I chose the reciprocal representative with \(v_2(a)=1\), so the ten cuts are distinct and each mask has a unique physical divisor. This is a different search from the 800-pair gcd/lcm catalogue. I rebuilt all ten #2058 witnesses as controls. [Pinned #2058 receipts](https://github.com/Samsen879/a303656/blob/83bf0a5a88a1dc552b92d7536c526c4422039e70/analysis/analysis/d1_literal_ten_six_row_witnesses/ten-receipts.json)

### The product sieve

Write \(A_0=A/3^{22610}\), \(a=cm3^k\), and \(b=A/a\), where \(c\) is a fixed cut and \(m\) is the product selected by a 36-bit mask. Fix the literal boundary divisor \(d\) on the plus side and put \(R=d^2+(S/d)^2\). At a physical row prime \(p\), passing modulo \(p^2\) first requires \(2U\equiv\
```

**pass1**
```json
{
 "route": "NATIVE_MISC",
 "route_proposal": null,
 "subroute": "D=1 plus-boundary block charts",
 "headline": "A parity-coupled meet-in-the-middle sieve eliminates a seventh physical row throughout the 30 pinned charts obtained by varying the final 36 minus blocks.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2058
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "charts",
   "value": "30"
  },
  {
   "name": "two-large-row quotient records",
   "value": "4,165"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The four literal two-large-row controls and the exclusion apply to the specified stock.",
 "evidence": [
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "Exact meet-in-the-middle eliminates all assignments in the specified 30×2^36 charts"
  },
  {
   "line": 3,
   "path": "analysis/d1-parity-coupled-seven-row-sieve-36-binary-stock/README.md",
   "quote": "The two large rows reduced the catalogue to 4,165 records."
  }
 ]
}
```

**pass2**
```json
{
 "route": "ALGEBRAIC",
 "route_proposal": null,
 "subroute": "D=1 physical seven-row chart exhaustion",
 "headline": "A parity-coupled meet-in-the-middle replay excludes any seventh physical row among 30 specified D=1 divisor charts, while rebuilding actual partial survivors.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2058
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "charts",
   "value": "30"
  },
  {
   "name": "assignments",
   "value": "2{,}061{,}584{,}302{,}080"
  },
  {
   "name": "two-large-row records",
   "value": "4,165"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The result exhausts the declared binary stock charts only. The construction of a seventh row remains open.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/d1-parity-coupled-seven-row-sieve-36-binary-stock/README.md",
   "quote": "**A parity-coupled product sieve excludes a seventh row in 30 new D=1 divisor charts covering \\(2{,}061{,}584{,}302{,}080\\) assignments.** The two large rows reduced the catalogue to"
  },
  {
   "line": 5,
   "path": "analysis/d1-parity-coupled-seven-row-sieve-36-binary-stock/README.md",
   "quote": "The charts use the ten #2058 minus cuts and the three literal #2058 plus divisors at the boundary phase. On the minus side I varied"
  },
  {
   "line": 46,
   "path": "analysis/d1-parity-coupled-seven-row-sieve-36-binary-stock/README.md",
   "quote": "Run `python3 -I -B verify.py ten-receipts.json` with SymPy. This standalone replay reconstructs the defined block stock from exact cyclotomic/GCD operations, solves all nonzero quadratic target"
  }
 ]
}
```

## PR #2149: Certify the literal N3 residual factorization and exclude specific prime-power multipliers
https://github.com/Samsen879/a303656/pull/2149 | head 969a58dd52ab | created 2026-12-01 | disputed fields: claim_type, polarity

Main document: `analysis/literal-C-prime-power-bridge-exclusions/README.md`

```text
**No primitive N3 bridge point has \(k=17^j\) for any \(j\ge1\). Nor can \(k\) be a power of any prime dividing the literal residual \(r\).** This is a finite integer obstruction for the joint signed bridge. It does not require factoring \(C\), which remains **UNKNOWN**.

### Exact reduction to a divisor and a square

Write \(L=n+r\). For \(k=\ell^j\), primitivity gives \(\ell\nmid U\). Thus all of \(\ell^j\) lies on one side of
\[
(W-U)(W+U)=rk.
\]
Choose the signs of \(W,U\) so that \(W>0\) and \(W+U\) contains \(k\). Then, for a positive divisor \(d\mid r\),
\[
W+U=dk,\qquad W-U=r/d,\qquad \ell\nmid r/d.
\]
The remaining equation is the exact square test
\[
V^2=nk-\left(\frac{dk-r/d}{2}\right)^2.
\]
Conversely, a nonnegative square in this test gives a primitive integer solution. A common prime of \(U,V,W\) would have its square divide \(k\), since \(\gcd(n,r)=1\). The only candidate is \(\ell\), which cannot divide \(W-U=r/d\).

Two restrictions make the test finite and small. Since \(W^2+V^2=Lk\), we have \(dk\le2\sqrt{Lk}\), hence \(k\le4L\). Also \(8\mid U\) and \(7\mid U\) by the exact valuations of \(nk\) at 2 and 7, so
\[
dk\equiv r/d\pmod{112}.
\]
The previously proved local tests at 2 and 7 require \(j\) odd and \(\ell\equiv17,33,41\pmod{56}\). This computation uses no additional exclusions at 3 or 5 and assumes nothing about the unknown inert divisors of \(C\).

### Literal certificate

I certified the complete factorization of the 206-bit residual:
\[
r=3\cdot37
```

Claim-marker lines:
```text
analysis/literal-C-prime-power-bridge-exclusions/README.md:1: **No primitive N3 bridge point has \(k=17^j\) for any \(j\ge1\). Nor can \(k\) be a power of any prime dividing the literal residual \(r\).** This is a finite integer obstruction for the joint signed bridge. It does not require factoring \(
```

**pass1**
```json
{
 "route": "N_SERIES",
 "route_proposal": null,
 "subroute": "N3 prime-power multiplier exclusion",
 "headline": "A certified factorization of the residual and a bounded exact square test exclude all positive powers of seventeen and powers of primes dividing the residual.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2141,
  2146
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "residual length",
   "unit": "bits",
   "value": "206"
  },
  {
   "name": "finite multiplier cap",
   "value": "4L"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The nominally unbounded prime-power family reduces to a finite test. The factored integer is the residual, distinct from C.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/literal-C-prime-power-bridge-exclusions/README.md",
   "quote": "\\(k=17^j\\) for any \\(j\\ge1\\)."
  },
  {
   "line": 19,
   "path": "analysis/literal-C-prime-power-bridge-exclusions/README.md",
   "quote": "hence \\(k\\le4L\\)."
  }
 ]
}
```

**pass2**
```json
{
 "route": "N_SERIES",
 "route_proposal": null,
 "subroute": "N3 bridge prime-power exclusion",
 "headline": "Complete residual factorization eliminates primitive N3 bridge multipliers that are powers of 17 or powers of any prime dividing that residual.",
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
   "name": "excluded multiplier prime",
   "value": "17"
  },
  {
   "name": "factored residual size",
   "unit": "bits",
   "value": "206"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The checker certifies a finite factorization used in an argument covering arbitrary exponents. The original C is not factored or decided.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/literal-C-prime-power-bridge-exclusions/README.md",
   "quote": "**No primitive N3 bridge point has \\(k=17^j\\) for any \\(j\\ge1\\). Nor can \\(k\\) be a power of any prime dividing the literal residual \\(r\\).** This"
  },
  {
   "line": 46,
   "path": "analysis/literal-C-prime-power-bridge-exclusions/README.md",
   "quote": "Run `python3 -I -B verify.py` for the exact certificate and finite controls."
  }
 ]
}
```

## PR #2152: N3: certify a periodic obstruction for a complete two-prime bridge family
https://github.com/Samsen879/a303656/pull/2152 | head 5dcbe1347de8 | created 2026-12-01 | disputed fields: status, claim_type

Main document: `analysis/n3-periodic-opposite-41-67362697/README.md`

```text
**The entire opposite-assignment family \(k=41^a67362697^b\), \(a,b\ge1\), is excluded on the literal N3 bridge.** The certificate is periodic in both exponents and uses no height bound. Together with the previously verified same-side and single-prime exclusions, this rules out every multiplier supported on \(\{41,67362697\}\). **Literal \(C\) remains UNKNOWN.**

### Periodic obstruction

Set \(p=41,\ q=67362697\) and orient the coprime factors so that
\[
X=W-U=d p^a,\qquad Y=W+U=e q^b,\qquad de=r.
\]
Here \(p\mid d\) and \(q\mid e\). This preserves the full prime-power assignment, including the copies of \(p,q\) already in \(r\). The other requirement is the exact square equation
\[
4V^2=4n p^a q^b-(d p^a-e q^b)^2.
\]

The local conditions already proved give \(a+b\) odd and \(X\equiv Y\bmod112\). Since both bases are \(9\bmod16\) and \(r\equiv1\bmod16\), these force \(d^2\equiv9\bmod16\). Exactly eight of the oriented divisors remain.

For each screening modulus \(m\), the replay verifies \(p^M\equiv q^M\equiv1\bmod m\) for the applicable period \(M\). It then requires the right-hand side of the square equation to lie in \(\{4v^2\bmod m\}\). Every positive exponent, including a positive multiple of \(M\), is represented in the finite residue grid.

| Exponent period | Surviving pairs, summed over all eight divisors |
|---:|---:|
| 2520 | 76 |
| 5040 | 6 |
| 15120 | 0 |

At period 5040, only two divisors remain, with three exponent pairs each. Lifting each pair to period 151
```

Claim-marker lines:
```text
analysis/n3-periodic-opposite-41-67362697/README.md:1: **The entire opposite-assignment family \(k=41^a67362697^b\), \(a,b\ge1\), is excluded on the literal N3 bridge.** The certificate is periodic in both exponents and uses no height bound. Together with the previously verified same-side and s
analysis/n3-periodic-opposite-41-67362697/README.md:3: ### Periodic obstruction
analysis/n3-periodic-opposite-41-67362697/README.md:24: At period 5040, only two divisors remain, with three exponent pairs each. Lifting each pair to period 15120 gives 54 classes. The single modulus **109** rejects all 54. This is an integer obstruction to the specified orientation family. It 
```

**pass1**
```json
{
 "route": "N_SERIES",
 "route_proposal": null,
 "subroute": "N3 opposite pair periodic cover",
 "headline": "A finite period sieve rejects all positive exponents of the opposite-assignment pair 41 and 67362697 on the literal N3 norm bridge.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPERSEDED",
 "depends_on_prs": [
  2146,
  2149
 ],
 "supersedes": [],
 "superseded_by": [
  2158
 ],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "closing period",
   "value": "15120"
  },
  {
   "name": "last lifted classes",
   "value": "54"
  },
  {
   "name": "closing modulus",
   "value": "109"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "A failure of this witness-construction family, with literal C unresolved. #2158 supplies a shorter independent cover for the same pair.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/n3-periodic-opposite-41-67362697/README.md",
   "quote": "The certificate is periodic in both exponents and uses no height bound."
  },
  {
   "line": 22,
   "path": "analysis/n3-periodic-opposite-41-67362697/README.md",
   "quote": "| 15120 | 0 |"
  },
  {
   "line": 24,
   "path": "analysis/n3-periodic-opposite-41-67362697/README.md",
   "quote": "The single modulus **109** rejects all 54."
  }
 ]
}
```

**pass2**
```json
{
 "route": "N_SERIES",
 "route_proposal": null,
 "subroute": "N3 opposite-assignment periodic obstruction",
 "headline": "A periodic exact screen excludes all positive exponents of 41 and 67362697 assigned to opposite sides of the literal bridge, without a height cutoff.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2146,
  2149,
  2151
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "first prime",
   "value": "41"
  },
  {
   "name": "second prime",
   "value": "67362697"
  },
  {
   "name": "last filter modulus",
   "value": "109"
  },
  {
   "name": "terminal exponent period",
   "value": "15120"
  },
  {
   "name": "last lifted classes",
   "value": "54"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Finite residue-grid certificates cover every positive exponent in this orientation. Earlier orientations are needed for the combined two-prime multiplier exclusion.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/n3-periodic-opposite-41-67362697/README.md",
   "quote": "**The entire opposite-assignment family \\(k=41^a67362697^b\\), \\(a,b\\ge1\\), is excluded on the literal N3 bridge.** The certificate is periodic in both exponents and uses no height bound."
  },
  {
   "line": 16,
   "path": "analysis/n3-periodic-opposite-41-67362697/README.md",
   "quote": "For each screening modulus \\(m\\), the replay verifies \\(p^M\\equiv q^M\\equiv1\\bmod m\\) for the applicable period \\(M\\). It then requires the right-hand side of the square"
  },
  {
   "line": 24,
   "path": "analysis/n3-periodic-opposite-41-67362697/README.md",
   "quote": "At period 5040, only two divisors remain, with three exponent pairs each. Lifting each pair to period 15120 gives 54 classes. The single modulus **109**"
  }
 ]
}
```

## PR #2166: N4: prove a growing split-prime screen still loses the physical signed main term
https://github.com/Samsen879/a303656/pull/2166 | head 191cf00ca5c8 | created 2026-12-01 | disputed fields: route

Main document: `analysis/n4-growing-split-screen-switch-obstruction/README.md`

```text
A growing split-prime screen still misses the leading signed term, **even if it tests squarefreeness at every prime**. On the native cell, I get this obstruction uniformly for split-prime cutoffs
\[
 z\le \exp\!\left(c\frac{\log X}{\log\log X}\right)
\]
for an explicit \(c>0\) depending on the exponent box and the requested log saving. The proof uses exact two-sided divisor switching. It gives cancellation for the screened physical sum in omitted boxes, but leaves the physical sum with **full inert support** there open.

## Growing-screen limit

Keep \(W=695533608,\ a=644012603,\ s=3^{10}+5^8,\ t=3^{12}+5^8\), and \(X/\log^C X\le Y\le X\). Both remainders are units modulo \(W\) and are \(1\bmod4\). Their gcd is one at every physical point, since \(t-s=2^3 3^{10}\) and the cell excludes both primes from the remainders.

Put
\[
 F_z(m)=\mu^2(m)\mathbf1_{\{p\mid m,\ p\equiv1\ (4)\ \Rightarrow\ p>z\}}.
\]
For a fixed exponent box \(\mathcal B=(\alpha_0,\alpha_1]\times(\beta_0,\beta_1]\) strictly inside \(0<\alpha,\beta<1,\ \alpha+\beta>1\), replace the two inert Möbius coefficients by \(\chi_4(u)F_z(u)\), \(\chi_4(v)F_z(v)\). For every fixed \(A>0\), the resulting **physical** sum over \(N\in(X,X+Y]\) in the cell and its actual divisor pairs in \(\mathcal B\) is
\[
 O_{\mathcal B,A,C}\!\left(\frac{Y}{W(\log X)^A}\right)
\]
uniformly in the stated range of \(z\).

For explicit choices, set
\[
 \gamma=\min(\alpha_0+\beta_0-1,\ 1-\max(\alpha_1,\beta_1),\ 1/2),\quad
 \eta=\gamma/10,\
```

Claim-marker lines:
```text
analysis/n4-growing-split-screen-switch-obstruction/README.md:1: A growing split-prime screen still misses the leading signed term, **even if it tests squarefreeness at every prime**. On the native cell, I get this obstruction uniformly for split-prime cutoffs
analysis/n4-growing-split-screen-switch-obstruction/README.md:15: For a fixed exponent box \(\mathcal B=(\alpha_0,\alpha_1]\times(\beta_0,\beta_1]\) strictly inside \(0<\alpha,\beta<1,\ \alpha+\beta>1\), replace the two inert Möbius coefficients by \(\chi_4(u)F_z(u)\), \(\chi_4(v)F_z(v)\). For every fixed
```

**pass1**
```json
{
 "route": "BOOLEAN_SIEVE",
 "route_proposal": null,
 "subroute": "growing split-prime screen barrier",
 "headline": "Even full squarefreeness plus a growing initial split-prime screen cancels the physical sum and misses the native signed main term on covered boxes.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2164
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The growing screen allows the stated exp(c log X/log log X) range. For omitted boxes the result controls the screened sum alone. Full literal-support physical mass remains open there.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/n4-growing-split-screen-switch-obstruction/README.md",
   "quote": "A growing split-prime screen still misses the leading signed term,"
  },
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "It misses the true signed main term on the covered boxes."
  }
 ]
}
```

**pass2**
```json
{
 "route": "N_SERIES",
 "route_proposal": null,
 "subroute": "N4 growing split-prime screen",
 "headline": "Even a growing split-prime screen with full squarefreeness loses the whole physical signed main term in the covered native switch boxes.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2164
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The actual inert-support sum in omitted boxes is open.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/n4-growing-split-screen-switch-obstruction/README.md",
   "quote": "A growing split-prime screen still misses the leading signed term, **even if it tests squarefreeness at every prime**. On the native cell, I get this"
  },
  {
   "line": 3,
   "path": "analysis/n4-growing-split-screen-switch-obstruction/README.md",
   "quote": "z\\le \\exp\\!\\left(c\\frac{\\log X}{\\log\\log X}\\right)"
  },
  {
   "line": 28,
   "path": "analysis/n4-growing-split-screen-switch-obstruction/README.md",
   "quote": "On a covered box, the actual inert-support sum has a positive leading term of order \\(Y/(W\\log X)\\). Thus replacing full support by this growing screen"
  }
 ]
}
```

## PR #2202: A303656 tool: characterize the optimal modulus for bounded two-square residuals
https://github.com/Samsen879/a303656/pull/2202 | head 6422709f1723 | created 2026-12-01 | disputed fields: polarity

Main document: `analysis/local-height-optimal-two-square-modulus/README.md`

```text
A single modulus can certify every physically admissible exponent pair in A303656. I derived the **exact least modulus for a given residual height bound**. I also found a fixed-\(d\) counterexample to extracting bounded exponents from compatibility at every finite modulus. The exponent convention is \(a,b,c,d\ge0\), with \(a\le b\). [OEIS A303656](https://oeis.org/A303656)

## The sharp modulus-height bridge

For a positive modulus \(M\), put \(e=v_2(M)\). For each prime \(p\equiv3\bmod4\), define
\[
B_p=p^{\,2\lfloor v_p(M)/2\rfloor+1}.
\]
Let \(B_1<B_2\) be the two smallest of these values. Then the **least positive integer that is a sum of two squares modulo \(M\) but fails over the integers** is exactly
\[
\boxed{\min\!\left(B_1B_2,\;2^{\max(0,e-1)}B_1\right).}
\]

At an inert prime \(p\), an odd valuation is invisible modulo \(p^{v_p(M)}\) exactly when it is at least \(v_p(M)\). Thus \(B_p\) is the first invisible odd power. At \(2\), a number of valuation \(t\) and odd part \(3\bmod4\) passes modulo \(2^e\) exactly when \(t\ge e-1\). In that case the residue is either zero or the residue of \(2^t\). Odd units \(1\bmod4\) are local sums of two squares: use a square root of the unit or of the unit minus \(4\), according to its residue modulo \(8\).

A positive integer that fails Fermat’s two-square criterion has a nonempty set of inert primes of odd valuation. If that set has even size, its two smallest possible invisible contributions cost at least \(B_1B_2\). If it has 
```

Claim-marker lines:
```text
analysis/local-height-optimal-two-square-modulus/README.md:1: A single modulus can certify every physically admissible exponent pair in A303656. I derived the **exact least modulus for a given residual height bound**. I also found a fixed-\(d\) counterexample to extracting bounded exponents from compa
```

**pass1**
```json
{
 "route": "POINTWISE",
 "route_proposal": null,
 "subroute": "height-optimal two-square modulus",
 "headline": "A sharp first-false-positive formula determines a least detecting modulus at bounded residual height and gives a fixed-exponent compactness counterexample.",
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
 "confidence": "MEDIUM",
 "notes": "The physical height formula is exact. The negative control rules out inferring bounded fixed-d exponents from finite modular compatibility; it is not a conjecture counterexample.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/local-height-optimal-two-square-modulus/README.md",
   "quote": "A single modulus can certify every physically admissible exponent pair in A303656. I derived the **exact least modulus for a given residual height bound**. I"
  },
  {
   "line": 9,
   "path": "analysis/local-height-optimal-two-square-modulus/README.md",
   "quote": "Let \\(B_1<B_2\\) be the two smallest of these values. Then the **least positive integer that is a sum of two squares modulo \\(M\\) but fails"
  }
 ]
}
```

**pass2**
```json
{
 "route": "POINTWISE",
 "route_proposal": null,
 "subroute": "optimal modulus at bounded height",
 "headline": "An exact first-false-positive formula gives the least modulus that detects all nonnorm residuals up to a chosen actual height ceiling.",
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
   "name": "escaping fixed-d target",
   "value": "386"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The modulus characterization is a pointwise reduction with actual height gates. Unrestricted local exponent escape is a secondary negative control.",
 "evidence": [
  {
   "line": 11,
   "path": "analysis/local-height-optimal-two-square-modulus/README.md",
   "quote": "\\boxed{\\min\\!\\left(B_1B_2,\\;2^{\\max(0,e-1)}B_1\\right).}"
  },
  {
   "line": 24,
   "path": "analysis/local-height-optimal-two-square-modulus/README.md",
   "quote": "The least modulus detecting all residuals through"
  },
  {
   "line": 37,
   "path": "analysis/local-height-optimal-two-square-modulus/README.md",
   "quote": "pin"
  }
 ]
}
```

