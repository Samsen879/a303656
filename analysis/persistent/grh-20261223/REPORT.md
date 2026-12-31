# A303656 · GRH 条件下的 almost-all 研究

## 1. 一句话结论

**C 档。** 在 P212 的 GRH 下，原 schedule C 的 (12) 已归约为 (5600)，仍缺对所有截点的跨轮联合上界，尚未证明 GRH 单独推出 (N)。

## 2. GRH 假设原文

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

记为 $\mathrm{GRH}_{9,25}$，沿用 [P212](../n-tail-20261213/WEIGHTED.md)，没有扩充。基线为 746e4ff051208df29c8ecaf2069cc1875ced14c8。A303656、T、(N) 均为 OPEN。项目审阅记录指 AI 审阅，本稿未经人工核准。

下称第一族为不带 $i$ 的域，两族为相应的两个域，都只对上述 Dedekind zeta 作假设。每一笔继承调用按 [USEFIELDS](USEFIELDS.md) 的清单，加 [MIXPLAN §1](MIXPLAN.md) 和 [TOPCUT §1](TOPCUT.md)。特别包括第一族 $(f,1,1)$ 的圆分域。未能核对原文的外部有效 Chebotarev 估计一律 **UNVERIFIED**，没有拿来填常数。

## 3. 最终定理与单一待证命题

### 3.1 CONDITIONAL（P-GRH-100 续）

在 $\mathrm{GRH}_{9,25}$ 下，**另假设 §3.1.4 的 (5600)**，则 [D-CRIT §10 (12)](../../wave4/rounds/R01/S1-A-D-CRIT/report.md) 在原 schedule C 和同一个新旧全体历史下，对每个有限面板的新集给出严格小于 $1/25$ 的平方费用上界。因而得到 **(N)**。即对每个 $c=(c_1,c_2)\in\{0,1\}^2$、每个有限互异惰性素数集 $P$（$p>3,\ p\equiv3\bmod4$）和所有一次选定的 $z_p\in\mathbb F_p$，有
$$
 \exists(a,b)\in\mathbb Z^2\quad\forall p\in P,\qquad
       3^{c_1}9^a+5^{c_2}25^b\ne z_p\pmod p .
$$
可取两轴周期内的非负代表。再用 P1 正向得 LP，另加 A2、V 得
$$
 E=\{n>1:n\ne u^2+v^2+3^s+5^t\ \text{对所有非负整数 }u,v,s,t\},
 \qquad \#(E\cap[2,x])=o(x).
$$
这里有一条未证的附加假设。**没有得出单独的 $\mathrm{GRH}_{9,25}\Rightarrow(N)$，也没有得出 T。**

### 3.1.1 算术输入所用的量

以下 $p$ 全取 $p>2^{41},\ p\equiv3\bmod4$ 的素数，带撇表示另一颗。约定 $(a,b)$ 是 gcd，$[a,b]$ 是 lcm，$\lg$ 以 2 为底。
$$
\begin{gathered}
 M=(p-1)/2,\qquad h=\operatorname{ord}_p9,\quad g=\operatorname{ord}_p25,\quad
 D=[h,g],\quad k=D/(h,g),\quad t=D/\max(h,g),\\
 q=P^+(D),\quad a=v_q(D),\quad r=D/q^a,\quad
 A=M/\max(h,g),\quad B=M/\min(h,g),\quad C=M/D,\quad P=AB,\\
 \delta_\ell=\begin{cases}1/4&\ell\le31,\\1/2&\ell>31,\end{cases}
 \quad I(v)=\prod_{\ell\mid v,\ \ell\ {\rm prime}}(1-\delta_\ell)^{-1},
 \quad \kappa_q=(4\delta_q(1-\delta_q))^{-1},\\
 \Gamma_p=\begin{cases}1&16k^2\le D,\\
 \min\{t,\ \lceil(41^3k^2/D)^{1/3}\rceil/16\}&16k^2>D,\end{cases}
 \quad Z_p(e)=\min\left(1,
 \frac{D}{e\Gamma_p\max(h/(h,e),g/(g,e))}\right).
\end{gathered}
$$
这里 $P$ 表示指标乘积，$C$ 是共同指标，$q$ 是 top。令 $j=\lfloor\lg p\rfloor,\ X=2^j$。对 $j\ge256$，取首行不超过 $j$ 的最大分界所给的 $z$。

|分界|256|288|352|512|768|1024|2048|4096|8192|16384|32768|65536|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|$1000z$|8|15|28|55|75|85|105|117|122|125|128|130|

