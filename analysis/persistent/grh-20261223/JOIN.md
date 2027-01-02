# 用共同阶上的容量接到长轴

## 1. 一条可直接对全体共同阶求和的曲线（P-GRH-15 · PROVED）

沿用 [GRH §2](GRH.md) 的原 schedule C、$D=[h,g],\ H=\max(h,g),\ C=M/D,\ A=M/H$。在同一 $D$ 上的总量为
$$
        a_D=\sum_{p:D_p=D} D/H_p=\sum_{p:D_p=D} A_p/C_p .
$$
本节只需上界的面板可以任取。令 $t=\log D>0$。如对每个奇 $D>1$ 都有
$$
         a_D\le \exp\{(39/20)\sqrt t-96\},
$$
则由 [P33 (G2)](../n-tail-20261213/GROWTH.md) 的完整同轮核（含有序交叉及对角），
$$
                Y\le\mathcal E(a)<10^{-20}.                      \tag{57}
$$
这里 $Y$ 是面板原价，$\mathcal E(a)$ 记以共同阶合并的 (W1)。式 (57) 也为实际 $\mathcal N$ 给出 $10^{-10}$ 的严格上界。下文真正使用它的是一个可辨识的子面板，不对余下的同阶重数作假设。与 P33 (G4) 的渐近最强曲线用途不同，这里要在 $\log D$ 为数万时生效。

### 1.1 同一轮允许随 top 取不同的倾斜

令 $x=\log q,\ \lambda=\min(1/4,4/x)$，$\alpha=39/20$。用 $2\alpha\sqrt t\le\lambda t+\alpha^2/\lambda$，非负性和 P33 (G5) 在 $0<\lambda\le1/4$ 上的精确乘积得
$$
 \begin{split}
 \mathcal E_q(a)&\le\exp(-192+\alpha^2/\lambda)
       \frac{\kappa_q P(q,\lambda)}{(q^{1-\lambda/2}-1)^2},\\
 P(q,\lambda)&=\prod_{3\le\ell<q}
 \left(1+I(\ell)\left(\frac{1+b_\ell}{(1-b_\ell)(1-a_\ell)}-1\right)\right),\\
 a_\ell&=\ell^{-1+\lambda},\qquad b_\ell=\ell^{-1+\lambda/2}.
 \end{split}
$$
乘积只取素数。$1+I(\ell)(z-1)\le z^2$ 对 $z\ge1$ 成立。又 $a_\ell,b_\ell<1/2$，故局部对数至多
$$
 2a_\ell+4b_\ell+\frac{a_\ell^2}{1-a_\ell}
                          +\frac{4b_\ell^3}{3(1-b_\ell^2)}.
$$
末两项相加总和小于 $4$，由 $2\sum_{n\ge3} n^{-3/2}+(16/9)\sum_{n\ge3}n^{-21/8}<4$，各自用从 2 起的积分。

沿用 [P-GRH-05 §2.2](MOMENTS.md) 的分部求和，$0\le s\le1$ 时
$$
       \sum_{\ell\le q}\frac{\ell^s-1}\ell
       \le(8/5)(s+E(sx)),\qquad E(v)=\sum_{k\ge1}v^k/(k\cdot k!).
$$
这里保留积分端点 $f(1)=s$。取 $s=\lambda,\lambda/2$，用 $E(4)<17.668,\ E(2)<3.684$，以及 P228 §1 的 $\sum_{\ell\le q}1/\ell\le4+\log(1+x)$。得到
$$
 \log P(q,\lambda)
  \le 4+24+6\log(1+x)+
        (8/5)(2(1/4+17.668)+4(1/8+3.684))
  <110+6\log(1+x).                                               \tag{58}
$$

### 1.2 两段合计

$\kappa_q/(q^{1-\lambda/2}-1)^2\le4 q^{-2+\lambda}$，因为 $\kappa_q\le4/3,\ q^{-1+\lambda/2}\le3^{-7/8}<2/5$。若 $x\le16$，总贡献不超过
$$
          4\cdot17^6\exp(110-192+4\alpha^2)
                       \sum_{n\ge3} n^{-7/4}< e^{-48}.
$$
用 $\sum_{n\ge3}n^{-7/4}\le(4/3)2^{-3/4}<1$。若 $x>16$，写 $\delta=1-\alpha^2/4=79/1600$，则总贡献不超过
$$
 4 e^{114-192}\sum_{\log n>16}\frac{(1+\log n)^6}{n^{1+\delta}}
 \le 4 e^{-78+\delta}\frac{6!}{\delta^7}<e^{-48}.
