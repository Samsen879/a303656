# 桥段的分数次矩与逐共同阶扣除

## 1. 结论（P-GRH-35 · CONDITIONAL）

本篇的唯一额外假设为

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

仍是原 schedule C、任意固定 parity、每个素数任意但全行相同的 target。使用全部先前事件产生的真实历史和 [MOMENTS (8a)](MOMENTS.md) 的 $\mathcal N$。令 $X=2^j,\ X<p\le 2X$，$V=\log X$，$A\le B$ 为两个半指数，$C=(A,B)$。任取一行，**同时取 $J\le j<2048$ 的全部窗口**中表列目标的所有合格惰性标签，任意有限子集的 $\mathcal N$ 均严格小于最后一列乘 $10^{-6}$。两表可各取一行后相加。

| $z_p=0,\ C\le X^{.18}$，$J$ | $y$ | $m_0$ | 范数上界单位 $10^{-6}$ |
|---:|---:|---:|---:|
|480|13|48|146893|
|512|13|40|110493|
|550|14|48|79480|
|580|15|48|61834|
|600|15|48|53758|
|640|16|48|39084|
|680|17|48|28722|
|720|18|48|21351|
|760|19|48|16079|
|800|19|48|12054|
|900|21|48|5690|
|960|23|56|3684|

| $z_p\ne0,\ AB\le\sqrt M/20$，$J$ | $y$ | $m_0$ | 范数上界单位 $10^{-6}$ |
|---:|---:|---:|---:|
|256|7|32|71725|
|280|8|32|44955|
|300|8|32|29623|
|320|9|32|20687|
|360|10|32|9976|
|400|11|32|4991|
|460|12|32|1778|
|520|13|32|665|
|600|15|32|187|

加上 [P-GRH-19 (74)](EARLY.md) 在 $j\ge2048$ 的一整份 $69\cdot10^{-6}$，各部分的上限均可延至无穷。其条件为零目标 $C\le X^{.20}$，或非零目标 $A\le X^{.122}$ 或 $(A\le X^{.27},B\le X^{.41})$。这里 $AB\le\sqrt M/20$ 保证 $A\le X^{.25}$ 且在 $A>X^{.122}$ 时 $B<X^{.378}$。P-GRH-19 调用的零点假设仍为上述两族，具体 $(m,u,v)$ 在其 (75)–(84) 各项列出。特别地，
$$
 \boxed{\quad
 \begin{array}{ll}
 j\ge640,\ z_p=0:\quad C\le X^{.18},\\
 j\ge600,\ z_p\ne0:\quad AB\le\sqrt M/20
 \end{array}
 \quad\Longrightarrow\quad \mathcal N<.039340 .
 \quad}                                                          \tag{135}
$$
即对这两种标签的**并**。当然也可把更大窗口交给 (74) 所列更宽条件，总量不变。未处理小 $j$、大 $C$ 零端和其余非零端。

## 2. 小 $C$ 一次按共同阶求和

以下逐表处理，$i=0,1$ 分别代表零目标和非零目标。置
$$
 \beta_0=.18,\quad\beta_1=.25,\quad z_0^*=1,\quad z_1^*=.571,
 \qquad H_*=2048,\qquad Y_j=2^{y+(j-J)/m_0}.
$$
所选标签有 $C\le X^{\beta_i}$，因为 $C^2\le AB$。在 (8a) 的第一矩中单颗可付
$$
    \frac{\kappa_q I(r)}M\, z_i^* C^{1-i}.                       \tag{136}
$$
零端用 P26 (L1)，非零端用 [PROJECT §1](PROJECT.md) 的 $Z\le .571$。在共同阶核中单颗可付 $C^{-i/2}$ 份，非零端是 (129) 最后一行，仍先付 D-CRIT (4) 的 inflation 才使用 Haar。

先取 $C\le Y_j$ 部分。令 $l_0=J-1-y$，$\ell=\log_2 D$，有 $D=M/C\ge X/(2Y_j)$，故
$$
 \ell\ge l_0,\qquad
 (j-J)/m_0\le h(\ell)=\min\{(H_*-J)/m_0,(\ell-l_0)/(m_0-1)\}.