置
$$
 \begin{split}
 \mathfrak G_{\rm ax}&=\sum_{\substack{2^{41}<p,p'\le 2^{256}\\q=q'}}
 \frac{\kappa_q I([r,r'])\Gamma_p\Gamma_{p'}}{q^{a+a'}[r,r']}
             \min\{Z_p((r,r')),Z_{p'}((r,r'))\},\\
 \mathfrak R_{\rm cut}&=5\sum_{p>2^{256}}\kappa_q I(r)
  \max\left\{\frac{\mathbf1_{C^6>X}}{D},\
       \frac{21\,\mathbf1_{P^2>MX^{3z},\,A>2.1X^z}}{10(hg)^{2/3}}\right\}.
 \end{split}
$$

### 3.1.2 未删除高 top 前的较强输入

用 [ENVELOPE §3 表](ENVELOPE.md) 第 5 列除以 $10^5$，取 $J\le j$ 各行与 $1/6$ 的最大值为 $\beta(j)$。令
$$
           L_j(C)=C\mathbf1_{X^{1/6}<C\le X^{\beta(j)}}.
$$
给定 §3.1.1 的两项，第一项是全部有序对，含对角。第二项在下式中**逐颗先减后加**，按非负有限部分和取上确界。须另证的是
$$
 \boxed{\quad \mathbf S_{\rm base}\colon\quad
       \sqrt{\mathfrak G_{\rm ax}}
       +\left(\mathfrak R_{\rm cut}-5\sum_{p>2^{256}}
                       \frac{\kappa_q I(r)L_j(C)}M\right)
                    \le .101182810893 .\quad}                          \tag{3682}
$$

**UNRESOLVED。** 因 $L_j(C)/M\le\mathbf1_{C^6>X}/D$，括号每一项都非负。扣项总和由 [SCALEDCHAIN (3679)](SCALEDCHAIN.md) 上界为 $.000037002502/.99$。例如 $j=512,1024,65536$ 的 $\beta(j)$ 依次为 $.183,.202,.2341$。这里没有假设素数上的两阶独立，也未限制共同指标的大小。

### 3.1.3 分别估计桥段与远段的充分条件

进一步扣去两批已经能控制的费用。以下将 (3682) 的两个非负部分分别减小。定义中只用真素数与阶，没有待选的目标、面板或测度。

**桥段。** 取 $\mathcal B=\{2^{41}<p\le2^{256}:p\equiv3\bmod4,\ p\text{ 素}\}$。从中去掉下列并集 $E_0$。

* $q>2^{180}$，以及 $q>2^{174}$ 且 $q\nmid(h,g)$ 的标签。
* 对 $2^{32}<q\le2^{180}$，令 $b=\lfloor\lg q\rfloor,\ i=\lceil\lg\Gamma_p\rceil$。去掉 $p\le 2^{\min\{2b-102,\lfloor(8b-184)/5\rfloor\}}$ 的标签。也去掉 $b\ge120+4i$ 且 $Cp^{1/4}\le 2^{b-62-2i}$ 的标签。

记 $G_0=\mathfrak G_{\rm ax}(\mathcal B\setminus E_0)$，即 §3.1.1 的整个有序对求和式把**两端**都限制在余表上。此删法能保留 $Z$ 折扣，证明在 §4.1 给出。

**远段。** 写 $K=\kappa_q I(r)$，用 [COMMONHEIGHT (3720)–(3726)](COMMONHEIGHT.md) 的代数式和其中 (3721) 的最小值，不另做素数计数。这里 $b$ 改指 $\lfloor\lg D\rfloor$。取
$$
 f_0=C\mathbf1_{C^6>X},\qquad
 f_1=\frac{2.1M}{(hg)^{2/3}}\mathbf1_{P^2>MX^{3z},\,A>2.1X^z}.
$$
$b<256$ 时令 $F_i=f_i$。否则令 $u_0=u_{p,0}$，只在 $10000P^2>M$ 时用 [同篇 (3748)](COMMONHEIGHT.md) 的 $u_{p,0}^{+}$ 代替。取
$$
 F_0=(1-u_0)f_0,\qquad
 F_1=\left[(1-u_{p,1})\min\left(f_1,\frac{ME_*}{hg}\right)
                  -\frac{Md_p}{hg}\right]_+,\qquad [x]_+=\max(0,x).
$$
下式中的各项皆非负，无穷和一律指有限部分和的上确界。总共还需
$$
 \boxed{\quad \mathbf S_{\rm GRH}\colon\quad
  \sqrt{G_0}+5\sum_{p>2^{256}}
    \frac{K}{M}\left[\max(F_0,F_1)-L_j(C)\right]_+
      \le .101182810893 .\quad}                                       \tag{3750}
$$

保留 (3750) 作缩放版的比较。用同一左边和新的全质量证明，可放宽到下式。
$$
 \boxed{\quad \mathbf S_{\rm GRH}^{\rm full}\colon\quad
  \sqrt{G_0}+5\sum_{p>2^{256}}\frac{K}{M}
        [\max(F_0,F_1)-L_j(C)]_+
      \le .101611277229 .\quad}                                       \tag{3900}
$$
**UNRESOLVED。** (3682) 蕴涵 (3750)，(3750) 蕴涵 (3900)。例如将指数函数在 $\sigma=1/2$ 处取值，$a=1,2,4,16$ 时，[COMMONHEIGHT (3749)](COMMONHEIGHT.md) 给出的充分删除指数依次为 $3/8,3/8,5/16,17/64$。此行仅说明指数随比值的变化。真素数须代回实际 $\sigma=\ln(q^a)/\ln D$，因为精确的 $1/2$ 会与 $q^a\Vert D$ 冲突。须同时有 $b\ge256$ 且
$\ln p\ge 2^{65}a^2(b+2)^6 I(r)\sqrt{\tau(r)}D^{\gamma_+}$，$\tau$ 计正因子。对于 $D$ 与 $X^{3/4}$ 同量级时的典型参数，这一删除条件很弱。

**在四次根附近按真指标合并。** 保持 $G_0,K,L_j(C)$。令
$$
       \mathcal I=\{p:\ j\ge1024,\quad X^{.21}\le C\le X^{.4}\}.
$$
在 $\mathcal I$ 外置 $F_i^\#=F_i,\ J_p=0$。在 $\mathcal I$ 内，直接取 [COMMONPAIR (3912)–(3918)、(3942)](COMMONPAIR.md) 的 $y_{p,0},y_{p,1},J_p$。仍用 [COMMONHEIGHT (3748)](COMMONHEIGHT.md) 的 $u^+_{p,0}$，在此集合内对所有 $P$ 都取该式。置
$$
 \begin{split}
 F_0^\#&=[1-u^+_{p,0}-y_{p,0}]_+ f_0,\\
 F_1^\#&=\left[[1-u_{p,1}-y_{p,1}]_+
             \min\left(f_1,\frac{ME_*}{hg}\right)-\frac{Md_p}{hg}\right]_+ .
 \end{split}
$$
再保留一条中间条件
$$
 \boxed{\quad \mathbf S_{\rm GRH}^{\#}\colon\quad
  \sqrt{G_0}+5\sum_{p>2^{256}}\frac{K}{M}
       [\max(F_0^\#,F_1^\#)-L_j(C)-J_p]_+
      \le .101611277229 .\quad}                                       \tag{4100}
$$
**UNRESOLVED。** 逐项 $F_i^\#\le F_i$ 且 $J_p\ge0$，故 (3900) 蕴涵 (4100)。例如在 $\mathcal I$ 中，$j\ge2^{64},2^{8192},2^{65536}$ 时，分别对 $C\le X^{.2469797},X^{.2499845},X^{.2499980}$ 有 $J_p\ge C$。若 $9.261 k^2\le D$ 或 $\max(h,g)=D$，这足以整颗删除，不限 top。再如令 $V=\ln X$，在 (3910) 的 $j\ge2^{8192},\ q^a\ge X^{.25}/V^{.10},\ \Omega(r)\le\ln V$ 下，$C$ 为素数且 $X^{.21}\le C\le X^{.25}V^{.01}$ 时，$F_0^\#=0$，若 $\Gamma_p=1$，则 $F_1^\#=0$。这里 $\Omega$ 计重数。

**按 parity 的输入。** 仍取同一个 $E_0$ 和 $\mathcal A=\mathcal B\setminus E_0$。在 $\mathcal A$ 用 [BRIDGEGRAM (4401)–(4405)](BRIDGEGRAM.md) 的有理系数矩阵上界 $\mathbf B_c=\mathbf B_c(\mathcal A)$。每颗素数有零、非零两格，未知数是非负有界的单格量和对称矩阵。对每颗取两格边缘和每对取相容的二元边缘，矩阵连同单位检验一起半正定。$\mathbf B_c$ 定义为 (4405) 的**最大值**。其对偶 (4410) 给可单独检查的上界，整数化后每个线性目标由 (4414) 核验。

在远段保留上面所有符号，取 $V=\ln X,\ H=\ln V,\ Q=q^a$，再按以下约定。

* $F_0^\flat$ 取 $F_0^\#$，只在 $\mathcal I$ 外且 $b=\lfloor\lg D\rfloor\ge256$ 时也对所有零目标使用 (3748) 的 $u^+_{p,0}$。令 $\varepsilon_{p,c}=\mathbf1_{(3^{c_1}5^{c_2})^M=-1\bmod p}$。
* $J_{9,p}$ 用 [COMMONPAIR (3953)–(3954)、(3957)](COMMONPAIR.md) 的原式。$\mathcal E_{10}$ 取同文 §10.1 的并集，用 §10.4 的 $W=2^{-580}V/H^{17}$。两项都只在 $\mathcal I$ 且 $j\ge2^{8192}$ 使用，其余为零或空集。
* 为避免与桥段混淆，把 [COMMONPRIME (4503)](COMMONPRIME.md) 的两个集合记为 $E'_0,E'_1$。取 $E'_0$ 为 (4501) 四行（含 §1.1 的 $T_C/\Xi_H$、$w_p$ 扩展和 $w_p\ge V^{.743}$ 的放宽）、(4502)、在 (4504) 上通过 (4541) 的三者并集。各自只在原文规定范围使用。(4541) 取 (4509) 的固定权。取 $E'_1$ 为 (4502) 中 $k\le\sqrt D\exp(.06V/H)$ 的部分。它们都在 $\mathcal I$ 内。上述约定不用任何可选的迭代删项。

定义非负和
$$
 \begin{split}
 R_{p,c}&=\frac{5K}M\left[\max\left\{
   \varepsilon_{p,c}\mathbf1_{p\notin\mathcal E_{10}\cup E'_0}F_0^\flat,\
   \mathbf1_{p\notin E'_1}F_1^\#\right\}
                 -L_j(C)-J_p-J_{9,p}\right]_+,\\
 \mathcal R_c&=\sum_{p>2^{256}} R_{p,c}.
 \end{split}
$$

|parity $c$|$a_c$|
|---|---:|
|00 final|.113728336161|
|01 final|.127742921345|
|10 final|.101611277926|
|11 final|.109168110936|

若两段分开付，一个充分条件是
$$
 \boxed{\qquad
    \mathbf S_{\rm GRH}^{\rm par}\colon\qquad
     \max_{c\in\{00,01,10,11\}}\frac{\mathbf B_c+\mathcal R_c}{a_c}\le1 .
 \qquad}                                                            \tag{4400}
$$
**UNRESOLVED。** (4100) 蕴涵 (4400)，因 (4408) 给 $\mathbf B_c\le\sqrt{G_0}$，每颗的远端净价只减不增，且 $\min a_c>.101611277229$。式中没有待选面板或目标。00 列不收任何远段零目标。其余列例如在 $j\ge2^{8192}$，若 $X^{.21}\le C\le X^{1/4+2^{-580}/H^{17}}$，$C$ 合数且 $P^-(C)>C^{1/32}$，(3960) 保证零型已付清。非零型若 $k\le X^{.3749}$ 也已付清。在 $X^{.21}\le\ell,\ \ell\mid C,\ C\le X^{1/4}V^{.01}$（$\ell$ 素）、$\omega(r)\le H$、$Q\ge X^{1/4}/V^{.128}$ 时，(4501) 也去掉零型，允许 $C=\ell$。$\omega$ 不计重数。

### 3.1.4 同时限制三段的单一命题

固定 $J\ge257$ 的整数截点和 $c$。用 [SHAREDCUT (5640)–(5656)](SHAREDCUT.md) 的以下算术表。

* 列出 $10^7<p\le2^J$ 的全部惰性素数，分前缀 $\mathcal P$、桥段余表 $\mathcal A$、已可付的 $E_0$ 和远段 $\mathcal T_J$。每颗列零和非零两格。在 $\mathcal T_J$ 将 (4400) 的 $R_{p,c}$ 中的最大值改为只取一格，得到 (5641) 的 $R_i$。$\mathscr D_{c,J}$ 为 SHAREDCUT §2 的全部允许删格集，含空集。删格只将该格的 $R_i$ 置零。
* 用 [SHAREDNORM §§1–4](SHAREDNORM.md) 的两型边缘、逐轮 Gram 矩与 535 行已付平方上界，按 (5643) 的先后指派。$b_i$ 是第 $i$ 格与单位检验的内积变量。要求 (5644) 的每轮等式。按 (5646) 在每个素数幂上只列共同赋值和原始方向，加入 (5647)–(5653) 的相容矩约束。有限优化中没有给定的面板或目标值，也没有未知的解析常数。
* 对 $\mathcal D\in\mathscr D_{c,J}$，在远段取 $0\le s_i\le\min\{b_i,\pi_i R_i(\mathcal D)\}$，$\pi_i$ 为该型的边缘。取 (5656) 的最大值 $\mathbf K_{c,J}(\mathcal D)$，即前缀与 $\mathcal A$ 的全部 $b_i$、其它已付平方类在各支撑的 $z_{da}$ 和远端各 $s_i$ 的总和上界。越线轮在可能的各个 top 中取最大。空可行集取值 0。

下表 $d_c$ 为 (5629) 的精确量。第二列之后两项向下取整，分别用于 (5658) 的独立上界和 (5660) 的 nonzero 权，两种途径均可单独使用。

|$c$|$10^{18}d_c$|$10^{12}(d_c-\sqrt{Q'_c})$ 下界|$10^{12}$ 乘 (5660) 的上限|
|---|---:|---:|---:|
|00 joint|155781353935798515|113738772555|34141233798|
|01 joint|170129269221346593|127752158375|39082543792|
|10 joint|158267629721354937|101616680416|16525858103|
|11 joint|162784128120755107|109173895598|24773022259|

例如在 [COMMONGRID (5500)](COMMONGRID.md) 的 $p^{.24}\le\ell\mid C\le e p^{1/4},\ P^-(D)>D^{1/6}$、$j\ge2^{8192}$ 余表上，可选 (5505) 删格。若剩余表里在同一 $D$ 和模 $r$ 的一条线上有 (5504) 的重数，任取同格的三颗不同 top 方向及任一低位素数 $s$，依 (5555)–(5558) 就有一个真素数矩形。在 $i=\lfloor(4/3)\lg D\rfloor$ 上，它有至少 $i^{.247}$ 个真阶，超过 $2^{.14999 i}$ 条共同 top 线，各行还要保留指定三颗的共同指标。不知这种结构的出现总量。

**唯一待证的附加假设**为
$$
  \boxed{\qquad
   \mathbf S_{\rm GRH}^{\rm joint}\colon\quad
    \max_{c\in\{00,01,10,11\}}\sup_{J\ge257}
       \min_{\mathcal D\in\mathscr D_{c,J}}
       \mathbf K_{c,J}(\mathcal D)/d_c\le1 .
  \qquad}                                                           \tag{5600}
$$
**UNRESOLVED。** 由 (5658) 和上表，(4400) 蕴涵 (5600)。也可直接证明 (5660)，例如 10 列只需将 [SHAREDNORM §6](SHAREDNORM.md) 所列已付份额以外的桥段内积和截过价的远端合计压到 $.016525858103$。这两种充分条件也都没有证出。

### 3.2 修正前后的区别

(3682) 沿用原 (3507) 的**左边**。勘误后 (3507)、(3610)、(3632) 的历史右端都不能直接用。[CORRECTION](CORRECTION.md) 列明旧证漏掉的系数及受影响的调用。[ARCHIVE3507 §§3–4](ARCHIVE3507.md) 保留原编号、备选变体和旧表，供重放和查证依赖。此前各文指向本报告的历史预算及旧版 §3.2 均按该存档查找。

[THINREAD (3557)–(3566)](THINREAD.md) 和 [REALBLOCK (3581)–(3599)](REALBLOCK.md) 的反演、二次型只涉及算术左边。使用它们时须将比较数对原左端同步改为 [FULLMASS (3801)](FULLMASS.md) 的 $.101611277229$，这两种改写都没有给出所需上界。反演仅取第二族中对应的 $(m_i,t,t)$ 或 $(M,t,t)$ 的 Dedekind zeta 零点，$m_i,t$ 按各文定义。

### 3.3 一条与 T 等价的独立检验

若要直接对原价 T 下手，只取 §2 两族中 $m$ 为奇数，$(u,v)=(t,1),(1,t)$，$t=1$ 或 $t$ 为整除 $m$ 的素数正次幂。在此子假设下，T 分别等价于 [TOEPLITZ (2668)](TOEPLITZ.md) 的行列式比较、[ANGULAR (2678)](ANGULAR.md) 的有理数乘积比较。两者只读远区间中惰性素数上的单轴分裂位。后者用同一角度重建所有候选的信号，例外角比例至多 $1/(4b^4)$，对数平均误差小于 $18/b^2$。这给出了另一种定位所缺相消的方法，规模远超可行计算，两个比较均未证。与 (3682) 不需合用。

更便于检查一次选权的是 [WITNESS (2690)–(2691)](WITNESS.md)。它在上段子假设中再只取不添 $i$ 的第一族。允许读取两种模 4 剩余类的素数、相应幂次条件及域判别式。首次移位中心为 $256Y^2$，全部底素数 $p>Y$。任意一份有理权若通过每域 $V_E\le1/32$，就能以小于 $.484$ 的误差恢复全部分裂位。已经证明存在通过的公共权，仍缺所得价格至多 1 的上界。在 $b\ge128$ 还可按 [PRIMEBANDS (2714)–(2716)](PRIMEBANDS.md) 只用 $p>255Y$ 的一次素数，误差小于 $.49$。其中用 [POWERCLASS (2706)](POWERCLASS.md) 合并平方项主项。

最后只取 §2 的 $(t,1,1),(t,t,1),(t,1,t)$，$t=1$ 或奇素数正次幂，且均不添 $i$。[MAJORITY (2722)–(2723)](MAJORITY.md) 按各 $t$ 分别取多数，完全去掉判别式及中央校准带，只读 $p>255Y$ 一次素数。移位数至多 $2^{34}b^5Y$。这在位长上仍是指数规模。

## 4. 证明

### 4.1 由 (4400) 到原 (12) 与 (N)

**原历史。** 取任意有限面板，令 $O$ 是 $p\le10^7$ 部分，$V$ 是其余部分。按素数递增同时揭示两轴完整 prime-primary 坐标，$\ell$ 轮到期的是 $q=\ell$ 的标签。用 D-CRIT §§2–4 的扭曲测度 $P_{<\ell}$，令 $\alpha_{V,\ell}$ 为固定较低位后新坏并集在该轮的比例。把每轮视为一个实函数空间，内积和范数取
$$
  \langle U,W\rangle=\sum_\ell\kappa_\ell\,
       \mathbb E_{P_{<\ell}} U_\ell W_\ell,\qquad
        \|U\|^2=\langle U,U\rangle .
$$
这里 $P_{<\ell}$ 由**全部先前新旧目标**共同决定。要证的是 $\|\alpha_V\|^2<1/25$。D-CRIT (12) 在此处可直接用这个量的上界作 $B_V$。不声称 (5) 或 (9) 的某个预定松上界也小于 $1/25$。

若不成立，取累计平方和首次达到 $1/25$ 的完整轮，连同前面诸轮截取 $\alpha=\alpha_V$。令 $F=\alpha/\|\alpha\|$。则 $0\le F\le5,\ \|F\|=1$，且 $\langle F,\alpha\rangle\ge1/5$。为每个新坏点指定一个见证标签，各颗比例之和即 $\alpha$，每项至多其单颗比例。以下所有分组、取小和交叉都在**同一** $F$ 上，先前的轮不重启。

**GRH 在哪里进入。** 这里 $u,v$ 固定按轴。 [SPLIT §§2–4](SPLIT.md) 对奇 $m,\ u,v\mid m$，令 $d=uv\varphi(m),\ c_*=3^{1-1/u}5^{1-1/v}$。两域次数 $d,2d$，根判别式至多 $dc_*,2dc_*$。其 (3) 用这两域的 Dedekind zeta 的零点，给所有实数 $X\ge2$ 上 $X<p\le2X$ 中惰性且 $m\mid M,\ u\mid M/h,\ v\mid M/g$ 的 $\log p$ 总和上界
$$
 \frac1{2d}+\min\left\{\frac{29X}{40d}+\frac92\sqrt X\log(4dc_*),\
             \frac{59X}{100d}+\frac{32}5\sqrt X\log(4dc_*)\right\}.
$$

**先证较强输入 (3750) 所需的分裂界。** 只在求和时把一份素数计数测度乘 $\theta=.99$。对上面的两族 $(m,u,v)$，由 [TRIANGLE47 (3641)](TRIANGLE47.md)
$$
 \begin{split}
  \sum_p\log p&\le\frac1{2d}+.51108 X/d+
               2.243\sqrt{2X}\ln(12dc_*),\\
  \sum_p X\log p/p&\le\frac1{2d}+.353948 X/d+
               2.243\sqrt X\ln(12dc_*).
 \end{split}
$$
这里 $p$ 遍历上段的分裂素数。带符号时取 [PARITYEDGE §1](PARITYEDGE.md) 的合法符号列，只用第一族 $([60,m],u,v)$ 按 (1220) 向中间域传递。前两项减半，对数自变量乘 $\sqrt{20}$。有这三种处理。

1. 对一列乘 $\theta$，即得 [SCALEDCHAIN §1](SCALEDCHAIN.md) 的 (3671) 和相应符号列，收紧次数时得其下的两式。$3\mid m$ 的普通用途仍按无符号列。
2. 对 [EXACTSIEVE (1565)–(1568)](EXACTSIEVE.md) 整份容斥，先给所有项用同一平滑权，再用联合主项非负。各个 $s\mid R_g$ 的无符号、自动符号列使用两族 $(m_s,Cs,Cs)$，其余非空列只用第一族 $([60,m_s],Cs,Cs)$，$m_s=C[d,s]$，此处 $d$ 为约数。坏素数每颗最多两幂，$2\theta\,2^{1/47}<2.016$。由 [TRIANGLE47 §4](TRIANGLE47.md) 得 (3672)。分开上界后相减不成立。
3. 只取有理素数的估计用第一族 $(1,1,1)$。圆分字符处用第一族 $(f,1,1)$，$f$ 为对应导子。其余模数和适用段逐项见 [SCALEDCHAIN §§1–4](SCALEDCHAIN.md) 和 [USEFIELDS](USEFIELDS.md)。

**合账。** 取 [16 片计划](code/receipts/mixplan16_cut.txt) 的 $m=0$。所有计划共用 $F$ 和实际的低位历史。[SCALEDCHAIN (3674)–(3678)](SCALEDCHAIN.md) 将三类互相影响的部分分开。

* 原一次费用按同一测度使用直接界、Hölder、虚质量抵扣与整格替换。由 (3674) 的线性，实际一次费用至多为所得上界除以 $\theta$。
* 原平方费用的 P、A、B 部分和每一计划的 242 行均取全质量。高端 R 先对搭档用整数行和，剩下的真素数端才求分裂和。因此只将 R 的平方价除以一次 $\theta$。在同一真实 top 段上先三角后加权 Cauchy，跨段条目用其支撑上的最大比值。
* 对 $j\ge256$ 的余下非零目标，先付 [DESCENDCOST (3630)](DESCENDCOST.md) 的部分。$256\le j<1024$ 以约数见证和 [INDEXHOLDER (3627)](INDEXHOLDER.md) 的递减权 Schur 合计，更高各窗用 GAPCOVER 的七行及 SHARPROW。共同指标扣项另按 [ENVELOPE §3](ENVELOPE.md) 实际支撑相加。这两笔由 (3679) 合计上界为 $(.000003191568350+.000037002502)/.99$。

为什么这就只剩 (3682) 的左边？$2^{41}<p\le2^{256}$ 由 [AXISCOUPON §2](AXISCOUPON.md) 用全体有序对控制。其上，零型及 $10000P^2\le M$ 的非零型已付到 $C^6\le X$。$C^6>X$ 时均值至多 $1/D$，非零型用 [FIRSTCAP §2.1](FIRSTCAP.md) 的 $D\mu_p\le .515/C$。其余未付者必有 $P^2>MX^{3z},\ A>2.1X^z$，由 [GAPCOVER (2494)](GAPCOVER.md) 的 $2.1/(hg)^{2/3}$ 控制。只付实际目标，故可按两种均值上端取大，再扣已计入 (3679) 的那一笔。没有把未付者另开一份历史。

设 $D_c(.99),B_c(.99)$ 分别为 (3680)、(3678) 的一次和与平方开根。按 [有理证书](code/receipts/scaledchain.txt) 的 $990/1000$ 行，有

|$c$|$b_c$|$10^{18}(.2-D_c(.99)-B_c(.99)-b_c)$ 下界|
|---|---:|---:|
|00|.113272226842|621517|
|01|.127431260656|720650|
|10|.101182810893|747039|
|11|.108784856155|212135|

**如何保留严格余量。** 只用 (3750) 时，先把桥段的实际未付标签按 $E_0$ 与其补集分开。补集用 (1875) 得内积至多 $\sqrt{G_0}$。另一组用 [BRIDGETOP (3701)–(3702)](BRIDGETOP.md) 的 $s=0$ 得内积小于 $2^{-42}$。两次都与同一个单位向量 $F$ 取内积，所以同轮的混合项不需另付。此处没有假定逐项取最小的核半正定。仅在 (3704)–(3705) 加用两族 $(Cr,C,C)$ 的 Dedekind zeta 的 GRH，以 $\min(t,t^{-2})$ 的平移差按 $q^{-2a}$ 收费。

远段按 [COMMONHEIGHT §§2–4、6](COMMONHEIGHT.md) 分割实际未付标签。在 $b\ge256$，(3724) 收 $w$，(3727) 收 $v$ 和非零型的 $d_p$，仅零型再可用 (3748) 的正差。若 $10000P^2\le M$，则 $10000C^3 k^2\le D$，所以 $\Gamma_p=1$，非零目标也能用未增强的 $F_0$。其余未付非零目标用 $F_1$。对 $L_j(C)$ 用 $x\le L_j(C)+[x-L_j(C)]_+$，第一项已在 (3679) 支付。全体新支出小于 $2^{-47}+2^{-62}+2^{-60}+2^{-51}<2^{-46}$。只在 (3721) 的 $\psi$ 估计新增调用第一族 $(1,1,1)$ 的 RH。同核计数用 [PACKETWIDTH (3690)](PACKETWIDTH.md) 的尺度求和。

所以由 (3750) 可得
$$
 \langle F,\alpha\rangle
  \le D_c(.99)+B_c(.99)+\min_c b_c+2^{-42}+2^{-46}<1/5 ,
$$
与首次越线矛盾。这里 $2^{-42}+2^{-46}<242\cdot10^{-15}$，而四列按共同最小值计算的严格余量均大于 $650\cdot10^{-15}$。结论 $\|\alpha_V\|^2<1/25$ 适用于每个有限面板。

**按实际支撑收回的质量。** [RADICALDISC (3780)–(3781)](RADICALDISC.md) 给 $\operatorname{rd}(K(i))\le2\mathcal D$，其中 $K=\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$，
$$
 \mathcal D=c_*\prod_{\ell^t\Vert m}\ell^{t+(2U_\ell-1)/(\ell-1)},\qquad
 U_\ell=\begin{cases}
 2-\ell^{-a}-\ell^{-b},&\ell=3,5,\\
 1-\ell^{-\max(a,b)},&\ell\ge7,
 \end{cases}\qquad a=v_\ell u,\quad b=v_\ell v.
$$
乘积只取素数。这一步在相邻的纯根式域间用全虚域的函数方程，不加 GRH。对 (1565) 需要添加二次根且非空的列取 $\chi=\sqrt{20},d'=2d$，其余非空列取 $\chi=1,d'=d$。仿照上述同一份容斥，自动列对两族 $(m,u,v)$，添加根的列对第一族 $([60,m],u,v)$ 按 (1220) 用 GRH。由 [TRIANGLE88 (3792)](TRIANGLE88.md)，在 $p>5$ 的所用列上
$$
 \sum_p X\ln p/p \le (1/2+.350512 X)/d'
                          + 2.4652\sqrt X\ln(15\chi\mathcal D).
$$
另有 $\sum_p\ln p$ 的系数 $.505913,2.4652\sqrt2$。在 47 等分权里也能把对数中的 $dc_*$ 换成 $\mathcal D$，添根时仍乘 $\chi$。以下三项论证使它们适用于整张表。

* [FULLMASS §§2–3](FULLMASS.md) 逐项处理单轴、双轴和较大 $C$，中段则对带内全部共同指标按 $1/(C\varphi(C))$ 加权，分 $3\mid C$ 与否。在未缩短的带上，分裂误差的加权比小于 $.89$，因为分子为 $\sum C$，分母为 $2^{3h}\sum1/(C\varphi(C))$，$h$ 为带的上端。缩短的末段用 (3805) 逐项估。实际历史先按同样的权合计再平方，(3816) 保留交叉项。
* [同文 §4](FULLMASS.md) 对两套各 2240 个子带替换格直接支付 (1563)–(1564)。每次按 $R=2^{z-U}$ 的值在 $1/8$ 处分段，所有容斥项共用一个平滑权。这里 $z$ 是约数长度。高幂按 (3827)–(3829) 付到原分母，再用子带上整。
* [同文 §5](FULLMASS.md) 保持整数 Schur 搭档求和。另一端的短约数 $w$ 若含 3 或不超过截点的 $.89$ 倍，可保留至少 $.0011$ 的比例。过长的 $w$ 用 $3w$ 对应的剩余正项支付。连 $q$ 求和时在同一格 $k$ 内使用 $(w,k)\mapsto(3w,k)$ 的单射，每个目标只用一次。由此 (3839) 仍可用 $.008146564760$。

于是 (3840) 一次价 $D_c^{\rm full}$ 已包含 $.000003191568350+.000037002502$，原平方价 $Q_c$ 按全质量使用。[全质量证书](code/receipts/fullmass.txt) 得

|parity|$b_c^{\rm full}$|$10^{18}(.2-D_c^{\rm full}-\sqrt{Q_c}-b_c^{\rm full})$ 下界|
|---|---:|---:|
|00 full|.113728335464|847302|
|01 full|.127742920648|951721|
|10 full|.101611277229|423357|
|11 full|.109168110239|83574|

这时先前两项扣除的内积证明不变。11 列自己的严格差不足 $242000\cdot10^{-18}$，使用共同值时该列还余 $.109168110239-.101611277229$。四列按**同一最小值**的严格差都至少为 $423357\cdot10^{-18}$。因此 (3900) 给
$$
 \langle F,\alpha\rangle\le
 D_c^{\rm full}+\sqrt{Q_c}+.101611277229+2^{-42}+2^{-46}<1/5 .
$$
这也与首次越线矛盾。

**再扣 (3943)。** 在同一个 $F$ 和实际历史上，用 [COMMONPAIR §§2–5、8](COMMONPAIR.md)。新调用的 GRH 是两族 $(C,C,C)$ 和两族 $(q^a d,u,u)$，$d\mid r,\ u\mid d$。后者只在零目标用 [SUBFIELD §2](SUBFIELD.md) 计同一方向的搭档。

* 固定真阶 $D$ 时，用 (3926) 第二行筛 $C$ 和 $2DC+1$，得到 (3930)。固定真 $C$ 时另一端由 (3) 给 (3927)。同一个 top 的有序对按相容投影展开，先对搭档作 Cauchy，再在固定 top 上对全部窗取 (3933) 的权。于是每种实际目标的 $y^{(2)}$ 部分范数小于 $2^{-64}$。$y^{(1)}$ 部分用 (3936) 支付，两个目标合计内积小于 $2^{-75}$。
* 固定真 $C$ 时，各 $D$ 互异。(3944) 在该组用阶乘尾和控制 $K/K_*$，再按 $C$ 求和得 $5\sum_{p\in\mathcal I}KJ_p/M<2^{-63}$。小乘积 $10000P^2\le M$ 的实际非零目标有 $M\mu_p\le.515<J_p$，故此组的第一项只需覆盖真零目标。原 (3748) 的投影计数可在同一份 $2^{-51}$ 中包含全部这些零目标。该组以外仍按原规则。
* 每颗实际比例先取已付的份额，再取不超过剩余比例的 $y$，(3727) 的 $d_p$ 仍按总额支付。最后只在正部内扣 $L_j(C)+J_p$ 一次。因此在 (4100) 下，上一式只需另加 $2\cdot2^{-64}+2^{-75}+2^{-63}<2^{-60}$。四列按整数上整的数值再扣三笔后，严格余量仍至少 $181770\cdot10^{-18}$。

**最后证明 (4400) 足够。** 上面的 (4100) 路线是充分条件。现在无须假设 (4100)。仍按同一首次越线截取 $\alpha$，所有已分配见证比例同步乘 $1/(5\|\alpha\|)$，见 [BRIDGEGRAM (4406)](BRIDGEGRAM.md)。左边的内积恰为 $1/5$。在桥段余表中，单颗坏比例先给 (4401)–(4404) 的上界，所分配的部分更小。因所有新见证的缩放比例之和为 $F/5$，每行与桥段之和的内积不超过其与 $F$ 内积的五分之一。真实见证和 $F$ 的 Gram 矩阵给 (4405) 的可行点，故桥段余表所收的内积至多 $\mathbf B_c$。其余项只用原有非负内积上界。

1. [FARPARITY (4450)](FARPARITY.md) 对 $C^6>X$、$10000P^2\le M$ 的实际非零目标用 $M\mu_p\le.515$。只在两族 $(C,C,C)$ 用 (3641) 的倒数权。由 $K\le9(M/C)^{2/15}$ 和 $C\le X^{1/4}/10$，逐窗付 $.29 X^{-37/180}+6.172 X^{-3/20}$。用 FULLMASS §2.3 已恢复的 NEWBANDS 三项分别上整，(4455) 比 (3840) 第一项少 $873\cdot10^{-12}$。故扣掉新费用仍可少收 $698\cdot10^{-12}$。此后 $F_0^\flat$ 只管真零型。可解性恰为 $\varepsilon_{p,c}=1$，(3748) 的投影计数仍为同一份。
2. [COMMONPAIR §§9–10](COMMONPAIR.md) 的新调用为两族 $(d,d,d)$（$d\mid C$ 在 (3953) 范围）、$(uw,u,u)$、$(uEb[i,l],v,v)$ 和 $(C,C,C)$，其中 $u,E,b,w,i,l,v$ 按 §10.1 的范围，$v\mid uE$。先固定约数对 $M/d$ 去重并扣 (3954)，再在低位方向上固定小素数、对其余素数取子集，用 (3967)–(3968) 扣 $\mathcal E_{10}$。每颗只在同一正部内扣一次 $J_{9,p}$，内积新增小于 $2^{-70}+2^{-100}$。
3. [COMMONPRIME §§2–8](COMMONPRIME.md) 用第一族 $(\ell,\ell,\ell)$ 和两族 $(Qd,u,u)$，$u\mid d,\ d\mid r$。先对真共同指标中的大素因子 $\ell$ 跨窗求和，再按同阶同方向取 top 线的并集，用 (4511) 反向支付删去的部分。(4541) 依 (4539) 的局部线数，按 $(h,g)$ 从大到小删。(4502) 只按光滑部分及两轴剩余比例付费。由 (4503) 内积新增小于 $2^{-70}+2^{-100}$。连同 (4100) 所用的三笔，$2\cdot2^{-64}+2^{-75}+2^{-63}+2(2^{-70}+2^{-100})<2^{-60}$。费用表有重叠时只在尚未支付的实际部分上用上界。

于是若有 (4400)，则
$$
 \frac15\le D_c^{\rm full}-698\cdot10^{-12}+\sqrt{Q_c}
             +a_c+2^{-42}+2^{-46}+2^{-60}<\frac15 .
$$
最后一式因 $a_c=b_c^{\rm full}+697\cdot10^{-12}$，四列上整后的最小原差至少为 $83572\cdot10^{-18}$，后三项之和小于 $242000\cdot10^{-18}$，净差仍大于 $841570\cdot10^{-18}$。因此每个有限面板都有 $\|\alpha_V\|^2<1/25$。

D-CRIT §9.9 给旧部分 $B_O\le.626804<.64$，该界用 (4) 对全体低位历史有效。由 (12) 的两次 Cauchy 得总费用 $<(.8+.2)^2=1$。D-CRIT (3) 给出同一避点，证得 (N)。

### 4.1.1 由 (5600) 到同一个 (12)

仍反设首次越线。在 $2^J$ 足以包含整份有限面板时，用 [SHAREDCUT §3](SHAREDCUT.md) 的矩。每个坏点先分给 (5643) 中第一个命中的格。所有比例同乘 $\lambda=1/(5\|\alpha\|)$。格已列齐，所以分配之和逐轮等于 $F/5$，在每个更早层的平方合计不超过 $\lambda^2$（范数按 (5601)）。同一份真实历史给 (5646) 的各个方向轨道分配质量。因为更新恰从坏点移走 $\min(\alpha_{\rm all},\delta_q(1-\alpha_{\rm all})/(1-\delta_q))$，有 (5651) 的两个总变差限制。一个轨道若已被零格命中，更新密度又至多为 $\min(1,\kappa_q\alpha_{\rm all})$，给 (5652)、(5653)。旧集使用 D-CRIT §9.9 四列上界。

已付平方项用 (5616)。P 的前两片由 [TOPTILT (5400)–(5405)](TOPTILT.md) 的十个真实 $q\le31$ 取代，一律保留每一轮的总上界。非零目标的矩形二阶计数中，$1/4$ 只用在 $p=p'$ 且 $h=g$，其余取 $1/2$。其余各行仍为同一全质量的 16 片计划。远段每一实际格先比较 $b_i$ 和 $R_i(\mathcal D)$。前者更小时整颗用 $s_i=b_i$，否则按 §4.1 和 SHAREDCUT §2 付到净价 $s_i=R_i(\mathcal D)$。舍掉的是已指派的部分，原有目标、历史和整组上界不变。这里新增调用只有第一族 $(\ell,\ell,\ell)$ 的 (4505)，以及两族 $(Qd,u,u),u\mid d,\ d\mid r$ 的 (4524)。按 (5642) 原 $2^{-60}$ 仍够。

故 [同篇 (5657)](SHAREDCUT.md) 对所有允许的 $\mathcal D$ 成立。取最小者并用 (5600)、(5629)，得
$$
  \frac15\le D_c^{\rm full}-698\cdot10^{-12}
                 +d_c+2^{-42}+2^{-46}+2^{-60}
             <\frac15-758414\cdot10^{-18}.
$$
矛盾。于是同一个 $B_V<1/25$，与 §4.1 末段一样得到 (12) 及 (N)。

### 4.2 后续蕴涵的精确范围

采用 Wave 3 b8c83cdd85da440eb3ee5064b83f94a16f4ab3fa 的 [W 模型](../../wave3/W/A303656-Wave3.tex)。在 $\widehat{\mathbb Z}$ 上取独立 Haar 变量 $\alpha,\beta,U_0,V_0$，令 $T_b(\gamma)$ 在 $p\ne b$ 的 $p^k$ 坐标为 $b^{\gamma\bmod\operatorname{ord}_{p^k} b}$，在 $b$ 坐标为 0。令 $\rho$ 为 $T_3(\alpha)+T_5(\beta)+U_0^2+V_0^2$ 的分布，$f_m(a)=\pi m\rho(a+m\widehat{\mathbb Z}),\ f_\infty=\pi\,d\rho/dH$，$H$ 为 Haar 概率。所有素数共用这两个指数。

* [P1 正向](../../wave3/R4/card.md) 说一次有限零 $f_m(a)=0$ 导致某个未被 2、3 杀死的 parity 上有惰性覆盖，与 (N) 矛盾，故 $\forall m\ge1,\forall a\bmod m,\ f_m(a)>0$，即 LP。
* [A2](../../wave3/R2/card.md) 为 $\{f_\infty=0\}=\bigcup_{m\ge1}\{f_m=0\}$ Haar-a.e.，故 LP 推 $H(f_\infty=0)=0$。引用范围包括原审阅对 smooth orders 文献范围的修正。
* [V](../../wave3/R1/card.md) 给 $\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le H(f_\infty=0)$。取正整数 $X$、闭窗、分母 $X$。写 $B(N)=\#(E\cap[2,N])$。对任意 $\varepsilon>0$，存在整数 $m_0\ge1$ 使每个 $m\ge m_0$ 的窗中至多 $\varepsilon m$ 项。令 $m=\lfloor N/2\rfloor\ge m_0$，则 $B(N)\le B(m)+\varepsilon m+1$，最后的 1 计可能的奇端点。迭代到参数小于 $2m_0$ 得 $B(N)\le 2m_0+\varepsilon N+1+\lfloor\lg N\rfloor$。对实数 $x$ 取 $N=\lfloor x\rfloor$，先令 $x\to\infty$ 再令 $\varepsilon\downarrow0$ 即得。

这里把这三条作为给定输入，见 [dossier §1.2](../../wave4/_seed/01_PROBLEM_DOSSIER.md)。不使用单一 parity 上的反向命题。

## 5. 数值与重放命令

交接时的增补见 [HANDOFF](HANDOFF.md) 和 [FOLD §4.17](FOLD.md)。四份补充稿的局部改进尚未全部独立复核，不影响上文 (5600) 的陈述与证明范围。

**FINITE COMPUTATION。** [GRH §§5–5.1](GRH.md) 把 $(10^7,4\cdot10^9]$ 的 94,650,316 颗按较大端所在二进窗、六个 top 段列出。第 24 至 30 个完整窗，窗内原价从 $.000275789$ 降到 $.000104805$，两方向跨窗却从 $.000132986$ 升到 $.000621680$（按 $10^{-9}$ 显示）。P211 的 $F$ 还含 $5415470351,8705089891$ 两颗，重核总价至多 $.005181480011638148$。仍用 **(W5) 原余额 $.038818519988250877$**。原价和本报告的 (12) 费用不能混加。

[FOLD §§1–4](FOLD.md)、[FRONT §§5–6](FRONT.md) 对 $(10^7,2^{41}]$ 和 $(10^7,9\cdot2^{40}]$ 分别完整计过 40,157,995,052 和 171,288,382,277 颗。最大的完整计价上端已到 $3\cdot2^{42}$，[FRONT §6.21](FRONT.md) 对 226,129,417,022 颗给四个前缀平方上界，最大 $.005545494614339$。本次 (4400) 仍用 $2^{41}$ 的 16 片全质量方案。使用掩码的较长前缀见 [DISJOINT §§7–8](DISJOINT.md)，不必为重放 (3682) 先做较长前缀。进一步只核过人数和保留流的端点不计入上表。

桥段的部分上界另见 [BRIDGEGRAM §§6–7](BRIDGEGRAM.md)。真 top 至 31 的 (4123) 两表共 1385077 颗，一次价小于 $.000001017270502340$。对 $37\le q\le241$，(3894) 给 $.030279871447+\mathcal D$ 的范数界，余项 $\mathcal D$ 还须支付。对 $241<P^+(M)<2^{24}$ 且 $3\mid M$ 的辅助表，[SIFTREAL (4625)](SIFTREAL.md) 将平方上界从 $.082863251275032692$ 降到 $.074415236937793817$。(4430) 允许真 top 下降至 $q<P^+(M)$ 且保留整幂时抵扣其中一部分。该辅助表的上界仍大于最小的 $a_c^2$，不能当成整段已付。三张表可能交叠，合用时依 (4421)、(4432) 只扣一次。大额重放在 [Q31RANGE §§6–7](Q31RANGE.md)、[LOWDIRECT §§8–9](LOWDIRECT.md)、[SIFTREAL §9](SIFTREAL.md)。

**HEURISTIC。** Phase 0.5 的 [原价模型](GRH.md) 给 (W5) 约 $.01279$，含两方向前缀交叉 $.00566$、尾内 $.00713$，故继续。之后用真实两阶测 [BARE (1609)](BARE.md) 桥段，在 $C\le4095,\ q\le99999989$ 取样得 $.00363345410$，开根约 $.06028$。其中 $101\le q\le99991$ 约占 $92.68\%$。这是一项截断的、比 (1875) 较松的估值。大权重稀有事件、超出截断的素数和远段未受此估计控制。不能将余额减去样本值宣布剩余可用，也不能用批间标准差给无穷尾置信界。见 [GRH §§6、12](GRH.md) 及 [RANGESQUARE §4](RANGESQUARE.md) 的回测。

[GRH §13](GRH.md) 在同一组 1.8576 亿次抽取上换成 [ORDERGRID (2651)](ORDERGRID.md)，$Y=2^{41}$ 最贵的 10 列只用两阶时范数约 $.02913$，加上不超过 4096 的局部方向约 $.00813$。抽样对 (1609) 减 (1875) 的对角差估计偏低，已知低段真差超过全截断样本估值的 5.64 倍。**这只是差额的反例**，不能从它推出整体价格或方向价格的误差倍数。

[TOPTILT §4](TOPTILT.md) 在前缀真实 $q\le31$ 的三批中重算 64785 颗及 542342839 个无序异对。10 类合账时单独余量由 $.101611277926$ 提高到 $.101616680416$。再合并三组桥段已付份额，nonzero 权的同支撑估计比先开根再相加节约至少 $.013801393599831183$，见 [SHAREDNORM (5623)–(5631)](SHAREDNORM.md)。[SHAREDCUT §5](SHAREDCUT.md) 在 96 个缩小面板直接枚举 5303001 个当前点，核对 55741 条跨轮更新和 139038 次零型投影。小表测试只验证局部约束。

以下核验从仓库根运行，不重建数百亿颗的前缀。TOPTILT 的 64785 行输入已随附，样本用 g++ 重新编译。

~~~sh
set -euo pipefail
python3 -I -B analysis/wave4/tools/test_fibrekit.py
cd analysis/persistent/grh-20261223
mkdir -p .work
export TMPDIR="$PWD/.work"
r=code/receipts
python3 -I -B -S code/statement.py | cmp - "$r/statement.txt"
python3 -I -B -S code/logsplit.py | cmp - "$r/logsplit.txt"
python3 -I -B -S code/triangle47.py | cmp - "$r/triangle47.txt"
python3 -I -B -S code/radicaldisc.py | cmp - "$r/radicaldisc.txt"
python3 -I -B -S code/triangle88.py | cmp - "$r/triangle88.txt"
python3 -I -B -S code/indexholder.py | cmp - "$r/indexholder.txt"
python3 -I -B -S code/descendcheck.py | cmp - "$r/descendcheck.txt"
python3 -I -B -S code/descendcost.py | cmp - "$r/descendcost.txt"
python3 -I -B -S code/mixplancheck.py 16 cut "$r/mixplan16_cut.txt" | cmp - "$r/mixcheck16_cut.txt"
python3 -I -B -S code/scaledchain.py | cmp - "$r/scaledchain.txt"
python3 -I -B -S code/fullmass.py | cmp - "$r/fullmass.txt"
python3 -I -B -S code/packetwidth.py | cmp - "$r/packetwidth.txt"
python3 -I -B -S code/bridgetop.py | cmp - "$r/bridgetop.txt"
python3 -I -B -S code/commonheight.py | cmp - "$r/commonheight.txt"
python3 -I -B -S code/commonpair.py | cmp - "$r/commonpair.txt"
python3 -I -B -S code/commonprime.py | cmp - "$r/commonprime.txt"
python3 -I -B -S code/zeroband.py | cmp - "$r/zeroband.txt"
python3 -I -B -S code/newbands.py | cmp - "$r/newbands.txt"
python3 -I -B -S code/newcheck.py | cmp - "$r/newcheck.txt"
python3 -I -B -S code/farparity.py | cmp - "$r/farparity.txt"
python3 -I -B -S code/bridgegram.py | cmp - "$r/bridgegram.txt"
python3 -I -B -S code/gramjoin.py | cmp - "$r/gramjoin.txt"
python3 -I -B -S code/gramrows.py | cmp - "$r/gramrows.txt"
python3 -I -B -S code/tilted.py | cmp - "$r/tilted.txt"
python3 -I -B -S code/cardinallift.py | cmp - "$r/cardinallift.txt"
python3 -I -B -S code/halfstrip.py | cmp - "$r/halfstrip.txt"
python3 -I -B -S code/commonline.py | cmp - "$r/commonline.txt"
python3 -I -B -S code/commonfix.py | cmp - "$r/commonfix.txt"
python3 -I -B -S code/commonrect.py | cmp - "$r/commonrect.txt"
python3 -I -B -S code/commongrid.py | cmp - "$r/commongrid.txt"
python3 -I -B -S code/toptilt.py | cmp - "$r/toptilt.txt"
python3 -I -B -S code/sharedzero.py | cmp - "$r/sharedzero.txt"
python3 -I -B -S code/sharednorm.py | cmp - "$r/sharednorm.txt"
python3 -I -B -S code/sharedcut.py | cmp - "$r/sharedcut.txt"
~~~

[TRIANGLE47 §2.1](TRIANGLE47.md) 核对 32,770 个有理圆周点，并用导数界覆盖中间所有角度。程序把梯形两主项和两个零点系数乘 $10^9$ 上整为 511079185、353947497、3172082002、2243000000。(3750) 用分裂表时乘 $.99$。(3900) 另核 88 等分的 65538 个有理圆周点、29 万余组局部判别式参数及 (3838) 的 256 个格。[DESCENDCOST §6](DESCENDCOST.md) 对 24,000 个缩尺分类例和 278,771 个实际有序搭档核验，其中 201,704 个跨窗。768 个窗的第二类共用 484 段递减权。(4100) 的附加比较见 [COMMONPAIR §§7–8](COMMONPAIR.md)，含 12,784 组有序对、7,046 个分组平方核验和 378 组截断检验。(4400) 的四列代入两项账目各自的向上取整值，净差乘 $10^{18}$ 后向下取整为 $1605715,1710135,1181770,841988$。[BRIDGEGRAM §5](BRIDGEGRAM.md) 的 216 颗样本、[COMMONPRIME §9](COMMONPRIME.md) 的 973 个有序对和 [FARPARITY §3](FARPARITY.md) 的 320 个全周期例只核相应步骤。上述有限检查均不验证零点假设。

上游完整生成命令分别见 [GRH §5.1、§12](GRH.md)、[FOLD](FOLD.md)、[FRONT §6.20](FRONT.md)、[PAIDMIX §§6–7](PAIDMIX.md)、[TOPCUT §4](TOPCUT.md)、[MIXPLAN §4](MIXPLAN.md)。使用 Python 3 标准库、C++17，部分程序需 OpenMP 或 GMP。大文件只保留生成说明和 SHA-256，见 [LOG](LOG.md) 和 [收据目录](code/receipts/)。

[FIELDMOMENT §7](FIELDMOMENT.md) 在第 38–42 窗用 $\beta=1/6,\ z=0,\ \gamma=1/3$ 的缩小计数检验。共 147447733437 颗，1658485 个非空行。各窗截断后相对 (2897) 的 $E$ 依次至多 $.113829290,\ .106587452,\ .093092713,\ .079806834,\ .064033785$。第二套整数程序重新读取原始压缩表并核上下界。重放见该节。没有把这五个窗代入 $j\ge256$ 的结论。

[RADIALTEST §§1–3](RADIALTEST.md) 在 $2^{41}$ 右边连续 32 块，取 $101\le q\le241$ 且 $q=P^+(M)$。10 类共 2185700754 个异对，(3199) 的真方向核总价不足不看方向的千分之一，异对超额乘 $10^{21}$ 落在 $[-397752,-394797]$。01 类从四块的正超额变为负值。若仍取四块而将 top 扩至 $97<q<3001$，则 10、11 两列翻为正值，01 仍为正。这里没有远端外推。

## 6. 走不通的路线及原因

1. **从几乎所有素数的大阶跳到加权尾。** [GRH §4](GRH.md) 按 P207 (F9) 的全范围、第一族 $(n,n,1),(n,1,n)$ 的奇模数 GRH，说明 P196 平滑面板上的必要条件已满足。但是即使数量少，共同阶和相同低位方向会在平方中成对累积。P212 从窗号 $2^{10017}$ 开始的长轴界也不控制全部交叉。

2. **逐域的绝对误差不足以控制同一批真阶。** 对共同指标 $C$，(3641) 的域次数为 $C^2\varphi(C)$。当 $C\asymp X^{1/4}$，即使先不计 $I(r)$，用 $\ln p\ge\ln X$ 将误差换回人数后，逐个 $C$ 的误差界仍有 $\sqrt X$ 量级。再乘每颗的 $C/M$ 并对这一带的奇数 $C$ 相加，每窗的误差上界已不能趋零。更换一个固定常数不能改变幂次。[JOINTTRACE (2229)–(2231)](JOINTTRACE.md) 与 [THREECHAIN (3064)–(3071)](THREECHAIN.md) 讨论了放松到形式阶表后丢失的真底数约束。这些表不来自同一对整数 3 和 5。[WORDPAIRS §6](WORDPAIRS.md) 进一步从真 $C=1$ 的位置改局部幂次，令共同指标成为 $X^{1/4}$ 附近的素数。两轴仍超过 $p^{.749}$，一个 top 窗内 (3900) 的远段逐颗和却可超过 $(\ln X)^{10}$，同时满足该文逐表示规定的两处 Frobenius 字误差。此处用第一族 $(b,1,1)$ 及两族 $(m,1,1),(m,s,s),(t,t,t),(t,t,1),(t,1,t)$，支撑按 §6。该表不保证来自固定整数底数。不能把这种估计的局限表述为 GRH 与 (3900) 的逻辑独立性。

(4100) 进一步计了搭档在共同低位的实际方向。若 $C\asymp X^{1/4}$，而 $q^a\le X^{1/4-\epsilon}$，(3932) 的单窗因子中仅 $C^3/(\sqrt X q^a)$ 就有 $X^\epsilon$ 的损失。这里没有声称 WORDPAIRS 的形式表也使 (4100) 超支。另一种选择见 [ZEROBAND (4043)、(4049)](ZEROBAND.md)，只在两族 $(d,d,d)$ 先取带符号零点和。$\ln d\ge65536$ 时可用高度 $49/\ln\ln d$，所有 $d$ 的加权代换误差小于 $2^{-1220}$。其中 $3\Xi$ 仍缺上界。收据只核过 73956 次 Euler 项和 405 次平滑权，不含真零点。

另一条直接处理整个远段的路线是 [TILTED (4084)](TILTED.md) 与 [CARDINALLIFT (4721)](CARDINALLIFT.md)。后者只需高度至 $9/2$ 的带符号零点线性和。对 (4060) 的两族 $(a,u,v)$，在局部位置上按 (4723)–(4726) 把模数加乘素数幂，奇素数仍用两族，2 用第一族的相邻两幂。校准域另按 CARDINALLIFT §2。没有扩充 §2 的 GRH。不能任意忽略局部修正，见 [LOCALFACTOR (4710)–(4712)](LOCALFACTOR.md)。零点代换总误差在 (4720) 控到 $2^{-46}+2^{-90}$，但所得和的大小和计算所需的零点精度均未解决。没有数值评价那些零点。

若允许稀疏局部校正，[HALFSTRIP (5007)](HALFSTRIP.md) 只保留高度 $1/2$ 内的零点，仍覆盖整个远段和两种目标。用 (5000) 的 $a,u,v$ 和 (5001) 的 $e=1,3,5,15$ 指定的两族 $([a,e],u,v)$。截断绝对误差小于 $2^{-49}$，极点和其余高次幂分别小于 $2^{-21}$、$2^{-56}$。这条输入用同一 $\mathbf B_c$，在 10 列精确保留 $3\mid M$ 对零型的限制。19767 个缩尺零型行的指示核验通过。此版本的难点仍是带符号和本身。

[PAIRRAY (2837)–(2844)](PAIRRAY.md) 给出能排除该文所用形式表的必要条件。每处给一组整系数同余，两处合用一个平方长度界。对 $a=3,5$，在 $m=\ell^e,\ \ell\ne a$ 上若满足 (2842) 和有限支撑检验，则这一轴的分裂位必须还原。这里额外只用两族 $(m,1,1)$ 和第一族中该轴为 $\ell$、另一轴为 1 的域。两窗中所需的辅助素数小于 $X_i^{.891}$。[RAMIFIEDPAIR (2876)–(2880)](RAMIFIEDPAIR.md) 还补足 $\ell=a$，保留同样形式的三域假设。用另一底数的同一 Jacobi 和，在模 $a^{k+1}$ 时才保证看全模 $a^k$ 的条件。此条件有效区分了真表，尚不能把真值的聚集程度估到 (2809) 所需的范围。

3. **有限筛和外推。** 即便将前缀再翻一倍也不能直接枚举至 $2^{256}$，远段大共同指标的无穷和更无法这样核实。现有估计不足以报告 B 档，也没有 D 档所需的超支证据。

4. **只保留历史总能量。** 在 [PAIRFLOW (3404)](PAIRFLOW.md) 的扩大表中，即使只计有限桥段、顶的一次幂，保留五颗素数的筛、凸截断，且把能量限到 .04，[PAIRCAP (3420)](PAIRCAP.md) 给出的可行动作仍使平方奖励至少 .010589738948466307，已超过 (3900) 的整笔平方余量。两份独立整数下和单独过线。这否定的是此扩大表作为唯一上界的用法，不对真素数给出下界。

   [FIRSTSIEVE (3486)–(3491)](FIRSTSIEVE.md) 换成逐个保留首次筛掉位置的同余条件，补款只需在共同约数上记录至多两个素数。只对 (3185) 的 10 列活跃零型、每颗 $1/C$ 权，$97<q<2^{24}$，粗格平方上界从 .167091 降至 .127469。[RESCURVE (3496)](RESCURVE.md) 另用共同约数的条件质量，在同一格降到 .121485。把原方法的长度步长缩小为三分之一可降至 .115652，合并两种条件分带后为 .111807。仍不足以支付该部分。这里的上界和上述扩大表的下界针对不同的筛与不同的核，不能相减。

   [SIFTEXT (4200)–(4235)](SIFTEXT.md) 另给三个扩大的算术表。即使只用其中指定的非对角、中心化或凸截断费用，三个下界各自超过 $.01039$。这些表未强制 BRIDGEGRAM 的整体半正定性和真素性。无法由此证明 (4400) 或 T 为假。

5. **分开付款与跨轮概率。** (5658) 可以只用 (4400)，但此时没有利用 (5651) 的同一低位分布，也不能按 (5656) 用实际内积截断。上述形式障碍未要求 (5647)–(5653)。GRH 给出的逐域分裂估计没有对每个真实方向轨道提供可直接代入 (5659) 的统一重数界。现在缺的就是 (5600) 这种合计界，不能由形式表的例子推断真 GRH 逻辑上不蕴涵它。

**本分支勘误。** 原 LOGSPLIT (1149) 两端各少了因子 2，旧误差常数及依赖它们的未缩放数值归约已撤回。[CORRECTION](CORRECTION.md) 与 [TRIANGLE47](TRIANGLE47.md) 分开给出修正后的直接界和新用的 $.99$ 测度证明。指定 16 片方案的全质量新证明另见 [FULLMASS](FULLMASS.md)。不能据此推广到任意模数和计划。

**复核中修正的本分支问题。** [TWOANCHORS (1480)](TWOANCHORS.md) 的辅助参数改为 $\lceil V_0^{9950}\rceil$。[USEFIELDS](USEFIELDS.md) 补齐此前摘录遗漏的继承用域。[DUALORDER (2543a)](DUALORDER.md) 对含对数指数的阶额度给出单边逼近。[ORDERGRID §5](ORDERGRID.md) 的抽样方差改用整数消去，381888 个系数与高精度实现复查。早期核验脚本重名已恢复原文件并分名重放，见 LOG。[PAIRFLOW §3](PAIRFLOW.md) 多素数组成功总数为 $k$ 时子对数的上界已从单素数的 $(k+1)^2$ 修正成 $4^k$，旧试值废弃，重新计算。以上均未更改冻结结果。

## 7. 人工最该先查的三处

1. [RADICALDISC §§3–5](RADICALDISC.md) 的 zeta 恒等式和局部基，以及 [TRIANGLE88 §§2–3](TRIANGLE88.md) 的原点公式、符号列与中心零点。
2. [FULLMASS §§3–6](FULLMASS.md) 的跨指标平方、共用核的容斥、高幂积分和高 top 的 Euler 余量，特别是 (3816)、(3829)、(3838)。
3. [SHAREDCUT §§3–4](SHAREDCUT.md) 的更新、整格取小、同一见证指派，及 [SHAREDNORM §4](SHAREDNORM.md) 对实际支撑的分配。

## 8. 唯一最好的下一步

先攻 10 列的 (5659)。按真实 $q,r$ 和低位方向汇总 (5654) 的 $V_{T,d}$，将跨素数共用的低位偏差按 (5651) 只付一次，检验合计能否落入 (5660)。

=== RESULT CARD ===
Claim ID: P-GRH-100
Lane / sub-task / target: A / 原 (12) 的同历史归约 / N-COND
Headline (one sentence): 在指定 GRH 下，(5600) 的跨轮算术不等式足以推出原 (12) 和 (N)。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): 在下列两条假设下，原 schedule C 每个有限面板在全体新旧先前目标共同决定的历史上，新坏并集的平方费严格小于 1/25。故 (N) 及 LP，再加 REPORT §4.2 的 A2 和 V 有 density(E)=0。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 另设 REPORT §§3.1.1–3.1.4 的真素数与真阶满足 $\max_{c\in\{00,01,10,11\}}\sup_{J\ge257}\min_{\mathcal D\in\mathscr D_{c,J}}\mathbf K_{c,J}(\mathcal D)/d_c\le1$，其中 $J$ 为整数，$\mathscr D_{c,J}$ 和 $\mathbf K_{c,J}$ 由 SHAREDCUT §§2–4 给出，$10^{18}d_c$ 按上述顺序为 155781353935798515、170129269221346593、158267629721354937、162784128120755107。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §§2–4、9.9、10，P208、(U1)、(N1)、(U12)、(L5) 与 P-NTAIL-360。P-GRH-03、13、25、30、32、43、47、55、65、81、85、89、91–98、103、109、126、127，具体依赖按 CORRECTION、TRIANGLE47、SCALEDCHAIN、RADICALDISC、TRIANGLE88、FULLMASS、COMMONPAIR、COMMONPRIME、FARPARITY、BRIDGEGRAM、TOPTILT、SIFTDIR、SHAREDNORM、COMMONLINE、COMMONFIX、COMMONRECT、COMMONGRID、SHAREDCUT 与 USEFIELDS。P1、A2、V 的引用限 REPORT §4.2 所列项目输入。旧卡及旧条件见 1ef0a7fcf 与 ARCHIVE3507，旧条件统一服从 CORRECTION。
Proof location (section numbers of this report): REPORT §§3–4，TRIANGLE47 §§2–4，INDEXHOLDER §§1–3，DESCENDCOST §§2–4，SCALEDCHAIN §§2–5，BRIDGETOP §§1–5.3，PACKETWIDTH §§1–4，COMMONHEIGHT §§1–6，RADICALDISC §§2–6，TRIANGLE88 §§2–3，FULLMASS §§2–6，COMMONPAIR §§2–10，COMMONPRIME §§2–8，FARPARITY §§1–2，BRIDGEGRAM §§1–2，TOPTILT §§1–4，SHAREDNORM §§1–5，SHAREDCUT §§1–4，删格依 SHAREDCUT §2 的各处。
Most fragile step: (3788) 的望远镜相消与 (3789) 的局部基，(3816) 的跨共同指标平方，(3820) 的容斥共同平滑，(3838) 使用 Euler 和的余量时不得重复。(3944) 需固定真 C，(3948) 先排除小乘积的非零目标。(4512) 必须逆序分配，(4406) 的比例统一缩放，(4456) 只取一次余量。(5653) 需同一份跨轮边缘，(5657) 只舍去已分配的部分。
Numerical checks done (what, code location, result): code/triangle47.py 的 32770 个有理圆周点及全区间插值，code/descendcost.py 的 768 个整窗，code/descendcheck.py 的 24000 个约数例和 278771 个有序搭档，code/scaledchain.py 的 20 个有理严格比较均通过。code/triangle88.py 的 65538 点证书及 fullmass.py 的两套各 2240 格、四列全质量比较通过。原共同界 .101611277229 的限制列为 10，另用不到 242000·10^-18，见 packetwidth.py、bridgetop.py、commonheight.py、commonpair.py。后者核 6155 颗真阶、12784 有序对、378 组截断。commonprime.py 核 25378 个局部计数，bridgegram.py 核 82944 个表元，farparity.py 核 6155 颗真素数。code/statement.py 复查 (4400) 四列余量均大于 841570·10^-18 及 (5600) 的严格差大于 758414·10^-18，卡片一致。toptilt、sharedzero、sharednorm、sharedcut 核 542342839 个前缀异对的三批收据、6403491 个当前点、每列 535 行、96 例跨轮小面板的 5303001 个点。
What this does NOT show: 尚未证明 GRH 单独推出 (5600)、T 或 (N)。形式反例只排除所列估计的充分性，不能推出真 GRH 的逻辑不蕴涵。
Inputs still missing for the target: (5600) 对任意截点的联合上界，或 (5660) 对剩余份额的上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在 (5659) 上按真实低位方向限制大重数集合的总变差消耗，先估算 10 列。
=== END CARD ===
