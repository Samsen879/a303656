# 在同一斜格上同时试有理幂点

[SKEW](SKEW.md) 的起点要求母格指数比全部子格的相对指数和还大。这里去掉这个要求，也不要求各组平均质量相近。方法由只读协作者提出，核心是用行列式在坏特化处的**重数**计共轭的有理幂。它改进 [P603](JET_PACKETS.md) 在大父周期上的界。

## 1. 任意规模的质量不等式（P-NTAIL-606 · PROVED）

记 $Q(a,b)=9^a25^b$，$\Lambda\subseteq\mathbb Z^2$ 的指数为 $d$。取非空有限表，每项给出子格 $U_i\subseteq\Lambda$，相对指数 $n_i$ 为奇数，给出两两互素、与 15 互素的整数 $q_i>1$，满足
$$
              Q(u)=1\bmod q_i\quad (u\in U_i).
$$
这里允许素数幂，$d$ 可为偶数，不要求 $U_i$ 恰为全部关系。给任意正整数 $m_i$，记
$$
 N=\sum_i n_i m_i^2,\quad m=\max_i m_i,\quad
 W=\sum_i m_i\ln q_i,\quad \ell=\lceil\log_2(16N)\rceil,\quad
 \mathcal B=\max_{i,i'}\prod_{p\mid 2d n_i n_{i'}}(1+1/p)
$$
（积只对素数）。则对实数 $M$ 有
$$
 \boxed{\quad M\ge256,\qquad M^2\ln M>2\cdot10^5\mathcal B m\ell\sqrt{N/d}
       \quad\Longrightarrow\quad W\le600M\sqrt{dN}.\quad}          \tag{FP1}
$$
另有不计 $\mathcal B$ 的版本
$$
 \boxed{\quad W\le 10^5\sqrt{dN}\big(1+\sqrt{m\ell}\,(N/d)^{1/4}\big).\quad}
                                                                 \tag{FP2}
$$
例如 $d\le\sqrt N$ 时，(FP1) 可用 $M=10^4\sqrt{\mathcal B m}(N/d)^{1/4}$。因为 $M^2$ 已有 $10^8$，且 $\ln M\ge\ln(10^4)+(\ln N)/8>\ell/20$。若 $d,n_i$ 只含 3、5，则 $\mathcal B\le12/5$。所以在这一范围即使 $N$ 很大，也能去掉 (FP2) 的 $\sqrt\ell$。

### 1.1 插值和子式

按 [P117 §§1.1–1.2](SKEW.md) 取格基 $v,w$，置 $x=Q(v),\ y=Q(w)$，$r=\|v\|_\infty\le s=\|w\|_\infty$，$d/2\le rs\le2d$。有
$$
      2^{2r}\le H(x)\le e^{6r},\qquad 2^{2s}\le H(y)\le e^{6s},
$$
$H$ 为最简分子分母的较大绝对值，$x,y$ 为正且乘法独立。由 $n_i v\in U_i$ 得 $W\le 6rN$。若 $s\ge rN$，右端至多 $6\sqrt{2dN}$，下设 $s<rN$。置
$$
 A=\lfloor 8\sqrt{Ns/r}\rfloor,\quad B=\lfloor 8\sqrt{Nr/s}\rfloor,
            \quad V=(A+1)(B+1).
$$
有 $8\le B\le A\le8N$，$64N<V\le81N$。按 (L3) 在此矩形上对 $U_i$ 的全部陪集各取总次 $<m_i$ 的二项式矩，等于要求在对应的有限群上全部扭点都消失到 $m_i$ 阶，见 [P83](RANK_LIFT.md) 和 [P273 §1.1](POWER_CHORD.md)。行数 $\sum_i n_i\binom{m_i+1}2\le N$，元素模至多 $D=\min(A^m,2^{A+B})$。把各系数取在 $0,\ldots,2VD$，每行输出少于 $(1+2VD)^2$ 种。由同像相减可得非零整式 $P$，满足所有要求，且
$$
 H_0=\|P\|_1\le2V^2 D,\qquad
    \log_2 H_0\le\min(6m\ell,4(A+B)).
$$
第一项用 $V\le(16N)^2$，第二项用 $V\le 2^{A+B}$。

