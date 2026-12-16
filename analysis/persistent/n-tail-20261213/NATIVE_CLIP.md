# 按真实两阶的对数质量剪去高占用格

只读协作者提出按真实两阶分配子陪集阈值。本篇把同一颗素数在不同低位上的收费放回完整命中集合，分别处理稀少的高占用格与余下的普通格。所有 $p>5$ 为不同惰性素数，$h,g$ 为 $9,25$ 的真实阶，$w=(h,g),D=[h,g],\kappa=D/w$。本篇所有概率界允许任一 parity、任意固定 targets 和所有先前历史下新块密度至多 2 的升序整块过程。§1–2 的对数均为自然对数。

## 1. 完整周期上一次求和（P-NTAIL-359 · PROVED）

若 $z_p\ne0,\ \ln D\ge10000$ 且
$$
             \ln p\ge D^{1/6}\kappa^{1/3}
                  \exp(0.55\ln D/\ln\ln D),                      \tag{M1}
$$
则这些事件在任一有限面板上的实际并概率小于 $2^{-380}$。不需要 $p>(hg)^{2/3}$。同时可用 [NEWTON_BOX (U13)](NEWTON_BOX.md) 的测试，两批收费相加。举例，$h=g$ 时这里的主幂为 $D^{1/6}$。

**证明。** 写 $j-1\le\ln D<j$，$j\ge10001$ 整数。按 [SHORT_DIRECTIONS (L5)](SHORT_DIRECTIONS.md) 取 $Q=t=1,\ R=e^j$，本组所有不同素数共用格 $\mathbb Z^2$，合计
$$
                   \sum_p\ln p\le1000 e^{3j/2} .
$$
[MULTIPOINT (U4)](MULTIPOINT.md) 给完整周期 Haar 质量最多 $10^{10}j^6\kappa/(D(\ln p)^2)$。其中 $H=\max(h,g)\ge\sqrt D$，故该文取样数 $\lceil4\ln(2H)\rceil\le5j$。于是每单位 $\ln p$ 的代价至多
$$
      10^{10}j^6D^{-3/2}\exp(-1.65(j-1)/\ln j).
$$
实际密度代价 $2^{\omega(D)}\le e^{1.15j/\ln j}$，见 [UNIT_BOX §5.1](UNIT_BOX.md) 的阶乘界。总计每组至多 $10^{15} j^6 e^{-0.5 j/\ln j}\le j^{-32}$，因 $15\ln10+38\ln j<0.5 j/\ln j$ 在 10000 即成立，$j/(\ln j)^2$ 递增。故求和小于 $10^{-124}/31<2^{-380}$。未用 (U4) 估任何投影。

## 2. 分开两轴的异常数与三次矩（P-NTAIL-360 · PROVED）

定义真实的有限数表
$$
    P_{hg}=\sum_{\operatorname{ord}_p9=h,\ \operatorname{ord}_p25=g}\ln p,
  \qquad \alpha_{hg}=P_{hg}/D,\qquad \xi=h/w,\quad \zeta=g/w .
$$
$P_{hg}$ 在这里是对数和。$\xi,\zeta$ 互素，$\xi\zeta=\kappa$。固定 $(\xi,\zeta)$，写 $\alpha(w)=\alpha_{\xi w,\zeta w}$。对 $X\ge1$ 只取 $D=\kappa w\in[X,2X)$。有
$$
 \begin{split}
   \alpha(w)&\le4/\max(\xi,\zeta),\\
   \#\{w:\alpha(w)\ge\epsilon\}
             &\le44^4/(\epsilon^4\kappa^2)\quad(\epsilon>0),\\
   \sum_w\alpha(w)&\le 1000\sqrt X/\kappa .
 \end{split}                                                       \tag{M2}
$$
这里也可取任意子表。推论为对 $Y>0$
$$
 \sum_{\alpha(w)\ge1/Y}\alpha(w)^3
    \le 10^{10}\min\{Y/\kappa^2,\ X^{1/6}/\kappa^{5/3}\}.           \tag{M3}
$$

### 2.1 矩形的长宽

