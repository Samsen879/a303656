# Moving-shift two-axis Selberg factorization

The result here is about two **Selberg-square weights on an actual integer rectangle**, not the joint Boolean indicator for sums of two squares. The sharper audited forced-prime estimate in `forced_prime.md` supplies the weighted quotient step in this note; with it the final uniform error is O(log(4K)^(-1/20)). No assertion on the original unweighted A303656 constant follows.

**双轴分解可扩展到所有整数 \(1\le h\le2X\)。** 共根惯性素数的倒数和可以无界增长。关键是先在真实第二轴权重下为指定的 \(p\mid k\) 取得 \(1/p\) 平均因子，再用它控制第一轴展开的对数矩。这样无须预先固定共根集合。

## 定理

固定 \(Y\ge2\)，令 \(\mathcal P=\{p>Y:p\equiv3\bmod4\}\)。取
\[
E=X^\beta,\quad D=X^\alpha,\quad K=X/E,\quad
R_1=X^\gamma,\quad R_2=K^\theta,
\]
其中
\[
0<1-\beta<\alpha,\qquad 0<\gamma<\alpha,\qquad
\alpha+2\gamma<\beta/2,\qquad 0<\theta<\beta/(1-\beta).
\]
在真正的整数矩形
\[
\mathcal R_h=\{(d,e,n):D<d\le2D,\ E<e\le2E,\ d,e\in\mathcal P,\
               X<n\le2X,\ d\mid n,\ e\mid n+h\}
\]
上，分别以 \(1,\ W_{R_1}(n),\ W_{R_2}(n+h),\ W_{R_1}(n)W_{R_2}(n+h)\) 加权求和，记为 \(M_0,M_1,M_2,M_{12}\)。这里 \(W_R\) 是标准最优单根 Selberg 平方，归一化满足其 CRT 均值为 \(1/V(R)\)。

令 \(L=\log(4K)\)。对所有 \(1\le h\le2X\) 一致有
\[
\boxed{\displaystyle
 \frac{M_{12}(h)M_0(h)}{M_1(h)M_2(h)}
 =\mathfrak S_Y(h)+O(L^{-1/40}),\qquad
 \mathfrak S_Y(h)=
 \prod_{p\in\mathcal P}\left(1+\frac{p\mathbf1_{p\mid h}-1}{(p-1)^2}\right).
}
\]
常数可在 \(\theta\) 的任意固定允许紧区间上一致选取。例如 \((\beta,\alpha,\gamma,\theta)=(4/5,1/4,1/20,3/4)\) 仍在范围内，第二轴支撑为 \(K^{3/4}\)。

## 证明

### 1. 移动共根与素数模数的重数

设 \(w(q)=\prod_{p\mid q}(p-1)^{-1}\)，仅支持由 \(\mathcal P\) 组成的平方自由数。取 \(V(R)=\sum_{q\le R}w(q)\)、\(H_p(k)=1-p\mathbf1_{p\mid k}\)、\(H_q=\prod_{p\mid q}H_p\)。最优振幅为 \(V(R)^{-1}\sum_{q\le R}w(q)H_q\)。

先写 \(W_{R_1}(n)=\sum_{r\mid n}\rho(r)\)，其中 \(r\le R_1^2\) 且 \(|\rho(r)|\le3^{\omega(r)}\)。换元 \(n+h=ke\) 后，\(e>R_2\)，所以第二轴权重精确等于 \(W_{R_2}(k)\)。若 \(d\mid h\)，则 \(d\mid k\)，与 \(k\le4K<d\) 矛盾，故整行为空。

