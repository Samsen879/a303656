# 三类数域给出的有限段与余项条件

## 1. 结论（P-GRH-126、03 续 · CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

保留 [REPORT §3.2](REPORT.md) 的原 (12)、原 schedule C、同一份新旧历史、目标一次指定，以及其中一个已付前缀和配套的 $\mathbf t$。以下 $J\ge768$ 为整数，$N=2^{\lfloor3J/25\rfloor}$。对每个奇数 $m\ge N$，**只用三组** $(u,v)$。三组依次取
$$
                 (m,1),\quad(1,m),\quad(m,m),\qquad
            t=1,1,2\quad\text{分别对应这三组}.
$$
$t$ 是所加根数，以下对三组的和用 $\sum_\iota$。各自取 [ZETAR §1](ZETAR.md) 中的 $K,L,d=m^t\varphi(m)$。将 (1182) 的 $S$ 换成全部 $p\le m$，记作 $R_E^{\le m}$。定义
$$
       b_\iota(m)=\log\frac{(R_K^{\le m})^2}{R_L^{\le m}},\qquad
       U_\iota(m)=\frac{b_\iota(m)}{2d}.
$$
每个 $b_\iota$ 只涉及类数、判别式、单位格和有限局部因子。§5 将其进一步写成次数至多 $2m$ 的数域数据，不用那些域的 GRH。写
$$
 I(m)=\prod_{\ell\mid m,\ \ell\ {\rm prime}}
 \begin{cases}4/3&\ell\le31,\\2&\ell>31,\end{cases}
 \qquad M_0=2^{J-1},\quad V=m^t,\quad
 V'=V\begin{cases} I(m)^3&t=1,\\1&t=2.\end{cases}
$$
对 $\iota,m$ 定义两个显式权，
$$
 \begin{split}
 W&=600\min(V^{4/5},M_0^{-1/20}V^{19/20})
       +\frac{41}{16}\min\!\left((V')^{5/6},1.01M_0^{-7/90}(V')^{19/20}\right),\\
 W_0&=V^{19/20}\left(1+2^{-29}I(m)^3\right),\qquad
 W\le 600 M_0^{-1/20}W_0.                                             \tag{1195}
 \end{split}
$$
最后一步用 $7/90-1/20=1/36$ 和 $2.59\cdot2^{29}<600\cdot2^{767/36}$。对两权 $F=W,W_0$ 置
$$
         \mathcal B_J(F)=\liminf_{x\to\infty}
           \sum_{\substack{N\le m\le x\\m\ {\rm odd}}}
                     \sum_\iota F(m,\iota) U_\iota(m).
$$
这两个和的负部均可和。以下是可选的**待证条件**，任一行只用一遍。
$$
\begin{array}{c|c|c}
  &\text{算术条件}&\text{所需扣减 }\varepsilon\\ \hline
  {\rm i}&\mathcal B_J(W)\le\rho,\quad\rho\ge0
      &10.01\,(\rho+512\cdot600\,M_0^{-1/20})\\
  {\rm ii}&\mathcal B_J(W_0)\le 4096
      &10.01\cdot600\cdot4608\, M_0^{-1/20}
\end{array}                                                           \tag{1196}
$$
**充分性。** 对任意一个 $J$，若 (1196) 一行成立，并且仅用相应端点到 $2^J$ 为止的素数，在每个 parity 上一次验得 (336) 右端取 $t_c-\varepsilon$，则在上述 GRH 下有 (12)，从而 (N)。和 (336) 一样，若使用另设全局限额的可选删除，须能和其余付款同时使用。可把这类选项全部留给有限段。远端只使用基本删除。

|$J$|$\lg N$|行 ii 的 $\varepsilon$ 上界|
|---:|---:|---:|
|768|92|.000078995|
|896|107|.00000093542|
|1024|122|$1.108\cdot10^{-8}$|
|1152|138|$1.312\cdot10^{-10}$|
|1280|153|$1.554\cdot10^{-12}$|
|1536|184|$2.178\cdot10^{-16}$|
|2048|245|$4.283\cdot10^{-24}$|

