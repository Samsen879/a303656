# 能同时读两个阶的有效分裂估计

本篇只为判定 GRH 对尾部算术输入的作用。需要的误差要同时允许指数、附加同余模数与阶的两个方向变化。下面从定义推导实际使用的分裂计数版本，不把未核实的显式 Chebotarev 界当作输入。

## 1. 域的规模、对称性与增长（P-NTAIL-205 · PROVED）

取 $m\ge3$ 奇数，$a,b$ 为 $m$ 的正因子。令
$$
 K=\mathbb Q(\zeta_m,9^{1/a},25^{1/b})
   =\mathbb Q(\zeta_m,3^{1/a},5^{1/b}),\qquad
 d=ab\varphi(m)=2h .
$$
取正实根与 $\zeta_m=e^{2\pi i/m}$。本节 $h$ 不是模素数的阶。等号因 $a,b$ 为奇数。由 [ZEROSETS.md (Z2)](ZEROSETS.md)，$[K:\mathbb Q]=d$，因 $(U/a,0),(0,U/b)$ 在 $(\mathbb Z/U)^2$ 生成的子群大小为 $ab$，$U=[a,b]$。域的嵌入全非实。令 $\mathcal O$ 为整数环，$\Delta$ 为其判别式绝对值，$\zeta_K$ 为 Dedekind zeta 函数。则
$$
  1\le\Delta\le(225d)^d,\qquad
  \mathcal Z(s)=\left(\frac{\sqrt\Delta}{(2\pi)^h}\right)^s
         \Gamma(s)^h\zeta_K(s)=\mathcal Z(1-s).                  \tag{F1}
$$
$\mathcal Z$ 除 0、1 各一阶极点以外全纯，$\zeta_K$ 只有 1 处一阶极点。显式增长界为
$$
   |(s-1)\zeta_K(s)|\le (1000d)^{3d}|s+3|^{2d+2}
                             \qquad(-1\le\Re s\le2).              \tag{F2}
$$
特别是取对数并除以 $d$ 后对次数的损失仅为对数级。只在 1 附近给出 $d^{15}$ 的粗对数上界不足以支持后续的模数范围。

### 1.1 格和理想

由次数，$\zeta_m^i3^{j/a}5^{k/b}$ 在 $0\le i<\varphi(m),0\le j<a,0\le k<b$ 构成一个整环的格基。迹配对无退化且 $\mathcal O$ 夹在此格和迹对偶之间，见 [ZEROSETS §1](ZEROSETS.md) 的有限生成论证。因而 $\mathcal O$ 也是秩 $d$ 整数格。上列单项式的每个复嵌入绝对值至多 15，嵌入矩阵行列式的平方绝对值即此整环的判别式绝对值。以行的长度乘积上界，得 $(225d)^d$；改用 $\mathcal O$ 须再除以格指数的平方。这里迹是各嵌入值的和，也可把单项式同时求值于全部嵌入，所得矩阵为三个可逆 Vandermonde 矩阵的张量积，从而同时对角化乘法。范数同理为嵌入乘积。

列明以下用到的理想事实的证明。所有非零整理想 $I$ 含某个非零主理想，故指数 $NI$ 有限，因为乘法行列式非零。非零素理想为极大理想，因商为有限整环。每个非零真理想都含一个非零素理想的有限乘积：若它不是素理想，则可找到两个严格较大的理想，其乘积被包含在它内，对指数归纳。对非零素理想 $P$ 取 $0\ne c\in P$，令包含于 $(c)$ 的素理想乘积的项数最少。其中某项必须为 $P$，去掉后有元素 $b$ 不在 $(c)$，而 $bP\subset(c)$。故
$$
       P^{-1}=\{x\in K:xP\subset\mathcal O\}
$$
严格大于 $\mathcal O$，含 $b/c$。乘积 $PP^{-1}$ 含 $P$，不能等于 $P$，否则 $b/c$ 保持 $P$ 的满秩格，按其整数矩阵的特征多项式即为代数整数，矛盾。故 $PP^{-1}=\mathcal O$。若 $I\subset P$，同理 $P^{-1}I$ 是严格大于 $I$ 的整理想。重复此步并乘回，得到每个非零整理想的素理想分解。唯一性由素性、极大性与可消去性得到。清分母也给非零分式理想的可逆性。

