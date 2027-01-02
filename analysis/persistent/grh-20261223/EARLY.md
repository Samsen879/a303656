# 较早的二进窗

## 1. 只付一次对数的截断（P-GRH-17 · PROVED）

设 $V=\log X\ge640$，取表中一行。存在仅依赖 $V$ 和该行的非负权 $c(d)$，支撑在 $d\le X^\eta$ 的奇平方自由数上，满足
$$
 \boxed{\quad
 2^{\omega(n)}\le\sum_{d\mid n}c(d)\quad(1\le n\le X,\ n\text{ 奇}),\qquad
 \sum_d\frac{c(d)}{\varphi(d)}\le S_\eta V .
 \quad}                                                        \tag{64}
$$
这比 [MOMENTS (12b)](MOMENTS.md) 适合短的桥段。权也上控 $I(n)$，不依赖半指数的统计假设。

| $\eta$ | $N$ | $\beta$ | $S_\eta$ | $\eta$ | $N$ | $\beta$ | $S_\eta$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| .46 |1|1.3|2| .32|6|1.6|64|
| .44 |2|1.8|3| .30|7|1.7|160|
| .42 |2|1.2|4| .28|9|1.9|460|
| .40 |3|1.5|6| .26|11|2.0|1800|
| .38 |3|1.3|10| .24|13|2.2|9500|
| .36 |4|1.4|16| .22|16|2.4|85000|
| .34 |5|1.5|30| .20|20|2.7|1800000|

### 1.1 剥去少数大的因子，再配对

写 $\delta=1-2\eta$。起初给支撑上的每个 $d$ 权 $2^{N+1}$。将 $\operatorname{rad}(n)$ 的素因子从大到小逐个去掉，余积 $R$ 首次满足 $R\le X^{2\eta}$ 时停下，记共去掉 $k$ 个（可为 0）。若 $k\le N$，$R$ 的约数至少一半 $\le\sqrt R\le X^\eta$，初始权已足够。

若 $k>N$，记 $z_k=X^{\delta/(k-1)}$。去掉前 $k-1$ 个时已去掉的积小于 $X^\delta$，所以第 $k$ 个及以后每个素因子都不超过 $z_k$，而
$$
             2\eta V-\log z_k<\log R\le2\eta V .
$$
由 [EXCESS §3](../n-tail-20261213/EXCESS.md) 所用的 $\theta(t)\le8t/5$，必有 $z_k\ge e^5$，否则
$\log R\le(8/5)e^5<(2/5)\cdot640-5$。
对**所有**满足 $k>N,\ z_k\ge e^5$ 的整数 $k$ 预加下列一份权，故 $c$ 与 $n$ 无关。取
$$
 t_k=\frac{\eta(k-1)}\delta,\quad
 F(t)=t-\tfrac12-\tfrac12\sqrt{2t},\quad \gamma_k=\frac{\beta}{\log z_k},
 \qquad
 c_k(d)=2^{k+1}\exp(-\beta F(t_k))\,d^{\gamma_k}
                    \mathbf1_{P^+(d)\le z_k}.
$$
仍限于 (64) 的支撑，约定 $P^+(1)=1$。只需这个有限和。

在 $R$ 的全体约数上均匀选 $d$，$U=\log d$ 的分布关于 $\mu=(\log R)/2$ 对称，且独立取舍每个素因子给出
$$
  \operatorname{Var}(U)=\tfrac14\sum_{\ell\mid R}\log^2\ell
              \le(2\eta V\log z_k)/4 .
$$
将约数与其互补约数配对，取两者较小者。即使两者相等也有
$$
 \begin{split}
 \mathbb E\big[e^{\gamma_k U}\mathbf1_{U\le\eta V}\big]
 &\ge\tfrac12\mathbb E e^{\gamma_k(\mu-|U-\mu|)}
 \ge\tfrac12\exp\big(\gamma_k(\mu-\sqrt{\operatorname{Var}(U)})\big)\\
 &\ge\tfrac12\exp(\beta F(t_k)).
 \end{split}
$$
中间一步用凸性及 Cauchy。乘 $2^{\omega(R)}$ 和 $c_k$ 的前因子即可得到 $2^{\omega(n)}$。这里没有假定配对后靠近 $\sqrt R$ 的区间必含固定比例的约数。

### 1.2 统一估计权之和

记 $A_0(x)=\sum_{\ell\le x}(\log\ell)/\ell$，含素数 2。由 [EXCESS §3](../n-tail-20261213/EXCESS.md) 中阶乘的两侧证明，对全部实数 $x\ge1$ 有
$$
            \log x-2.5\le A_0(x)\le\log x+0.61.                   \tag{65}
