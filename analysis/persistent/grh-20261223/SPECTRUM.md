# 校准到单一候选的零点和

## 1. 结论与使用的域（P-GRH-60 · CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

只对**当前** $(m,u,v)=(M,u,v)$ 的这两个数域 $K,L$ 调用该假设。取正奇数 $M,\ N=2M+1>10^7,\ u,v\mid M$，$d=uv\varphi(M)$。$b=\lceil\log_2 N\rceil$，$T=256b$。用 $L(M)$ 表示 [CALIBRATION (194)](CALIBRATION.md) 的校准系数，与数域 $L$ 区别。对 §2 给出的同一个光滑权的 Mellin 变换 $W_N$，定义
$$
 \begin{split}
 Z_E(T)&=\sum_{\substack{\rho=1/2+i\gamma\text{ of }\zeta_E\\|\gamma|\le T}}
              N^{1/2+i\gamma} W_N(1/2+i\gamma),\\
 Z_{M,u,v}&=-Z_K(T)/d+Z_L(T)/(2d).
 \end{split}                                                     \tag{227}
$$
求和过临界带内的零点，含重数、上下两侧和中心零点。$Z_{M,u,v}$ 实。则
$$
 \boxed{\quad
 \left|\Theta_{M,u,v}(2M)-\frac{L(M)}{uv}-Z_{M,u,v}\right|<N^{-11/2}.
 \quad}                                                          \tag{228}
$$
左边 $\Theta$ 为 [CENTERING §1](CENTERING.md) 的单候选完全分裂权。$W_N$ 只看 $M$、$N$ 是否为整数真幂、$M$ 的素因子和校准乘积，不检验 $N$ 的素性，也不读 $N$ 上的两阶。它允许有符号。取此高度已能通过舍入精确恢复单个 $0/1$，见 §4。**没有对不同域的零点和之间的相消作任何假设。**

## 2. 消掉会混入的高幂和分歧项

在 $[7N/10,7N/5]$ 中考察 [SPLIT (5)](SPLIT.md) 的 Dirichlet 系数。若 $n=\ell^a$ 对应 $K$ 或 $L$ 上某个非零系数，那么某个 $\ell$ 上方素理想的剩余次数 $f$ 满足 $f\mid a$。写 $A=\ell^{v_\ell(M)},H=M/A$。两域均含 $\zeta_H$。约去素理想后，$H$ 个 $H$ 次单位根互异，因为 $\ell\nmid H$，所以 $H\mid\ell^f-1$，从而 $H\mid n-N$。这对分歧素理想也对。如果 $\ell\nmid M$ 则 $H=M>2N/5$，故 $n=N$。这一点也排除了 2 的各幂。

对每个 $\ell\mid M$，取上述闭区间内满足 $H\mid n-1$ 的正幂 $n=\ell^a,\ a\ge1$。每个 $\ell$ 至多一项，因端点比为 2 而 $\ell\ge3$。此时 $n\ne N$，置
$$
 t_\ell=3\log(n/N),\qquad
       |t_\ell|\ge \frac{3|n-N|}{\max(n,N)}
                    \ge\frac{15H}{7N}>\frac1A .
$$
令 $\mathcal R$ 为收得的素因子集，$r=\#\mathcal R$。定义
$$
 \begin{split}
 B&=8b,\quad l=2B+2r+2\le18b,\qquad
 Q(t)=\prod_{\ell\in\mathcal R}(1-t/t_\ell)^2,\quad
 P(t)=(1-t^2)^B Q(t),\\
 I_j&=\tfrac13\int_{-1}^1t^j P(t)(e^{t/3}+1/N)\,dt\quad(j=0,2),\\
 \varepsilon_N&=\mathbf1_{\not\exists a,k\in\mathbb Z_{\ge2}:\ a^k=N},\qquad
 \lambda_N=\frac{2\varphi(M)L(M)/N-\varepsilon_N I_0}{I_2},\\
 w_N(y)&=\mathbf1_{|t|\le1}P(t)(\varepsilon_N+\lambda_Nt^2),
                  \qquad t=3\log y,\qquad
 W_N(s)=\int_0^\infty w_N(y)y^s\,\frac{dy}{y}.
 \end{split}                                                      \tag{229}
