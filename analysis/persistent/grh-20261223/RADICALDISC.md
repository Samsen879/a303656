# 完全分裂界中两根式的局部判别式

## 1. 用于两族域的显式界（P-GRH-103 续，PROVED）

考虑 [SPLIT (4)](SPLIT.md) 中的所有奇正整数 $m$ 及 $u,v\mid m$。用正实根，令
$$
 K=\mathbb Q(\zeta_m,9^{1/u},25^{1/v})
  =\mathbb Q(\zeta_m,3^{1/u},5^{1/v}),\qquad K_i=K(i),\qquad
 c=3^{1-1/u}5^{1-1/v}.
$$
写 $\Delta_E$ 为数域 $E$ 的绝对判别式，$\operatorname{rd}(E)=\Delta_E^{1/[E:\mathbb Q]}$。对每个 $\ell^t\Vert m$ 令 $a=v_\ell(u),\ b=v_\ell(v)$，定义
$$
 \begin{split}
 U_\ell(a,b)&=
 \begin{cases}
   2-\ell^{-a}-\ell^{-b}&\ell=3,5,\\
   1-\ell^{-\max(a,b)}&\ell\ge7 ,
 \end{cases}\\
 \mathcal D(m,u,v)&=c\prod_{\ell^t\Vert m}
         \ell^{\,t-1/(\ell-1)+2U_\ell(a,b)/(\ell-1)} .
 \end{split}                                                         \tag{3780}
$$
则
$$
 \boxed{\quad\operatorname{rd}(K)\le\mathcal D(m,u,v),\qquad
             \operatorname{rd}(K_i)\le2\mathcal D(m,u,v).\quad}       \tag{3781}
$$
两域次数仍为 $d=uv\varphi(m),2d$。例如 $\ell\ge7$ 素数、$m=u=v=\ell$ 时，除去 $c$，根判别式上端从 $\ell^2(\ell-1)$ 降为 $\ell^{1-1/(\ell-1)+2/\ell}$。没有以次数上界代换实际分裂密度的分母。

这里逐个素数估计。先由一列中间域的 zeta 恒等式消掉同一根式各层判别式的重复收费。在 $\ell\ge7$ 再把两个有理单位在 $\ell$ 处的贡献合并。全部步骤不依赖 GRH，特别不对辅助纯根式域另设零点条件。查过仓库 [P-NTAIL-205](../n-tail-20261213/SPLITTING.md)、[SUBFIELD (253)–(254)](SUBFIELD.md) 及 SPLIT。未能核对一般 Kummer 判别式或 conductor 公式的外部原文，本篇自证所需的恒等式，不把未核实的文献用作输入。

## 2. 只需判别式在一个素数处的指数

对有理素数 $p$ 写 $f_p(E)=v_p(\Delta_E)/[E:\mathbb Q]$。本节说明所用的相对判别式规则。以 $R=\mathbb Z_{(p)}$ 记分母不被 $p$ 整除的有理数环。对塔 $E/B$，记 $S=\mathcal O_B R,\ T=\mathcal O_E R$，$n=[E:B]$。

**相对基。** $S$ 中每个非零理想都由一个元素生成。由基线 [P205 §1.1](../n-tail-20261213/SPLITTING.md) 的理想分解与范数乘法，只剩 $\mathfrak p\mid p$ 处的指数，取一个元素在各处恰具所需的赋值即可。具体地，逐处从 $\mathfrak p^k\setminus\mathfrak p^{k+1}$ 取一个元素，按 $\mathfrak p^{k+1}$ 作 CRT，差集非空由范数严格增长。整理想的局部化已包括全部理想，因为可先与 $\mathcal O_B$ 相交再放回分母。因此 $T$ 有 $S$ 基。事实上它有限生成、无挠，取一组域基并清分母后嵌入 $S^n$，在第一坐标的像取一个生成元的提升，其余归入投影核归纳即可。所用理想分解和格的证明只需整的有理基与非退化的迹配对，以下各域均有这样的基，见 §3。

对 $T$ 中任一 $B$ 基 $(x_j)$，令 $\delta(x)=\det(\operatorname{Tr}_{E/B}(x_jx_k))$。有
$$
 f_p(B)\le f_p(E)\le f_p(B)+
           \frac{v_p(N_{B/\mathbb Q}\delta(x))}{[E:\mathbb Q]} .       \tag{3782}
