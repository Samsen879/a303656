# 单一分裂域的校准与有限高度（P-GRH-60 续，CONDITIONAL）

## 1. 所用假设及结论

> 对每个正奇数 $M$ 和每对正因子 $u,v\mid M$，取 $\zeta_M=\exp(2\pi i/M)$ 和正实根。数域 $K_{M,u,v}=\mathbb Q(\zeta_M,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

这是 [P212](../n-tail-20261213/WEIGHTED.md) 的一部分。以下局部估计只用**该次指定**的 $K_{M,u,v}$，所取 $M$ 奇。若另取混合根子域，在 §4 单独说明。这里给出的线性式同时消去 archimedean 项、校准到既定主项。与 [SPECTRUM (228)](SPECTRUM.md) 相比，省去含 $i$ 的第二域，所需的起点较晚。与 [PRIMITIVE (330)](PRIMITIVE.md) 相比，不留实积分项，且降低高度。保留不舍入的线性式是为按真系数合并误差。

取奇数 $M$，$N=2M+1>2^{41}$，略过所有完全幂 $N=a^l,\ a,l\ge2$。$b=\lceil\lg N\rceil,\ T=11b$，$I_{u,v}(N)$ 是 $N$ 为素数且在 $K_{M,u,v}$ 完全分裂的指示。由 [SPLIT §2](SPLIT.md) 有 $d=uv\varphi(M)$，在本范围 $I_{u,v}$ 即 $u\mid M/\operatorname{ord}_N9,\ v\mid M/\operatorname{ord}_N25$ 的素数指示。设 $L(M)$ 如 [BRIDGEMODEL §1.1](BRIDGEMODEL.md)，也可换成任意实数 $0\le L(M)\le2M/\varphi(M)$。构造 §2 的同一变换 $V_N$，令
$$
 \mathcal Z_{M,u,v}=
    -\frac1{d\log N}\sum_{\substack{\rho\ {\rm of}\ \zeta_{K_{M,u,v}}\\
                    0<\Re\rho<1,\ |\Im\rho|\le 11b}} N^\rho V_N(\rho).
                                                                    \tag{2273}
$$
两侧、中心零点均计重数；和为实。则
$$
 \boxed{\quad
 \left| I_{u,v}(N)-\frac{L(M)}{uv\log N}-\mathcal Z_{M,u,v}\right|
      < 2^{38} b^{12} N^{7/2} 2^{-9b}.
 \quad}                                                             \tag{2274}
$$
常数右侧对 $b\ge42$ 均小于 $2^{-128}$，使用 $N\le2^b$ 和相邻比即可。此处高度之外的零点仍用 GRH 控制，不能只假设高度以内的零点在中线。

## 2. 同时消去两个干扰项

### 2.1 一个正的平滑核

设 $R=2/3,\ \lambda=104b/15,\ h=1/(5b)$。在三维单位球面取均匀面积概率，坐标 $(x,y,z)$。以 $e^{\lambda x}$ 加权，推至 $Rz$，再与四个 $[-h,h]$ 上的均匀概率密度卷积。所得密度除以在 0 的值，记为 $\sigma(t)$，**只作中心归一化**。其支撑在 $[-\delta,\delta],\ \delta=.69$，因为 $R+4h\le.69$。它偶、非负、在正侧非增，$\sigma(0)=1$，且 $|t|\le h$ 时 $\sigma(t)\ge1/2$。

事实上球面上的 $z$ 密度为 $1/2$，可用方位角与 $z$ 参数化，面元为 $d\theta\,dz$。给定 $z$，角平均为 $\exp(\lambda\sqrt{1-z^2}\cos\theta)$ 在 $0\le\theta<2\pi$ 的均值。奇次项消失，其余各项随 $|z|$ 非增。每次移动平均保留该性质；最后一次的积分区间含 $[0,h]$ 或 $[-h,0]$，即得下界。初始密度有界且分段连续，四次移动平均后有三阶连续导数。

设 $c_0$ 为归一化之前在 0 的密度值，$\Omega(s)=\int e^{st}\sigma(t)\,dt$。有
$$
   c_0\ge\frac{\sinh\lambda}{2\delta\lambda},\qquad
   \Omega(s)=\frac1{c_0}\frac{\sinh\sqrt{\lambda^2+R^2s^2}}
                                {\sqrt{\lambda^2+R^2s^2}}
                       \left(\frac{\sinh(hs)}{hs}\right)^4.          \tag{2275}
$$
对实 $s$ 旋转球面，把 $\lambda x+sRz$ 写成等长系数乘新的 $z$，再作一维积分即可。等式两侧均为整函数，平方根通过偶幂级数解释。$s=0$ 给总质量，除以支撑全长给第一个下界。

### 2.2 坏位置与主项

取 [PRIMITIVE §2](PRIMITIVE.md) 的根表 $\mathcal X$。写清如下。

* 固定根 $\log((N+M)/N)$。
* 对每个素数 $\ell\mid M$，写 $A=\ell^{v_\ell(M)}$。取 $N/2<k<2N$ 中 $k=\ell^a,\ a\ge1$ 且 $M/A\mid k-1$ 的每个 $\log(k/N)$。

令 $P(t)=\prod_{x\in\mathcal X}(1-t/x),\ k_0=\deg P$。根均非零。任一 $\ell$ 至多两项，只有 3 可给两项；故 $k_0\le\omega(M)+2$。由该文 (331) 前的乘积估计，
$$
    \prod_{x\in\mathcal X}(1+1/|x|)^2
      \le(4\cdot5\cdot191 M^{3/2})^2<2^{21}N^3,\qquad
    2k_0+2\le 2b/3 .                                                \tag{2276}
$$
后式对 $\omega(M)\le10$ 直接成立。最小 11 个奇素数积 $3710369067405>2^{41}$，再添的每个因子大于 8，故 $\omega(M)\ge11$ 时 $2^{b-1}>M>2^{3\omega(M)+8}$。

写 $f=\sigma P^2$，定义
$$
 \begin{split}
 \mu_j&=\int t^j(e^t+N^{-2}e^{-t}) f(t)\,dt,\qquad
 a=(1-1/N)^{-1},\qquad
 c=-\big(\varphi(M)L(M)/N+a\mu_1\big)/\mu_2,\\
 F(t)&=(at+ct^2) f(t),\qquad
 v(t)=(1-e^{-t}/N)F'(t),\qquad V_N(s)=\int e^{st}v(t)\,dt .
 \end{split}                                                        \tag{2277}
$$
$\mu_2>0$。$v(0)=1$。平方使 $v$ 在所有根仍为零。因此完全分裂的单颗提取与 PRIMITIVE §2.1 一致，未要求支撑内所有素数幂不分歧。同时
$$
    \int\frac{v(t)}{1-e^{-t}/N}dt=0,\qquad
     NV_N(1)+V_N(0)=-N(a\mu_1+c\mu_2)=\varphi(M)L(M).
                                                                    \tag{2278}
$$
第一式是全导数，第二式用 $(Ne^t+1)(1-e^{-t}/N)=Ne^t-e^{-t}/N$ 分部积分。这里 $v$ 可变号；后面的正性只用于估计 $\mu_j$。

### 2.3 远离零的矩下界

对次数至多 $k$ 的实多项式 $Q$ 和整数 $r\ge0$，
$$
     \int_0^1 x^r Q(x)^2dx\ \ge\
          \frac{Q(0)^2}{(r+1)\binom{k+r+1}{k}^2}.                   \tag{2279}
$$
这是有限维 Müntz 距离公式的一例，所用特例证明如下。只需 $Q(0)=1$。最小值存在且唯一，因为二次型正定。极小多项式与 $x,\ldots,x^k$ 正交。故有理函数 $\int_0^1 x^{s+r}Q(x)\,dx$ 的延拓为常数倍的 $\prod_{j=1}^k(s-j)/\prod_{j=0}^k(s+r+1+j)$。在 $s=-r-1$ 的留数为 1，确定常数 $(-1)^k/\binom{k+r+1}{k}$。在 $s=0$ 的值由正交性等于最小平方范数，代入得 (2279)。

在 $[-h,h]$，$\sigma(t)(e^t+N^{-2}e^{-t})\ge1/4$，并在整个支撑上至多 2。取 $r=2$ 用于 $P(hx)$，得
$$
    \mu_2\ge\frac{h^3}{12\binom{k_0+3}3^2}>b^{-9},
$$
因为 $k_0+3\le b/2$。对 $|t|\le h$，向左或右取一个长 $h$ 的子区间，将 $t$ 置于端点。再用 $r=0$，有 $|P(t)|^2\le4(k_0+1)^2\mu_0/h$。所以 $|t|\le h/(32(k_0+1)^2)$ 只承载至多 $\mu_0/2$ 的质量。由 Cauchy，
$$
   |\mu_1|/\mu_2\le\sqrt{\mu_0/\mu_2}\le32\sqrt2(k_0+1)^2/h
       \le26 b^3,\qquad a+|c|\le 2 b^9 .                          \tag{2280}
$$
末式用 $k_0+1\le b/3,\ a<2,\ \varphi(M)L(M)/N<1$。


## 3. 高度 $11b$ 的尾部与 explicit formula

### 3.1 变换的竖线界

取 $s=1/2+i\gamma,\ |\gamma|\ge T$。在中心分别为 $s$ 或 $s-1$、半径均为 $b/4$ 的两个闭圆盘上，$z=x+iy$ 满足
$$
   |x|\le 11 b/42,\qquad |y|\ge(43/44)|\gamma|.
$$
取平方根的非负实部，则 $\Re\sqrt{\lambda^2+R^2z^2}\le Rb$。确实，若 $A=\Re\sqrt{(\lambda/R)^2+z^2}>b$，比较实虚部得
$$
 (52b/5)^2=(1-x^2/A^2)(A^2+y^2)
       \ge b^2\big(1-(11/42)^2\big)\big(1+(43/4)^2\big)>(52b/5)^2 .
$$
因此 (2275) 第一因子的绝对值至多 $e^{Rb}$，用 $\sinh w/w=\int_0^1\cosh(uw)\,du$。又 $1/c_0\le20 b e^{-\lambda}$，四个移动平均因子合计至多
$$
       e^{44/210}(20/43)^4(T/|\gamma|)^4<.06(T/|\gamma|)^4 .
$$
合并得 $|\Omega(z)|\le2b\,e^{-94 b/15}(T/|\gamma|)^4$。对 $0\le j\le2k_0+2$，Cauchy 导数估计另乘 $j!(4/b)^j\le16$。$j\ge1$ 时由 (2276) 可用 $j!(8/(3j))^j$，到 32 逐项核验，此后相邻比 $\frac83(j/(j+1))^j<1$。$(1+1/j)^j$ 递增可由二项式系数逐项比较。

令 $U(s)=\int e^{st} F(t)dt$。多项式 $(at+ct^2)P^2$ 的系数绝对值之和至多 $2^{22}b^9N^3$，由 (2276)、(2280) 即得。故在两个圆心 $w$ 上分别有
$$
 \begin{split}
 |U(w)|&\le2^{27} b^{10}N^3\,2^{-9b}(T/|\gamma|)^4,\\
 |V_N(s)|&=|-sU(s)+(s-1)U(s-1)/N|\\
          &\le2^{28} T b^{10}N^3\,2^{-9b}(T/|\gamma|)^3,             \tag{2281}
 \end{split}
$$
这里 $e^{94/15}>2^9$。以上对绝对值取界发生在每个域的**截断尾部**，(2273) 中的项仍保留符号。

### 3.2 反演

使用开头的 $\zeta_{K_{M,u,v}}$ 的 GRH。在 [SPLIT (6)–(8)](SPLIT.md) 的单域式中取本域，$M$ 奇，$d\le M^3$，根判别式 $\le15d$，且全虚。照 [PRIMITIVE §§2.1、2.3](PRIMITIVE.md) 沿 $\Re s=2$ 反演。为核对核函数变化，$v$ 有紧支撑且为 $C^2$，两次分部积分给这条竖线的可积二次衰减。普通 Fourier 反演在这里也可直接证。将积分截到 $[-U,U]$，交换有限积分后为卷积 $\sin(Ut)/(\pi t)$；减去函数在 0 的值乘 $e^{-|t|}$ 后，除 $t$ 得可积的分段连续函数，可用有限阶梯函数作 $L^1$ 逼近，故其振荡积分趋零。所减项的积分为 $2\arctan(U)/\pi$ 乘该值，求导后积分即得。平移后在任意点同理。

于是 [SPLIT §3.3](SPLIT.md) 对对称零点对的可积控制不变，$1/(s-\rho)$ 项可写成沿正半轴的指数积分再换序。常数项因 $v(-\log N)=0$ 消失。Gamma 对数导数的级数逐项积分仍由 PRIMITIVE §2.3 在 $j\le2|s|$、$j>2|s|$ 分开的同一界控制，实积分由 (2278) 为 0。Dirichlet 系数侧留 $(\log N) I_{u,v}(N)$，极点侧为 $L(M)/(uv)$。因此未截断的 (2273) 给 (2274) 中所近似的差。

按 PRIMITIVE §2.3 取实点 $1/2+T$，$T=11b$ 仍满足 $T+1/2<N$，有
$$
 \sum_{|\gamma|>T}(T/|\gamma|)^3
 \le T\sum_\rho\frac{2T}{T^2+\gamma^2}< 5Td\log N .
$$
乘 (2281) 及 $\sqrt N/(d\log N)$，用 $5\cdot121\cdot2^{28}<2^{38}$，即得 (2274)。

## 4. 混合子域的同一条式子

若 $t\mid M,\ W\le(\mathbb Z/t)^2$，取 [PRIMITIVE §1](PRIMITIVE.md) 的 $K(W;M)$ 及其分裂指示。则 (2273)–(2274) 中 $d=\varphi(M)|W|$，$uv$ 换成 $|W|$。这个可选推论的 GRH 调用点是开头第一族 $(M,u,u),\ u\mid t$ 经 [SUBFIELD (253)–(254)](SUBFIELD.md) 所得的 $\zeta_{K(W;M)}$。确实仍含 $\zeta_M$，根判别式和次数界、根表以及中心分裂判据照 PRIMITIVE §1。主结论在分轴域上不需要此推广。


## 5. 核验与重放

本目录执行。第一行只用整数、有理数和指数、对数的有理区间。第二行是 mpmath 1.3.0 的 78 位诊断，不用于证明。

~~~sh
set -euo pipefail
python3 -I -B -S code/sphere.py | cmp - code/receipts/sphere.txt
python3 -I -B code/spheretest.py | cmp - code/receipts/spheretest.txt
~~~

* [sphere.py](code/sphere.py) 核常数、(2275) 球面部分的 1089 个双偶次矩、(2279) 从 0 至 64 次的 4290 个内积。反向枚举 $3\le\ell\le67$ 的 $2^{40}<\ell^a\le2^{44}$、$\ell^a-1$ 的奇因子和支撑内候选，所得 619 个候选在 $2^{41}<N\le2^{44}$，再正向检查所有根。最近一对是 $N=11688203696403,\ k=11688200277601$，相对距离 $3418802/11688203696403$。这里只测试分歧根，无需判断这些候选的素性。
* [spheretest.py](code/spheretest.py) 以四个区间之和的密度积分求 $c_0$，在 $s=1$ 把球面的直接积分与 (2275) 比较。在上述最近一对、第 42 位首个候选及 11 个不同因子的 $M$ 上，各取 $L=1, 2M/\varphi(M)$。六次 (2278) 极点项的相对误差均小于 $10^{-53}$，实积分按前五个几何级数项合计的绝对值小于 $10^{-56}$，在 $|\gamma|=T,2T,4T$ 的变换绝对值除以 (2281) 的比值小于 $10^{-61}$。这些没有测量数域的实际零点和。
* 核的球面积分与经典 Kaiser–Bessel 窗有关。原始文献未核实，标作 UNVERIFIED，不作依据。用到的旋转、矩和距离公式分别在 §§2–3 给出证明。