$$
固定 $D$ 后，每个奇 $C$ 只给一颗 $p=2CD+1$，即使合并不同窗也是如此。到实数 $Y\ge1$ 的奇数个数至多 $(Y+1)/2$，倒数平方根和至多 $\sqrt Y$，后式由首项加步长 2 积分。令 $K_0=(2^y+1)/2,\ K_1=2^{y/2}$，共同阶质量至多 $K_i 2^{(1-i/2)h(\ell)}$。这条曲线的对数凹，故按 [CAPACITY §1.1](CAPACITY.md) 对几何平均的逐对证明，该部分平方范数至多
$$
       A_* = K_i^2\sum_{l=l_0}^{2047}(f_l-f_{l-1}) B_l,
        \qquad f_{l_0-1}=0,\quad f_l\ge2^{(2-i)h(l+1)} .           \tag{137}
$$
$B_l$ 用 2049 行表 (125)，$f_l$ 为同一递增阶梯，以 CAPACITY §1.3 的二进有理上界计算。没有未计的大共同阶，因为 $\ell\le j\le2047$。表中大 top 的解析续算 (121) 只调用 $\zeta_{\mathbb Q}$ 的 RH。

## 3. 中等 $C$ 的第一矩

下文阈值及几何和统一写成
$$
 r_\eta(V)=\frac{(1/2-\eta)V-\log(60 V)}{3-\eta},\qquad
 R_\eta(V)=e^{r_\eta(V)},\quad v=\lfloor J\log2\rfloor,\quad
 b_\eta=\frac{1/2-\eta-1/v}{3-\eta},\quad
 G(x)=\frac1{1-2^{-x}} .
$$
取 $d\ge1$ 奇数，固定奇正整数 $C$。设 $C^3d\le\sqrt X/(60V)$。由 P-GRH-03 (3) 的第二个主项，每窗内**真实共同半指数恰为 $C$** 且 $d\mid D$ 的数目至多
$$
                 \frac{.645 X}{V C^2\varphi(C)\varphi(d)}.        \tag{138}
$$
此处只用 $(Cd,C,C)$ 在开头两族的 Dedekind zeta 的 GRH。确实 $Cd\mid M$，两阶的半指数都被 $C$ 整除。相应的域次数 $d_0=C^2\varphi(Cd)\le C^3 d$，$\log(4d_0 c)\le\log(60 d_0)\le V/2$，$c\le15$ 为 (3) 的判别式因子。三项折合至多 $.59+1/(2X)+6.4/120<.645$，再用 $\varphi(Cd)\ge\varphi(C)\varphi(d)$。$C\le R_\eta(V)$ 时，所有 $d\le(X/C)^\eta$ 均满足次数要求。

计 $Y_j<C\le R_{.24}(V)$。此时 $V\ge v\ge177,\ \log(X/C)\ge(1-.26/2.76)v>160$。由 [DISCOUNT (131)](DISCOUNT.md) 对 $D\le X/C$ 展开 $I(D)$。这一步调用 $\zeta_{\mathbb Q}$ 的 RH。取表中满足 $C\le R_\eta(V)$ 的最大 $\eta$，(138) 给 $I(D)$ 总和上界为 (138) 的 $d=1$ 式乘 $S_\eta V$。另有
$$
 2\kappa_q I(r)\le I(D)+U,\qquad U=(4/3)^{10}.
$$
$q>31$ 时不用 $U$，否则 $\kappa_q I(r)=I(D)\le U$。代回 (136)，$M\ge X/2$，固定 $C$ 的第一矩至多
$$
       .645 z_i^*(S_\eta+U/V)\,\frac1{C^{1+i}\varphi(C)} .
$$

### 3.1 按实际适用档的增量求和

记 $t=1+i,\ \chi_0=.74,\chi_1=.40$。有
$$
   \sum_{C>Y}\frac1{C^t\varphi(C)}\le \frac{\chi_i}{Y^t}
                    \quad(Y\ge128),                              \tag{139}
$$
总是限奇数。写 $J_1(C)=C/\varphi(C)$，按 [EARLY (76)](EARLY.md) 的约数展开。对 $s>0$，
$$
  s^t\!\sum_{a>s,\ a\ {\rm odd}}a^{-1-t}
       \le\min(4/3,1/(2t)+1/s) .
