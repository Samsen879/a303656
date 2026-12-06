# A split-prime obstruction from the original negative-Pell norm equation

**字面 \(h=330\) 的负号原范数分支已排除，对全部冻结索引 \(k\) 成立。** 同一证明排除无限子族
\[
h\equiv330\pmod{797940}
\]
，它包含在原 \(h\equiv330\pmod{1980}\) 的保护窗口内。障碍来自一个分裂素数和原范数等式的联动。只保留负 Pell 方程与 \(5\mid V\) 时，字面 \(h=330\) 的可解性仍未判定。

## 字面 \(h=330\) 的整类排除

写 \(q=79^h,\ N=2q-1,\ a=A/q^2\)。负号整数命中要求
\[
V^2-NW^2=-1,\qquad V^2+4VW+5W^2=5a,\qquad 5\mid V.
\]
前两式给出新的精确恒等式
\[
\boxed{25a+1=(5W+2V)^2+NW^2.}
\]
因此，任一素数 \(\ell\mid N\) 都要求 \(25a+1\) 在模 \(\ell\) 下是平方或零。这条门也能使用分裂素数。

字面 \(h=330\) 的所需因子由一个整块 gcd 给出：
\[
\gcd(2^{403}+1,\ 2\cdot79^{330}-1)=6449.
\]
\(6449\) 是素数，且 \(6449\equiv1\bmod4\)。在该处，\(-1\) 有平方根，因而负 Pell 方程自身没有模 \(\ell\) 障碍。关键是**原冻结步进在这一处恒等**：
\[
\beta^{2R}\equiv1183+3675\sqrt{250},\qquad
\beta^{2M}\equiv1\pmod{6449}.
\]
所以每个原冻结 \(k\) 都给出 \(U=Z/3\equiv1225\)、\(A\equiv4731\bmod6449\)。又因 \(q\equiv3225\equiv1/2\bmod6449\)，有
\[
a\equiv6026,\qquad 25a+1\equiv2324\pmod{6449}.
\]
Euler 检验给出 \(2324^{3224}\equiv-1\bmod6449\)，与新恒等式冲突。

\(79\) 模 \(6449\) 的精确阶为 \(1612\)。上述证明因此适用于所有 \(h\equiv330\bmod1612\)。与原保护窗口合并就得到所报的 \(797940\) 周期。这只用了一个由字面判别数导出的分裂因子。

## 独立的负 Pell 与 \(5\) 整数门测试

对偶数 \(h\)，\(N\equiv1\bmod5\)。令 \(\ell(D)\) 表示 \(\sqrt D\) 的简单连分数周期长度。则有精确等价
\[
\boxed{
\exists V,W\in\mathbb Z,\quad V^2-NW^2=-1,\quad 5\mid V
\quad\Longleftrightarrow\quad
\ell(N)\ \text{奇},\quad \ell(25N)\ \text{偶}.
}
\]

证明如下。若 \(\ell(N)\) 奇，所有范数 \(-1\) 的单位都是基本负单位的奇次幂，容许整体变号。模 \(5\)，\(V^2-W^2=-1\) 的解恰分为 \(5\mid V\) 和 \(5\mid W\) 两类，奇次幂各自保持。第二类存在，等价于负单位落在子序 \(\mathbb Z[5\sqrt N]\)，也就是判别数 \(25N\) 的负 Pell 方程可解。由连分数周期定理即得结论。这个测试只需要周期奇偶，或基本负单位的模 \(5\) 系数。

两个同形状的独立对照为 \(N=2\cdot11^2-1=241\) 和 \(N=2\cdot59^2-1=6961\)。周期对分别是 \((17,17)\) 与 \((121,226)\)。两者的负 Pell 都可解，只有后者通过 \(5\mid V\)。它们是测试对照，未代入冻结的 \(79^h\) 轨道。

若纯负 Pell 与 \(5\) 门通过，还可以精确比较原范数序列。设基本负单位为 \(\epsilon\)，令 \(t=\epsilon^{4j+2}\)，其中 \(j\in\mathbb Z\)。代入 \(V+W\sqrt N=\pm\epsilon^{2j+1}\)，原范数匹配等价于
\[
\lambda^m+\lambda^{-m}+298=
60q^2\left[
\left(\frac{N+5}{4N}+\frac1{\sqrt N}\right)t
+\left(\frac{N+5}{4N}-\frac1{\sqrt N}\right)t^{-1}
+\frac{5-N}{2N}\right],
\qquad m=R+Mk.
\]
字面 \(h=330\) 不需要求出 \(\epsilon\)，因为模 \(6449\) 已排除了这条匹配。原 \(R,M\) 和 47 个负门保持，复验另核对 \(e=73\) 的精确赋值一。没有得到新的整数正项。

### 内联复验

Run `python3 replay.py`.

This gives an independent exclusion at h=330 and extends to arbitrarily large h in the stated progression. It is not an exclusion for the isolated negative Pell equation at h=330.
