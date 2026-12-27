# 两个指数合并选取因子与 (N) 的余集

沿用 [WEIGHTED.md](WEIGHTED.md) 的 $X=2^j,\ V=\log X,\ P=1+V,\ M=(p-1)/2$，在 $X<p\le2X$ 中只取惰性素数 $p>5$。排序后的两个半指数为
$$
        A=M/H\le B=M/\min(h,g),\quad C=(A,B),\quad D=M/C,\quad q=P^+(D).
$$
这里 $B$ 无下标，与原价 $B_V$ 不同。设整数 $k\ge100$，
$$
 \epsilon=1/k,\qquad t=\epsilon/3,\qquad
 \lambda=1/8-\epsilon,\qquad \rho=1/5-\epsilon,\qquad
 j_0=2(2^{6k+26})^{16}.
$$
本篇用原 schedule C。对非零 target 有一处直接使用完整 Haar 第一矩，所以**只给出 (N) 的接口**，不把它当作 $1/H$ 的原 T。

## 1. 临界比例处的因子（P-NTAIL-216 · PROVED）

设 $j\ge2$，$X^\lambda<A\le X^\rho$，再写 $a=\log A/V,\ b=\log B/V$。若同时满足
$$
   q<A X^t,\qquad C<X^t,\qquad |b-(1+a)/2|<t,                     \tag{B1}
$$
则有 $u\mid A,\ v\mid B$ 满足
$$
       \boxed{\qquad A X^t\le uv\le X^{1/2-t}/A .\qquad}          \tag{B2}
$$
式 (B2) 只看两个因子的**乘积**，不要求它们互素，也不要求 $uv\mid M$。它们规定的同余模数是 $[u,v]$。

**证明。** 若无 (B2)，$B/C$ 的任何因子的对数除以 $V$ 都避开两个闭区间
$$
            [t,1/2-2a-t],\qquad [a+t,1/2-a-t].
$$
分别用 $u=A,1$ 即可。记 $w=1/2-2a-t$。因 $a\le1/5-3t$，有 $w>2t,\ 2w>a+t$。$B/C$ 的带重素因子中，对数比例小于 $t$ 的部分乘积小于 $X^t$，否则逐个相乘到首次达到时，比例落在 $[t,2t)$。其余每个均在 $(w,a+t)$，上界因 $B/C\mid D$。其中任意两个的比例之和大于 $a+t$，所以严格大于 $1/2-a-t$。

若这样的素因子至少四个，取不交两对得
$b>1-2a-2t>(1+a)/2+t$。若至多三个，连同 $C$ 和小因子积，则
$b<3(a+t)+2t<(1+a)/2-t$。两处严格号分别使用 $5a/2+3t<1/2$ 与 $5a/2+6t<1/2$。都和 (B1) 矛盾。

**适用边界。** 这是对数尺度上的论证。固定正裕量 $t$ 后不能把一切条件都推至 $a=1/5$。例如形式上 $A$ 为一个比例 $1/5$ 的素因子，$B$ 为三个同尺度的素因子，$C=1$，共同阶再含一个同尺度因子。任取 $uv$ 的比例都是 $1/5$ 的倍数，缺少 $(1/5,3/10)$ 中的因子。这个例子只解释上面两处裕量，不主张有这种真实素数。

给出确切的整数例子。$k=100,\ X=2^{70}$。取
$$
        (p_1,p_2,p_3,p_4,p_5)=(16381,16369,16363,16361,16349),\quad
        A=p_1,\quad B=p_2p_3p_4,\quad M=\prod p_i .
$$
试除均为素数，$X/2<M<X$，$X^{0.19}<A<X^{0.2}$，$B^2/(AX)\in(0.99,1)$，故 (B1) 成立。一个素因子至多 $A$，任意两个之积至少 $16349^2>X^{1/2}/A$，故无 (B2)。这里 $h=M/A,g=M/B$ 只是形式阶。

**数值检验。** `python3 -I -B -S code/bands.py` 在对数比例为 $1/600$ 整数倍、$69/600\le a\le114/600,t=2/600$ 上枚举 (B1) 中除去 $C$ 和小因子之后的递增（允许重复）列表，保留总比例在 $[(1+a)/2-3t,(1+a)/2+t]$ 的候选。4 项的 62137 个列表都命中第二个禁区间。第 5 项起仅继续最后一对之和已到达第二个区间右端的分支，若未到达则这一对已给出 (B2)。此网格上 $w\ge70/600$，5 项之和有时仍可能低于上端，程序不把“只有 4 项”作为预设。另查上面的 5 个整数及因子和式的 62500 组局部界。

