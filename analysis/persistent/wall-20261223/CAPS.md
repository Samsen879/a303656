# 在原 (D8) 上分别检验三份预算

## 1. 范围和结论（P-WALL-06、07）

只分析 [P189，TWO_CAPS §3](../n-tail-20261213/TWO_CAPS.md) 的两种前件。保留 (O7)、(D1)–(D5)、$C'$、$\mathcal L_M$ 和 $a_*$ 的原义。$a_*$ 在该文指旧前缀向量。这里 $w_p$ 是拆分份额，避免与 [WALL](WALL.md) 的最大概率 $w_p^c$ 混淆。置
$$
 \beta=.453,\quad t=3-2\beta=2.094,\qquad
 S^*=\{p\text{ 惰性}:\ \ell^j\mid p-1,\ j\ge1
         \Longrightarrow \ell^j\le p^\beta\ \text{对每个素数 }\ell\}.
$$
$S(X,d)\subset S^*\cap(X,2X]$。区分下列前件。

- $\mathrm D_4$ 用 P189 明列的非零价格 (D4)。
- $\mathrm D_{\rm opt}$ 允许其所说的任意有效非零上界 $0<W_p\le1/H_p$，对所有非零 targets 有效。允许随 $M$ 变化。若按 parity 分别给上界，下面逐类使用。共同的下界记 $W_*(p)$，要求 $1/(2p)\le W_*\le W_p$ 对所有所用证书成立。可取实际非零最大值，因 $D\ge3$，(Z2) 给非零总概率至少 $2/3$，分到 $p-1$ 个 targets。也可只取 $1/(2p)$。

对每个 $M$ 可重选两个参数组 $2<d_q<3,\ 0<d_q z_q\le1/4$ 和 $l_p,w_p,v_p\ge0$，和为 1。下文仅用 P189 各版本共同蕴涵的四式
$$
 \begin{split}
 \sum_{D_p=D,\,p\in\mathcal B}(w_p+v_p)&\le U_0(D),\\
 \sum_{D_p=D} w_p\,\frac D{H_p}(H_pW_p)^{1/d_q}&\le U_+(D),\\
 \sum_{\mathcal L_M}v_p W_p&\le10^{-6},\\
 \sum_q\left(\sum_{p\in\mathcal L_M:q_p=q}l_p/H_p\right)^2&\le .044 .
 \end{split}                                                     \tag{C0}
$$
$\mathcal B$ 简记阶对满足 (D5)，前两式只在 $\mathcal L_M$ 计。第一式在原版靠 $\mathcal B$ 上 $v=0$，在放宽版由原文直接给出。第三式丢去至少为 1 的因子，末式由 (D8) 丢正项并用 (9) 下界。**只知道 (D8) 最后一行时，本篇结论不能应用。**

**P-WALL-07 · NEGATIVE STRUCTURAL。**

1. $\mathrm D_4$ 迫使在 $S(X,1)$ 中除 $o(|S|)$ 外，$H_p>p^{.6282}$，**包括端点**。还强制 $S^*$ 中反例的倒数和收敛。若非零价格直接取 $1/H$，对应端点为 $.698$。
2. $\mathrm D_{\rm opt}$ 迫使
$$
 \sum_{\substack{p\in S^*\\ H_p^2/W_*(p)\le 2p^t}}\frac1p<\infty,
 \qquad\text{特别地}\quad
 \sum_{\substack{p\in S^*\\ H_p\le p^{.547}}}\frac1p<\infty.          \tag{C1}
$$
在第一和上再要求 $W_*(p)\ge p^{-1+\epsilon}$，固定 $\epsilon>0$，则例外在 $S(X,1)$ 的比例趋零。因此用实际非零最大值时，对 $H_p\le p^{.547}$ 的标签，除相对整个 $S$ 的密度零例外外必须有 $w_{p,+}^c<p^{-1+\epsilon}$，任意固定 $\epsilon>0$。对全部四类取有限并即可。
3. 两个版本都要求 $\mathcal B$ 内 $H_p\le p^{.698}$ 的标签在 $S(X,1)$ 中占比趋零，且在 $S^*$ 上倒数和收敛。并未证明 $\mathcal B$ 占正比例。

所有结论均为判据的必要条件，不是对 (N) 的逆推。下面给出数值常数。

## 2. 按 top 汇总所有 $D$ 的容量（P-WALL-06 · PROVED）

对 $j=0,+$，固定该组的 $q,d=d_q,z=z_q$，有
$$
 \sum_{D\text{ 奇},\ P^+(D)=q}\frac{U_j(D)}D
 \le q^{-1/d}(\log q)^{-2/d}.                                   \tag{C2}
