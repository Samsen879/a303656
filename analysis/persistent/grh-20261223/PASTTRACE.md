# 由较小素数幂限制下一区间的分裂计数

## 1. 单域 GRH 的一个预测公式（P-GRH-110 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

本篇每次只用**一个**下列域 $E$ 的 Dedekind zeta 的 GRH。$m\ge3$ 为奇数，$u,v\mid m$，$E=\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 或 $E=\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$。令 $d$ 为次数，$A$ 为绝对判别式的自然对数，$c(n)$ 为 $-\zeta'_E/\zeta_E$ 的 Dirichlet 系数。由 [SPLIT §2](SPLIT.md) 有 $d=uv\varphi(m)$ 或其两倍，$A\le d\ln(15d)$，域全虚。全文 $\ln$ 为自然对数。

### 1.1 陈述

取整数 $k\ge3$ 和实数 $\lambda>S$，置
$$
 \begin{split}
 U&=d(4+\ln(15d)),\quad \tau=1024 U,\qquad S=2k\tau,\\
 h(y)&=\left(\frac{\sin(\tau y)}{\tau y}\right)^{2k},\quad h(0)=1,\\
 f(x)&=(2\pi)^{-1}\int_{\mathbb R} h(y)e^{-ixy}\,dy,\qquad
 N=\left\lceil64\tau\big(4(k-1)+\ln(32\tau)\big)\right\rceil .
 \end{split}                                                         \tag{3072}
$$
$f$ 是 $2k$ 个 $[-\tau,\tau]$ 上均匀密度的卷积，支撑于 $[-S,S]$。定义需要估计的**单侧**加权和
$$
 T_E(\lambda)=\sum_{0\le x_n\le S}\frac{c(n)}{\sqrt n}f(x_n)e^{-x_n},
                 \qquad x_n=\ln n-\lambda .
$$
按 §2 只输入 $d,A$、$n<e^\lambda$ 的 $c(n)$ 和上述参数，解一个 $N$ 维正定线性系统，所得实数 $\mathcal P_E(\lambda)$ 满足
$$
   \boxed{\qquad |T_E(\lambda)-\mathcal P_E(\lambda)|
                     \le 48U e^{-(k-1)/2} .\qquad}                    \tag{3073}
$$
这里用真系数和精确实数运算。预测值的定义用一维积分，不需先知零点，也不含 $n=e^\lambda$ 的系数。$c(n)$ 在更早的 $n\le e^{\lambda-S}$ 只有 $n\le e^S$ 的那些可能用到。支撑上端、输入上端和维数是三个不同的量。$N$ 有显式界并不意味着对任意大 $E$ 都算得动。

例如对所有 $p\nmid30m$、$e^\lambda\le p\le2 e^\lambda$ 且在 $E$ 完全分裂的素数，计数为 $n_E$，有
$$
       n_E\le\frac{48\tau\sqrt k\, e^{\lambda/2}}{d\lambda}
                 \left(\mathcal P_E(\lambda)+48U e^{-(k-1)/2}\right).
                                                                        \tag{3074}
$$
这条上界还可只数惰性素数。真正的用途是控制**预测偏差**；尚无对预测值本身的充分上界。不能把 (3073) 的误差直接当成从主项减去后的分裂误差。

### 1.2 不要求比较表具有整数重数

保持 $E$ 的 $A,d$。若另一张实系数表 $\tilde c(n)$ 在 $n<e^\lambda$ 与真表相同，只要求其在支撑 $[-\lambda-S,\lambda+S]$ 通过下述 (3075) 的非负谱检验，则 (3073) 对 $\tilde T_E$ 仍用**同一预测值**。允许测试谱为任意非负实测度，要求有关积分收敛。由此 §4 能排除 [THREECHAIN (3066)](THREECHAIN.md) 的改表，检验的对数支撑只需超过其第一段的下端 $\lambda$ 达 $2\lceil 8\ln(A_0\ln3)+1\rceil\tau$；这里 $A_0$ 是该文首个幂次，$E$ 固定取第一族 $(R,R,1)$。与 [RIGIDITY (2730)](RIGIDITY.md) 区别在于此处估计单侧加权和，允许正负变化相互抵消。

## 2. 只用前段的计算

