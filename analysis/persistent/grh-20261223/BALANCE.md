# 临界带内保留两个彼此接近的大素因子

本篇用原 schedule C 的 D-CRIT (12)，不引入提前事件。[MOMENTS §1](MOMENTS.md)、[SHORT §1](SHORT.md) 的记号保持不变。所有上界对任意有限面板、任意固定 parity 和整套固定 targets、由**同一全体**生成的先前历史成立。以下附加假设只有 $\mathrm{GRH}_{9,25}$。

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

## 1. 可删除的部分（P-GRH-10 · CONDITIONAL）

令 $X=2^j,\ V=\log X\ge10^{15},\ P=1+V$，
$$
    Q=P^{10^7},\quad T=Q^{1/12},\quad Z=X^{9/40}/P,\qquad
    t=\log Q/V <10^{-6}.
$$
最后一个严格界在左端由 $\log(1+10^{15})<35$ 给出，此后 $t$ 递减。考虑 $X<p\le2X$、$X^{0.115}<A\le Z$ 的全部标签。在其中保留如下余集，未保留的记 $\mathcal D_j$。

$$
\begin{gathered}
 A>X^{1/5}Q^{-3},\qquad C<Q,\qquad
  \sqrt{AX}/Q<B<Q\sqrt{AX},\qquad q<\sqrt A Q^{12},\\
   \tau(M)\le T,\qquad z_p\ne0,\qquad
  \nexists\,u\mid A,\ w\mid B:\quad AQ\le uw\le\sqrt X/(A Q),\\
  \text{且若 } A\le X^{41/200},\quad q<Q^{200}P^+(B).
\end{gathered}                                                     \tag{27}
$$

则
$$
    {\cal N}\left(\bigcup_{j:\,V\ge10^{15}}\mathcal D_j\right)
                 <10^{-14}.                                      \tag{28}
$$
在 (27) 的下半段 $A\le X^{41/200}$，必有（按重数排列）
$$
 \begin{split}
 A&=a_0 l_1l_2,\quad a_0<X^{0.005},\quad
           X^{0.089}<l_2\le l_1<Q^{201}l_2,\\
 B&=b_0 t_1t_2\cdots t_6,\quad b_0<Q,\qquad
           X^{0.089}<t_6\le\cdots\le t_1\le q,\quad
           X^{0.099}< t_1 < l_2 Q .
 \end{split}                                                       \tag{29}
$$
这里 $l_i,t_i$ 都是素数。关系 $l_1/l_2<Q^{201}$ 即使在 $A$ 的上限比 $X^{1/5}$ 大一个固定幂时仍然成立。它是本篇以后为两个大素因子收费的关键。

### 1.1 未加最后一个筛选前

在 P-GRH-05 (9)–(11) 中用 §2.4 第五行，$\eta=1/20$，$b=17/8,\ s\ge1/12$，取
$$
 w=e^{6600240}P^{100},\qquad y=e^{28}wP^{20},\qquad
 K=16\cdot 2^{80} w y^{1/4}.
$$
有 $y\le X^{1/80},\ K<T$。前者比较 $6600268+120\log P$ 与 $V/80$，后者比较 $84\log2+8250307+130\log P$ 与 $10^7\log P/12$，用 $\log P>34$ 即可。因此 $\tau(M)>T$ 的部分按 (8a) 付的平方费用不超过
$$
   (8/3)(e^{-20}P^{13/4-100/12}+54e^{-28}P^{-18})<10^{-7}P^{-5}.
$$
这里调用 (12a) 中 $(Ad,A,1),(Ad,1,A)$ 两轴序、每轴序两族数域的 Dedekind zeta 的 GRH。仍有 $\sum_{A\le Z} A\le 6X$。