$$
若为 $S$ 基则右端取等。证明时乘 $S$ 的一个 $R$ 基，以乘积为 $R$ 格的基。嵌入矩阵按 $B$ 的嵌入分组，是分块对角的各相对嵌入矩阵乘底域嵌入矩阵与 $n$ 阶单位阵的张量积。行列式平方绝对值给底域判别式的 $n$ 次方乘相对迹行列式的范数绝对值，扩大格至 $T$ 须除以指数平方的 $p$ 部分。相对迹为 $S$ 元，故对 $S$ 基用等号还得左边。

若 $E_1,E_2$ 在 $B$ 上的次数相乘恰等于 $E_1E_2$ 的相对次数，取各自的 $S$ 基作乘积。固定 $B$ 的嵌入后两个选择独立，故相对迹矩阵也为张量积。代 (3782) 得
$$
        f_p(E_1E_2)\le f_p(E_1)+f_p(E_2)-f_p(B).                     \tag{3783}
$$
若 $E=B(\alpha),\ \alpha^n=z\in S$，$n$ 为相对次数，则幂基给 $\delta$ 的绝对值在符号外为 $n^n z^{n-1}$，由各根处的导数相乘即得。$\alpha$ 在 $T$ 中，因为最小方程清掉与 $p$ 互素的分母后，乘同一分母的根是代数整数。

**圆分底域的恰值。** 对奇素数 $\ell$ 和 $t\ge1$，
$$
 f_\ell(\mathbb Q(i,\zeta_{\ell^t}))
  =f_\ell(\mathbb Q(\zeta_{\ell^t}))=t-\frac1{\ell-1}.                \tag{3784}
$$
令 $\pi=\zeta_{\ell^t}-1$，$e=\varphi(\ell^t)$。其方程 $\Phi_{\ell^t}(1+Y)$ 首一，常数为 $\ell$，模 $\ell$ 为 $Y^e$。在任一 $\ell$ 上方赋值归一 $v(\ell)=1$，故 $v(\pi)>0$，比较常数和最高项得 $v(\pi)=1/e$。在 $\sum_{j<e}b_j\pi^j,\ b_j\in\mathbb Q$ 中非零项的赋值模 1 互异，若和为整则每个 $b_j$ 都在 $R$ 中。故幂基在 $\ell$ 处为整基。对 $(Y^{\ell^t}-1)/(Y^{\ell^{t-1}}-1)$ 于原始根取导数，分母绝对范数为 $\ell^{\ell^{t-1}}$，因为原始 $\ell$ 次根各出现 $\ell^{t-1}$ 次。得第二个等号。加入 $i$ 用 (3782) 和相对幂基判别式 $-4$。若 $p\nmid m$，$\Phi_m$ 模 $p$ 整除可分的 $Y^m-1$，故圆分幂基不添 $p$ 指数。

## 3. 单根式的逐层消去

固定 $g=3$ 或 5 和奇素数 $\ell$。为使辅助域全虚，全部带 $i$。令 $j\ge0$，
$$
 P_j=\mathbb Q(i,g^{1/\ell^j}),\quad
 E_j=P_j(\zeta_{\ell^j}),\quad
 B_j=P_{j-1}(\zeta_{\ell^j})\quad (j\ge1),\quad
 d_j=\varphi(\ell^j).
$$
从 $P_0=E_0=\mathbb Q(i)$ 开始。三域次数依次为 $2\ell^j,2d_j\ell^j,2d_j\ell^{j-1}$。由 [P-NTAIL-98 (Z2)](../n-tail-20261213/ZEROSETS.md) 在模 $4\ell^j$ 的次数公式即得后两式。对 $P_j$，加圆分根后次数已经达到乘积上界，故单根式次数也不能小。因而 $i$、$\zeta_{\ell^j}$ 和正实根的幂基按需取乘积给整的有理基，各个嵌入独立选择。其余各塔同理由 (Z2) 得到所需的次数。

### 3.1 判别式恒等式

有
$$
 \boxed{\quad
 \Delta_{E_j}\Delta_{P_{j-1}}^{d_j}
          =\Delta_{B_j}\Delta_{P_j}^{d_j}\quad(j\ge1).\quad}           \tag{3785}
$$
这是对完整判别式的等式，不只在非分歧处使用。