所有相应素数都整除 $G_{\xi,\zeta}(w)=\gcd(9^{\xi w}-1,25^{\zeta w}-1)$，给第一式。对任意 $m$ 个不同非负整数构成的 $T$，正整数 $a,b$ 满足 $ab\le m$，有
$$
 \sum_{t_1<t_2\in T}\ln G_{\xi,\zeta}(t_2-t_1)
 \le\left(\frac{\xi\ln9}b+\frac{\zeta\ln25}a\right)
       \sum_{t_1<t_2\in T}(t_2-t_1).
$$
这是 [DIFFERENCE §2 (D4)](DIFFERENCE.md) 用底数 $9^\xi,25^\zeta$ 的证明。为核替换，模每个素数幂的两底数生成群仍为原循环群的子群，每个差值对应的幂次赋值由生成元算，故 Vandermonde 整除保留全部重数。实处的底数仍乘法独立。取 $a\times b$ 个单项式，第一轴各重复 $b$ 次，3 处扣掉最小值后的每个间距系数至多 $\xi\ln9/b$ 乘该间距的跨越对数，第二轴同理；$ab<m$ 时对全部 $ab$ 元子集平均。这里不要求 $T$ 内各差值互素。

若 $m\ge4\max(\xi,\zeta)^2/\kappa$，则取
$$
          a=\lfloor\sqrt{m\zeta/\xi}\rfloor,\qquad
          b=\lfloor\sqrt{m\xi/\zeta}\rfloor,
$$
用向下取整损失至多二倍得到系数和 $\le12\sqrt{\kappa/m}$。

令 $k=\lceil40/(\epsilon\sqrt\kappa)\rceil,\ N=k^2-1$。若可能有命中，$10\max(\xi,\zeta)/\sqrt\kappa\le k\le44/(\epsilon\sqrt\kappa)$。任一 $[x,x(1+2/N)]$ 至多有 $N-1$ 个命中，否则选 $N$ 个并加 0 成 $T$。若正数之和为 $S$，正数内部的距离之和至多 $N^2(2x/N)/4\le S/2$，由逐间距最多 $N^2/4$ 对可见。此时 $m=k^2$，故 $\epsilon\kappa S\le18\sqrt\kappa S/k$ 矛盾。将 $[X/\kappa,2X/\kappa)$ 切为 $\lceil N/2\rceil$ 个等长区间，得到第二式。

第三式令 $U=X/\kappa$，非空时 $U>1/2$。取 $T=\{0,\ldots,\lceil4U\rceil\}$，$4U\le m\le8U$。若不满上述长宽条件，$U<\max(\xi,\zeta)^2/\kappa$，用第一式即得 $\sum\alpha\le12U/\max(\xi,\zeta)<12\sqrt{U/\kappa}$。其余情形每个 $w$ 至少出现 $2U$ 次，右端距离和为 $m(m^2-1)/6$，故 $\sum\alpha(w)\le12\sqrt\kappa m^{5/2}/(12U X)\le1000\sqrt X/\kappa$。这是 (M2)。

### 2.2 窄段和全部阶比的两种用法

从 $1/Y$ 起每次倍增下端，用 (M2) 第二式乘各段上端的三次幂，得到 $\sum_{\alpha\ge1/Y}\alpha^3\le16\cdot44^4 Y/\kappa^2$。再在 $\alpha=(\kappa\sqrt X)^{-1/3}$ 处分段，其下部分用 (M2) 的一阶矩乘截点的平方，上部用刚得到的估计，得 (M3)。若要只固定 $\kappa$，还需乘有序分解个数，至多 $\tau(\kappa)$。不可在同一个 $\kappa$ 下把所有 $(h,g)$ 当成同一比值。

### 2.3 数值反查

`python3 -I -B -S code/native_clip.py`。核对 (M1) 的指数常数，(M2) 中矩形首尾差 73105 次、长宽取整 6462 次。在 $5<p\le20000$ 真实惰性素数中取 $p^3>(hg)^2$ 者 103 颗，按 $(\xi,\zeta,\lfloor\log_2 w\rfloor)$ 分成 88 组。以 $0.69\lfloor\log_2 p\rfloor$ 代 $\ln p$ 作离散压力测试，逐项核对尾频计数、一阶矩及三次矩。这个小表未穷尽所有 $w$ 上的大素数。

