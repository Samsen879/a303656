# 按分裂模数和剩余商分别给权

## 1. 条件定理（P-GRH-85、120 续）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

仍取原 D-CRIT (12)、schedule C、固定的一个 parity、目标预定一次、全部新旧试验的同一历史。按 [FIVEFACTORS §1](FIVEFACTORS.md)，$j\ge 2^{262},\ X=2^j,\ L=\lfloor\log_2j\rfloor$，只数 $X<p\le2X,\ p\equiv3\bmod4,\ D>300001$。令 $\lambda=\log_X$，$M=(p-1)/2,\ C=M/D$，两型分别取
$$
        Y_0=C,\qquad
        Y_1=\max(C,\min(A,(A^2 B^2/M)^{1/3})),\qquad
          y_i=\lambda Y_i, \quad i=0,1,
$$
$A\le B$ 为两个排序后的半指标，$k=AB/C^2,\ n=M C/(AB),\ D=nk$。本篇保留 $n$ 指两阶的最大公约数。$b=L-9-\lceil\log_2(L+1)\rceil$ 同 (996)。以下仅在 (1019) 和 (1020) 使用 GRH，使用点各自列在 §2。

**两项输入。** 正整数均取奇数。

* 对每个 $m\le X$ 指定任意非负数 $\pi_m(a)$，$\sum_{a\le X}\pi_m(a)\le1$。这里的下标很重要，$a$ 的分配可随已知的 $m$ 改变。
* 对每个 $m,a$ 指定不超过 $4\tau_{256}(m)$ 个加法子群 $W\le(\mathbb Z/m)^2$，$\tau_s$ 为有序 $s$ 因子分解数。可以取所有分轴分裂的子群 $\langle(m/u,0),(0,m/v)\rangle,\ [u,v]=m$，有 $\tau(m^2)\le\tau_3(m)$ 个。也可另加按每个素数幂最多 256 个给定的本原向量拼出的循环子群。指定时允许参考整个窗的有限表，不能在相同 $m,a$ 处对每颗各自重新分配一整份。

在一颗上试验 $ma\mid M$ 且 $(9^\alpha25^\beta)^{(p-1)/m}=1\bmod p$ 对 $(\alpha,\beta)\in W$ 全成立。写
$$
 \begin{split}
 H&=|W|,\quad U=\min(H,\sqrt X/(ma)),\\
 G&=\max\left(1,U^{1-1/b}j^{-2^b/b},
                       H\mathbf1_{ma H\le X^{.415}}\right).
 \end{split}
$$
若有任一合格试验使
$$
        \boxed{\qquad
         j^{9000}Y_i\le \frac{a\pi_m(a)}{I(a)}\,G,
        \qquad}                                                               \tag{1017}
$$
可将此类型从 (336) 另付。只用 $G=1$ 的版本不需要本篇 GRH。允许至多 $j$ 套不同的分配和子群族同时取并，全部价格合计小于 $2^{-500}$，在 [FRONT §3.2](FRONT.md) 最后项内。

不同于 [INDEXSCALE (451)](INDEXSCALE.md) 的两套固定分配，这里在每个分裂模数已知后才指定其余因子的分配，并且只对额外的分裂条件损失 Hölder 指数。$I(a)$ 是允许给同一个 $a$ 更多初始权重的原因。取 $m=1$ 时特别适合直接控制阶的重复因子，取 $m>1$ 时允许把同样的因子与两轴分裂和混合方向一起计算。无需先选 (998) 的低位见证 $d$。

## 2. 证明

$P_p(i)$ 记原历史下轮 $q$ 取 Haar 的单颗相应类型平均比例。[FIVEFACTORS §2](FIVEFACTORS.md) 及 (924) 前的一次价格给
$$
                 5\kappa_q P_p(i)\le 35 I(D)Y_i/X .
$$
这里对任一固定非零目标都适用。固定 $m,a,W$，$ma\le X$，满足试验条件的素数成集 $\mathcal P$。令 $R=M/(ma)$。$R$ 两两不同，$I(D)\le I(m)I(a) I(R)$。要证
$$
         \sum_{p\in\mathcal P} I(R)G
                  \le 2^{14} j^{8192} X/(ma).                                  \tag{1018}
$$
$G$ 的第一项直接用 $\sum_{R\le T}\tau(R)\le T(1+\log T)$。余下两项的估计均在所有辅助模数不超过 $X$ 时使用，超过者的集合为空。