对 $g\in C_c^4(\mathbb R)$，令 $\widehat g(y)=\int g(x)e^{ixy}dx$，$\Psi=\Gamma'/\Gamma$。按 [TRACEFIT §1.1 (355)](TRACEFIT.md) 的同一显式公式，
$$
 \begin{split}
 \mathcal A(g)&=\frac{1}{2\pi}\int\widehat g(y)
           [A+d\Re\Psi(1/2+iy)-d\ln(2\pi)]\,dy
                   +2\int g(x)\cosh(x/2)\,dx,\\
 \int\widehat g(y)\,d\sigma(y)&=\mathcal A(g)-
       \sum_{n\ge2}\frac{c(n)}{\sqrt n}\big(g(\ln n)+g(-\ln n)\big).
 \end{split}                                                         \tag{3075}
$$
对真表 $\sigma$ 在零点 $1/2+i\gamma$ 的纵坐标上放置重数；唯一的零点假设是 §1 指定的 $\zeta_E$ 的 GRH。这里 $m$ 无须达到 TRACEFIT 的构造范围；真公式只用 SPLIT (6) 在全虚域上的反演。复值测试分成实虚两项。§1.2 的比较表则在相同等式代入 $\tilde c$ 和一份非负 $\tilde\sigma$，只要求测试的支撑在指定区间内。

