# 在分裂主项中保留零线概率的 $1/\log X$

## 1. 同一历史的方向平均（P-GRH-120 · CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

取 [D-CRIT §§2–6、10](../../wave4/rounds/R01/S1-A-D-CRIT/report.md) 的原 schedule C 和任意一个有限面板产生的新旧全体历史。固定 parity $c=(c_1,c_2)$，不要求面板上的实际目标是 0。在此历史中，记 $P_p$ 为**只检验** $p$ 的目标 0 时的平均比例，轮 $q=P^+(D)$ 以前用此历史，到 $q$ 用 Haar。即对该颗的单独比例取期望，不把该颗改为零目标再算历史。可为表外的 $p$ 补 Haar 块和多余位。仍写 $D=[\operatorname{ord}_p9,\operatorname{ord}_p25],\ M=(p-1)/2,\ C=M/D$。

令 $X=2^j,\ j\ge39$ 整数，$V=\log X$。给定奇数 $u\ge1$ 和整数 $A\ge6$。定义
$$
 H=\log(X/u),\qquad h_0=2A^2,\qquad
 Y=\exp(H/A),\quad y_0=\exp(H/h_0),\qquad K_A=2^{h_0+30\cdot2^A}.
$$
则有如下**逐个** $u$ 的估计，常数无需指定历史。
$$
 \boxed{\quad H\ge h_0,\quad u^3Y^2y_0^2 V^2\le\sqrt X
    \quad\Longrightarrow\quad
 \sum_{\substack{X<p\le2X\ {\rm inert}\\ u\mid C_p}}
            D_p P_p
 \le \frac{K_A X}{V u^2\varphi(u)} .\quad}                         \tag{478}
$$
只在 §3 的 (482) 使用 GRH。按 [SUBFIELD (253)、(255)](SUBFIELD.md) 所需的是开头两族 $(m,v,v)$，$m=u e f [a,b]$，$v\mid ue$。$e,f,a,b$ 的范围在 §§2–3 指定。这里没有假设不同素数的方向独立，也没有把实际历史换成均匀分布。

(478) 允许除 $u\mid C$ 外完全不限制 $C$，故也不必先判断 $u$ 是否完整的共同指标。若逐颗付最大密度，$D_pP_p$ 可达上界 $I(r_p)$，按小平方自由约数的平均权在 [DISCOUNT (131)](DISCOUNT.md) 中仍会花去一份 $\log X$。下面把密度放回实际方向，再对方向求和。常数 $K_A$ 很大，本估计适用于远端。§5 说明如何同早窗检验相接。

## 2. 小素数上的完整投影

### 2.1 在大素数之前停下

对 $u\mid C$ 的 $p$ 写 $n=M/u\le\exp H$。从整数 $h=h_0$ 起逐一试
$$
   y=\exp(H/h),\qquad e=\prod_{\ell\le y}\ell^{v_\ell(n)} .
$$
取满足 $e\le Y$ 的第一个 $h$，素数 $\ell$ 始终只取奇素数。$y<3$ 时 $e=1$，因此停止。$h=h_0$ 时取 $w=e,\ f=1$。否则设 $z=\exp(H/(h-1))$。前一步 $z$ 部分的乘积大于 $Y$。从 $e$ 起逐次乘入 $y<\ell\le z$ 的因子（按重数），在首次超过 $Y$ 之前一刻停下，记 $w=ef$。总有
$$
 \begin{gathered}
     w\mid n,\quad w\le Y,\quad
     (n/w,\prod_{\ell\le y}\ell)=1,\\
     h>h_0\quad\Longrightarrow\quad
         z\ge3,\quad Y/z<w\le Y,\quad P^+(w)\le z .
 \end{gathered}                                                   \tag{479}
$$
$w,h$ 确定 $e,f$，不用再计选取顺序。$e$ 包含小素数**在 $n$ 中的所有幂次**。大于 $y$ 的不同素数至多 $h$ 个，因而其最大密度乘积至多
$$
               R_h=\min(2^h,\,2^{2^{A+2}}\exp(H/(A+2))) .