对任一有理素数 $p\nmid 2\ell g$ 和正整数 $k$，令 $Q=p^k$。某个域的 $-\zeta'/\zeta$ 在 $p^k$ 的 Dirichlet 系数除以 $\ln p$ 是该域整数环到 $\mathbb F_Q$ 的含幺同态数。各 $p$ 上方素理想恰贡献其剩余次数或 0，视该次数是否整除 $k$。这是 [P205 (F3) 前的 Euler 积](../n-tail-20261213/SPLITTING.md) 逐因子展开，因为同态核为一个素理想，大小 $p^f$ 的剩余域正好在 $f\mid k$ 时有 $f$ 种嵌入。这里没有对非 Galois 的 $P_j$ 使用统一的剩余次数。上述四个域均可直接看幂基生成元的独立取值，因为这几个乘积基的判别式在 $p$ 为单位，故模 $p$ 给完整整数环。令 $N_j$ 为 $\mathbb F_Q$ 中 $x^{\ell^j}=g$ 的根数。$P_j$ 的同态数为 $2\mathbf1_{4\mid Q-1}N_j$，$E_j$ 再乘 $d_j\mathbf1_{\ell^j\mid Q-1}$，$B_j$ 则对 $P_{j-1}$ 乘同一因子。若 $\ell^j\nmid Q-1$，循环群上两次幂映射的核大小都是 $(\ell^{j-1},Q-1)$，像相同，故 $N_j=N_{j-1}$。所以
$$
 R(s)=\frac{\zeta_{E_j}(s)\zeta_{P_{j-1}}(s)^{d_j}}
             {\zeta_{B_j}(s)\zeta_{P_j}(s)^{d_j}}
       =\prod_{p\mid2\ell g}\prod_{f\ge1}(1-p^{-fs})^{n_{pf}},
 \qquad n_{pf}\in\mathbb Z,                                         \tag{3786}
$$
右边是有限积。最初在 $\Re s>1$ 成立，因两端提取坏 Euler 因子后对数导数相同，在实轴趋向正无穷时均趋于 1。

四域全虚，均适用 [P205 §§1.1–1.4](../n-tail-20261213/SPLITTING.md) 中从整环格到 (F1) 的证明，和 [SUBFIELD §1.2](SUBFIELD.md) 相同。具体地，上述乘积基的迹配对无退化，嵌入值模至多 5，给相同的格和理想性质。有限类、有限指数单位子格、配对迹对偶 (F5) 与 Gaussian 积分逐项只用全虚嵌入的成对性及范数乘积，不要求共轭全部落回域内。故对这里每个 $[F:\mathbb Q]=2h$ 的域，$(\sqrt{\Delta_F}/(2\pi)^h)^s\Gamma(s)^h\zeta_F(s)$ 有亚纯延拓并在 $s\mapsto1-s$ 下不变。此步不使用 (F6) 或 (F7) 的零点假设。

在该比值中两边总次数相同。令 $D_*$ 为 (3785) 左边除以右边，则 $R(s)=D_*^{1/2-s}R(1-s)$。因此右端的有限积在虚轴不能有零或极点，因为反射后的点实部为 1。若有某个 $p$ 的 $n_{pf}$ 非零，取该 $p$ 的最大这种 $f$，看 $s=2\pi i/(f\ln p)$。同一 $p$ 的小次数不贡献，另一素数的因子也不贡献，否则两素数有相等的正幂。矛盾。因此 $R=1$，$D_*=1$，(3785) 成立。特别，这里没有直接把不分歧处的关系当作完整函数方程。

### 3.2 从恒等式消掉中间的判别式

记 $f=f_\ell$。由 (3785) 有
$$
 f(E_j)-f(P_j)=\frac{f(B_j)-f(P_{j-1})}{\ell}.
$$
$j=1$ 时 $f(B_1)=1-1/(\ell-1)$，$f(P_0)=0$。$j>1$ 时 $B_j$ 在 $E_{j-1}$ 上添 $\zeta_{\ell^{j-1}}$ 的一个 $\ell$ 次根，次数为 $\ell$。故 $f(B_j)\le f(E_{j-1})+1$。迭代并对 $P_j/\mathbb Q(i)$ 用幂基得
$$
 \begin{split}
 f(E_j)-f(P_j)&\le\frac{1-2\ell^{-j}}{\ell-1},\\
 f(P_j)&\le j+\mathbf1_{\ell=g}(1-\ell^{-j}).
 \end{split}                                                         \tag{3787}
