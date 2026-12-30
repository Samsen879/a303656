# 把圆分同余与一个混合方向分开

## 1. 需要的单角色显式公式（P-GRH-03 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

固定奇正整数 $m$，$1<t\mid m$。本篇只用其中的**一个**域
$$
    K=\mathbb Q(i,\zeta_m,9^{1/t},25^{1/t})                           \tag{3122}
$$
的 Dedekind zeta 的 GRH，即第二族 $(m,t,t)$。不假设独立的 Hecke 或 Artin GRH。给定 $w=(w_1,w_2)$，$(w_1,w_2,t)=1$，以及任意模 $4m$ 的 Dirichlet 角色 $\chi$，允许非本原、主角色。记
$$
     F=\mathbb Q(\zeta_t),\qquad d=\varphi(t)=2h,\qquad
             B=(30m)^2t,\quad \mathcal B=B\mathcal O_F .
$$
下文 $N$ 作用在理想上表示绝对范数。令 $\mathbf x_p$ 是 $3,5$ 在选定生成元下的两个指数，$R_t$ 是 [ORBITMATCH (3103)](ORBITMATCH.md) 的归一化和。下文没有要求把两个指数取出作数值输入，(3103) 可用模幂计算。

**结论。** 有 §2 构造的非主本原有限射线类角色 $\psi$，导子 $\mathfrak f\mid\mathcal B$。记
$$
 Q=|\operatorname{disc} F|\,N\mathfrak f,\qquad
      \ln Q\le 2d\ln(30mt).
$$
取 $c_\chi(j)$ 为 $-L'/L(s,\psi)$ 的第 $j$ 个 Dirichlet 系数的**实部**。只在素数幂处非零，$|c_\chi(p^a)|\le d\ln p$。对 $p\nmid30m$，
$$
 \begin{split}
 c_\chi(p)&=d\ln p\,\mathbf1_{t\mid p-1}
                    R_t(w\cdot\mathbf x_p)\Re\chi(p),\\
 c_\chi(p^a)&=\Re(\chi(p^a)b_w(p^a)),\qquad
              |b_w(p^a)|\le d\ln p\quad (a\ge1),
 \end{split}                                                       \tag{3123}
$$
$b_w$ 与 $\chi$ 无关。第一式只在 $t\mid p-1$ 时读 $R_t$。存在非负离散测度 $\sigma_\chi$，每个支撑点的质量至少 $1/2$。对任意复值 $g\in C_c^4(\mathbb R)$，$\widehat g(y)=\int g(x)e^{ixy}dx$，
$$
 \begin{split}
     \int\widehat g\,d\sigma_\chi
       &=\frac1{2\pi}\int\widehat g(y)
        \big[\ln Q+d\Re\Psi(1/2+iy)-d\ln(2\pi)\big]\,dy\\
       &\quad-\sum_{j\ge2}\frac{c_\chi(j)}{\sqrt j}
                       (g(\ln j)+g(-\ln j)).
 \end{split}                                                       \tag{3124}
$$
$\Psi=\Gamma'/\Gamma$。无极点项。若 $|\xi|\le T,\ T\ge1$，则
$$
    2\int\frac{d\sigma_\chi(y)}{1+(y+\xi)^2}
        \le 2d\big(12+2\ln(30mt)+\ln(3+T)\big).                     \tag{3125}
$$
左端同时控制不同纵坐标各计一次的相同和。这里的次数 $d$ 只取决于根分母 $t$。大同余模数 $m$ 只在对数里出现。

**文献边界。** 查过 P205、SPLIT、PARITYEDGE、HATSEAL、RAYTRACE 及其文献记录，所需的本原射线类角色函数方程未在外部原文核实。Hecke 的外部结果为 **UNVERIFIED**，不作依据。为避免借用未核实的导子常数或额外零点假设，以下从已给的理想格、互反和 Poisson 求和推出所用版本。

## 2. 先在开带的一部分传递零点

### 2.1 一个固定的射线角色