由 $I I^{-1}=\mathcal O$，可取 $x\in I,y\in I^{-1}$ 使 $xy\notin P$，再把 $y$ 乘一个整数环中的元素使 $xy\equiv1\bmod P$。于是 $z\mapsto yz\bmod P$ 与 $t\mapsto tx\bmod PI$ 是 $I/PI$ 与 $\mathcal O/P$ 的互逆同构。故 $N(PI)=NP\cdot NI$，得到乘法性。对分式理想取相应的正有理数范数。主理想范数是元素域范数的绝对值。每个非零 $P$ 位于一个有理素数 $p$ 上，$NP=p^f$，且给定 $p$ 的不同 $P$ 的 $f$ 之和至多 $d$，由 CRT 即得。故 $\Re s>1$ 时
$$
  \zeta_K(s)=\sum_{I\subseteq\mathcal O,\ I\ne0}(NI)^{-s}
           =\prod_P(1-(NP)^{-s})^{-1},\qquad
    -\frac{\zeta_K'}{\zeta_K}(s)=\sum_{n\ge1} c(n)n^{-s},
             \quad 0\le c(n)\le d\Lambda(n).                     \tag{F3}
$$
乘积、级数均绝对收敛，$\Lambda(p^j)=\log p$，其它项为零。特别 $p\nmid30m$ 时，(Z1) 给出
$$
  c(p)=d\log p\quad\text{若 }m\mid p-1,\quad
                    a\mid(p-1)/h_p,\quad b\mid(p-1)/g_p,         \tag{F4}
$$
否则 $c(p)=0$。在奇指数处以 $(p-1)/2$ 代替 $p-1$ 不改变这两个整除。

### 1.2 归一化的对偶格不会付出类数或单位基的代价

取每对共轭嵌入中的一个，把 $K$ 嵌入 $\mathbb C^h=\mathbb R^d$，记为 $\sigma$，度量取通常 Euclidean 度量。任一非零分式理想 $\mathfrak c$ 的像是格，基本体积
$$
         V_\mathfrak c=2^{-h}\sqrt\Delta\,N\mathfrak c .
$$
先对整数环用嵌入矩阵，换成实部虚部的每对行给 $1/2$，再按指数和分母伸缩。令
$$
 \mathfrak c'=\{y:\operatorname{Tr}(y\mathfrak c)\subset\mathbb Z\}
       =\mathcal O^\vee\mathfrak c^{-1},\qquad
 \mathscr L_\mathfrak c=V_\mathfrak c^{-1/d}\sigma\mathfrak c .
$$
等式来自 $y\mathfrak c\subset\mathcal O^\vee$ 和理想可逆性。迹对偶是分式理想，由迹配对的有理矩阵求逆及对整数环乘法封闭性可知。未归一化格的 Euclidean 对偶是 $2\overline{\sigma\mathfrak c'}$，因 $\operatorname{Tr}(xy)=2\Re\sum\sigma_i x\sigma_i y$。上述等式不仅是包含：任一对偶向量给出了 $K$ 上有理值的有理线性泛函，迹配对非退化保证它由唯一一个 $y\in K$ 表示。比较互逆体积得 $V_\mathfrak c V_{\mathfrak c'}=2^{-d}$，因此
$$
                   \mathscr L_\mathfrak c^*
                               =\overline{\mathscr L_{\mathfrak c'}} .       \tag{F5}
$$
$\mathfrak c\mapsto\mathfrak c'$ 在理想类上是置换。

这里暂时只需理想类有限、单位对数格有有界基本域。给出存在性细节以说明后面显式常数不需用它们的数值。对任一整理想 $\mathfrak a$，取每个实坐标在 $[0,2V_{\mathfrak a}^{1/d}]$ 的盒子，其体积严格大于格的基本体积。把盒子切到格的基本域后必有两点重合，取差得 $0\ne x\in\mathfrak a$，$|N x|\le 3^d V_{\mathfrak a}$。故 $(x)\mathfrak a^{-1}$ 为范数至多 $3^d V_{\mathcal O}$ 的整理想。有限指数上界内只有有限多个子格，因为指数为 $n$ 的格含 $n\mathcal O$。每个理想类的逆类均有这种代表，得有限性。

令 $y\in\mathbb R^h,\sum y_i=0$。同理先在第 $i$ 个复坐标作 $e^{-y_i}$ 伸缩，不变总体积。得 $0\ne x\in\mathcal O$，$\log|\sigma_i x|\le y_i+C$，$C=1+\max(0,\log(3V_{\mathcal O}^{1/d}))$。下界为 $y_i-(h-1)C$，用 $|N x|\ge1$。所得主理想仅有有限多个，取其数目的上界 $D_0$。若 $h>1$，对每个 $l<h$ 分别用
$y=t\,10h^2 C(e_l-e_h)$，$t=0,\ldots,D_0$。两个相同主理想的生成元相除得单位。各取一个，在前 $h-1$ 个对数坐标上得到严格对角占优矩阵，故线性无关（看核向量的最大坐标）。令它们生成 $\Gamma_0$，对数平行体 $\mathcal F$ 以零为中心，忽略边界。将任一单位的对数移入平行体，所得单位各嵌入有界，格的离散性给出 $w_0=[\mathcal O^\times:\Gamma_0]<\infty$。$\Gamma_0$ 无非平凡对数核。$h=1$ 时取平凡群、体积 1，单位有限的理由相同。

### 1.3 对偶、极点与纵向增长

令 $g_\eta$ 给第 $i$ 个坐标乘 $e^{\eta_i}$，$\eta\in\mathcal F$。按前 $h-1$ 个坐标取体积。取每个理想类的任一分式理想代表 $\mathfrak c$，
$$
 \Theta_\mathfrak c(t,\eta)
     =\sum_{v\in\mathscr L_\mathfrak c}\exp(-\pi t\|g_\eta v\|^2),\qquad
 I_\mathfrak c(s)=\int_{\mathcal F}\!\int_0^\infty
        t^{hs}(\Theta_\mathfrak c(t,\eta)-1)\frac{dt}{t}\,d\eta .
$$
在 $\Re s>1$，按 $x\in\mathfrak c\setminus\{0\}$ 模单位轨道分组，将每一个 $\Gamma_0$ 轨道的积分平铺至整个 $\sum\eta_i=0$ 超平面。令
$t_i=t V_\mathfrak c^{-2/d}e^{2\eta_i}|\sigma_i x|^2$。于是
$\prod t_i=t^h|Nx|/V_\mathfrak c$，以对数变量计的 Jacobian 绝对值是 $h2^{h-1}$（矩阵第一列全为 1，其余为 $2(e_i-e_h)$）。所以
$$
 I_\mathfrak c(s)
  =\frac{w_0}{h2^{h-1}}
          (\pi^{-s}\Gamma(s))^h
            V_\mathfrak c^s\sum_{x\bmod\mathcal O^\times}|Nx|^{-s}.
$$
每个这样的 $x$ 对应唯一整理想 $(x)\mathfrak c^{-1}$，正好取遍对应逆类，按 (F3) 可先用绝对值作积分。故总和为 $w_0\mathcal Z(s)/(h2^{h-1})$，单类积分只依赖于类。

由 [KUMMER.md §1.3 (Z9)](KUMMER.md) 已证 Gaussian Fourier 等式，因协体积为 1 且有 (F5)，
$$
        \Theta_\mathfrak c(t,\eta)
                   =t^{-h}\Theta_{\mathfrak c'}(1/t,-\eta).
$$
这里允许 $\mathfrak c'$ 不是给定的代表本身。记 $J_{\mathfrak c}(s)$ 为上述积分的 $t\ge1$ 部分。它也只依赖于类，因为对 $\mathfrak c$ 换一个标量倍，归一化后的坐标模长只作一个对数超平面内的固定平移，$\Theta$ 按 $\Gamma_0$ 的对数格周期，积分不变。则
$$
         I_\mathfrak c(s)=J_\mathfrak c(s)+J_{\mathfrak c'}(1-s)
             +\frac{|\mathcal F|}h\left(\frac1{s-1}-\frac1s\right).
$$
事实上把 $t<1$ 部分的 $\Theta-1$ 写成
$t^{-h}(\Theta_{\mathfrak c'}-1)+(t^{-h}-1)$，再换 $t\mapsto1/t,\eta\mapsto-\eta$ 即得。对每个固定格和有界 $\mathcal F$，在 $t\ge1$ 时 $\Theta-1$ 一致指数下降：$g_\eta$ 的最小奇异值有正下界，格的非零长度有正下界，半径 $R$ 内的点数按不交小球至多为常数乘 $(1+R)^d$。所以 $J$ 全纯且在任意固定闭竖带内有界。求和得 (F1)，两个极点的留数非零。

为在带内使用最大模，补证 Gamma 因子所需的性质。对 $\Re s>0$，$\Gamma(s)=\int_0^\infty u^{s-1}e^{-u}\,du$。在 $0\le u\le n$ 换成 $(1-u/n)^n$，外面置零，由 $0\le(1-u/n)^n\le e^{-u}$ 可取极限。反复分部积分得
$$
       \frac1{\Gamma(s)}
             =s\lim_{n\to\infty} n^{-s}\prod_{j=1}^n(1+s/j) .
$$
确切地，近似积分的倒数是右边有限式。用
$\sum_{j\le n}1/j-\log n$ 收敛（单调且有界）及 $j>2|s|$ 时 $\log(1+s/j)-s/j$ 的级数尾绝对值至多 $2|s|^2/j^2$，得乘积在紧集一致收敛且除 $0,-1,-2,\dots$ 处各一个零点外无零点。这也说明所取倒数有效。$\Gamma(s+1)=s\Gamma(s)$ 由分部积分成立并延拓，$\Gamma(\bar s)=\overline{\Gamma(s)}$。对 $|\Re s|\le 4$，有
$$
          \log^+ |1/\Gamma(s)|\le C_1(1+|\Im s|).
$$
这里只需存在常数；给定可取 $C_1=300$。对 $|s|\ge1$，前 $\lfloor2|s|\rfloor=k$ 项的 $\log(1+|s|/j)$ 和至多 $k\log(3|s|)-\log(k!)\le k(1+\log 3)$，扣除线性项的成本至多 $4(1+\log k)$。尾和至多 $2|s|^2/k$，其余成本至多 $4+\log^+|s|$。$|s|<1$ 时单列前两项即可。故反解 (F1)，$\zeta_K$ 仅有 $s=1$ 的极点，且竖带内去极点后增长至多为 $K$ 相关的常数乘指数函数 $e^{C_K(1+|\Im s|)}$。这些依域而定的常数不进入 (F2)。

### 1.4 去掉依赖未知常数的增长

在 $\Re s=2$，(F3) 给 $|\zeta_K(s)|\le\zeta(2)^d\le 2^d$。在 $s=-1+it$，由 (F1)，
$$
        |\zeta_K(s)|\le (225d)^{3d/2}2^d(1+|t|)^{3h} .
$$
这里 $|\Gamma(1-s)/\Gamma(s)|=|(-1+it)(it)(1+it)|$，$t=0$ 由连续性。因而
$$
                F(s)=(s-1)\zeta_K(s)/(s+3)^{2d+2}
$$
在两条边界上均不超过 $(1000d)^{3d}$，用
$|s+3|\ge\max(2,|t|)$，$|s-1|\le 2|s+3|$。对任意 $\epsilon>0$，$F(s)e^{\epsilon s^2}$ 在带内随 $|t|\to\infty$ 一致趋于零，由上一小节增长界。对每个固定 $s$ 取足够高的矩形用最大模得其绝对值至多 $(1000d)^{3d}e^{4\epsilon}$。先让高度趋于无穷，再令 $\epsilon\downarrow0$，得 (F2)，没有把任何未知起点或域的单位高度用作估计参数。

**检验。** `python3 -I -B -S code/splitting.py`。对 $3\le m\le31$ 的奇数、$d\le90$ 共 38 个单项式基用整数消元计算迹行列式，核对张量积行列式和 (F1) 的上界。对 $p\le1200$ 的惰性素数用 fibrekit 取两阶，28970 组验证 (Z1)，其中 $p=1\bmod m$ 的 1778 组直接数两组根。另核 30 个 Jacobian、标准化 Eisenstein 整数格在 10 个 $t$ 的 Gaussian 对偶及 (F2) 的边界因子。有限近似只用于自检。

## 2. 整除条件可以叠加任意额外同余（P-NTAIL-206 · CONDITIONAL）

**唯一附加假设 $\mathrm{GRH}_{9,25}$ 逐字如下**，与 [INPUTS.md §2](INPUTS.md) 相同。对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，令 $\zeta_m=e^{2\pi i/m}$，取正实根 $9^{1/u},25^{1/v}$。对两个数域
$$
 \mathbb Q(\zeta_m,9^{1/u},25^{1/v}),\qquad
 \mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})
$$
的 Dedekind zeta 函数，所有实部严格介于 0 与 1 的零点的实部均等于 $1/2$。

下面只需要第一族中 $m$ 奇的部分。设 $X$ 为正实数，$V=\log X\ge10^5$。在 $X<p\le2X$ 的惰性素数上记
$$
     M=(p-1)/2,\quad A=M/h_p,\quad B=M/g_p,\quad J=\min(A,B)=M/H_p .
$$
$A,B$ 在本篇是**半指数**，区别于 [INPUTS.md](INPUTS.md) 的全指数，以及 (9) 的总费用 $B_V$。对任意奇 $3\le m\le X$，$a,b\mid m$，有
$$
 \boxed{\quad
 \sum_{\substack{X<p\le2X,\ p\equiv3\bmod4\\
                  m\mid M,\ a\mid A,\ b\mid B}}\log p
      \le \frac{4X}{ab\varphi(m)}+10^6\sqrt X\, V^3 .
 \quad}                                                        \tag{F6}
$$
$m$ 可为 $[a,b]$ 的任何奇倍数。这一点用于为同轮交叉项中的小因子和 inflation 计费。此处为上界，容许保留分裂型 $p\equiv1\bmod4$，没有尝试把主项常数缩半。

**无零盘。** 记 $G(s)=(s-1)\zeta_K(s)$。在 $\Re s>1$ 用 (F3)，在 $\Re s=1$ 用 Euler 对数中的 $3+4\cos v+\cos(2v)\ge0$。具体若 $t\ne0$，$\sigma>1$ 时
$$
       \zeta_K(\sigma)^3|\zeta_K(\sigma+it)|^4
                         |\zeta_K(\sigma+2it)|\ge1 .
$$
令 $\sigma\downarrow1$，若中间有 1 阶或更高的零点，乘积将趋零。$G(1)\ne0$ 已证。由假设，在以 $s_0=2+it$ 为中心、半径 $3/2$ 的**开**圆盘 $G$ 无零点。盘中有
$$
 \log |G(s)|\le 20d\,L(t),\qquad
 \log |G(s_0)|\ge-d,\qquad
 L(t)=\log(1000d(10+|t|)).
$$
用 (F2) 及右半盘的 (F3)，中心下界由 $|\zeta_K(s_0)|\ge\zeta(2)^{-d}$。对盘内全纯对数 $\log G$ 用半径 $R<3/2$ 的圆。$20d L(t)-\Re\log G$ 非负，任何 Fourier 系数的绝对值不超过均值。故第 $k\ge1$ 个 Taylor 系数绝对值不超过 $42dL(t)R^{-k}$。让 $R$ 趋于 $3/2$，求导并对几何级数求和得
$$
          |G'(s)/G(s)|\le200d V^2 L(t)
                \quad(s=\sigma+it,\ 1/2+1/V\le\sigma\le2).       \tag{F7}
$$
这里半径差至少 $1/V$，$42\cdot1.5<200$。临界线上即使有重零点也没有使用到边界处的对数。

**正权。** 用 [SMOOTH §1.3](SMOOTH.md) 的已证 Mellin 核，$y=4X,\ c=1+1/V$，
$$
 \frac1d\sum_{n\le y}c(n)(1-n/y)
   =\frac1{2\pi i d}\int_{c-i\infty}^{c+i\infty}
               -\frac{\zeta_K'}{\zeta_K}(s)
                    \frac{y^s}{s(s+1)}\,ds .
$$
移动到 $\sigma_0=1/2+1/V$，留数 $y/(2d)$，两条水平段在高度趋于无穷时为零，由 (F7) 和 $s(s+1)$ 的二次衰减。新竖线上
$$
  |\zeta_K'/\zeta_K|/d\le201V^2 L(t),\qquad
  |s(s+1)|^{-1}\le2/(1+t^2),\qquad y^{\sigma_0}<8\sqrt X .
$$
第一式加入极点项，因 $1-\sigma_0>1/3$。由 $d\le X^3$，
$$
 \int_{\mathbb R}\frac{L(t)}{1+t^2}\,dt
 \le \pi\log(10000d)+5 < 20 V .
$$
对 $|t|\le1$ 用 $\log(1+|t|)\le\log 2$，其外用 $\log 2+\log |t|$ 再除以 $t^2$，合计 $2(2\log2+1)<5$。故新积分绝对值小于 $5\cdot10^5\sqrt X V^3$。每个被计素数 $p>m$，按 (F4) 在左边至少贡献 $(\log p)/2$，其余各项非负。乘 2 即得 (F6)。

**检验。** `python3 -I -B -S code/splitting.py` 的局部生成元检查与 §1.4 相同，另在 $V=10^5,10^6,10^8,10^{12}$、5 个高度、5 个次数核圆盘与积分的常数。不用有限数据判定 GRH。

## 3. GRH 可证明 (P13)，还可在同一面板使两阶都很大（P-NTAIL-207 · CONDITIONAL）

唯一附加假设为 §2 逐字的 $\mathrm{GRH}_{9,25}$。使用 [SMOOTH §§1–3](SMOOTH.md) 的参数 $Q,X,V$ 及奇 $d_0\le K_0=e^{Q/100}$。令 $B_0=4d_0$，$\mathcal P$ 为该窗中 $3\bmod4,1\bmod d_0$ 的素数集。$\mathcal S$ 仍要求 $p-1$ 的每个素数幂因子 $\le X^{0.453}$。则
$$
  \sum_{\substack{p\in\mathcal P\\ \max(A,B)>K_0^4}}\log p
                   \le \frac{30 Q}{V}\frac{X}{\varphi(B_0)}.       \tag{F8}
$$
这一步不需排除实字符例外。若 $f\nmid d_0$（例外沿用 (P1)），则
$$
 \#\left\{p\in\mathcal S:
        \max(A,B)\le K_0^4,\ P^+(M)>X^{10^{-8}}\right\}
       \ \ge\ \frac{0.001 X}{\varphi(B_0)V}.                      \tag{F9}
$$
这些 $p$ 全有 $\min(h_p,g_p)\ge X/(2K_0^4)$，且 $q=P^+(M)$ 同时整除两阶。因 $K_0^4=e^{Q/25}$ 且 $V\ge Q^8$，(F9) 比 (P13) 要求的阈值和数量都强。这里的下界不涉及 targets。

### 3.1 整除、窄窗和短阶

先记对所有 $T\ge1$，
$$
                 \sum_{n>T}\frac1{n\varphi(n)}\le20/T .          \tag{F10}
$$
因为 $\varphi(n)\ge\sqrt{n/2}$（各个奇素数幂及 $2^k,k\ge2$ 上都不小于平方根），
$$
  \sum_{n\le U}n/\varphi(n)
    =\sum_{d\le U}\mu^2(d)\lfloor U/d\rfloor/\varphi(d)
       \le U\sum_{d\ge1}1/(d\varphi(d))\le 3\sqrt2 U<5U .
$$
恒等式逐素数给出。对 $n>T$ 分二倍区间即可。

观察一条整数事实：若 $C>T,\ N>T\ge1$，则 $C$ 有因子 $T<n\le N$，或有素因子 $\ell>N/T$。顺次乘入有重数的素因子，第一次超过 $T$ 就可检查。对 $A,B$ 分别应用，取
$$
                   T=K_0^4,\qquad N=\sqrt X/K_0^5 .
$$
有中段因子 $n$ 的情形用 (F6)，分别取 $m=a=n,b=1$ 及 $m=b=n,a=1$。按 (F10) 忽略 $d_0$ 的条件，两轴合计至多
$$
       160 X/K_0^4+2\cdot10^6 X V^3/K_0^5\le162 X/K_0^4 .
$$
若出现素因子 $\ell>\sqrt X K_0$，某一阶 $\le\sqrt X/K_0$，所涉 $p$ 的对数和不超过
$\log\prod_{j\le\sqrt X/K_0}(9^j-1)(25^j-1)<6 X/K_0^2$。这两项合计小于 $QX/(V\varphi(B_0))$，因 $B_0\le4K_0,\ V\le Q^{12},\ 20+50\log Q<Q/100$。

余下的 $\ell$ 在 $(\sqrt X/K_0^9,\sqrt X K_0]$，必大于 $2d_0$，且 $\ell\le X^{1/2+10^{-6}}$。它整除 $M/d_0$，由 (P10)，其全部素数的对数和合计至多
$$
 \frac{100 X}{\varphi(B_0)}
           \sum_{\sqrt X/K_0^9<\ell\le\sqrt X K_0}\frac1{\ell-1}
 \le\frac{100 X}{\varphi(B_0)}
           \frac{10\log K_0+20}{0.49V}
 <\frac{25QX}{\varphi(B_0)V}.
$$
同 (P12) 用 $\sum\log\ell/\ell$ 的常数 6 和换分母的成本至多 4。此处只问 $\ell\mid M$，两轴可共用这个上界。三段合并得 (F8)。

### 3.2 保留大 top 并压低整个面板的 (9)

置 $\rho=10^{-8}$。若 $P^+(M)\le X^\rho$，则 $\log(M/d_0)\ge0.99V$ 全由 $\ell\le X^\rho$ 的幂提供。按 (P10) 对 $\ell^k\mid M/d_0,\ \ell^k\le X^{1/2+10^{-6}}$ 求和，$k=1$ 用 (P12) 前的阶乘估计，$k\ge2$ 用 SMOOTH §3.3 的可和常数 5，总代价
$$
     \frac{100 X}{\varphi(B_0)}\big(\rho V+20\big)
$$
上界 $\sum\log p$ 乘上各颗素数已计入的 $\log(M/d_0)$ 部分。含更大幂的素数在 SMOOTH §3.2 已按整数上界为 $16 V^2 X^{1-0.453/2}$ 的对数权。故 $P^+(M)\le X^\rho$ 总共损失小于 $3\cdot10^{-6} X/\varphi(B_0)$。由 (P11)–(P12) 后得到的 $\mathcal S$ 对数权下界 $0.0015\sum_{\mathcal P}\log p$、(P1)、(F8) 和 $30Q/V<10^{-9}$，除以 $V+1$ 得 (F9)。$P^+(M)>X^\rho>K_0^4$，所以 $P^+(M)$ 的整次幂都在两个阶内。

现在取 [RECIPROCAL §3](RECIPROCAL.md) 的 $Q_0=Q,Y,Z$，$X_j=2^j$，$Y\le j<2Y$。将所有窗中 $d_0=1$ 的 (F9) 左侧素数**一个不漏地合并**为 $\mathcal A_2$，不是依 $L$ 挑选。这组素数同时在 (C1) 外，有 $H_p>(2X_j)^{0.7734}$，还满足
$$
    B_{\mathcal A_2}\le Z^{-\rho/2},\qquad
             T_L(\mathcal A_2)\ge Y^2\tau_f(L)/2000
                     \quad(L\le K_0,\ L\text{ 奇}).               \tag{F11}
$$
后者由 (F9)、(R8)，同 (R7)。前者对任意一对窗 $X,X'$ 用 (R12)–(R13)，此时**包括对角**。在固定 $q$ 时，$\tau(m)\tau(m')(m,m')$ 中的 $m=M/q,m'=M'/q$，不要求 $q$ 的指数为 1。低阶都整除相应的 $m$，故 (R12) 原证仍成立。乘 $1/H\le2K_0^4/X$ 与另一窗的同类界，得到至多
$$
      4K_0^8(1+2\log Z)^6
           \sum_{q>\max(X,X')^\rho}q^{-2}
            \le8 K_0^8(1+2\log Z)^6 Z^{-\rho} .
$$
乘 $Y^2$ 后仍不超过 $Z^{-\rho/2}$，因
$8Q/100+1000(5+11\log Q)<\rho Q^{11}/4$。所以 (R14) 的两个非平凡要求在标准 GRH 下同时成立，不需先假设 T 或 (C6)，也不需再用抽样。这不限制**没有**进入 $\mathcal A_2$ 的素数的二阶价格。

**自检。** `python3 -I -B -S code/coindex.py` 在 26400 组整数门槛上查两种因子分支，8 个下限截取 (F10)，$j=10,\ldots,17$ 的实窗核 20847 组双指数整除。将 $T=3,N=\lfloor\sqrt X/3\rfloor$ 作小诊断，遇中段、窄窗、短阶各 2600、80、3 次，另核 $Q=10^8,10^9,10^{16},10^{48}$ 的 12 组端点。
