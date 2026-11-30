**双惯性修正中，\(p,q\) 对数尺度接近的整块可以从与真两平方计数的混合二阶项中删除。** 固定 \(\alpha\in(1/3,1/2)\)，若 \(q/p\le\exp((\log X)^\theta)\)、\(\theta<1\)，这部分对混合协方差的贡献为 \(o((\log X)^3)\)，且一致于任意增长的 \(Q\)。证明在较大素数变量上同时筛真实的素数条件和另一余量的惯性赋值。 [原生核心和实际窗口](https://github.com/Samsen879/a303656/pull/1071)

### 一致的混合子区界

记 \(L=\log X\)、\(z=X^\alpha\)。保留 \([X,2X]\) 上 \(r=10,14\bmod24\) 的实际目标，以及完整核心 \(h=3^c+5^d\le X/2\) 的标签重数。令 \(R=\sum_h b(n-h)\)。从 \(E_\alpha\) 中只取满足
\[
n-h=apq,\qquad b(a)=1,\quad z<p<q,\quad
p,q\equiv3\bmod4,\quad a\le H,\quad q/p\le T
\]
的修正，记为 \(E_{H,T}\)。可取 \(1\le H,T\le2X\)。定义
\[
\eta=\frac{1+\log T}{L}\sqrt{\frac{\log(2H)}{L}}.
\]
有以下原窗估计：
\[
\boxed{\displaystyle
\mathbb E_r(E_{H,T}R)\ll_\alpha L^3\eta,\qquad
\big|\langle(I-P_Q)E_{H,T},(I-P_Q)R\rangle_r\big|
\ll_\alpha L^3(\eta+\sqrt\eta).}
\tag{1}
\]
特别地，固定 \(T\)、不限制商 \(a\) 时，**实际同点混合项**为 \(O_\alpha(L^2)\)。另一应用是只取 \(\log a=o(L)\) 的真商，即使放开素数比，(1) 仍给 \(o(L^3)\)。

### 联合筛和真实指数平均

固定修正标签 \(h\) 和真布尔标签 \(h'\)，令 \(\Delta=h-h'\)。若 \(\Delta=0\)，同点乘积恒为零，因为修正余量在两枚大惯性素数处的赋值均为一。以下取 \(\Delta\ne0\)。

固定 \(a,p\) 后，真实第二余量是 \(apq+\Delta\)，而
\[
\frac{X-h}{ap}\le q\le\frac{2X-h}{ap}.
\]
写 \(Z=(2X-h)/(ap)\)。若有命中，\(Z\ge X^\alpha\)，所以 \(\log Z\asymp_\alpha L\)。对 \(q\) 使用素数幂上界筛：

- 每个好素数 \(\ell\) 排除 \(q\equiv0\bmod\ell\)。
- 若 \(\ell\equiv3\bmod4\)，同时排除 \(v_\ell(apq+\Delta)=1\)。当 \(\ell\nmid 2ap\Delta\)，这组根与前一组在模 \(\ell\) 下分离，模 \(\ell^2\) 共排除 \(2\ell-1\) 类。

取筛参数 \(\sqrt Z\)。筛用素数可限于 \(\ell\le Z^{1/4}\)，小于实际的 \(q>z\)。好素数对应的分母因子至少为分裂素数的 \(1/\ell\) 与惯性素数的 \(2/\ell\)。其正平方自由除子和具有 \((\log Z)^{3/2}\) 量级。删掉整除 \(2ap\Delta\) 的行，得到一致上界
\[
\#\{q\text{ 满足实际窗且 }b(apq+\Delta)=1\}
\ll_\alpha
\frac{X}{apL^{3/2}}\Gamma(a)\Gamma(\Delta),
\qquad
\Gamma(v)=\prod_{\ell\mid v}(1+2/\ell).
\tag{2}
\]
这里 \(\Gamma(2p)\) 已吸收为常数。这是把素数条件与真布尔必要条件放在**同一个 \(q\) 变量**上筛。 [Nowak 的素数幂筛](https://doiserbia.nb.rs/img/doi/0350-1302/2005/0350-13020591071N.pdf)

由 \(q/p\le T\) 和真实窗，\(ap^2\in[X/(2T),2X]\)。因此可用的 \(p\) 落在端点比至多 \(2\sqrt T\) 的区间，且 \(p>X^\alpha\)。Chebyshev 上界给出其倒数和 \(O_\alpha((1+\log T)/L)\)。真商的权也可直接支付：
\[
\sum_{a\le H}\frac{b(a)\Gamma(a)}a\ll\sqrt{\log(2H)}.
\]
展开 \(\Gamma(a)\) 后，若平方自由 \(d\mid a\) 且 \(b(a)=1\)，可从 \(a\) 除去 \(d\) 中分裂素数和 \(2\) 的一次幂，以及惯性素数的平方。余商仍是真两平方数。Landau 上界和收敛的除子 Euler 乘积给出所示估计。

最后，真实异值标签对上的 \(\Gamma(h-h')\) 平均有界。展开后固定其余三个指数，用第四个指数的整模阶数计命中。阶数分组给出收敛主和；指数盒端点误差可先将素数截到 \(L^2\)，成本 \(O((\log L)^C/L)\)，而整除非零标签差的较大素数总权为 \(O(1/L)\)。将这些界代入 (2)，再对原生标签求和，得到 (1) 的同点界。

只保留 \(q\) 的素数条件，同一计算给出 \(\|E_{H,T}\|_1\ll_\alpha L^{3/2}\eta\)。上一轮真实三点筛给出 \(\|R\|_3,\|E_{H,T}\|_3\ll_\alpha L^{3/2}\)。由条件期望收缩与插值，
\[
\langle P_QE_{H,T},P_QR\rangle_r
 \le \|E_{H,T}\|_{3/2}\|R\|_3
 \ll_\alpha L^3\sqrt\eta.
\]
这支付了实际纤维背景，没有对模 \(Q\) 的增长作假设。

所以在 \(E_\alpha-\kappa_\alpha R\) 与 \(R\) 的中心化混合项里，可以删掉上述子区的 \(E_{H,T}\)。当 \(\log a\) 与 \(\log(q/p)\) 都和 \(L\) 同阶时，此估计只给主阶上界；该区的有符号抵消仍待证明。


Run `python3 -I -S -B replay.py` for exact finite mixed hit and background controls.
