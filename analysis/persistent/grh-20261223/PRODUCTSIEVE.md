# 乘积中交换筛选变量后，哪些 GRH 计数仍然不足

## 1. 命题和参数（P-GRH-123 续 · CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

本篇只就 [PRIMEINDEX](PRIMEINDEX.md) 所列**估计**能推出什么给出边界。§§2–3 先在真实惰性素数上证明一个关于 $M=(p-1)/2$ 的计数。§4 只变更局部表，仍保留真实素数、$M$、两底数的二次符号及所列分裂不等式。没有把局部表解释为固定的两个整数，没有证明关于 GRH 的逻辑独立性。

任取整数 $k\ge18$。本篇的 $k$ 只控制精度。令
$$
 \begin{gathered}
   \epsilon=2^{-k},\quad \eta=\epsilon/10^4,\quad u=1+\eta,\quad
   \alpha=\epsilon/200,\qquad
   J_k=2^{2^{4k}},\quad j\ge J_k\ \text{为整数},\
   X=2^j,\quad V=\log X,\\
   \gamma=\tfrac12 e^{-1/4},\qquad c_*=(1/2+\gamma)/3,\quad
   c=c_*+\epsilon,\quad d_*=1/2-c-\epsilon/16,\quad
   \lambda=\gamma+\epsilon,\quad
   L=X^c,\quad Z=X^{d_*},\quad H=X^\lambda .
 \end{gathered}                                                    \tag{1093}
$$
有 $\gamma\in(.38940039,.38940040)$，$c\in(.29646,.29648)$，$d_*>.2035$，$3c-1/2-\lambda=2\epsilon$。

**真实位置。** 每个这样的窗有至少 $X/j^4$ 颗不同的惰性素数 $X<p\le2X$，对每颗能选两素数 $\ell,d$ 满足
$$
 \begin{gathered}
 L<\ell\le uL,\quad Z<d\le uZ,\qquad
 3\ell d\mid M,\quad \ell^2\nmid M,\quad d^2\nmid M,\\
 D=M/\ell,\qquad q=P^+(D)>Z,\quad Q_D=q^{v_q(D)}\le H .
 \end{gathered}                                                     \tag{1094}
$$
这里 $D$ 是商，未要求真实两阶都为 $D$。实际上 $Q_D=q$，因 $2d_*>.407>\lambda$。

**局部表。** 可以在所有窗同时取 [PRIMEINDEX §1](PRIMEINDEX.md) 的两坐标局部替换。该节第 1 条不变，起点换成 $J_k$。第 2 条加强为每颗和每个实数 $G\ge2$ 满足
$$
 \begin{split}
   &\min(\widetilde h,\widetilde g)>p^{\,1-c_*-2\epsilon},\\
   &\#\{X<p\le2X:\max(M/\widetilde h,M/\widetilde g)\ge G\}
              \le 16X/G+2X^{.797}.
 \end{split}                                                       \tag{1095}
$$
第 3 条面板 $E$ 上改用 (1094)，$\widetilde h=\widetilde g=D,\ \widetilde C=\ell$。在原 schedule C、原次序、parity 10、目标全为 0 的面板上，
$$
 \mathcal N(E)^2>X^{1.9\epsilon}.
 \qquad
 j\ge J_k+1,\ n\ge j+1\Longrightarrow
 \text{原第 4 条的 (336) 左端}>X^{.9\epsilon}.                       \tag{1096}
$$
后一句指 PRIMEINDEX §8 列举的删除加上 TOPPOWER (527)–(528)，及任意合法份额。以 $k=20$ 为例，(1095) 的两轴幂次都超过 $.70353$，(1094) 的 top 幂不超过 $X^{.389402}$。这说明逐颗的大阶下限与 near-full order 例外数估计即使达到这里的强度，仍不能只凭这些信息付掉同阶零线的费用。

本篇的初等余量均可用
$$
 .69j<V<.70j,\quad \log V\ge .68\cdot2^{4k},\quad
 \eta^{-1}< j,\quad j^{1000}\le X^{\eta^2/1000},\quad
 \max_{1\le a\le X}\tau(a)\le X^{\epsilon/100}.                    \tag{1097}