其它标签中，按 [SHORT §1.2 步骤 1–4](SHORT.md) 原顺序去掉 $C\ge Q$、存在因子对、$B\ge Q\sqrt{AX}$、$z_p=0$ 或 $B\le\sqrt{AX}/Q$ 各项。那些证明不要求先有 $q<AQ$。这里逐条适用的条件为 $Z^2P/\sqrt X=X^{-1/20}/P\le1/Q$，$X^{0.115}\ge Q^2$，$H\ge X^{31/40}/2>300^3$。前两项使用 (15) 的 $(m,u,w),(m,w,u)$，$m=[u,w]\le X$，均为开头两族 Dedekind zeta 的 GRH。后两项只用 $f$ 的整除计数与 [P20 (T1)](../n-tail-20261213/TRIANGLE.md) 在非零目标下的上界。把原步骤的 $I(M)\le w$ 换为 $I(M)\le\tau(M)\le T$，合并付
$$
           (8/3) T(210P^3/Q+42Q^{-2/3})<P^{-6}
$$
的平方费用。

$q\ge \sqrt A Q^{12}$ 的其余非零目标直接用 [P227 (C5)–(C6)](../n-tail-20261213/COSETS.md)，因为 $V\ge10^5$、$1<A\le X^{1/4}$、$T\ge10^{12}P^{12}$，余下 $B,C,\tau$ 都在该式范围。该式在相同假设下使用 $(m,u,w),(m,w,u)$ 的分裂域第一族 Dedekind zeta 的 GRH，$m=[qd,u,w]$ 或 $m=A$，并给平方费用 $\le Q^{-1}$。此后 $q<AQ$，故 [SHORT §1.2 步骤 5](SHORT.md) 的因子矛盾适用于 $A\le X^{1/5}Q^{-3}$。至此仅余 (27) 的前两行。

### 1.2 因子大小

本节和 §1.3 设 $A\le X^{41/200}$。暂不加 (27) 最后一行。写 $a=\log A/V$，则
$$
 0.2-3t<a\le0.205,\qquad q<X^{a/2+12t}\le X^{0.102512}.
$$
$P^+(AB)\le q$ 在这里由 $AB/C^2\mid D,\ C<Q$ 及下述 $B$ 的大因子得到。取 $u=A$ 知 $B$ 的因子避开 $[Q,\sqrt X/(A^2 Q)]$，该区间包含 $[Q,X^{0.089}]$。把 $B$ 的小于 $Q$ 的素因子累乘，首次达 $Q$ 的乘积会小于 $Q^2$，不可能。较大因子若有七个，则 $B>X^{0.623}$，若至多五个则 $B<Q X^{5\cdot0.102512}$，均与 $B$ 的范围矛盾。此处较大因子均大于 $C$，故每个都整除 $D$。所以 $B=b_0 t_1\cdots t_6$，且
$$
   q\ge t_1\ge(B/b_0)^{1/6}>X^{(1+a)/12}Q^{-1/3}>X^{0.099}.
$$

取 $w=t_1 t_2\ge (B/b_0)^{1/3}$，则
$$
 [AQ/w,\sqrt X/(AQw)]\supseteq[X^{0.005},X^{0.089}].
$$
左端指数至多 $(5a-1)/6+5t/3<0.005$，右端至少 $1/2-2a-25t>0.089$。该区间没有 $A$ 的因子。同样的累乘给 $a_0<X^{0.005}$。一个大素数不够，因 $0.005+0.102512<0.2-3t$，三个则太多，因 $3\cdot0.089>0.205$。再取 $u=a_0 l_1,w=t_1$。积至多 $X^{0.005}q^2<\sqrt X/(AQ)$，所以 $a_0 l_1 t_1<AQ$，即 $t_1<l_2Q$。在 (27) 最后一行成立时用 $l_1\le q$ 即得 (29)。

### 1.3 用小于 top 的素因子补足分裂计数

现在负责删除
$$
                         q\ge Q^{200}t_1 .                       \tag{30}
$$
仍用 [P226 (C3)–(C4)、P227 (C7)–(C8)](../n-tail-20261213/COSETS.md) 的记号。固定一行 $q,d$，只看 $q_p=q,\ d\mid r_p$ 的上述标签。令 $n=(h,g)=MC/(AB),\ v=(n,d),\ e=d/v,\ W=A/\sqrt e$，则
$$
 n\le\sqrt X Q^2/A^{3/2},\qquad e\mid AB/C^2,\qquad
 A R_p(d)/d\le10Q+30QW.
