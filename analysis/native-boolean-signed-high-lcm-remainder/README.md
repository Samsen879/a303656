可以把问题压到一个精确的高最小公倍数不等式。**低模数误差已经足够小，而高模数里有一类纯根项的总误差严格为负，量级达到 \(XM_X^2\)。** 要改善 \(\pi/2\)，所需的总误差尺度却是 \(XM_X^2/\log X\)。所以必须保留权重和符号，在不同根归属和不同模数之间做抵消。

若下文的不等式在筛级 \(Z=X^\theta\) 成立，其中 \(1/2<\theta<1\)，则同支撑布尔原始对和的上界会从 \(\pi\mathcal H/32\) 改进为
\[
\boxed{\limsup_X B_X^+\le \frac{\pi\mathcal H}{64\theta}}.
\]
例如 \(\theta=2/3\) 会把相对完整局部投影的倍数从 \(\pi/2\) 降到 \(3\pi/8\)。这里没有证明该高模数不等式。

## 精确误差与可控区间

沿用切片 \(4\bmod216\)，\(L=\log X,\ M_X=L^2/(\log3\log5)\)。有序对取两个指数都不同、数值不同、四个指数都为奇数且 \(s\equiv t\bmod16\) 的标签，两个 \(3\) 幂指数至少为 3，标签均不超过 \(2X\)。\(\mathcal H\) 是上一轮的共享相位常数
\[
\mathcal H=\sum_{e}\frac{\rho(e)}e,
\]
其中 \(e\) 只含 \(p\ge7,\ p\equiv3\bmod4\) 的素因子，\(\rho(e)\) 是两条标签在完整奇指数周期上模 \(e\) 相撞的概率。