写 $[2]P=P(X^2,Y^2)$。取 $F=X^A P[2]P$，$a=\deg_X F\in[A,4A]$。补入的 $X^A$ 只为保证行数充足。用 $F,F_X$ 在 $X$ 上的 Sylvester 矩阵 $S(Y)$，取一个泛秩大小的非零子式 $D_0(Y)$。由 [P83 (R5)](RANK_LIFT.md)，其大小等于 $a-1+D_*$，$D_*$ 为泛相异根数。由矩阵阶 $\le8A$ 和各项一范数 $\le4A H_0^2$，有
$$
       \log_2\|D_0\|_1\le8A\log_2(32 A^2 H_0^2)\le200 A m\ell.    \tag{FP3}
$$

### 1.2 在一个参数值同时保留所有碰撞

对非零点 $(\alpha,\beta)$，若 $P$ 有一个有理不可约因子 $C$ 使 $C(\alpha,\beta)=[2]C(\alpha,\beta)=0$，称这一点为坏点。这里只取 $|\alpha|=x^c,\ |\beta|=y^c$，$c>0$。于是 $C\nmid[2]C$，否则反复平方后，$C$ 中取值模最大的单项式唯一且最终不能被抵消。

若固定的 $\beta$ 上有 $t\le A$ 个相异的坏点，则
$$
                  \operatorname{ord}_\beta D_0\ge t .              \tag{FP4}
$$
若 $F(X,\beta)$ 恒零，整个矩阵为零，泛秩至少 $a\ge t$。否则记实际次数 $b\le a$，相异根数 $D_\beta$。泛计数 $D_*$ 是各不同正 $X$ 次数有理不可约因子的 $X$ 次数和。每个坏点至少来自其中两个不同因子，因 $C\nmid[2]C$ 且无整个竖直特化消失的因子。因此 $D_\beta\le D_*-t$。又特化后的像全是 $\gcd(F(X,\beta),F_X(X,\beta))$ 的倍式，次数 $<a+b-1$，故秩至多 $a-1+D_\beta$，对 $b=0$ 也成立。子式的特化秩至少降 $t$。以常数行变换使其中至少 $t$ 行在 $\beta$ 为零，得 (FP4)。降次不能使这个下界变差。

### 1.3 分数幂的整除

取既约 $j/t$，$j\ge t\ge1$，$(t,2d)=1$。取 $\alpha^t=x^j,\ \beta^t=y^j$。所有 $t^2$ 组选择互为共轭，因 [P424 §1.1](ODD_CONTACT.md) 对 9、25 的独立旋转成立，格的行列式为 $\pm d$，再乘 $j$ 仍在模 $t$ 可逆。记
$$
          W_t=\sum_{(n_i,t)=1}m_i\ln q_i.
$$
若 $W_t>600jt\sqrt{dN}$，则这 $t^2$ 个点**全部坏**。

反证，在一好点对 $P$ 作 [P83 §1.2](RANK_LIFT.md) 的选择性平方，即仅替换在该点消失的有理不可约因子，内容和重数保留。所得 $P_*$ 在该点非零，从而在全轨道非零。双次数至多 $(2A,2B)$，$\log_2\|P_*\|_1\le6(A+B)$，由 [SQUARE (S1)](SQUARE.md)。各要求点均为奇阶，平方是其共轭且在点处局部可逆，故 $P_*$ 仍满足所有要求。

考虑有理非零数
$$
          Z=\prod_{\alpha^t=x^j,\ \beta^t=y^j}P_*(\alpha,\beta).
$$
分母至多含 3、5。更精确地，若 $x,y$ 的正分母为 $x_0,y_0$，则
$Z x_0^{2Ajt} y_0^{2Bjt}$ 是非零整数。每项分别乘 $x_0^{2Aj/t}y_0^{2Bj/t}$ 后为代数整数，乘积有理即得。其绝对值的自然对数至多
$$
     6t^2(A+B)+12jt(rA+sB)\le 600jt\sqrt{dN},
$$
用 $j\ge t$ 和 $rA+sB\le16\sqrt{2dN}$。

现对 $(n_i,t)=1$ 证明 $q_i^{m_i}$ 整除这个整数。取非负整数 $o$ 使 $ot\equiv1\bmod n_i$，写 $(x',y')=(x^{jo},y^{jo})$。此点在模 $q_i$ 满足 $U_i$ 的每条关系，且 $x'^t=x^j,\ y'^t=y^j\bmod q_i$，因 $n_i\Lambda\subset U_i$。**不要求 $j$ 与 $n_i$ 互素**。固定 $p^e\Vert q_i$，任取 $p$ 处延拓，$v(p)=1$。令
$$
          u_\alpha=v(\alpha-x'),\qquad z_\beta=v(\beta-y').