$$
后式以 $z_p\ne0$ 的真实条件二阶矩为准。若 $W\le qQ^{-6}$，用 $q>Q^6$ 及 $qd\mid M$，以 $X/(qd)$ 计可能的 $M$，行和 $\sum I(r)R_p(d)/H$ 的这一部分至多 $80TQ^{-5}$。否则
$$
   e<(A/q)^2Q^{12}<X^{0.213}.
$$
故 $e$ 在 §1.2 的八个大因子中至多取两个。对这些标签将构造 $u\mid A,\ w\mid B,\ b=uw$ 及正整数 $z$ 满足
$$
       q b\ge WQ^3,\qquad d W z\le\sqrt X Q^{-3}.                \tag{31}
$$
$z$ 只计附加因子，与 $z_p$ 无关。因 $d=ve$，第二式只须
$$
          (v/n)\,z\sqrt{e/A}\le Q^{-5}.                          \tag{32}
$$

**情形一，$q\mid AB$。** 在 (30) 下 $q=l_1$，且 $q\nmid d$。于是 $e$ 中的两个大因子至多有一个来自 $A$，另一个至多 $t_1$。由 $t_1<l_2Q$ 知即使两者都来自 $B$，仍有
$$
                 e\le a_0 Q \cdot l_2 Q\, t_1\le A Q^{-198}.
$$
置 $b=qe$。若 $q^2 e^{3/2}\ge A Q^3$，则 $z=1$ 可用。否则 $e$ 没有大因子，因 $0.099+1.5\cdot0.089>0.205+3t$。补 $z=t_1$，取 $b=qe z$。此时 $q^2 t_1>A Q^3$，且
$$
     t_1\sqrt{e/A}< Q^{-199}(q/\sqrt A)^{1/3}\le Q^{-195}.
$$
这里用了 $t_1\le q Q^{-200}$、$q<\sqrt A Q^{12}$。因此 (31) 成立。

**情形二，$q\nmid AB$。** 此时 $q\mid n,\ q\nmid v$，所以 $v/n\le1/q$。先取 $b=e$。若 $q e^{3/2}\ge A Q^3$，用 $z=1$，(32) 由 $e<X^{0.213},\ q>X^{0.099}$ 得到。否则仍然没有大因子进入 $e$。依次补 $z=t_1$ 或 $z=t_1t_2$，一旦 $q z e^{3/2}\ge A Q^3$ 即停，置 $b=ez$。因 $0.099+2\cdot0.089>0.205+3t$，必停。只补一个时 $(t_1/q)\sqrt{e/A}<Q^{-200}$，因这时 $e\le a_0 b_0<A$。需要第二个时由 $q t_1 e^{3/2}<A Q^3$ 得
$$
 \frac{t_1t_2}{q}\sqrt{\frac eA}
  < Q (q/\sqrt A)^{1/3}(t_1/q)^{2/3}(t_2/q)
  \le Q^{5-200\cdot5/3}.
$$
(32) 仍成立。两情形均有 $b\mid AB$，可逐素因子带重分配给 $u,w$。

**行求和。** 固定 $m=[qd,u,w]\mid M$ 后，在 (15) 使用 $(m,u,w),(m,w,u)$ 的两族 Dedekind zeta 的 GRH。$W\le qb Q^{-3}$ 单独给主项上界，$dW\le\sqrt X Q^{-3}/z$ 单独给误差上界。两条代入本身不要求 $W>1$。若 $W\le1$ 则已在 $W\le qQ^{-6}$ 中，因此在这里 $10Q+30QW\le40QW$。对每个 $m=qd l$ 有 $\tau(m)\le T$，故
$$
 \sum_{u,w\ {\rm used}}qd/\varphi(m)\le T^3 P .
$$
误差求和时 $e\mid d$，$z\le X$，$b$ 只能是 $ez$ 或 $qez$。故对每一对 $(u,w)$ 的最大 $1/z$ 求和不超过
$$
     \sum_{e\mid d}\sum_{z\le X}
           \frac{\tau(ez)+\tau(qez)}{z}
         \le 3T^2 P^2
$$
（$q$ 素，$\tau(xy)\le\tau(x)\tau(y)$）。从而行和至多
$$
 80TQ^{-5}+80 T Q^{-2}\left(2T^3P/V+90T^2P^2\right)<Q^{-3/2}.
