# 用固定阶比消去共同指标的上端

## 1. 一个可在有限表上执行的增加项（P-GRH-100 续 · CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

使用 [KERNELPRICE §§1–3](KERNELPRICE.md) 的原 (12) 价格、历史、$D,q,r,j,C,h,g,k,G$ 和行参数 $t,\alpha_t,\Lambda_t$，对零目标用 $G=1$。$p>2^{39}$。本篇新付的范围只用该文 (465)，其中使用的 GRH 仅为上面第一族 $(1,1,1)$ 的 $\zeta_{\mathbb Q}$ 的 RH。§3 的衔接会另用两个 $(C,C,C)$ 域的假设。

令 $B=\lfloor\lg D\rfloor\ge128$。在 [BLEND (336)](BLEND.md) 中，允许再选一些待删除的 $(p,\text{类型})$，为每项指定一行 $t$ 和两个辅助数
$$
  h\mid\widetilde h,\quad g\mid\widetilde g,\quad
  [\widetilde h,\widetilde g]=D,\quad
  \widetilde h=\xi w,\quad\widetilde g=\zeta w,\quad
  (\xi,\zeta)=1,\quad K=\xi\zeta,\quad
  U(K)=K(1+\lfloor\lg K\rfloor)^3 .
$$
例如可指定实际阶，或指定 $\widetilde h=\widetilde g=D$。只在本篇新付的这一组内，对每个 $(D,t)$，令
$$
 H_{\xi,\zeta}=\max_{p,\text{类型}}\frac{B^2 G_p}{j^2}
$$
取相应辅助数的最大值，空集取 0。所选各组须同时满足
$$
 \boxed{\qquad
 2^{51}\Lambda_t r^t D^{4/3}
       \sum_{\xi,\zeta}\frac{U(K) H_{\xi,\zeta}}{K^{4/3}}
                  \le \alpha_t q .\qquad}                         \tag{473}
$$
这是**整个组的一次检验**。不能各自通过后任意取并。两型都参加时对同一辅助数取最大，真实面板中每颗只出现一次。可只测试 $l\le 2j_{\max}$ 的无穷组行，$j_{\max}$ 是本次有限表的最大窗号。非零目标对 (285) 中的 $G$ 也可以只采用下文的显式放大值，均能以实代数数比较。若用更小的外部上界，须另核它是合格的局部平方价。

额外付范数 $<.0000011$。和 (463)–(464) 同时使用，总上界
$$
               .199990844954742+.0000011=.199991944954742<1/5 .
$$
不改原四种 $t_c$。特别地，§3 给出一整段非零目标上**没有共同指标 $C$ 上限**的充分区间。这里没有向 T 的 (9) 转让已付项。

### 1.1 有限性

(285) 中 $G$ 是局部平方价上界，取 $d=1$ 时界住任何非零目标的 $(D\Pr_{\rm Haar})^2$。最大可取的概率至少为 $1/(hg)$：固定第一轴的一个值，第二轴有 $g>1$ 个值，至少一个给非零和，再取这个和为目标。因而 $G\ge D^{-2}$。$U(K)/K^{4/3}\ge D^{-1/3}$，故 (473) 有非空组时必有 $\Lambda_t\le q D j_{\max}^2$。$l>2j_{\max}$ 则 $2^{10l}$ 已超过此值。

## 2. 范数的计算

令 $Y=2^B$。固定 $\xi,\zeta,t$，在 $D=Kw\in[Y,2Y)$ 的每个 $w$，令 $a(w)$ 为实际所选标签的 $\sum_p\log p/D$。这里先固定有限面板、实际目标和全体历史。由基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 [P-NTAIL-360 (M2)](../n-tail-20261213/NATIVE_CLIP.md)
$$
 \sum_w a(w)\le1000\sqrt Y/K,\qquad
 N(s)=\#\{w:a(w)\ge s\}\le44^4/(K^2s^4),\quad s>0.
