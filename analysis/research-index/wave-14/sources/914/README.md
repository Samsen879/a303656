# Signed suppression of a single-prime conductor band in native Type II

This gives a genuinely signed estimate with the original Vaughan weights after the completion of #905. The whole-band estimate uses #905's post-Cauchy–Schwarz indicator on a stated compatible interior rectangle (the pointwise inner estimate allows arbitrary exterior weights). It does not claim the mixed conductors, zero frequency, crossing rectangles, or a new global Boolean bound. Run `python3 -I -S -B verify.py`.

在 #905 的四素数长间隔展开中，可以严格压低一类带符号的非零频率：**用全部四枚低轴素数做精确 CRT 展开后，\(D\) 频率的导子恰为其中一枚素数。** 在下面的实际内窗指数域，#905 式 (2) 的这类频率合计有幂节省。Vaughan 权保持原式，两枚伴随素数也都保留在精确等式中。混合导子仍待估计，因此本结果没有结清 #905 式 (3)，也没有改变 Boolean 上界。 [#905 的原分组](https://github.com/Samsen879/a303656/pull/905/files) [#908 的绝对值预算障碍](https://github.com/Samsen879/a303656/pull/908)

### 精确完成与带符号估计

沿用原生 \(h=(t-s)/4\)、\(g=(md,qa)\)、\(D=md/g\)、\(c=qa/g\)、\(w=h/g\)。固定 \(j\ne0\)，写 \(e_1=e,\ e_2=e+cj\)。固定四枚互异的真实素数，置
\[
K_i=\ell_i r_i,\qquad M=K_1K_2,\qquad
\sigma=\chi_4(\ell_1\ell_2).
\]
考虑 \(D\asymp H,\ e_i\asymp E\) 的一个直积内窗，整个矩形都满足两个实际目标窗
\[
X<4g(De_i+w)+s\le2X.
\]
可进一步截取原硬带内窗。固定 \(D\bmod c\) 的单位类及相应的 \(e\bmod c\)，使 \(De+w\equiv0\bmod c\)。模 \(216\)、模 \(16\) 和空掩码条件可用固定小模数的余类保留。要求 \((cw,M)=1\)、\(0<e_i<\min_{\nu\mid M}\nu\)，并对两个选定的 \(K_i\) 要求
\[
2K_i>\frac{2X-s}{4qa}.
\]
这最后一个条件在目标窗内部占固定比例的范围成立，例如选定目标 \(n_i>5X/4\) 且 \(s=o(X)\)。

于是 \(K_i\mid De_i+w\) 等价于原等式 \(De_i+w=cK_i\)。理由是 \(c\mid De_i+w\)、\((c,K_i)=1\)，而正整数 \((De_i+w)/c\) 严格小于 \(2K_i\)。因此两项同时命中等价于 \(D\equiv R(e)\bmod M\)，其中
\[
R(e)\equiv-w\overline{e_i}\pmod{K_i}\qquad(i=1,2).
\]
在矩形及余类上，任意仅依赖 \(D\) 的权 \(U(D)\) 给出精确完成
\[
\frac{\sigma}{M}\sum_{A\bmod M}\widehat U(A)
   \sum_{e\in I} B(e)B(e+cj)\,\mathrm e_M(-AR(e)),
\qquad
\widehat U(A)=\sum_D U(D)\mathrm e_M(AD),
\]
其中 \(B(v)=(\Lambda_{>X^{1/80}}*1)(v)\)，\(I\) 使用实际整数端点和指定余类。若固定真实 \(m,a,g\)，可把 \(b(m)b(a)\mu(d)\) 及 \((m,a)=1\) 门放入 \(U\)，其中 \(d=gD/m\) 须为原支撑内的整数。#905 式 (2) 是 Cauchy–Schwarz 后的展开，那里 \(D\) 权是区间和余类指示。 [原 Vaughan 权与 Boolean 门](https://github.com/Samsen879/a303656/pull/894/files)