$$
在 $j=J_k$ 用 $\lg j=2^{4k}$ 和 $200\cdot2^k+10k+100<2^{4k-1}$ 即得各比较，其后用 $\lg(j+1)/j$ 递减。最后一项用 (514) 的分解，取 $\delta=\epsilon/100$，小素数贡献的二进对数至多 $2^{2/\delta}\lg(j+1)\le\delta j/2$。

## 2. 筛中所用的非主字符

只需第一族 $(b,1,1)$，$1\le b\le X$ 为奇数或奇数的两倍。对任意非主 Dirichlet 字符 $\chi\bmod b$ 和实区间 $I\subset[1,Y],\ 1\le Y\le X$，有
$$
  \max\left\{\left|\sum_{n\in I}\chi(n)\right|,
        \left|\sum_{p\in I,\ p\ {\rm prime}}\chi(p)\right|\right\}
      \le\sqrt Y\,X^{4\alpha}.                                    \tag{1098}
$$
这里不使用外部未核实的 Lindelöf 或 Brun 常数。基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 [SMOOTH §1.1](../n-tail-20261213/SMOOTH.md) 和 [HIGH §2.1](../n-tail-20261213/HIGH.md) 给出相近的圆盘法，未覆盖此处的参数，下面写出所需推导。

对 $p\nmid b$，在 $\mathbb Q(\zeta_b)$ 的剩余次数为 $f=\operatorname{ord}_b(p)$，可由模 $p$ 的本原根在 Frobenius 下的轨道得到（幂基判别式不含该 $p$）。在所有字符上 $\chi(p)$ 遍历 $f$ 次根各 $\varphi(b)/f$ 次。故 $\prod_{\chi\bmod b}L(s,\chi)$ 等于该域 zeta 删去 $p\mid b$ 处的有限 Euler 因子。非主项由部分和 $\le b$ 在 $\sigma=\Re s>0$ 全纯且 $|L(s,\chi)|\le b|s|/\sigma$。主项由有理 zeta 给出唯一一阶极点。因 $\zeta_{\mathbb Q(\zeta_b)}$ 在 1 有一阶极点且在 $\Re s=1$ 其余处无零点（[SPLIT §3](SPLIT.md) 的极点和余弦乘积论证，$b$ 偶时用模 $b/2$ 的同一域），$p\mid b$ 的有限因子在 $\sigma>0$ 无零极点，再用开头**第一族 $(b,1,1)$** 的 GRH，知每个非主项在 $\sigma>1/2$ 无零点。无需排除非本原字符。

取由 Euler 级数延拓的 $F=\log L(s,\chi)$，中心 $s_0=2+it,\ |t|\le X^6$，半径 $R=3/2-\alpha/8$。$|F(s_0)|\le\log\zeta(2)<1$，$\Re F\le 10V$。在圆周上取 $10V-\Re F$ 的 Fourier 系数，其绝对值至多均值，故 $F$ 的第 $n\ge1$ 个 Taylor 系数至多 $2(10V+1)R^{-n}$。令 $r_2=3/2-\alpha/2,\ r=3/2-\alpha$。求和得到在 $r_2$ 内 $|F|\le200 V/\alpha$，在 $r$ 内 $|F'|\le1000 V/\alpha^2$。在半径 $1/2$ 有 $|F|\le\log\zeta(3/2)<2$。在两圆间对 $\log|F|$ 减去关于 $\log|s-s_0|$ 的线性插值取最大值（零点处趋于负无穷），内圆权重 $\log(r_2/r)/\log(2r_2)\ge\alpha/4$。所以半径 $r$ 内
$$
       |F|\le 2(200 V/\alpha)^{1-\alpha/4}\le\alpha V .
$$
最后一步由 $(\alpha/4)\log V\ge\log(400/\alpha^2)$，代 (1097) 即可。于是 $1/2+\alpha\le\sigma\le2,\ |t|\le X^6$ 同时有 $|L|,\ |L'/L|\le X^\alpha$。