$$
辅助数不必是确切阶。逐处检查该证明，使用实际阶之处仅为
$D a(w)\le\log\gcd(9^{\xi w}-1,25^{\zeta w}-1)$，因为每个所选素数只数一次；其余全为这个 gcd 的估计。这里的 $D$ 仍为实际最小公倍数。

取 $e=17(K\sqrt Y)^{-1/3}$。用 $a^2\le ea+\int_e^\infty(2s-e)\mathbf1_{a\ge s}\,ds$ 得
$$
 \sum_w a(w)^2\le
 \left(17000+\frac{2\cdot44^4}{3\cdot17^2}\right)
                 \frac{Y^{1/3}}{K^{4/3}}
 \ <\ 25700\frac{Y^{1/3}}{K^{4/3}} .                              \tag{474}
$$
对固定的 $(D,t)$，记 (465) 中这一组的系数为 $A_D$。每个 $\log p\ge j\log 2$。由 Cauchy 和 (473)，
$$
 \begin{split}
 A_D^2
 &\le \frac{D^2}{(B\log2)^2}
     \left(\sum_{\xi,\zeta}\frac{U(K)H_{\xi,\zeta}}{K^{4/3}}\right)
     \left(\sum_{\xi,\zeta}\frac{K^{4/3}a(D/K)^2}{U(K)}\right),\\
 \sum_{Y\le D<2Y}
       \frac{\kappa_q\Lambda_t r^t A_D^2}{(q-1)D}
 &\le \frac{2\alpha_t\cdot25700}{2^{51}(B\log2)^2}
             \sum_{\xi,\zeta}\frac1{U(K)} .
 \end{split}
$$
后一式先用 $\kappa_q/(q-1)\le2/q$ 和 $D^{-1/3}\le Y^{-1/3}$，再用 (474)。$n=1+\lfloor\lg K\rfloor$ 固定时，即使去掉互素限制，
$\sum_{\xi,\zeta}1/(\xi\zeta)\le1+n\log2$。确实对每个 $\xi<2^n$，$\zeta$ 落在 $[x,2x)$，该段至多 $\lceil x\rceil$ 个正整数，每个至少 $\lceil x\rceil$。所以 $\sum 1/U(K)\le1.5+2\log2<3$。

同一行的所有 $D$ 一起用 (465)，已经包括不同 $B$ 的交叉项。按行使用带权 Cauchy，$\sum\alpha_t=1$。因此平方范数至多
$$
  \frac{2\cdot25700\cdot3}{2^{51}(\log2)^2}\sum_{B\ge128}B^{-2}
 \le \frac{2\cdot25700\cdot3}{127\cdot2^{51}\cdot .69^2}
 <.0000011^2 .
$$
计入 (336) 时按 BLEND §2 的检验向量只付一次范数。

## 3. 从单个素数直接选取的区间

### 3.1 覆盖所有 $C$

本节只付非零目标。令 $n=(h,g)$，$k=D/n$，$q\ge D^{2/3}$，$\lg D\ge320$。先设 $q\mid n$，于是 $k\mid r$，$16k^2\le D$。

* $C\le D^{1/3}$ 时用 (463)，只用 $\mathfrak W_p$ 的第一项。所需分裂估计只用 (470) 中两个 $(C,C,C)$ 域，核仍用第一族 $(1,1,1)$。此时 $Z_p=1$，$X>CD$ 给 $H\le j^2 D^{1/3}$。取 $t=1/4,\ \Lambda_t<2^7,\ \alpha_t=1/64,\ r^t\le D^{1/12}$。只须 $2^{43}j^4\le D^{1/4}$。用 $j\le2+(4/3)\lg D$ 在 320 处比较，以后取对数求导。可直接沿用 (463) 的原付款。
* $C>D^{1/3}$ 时，取辅助数为实际阶。记 $m=(k^2/D)^{1/3}$，则 $1/C\le m$，(285) 的 $\rho\ge q\ge1/m$，$x=m^{3/2}$，$b\le4.1m$。故 $G\le17m^2$，用的是 [POWER §1.1](POWER.md) 的局部不等式，不涉及该文远端的最小窗号。以
$$
       T_r(k)=\sum_{\substack{K\mid r\\K\le k}}2^{\omega(K)} U(K)