$$
对 $t\ge a\ge1$，再升 $t-a$ 次圆分层，每次至多加 1。令 $B=\mathbb Q(i,\zeta_{\ell^t})$，结合 (3784) 得
$$
 f(B(g^{1/\ell^a}))-f(B)
   \le (1-\ell^{-a})\left(\frac{2}{\ell-1}+\mathbf1_{\ell=g}\right).   \tag{3788}
$$
$a=0$ 时两边都是零。指数的节约不是靠把 $\ln\ell$ 看成小常数。对任意大的 $a$，除圆分底域外的增加都由 (3788) 统一控制。

## 4. 加入第二个根式

若 $\ell=3,5$，直接用 (3783)，因 (Z2) 给两根式在 $B$ 上的次数相乘。若 $\ell\ge7$，两底数都是 $\ell$ 处的单位。下证
$$
 f(B(3^{1/\ell^a},5^{1/\ell^b}))-f(B)
         \le\frac{2}{\ell-1}(1-\ell^{-\max(a,b)}) .                  \tag{3789}
$$
一轴指数为零时用 (3788)，以下设 $a,b\ge1$，$A=\max(a,b),\ n=\ell^A$。写 $\alpha=3^{1/\ell^a},\ \beta=5^{1/\ell^b}$，$C_1=\alpha^n,\ C_2=\beta^n$。

在模 $\ell^{3A}$ 的单位中，模 $\ell$ 为 1 的子群为循环群，生成元可取 $1+\ell$。因为
$v_\ell((1+\ell)^{\ell^j}-1)=1+j$，由二项式在每步的最低赋值项归纳即得。故 $C_1^{\ell-1},C_2^{\ell-1}$ 所生的两个子群必一含另一。需要时同时交换两底数、两指数及两个根的记号，设后者被前者包含。存在整数 $k$ 使
$(C_2C_1^{-k})^{\ell-1}\equiv1\bmod\ell^{3A}$。因 $(n,\ell-1)=1$，还存在有理整数 $c_0$，$\ell\nmid c_0$，使 $c_0^n\equiv C_2C_1^{-k}$，取右边的 $n$ 模 $\ell-1$ 逆指数次幂即可。因此
$$
 \xi=\beta\alpha^{-k}/c_0,\qquad \xi^n\in1+\ell^{3A}\mathbb Z_{(\ell)}.
$$

令 $F=B(\alpha),\ E=F(\beta),\ N=[E:F]=\ell^b$（按交换后记号），$T=\mathcal O_E\mathbb Z_{(\ell)}$。$\xi$ 为 $T$ 的单位。对 $j\bmod n$ 写
$$
 z_j=\frac1n\sum_{h=0}^{n-1}\xi^h\zeta_n^{-jh}.
$$
直接展开，在乘积 $z_jz_k$ 中将次数 $\ge n$ 的项按 $\xi^n=1$ 暂时降幂，误差在 $\ell^{3A}T/n^2\subseteq\ell T$。降幂后的卷积里对单位根求和给
$$
             \sum_j z_j=1,\qquad z_jz_k-\mathbf1_{j=k}z_j\in\ell T.   \tag{3790}
$$
第二式在域里先行成立。取 $j=k$ 便知 $z_j$ 对 $T$ 整，故属于 $T$，因为局部化的整数环整闭。也可在 $\ell$ 上方逐处理解，负赋值会使 $z_j^2-z_j$ 的赋值严格为负。

因为 $F$ 含全部 $n$ 次单位根，$E/F$ 的 $N$ 个自同构令 $\beta$ 遍历 $\beta\zeta_N^i$，从而在 $z_j$ 上作步长 $n/N$ 的循环位移。取
$$
 y=\sum_{j=0}^{n/N-1}z_j,\qquad y_i=\tau_i(y),\quad
                 \tau_i(\beta)=\beta\zeta_N^i\quad(0\le i<N).
$$
这些和的下标恰好分割所有剩余类。故由 (3790)
$$
 \operatorname{Tr}_{E/F}(y_i y_j)=\sum_{k=0}^{N-1} y_{i+k}y_{j+k}
                               \equiv \mathbf1_{i=j}\pmod{\ell T},
$$
下标模 $N$。迹行列式是 $\ell$ 上每处的单位。这既给相对线性无关，也由 (3782) 给 $f(E)=f(F)$。再用 (3788) 和交换前后不变的 $A$ 就得到 (3789)。本步无需假设任一单位满足特定的非提升条件。