## 3. 在给定低位上分开计费（P-NTAIL-361 · PROVED）

取 $D=Qr$ 如 [SHORT_DIRECTIONS §3](SHORT_DIRECTIONS.md)，$Q=q^\nu,\ q=P^+(D)$，记 $t$ 为两阶中较小的 $q$ 部，$t=1$ 也允许。必要时交换两轴，使两阶次序为 $Qu,tv$，$[u,v]=r$。本节只计非零 $z_p$。对 $d\mid r$ 置
$$
 A=(d,u),\quad B=(d,v),\quad i=u/A,\quad j=v/B,\quad
 m=r/d,\quad N=Qtij,\quad K=hg=ABN .
$$
$[A,B]=d,\ [i,j]=m$。给定模 $d$ 的低位后，条件分布在 Haar 下是两个大小 $Qi,tj$ 的陪集之积。整个环面上有 $AB$ 个互异的有序陪集对，每格 $N$ 个点，同一格可能由模 $d$ 的多个状态给出。只在完整环面数这 $AB$ 格，不把重复表示作互异陪集。

### 3.1 一颗素数的不同低位

任取 $\lambda=\lambda_{p,d}>0$。把格上命中数 $E_d$ 超过下式的格称为高占用格：
$$
       2(1+4N/p)+\lambda\sqrt{Qt/(AB)}.                          \tag{M4}
$$
标记该格上的所有命中点，所有 $d$ 的标记取并，余下命中集记 $F_p^*$。则每个 $d$ 所标记的完整 Haar 质量至多
$$
                512/(\lambda^2 Qt),                              \tag{M5}
$$
并且若该 $d$ 有高占用格，则
$$
          \lambda < 8 B_*,\qquad
          B_*=\sqrt{Qt AB}\,ij/N^{2/3}.
$$
证明如下。若有 $l$ 个这样的格，令其平均命中数为 $M_l$。[COSETS (C1)](COSETS.md) 对这些不同的陪集同时给出
$$
   M_l\le1+4\max((N/l)^{1/3},N/p),\qquad M_l/2<4(N/l)^{1/3}.
$$
第二式用 (M4)。于是 $lM_l<512N/M_l^2$，除 $K$ 即得 (M5)，$l\ge1$ 给 $\lambda$ 限制。这个证明只用固定的一个目标。删去其它 $d$ 标记的点只会减小格上的命中数。故在给定任意模 $d$ 低位时，$F_p^*$ 的条件 Haar 概率至多
$$
           2/N+8/p+\lambda/(\sqrt{Qt AB}\,ij).                    \tag{M6}
$$

用 (M2) 的实际阶对、一个实参数 $\sigma>0$，取
$$
 Z=\frac{mD}{\sqrt{Qt AB}\,ij},\qquad
 \lambda=(\ln p)e^{-\sigma}\max\{1,1/(\alpha_{hg} Z)\}.
$$
只对真实出现的标签定义，故分母非零。若 $r\le R$，则有
$$
 Z\le\kappa\sqrt{t/Q},\quad
 B_* Z^{2/3}\le R Q^{1/6}t^{-1/2},\quad
 \text{有标记}\ \Longrightarrow\
 \max(Z,\alpha_{hg}^{-1})\le
          \left(\frac{8e^\sigma RQ^{1/6}}{\sqrt t\ln p}\right)^{3/2}.
                                                                         \tag{M7}
