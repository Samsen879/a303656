# 两族在分歧素数处的 Euler 系数与低零点校正

## 1. 只用有理整数的公式（P-GRH-103 续，PROVED）

本篇 §§1–4 不用 GRH。设 $a$ 为任意正奇数，$u,v\mid a$ 正，$\epsilon=0,1$。写
$$
 K_\epsilon=\mathbb Q(\zeta_{4^\epsilon a},3^{1/u},5^{1/v}),
 \qquad n_\epsilon=2^\epsilon uv\varphi(a).
$$
根取正实。因分母奇，这正是 [TILTED (4060)](TILTED.md) 的两域，次数由 [P98 (Z2)](../n-tail-20261213/ZEROSETS.md)。$\ell$ 表示有理素数，$s$ 为正整数。记 $c_F(N)$ 为 $-\zeta'_F/\zeta_F$ 的 Dirichlet 系数。以下给出有理数
$$
            R_\epsilon(\ell,s)=
                \frac{c_{K_\epsilon}(\ell^s)}{n_\epsilon\ln\ell}.
                                                                    \tag{4700}
$$
实际上 $R_\epsilon$ 是 $0$ 或分歧指数的倒数。

**在 2 处。** 有
$$
 R_\epsilon(2,s)=2^{-\epsilon}\mathbf1_{a\mid 2^s-1}.                 \tag{4701}
$$

**在奇素数处。** 写
$$
   a=\ell^t a_0,\quad u=\ell^i u_0,\quad v=\ell^j v_0,\qquad
   \ell\nmid a_0u_0v_0 .
$$
按 $b=3,5$ 顺序取 $d_b=u_0,v_0$。置 $E=\varphi(\ell^t)$，其中 $\varphi(1)=1$。令
$$
 \begin{split}
 r_\ell&=\begin{cases}
 i+j,&\ell=3,5,\\
 \max\{0,\ i+1-v_\ell(3^{\ell-1}-1),\
                 j+1-v_\ell(5^{\ell-1}-1)\},&\ell>5 ,
 \end{cases}\\
 e_\ell&=E\ell^{r_\ell}\cdot
       \begin{cases}
        u_0,&\ell=3,\\
        v_0,&\ell=5,\\
        1,&\ell>5.
       \end{cases}                                                \tag{4702}
 \end{split}
$$
则
$$
 \boxed{\quad
 R_\epsilon(\ell,s)=\frac1{e_\ell}
  \mathbf1_{\{4^\epsilon a_0\mid\ell^s-1,\ \
       b^{(\ell^s-1)/d_b}\equiv1\bmod\ell\
                         (b=3,5,\ b\ne\ell)\}} .
 \quad}                                                            \tag{4703}
$$
先查整除，再取幂。只需将 $\ell^s-1$ 约到模 $(\ell-1)d_b$，对赋值也只须分别算到模 $\ell^{i+1}$ 和 $\ell^{j+1}$。特别在 $\ell>5$ 处不可把两个 $\ell$ 幂的指数相加。例如 $\ell=7,\ a=u=v=7$ 给 $e_7=42$。在 $\ell=11,\ a=u=11,\ v=1$，因 $3^{10}=59049\equiv1\bmod121$，故 $e_{11}=10$。

由此 [TILTED (4063)](TILTED.md) 的局部差为
$$
 \frac{D_a(\ell^s)}{\ln\ell}=R_0(\ell,s)-R_1(\ell,s)=
 \begin{cases}
   \tfrac12\mathbf1_{a\mid 2^s-1},&\ell=2,\\
   \mathbf1_{\ell^s\equiv3\bmod4}R_0(\ell,s),&\ell\ \text{奇}.
 \end{cases}                                                       \tag{4704}
$$
它在所有位置非负，含 $\ell\mid30a$。这允许删去 (4064) 的若干正校正来做上界。但 §5 显示，漏掉某些无穷子列会使相应充分条件不可能成立。