**一般分裂项。** 用 [SUBFIELD (253)、(255)](SUBFIELD.md) 首行，分母 $m$，模数 $ma$，子群 $W$。GRH 只取两族 $(ma,u,u),\ u\mid m$。次数为 $\varphi(ma)H\le X^3$。由 $ma/\varphi(ma)\le2j$，同 (1009) 估计，
$$
         \#\mathcal P\le\frac{2j X}{ma H}+16\sqrt X
                               \le \frac{18 j X}{ma U}.                        \tag{1019}
$$
在所有 $R\le X/(ma)$ 上作 (999) 同样的 $\tau^b$ 矩，得
$$
    \sum_{p\in\mathcal P}I(R)
       \le \left(\frac{X j^{2^b}}{ma}\right)^{1/b}
                        \left(\frac{18 j X}{ma U}\right)^{1-1/b} .
$$
因此 (1018) 的第二项部分有 $18j$ 的系数。没有对 $R$ 的每个约数另付一次 $\sqrt X$。

**小模数项。** 在 $ma H\le X^{.415}$ 时，按 DENSE §2.1 的单位大小递减法给 $R$ 选一个 $t\mid R,\ t\le X^{1/12}$，使 $\tau(R)\le 2^{12}\tau(t)^{12}$。用 (255) 两族 $(mat,u,u),\ u\mid m$，仍取分母 $m$ 和原 $W$。因 $\varphi(mat)H\le X^{.415+1/12}<\sqrt X/(60\log X)$，按 (923) 同样的常数得
$$
       \#\{p\in\mathcal P:t\mid R\}
                \le \frac{X}{H\log X\cdot\varphi(ma)\varphi(t)} .              \tag{1020}
$$
正整数 $t$ 的和 $\sum_{t\le X}\tau(t)^{12}/\varphi(t)\le j^{8192}$，因 $\tau^{13}\le\tau_{8192}$。用 $ma/\varphi(ma)\le2j,\ \log X>.69j$，所得系数 $\le2^{13}/.69$。连同前两项仍在 (1018) 之内。

最后将 (1018) 乘 $I(m)I(a)$ 和 (1017) 右边中 $G$ 以外的系数。对所有 $W,a,m$ 求和，因 $\sum_a\pi_m(a)\le1$，相应上界至多
$$
  2^{16}j^{8192} X\sum_{m\le X}\frac{\tau_{256}(m) I(m)}m
                         \le 2^{16}j^{8704} X.
$$
用 $\tau_{256} \tau_2\le \tau_{512}$，在素幂第 $i$ 次与第 $i-1$ 次的比上只需 $(1+255/i)(1+1/i)\le1+511/i$。两型、$j$ 套分配及所有窗用 $70\cdot2^{16}\sum_{j\ge2^{262}}j^{-295}<2^{-500}$。允许交叠，实际每颗只付一次。

## 3. 用剩余商的不同素因子分配权重

写 $\operatorname{rad}_{\bar S} a=\prod_{\ell\mid a,\ \ell\notin S}\ell$，$S$ 是指定的一组奇素数；空表即通常的 $\operatorname{rad}$。以下计数只用有限正和。$0<\xi\le1$ 时
$$
     \sum_{a\le X,\ 2\nmid a}\frac{I(a)}{\operatorname{rad}_{\bar S} a}
       \ \le\ X^\xi \exp(8/\xi)\prod_{\ell\in S}
                           \left(1+\frac2{\ell^\xi-1}\right).                  \tag{1021}
$$
给每项乘 $(X/a)^\xi$，展开 Euler product。$S$ 外每个局部因子至多 $1+2/(\ell(\ell^\xi-1))$，用 $\ell^\xi-1\ge\xi\log\ell$。所需 $\sum_\ell 1/(\ell\log\ell)<4$ 可直接由 $\int_1^\infty \sum_\ell\ell^{-s}\,ds$ 得到。先用有限多项，在 $(1,2]$ 被积式至多 $\log\zeta(s)\le\log(2/(s-1))$，前一不等式由有限乘积展开，后一条用积分比较。该段积分小于 2。第二段积分至多 $\sum_{h\ge2}h^{-2}/\log2<2$。取上确界足够。这里没有用 $\zeta$ 的解析延拓。

令 $T=\lceil\sqrt j\rceil$，用三种上界 $2^{h(S)}$：

