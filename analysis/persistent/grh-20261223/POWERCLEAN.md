# 从有限高度的零点和中分离一次素数

## 1. 要求什么信息（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

沿用 [SPLITVARIANCE (1911)–(1914)](SPLITVARIANCE.md) 的原 (12)、schedule C、固定 parity、各颗一次指定的目标和同一份新旧历史。$j\ge256$ 为整数，$X=2^j,\ V=\log X$。行标为有序正奇整数 $u,v$，只取
$$
      P=uv,\quad m=[u,v]<X,\quad 2P^3>X,\quad b=P\varphi(m).
$$
必有 $m>1$。取 [POWERCORR (1929)](POWERCORR.md) 的 $w,W$，$\delta=1/40,\ a=4j$。令
$$
 \begin{split}
 A^*_{uv}={1\over\sqrt X}\!
  \sum_{\substack{l\ {\rm prime},\ l\nmid30m,\ l\equiv3\bmod4\\
        m\mid l-1,\ 9^{(l-1)/u}=25^{(l-1)/v}=1\bmod l}}
                          w(l/X)\log l,\qquad
 \alpha_{uv}={XW(1)+W(0)\over 2b\sqrt X}.
 \end{split}                                                           \tag{2026}
$$

**结论。** 下文 (2030) 算出的实数 $J_{uv}$ 满足
$$
             |A^*_{uv}-J_{uv}|< X^{-5}.                               \tag{2027}
$$
计算 $J$ 除根式分母、整数运算和初等函数外，只需

* 对每行至多 $(j+1)3^{\omega(m)}$ 对**子域**的 Dedekind zeta 非平凡零点及重数，全部 $|\Im s|\le2048j(j+1)$。每个子域的零点都包含在 (2029) 指定的原族零点中。需要识别属于哪个子域的零点，仅知道母域的未标注零点表无此结论。
* 只在 $l\mid30m$ 处的局部 Euler 因子。每处只需到指数 $j+1$，每行所需的不同有理素数总数至多 $3+\omega(m)$。不再查其余素数的高次幂，尤其无需逐颗查到 $(3X)^{1/3}$。这是每行所需的局部信息，不是所有行合在一起的上界。

由此，在上述 GRH 下，只需
$$
 \boxed{\quad \mathfrak G_{\rm ax}\le .0081,\qquad
    \sum_{u,v} P\,(J_{uv}-\alpha_{uv})_+^2
       \le .99 V^2 X^{1/4}\qquad (j\ge256).\quad}                      \tag{2028}
$$
便有原 (12)、(N)、LP，再加 A2、V 有 [REPORT §3.1](REPORT.md) 的结论。$\mathfrak G_{\rm ax}$ 仍为 [AXISCOUPON (1875)](AXISCOUPON.md) 在 $2^{41}<p\le2^{256}$ 的同一个量。**两项均未证明。** (2027) 解决 [POWERCORR §4](POWERCORR.md) 的幂项问题，并不估计 (2028) 里的算术偏差。其代价是子域标记和更高的截断高度。

## 2. 逐行构造与 GRH 使用点

记 $\Sigma$ 为 $m$ 的素因子集。取每个 $1\le e\le j+1$ 的**奇平方自由**数，每个 $T\subseteq\Sigma,\ R\subseteq\Sigma\setminus T$。定义
$$
 \begin{split}
 U&=\prod_{r\in T} r^{(v_r(u)-v_r(e))_+},\qquad
 B=\prod_{r\in T} r^{(v_r(v)-v_r(e))_+},\\
 H&=\{z\in(\mathbb Z/m)^\times:z^e=1,\quad
                      z\equiv1\bmod r\ (r\in T\cup R)\},\\
 E&=\mathbb Q(\zeta_m)^H,\qquad
 F=E(9^{1/U},25^{1/B}),\qquad F'=F(i),\\
 K&=\mathbb Q(\zeta_m,9^{1/U},25^{1/B}),\qquad L=K(i),\qquad
 d=\varphi(m)UB/|H|.                                                   \tag{2029}
 \end{split}