**与已有推导的关系。** 先查本库 [LIFTPOWER §§3、6](LIFTPOWER.md)、[RADICALDISC §§3–5](RADICALDISC.md)、[RAYTRACE §§2–3](RAYTRACE.md)、[FLATHEIGHT (2315)](FLATHEIGHT.md) 和基线的理想分解。LIFTPOWER 保留相对分歧的倍率，用放大模数消去局部项。此处求出绝对的 $e_\ell$ 和剩余次数条件，在原模数即可代回 (4064)。以下从约化映射给出证明，不依赖未经核验的局部域公式。

## 2. 只看 $\ell$ 主分量

以下均以 $\ell$ 为奇素数。对有限 Galois 数域 $A$，选定一份整数环的含幺约化映射 $\lambda:\mathcal O_A\to\overline{\mathbb F}_\ell$，其核记为 $\mathfrak p$。记 $\mathscr D$ 为固定该核的群，$\mathscr I$ 为固定该映射的群。由 [LIFTPOWER §3.1](LIFTPOWER.md) 的传递性及 [P205 §1.1](../n-tail-20261213/SPLITTING.md) 的理想分解，
$$
  |\mathscr I|=e(A),\qquad |\mathscr D|=e(A)f(A),\qquad
  \frac{c_A(\ell^s)}{[A:\mathbb Q]\ln\ell}
                         =\frac{\mathbf1_{f(A)\mid s}}{e(A)}.         \tag{4705}
$$
确实，所有上方素理想分歧指数 $e$ 和剩余次数 $f$ 一致，素理想数乘 $ef$ 是次数，每个核有 $f$ 个映射。对 Galois 子域，惯性群的限制满射，因为任一延拓作用后的映射仍在同一纤维，按该纤维上的传递性可调回。分解群对正规子域的限制落在其分解群。$\mathscr I$ 在 $\mathscr D$ 中正规，因 $\mathscr D$ 通过在有限剩余域上的作用给出以 $\mathscr I$ 为核的同态。

还要用 $\mathscr I$ 的不动域 $B=A^{\mathscr I}$ 在此核下分歧指数为 1。这也可从同一个计数直接看出。$A/B$ 是 Galois，每个限制至同一个 $\mathcal O_B$ 映射的纤维为单点，所以所选 $\mathfrak p$ 下方的素理想在 $A$ 中只有一个延拓，剩余次数不变。相对分歧指数为 $|\mathscr I|$。这里相对次数等于各个相对 $ef$ 之和，可将 $\mathcal O_A$ 局部化到下方素理想，得到相对次数秩的自由模（局部底环每个非零理想由赋值最小元生成，无扭有限模逐坐标消元即可）。在剩余域上数模该素理想的维数，再按上方素理想的幂次分层，各层贡献相对剩余次数。由分歧指数相乘和 (4705) 得证。以后 $v$ 表示 $\mathfrak p$ 给出的赋值并除以 $e(A)$，所以 $v(\ell)=1$ 且在 $B^\times$ 上取整数值，$v$ 作赋值时总带括号，和分母 $v$ 区分。

对
$$
       A=\mathbb Q(\zeta_{\ell^t},3^{1/\ell^i},5^{1/\ell^j})
$$
若 $t=0$ 则 $A=\mathbb Q$。以下设 $t>0$。按 [LIFTPOWER §3.2](LIFTPOWER.md)，写绝对基域上的自同构为 $(x,z)$，乘法为
$$
     (x,z)(y,w)=(x+zy,zw),\qquad
     x,y\in N=\mathbb Z/\ell^i\oplus\mathbb Z/\ell^j,\quad
     z,w\in H=(\mathbb Z/\ell^t)^\times .