* $S=\varnothing$，取 $\xi=1/T$，$h_0=14T$，因 $\log2>.69$。
* 仍取 $1/T$，若 $|S|\le T$，可用 $h_1=(L+20)T$。也允许任意 $S$，只要 (1021) 末积不超过 $2^{(L+6)T}$。
* 若 $|S|\le j/2^{20}$，用 $\xi=2^{-20}$ 及 $h_2=\lceil 2^{-15} j\rceil$。这里每颗末因子 $<1+2^{21}$。同样只须末积 $\le2^{22 j/2^{20}}$。

除直接用 $\pi_m(a)=2^{-h_0}I(a)/\operatorname{rad}a$，还允许对每个 $m,a_1$ 各选一个 $S_{m,a_1}$，同一套统一用 $h=h_1$ 或 $h_2$。取
$$
    \pi_m(a)=2^{-h_0-h}
     \sum_{a_1 a_2=a}
      \frac{I(a_1)I(a_2)}
      {\operatorname{rad}a_1\ \operatorname{rad}_{\bar S_{m,a_1}} a_2}.
$$
先和 $a_2$，再和 $a_1$，总权至多 1。**每个分解同时有效**，且不要求互素。因 $I(a_1a_2)\le I(a_1)I(a_2)$，令
$$
  E=\lambda\frac{a}{\operatorname{rad}a_1\ \operatorname{rad}_{\bar S_{m,a_1}}a_2},
  \qquad
   \epsilon_j=\frac{(L+40)T+10^4(L+1)}j<2^{-100}.
$$
若使用直接分配，取 $E=\lambda(a/\operatorname{rad}a)$。从此取 $\epsilon=\epsilon_j$，若用 $h_2$ 则取 $\epsilon=.000031$。这些常数均覆盖 $(9000\log_2j+h_0+h)/j$，第一种约定直接用 $h=0$。$\epsilon_j$ 的核算可取每个 $L$ 的 $2^L\le j$ 与 $T\le2\sqrt j$，所得上界递减。

对任一未付的类型，每组试验都有
$$
 \boxed{\begin{aligned}
       E&< y_i+\epsilon,\\
       E+\lambda U&<y_i+(y_i-E+1/512)/(b-1)+2\epsilon,\\
       E+\lambda H&<y_i+\epsilon\quad (ma H\le X^{.415}).
 \end{aligned}}                                                               \tag{1022}
$$
第二行由 $E+(1-1/b)\lambda U<y_i+\epsilon+1/(512b)$ 直接解出。举例，$m=1,\ a=D$ 得
$$
       \lambda\big(\operatorname{rad}a_1\
           \operatorname{rad}_{\bar S_{1,a_1}}(D/a_1)\big)
                  >1-c-y_i-\epsilon-1/j \qquad(a_1\mid D),\quad c=\lambda C.   \tag{1023}
$$
(961) 中零型取直接分配有 $\operatorname{rad}D>X^{.5-2^{-99}}$。另令 $a_1=Q,\ g=\lambda q$，则 $r=D/Q$ 在任一预先选定的 $|S_{1,Q}|\le j/2^{20}$ 之外仍有 $\operatorname{rad}_{\bar S_{1,Q}} r>X^{.499968-g}$。取 $a_1=Qd$ 时，同式允许按 $Qd$ 指定要排除的素数。这里是每一套指定对应一套删除。不能在见到剩余者之后对同一 $m,a_1$ 逐颗指定不同的 $S$ 却只用一次预算。

## 4. 零型的整颗限制，无须先选低位方向

沿用 [TWOWINDOWS (961)](TWOWINDOWS.md)，$f=\lambda Q,\ g=\lambda q$，且 $c\le.25+2^{-200}/(L+1)^2$。[TOPLINES (758)](TOPLINES.md) 每个 $(q,\ell)$ 的本原向量表可另按 $Q$ 选择，最多 256 个。取
$$
      K=(K_p,r),\qquad
      V=\prod_{\ell\mid r/K}\ell^{\lfloor v_\ell(r/K)/2\rfloor},
                       \qquad T_0=K V .
$$
这个 $K$ 可特别取 $(k,r)$。则
$$
   \boxed{\quad t\mid T_0\ \Longrightarrow\
        \lambda t\notin[\, .251037-f+g,\ .248963-g\,].\quad}                   \tag{1024}
$$
与 [DIRECTIONGAP (1011)](DIRECTIONGAP.md) 区别在于没有 $z$，不付按 $d$ 选择方向的费用，但 $K$ 只允许用预选的表。两条可同时用。在 (1004) 的大 $d$ 支上 (1011) 为空，本式有时非空。

