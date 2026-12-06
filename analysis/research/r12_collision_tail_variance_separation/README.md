# Genuine label-tail estimates and the conditional variance barrier

**实际标签碰撞矩可以控制真两平方指示的截断尾，但不能直接替换 228 ppm 证明中的条件方差系数。** 我在 #238 的实际选择器选出的一个目标格上证明了前者，并在同一格的原生标签子纤维上复验了后者的严格反例。反例针对“用先验碰撞率替换原子上界，并保留对任意旧支持成立的线性方差界”这一具体替换。

## 选定目标格上的真实截断尾

取 #238 的最坏低格之一 \(n\equiv11\bmod216\)，再固定五行种子 \(B=(7,19,31,11,71)\) 的共同目标都为 \(3\)。实际目标格为
\[
 E=\{n\equiv566731091\pmod{695533608}\}.
\]
按 #238 的最大存活数及字典序规则，该格选中相位 \((c_0,d_0)=(0,5)\)，种子存活数为 \(1341/1575\)。 [#238 的选择器和条件方差接口](https://github.com/Samsen879/a303656/pull/238)

令 \(\Lambda_X=\{(c,d):3^c+5^d\le2X\}\)，\(N_X=|\Lambda_X|\)。记标签值为 \(s_\lambda\)，令 \(b\) 为真实两平方指示，并取 \(b(0)=1,\ b(u)=0\) 对 \(u<0\)。对每个 \(n\)，允许任意选择子集 \(A(n)\subseteq\Lambda_X\)，包括先用上述相位和五行筛再选。定义尾分数
\[
 J_A(n)=\frac{L}{N_X^2}
 \sum_{\substack{\lambda,\lambda'\in A(n)\\s_\lambda\ne s_{\lambda'}}}
 b(n-s_\lambda)b(n-s_{\lambda'})
 \bigl[\mathcal D(h)-\mathcal D_{\le Y}(h)
                  +\mathbf1_{\mathcal D(h)>U}\bigr],
 \qquad h=|s_\lambda-s_{\lambda'}|,\quad L=\log X .
\]
求和按有序标签对计重。

对 \(Y\ge3,\ U\ge1\) 和任一固定整数 \(j\ge2\)，有
\[
 \boxed{\displaystyle
 \frac{1}{|E\cap(X,2X]|}\sum_{n\in E\cap(X,2X]}\sup_A J_A(n)
 \ll_E
 \frac{(1+\log\log(3Y))^{72/25}}{\log(2Y)}
 +\frac{(\log(2L))^{72/25}}L
 +O_j(U^{1-j})+\frac{L\,695533608}{X}.}
\tag{1}
\]
这是对全部目标依赖选择的同时界。对任何阈值 \(v>0\)，至少有一种选择使 \(J_A(n)>v\) 的格内目标比例，至多为右侧除以 \(v\)。

**证明。** 写 \(n=566731091+Wm\)，\(W=695533608\)。对固定的不同标签值 \(s,t\)，两条真实余量是斜率为 \(W\) 的仿射形式。在惯性 \(p\nmid W\) 上，模 \(p^2\) 的坏类计数和冻结乘积筛相同。只略过 \(p\mid W\) 的有限行，筛分母的损失至多
\[
 C_W=\prod_{\substack{p\mid W\\p\equiv3(4)}}(1-2(p-1)/p^2)^{-1}.
\]
因此对均为正的余量，实际商区间上的双指示计数
\[
 \ll C_W\,\frac{X/W}{\log(X/W)}\mathcal D(|s-t|).
\]
除以实际格大小 \(|E\cap(X,2X]|=X/W+O(1)\) 后，损失来自 \(C_W\)，没有付出 \(W\) 倍。余量为零的情况，每对标签至多额外贡献两个 \(n\)。 [Nowak，仿射两平方组的筛法](https://emis.de/ft/23138)

所有权非负，故可用完整标签集同时支配任意 \(A(n)\)。接着使用
\[
 \mathcal D(\mathcal D-\mathcal D_{\le Y})
 \le \mathcal D^2-\mathcal D_{\le Y}^2,\qquad
 \mathcal D\,\mathbf1_{\mathcal D>U}\le U^{1-j}\mathcal D^j .
\]
前轮真实标签的二阶截断尾给出 \(a_2=72/25\)，其余由固定阶矩控制。相同数值的标签对没有混入该尾。它们有 \(O(L^3)\) 对，在同一归一化下的真实贡献为 \(O_W(L^{-1/2})\)，由单轴 Landau 上界得到。 [Landau 渐近](https://arxiv.org/abs/2111.12662)

## 228 ppm 接口的精确障碍

对固定相位，令 \(\nu_p(t)\) 为未筛标签在模 \(p\) 的先验原子，\(\rho_p=\sum_t\nu_p(t)^2\)。这是实际标签对模 \(p\) 碰撞比例的整周期极限。若旧支持 \(A\) 的先验质量为 \(m\)，其后验原子为 \(w_t\)，旧归一化存活质量 \(S=m/\delta\)，则针对新均匀目标的**精确**一步方差是
\[
 \operatorname{Var}(\Delta S\mid A)
 =\frac{S^2}{(p-1)^2}\left(p\sum_t w_t^2-1\right).
\tag{2}
\]
#238 用先验原子上界 \(a_p\) 和 \(\sum w_t^2\le a_p/m\)，得到线性于 \(S\) 的预算。若直接用先验碰撞率 \(\rho_p\) 替换 \(a_p\)，则 (2) 要求
\[
 m\left(\sum_t w_t^2-\frac1p\right)\le\rho_p .
\tag{3}
\]
这条不等式在原生子纤维上为假。 [#238 的尾系数证明](https://github.com/Samsen879/a303656/pull/238)

在上面选定的 \(E\) 中取真实尾素数 \(p=36343>35801\)。对选中相位 \((0,5)\)，\(9\) 和 \(5^{18}\) 模 \(p\) 的阶均为 \(673\)。它们与种子读取的 \(315,5\) 互素。因此，在保留实际种子存活条件的同时，可再取原生指数子纤维
\[
 A=\{\text{通过五行种子，且 }9^u+5^{5+18v}\equiv41\bmod p\}.
\]
完整 \(673\times673\) 表中该原子出现 \(22\) 次，故后验集中于一个原子，而
\[
 \rho_p=\frac{9073}{304821217},\qquad
 m=\frac{1341}{1575}\frac{22}{673^2},\qquad
 m(1-1/p)-\rho_p=\frac{22469361323}{1938670560650425}>0.
\]
这严格反驳 (3)。\(A\) 是所选真实种子支持的子纤维；这里没有把它认作完整 \(35801\) 前缀所产生的后验。反例排除的是**仅凭先验碰撞率、对任意旧支持**的替换。若要对完整前缀做替换，仍需额外控制那个前缀实际产生的后验。

先验碰撞率确实给出另一种有效预算，因为 \(\sum w_t^2\le\rho_p/m^2\)。于是
\[
 \operatorname{Var}(S_\infty\mid\mathcal F_Y)\le
 B_\rho(Y):=\sum_{p>Y}\frac{p\rho_p}{(p-1)^2\delta_{p^-}^{\,2}}
 \ll Y^{-1/2}.
\]
这里 \(\rho_p\le1/\operatorname{ord}_p9\)，且 \(\delta_{p^-}^{-2}\ll\log p\)。阶至少 \(\sqrt p\) 的项由 Chebyshev 求和；其余按阶 \(d\) 分组，同组素数之积整除 \(9^d-1\)，贡献 \(\ll1/\max(Y,d^2)\)。这个预算是**绝对方差界**。在截断类 \(S_Y\ge s>0\) 上，它给出条件终端零概率至多 \(B_\rho(Y)/(B_\rho(Y)+s^2)\)；低质量类仍需原有的逆矩及条件线性尾控制。

(1) 的真实尾分数在无表示点上本来就等于零。它可控制已出现表示的标签对尾，却不能单独降低无表示概率。这里没有得到低于 228 ppm 的新常数。


Run `python replay.py` for the exact target class selector, integer represented witness and native 673² collision table. This rejects a prior-only covariance shortcut on arbitrary old supports, not a bound for the whole frozen prefix.