$$
这里 $r\le\log M/\log3<2b/3,\ b\ge24$。$P\ge0$ 在 $[-1,1]$ 非恒零，故 $I_2>0$。支撑满足 $7/10<y<7/5$。§2 开头列出的所有异位候选都被消去。$n=N$ 为真幂时也被消去，合数且非真幂时本来就没有系数。若 $N$ 为素数，则 $N\nmid30M$，$N\equiv3\bmod4$，且 $w_N(1)=1$，由 [P98 (Z1)](../n-tail-20261213/ZEROSETS.md) 和 SPLIT §2.2，此时系数差恰等于 $\Theta_{M,u,v}(2M)$。

因 $M>1$ 两域均全虚。对 (229) 可逐项沿用 SPLIT §3.2–3.3 的 (7)。具体地在两端点有 $B$ 重零，对 $s=2+it$ 分部积分两次得 $|W_N(s)|\le 12 l^2 2^B\|Q\|_1(1+|\lambda_N|)/(1+t^2)$，$\|\cdot\|_1$ 是多项式各系数绝对值之和。Mellin 反演也可对对数坐标上的这段多项式逐项做：如 SPLIT §3.2，将两个端点的 Taylor 展开各乘向左的半直线示性，再用右端点项减去左端点项；前 $B$ 项为零。半直线上的 $j$ 次幂除以 $j!$ 的反演由 $1/s^{j+1}$ 向左或右闭合得到，$j\ge B$。对向左的半直线取距端点的非负距离作自变量，在 $\Re s=2$ 上反演。$w_N(1/N)=0$，故常数项和换序如原证明。归一化的 Gamma 对数导数相消。按 (229) 精确地有
$$
  \frac{NW_N(1)+W_N(0)}{2d}
       =\frac N{2d}(\varepsilon_N I_0+\lambda_N I_2)
       =\frac{L(M)}{uv}.
$$
因此在 (227) 取全部零点时，(228) 绝对值内的差恰为零。这个校准包含在 $s=0$ 的一项。

## 3. 高度以外的绝对误差

### 3.1 归一化的大小

记 $J=\int_{-1}^1P(t)\,dt$。$\sin^2\theta\,P(\cos\theta)$ 是次数至多 $l$ 的非负三角多项式。每个 Fourier 系数绝对值至多常数项，即
$\pi^{-1}\int_{-1}^1\sqrt{1-t^2}P(t)\,dt\le J/\pi$。故其最大值至多 $(2l+1)J/\pi\le lJ$。在 $t=0$ 得 $J\ge1/l$，在 $|t|\le1/2$ 得 $P(t)\le2lJ$。因而 $|t|\le1/(8l)$ 最多含 $J/2$ 的积分。于是
$$
  I_2\ge\frac{.7}3\frac{J}{128l^2}>\frac{J}{550l^2},
               \qquad I_0<J/2 .
$$
校准系数精确满足
$$
 0<\frac{\varphi(M)L(M)}M
     =2\prod_{\substack{\ell\ge3\ {\rm prime}\\\ell\nmid M}}
                (1-1/(\ell-1)^2)\le2
$$
（乘积正性见 CALIBRATION §4）。故 $|\lambda_N|\le1800l^3$。同时
$$
 \|Q\|_1\le\prod_{\ell\in\mathcal R}(1+\ell^{v_\ell(M)})^2\le M^3,
 \qquad 1+1800(18b)^3<2^{2(b-1)}<N^2 .
$$
第一式用 $(1+A)^2\le A^3$ 对 $A\ge3$，第二式在 $b=24$ 核一次，左侧增长倍率小于 2。