$$
从 [TWO_CAPS (D2)](../n-tail-20261213/TWO_CAPS.md) 看，写 $D=rq^\nu$，$\nu\ge1$。求和 $\sum q^{\nu(z-1)}$ 恰好抵掉 $q^{1-z}-1$。于是只需
$$
 P_j(q)\ge
 \left(\prod_{3\le\ell<q,\ \ell\ {\rm prime}}(1-\ell^{z-1})^{-1}\right)^d.     \tag{C3}
$$
因为 $c_d=(d-1)^{d-1}/d^d\ge1/27$，而 $27\cdot10^{-6}(1-\delta_q)(10^{-5}\delta_q)^{d-1}\le1$。

逐个素数 $\ell$ 作证明。截到 $0\le a\le n$，取随机整数 $V\in[0,n]$，$\Pr(V\ge a)=I(\ell)\ell^{-a}$ 对 $1\le a\le n$，$I(\ell)=(1-\delta_\ell)^{-1}\le2<\ell$。令 $X_a=\ell^{az}\mathbf 1_{V\ge a}$，$J=\sum_a X_a$。则 $\mathbb E J\ge\sum_{a=0}^n\ell^{a(z-1)}$。$P_0$ 局部截断正是 $\mathbb E J^d\ge(\mathbb E J)^d$。

对 $P_+$，用 [REAL §1 (R1)](../n-tail-20261213/REAL.md) 证明中的纯 Hölder 不等式，取 $\theta=d-2,\ b=1-\theta,\ h_{ac}=\ell^{z\theta\max(a,c)}$。具体地，按 $X_a/J$ 独立抽三次，设三个 pair 权之积为 $K$。Hölder 和对称性给
$1\le (\mathbb E h_{ac})^b(\mathbb E K^{-b/(3\theta)})^\theta$
（先将三权的几何平均换为算术平均）。乘 $J^{2b+3\theta}=J^d$，再对 $V$ 用 Hölder。乘积中指标联合期望为最大指数 $m$ 的尾概率，所以两项恰为 (R3) 的局部截断 $Z_{2,\ell}^b Z_{3,\ell}^\theta$，下界 $\mathbb E J^d$。令 $n\to\infty$，非负项单调，得 (C3)。这也解释了为什么不能先把 $d$ 当作 3 再任意修改折扣 $(H W)^{1/d}$。

## 3. 同时保留 $q$ 和折扣中的 $d$

取 $X$ 使 $\log X\ge10^7$，$y=(2X)^\beta,\ L=\log y$。$S^*\cap(X,2X]$ 满足 $D>300001$（$9^h>p$），且 $p>C'$。确实 [DIRECT (C1)](../n-tail-20261213/DIRECT.md) 和 $C'$ 给 $C'\le\max(2\cdot10^9,5y^2,4y^2\log(2X))<X$，用 $4^i\le q^\nu\le y$。以下取任意 $M\ge2X$，单窗求和均限此 $S^*$ 窗。

对 $L\ge100$，有
$$
 \sum_{3\le q\le y,\ q\ {\rm prime}}\frac{(y/q)^{1/2}}{(\log q)^{2/3}}
       \le 32y/L^{5/3}.                                          \tag{C4}
$$
小于等于 $\sqrt y$ 者至多 $2y^{3/4}$。由 [EXCESS §3](../n-tail-20261213/EXCESS.md) 的 $\vartheta(u)\le8u/5$，分开 $\sqrt u$ 前后得 $\pi(u)\le5u/\log u$。对 $q>\sqrt y$，先提出 $(2/L)^{2/3}\sqrt y$，余下由分部求和至多
$5\sqrt y/L+(5/L)\int_{\sqrt y}^y u^{-1/2}\,du\le15\sqrt y/L$。
用 $15\cdot2^{2/3}<24$ 和 $L^{5/3}\le e^{L/4}$ 即得。

记
$$
 f_y(H,W)=\frac{\min\{(yHW)^{1/2},(yHW)^{1/3}\}}H .
$$
(C0) 第二行按 $D$ 除，使用 (C2)，每个 $q$ 乘 $y^{1/d_q}$。由 $\min(s^{1/2},s^{1/3})\le s^{1/d_q}$ 及 $1/3<1/d_q<1/2$，得 $\sum w_p f_y(H_p,W_*)\le32 y/L^{5/3}$。另有
$$
 \sum l_p/H_p\le\sqrt{.044\pi(y)}\le\sqrt{y/L},\qquad
 f_y(H,W_*)\le y^{1/3}/H .
$$
所以 $l$ 对该和的贡献至多 $y^{5/6}/\sqrt L\le y/L^{5/3}$，由 $L^7\le e^L$。同时对零组逐轮用 (C2) 及 $q^{-1/d_q}\le y^{-1/3}(y/q)^{1/2}$。于是
$$
 \sum (l_p+w_p) f_y(H_p,W_*)\le\frac{33 y}{L^{5/3}},\qquad
 \sum_{p\in\mathcal B}\frac1{D_p}\le\frac{33 y^{2/3}}{L^{5/3}}.     \tag{C5}