## 5. 拼合与 $3,5$ 的附加项

仍在 $\ell^t\Vert m$ 处计算。先按 §4 在 $B$ 上添两根式的 $\ell$ 部分，再补 $\zeta_{m/\ell^t}$。此根的相对次数由 (Z2) 等于 $\varphi(m/\ell^t)$，相对幂基不添 $\ell$ 指数。设 $u' = u/\ell^a$。以 $3^{1/u}$ 在当前域上添 $3^{1/\ell^a}$ 的 $u'$ 次根，(Z2) 给相对次数 $u'$。由 (3782)，对 $f_\ell$ 的增加至多
$$
           \mathbf1_{\ell=3}\ell^{-a}(1-1/u').
$$
与 (3788) 中的 $1-\ell^{-a}$ 合并，恰为 $\mathbf1_{\ell=3}(1-1/u)$。对 5 同理。若奇素数 $\ell\nmid m$，则直接按 SPLIT §2.1 的张量幂基逐素数看判别式，只有 $\ell=3,5$ 可能有增加，分别至多 $1-1/u,1-1/v$。2 在 $K$ 中不分歧，加入 $i$ 至多使 $f_2$ 增加 1。其余素数有 $f_\ell(K)\le f_\ell(K_i)$。这就证明 (3781)，也包括空积 $m=1$。

## 6. 放回共同指标

对奇正整数 $H,w$，取 $m=Hw,\ u=v=H$，允许 $(H,w)>1$。有
$$
 \log\mathcal D(Hw,H,H)\le
  \log(cH^3w)-\frac{11}{6}\log H
       +\mathbf1_{3\mid H}\frac32\log3+
        \mathbf1_{5\mid H}\frac34\log5 .                              \tag{3791}
$$
这里 $\log$ 为自然对数。对 $\ell^a\Vert H$，(3780) 给超出 $v_\ell(m)$ 的量分别为
$(3-4\ell^{-a})/(\ell-1)$（$\ell=3,5$）或 $(1-2\ell^{-a})/(\ell-1)$（$\ell\ge7$）。前者用 $3/2,3/4$，后者不超过 $1/6\le a/6$。其余素因子只会使上界更小。这一步并未从 $w$ 取得任何节约。

若只需与 (4) 比较，(3780) 还有 $\mathcal D\le dc$。确实 $\ell^{1-1/(\ell-1)}\le\ell-1$，相当于 $(1+1/(\ell-1))^{\ell-1}\le\ell$，由二项式和 $\sum_{k\ge0}1/k!<3$ 即得。又 $2(1-\ell^{-a})/(\ell-1)=2\sum_{i=1}^a\ell^{-i}\le a$，另一轴亦然。可对符号列沿 PARITYEDGE §2 的同一次数使用乘积基，再乘该处的 $\sqrt{20}$ 和 2，或在有中间域时用 (3782) 的左边。

## 7. 有限复验

本目录运行

~~~sh
python3 -I -B -S code/radicaldisc.py | cmp - code/receipts/radicaldisc.txt
~~~

* 以有理整数无分数消元逐个求 32 个奇素数幂的圆分迹行列式，检验 (3784) 的幂基行列式。
* $p\le1024$，$\ell=3,5,7,11,13$，$g=3,5$，$1\le k\le12,\ 1\le j\le4$，跳过 $p\mid2\ell g$。共 81216 项核 (3786)，其中有 9682 项两个全域计数不相等。$p\le113$ 的一次素数域情形另逐元直接数根 2176 次。
* 在 $n=7,11,13,17,49$ 的 $\mathbb Q(\zeta_n)[Y]/(Y^n-1)$ 内检验 (3790) 的 3029 个卷积系数。由位移对称性把第一下标移到 0。对组和的迹另核 3078 对。这里检验按 $Y^n=1$ 的降幂，实际 $\xi^n-1$ 的误差用正文的整除证明。
* 对所有奇素数 $\ell\le257$ 及 $1\le t\le24,\ 0\le a,b\le t$，用有理数核 (3787) 的递推和 (3791) 的局部指数，共 298296 组。比如 $a=b=t=1$，在 $\ell=3,5,7,97$ 时，(3780) 中未含 $c$ 的 $\ell$ 指数依次为 $11/6,31/20,47/42,9407/9312$。这些是上界，不声称给出每个域的实际判别式。