取 $1\le y_0\le Y,\ y=\lfloor y_0\rfloor+1/2,\ T=X^6$。对 $L,-L'/L$ 分别乘 $y^s/s$ 沿 $2-iT$ 至 $2+iT$ 积分除以 $2\pi i$，与 $\chi(n),\ \Lambda(n)\chi(n)$ 的前缀之差绝对值各 $\le 200X^3/T$。具体地，单项 $w=y/n\ne1$ 的全直线积分为 $\mathbf1_{w>1}$（用左或右半圆闭合，弧上的指数积分由 $\sin v\ge 2v/\pi,\ 0\le v\le\pi/2$ 趋零），两尾分部积分误差 $\le 2w^2/(T|\log w|)$，而 $|\log w|\ge1/(5X)$、$\sum(1+\log n)/n^2<4$。移线到 $1/2+\alpha$，水平边合计 $\le 10X^{2+\alpha}/T$，竖边 $\le 40V\sqrt Y X^{2\alpha}$。故两前缀均 $\le\sqrt Y X^{3\alpha}$。高次幂的权至多 $\sqrt Y\log Y$，每个底数至多 $\log Y$。余下用 $1/\log t$ 分部求和后两端作差，借 (1097) 得 (1098)。

## 3. 交换大素因子与待筛素数

写 $L_\#,Z_\#$ 为 (1094) 两个区间的素数数目，$N_0=X L_\# Z_\#/(4V LZ)$。由开头第一族 $(1,1,1)$ 的 RH 用 [DYADIC (121)](DYADIC.md)，端点误差合计 $\le2L^{3/4}$，素数幂损失 $\le\sqrt{uL}\log(uL)$，故 $L_\#\ge\eta L/(2V)$，$Z_\#$ 同理。因此 $N_0\ge\eta^2 X/(16 V^3)$。

### 3.1 总数和两个短余项

对每对 $\ell,d$ 取 $m=3\ell d\le4X^{1/2-\epsilon/16}$。用开头**两族 $(m,1,1)$** 的 GRH，在 [SUBFIELD (492)](SUBFIELD.md) 取 $t=1,W=0$。符合 $m\mid M$ 的惰性素数至少有
$$
 \frac{X/(2\varphi(m))-40\sqrt X V^2}{V+\log2}
          \ge (1-4\eta)\frac{X}{4V LZ}.
$$
这里 $\varphi(m)\le2u^2 LZ$，代 (1097) 吸收误差。累加得至少 $(1-4\eta)N_0$ 个三元组。扣去 $\ell^2$ 或 $d^2$ 整除 $M$ 的三元组，另扣 $Q_D>H$ 且 $v_q(D)\ge2$ 的三元组。后者在前两种扣除后必有 $q>d$，$q^{v_q(D)}\mid M/m$。同 [PRIMEINDEX §2.2](PRIMEINDEX.md)，两笔对每对 $\ell,d$ 合计
$$
       \le\frac X m\big(1/\ell+1/d+2j/\sqrt H\big)
         <\eta\frac{X}{4V LZ}.
$$

若还坏，则有素数 $s>H$ 满足
$$
     p=6\ell d s v+1,\qquad v\ {\rm odd},\quad
         1\le v\le X/(3LZH).                                      \tag{1099}
$$
只需上界这类表示的个数。对于 $v\le X^{\eta^2}$ 用 (515) 取 $b=6\ell d v,\ Y=X/b$，有 $Y\le s<2Y$，$\log Y>.389 V$，$b/\varphi(b)\le4v/\varphi(v)$。而
$$
  \sum_{v\le U}\frac1{\varphi(v)}
   \le (1+\log U)\prod_{t\ {\rm prime}}\left(1+\frac1{t(t-1)}\right)
   \le 3(1+\log U).
$$
首步展开 $v/\varphi(v)$ 后按平方自由约数求和，末步用 $\sum_{t\ge2}1/(t(t-1))=1$。这一段数除以 $N_0$ 至多
$8.05\cdot4\cdot4\cdot3(\eta^2+1/V)/(6\cdot.389^2)<\eta$。