行 i 在 $J=768,\rho=2^{-18}$ 时 $\varepsilon<.00005$。这时在 $2^{41}$ 后的 10 上，(1155) 的 $.15977335$ 可在有限段用到 $.15972335$。两行的 (1196) 和有限段**都未证明**。这是一条独立于 (1066)、(1185) 的归约，特别是不再保留 $2^{2^{62}}$ 那个有限段终点。仍没有可实际枚举到 $2^{768}$ 的方案。

## 2. 一个模数负责一部分费用

**已有 GRH 的使用。** (336) 的基本删除和账本逐项同 [REPORT §4.1](REPORT.md)、[BLEND §§1–2](BLEND.md)。下文仅需 [UNIONBANDS (300)](UNIONBANDS.md) 连同 [ALLOWANCE §1](ALLOWANCE.md) 对 $j\ge2048$ 的覆盖，故沿用 (300) 用的 $(Cd,C,C),(\ell d,\ell,1),(\ell d,1,\ell),(u,u,1),(u,1,u)$ 两域及第一族 $(1,1,1)$，和 ALLOWANCE 第四行的 $(Cd,C,C),(Ad,A,1),(u_1\ell,u_1,\ell)$ 两域及相应两根互换。$j\ge2048$ 时若 $AB\le\sqrt M/20$，则 $A\le X^{.25}$，且 $A>X^{.122}$ 时 $B<X^{.378}$，故第四行够用。以下局部估计不用零点。

用 $X=2^j,\ j\ge J,\ X<p\le 2X,\ M=(p-1)/2$，$A\le B$ 为 $M/h,M/g$ 升序，$C=(A,B)$，$P=AB,\ D=M/C,\ n=(h,g)=MC/P$，$Z=(P^2/M)^{1/3}$。只看至少一个基本标志 $\chi_i$ 非零的素数。取 (335) 两个份额 $u_{ip}=0$，得到该处 $l_p=\max(\chi_0,\chi_1 b_p)$，勿同 $b_\iota(m)$ 混淆。必要条件是
$$
 \chi_0=1\Longrightarrow C>X^{.18},\qquad
 \chi_1=1\Longrightarrow P>\sqrt M/20 .
$$
令
$$
 T=\max(C^2,A,B),\qquad T'=\max(C^2,A I(A)^3,B I(B)^3).
$$
两者都超过 $X^{.24}$。非零型用 $T^2\ge P>X^{1/2}/(20\sqrt2)$ 和 $j\ge768$。各自任选其最大项（平局固定一个），若取自平方项，就选 $m=C,t=2$；若取自轴，就选该轴的真实指标 $m$ 和对应 $t=1$。因此 $T$ 等于**第一选择**的 $V$，$T'$ 等于**第二选择**的 $V'$。$I(m)^3\le m$，因为 $(4/3)^3<3,\ 2^3<37$。每一选择都满足
$$
            m>X^{.12},\qquad m\ge N,\qquad m\mid M,\qquad
              p\le 2X\le m^9,\qquad f_p(1)=1 .                       \tag{1197}
$$
$f_p$ 见 (1183)。若两个选择相同，则只用一次 $W$。

由 [BLEND (334)](BLEND.md) 与 [UNIFORM (173)](UNIFORM.md)，$C\Gamma_p\le C+(41/16)Z$（利用 $k=D/n=P/C^2$），另有 $C b_p\le1/2+\sqrt p P/M$。在非零型上 $1/2<10P/\sqrt M$。所以
$$
 C l_p\le F_0+(41/16)\chi_1 Z,\qquad
 F_0=\max\{\chi_0 C,\chi_1\min(C,12P/\sqrt M)\}.                       \tag{1198}
$$

### 2.1 第一选择

取 $e=3/25$ 及 $K_*=\prod_{\ell\le330,\ \ell\ {\rm odd\ prime}}\max(1,I(\ell)/\ell^e)$。有 $I(D)\le K_*D^e$，$330^3>2^{25}$，$K_*<258,\ K_*12^{.34}<600$（§6 整数核验）。对
$$
                (b,s)=(0,4/5),\quad(1/20,19/20)