用 [RAYTRACE (2826)–(2827)](RAYTRACE.md) 在 $K/F$，其中规范圆分模数为 $4m$，两个根分母均为 $t$。群为
$$
       (\mathbb Z/t)^2\times U_0,\qquad
       U_0=\ker((\mathbb Z/4m)^\times\longrightarrow
                                       (\mathbb Z/t)^\times).
$$
令 $e_t(v)=\exp(2\pi i v/t)$。先对仅含平移的角色 $e_t(w\cdot v)$ 用该文 §4，得到 $F$ 上的有限射线类角色 $\psi_w$，在每个好素理想 $\mathfrak p$ 的绝对剩余次数为 1 或 2 时，取值等于该角色的 Frobenius 值。这里好表示底下有理素数不除 $30m$。说明一下模数为何可取 $\mathcal B$。

* 将平移角色分成阶为奇素数幂的部分。每个相应循环子扩张在 $F$ 上的次数整除 $t$。绝对判别式的素因子均整除 $30m$，因为单位根和两个根的多项式在其它素数处判别式为单位，积基给同一结论。也可直接用 SUBFIELD §1.2 的未分歧证明。
* [RAYTRACE §2、(2824)](RAYTRACE.md) 对每个这样的循环扩张只要求有理模数在 $\ell\mid30m$ 处的指数至少 $2+v_\ell(\text{相对次数})$。$B$ 满足之。该证明所加辅助素数已按其 §2.3 拉回，不在 $B$ 中另列。因此各部分可统一相乘。只在这些循环部分使用 (2824)，不把其次数条件套在 $[K:F]$ 上。
* 再乘 $\chi(N\,\cdot\,)$。因为 $4m\mid B$，这个因子也是模 $\mathcal B$ 的射线角色；范数作用于分式理想时在模 $4m$ 的单位群中取比。对主元与 1 在这些位置模 $\mathcal B$ 同余者，范数由乘法行列式给出同余。$F$ 全虚，无无限位符号。得到 $\psi_w\cdot(\chi\circ N)$，其对应相对角色为
$$
                     (v,r)\longmapsto e_t(w\cdot v)\chi(r).
$$

对该射线角色，先在素于 $\mathcal B$ 的主理想上观察它给出的 $(\mathcal O_F/\mathcal B)^\times$ 的乘法角色。由 CRT，在每个素理想幂上取可通过的最小指数（可为 0），得到 $\mathfrak f\mid\mathcal B$。于是原角色唯一地来自模 $\mathfrak f$ 的射线角色 $\psi$。确实在理想群中，对于素于 $\mathfrak f$ 的任意分式理想，乘一个在 $\mathfrak f$ 处同余于 1 的主元使其素于 $\mathcal B$ 即可，这由有限处逼近或清分母后 CRT 实现。两个选择的商在 $\mathfrak f$ 处同余于 1 且在 $\mathcal B$ 处为单位，其主理想的角色值为 1。这个构造给延拓、唯一性和本原性。圆分幂基及 Hadamard 行列式估计给 $|\operatorname{disc} F|\le d^d\le t^d$，$N\mathfrak f\le B^d$，故有 §1 的 $Q$ 界。

### 2.2 只需一次、二次素理想上的互反律

先在 $(\mathbb Z/t)^2\times U_0$ 上对**每个**角色 $\alpha$ 作相同构造，未必有本篇固定的 $w$。平移部分的阶仍整除 $t$，$U_0$ 上角色总可延拓到模 $4m$（逐个扩张一生成元，给其最小进入原子群的正幂所取值开根）。取 [RAYTRACE §4](RAYTRACE.md) 的 $Z_\alpha$，只删去 $30m$ 的素因子。由 §2.1，
$$
 \frac{Z_\alpha(s)}{L(s,\psi_\alpha)}
       \quad\text{在 }\Re s>1/3\text{ 全纯无零，}                    \tag{3126}
$$
这里的比指从 $\Re s>1$ 延拓。删掉的有限个 Euler 因子及倒数在此无零无极点。其余处之商的对数级数在 $\Re s=\sigma>1/3$ 的绝对和至多 $2d\sum_{j\ge2}j^{-3\sigma}/(1-2^{-3\sigma})$，因为一次和二次素理想的项已经吻合。特别没有把未证的高次互反律用于 (3126)。