$$
下界保留 $\log n!\ge n\log n-n+1$ 中的 1，以 $\log x-\log n\le1/n$ 取整。上界在 $n\ge1000$ 用 $(1+\log n)/n<0.01$，更小的 $x$ 只需在每个素数处核上界。若 $Q\ge101,\ z\ge Q$，分部求和给出
$$
 \sum_{Q<\ell\le z}\frac1\ell
 \le\log\frac{\log z}{\log Q}+
          \frac{\log Q+0.61-A_0(Q)}{\log Q}.                     \tag{66}
$$
为控制乘积，还需注意 $-\log(1-1/\ell)$ 与 $1/\ell$ 的差。取 $Q=1009$ 时，以 (66) 及 $\sum_{n>Q}1/(n(n-1))=1/Q$，得
$$
 \log\prod_{3\le\ell\le z}(1-1/\ell)^{-1}
 \le\log\log z+0.17+1/Q\qquad(z\ge1009).
$$
这里 $0.17$ 上控 $\log\prod_{3\le\ell\le Q}(1-1/\ell)^{-1}-\log\log Q+(\log Q+0.61-A_0(Q))/\log Q$。对 $e^5\le z\le1009$ 在每个素数 $101\le\ell\le1009$ 处核乘积上界（素数间左侧不变）。因此在 $z\ge e^5$ 可统一取 $\log\log z+0.30$。

初始权由 [PRICE (44) 的证明](PRICE.md) 付 $2^{N+1}(e/2)(1+\eta V/2)$。第 $k$ 份权的 Euler 积没有幂次项。写 $z=z_k,\ \gamma=\gamma_k\le\beta/5<1$，则
$$
 \begin{split}
 \prod_{3\le\ell\le z}\left(1+\frac{\ell^\gamma}{\ell-1}\right)
 &\le e^{3/10}(\log z)
    \exp\left(\sum_{3\le\ell\le z}\frac{\ell^\gamma-1}\ell\right)\\
 &\le(\log z)\exp\{3/10+(8/5)(\beta/5+E(\beta))\}.
 \end{split}
$$
末式用 [JOIN §1.1](JOIN.md) 的初等分部求和，$E(t)=\sum_{i\ge1}t^i/(i\cdot i!)$。置 $t=\eta N/\delta$，
$\rho=\beta(\eta/\delta)(1-1/(2\sqrt{2t}))-\log2$。因 $F$ 凸且 $\log z_k$ 递减，第 $k$ 份的上述上界自 $N+1$ 起每步至多乘 $e^{-\rho}$。各行 $\rho>0$，合计除以 $V$ 得
$$
 2^{N+1}\frac e2\left(\frac1{640}+\frac\eta2\right)
 +\frac{2^{N+2}\delta}{N(1-e^{-\rho})}
         \exp\{3/10+(8/5)(\beta/5+E(\beta))-\beta F(t)\}
                 < S_\eta .                                      \tag{67}
$$

### 1.3 检查

本目录运行 `python3 -I -B -S code/complement.py`。有理数向外取整核 (65)–(67)，表中 14 组参数全过，例如 $\eta=0.4$ 的上界小于 $5.172$。另用小奇数及连续奇素数积核 4900 次停点，长分支 533 次。对余下素因子不超过 13 个的 4339 例逐约数核配对及方差公式（权取对数下界的定点整数）。后者只查代数和方向，无需小例满足 $V\ge640$。

## 2. 共同阶总量的九组上界（P-GRH-18 · PROVED）

仍用原 schedule C。令 $a_D\ge0$，在所有奇 $D>1$ 上定义，$\mathcal E(a)$ 取 [JOIN §1](JOIN.md) 的完整共同阶核。对表中任意一行，令 $t_0=V_0-l-1$，$K\ge0$。则
$$
 \boxed{\quad
 \begin{gathered}
   a_D=0\quad(\log D<t_0),\qquad
   a_D\le K(\log D/t_0)^u\quad(\log D\ge t_0)\\
   \Longrightarrow\qquad \mathcal E(a)\le K^2e^{-R}.
 \end{gathered}\quad}                                            \tag{68}
$$

| $J$ | $V_0=\lfloor J\log2\rfloor$ | $u$ | $h_0$ | $l$ | $t_0$ | $R$ |
|---:|---:|---:|---:|---:|---:|---:|
|960|665|13|14|21|643|37|
|1024|709|13|15|22|686|39.5|
|1152|798|14|17|24|773|44.5|
|1280|887|15|18|26|860|49|
|1408|975|16|20|29|945|53.5|
|1536|1064|16|21|31|1032|58|
|1664|1153|17|23|34|1118|62.5|
|1792|1242|18|24|36|1205|66.5|
|2048|1419|19|27|41|1377|74.5|