$$
此处用 $Q=T^{12},\ T\ge10^{12}P^{12}$。由 (C4) 乘上 $2\sum I(r)\tau(r)/H\le24T^2$，(30) 的整窗平方费用小于 $Q^{-1}$。所有子集都在**原轮**作估计。

### 1.4 合并

上述两项 $Q^{-1}$ 在每窗先开方。所有 $\mu$ 估计可全窗一次相加后开方。用 $\sum_{V\ge10^{15}}P^{-s}\le 4(10^{15}-1)^{1-s}$（$s\ge2$，单调积分，$\log 2>1/2$），得
$$
 {\cal N}\le\big(2\cdot10^{-7}\sum P^{-5}\big)^{1/2}
                      +2\sum P^{-4}<10^{-14}.
$$

**检查。** 在本文目录运行 `python3 -I -B -S code/balance.py`。端点按 $10^{-6}$ 为单位有理核对。6155 颗真实标签的 22210 个 $d$ 核实 $e$ 的整除性和 $q\nmid AB$ 时的 $v$ 限制。以 $Q=4001/4000$ 缩放，只检验 §1.3 的因子代数，24 组合成 $M=nAB$ 满足乘积空档，$B$ 含六个相同大素数。1008 行中直接项 696，$q\mid A$ 时不补与补一颗分别 108、12，$q\nmid AB$ 时不补、补一颗、补两颗分别 168、12、12。大素数选成 $k2^{40}+1<2^{80}$，$k$ 奇，实测模该数 $3^{k2^{39}}=-1$，故它的每个素因子都大于 $2^{40}$，只能是素数。缩放面板不主张 $X$ 为 2 的幂、$2M+1$ 为素数、$\tau(M)\le T$ 或给出真实阶。

## 2. 两个方向用不同的小素因子权（P-GRH-11 · CONDITIONAL）

假设仍是开头逐字列出的 $\mathrm{GRH}_{9,25}$。取
$$
 L=\log V\ge100000,\quad c=8^{1/4},\quad \gamma=2c-3/4,\qquad
 \Delta=\frac{V^{1/\gamma}}{e^{160} L^6},\quad R=e^{64\Delta},\quad
 \mathcal B_j=\{X^{0.115}< A\le X^{1/5}e^\Delta\}.
$$
在 (12) 的原历史下，有
$$
 \boxed{\qquad
 {\cal N}\left(\bigcup_{j:\,\log V\ge100000}\mathcal B_j\right)
               <2\cdot10^{-14}. \qquad}                         \tag{33}
$$
特别有 $\Delta\ge V^{19/50}$。相比 [P230 (D7)](../n-tail-20261213/FIFTH.md) 的增量指数 $1/4-1/k$，这里超出 $1/5$ 的带更宽。仍有 $\Delta/V\to0$，所以未证明额外覆盖任何固定正幂。新步骤在于 §1 的窄比例、从 $H$ 除去六颗大素数后做互补配对，以及在两种计数之间分配 inflation。

### 2.1 范围与两个代价

有 $1.68<c<1.682,\ 2.61<\gamma<2.614$。因此
$$
  V^{0.38}\le \Delta\le V^{0.39},\qquad
  10^4\log Q\le \Delta,\qquad 10^6\Delta\le V .
$$
第一条下界用 $(1/2.614-0.38)L>160+6\log L$，在左端成立，此后左减右递增。另两条用 $\log Q=10^7\log(1+V)\le2\cdot10^7 L$，代入左端后同样成立。

