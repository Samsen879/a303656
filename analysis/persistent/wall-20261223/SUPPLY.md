# 一个有许多共同大素因子的真实光滑面板

## 1. 供给命题（P-WALL-21 · PROVED）

[P-WALL-09](MODEL.md) 只动 $X^{o(1)}$ 颗，但改后阶也是 $X^{o(1)}$。若要求改后**每颗、两轴**都有固定正幂的下界，原来小模数的素数供给不够。下面证明一个只需存在一个模数的结论，再在 [SELECT](SELECT.md) 中做这一加强。记
$$
 r\in64\mathbb N,\quad r\ge2^{128},\qquad Q=r^2,\quad
 X=2^{100r^{16}},\quad V=\log X,\quad Y=2^{6r^{15}},\quad l=129r/64.
$$
固定 $B_0\ge5$，取 $B=4\prod_{3\le q\le B_0,\ q\ {\rm prime}}q$ 和 [MODEL §2](MODEL.md) 在模 $B$ 上的单位类 $a_0$，即模 4 是 3，模 5 是 2，其余奇素分量都是 $-1$。只取充分大 $r$，使 $\log B\le r^2/100$ 且 P193 的例外不妨碍该 $B$，存在性同该节，**未有效化依赖 $B_0$ 的起点**。

**命题。** 存在 $l$ 个不同素数 $q\in(Y,2^{32}Y]$ 的积 $M$，有至少 $X^{.877}$ 颗**互异**的素数 $p$ 同时满足
$$
 \begin{gathered}
 p\in S(X,1),\qquad p\equiv a_0\bmod B,\quad p\equiv1\bmod M,\\
 \min(\operatorname{ord}_p9,\operatorname{ord}_p25)>p^{.49},\\
 U-V'=U'-V''\ne0,\quad U,V',U',V''\in\mu_M(\mathbb F_p)
       \ \Longrightarrow\ (U,V')=(U',V'').
 \end{gathered}                                                   \tag{S1}
$$
所有 $q$ 都大于 $B_0$。$Q^8\le V\le Q^{12}$。这里针对的 $M$ 的对数满足
$$
  s_0=387/3200=.1209375\le \log M/V\le s_0+10^{-6}<.121=s_1.
$$
因此不能把 $M$ 直接塞进 P193 的小模数。

## 2. 所有候选模数共同的误差

令 $\mathcal M$ 为上述 $M$ 的全体，$\zeta=1/(1000r)$，$a=.37905$，于是 $s_0+10^{-6}+a<1/2-\zeta$。本节 $\zeta$ 是小参数。令
$$
 W=\sum_{\substack{X<p\le2X\\p\equiv a_0\bmod B}}\log p,\qquad
 W_m=\sum_{\substack{X<p\le2X\\p\equiv a_0\bmod B\\p\equiv1\bmod m}}\log p,\qquad
 A_m=W_m-W/\varphi(m).
$$
对 $m=M$ 以及 $m=M\ell$（$X^\zeta<\ell\le X^a$ 为素数，$\ell\nmid M$）去重后的集合 $\mathcal D$，有
$$
                   \sum_{m\in\mathcal D}|A_m|
                              \le X^{1-\zeta/11}.                 \tag{S2}
$$

这里要把 [NARROW (N2)](NARROW.md) 推到增长的因子数与缩小的截断。为避免把 P194 的固定参数结论当作一致版本，列出证明中需核的变化。所有 $m$ 无平方因子，与 $B$ 互素，有不超过 $3r$ 个素因子，各自大于 $X^\zeta$。任一非平凡导子 $f\mid m$ 满足 $\varphi(f)\ge f(1-3rX^{-\zeta})\ge f/2$。按导子收集本原字符前的权仍至多 $2(1+V)^2/f$，证明与 (N2) 完全相同。按 $R<f\le2R$ 划分，$X^\zeta\le R<X^{1/2-\zeta}$。在 P194 的绝对字符和估计用 $U=X^{\zeta/2}$。

* 乘固定模 $B$ 的字符，用带权本原数 $\le2R$ 和每个区间和 $\le Bf$。换 von Mangoldt 及 (P6) 的代价分别为 $40R\sqrt X V^2$ 和 $100 B R^2 X^\zeta V^2$。因 $B\le X^{\zeta/1000}$，两项剥去常数和 $V$ 的幂后分别至多 $X^{1-\zeta},X^{1-.999\zeta}$。
* 同 (N2)，[WINDOWS (A4)](../n-tail-20261213/WINDOWS.md) 的全本原长变量均方给每矩形 $10^7 V^5(X/R+X/\sqrt U+\sqrt X R)$，三个幂都不超过 $X^{1-\zeta/4}$。矩形数 $\le16V^2$，分段数 $\le2V$。乘回外权并平均模 $B$ 的字符，在 $8\cdot10^{12} V^{12}X^{1-\zeta/4}$ 以内。这小于 (S2)，用 $50r^{16}\le V\le100r^{16},\ \log V\le17\log_2 r$ 即可。

$\mathcal M$ 的权足够大。由 [GROWTH §2](../n-tail-20261213/GROWTH.md)，所取区间 $\sum\log q/q\ge32\log2-12>10$，其中有至少 $10Y/V$ 颗素数。于是
$$
 L=\sum_{M\in\mathcal M}1/\varphi(M)
     \ge \left(\frac{10}{2^{32} V l}\right)^l
     \ge X^{-\zeta/10000}.