$$
在 $n\ge e^{15}$ 被加函数递减，故用从 $e^{15}$ 起的积分，换元 $u=1+\log n$ 并放宽到 $u\ge0$。两项相加小于 $10^{-20}$。全程没有使用素数统计的随机模型。

### 1.3 适用到真实小半指数

令 $X=2^j,\ V=\log X\ge e^{10},\ P=1+V$。**所有**满足
$$
                             A\le e^{80}P^9                       \tag{59}
$$
的标签同时代入 (57) 仍然成立。确实
$$
      t=\log D\ge V-\log2-80-9\log P\ge0.99V>21000.
$$
在左端可直接验 $0.01V>\log2+80+9\log P$，此后左减右递增。因此 $A\le Z=e^{81}t^9$。固定 $D,C$ 后至多一颗 $p=2CD+1$，而 $1\le C\le A$ 且 $C$ 奇。合并**所有窗**后得到
$$
     a_D\le Z\sum_{\substack{1\le C\le Z\\ C\text{ 奇}}}\frac1C
             \le Z(1+\tfrac12\log Z)\le e^{\alpha\sqrt t-96}.
$$
末式在 $t=21000$ 取对数成立，左侧对数对 $\log t$ 的导数小于 10，右侧的导数为 $\alpha\sqrt t/2>100$。所以这一段不需另付跨窗的对数损失。

## 2. 完整长轴的接点（P-GRH-16 · CONDITIONAL）

唯一附加假设如下。

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

沿用 [PRICE (49)](PRICE.md) 中的 $s,\epsilon,W$。定义
$$
  a_*(V)=\frac{(1-s)(1/2-1/V)-(2+s)\epsilon}{3}.
$$
对每个 $j\ge31778$（即 $V=\log X\ge e^{10}$），取 $\mathcal L^*_j=\{X<p\le2X,\ A\le X^{a_*(V)}\}$。全部有限面板、固定 parity 及固定 targets、原全体历史上有
$$
 \boxed{\quad a_*(V)>0.1187,\qquad
    {\cal N}\left(\bigcup_{j\ge31778}\mathcal L^*_j\right)
                                <10^{-9}.\quad}                   \tag{60}
$$
$a_*$ 趋于 $1/6$。这覆盖 P212 的 $k=100$ 长轴，使用 D-CRIT (12) 的真实费用。较远的窗另有 [SHORT (19)–(20)](SHORT.md) 及 [BALANCE (27)–(33)](BALANCE.md) 的更宽切割。下文的价格包括每一集合在任意窗口间的交叉，集合之间按同一历史的三角不等式合并。

### 2.1 按 q 选两轴分裂模数

由 $L=\log V\ge10$ 时 $s<0.225,\ \epsilon<0.014,\ V>22000$，有 $0.1187<a_*(V)<1/6$。设 $a=\log A/V$，先处理 $0.026\le a\le a_*(V)$。令
$$
        z=\min\{A,X^{1/4}/(A\sqrt q)\}.
$$
从 $C$ 出发依次乘 $B/C$ 的带重素因子，至首次达到 $z$，记所得为 $v$。因 $z\le A\le B$ 且 $B/C\mid D$，可以停下且每步至多乘 $q$。若进行了乘法，则 $v\le zq$，以 $u=A$ 代入 (49) 得
$$
  W\ge\min(Av,\sqrt X/(Av))\ge
                    \min(A^2,X^{1/4}/\sqrt q).                   \tag{61}
$$
若一步也不乘，则 $v=C\ge z,\ [A,C]=A$，且 $\sqrt X/A\ge A^2$，仍得 (61)。本处引用完整的 P-GRH-14 §2.1，该步使用其中 $(m,A,v),(m,v,A),\ m=[A,v]$ 的两族 Dedekind zeta 的 GRH。

有 $Z_i,J_i\le A$。若 $W\ge A^2$ 则 $a\ge0.026>c_-=\epsilon/(1-2s)$，故通过 (50) 第一分支。若尚未通过，令 $u_0=\log q/V,\ w=1/4-u_0/2$，则由 (61) 得
$$
          W\ge X^w,\qquad w<(a+\epsilon)/(1-s).
$$
于是
$$
 \begin{split}
 \log_X(A^2/(q-1))+\epsilon-(1-2s)w
 &\le 2a-1/2+(1+2s)w+\epsilon+1/V\\
 &\le \frac{3a+(2+s)\epsilon}{1-s}-1/2+1/V\le0.
 \end{split}
$$
这里即使 $w<0$ 也成立，用了 $q/(q-1)<e$。所以通过第二分支。由 (51)，这部分范数至多 $10^{-13}$。