以下给出 (68) 在真实历史上的一个直接推论。取 $V=j\log2,\ X=2^j,\ j\ge J$，写
$$
         Y_0=e^{h_0}(V/V_0)^u,\qquad Y_1=e^l(V/V_0)^u.
$$
同一面板上各窗同时取以下两类标签的并 $U_0$。
* 零目标，$C\le Y_0$。$A$ 任意。
* 非零目标，$A\le Y_1,\ B\le X^{0.3}$。

任意有限面板及原历史均有
$$
 \mathcal N(U_0)\le e^{-R/2}
     \left(\frac{e^{h_0}+1}2+\sqrt3\,e^{l/2}(1+l/2)\right).        \tag{69}
$$
证明用 [PRICE (46)](PRICE.md)。按共同阶合并的量为 $\sum_{p:D_p=D}\sqrt{Z_iJ_i}/C$，因为两颗标签同轮时 $(r,r')/(DD')=1/(L_p L_{p'}[r,r'])$。用 (46) 包括自项，真实坏并集不大于各标签之和，故这个 $\mathcal E$ 控制平方范数。零目标每颗付 1。非零目标时 $l/V_0<0.04$ 且 $u<l$，所以 $A<X^{0.04}$。在 PRICE 中 $hg\ge X^{1.66}/4>300^3,\ A^2B^2/M\le2X^{-0.32}$，得到 $Z_1\le3,\ J_1\le A$。

两类都有 $C\le Y_1$。因 $M\ge X/2$，
$$
      t=\log D\ge V-l-u\log(V/V_0)-\log2\ge t_0(V/V_0)
$$
（用 $\log y\le y-1$）。在固定 $D$ 上用 $T=(t/t_0)^u$ 同时上控**所有窗**的 $(V/V_0)^u$。每个奇 $C$ 至多给出一颗 $2CD+1$，所以
$$
 a_D\le (e^{h_0}T+1)/2+
    \sqrt{3e^lT}\left(1+\tfrac12(l+\log T)\right).
$$
右侧除以 $T$ 随 $T\ge1$ 递减，得 (69)。特别地，(69) 不需任何分裂假设，也没有把非零目标的好处用在零目标上。

### 2.1 乘积的起值和增量

延用 [P33 (G5)](../n-tail-20261213/GROWTH.md) 的 $P(q,s)$，也允许 $q$ 为实端点。对 $x=\log q\ge10$，
$$
                   \log P(q,0)\le6\log x-2.44 .                  \tag{70}
$$
确实，对 $Q=10000$，先直接累加奇素数 $\ell\le Q$ 的
$\log(1+I(\ell)(3\ell-1)/(\ell-1)^2)$，记和为 $P_0$。以后每项至多 $6/\ell$，因
$2(3\ell-1)/(\ell-1)^2\le6/\ell+18/\ell^2$。由 (66)，所需的常数
$$
 P_0-6\log\log Q+6(\log Q+0.61-A_0(Q))/\log Q
                       <-2.4495 .
$$

对 $0\le s\le1/5$，记 $k=sx$，则
$$
 \begin{split}
  \log P(q,s)&\le \log P(q,0)+\Delta_x(k),\\
  \Delta_x(k)&=2E(k)+4E(k/2)+
   \frac{3.11(2(e^k-1)+4(e^{k/2}-1))-10k}{x}.                   \tag{71}
 \end{split}
$$
为避免为每个小素数多付一项余量，设 $a=\ell^{-1+s}, b=\ell^{-1+s/2}$。局部对数 $\log(1+I(\ell)((1+b)/((1-b)(1-a))-1))$ 对 $a,b$ 的偏导都随 $I$ 增，故在 $I=2$ 处上界，分别得
$$
       \frac{2(1+b)}{(1-a)(1+a+3b-ab)}\le2,\qquad
       \frac4{(1-b)(1+a+3b-ab)}\le4 .
$$
前者用 $2-4a+a^2-a^2/b\ge2-4(5/12)+(5/12)^2-1/2>0$，因为 $a<5/12,\ a^2/b\le3^{-7/10}<1/2$。后者用 $2b-3b^2+a(1-b)^2\ge0$。对 $s$ 从 0 积分，上界是 $2\sum(\ell^s-1)/\ell+4\sum(\ell^{s/2}-1)/\ell$。放入 2 和右端点后，对任意 $v\ge0$ 用递增权 $w(y)=(e^{vy}-1)/y,\ w(0)=v$ 和 (65) 分部求和，
$$
 \sum_{\ell\le e^x}\frac{\ell^v-1}\ell
   \le E(vx)+0.61w(x)+2.5(w(x)-v).
$$
这证明 (71)，分子中的修正项非负。