$$
第二项用首项和积分。第一项在 $t=2$ 不超过 $t=1$ 的值，后者见 EARLY §3.1。对 $J_1(C)$ 的约数先取 $\le Y$，再用 (76) 付其余，(139) 左乘 $Y^t$ 得到的上界为
$$
     \frac{1.36}{2t}+\frac{1.36(1+\tfrac12\log Y)+8/3}{Y}
     <\chi_i.
$$
此处用了 $\sum_s\mu^2(s)/(s\varphi(s))\le e/2<1.36$。

将 (131) 各行按 $\eta$ 从大到小排为 $\eta_1,\ldots,\eta_{12}$，令 $S_a=S_{\eta_a}$，$U_0=2^{-yt}G(t/m_0)$，
$$
 U_a=\min\{U_0,\exp(-t r_{\eta_a}(v))G(t b_{\eta_a})\}.
$$
因 $r_\eta$ 对 $\eta$ 递减、对 $V$ 的导数至少 $b_\eta>0$，中等 $C$ 部分的第一矩合计至多
$$
  B_* = .645 z_i^*\chi_i\left[(S_1+U/v)U_0+
          \sum_{a=2}^{12}(S_a-S_{a-1})U_{a-1}\right].             \tag{140}
$$
这里只对超过上一档阈值的 $C$ 支付下一档的增量，已用 (139) 于 $\max(Y_j,R_\eta(V))$ 并放宽几何和的窗数。各权都是非负的。

## 4. 较大 $C$ 先付分数次矩

始终以真实共同半指数等于 $C$ 的素数为集合，均限制在本窗内。令 $N_C(\theta)=\sum I(D)^\theta$。对 $C\le R_{.18}(V)$，有
$$
 N_C(1/4)\le
     \frac{X}{V C^2\varphi(C)}\cdot .645\cdot9
                        (.437\cdot .18 V)^{1/4}.                  \tag{141}
$$
写 $g(d)=\prod_{\ell\mid d}(I(\ell)^{1/4}-1)$（只计奇平方自由数）。按 $g(d)/I(D)^{1/4}$ 在 $\operatorname{rad}(D)$ 的约数上取分布。每颗素因子的入选率 $1-I(\ell)^{-1/4}<.16$。因此 $\mathbb E\log d\le.16\log(X/C)$，Markov 说明至少 $1/9$ 的质量在 $d\le Y=(X/C)^{.18}$。此外
$$
 \sum_{d\le Y}\frac{g(d)}{\varphi(d)}
 \le\prod_{3\le\ell\le Y}
 \left(1+\frac{I(\ell)-1}{\ell-1}\right)^{1/4}
 \le(.437\log Y)^{1/4}.
$$
第一步对概率 $1/(\ell-1)$ 用四次根凹性，第二步用 (132)，$Y\ge e^4$。代 (138) 即 (141)。只用 $(1,1,1)$ 的 $\zeta_{\mathbb Q}$ 及这些 $(Cd,C,C)$ 的两族 GRH。

对所有 $C\le X^{\beta_i}$ 还有
$$
       N_C(0)\le .726 X/(V C^2\varphi(C))+4\sqrt X .              \tag{142}
$$
在 (3) 取 $(C,C,C)$ 的两族 Dedekind zeta GRH。$\log(60 C^3)\le\log60+.75 V$，$V\ge177$，用第一个主项及 $4.5(.75+\log60/177)<4$。

### 4.1 另一端的整次矩

按 $i=0,1$ 分别取
$$
       (R,\sigma,a)=(5,.065,36),\qquad (2,.015,7.9).
$$
因给定 $C$ 后各个 $D$ 互异，
$$
    N_C(R)\le\sum_{\substack{n\le X/C\\ n\ {\rm odd}}}I(n)^R
                \le e^a(X/C)^{1+\sigma}.                         \tag{143}
$$
证明为展开 $I(n)^R=\sum_{d\mid n}\mu^2(d)\prod_{\ell\mid d}(I(\ell)^R-1)$ 并把 $d$ 的倍数个数放到 $X/(Cd)$，再把 $1/d$ 放到 $(X/C)^\sigma/d^{1+\sigma}$。对应的 Euler 积，令 $b=2^R-1,\ x_\ell=\ell^{-1-\sigma}$，取 $\ell\le1000$ 精算，其余用 $1+b x\le(1-x)^{-b}$，得对数上界
$$
   b\log(1+1/(2\sigma))+
    \sum_{3\le\ell\le1000}
       \left[b\log(1-x_\ell)+\log(1+(I(\ell)^R-1)x_\ell)\right].