$$
均有 $I(D)F_0\le600 M^{-b}T^s$。零型因为 $.18(2s-1+e)\ge b+e$，所以 $M^{b+e} C^{1-e}\le C^{2s}$。非零型对两个上界按 $1-\theta,\theta$ 作几何平均，$\theta=2(e+b)$，
$$
 I(D)\min(C,12P/\sqrt M)
       \le K_*12^\theta M^{-b} C^{1-e-\theta}T^{2\theta}
       \le600 M^{-b} T^s,                                             \tag{1199}
$$
用 $1-e-\theta>0$ 和 $(1-e-\theta)/2+2\theta=s$。这里在两行上同用 $T$，故可取 (1195) 第一项的最小值。

### 2.2 第二选择

写 $A=Ci,\ B=Ck'$，则 $D=ik'n$。利用
$$
            I(D)\le I(A)I(B)I(n),\quad
 I(n)\le n^{1/3},\quad I(n)\le1.01 n^{23/90}.
$$
末式除 3 外逐素数成立，且 $(4/3)3^{-23/90}<1.01$。对 $b=0,7/90$ 分别取 $K_b=1,1.01$，用 $n=MC/P$，有
$$
 \begin{split}
 I(D) Z
 &\le K_b M^{-b} C^{1/3-b}
       (A^{1/3+b} I(A))(B^{1/3+b} I(B))\\
 &\le K_b M^{-b} (T')^{5/6+3b/2}.                                   \tag{1200}
 \end{split}
$$
第一行从 $Z=C^{1/3}P^{1/3}n^{-1/3}$ 得到；第二行同时用 $C\le\sqrt{T'}$ 与 $1/3+b\ge1/3$。两个指数为 $5/6,19/20$，共用 $T'$。故 $M\ge M_0$ 给 (1195) 第二项。这里如果先把 $I(D)$ 换成 $I(M)$ 并去掉 $n$，就得不到 (1200)。

## 3. 按域加总

(335) 中的 $\kappa_q I(r)\le I(D)$，$5/M\le 10.01/p$。在 $j\ge J$ 的任意有限段把份额置零，则 $G_q,M_{0q},Z'_q,Z_q,B_{0q}$ 没有新的交叉项。按 (1197)–(1200)，这部分用于 (336) 的增量满足
$$
 5L_{\rm far}\le10.01\sum_{\substack{m\ge N\\m\ {\rm odd}}}\sum_\iota
                                  W(m,\iota) H_{m^9}(m,\iota),          \tag{1201}
$$
其中 $H_y$ 定义同 [ZETAR §3](ZETAR.md)。左右都非负，未选中的素数和额外的约数只增加右边。两选择若不同，第一选择只用对应 $W$ 中第一项，第二选择只用第二项。

**新增 GRH 使用点。** 对三组各自的 $(m,u,v)$ 用 (1188) 中 $K,L$ 两个 Dedekind zeta 的 GRH，$y=m^9$。在 $p\le m$ 上 $f_p(1)=0$，故
$$
 U_\iota(m)=\eta+
            \sum_{p>m,\ r\ge3}\frac{f_p(r)}{rp^r}\ \ge\ \eta,\qquad
 0\le H_{m^9}\le U_\iota(m)+\frac{9m^{1/200}}{2d}.                     \tag{1202}
$$
这是从 (1184)、(1186) 删除剩余的 $p\le m$ 的 Euler 项，因 $m>5$。使用 (1188) 时仍用原 $|S|\le3+\lg m$。具体地，$\log(64dc)\le 9\log m$，$d\le m^3$，$m\ge2^{92}$，故 $2d(|Z_y|+D_y)<1/2$。再令 $x=\log m$，$\log(9x)\le\log1800-1+x/200$，$\log1800<7.5$，故 $E_y+1/2\le9e^{x/200}$。这一上界没有将 $U_\iota$ 本身当成非负数。

下面验证 (1202) 最后一项的 $W_0$ 加权和小于 512。令 $\sigma=9/200$。以 $\zeta_{\rm odd}(1+\sigma)$ 表示奇数的调和幂和，含 1，积分给 $1+1/(2\sigma)<13$ 为上界。奇数 $m$ 上
$$
 \begin{split}
 \sum\frac{1}{m^\sigma\varphi(m)}
 &\le \zeta_{\rm odd}(1+\sigma)
             \exp\left(\sum_{\ell\ge3,\ {\rm prime}}\frac1{\ell(\ell-1)}\right)<26,\\
 \sum\frac{I(m)^3}{m^\sigma\varphi(m)}
 &\le\zeta_{\rm odd}(1+\sigma)^{25/3}< 4\cdot2^{29}.
 \end{split}                                                          \tag{1203}
$$
第一行展开 $m/\varphi(m)=\sum_{d\mid m}\mu^2(d)/\varphi(d)$，指数至多 $1/2$。第二行在 $\ell$ 的 Euler 因子是 $1+A x/(1-x)$，$A=I(\ell)^3\ell/(\ell-1)\le25/3$，$x=\ell^{-1-\sigma}$，用 $1+A z\le(1+z)^A$。因 $t/20-1/200\ge\sigma$，所需和小于 $(9/2)3(26+4)<512$。于是两种权下的 $U_\iota$ 负部可和，任何有限部分的 (1201) 费用可用上端趋无穷的和界定。行 i 用 (1201)、(1202) 和 (1195) 的 $W$ 上界控制误差；行 ii 先在非负的 $H_{m^9}$ 上换 $W_0$ 再用 (1202)。这给 (1196)，同 [BLEND §2](BLEND.md) 相加即得。不能在有符号的 $U_\iota$ 上直接放大权。

## 4. 为什么目前的 GRH 估计仍有缺口

第一，不能在 (1188) 取 $y=m$ 后逐项按零点和绝对值估 $U_\iota$。即使 $\ell=m$ 为素数，只看第三组，(1195) 乘 $\log(64dc)/(\sqrt m\log m)$ 也不趋零。取 $y=m^9$ 消灭了这个技术误差，$H_y$ 留下的主问题正是 $m$ 以上、远小于 $m^9$ 的同时分裂素数。这些素数没有进入 $R_E^{\le m}$ 的局部扣款。

第二，有一个更强的形式比较。取 [PRIMEINDEX §1](PRIMEINDEX.md) 按真实第一族 $(1,1,1)$ 和两族 $(m,1,1)$ 的 GRH 构造的可变底数表，只改 $H_y$ 所用的两根判定，得到 $\widetilde H_y$。对任意固定 $J\ge768$，若任意一张实数表 $U'_\iota(m)$ 满足
$$
             \widetilde H_{m^9}\le U'_\iota(m)+9m^{1/200}/(2d),
$$
则两权下将 $U$ 改为 $U'$ 的 $\mathcal B_J$ 都是**正无穷**。确实，若一者有限，(1203) 及非负性会给 $\sum W\widetilde H_{m^9}$ 有限。可是在 (512) 的每窗面板 $E$，只用 $C=\ell>X^{.326}$、$m=C,t=2$，单颗零目标即有 (1199) 前的第一选择估计，$m^9>2X$。由 (513) 和 D-CRIT (4)，
$$
     5X^{.0009}
      <5\mathcal N(E)^2\le 5\sum_{p\in E}\frac{\kappa_q I(r)}{D}
         \le10.01\sum_{m,\iota} W\widetilde H_{m^9}.
$$
第二步用 $\alpha_q^2\le\alpha_q$ 和零线的 Haar 质量 $1/D$，并对每颗只收一次。这同任意大的 $j$ 矛盾。该形式表保留 (510)、(511) 及 PRIMEINDEX 明列的混合估计，不保留真实数域的类数和单位。**没有证明 GRH 在逻辑上推不出 (1196)。** 这里识别的是仅有这些计数界时不能推出的额外算术约束。

## 5. 将 (1196) 的输入压到次数 $2m$（P-GRH-103 续 · PROVED）

仅本节的恒等式和最小次数结论不使用 GRH。适用于奇 $m\ge7$ 的全部三组。令 $G=\operatorname{Gal}(K/\mathbb Q)=A\rtimes U_m$，$A=(\mathbb Z/m)^t,\ U_m=(\mathbb Z/m)^\times$，单位同时乘各平移坐标。$G^+=\operatorname{Gal}(L/\mathbb Q)=G\times C_2$，$z$ 只变 $i$ 号。以下构造是 [MULTIPLICITY §2 (871)](MULTIPLICITY.md) 的应用，所需 Euler 因子全部在 $p>m$。

遍历 $A$ 的对偶群中的循环子群 $H$，阶 $r\mid m$。选一生成元 $x\mapsto\exp(2\pi i\,w\cdot x/r)$，其中 $w$ 模 $r$ 原始（所有坐标和 $r$ 的 gcd 为 1）。取商映射
$$
 \pi_H:G\longrightarrow G_H=(\mathbb Z/r)\rtimes U_m,\qquad
                (x,v)\longmapsto(w\cdot x\bmod r,v).
$$
它满射，$r=1$ 时平移部平凡。在每个 $\ell^b\Vert m$ 令 $a=v_\ell(r)$，局部群 $G_\ell=(\mathbb Z/\ell^a)\rtimes U_{\ell^b}$，按 CRT 有 $G_H=\prod G_\ell$。在记号 $[G_\ell/P]$ 中，函数值为陪集作用固定点数。取以下带符号的和 $E_{\ell,H}$。

1. $a=0$ 取 $[G_\ell/1]$。
2. $a>0$ 取 $\sum_{j=0}^{b-a}([G_\ell/K_j]-[G_\ell/BK_j])$，其中 $B$ 是平移部的阶 $\ell$ 子群，$K_0=0\rtimes U_{\ell^b}$，$K_j=\langle(1,(1+\ell)^{\ell^{j-1}})\rangle$（$j\ge1$）。

将乘积 $\prod_{\ell\mid m} E_{\ell,H}$ 展开，记一项为 $\nu_P[G_H/P]$，$\nu_P=\pm1$，$P$ 为各因子的子群之积，按展开逐次计。于是
$$
 d\,\mathbf1_{g=1}
  =\sum_H\varphi(r)\sum_P\nu_P[G_H/P](\pi_Hg).                         \tag{1204}
$$
由 (871)，每个 $H$ 的右侧内和乘 $\varphi(r)$ 为
$\varphi(m)\mathbf1_{v=1}\sum_{\chi\ {\rm generates}\ H}\chi(x)$。这是各局部
$\ell^a\mathbf1_{\ell^a\mid w\cdot x}-\ell^{a-1}\mathbf1_{\ell^{a-1}\mid w\cdot x}$
的乘积与 $\varphi(m)\mathbf1_{v=1}$ 相乘（$a=0$ 略过）。对 $H$ 求和恰好遍历全部角色，得 (1204)。

令 $E_{H,P}=K^{\pi_H^{-1}P}$。对任意子域 $E\subseteq K$，$i\notin E$，定义 $b(E)=\log((R_E^{\le m})^2/R_{E(i)}^{\le m})$。可能出现非全虚子域。按 [MULTIPLICITY §3.1](MULTIPLICITY.md)，若有 $r_1$ 个实嵌入及 $r_2$ 对复嵌入，$s=r_1+r_2$，按该节的顺序与坐标计单位平行体，$d_s$ 为末坐标重（实 1、复 2），则
$$
  R_E^{\le m}
   =\frac{2^s(2\pi)^{r_2} h_E V_E}{w_E d_s\sqrt{|\Delta_E|}}
       \prod_{p\le m}\prod_{\mathfrak p\mid p}(1-1/N\mathfrak p).
$$
这是该节的 $J_{\mathfrak c}$ 两式在 1 比较留数，$r_1=0$ 时回到 (1182)。有
$$
 \boxed{\quad b_\iota(m)=\sum_H\varphi(r)\sum_P \nu_P b(E_{H,P}),\qquad
       [E_{H,P}:\mathbb Q]\le m,\quad [E_{H,P}(i):\mathbb Q]\le2m .\quad}   \tag{1205}
$$
确实，将 (1204) 外乘 $C_2$ 的两倍平凡作用减正则作用，左侧为 $2d\mathbf1_{g=z}$。对 $p>m$ 的全部幂，应用 [ZETAR §2](ZETAR.md) 的固定点系数等式，这里用的是**未除以次数**的对数。故 (1205) 的对数比例在 $s>1$ 的不完全 zeta 上成立。总系数是 1，因 $r>1$ 时各正负号相消，故各比例的 $-\log(s-1)$ 项相消，取右极限即得留数等式。没有给 $E_{H,P}$ 或 $E_{H,P}(i)$ 加上零点假设。次数由局部指标相乘：$a=0$ 是 $\varphi(\ell^b)$，$a>0$ 时 $K_0$ 的指标为 $\ell^a$，$K_j$ 的指标为 $\ell^{a-b+j}\varphi(\ell^b)$（$j\ge1$），加 $B$ 再除以 $\ell$。均至多 $\ell^b$。

### 5.1 代价与最小性

不合并同项，(1205) 右侧的域对数目及其中次数达到 $2m$ 的数目分别是
$$
   \prod_{\ell^b\Vert m}
    \left(1+\sum_{a=1}^b 2(b-a+1) h_t(\ell,a)\right),\qquad
   \prod_{\ell^b\Vert m}h_t(\ell,b),\qquad
   h_t(\ell,a)=\frac{\ell^{ta}-\ell^{t(a-1)}}{\varphi(\ell^a)}.            \tag{1206}
$$
这是原始向量数除以每个循环子群的生成元数。每个局部指标取满当且仅当 $a=b$ 且取 $K_0$。故最高次数的项在 $t=1$ 只有一个，在 $t=2$ 已有 $m\prod_{\ell\mid m}(1+1/\ell)$ 个。

这个最高次数及其个数下界在下列范围内不可再减。要求把 $2d\mathbf1_{g=z}$ **作为 $G^+$ 上的函数**写成任意实系数的传递置换固定点函数之和，若全部作用次数都至多 $2m$，那么次数恰为 $2m$ 的至少有 (1206) 第二个数。限制到 Abelian 子群 $A\times C_2$，每个阶 $2m$ 角色的 Fourier 系数非零，因为左侧仅在 $z$ 有值。Abelian 群在一个轨道上按稳定子 $B'$ 的商作正则作用，固定点函数的角色恰为在 $B'$ 上平凡的全部角色，各一次，直接把角色在这个商上相加即得。若有阶 $2m$ 的角色，该轨道至少有 $2m$ 点。因此一次这样的作用恰有一个轨道且商循环，阶 $2m$ 的角色在其中都生成同一个循环子群。$A\times C_2$ 的对偶中这种子群有 (1206) 第二个数（奇部为阶 $m$，偶部固定）。这证明下界。没有排除只对特殊留数值成立、而不要求每个局部系数都相同的其它恒等式。

## 6. 数值复核与重放

常数的检验在 [triad.py](code/triad.py) 的 metrics 中，用 25 次、50 次幂的有理比较检验 $K_*$，用二分取 $2^{-x}$ 向上端点。$K_*^{25}/258^{25}<.952$。对 [triadlocal.py](code/triadlocal.py) 中的 (1199) 则把平方值升至 5 次和 10 次，对 (1200) 将立方值升到 2 次和 60 次，均不使用浮点开方。检查了 46030 颗 $q\le31$ 的真实阶，其中 845 颗的两个最大项选择不同，105 颗满足检验零支时的 $C^{50}\ge M^9$。另有 72 个大整数阶参数在 $j\ge768$ 检查到 (1197) 的范围，包括 9 个不同选择。这 72 个并未要求 $2M+1$ 是素数。

### 6.1 真实素数和

为检查 (1201) 的右侧和允许的约数重计，对 $10^7<p\le2^{39}$ 取全部惰性素数，按三组分别计算
$$
 \sum_{2^k\le m,\ m\ {\rm odd}} W_0(m,\iota)
                \sum_{10^7<p\le2^{39},\ f_p(1)=1}\frac1p .                \tag{1207}
$$
$k\ge5$，因 $m^9>2^{39}$，这里 $g_{m^9}=1$。$m$ 无额外上截断，自然小于 $2^{38}$。对 $f_p(1)$ 按 (1183) 仍排除 $p\mid30m$。下表向上整至 $10^{-9}$，每个非零格的下界均只差 $10^{-9}$。

|$k$|9 轴|25 轴|共同|共同部分的带重数命中|
|---:|---:|---:|---:|---:|
|5|1.395912219|1.385775760|.542153093|3453287|
|8|1.115396909|1.105273777|.312585632|52306|
|12|.787862570|.774474446|.122774301|200|
|16|.503456965|.478587146|.032764298|2|
|20|.239864012|.212622979|0|0|
|24|.124694722|.092222191|0|0|
|28|.035049880|.027946970|0|0|
|32|0|.004921268|0|0|

$k=5$ 时三组共 438652935 个带重数命中，总和在 $[3.323841070,3.323841071]$。按 $p$ 的二进窗分拆见 [triad.txt](code/receipts/triad.txt)，例如共同部分 $j=37$ 为 $.062913844$ 至 $.062913845$，其相邻两窗均小于 $.033$。对 $k\ge16$ 共同轴只剩两项，即使有精确区间，也不能据此把未算的范围按同一比例缩小。

C++ 先按未排序轴指标 $a_1,a_2$ 及 $(a_1,a_2)$ 分别归并，再把每个指数的调和和放进其所有 $\ge32$ 的约数。对每个 $m$ 保存 $h=\sum\lfloor2^{80}/p\rfloor$ 和人数 $n$，按 $f=\lfloor2^{30}W_0\rfloor$ 累加 $hf$ 和 $(h+n)(f+1)$，统一除以 $2^{110}$。$f$ 用 GMP 开 20 次方并比较两个端点。$m<2^{38}$，分解只用不超过 $2^{19}$ 的素数，约数乘积均不越界；$h\le 2^{80}\cdot 2^{39}$ 可放入无符号 128 位，后续用 GMP。每个二进窗和每个 $q$ 片复核人数，合计 10575634156 颗；Python 对 $q\le31$ 的 46030 颗由原始 $(p,q,h,g)$ 改成逐颗列约数，重新得到每格的两端、最高值与取到的模数。两段 C++ 数值程序分别 CPU 6.444、194.270 秒以内，墙钟 16.1、372.3 秒，峰值 7040、24512 KiB。

### 6.2 留数和次数压缩

对 $m=3,5,\ldots,41$ 用 (1202) 第一式计算三组 $U_\iota$ 的区间，$m=3$ 时 5 已经从旧的 $\eta$ 删去，$5^r$ 恒 $1\bmod4$，无差。$\eta$ 由 [ZETAR §5.1](ZETAR.md) 的相应两域 GRH 区间取得。加回 $p>m$ 且 $p^r\le 2^{30}, r\ge3$ 的命中，余量用 $4\cdot 2^{-20}$。60 项有 49 项全负、10 项跨零、一项全正，正项为 $(39,39,1)$。各组 $\sum W_0U_\iota$ 依次在 $[-1.922849692,-1.790943460]$、$[-1.815550903,-1.683644682]$ 和 $[-3.830590012,-.223712263]$。这里的三组和及 (1207) 的有限截断是不同的量，两者的模数也都小于 (1196) 的下限。

另对 $m=3,5,7,9,15,21,25,27,45$ 及 $t=1,2$，从子群逐元素算共轭及固定点数，检验 (1204) 的局部乘积、全部平移和 (1206) 的次数与计数。在 $m=45,t=2$ 时，原 $L$ 次数 97200；展开有 533 对，72 对达到最大次数 90。该检验不以真实域的类数或零点作输入。

### 6.3 重放命令

使用 [BRIDGE §1](BRIDGE.md) 的 256 个压缩流和 ZETAR §5.1 的收据。其余只需 C++17、zstd、GMP 及 Python 标准库。本目录运行

~~~sh
for pair in '0 8' '8 256'
do
    set -- $pair
    bash code/triad.sh "$1" "$2"
    cmp ".work/triad_$1_$2.csv" "code/receipts/triad_$1_$2.csv"
done
for name in triad triadlocal triadsplit
do
    python3 -I -B -S "code/$name.py" | cmp - "code/receipts/$name.txt"
done
~~~
