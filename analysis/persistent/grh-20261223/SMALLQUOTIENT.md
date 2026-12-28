# 分裂以后只筛阶的公因数

## 1. 两处起点（P-GRH-120 续 · CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

在 [TWOWINDOWS §1](TWOWINDOWS.md) 的全部条件下，仍然只对同一新旧历史按 (933) 作首次越线检验。取 $X=2^j,\ V=\log X,\ L=\lfloor\log_2 j\rfloor\ge262,\ k_L=\lceil\log_2(L+1)\rceil,\ \lambda=\log_X$。保留 (950) 的两类及行号 $r=2,1$，用 $r_p$ 指 $D$ 除去整个 top 幂。将 (960) 的两行和 (961) 的平衡分支**替换**为下式。其余付款不动。

* 非零型在 $x=\lambda Y\le.201$ 内，余下的八颗或共同一颗另三颗，分别有
$$
        \boxed{\quad x>\frac15+\frac{8(rL-2k_L-c_r)}{5j},
                \qquad c_2=144,\quad c_1=132.\quad}                            \tag{1048}
$$
  在 $L=262$，分子增量分别为 $579.2,179.2$，在 $L=512$ 为 $1376,576$。故整个 $j\ge2^{262}$ 段，未付非零型一律有 $Y>X^{1/5}$，不要求它先属于某一行。此处检验内积 $<2^{-96}$。
* 零型把 (961) 中的宽度改为
$$
       \boxed{\quad c=\lambda C\le\frac14+w,\qquad
                   w=\frac{2^{-94}}{(L+1)^2}.\quad}                            \tag{1049}
$$
  仍只有 $C=\ell a,\ \ell$ 为素数，$\lambda\ell>.248947,\ \lambda a<.001053,\ P^+(p-1)<X^{.252107}$。平衡分支内积 $<2^{-53}$。此改动也可用于 (1003)–(1016) 及 (1024)。没有排除这一颗大素数。

GRH 前置用途和两域分别同 [OUTERSHAPE §1](OUTERSHAPE.md)、[ZEROFRONT §§2–3](ZEROFRONT.md)。新增只在 (940) 使用本篇两域 $(mt,u,v)$，$t$ 为正奇数、$t\le e^{H/A_*}$ 且 $P^+(t)\le e^{H/g_*}$，$m,u,v,H,A_*,g_*$ 分别见 §§2、4。代入的 (1041) 本身不需要 GRH。

## 2. 两种非零型的商

用 [TWOWINDOWS §2](TWOWINDOWS.md) 直至 (962)，以 $(8/5)(rL-2k_L-c_r)$ 改写 $b_{r,L}$，仍有 $b_{r,L}\le4L$。只在 $x\le.2+b_{r,L}/j$ 上计价。沿用 $P=AB=s\prod b_i,\ b=\max b_i,\ Y^3=P^2/M,\ C=(A,B),\ D=kn,\ k=P/C^2,\ n=M/[A,B]$。固定 $uv=bs$，按 9、25 分轴，$u\mid M/h,v\mid M/g,\ m=[u,v]$。从小因子恢复 $s=a_1a_2$，令 $d=[a_1,a_2]$。有
$$
    .096<\lambda m\le\lambda(uv)<.200001,\qquad m n\mid M.
$$
不要求 $m,n$ 互素。$k$ 的小素因子部分是两轴小素因子指数差绝对值给出的整数，故整除 $d$。$r_p$ 必整除 $d n B_p$，其中 $B_p$ 取 $k$ 里除 $q$ 外所有来自四个大组的素数的乘积。按 (950)，$r=2$ 时至多 8 颗，$r=1$ 时共同的 $\ell_0$ 不在 $k$，另三颗中的最大者是 $q$，故只有 2 颗。均超过 $X^{.096}$。

按 [MARGINAL §2](MARGINAL.md) 取 $N_p=n,\ b_{\rm fixed}=d,\ w_p=1$。由 (950) 与 [OUTSIDERAD §5](OUTSIDERAD.md) 对 $\lambda n$ 的比较，取
$$
\begin{array}{c|c|c|c|c|c}
   r & H/V&A_* &g_* & w_{\rm count} & \log_2 K\\\hline
   2 & .200001&2.01&4&8&8\\
   1 & .300001&3.1&4&2&12
\end{array}
$$
具体地，$\lambda n=\frac12\lambda M+\lambda C-\frac32 x$，八颗用 $\lambda C\le5(x-.2)/12+\Delta_j$，另一行用 $2\lambda C<x+\Delta_j$，此处 $\Delta_j=2^{13}(L+1)/j$。均用 $x>.2-2\Delta_j$，不需要 (1048)。两行都有 $H\ge2^{80}$，$H/(g_*V)<.096$，且
$$
   \lambda(muv)+H/(A_*V)<.49999,\qquad 60V<X^{.00001}.
$$
$t\mid n$ 则 $mt\mid M$，故由 (940) 的两域 $(mt,u,v)$ 得 (1040) 的 $T=X/(Vuv\varphi(m))$。以 (1041) 和 $F_p=(21/8)Y$ 得
$$
 \sum_p(M/Y)P_p\le K\,2^{w_{\rm count}} I(d)^{3/2}\sqrt d\,
                \frac X{Vuv\varphi(m)} .                                      \tag{1050}
