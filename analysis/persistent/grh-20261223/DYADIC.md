# 用 dyadic 区间继续低位乘积递推

## 1. 递推用的两种素数权（P-GRH-30 · CONDITIONAL）

本篇的唯一零点假设如下。

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

在本篇的解析续算中只需 $(m,u,v)=(1,1,1)$ 第一族，即 $\zeta_{\mathbb Q}$ 的 RH。未核外部的 Schoenfeld 型显式常数，标 UNVERIFIED，不用它们。这里直接在 [SPLIT (6)](SPLIT.md) 取 $E=\mathbb Q$，把等式改用在一个肩宽随端点变化的紧支撑权。记 $\psi(x)=\sum_{p^a\le x,a\ge1}\log p$。对任意实数 $x\ge2^{16}$ 及整数 $k\ge16$、$R=2^k$ 有
$$
 \begin{split}
 |\psi(x)-x|&\le .45 x^{3/4},\\
 \sum_{R<p\le2R}\frac1p&\le\frac{1+1.62 R^{-1/4}}k,\\
 \sum_{R<p\le2R}\frac1{p^2}&\le\frac{.722+1.53 R^{-1/4}}{kR}.
 \end{split}                                                      \tag{121}
$$
只在这里的极远桥段递推中让误差按 dyadic 尺度下降。逐区间用全局 Mertens 余项之差会改大整条乘积的增长次数。

### 1.1 整个零点和

对 $\zeta_{\mathbb Q}$ 用 SPLIT (6) 在 $s=1$ 求值。记 Euler 常数为 $\gamma$，$\rho$ 跑过全部非平凡零点，计重数。**在此用 $\zeta_{\mathbb Q}$ 的 RH**，故 $\Re(1/(1-\rho))=(1/2)|\rho|^{-2}$。得到
$$
 \sum_\rho|\rho|^{-2}=2+\gamma-\log(4\pi)<.047 .                 \tag{122}
$$
具体地 $\zeta(s)-(s-1)^{-1}$ 在 1 处值为 $\gamma$，由逐项减 $\int_n^{n+1}t^{-s}dt$ 的局部一致收敛级数。由 P205 §1.3 的 Gamma 极限积，$\Gamma'(1/2)/\Gamma(1/2)=\lim(\log n-2H_{2n}+H_n)=-\gamma-2\log 2$，$H_n$ 为调和数。代入 $\xi'/\xi$ 即得。取 $\gamma\le H_{4096}-\log4096$ 和 $\pi>3.14159$，后者可用 $\pi/4=\arctan(1/2)+\arctan(1/3)$ 的交错级数下界。

### 1.2 紧支撑的单端截断

令 $\delta=.44 x^{-1/4}$。在 $[1,2]$ 令 $w_\pm=\log t/\log2$，向左取零，向右取常值 1，直到 $y=x$（上界）或 $y=xe^{-\delta}$（下界）。随后从 $y$ 至 $ye^\delta$ 按 $\log t$ 线性降至 0 并保持 0。相应的 Mellin 变换是
$$
 W(s)=\frac1{s^2}\left(\frac{y^s(e^{s\delta}-1)}\delta
                              -\frac{2^s-1}{\log 2}\right).
$$
沿 SPLIT §§3.2–3.3 的反演，取尺度 1，此处固定 $x$ 时在 $\Re s=2$ 的衰减上界可用 $10x^2/(\delta(1+|\Im s|^2))$。常数项因 $w(1)=0$ 消失，$(s-\rho)^{-1}$ 的积分为 $W(\rho)$，逐对换序同 §3.2。Gamma 的对数导数一半按
$$
 \frac12\frac{\Gamma'}{\Gamma}(s/2)
   =-\gamma/2+\sum_{j\ge0}\left(\frac1{2j+2}-\frac1{s+2j}\right)
$$
求积。$j\le2|s|$ 用 $1/(j+1)$，其余用 $|s|/j^2$ 给绝对和的可积控制。首个积分 $-W(0)$ 与零点公式的 $W(0)$ 抵消，其余为负几何和。因此
$$
 \sum_{p,a\ge1}(\log p)w(p^a)
  = W(1)-\sum_\rho W(\rho)-\int_1^\infty\frac{w(t)}{t(t^2-1)}dt ,
$$
求和中 $p$ 限素数。积分在 $[1,2]$ 用 $\log t\le t-1$，在 $[2,\infty)$ 用 $t^2-1\ge3t^2/4$，合计小于 1。两种权的左侧夹住 $\psi(x)$。有
$$
 |W(1)-x|\le x\delta e^\delta/2+1/\log2,\qquad
 \sum_\rho |W(\rho)|\le .047\left(
       \sqrt x(1+e^{\delta/2})/\delta+3.5\right).
$$
第二式再次用同一个 $\zeta_{\mathbb Q}$ 的 RH 及 (122)。三项误差除以 $x^{3/4}$ 后在 $x=2^{16}$ 不超过 $.441900$，随 $x$ 不增。

### 1.3 两个 dyadic 乘子

取 $a=1,2$，将 $\sum_{R<p\le2R}p^{-a}$ 放大到 $(\log R)^{-1}\int_{(R,2R]}t^{-a}\,d\psi(t)$。主项为 $\int_R^{2R}t^{-a}dt/\log R$。对余项分部求和并用上一节，其绝对值至多
$$
 \frac{.45 R^{3/4-a}}{\log R}
 \left(1+2^{3/4-a}+a\frac{1-2^{3/4-a}}{a-3/4}\right).
$$
代 $2^{-1/4}>.84$ 得 (121)。在本目录运行 `python3 -I -B -S code/rational_primes.py`，有理核验全部常数，并按 fibrekit 生成至 $2^{22}$ 的 295947 个素数。对 $[2^{16},2^{22}]$ 的素数幂跳跃两侧和两个端点作比较，另核六个 dyadic 区间的两个加权和。使用 $2^{64}$ 定点和 14 项 atanh 展开，$0\le z\le1/3$。向下的乘法误差每次先乘至多 $1/3$ 再增加少于 2 单位，每个幂误差小于 3。包含余项 $2^{65}3^{-29}/(29(1-1/9))$ 后每个对数不计首位的误差小于 100000 单位。