对真实标签，先查 $j=8,\ldots,19$ 窗的两阶及四类共 156 个零目标交点（后者用 $7\le p\le400$）。再用 [SMOOTH §5.4](SMOOTH.md) 的全表运行
`timeout 300 python3 -I -B -S code/bands4.py .work/full4.bin`。$k=100$ 诊断中 94650316 个标签有 418994 个满足 $X^{0.115}<A\le X^{0.19}$，其中 418770 个命中 $q\ge A X^t$，余下 100 个先命中 $C\ge X^t$，再余下 124 个均有 $B\le (AX)^{1/2}X^{-t}$。三组最小 $p$ 依次是 10003951、10720711、14255011。实际小窗未触发 (B1)，因而单列了上面的形式检验。

## 2. 给两种费用分别定价（P-NTAIL-217 · CONDITIONAL）

唯一附加假设 $\mathrm{GRH}_{9,25}$ 如下。对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

固定 $j\ge j_0$。先看中间段 $X^\lambda<A\le X^\rho$。分成
$$
        G_j=\{q\ge A X^t\},\qquad F_j=\{q<A X^t\}
$$
两部分。下标 $j$ 在这里为素数大小窗。对一个标签集合 $F$，记
$$
   \mathcal M(F)=\sum_{p\in F} \frac{I(r_p)}{1-\delta_{q_p}}
                                        \mu(F_p(z_p)).
$$
定义见 [TARGET.md §2](TARGET.md)。由 R01 §§3–4 的边际上界，对任一先前历史所生分布，$\mathcal M$ 支付 $\sum_q\mathbb E_{P_{q^-}}\alpha_{F,q}/(1-\delta_q)$。此处及下文指各轮按实际历史积分后的上界，**没有**声称每个给定低位的条件概率都不超过 Haar 整体概率乘 inflation。采用 (W1) 定义 $\mathcal E$。则
$$
            \mathcal E(G_j)\le X^{-t/2},\qquad
            \mathcal M(F_j)\le X^{-t/2}.                          \tag{B3}
$$
更确切地，将 §1 的 $A\le X^\rho$ 改为 $A\le X^{1/4-3t}$，也能在 §2.2 列明的几种情况下得 (B3)，只在最后消去余下情形时才要用 $1/5$。

### 2.1 窗口统一估计

以下先取放宽的 $A\le X^{1/4-3t}$。有
$$
  \tau(n)\le X^{t/12}\quad(n\le X),\qquad
                  10^{12} P^{12}\le X^{t/12}.                    \tag{B4}
$$
素数 $>2^{72k}$ 的带重个数至多 $V/(72k\log2)$，总约数贡献至多 $X^{1/(72k)}$。其余素数的对数贡献至多 $2^{72k}\log(3V)\le V/(72k)$。最后用 $V\ge2^{96k+416}$，$\log(3V)\le V^{1/8},\,72k\le V^{1/8}$。第二式取对数，用 $28+12 V^{1/8}<V/(36k)$ 即得。

以下每个和可对完整窗或其中任意子集取，用 $P=1+V$。对任意 $u\mid A,v\mid B$ 用 [SPLITTING.md (F6)](SPLITTING.md)，两种轴序相加并放宽 $\log p\ge1$。整除 $[u,v]\mid M$ 自动满足，若 $[u,v]=1$ 直接计整数。下列各式都包含 $A=1$ 时可能出现的这个边界。
$$
 \begin{array}{rl}
    \displaystyle\sum A&\displaystyle\le10^7 X P^3,\\[2pt]
    \displaystyle\sum_{C\ge X^t} A&
          \displaystyle\le10^7 X^{1-t+t/12}P^3,\\[2pt]
    \displaystyle\sum_{\exists u\mid A,v\mid B:\ {\rm (B2)}} A&
          \displaystyle\le10^7 X^{1-t}P^8,\\[2pt]
    \displaystyle\sum_{B\ge\sqrt{AX}X^t} A&
          \displaystyle\le6 X^{1-2t}P .
 \end{array}                                                       \tag{B5}
$$

第一式取 $u=A,v=1$，按 $u$ 求和。主项至多 $8X\sum_{u\le X}1/\varphi(u)\le8X P^2$。误差至多
$2\cdot10^6\sqrt X V^3\sum_{u\le X^{1/4-3t}}u\le2\cdot10^6 X^{1-6t}P^3$。
第二式取 $u=A,v=C$。$v$ 是 $u$ 的因子，有至多 $X^{t/12}$ 种，$[u,v]=u$，主项另有 $1/v\le X^{-t}$，误差只多这个因子数。

第三式以所有可能的 $(u,v)$ 求和。对同一对，$A$ 不固定，但在 (B2) 下
$$
                  A\le X^{-t}\min(uv,\sqrt X/(uv)).