### 3.2 长余项中的字符误差

把余下的 $v$ 分到 $S<v\le uS$，其中 $S=X^{\eta^2}u^i,\ i=0,1,\ldots,\ S\le X/(3LZH)$，至多 $2V/\eta$ 个区间。写 $R=X/(6LZS)$，于是 $R\ge H/2$。对每个 $S$ **放宽**为长方体：
$$
    L<\ell\le uL,\qquad Z<d\le uZ,\qquad R/u^3<s\le2R,
    \qquad S<v\le uS .
$$
前三坐标为素数，最后一坐标为奇整数。因 $p-1>X$（$X+1$ 不惰性），这覆盖 (1099)。保留 $s$ 范围内所有素数，其数为 $R_\#$。用第一族 $(1,1,1)$ 的 (121) 上界，
$$
          R_\#\le (1+10\eta)\frac R{\log R-3\log u}.
$$
定义 $A_S=L_\# Z_\# R_\#\,\eta S/2$。令 $z=X^{1/4-\epsilon/8}$，对每个平方自由 $t\le z^2,\ (t,6)=1$，以 $N_S(t)$ 数盒内 $t\mid6\ell d s v+1$ 的四元组。有
$$
 \left|N_S(t)-\frac{A_S}t\right|
   \le 10^4\left(X^{1/2+16\alpha}
       +X^{1-\eta^2}\frac{\tau(t)^2}{t}\right).                   \tag{1100}
$$

证明如下。对 $t>1$ 用 $\ell d s v\equiv-6^{-1}\bmod t$ 的字符正交。每个非主项用 (1098) 四次，$v$ 坐标取模 $2t$ 的诱导非主字符，模数都小于 $X$。总和除以 $\varphi(t)$ 后小于 $\sqrt{2u^3 LZRS}X^{16\alpha}\le X^{1/2+16\alpha}$。主项中每个素数坐标因与 $t$ 不互素至多损失 $j$ 个数。$v$ 坐标用 Möbius 展开，与 $t$ 互素的奇数数目与 $\eta S\varphi(t)/(2t)$ 相差至多 $2\tau(t)$。先对这一误差用 $L_\# Z_\# R_\#\le 2u^2 LZR$ 和 $t/\varphi(t)\le\tau(t)$，再对三个素数坐标的误差用 $\min(L,Z,R)>X^{.2}$，总计至多
$$
      8X^{1-\eta^2}\tau(t)^2/t+12jX^{.8}/t .
$$
$t=1$ 只用奇数计数的取整误差，亦够。这里若直接在 $\ell,d$ 固定后按 $v$ 筛两素数，会失去长区间的四个字符和，不能得到下节的常数。

### 3.3 单式平方筛与常数

取 [PRIMEINDEX §2.1](PRIMEINDEX.md) 的平方权，支撑改成 $\mathcal D=\{a\le z:\mu^2(a)=1,\ (a,6)=1\}$，局部改成 $g(t)=1/t,\ h(t)=1/\varphi(t)$。该证明只需支撑对取因子封闭，及在证明 $|\lambda_a|\le1$ 时保留所有允许的 $be$（$b\mid a,\ (e,a)=1,\ e\in\mathcal D,\ e\le z/a$），这里两者都满足。故 $\lambda_1=1,\ |\lambda_a|\le1$，
$$
  \sum_{a,b\in\mathcal D}\frac{\lambda_a\lambda_b}{[a,b]}
     =1/G,\qquad
  G=\sum_{a\in\mathcal D}\frac1{\varphi(a)}
   \ge\sum_{\substack{n\le z\\(n,6)=1}}\frac1n\ge\frac{\log z}3.