$$
这里用奇整数 Dirichlet 和 $\sum_{n\ {\rm odd}} n^{-1-\sigma}\le1+1/(2\sigma)$。数值上界分别为 $35.913869,7.884468$。

### 4.2 两次插值和余项

给参数行 $(\eta,\theta,L(V))$ 取以下两种。
$$
 (.24,1/4,.645\cdot9(.437\cdot.18V)^{1/4}),\qquad
 (.18,0,.726).
$$
第一行用于 $R_{.24}(V)<C\le R_{.18}(V)$，第二行用于 $R_{.18}(V)<C\le X^{\beta_i}$。定义
$$
   w=\frac{1-\theta}{R-\theta},\qquad
   \alpha=1+i-(2-\sigma)w,\qquad
   \lambda=\alpha b_\eta-\sigma w .
$$
两行均有 $\alpha,\lambda>0$。Hölder 给 $N_C(1)\le N_C(R)^w N_C(\theta)^{1-w}$。对第二行将 (142) 的两项分别取 $1-w$ 次方相加。先不计 $4\sqrt X$ 的贡献，各行按 (136) 用 $\kappa_q I(r)\le I(D)$，且 $M\ge X/2$，得单窗上界
$$
  2 z_i^* e^{w(a+\sigma V)}
    (L(V)/V)^{1-w}
                \sum_{C>R_\eta(V)}\frac{J_1(C)^{1-w}}{C^{1+\alpha}} .
$$
$J_1(C)^{1-w}\le J_1(C)$，按 (139) 的首次展开，从 $s>0$ 起的奇数和 $s^\alpha\sum_{a'>s}(a')^{-1-\alpha}$ 至多 $1+1/(2\alpha)$。因此两行合计各有上界
$$
   H(\eta,\theta)=2 z_i^*\cdot1.36(1+1/(2\alpha))
    \exp\{w(a+\sigma v)-\alpha r_\eta(v)\}
         (L(v)/v)^{1-w}G(\lambda).                               \tag{144}
$$
这里 $L(V)/V$ 递减，且几何比来自 $r'_\eta\ge b_\eta$。故不必把每个 $C$ 的费用都按最大的 $C$ 计算。

余下 $4\sqrt X$ 项令
$$
 w_0=1/R,\quad d=2-i-(1+\sigma)w_0,\quad
 \nu=(1-w_0)/2-\sigma w_0-d\beta_i .
$$
两项 $d,\nu$ 都正。对 $d\ge1$ 直接用 $\sum_{C\le y}C^{d-1}\le y^d$；$d<1$ 时保持奇数限制，首项与积分给 $\max(1,1/(2d))y^d$。于是误差合计至多
$$
  H_*' = 2 z_i^* \max(1,1/(2d))\,4^{1-w_0}
                     \exp(a w_0-\nu v) G(\nu).                   \tag{145}
$$

## 5. 结账与核对

小 $C$ 的 (137) 已按平方范数相加。其它各项按同一历史用 (8a) 的真实并集第一矩，所以可先加完再一次开方。两部分三角不等式给
$$
 \mathcal N\le\sqrt{A_*}+
             \sqrt{B_*+H(.24,1/4)+H(.18,0)+H_*'} .               \tag{146}
$$
此式是 §1 各行的上界。取并时可把交叠标签只归入某一类。证明没有对 (9) 原核作 Cauchy 假设。

先按 [CAPACITY §1.3](CAPACITY.md) 备好收据，再运行 `python3 -I -B -S code/bandprice.py`。(137) 用有理二进上整，(143) 的素数幂夹在相邻的 $10^{-14}$ 网格上，其余对数、指数按前述有理级数定向取整。程序最后按有理数比较 21 行。取 $J=640$ 的零目标时 (146) 两部分中的五个数单独开平方，依次小于 $.010117,.028954,.000804,.000352,.000222$，按 (146) 合计小于 $.039084$。此外在 $11\le p\le2^{17}$ 的全部惰性素数中，对 6093 个不同的 $D$ 核 (141) 的截断质量，对 53 个窗和 $C$ 组合的真实标签分别核两种 Hölder。