按 Euler 因子相乘，有 $\prod_\alpha Z_\alpha=\zeta_K^{(30m)}$，上标表示删除所列有理素数，每个剩余次数对应的单位根商按相同重数遍历。§3 证明本原非主 $L(s,\psi_\alpha)$ 全纯，主角色为 $\zeta_F$，在 1 有一阶极点。还要保证没有第二个 $\alpha$ 给主角色。若 $\psi_\alpha$ 主，则所有好的一次素理想在其核的固定域 $J/F$ 上都完全分裂。由 [RAYTRACE §2.1](RAYTRACE.md) 的 Euler 乘积论证，$\sigma\downarrow1$ 时
$$
 \lim\frac{\sum_{\mathfrak p\ \mathrm{split\ in}\ J}
                       (N\mathfrak p)^{-\sigma}}{\ln(1/(\sigma-1))}
                           =1/[J:F] .
$$
删点或者删去绝对次数大于 1 的素理想不变。同式对 $F/F$ 为 1，故 $J=F$，$\alpha$ 平凡。反之可对平凡角色取主角色。因此 §1 指定的 $w$ 非零时 $\psi$ 必非主。

由乘积在 $1$ 的一阶极点，全部非主项在 1 都非零。在 $1+iy,\ y\ne0$，$\zeta_K$ 无零，见 [SPLIT §3.1](SPLIT.md) 的三角恒等式，故各项也无零。在 $1/3<\Re s<1$，所有 $L(s,\psi_\alpha)$ 的零点均为 $\zeta_K$ 的零点。此处仅用 **(3122) 的 GRH**，给出实部 $1/2$。§3 的函数方程再覆盖其余半带。推导不需要对 $F$、$J$ 另加 GRH。

### 2.3 好素数的一次项

按本原角色的 Euler 乘积，有 $|c_\chi(p^a)|\le d\ln p$，因为分解到 $p$ 上的绝对剩余次数之和至多 $d$。对 $p\nmid30m$，将每项 $\chi((N\mathfrak p)^j)=\chi(p^a)$ 提出，就有 (3123) 第二式，余下只用 $\psi_w(\mathfrak p)^j$。一次项须 $p\equiv1\bmod t$。此时 $F$ 中有 $d$ 个素理想，对应把 $\zeta_t$ 依次约化到所有本原 $t$ 次单位根，亦即一个选定的生成元的 $(p-1)/t$ 次幂再取模 $t$ 的各单位次幂。相对 Frobenius 在 $9^{1/t},25^{1/t}$ 上的乘子约化为 $9^{(p-1)/t},25^{(p-1)/t}$。因而平移向量遍历 $2r\mathbf x_p$，$r\in(\mathbb Z/t)^\times$，计重。其角色和为 $dR_t(w\cdot\mathbf x_p)$，因为 2 可逆。取实部得 (3123)。

## 3. 从本原角色的有限 Fourier 和到函数方程

这节不使用 GRH。只需全虚 $F$，次数 $d=2h$。理想乘法、迹对偶、格和单位基本域沿用 [P205 §§1.1–1.3](../n-tail-20261213/SPLITTING.md) 和 RAYTRACE §2.1。设 $\psi$ 为非主本原有限射线类角色，$\mathfrak f$ 可为单位理想。只计与 $\mathfrak f$ 互素的非零整理想，
$$
   L(s,\psi)=\sum_{\mathfrak a}\psi(\mathfrak a)(N\mathfrak a)^{-s},
  \qquad
   \Lambda_\psi(s)=Q^{s/2}\big((2\pi)^{-s}\Gamma(s)\big)^h L(s,\psi).
$$
将证其延拓全纯且
$$
       \Lambda_\psi(s)=\epsilon_\psi\Lambda_{\bar\psi}(1-s),
               \qquad |\epsilon_\psi|=1 .                           \tag{3127}
