# 只给可解的零目标计分裂素数

**更正。** 本文 (1219c) 用全质量。原 (1219) 仅作缩放后的表格界，常数与适用范围见 [CORRECTION](CORRECTION.md)。

## 1. 符号与主项（P-GRH-03、34 续 · CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

沿用 [LOGSPLIT §1](LOGSPLIT.md) 的 $m,u,v,d,c,K,L,\mathcal P$。取 $b=3,5,15$，对应 parity 为 10、01、11。再要求 $b^{D}=-1\bmod p$，其中 $D=[h_p,g_p]$，得 $\mathcal P_b$。00 对应空集。因 $C=M/D$ 奇，且两个底数 $3,5$ 的 $2D$ 次幂均为 1，此符号条件与 $b^M=-1\bmod p$ 相同。对任何惰性素数有
$$
          (3/p)=-(p/3),\qquad (5/p)=(p/5).                              \tag{1218}
$$
括号为 Legendre 符号。可直接用 P98 的单位根分裂判据与 [RAY5 §1](../n-tail-20261213/RAY5.md) 的二次式。具体地，原始三次根 $\xi$ 给 $(2\xi+1)^2=-3$，原始五次根 $\eta$ 给 $(2(\eta+\eta^{-1})+1)^2=5$。前式的根受 $p$ 次幂固定恰在 $p\equiv1\bmod3$，后式恰在 $p\equiv\pm1\bmod5$，由具有同一和与积的二根集合可知。再用 $(-1/p)=-1$。

若 $5\mid m$ 且 $b=5$，则集合为空。其余情形中 **$3\nmid m$** 时，对 $X\ge2$ 有
$$
 \boxed{\begin{split}
 \sum_{p\in\mathcal P_b}\log p
 &\le\frac1{4d}+\frac{.506X}{2d}+6.225\sqrt X\log(64dc\sqrt{20}),\\
 \sum_{p\in\mathcal P_b}\frac{X\log p}{p}
 &\le\frac1{4d}+\frac{.35056X}{2d}+4.402\sqrt X\log(64dc\sqrt{20}).
 \end{split}}                                                          \tag{1219c}
$$
这里只对 $\mathbb Q(\zeta_{[60,m]},9^{1/u},25^{1/v})$ 的 Dedekind zeta 直接用 GRH。**$3\mid m$ 时用 (1144c)**，只对 $(m,u,v)$ 两族用 GRH。特别 $b=3$ 在这个范围根本不能从符号再省一半。

## 2. 中间域的零点从何而来

### 2.1 一个有限 cyclotomic 扩张的消去