固定惯性素数界 \(W\ge7\) 和精度 \(2k\)。对一对标签，活跃目标为 \(n\equiv s+4\bmod16\)。与原切片及低素数偶赋值条件合并，得到若干模
\[
J=432\prod_{\substack{7\le p\le W\\p\equiv3(4)}}p^{2k}
\]
的余类 \(b\in\mathcal B_{st}\)。每条进程写成 \(n=b+Jj\)，实际指数区间是
\[
I_b=\{j:(X-b)/J<j\le(2X-b)/J\},\qquad N_b=|I_b|.
\]
取 \(h=|s-t|/4\)。好素数指 \(p>W,\ p\equiv3\bmod4,\ p\nmid h\)。在好素数上，两个模 \(p\) 根不同。对惯性平方部分至多为 \(W\) 的布尔对，所有好素数均不整除任一余量，因此标准 Selberg 平方给出上界。[Nowak 的 Selberg 筛形式](https://arxiv.org/pdf/math/0410010)

对只含好素数的无平方因子 \(d\)，记 \(v(d)=\prod_{p\mid d}2/(p-2)\)，并设
\[
V_h(Z)=\sum_{d\le Z}v(d),\qquad
\lambda_d=\frac{\mu(d)}{V_h(Z)}
       \prod_{p\mid d}\frac p{p-2}
       \sum_{\substack{e\le Z/d\\(e,d)=1}}v(e).
\]
各和仍限于好素数支撑的无平方因子。这是最优平方权，主项为 \(N_b/V_h(Z)\)。例如，可把二次型按公因子对角化，再在 \(\lambda_1=1\) 下用 Cauchy–Schwarz 得到该式。将内和的每一项乘遍 \(d\) 的约数，仍落在 \(V_h(Z)\) 中，故 \(|\lambda_d|\le1\)。

令 \(W_h(m)=\sum_{[d,e]=m}\lambda_d\lambda_e\)。对 \(\alpha\beta=m\)，设 \(u_{stb}(\alpha,\beta)\bmod m\) 是
\[
Jj\equiv s-b\pmod\alpha,\qquad Jj\equiv t-b\pmod\beta
\]
的唯一解。则精确的有符号误差是
\[
\mathcal R_X=\sum_{(s,t)}\sum_{b\in\mathcal B_{st}}
 \sum_m W_h(m)\sum_{\alpha\beta=m}
 \left(\#\{j\in I_b:j\equiv u_{stb}\bmod m\}-\frac{N_b}{m}\right). \tag{1}
\]
这里的两种根归属没有丢失。

取 \(U=X/L^8\)。对 \(m\le U\)，每个计数误差绝对值至多 1，且 \(|W_h(m)|\le3^{\omega(m)}\)，根归属数为 \(2^{\omega(m)}\)。所以这部分绝对误差为
\[
O_J\!\left(M_X^2\sum_{m\le U}6^{\omega(m)}\right)
=O_J(XM_X^2/L^3).
\]
最后一步可直接用六重除子函数求和。这部分无需任何关于标签分布的假设。

## 一个严格定号的大模数类

固定 \(1/2<\alpha_0<\beta_0<\theta\)，取两个不同好素数 \(p,q\in[X^{\alpha_0},X^{\beta_0}]\)。对 \(m=pq\)，因 \(pq>2X>Z\)，唯一的权重项是 \((d,e)=(p,q),(q,p)\)，故 \(W_h(m)=2\lambda_p\lambda_q>0\)。

把两个根都归给 \(s\) 或都归给 \(t\) 时，实际计数均为零。理由是 \(|n-s|,|n-t|\le2X<pq\)，而活跃进程排除了 \(n=s,t\)。这两种归属合计贡献
\[
-\frac{4N_b}{pq}\lambda_p\lambda_q .
\]
选定素数带内所有这类纯根项合计满足
\[
\boxed{\mathcal R_{\rm pure}\le -c_{W,k,\alpha_0,\beta_0,\theta}XM_X^2}
\]
对充分大的 \(X\) 成立。

证明这一量级，令 \(B_W(h)=\prod_{p>W,\ p\equiv3(4),\ p\mid h}(1-2/p)^{-1}\)。固定基准分母 \(V_*(z)\sim A_W\log z\)，删去坏素数后 \(V_h(z)\ge V_*(z)/B_W(h)\)。由于 \(Z/p<p\)，\(\lambda_p\) 的内和不需额外删去 \(p\)，故在该带上
\[
|\lambda_p|\ge\frac{\theta-\beta_0}{2\theta B_W(h)}
\]
一致成立。带内至多一个素数整除 \(h\)。模 4 的素数定理给出其惯性素数倒数和趋于 \(\frac12\log(\beta_0/\alpha_0)>0\)。每对标签至少有一个低素数纤维，因为每个低素数可同时避开两根，而 \(B_W(h)\) 在原生对上的均值有界。于是对 \(B_W(h)^{-2}\) 用 Jensen 即得所述负量级。

这里用到的均值有界性可由整数除子展开直接核查。以 \(w(e)=3^{\omega(e)}/e\) 支配乘积系数，固定三个指数时，第四个指数模 \(e\) 的命中数为 \(O(L/\operatorname{ord}_e(9)+1)\)。阶数分组给出 \(\sum_e w(e)/\operatorname{ord}_e(9)<\infty\)。截在 \(E=\exp((\log(2L))^2)\)，其中 \(+1\) 项为 \(o(1)\)，\(e>E\) 的除子尾用指数 \(1/\log(2L)\) 的 Rankin 界一致为 \(o(1)\)。同一证明也控制含至少一个 \(>W\) 素因子的权重尾。

因 Selberg 平方非负，全部余项不小于负的主项，而主项为 \(O(XM_X^2/L)\)。因此，除了上述纯根项以外的高模数项，合计**必须**有正的 \(XM_X^2\) 量级来抵消。这个结论无需假设这些项内部的分布。

## 足够的高模数不等式与改善幅度

写 \(e(x)=\exp(2\pi ix)\)，\(S_b(a/r)=\sum_{j\in I_b}e(aj/r)\)。将高模数 \(m>U\) 的频率按既约分母聚合，定义
\[
D_b(r,a)=
\sum_{\substack{(s,t)\\ b\in\mathcal B_{st}}}
\ \sum_{\substack{U<m\le Z^2\\r\mid m}}
 \frac{W_h(m)}m
 \sum_{\alpha\beta=m}e\!\left(-\frac{a\,u_{stb}(\alpha,\beta)}r\right).
\]
这是只依赖原生标签、Selberg 权重和 CRT 根的系数。由有限 Fourier 正交性，高模数余项精确等于
\[
\Re\sum_b\sum_{2\le r\le Z^2}\ \sum_{(a,r)=1}S_b(a/r)D_b(r,a),
\]
其中 \(1\le a<r\)。因此，要在筛级 \(\theta\) 获益，一个足够的**有符号双线性估计**是
\[
\boxed{\quad
\Re\sum_{b,r,a}S_b(a/r)D_b(r,a)
       \le o(XM_X^2/L)
\quad} \tag{5}
\]
在固定 \(W,k\) 后成立，再依次提高低素数精度和截止。\(W_h(m)\) 依赖真实 \(h\)，同一个既约频率会从多个 \(m\) 收到贡献。式 (5) 保留了这两种耦合。若采用平方平均形式，令 \(w_b(x)=\min(N_b,\|x\|^{-1})\)，则一个更强的充分条件为
\[
\sum_{b,r,a}w_b(a/r)|D_b(r,a)|^2
=o\!\left(\frac{X^2M_X^4}{Z^4L^3}\right).
\]
这是 Cauchy–Schwarz 和 \(\sum_{b,r,a}|S_b|^2/w_b=O_J(Z^4L)\) 的直接推论。这里没有主张这项更强估计成立。

系数的转移如下。固定低素数后，\(1/V_h(Z)\le(1+o(1))B_W(h)/(A_W\theta L)\)。活跃进程占切片一半。每个低惯性素数的两点允许率为
\[
\frac{p-1}{p+1}\sum_{j=0}^{v_p(h)}p^{-j}.
\]
与 \(A_W\) 的 Euler 因子相消，再用原生差值的加权除子平均，得到主项上界 \(\pi\mathcal H/(64\theta)\)。具体地，高素数删行的额外项含一个 \(>W\) 的素因子，受前述权重尾控制。惯性平方部分 \(m>W\) 的恢复误差可用同一个赋值一筛施于 \(v,m^2v\pm h\)，得到可求和的 \(\prod_{p\mid m}(1+3/p)/m^2\) 尾。对 \(m>X^{1/8}\) 直接数倍数，归一化误差为 \(O(LX^{-1/8})\)。

完整固定惯性投影给出的下界仍是 \(\mathcal H/16\)。它来自每个支撑族 \(1/8\) 的标签权重、活跃半纤维，以及局部布尔首项自相关 \((1-p^{-2})\sum_{j\le v_p(h)}p^{-j}\)。[Balog–Wooley 的固定模布尔计数与 Landau 常数](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf) 因此对于这套未改变的平方权方案，若 \(\theta>\pi/4\)，式 (5) 就不可能在上述迭代极限中成立，否则上界会小于已证下界。这给出了一个明确的目标区间 \(\tfrac12<\theta\le\pi/4\)，也说明不能把高模数误差当作任意筛级都可忽略的项。

## 独立复验

以下脚本使用真实标签 \(32=3^3+5\)、\(368=3^5+5^3\)，实际窗口 \(X=65536\) 和一条通过模 7 条件的低素数纤维。它精确计算最优权、二次型主项和端点误差。随后用 Ramanujan 和复验既约频率聚合，并给出两种符号的高模数对照。

运行 `python signed_remainder.py`。高模数估计仍是明确的充分条件，不是已证的抵消。