$$
二者非负，允许无穷。由分解 $T^t-x^j,T^t-y^j$，两列各自的和至少为 $e$。由 [P273 §1.1](POWER_CHORD.md)，在 Laurent 环中 $P_*$ 属于 $U_i$ 两条基关系减 1 生成的理想的 $m_i$ 次幂。整系数分块与平移在单位点进行，无需除以子格指数。因此
$$
 v(P_*(\alpha,\beta))\ge m_i\min(e,u_\alpha,z_\beta),\qquad
       \sum_{\alpha,\beta}\min(e,u_\alpha,z_\beta)\ge e .
$$
末式先对 $\beta$ 再对 $\alpha$ 用截断和至少等于和的截断。即使 $p\mid t$，所需精度仍全保留，不能只任取一支根。各 $q_i$ 两两互素，故 $W_t$ 不超过前述高度界，矛盾。

由 (FP4)，$t\le A$ 时每个 $\beta$ 都至少花费 $t$ 重。不同既约分数的 $|\beta|$ 互异，且每个 $Y^t-y^j$ 的本原整式的 Mahler 量为 $H(y)^j$，由首项和根模直接算出。故这些分数对 (FP3) 的总支出至少是
$$
                        2s\sum jt.                               \tag{FP5}
$$
这里用一元 Mahler 量可乘、本原整式整除及 Mahler 量不超过一范数，证明见 [P402 §5.1](FIXED_LOGS.md)。没有要求 $D_0$ 为方阵满阶 resultant。

### 1.4 分母的损失只按两个标签计

假设 $W>600M\sqrt{dN}$。由 $W\le6rN$ 有 $M<\sqrt N$。置 $U=\lfloor M^{1/4}\rfloor<A$，$\sigma_t=W_t/W$。先证
$$
      \sum_{\substack{t\le U,\ (t,2d)=1\\ \sigma_t\ge4/\sqrt M}}
       \sigma_t^2\frac{\varphi(t)}{t^2}\ \ge\
                         \frac{\ln M}{16\mathcal B}.               \tag{FP6}
