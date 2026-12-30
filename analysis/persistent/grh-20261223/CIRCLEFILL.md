# 补齐圆周空隙后的有限矩外推

## 1. 允许大同余模数（P-GRH-110 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

沿用 [VERTICAL (3454)–(3460)](VERTICAL.md) 的 $3\le n\mid m$（均奇）、$d=\varphi(n)$、单个 $(\chi,w)$、$Q,c(j),\sigma$、$\lambda,X,R,A$。只用第二族 $(m,n,n)$ 的 Dedekind zeta 的 GRH。特别要求
$$
       R=2^{16}\lambda,\quad X=e^\lambda,\quad
       \lambda\ge e^{32}d^2,\qquad
       d\big(\ln(900mn^3)+6+\ln(3+6R)\big)\le\lambda-4.              \tag{3462}
$$
对 $\lambda\le\alpha\le\lambda+1,\ |\xi|\le 2R$，令
$$
 \begin{gathered}
 k=\lfloor R/8\rfloor,\quad S=8k/R,\quad
 h(y)=(\sin(4y/R)/(4y/R))^{2k},\quad h(0)=1,\quad
 f(x)=(2\pi)^{-1}\int h(y)e^{-ixy}\,dy,\\
 M=\lceil\alpha R/\pi\rceil,\quad a=\alpha/M,\quad
 Y=\pi/a,\qquad N=\lfloor(\lambda-2)/a\rfloor,\\
 T(\alpha,\xi)=\sum_{j\ge2}\frac{c(j)}{\sqrt j}
                 f(\ln j-\alpha)e^{i\xi(\ln j-\alpha)}.
 \end{gathered}                                                     \tag{3463}
$$
$\operatorname{supp} f\subset[-S,S]$，$R\le Y\le R+1$。记 $g_{b,\xi}(x)=f(x-b)e^{i\xi(x-b)}$，$\mathcal A$ 是 (3456) 中的非算术项，含主角色的极点。用 (3456) 对 $g_{ja,\xi}$ 算 $|j|\le N$ 的矩
$$
       m_j=\int z^j\,d\mu,\qquad z=e^{iay},\qquad
                                d\mu(y)=h(y+\xi)d\sigma(y).          \tag{3464}
$$
这只用导子、次数、极点位置及 $2\le b\le X/e$ 处的复系数 $c(b)$，因为 $Na+S\le\lambda-1$。

**结论。** 对任一实数 $\delta\ge0$，只要 $v_{-j}=\bar v_j,\ |v_j-m_j|\le\delta$ 对 $|j|\le N$ 成立，且
$$
            (v_{j-i})_{0\le i,j\le M}\succeq0 ,
$$
就有
$$
    \boxed{\qquad |T(\alpha,\xi)-(\mathcal A(g_{\alpha,\xi})-v_M)|
                \le e^{-14000\lambda}+e^{7800\lambda}\delta .\qquad} \tag{3465}
$$
不要求在高阶知道任何矩。给低阶正半定矩总能构造这样的高阶延拓，见 §4。特别 $\delta\le e^{-10000\lambda}$ 时误差至多 $e^{-2000\lambda}$。$n=3$ 时允许 $m\le\sqrt X/(2^{48}\lambda)$。相比 [WIDEMOMENT (3422)](WIDEMOMENT.md)，这个版本需要的先前系数多，能用的同余模数明显增大。通过扩大同余模数，可以在 $p$ 与 $D_p^2(\ln D_p)^2$ 相近时保留一个大约数。此处 $D_p=[\operatorname{ord}_p9,\operatorname{ord}_p25]$。

证明的关键是取一个只在分析中存在的首一多项式，既在所需相位上为零，又同时控制其模和逆幂级数系数。**计算时完全不要求知道这些零点。**

## 2. 一个圆周上的补点引理（P-GRH-45 续，PROVED）

本节不使用 GRH。给定 $N$ 和 $s\le N$ 个 $[0,1]$ 中的点，允许重复。对每个区间 $I$ 假设其点数不超过 $N|I|+B$，$B\ge0$。包括单点和端点情形。可以补 $N-s$ 个点，使对补后的整表 $x_1,\ldots,x_N$ 有
$$
          \left|\#\{j:x_j\le t\}-Nt\right|\le B+1
                              \qquad(0\le t\le1).                    \tag{3466}
