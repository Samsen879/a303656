# 无素数损失的整标签插值

[LOG_SEGMENTS](LOG_SEGMENTS.md) 只给出了若干段，且清分母可能吃掉一部分模数。用 P793 后可指定一整套真实值，还能保证公共倍数在每个保留的素数上都是单位。只读研究提出先用所有周期的一个大公因子编码单跳，§4 给出用法。

用 [ROOT_FILTER](ROOT_FILTER.md) §1 的设定，恢复关系格最短无穷范数 $\ge D^{.32}$，取 $L=\lceil D/K\rceil,\ t=D/K,\ R=R_*=2^{198}K^{126}$，$C$ 的构造只依赖 $D$。所有同余均是逐处模 $p^{E_p}$，$1\le E_p\le e_p$，允许用满精度。

## 1. 显式点表（P-NTAIL-794 · PROVED）

取下列条件给出的**全部**代数点，不需要预知极小者：
$$
 \mathcal T=\{Z:\ Z^b=A^a\xi,\quad (a,b)=1,\quad
    |a|\le2R^2,\quad 1\le b\le2R,\quad
                      f=\operatorname{ord}\xi\le2R^2\}.            \tag{LA1}
$$
$A=(9,25)$，$a$ 为整数，$\xi$ 为扭点对。参数 $a/b$ 唯一，$\xi$ 及 $f$ 也由点确定。设 $N=|\mathcal T|$，则
$$
            N\le R^{12},\qquad h(Z)<R^3,\qquad
              \mathop{\rm supp}\mathcal V\subseteq\mathcal T .   \tag{LA2}
$$
计数用每个 $f$ 的 $f^2$ 和每个 $b$ 的 $b^2$，高度用 $|a|\ln225/b$。由 P793，方案只含特殊点。对其一点令 $n=[\mathbb Q(Z):\mathbb Q]\le R$。对 $Z_1^b=9^a\xi_1$ 取范数后在 3 读赋值，得 $b\mid2n$。由单轴高度 $|a|\ln9/b\le R$，又 $\varphi(f)\le n$，即得 (LA1)。

全表在每个所给 $p$ 处逐轴为单位，**不同点约化互异**。若 $Z,Z'$ 约化相同，取 $bb'ff'$ 次幂有
$d_p\mid (ab'-a'b)ff'$。右边绝对值 $\le32R^7<d_p$，故 $a/b=a'/b'$。二点之比是阶至多 $bff'<p$ 的扭点，约化为 1 即等于 1。同理若 $Z$ 与 $\theta_p^n$ 约化相同，必有
$$
       \theta_p^{bn-a}=\xi,\qquad
          Z\equiv\theta_p^n\bmod p^{E_p}.                       \tag{LA3}
$$
先在当地固定嵌入。第一式用素于 $p$ 阶的扭点，第二式用 $p\nmid b$ 和同剩余类上开根不降精度。

## 2. 共同倍数的所有大素因子都来自小周期（P-NTAIL-795 · PROVED）

存在整数 $C\ge1$ 及每个有理共轭轨道 $\mathcal O\subset\mathcal T$ 的整式 $J_{\mathcal O}$，满足
$$
 \begin{split}
    &J_{\mathcal O}(Z)= C\mathbf1_{Z\in\mathcal O}\quad(Z\in\mathcal T),\\
    &\deg J_{\mathcal O}\le N,\qquad
         \ln(C+\max_{\mathcal O}\|J_{\mathcal O}\|_1)\le R^{60},\\
    &q\mid C,\ q>2R^{30}\text{ 素数}
            \quad\Longrightarrow\quad
    [\operatorname{ord}_q9,\operatorname{ord}_q25]\le32R^7.        \tag{LA4}
 \end{split}
$$
尤其 $\gcd(C,\prod_{p\in\mathcal P}p)=1$。

**证明。** 用 $x_Z=Z_1+sZ_2,\ 0\le s\le N^2$ 的所有整数选择，保留在特征零分开各点者。对每个保留的 $s$，一次性用矩阵 $(x_Z^j)_{Z,\ 0\le j<N}$ 插值所有轨道的指示列。由唯一性，结果系数有理。将所有系数和 1 作为一个有理射影点，用相同分母 $C_s$ 清为本原整数坐标，$C_s>0$。