事实上取 $u=(K,t),\ v=t/u$，逐素数有 $v\mid V$，所以 $uv^2\mid r$。将 $m=u,\ a=Q v^2$ 送入 (1017)。对 $u$ 的每个素幂 $\ell^i$ 存在一个所列的本原向量，其混合阶整除 $D/\ell^i$。用 CRT 组成一条模 $m$ 的本原循环子群 $W$，便有 $H=u$ 和 §1 的分裂。这组允许的子群在 $m,a$ 已知时即可给出，因为 $Q$ 是 $a$ 中最大素因子的整个幂。每个素幂 256 选一，总数 $\le\tau_{256}(m)$。直接分配有 $E\ge f-g+\lambda v$，于是
$$
      \min(f-g+\lambda t,\ .5-g-\lambda t)
             \le E+\lambda U <.251037
$$
用 (1022) 第二式，$E\ge0,\ b\ge244$。这证明 (1024)。

当 $f\ge3g+.002074$，尤其 $v_q(D)\ge4$ 且 $f\ge.008296$，区间长度至少为 $g>0$。右端为正，因为 $f\le c+\epsilon_j+g$（对 $a=Q,m=1$ 用第一式）且 $2g\le c+\epsilon_j-.002074$。从 1 开始逐个乘入素因子，步长至多 $g$，可知
$$
                          T_0<X^{.251037} q/Q .                               \tag{1025}
$$
这也说明在 (1024) 的左端为非正而右端非负时根本没有剩余者。

## 5. 非零型两种配置中最大公约数的平方因子

用 [DENSE (987)–(989)](DENSE.md) 的记号，类型为 1，$x=y_1\le.201$。沿用 (950) 已有约束，$s$ 为小因子之积，$\eta=\lambda s$，$\rho=(\lambda M+3x)/2$，$\Delta=2^{13}(L+1)/j$，$w=s\max b_i$ 按两轴实际分配为 $uv$，$m=[u,v]$。$w$ 为最大的组带上 $s$，故
$$
   \lambda m\le\lambda w<x+\Delta,\qquad
      \lambda w\ge \rho/4+3\eta/4\ge x-5(x-.2)/8+3\eta/4-1/(8j).
$$
$\ell_i$ 保留 (950) 的各大素因子，$n=(h,g)$ 沿用 §1 中的两阶记号（本节不用 §4 的 $g=\lambda q$）。令 $V_n$ 为 $n$ 的最大平方约数的正平方根。

### 5.1 唯一可能的大平方因子

**II（共同一颗另三颗）必有 $V_n<X^{.001462}$。I（八颗）或有同一上界，或必有**
$$
 \boxed{\begin{gathered}
    q\mid k,\quad V_n=\ell_* V_0,\quad
        \ell_*\ \text{为素数},\quad \ell_*^2\Vert n,\quad
        X^{.097163}<\ell_*<q,\quad V_0<X^{.001462},\\
         \lambda\ell_*+\max_i\lambda\ell_i<x+\epsilon_j .
 \end{gathered}}                                                              \tag{1026}
$$
这里 $q$ 只能是 $k$ 中八颗之一。

对每个 $t\mid V_n$，取 $a=t^2$。因 $m\mid [A,B]=M/n$，有 $ma\mid M$。取分轴子群 $H=w$，在直接分配中 $E\ge\theta=\lambda t$。由 (1022)
$$
   \min(\lambda w+\theta,\ .5-\lambda m-\theta)
                     <x+.000836.                                              \tag{1027}
$$
这里用 $(.201+1/512)/243+2\epsilon_j<.000836$。所以每个 $\theta$ 均避开闭区间 $[.001462,.097163]$，两端各有至少 $.000001-\Delta-1/j$ 的余量。II 另取 $m=\ell_0,\ H=\ell_0^2$ 的两轴子群，$\lambda H>.1976,\ \lambda m<.101$，则 $[.0043,.151]$ 也禁。II 有 $2c\le\lambda(s\ell_0^2)< x+\Delta$，故 $\lambda n=\tfrac12\lambda M+c-\tfrac32 x<.300001$，已排除全部其余可能。