对实 $u'$（与根分母 $u$ 无关）定义
$$
 \begin{split}
 g_{b,u'}(x)&=f(x-b)e^{iu'(x-b)},\qquad
       \widehat g_{b,u'}(y)=e^{iby}h(y+u'),\\
 V(u')&=\mathcal A(g_{0,u'})-
              2\sum_{2\le n\le e^S}\frac{c(n)}{\sqrt n}
                           f(\ln n)\cos(u'\ln n),\\
 J(u')&=\mathcal A(g_{\lambda,u'})-
            \sum_{2\le n<e^\lambda}\frac{c(n)}{\sqrt n}f(x_n)e^{iu'x_n}.
 \end{split}                                                         \tag{3076}
$$
由 (3075)，$V=\int h(y+u')d\sigma(y)\ge0$。令
$$
 P(z)=\sum_{0\le x_n\le S}\frac{c(n)}{\sqrt n} f(x_n)e^{izx_n}.
$$
$P$ 在上半平面有界全纯，$P(i)=T_E(\lambda)$。因 $\lambda>S$，(3075) 对 $g_{\lambda,u'}$ 没有负侧的素数幂项。于是
$$
                  |P(u')-J(u')|\le V(u') .                            \tag{3077}
$$
比较表有同一个 $V,J$，在用此不等式时不必假定其谱与真谱有共同点。

### 2.1 正定线性系统

用 $z=i(1+\zeta)/(1-\zeta)$ 将单位圆盘映到上半平面。$(\zeta,z)=(0,i)$，在圆周上写 $\zeta=e^{i\theta},\ z=u'=-\cot(\theta/2)$。令
$$
 d\mu=\frac{d\theta}{2\pi}=\frac{du'}{\pi(1+u'^2)},\qquad
 \varepsilon=16^{-(k-1)},\qquad
 w(\theta)=\frac{V(u')}{4U(1+u'^2)}+\varepsilon .
$$
单点 $\zeta=1$ 的值任意。求次数不超过 $N$，常数项为 1 的多项式 $Q$，使 $\int w^2|Q|^2d\mu$ 最小。具体令 $Q(\zeta)=1+\sum_{j=1}^N a_j\zeta^j$，求解
$$
 \sum_{j=1}^N a_j\int w^2 e^{i(j-l)\theta}\,d\mu
       =-\int w^2 e^{-il\theta}\,d\mu,\quad 1\le l\le N .
$$
矩阵至少为 $\varepsilon^2$ 乘单位阵。$V$ 偶，故解实。置
$$
 \boxed{\qquad
 \mathcal P_E(\lambda)=
           \int(1-e^{i\theta})^2 Q(e^{i\theta}) J(u')\,d\mu .
 \qquad}                                                            \tag{3078}
$$
共轭对称给实数，绝对收敛由 (3077)、$P$ 有界及 §3 的 $V\le4U(1+u'^2)$。由均值公式，
$$
 P(i)=\int(1-e^{i\theta})^2 Q(e^{i\theta}) P(u')\,d\mu .
$$
确实先对半径 $r<1$ 用常数项，$r\uparrow1$ 后由有界性取极限。用 $|1-e^{i\theta}|^2=4/(1+u'^2)$、(3077) 与 Cauchy 得
$$
         |P(i)-\mathcal P_E(\lambda)|
                   \le16U\left(\int w^2|Q|^2d\mu\right)^{1/2}.
                                                                        \tag{3079}
$$
方程组只涉及 $V$，所以同一 $E,k$ 可供任何 $\lambda>S$。以上等式在比较表上逐项有效。

## 3. 误差为什么随支撑增加而缩小

### 3.1 谱上有一正比例的低质量区间

仅对真表用 §1 的同一条 $\zeta_E$ 的 GRH。按 [SPLIT (6)、(8)](SPLIT.md) 在 $s_0=3/2$ 对单域取实部，得
$$
 \sum_\gamma\frac1{1+\gamma^2}
  \le\frac A2+\frac d2\ln\frac{3/2}{2\pi}+\frac23+2
  \le U .                                                           \tag{3080}
$$
使用了 $\zeta'_E/\zeta_E(s_0)\le0,\ \Psi(s_0)\le\ln s_0$。特别 $[-2,2]$ 至多有 $5U$ 个纵坐标，计重。对于 $y=\gamma+u'$，有
$1+\gamma^2\le2(1+u'^2)(1+y^2)$，而
$(1+y^2)h(y)\le2$。这证明 $V(u')\le4U(1+u'^2)$。

在圆周上定义
$$
 G=\{|u'|\le1,\ |\gamma+u'|\ge4/\tau\ \text{对所有 }\gamma\},\qquad
 G'=\{|u'|\le3/4,\ |\gamma+u'|\ge16/\tau\ \text{对所有 }\gamma\}.
$$
$G$ 上 $(1+y^2)h(y)\le2\cdot16^{-(k-1)}$，由 (3080) 得 $w\le2\varepsilon$。$G'$ 的圆周概率满足
$$
    \mu(G')\ge \frac{2\arctan(3/4)}\pi-\frac{5U\cdot32}{\pi\tau}>.35 .
$$
因为 $[-2,2]$ 外不会截到此段。$G'$ 与 $G$ 的补集间的圆弧距离至少 $4/\tau$。从 $G'$ 出发，走到 $|u'|=1$ 至少要走 $1/4$，走到任一被排除的小区间至少要走 $12/\tau$，这里用了 $[-1,1]$ 上 $d\theta/du'\ge1$。

### 3.2 用一个有界全纯函数给出试验多项式

这一步仅证存在，不把未知纵坐标传给 (3078)。令 $r=1-1/(16\tau)$，定义
$$
    F(z)=\int_{G'}\frac{\zeta+r z}{\zeta-r z}\,d\mu(\zeta),\qquad
    H(z)=\exp\{2(k-1)(F(z)-\mu(G'))\}.
$$
在 $|rz|<1$，$0\le\Re F\le1$，因为被积式实部是
$(1-|rz|^2)/|\zeta-rz|^2$，全圆积分为 1（展开等比级数）。若 $|z|=1$ 且 $z\notin G$，用 $1-\cos\theta\ge2\theta^2/\pi^2$（$|\theta|\le\pi$）得
$$
 \Re F(z)\le
    \frac1\pi\int_{4/\tau}^{\pi}\frac{\pi^2(1-r)}{2r\theta^2}d\theta
       \le\frac{\pi}{128r}<.1 .
$$
因此 $H(0)=1$，在 $G$ 外 $|H|\le e^{-(k-1)/2}$，在 $G$ 内 $|H|\le e^{2(k-1)}$。在 $G$ 内用 $w\le2\varepsilon$，外部用 $w\le2$，整个圆上
$$
                   w|H|\le2e^{-(k-1)/2}.
$$

取 $H$ 在 0 展开的前 $N+1$ 项为 $Q_*$。半径 $1+1/(32\tau)$ 仍在 $|rz|<1$，故由 Cauchy 估计和几何和，在单位圆上
$$
 |Q_*-H|\le32\tau\,e^{2(k-1)}
      (1+1/(32\tau))^{-N}\le e^{-2(k-1)} .
$$
末步用 $\ln(1+1/(32\tau))\ge1/(64\tau)$。故 $w|Q_*|\le3 e^{-(k-1)/2}$。$Q_*$ 的常数项为 1，对称性也给实系数。最小化后的二次平均平方根至多这个上界。代入 (3079) 得 (3073)。此处只对真谱使用离散性和整重数。比较表即使不离散也受同一个 $Q$ 限制。

### 3.3 窗口内的权重

$f$ 的卷积表示由区间密度的 Fourier 变换相乘得到，故 $f\ge0$，当 $2k\ge6$ 属于 $C^4$。直接算得
$$
             f(x)\ge 1/(16\tau\sqrt k)\qquad(|x|\le2).
                                                                        \tag{3081}
$$
具体在 $|\tau y|\le 1/\sqrt k$ 有 $h(y)\ge(1-1/(6k))^{2k}\ge2/3$，$|y|\le1/2$ 上 $\cos(xy)\ge1/2$。余下 $|y|>1/2$ 损失的积分至多
$2(\tau/2)^{1-2k}/(\tau(2k-1))<.01/(\tau\sqrt k)$。合并后除以 $2\pi$ 即得。好素数在 $E$ 中完全分裂时 $c(p)=d\ln p$。保留 $0\le x_p\le\ln2$，用 $e^{-3x_p/2}\ge1/(2\sqrt2)$ 即有 (3074)。

## 4. 单 top 的改表在刚超过首段的支撑上失败

用 [THREECHAIN §§1–4](THREECHAIN.md) 的全部条件及记号，但首个幂次改记 $A_0$，该文 $W$ 仍是辅助素数的乘积，和本篇的 $U$ 无关。供应位置仍用该文 §2 的两族 $(m,u,u)$ 和第一族 $(1,1,1)$。另在本节只用第一族
$$
              E=\mathbb Q(\zeta_R,9^{1/R}),\quad d=R(R-1)
$$
的 GRH，即 $(R,R,1)$ 的**一个**域。取首层 $t=A_0\ln3,\ L=\ln t,\ \lambda=\ln(Y/2)$，$k=1+\lceil8L\rceil$。那么
$$
        S=2\tau k\le2^{15} U L<\sqrt{\lambda},\qquad
        N\le2^{25} U L .                                             \tag{3082}
$$
确实 $U\le R^3\le B$，$\ln B\le\sqrt L/1024$，$L\ge1024^2$，$\lambda>2 e^L$。将 (3072) 代入，用 $k\le9L$、$\ln(32\tau)< L$ 即可。

**结论。** 只要求 (3075) 到 $[-\lambda-S,\lambda+S]$，该域的改表就不可能有非负实谱。即使在首层以后允许其它改动，只要保留首层的增加且其余系数改变量在 $[\lambda,\lambda+S]$ 非负并在此前为 0，仍然不可能。

确实每处 $p$ 都有 $p\equiv1\bmod R$，未改时 9 不是 $R$ 次幂，改后则是，故 $\tilde c(p)-c(p)=d\ln p$。更高幂的变化非负，因为改后在这个域已完全分裂。未改的位置无差。首层每颗有 $0<x_p<\ln4$，$\ln p>2t$，$\sqrt p<2BDt$，至少 $D/(2K_0 t)$ 颗。由 (3081)，
$$
       \tilde T_E-T_E\ge\frac d{128 B K_0 t\tau\sqrt k}
                           >96 U e^{-4L}.                            \tag{3083}
$$
后一式验 $128\cdot96\,B K_0\,\tau U\sqrt k< e^{3L}$ 已足够。用 $\tau=1024U,\ U\le B,\ \sqrt k\le3\sqrt L$ 和 $\ln(BK_0)\le\sqrt L/1024$；两边取对数除以 $L$，左侧上界随 $L\ge1024^2$ 递减。另一方面，两表分别代入 (3073)，预测值相同，差应至多 $96U e^{-4L}$，矛盾。

特别 (3067) 在临界线上允许的误差可任意小，而此处只读一个小域与一个略长于首段的支撑，即可判别这批改动。这个结论使用了 $R$ 固定而阶 $3^a$ 继续增长。若所需的根分母与 $p$ 同为幂次规模，$S<\lambda$ 可能根本不成立。对同一域内的提前补偿或同号要求以外的抵消，也不能用 (3083) 直接排除。

## 5. 核验与计算界限

本目录运行

    python3 -I -B -S code/pasttrace.py | cmp - code/receipts/pasttrace.txt

两次相同。用有理数的 $\arctan$ 交错和、对数与指数外舍入核 §3–4 的常数。170 个 $x\in[0,2]$ 的比较用均匀卷积的精确截幂式（从单区间密度开始逐次积分，二项式系数用 Pascal 递推）。36 个缩小的圆周模型用 Laurent 多项式直接算常数项，精确解 (3078) 前的线性系，核 288 种边界扰动的 (3079)。这些模型只验代数。

即使 $d=2,\ k=3$ 也有 $N>20461129$。按稠密双精度矩阵存储至少需 $3349262399637128$ 字节。未跑这种计算，亦未以任何数值近似的 $\mathcal P_E$ 给 (2998) 付款。这里只在 (3083) 用两表的预测值**相消**。查过仓库内 TRACEFIT、RIGIDITY、BANDMASS、THINBAND 及所列来源，未找到同一单侧定量陈述。外部原文核验受 LOG 所记的网络限制，本篇未引用外部预测定理。