这些坐标可用矩阵本身的行列式及各个换列行列式同时表示。由 $h(x_Z)\le R^4$，在各处取每行最大模的积，在复处再付 $N!$，得到高度
$\le\ln(N!)+N^2R^4<R^{29}$。代回 $X+sY$ 后，各式以及 $C_s$ 的对数一范数至多 $R^{30}$。令 $C=\gcd_s C_s$，逐次二数 Bézout 得到表示，各权的绝对值至多 $\prod_s(1+C_s)$。同样组合各轨道的式子，由 $N^2+1\le R^{25}$ 得前两行。

对 $q>2R^{30}$ 且联合阶大于 $32R^7$，§1 的分离证明适用。每对约化点至多排除一个 $s\bmod q$，所以至少一个保留的 $s$ 在当地仍分开各点。此时求逆分母是单位，各有理系数在 $q$ 整，故 $q\nmid C_s$，即得末行。若只固定一次复投影，这一步不能保证。

## 3. 任意相容数据的共同抬升（P-NTAIL-796 · PROVED）

给定每轨一个整数 $b_{\mathcal O}$，$|b_{\mathcal O}|\le \exp(D/(2K))$，及各处任意
$u_p(n)\in\mathbb Z/p^{E_p}$，$n\bmod d_p$。唯一相容条件是
$$
        \theta_p^n\equiv Z\bmod\mathfrak m_p,\quad Z\in\mathcal O
                 \quad\Longrightarrow\quad
        u_p(n)=b_{\mathcal O}\bmod p^{E_p}.                       \tag{LA5}
$$
$\mathfrak m_p$ 表示正赋值元素。各处表的共轭全部取到。则有一件整式 $F$，
$$
 \boxed{\begin{gathered}
   \deg F\le3D/K,\qquad\ln\|F\|_1\le 3D/(2K),\\
   F(Z)=C b_{\mathcal O}\quad(Z\in\mathcal O),\qquad
   F(A^n)\equiv C u_p(n)\quad(n\in\mathbb Z).
 \end{gathered}}                                                   \tag{LA6}
$$
反向即使取消次数和高度界，(LA5) 也必要，由 (LA3) 和 $C$ 为单位。

**证明。** 先取 $J=\sum b_{\mathcal O}J_{\mathcal O}$。由 (LA3)，需修正的差在所有碰到 $\mathcal T$ 的位置为零。对每个 $0\le s\le N$，将
$$
              \prod_{Z\in\mathcal T}(X+sY-(Z_1+sZ_2))
$$
本原化为整式 $H_s$。其系数原来有理且 $X^N$ 项为 1，每个所给 $p$ 的当地分母为单位。按各因子一范数及非阿基米德最大模，得 $\ln\|H_s\|_1\le R^{20}$。对没有碰到表的 $\eta=\theta_p^n$，每个 $Z$ 至多排除一个 $s$，故有一个 $H_s(\eta)$ 为单位。用这一个式子去除差，得到一列 $g_{p,n,s}$。其它列及已碰到的位置均填零。因此
$$
             C u_p(n)-J(\eta)=\sum_{s=0}^{N} H_s(\eta)g_{p,n,s}
                                        \pmod{p^{E_p}} .
$$
由 (LA2)，所有需要 $\beta>0$ 的位置各列都为零。P780、P784 可按列取共同的 $G_s$ 给出这些模值，次数 $\le2L$，对数一范数 $\le t+20K$。取 $F=J+\sum_s H_s G_s$。因为 $R^{160}<D^{.005}$，按 (LA2)、(LA4) 代入，确有 (LA6)。在各处 $\theta_p^n\equiv A^n$，包括负幂，故已完成模条件。

## 4. 单位置与单跳（P-NTAIL-797 · PROVED）

**完整周期上的单位置。** 任意整数 $|j|\le D/R^6$，可以同时令 $u_p(n)=\mathbf1_{n\equiv j\bmod d_p}$，在 $\mathcal T$ 取 $b_{\mathcal O}=\mathbf1_{\mathcal O=\{A^j\}}$（若表中无此点则全取零）。确实 $n\equiv j$ 且有匹配时，$d_p\mid f(bj-a)$，而 $f|bj-a|<D/2$，故 $bj=a,\ b=1,\ \xi=1$。反过来 $A^j$ 只能匹配这个标签。用 (LA6) 即可。特别地 $j=0$ 时 $F(1,1)=C$ 对**每个保留的** $p$ 都是单位。