### 2.2 对 top 求和

对实数 $z\ge e^{10}$，有 $\theta(z^-)\ge0.6z$。简证如下。取 $z-2\le 2m<z$，每个素数在 $\binom{2m}{m}$ 中的次数至多为不超过 $2m$ 的该素数正幂个数（阶乘取整相减，每个幂至多贡献 1）。于是用中项至少为平均，扣除高次幂得
$$
 \frac{\theta(z^-)}z
 \ge(1-2/z)\log2-\frac{\log(z+1)}z-
          \frac85\left(z^{-1/2}+\frac{\log z}{(\log2)z^{2/3}}\right)>0.6 .
$$
损失项在所用范围内都递减。对 $n\ge10$ 整数，用这个下界及上界 $1.6z$ 对 $[e^n,e^{n+1})$ 上的 $z^{-2}$ 分部求和，得
$$
 \sum_{n\le\log q<n+1}q^{-2}\le(2.6-1.6/e)e^{-n}/n .             \tag{72}
$$
此处及以后 $q$ 只取素数。两个端点的 $\theta$ 均取左极限。

定义递减函数
$$
 G_u(z)=\sup_{y\ge1}(2u\log y-zy)=
 \begin{cases}-z,&z\ge2u,\\ 2u(\log(2u/z)-1),&0<z<2u.\end{cases}
$$
由 (68) 先决条件，$a_D\le K e^{G_u(st_0)/2} D^{s/2}$。按 top 独立代入 P33 (G5)。若 $\log q<10$，取 $s=1/5$ 并将乘积端点放大到 $e^{10}$，这段除以 $K^2$ 后至多
$$
 4\exp(6\log10-2.44+\Delta_{10}(2)-t_0/5)
         \sum_{m\ge3}m^{-9/5}\le e^{32-t_0/5}.
$$
用 $t_0/5\ge2u$，JOIN §1.2 的几何因子界，以及从 2 起的积分。

当 $n\le\log q<n+1,\ n\ge10$，对该段取一个 $k\in\{0.1,0.2,\ldots,4\},\ k\le n/5$，各 top 取 $s=k/\log q$。此时 $\kappa_q=1$ 且 $1/(1-q^{-1+s/2})^2\le1.001$。由 (70)–(72) 得到该段除以 $K^2$ 后的上界 $e^{F_n(k)}$，其中
$$
 F_n(k)=\log(2.02)-2.44+6\log(n+1)-\log n-n+
                k+\Delta_n(k)+G_u\left(\frac{kt_0}{n+1}\right).   \tag{73}
$$
$K=0$ 时直接成立。$n\ge256$ 统一取 $k=3$，此时 $3t_0/(n+1)<2u$，所以 $F_{n+1}(3)-F_n(3)\le-1+(6+2u)/257\le-0.8$。末段至多 $2e^{F_{256}(3)}$。

### 2.3 检查

本目录运行 `python3 -I -B -S code/grid.py`。在 $10\le n\le255$ 的每个整数处尝试表中允许的 $k$，浮点只建议一个参数，最后对所选参数用有理上界核 (73)。归一化为 $e^R$ 倍后将每个对数向上取整到百分位，低于 $-40$ 的提升到 $-40$，再以有理 Taylor 界取指数。小 top、246 段及无穷尾相加的九个比例均小于 $0.819$，得 (68)。对数上界也逐一核对 (70) 的 1228 个奇素数、(71) 的偏导常数及 (72) 的端点。另在 $7\le p\le2^{18}$ 的真实标签上用 $Y_0=11,Y_1=121$ 核 (69) 的计数与倒数和步骤，分别得到 11388、11406 个不同的共同阶。

## 3. 完整长轴提前至第 960 窗（P-GRH-19 · CONDITIONAL）

本节唯一附加假设是 $\mathrm{GRH}_{9,25}$。

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

仍在原 [D-CRIT (12)](../../wave4/rounds/R01/S1-A-D-CRIT/report.md) 的同一历史上，用 [PRICE (42)](PRICE.md) 的 $Z_i,J_i,w_i,u_i$。下表每一行都是一项独立结论，允许对不同区间使用不同行再加范数。在 $j\ge J$ 的所有 $X=2^j$ 窗同时取以下并集 $U$。
$$
 \boxed{\quad
 \begin{array}{ll}
    z_p=0:      & C\le X^\beta,\\
    z_p\ne0:    & A\le X^\alpha\ \text{或}\
              ( A\le X^{0.27},\ B\le X^{0.41}).
 \end{array}\quad}                                                \tag{74}
$$
任意固定 parity、固定 targets 及任意有限面板，$\mathcal N(U)$ 小于表末列。这当然允许在两个目标类型均满足 (74) 的集合上完全不问 targets。特别是 $A\le X^{0.115}$ 的完整长轴。