$$
$\mathscr I$ 向 $H$ 满射，由 $\ell$ 幂圆分域只有一份约化。取 $(x,-1)\in\mathscr I$，以一个平移共轭改变所选的约化映射，使 $(0,-1)\in\mathscr I$，因 2 在 $N$ 上可逆。对 $(y,w)\in\mathscr D$ 和 $(0,-1)$ 取交换子得 $(2y,1)\in\mathscr I$，故 $(y,1)\in\mathscr I$。应用到 $\mathscr I$ 的每个元素，先得 $(0,H)\subseteq\mathscr I$，再得
$$
         \mathscr D=\mathscr I=L\rtimes H,\qquad
               L=\mathscr I\cap N,\qquad f(A)=1.                    \tag{4706}
$$
这里 $(0,H)$ 表示所有 $(0,w)$。因此只差 $|L|$。

## 3. 用整乘幂读出平移部分

令 $n=\ell^t$，对 $x\bmod\ell^i,\ y\bmod\ell^j$ 取非负代表，写
$$
 z=3^{x/\ell^i}5^{y/\ell^j},\qquad
 b=z^n=3^{x\ell^{t-i}}5^{y\ell^{t-j}},\qquad
 r=v_\ell(b),\qquad b_0=b/\ell^r .
$$
精确地有
$$
 \boxed{\qquad
 z\in B\quad\Longleftrightarrow\quad
 n\mid r,\qquad b_0^{\ell-1}\equiv1\bmod\ell^{t+1}.
 \qquad}                                                            \tag{4707}
$$
必要性中，$v(z)=r/n$ 在 $B$ 上为整数。$\xi=z/\ell^{r/n}$ 是当地的单位，剩余域由 (4706) 为 $\mathbb F_\ell$，故 $v(\xi^{\ell-1}-1)\ge1$。逐次取 $\ell$ 次幂，用二项式展开即有第二个条件。

反过来，先证对每个正整数 $k$ 都有整数 $h$ 满足 $h^n\equiv b_0\bmod\ell^k$。取 $k\ge t+1$ 即够。单位群中 $x\mapsto x^{\ell-1}$ 的像恰是 $1+\ell\mathbb Z$ 模 $\ell^k$ 的群，因为后者阶为 $\ell^{k-1}$，其上取 $\ell-1$ 次幂可逆。此群由 $1+\ell$ 生成，因为二项展开给 $v_\ell((1+\ell)^{\ell^j}-1)=1+j$。它的 $n$ 次幂像恰是 $1+\ell^{t+1}\mathbb Z$ 的像。因此 $b_0^{\ell-1}$ 有 $n$ 次根，再由 $(n,\ell-1)=1$ 即得 $b_0$ 也有 $n$ 次根。

取 $k>n$，因为
$$
             \prod_{\eta^n=1}(h-\eta\xi)=h^n-b_0 ,
$$
至少有一个 $v(h-\eta\xi)>1$，含乘积为零的情形。这样的根只有一个，因任意两根之差的赋值是某个 $1/\varphi(\ell^b)\le1/2$，$1\le b\le t$，用 [LIFTPOWER §3.1](LIFTPOWER.md) 的单位倍关系即可。$\mathscr I$ 保持 $v$，所以固定这个根。特别是 $(0,-1)$ 固定 $\xi$ 而把 $\eta$ 送到 $\eta^{-1}$，故 $\eta=1$，从而 $z\in B$。这里若没有先选定 (4706) 中的共轭，不能直接将某个固定的根认作所选正实根。

通过 (4706)，$z\in B$ 的 $(x,y)$ 正好是 $L$ 在 $N$ 的标准字符配对下的零化子。个数为 $|N|/|L|$，可对 $L$ 与所有字符双重求和。因此 $|L|$ 等于以下同态的像大小，
$$
       (x,y)\longmapsto
       (r\bmod n,\ b_0^{\ell-1}\bmod\ell^{t+1}) .                   \tag{4708}