### 2.2 中间区间的 q 较大时

余下只需 $e^{80}P^9<A<X^{0.026}$。若 $q\ge X^{0.065}$，则 $Z_iJ_i/(q-1)\le2 X^{-0.013}$。在 P-GRH-13 (42) 取 $Y=2^{37}$ 并用 $b_i\le u_i$，得单窗平方费用之和至多
$$
   \frac{16}3 P^2 X^{-0.013}\frac1X\sum_{M\le X}\tau(M)^2
                 \le \frac{16}3 P^6 e^{-0.013V}.
$$
因 $\tau(M)^2\le d_4(M)$，四因子有序分解的和至多 $X P^3$，上式放宽一幂 $P$。在 $V\ge22000$ 时 $6\log P<0.003V$（起点及导数），故用 (42) 跨窗合计平方费用不超过 $(16/3)e^{-220}/(1-2^{-0.01})<10^{-80}$。这一项无须 GRH。

### 2.3 中间区间的 q 较小时

若 $q<X^{0.065}$，从 $C$ 起逐步乘 $B/C$ 的素因子至首次达到 $A$，得 $A\le v\le Aq$ 且 $v\mid B$。取 $u=A,\ m=[u,v]$。有
$$
              uv,\ m\le X^{0.117}.
$$
对奇平方自由 $d\le X^{1/4}$，有 $uv\,md\le X^{0.484}\le \sqrt X/P^2$。由 P-GRH-03 (3)，在 $(md,u,v),(md,v,u)$ 这两组开头的两族 Dedekind zeta 的 GRH 下，
$$
 \#\{u\mid A,\ v\mid B,\ md\mid M\}
                    \le \frac{2X}{V uv\varphi(m)\varphi(d)}.     \tag{62}
$$
这里左边对固定因子计标签。因次数 $uv\varphi(md)\le\sqrt X/P^2$，和 P-GRH-05 (12a) 同样用 $29/40+1/(2X)+9V/(4P^2)<1$ 核单一轴序系数，再用 $\varphi(md)\ge\varphi(m)\varphi(d)$。

用 [P-GRH-05 (12b)](MOMENTS.md) 取 $\eta=1/4,\ b=2,\ \beta=9/4$，则 $\rho=9/16-3\log2/4>0$，$V\ge\max(100,64e^{9/4}/5)$。得到平方自由 $d\le X^{1/4}$ 上非负权 $c(d)$，满足
$$
  2^{\omega(k)}\le\sum_{d\mid k}c(d)\ (k\le X),\qquad
             \sum_d c(d)/\varphi(d)< e^{33}P^2 .
$$
后一项是 $e^{-5b}D_0P^b$ 的直接代入。以 $k=M/m$ 应用，故 $I(M)\le2^{\omega(m)}\sum_{d\mid M/m}c(d)$。每颗分给上述一个 $u,v$，按 $m$ 合并。总有 $\tau(m^2)$ 种分解，故 (62) 给出
$$
 \begin{split}
 \frac1X\sum A^2 I(M)
 &\le \frac{2 e^{33}P^2}{V}
    \sum_{m\le X}\frac{2^{\omega(m)}\tau(m^2)}{\varphi(m)}
        \le \frac{2 e^{39} P^8}V < e^{40}P^7 .
 \end{split}                                                       \tag{63}
$$
第一步用了 $A^2\le uv$，第二步因 $2(2a+1)\le\binom{a+5}{5}$ 对 $a\ge1$ 成立（从 1 起比较比值），可用六因子有序分解及 $\varphi$ 超乘性。

在 $A>e^{80}P^9$ 上用 (8a) 和 (63)，各窗直接合计的平方费用小于
$$
           (8/3)e^{-40}\sum_{V\ge e^{10}}P^{-2}
           \le (32/3)e^{-40}/(22000-1)<10^{-20}.
$$
因此 §1.3、§2.1、§2.2、§2.3 的四个范数之和小于 $10^{-9}$，证毕。

## 3. 检查

本目录运行 `python3 -I -B -S code/join.py`。用 P-GRH-05 的有理区间方式核 (57)–(63) 常数，特别是 $31777\log2<e^{10}<31778\log2$，以及 $e^{-5b}D_0<e^{33}$。404 个 Euler 因子截断用二维逐项和对照先提取共同幂的几何和。对 $6\le j\le19$ 的全部 41063 颗真实标签，核 40669 个 $D$ 的重数上界和 (63) 中 $v$ 的选择。对其中 $A^6\le X$ 的 40717 颗再检查 (61)，初始已满足者 40634，另有 83 颗需要乘入因子。小窗未用于推断真实分布。
