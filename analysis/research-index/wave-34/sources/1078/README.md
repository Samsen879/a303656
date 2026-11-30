**在 \(10,14\bmod24\) 两个零漏筛切片上，完整标签的真布尔计数有正确阶的二阶矩上界。还能在模数按 \(X\) 的固定正幂增长的原生子族上，一致证明正比例目标有 \(\gg\sqrt{\log X}\) 条真标签。** 两个结论都使用实际整数窗 \([X,2X]\)。全切片的 \(o(X)\) 零事件仍缺一个中心化的跨标签相关估计。

记 \(b(m)=\mathbf1_{\{m=a^2+b^2\}}\)，\(L=\log X\)，以及
\[
\mathcal H_X=\{(c,d)\ge0: h_{c,d}=3^c+5^d\le X/2\},\qquad
R_X(n)=\sum_{(c,d)\in\mathcal H_X} b(n-h_{c,d}).
\]
数值相同的标签仍分别计数。此前的偶目标位置限制给出 \(U_X=R_X\) 在这两个切片上逐点成立。 [#1071 的核心族与移动截断](https://github.com/Samsen879/a303656/pull/1071)

### 全切片的真实二阶界

令 \(\mathbb E_r\) 表示 \([X,2X]\) 内 \(n\equiv r\bmod24\) 的实际均匀平均。对 \(r=10,14\)，有
\[
\mathbb E_r R_X\asymp L^{3/2},
\qquad
\mathbb E_r R_X^2\ll L^3.
\]
因此每个切片中都有固定正比例的目标满足 \(R_X\gg L^{3/2}\)。

首矩下界取 \(c\) 奇，且 \(r=10\) 时取 \(d\) 奇，\(r=14\) 时取 \(d\) 偶。这两支的余量均为 \(2\bmod8\) 且是模 \(3\) 单位。除以 \(2\) 后，布尔值不变，余量落在固定模 \(12\) 的 \(1\) 或 \(5\) 类。每个标签的移位窗长度为 \(X/2\)，端点与 \(X\) 同阶。固定算术级数的两平方计数给出每标签 \(\asymp X/\sqrt L\) 个真命中。此支有 \(\asymp L^2\) 个标签。首矩上界直接用无同余限制的 Landau 上界。 [Balog–Wooley 的两平方级数计数](https://www.cambridge.org/core/journals/canadian-journal-of-mathematics/article/sums-of-two-squares-in-short-intervals/7C093B8E6F356E6E426FCA77FD737F1F)

二阶界用以下统一估计。若 \(\Delta\ne0\)，在两个正余量都为 \(O(Y)\) 的整数窗上，
\[
\sum b(m)b(m+\Delta)
 \ll \frac{Y}{\log Y}\,\gamma(\Delta),
\qquad
\gamma(\Delta)=\prod_{\substack{p\mid\Delta\\p\equiv3\ (4)}}(1+2/p).
\tag{1}
\]
Nowak 的筛分母比较式 (4.3)–(4.8) 给出这一依赖关系。对两条斜率均为 \(1\) 的仿射式，删去的惯性素数恰由 \(p\mid\Delta\) 给出。未删素数的筛分母下界与移动的 \(\Delta\) 无关，所以 (1) 的起效阈值和隐常数可以统一。 [Nowak 原文](https://doiserbia.nb.rs/img/doi/0350-1302/2005/0350-13020591071N.pdf)

为避免对指数相位作独立假设，展开 \(\gamma\)，去掉至多贡献 \(5/3\) 的素数 \(3\)。固定四个指数中的三个，让剩下的 \(c\) 在长度 \(C\) 的指数进程中走，步长 \(a=1\) 或 \(8\)。对平方自由惯性模数 \(m\) 且 \(3\nmid m\)，差值被 \(m\) 整除的比例至多
\[
\frac{1}{\operatorname{ord}_m(3^a)}+\frac1C.
\]
相应的两个预算是
\[
\sum_m\frac{2^{\omega(m)}}{m\,\operatorname{ord}_m(3^a)}<\infty,
\qquad
\sum_{m\le Z}\frac{2^{\omega(m)}}m\ll\log(2Z),
\tag{2}
\]
其中两个求和都限于上述模数。第二式是维数一的 Euler 乘积上界。为验证第一式，把阶至多 \(T\) 的模数放入 \(\prod_{j\le T}(3^{aj}-1)\) 的平方自由除子。该乘积的对数为 \(O_a(T^2)\)。素数 \(p\le T^3\) 的因子乘积为 \(O((\log(2T))^2)\)，而 \(p>T^3\) 的倒数和为 \(O_a(1/T)\)。按阶的二进区间求和即收敛。

完整核心可由一个同阶指数矩形作上界，取 \(C\asymp L\)、\(Z=O(X)\)，所以异值标签对的平均 \(\gamma\) 一致有界。等值标签对另算。给定 \(h\) 和 \(d\)，至多有一个 \(c\)，故等值有序对至多 \(O(L^3)\) 个，各自的平均命中率为 \(O(L^{-1/2})\)。它们只贡献 \(O(L^{5/2})\)。由 (1) 可得二阶界，再由 Paley–Zygmund 得正比例结论。

### 一个真正增长的原生子族

固定 \(0<\varepsilon<1\)。对所有充分大的 \(X\)，以下结论一致适用于所有**偶数** \(k\ge2\) 且 \(A=3^k\le X^{1-\varepsilon}\)。取 \(r=10\) 或 \(14\)，分别置 \(d_0=0\) 或 \(1\)。任选 \(\rho\bmod32\) 满足 \(\rho\equiv r\bmod8\)，在原窗内取
\[
n\equiv\rho\pmod{32},\qquad n\equiv5^{d_0}+2A\pmod{3A}.
\]
该进程模数为 \(96A\)，并且完全落在 \(r\bmod24\) 切片中。令 \(c_0\) 为唯一满足 \(3^{c_0}+5^{d_0}\equiv\rho-8\bmod32\) 的偶类 \(c_0\bmod8\)。保留核心中满足
\[
c\ge k+1,\quad c\equiv c_0\bmod8,\qquad
d\equiv d_0\bmod8A,\quad 5^d\le X/8
\]
的标签，记其数量为 \(N\)，真命中计数为 \(W\)。

令 \(Y=X/(8A)\)。对这条进程上的每个目标和每条保留标签，
\[
u=\frac{n-h}{8A}\in\mathbb Z_{>0},\qquad u\equiv1\bmod12,\qquad b(n-h)=b(u).
\tag{3}
\]
这里 \(5^{8A}\equiv1\bmod3A\) 由 \(v_3(5^2-1)=1\) 得到，模 \(32\) 的条件给出 \(u\equiv1\bmod4\)。因子 \(8\) 不影响惯性赋值，因子 \(3^k\) 的赋值为偶数。每标签在两个**实际**端点之间读取步长为 \(12\) 的 \(u\)。

该子族满足
\[
N\asymp_\varepsilon L(1+L/A),\qquad
\mathbb EW\asymp_\varepsilon \frac{N}{\sqrt{\log Y}},\qquad
\mathbb EW^2\ll_\varepsilon \frac{N^2}{\log Y}.
\tag{4}
\]
期望取上述移动进程的实际均匀平均。首矩只需模 \(12\) 的固定模定理，且 \(\log Y\asymp_\varepsilon L\)。对异值对，(1) 在商窗应用，\(\Delta=(h-h')/(8A)\)。用于 (2) 的 \(m\) 与 \(8A\) 互素，所以 \(m\mid\Delta\) 等价于 \(m\mid h-h'\)，仍可使用原生 \(c\) 步长 \(8\) 的阶数。容纳全部保留标签的矩形有 \(\asymp_\varepsilon L\) 个 \(c\) 和 \(D\asymp1+L/A\) 个 \(d\)。把 \(3^c\le X/4\) 加到矩形中给出同阶下界。等值对至多 \(ND\) 个，其贡献相对于 \(N^2/\log Y\) 小 \(O_\varepsilon(L^{-1/2})\)。

于是每条这样的进程中，至少固定正比例的目标有 \(R_X\ge W\gg_\varepsilon \sqrt L\)。在 \(A\ll L\) 时，得到更强的 \(W\gg_\varepsilon L^{3/2}/A\)。这一结论允许 \(96A\) 为 \(X\) 的固定正幂，且无需增长模数下的两平方分布定理。

### 仍缺的全切片估计

令 \(f_h(n)=b(n-h)\)，\(\mu_h=\mathbb E_r f_h\)。下面这一条单边估计足以把全切片核心零事件降到 \(o(X)\)：
\[
\sum_{\substack{\lambda,\lambda'\in\mathcal H_X\\h_\lambda\ne h_{\lambda'}}}
 \left(\mathbb E_r[f_{h_\lambda}f_{h_{\lambda'}}]
       -\mu_{h_\lambda}\mu_{h_{\lambda'}}\right)
 \le o(L^3).
\tag{5}
\]
等值对已经是 \(O(L^{5/2})\)，故 (5) 会给出 \(\operatorname{Var}_r R_X=o(L^3)\)。由首矩下界和 Chebyshev 即得目标。现有的 (1)–(2) 只把未中心化的总相关控制到 \(O(L^3)\)，与要消掉的首矩平方同阶。移动子族的正比例结论也只保证每条进程中一部分目标命中。两者均未证明 (5) 或全切片的 \(o(X)\) 零事件。



Run `python3 -I -S -B replay.py` in this directory to reproduce the controls.