$$
去掉 $\sigma_t$ 下限，展开平方为加权平均，每对 $i,i'$ 要算的是 $(t,2d n_i n_{i'})=1$ 时的 $\varphi(t)/t^2$ 和。由 $\sum_{a\mid t}\varphi(a)=t$，全部 $t\le U$ 的这一和至少为调和和的一半，用 $\sum_{k\ge1}k^{-2}\le2$。把每个 $t$ 写成只含禁用素因子的部分与互素部分的积，再放宽第一部分的上限，全部和至多为互素和乘
$\prod_{p\mid 2d n_i n_{i'}}(1+\sum_{a\ge1}\varphi(p^a)/p^{2a})\le\mathcal B$。调和和至少 $\ln(U+1)>(\ln M)/4$。丢掉的部分至多为 $16(1+(\ln M)/4)/M<1/2$，而 $t=1$ 的贡献已有 1，故至少保留一半。

对 (FP6) 的每个 $t$ 取 $J_t=M\sigma_t/t\ge4t$。在 $J_t/2\le j\le J_t$ 中有至少 $(J_t/(4t))\varphi(t)$ 个与 $t$ 互素的整数，按 $t$ 个一组即可。每个满足 §1.3 的严格不等式。故所有这些分数的 $jt$ 之和至少为
$$
     \frac{M^2}8\sum_t\sigma_t^2\varphi(t)/t^2
                   \ge \frac{M^2\ln M}{128\mathcal B}
$$
（求和范围为 (FP6)）。比较 (FP3)、(FP5)，得
$$
    M^2\ln M\le12800\mathcal B A m\ell/s
           \le 12800\cdot8\sqrt 2\,\mathcal B m\ell\sqrt{N/d},
$$
矛盾。这给 (FP1)。

只取 $t=1$ 即可得 (FP2)。若对 $1\le j\le J$ 都有 $W>600j\sqrt{dN}$，则 $sJ(J+1)\le200 A m\ell$。取 $J=\lfloor\sqrt{200 A m\ell/s}\rfloor+1$ 得
$$
      W\le 600\sqrt{dN}\big(1+50\sqrt{m\ell}(N/d)^{1/4}\big),
$$
因 $200 A/s\le1600\sqrt{2N/d}$。这还给比 (FP2) 小的系数，后文取较松的常数。

### 1.5 压力检验

本目录运行 `python3 -I -B -S code/skew_powers.py` 和 `python3 -I -B -S code/fractional_packets.py`。

* 前者实算 24 次有理坏特化的秩损失及 24 个首项例，在 108 组真实格投影（含 21 组混合）及人工放大的格上核对 2040 次幂点陪集条件和整除，含 420 次 $(j,n_i)>1$、780 次素数幂。110 组矩形、125 组单轴和 60 组下一节参数通过整数比较。人工放大只表示 $U_i$ 的关系模较高次成立。
* 后者用 $\mathbb F_{1000000007}$ 核 39 组有 $t$ 个不同横向碰撞的降秩和 39 组整个特化为零。对 $(X^h-1)+2(Y^g-1)$ 的幂，先按 $Y$ 取范数，再以 $X^h$ 的乘法行列式核对余下范数。465 次精确整除有 24 次 $p\mid t$，75 次 $p^2$ 同余。25 种权重筛的 2087 个活跃分母逐一复核可取的整块数，其中 64 组还逐个枚举 $j$。这些为非空小样本，未以其替代 (FP1) 的证明。
* 反查中特别保留了 $D_0$ 来自泛最大秩这一限定，因 $P$ 与 $[2]P$ 可能有公因子。若只施加本原扭点的条件，§1.3 中 $j$ 不可逆时将没有 (L3) 的保证。若把保留质量的要求改成所有 $n_i$ 同时与 $t$ 互素，(FP6) 右边会出现整张表的素因子乘积。

## 2. 大父周期处的素数和（P-NTAIL-607 · PROVED）

沿用 [P598–601](JET_PROPAGATION.md) 的参数 $H,B,J,L$ 及 $g,\Gamma,K$，$H\ge10^6$。这里 $J=4H^{12040}$，$L=2+\ln J$。把 (JP1) 原样定义到偶数阶父点，仍取 $p>2,\ p\nmid d$。对任何父轨道 $O$，阶为 $d$，以及 $\gamma\ge3/H$，有
$$
  \boxed{\quad
    \Gamma_\gamma(O)\le 10^{15} L^5
               \left(\frac1{\sqrt d}+\frac H{d^{3/2}}\right).
                  \quad}                                         \tag{FP7}
$$
而在 (JP4) 的所有下标上置 $b_\eta=(g_\eta-\gamma)_+$，则
$$
             (K b)_\eta\le10^{16} L^5
                   \left(\frac1{\sqrt d}+\frac H{d^{3/2}}\right),
            \qquad d=d_\eta.                                     \tag{FP8}
$$
当 $d$ 接近 $H$ 时，(JK2) 的 $H^{-1/6}$ 改为 $H^{-1/2}$，均另有显式对数幂。小 $d$ 可保留 (JK2)。

### 2.1 取最大之后的整除和共同母格

只须看 $dp\le J$，由 (JP3) 得出。固定 $O$，对每个 $p$ 取达到 $g_{O'}$ 最大值的子轨道。记
$$
       \ln q_{O'}=P_p+R_p,\qquad
       R_p=\sum_{\ell\mid dp,\ \ell\mid q_{O'}}\ln\ell\le\ln(dp)
$$
（取素数 $\ell$）。按 [P603 §2.2](JET_PACKETS.md)，只需单独估掉 $P_p\ge\gamma\varphi(dp)/2$ 者。其余连同 $R_p$ 可统一用 $8L^3/d$，因为
$(g_{O'}-\gamma)_+\le (R_p+P_p\mathbf1_{P_p\ge\gamma\varphi(dp)/2})/\varphi(dp)$。对偶数 $d$，(JP3) 证明已核 2 的费用及所有周期因子只一次。这里的普通部 $e^{P_p}$ 包括所有素数幂。

令 $\Lambda$ 为使 $\theta_1^u\theta_2^v=1$ 的全部 $(u,v)$，$\theta\in O$，令 $U_p$ 取子轨道的同类格。由于子点是父点乘 $p$ 部，$p\nmid d$ 给 $U_p\subseteq\Lambda$。两个格的指数分别是 $dp$ 和 $d$（前者指子格），故 $n_p=p$。所有非空普通包 $e^{P_p}$ 两两互素，因为其普通素因子有不同的准确共同阶。取环到 $\mathbb Z/q_{O'}$ 的像即知每个包与 (FP2) 的整除条件相合。母格真实存在对以下的 $d$ 次数很关键。

### 2.2 截断均方

置 $x_p=P_p/p,\ y=d/(8HL)$，需要支付的每个普通包都满足 $x_p\ge y$，因 $\varphi(dp)=\varphi(d)(p-1)\ge dp/(4L)$。对 $u\ge y$ 令 $N(u)=\sum_{x_p\ge u}p$。取 $m_i=1$ 有 $N(u)\le J^2$，非空时 $\ell\le5L$。由 (FP2) 有
$$
  u N(u)\le10^5\left(\sqrt{dN(u)}
           +d^{1/4}N(u)^{3/4}\sqrt{5L}\right).
$$
两项至少一个达到一半，故
$$
 \begin{split}
 N(u)&\le 4\cdot10^{10}d/u^2+16\cdot10^{20}d(5L)^2/u^4,\\
 u^2 N(u)&\le10^{26} d(1+H^2 L^4/d^2).
 \end{split}                                                      \tag{FP9}
$$
每个 $x_p\le6r\le9\sqrt d$，因 $p v\in U_p$，这里 $v$ 为 §1.1 的短基向量。最大值与 $y$ 比至多 $72HL<e^L$，从 $y$ 起至多 $2L$ 个二倍窗。故
$$
           \sum_{x_p\ge y}p x_p^2
              \le 8\cdot10^{26}d L(1+H^2 L^4/d^2).
$$
另一方面 $\sum_{p\le J}(\ln p)^2/p\le2L^2$，用 (JP5) 的阶乘估计。于是普通部贡献至多
$$
      \frac{4L}{d}
       \left(\sum_{p\le J}\frac{(\ln p)^2}p
                     \sum_{x_p\ge y}p x_p^2\right)^{1/2}.
$$
加回周期部给 (FP7)。这里没有把不同方向的全部 $x_p$ 都用它们的最大值代替后仍按原总量计数。

### 2.3 剩余传播

(JP4) 中向上一步且 $p>2,\ p\nmid d$ 合计至多 $2\Gamma_\gamma$。其它各项均用 (JP3) 的 $b_\eta\le16L/\sqrt{d_\eta}$。同阶项至多 $32 L^2/\sqrt d$。所有下行用 $p^a/\varphi(p^a)\le2$，$\sum_{p^a\mid d}\ln p=\ln d$，至多相同的量。向上 $a=1,\ p\mid 2d$ 至多 $32L\ln(2d)/\sqrt d$。对 $a\ge2$，
$$
        \sum_{p\le J}\sum_{a\ge2}\frac{\ln p}{p^{a/2}}
                  \le4\sum_{p\le J}\frac{\ln p}{p}\le8L.
$$
给至多 $256L^2/\sqrt d$，合并得 (FP8)。

## 3. 缩短分离与读秩的窗口（P-NTAIL-608 · PROVED）

用 (JP6) 的全部条件。取实数 $D\ge1$，仅考虑准确阶 $d\ge D$ 的奇阶轨道。要求
$$
 \boxed{\qquad
        l=\ln n\ \ge\ \max\{10^5 L,\
              10^{19} L^5 H D^{-1/2}(1+H/D)\}.\qquad}             \tag{FP10}
$$
第一，对任意 $\beta_0\ge0$，存在同一个 $F\in I^k$，分轴次数 $<n$，$\ln\|F\|_1\le k(\beta_0+5/H)$，在所有 $d\ge D,\ g_O\le\beta_0$ 的奇阶轨道上都非零。

第二，在 [P605 (RP3)](RANK_PROFILE.md) 的记号下，$\beta\ge5/H$，$\mathcal S$ 为任意 $D\le d\le J$ 的奇阶轨道族，$s=\ln(n/k)$，有
$$
 \boxed{\qquad
   \tfrac14 B_{\beta+1/H}(\mathcal S)\le
            2(s/k)^2 R(k,n,\beta;\mathcal S)
                     \le4 B_{\beta-5/H}(\mathcal S) .\qquad}       \tag{FP11}
$$
这两句适用于 $D=H$，此时式 (FP10) 只要求 $l\ge2\cdot10^{19}L^5\sqrt H$。例如 $k=H^{500}, n=2^{\lceil 4\cdot10^{19}L^5\sqrt H\rceil}$ 满足全部条件。查 (JP6) 用 $L\le H^2$，$\ln(B^{24}k^4)\le 10 L$。对各阶至少 $H$ 的轨道，即使门槛随 $H$ 下降，也有此常数倍、带门槛偏移的双向界。这里没有断定它可降至 (RP2) 所用的多项式尺寸。

### 3.1 在低阶只用粗界

取 [P600](JET_PROPAGATION.md) 的极小空间，$c=k(\beta_0+4/H)$。对用于张成该空间的每个小向量 $w$，(JP8) 的频率重数表 $t$ 满足 (JP7)。令
$$
          x_\eta=t_\eta l/k,\qquad b_\eta=(g_\eta-\beta_0-3/H)_+ .
$$
由 (JP13) 及其后一行的推导有 $\|x\|_*\le88HL^2$ 和
$$
      (Kt)_\eta/k\le 2(Kb)_\eta/l+25344 H L^4/(d_\eta l^2).
$$
在 $d_\eta\ge D$ 时由 (FP8)、(FP10) 得
$$
                        (Kt)_\eta/k<1/(50H).                     \tag{FP12}
$$
此处使用了频率全部邻居，其中可能有很小的阶。首项小于 $1/(100H)$，后一项用 $d_\eta l^2\ge10^{38}L^{10}H^2$。由 (JP7)，$g_\eta\le\beta_0$ 的此类频率不可能出现。阶 $>J$ 本来就不能出现。故第一句按 P601 §4.2 在短基上同时避开全部指定轨道即可。

### 3.2 最高差分与实际误差

对第二句的左界，仿 P605 §2.1。若 $a=g_O-\beta-1/H>0$，置 $r_-=\lceil ka/(2s)\rceil$。则对所有总阶 $j<r_-$ 的 Hasse 导数都有
$$
                js+j\ln(20e k/j)<k(g_O-\beta).
$$
在 $j=0$ 左端作 0。其余用 $j<k(g_O-\beta)/(2s)$，$1/H<g_O-\beta\le\ln10$，在上端代入并用 $\ln(40e Hs)<s/100$，后式由 $s\ge3l/4\ge75000L$ 得。这样允许误差随被检测的 $g_O-\beta$ 成比例。按 P605，全部合格短整式在此轨道至少 $r_-$ 重。各行在内窗独立，得所写的 $1/4$。

对上界取 $\beta_0=\beta-5/H$。照 P605 §2.2 在 (JP11) 保留 $\ln(h/2)\ge s-L$，(FP12) 给出每个 $d_\eta\ge D,\ t_\eta>0$ 的
$$
 t_\eta(s-L)\le k(g_\eta-\beta+1/H)+(Kt)_\eta+
                     \ln16+2l+k/(10H)+s
              \le k(g_\eta-\beta+2/H).
$$
有 $s-L\ge0.99s$ 和 $s\le k/(1000H)$，故 $(t_\eta+1)s\le2k(g_\eta-\beta+5/H)$。对所有 $w$ 可逐点用出现过的最大值作重数上限，未出现者置零。对 $d_\eta<D$ 留原上限 $2Bk$ 即可。由 (JP6) 即使在 $J^2$ 个轴根上每根用 $2Bk$ 个下标、再加真点的 $k$ 个，也小于 $n/4$。故 P605 §2.3 的逆作用、混合差分及独立性论证适用，交集不增加低阶频率。将重数上限 $r$ 的 $\binom{r+1}2$ 逐点相加，得 (FP11) 右界。

### 3.3 核验与范围

本目录 `python3 -I -B -S code/fractional_transfer.py`。在 $dp\le360$ 第一坐标满阶图表中取全部奇素数扩张，含偶父周期。658 个父格矢同余、764 组截断分摊（315 个正）、2893 组非空门槛（857 组偶父周期）、96 次窗口不等式均通过。小参数对数仅作浮点诊断。大参数只比整数或分数，另见 §1.5 的弱估计参数。没有在这样大的 $n$ 上实际建立矩阵。

(FP7) 付的是最大子方向。即使非空子方向很少，(FP11) 仍需独立估计 $R$。尤其不可以把极小空间中与低阶相邻的全部频率视作所需窗口的行。本篇不作局部靶值概率估计，任意固定 targets、所有先前 targets 与四个 parity 不改变整除，零目标整条线照保留，没有以投影作单射。