| $J$ | $\alpha$ | $\beta$ | $\mathcal N$ 严格上界 |
|---:|---:|---:|---:|
|960|0.115|0.19|0.071|
|1024|0.115|0.19|0.0332|
|1152|0.116|0.19|0.0118|
|1280|0.117|0.20|0.0054|
|1408|0.118|0.20|0.0023|
|1536|0.119|0.20|0.00117|
|1664|0.120|0.20|0.000510|
|1792|0.121|0.20|0.000273|
|2048|0.122|0.20|0.000069|

### 3.1 分裂计数与倒数尾

以下每次用分裂计数，都只用 [P-GRH-03 (3)](SPLIT.md)。对固定奇数 $u_1,v_1,m$，$m$ 是两者的公倍数，使用开头两族中 $(m,u_1,v_1)$ 与 $(m,v_1,u_1)$ 的 Dedekind zeta 的 GRH，分别数两种轴序。若 $u_1=v_1$，只需前一组。设 $\nu=1$（相等）或 $2$（不等）。取 $V=j\log2\ge V_0\ge665$，则
$$
 \begin{split}
 T(u_1,v_1;m)&=\#\{X<p\le2X:\ p\text{ 惰性},\
                      u_1\mid A,\ v_1\mid B,\ m\mid M\},\\
 T(u_1,v_1;m)&\le\frac{\nu X}{V u_1 v_1\varphi(m)}
    +\frac{9\sqrt X}V\log(60 m u_1 v_1).                         \tag{75}
 \end{split}
$$
用了 $c\le15,\ d=u_1 v_1\varphi(m)$。取 $m=[u_1,v_1]$ 时只用 $m\le X$，右端误差可换为 $30\sqrt X$。若 $m u_1 v_1\le X^{2/3}$ 可取 $7\sqrt X$。若 $m u_1 v_1\le X^{0.485}$，(75) 中的误差**可删除**，理由是回到 (3) 的主项系数 $29/40$，用 $d\le\sqrt X/(12V)$，每个轴序满足
$$
 \tfrac{29}{40}+\tfrac1{2X}+\tfrac9{24}(1/2+(\log60)/V)<1 .
$$
这里 $\log(12V)\le0.015V$ 从 $665$ 起成立。

所有倒数和均取奇正整数。记 $D_1(a)=a/\varphi(a)$。由 [PRICE §1.2](PRICE.md)，
$$
 \sum_{a\le y}D_1(a)\le(e/2)y,\qquad
 \sum_{a\le y}\frac1{\varphi(a)}\le(e/2)(1+\tfrac12\log y)
                        \quad(y\ge1).
$$
还要用
$$
 \begin{split}
 T_0(y)&=y\sum_{a\ge y}\frac1{a\varphi(a)}
            \le\begin{cases}2&y>0,\\0.69&y\ge e^{14},\end{cases}\\
 y\sum_{a\ge y}\frac{\tau(a)}{a\varphi(a)}
          &\le7+1.4\log y\quad(y\ge1).
 \end{split}                                                      \tag{76}
$$
确实，令 $G(y)=y\sum_{a\ge y}a^{-2}$。用首项和步长 2 的积分（首个奇数为 1 时另保留 3）得 $G(y)\le4/3$，也有 $G(y)\le1/2+1/y$。由 $D_1$ 的展开，
$$
 T_0(y)=\sum_s\frac{\mu^2(s)}{s\varphi(s)}G(y/s)\le(4/3)(e/2)<2 .
$$
在 $s\le\sqrt y$ 处改用 $G\le1/2+1/\sqrt y$，其余用 $T_0(\sqrt y)\le2$，得所列 $0.69$。最后写 $a=bc$ 并用 $\varphi(bc)\ge\varphi(b)\varphi(c)$。分别取 $b\le y$ 与 $b>y$，以 $T_0\le2$ 得上界 $2(e/2)(1+\tfrac12\log y)+4$，即 (76)。

### 3.2 中间指标的单窗账

先付 (69) 的 $U_0$，只在真正需要的地方取子集。下面若干组只用一次第一矩，在每个 $V$ 上计 $\sum w_i$，可跨窗直接相加再开一次平方根。零目标用 $Z_0=C$。当 $A\le X^{0.09},\ B\le X^{0.3}$ 时非零目标 $Z_1\le3$，因 $hg\ge X^{1.61}/4>300^3$ 及 $A^2B^2/M\le2X^{-0.22}$。在以下区间取 (64)。
$$
\begin{array}{c|c|c}
 \text{目标}&\text{指标区间，下开上闭}&\eta\\ \hline
 0&C:\ (Y_0,X^{.028}],\ (X^{.028},X^{.04}],\
       (X^{.04},X^{.06}],\ (X^{.06},X^{.075}]&.40,\ .36,\ .30,\ .26\\
 \ne0,\ B\le X^{.30}&A:\ (Y_1,X^{.04}],\ (X^{.04},X^{.09}]&.40,\ .30