$$
加法进位只多出有理数的 $n$ 次幂，映入单位元。当 $\ell=3$，第一坐标有 $\ell^i$ 个值，第二坐标由 5 给出 $\ell^j$ 个值，因为 $v_3(5^2-1)=1$。在 5 处交换，使用 $v_5(3^4-1)=1$。在 $\ell>5$ 处，第一坐标恒为零，第二坐标落在上面给出的循环群内。两个轴在其中分别生成的子群阶为
$$
    \ell^{[i+1-v_\ell(3^{\ell-1}-1)]_+},\qquad
    \ell^{[j+1-v_\ell(5^{\ell-1}-1)]_+},
$$
再用每取一次 $\ell$ 次幂，正赋值恰加一。两个子群中一个包含另一个。由此 $|L|=\ell^{r_\ell}$，故 $e(A)=E\ell^{r_\ell}$。

## 4. 添入其余根式

先在奇素数 $\ell$ 处令
$$
         F=\mathbb Q(\zeta_{4^\epsilon a_0},\
                          b^{1/d_b}: b=3,5,\ b\ne\ell).
$$
这里 $F$ 是数域。它在 $\ell$ 处不分歧，且 $f(F)\mid s$ 当且仅当 (4703) 中的两个条件成立。确实圆分幂基和所列根式幂基的积给满秩整阶，由 (Z2)。各多项式约化后可分，圆分一项由 $X^{4^\epsilon a_0}-1$ 得到，故这个阶模 $\ell$ 已有次数那么多到代数闭包的不同点。其迹配对不退化（有限域可分代数的迹），于是格指数在 $\ell$ 处为单位。各多项式在 $\mathbb F_{\ell^s}$ 全分裂的充要条件，即 (4703) 中的条件，因 $d_b\mid a_0$。同一论证用于 $\ell=2$ 且 $\epsilon=0$，此时 3 和 5 都模 2 为 1，只有 $a\mid 2^s-1$ 一个条件。

回到奇 $\ell$。$K_\epsilon$ 为 $A,F$ 的合成，若 $\ell=3,5$ 则还要添入 $\ell^{1/d_\ell}$，因为每一轴的两种分母互素。记所添根的分母为 $d$，没有此根时置 $d=1$。对 $K_\epsilon$ 的分解群，限制到 $F$ 后的核大小至多 $e(A)d$，因在 $A$ 上至多有 (4706) 的 $e(A)$ 种作用，剩下一根至多有 $d$ 种像。核含整个惯性群。另一方面，$e(K_\epsilon)$ 是 $e(A)$ 的倍数，也是 $d$ 的倍数，后者直接由所添根的赋值 $1/d$。$d>1$ 时 $\ell-1=2$ 或 4，而 $d$ 奇且与 $\ell$ 互素，故 $(d,e(A))=1$。这迫使
$$
         e(K_\epsilon)=e(A)d=e_\ell,\qquad
         f(K_\epsilon)=f(F).                                        \tag{4709}
$$
后式因分解群除以核后大小至多为 $f(F)$，而剩余域包含 $F$ 的剩余域。所得 (4703) 也包括 $\ell\nmid30a$ 的普通项。在 2 处添入 $i$ 使次数增加一倍，$\mathbb Q(i)$ 在 2 处全分歧，故 $e$ 乘 2 且 $f$ 不变，得到 (4701)。代回 (4700) 即证 (4704)。

## 5. 不能省去一个固定底数的一列幂（P-GRH-142 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

以下只使用 (4060)–(4061) 各行的两个域 $(a,u,v)$，且只通过 (4068)。先比较本库 [POWERCORR §4](POWERCORR.md) 的逐窗反例和 [ZETAR](ZETAR.md) 的幂次项。这里用的是 TILTED 的行权、**固定**有理素数且**固定**圆分模数中这个素数的赋值。

任选一个 $\ell>5$、$\ell\equiv3\bmod4$ 的素数和任意固定整数 $w_0\ge0$。也可取 $\ell=2,w_0=0$。固定 (4061) 的任一种类型。从 (4064) 的校正表中删去该型满足 $v_\ell(a)=w_0$ 的行上底数 $\ell$ 的各项，**其它校正全部照旧**。则 (4065) 和 (4084) 修改后的左边都是 $+\infty$。甚至只删以下每行一项就够。

