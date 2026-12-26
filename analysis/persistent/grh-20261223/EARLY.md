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