$$
第二项是把 $2^{A+2}$ 以下的素数全部付 2，更大的素数用 $\ell^{1/(A+2)}$。此处 $e$ 仍表小素因子部分。

### 2.2 先固定低位点

在模 $p$ 平方群中取一个生成元，记 $9,25$ 的指数为 $\lambda,\lambda'$，模 $M$。有 $C=(\lambda,\lambda',M)$。记
$$
 d=(\lambda/u,\lambda'/u)\bmod e,\qquad
 F=\operatorname{ord}(d)\quad\text{在加法群 }(\mathbb Z/e)^2\text{ 中}.
$$
因为 $e$ 是 $n$ 的整段素数幂，$F$ 正是 $D$ 的 $y$-smooth 部分。$e=1$ 时取 $F=1$。指数坐标 $(a_1,a_2)$ 换成 $x=2a_1+c_1,\ x'=-(2a_2+c_2)$。该变换在所有奇模数上可逆。零型命中经平方必有 $\lambda x+\lambda' x'=0\bmod M$，因此 $d\cdot(x,x')=0\bmod e$。不必反推符号。

用 $\nu_0$ 表示全体历史的最终分布，$\nu_F$ 表示严格早于 $P^+(F)$ 的历史再补 Haar，$F=1$ 时后者任取 Haar。如果 $q>y$，在小素数上用 $\nu_0$ 的边缘；给定这些位后，对余下的每个素数幂，Haar 上的线比例是对应 $D$ 部分的倒数，由原核最多放大 2。按先后次序用条件期望，最后一轮本身用 Haar。若 $q\le y$，则 $F=D$，本轮和以前各轮恰用 $\nu_F$。两种选择只需**两份对全组通用的测度**，后者按 $F$ 选。故
$$
 D P_p\le R_h\sum_{\nu=\nu_0,\nu_F}
                   F\int\mathbf1_{d\cdot(x,x')=0\bmod e}\,d\nu .  \tag{480}
$$
两项同值时仍按两项计。这里 $q$ 属于**原来的** $D$。不用面板外目标产生新的条件分布。

对每个 $F\mid e$ 和固定坐标 $(x,x')$，定义加法子群
$$
 B_{F,x,x'}=\{d\in(\mathbb Z/e)^2: Fd=0,\ d\cdot(x,x')=0\}.
$$
写 $d=(e/F)t$，模 $F$ 点积像的大小是 $F/(F,x,x')$。所以
$$
 |B_{F,x,x'}|=F(F,x,x'),\qquad
 \int(F,x,x')\,d\nu\le\prod_{\ell\mid F}(1+2/\ell).               \tag{481}
$$
后式由 $\gcd=\sum_{b\mid\gcd}\varphi(b)$，及 D-CRIT (4) 对每个 $b\mid F$ 的 $\nu\{b\mid x,\ b\mid x'\}\le2^{\omega(b)}/b^2$ 得到，因为 $\sum_{a\ge1}\varphi(\ell^a)/\ell^{2a}=1/\ell$。D-CRIT (4) 对截断后补 Haar 仍成立。用 $B$ 允许阶整除 $F$，这是在非负和里作上界。

## 3. 先计分裂再平均点

### 3.1 对每个子群的筛

固定 $h,w,e,f,F,x,x'$，缩写 $B=B_{F,x,x'}$。考虑 $uw\mid M$ 且模 $ue$ 的指数向量属于 $uB$，还要 $M/(uw)$ 没有 $\le y$ 的奇素因子。在 [SUBFIELD §2](SUBFIELD.md) 取 $t=ue$ 和 $W=(uB)^\perp$。在整个乘法群下的指数是两倍平方群指数，改生成元再同乘一个单位，均不改变子群条件。对附加的 $k\mid M/(uw)$，$m=uwk$，则 (253) 的第一域次数为
$$
        d_k=\varphi(uwk)(ue)^2/|B|.
$$
正交补的大小和完整指数条件见 SUBFIELD §3。只取 $k=[a,b]$，$a,b\le y$ 奇平方自由，所以
$m\le uY y_0^2\le X$，且 $t\mid m$。用两族 $(m,v,v)$、$v\mid t$ 的 GRH，按 SUBFIELD (255) 后关于 [ATOMS (201)](ATOMS.md) 的结论，对 $\psi(p/X)+\psi(p/(2X))$ 乘 $\log p$ 的加权计数有
$$
          \left|\mathscr T_k-\frac{3X}{4(\log2)d_k}\right|
                         \le 16 V\sqrt X .                        \tag{482}
$$
这里只要求 $uwk\mid M$ 和子群条件，还没有筛。因为 $d_k\le X^3$，判别式参数至多 15，$V>27$，故
$(1+\sqrt2)(2.02(3+\log(30)/27)+.70/27)<16$。权非负且在 $(X,2X]$ 两个三角形之和恰为 1。

用 [PRICE §1.1](PRICE.md) 及基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 P135 (A11) 的平方权，以下写出本处变动的局部因子。令 $g(k)=\varphi(uw)/\varphi(uwk)$，在奇平方自由数上乘性，$1/\ell\le g(\ell)\le1/(\ell-1)$，包括 $\ell\mid uw$。设
$$
 b(s)=\prod_{\ell\mid s}\frac{g(\ell)}{1-g(\ell)},\quad
 \mathcal D=\{s\le y:s\ \text{奇平方自由}\},\quad
 G=\sum_{\mathcal D}b(s),\quad
 \lambda_a=\frac1{g(a)G}\sum_{\substack{s\in\mathcal D\\a\mid s}}
                          \mu(s/a)\mu(s)b(s).
$$
则 $\lambda_1=1,\ |\lambda_a|\le1$，因为 $G$ 至少有
$\prod_{\ell\mid a}(1-g(\ell))^{-1}\sum_{t\in\mathcal D,\ t\le y/a,\ (a,t)=1}b(t)$。
由 $1/g((a,b))=\sum_{s\mid a,b}1/b(s)$，按约数反演有
$$
 \sum_{a,b\in\mathcal D}\lambda_a\lambda_b g([a,b])
  =\sum_{s\in\mathcal D}\frac1{b(s)}
        \left(\sum_{\substack{a\in\mathcal D\\s\mid a}}\lambda_a g(a)\right)^2
  =1/G .
$$
又 $b(s)\ge1/\varphi(s)$，按根基合并得 $G\ge\sum_{a\le y,\ a\ {\rm odd}}1/a\ge\tfrac12\log y$，最后将偶数部分扣掉至多一半即可。

未筛计数中插入 $\left(\sum_{a\in\mathcal D,\ a\mid M/(uw)}\lambda_a\right)^2$，在所需素数上为 1。展开后用 (482)，误差总数至多 $y^2$ 份。除以 $V$，得到所需颗数至多
$$
          \frac{2.2 X F(F,x,x')}{V\log y\,\varphi(uw)u^2 e^2}
                     +16\sqrt X\,y^2 .                            \tag{483}
$$
这里 $\lambda_a$ 为筛权，和 §2 的两个指数无关。

### 3.2 回到真实历史

记 $B_*(w)=\prod_{\ell\mid w}(1+5/\ell)$。对 (480) 右边固定测度后，用 (483) 计数连同 (481) 的积分。先拿掉 $R_h$，两种测度、所有 $F\mid e$ 合计至多
$$
 \left(\frac{9 X}{u^2\varphi(u)V\log y}
                    +32\sqrt X\,Y^2 y^2\right)\frac{B_*(w)}{w}
 \le\frac{41X}{u^2\varphi(u)V\log y}\frac{B_*(w)}{w}.              \tag{484}
$$
主项用 $\varphi(uw)\ge\varphi(u)\varphi(w)$ 和 $\sum_{F\mid e}(F/e)^2<2$，另有
$(1+2/\ell)/(1-1/\ell)\le1+5/\ell$。误差用
$\sum_{F\mid e} F\le e\prod_{\ell\mid e}(1-1/\ell)^{-1}\le Y^2 B_*(w)/w$。
最后用 (478) 的大小条件和 $\log y\le V$。改变先计数还是先积分时只交换有限和。特别是，(483) 并未在看过每颗的 $d$ 后再换其余坐标上的历史。

## 4. 不丢掉一次对数的求和

### 4.1 尾部的 Euler 乘积

对 $z\ge3$ 取
$$
      b_0=(A+1)\log 2,\qquad
      s=\min(b_0/\log z,\ A/(A+1)).
$$
则
$$
 \prod_{3\le\ell\le z}
       \frac{1+5\ell^{s-2}}{1-\ell^{s-1}}
 \le 2^{24\cdot 2^A}\,2\log z .                                   \tag{485}
$$
上式及下文乘积只取素数。证明如下。

* $\prod_{3\le\ell\le z}(1-1/\ell)^{-1}\le2\log z$。在 $z\ge\exp 5$ 用 [EARLY §1.2](EARLY.md)，更小的 $z$ 在奇素数处复算，到 149 为止。$e^1\le z<3$ 时这个空积的上界也成立。
* 分子的对数和至多 $5\cdot2^{A+1}/4$，因为 $\ell^s\le 2^{A+1}$ 且奇数 $n\ge3$ 的 $\sum(n^2-1)^{-1}=1/4$。
* 对 $\ell\le Z=2^{A+2}$，
$(1-1/\ell)/(1-\ell^{s-1})\le A+1$，这是等比和。由基线 [EXCESS §3](../n-tail-20261213/EXCESS.md) 的 $\theta(t)\le1.6t$，
$$
 \pi(Z)\log(A+1)\le(\sqrt Z+3.2Z/\log Z)\log(A+1)\le1.3Z.
$$
除以 $Z$ 后两项从 $A=6$ 起递减，在 6 代入即可。
* 对 $\ell>Z$，比值的对数至多 $2(\ell^s-1)/\ell$。用凸性以
$(2^{A+1}-1)\log\ell/\log z$ 上界 $\ell^s-1$。由 [EARLY (65)](EARLY.md)，$\sum_{\ell\le z}\log\ell/\ell\le\log z+.61$，故这部分至多 $4\cdot2^{A+1}$。

合计系数 $2(5/4+2.6+4)<24\log 2$，得 (485)。在 $s=0$ 时只用前两步就有乘积 $\le 2e^{5/4}\log z<8\log z$。

### 4.2 各个截点

要在 (484) 中付 $\sum_h R_h\sum_w B_*(w)/(w\log y)$。当 $h=h_0$ 时 $y_0\ge e^1$ 且 $w$ 完全由 $y_0$ 以下的素数组成，故至多 $8\cdot 2^{h_0}$。当 $h>h_0$ 时由 (479)，$w>Y/z$，而且全部素因子 $\le z$，故
$$
 \sum_w\frac{B_*(w)}{w\log y}
 \le \frac{(z/Y)^s}{\log y}
        \prod_{3\le\ell\le z}\frac{1+5\ell^{s-2}}{1-\ell^{s-1}}
 \le 4\cdot 2^{A+1+24\cdot2^A} \exp(-sH/A).
$$
这里 $\log z/\log y=h/(h-1)\le2$。乘积包含所有幂次；若不取 $s\le A/(A+1)$，在很小的 $z$ 上级数可能不收敛。

若 $s=b_0/\log z$，用 $R_h\le2^h$，剩下的级数至多
$\sum_{h\ge1}2^{1-(h-1)/A}\le4A$，因为 $1/(1-2^{-1/A})\le1+A/\log2$。
若 $s=A/(A+1)$，用 $R_h$ 第二项。$z\ge3$ 给 $h\le H/\log 3+1$，故这部分至多
$$
     2^{2^{A+2}}\cdot2H\exp(-H/((A+1)(A+2)))
       \le 2^{2^{A+2}}(A+1)(A+2).
$$
由此 (484) 的合计系数至多
$$
 41\big(8\cdot2^{h_0}
 +4\cdot2^{A+1+24\cdot2^A}
       (4A+2^{4\cdot2^A}(A+1)(A+2))\big)
       <2^{h_0+30\cdot2^A}.
$$
例如 $4A+(A+1)(A+2)\le2^{2A}$，$3A+12<2\cdot2^A$ 自 $A=6$ 起成立。至此证明 (478)。

## 5. 可直接加入 (336) 的两个检验

在 [BLEND §2](BLEND.md) 的首次超支历史中，检验函数上界为 5。下面只对零型作额外删除。$j\ge39$，$l_j=1+\lfloor\lg j\rfloor$。每颗可自行选奇数 $u\mid C$，有任一选择通过即可。

**第一种。** 取任意 $A\ge6$，要求 $H\ge h_0$ 和 $u^3Y^2 y_0^2 V^2\le\sqrt X$ 如 (478)，且
$$
               C\le \frac{u^2}{2^{20}K_A A^2 j l_j^2}.            \tag{486}
$$
这里对 $A$ 的检验是有限的，$2A^2\le V$。可用 $H\ge\frac{693}{1000}(j-\lceil\lg u\rceil)$ 和 $V\le .694j$ 做充分判断。只按 (478) 所列域使用 GRH。对每个 $j,A$，把零型单颗内积上界 $5\kappa_q P_p$ 按所选 $u$ 相加。由 $D=M/C,\ M\ge X/2,\ \kappa_q\le4/3$，(478) 给出至多
$$
 \frac{40/3}{2^{20}A^2 j l_j^2}
             \sum_{\substack{u\le X\\ u\ {\rm odd}}}\frac1{V\varphi(u)}
 \le \frac{10}{2^{20}A^2 j l_j^2}.
$$
末步用 [QUARTER §2.1](QUARTER.md) 的 $1.36(1+V/2)$ 和 $V\ge27$。$\sum_{A\ge6}A^{-2}\le1/5$，$\sum_{j\ge39}1/(j l_j^2)\le1/5$，后者按二进段加。故全部内积至多 $.4/2^{20}$。

**第二种。** 写
$$
  J(u)=\begin{cases}
   1,&u\le X^{1/6},\\
   (u/X^{1/6})^3(1+\lfloor\lg(u/X^{1/6})\rfloor)^2,&u>X^{1/6},
  \end{cases}
 \qquad W_p^*=\sum_{u\mid C}\frac{u^2}{J(u)}.
$$
允许
$$
           2^{23}j l_j^2\kappa_q I(r) C\le W_p^*.                \tag{487}
$$
事实上 [KERNELPRICE §3.2](KERNELPRICE.md) 对第一项的证明逐个 $u$ 用的是**所有** $u\mid C$ 的计数上界，不只限于 $u=C$。所以用两个 $(u,u,u)$ 域的 GRH，在同一证明下 $\sum_p W_p^*/M\le8$。这也允许把 (462) 的第一项直接放大到 $W_p^*$，(470) 仍成立，(463) 无额外付款。对 (487) 另用 $P_p\le I(r)/D$，内积至多 $40/(5\cdot2^{23})$。

两种合计 $1.4/2^{20}<.00000134$。同 (463)–(464)、(473) 计入 (336)，四类总上界至多 $.199991944954742+.00000134=.199993284954742$，同一组 $t_c$ 仍够。这里只要求对**所选零型**使用同一个历史。其它目标和未选素数含在该历史中，计数上界可以涵盖更多素数。

### 5.1 对大素因子为主的 $u$ 再用一次方向平均

保持 (486) 的 $H,Y,y_0$ 两个大小条件。记
$$
 P_A=2^{20}K_A A^2,\quad Q_A=2^{30}K_A A^4,\qquad
 s(u)=\prod_{\ell\le X^{1/A^2}}\ell^{v_\ell(u)},\quad
 l(t)=1+\lfloor\lg t\rfloor .
$$
还可加入
$$
                 C\le \frac{u^2}{Q_A l_j^2 l(s(u))^2}.             \tag{488}
$$
在相同的 (478) 两族 $(m,v,v)$ 的 GRH 下，额外内积不到 $.00000007$。事实上
$$
 \sum_{u\le X,\ u\ {\rm odd}}
       \frac{1}{\varphi(u)l(s(u))^2}\le 96A^2 .
$$
拆 $u=s t$。对 $s$ 按二进段，用 [QUARTER §2.1](QUARTER.md) 所用的 $\sum_{v\le x}v/\varphi(v)\le e^1 x$，合计至多 $4 e^1<12$。也可直接展开 $v/\varphi(v)=\sum_{d\mid v}\mu^2(d)/\varphi(d)$，按倍数计，Euler 乘积至多 $\exp(\sum_{n\ge2}1/(n(n-1)))$。对 $t$ 在 $Z=X^{1/A^2}<\ell\le X$ 上计
$$
 \prod_\ell(1+\ell/(\ell-1)^2)
 =\prod_\ell(1-1/\ell)^{-1}(1+1/(\ell(\ell-1)))
 \le 8A^2 .
$$
用 §4.1 的上界和 $Z$ 处下界 $\sum_{v\le Z,\ v\ {\rm odd}}1/v\ge(\log Z)/2$，且后一个积至多 $\exp(1/2)<2$。这里 $\log Z\ge2$。故 (488) 的合计付款至多
$(40/3)\cdot96/(25\cdot.69\cdot2^{30})<.00000007$。
连同 §5，(336) 中 $t_c$ 不动时的总上界为
$$
                   .199993354954742<1/5 .
$$

## 6. 未付的零型还须满足什么

### 6.1 从平方根向两侧检查

这是 (486)、(488) 与原 [INDEXSCALE (320)](INDEXSCALE.md) 第一支的合用，后者取 $u\mid C$ 的等指标分裂，按其 §2.2 对 $(u,u,u)$ 两域用 GRH。下述 $c$ 只在本节表示 $\log_X C$，不表示 parity。置 $j\ge2^L,\ L\ge33$ 为整数下限参数，取
$$
 \begin{split}
  A&=L-10-\lceil\lg L\rceil,\qquad R=L-2\lceil\lg L\rceil,
     \qquad v=2/A+1/A^2,\\
  b_A&=(1/2-v-2L/2^L)/(3-v),\\
  \lambda&=\frac{20+2A^2+30\cdot2^A+2\lceil\lg A\rceil+
                           L+2\lceil\lg(L+1)\rceil}{2^L},\\
  \delta&=\frac c{R-1}+
    \frac{R(31+3L+2\lceil\lg R\rceil)+(2^R-1)L}{2^L(R-1)} .
 \end{split}                                                       \tag{489}
$$
要求 $A\ge6,\ R\ge2,\ (5/6)\cdot.69\cdot2^L\ge2A^2,\ 0<c<1/3$，以及
$$
 \lambda\le\delta,\quad c+\delta\le2b_A<1/3,\qquad
 \tfrac12-\tfrac32 c-\delta-\lambda/2\ \ge\ 1/A^2+\lambda.        \tag{490}
$$
令 $a b=C,\ a\le b$ 是最接近平方根的一对，即 $a$ 取不超过 $\sqrt C$ 的最大约数。阈值定义为
$$
 T_0=P_A j l_j^2,\qquad
 T_{i+1}=\min(T_i,Q_A l_j^2 l(T_i)^2)\quad (i=0,1).
$$
**结论。** 在加入前述删除的 (336) 中，若该颗零型仍未付，则符合下列两种之一：
$$
 \boxed{\begin{array}{ll}
 {\rm I}. & b/a<T_2,\qquad s(C)<T_2;\\[2mm]
 {\rm II}.& b>X^{1/2-c-\delta},\quad
   P^-(b)\ge b/a>X^{1-3c-2\delta},\quad
   \displaystyle \Omega(b)<\frac{1/2-c-\delta}{1-3c-2\delta}.
 \end{array}}                                                     \tag{491}
$$
$P^-$ 取最小素因子，$\Omega$ 按重数计。I 的两个界都是必要条件。对固定 $L$，第一次迭代已把 $j$ 因子换成 $\lg j$ 的固定幂。II 中当末端分数至多为 2，$b$ 必是一颗素数。这里没有把 (491) 作为新的假设。

### 6.2 证明

1. $u\mid C$，写 $d=\log_X u$。若 $d\le b_A$，则 $H\ge h_0$ 且
$3d+v(1-d)+2\lg V/j\le1/2$，这正是 (478) 的两个大小条件。$T_0\le X^\lambda$，因为 $l_j\le1+\lg j$，(489) 中以 $L$ 代 $\lg j$ 的相应比值是上界。故只要
$$
                   u^2/C\ge T_0
$$
即可由 (486) 支付；$u^2/C\ge Q_A l_j^2 l(s(u))^2$ 时可用 (488)。

2. 若 $b_A\le d\le1/2-c-\delta$，则 $\min(2d,1/2-d)\ge c+\delta$。由 INDEXSCALE (318) 对每个 $u$ 有 $\pi(u)\ge1/(6ju)$，故 (319) 的 $W$ 至少为 $X^{c+\delta}/(192j)$。在 (320) 第一支用 $R$ 阶矩，$R\le\lfloor\lg j\rfloor$。只须
$$
 (R-1)\delta j\ \ge\
 cj+(R-1)\lg(192j)+R\lg(2^{20}j(j+1)R(R+1))+(2^R-1)\lg j .
$$
这由 (489) 和 $192<2^8$、$j+1\le2j,\ R+1\le2R$ 得到。所有 $(a+b\lg j)/j$ 的放宽都取非负系数，在本区间递减。

3. 于是，若 $b\le X^{1/2-c-\delta}$ 且仍未付，就有 $b/a<T_0$。令 $S=s(C)$，$R_0=b/a$，$Z=X^{1/A^2}$。对任意 $T\le T_0$，假设 $R_0<T$，且 $a,b$ 的所有如下移动都会在 $u^2/C\ge T$ 时付清：
$$
        u=b d\quad(d\mid s(a)),\qquad
        u=a d\quad(d\mid s(b)),\qquad d\le ZT_0 .
$$
这些 $u$ 确实不超过上端，因为 $b\le X^{(c+\lambda)/2}$，由 (490) 有 $bZT_0\le X^{1/2-c-\delta}$。若 $s(a)\ge\sqrt{T/R_0}$，逐个乘其素因子，首次达到右端，所得 $d\le ZT_0$，第一种移动即付清。对 $s(b)\ge\sqrt{TR_0}$ 同理用第二种移动。因此必须
$$
    s(a)<\sqrt{T/R_0},\qquad s(b)<\sqrt{TR_0},\qquad S<T.
$$
先取 $T=T_0$，由前两步两个范围均能付清，得 $S<T_0$。若 $S<T_i$，则所有 $u\mid C$ 均有 $l(s(u))\le l(T_i)$。由 (488) 和前两步，$u^2/C\ge T_{i+1}$、$u\le X^{1/2-c-\delta}$ 已足够；若最小值沿用 $T_i$ 则沿用上一步的充分条件。先取 $u=b$ 排除 $R_0\ge T_{i+1}$，再做两种移动，得 $S<T_{i+1}$。迭代两次得 I。

4. 其它情形 $b>X^{1/2-c-\delta}$。对任意 $\ell\mid b$ 的素数，$a\ell$ 是大于 $a$ 的约数，故至少为 $b$，即 $\ell\ge b/a$。令 $d=\log_X b$，则 $d\ge\Omega(b)(2d-c)$。函数 $d/(2d-c)$ 在 $d>c/2$ 严格递减，代入严格下界得到 II。此段纯为 (336) 内的删项分类，不假定有额外的素数分布估计。

### 6.3 端点

表内各列是 $c$ 的上限（向下六位），均从 $.2$ 起。$c<.2$ 在此窗号已由 [QUARTER (460)](QUARTER.md) 覆盖，所用假设是两族 $(C,C,C)$ 和第一族 $(1,1,1)$。每格都允许 I。前三列给 II 中 $b$ 的素因子数限制，末列只用 (491)。

|$L$|$\Omega(b)\le1$|$\le2$|$\le3$|不限|
|---:|---:|---:|---:|---:|
|33|.250303|.250303|.250303|.250303|
|36|.262575|.262575|.262575|.262575|
|40|.274176|.274176|.274176|.274176|
|48|.288722|.288722|.288722|.288722|
|54|.295482|.295640|.295640|.295640|
|64|.296329|.303356|.303356|.303356|
|80|.297211|.309477|.310512|.310512|
|96|.297751|.310062|.315095|.315095|
|128|.298374|.310738|.316356|.320313|
|224|.299123|.311549|.317196|.326315|
|512|.299632|.312101|.317769|.330400|
|1024|.299820|.312304|.317979|.331893|

每行在 $c=.2$ 检 $\lambda\le\delta$；其余 (490) 的最坏端在各格上限。对 $\Omega(b)<m$ 检
$1/2-c-\delta\le m(1-3c-2\delta)$，以 $m=2,3,4$ 分别代入，也只需在上限验。这里“最坏端”指充分条件最紧处，结果不用把真实数据放在端点上。

## 7. 自检与边界

~~~sh
python3 -I -B -S code/anglemean.py | cmp - code/receipts/anglemean.txt
~~~

用真分数检验 §3 的筛权 72 组，6975 个有序系数及 19107 个未筛除的整数，另穷举 26401 个子群条件共 8261785 次点积。在 $6<p\le10000$ 的 618 颗惰性素数上，用平方群的直接枚举和 fibrekit 的阶，遍历 660 个 $(p,u)$，核前段投影 2057 次，其中 169 次末素数幂次大于 1。对至 307 的小例直接核四个 parity 下 5366 个 fibrekit 命中。另给各块构造依赖先前坐标的密度 $3/4,1,5/4$，真实 top 留 Haar，核 48 个非空零型、124 组前段、3512 个投影点，逐组比对 (480) 所用的概率界。用缩小的参数另验 15484 个截点、970 个跨界幂次及 53994 组最靠近平方根的约数对，后者直接遍历全部约数与 (491) 的移动论证比较。小例检验代数，没有将不满足 (478) 下限的标签拿来付账。

[BLEND §4 (338)](BLEND.md) 仍适用，改动前的真域假设同 KERNELPRICE §5。其改动的零类型有 $C>X^{.99}$。在 (486)、(488) 的范围 $u\le X^{1/6}$，故二者都不通过。又 $W_p^*\le X^{1/3}\tau(C)\le 2X^{5/6}$，也不满足 (487)。在 (462) 换成 $W_p^*$ 后，$\mathfrak W_p\le4X$ 仍使 (463) 失败。本定理只用真实分裂的主项给出了一个**充分**区间，未排除 (491) 的 I 或 II 发生，亦未解决更大的 $C$。