$$
于是主项至多 $8X^{1-t}\sum_{u,v\le X}1/\varphi([u,v])\le8X^{1-t}P^8$。这里先上界以 $\tau(u)\tau(v)(u,v)/(uv)$，再展开 gcd，用 (W7) 给三个幂次 $2,2,4$。误差至多 $2\cdot10^6 X^{1-t}P^5$。这样即使某个 $u$ 或 $v$ 很大，也不需要另对 $A$ 求一次和。

最后式不需要 GRH。记 $d=\min(h,g)\le\sqrt{X/A}\,X^{-t}$，故 $A\le X^{1-2t}/d^2$。固定 $d$ 时，所有这些素数的积整除 $(9^d-1)(25^d-1)$，数量不超过 $6d$，用 $\log p\ge1$。对 $d$ 求和即得。

### 2.2 独立支付零线和非零交点

对 $G_j$，用 (W3)、(B4)、(B5) 第一式，
$$
         \mathcal E(G_j)\le
             8P X^{-1-t+t/4}\sum A\le X^{-t/2}.
$$
对其余标签，若满足 (B5) 后三式中任何条件，在 $\mathcal M$ 中用
$\mu(F_p(z_p))\le1/H\le2A/X$。加上 $1/(1-\delta_q)\le2$ 和 $I(r)\le\tau(M)$，这些标签的总和至多
$$
           4X^{-1+t/12}\cdot 3\cdot10^7 X^{1-t+t/12}P^8 .
$$
若未满足上述条件，则 $C<X^t$。零目标的两乘法陪集相交时有 $(h,g)$ 个点，概率恰为 $1/D=C/M$。所以无论有无交点
$$
               \mu(F_p(0))\le 2X^{t-1}\le 2 A X^{-1-2t/3}.
$$
这里用 $A>X^\lambda$。没有用非零目标的节省折扣整线。

对任何非零目标且 $B\le\sqrt{AX}X^{-t}$，由 [TRIANGLE §1](TRIANGLE.md) 和 $h g=M^2/(AB)$，
$$
 H\mu(F_p(z_p))\le
  \frac{41}{20}\left(\frac{B^2}{AM}\right)^{1/3}+\frac{4H}p
   \le 3X^{-2t/3}+4/A\le7X^{-2t/3}.
$$
此时 $(hg)^{1/3}\ge300$，只用 $hg\ge H\ge X^{3/4}/2$ 已足。结合前一段的零目标界，两类一起至多再付
$28 X^{-1-2t/3+t/12}\cdot10^7 X P^3$。和上段合计由 (B4) 得 $\le X^{-t/2}$。

因此，即使 $A$ 放宽到 $X^{1/4-3t}$，也只剩
$$
         z_p\ne0,\qquad {\rm (B1)},\qquad\text{不存在 (B2) 的因子对}.     \tag{B6}
$$
当 $A\le X^\rho$ 由 §1 排除，证毕。注意 $G_j$ 的原价 (W1) 不用 $z_p$，$F_j$ 付第一矩时只在完整环面上调用交点定理，全程不在不同投影间更换 $z_p$。这些步骤允许同轮有任意其它标签。

### 2.3 从单窗到无穷

记 $G$ 为 $\bigcup_{j\ge j_0}(G_j\cup U_j)$，$F$ 为 $\bigcup_{j\ge j_0}F_j$。这里可用 §2.2 放宽版，但须删去 (B6)。由 (W6)、(W2)、(B3)，对任意有限截取，
$$
                  \sqrt{\mathcal E(G)}\le2j_0^{-30},
           \qquad \mathcal M(F)\le j_0^{-30}.                   \tag{B7}
$$
事实上 $\sum_{j\ge j_0} 2^{-jt/4}\le (16/t)2^{-j_0 t/4}\le j_0^{-30}$。用 $1-e^{-x}\ge x/2$（$0\le x\le1$）、$\log j_0\le j_0^{1/8},\,48k\le j_0^{1/8}$ 即可。整块对角和两方向所有 $G$ 间的配对已包括在内。$F$ 不必再与其它标签付二次交叉，因为对任意 $x,y,\theta\ge0$ 有 $(x+y-\theta)_+\le(x-\theta)_++y$。

**自检。** `code/bands.py` 另在 $j=9,\ldots,17$ 的真实素数上核 $H^3/(hg)^2=B^2/(AM)$、零交点公式、短阶乘积上界所需的 $A d^2\le X^{1-2t}$。$k=100$ 放宽段有 286 个标签，420 组 (B2) 中的 $[u,v]$ 确为 $M$ 的因子。对 6 组 $k$ 和有理系数核幂次。小窗检查只针对代数式和分支，没有把 (B3) 用在 $j<j_0$。