$$

### 3.1 有限变换的相位不能随理想类改变

写 $\mathfrak d^{-1}=\{y:\operatorname{Tr}_{F/\mathbb Q}(y\mathcal O_F)\subset\mathbb Z\}$，由迹矩阵行列式 $N\mathfrak d=|\operatorname{disc} F|$。在每个普通理想类选任一分式理想 $\mathfrak c$，记
$$
  \mathfrak c'=\mathfrak d^{-1}\mathfrak f^{-1}\mathfrak c^{-1},
  \qquad V_\mathfrak c=\sqrt Q\,N\mathfrak c,\qquad
                   V_\mathfrak c V_{\mathfrak c'}=1 .
$$
对 $x\in\mathfrak c\setminus\{0\}$ 定义 $W_{\psi,\mathfrak c}(x)$ 为 $\psi((x)\mathfrak c^{-1})$，若该理想不素于 $\mathfrak f$ 则取 0。$x=0$ 时对 $\mathfrak f\ne\mathcal O_F$ 取 0，对 $\mathfrak f=\mathcal O_F$ 取 $\psi(\mathfrak c^{-1})$。这是 $\mathfrak c/\mathfrak f\mathfrak c$ 上的函数。事实上可用 CRT 取 $x_0\in\mathfrak c$，在各 $\mathfrak p\mid\mathfrak f$ 处赋值恰为 $v_\mathfrak p(\mathfrak c)$（先清分母并避免各 $\mathfrak p\mathfrak c$）。该商经 $b\mapsto b x_0$ 同构于 $\mathcal O_F/\mathfrak f$。非单位处权零；单位处权为 $W_{\psi,\mathfrak c}(x_0)\chi_0(b)$，$\chi_0$ 是 $\psi$ 在主理想上的有限乘法角色，因原元素除以 $b x_0$ 在 $\mathfrak f$ 处与 1 同余。这也解释周期性。

令 $e(r)=\exp(2\pi i r)$。对于 $y\in\mathfrak c'$，
$$
     \frac{1}{\sqrt{N\mathfrak f}}
       \sum_{x\bmod\mathfrak f\mathfrak c}
        W_{\psi,\mathfrak c}(x)e(\operatorname{Tr}(xy))
                    =\epsilon_\psi W_{\bar\psi,\mathfrak c'}(y) .    \tag{3128}
$$
左边在 $\mathfrak c/\mathfrak f\mathfrak c$ 上取和。若 $\mathfrak f=\mathcal O_F$，取 $\epsilon_\psi=\psi(\mathfrak d)$ 即得。否则对 $\mathfrak c'$ 类似地取 $y_0$，令 $z=x_0y_0$，将 $y$ 写为 $a y_0$ 的陪集。若 $a$ 在某 $\mathfrak p\mid\mathfrak f$ 处为非单位，则由本原性存在单位 $r\bmod\mathfrak f$，$r\equiv1\bmod\mathfrak f\mathfrak p^{-1}$，$\chi_0(r)\ne1$。否则可降低此处导子指数一位。将左边的 $b$ 换成 $rb$，因 $a(r-1)\in\mathfrak f$，指数不变，故和为零。若 $a$ 是单位，换元给出 $\bar\chi_0(a)$ 倍的初始和。因此相位为
$$
     \epsilon_\psi=\psi((z)\mathfrak d\mathfrak f)
         \frac{\sum_{b\in(\mathcal O_F/\mathfrak f)^\times}
                      \chi_0(b)e(\operatorname{Tr}(bz))}
                   {\sqrt{N\mathfrak f}} .
$$
$z$ 生成 $\mathfrak d^{-1}\mathfrak f^{-1}/\mathfrak d^{-1}$。另一个生成元是 $u z$ 的陪集，$u$ 为模 $\mathfrak f$ 的单位。第一因子乘 $\chi_0(u)$，和式乘其逆，故与代表、理想类均无关。两有限群上的迹配对非退化，因为使 $\operatorname{Tr}(y\mathfrak c)\subset\mathbb Z$ 恰须 $y\in\mathfrak d^{-1}\mathfrak c^{-1}$，这由理想可逆性即得。展开模方并先对 $y$ 求和，非对角因非平凡字符和零而消去，归一化变换保持平方和。两边权函数都恰在单位个数那么多的点上有模 1，因此 $|\epsilon_\psi|=1$。

### 3.2 格上的积分

每对复嵌入取一个，写 $\iota(x)=(\sqrt2\,\sigma_j(x))_{j=1}^h$，用实欧氏度量。实内积 $\langle\iota(x),\overline{\iota(y)}\rangle=\operatorname{Tr}(xy)$，格 $\iota(\mathfrak c)$ 的余体积为 $\sqrt{|\operatorname{disc} F|}N\mathfrak c$。对 $\sum\eta_j=0$，$g_\eta$ 将第 $j$ 个复坐标乘 $e^{\eta_j}$。置
$$
  \Theta_{\psi,\mathfrak c}(t',\eta)=
       \sum_{x\in\mathfrak c}W_{\psi,\mathfrak c}(x)
      \exp\!\left(-\pi t'\|g_\eta V_\mathfrak c^{-1/d}\iota(x)\|^2\right).
$$
按 $\mathfrak f\mathfrak c$ 陪集作高斯 Poisson 求和（[KUMMER (Z9)](../n-tail-20261213/KUMMER.md)），再用 (3128)，得到
$$
  \Theta_{\psi,\mathfrak c}(t',\eta)
      =\epsilon_\psi (t')^{-h}\Theta_{\bar\psi,\mathfrak c'}(1/t',-\eta).
                                                                         \tag{3129}
$$
核对缩放：子格的余体积恰为 $\sqrt{N\mathfrak f}$；其对偶是 $g_{-\eta}V_\mathfrak c^{1/d}\overline{\iota(\mathfrak c')}$，复共轭不影响各坐标模长。平移 Fourier 指数用正号，即在陪集的代表上代入格的 Fourier 级数。

取 P205 的单位对数子格基本域 $\mathcal F$，子群在全单位群的指数 $w_0$，按前 $h-1$ 个 $\eta$ 坐标积分。$\mathfrak c$ 换成任一主元倍数，权在相应元素上不变，归一化的模长只使 $\eta$ 平移一个和为 0 的向量。因单位作用后权不变，基本域积分只依赖于普通理想类。$\mathfrak f$ 为单位理想时，常数项在普通类上求和为零，因 $\psi$ 非主。其余情形每项本来就是零。

把各类之和对 $\eta\in\mathcal F$ 积分，再对 $0<t'<\infty$ 以 $(t')^{hs}dt'/t'$ 积分。$\Re s>1$ 时先逐类减去各自的常数项，用 P205 §1.3 的相同平铺。具体令 $t_j=2t' V_\mathfrak c^{-2/d}e^{2\eta_j}|\sigma_j(x)|^2$，乘积为 $2^h(t')^h |N_{F/\mathbb Q}x|/V_\mathfrak c$，对数变量的 Jacobian 为 $h2^{h-1}$。每个非零 $x$ 模单位对应逆类中一个整理想 $(x)\mathfrak c^{-1}$。由绝对收敛，积分为
$$
                     \frac{w_0}{h2^{h-1}}\,\Lambda_\psi(s).
$$
因 $\mathfrak c\mapsto\mathfrak c'$ 置换理想类，(3129) 将小端变成大端，给出整函数延拓和 (3127)。具体取和后记 $t'\ge1$ 的积分为 $J_\psi(s)$，全积分即 $J_\psi(s)+\epsilon_\psi J_{\bar\psi}(1-s)$。两次变换给 $\epsilon_\psi\epsilon_{\bar\psi}=1$，也可由 (3128) 作两次，$-1$ 为全局单位，故 $W(-x)=W(x)$。

为固定逐对展开所需的增长，设
$$
  r_\mathfrak c=\sqrt{2h}\, Q^{-1/(2d)}
       e^{-\max_{\eta\in\overline{\mathcal F}}\max_j|\eta_j|},\qquad
  b_\mathfrak c=\pi r_\mathfrak c^2/2,\qquad
  A_\mathfrak c=\sum_{j\ge1}(2j+3)^d e^{-b_\mathfrak c j^2}.
$$
每个非零归一化格点长度至少 $r_\mathfrak c$，由 $|N x|\ge N\mathfrak c$ 和算几均值即得。以不交小球计数，去掉常数后在 $t'\ge1$ 上模长不超过 $A_\mathfrak c e^{-b_\mathfrak c t'}$。因此 $|s-1/2|\le R$，$a=\lceil h(R+2)\rceil$ 时，$|\Lambda_\psi(s)|$ 至多
$$
       \frac{2h2^{h-1}|\mathcal F|}{w_0}
                    \sum_\mathfrak c A_\mathfrak c\, a!\, b_\mathfrak c^{-a-1}.
$$
求和取同一套固定代表；$h=1$ 时 $|\mathcal F|=1$。以上常数只用于验证对数最大模除以 $R^2$ 趋零，不进入 (3125)。

### 3.3 显式公式

回到 §2 的 $\psi$。对 $\Lambda_\psi\Lambda_{\bar\psi}$，(3127) 给关于 $1/2$ 的偶性；乘积的零点在开带内且都在临界线上，由 §2.2、Euler 乘积、函数方程及 Gamma 无零性。令 $\sigma_\chi$ 在纵坐标上放乘积零点重数的**一半**。按 [SPLIT §3.1 (6)](SPLIT.md) 的圆盘反射证明，乘积对数导数的一半按 $\rho,1-\rho$ 配对为
$$
     \int^{\rm sym}\frac{d\sigma_\chi(y)}{s-1/2-iy}.
$$
该证明只需偶性、右方取值非零及上段增长界。具体单位半径成倍增加时，盘内零点个数由较大盘的对数最大模及一个非零中心值控制，代入上式增长界后 $\sum_y\ln(3+|y|)/(1+y^2)$ 计重收敛，反射项和余项由除以 $R^2$ 的界消去。中心零点照实计数。按 [TRACEFIT §1.1 (355)](TRACEFIT.md) 的同一 Fourier 反演，两侧的 Euler 项相加取均值得到 $c_\chi$；因为对的是**乘积**，它的负对数导数的 Dirichlet 系数为 $2c_\chi(j)$。次数和 $\ln Q$ 取一份，没有 $\zeta$ 的两个极点，得到 (3124)。在 $s=3/2-i\xi$ 取实部，如 [NEARSPLIT §2.1](NEARSPLIT.md) 用 Euler 项 $5d$ 及 Gamma 上界 $5+\ln(3+T)$ 得到 (3125)。至此有关零点位置的调用均由 (3122) 传递。

## 4. 有限复核

    python3 -I -B -S code/raygauss.py | cmp - code/receipts/raygauss.txt

两次一致。以 $\mathbb Z[\zeta_3]$ 的整数坐标计算 (3128)。$\operatorname{Tr}((a+b\zeta_3)/(1+2\zeta_3))=b$，故对主模数 $(r)$，可直接取加性相位 $b/r$。取 $r=5,7,11,13,25,121$，在惰性素数处用对六个单位平凡的乘法角色，在分裂素数处用范数角色，在惰性素数 $\ell$ 的平方处用 $x^{\ell^2-1}$ 减 1 后除以 $\ell$ 的第二坐标作相位。计算中使用所有非单位与 141 个单位乘子，检查归一化相位不随生成元改变、非单位处为零以及未归一化和的模方为 $r^2$。另对 $t=3,5,7,9,15,21,25$ 和 $5<p\le550,\ t\mid p-1$，把模 5 的四阶角色提升到 $4[t,5]$，用混合底数的真阶确定各单位倍数的和。核 1272 个取共轭后相加的值，其中 1020 个混合。所有根单位等式均用整系数循环多项式并模相应的圆分多项式核对。脚本未假设也未检测实际 Hecke 零点。