若 $\ell=2$ 取 $b_0=2$，否则取不小于 $w_0+2$ 的最小奇数 $b_0$。对 $k\ge k_0=\lceil(1+256/b_0)/2\rceil$ 置
$$
 s=b_0(2k+1),\quad N=\ell^s,\quad
 a=m=u=v=\ell^{w_0}\frac{N-1}{\ell^{b_0}-1},\qquad d=1.             \tag{4710}
$$
这些是不同的奇模数，因为商为奇数项之和，首项为 1。$v_\ell(a)=w_0$ 且
$$
   s\ge2b_0+256,\qquad
   N\ell^{w_0-b_0}\le m,\qquad 2m\le N .
$$
末式用 $\ell^{b_0}-1\ge2\ell^{w_0}$。故 $m>2^{256}$，两种行都存在，均有 $A=\ln(2m)\le\ln N\le B$，从而 $w(\ln N)=1$。$\ell<a$ 且 $\ell=2$ 或 $s$ 奇，若 $\ell\nmid30a$ 则 $a\mid N-1$。所以均在 (4064) 的位置表上。

按 (4701)–(4704)，
$$
      D_a(\ell^s)/\ln\ell\ \ge\ 1/(2\ell^{2w_0}).                    \tag{4711}
$$
确实，奇素数情形 $N\equiv3\bmod4$，去掉 $\ell$ 幂以后两轴的指数都是 $\ell^{b_0}-1$，是 $\ell-1$ 的倍数。又 $e_\ell\le\ell^{2w_0}$。这一行被删的校正对加权和的贡献至少为
$$
 \begin{aligned}
 W_*D_a(\ell^s)N^{-(1/2+\sigma)}w(\ln N)
   &\ge\frac{21}{2s\ell^{2w_0}}\left(\frac mN\right)^{1/2+\sigma}\\
   &\ge\frac{21}{2\ell^{2(b_0+w_0)}s}.
 \end{aligned}                                                       \tag{4712}
$$
第二型用 $b=m,\ t=1,\ 1/2+\sigma=4/3$。$k=k_0,\ldots,K$ 的 $1/s$ 之和至少为
$\ln((2K+3)/(2k_0+1))/(2b_0)$，由积分比较。

在未删前，(4068) 和 (4071) 保证 $W_*(Z+P-C_{\rm loc})$ 的负部总和小于 $2^{-46}$。去掉 $P$ 的线性版本另付 (4077) 的 $2^{-20}$ 即可。由 (4704) 其它删去的校正也非负。因此删去后即使先按 $a$ 有限截断再相加也趋向正无穷，取逐行正部只会更大。此结论没有把两个分别发散的级数相减。它不否定未改的检验，也没有给真素数的费用作下界。特别地，$w_0=0$ 时只漏一个未分歧底数也可能发生此问题。

## 6. 重放

~~~sh
python3 -I -B -S code/localfactor.py | cmp - code/receipts/localfactor.txt
~~~

[程序](code/localfactor.py) 的第一项比对 [localorder.txt](code/receipts/localorder.txt) 全 26 行，核 638 个剩余次数条件。末项调用 [localorder.py](code/localorder.py) 的整数环算法，独立算 12 行（含与旧表交叉的行），核 $1\le s\le2n_0$ 共 986 项。特别 $a=u=11,v=1$ 在 11 上确实为 $e=10,f=1$，共有 11 个素理想。$a=15,u=5,v=1$ 在 3 上为 $e=10,f=4$。

[收据](code/receipts/localfactor.txt) 另含 208 个 $(\ell,t,i,j)$ 上逐字符核 (4708) 的 630696 对，(4704) 的 93984 项比较，以及 (4710)–(4712) 的 3405 个大幂样例。后一项通过整次幂同时对两种指数比较，例如 $\ell=7,w_0=1,s=303$ 得 $D_a(7^{303})/\ln7=1/42$。这些检查没有取真零点值。
