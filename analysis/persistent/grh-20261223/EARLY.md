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