$$
$B$ 在此只表示第二个缩小分母，不是 (1912) 的中心。设 $c_F(n)$ 是 $-\zeta'_F/\zeta_F$ 的 Dirichlet 系数，$c_{F'}$ 同理。写
$$
 \begin{split}
 Q_e(G)&=\sum_{\substack{\rho\ {\rm of}\ G\\ |\Im\rho|\le2048je}}
                    X^{\rho/e} W(\rho/e),\\
 D(e,T,R)&=\frac{X^{1/e} W(1/e)+W(0)-2 Q_e(F)+ Q_e(F')}
                              {2de\sqrt X}\\
 &\quad-\frac1{\sqrt X}\sum_{l\mid30m\ {\rm prime}}\ \sum_{1\le k\le(j+1)/e}
      w(l^{ke}/X)\left(\frac{c_F(l^k)}d-\frac{c_{F'}(l^k)}{2d}\right),\\
 J_{uv}&=\sum_{e}\mu(e)\sum_{T,R}(-1)^{|R|}D(e,T,R).
 \end{split}                                                           \tag{2030}
$$
$Q_e$ 只取开带内的零点，按重数，实数性来自共轭配对。局部项前**没有** $1/e$。这里 $X^{1/e}$ 是缩放位置，$1/e$ 来自对连续变量作 Mellin 变换的代换。对 $e=1$ 全部 $T,R$ 也按上式，尽管许多项能成对消掉。

### 2.1 域和次数

若 $z\equiv1\bmod r$，$r$ 奇素数，则 $v_r(z^e-1)=v_r(z-1)+v_r(e)$（取整数代表 $z>1$）。因为幂次与 $r$ 互素时除去 $z-1$ 后模 $r$ 为该幂次；幂次 $r$ 时二项展开第一项的赋值恰低于其它各项，依次迭代即可。所以 $H$ 作用平凡于 $\zeta_{[U,B]}$。$H$ 是子群且不含 $-1$，因为 $m>1$ 奇、$e$ 奇。从而 $E$ 是全虚 Galois 域，并含所需单位根；$F,F'$ 亦是全虚 Galois 域。

[基线 P98 (Z2)](../n-tail-20261213/ZEROSETS.md) 给出 $K$ 在圆分域上的次数 $UB$；两个单项式的相应乘积基在 $E$ 上仍独立。故 $[F:\mathbb Q]=d$，$[F':\mathbb Q]=2d$（$i\notin K$，见 [SPLIT §2.1](SPLIT.md)）。$K=F(\zeta_m),\ L=F'(\zeta_m)$。三次相对扩张 $K/F,L/F',F'/F$ 都是添加单位根。

**这里不扩充 GRH。** 对每个 (2029) 只用原文两族三元组 $(m,U,B)$ 的 GRH，$U,B$ 均为 $m$ 的约数。为核对这一点，把 [PARITYEDGE §2.1 (1220)](PARITYEDGE.md) 中添加的单位根次数从 $4,60$ 也取为 $m$。该证明在任意固定整数 $m>1$ 原样有效。具体地，删掉 $m$ 上的因子后，模 $m$ 的范数类是相对 Frobenius 的值，因 $x^m-1$ 在这些位置可分。对相对群的所有特征逐个延拓到 $(\mathbb Z/m)^\times$，逐素理想相乘给出该节的分解。对每个逆理想类选与 $m$ 互素的整理想 $\mathfrak c$，按 $m\mathfrak c$ 分陪集，权在每个陪集上常数且在零点为 0。该证明中的小端零频项至多在 $s=1$ 有极点，非零频的 Gaussian 上界只将有限陪集数改为 $m^{[F:\mathbb Q]}$，对 $F'$ 也同样。因而三个 zeta 商在开带全纯。$F,F'$ 的零点重数分别不超过 $K,L$ 的，也有 $F$ 的不超过 $F'$ 的。这里没有使用一般 Artin 全纯性。

### 2.2 局部计算确为有限

对于每个 $l\mid30m$，$\mathcal O_F/l\mathcal O_F$ 的极大理想给出剩余次数 $f_i$，故
$$
                  c_F(l^k)=\log l\sum_{i:f_i\mid k} f_i .
$$
这包括分歧处，不能在此另乘分歧指数。可以取 $\sum_{z\in H}\zeta_m^{az}$ 中的极大独立组作 $E$ 的有理基，因群求和投影满射到不变空间。乘 $3^{a_1/U}5^{a_2/B}$（$0\le a_1<U,0\le a_2<B$）得代数整数的有理基，$F'$ 再附加乘 $i=\sqrt{-1}$ 的一套。单位根用有理多项式运算，两个奇分母可把底数换成 $3,5$。令格为这些基向量的整数张成。整数环介于它与迹对偶格之间。在有限商中用乘法矩阵的特征多项式是否整系数筛选整数，再在有限环上枚举极大理想即可。筛选等价性由 Cayley–Hamilton 及代数整数的共轭仍整得到。此算法仅说明有限性，无可行运行时间断言。

## 3. 两次反演

### 3.1 对单个素数幂做包含排除

取 $l\nmid30m$ 的素数及 $k\ge1$，写 $y=l^k$。对 $s,t\mid m$ 在 $[s,t]\mid y-1$ 时用记号
$$
  B_l(y;s,t)=\mathbf1_{\{9^{(y-1)/s}=25^{(y-1)/t}=1\bmod l\}} .
$$
否则定义为 0。对 (2029) 每一项有
$$
 \frac1{\log l}\left(\frac{c_F(l^k)}d-\frac{c_{F'}(l^k)}{2d}\right)
 =\mathbf1_{y\equiv3\ (4)}\,\mathbf1_{y\bmod m\in H}\, B_l(y;U,B).       \tag{2031}
$$

为避免在特征 $l$ 下除以 $|H|$，从 $K$ 做下降。[P98 (Z1)](../n-tail-20261213/ZEROSETS.md) 的证明给出模 $l$ 后再对代数闭包扩标量，整数环变成 $\varphi(m)UB$ 个点上的函数。每点由一个本原 $m$ 次根及两个根式的值给出。因为次数等于可能取值数，所有组合都出现。$H$ 固定两个根式、置换本原单位根，这些自同构在 $K$ 中存在，因为单项式构成圆分域上的基，其乘法只需幂次约低。它们的固定域就是 $F$。$H$ 在点上自由作用。$\mathcal O_F/l\mathcal O_F$ 注入相应的 $K$ 上的环，因为在 $F$ 内除以 $l$ 后若为 $K$ 中的代数整数也是 $F$ 中的代数整数。扩标量后像的维数 $d$ 等于轨道数，恰为不变函数环。

$k$ 次 Frobenius 固定一条轨道，当且仅当 $y\bmod m\in H$ 且两根式的值均在 $\mathbb F_y$ 内。在前一条件下 $[U,B]\mid y-1$，故后一条件由有限域乘法群的幂映射恰为 $B_l(y;U,B)=1$，各轨道同时满足或同时不满足。固定轨道数即各个 $f_i\mid k$ 的剩余次数之和。$F'$ 的计算另要求 $y\equiv1\bmod4$（同样从 $L$ 下降）。这证明 (2031)。

现在 $e$ 奇，$y^e\equiv y\bmod4$。若 $y^e\not\equiv1\bmod m$，(2031) 的每项均为零。否则，对给定 $T$，在 $R$ 上作带符号和后只保留
$$
                   T=\{r\in\Sigma:r\mid y-1\}.
$$
令 $S_e=1+y+\cdots+y^{e-1}$。对这个 $T$ 有
$$
       U=u/(u,S_e),\qquad B=v/(v,S_e).
$$
对 $r\in T$ 由 §2.1 得 $v_r(S_e)=v_r(e)$，对其余 $r\in\Sigma$ 因 $m\mid y^e-1$ 则 $v_r(S_e)\ge v_r(m)$。又 $U\mid y-1$，$S_e/(u,S_e)$ 与 $U$ 互素。将 $9^{(y-1)/U}$ 再取 $S_e/(u,S_e)$ 次幂，不会改变它是否为 1，因为其阶整除 $U$。第二根式同理。故
$$
 \sum_{T,R}(-1)^{|R|}\left(\frac{c_F(l^k)}d-\frac{c_{F'}(l^k)}{2d}\right)
    =(\log l)\,\mathbf1_{l^{ke}\equiv3\ (4)}
      \mathbf1_{m\mid l^{ke}-1} B_l(l^{ke};u,v).                      \tag{2032}
$$
右边除 $l$ 外只读 $ke$。尤其三次幂分支并非一律对应 $l^k\equiv1\bmod m$。例如 $l=7,\ u=v=m=57,\ k=1,\ e=3$，$7^3-1=6m$，右端非零，而左端来自非平凡圆分投影。

### 3.2 对幂次反演

对 (2032) 乘 $w(l^{ke}/X)/\sqrt X$，先只加 $l\nmid30m$。$w$ 的支撑说明 $l^{ke}<2\exp(\delta)X<4X$，故 $ke\le j+1$。同一幂次 $n=ke$ 若为偶数，因 (2032) 的符号条件不计；若为奇数，再乘 $\mu(e)$ 对 $e$ 加和，该项的倍数是
$\sum_{e\mid n}\mu(e)=\mathbf1_{n=1}$，逐素因子展开即得。因此用全 Dirichlet 系数和代替 (2030) 的零点部分时，再减该式列明的局部项，所得是 **(2026) 的精确一次和**。$2$ 及奇分歧素数已在反演之前排除，没有假定它们的 (2031) 也成立。

## 4. 归一化、截断和应用

对 (2029) 的 $F,F'$ 用 [SPLIT (6)–(7)](SPLIT.md)，平滑权换为 $w(t^e)$，尺度 $X^{1/e}$，变换 $W(s/e)/e$。这两个域全虚，归一化 Gamma 对数导数抵消。说明沿用显式公式的两个细节。

1. 对 §2.2 给出的基，嵌入矩阵的每一项模至多 $15m$。列长乘积再平方给任一域（次数 $n$）的判别式上界 $(225m^2 n)^n$，因为这个整数格的判别式还需除去格指数的平方。故 [P205 §§1.1–1.4](../n-tail-20261213/SPLITTING.md) 的全虚域理想格、Gaussian 积分与延拓适用。SPLIT §3.1 成对展开用的圆盘上界可将其中 $1000 n(R+5)$ 换成 $1000m^2n(R+5)$，由该段同一估计即可。这里无需对该常数取跨域最大值，截断由下面的母域给出。
2. 对数坐标缩小 $e$ 倍后，第一重卷积的肩宽和其余平移同时缩小，缩放后的支撑下端在 $\exp((V-\delta)/e)>1$。故 SPLIT §3.2 的常数积分仍为零，两个极点项为 $X^{1/e} W(1/e)/e$ 和 $W(0)/e$。例如在实部 2 上，两段指数差各取绝对值，首个卷积和区间的乘积变换模可用 $10^4 a e/(1+|\Im s|^2)$，余下平移的因子乘积模小于 2。对每一行可沿该节逐零点对积分。于是对全部 $l,k$ 的 Dirichlet 和恰为 (2030) 第一项中 $Q_e$ 改取不截断的值。

**本处 GRH 只用两族 $(m,U,B)$，经 §2.1 传至 $F,F'$。** 按 [POWERCORR §3](POWERCORR.md) 的 (8) 计算，对 $L$ 用 $UB\varphi(m)\le X^3$ 得
$$
 \frac1{2d}\sum_{\rho\ {\rm of}\ F'}\frac1{1+\gamma^2}
 \le\frac{|H|}{2\varphi(m)UB}
          \sum_{\rho\ {\rm of}\ L}\frac1{1+\gamma^2}
 \le 2|H|V\le2XV,\qquad \rho=1/2+i\gamma.
$$
每个 $F'$ 零点在两域之差的净重数绝对值不超过自身重数。令 $Y_e=2048je$，当 $|\gamma|\ge Y_e$ 时，(1929) 的区间变换模至多 $(\log 2+\delta)\exp((\log2+\delta)/2)<2$。每次均匀卷积的变换取两端指数的模相加后，得到
$$
 |W(\rho/e)|\le 2\left(\frac{3ae}{\delta|\gamma|}\right)^a
                  \le2 X^{-8}\frac{Y_e^2}{\gamma^2},
$$
因为 $3ae/(\delta Y_e)=480/2048<1/4$。$X^{1/(2e)-1/2}/e\le1$，故单项误差至多 $8XV X^{-8}Y_e^2$。又 $3^{\omega(m)}\le m<X$，合计误差至多
$$
 8V(j+1)(2048j(j+1))^2 X^{-6}<X^{-5}.                                  \tag{2033}
$$
在 $j=256$ 用 $V<.7j$ 代入，此后系数比至多 $(257/256)^6<2$。这给出 (2027)。

每个 (1911) 的素数都大于 $X>m$，在 $A^*$ 中付至少 $V/\sqrt X$。由 [POWERCORR (1935)](POWERCORR.md) 的中心比较，
$$
    \frac V{\sqrt X}(N_{uv}-B_{uv})_+
      \le(J_{uv}-\alpha_{uv})_++X^{-5}.
$$
用 $\sum P\le X^4$ 及 (2028) 得
$$
      \frac V{\sqrt X}\sqrt{\mathcal E_j}
          \le \sqrt{.99}\,V X^{1/8}+X^{-3}<V X^{1/8}.
$$
这便是 (1914) 第一行，证明完毕。最后一步所继承的 GRH 同 SPLITVARIANCE §1，真指标用 [EXACTSIEVE](EXACTSIEVE.md) 的两族 $(m_a,Ca,Ca)$ 或第一族 $([60,m_a],Ca,Ca)$，$a_{256}$ 用 [PLAINPOWER (1526)](PLAINPOWER.md) 的两族 $(C,C,C),(Ca,C,C)$ 与第一族 $([60,Ca],C,C)$，各自的 $a$ 仅在对应篇中取值。高次幂与虚质量用第一族 $(1,1,1)$。

## 5. 检查及限制

~~~sh
python3 -I -B -S code/powerclean.py | cmp - code/receipts/powerclean.txt
~~~

[收据](code/receipts/powerclean.txt) 对奇 $3\le m\le91$ 的全部 $[u,v]=m$，$e=1,3,5,7,11,13,15,21,35$，用半直积中的根式平移坐标检查 2439 行的次数恒等式。即对 $z^e=1$，两坐标平移的 $e$ 次合成为 $(S_e(z)i,S_e(z)h)$，其中 $S_e(z)=1+\cdots+z^{e-1}$。零平移有 $(u,S_e(z))(v,S_e(z))$ 个原像，故总数除以 $\varphi(m)uv$ 必等于 $\sum(-1)^{|R|}/d$。16551 项中有 7056 个负项；$m\le23$ 另逐个验 48335 个群元素。真实的奇次素数幂检验用了 140352 个行与位置的组合，3614 个命中中有 3607 个高次幂，全部按系数相消，7 个一次素数全部保留。另有 6096 次直接在多项式商环中复核。未作真实 zeta 零点数值计算。

本地检索范围含 P98、P205、SPLIT、LAYERS、PARITYEDGE、POWERCORR。未以未经核对的外部反演或 Hecke 定理为依据。本节只把已有平方偏差所需的局部信息减至分母所带的素数以及 2、3、5；子域的个数及对每一行的有符号合并仍是代价。若在合并之前取每一项的绝对值，(2032) 与幂次反演的抵消均不成立。

## 6. 把逐行精度提到负幂仍不自动给出联合精度（P-GRH-142 续，CONDITIONAL）

在 [EMPIRICAL (1889)–(1905)](EMPIRICAL.md) 的第 1 窗，置 $X=X_1,\ V=\log X$。只将 (2026) 中的真局部值在 $E_1$ 处按该文替换，其余不动，所得 $\widehat A^*_{uv}$。令
$$
         \eta_{uv}=\widehat A^*_{uv}-A^*_{uv},\qquad
         \widehat J_{uv}=J_{uv}+\eta_{uv}.
$$
$\widehat J$ 是在合并后改动的**实数表**。不赋予它 Dedekind zeta 零点的含义，也不要求它能由 (2030) 的某份零点表合成。该表满足
$$
 \boxed{\begin{gathered}
    |\widehat A^*_{uv}-\widehat J_{uv}|<X^{-5},\qquad
    0\le\eta_{uv}\le 2V X^{-.409},\qquad
             \sum P^{2/5}\eta_{uv}^2\le V^{-717},\\
    \sum P(\widehat J_{uv}-\alpha_{uv})_+^2
         \ge\frac{X^{.545}}{32V^{1998}}>X^{.544}.
 \end{gathered}}                                                         \tag{2034}
$$
特别是若真实表满足 (2028)，在第一行所列的逐行和**合计**误差内就有使第二个不等式失败的表。真实表若不满足 (2028)，则无需改动就失败。第二行没有用先行的第 0 窗或其历史。

**证明。** 原指标 $A,B\le V^{100}$ 在该窗各为常数，改后为 $\ell A,\ell B$，其中 $X^{.455}<\ell<2X^{.455}$ 是随位置变化的素数。每处 $(p-1)/2=\ell F_0$。因 $u,v$ 奇，(2026) 两个幂条件等价于两个指标分别是 $u,v$ 的倍数，所以没有负变化。新增行必有
$$
           \ell\mid m,\qquad m\mid\ell[A,B],\qquad
                     P\le4X^{.91} V^{200}.
$$
因此一行只能涉及一种 $\ell$，否则 $m>X^{.91}$，而右侧给 $m<2X^{.455}V^{200}<X^{.456}$。每个 $\ell$ 最多 $X^{.091}$ 颗，见 (1899)。每颗在每行加 $\log p/\sqrt X\le2V/\sqrt X$，至多有 $4AB$ 行。因 $|E_1|\le2X^{.545}/V^{1000}$，得 $\sum\eta\le16 X^{.045}/V^{799}$。由此
$$
 \sum P^{2/5}\eta^2
 \le 2X^{.364}V^{80}\,(2V X^{-.409})(16 X^{.045}/V^{799})
       =64 V^{-718}.
$$
这里恰无 $X$ 的幂次损失。对每种出现的 $\ell$，取 $(u,v)=(\ell,\ell)$。写其人数为 $n_\ell$，则 $\eta_{\ell,\ell}\ge Vn_\ell/\sqrt X$，因为原指标小于 $\ell$。该行满足 $2P^3>X$，中心 $\alpha_{\ell,\ell}\le1.08 X^{-.865}$。即使真实 $A^*=0$，仍有
$$
       \widehat J_{\ell,\ell}-\alpha_{\ell,\ell}
                  \ge Vn_\ell/(2\sqrt X).
$$
按 $\ell$ 求平方和，用 $\sum n_\ell^2\ge |E_1|^2/(2X^{.455})$，下界正是 (2034) 第二行。尺度比较同 [ORDERBINS §1.1](ORDERBINS.md)，$V^{10^{10}}<\exp(V^{.001})$ 且 $\log V>2^{1999}$。

**GRH 使用和核验。** 使用 (2027) 时只用 §2.1 列的两族。引用 (1890)、(1899) 的真位置选取和共用限制时，GRH 完全按 [ORDTRIM §6.2](ORDTRIM.md) 的真域清单，未在替换后调用零点结论。下列程序核严格指数比较及该文 36 个小位置的 504 对分母，126 对未变、252 对单分母带 $\ell$，另 126 对同时带 $\ell$。数值检验没有把缩小的 $p$ 当作 (1889) 范围内的样本。

~~~sh
python3 -I -B -S code/powershift.py | cmp - code/receipts/powershift.txt
~~~

(2034) 仅限制逐行或较轻权的误差传递方法。它不排除真零点之间有 (2028) 所需的额外关联，亦不是对 GRH 逻辑强度的断言。