### 3.2 零点尾和

在 $\Re s=1/2$ 分部积分 $B$ 次，求导前多项式次数至多 $l$，系数范数至多 $2^B N^5$。取 $l(l-1)\cdots(l-B+1)\le(l-(B-1)/2)^B$，有
$$
 |W_N(s)|\le \frac23e^{1/6} N^5
             \left(\frac{6(l-(B-1)/2)}{|s|}\right)^B .
$$
因此在 $|\gamma|\ge T$ 时，$6(l-(B-1)/2)\le87b,\ (87/256)^8<2^{-12}$ 给
$$
             |W_N(1/2+i\gamma)|\le N^{-7}(T/|\gamma|)^2.
$$
这里调用 $(M,u,v)$ 两域的 Dedekind zeta 的 GRH。由 SPLIT §2.3，按重数相减后零点误差的绝对值可用 $L$ 的每个零点按 $1/(2d)$ 计。取该篇 (8) 中 $\beta=T,\ s_0=T+1/2$。由 $2dc<4N^3,\ s_0\le N$，右端至多 $5\log N$。于是舍弃部分至多
$$
 \sqrt N\, N^{-7}\frac1{2d}\sum_{|\gamma|>T,\ \zeta_L}
             \frac{2T^2}{T^2+\gamma^2}
      \le N^{-13/2}\cdot5T\log N<N^{-11/2}.
$$
末步用 $5T\log N\le896 b^2<2^{b-1}$，在 $b=24$ 成立且以后右侧增长更快。这证明 (228) 的全部量词。

### 3.3 重放

~~~sh
python3 -I -B -S code/spectral.py
~~~

从素数幂反向枚举 $11\le N<65536,\ N\equiv3\bmod4$，共 16382 个候选。中心为素数 3282 个，中心为真素数幂 10 个。115 个可能的异位项与逐 $\ell\mid M$ 枚举相符，其中底数 $3\bmod4$ 且幂次奇的有 10 个。另在 $\ell\le181,\ 3\le a,\ \ell^a\le2^{31}$ 的反查中得到 346 个 $N>10^7$ 的例子，含 $N=1073315883,\ n=1073283121$。核 $24\le b\le1024$ 的有理端点，再选 26 例以有理区间检查 $I_2$ 和归一化，其中 21 例有异位项、3 例为真幂。此处 $\int_{-1}^1t^j(1-t^2)^Bdt$ 用分部积分递推，$e^{t/3}$ 取到 32 次并加余项，$2c_2$ 取 $[1.320,1.322]$。没有用机器求实际零点。

## 4. 只用指定域的联合零点和（P-GRH-61 · CONDITIONAL）

假设为 §1 原文和 [RESIDUE §1](RESIDUE.md) 的确定参数 $Q,\mathcal L$。对每个 $c,t$，下述谱检验与 (220) 相差至多 $4\cdot10^{-10}$。也可用单次舍入给出无误差版本。将有限的点态替换放在 (220) 的同一个检验向量内，才保留不同域的相消。

### 4.1 完全确定的形式权

对每个奇 $M,\ N=2M+1>10^7$ 和 $h,g\mid M$，**不测 $N$ 素性**。$D=[h,g]$。把 (219) 依原定义代入 $N,M,h,g$，得 $W^\natural(M,h,g)$，只作下列说明。