$$
实际令 $F(t)$ 为补前的左侧带符号差，另设 $F(0-)=0$。每次 $F$ 的增量至多 $B$，从 $0-$ 起也成立。故 $F(t)\ge-(N-s)-B$。按
$$
     L(t)=\min\left\{N-s,\
       \left\lfloor-\inf_{0-\le u\le t} F(u)\right\rfloor\right\}
$$
加入累计点数。$F$ 只有向上跳，段间斜率为 $-N$；所以负的运行下确界连续非降，取下整后右连续，且 $L(1)=N-s$。在未截住处 $-1\le F+L\le B$，截住后 $-B\le F+L\le B$，即得 (3466)。

取任意相位 $\theta$，令
$$
       b_j=e^{i(\theta+2\pi x_j)},\quad
       q(z)=\prod_{j=1}^N(z-b_j),\quad
       P(u)=\prod_{j=1}^N(1-b_j u).
$$
若 $1\le N\le M$，取 $r=M/(M+1)$。对 $|u|=r$ 有
$$
  (2M+1)^{-2(B+1)}\le |P(u)|\le (2M+1)^{2(B+1)}.                     \tag{3467}
$$
确实 $t\mapsto\ln|1-u e^{i(\theta+2\pi t)}|$ 在 $[0,1]$ 的积分为零，由 $\log(1-z)$ 的绝对收敛幂级数逐项积分即可。其全变差为 $2\ln((1+r)/(1-r))=2\ln(2M+1)$。将函数写作端点值减从 $t$ 到 1 的导数积分，按 (3466) 估计，得 (3467)。这样处理端点上的重合也不需要移动点。

写 $z^{M+N}=q^2 H+J$，$\deg J<2N$，取
$$
                     E=e(2M+1)^{2(B+1)} .
$$
则有
$$
 \begin{split}
    \sup_{|z|=1}|q(z)|&\le E,\qquad
       \|q\|_1\le (N+1)E,\qquad
       \|H\|_1\le (M+1)E^2,\\
    \|J\|_1&\le1+\|q\|_1^2\|H\|_1.
 \end{split}                                                        \tag{3468}
$$
$\|\ \|_1$ 是系数绝对和。先在 $|z|=1/r$ 用 $q(z)=z^N P(1/z)$，$r^{-N}\le e$，由最大模原理和 Cauchy 积分公式得前两项。$H$ 的降幂系数是 $P(u)^{-2}$ 的前 $M-N+1$ 个 Taylor 系数。在 $|u|=r$ 用 (3467) 的下界，因为 $r^{-M}\le e$，每项不超过 $E^2$。余式再取三角不等式。

## 3. 从 (3460) 推出 (3465)（P-GRH-110 续，CONDITIONAL）

### 3.1 在一周内放尽所需的根

只在此处和 (3464) 调用 §1 指明的 GRH。将 $|y+\xi|\le Y$ 的每个零点按重数放在
$$
        x=\frac{y+\xi+Y}{2Y}\in[0,1],\qquad B=20\lambda/A.
$$
全部纵坐标在 $[-6R,6R]$ 内，故 (3460) 说明任一 $[0,1]$ 内子区间的点数至多
$$
                   \frac{\lambda-4}{a}|I|+B\le N|I|+B.
$$
而且总点数不超过 $N$，因为
$N-(\lambda-4)/a\ge2/a-1\ge2R/\pi-1>B$。此处 $A\ge4$，$B\le5\lambda$。用 §2 和 $\theta=-a\xi-\pi$ 得到首一 $q$，使在这些零点上 $q(e^{iay})=0$。这是需要真重数和 (3460) 斜率的地方。

在其余位置有
$$
 \begin{split}
    \mu\{|y+\xi|>Y\}
         &\le2R^2\,16^{-k}\int(1+(y+\xi)^2)^{-1}d\sigma(y)\\
         &\le4R^2\lambda\,16^{-k}\le e^{-22500\lambda}.
 \end{split}                                                        \tag{3469}
$$
第一步用 $Y\ge R,\ |\sin u|\le1$，第二步用 (3458)、(3462)。为核最后一步，$k\ge8192\lambda-1$，$\ln(64R^2\lambda)\le\lambda$，$8192\cdot4\cdot.69-1>22500$。

### 3.2 在有限矩阵内作除法

对 Hermitian Toeplitz 矩阵 $(v_{j-i})_{0\le i,j\le M}\succeq0$ 写 $\mathcal L_v(z^j)=v_j$，$|j|\le M$，并取 $z^{-1}=\bar z$。对 $0\le j\le M-N$，
$$
  |\mathcal L_v(z^{j-N}q^2)|\le\mathcal L_v(|q|^2).                 \tag{3470}
