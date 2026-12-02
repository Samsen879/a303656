# Long-gap Type II reduction and an absolute completion obstruction

Depends on the native phase of #553, the actual signed Type I reduction #894, and the finite primitive-conductor study #899. The absolute-frequency obstruction concerns the grouped hard band only. The finite controls use the original hard band rather than claiming to lie in the illustrative narrower positive-volume subregion. Neither the stated sufficient estimate nor real Type II cancellation is proved. The two exact native addresses are replayed by `python3 -I -S -B verify.py`.

把 \(md\) 合并后，可以把 Type II 的剩余问题缩到一个明确的三重有符号和。**对角项、共享任一低轴素数的交叉项，以及短间隔项，都不可能承担主阶。** 真正需要估计的是四个互不相同的低轴素数构成的两组乘积，它们相隔接近整个低商尺度，并且其行列式必须读回同一个原生标签差。

### 保留全部实际门的分组

沿用 #553 的窗口、定向标签、空掩码和归一化。取一个正体积的平衡区间，例如两个高轴 Vaughan 因子 \(d,e\) 的对数指数均在 \((.336,.340)\)。于是高轴整数 \(P=de\) 自动落在原硬带。低轴仍用两枚真实素数 \(\ell<r\)，均大于 \(Y\ge X^{5/12}\)。写
\[
K=\ell r,\qquad qaK=mde+h,\qquad h=(t-s)/4.
\]
真实 \(b(m)b(a)\) 保留，且 \(m<\ell,r\)，故完整商互素门正好是 \((m,a)=1\)。\(q\mid h\) 的原余量共根例外仍可用实际倍数预算删除。Type II 权至多为 \(L X^{o(1)}\)，不改变这个删项为 \(o(1)\) 的结论。

令
\[
g=(md,qa),\qquad D=md/g,\qquad c=qa/g,\qquad w=h/g.
\]
有命中时 \(g\mid h\)，且排除 \(q\mid h\) 后 \(g\mid(a,h)\)。原方程化为 \(De+w=cK\)，其中 \((D,c)=1\)。定义
\[
A_g(D)=\sum_{\substack{md=gD\\m,d\text{ 在指定支撑}\\(m,a)=1}}
 b(m)\mu(d),\qquad B(e)=(\Lambda_{>X^{1/80}}*1)(e).
\]
定义 \(F(K)\) 为真实低素数对的 \(\chi_4(\ell)\) 符号，并在原窗口、模 \(216\)、模 \(16\) 活跃支撑或空掩码失败时置零。两低因子的素数分解唯一，故 \(|F|\le1\)。高轴模 \(4\) 条件也保留：原活跃余量 \(mde\equiv1\bmod4\)，而奇两平方商 \(m\equiv1\bmod4\)。