I 有 $c\le\eta/2\le5(x-.2)/12+\Delta$，故 $\lambda n<.200001$，用 (988) 的 $x>.2-2\Delta$。若 $V_n$ 超出小端，逐个乘入素因子，必有一颗指数 $>.097163$（每颗本身也须避开禁区），只容一颗，不能在 $n$ 出现三次。去掉它后 $V_0$ 也须避开禁区，所以 $V_0<X^{.001462}$。由 $q\Vert D$ 得 $\ell_*<q$。若 $q\nmid k$ 则 $q\ell_*^2\mid n$，与 $\lambda q>.099$ 矛盾。另取 $m=H=\max_i\ell_i$ 的单轴分裂和 $a=\ell_*^2$，则 $\lambda(maH)<2\cdot.1011+.200001<.415$。用 (1022) 第三式即证最末一项。

### 5.2 去掉例外后的强界

令 $n_0=n$，仅在 (1026) 取 $n_0=n/\ell_*^2$。对每个 $m$ 预先指定 $S_m=S_{m,1}$，满足 (1021) 后的 $h_1$ 条件，特别可取至多 $\lceil\sqrt j\rceil$ 颗素数的任意表。用一套两级分配，$a_1\ne1$ 时可取空表。则对 $w$ 所定的 $m$，
$$
  \boxed{\quad
        \lambda\frac{n_0}{\operatorname{rad}_{\bar S_m}n_0}
                <5(x-.2)/8-3\eta/4+\epsilon_j+1/(8j).
           \quad}                                                             \tag{1028}
$$
并且若有 (1026)，必有 $\ell_*\notin S_m$。这约束全部重复次数之积，未付时既使 $S_m$ 取空表，上界在 $x=.201$ 也小于 $.000626$；对非空表，表内每个素幂从第一次起就包括在内。

取 $a$ 为 $n_0$ 中所有表内素幂与所有表外次数至少 2 的整个素幂之积，$a_1=1$。则 $\operatorname{rad}_{\bar S_m}a\le V_0<X^{.001462}$，无例外取 $V_0=V_n$，且 $E$ 正是 (1028) 左侧。由 (1022) 第二式，
$$
   \min(\lambda w+E,\ .5-\lambda m-\lambda\operatorname{rad}_{\bar S_m}a)
                                  <x+.000836 .
$$
第二项 $>.297$，因而 $E<.001462$，$\lambda a<.002924$。现在 $\lambda(maw)<2(.201+\Delta)+.002924<.415$，用 (1022) 末式即证。若 $\ell_*\in S_m$，可先取 $a=\ell_*^2$，使 $E>.194326$，且第二项仍 $>.297$，矛盾。

在 I 的例外情形还可用较小的分裂模数 $m'=[u',v']$，其中 $u'v'=s\max_i\ell_i$ 仍按实际分配。此时 $\lambda(m' n u'v')<2(.1011+.00084)+.200001<.415$，所以直接取 $a=n$ 还得
$$
        \lambda(n/\operatorname{rad}_{\bar S_{m'}} n)
                 +\eta+\max_i\lambda\ell_i <x+\epsilon_j .                     \tag{1029}
$$
此式也适用于没有例外的 I。允许 $m,m'$ 使用同一套分配中的不同表。若等号右侧改用 $\epsilon=.000031$，(1029) 允许 $h_2$ 的表。

## 6. 有限检查及没有解决的部分

~~~sh
python3 -I -B -S code/outsiderad.py | cmp - code/receipts/outsiderad.txt
~~~

程序用有理数核对指数和预算，以 62500 个有序对组成两级分配，截断后有 971 项，其中 114 项两因子不互素。对 fibrekit 给出的 $7\le p\le100000$ 的 4807 颗惰性素数，逐颗检查 $K=(k,r)$ 的 (1024) 分解，枚举两个半指标的约数对，取 $a=1,n$、(1028) 的整幂积或 $n$ 的任意平方约数。20589 次试验中 1220 次 $(m,a)>1$，9076 次满足小模数大小限制。共 10183 个 $j,m,a,u,v$ 格，536 格有多颗。小模数 $m\le19$ 时另逐个检验了 8130 个子群的全部元素。这里对实际标签核对分裂条件、$R$ 的互异性、截断约数的上界以及整幂分解，不把大窗不等式用于小窗。

(1022) 的第二个分量会在 $ma$ 太大时受 $\sqrt X$ 误差限制。特别地，(1026) 的例外不能用 $w$ 和 $\ell_*^2$ 同时获得足够的增益。$n$ 无重复因子时，直接取 $a\mid n$ 的 $E$ 总为 0，必须另找可预选的小集合，或利用子表之间的相关性。这里没有给出 (336) 的全尾费用。