$$
计入每个 $K$ 的全部有序互素分解。下式充分：
$$
 \boxed{\qquad
       \exists t,\quad
       q\ge 2^{56}(\Lambda_t/\alpha_t)\,r^t D^{2/3}T_r(k).
       \qquad}                                                    \tag{475}
$$
每颗任取一条通过的行。固定 $(D,t)$ 后，取组内最大的 $k$，其 (475) 由 $17\cdot2^{51}\le2^{56}$ 推出整组 (473)。因此 (475) **允许**对满足条件者同时使用，且 $k=1$ 只需 $T_r(1)=1$。若要在这一组另加其它类型，仍须核组和 (473)。

当 $q\nmid n$ 且 $q\ge D^{.8}$ 时，直接用 (464) 和 KERNELPRICE §4 的 $L=76$，两型都已覆盖。以上是分开计费后对 $C$ 的完整衔接。

### 3.2 数值端点

令 $x=\lg D\ge L$，表内的条件为 $q\ge D^z$。每格的 $z$ 向上舍入至 6 位。非零目标不再限制 $C$。

|$L$|$k=1$|任意 $k$|
|---:|---:|---:|
|320|.904062|.974243|
|384|.876034|.958712|
|512|.838876|.937284|
|768|.798920|.913499|
|1024|.777502|.900515|
|2048|.742241|.878782|
|4096|.721730|.865919|
|8192|.709506|.858168|
|16384|.701865|.853346|
|32768|.696914|.850213|
|65536|.693868|.848083|
|$2^{24}$|.690834|.844309|
|$2^{48}$|.674175|.837755|
|$2^{64}$|.672186|.836464|
|$2^{128}$|.669347|.834768|

**证明。** 第一列设 $u=0,\eta=0,F_0=1$；第二列设 $u=1$。后者只需处理 $q\mid n$，因每格 $z>5/6$。有
$$
 \begin{split}
 T_r(k)&\le(1+x/6)^3
   \prod_{\ell^a\parallel r}(1+2\ell+\cdots+2\ell^a)
 \le(1+x/6)^3 F_\eta r^{1+\eta},\\
 F_\eta&=\prod_{\ell>2\ {\rm prime}}\max\left(1,\frac{2\ell}{\ell-1}\ell^{-\eta}\right).
 \end{split}
$$
只对第二列用这两式。取 $w=t+u+\eta$。两列共同的充分条件为
$$
 z\ \ge\
 \frac{2/3+w+
  (56+\lg(\Lambda_t/\alpha_t)+\lg F_\eta+3u\lg(1+L/6))/L}{1+w}.
                                                                   \tag{476}
$$
这就是 (475) 代入 $r\le D^{1-z}$，其中含 $L$ 的项换成 $x$ 只会减小。

在第二列 $\eta=m/128,\ 8\le m\le64$ 时，只需算到 131072，因为 $(131072/131071)^{16}<2$，且每个非平凡因子随素数递减。设比 1 大的因子共有 $d$ 个，$P,Q$ 分别为对应的 $\ell,\ell-1$ 之积。则 $F_\eta^{128}=2^{128d} P^{128-m}/Q^{128}$。程序在取幂前保留 $P,Q$ 的高 56 位，上整分子、下整分母，以位长和整数比较给出 $128\lg F_\eta$ 的上界。另一组 $\eta=1/l,\ l\ge33$，在 $\ell\ge 2^{l+1}$ 已有 $\ell/(\ell-1)<1+.69/l<2^{1/l}$，故 $\lg F_\eta\le4\cdot 2^l$。$t$ 总按 KERNELPRICE §1。表中 $t$ 和 $\eta$ 的正编号是分子（分母 128），负编号是 $-l$。不要求这些选择为最优值。

### 3.3 极限和中间阶比