$$
第一不等式按 $\operatorname{rad}(n)$ 分组并放开指数，第二个先后删去 2 和 3 的倍数。对大于 $z$ 的素数 $6\ell d s v+1$ 筛平方为 1，故所需盒内个数不超过 $\sum_{a,b}\lambda_a\lambda_b N_S([a,b])$。由 (1100) 这个上界至多
$$
   \frac{3 A_S}{\log z}
    +10^4\left(X^{1-\epsilon/4+16\alpha}+
                         X^{1-\eta^2}(1+V)^{16}\right).             \tag{1101}
$$
此处 $[a,b]=t$ 的对数至多 $\tau(t)^2$，且
$\sum_{t\le X}\tau(t)^4/t\le(1+V)^{16}$。后一不等式由 $\tau^4\le 1^{*16}$ 逐素数验证：四个 $[0,\nu]$ 中的指数，以第 $1,\ldots,\nu$ 层哪些坐标达到该层为标记。16 种标记的频数之和为 $\nu$，可还原四指数。故 (1101) 的误差乘以 $2V/\eta$ 仍小于 $\eta N_0$，由 (1097)。

把各盒的第一项相加除以 $N_0$，利用 $6LZRS=X$ 得
$$
 \begin{split}
 \frac1{N_0}\sum_S\frac{3 A_S}{\log z}
 &\le \frac{1+10\eta}{1/4-\epsilon/8}
             \sum_S\frac{\eta}{\log R-3\log u}\\
 &\le \frac{(1+10\eta)(1+\eta)}{1/4-\epsilon/8}
       \log\frac{1/2+\epsilon/16}{\lambda-\eta}
  \le 1-8\epsilon .                                                \tag{1102}
 \end{split}
$$
第二步是以 $\log S$ 为变量的递增函数左和，$\eta/\log u\le1+\eta$。积分至末个 $S$ 的 $u$ 倍，分母从至多 $(1/2+\epsilon/16)V$ 降至至少 $\lambda V-\log2-4\log u\ge(\lambda-\eta)V$。最后一步写成
$$
 \frac14+\log(1+\epsilon/8)-
           \log(1+(\epsilon-\eta)/\gamma)\le\frac14-2.43\epsilon,
$$
用 $\log(1+x)\ge x-x^2/2$ 和 (1093) 后的范围。这里 $1/4$ 来自筛平方开方的高度。保留 $v$ 为奇数是得到 (1102) 系数所需的另一个因子。

合计余下至少 $(8\epsilon-7\eta)N_0>\epsilon N_0$ 个三元组。每个 $p$ 至多 3 种 $\ell$、4 种 $d$（$L^4>X,\ Z^5>X$），故留下的不同 $p$ 多于 $X/j^4$。这证明 (1094)。

## 4. 改进的局部表

在 [PRIMEINDEX §§2.3–8](PRIMEINDEX.md) 的证明中改用 (1094)。以下逐项核对需要改变的比较。所有 $(m,1,1)$ 分裂输入仍指开头两族的真实域，改表后只使用已保留的数值估计。