$$
第一步用了 $\binom Nl\ge(N/l)^l$ 和 $M\le(2^{32}Y)^l$，第二步用 $l\le3r$ 及 $3r(40+\log_2 r+17\log_2 r)<\zeta V/10000$。P193 (P1) 给 $W\ge(1-e^{-Q/10})X/\varphi(B)$。以
$$
             Z=\sum_{M\in\mathcal M}W_M,\qquad
            |Z-WL|\le X^{1-\zeta/11},\quad Z\ge X^{1-\zeta/500}     \tag{S3}
$$
归一化。此处只在 $B$ 上用 P193。一个 $m=M\ell$ 至多有 $l+1$ 种分法，即使把 (S2) 误差乘 $l+1$ 再除以 $Z$，也小于 $10^{-12}$。以上数值比较在 $r=2^{128}$ 已成立，其后用 $r^j/\log_2 r$（$j\ge1$）递增。

## 3. 在因子表外计余下的对数

在所有 $(M,p)$ 上按 $\log p/Z$ 取平均。小写 $u=\log\ell/V$。以下求和只数 $p-1$ 的不同素因子。由 (S2)–(S3) 和 P195 (P12)，
$$
 {\mathbb E}\sum_{\substack{\ell\nmid M\\\zeta<u\le a}}u
            \ge a-\zeta-10^{-8}.                                  \tag{S4}
$$
详细说，主项是 $W/Z$ 乘 $\sum_M\varphi(M)^{-1}\sum_{\ell\nmid M}u/(\ell-1)$，内和限同一区间。排除属于 $M$ 的素数至多损失 $l/(Y-1)$，其余的误差由 (P12) 的 $30/(\zeta V)+4X^{-\zeta}$ 控制。用该式的分部求和证明即可，未改变其素数和常数。

取 $b=.453,t=.547$。在 $b<u\le t$ 区间 $\ell$ 不整除 $BM$。用 P195 (P8) 的模数 $BM\ell$，筛限 $X^{(1-s_1-u)/2-10^{-5}}$，得
$$
 W_{M\ell}\le
      \frac{2.001 X}{\varphi(B)\varphi(M)(\ell-1)(1-s_1-u)}.
$$
因为 $1-s_1-u\ge.332$，主项系数至多 $2(1+1/V)/(1-.00002/.332)<2.0002$，误差相对 $X/(\varphi(B)\varphi(M)(\ell-1))$ 至多 $2VB X^{-.00002}$。乘 $t-u$ 并求和，再用 (S3)、(P1) 与 (P12) 的分部求和（$(t-u)/(1-s_1-u)$ 非负递减且至多 1），得到
$$
 {\mathbb E}\sum_{b<u\le t}(t-u)
 \le 2.002\int_b^t\frac{t-w}{w(1-s_1-w)}\,dw+10^{-8}.
$$

对每一对 $(M,p)$，若有 $u>b$，它既不是 $M$ 的因子也不在 (S4) 内。于是有逐点式
$$
 t{\bf1}_{P^+(p-1)>X^b}
 \le \frac{\log((p-1)/M)}V
     -\sum_{\substack{\ell\nmid M\\\zeta<u\le a}}u
     +\sum_{b<u\le t}(t-u).                                      \tag{S5}
$$
没有大素因子时右端也非负。积分含 $2.002$ 的上界为
$$
 \frac{7424199343783226273}{160000000000000000000}<.04641.
$$
把区间等分 $2^{14}$ 份，每份 $[x,y]$ 用 $2.002(t-x)/(x(1-s_1-y))$ 向上舍入至 $10^{-16}$ 的倍数。由 $t-(1-s_0-a)-.04641>.00057$，(S5) 给 $P^+(p-1)\le X^b$ 的权至少 $.001 Z$。

任一 $p$ 所配的 $M$ 不超过 $2^{17r}$ 个，因为 $p-1$ 至多含 $(V+1)/\log Y\le17r$ 个不同的池素数。故 P195 §3.2 大素数幂损失和 [MODEL §2](MODEL.md) 的真实小阶损失，在这里总共不超过
$$
        2^{17r}(16 V^2 X^{1-b/2}+20 X^{.98})<.0001 Z.
$$
这些条件同时通过的 $(M,p)$ 至少 $.0009 Z/(V+1)>X^{.999}$ 对。$M$ 的可选数不超过 $X^{.121}$，取一个有至少 $X^{.878}$ 颗素数的 $M$。此时单用 MODEL (M3) 的行列式去掉 $\log$ 总权至多 $M^5\log4\le X^{.605}\log4$ 的碰撞素数，还剩 $\ge X^{.877}$ 颗。证毕。

## 4. 有限检查

在本目录运行 `python3 -I -B -S code/supply.py`。除有理积分及起点整数比较，在 $1000<p\le2000$ 的惰性素数和 $7\le q\le37$ 中选 3 至 5 个不同素数的全部 22848 个组合上核对所有非空导子子集相加的 CRT 恒等式。另将 $M$ 缩为 $p-1$ 在 $[5,23]$ 内任取两颗不同素因子之积，以 [NARROW §6](NARROW.md) 的有理对数格检查 (S5) 的**表外**大素数版本。光滑与原阶栏均用真实整数检验，按对计数。

|$X$|$(M,p)$|$S$|格点表外大素数|有原阶 $\le p^{.49}$|
|---:|---:|---:|---:|---:|
|16384|183|111|48|11|
|65536|666|368|236|7|
|262144|2389|1277|961|30|
|1048576|8509|4466|3864|35|

这组数只检查扣去 $M$ 的逻辑。小参数没有使用 (S2)–(S3) 的渐近误差。