\end{array}
$$
各区间有序，由表中 $u\le h_0<0.028V_0,\ l<0.04V_0$ 及 $\log y\le y-1$。若一段下端为 $Y$，则该段的 $\sum w_i$ 分别至多
$$
 \frac83\, S_\eta\frac{0.69}{Y}
   \quad\text{或}\quad
 \frac83\,6S_\eta\frac{7+1.4\log Y}{Y}.                          \tag{77}
$$
零目标把 $I(r)\le I(M/C)$ 用 (64) 展开，对每个 $d$ 取 (75) 所指 $(Cd,C,C)$ 的两族 GRH，且 $C^3d\le X^{.485}$。因此 $X^{-1}\sum C I(r)\le S_\eta\sum_{C>Y}1/(C\varphi(C))$。非零目标用 $I(r)\le\tau(A)2^{\omega(M/A)}$，取 $(Ad,A,1)$ 和 $(Ad,1,A)$ 的两族 GRH，$A^2d\le X^{.48}$，再用 (76)。这里 6 是 $Z_1\le3$ 和计两个轴序。两者的 $8/3$ 都来自 $\kappa_q\le4/3,\ M\ge X/2$。

### 3.3 两个六阶矩和三个第一矩区间

仍在单窗内。以下 $n$ 取奇数，$\sigma=3/50$。有
$$
 \begin{split}
 \sum_{n\le X} I(n)^6&\le X \exp(75.3+\sigma V),\\
 \sum_{n\le Y} (I(n)\tau(n))^3&\le Y\exp(83+\sigma\log Y)
                                                   \quad(Y\ge1).
 \end{split}                                                      \tag{78}
$$
两个乘性函数均不大于 $\tau(n)^6$，可在 Dirichlet 级数中用 [PRICE (53)](PRICE.md) 的局部二项式比较。以 $n^{-1-\sigma}$ 加权后，先用 $(\sum_{n\text{ 奇}}n^{-1-\sigma})^{64}\le (1+1/(2\sigma))^{64}$。为每个奇素数 $\ell\le1000$ 改回准确 Euler 因子，即各乘
$$
 (1-x)^{64}
 \begin{cases}
    1+I(\ell)^6 x/(1-x),\\
    1+I(\ell)^3((1+4x+x^2)/(1-x)^4-1),
 \end{cases}
               \quad x=\ell^{-53/50}.
$$
第二式用 $\sum_{a\ge0}(a+1)^3x^a=(1+4x+x^2)/(1-x)^4$。两个乘积的对数上界分别为 $75.234,82.932$。去掉权时各乘 $X^{1+\sigma}$ 或 $Y^{1+\sigma}$，即 (78)。

因 $M$ 互异且 $r\mid M$，若在一组标签上
$$
 Z_i\le T\,W^{5/6},\quad \sum W\le b X,\quad
 L=(75.3+\sigma V)/6 ,
$$
则按 Hölder 和 (78)，$\sum w_i\le(8/3)T b^{5/6}e^L$。下表逐组给出参数，$W$ 只在所指组内定义。
$$
\begin{array}{c|c|c|c}
 \text{范围} & W&T& b\\ \hline
 z_p=0,\ X^{.075}< C\le X^{1/6}
      &C^2(C/X^{.075})^{-4/5}&X^{-.05}&.12\\
 z_p=0,\ X^{1/6}<C\le X^\beta
      &\sqrt X\,C^{-1}(C/X^\beta)^{11/5}
      &X^{11\beta/6-5/12}&8\\
 z_p\ne0,\ X^{.09}<A\le X^{.27},\ B\le X^{.41}
      &\min(A,\sqrt X/A)&3X^{-.07}&4.2V
\end{array}                                                       \tag{79}
$$
两条零目标的 $T$ 由 $Z_0=C$ 取等号。用 (75) 所指 $(C,C,C)$ 的 GRH。首行 $C\le X^{.16}$ 时删去误差，主项除以 $X$ 合计至多 $(e/2)(1/V+.08)$。余下 $C>X^{.16}$ 时把主项也用这个因子权收取，具体地，全部主项不超过
$$
 (e/2)(1/V+.08)
       +(e/2)(1/V+1/12)X^{-.068},
$$
因 $(C/X^{.075})^{-4/5}\le X^{-.068}$。误差除以 $X$ 的和至多 $30X^{-.068}\sum_{C\le X^{1/6}}C^2/\sqrt X\le30 X^{-.068}$。三项之和小于 $0.12$。