1. 由 (1094) 的末次选对，$Y_0=X/L,\ Y_0/4<D<Y_0,\ 3\mid D$。每个 $D$ 至多 $2L$ 颗，每个 $(D,\ell)$ 至多一颗。按原 §2.3 删除少于 $L/j^5$ 个位置的 $D$，再作 (517) 的着色，仍有至少 $Y_0/j^6$ 种 $D$。所需颜色不超过 4 个，因 $Z^5>X$。$3\mid M$ 确保 3 非平方，故 parity 10 的零型仍在。
2. (518) 取 $T_0=X^{1/4},\ T_1=X^{c+\epsilon/2},\ \delta=\epsilon/100$。每个低位概率的相对改变量至多 $2V X^{1/4+2\delta}/T_1<.1$。由 (1097)，(520) 的 $B_1\le X^{.001}$，整组取整的 $B_2\le X^{.297}$。(522) 第一项至多 $4X^{.454}$，第二项至多 $X^{.298}$，第三项仍是 $X^{.495}$。最后仅改动 $\ell\mid m$ 的位置，每行至多涉及 3 个这样的素数，人数上界见下一步。故 (522) 的 $\sqrt X/j^3$ 不变。子区间、对数权和三角权均按原 §6.1 比较，用 $W=0$ 的 (255)、(492)、(201) 第一行，即开头两族 $(m,1,1)$ 的 GRH，其余子群行用同一取整和反演。$uL<T_1$，$X/(2T_1)>(2X)^{1-c_*-2\epsilon}$；两轴例外数的取整项加上 $2L\sqrt X/j^4$ 至多 $2X^{.797}$。得 (1095)。
3. 仍取 $R_D=\min(L,Q_D),\ n_D=\lfloor R_D/j^{16}\rfloor,\ \pi_D=\min(1,L^2/(\sqrt X R_D))$。每个 $D$ 上 (520) 供给足够位置，$\varphi(Q_D)\ge Q_D/2\ge n_D$。每个 $\ell$ 仍至多 $\sqrt X/j^4$ 个入选，证明同 (521) 的第一项。若 $Q_D\le L$，$\pi_D R_D^2/Q_D=\min(Q_D,L^2/\sqrt X)>X^{.092}$；否则该式为 $L^3/(\sqrt X Q_D)\ge X^{2\epsilon}$。故可同时取到
$$
        S=\sum_{D\ \mathrm{激活}}\frac{n_D^2}{Q_D D}
                  \ge\frac{X^{2\epsilon}}{8j^{38}} .               \tag{1103}
$$
这用原 (521) 中独立激活后的期望和每个 $\ell$ 同时合格的补集概率 $<X^{-5}$。同一 $D$ 仍取低位同向、最高位不同向。$\ell\nmid D,\ D>X^{.70352}/4$，故原 §5 中 $6 X^{.66}\tau(D)/\varphi(D)<.01$，可同时使关系长度 $R_p>X^{.33}$ 的入选权 $\ge .99 S$。
4. (517) 保证所有用到的低位在该面板上联合 Haar。不同激活阶同一轮的交照 (524) 计，因 $r\le X$ 可用 (1097)。在真实公用历史上对并集比例用原 §7 的 Cauchy 得
$$
          \sum_q\kappa_q\mathbf E_{q^-}\alpha_q^2
           \ge\frac S{8j^2 X^\delta}
           \ge\frac{X^{2\epsilon-\delta}}{64j^{40}}
           >X^{1.9\epsilon}.
$$
是同一张局部表内的有限面板，无须同时揭示其它窗。

### 4.1 (336) 的原比较

只看 $R_p>X^{.33}$ 者。在 PRIMEINDEX §8.1 的记号中 $A=B=C=\ell,\ G=b=1,\ f=D$。$q>Z>X^{.2035}$，$C>X^{.29646}$，故该节列出的直接幂次、固定小 top 及 (306)、(460) 仍不覆盖。用 $R(\ell)=1$ 及 (49)、(285)、(308)，
$$
    W\le 3+C^2/X+6\sqrt X/C\le10X^{1/2-c},\quad
    W^+,\mathcal W\le20X^{1/2-c},\qquad
    C^2/q>X^{1/2-c+2\epsilon}.
$$
(308) 的 $(1,1)$ 项用 $T_{1,1}\le .693j$，其余用 $T_{u,v}\le\sqrt X/15,\ F(\ell)=2\ell$。因 $C$ 和 $C^2/q$ 都超过这三个权，(216)、(286)、(309) 不通过。(487) 亦用 $W_p^*\le 1+\sqrt X/C$。(464)、(473) 仍分别由 $f=D$ 和 $(\lfloor\lg D\rfloor/j)^2>1/4$ 排除。(486)、(488)、(498)–(499) 的 $C$ 因子在 $X^{1/6}$ 内仍只有 1。

对 (207) 用 $z_D\le D/\operatorname{rad}(D)<D/X^{.2035}$、$s=1$，第二、三式不通过；首式按不同 $C$ 和份额收费仍 $\le1/100000$。对 (320) 连同 (451)–(452)、(455)–(456) 以及 (463) 仍有 PRIMEINDEX §8.1 的 $96j$ 和 $20$，因为每个 $(D,C)$ 最多一颗、$C$ 为素数，(3) 的数值上界已由第 2 步保持。这里原文的 $\Pi(C)$ 下界来自真实素数计数，用开头第一族 $(1,1,1)$ 的 RH。没有对修改后的底数调用 GRH。总损失 $<200j$。