$$
后一式把 $l_p/D_p\le l_p/H_p$ 加回，仍只用 $L^7\le e^L$。至此只用了 $q$ 的个数和 Euler 乘积。没有假设 $w$ 份也在付二次项。

## 4. 哪些标签只能靠 $v$ 付费

令 $E$ 为 (C1) 第一和的素数集，$x=H/p^{1-\beta},\ s=pW_*,\ u=p^\beta/y$。则 $x^2\le2s$，$s\ge1/2$，$u\ge1/2$。
$$
 \frac{p f_y(H,W_*)}{y}
        =\min\{(us/x)^{1/2},(u^2s/x^2)^{1/3}\}\ge1/2.
$$
第一项用 $2s\ge\max(1,x^2)\ge x$，第二项直接。故
$$
 \sum_{p\in E\cap(X,2X]}(l_p+w_p)/p\le66/L^{5/3}.                \tag{C6}
$$
在 $v$ 份，若 $W_*\ge p^{-1+\epsilon}$，该窗 $\sum v_p/p\le10^{-6}X^{-\epsilon}$。若只知 $1/(2p)$，则在**任意有限个连续二进窗上合计**至多 $2\cdot10^{-6}$。证明是选同一个 $M$ 大过全部窗，在所选同一解上同时用 (C6) 和 (C0) 第三行。最终左端 $\sum 1/p$ 不依赖分配，才让窗数趋于无穷。右端收敛，因为 $\sum_{j\ge j_0} (j+1)^{-5/3}\le (3/2)j_0^{-2/3}$。这证明 (C1)，第二个集合包含在第一个内。凡有单窗 $O(L^{-5/3})+O(X^{-\epsilon})$ 时，再乘 $2X$ 并和 (P7) 比较即得密度一结论。

- 取 (D4) 时，$W_p\ge H^{-4/3}$。行界满足；第三幂项用 $hg\le H^2$；平方根项在 $H^4\le p^3$ 时用 $\sqrt p/(hg)$，否则用 $1/p$。取 $W_*=W_p$。若 $H\le p^{.6282}$，则 $H^2/W_*\le H^{10/3}\le p^t$，且 $W_*\ge p^{-.8376}$。可用 $\epsilon=.1624$。取行价同理，$H^3\le p^t$ 给 $.698$。
- 对 $\mathcal B$，(D5) 给 $D/H\le C_0=\prod_{\ell\le2\cdot10^9,\ \ell\text{ 素}}\ell^{31}$，是固定有效常数。若 $H\le p^{1-2\beta/3}$，则 $1/p\le 2C_0 y^{-2/3}/D$。用 (C5) 第二式即可。未声称相对于 $\mathcal B$ 自身的比例。

**范围。** 在一般 $W_*$ 下，(C1) 相当于对 $X=2^j$ 的反例相对量 $b_j=\#(E\cap(2^j,2^{j+1}])j/2^j$ 有 $\sum b_j/j<\infty$。不能只据此写 $b_j\to0$，例如 $b_j=\mathbf1_{j=2^n,\ n\ge1}$。这只是标量限制的例子。对每个固定比例的无条件结论另见 [SOURCES §2](SOURCES.md)。未给 $S_{\rm two}$ 的证明，也没有修改原判据。

## 5. 数值检查（P-WALL-06、07）

本目录运行 `python3 -I -B -S code/caps.py`。对 $8$ 个 $\ell$、$5$ 个 $\theta$、$3$ 个有理底数（含 $z=0$ 连续端点）、$3$ 个 inflation、$4$ 个截断共 1440 组，直接按 (R3) 枚举全部二元和三元，并对 (C3) 的有限形式清幂比较。另在 3200 个有理点核 (C6) 前的两个下界。检查 (C4) 两端点 $L=100$ 后用对数导数。

下表另取 $X<p\le\min(2X,X+16384)$ 中全部惰性素数，按 $p^{.453}$ 筛 $S^*$。最后一列还要求 $D>300001,\ p>\max(2\cdot10^9,5q^2,4q^{2\nu}\operatorname{bitlen}(p))$，仅是进入 $\mathcal L_M$ 的充分检验。各例验证 (D4) 下限的整数不等式及零目标公式，未在实际素数上假设存在 (C0) 分配。

|$X$|惰性|$S^*$|其中 $3\mid p-1$|其中 $h=g$|其中 $H\le p^{.6282}$|通过充分检验|
|---:|---:|---:|---:|---:|---:|---:|
|$10^4$|517|80|60|35|1|0|
|$10^6$|593|124|76|66|0|0|
|$10^{10}$|362|80|42|42|0|42|
|$10^{12}$|303|72|39|45|0|40|