$$
确实置 $z=d/\sqrt{AB}\ge1,\ z'=m^2/(ij)\in[1,m]$，则
$$
 \kappa=(Q/t)z^2 z',\quad Z=\sqrt{Q/t}\,z z',\quad
 B_*=\frac{r}{(Qt)^{1/6}z(m z')^{1/3}} .
$$
代入即得，末项用 $Z^{2/3}\max(1,1/(\alpha Z))\ge\max(Z^{2/3},\alpha^{-2/3})$。

### 3.2 给定早先模数 $L$ 后的平均

设 $R=e^n,\ n\ge1,\ Q\le e^{40n},\ W=1+n$，固定 $Q,t$ 和轴次，取 $R/e<r\le R$。给定模 $L$ 的低位，$q\nmid L$，令 $d=(L,r)$。按同一 $d$ 求和。记 $T_0>0$ 为所取标签的 $\ln p$ 下界。若 $T_0\ge e^\sigma R/Q$，则 (M6) 对**固定 $d$** 的总和至多
$$
         10^7 W^3 e^{-\sigma}\big(\max_{l\le R}\tau(l)\big)^2 .    \tag{M8}
$$
此处 $\tau(l)$ 是正约数个数。推导的每个加数均在 Haar 下。模 $L$ 给定后，模 $r$ 的条件分布就是相应模 $d$ 的均匀提升；取 $f_p$ 为 $F_p^*$ 在真实 top 新块的条件比例时，(M6) 估计的恰为 (L6) 所需的 Haar 条件均值。

* 对每个 $r$，全组素数整除第二轴底数的 $tr$ 次幂减一，故对数和 $\le4tr$。又 $ij\ge m=r/d$。所以 $\sum 1/N\le4 R/(QT_0)\le4e^{-\sigma}$。
* $p>D^2$ 时 $1/p<1/N$。否则若有一颗，则 $e^\sigma R/Q\le82n$。每个 $r$ 的不同 $p$ 均为 $1\bmod Qr$，总数 $\le4tr$，故按正倍数序号相加有
$$
      \sum_{r:d\mid r}\ \sum_{p:D_p=Qr,\ p\le D^2}1/p
          \le (1+\ln(4tR))W/(Qd).
$$
代 $Q^{-1}\le82n e^{-\sigma}/R$ 即够。
* 对最后一项把 max 放宽为和。固定 $A\mid d,i$ 时第一轴给 $\sum\ln p\le4Q A i$，故 $\sum\ln p/(Q A i^2)\le4\tau(d)W$，第二轴同样。作 Cauchy 得 $\sum\ln p/(\sqrt{Qt AB}\,ij)\le4\tau(d)W$。另一项扣掉 $e^{-\sigma}$ 后为
$$
          \sum_p\frac{\ln p}{m P_{hg}}
           \le W\big(\max_{l\le R}\tau(l)\big)^2.
$$
因为对固定 $r$ 只有至多 $\tau(r)^2$ 个阶对，每一对的分子和不超过分母中的原生对数和，最后收 $1/m$ 即可。

### 3.3 不作标记的另一界

同一参数及分组下，若 $p>K^{2/3}$，可以不删任何点，固定 $d$ 的条件概率和至多
$$
 \frac{320 W^2\tau(d)^2}{T_0}\ R Q^{-1/2}t^{1/6}.                \tag{M9}
$$
确实令 $M=R/d$，按 $A,B$ 及 $I\le i<2I,\ J\le j<2J$ 分组，$I,J$ 是 2 的非负整数幂，均不超过 $M$。两轴分别给每组的 $\sum\ln p\le16d\min(Q I^2,t J^2)$。单项条件概率由 (C1) 至多 $5(Qt IJ)^{-2/3}$。对数加权和因而至多
$$
  80R\min\{Q^{-1/3} M^{-1/3},Q^{-2/3}t^{1/3} M^{1/3}\}.
$$
第一项用 $\min(x,y)\le x^{1/3}y^{2/3}$ 再用 $J\le M$，第二项只用 $t J^2$ 和 $I\ge1$。取几何平均除以 $T_0$，共有至多 $4W^2\tau(d)^2$ 组，证毕。

### 3.4 有限压力测试

`python3 -I -B -S code/native_clip.py` 在 $5<p\le151$ 的惰性素数上逐 parity、非零目标、$d\mid r$ 检查 (M4)–(M5)，再取程序列出的 11 对 $(p,z)$ 至 6763，每个取所有四类。每次试 $\lambda=2^{-6},2^{-2},1,2,8$。46550 个投影与阈值组合中 7840 个两轴不同，80 个触发高占用收费。在 $3\le h,g<160$ 的所有奇阶对和 §2.3 的实际阶上，28056 个 $d$ 的分解均核实 (M7) 的代数式，156 个 $1<t<Q$。

## 4. 所有轮上的和（P-NTAIL-362 · PROVED）

沿用 [SHORT_DIRECTIONS §3](SHORT_DIRECTIONS.md) 的参数
$$
 a=\lceil\ln r\rceil,\quad A=2^s=2^{\lfloor\log_2\nu\rfloor},
 \quad j=\lfloor\log_2\lfloor\ln q\rfloor\rfloor,\quad X=2^j A .
$$
此处只考虑 $X<10a$，$n=a,\ b=\ln n\ge40$，故 $\ln Q<40n$。置
$$
 R=e^n,\quad W_0=n/(b-3\ln b),\quad
 \sigma=(\ln b+9)W_0,\quad E=\exp((\ln b+12)W_0),\quad
 \beta_q=1+\lceil\ln\ln q\rceil.
$$
取任意有限面板内所有或部分 $z_p\ne0,\ p>(hg)^{2/3}$，并满足
$$
 \begin{split}
 \ln p&\ge E\min\{ RQ^{-1/2}t^{1/6},\ \max(R/Q,\min(C_1,C_2,C_3,C_4))\},\\
 C_1&=(R^2/t)^{1/3},\qquad C_2=(R^2 q^{\mathbf1_{t>1}}/Q)^{1/3},\\
 C_3&=R^{1/2}Q^{1/6}t^{-1/3},\qquad
 C_4=R^{7/18}Q^{-5/18}\kappa^{4/9}.
 \end{split}                                                     \tag{M10}
$$
则每颗命中集可确定性分成两部分，一部分在真实过程中合计并概率 $<2^{-300}$，另一部分在每轮的条件新块并比例为 $\alpha_q^*$，有
$$
      P(\exists q:\alpha_q^*>10^{-8}/\beta_q^2)<2^{-300}.          \tag{M11}
$$
两者均对任意历史下新块密度不超过 2 的过程成立。后者的超支在揭示新块前可判。这与用 $\bar w=1/H$ 付费的 T 有别。

举例，$Q\ge R^{8/3}E^4$ 时该数值门槛自动满足。确实 $t\le Q^{3/4}$ 可用第一项，$t>Q^{3/4}$ 用 $C_1$。$\nu=1$ 只需 $Q\ge R^2 E^3$，因 $t=1,Q$ 分别用 $C_2,C_1$。两阶相等时 $Q\ge R^{7/5}E^{18/5}$ 已够，用 $C_4$。这几句均保留 $p>(hg)^{2/3}$ 和本节范围。

### 4.1 余下点的条件和

第一项通过就不标记，否则取首个通过的 $C_i$，按 §3 标记。用 (L6)，$f_p$ 为未标记命中点的真实新块比例，只读模 $r$ 低位。固定 $(q,n,s)$，置
$$
 k=\lceil32 b\rceil,\qquad
 \eta=10^{-12}(n+1)^{-2}(s+1)^{-2}(j+1)^{-2}.
$$
对每种 $\nu,t$、轴次和分支分别应用 (M9) 或 (M8)，$T_0$ 取 (M9) 所需的首项门槛或 $E R/Q$。由 $\nu+1\le2A$，含轴次的三元组至多 $4A^2$ 个，每个再分至多 5 支。用 (L13) 和
$$
       \max_{r\le R}\ln\tau(r)\le0.75 W_0.
$$
后者对 $\ell\le n/b^3$ 付 $(n/b^3)\ln(1+n/\ln2)\le2n/b^2$，大素数付 $\ln2$ 乘带重数个数 $\le W_0$，用 $2/b+\ln2<0.75$。给定 $L\le R^k$，各 $d$ 的数目按 (L13) 的 $U$ 控制。于是 (L6) 中的上界 $Z_{\rm cond}$ 满足
$$
 \ln(Z_{\rm cond}/\eta)\le
   (-9+4.7+1.5+0.71) W_0 +500+12b \le-1.2 W_0.
$$
这里 $A\le10n$，$\ln\eta^{-1}\le40+6b$，$500+12b\le0.1W_0$。无须截断全局公因数。由 Markov，每组超出 $\eta$ 的概率至多 $e^{-38n}$。每个 $n$ 有至多 $(2n+1)^2$ 对 $s,j$，每对至多 $e^{20n}$ 个 $q$。相乘后对整数 $n\ge e^{40}$ 求和小于 $2^{-300}$。每个 $q$ 的 $\eta$ 之和至多 $4\cdot10^{-12}/(j+1)^2<10^{-8}/\beta_q^2$，得 (M11)。

### 4.2 标记点的直接费用

固定 $n,\nu$ 和分支 $C_i$，再取 2 的非负整数幂 $P,S,K_0$，使
$$
         Q\in[P,2P),\quad t\in[S,2S),\quad \kappa\in[K_0,2K_0).
$$
$S=1$ 时就是 $t=1$。用 $P,S,K_0$ 代入 $C_i$ 右边的 $Q,t,\kappa$，$C_2$ 取 $q=P^{1/\nu}$，所获记 $C'_i$。置 $T_0=\max(1,E C'_i/4)$，代回各式显然 $\ln p\ge T_0$，正负幂引入的下界损失均小于 4。每个阶对只在有标记的 $d$ 上取最大 $Z$，记为 $Z_*$，可以跨该阶对的所有入组素数取最大；无标记则省去。由 (M7)
$$
 Z_*\le 2K_0\sqrt{2S/P},\qquad
 \max(Z_*,\alpha_{hg}^{-1})\le Y_*=
       \left(\frac{16 e^\sigma R P^{1/6}}{\sqrt S T_0}\right)^{3/2}. \tag{M12}
$$
每颗最多 $\tau(r)$ 个投影，完整周期上的密度代价至多 $2^{\omega(D)}\le2e^{0.71 W_0}$。据 (M5) 本组在实际过程中的标记命中并概率至多
$$
 \frac{1024 e^{2\sigma+1.6 W_0}}{P S T_0^3}
       \sum_p(\ln p)\min(1,\alpha_{hg}^2 Z_*^2).                 \tag{M13}
$$
只需在有标记的阶对上求和。每颗的 $(\ln p)^{-2}$ 已换成 $(\ln p)/T_0^3$。

对 $C_2,C_3$ 可只用 1。在 $C_2$，每个可能的固定 $t$ 只需收两底数的 $tv$ 次幂减一，$v\le R$。若 $S>1$ 至多 $(2P)^{1/\nu}$ 个 $q$，每个在此窗口至多一个 $t$。故和至多 $32S R^2 P^{\mathbf1_{S>1}/\nu}$。在 $C_3$，用 (L5) 的整格、幂参数 1、指数上界 $2PR$，得 $1000(2PR)^{3/2}$。代入 (M13)，两种上界都至多 $10^{10}e^{2\sigma+1.6 W_0}/E^3$。

对 $C_1,C_4$，用 (M13) 中另一项。每个阶对的对数和至多 $\alpha_{hg}D\le2PR\alpha_{hg}$，于是总价至多
$$
       \frac{2048 e^{2\sigma+1.6 W_0} R}{S T_0^3}
                   \sum_{h,g}\alpha_{hg}^3 Z_*^2.               \tag{M14}
$$
$PR/e<D\le2PR$ 至多需三个连续倍增窗。对每个 $\kappa$ 的有序分解分别用 (M3)，
$\sum_{K_0\le\kappa<2K_0}\tau(\kappa)\le2K_0(1+\ln(2K_0))$，由逐因子收倒数。用 $\ln K_0\le41n$，(M12) 给
$$
 \sum_{h,g}\alpha_{hg}^3 Z_*^2\le
 10^{15}n\min\left\{
 \frac{Y_*}{K_0}\min(Y_*^2,K_0^2 S/P),\
 (PR)^{1/6}K_0^{4/3} S/P\right\}.
$$
例如首项常数可取 $3\cdot10^{10}\cdot86\cdot8$，第二项多付不超过 $4^{1/6}$。首项括内乘积至多 $Y_*^2\sqrt{S/P}$，用几何平均。故 $C_1,C_4$ 两个分支分别可付
$$
 \frac{10^{24}n e^{5\sigma+1.6W_0}R^4}{S^2 T_0^6},\qquad
 \frac{10^{20}n e^{2\sigma+1.6W_0}R^{7/6}K_0^{4/3}}{P^{5/6}T_0^3}.
$$
用 $T_0\ge E C'_i/4$ 即消掉所有主幂。每个 $n$ 上至多 $10^{10}n^4$ 组，因 $\nu\le40n$，三个倍增参数各至多 $61n$ 种。以上四项任一乘组数后均小于 $e^{-3W_0}\le n^{-30}$，由
$5\sigma+1.6W_0-6\ln E\le-25 W_0$，
$2\sigma+1.6W_0-3\ln E\le-16 W_0$ 及
$10^{34}4^6 n^5<e^{W_0}$。对 $n\ge e^{40}$ 求和 $<2^{-300}$。这一步全程在完整命中集上计费，不以某个投影的估计代替其他投影。

### 4.3 数值核对

`python3 -I -B -S code/native_clip.py`。在 35739 组对数参数上用有理数核对四路主幂抵消，检查 $1\le\nu\le200$ 的各个 $t$；例如 $\nu=2,3,4,5$ 时只用首项及 $C_1,C_2$ 的最差主幂依次为 $12/5,18/7,8/3,5/2$。指数损失与 (M10) 仍须保留。

## 5. 与普通核的接口（P-NTAIL-363 · CONDITIONAL）

**假设 $S_{\rm clip}$。** 对每个 c∈{0,1}² 和整数 N≥1，取 p>4·10^9，p≡3 mod4，300001<D_p≤N，在该类存在一个 z_p∈F_p 同时不通过 INDEX_FLOW §5 三项、TWO_INDEX (B17)、NEWTON_BOX (U13)、SHORT_DIRECTIONS (L11)、NATIVE_CLIP (M1) 和 (M10) 的全部素数，其真实阶对重数记 v_{c,N}。要求 𝒴(v_{c,N})+2∑_x L_{A4,*}(x)v_{c,N}(x)≤0.038818519988250877。核与一端和为 SHAPES (Y3)、WEIGHTED (W5)，(U13) 的 P_Λ 用完整同核素数集。 假设结束。

则 **$S_{\rm clip}\Rightarrow (\mathrm N)$**。$S_{\rm clip}$ 尚未证成。取任意有限面板、任一 parity 和任意固定 targets。与 (L14) 相同，存在一个不通过全部测试的目标就可把该素数整体归入普通组；取 $N$ 包含该面板全部 $D_p$。普通组连同有限 $A_{4,*}$ 及双向交叉的 $B_V\le0.044$。其余对实际目标依次选首个通过的测试。在 (L14) 的同一过程中对 (M1) 只收实际并费，(M10) 只对标记部分收实际并费，余下部分用 (M11) 的强制删除和超支例外。目标为零时 (M1) 和 (M10) 均视为未通过。每步全体已读块和目标确定强制事件，若该组超支则将该组全部计入低位例外，停后仍处理此项，故条件密度的证明未用这些例外从未发生。

对 (L14) 的费用重新核算如下。小轮
$$
 (0.78+0.219)\delta_q+1/25000+2\cdot10^{-8}<\delta_q .
$$
大轮 $q>4\cdot10^9$ 有 $1/6+1/25000+2/(4\cdot10^9)+2\cdot10^{-8}<0.167$ 及 $0.219/2+1/20+0.167<1/3$。高轮费用系数至多
$1/25000000+2^{-22}+7\cdot10^{-8}<10^{-6}$。在原 $2^{-87}$ 上加 $2^{-380}+2\cdot2^{-300}$ 后仍可取 $2^{-86}$。沿用 [TWO_INDEX §5](TWO_INDEX.md) 的停止界，总代价
$$
 0.798137+\frac{44}{219}+\frac{17}{10^6}
     +\frac{89}{256000}+\frac{19}{100000}+2^{-86}
       <0.99960489825914 .
$$
同一实际过程中可留一个避点，投影即是原面板的一个共同避点。重放用 `python3 -I -B -S code/native_clip.py` 的 `merge`，旧集和有限增量重放同 [RESERVE §2](RESERVE.md) 及 [SMOOTH §5.4](SMOOTH.md)。