在 (389)、(402) 中 $F(D)<X^{.01}$。$Q_D\le L$ 时 $\sqrt q/n_D\le 2j^{16}X^{-.2035/2}$；其余时 $\le 2j^{16}X^{\lambda/2-c}<2j^{16}X^{-.10}$。故两式的抽取合计 $\le .01n_D$，(525) 仍保留 $.9S$ 以上。最后 $r>X^{.3141}/4,\ I(r)\le X^\delta$，(526) 两支逐轮同时保留同向块，仍得 (336) 的左侧大于等于
$$
          \min(2S,\sqrt{.45^2 S/2})>X^{.9\epsilon}
$$
（用 (1097)、(1103)）。得 (1096)。在 [AXISDIV (1068)](AXISDIV.md) 只需把 $\widetilde C>X^{.326}$ 换为 $\widetilde C>X^{.29646}$，仍有 $\widetilde Y=\widetilde C>X^{1/5}$ 且两阶皆为 $D$，所以 (1066) 仍超支。

即使加入 [TOPPOWER (527)–(528)](TOPPOWER.md)，因 $Q_D=q$，仍有 $\widehat Q\le 2q$。(463) 所扣从 20 增到至多 40，(473) 的左侧超过 $2D$，所以总计还在 $200j$ 内。(528) 用该文 §5 的行和，所有行在每个 $D$ 另移出至多 $\sqrt q$ 个零型。上述 $\sqrt q/n_D$ 界即使使用三次，仍连同 $F(D)$ 项合计小于 $.01$。所以 (1096) 也包括这项加强。

至此只能排除以这些估计为全部输入的推导。特别地 (1094) 没有给出任何真实素数的阶上界，(1095)–(1096) 没有声称新表在每颗满足从同一对固定整数得到的全部整除与高度约束。

## 5. 有限检查

在本目录运行

~~~sh
python3 -I -B -S code/productsieve.py | cmp - code/receipts/productsieve.txt
python3 -I -B -S code/primeindex.py | cmp - code/receipts/primeindex.txt
~~~

第一份用有理上下界核 (1093)、(1097) 的参数余量和 (1102) 的常数，在 $k=18,19,20,24,40,80,100,128$ 检查最后的对数表达式。三个小盒共 6080 个四元组，其中 $6\ell d s v+1$ 为素数者 1263 个。对每盒 16 个模数包括 1 和非素数，把字符乘积作为单位根多项式，用整数除法模 cyclotomic 多项式验证 (1100) 的正交展开，共 2253 个字符。另对 21 套筛、1491 个有序项核主项恒等式、权上界、筛平方和及直接计数。

下表只测 (1094)、(1099) 的分解，改用 $X=2^j,\ L=2^{\lfloor3j/10\rfloor},\ Z=2^{\lfloor j/5\rfloor},\ H=2^{\lfloor39j/100\rfloor},\ u=2$。逐对枚举 $M/(3\ell d)$，按 fibrekit 核惰性。先扣 $\ell^2,d^2$，再按 $q$ 分类。对简单大素因子一栏独立改枚举 $v,s$，要求逐窗一致。

|$j$|平方剔除|保留三元组|高幂剔除|简单大素因子剔除|保留的不同 $p$|
|---:|---:|---:|---:|---:|---:|
|18|16|95|1|25|86|
|20|43|483|0|100|376|
|22|139|1450|9|664|1120|
|24|406|4978|40|1904|3936|
|26|463|12986|29|3995|10971|

第二份核 §4 复用的分配、取整、短关系和整轮并集，范围见 PRIMEINDEX §9。小参数测试没有运行 $j\ge J_k$ 的穷举。即使检一窗的全部 $p$ 候选，按每秒 $10^{12}$ 个也至少要 $2^{J_k-2}/10^{12}$ 秒，远超限额。