$$
这是将 $z^j q$ 和 $z^N\bar q$ 用于该矩阵的 Cauchy 不等式。两多项式的次数均不超过 $M$，其平方模相同，前者乘后者的共轭即左式中的单项。**无需**把任意候选延拓先实现为圆周测度。真矩 $m$ 也有此式。由 (3468)–(3469) 与已知矩误差，
$$
       \mathcal L_m(|q|^2)\le E^2 e^{-22500\lambda},\quad
       \mathcal L_v(|q|^2)\le E^2 e^{-22500\lambda}+\delta\|q\|_1^2 .
$$
按 $z^M=z^{-N}(q^2H+J)$，$z^{-N}J$ 只用已知矩，故
$$
 |v_M-m_M|\le
    2\|H\|_1 E^2 e^{-22500\lambda}
        +\delta\left(\|H\|_1\|q\|_1^2+\|J\|_1\right).               \tag{3471}
$$

具体有 $\ln(2M+1)\le3\ln\lambda$，因为 $M\le2R\lambda$ 且 $\lambda\ge e^{32}$。又 $A\ge(\ln\lambda)/16$。故
$$
 \begin{split}
    \ln E&\le1+6(320\lambda+\ln\lambda)\le1930\lambda,\\
    \|q\|_1&\le e^{1931\lambda},\qquad
    \|H\|_1\le e^{3861\lambda},\qquad
    \|J\|_1\le e^{7724\lambda}.
 \end{split}
$$
第一项的指数余量由 $22500-3861-3860>14001$ 给出，第二项的括号不超过 $e^{7800\lambda}$。在 (3456) 用 $g_{\alpha,\xi}$ 只读正对数一侧，$T=\mathcal A(g_{\alpha,\xi})-m_M$，得到 (3465)。

## 4. 如何只从已知矩得到预测（P-GRH-45、110 续）

先给一般的矩阵做法，不用 GRH。若 $v_{-N},\ldots,v_N$ 已给且低阶矩阵正半定，就取其 Gram 向量 $e_0,\ldots,e_N$，约定内积对第二个变量线性。可用带半正定内积的坐标空间除去零空间。映射
$$
             e_i\longmapsto e_{i+1}\qquad(0\le i<N)
$$
在相应的线性包之间良定义且等距，因为两块 Gram 矩阵相同。两个正交补维数相同，取任一等距对应就得到全空间的酉算子 $U$。以 $v_j=\langle e_0,U^je_0\rangle$ 延长到 $|j|\le M$，新矩阵仍是 Gram 矩阵。整个做法不依赖未知相位。

在 (3462) 下，精确输入可直接延长 (3464)。若每个低阶矩有误差不超过
$$
                      \tau=e^{-10000\lambda}/(4N+4),                \tag{3472}
$$
则先取 Hermitian 平均，再把 $v_0$ 增加 $2(N+1)\tau$。每项至多 $\tau$ 的矩阵误差，其算子范数至多 $(N+1)\tau$，因而得到正定矩阵。与真矩逐项之差仍小于 $e^{-10000\lambda}$。这样即使不判定原矩阵是否奇异，也有 (3465) 的保证。该容差针对**形成后的矩**，不意味着每个导子、Gamma 积分和素数幂项只算同样的绝对精度就够。

**文献边界。** 查了库中 TOEPLITZ、WIDEMOMENT、移位矩、有限酉延拓和圆周差异度的材料。此处只需 §2 的直接补点、(3470) 及有限维 Gram 论证，未引用未核实的外部矩问题或插值定理。

## 5. 数值与重放

~~~bash
python3 -I -B -S code/circlefill.py | cmp - code/receipts/circlefill.txt
~~~

取 $1\le N\le8$，在九个 $j/8$ 上穷举至多 $N$ 个点的多重集共 43757 个。按所有两端和单点取得最小可用 $B$，在原点和新增格点的两侧检验 (3466)。8008 组同时含 0 和 1，41454 组有重合，合计补 31824 个点。以 Gaussian 整数核 240 组复矩、2520 处 (3470) 和相同低阶矩的两种延拓，184 组最后的矩不同。另核 240 个秩一的低阶例子和 240 次逐项扰动的界。指数常数用有理区间核下限。这里没有求巨大 $X$ 的真零点或作真实导子下的矩阵延拓。