以下每个 $\epsilon$ 均为固定正数，不依赖于 $D$。给出可直接使用的整数下端。取 $l=\max(33,\lceil4/\epsilon\rceil)$，$t=1/l$ 并令
$$
  A=56+\lceil\lg(\Lambda_t/\alpha_t)\rceil+E,\qquad
  L=\left\lceil\max(320,4A/\epsilon,144/\epsilon^2)\right\rceil .
$$
则 $\lg D\ge L$ 时，非零目标在下列三行均无 $C$ 上限，$q\ge D^z$，只取 $z\le1$。

|阶比条件|$z$|$E$|
|---|---|---|
|$k=1$|$2/3+\epsilon$|0|
|无|$5/6+\epsilon$|$4\cdot2^l$|
|$k\le D^a,\ a\ge0$|$2/3+a+\epsilon$|$3^l\lceil\lg(2l)\rceil$|

前两行用 (476)，$\eta=u/l$。有 $z-2/3-w(1-z)\ge\epsilon/2$，而 $3\lg(1+x)\le3\sqrt x\le\epsilon x/4$。第三行有 $k<q$，故必有 $q\mid n$。用
$$
 T_r(k)\le k(1+x)^3\tau(r^2),\qquad
 \tau(r^2)\le (2l)^{3^l} r^{1/l}.
$$
后一式逐素数验，$\ell\ge3^l$ 时 $2i+1\le3^i$，其余用 $(2i+1)3^{-i/l}\le 2l$，因为 $3^{i/l}\ge1+i/l$。代入 (475) 后的指数差 $z-2/3-a-2(1-z)/l\ge\epsilon/2$，同一 $L$ 足够。各行可以一起使用，因为都落在 (463)–(464) 或 (475)。若要只用 $j$ 给下端，$j\ge 8\cdot2^{L/2}$ 即可，由 POWER §1.1 的整除 $p\le225^{\lfloor\sqrt D\rfloor}$。

### 3.4 可同时加入的零目标

在 $B\ge128$ 对零目标取辅助数都为 $D$。单颗充分条件
$$
 \boxed{\quad \exists t,\qquad
       j^2q\ge2^{53}(\Lambda_t/\alpha_t)r^t D^{4/3}B^2 .\quad}    \tag{477}
$$
例如 $D=q$ 时取 $t=1$，只需 $j\ge2^{30}B D^{1/6}$。在每个 $(D,t)$，(477) 合计占用 (473) 的至多 $1/4$，而 (475) 占用至多 $17/32$。即使两个条件使用了相同的辅助数，最大值也不超过和，故可以同时用。若组外再有 (473) 的候选，照旧核整组。

## 4. 检验和局限

~~~sh
python3 -I -B -S code/ratioprice.py | cmp - code/receipts/ratioprice.txt
~~~

在 $6<p\le2^{18}$ 的 11526 颗惰性素数上，混用真实阶和两辅助数均为 $D$ 的指定，得 11407 个不同 $D$，37 个含多种阶比。以 $.7(j+1)$ 放大 $\log p$，核 333 个按阶比划分的窗的一阶矩、频数和 (474)，并以有理权核 Cauchy 的方向，对 4096 个奇 $r$ 检验乘积式。小例仅验代数，不用于外推。各端点参数见收据。

(473) 仍不能排除 [BLEND §4 (338)](BLEND.md) 的活跃零类型。按 KERNELPRICE §5，只在改动前用该处列明的两族 $(Dd,u,u)$、$(1,1,1)$ 假设。改后 $h=g=D$，所以 $K=1$ 是唯一可能；[REPEATED (277)](REPEATED.md) 有 $D>V^{150},\ j<2V,\ V\ge10^{60}$，故 $D^{1/3}>j^2$。单颗零型代入 (473) 左边已经大于 $D\ge q$。这是对允许新增规则后 (336) 本身的检验，不曾在形式表上使用真底数的 (M2)。保留全体 GRH 域的**完整**函数方程会怎样，本节不作推断。