以下使 [SPLIT §2.3](SPLIT.md) 的自证可用于本题的中间域。原文核对范围同该文，外部 Aramata–Brauer 或 Hecke 定理未核实，不作依据。设 $F$ 全虚，$F'=F(\zeta_r)$，$r=4$ 或 60。则
$$
         \frac{\zeta_{F'}(s)}{\zeta_F(s)}
       \quad\text{在 }0<\Re s<1\text{ 全纯}.                            \tag{1220}
$$
理由如下。记 $G=\operatorname{Gal}(F'/F)$，按单位根上的作用是 $(\mathbb Z/r)^\times$ 的子群。对 $F$ 的每颗 $\mathfrak p\nmid r$，相对 Frobenius 对应 $N\mathfrak p\bmod r$。具体可用 $\zeta_r$ 的相对极小多项式，其根间差在 $\mathfrak p$ 上是单位，因为 $T^r-1$ 模该素理想可分。故幂基迹判别式在此为单位，幂基局部为整基（迹矩阵求逆），因子次数就是剩余次数。模上方素理想，$N\mathfrak p$ 次幂置换这些互异的根，证明该剩余类属于 $G$，且循环长度均为该元的阶 $f$。

删去 $r$ 上的 Euler 因子，用上标 $*$ 标记。每个 $\chi\in\widehat G$ 延拓成模 $r$ 的 Dirichlet 特征 $\tilde\chi$，主特征取主延拓。可逐次添加群元 $x$，若其在商中阶为 $a$，给 $x$ 指定 $\chi(x^a)$ 的一个 $a$ 次根就有延拓，且恰有 $a$ 种。故在阶 $f$ 的指定元素上所有特征值为每个 $f$ 次单位根各 $|G|/f$ 次。对 $\Re s>1$ 逐素理想得
$$
        \zeta_{F'}^*(s)=
        \prod_{\chi\in\widehat G}\ \sum_{I\ne0}
                   \frac{\tilde\chi(NI)}{(NI)^s}.
$$
和取 $F$ 的非零整理想。主因子为 $\zeta_F^*(s)$。有限删因子及其倒数在开带全纯无零。

各因子在开带的延拓照 SPLIT §2.3。每个逆理想类改取与 $r$ 互素的 $\mathfrak c$（同一 CRT 证明同时避开 $r$ 上方的素理想），$l=N\mathfrak c$。格权为 $\tilde\chi(l)^{-1}\tilde\chi(N_{F/\mathbb Q}x)$，在 $r\mathfrak c$ 陪集上常值，$w(0)=0$，对单位不变。该处格积分公式完全相同。在小端用 (Z9) 后，零频项未必为零。记 $h=[F:\mathbb Q]/2$，则零频为常数乘 $t^{-h}$，在 $0<t\le1$ 乘 $t^{hs}$ 作 Mellin 积分得到常数除以 $h(s-1)$。非零频沿用该处的球计数（陪集数改为 $r^{2h}$，短向量取相应格）；指数界使余下积分全纯。Gamma 函数在开带无零和极点。这就证明 (1220)，既不要求非主特征在新域上仍非主，也不要求无界导子的统一延拓估计。

### 2.2 所需的两次应用

置 $F=K(\sqrt{-b})$，$F_1=F(i)$，$E=K(\zeta_{60})$。在 (1219) 的非空情形，$[F:K]=[F_1:F]=2$。先在 $\mathbb Q(\zeta_m)$ 上看：$i$、$\sqrt{-3}$ 由独立的 4、3 分量变号，$5\nmid m$ 时 $\sqrt5$ 另由 5 分量独立变号。$\sqrt{-b}$ 分别对应 $\sqrt{-3}$、$i\sqrt5$、$\sqrt{-3}\sqrt5$。当 $5\mid m$ 时只需 3、15 两种，$\sqrt5$ 已固定。故所需两个符号均独立。再添加 $K$ 的两个奇次根，次数 $uv$ 奇，仍保留以上的四倍次数（总次数同时是 4 和 $uv$ 的倍数）。这也包括 $m=1$。两中间域均全虚。

把 (1220) 用于 $F_1\subset E$ 和 $F\subset F_1$。因此 $F$ 的非平凡零点包含在 $F_1$ 中，$F_1$ 的又包含在 $E$ 中，均按重数。由 **$E$ 的上述 GRH** 得两者所有开带零点实部均为 $1/2$。这一论证避免对 $F,F_1$ 增列假设。

## 3. 代入 explicit formula 和短约数

取 $d'=2d$。由 [SPLIT §2.1](SPLIT.md) 的张量积基，添加 $\sqrt{-b}$ 时在 $b=3,15$ 可用 $(1+\sqrt{-b})/2$，在 $b=5$ 用 $\sqrt{-5}$，故根判别式最多增加 $\sqrt{20}$ 倍。再加 $i$ 最多增 2 倍。于是
$$
       |\Delta_{F_1}|^{1/(2d')}\le 2dc\sqrt{20}.
$$
(5) 的非负性仍然成立。事实上任一素理想在二次扩张中至多有分裂、惰性、分歧三种，按该处 $J/\mathfrak pJ$ 的维数证明，次数和为 2，三种 Euler 系数差均非负，不要求 2 一定分歧。每个 $p\in\mathcal P_b$ 完全分裂于 $K$，且 $-b$ 为模 $p$ 的非零平方，因 $p\nmid 30m$，故也完全分裂于 $F$，然后在 $F_1$ 惰性。其差贡献恰为 $\log p$。

对 $F,F_1$ 重用 (6)–(8) 和 (1146)–(1149)。两域全虚，主项和 $J$ 用 $d'$，(8) 中的 $\log(2dc)$ 改为 $\log(2dc\sqrt{20})$，极点项用 $d'$。§2.2 已给重数包含与临界线性质，故得 (1219c)。以下引用 (1219) 的原表统一服从 [CORRECTION](CORRECTION.md)，即只在缩放后的素数质量上使用。

再用 [EDGEWEIGHT §§1–4](EDGEWEIGHT.md) 的记号，现只计 $\mathcal P_b$ 内的惰性标签，符号条件始终不变；以下字母 $b$ 重新表示 (1208) 的格端点。对 $3\nmid C,\ a\le2^u$ 有
$$
 Z_a\le\frac{.475(1+\mathbf1_{3\mid a})+3.11\,a/(K\,2^u)}
                  {\varphi(a)}.                                         \tag{1221}
$$
$3\mid a$ 用 (1212) 第二行。其余用 (1219) 的 $(Ca,C,C)$，即只对第一族 $([60,Ca],C,C)$ 用 GRH。证法同 (1212)，用 $\log(960\sqrt{20}/199)<3.1$ 和 $(1+2^{-285})2.221(1/2+3.1/199)<.3691\cdot3.11$。

因此 $3\nmid C$ 时还可在 (1208)、(1214) 中将每个 $E_\theta^*(b,t)$ 替换为
$$
 \begin{split}
   &.475\left(E_\theta(b,t)+
          \frac{g_\theta(3)}2 E_\theta(b,\max(t-2,0))\right)\\
   &\quad+\frac{3.11}{K2^u}
          \left(2^t E_\theta(b,t)+\sum_{l=t}^{u-1}2^l E_\theta(b,l)\right).
 \end{split}                                                            \tag{1222}
$$
这是将 $3\mid d$ 的平方自由约数除以 3 后，放宽门槛 $2^t/3\ge2^{t-2}$。程序把括号内含 $g_\theta(3)$ 的乘积和第二括号除过 $2^u$ 后的数值各上整到 $2^{-120}$，两项相加后再上整。包括 $K\ge60$ 时仍保留误差。**未改动** (1214) 的 $1.09$ 和 $6$ 两项，那里仍用原 (1212) 及 (121)，假设为 $([d,\ell^a]C,C,C)$、$(Cd,C,C)$ 两族和 $\zeta_\mathbb Q$ 的 GRH。$3\mid C$ 直接用 (1208) 原价。

## 4. 数值与再现

在本目录运行

~~~sh
python3 -I -B -S code/parityedge.py | cmp - code/receipts/parityedge.txt
~~~

$m<200$ 的 188 个符号独立性比较、$p\le2^{17}$ 的 18465 个实算符号及 3978 个窗、两种权的 384 个短约数和均通过。窗按 (1219) 两行检查，重复计入 17800 个标签。$j=288,\ 128<C\le256,\ 3\nmid C,\ H_0=280,\ H_1=281$ 的 $\theta=1,\ B=40$ 例子，$K=60,u=106$ 从 26.6517452 降到 15.3643818，$K=4,u=110$ 从 21.5741188 降到 14.0154993。各数均为 $10^{-7}$ 单位的上整值。检验不用于断定零点假设。