第二行 $W\le C^2$，主项至多 $(e/2)(1/V+.1)$，误差至多
$$
 30\sum_{C\le X^\beta}(C/X^\beta)^{11/5}/C
    \le30(5/22+X^{-\beta}),
$$
因从末项向前用步长 2 的积分。和小于 8。第三行用 (75) 对 $(A,A,1),(A,1,A)$ 两族 GRH，主项和误差共至多
$$
 \frac{2(e/2)}V(1+.135V)+30(1+.135V)<4.2V.
$$
这里称主项和误差都已除以 $X$。验证第三行 $T$ 时写 $a=\log_X A,\ f=(5/6)\min(a,1/2-a)-.07$。检查 $.09,1/4,.27$ 三点即得 $f\ge.005,\ f-(2a+.82-1)/3\ge1/600$。又 $hg\ge X^{1.32}/4>300^3$，故
$$
          X^{-f}Z_1\le 2X^{-.005}+(41/20)2^{1/3}X^{-1/600}<3.
$$

### 3.4 非零目标的长轴，取到中等因子时

只须补 $A\le X^\alpha,\ B>X^{.30}$ 的非零目标。写 $u_1=A,\ U_*=X^\alpha$，
$$
             L_* = X^{1/6}u_1^{-2/3}>1 .
$$
若 $B$ 的最大素因子不超过 $L_*^2$，则可取 $v_1\mid B$ 在 $[L_*,L_*^2]$ 中。只要有一个素因子已达 $L_*$，便单独取它。否则将带重素因子逐个乘入至首次过线，因 $B>L_*$ 必能停下。记 $s_*=13/15$。对每颗这样的标签，
$$
 W=u_1 L_*(u_1/U_*)^{s_*},\quad
 T=X^{13\alpha/18-5/36},\qquad Z_1\le u_1=T W^{5/6}.             \tag{80}
$$
本组可取 $b=3$。事实上，(75) 对 $m=[u_1,v_1]$ 的两个轴序适用，$m u_1 v_1\le u_1^2 L_*^4\le X^{2/3}$，故用误差 $7\sqrt X$。由 $u_1^2 L_*^3=\sqrt X$，误差除以 $X$ 后合计至多
$$
 7\sum_{u_1\le U_*}\frac{(u_1/U_*)^{s_*}}{u_1}
               \frac{1+L_*^{-2}}2
       \le7(0.001+1/(2s_*))\cdot0.51 .
$$
这里 $\sum_{u_1\le U_*}$ 只取奇数，保留首项后用步长 2 的积分，$L_*^2\ge X^{.17}$。

对主项，固定 $u_1$，写 $g=(u_1,v_1)$。用
$\varphi([u_1,v_1])=\varphi(u_1)\varphi(v_1)/\varphi(g)$、$\varphi(gw)\ge\varphi(g)\varphi(w)$ 及 (76) 得
$$
 \sum_{v_1\ge L_*}\frac{L_*}{v_1\varphi([u_1,v_1])}
     \le\frac1{\varphi(u_1)}\sum_{g\mid u_1} T_0(L_*/g)
                        \le\frac{2\tau(u_1)}{\varphi(u_1)} .
$$
从 $\sum_{d\le y}D_1(d)\le(e/2)y$ 以 $d^{s_*-1}$ 分部求和，得
$\sum_{d\le y}(d/y)^{s_*}/\varphi(d)\le e/(2s_*)$。以 $u_1=db'$ 展开约数数，对 $d$ 用这个界，则主项除以 $X$ 后至多
$$
      \frac4V\sum_{u_1\le U_*}(u_1/U_*)^{s_*}
                    \frac{\tau(u_1)}{\varphi(u_1)}
          \le\frac4{s_*}(e/2)^2(1/V+.122/2).
$$
两项之和小于 3，故可按 §3.3 收取 (80)。

### 3.5 非零目标的长轴，因子过大时

若 $\ell=P^+(B)>L_*^2$，令 $\theta=(1-4\alpha)/3\ge.17,\ Q_*=X^\theta$。因 $\ell>Q_*>A$，有 $(\ell,A)=1$，且 $\ell\mid B/C\mid D$，所以 $q\ge\ell$。写
$$
 W=\frac{\sqrt X}{u_1\ell}
     (u_1/U_*)^4(\ell/Q_*)^{-1/2},\qquad
 \frac{Z_1 J_1}{q-1}\le1.01\frac{u_1^2}\ell
       =1.01 X^{(28\alpha-4)/9} W^{2/3}.                        \tag{81}