对其余 \(d\)，置 \(r_0=(r,h)\)、\(r_1=r/r_0\)。可用项必须满足 \(r_0\mid k\) 和 \((k,r_1)=1\)，素数 \(e\) 落在模 \(4dr_1\) 的一个既约类。固定 \(k\) 和模数后，\(d\) 是其中唯一大于 \(R_1\) 的素因子，且所有可能的 \(r_0\) 都整除 \((h,k)\)。因此同一模数的总绝对系数至多
\[
3^{\omega(r_1)}\sum_{r_0\mid(h,k)}3^{\omega(r_0)}
 \le 3^{\omega(r_1)}4^{\omega(k)}.
\]
这个界只在外层 \(k\) 平均中支付。由于 \(4dr_1\ll DR_1^2<E^{1/2-\varepsilon}\)，对最大端点误差用 Cauchy、Bombieri–Vinogradov 及 \(\mathcal E_q\ll E/\varphi(q)\)，可吸收 \(3^{\omega(q)}\)。外层用 \(W_{R_2}(k)\le4^{\omega(k)}\) 和乘法函数均值界，只增加固定对数幂。于是对任意固定 \(A\)，
\[
 M_{12}=
 \frac1{2V(R_1)}\sum_{d\nmid h}\frac1{d-1}
 \int_E^{2E}\ \sum_{(X+h)/t<k\le(2X+h)/t}
 W_{R_2}(k)G_h(k)\,\frac{dt}{\log t}
 +O_A(X/\log^A X).
\tag{1}
\]
其中 \(G_h(k)=V(R_1)\mathbb E_u W_{R_1}(uk-h)\)，\(u\) 在第一轴所涉素数的单位类上作 CRT 均匀平均。式 (1) 保留两个真实端点。被删除的 \(d\mid h\) 至多 \(O_\alpha(1)\) 个。 [Bombieri，On the large sieve](https://londmathsoc.onlinelibrary.wiley.com/doi/abs/10.1112/S0025579300005313)

### 2. 带指定素因子的商均值

记
\[
S(h)=\sum_{\substack{p\mid h\\p\in\mathcal P}}p^{-1},\qquad
s_k=\prod_{\substack{p\mid k\\p\in\mathcal P}}p,\qquad
B_h(k)=4^{\omega((s_k,h))}\prod_{p\mid s_k}\left(1+\frac3{p-1}\right).
\]
对某个固定 \(\epsilon>0\) 及 \(p\in\mathcal P,\ p\le K^\epsilon\)，有
\[
 \sum_{\substack{k\le4K\\p\mid k}}
 B_h(k)W_{R_2}(k)
 \ll e^{C S(h)}\frac{K}{p\sqrt L}.
\tag{2}
\]
无 \(p\mid k\) 限制的版本把分母 \(p\) 换成 \(1\)。此外，对 \(p\le L^2\)，右边可再乘 \(O(L^{-1/32})\)。下面给出这两个新增的一致性步骤。

**硬截断误差。** 用实带限函数平滑 \(U(z)=V(e^z)\)，误差核取 \(O_N((1+|z|)^{-N})\)。这种平滑来自 \(U\) 的半整数幂展开，用 Fourier 变换在零附近恒为 \(1\) 的 Schwartz 核卷积 \(\sqrt{z_+}\) 及其有限个导数。展开中的常数项为零，这也可从 \(\sum w(d)d^{-s}=b_0s^{-1/2}+O(s^{1/2})\) 看出。 [Granville–Koukoulopoulos，定理 1](https://link.springer.com/article/10.1007/s11139-018-0119-3)

在双除数核中把两个除数写成 \(ga,gb\)。小卷积指标 \(m\le K^\delta\) 的整数计数使用
\[
 \sum_{\substack{k\le4K\\[q,gab]\mid k}}B_h(k)
 \ll \frac{K}{[q,gab]}B_h([q,gab])e^{C S(h)},
 \qquad q=\operatorname{rad}(mp).
\]
这来自 \(B_h\) 的次乘法性和非负除数展开。把 \(q\) 的素因子分配到 \(g,a,b\) 或外部后，仍有 \(1/q\) 因子。选 \(\delta+\epsilon\) 足够小，剥除这些素因子只移动少量对数箱。大 \(g\) 的分支对 \(g\) 支付一个大对数箱的倒数质量；小 \(g\) 的分支迫使 \(a,b\) 同时落在大对数箱。箱质量由 \(O((1+j)^{-1/2})\) 变成 \(O(e^{C S(h)}(1+j)^{-1/2})\)。在对 \(m\) 的收敛 Euler 和中，\(p\nmid m\) 时 \(q\) 直接提供 \(1/p\)，\(p\mid m\) 时该 Euler 项为 \(O(p^{\sigma-2})\)，其中 \(0<\sigma<1/4\)。大 \(m\) 部分在 \(k=pn\) 上用原来的负幂尾。故带 \(p\mid k\) 限制的归一化振幅平方误差为
\[
 O\!\left(e^{C S(h)}\frac{K}{p\sqrt L}\frac{\log L}{L}\right).
\]

**频率积分。** 对 \(k=pn\)，在乘法均值前保留强制素数的两个 Fourier 因子。其余素数幂的乘法权一致有界，\(B_h\) 只把乘法均值的指数提高 \(O(S(h)+1)\)。具体地，令 \(a_p=\log p/L\)，并把两个频率缩放为 \(u,v\)。绝对双积分的核至多
\[
 \frac{\min(1,u a_p)\min(1,v a_p)(1+\min(u,v))}
 {(uv)^{3/2}(1+\min(u,v,|u-v|))^{1/16}} .
\]
前两项来自指定 \(p\)。分母的 \(1/16\) 来自对 \(|1-e^{itx}|\) 和 \(|1-e^{isx}|\) 使用平方差恒等式，再在 \(x\ge\max(1/s,1/|t-s|)\) 上积分余弦平方差。固定模素数定理把积分转为惯性素数倒数和。对 \(p\le K^\epsilon\) 有 \(\log(4K/p)\asymp L\)，因此这一估计在实际 \(n\) 区间上统一。

在高频块 \(u,v\ge T\ge1\) 上，双积分为 \(O(T^{-1/16})\)。在低频块 \(0<u,v\le T\) 上，用 \(u a_p,v a_p\) 上界前两项，得到 \(O(a_p^2 T^2)\)。两块振幅先分别平方再用平方和上界。取 \(T=1\) 得 (2)，取 \(p\le L^2,\ T=\sqrt L\) 得额外的 \(L^{-1/32}\)。无指定素数时，高频估计相同；固定低频 \(T=1\) 用振幅 \(O(\log p_{\min}/L)\) 和乘法均值，\(s_k=1\) 的层直接保留真权重 \(1\)。

### 3. 第一轴系数与移动 Euler 乘积

写 \(V(R)W_R=\sum_q b_R(q)H_q\)。由 \(H_p^2=(p-1)+(2-p)H_p\) 得到精确系数
\[
 b_R(q)=\frac1{V(R)}
 \sum_{abc=q} w(ab)\prod_{p\mid c}\frac{2-p}{(p-1)^2}
       V_{(q)}\!\left(\frac R{c\max(a,b)}\right).
\]
因此 \(|b_R(q)|\le3^{\omega(q)}w(q)\)。令 \(\eta_{p,h}=(p\mathbf1_{p\mid h}-1)/(p-1)\)。单位平均给出 \(G_h=\sum_q b_{R_1}(q)H_q\prod_{p\mid q}\eta_{p,h}\)。

在 \(q\le e^{\sqrt L}\) 上一致有
\[
 |b_{R_1}(q)-w(q)|
 \ll 3^{\omega(q)}w(q)L^{-1/2}(\log L)^C.
\tag{3}
\]
为核对增长的 \(q\)，用 Euler 逆因子写
\(V_{(q)}(R_1/M)=\sum_m c_q(m)V(R_1/(Mm))\)，其中
\(c_q(p^j)=(-1/(p-1))^j\) 对 \(p\mid q\) 成立。绝对系数和为 \(e^{O(S(q))}\)，其 \(\log m\) 矩至多 \(e^{O(S(q))}O(\log L)\)。当 \(\log M\le\sqrt L\)，在 \(\log m\le\tfrac14\log R_1\) 用 \(V(e^z)=v_Y\sqrt z+O(1)\)；其余用对数矩尾。所得比值主项为 \(\prod_{p\mid q}(1-1/p)\)，误差 \(O(L^{-1/2}(\log L)^C)\)。代入精确系数即得 (3)。

尾项可用一个对数矩统一支付。置 \(x_p(k)=3w(p)|\eta_{p,h}H_p(k)|\)。则
\[
 \prod_p(1+x_p(k))\ll e^{C S(h)}B_h(k),\qquad
 \sum_p x_p(k)\log p
 \ll \log L+\sum_{\substack{p\mid(h,k)\\p\in\mathcal P}}\log p.
\]
对右侧共同素数用 (2) 加权求和。\(p>K^\epsilon\) 的部分用 \(W_R(k)\le4^{\omega(k)}\) 和倍数计数，因 \(\sum_{p\mid h}\log p\le\log(2X)\)，仍有幂节省。对所有 \(h\le2X\)，
\[
 S(h)\le\tfrac12\log\log L+O_Y(1),\qquad
 \sum_{p\mid h}\frac{\log p}{p}\ll\log L.
\]
两式在 \(p=L\) 拆分即可。因而对 \(q>e^{\sqrt L}\)，用 \(\log q/\sqrt L\) 上界尾指示，得到与 (3) 同阶的归一化误差。 [Williams，Mertens 定理的等差数列版本](https://doi.org/10.1016/0022-314X(74)90032-8)

合并两段，\(G_h\) 可在实际第二轴平方权重下替换为
\[
 P_h(k)=\prod_{p\in\mathcal P}(1+w(p)\eta_{p,h}H_p(k))
\]
，绝对加权误差至多 \((K/\sqrt L)L^{-1/2}(\log L)^C\)。该乘积有一个直接的整数表达式：
\[
 \frac{P_h(k)}{\mathfrak S_Y(h)}
 =\mathbf1_{(s_k,h)=1}
   \prod_{\substack{p\mid s_k\\p\nmid h}}(1+1/(p-2)).
\tag{4}
\]

在 \(W_{R_2}\) 下，出现任何 \(p\le L^2\) 的异常质量由 (2) 的强化版及对 \(p\) 求和控制，归一化为 \(O(L^{-1/32}\log\log L)\)。估计 (4) 时用固定权 \(\prod_{p\mid s_k}(1+2/(p-1))\) 即可，故这里没有 \(e^{C S(h)}\) 损失。对 \(p>L^2\)，非共根乘积的偏差逐点为 \(O(1/L)\)；共同素数的倍数质量由 (2) 和 \(\sum_{p\mid h,\ p>L^2}1/p\ll1/(L\log L)\) 控制。于是对任意真实商区间 \(I\subset[K/2,4K]\)，
\[
 \sum_{k\in I}W_{R_2}(k)G_h(k)
 =\mathfrak S_Y(h)\sum_{k\in I}W_{R_2}(k)
   +O\!\left((K/\sqrt L)L^{-1/40}\right).
\]
这里已吸收 \(\mathfrak S_Y(h)\ll_Y\sqrt{\log L}\)。无第二轴权重时，同一绝对对数矩控制 \(q>e^{\sqrt L}\)；前缀用 \(\sum_{k\in I}H_q(k)=O(\sum_{d\mid q}d)\) 对 \(q>1\)，得 \(\sum_{k\in I}G_h(k)=|I\cap\mathbb Z|+O(KL^{-1/2}(\log L)^C)\)。将两式代入 (1)。其中每个商区间长度 \(X/t\ge K/2\)，避开 \(\mathcal P\) 的整数已经贡献 \(\gg K/\sqrt L\) 的第二轴质量，故可取所述比值。

## 增长与原生复验

所有 \(h\le2X\) 上，\(\mathfrak S_Y(h)\) 的最大数量级为 \(\sqrt{\log\log X}\)。上界见上述倒数和，取 \(h\) 为 \(p\le c\log X\) 的惯性素数之积可得同阶下界，其中 \(c>0\) 固定且足够小。原生 \(3/5\) 位移也能使因子无界。取 \(c_Z=\operatorname{lcm}_{p\in\mathcal P,\ 3<p\le Z}(p-1)\)，则
\[
 h_Z=(3^{c_Z}+1)-(1+1)=3^{c_Z}-1
\]
容纳前缀中所有这些共同素数，因而 \(\mathfrak S_Y(h_Z)\gg_Y\sqrt{\log Z}\)。任意两条不同数值的 \(3/5\) 标签若均不超过 \(2X\)，其正差直接落在定理范围内。


Run `python replay.py` and `python forced_shell.py` for exact native moving-shift, coincident-modulus, shell cancellation, and open/closed endpoint controls.