$$
左边只数本行本窗这一个 $u,v$ 的子集。只需筛 $n$，其余大因子的轴分配不用计入此式。

## 3. 小因子的常数与总价

保留 (963) 左侧的 $I(d)^2$。在原证明首步按指数求和时保留 $I(t)$，上界变成
$$
  \prod_{t\ {\rm odd\ prime}}
       \left(1+\frac{2I(t)^2t}{(t-1)(1-t^{-3/4})(t^{5/4}-1)}\right)<2^{10}.    \tag{1051}
$$
取 $Q=2^{96}$。对 $t\le2^{20}$，用 $\lfloor Qt^{1/4}\rfloor/Q$ 代换三次幂与五次幂所用的四次根。局部增量变大，逐乘后上取到 $1/Q$ 的倍数，得 $<219$。其余各项增量小于 $9 t^{-5/4}$，整个尾段乘积小于 $\exp(36/32)<4$，用全体整数和的积分。

$m/d$ 的素因子有至多两颗，均超过 7，故 $\varphi(m/d)\ge\operatorname{rad}(b)/2$。八颗的 $b$ 可以有四种轴分配，另一行 $b$ 若为平方须两轴都有，若为单颗至多两种。用 $5\kappa_q/M\le40/(3X)$，$40/(3V)<20/j$，将 (1050) 按 (962) 收费。把 $I(d)^{3/2}$ 放到 $I(d)^2$，再对 $b$ 用 (964) 和 $r=1$ 的对应上界。每窗每行价格小于
$$
             2^{a_r+5b_{r,L}/8}\,j^{-1-r},\qquad a_2=54,\quad a_1=43.
$$
从左至右逐列为 (1050) 的 $K2^{w_{\rm count}}$、$20$、$\varphi$、$2^{1/8}$、轴分配、(1051)、(964)，以二为底的上界和分别为 $16+5+1+1+2+10+19$ 和 $14+5+1+1+1+10+11$。按 $L$ 合计每行小于 $2^{a_r-c_r}/262<2^{-97}$。$rL-2k_L-c_r$ 在 $L=262$ 以后只可能在二幂处下降 1，而各次跳后值递增且首次跳后已高于起点。这证明 (1048)，其中 $x>.201$ 时 $x>.2$ 自明。

## 4. 零型

以 (1049) 的 $w$ 重用 TWOWINDOWS §3 至 $u=\ell_1a$。仍有 $2^{16}(L+1)/j\le w<2^{-110}$，$\beta<.251052377$。对两颗平衡分支，$X^{.25-w}\le C\le X^{.25+w}$，$a<X^{.002}$，$.12<\lambda\ell_1\le\lambda u<.126$。在 (1041) 取
$$
           m=u=v,\quad N_p=D,\quad b_{\rm fixed}=B_p=1,\quad
       H=.751V,\quad A_*=6.25,\quad g_*=8,\quad w_{\rm count}=0 .
$$
$n$ 在这里不用，$r_p\mid D\le X^{.75+w}$。$t\mid D$ 时 $ut\mid M$，$.378+.751/6.25<.49999$，故 (940) 的两域 $(ut,u,u)$ 可用。由 (1041) 取 $F_p=C,\ w_p=1$，有
$$
    \sum_p D P_p\le 2^{35}\frac{X}{Vu^2\varphi(u)}.
$$
代入 [ZEROFRONT (917)](ZEROFRONT.md)，没有 $I(a)^2\sqrt a$，于是按该式后的 $2^{14}$ 计得
$$
          2^{49}\left(2^{-94}/262+6/2^{262}\right)<2^{-53}.                   \tag{1052}
$$
未付的单颗分支按 TWOWINDOWS §3 末段原式得 (1049) 余下三条界。后续 [ZEROCELLS §3](ZEROCELLS.md) 中 $4w<2^{-100}$，故 (1006)–(1009) 用 $3\xi,4\xi$ 的舍入仍可用，(1003)–(1005) 保持不变。[DIRECTIONGAP §1.1](DIRECTIONGAP.md) 及 [OUTSIDERAD §§3–4](OUTSIDERAD.md) 使用的 $c\le.25+w$ 也仍在舍入内，特别地 $2w+1/j+\epsilon_j<2^{-99}$。

在 [FRONT §3.2](FRONT.md) 的同一账本，第三项以 (1052) 代 (965)，$1.4/2^{20}+.00000007+2^{-209}+2^{-53}<.00000141$。末项以 $2^{-96}$ 代 $2^{-127}$，加上 ALIGN 的 $2^{-110}$ 和其余各个至多 $2^{-200}$ 的项仍小于 $2^{-90}$。

## 5. 重放

~~~sh
python3 -I -B -S code/smallquotient.py | cmp - code/receipts/smallquotient.txt
python3 -I -B -S code/zerocells.py | cmp - code/receipts/zerocells.txt
~~~

全部常数在有理数上核算。按 fibrekit 检查 $7\le p<125000,\ p\equiv3\bmod4$ 的全部 5894 颗素数。取小因子界 3、7、13、29、97，29470 次覆盖中 $d,n$ 有公因数 2475 次，外部乘积非平凡的表有 1417 张（此数只指 $B_p>1$）。再遍历两半指标的全部约数对，10732 次 $mn\mid M$ 中 1011 次不互素，遍历 $u\mid C$ 的 6312 次 $uD\mid M$ 中 122 次不互素。这些仅是代数及边界检查。