**公共商上的全部位置。** 取非空面板及 $m\ge2$，
$$
          m\mid d_p,\qquad \ell^{v_\ell(d_p/m)}>2R^2
                 \quad(p\in\mathcal P,\ \ell\mid m\text{ 素}).     \tag{LA7}
$$
则存在 $F_0,\ldots,F_{m-1}$，总次数均 $\le3D/K$、对数一范数均 $\le2D/K$，满足
$$
 \begin{split}
   \sum_j F_j&=C\qquad\text{在整数多项式环内},\\
   F_j(A^n)&\equiv C\mathbf1_{n\equiv j\bmod m}\quad(p\in\mathcal P),\\
   F_j(Z)&=C\mathbf1_{\rho(Z)=j}\quad(Z\in\mathcal T),\qquad
   \rho(Z)=\begin{cases}
             ab^{-1}\bmod m &(b,m)=1,\\
             0 &(b,m)>1 .
           \end{cases}                                           \tag{LA8}
 \end{split}
$$
由 (LA3)，$d_p/f\mid bn-a$。由 (LA7)，$m\mid d_p/f$，故有命中就必有 $(b,m)=1$ 且 $n=\rho(Z)\bmod m$。于是用 (LA6) 取所有 $j>0$ 的式子，再取 $F_0=C-\sum_{j>0}F_j$，用 $m\le D$ 即得。

特别地令 $P=\sum_j j F_j$，仍有 $\deg P\le3D/K,\ \ln\|P\|_1\le2D/K$（直接用 (LA6) 的 $j>0$ 项）。有
$$
 \begin{split}
 P(A^n)&\equiv C[n]_m,\qquad
 P(A^n)-P(A^{n-1})\equiv C(1-m\mathbf1_{m\mid n}),\\
 P(1,1)&=0,\qquad P(A)=C .
 \end{split}                                                       \tag{LA9}
$$
$[n]_m$ 在 $[0,m)$ 取代表。跳变只在一个模 $m$ 的剩余类且幅度模 $p$ 非零。若舍去 (LA7)，当一个 $Z$ 的若干共轭命中不同剩余类时，对这整套**轨道真值为同一整数**的要求，(LA5) 已会失败。这里不对任意形式的插值作否定。

任何原面板至多分成两部分即可各用一个大 $m$。将 $p$ 交给一个使 $\ell^{v_\ell(d_p)}\ge\sqrt{D/2}$ 的 $\ell=3,5$，该组取不超过 $\sqrt{D/2}/(4R^2)$ 的最大 $\ell$ 幂，即有 $m>\sqrt{D/2}/(20R^2)$。单独一个 $d$ 时，还可在 $d$ 每一主部 $\ell^a$ 中去掉不超过 $10R^2$ 的因子，保留的商的乘积为 $m\ge d/(100R^4)$。具体取 $\ell^a$ 与第一个超过 $2R^2$ 的 $\ell$ 幂之较小者去掉。

## 5. 核查

本目录 `python3 -I -B -S code/label_basis.py`。阶由 fibrekit 计算。对小阶按具体的 $f<\ell^{v_\ell(d/m)}$ 检查 14081 个匹配同余，含 12498 个非平凡扭转。13997 个相应高度范围内的单位置条件、10578 个单跳与指数差分同余、366 个避点投影通过。8 点表有 63 个可用投影，122 颗约化保持互异的测试素数上共同倍数均为单位，其中 100 颗对至少一个单独的投影分母不合格。4 组指数界。小样本核对代数步骤，不测试一般参数的升起代价，整格部分沿用 P780。

以上结果对任意固定 targets 及历史一致，不改变 P-z0、P-proj。不能把 (LA8) 的模指示函数当成在整张复扭点表上只有一个非零值的短插值。即使对单个很大的 $m$，(LA9) 的差分仍给足周期和零，单凭取和不能推出 $p\mid C$。留给原目标的困难是控制所有原生匹配的总权。