* $D=1$ 或 $N>2^{38},D\le300001$ 取 0。前者在实际素数上不出现，后者由 [P-NTAIL-93](../n-tail-20261213/COMPRESS.md) 排除。$N\le2^{38},q<Q$ 及 $(C,D)\in\mathcal L$ 一律取 0。在 $N\le2^{38}$ 的未付前缀按 RESIDUE §1.2 原系数。
* 零目标的模幂检验直接改成 $\epsilon_3(N)^{c_1}\epsilon_5(N)^{c_2}=-1$。这里 $\epsilon_3=-1$ 当 $N\equiv1\bmod3$，其余 $+1$。$\epsilon_5=+1$ 当 $N\equiv\pm1\bmod5$，其余 $-1$。确实对于实际素数，$M/D$ 为奇数，故 $3^D,5^D$ 分别是两个平方符号。由 [HEIGHT §2 的符号筛](../n-tail-20261213/HEIGHT.md) 的单位根证明，$-3$ 是平方等价于有非平凡三次单位根（方程 $x^2+x+1=0$），而 $-1$ 非平方。取代数闭包内本原五次单位根 $z$，$x=z+z^{-1}$ 满足 $x^2+x-1=0$，有 $x^N=x$ 等价于 $z^N=z$ 或 $z^{-1}$，故 5 为平方恰在 $N\equiv\pm1\bmod5$。对合数只按定义取值。
* (215) 只测试该类型的表列条件，包括 (216) 的两条补充和 (207)–(208)。不需知道实际目标。$N>2^{38}$ 时有 $0\le W^\natural\le W_0$，其中 $W_0$ 见 RESIDUE §1.3，包含 $\Gamma$、不删类型、不截顶。这里 (173) 的 $\Gamma\ge1$，因为第二支有 $41/(16\sqrt[3]{16})>1$。

沿用 (220) 的 $\sigma=\sigma_j(M,h,g),\ \psi_j,\ B_{j\sigma}$，以 $\nu^\dagger=L(M)\varphi(h)\varphi(g)/(M^2\log N)$ 写
$$
 \begin{split}
 W^\flat(M,h,g)&=W^\natural(M,h,g)
                  -\log N\sum_{j\ge38}\psi_j(N) B_{j\sigma}(t),\\
 \mathcal A_c(t)&=\sum_{M,h,g}\nu^\dagger\big(W_0-W^\natural\big),\\
 \mathcal F(t)&=\sum_{D>1,\ D\ {\rm odd}}d_D F^\circ(D) S_D(t),\\
 K_{M,u,v}(c,t)&=\frac1{\log N}
    \sum_{x\mid u,\ y\mid v}\mu(u/x)\mu(v/y)\,W^\flat(M,M/x,M/y).
 \end{split}                                                       \tag{230}
$$
上式 $M$ 的范围是本节开头所定。$\mathcal A_c$ 在 $Q=\infty$ 时非负。若 $Q$ 有限，须保留其中来自未收前缀的负项。各形式量仅由整数、因子分解及规定的实函数确定。

### 4.2 有误差和无误差两种陈述

记 (220) 左边为 $\mathcal D_c(t)$。定义
$$
 \begin{split}
 \Sigma_c(t)&=\lim_{x\to\infty}
       \sum_{\substack{M\ {\rm odd}\\10^7<2M+1\le x}}
           \sum_{u,v\mid M} K_{M,u,v}(c,t)\,Z_{M,u,v},\\
 \mathcal D_c(t)&=\Sigma_c(t)-\mathcal A_c(t)-\mathcal F(t)+E_c(t),
                    \qquad |E_c(t)|<4\cdot10^{-10}.                 \tag{231}
 \end{split}
$$
两端同时有限或同时为正无穷，误差按下节的绝对收敛级数定义。若 $Q=\infty$，可换为 $|E_c|<3\cdot10^{-16}$。因此 $\Sigma_c(t)-\mathcal A_c(t)-\mathcal F(t)\le\delta-4\cdot10^{-10}$ 对所有 $c,t$ 是 (220) 的充分条件。也可在 (231) 中以
$$
 \widehat Z_{M,u,v}
     =(\log N)\left\lfloor\frac{L(M)/(uv)+Z_{M,u,v}}{\log N}
                                   +\frac12\right\rfloor-\frac{L(M)}{uv}
                                                                    \tag{232}