$$
这次用 (75) 中 $m=u_1\ell,\ v_1=\ell$ 对应的两族 GRH（两个轴序）。因为 $u_1\ell\ge u_1 L_*^2=X^{1/3}u_1^{-1/3}>X^{1/4}$，故 $W$ 开头的 $\sqrt X/(u_1\ell)$ 至多 $u_1\ell$。用主项和 $30\sqrt X$ 误差得
$$
 \frac1X\sum W
 \le\left(30\cdot.126+\frac{2}{V}(e/2)\cdot1.01\right)
                \frac{4.8}{.17V}\le\frac{108}{V}.                \tag{82}
$$
细节为 $\sum_{u_1\le U_*}(u_1/U_*)^4/u_1\le1/8+1/U_*\le.126$，用 $D_1$ 的部分和得 $\sum (u_1/U_*)^4/\varphi(u_1)\le e/2$，且 $\ell/\varphi(\ell)<1.01$。最后对 $\ell$ 用 $\theta_{\rm Cheb}(z)\le1.6z$ 分部求和，
$$
         \sum_{\ell\ge Q_*}(\ell/Q_*)^{-1/2}/\ell
                       \le4.8/\log Q_* .
$$
此处 $\theta_{\rm Cheb}$ 指素数对数和，免与指数 $\theta$ 混淆。

在 [PRICE (42)](PRICE.md) 中用 $Y=\exp(V_0-1)$，取 $b_i(p)\le u_i(p)$。因 $r\mid M/q,\ M/q\le X^{.83}$，对每个固定 $q$ 以 $n=M/q$ 在 (78) 第二行取 $Y=X/q$。而由 (66)，
$$
        \sum_{Q_*\le q\le X}\frac1q
          \le\log(1/.17)+\frac{3.11}{.17V}<1.8 .
$$
下端取左极限，(65) 的下界仍成立。于是
$$
 X^{-1}\sum (I(r)\tau(r))^3
                  \le 1.8\exp(83+.83\sigma V).
$$
因为 $\kappa_q=1$，以 (81)–(82) 和 Hölder 加总本组在 (42) 中的单窗上界，得
$$
 S_2(V)=13\frac{V^2}{V_0-1}\left(\frac{108}{V}\right)^{2/3}
      X^{(28\alpha-4)/9}
      \exp\left(\frac{83+.83\sigma V+\log(1.8)}3\right).         \tag{83}
$$
$13$ 覆盖 $2\cdot(25/4)\cdot1.01$。这里直接跨窗收取 $\sum S_2(V)$ 后开方。补偿 (81) 和 (82) 使用同一颗标签选出的 $\ell$，没有假设它在惰性素数上另有独立的分布。

### 3.6 合并与自检

(74) 中的每颗标签可在上述各组中择一。特别是非零目标 $A\le X^{.09}$ 且 $B>X^{.30}$ 时，不要求 $B\le X^{.41}$。令 $B_0$ 为 (69) 右侧，$B_1$ 为将 (77) 的六段对所有 $j\ge J$ 逐项求和所得上界，$S_1(V)$ 为 (79)–(80) 的四个 $(8/3)T b^{5/6}e^L$ 之和。对任一 $S_1,S_2$ 的单项，其对数对 $V$ 的导数至多 $-0.039$，用 $\alpha\le.122,\ \beta\le.20,\ V\ge665,\ \sigma=.06$ 直接代入。$1/(1-2^{-.039})<38$，所有组都在同一历史上计数，因此
$$
  \mathcal N(U)\le B_0+\sqrt{B_1+38 S_1(V_0)}
                                  +\sqrt{38 S_2(V_0)} .          \tag{84}
$$
实际使用的 $B_1$ 把每一项 $f(V)$ 换成 $f(V_0)+(\log2)^{-1}\int_{V_0}^\infty f(v)\,dv$。各项均递减，积分中的 $1/Y_i$ 含 $(v/V_0)^{-u}$，额外一次 $\log(v/V_0)$ 的积分因子为 $V_0/(u-1)^2$。

本目录运行 `python3 -I -B -S code/early.py`。以整数幂夹住 $\ell^{-53/50}$，代入 (78) 有理对数上界。其余常数用向外有理 Taylor 比较，输出小数只显示大小。九行 (84) 均严格通过，例如 $J=1280$ 时上界 $<0.005387$，$J=2048$ 时 $<0.00006899$。对 $6\le j\le20$ 的 77822 颗真实标签核 inflation 的可整除关系，其中 $A\le X^{.12},\ B>X^{.3}$ 的 471 颗核 (81) 所需的 $\ell$ 与 $q$，747 颗直接选素因子，另 167 颗组合到 $[L_*,L_*^2]$。同时验了 1001 个 (76) 有限尾。小窗检验不作 GRH 计数的替代。