取 \(A=(M/\nu)u\)，\(\nu\mid M\) 为素数，\(u\not\equiv0\bmod\nu\)。内相位为 \(\mathrm e_\nu(uw\overline{e_i})\)。用精确恒等式
\[
B(v)=\log v-\sum_{\substack{d\mid v\\d\le X^{1/80}}}\Lambda(d)
\]
展开两个权。每个非空分支在一条步长为 \(c\) 的倍数、且与 \(\nu\) 互素的等差数列上。对该数列作素数模完成，零频的完整逆元和为 \(-1\)，其余完整和由 Weil 界控制在 \(2\sqrt\nu\) 以内。区间几何和与分部求和分别支付完成和对数权，得到
\[
\left|\sum_{e\in I} B(e)B(e+cj)\mathrm e_\nu(uw\overline{e_i})\right|
\ll (\log X)^C X^{1/40}
   \left(\frac{E}{c\nu}+\sqrt\nu\right).
\tag{1}
\]
此界对任意实际子区间一致，右边的 \(E\) 是原盒尺度。节省来自对 \(e\) 求和时保留的非零 \(D\) 相位。 [Weil 的原始 Kloosterman 和界](https://doi.org/10.1073/pnas.34.5.204)

### 支付整类频率的范围

一个有正体积的指数区域是
\[
\begin{array}{c|ccccc}
&d&e_i&q&a&\ell_i\\ \hline
\log_X &( .320,.322)&(.372,.377)&(.101,.102)&(.002,.003)&(.427,.430).
\end{array}
\]
这里取 \(Y=X^{.425}\)，并保留所有原门。\(de\) 的指数在 \((.692,.699)\)，落在原硬带 \((2/3,7/10]\)。实际乘积关系给 \(r_i\ll X^{.470}\)，所以 \(c\le X^{.105}\)、\(\sqrt\nu\ll X^{.235}\)。式 (1) 相对 \(E/c\) 的平方根项有 \(0.007\) 的指数余量，吸收对数后可用 \(X^{-1/250}\)。这是对该区域内实际地址的一致估计。 [原硬带](https://github.com/Samsen879/a303656/pull/899/files)

对 #905 式 (2) 的区间指示权，每个 \(D\) 余类内还可支付该导子下的**全部**非零频率。若 \(D\) 进程步长与 \(\nu\) 互素，几何和给出
\[
\sum_{u=1}^{\nu-1}|\widehat U((M/\nu)u)|\ll\nu\log\nu.
\]
对至多 \(O(c)\) 个余类求和只花 \(O(c\nu\log\nu)\)，而实际有命中的盒满足 \(HE\asymp X/g\)，故 \(H\gg X^{.620}\) 且 \(c\nu\ll X^{.575}\)。再对四枚素数的选择求和时，\(\ell_i<r_i\) 保证每个 \(K_i\) 的分组唯一，且 \(\sum_{K_1,K_2}1/(K_1K_2)=O(1)\)，因为 \(K_i\asymp X/(qa)\)。最后有 \(O(E/c)\) 个 \(j\)。因此在上述矩形范围，整类单素数导子对式 (2) 的贡献为
\[
O\!\left(H(E/c)^2 X^{-1/250}\right).
\]
这个整类求和使用了式 (2) 的区间指示权。对任意带 Möbius 权的 \(U\)，式 (1) 仍逐频成立，例如每枚 \(\nu\) 取至多 \(X^{1/1000}\) 个非零频率时，四类合计可用 \(\|U\|_1(E/c)X^{-1/500}/M\)。跨越硬带或目标窗边界的非矩形单元，以及零频和混合导子，均留在剩余预算中。

### 原生复验

下面复验 #905 的两组相反符号地址及全四素数 CRT 根。它们检验有限恒等式和真实窗口。幂节省来自上面的证明。