于是对每个实际标签对、\(q,a,g\) 和二进盒 \(D\asymp H,\ e\asymp E\)，精确分组后的项是
\[
\mathfrak T=\sum_{D\asymp H}A_g(D)
 \sum_{\substack{e\asymp E\\e\equiv-w\bar D\bmod c}}
 B(e)F((De+w)/c).
\tag{1}
\]
这一步没有把两平方指示换成局部密度，也没有移动目标端点。 [#553 的真实切片与标签](https://github.com/Samsen879/a303656/pull/553/files)

### 平方展开后能严格删除的部分

记 \(\mathcal O\) 为 (1) 内和平方后对 \(D\) 求和的非对角项。写 \(e_2=e+cj\) 后，它是
\[
\mathcal O=
 \sum_{D\asymp H}
 \sum_{\substack{e,e+cj\asymp E,\ j\ne0\\
                 e\equiv-w\bar D\bmod c}}
 B(e)B(e+cj)\,F(K)F(K+Dj),\qquad K=(De+w)/c .
\tag{2}
\]
若一项非零，两个原生乘积满足
\[
K_2-K_1=Dj,\qquad e_2K_1-e_1K_2=w j .
\]
第二式给出可用于跨标签平均的**精确行列式条件**。另外，原目标支撑使 \(K_1\equiv K_2\bmod108\)，且 \(D\) 与 \(108\) 互素，所以 \(108\mid j\)。

几何上有 \(c\ll X^{1/6}\)、\(E/c\gg X^{23/150}\)，并且
\[
D\gg X^{83/150},\qquad \max(\ell,r)\ll X^{29/60}.
\]
若 \(K_1,K_2\) 共享某个低轴素数 \(\nu\)，则 \(\nu\) 与 \(D\) 互素，因为 \(D\) 的素因子来自 \(m,d<Y\)。于是 \(D\) 必须整除其余两个低素数的差。这个差小于 \(D\)，只能为零，与 \(j\ne0\) 矛盾。**所以每个非零交叉项都读到四个不同的真实素数。**

对角项至多为 \(O(H(1+E/c)L^2)\)。而 \(0<|j|\le J\) 的交叉项，即使用绝对值，也只付
\[
O\!\left(H(1+E/c)J L^2\right).
\]
因此取 \(J=E/(cL^B)\)，可把这部分压到任意对数小量。剩下的乘积差至少为 \(\gg X/(qaL^B)\)，因为实际有命中的盒满足 \(HE\asymp X/g\)。

### 一个足以结清该区间的平均估计

令
\[
\mathcal E=\frac{(\mathcal O)_+}{H(E/c)^2},\qquad
\omega=\frac1{M_X^2}\frac{(\log q/L)b(a)}{qa},
\]
并按实际标签、\(q,a,g\) 及有命中可能的二进盒求和。则足够证明
\[
\boxed{\displaystyle \sum \omega\,\mathcal E=o(L^{-11/2}).}
\tag{3}
\]
在 (3) 中，\(\mathcal O\) 可只保留上述长间隔、四素数互异的项，短间隔误差取足够大的固定 \(B\) 即可。

核对尺度如下。由 \(|A_g(D)|\le\tau(g)\tau(D)\) 和 \(\sum_{D\asymp H}\tau(D)^2\ll HL^3\)，Cauchy–Schwarz 给
\[
|\mathfrak T|\ll \frac{HE}{c}\,\tau(g)L^{3/2}
 \sqrt{\mathcal E+O(L^2c/E)}.
\]
原矩归一化中的 \(L\) 与高轴 Vaughan 权的 \(1/L\) 相消，因此乘回约 \(1/(XM_X^2)\) 后，\(HE/c\asymp X/(qa)\) 给出上面的 \(\omega\)。两个二进盒指标共 \(O(L^2)\) 个，而保留 \(b(a)\) 后
\[
\sum_a\frac{b(a)}a\sum_{g\mid(a,h)}\tau(g)^2
 \ll \sqrt L\prod_{\nu\mid h}(1+O(1/\nu)).
\]
右侧乘积在原标签差上平均有界，故 \(\sum\omega\tau(g)^2\ll L^{5/2}\)。再作一次加权 Cauchy–Schwarz 即得 (3) 的尺度。反过来，若这一部分的实际归一化有符号和绝对值沿某子序列至少为 \(\kappa>0\)，则其非对角量必须满足 \(\sum\omega\mathcal E\gg\kappa^2L^{-11/2}\)。 [#553 的共享标签差平均](https://github.com/Samsen879/a303656/pull/553/files)

作为精确地址复验，上一轮 \(X=10^{23}\) 的原生 Type II 点给
\[
(D,c,w,K,e)=
(816419302324643,\ 2977,\ 17157594360744,\
16160704168159679489,\ 58928563).
\]
两边 \(De+w=cK\) 均为 \(48110416308611365838753\)，且 \(K\equiv53\bmod108\)。这核对的是实际选中地址，不是对 (3) 的数值证据。

本轮没有证明 (3)。它把未决部分限定为原生长间隔的四素数有符号关联，保留真实标签差及全部计数门；同一低素数、短距离和对角项已从该主阶问题中排除。

**(3) 的 \(L^{-11/2}\) 尺度和模 \(108\) 限制都成立，后者不要求 \(D\) 落在同一个余类。** 进一步，对真实四素数非对角项作双逆元完备化时，实际窗口读到的低频已经有平方根量级的完备和。逐频取绝对值的预算比零频体积大一个正幂。下面有两组可复验的原生非对角地址，其符号相反。

### 核对 (3)

沿用分组 \(De+w=cK\)，其中 \(D=md/g,\ c=qa/g,\ w=h/g\)。同一行的两个命中满足
\[
e_2-e_1=cj,\qquad K_2-K_1=Dj.
\]
原模 \(216\) 切片和模 \(16\) 活跃支撑使 \(qaK_1\equiv qaK_2\bmod108\)。实际余量在 \(2,3\) 处都是单位，所以 \(qa,D\) 也都是模 \(108\) 单位。于是逐行有 \(108\mid j\)，可直接对不同的 \(D\bmod108\) 求和。

在尺度 \(D\asymp H,\ e\asymp E\) 上，\(\sum_D|A_g(D)|^2\ll H\tau(g)^2L^3\)。原归一化中的 \(L\) 与 Vaughan 权的 \(1/L\) 相消，且 \(HE/c\asymp X/(qa)\)。第一次 Cauchy–Schwarz 因而给 \(L^{3/2}\)；第二次用上一轮的 \(\sum\omega\tau(g)^2\ll L^{5/2}\)，再给 \(L^{5/4}\)。所以总界确为
\[
O\!\left(L^{11/4}\sqrt{\sum\omega\mathcal E+o(L^{-11/2})}\right).
\]
这里的 \(11/2\) 是当前绝对范数预算下的充分尺度。 [#553 的原切片与共享标签平均](https://github.com/Samsen879/a303656/pull/553/files)

### 双逆元完备化的实际障碍

固定一个真实非对角地址，取两组低轴乘积各自的一个素数 \(\ell_1,\ell_2\)，并令 \(M=\ell_1\ell_2\)。两素数互异。固定该地址的 \(c,j,w\) 后，必要条件为
\[
D\equiv-w\bar e\bmod\ell_1,\qquad
D\equiv-w\overline{e+cj}\bmod\ell_2.
\tag{4}
\]
在真实非对角项中，\(D,e,e+cj\) 的有关因子都小于这两个低轴素数，所以 \((w,M)=1\)。令 \(D(e)\) 为 (4) 的 CRT 地址。完备变换
\[
\mathfrak K(A,B)=\sum_{e\bmod M}^{\prime} e_M\!\big(A D(e)+Be\big)
\]
恰分解为两个素数模 Kloosterman 和，第二个另带一个单位相位。撇号排除分母为零的地址。

对任意单位频率 \(A\)，以及任意连续的 \(B_0\) 个频率，有
\[
\sum_B|\mathfrak K(A,B)|^2
=B_0\varphi(M)+O(M^{3/2}\log(2M)).
\tag{5}
\]
这不需要对 \(h\) 作随机化。证明时，在素数模上先对 \(|\mathrm{Kl}(a,b)|^2\) 作 Fourier 变换。零频恰为 \(p(p-1)\)；非零频归到
\(\sum_{x\ne0,-z}e_p(a(\bar x-\overline{x+z}))\)。代换 \(y=(x+z)/x\) 后是一个 Kloosterman 和删去一项，故未归一化变换为 \(O(p^{3/2})\)。在模 \(M\) 上相乘并完成区间和即得 (5)。只在一个素数分量为零的频率，用该分量的实际频率间距求和，同样落在所报误差内。 [Weil 的 Kloosterman 界](https://doi.org/10.1073/pnas.34.5.204)

取 \(D,e\) 区间长度分别为 \(H,E\)，令 \(A=1\)、\(1\le B\le M/(10E)\)。实际范围有 \(H\ll X^{1/3+19/50}\ll M\)、\(E\ll X^{19/50}\) 和 \(\sqrt M\gg X^{5/12}\)。因此 (5) 主项占优，结合 \(|\mathfrak K|\le4\sqrt M\)，这段频率的绝对和至少为 \(\gg (M/E)\sqrt M\)。相应区间 Fourier 权分别为 \(\gg H,\gg E\)，故**仅这一段**就使逐频取绝对值的预算至少为 \(H/\sqrt M\)。零频体积是 \(\asymp HE/M\)，两者之比至少为
\[
\frac{\sqrt M}{E}\gg X^{11/300}.
\]

这个结论也适用于与 \(M\) 互素的仿射进程：重编号后只改变频率的单位缩放和常相位。因而可固定真实 \(m,a\) 以保留 \(b(m)b(a)\) 与 \((m,a)=1\)，同时按原目标条件选低模类。两枚选定的 \(\ell_i\) 的符号也保持。这里的下界针对**完备变换后逐频付绝对值的预算**。它没有给真实 \(B(e)B(e+cj)\)、其余两枚素数条件和长窗混合和一个下界。

### 原生非对角复验

两组都取 \(X=10^{11},s=32,q=13,a=1,j=108\)。第一组的符号积为 \(+1\)，第二组为 \(-1\)。这两组分别使用真实的 \(h=532560,32304564\)，并保留原硬带、空掩码、真实布尔商及 \(g=1\)。


## Label average for the absolute budget

The divisor-weight bound used here also permits split primes. For (pmid h), after expanding the (g)-divisor weight, its local factor differs from the unweighted (b(a)) factor by (O(1/p)): the increment is at most a constant times ∑_{j>=1}(j+1)^2/p^j. The unweighted Euler product up to the search bound is (O(\sqrt{L})) by the odd inert valuation constraint and the Mertens estimate for split primes. To average the product (\prod_{p\mid h}(1+O(1/p))), expand it over squarefree divisors with weight (C^{\omega(e)}/e), absorb the fixed 2,3 factors, and apply the order argument from #553 to every remaining prime, not only inert primes. The count after fixing the other three exponents is (O(1/L+1/\operatorname{ord}_e(9))). The small-divisor mass is polylogarithmic in (\exp((\log(2L))^2)); the weighted large-divisor tail is (o(1)) uniformly by the same positive-η Rankin bound. The (q)-sum with (\log q/(Lq)) is bounded. Thus the two dyadic factors and the (\sqrt L) factor give (L^{5/2}), without moving the endpoints.