$$
替换 $Z$。此时 $E_c=0$，右端不超过 $\delta$ 对所有 $c,t$ **等价于** (220)。由 (228) 舍入不会落在平局。检验只含指定 Dedekind zeta 函数在显式高度内的零点和形式权，未用素性或真实阶作输入。未给这项计算的可行性承诺，也未由逐域 GRH 估计证明所需上界。

### 4.3 证明

每个有限的 $M$ 段由 [CENTERING (188)–(190)](CENTERING.md) 精确给
$$
 \sum_{M,u,v}K_{M,u,v}
       \left(\Theta_{M,u,v}(2M)-\frac{L(M)}{uv}\right)
    =\sum_{p=N\ {\rm inert}} W^\flat(M,h_p,g_p)
       -\sum_{M,h,g}\nu^\dagger W^\flat .
$$
两边的 $M$ 限同一段。这里主项是 (189) 中把 $J(M)$ 换成 $L(M)$。在整个模型对 $W^\flat$ 求和时，减去的类均值总和是
$\sum_{j,\sigma}P_{j\sigma} B_{j\sigma}=\sum_{M,h,g}\nu^\dagger W_0$。等号使用 $W_0$ 只在 $N>2^{38}$ 非零、这些点上三角形权之和为 1；在分母则连首窗左肩也保留。故模型总和等于 $-\mathcal A_c(t)$，实际素数上的 $W^\flat$ 总和等于 $\mathcal D_c(t)+\mathcal F(t)$。这些换序仅对非负项逐支使用。模型正负项有限由 (198) 和有限首段，真表的负项由 (222)、(217) 有限。这里只用 $(1,1,1)$ 第一域的 RH 和 (203) 中 $(D_0r,A_0s,B_0t)$ 的两域 GRH，记号同 ATOMS §2。无限真表正项允许发散。由 (228) 使用各 $(M,u,v)$ 两域的 GRH 得 (232) 的精确恢复。整个推导不任意重排不同 $M$ 的带符号项。

为去掉舍入，先对 $u,v$ 的系数绝对值求和。因 $I(r)\le\sqrt r$（分别检查 $\ell=3,\ 5\le\ell\le31,\ \ell>31$），$D/H\le\sqrt D$，有 $W^\natural\le20/3,\ W_0\le(20/3)\tau(r)\le7N$。若 $N,N'$ 同在一个 $\psi_j$ 的开支撑中，则 $N/4<N'<4N$ 且 $\log N/\log N'<2$。所以 $\log N B_{j\sigma}\le56N$，$|W^\flat|\le64N$。每个 $M$ 共有至多
$$
 \left(\sum_{u\mid M}\tau(u)\right)^2\le\tau(M)^4\le16M^2<4N^2
$$
个乘积项。用 $\log N>16$，总截断误差至多
$$
  \sum_{N>10^7}16 N^3 N^{-11/2}
       \le \frac{32}{3}(10^7)^{-3/2}<4\cdot10^{-10}.
$$
这里把 $N$ 放宽到所有整数。若 $Q=\infty$，则 $N\le2^{37}$ 的 $W^\flat=0$，用 $(32/3)2^{-111/2}<3\cdot10^{-16}$ 即可。这个绝对误差保证 (231) 的极限存在，不能用它把 $\Sigma$ 内各域、各零点分成互不相关的随机数。

### 4.4 检验

~~~sh
python3 -I -B -S code/joint_zeros.py
~~~

用 fibrekit 至 250000 的 11046 颗惰性素数比对两个符号。另取 $17\le M<512$ 奇数、$6\le j\le9$、$K_j=3$。四种 parity、4869 个形式阶对、20 个类、82 个真素数。测试中以十位二进有理对数、$2c_2=33/25$、小型截顶与删项代替正式权，用真实分裂指示减模型代替完整谱，再人为加入正负 $N^{-6}$ 的误差。每个 $c$ 都核得主项差、带符号和与原检验的等式，以及舍入和误差方向。每次至少有 153 个正、557 个负的合并系数。这只检验有限等式和符号，不能证明无限偏差上界。