由 (28)，只需在 $\mathcal B_j$ 内处理 (27)。此时 (29) 成立，且可对 (27) 前两行放宽到 $Q'=e^\Delta$（因子禁区缩小），故由 [P229 (D3)–(D4)](../n-tail-20261213/FIFTH.md) 在 $Q'\le X^{1/10000}$、$X^{1/5}(Q')^{-3}< A\le X^{1/5} Q'$ 时的结论，有
$$
   a_0<e^{8\Delta},\qquad
   X^{1/10}e^{-28\Delta}< l_i\le X^{1/10}e^{13\Delta}.
$$
这里保留 (29) 中更强的 $b_0<Q,\ l_1/l_2<Q^{201}$。两种分解的两颗最大素因子相同，因为 $X^{0.089}>R>e^{8\Delta}$。对满足这两个区间和 $1\le l_1/l_2<Q^{201}$ 的**所有**素数对（允许相等），记
$$
       \Lambda=\sum\frac1{(l_1-1)(l_2-1)}
               \le e^{25}\frac{\Delta\log Q}{V^2}.                \tag{34}
$$
事实上每个二倍段 $(2^m,2^{m+1}]$ 内这些素数的对数均大于 $0.09V$，其乘积整除 $\binom{2^{m+1}}{2^m}\le2^{2^{m+1}}$，所以 $1/(l-1)$ 之和小于 $16/V$。$l_2$ 涉及的段数不超过 $64\Delta$，给定它后 $l_1$ 至多 $300\log Q$ 段。最后用 $16^2\cdot64\cdot300<e^{25}$。

定义强乘性权 $F,G$，即每个不同素因子只取一次。这里 $F$ 是函数，与 GRH.md 的前缀集合无关。
$$
\begin{array}{c|ccc}
 &\ell\le Q& Q<\ell\le R & \ell>R\\\hline
 F(\ell)&3&c&2\\
 G(\ell)&1&2c&2
\end{array}
$$
因 $M=B f$ 且 $B$ 在 $Q$ 以上只有六个因子（计重数），
$$
 I(M)\le 2^{\omega(M)}
      \le 3 F(M)^{3/4}G(f)^{1/4}.
$$
中间一段用 $c^3(2c)=16$，最小一段用 $3^3\ge16$。缺在 $f$ 外的至多六个大因子只需补 $2^{6/4}<3$。

令 $U=f/\sqrt H$。由 $M\le X,\ B>\sqrt{AX}/Q$ 有 $U^2=MA/B^2<Q^2$，且 $A>Q^2$。对 $z_p\ne0$ 用 P20 (T1)，$Hf>300^3$，得
$$
 H\mu(F_p)\le\min(1,(41/20)U^{-2/3}+4/A)\le7U^{-1/2}.
$$
对余集中任意子集 $\mathcal S$，由此及 Hölder 得
$$
 \begin{split}
 \sum_{\mathcal S}\kappa_q I(r)\mu(F_p)
 &\le28 \mathfrak C^{3/4}\mathfrak H^{1/4},\\
 \mathfrak C&=\sum_{\mathcal S} F(M) A/M,\qquad
 \mathfrak H=\sum_{\mathcal S} G(f)/f^2 .
 \end{split}                                                       \tag{35}
$$
用到 $H^{-1}U^{-1/2}=H^{-3/4}f^{-1/2}$。这里不以整线代替非零交点，也不对零目标使用 (35)。

### 2.2 仅为互补配对排除两类小素因子过多的项

置 $N_0=H/(t_1\cdots t_6)=n b_0/C$，$n=(h,g)$。这是整数，且
$$
 N_0\le X^{1/5}Q^{15/2}\le X^{1/5} e^\Delta ,
$$
由 $n\le\sqrt X Q^2/A^{3/2}$ 及 $A>X^{1/5}Q^{-3}$ 得到。记 $\operatorname{rad}_z(m)$ 为 $m$ 中所有 $\le z$ 的不同素因子之积。先去掉
$$
 \operatorname{rad}_Q(N_0)>e^\Delta
       \quad\text{或}\quad
 \operatorname{rad}_R(N_0)>X^{0.001}.                             \tag{36}
$$
各自取 $(z,Y)=(Q,e^\Delta)$ 和 $(R,X^{0.001})$。因为 $z<Y^{1/2}$，按任意顺序乘素因子至首超 $Y^{1/2}$，得到 $Y^{1/2}<d\le Y$，$d\mid H$，平方自由。这里 $A^2d\le X^{0.401}e^{2\Delta}\le\sqrt X/P^2$。用 P-GRH-05 (12a) 所列 $(Ad,A,1),(Ad,1,A)$ 的两族 Dedekind zeta 的 GRH，以及 $I(M)\le T$，每类按 (8a) 的平方费用至多
$$
 \frac{16 T e P}{3V}
       \sum_{\substack{d>Y^{1/2},\ d\text{ 平方自由}\\P^+(d)\le z}}\frac1{\varphi(d)}
 \le \frac{16T eP}{3V}\ e^{4+4e}(1+\log z)
                          \exp\{-\log Y/(2\log z)\}
 \le V^{-5}.
$$
中间用 $d^{1/\log z}$ 和 [P228 (D1) 证明](../n-tail-20261213/FIFTH.md) 中的 $\prod_{\ell\le z}(1-1/\ell)^{-1}\le e^4(1+\log z)$、$\sum_{\ell\le z}\log\ell/(\ell-1)\le4\log z$ 及凸性。末步两种指数损失至少分别为 $V^{0.38}/(4\cdot10^7 L)$、$V^{0.61}/128000$，均大于 $10^8L$，而 $\log T<2\cdot10^6L$。以下 $\mathcal S$ 取 (27) 与 $\mathcal B_j$ 交集中扣除 (36) 的部分。

### 2.3 分裂一侧

对平方自由的 $d$ 置 $b(d)=\prod_{\ell\mid d}(F(\ell)-1)$，其它整数上置零，空积为 1。则
$$
             F(N_0)\le4\sum_{\substack{d\mid N_0\\
                    d\le X^{1/10}e^{-4\Delta}}}b(d).             \tag{37}
$$
若 $N_0$ 中没有大于 $R$ 的素因子，则由排除 (36) 后的第二个界，支撑上的约数全部可取，直接展开即可。否则去掉一颗 $s>R$ 的全部幂，只损失因子 2。对剩余大于 $Q$ 的不同素因子乘积 $D_1$，至少一半的 $b$ 质量来自 $d_1\mid D_1,\ d_1\le\sqrt{D_1}$。事实上归一化展开相当于独立取素数，概率 $(F(\ell)-1)/F(\ell)\le1/2$。用同一组独立 $[0,1]$ 均匀变量还可生成概率 $1/2$ 的子集，前者包含于后者，后者的全体约数互补配对即得。对 $\le Q$ 的素数不作限制。留下的每个约数至多
$$
 e^\Delta\sqrt{N_0/s}
      \le X^{1/10}e^{(1+1/2-32)\Delta}.
$$
这就证明 (37)。只对 $Q$ 以上使用不超过一半的选取概率。

记 $J(z)=\prod_{\ell\le z}(1-1/\ell)^{-1}$，乘积均按素数。下界 $J(z)\ge\log z$ 由展开包含所有 $m\le z$ 的 $1/m$ 得到。对 $z\ge2$ 上界仍为 $e^4(1+\log z)$。因 $c-1<1$，在 Euler 因子中使用 $1+(c-1)/(\ell-1)\le(1-1/\ell)^{-(c-1)}\exp(1/(\ell(\ell-1)))$，由 $\log(1+u)\le u$ 及 $-\log(1-x)\ge x$ 即得。故
$$
 \sum_{d\le X}\frac{b(d)}{\varphi(d)}
  \le e J(Q)^2 J(R)^{c-1}\frac{J(X)}{J(R)}
  \le e^{40}(\log Q)^2 P\Delta^{c-2}.                             \tag{38}
$$
对 $a_0$ 用 $1+b\ell/(\ell-1)^2\le(1-1/\ell)^{-b}\exp(b/(\ell(\ell-1)))$（$b\ge1$，参见 P-GRH-05 §2.2），故
$$
 \sum_{a_0\le e^{8\Delta}}\frac{F(a_0)}{\varphi(a_0)}
       \le e^3 J(Q)^3 J(R)^c
       \le e^{50}(\log Q)^3\Delta^c .
$$
两处乘积多取的小素数因子均大于 1，且 $\sum_{m\ge2}1/(m(m-1))=1$。用 $\varphi(xy)\ge\varphi(x)\varphi(y)$、$F(xy)\le F(x)F(y)$，得合格的 $A$ 满足
$$
       \sum_A F(A)/\varphi(A)
              \le4\Lambda e^{50}(\log Q)^3\Delta^c .             \tag{39}
$$

最后 $F(M)\le2^6 F(A)F(N_0)$，$A^2d\le\sqrt X e^{-2\Delta}\le\sqrt X/P^2$。按 $A,d$ 用 P-GRH-05 (12a) 中 $(Ad,A,1),(Ad,1,A)$ 的两族 Dedekind zeta 的 GRH，$d\mid H=M/A$ 不需与 $A$ 互素。由 $M>X/2$ 和 (34)、(37)–(39)，
$$
 \mathfrak C \le
      \frac{2^{10}}{V}\left(\sum_A \frac{F(A)}{\varphi(A)}\right)
                 \left(\sum_{d\le X}\frac{b(d)}{\varphi(d)}\right)
       \le e^{140}\frac{(\log Q)^6\Delta^{2c-1}}{V^2}.           \tag{40}
$$

### 2.4 高度一侧

本小节不用 GRH。固定 $f$ 时所有可能的 $p$ 均整除 $(9^f-1)(25^f-1)$，故个数小于 $6 f/V$。又有
$$
 X^{2/5}e^{-2\Delta}< f\le X^{2/5}e^{3\Delta},\qquad
 l_1l_2\mid f ,
$$
由 $f=M/B=nA/C$、$C<Q<l_2$、(27) 和 $\mathcal B_j$ 得到。对固定 $l_1,l_2$ 写 $f=l_1l_2 m$。于是 $G(f)\le4G(m)$，$m$ 落在对数长度 $5\Delta$ 的区间 $(u,w]\subset(0,X]$。

令 $b=2c$，逐素数幂有
$$
 G(m)\le\sum_{\substack{s\mid m,\ s\text{ 平方自由}\\P^+(s)\le R}}
                   (b-2)^{\omega(s)}\tau(m/s).
$$
约定 $P^+(1)=1$。对 $\ell\le R$ 的幂次 $k\ge1$，右侧局部项为 $k+1+(b-2)k\ge b$。对固定 $s$ 展开 $m/s=ij$，固定 $i\le X$ 时，允许的 $j$ 的倒数和至多 $1+5\Delta$，由首项加积分得到。因而
$$
 \sum_{u<m\le w}\frac{G(m)}m
 \le (1+5\Delta)P\,J(R)^{b-2}
 \le e^{20} P\Delta^{b-1}.
$$
这里用 $1+(b-2)/\ell\le(1-1/\ell)^{-(b-2)}$。故
$$
 \mathfrak H\le \frac{24}V\Lambda\,e^{20}P\Delta^{2c-1}
         \le e^{60}\frac{(\log Q)\Delta^{2c}}{V^2}.               \tag{41}
$$
短阶两处都用全数的 $G(f)$，没有按不同 $A$ 重复收费。

### 2.5 总和

合并 (35)、(40)、(41)，平方费用的第一矩上界为
$$
 e^{140} \frac{(\log Q)^6\Delta^{2c-3/4}}{V^2}
       \le \frac{e^{-160}}{V(\log V)^9}.
$$
最后用 $\log Q\le2\cdot10^7 L$、$140+6\log(2\cdot10^7)-160\cdot2.61<-160$ 和 $6-6\cdot2.61<-9$。$c$ 的取法使两次计数对中间素数的幂成本相配，(35) 则对所有 $U$ 同时成立。

(36) 与此项都是逐标签一次 $\mu$ 求和，合并后再按 (8a) 开方。由单调积分
$$
 \sum_{\log V\ge100000}\left(2V^{-5}+
                         \frac{e^{-160}}{V(\log V)^9}\right)
 \le 8(e^{100000}-1)^{-4}
               +\frac{e^{-160}}{4\cdot99999^8}<10^{-60}.
$$
这里 $V$ 的步长为 $\log2>1/2$。与 (28) 用原历史的三角不等式即证 (33)。

**检查。** 本目录运行 `python3 -I -B -S code/interpolate.py`。所有数值上界用有理比较和 P-GRH-05 的对数余项。对 500 个抽出的素因子支撑作互补约数检验，470 个须先去掉一颗大素数，检验带偏权的 37945 项。另用 10868 颗实际惰性素数核第四次幂权的分配（将两处阈值缩至 7 和 47，限定 $B$ 的对应因子条件），用奇数 $m<9000$ 的 4500 例核 (41) 用到的局部卷积。真实大窗结论来自 (34)–(41)，没有把小样本作分布假设。
