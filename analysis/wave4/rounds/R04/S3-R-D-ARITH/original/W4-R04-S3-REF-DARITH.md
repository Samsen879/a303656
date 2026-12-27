# A303656 · Wave 4 R04 S3 · REF-DARITH

## 1. 裁决与命题

**第一票（共两票）为 ACCEPT WITH CORRECTIONS。** 审查对象是 W4-R03-S2 新稿 §§2–8。生成余因子的原生预算、两个参数区间内的整族残差阶梯、整数候选计数器的临界反例，均通过各自量词下的审查。§4.6 须明写半径比较发生在取整之前。实际整数半径有一个小反例，修正后仍有定量界及原来的渐近结论，见本报告 §5。这是对 R03 的一票。D-ARITH 的一般有效尾和、(N) 和 A303656 均为 **UNRESOLVED**。

共同假设逐字为「X=10^7；p>X 为惰性素数（p≡3 mod 4）；h_3=ord_p(9)、h_5=ord_p(25) 均为 3 的幂，H=max(h_3,h_5)=3^k>1，m=(p−1)/(2H)；实际剩余集另加 R02 S2 的 (*)；所有 log 均为自然对数。」显式带下标的对数依该下标。每个原生和只对互异素数求和，其质量为 $1/H$。以下 VERIFIED、FIXABLE、FALSE 评定证明步骤，英文证据标签评定相应命题。

**PROVED · VERIFIED（原生质量）** 设 $\mathcal G=\{q:q\text{ 为素数},\ q=1+2\cdot3^a,\ a\in\mathbb Z_{\ge0}\}$，$s_x=1+\log x,\ t_x=1+\log s_x,\ E_k=\lceil2000s_kt_k^2\rceil,\ w(x)=1/(x s_x t_x^2)$。下表是全窗口、全层的严格上界。每行还可与实际剩余集取交。

| 计入条件 | $\sum_p 1/H$ |
|---|---:|
| 每个 $q\mid m$ 均在 $\mathcal G$ 中或满足 $v_q(m)\ge\min(12k,E_k)$，含 $m=1$ | $<4/9$ |
| $m=1$ 或 $m=q^v,\ q\in\mathcal G,\ v\ge1$ | $<1/20$ |
| $m=q\in\mathcal G$ | $<1/100$ |
| $m$ 是两个不同 $\mathcal G$ 素数的乘积 | $<7/100$ |
| $m=q=1+2\cdot3^a5^b$ 素，$a,b\ge0$ | $<11/100$，其中 $a=0$ 的子和 $<1/180$ |
| $v_q(m)\ge k$ 对每个 $q\mid m$ 成立，含 $m=1$ | $<1/4$ |
| $m>1,\ Q=P^+(m),\ a=m/Q,\ [2304(a/\varphi(a))^2+160]Q/(1+\log Q)^2\le Hw(k)w(a)/100$ | $<9/1000$ |
| $H/\min(h_3,h_5)\ge243s_kt_k^2$ | $<4/405$ |

**PROVED · VERIFIED（两个完整子和）** 固定 $K=0,J=1$ 和正整数 $\lambda$，以 $\mathcal R$ 表示通过全部冻结测试的真实素数。置
$$
 L(\lambda)=3^{-16}{\bf1}_{\lambda\ge45991}
             +3^{-17}{\bf1}_{\lambda\ge132861}
             +3^{-30}{\bf1}_{\lambda\ge87538746639}.
$$
$\sum_{p\in\mathcal R,\,m=1} H^{-1}=L(\lambda)$ 对 $1\le\lambda\le741504677411$ 成立，$\sum_{p\in\mathcal R,\,m^8\le H}H^{-1}=L(\lambda)$ 对 $1\le\lambda\le12005313824$ 成立。端点的最优性只涉及用来排除后续整数候选的第一条严格不等式。

**PROVED · VERIFIED（整数计数）** 令 $b_{30}(n)$ 为除尽 $2,3,5$ 后的余因子。对每个 $k$ 统计全部正奇数 $m\le H^{3/2}$，要求
$$
 r=\prod_{\substack{q\mid m,\ q\ {\rm prime},\,q>Y\\ b_{30}(q-1)>\sqrt k}}q\le\sqrt H .
$$
记计数为 $N_k(Y)$。每个素数在 $r$ 中出现一次。给定 $M>0,\ Y=(k/M)^2$，有
$$
 \lim_{k\to\infty}\frac{\log Y}{k\log3}\log\frac{N_k(Y)}{H}
 =1-\log(M\log3/2).
$$
在 $M>2e/\log3$ 一侧得到这个子族的有效可求和上界。涉及数值搜索起点时，给定实参数按可用有理区间求值，严格余量可用有理数指定。

**NEGATIVE STRUCTURAL · VERIFIED。** 临界等号处，整数和 $\sum_k N_k(Y)/H$ 发散。$M=4$ 时还有满足指定形式测试、具有有效 $o(H)$ 累计对数乘积且形式倒数阶和发散的选取。两个命题都约束从整数形状出发的计数方法。**UNRESOLVED** 实际 $p\mid Q_k$ 在一般剩余集中的级数。

## 2. 真实 primitive 桶、零目标及累积乘积

**PROVED · VERIFIED。** 写 $G_k=\gcd(9^{3^k}-1,25^{3^k}-1),\ Q_k=G_k/G_{k-1},\ G_0=8$。对 $t=9,25,\ n=3^{k-1}$，有 $t^{3n}-1=(t^n-1)(1+t^n+t^{2n})$。每个旧公共素因子 $p$ 都异于 3，第二个因子模 $p$ 为 3，所以旧公共赋值不增长。新公共素因子恰在两阶首次同时整除 $3^k$ 时进入。两阶为 3 幂时，这一层由较大的阶唯一确定。高赋值不会增加不同素数的个数。

惰性 $p$ 的平方群的阶 $(p-1)/2$ 为奇数。取 $H$ 阶生成元，它已生成全部 $H$ 次单位根，两底子群因此嵌套。因 $3\mid H$，可取 $\omega^2+\omega+1=0$，则 $(2\omega+1)^2=-3$。平方群里 9 的平方根唯一，所以 $-3=9^{(h_3+1)/2}$。在固定 $c=(1,0),z_p=0$ 下，方程是 $25^v=-3\cdot9^u$。两个集合的交有 $b=\min(h_3,h_5)$ 个元素，每个元素确定唯一指数对。质量恰为 $b/(h_3h_5)=1/H$。对任意类与 target，每行和每列至多一个解，故 $1/H$ 是统一上界。

令 $C_k=\sum_{p\ {\rm selected\ at}\ k}\log_3p$，选取可以随 $k$ 改变。由 $(-3)^{3^k}=1\bmod p$ 且 $3^{t-k}$ 为奇数，所有 $k\le t$ 的这些素数同时整除 $(3^{3^t}+1)/2$。它们互不相同，所以
$$
                 \sum_{k\le t} C_k <3^t . \tag{A}
$$
这里相乘的是不同的真实 $p$，素性尚未确定的 $1+2Hm$ 不具备这项整除保证。

对整数 $a\le n$，取 $D_k>0$，且 $d_k=3^{-k}/D_k$ 递减。令部分和从 $a$ 开始，(A) 仍适用，于是
$$
 \sum_{k=a}^n C_kd_k
 \le 3^nd_n+\sum_{k=a}^{n-1}3^k(d_k-d_{k+1})
 =\frac1{D_a}+\frac23\sum_{k=a+1}^n\frac1{D_k}. \tag{B}
$$
首项系数必须为 1。取仅一层非零的数列 $C_a=3^a-1$，所有前缀都满足 (A)，但 $C_a/3^a>2/3$ 对 $a\ge2$ 成立。这个反检验说明 $2/3$ 只能通过分部求和取得。有限个分段各重设首项为 1 会放宽上界，方向正确。

**FINITE COMPUTATION · VERIFIED。** 以两次整数幂和一次 gcd 逐层求商，$Q_1,\ldots,Q_9=(7,19,109,163,487,1459,1,1,39367)$。最大的幂输入为 91,406 位二进制整数。所有商均小于 $10^7$，这九层在本窗口的真实质量为零。这给所有低层预留额一个独立核对，无需重新验证两份大型目录的完备性。下面仍按原文较宽的低层预留额核算常数。

## 3. 生成素数与高重数因子的联合预算

**PROVED · VERIFIED（低阶和中段）。** 对 $q_a=1+2\cdot3^a$，除例外 $a=1$ 外，$a\equiv1\bmod6$ 时有 $7\mid q_a$；$a\equiv3\bmod4$ 时有 $5\mid q_a$。对 $a\le30$ 单列素数指数 $0,1,2,4,5,6,9,16,17,30$。对 $a>30$ 只留模 12 的 $0,2,4,5,6,8,9,10$。后者给一个可含合数的上包络。将每个容许指数都当作一个形式因子只会放大计数。

取整数权 $w_0=5,\ w_a=5a+3$（$a\ge1$）。因 $2^5>3^3$，每一权均不超过 $5\log_3q_a$。令 $P(z)=\prod_a(1-z^{w_a})^{-1}=\sum c_jz^j$，$S(B)=\sum_{j<B}(B-j)c_j$。设本桶选入 $n_k$ 个原生素数。每个 $p$ 的 $(5k+B-5\log_3p)_+$ 至多为 $(B-w(m))_+$，其中 $w(m)=\sum_a v_{q_a}(m)w_a$ 先对纯生成半群定义。同层的 $m$ 唯一指定 $p$，实际指数向量单射到形式向量，所以
$$
                  (5k+B)n_k\le 5C_k+S(B). \tag{C}
$$
若 $m$ 含非生成素数而其重数至少 $12k$，则 $5\log_3m\ge60k\log_35>85k$。在 $10\le k\le60$，阈值 $B_k=\lfloor k(3k-10)/2\rfloor\le85k$，这些 $m$ 的正部为零。它们进入同一个 $C_k$。这一步使一个预算可以同时计入两类因子。

**FINITE COMPUTATION · VERIFIED。** 按原目录端点，$k=7,8,9$ 的三个区间中七个小生成素数的半群元素数为 $44,32,89$。$k=5,6$ 用 (B) 和 $\log_3p>\log_3X$，这两层及后面三层共 $<29/200$。中段只需次数 $0,\ldots,5099$。独立算法用
$(1-z^w)^{-1}=\prod_{j\ge0}(1+z^{2^jw})$，对每个二进制重数作倒序 0/1 更新，由两次前缀和求 $S(B)$。669 个权得到 $c_{5099}=9165099093088248042663$。把 (B) 用于 $D_k=5k+B_k$，完整的 51 层表达式满足
$$
 0.23402469<
 \sum_{k=10}^{60}\frac{5\alpha_k+3^{-k}S(B_k)}{5k+B_k}
 <0.23402470<47/200,\qquad
 \alpha_{10}=1,\quad\alpha_{k>10}=2/3 .
$$
区间由整数交叉相乘验证。计算只产生形式系数。

**PROVED · VERIFIED（高阶段）。** 生成素数按指数从 1 编号。由上述余类逐块计数及 $a=8$ 已剔除，至 $A$ 至多 $2A/3+2$ 个。前两权各按 $\log_3q\ge1$ 计，从第 $i=3$ 个起按 $\log_3q\ge3(i-2)/2$ 计。对任意 $t>0$，
$$
 Z_G(t)=\sum_{m\in\langle\mathcal G\rangle}e^{-t\log_3m}
 \le(1+1/t)^2 e^{10/(9t)} .
$$
对后续 Euler 因子取对数，得到 $\sum_{r\ge1}1/[r(e^{3rt/2}-1)]\le(2/3t)\sum r^{-2}<10/(9t)$。最后一步可取前五项再加 $1/5$。

令 $F=\min(12k,E_k)$，在 $k\ge61$ 取
$$
 t=\max\{5/(2k),\,3\log3/E_k\},\quad \beta=t/\log3,\quad B=k/(2t).
$$
同时有 $12k\beta>27$ 和 $E_k\beta\ge3$。非生成素数的权因子为 $1+q^{-F\beta}/(1-q^{-\beta})$。它们从 5 起，7 已在生成素数中，之后只需放宽至全部奇数 $n\ge11$。分母倒数至多 $1+1/(\beta\log5)\le1+7k/25\le3k/10$。用凸函数 $x^{-3}$ 在每个长度 2 的居中区间上积分，所有附加因子的对数之和至多
$$
 \frac{3k}{10}\left(\frac1{125}+\frac12\int_{10}^\infty x^{-3}dx\right)
 =\frac{63k}{20000}.
$$
用 $u_+\le e^{tu-1}/t$，将 (C) 改为 $(k+B)n_k\le C_k+e^{tB-1}Z(t)/t$。这里 $Z$ 包括准入的非生成素数。由 $tB=k/2,\ 10/(9t)\le4k/9,\ 1+1/t\le5k/12$ 且 $1/[t(k+B)]\le2/k$，正部对 $n_k/H$ 的每层贡献至多 $(k/7)(43/50)^k$。所需窄余量为 $\exp(17/18+63/20000)<3(43/50)$，代码以 Taylor 有理余项核查。从 61 起的几何尾 $<7/1000$。

余下的 $C_k$ 重用 (B)，因为 $t$ 不增、$B$ 递增。用 $1/(k+B)\le5/k^2+6\log3/(kE_k)$。平方倒数部分至多 $5/61^2+10/183$，额外部分至多
$$
 6\log3\left(\frac1{61E_{61}}+\frac{2}{3\cdot2000[1+\log(1+\log61)]}\right)<9/10000.
$$
积分来自 $dx/[x s_x t_x^2]$ 的换元。使用 $E_k$ 控制费用与准入条件中的 $\min$ 相容，由上述关于 $\beta$ 的两个不等式保证。从任意整数 $K\ge61$ 起用相同首项、积分和几何尾，即有趋零模数。归并得
$$
 A=29/200+47/200+5/61^2+10/183+7/1000
   =4945081/11163000,\qquad
 4/9-A-9/10000=186169/334890000>0 .
$$
每个符合条件的混合 $m$ 已经纳入，无须相加两个 $4/9$。

## 4. 较窄的原生子族与 Euler 计数界

**PROVED · VERIFIED（§§3–3.2 的独立费用）。** 对 $m=q_a$，令 $B=1+2H$。模 $p$ 有 $B/4=-3^{k+a}$。在乘法群按 $\{\pm1\}$ 取商后，$B/4,3,5$ 都落在至多 $H$ 个元素的同一子群。对正有理数，这三者乘法独立，依次取 2、3、5 赋值即可。置 $w=(\log B,\log3,\log5)$，$P(x)=\sum_iw_i(x_i)_+$，$c=\log4/\log B$，$R=\log((p-1)/2)/(1+c)$。若 $P(v),P(-v)\le R$，则乘积的既约分子与分母的对数分别不超过 $P(v)+cP(-v)$ 和 $P(-v)+cP(v)$。二者均在 $[1,(p-1)/2]$；非零向量不能给出两个数相等，其和亦小于 $p$。因而两种符号的模碰撞都已排除。任意平移的 $P(\pm x)\le R/2$ 中的整点数至多 $H$。在单位立方体中对平移积分，按正坐标数 $i=0,1,2,3$ 分卦限，体积系数为 $\sum_i\binom3i/[8i!(3-i)!]=5/12$。这就重得原式 (5)。

对 $k\ge10$，利用 $B<3^{k+1}$、$\log_35<3/2$、$c<2/k$，所得 $k+a<2(kH)^{1/3}$。模 12 计数至 $a=A$ 至多 $2A/3+3$。故尾和至多 $(8/3)(10/3^{20})^{1/3}$，因为相邻项之比的立方至多 $11/90<1/8$。加原文有限预留 $38/6561$ 得 $<1/100$。$q=1+2\cdot5^b$ 的轴上把 $a$ 换成 $b\log_35$，保留 $b=0$ 及模 6 的 $1,3$，每层系数由 $4/3$ 降为 $7/15$，有限部分 $1/243$，得 $<1/180$。

单个生成素数的任意幂须检验两段。对于 $a\ge1$，以 $B_k=2\sqrt{H/k}$ 记截点，$\log_3p>k+v(a+3/5)$，正部双重和至多
$$
 \frac{B_k^2}{2}\sum_{a<B_k}(a+3/5)^{-1}\le \frac23 H\log3<11H/15.
$$
这里 $a\le30$ 的允许项之和 $<11/6$，余下八条模 12 数列按各项左侧长 12 的区间积分，至多 $(2/3)\log((B_k+3/5)/20)$，且 $B_k+3/5<\sqrt H$。对 $C_k$ 用 (B)，对正部直接加和，利用 $\sqrt{(k+1)/(3k)}<20/33$，含原来的低层 $53/2187$ 共得 $4697/94770$。对于 $m=1$ 或 $m=3^v$，实际 $p=1+2\cdot3^s$。$15\le s\le30$ 恰有三项，$31\le s\le60$ 的 20 个余类允许指数用模幂给 $H\ge3^{27}$ 的必要界。对 $s>60$，因 $2\equiv-3^{-s}\bmod p$，对 $2,3,5$ 用上述三维 packing，取以 3 为底的权 $(2/3,1,3/2)$，其积为 1，得 $H\ge5s^3/12$。因此总预留
$$
 4697/94770+L(\infty)+30/3^{27}+1/3000
 =133549431106208179/2676584717230437000<1/20,
$$
其中 $L(\infty)$ 表示三项均加入后的常数。这个族的正下界由 §8 的三个真实命中给出。

对二维参数 $q=1+2\cdot3^a5^b$，除单列 $q=7$ 外有 $a-b\not\equiv1\bmod6$。取 $s=7/5$。在固定 $k\not\equiv3\bmod4$ 用 (A) 的单层推论与 $\log_3p\ge k+a+sb$，得到
$$
 n_k/H\le 1/T+(5/6)(T-k+6+s)_+^3/(6sTH)+1/H .
$$
积分每个允许的 $a$ 余类用长 6 的左区间，每个 $b$ 用长 1 的左区间。取 $T=(5H)^{1/3}$，首两项小于 $(7/8)H^{-1/3}$。$k\equiv3\bmod4$ 且 $b>0$ 时 $5\mid p$，只需保留另一坐标轴。两个不同生成素数的情形，按序数 $i<j$ 用 $a_i+a_j\ge(3/2)(i+j)-9$，积分只取全正象限的一半，得 $1/T+(T-k+9)_+^3/(27TH)$。取 $T=(27H/2)^{1/3}$，上界为 $4^{-1/3}H^{-1/3}$。窗口的混合指数保留数 $8,8,0,6,13$，两个不同因子保留数 $3,1,5,2,7$。令 $r=347/500>3^{-1/3}$，两项含首段的界分别是
$$
 \frac{1090}{19683}+\frac78\left[\frac r{27}+\frac{1+r+r^2}{81(1-r^4)}\right]
 +\frac1{2\cdot3^9}+\frac1{950}<\frac{11}{100},
 \qquad
 \frac{328}{19683}+\frac{63r}{2700(1-r)}<\frac7{100}.
$$

**PROVED · VERIFIED（§3.4）。** 对 $k$-full 奇数用 $\sigma=2/k$。Euler 积的对数至多 $(1+k/(2\log3))/4$，因为全部奇数 $n\ge3$ 的 $n^{-2}$ 之和按中点积分至多 $1/4$。用自然对数截点 $B=k^2\log3/3$，(B) 的分母化为 $k+k^2/3$，其倒数等于 $1/k-1/(k+3)$。从 $k=10$ 起的乘积项于是至多 $1226/6435$。正部每层至多 $(3/52)(4/5)^k$，所用指数余量为 $(\log3)/3-1/(8\log3)>1/4$。原有五个窗口的候选数 $5,3,2,1,1$ 贡献 $508/19683$。与几何级数相加给 $1359523532866/5497400390625<1/4$。

**PROVED · VERIFIED（§4 的 radical 计数）。** 令 $\mathcal A$ 为自由素数，即 $q\le Y$ 或 $b_{30}(q-1)\le D$ 的奇素数，$\mathcal B$ 为其余奇素数。写 $r$ 为来自 $\mathcal B$ 的不同素因子之积。固定 squarefree 的 $r$ 后，对所有允许的重数加权，$\mathcal B$ 侧精确给
$$
 r^{-\sigma}\prod_{q\mid r}\left(1+\frac1{q^\sigma-1}\right).
$$
展开乘积得 $d\mid r$。在 $r\le R$ 对所有 $d$ 的倍数放宽求和有
$\sum r^{-\sigma}\le d^{-\sigma}(R/d)^{1-\sigma}/(1-\sigma)$。这解释了第二个 Euler 积里精确的 $1/q$，重复计费一个 $q^\sigma$ 会改变临界尺度。对正奇数 $m\le U$ 用 $1\le(U/m)^\sigma$，对任意 $U,R\ge1,\ 0<\sigma<1$ 得
$$
 \#\{m\le U:r\le R\}\le
 \frac{U^\sigma R^{1-\sigma}}{1-\sigma}
 \prod_{\mathcal A}(1-q^{-\sigma})^{-1}
 \prod_{\mathcal B}\left(1+\frac1{q(q^\sigma-1)}\right). \tag{D}
$$
所有求和均可先截在有限范围再取单调极限。冻结判据中的 $R_y(m)=\prod_{q>y}q^{v_q(m)}$ 则保留重数，两者各自定义贯穿其论证。

**PROVED · VERIFIED（§§4.1–4.4 的范围与有效性）。** 对自由的大素数写 $q-1=a2^i3^j5^\ell,\ a\le D$。对 $D=\sqrt k,\ Y=(k/M)^2,\ \sigma=1/2-h/\log Y\in[2/5,3/5]$，用 $q^{-\sigma}\le Y^{1/4-\sigma}q^{-1/4}$，且 $\sum_{a\le D}a^{-1/4}\le4D^{3/4}/3$。三个几何级数的积 $<140$，即得原式 (9) 的 $560e^h\sqrt M\,k^{-1/8}/[3(1-Y^{-2/5})]$。对任意 $D\ge1$ 的加强，可按下节的单线筛给每个 $t=2^i3^j5^\ell$ 至多 $34x/(1+\log x)$ 个 $a\le x$。在 $\sqrt D$ 处分段并分部求和，带 $a^{-1/4}$ 权至多 $60D^{3/4}/(1+\log D)$，故相同 Euler 费用至多 $16800Y^{1/4-\sigma}D^{3/4}/(1+\log D)$。当 $D=2^{-40}Y,\ Y\ge2^{46},h=1$，以 $\sqrt Y/\log Y$ 为单位的附加量 $<16800\cdot3\cdot8/2^{30}<1/2000$。一般 $D/Y\to0$ 时先放宽至 $\max(D,\sqrt Y)$，所需的附加费用在该单位下趋零；声称有效起点还须给定 $D/Y$ 的有效模数。

下面逐项记录不限制 $m$ 大小时的三次分拆。均取正整数层，$\log p>T$ 的部分用 (A) 给 $\log3/T$ 的层质量；另一部分在 (D) 用 $U=e^T$。

| 原式 | 条件、截点和剩余费用 | 审核 |
|---|---|---|
| (10) | $0<\epsilon\le1,\ 0<d<1/6,\ 2d<\epsilon\log3$，$\zeta=(\epsilon\log3-2d)/4,\ V=k^d,\ T=\zeta kV,\ \sigma=1/V,\ Y=k,\ r\le H^{1-\epsilon}$。当 $k\ge\lceil\max(2^{32},2^{1/d},e^{2\log2/\zeta},(22/\zeta)^{1/(1/2-3d)})\rceil$，小素数费用 $\le(2d+\zeta)k$，其余 $\le22k^{1/2+3d}\le\zeta k$。小、大两侧质量至多 $e^{-\zeta k}+\log3/T$。 | VERIFIED |
| (10a) | $\zeta=\epsilon\log3/4,\ u=\log k,\ V=u(\log u)^2,\ D=k/[u^2(\log u)^7],\ Y=k,\ T=\zeta kV$。当 $u\ge\max(2^{16},e^{2000/\zeta},(100/\zeta)^4)$，小素数与自由前驱费用除以 $k$ 分别至多 $8/\sqrt u$ 与 $2176/(3\log u)$，其余至多 $1/u$。总费用 $<2\zeta k$。条件 $r_D\le H^{1-\epsilon}$ 给同一 $e^{-\zeta k}+\log3/T$。 | VERIFIED |
| (10b) | $\zeta=\epsilon\log3/4,\ \log k\ge\max(16,16/\zeta),\ 4\le V\le k$ 为整数，$\sigma=2/V,\ T=\zeta kV/2$。仅对重数 $<V$ 的素因子要求其 radical $\le H^{1-\epsilon}$。忽略高、低重数两部分的互素性，低重数部分用 (D)，高重数部分给 $\prod_q(1+q^{-2}/(1-q^{-\sigma}))$。其余对数费用 $\le16k/\log k\le\zeta k$。层质量至多 $e^{-\zeta k}+2\log3/(\zeta kV)$。 | VERIFIED |

第一行分拆对数展开指数 $i\le V$ 与 $i>V$，前者用 $\sum(i^{-4})\le4/3$，后者每个 $q$ 付 $2/q$。第二行同一分拆把 $a$ 个数改为 $34D/(1+\log D)$，从而得到表中 $2176/3$。第三行在 $\sqrt k$ 处分段；由 $\theta(t)\le3t$ 分部求和，$\sum_{q>\sqrt k}1/(q\log q)\le12/\log k$，可付 $1/\sigma\le k/2$。三行均以 $R^{1-\sigma}/H\le e^{-\epsilon k\log3}$ 吸收正费用。几何尾直接求和，其余分别用 $\int_{K-1}^\infty x^{-1-d}dx$、$\int_{K-1}^\infty dx/[x\log x(\log\log x)^2]$、及指定 $V_k$ 的倒数和。对任意 $4\le V_k\le k$ 的 (10b) 是逐层结论；汇总时要用该序列的可求和条件。

## 5. 线性筛、真实阶判据与一处修正

**PROVED · VERIFIED（§§4.2、4.5）。** 对偶数 $A\ge2$、整数 $n\ge3$，令 $z=n^{1/4}$，在 $d\le z$、squarefree、$(d,A)=1$ 上建筛。对两个线性式 $v,1+Av$，每个 $q\nmid A$ 有两个不同的禁类，故 $g(q)=2/q,\ h(q)=g(q)/(1-g(q))=2/(q-2)$。在 squarefree 数上乘法延拓，置 $G=\sum h(d)$，$y_r=\mu(r)h(r)/G$，$\lambda_d=g(d)^{-1}\sum_{d\mid r}\mu(r/d)y_r$。反演给 $\lambda_1=1,\ \sum_{r\mid d}\lambda_dg(d)=y_r$。又 $|\lambda_d|\le1$，因为对每个允许的 $s$ 与 $d$ 互素且 $ds\le z$，$G$ 中有全部 $s e,\ e\mid d$，且 $\prod_{q\mid d}(1+h(q))=h(d)/g(d)$。平方权主项为 $n\sum y_r^2/h(r)=n/G$，误差至多 $\big(\sum_{d\le z}2^{\omega(d)}\big)^2\le z^2(1+\log z)^2$。素数 $v\le z$ 另付 $z$；$v>z$ 时 $1+Av>z$ 也成立。

按 $\operatorname{rad}(uv)$ 分组 $u,v\le\sqrt z,\ (uv,A)=1$ 的倒数乘积，局部非平凡因子 $(1-1/q)^{-2}-1\le h(q)$。故 $G\ge(\log z)^2/[4(A/\varphi(A))^2]$。令 $x=(\log n)/4$，首误差除以 $n/(\log n)^2$ 至多 $16[(x+x^2)e^{-x}]^2\le36$，次误差小于 1。用 $1+\log n\le2\log n$ 即得 $(256(A/\varphi(A))^2+160)n/(1+\log n)^2$。$n=1,2$ 直接成立。单线版本只要求 $1+ta$ 素，取 $g(q)=1/q,\ h(q)=1/(q-1)$，平方权误差至多 $z^2$。按 radical 分调和和有 $(t/\varphi(t))G\ge\log z$；主、误差及小素数合计至多 $(8t/\varphi(t)+4)n/(1+\log n)$。这两项均有内部证明。

固定 $k,a=m/Q$，令 $Q$ 是最大素因子，$Q^2\mid m$ 也只去掉一次 $Q$。取满足 (10c) 的最大 $Q=n$（空组费用为零），用 $A=2Ha$，则 $A/\varphi(A)\le3a/\varphi(a)$。把所有 $v\le n$ 计入筛上界，代入在 $n$ 成立的 (10c)，该组费用至多 $w(k)w(a)/100$。不依赖准入条件在小 $Q$ 处的单调性。因 $a$ 为正奇数，$\sum w(a)\le1+\tfrac12\int_1^\infty w=3/2$，而 $\sum_{k\ge5}w(k)\le\int_4^\infty w<3/5$，得 $<9/1000$。从 $K\ge5$ 起只需将后一积分换成 $1/t_{K-1}$。固定 $a$ 时原式 (4) 与 (10c) 的实阈值之比按 $T_jw(k)$ 至少以 $\log k/[1+\log(2\log k)]^2$ 的正倍数增长，因 $g(Q)\le1+\log Q$ 对 $Q$ 一致。两准入集合的差中是否存在实际素数没有用到。

**PROVED · VERIFIED（§4.6 的三个质量界）。** 对 (10d)，取不超过 $H/(243s_kt_k^2)$ 的最大 3 幂 $B$；若无则为空。每个入选 $p$ 整除 $(3^B+1)/2$ 或 $25^B-1$，整组互异素数的乘积 $<75^B$。以 $\log p>k\log3$ 除，质量 $<(4/243)w(k)$，故总和 $<4/405$。对 (10e)，每个方向 $(a,b')$ 的 $9^a25^{b'}=A/C$ 既约且异于 1，分子、分母至多 $225^r,\ r=\max(|a|,|b'|)$。阶整除 $H$；若要求它至多 $D$，取最大的 3 幂 $B\le D$ 后有 $p\mid |A^B-C^B|$。模整体正负每个半径有 $4r$ 个方向，且 $\sum_{r\le R}r^2\le R^3$。所以预定 $R_k$ 并取 $D=H/(2048R_k^3s_kt_k^2)$，费用至多 $20w(k)/2048$，汇总 $<3/512$。对 (10f) 允许逐素数选择方向，改令 $D=H/(2500s_kt_k^2 r^3s_rt_r^2)$，则每个 $(k,r)$ 的费用至多 $20w(k)w(r)/2500$，$\sum_{r\ge1} w(r)\le2$，总和 $<24/2500$。

**PROVED · FIXABLE（§4.6 的立方阈值比）。** 以下是可直接替换原比较句的完整表述。置
$$
 x_k^3=\frac H{2048s_kt_k^2},\qquad y_j^3=\frac{2^j}{32\lambda L_j^2},
 \quad R_k=\max(1,\lfloor x_k\rfloor),\quad U_j=\lfloor y_j\rfloor.
$$
当 $x_k\ge1$ 时，$\rho(p)\le R_k$ 保证 (10e) 可由一个阶为 1 的方向通过。取整前有
$$
 \frac{x_k^3}{y_j^3}
 =\frac H{2^j}\frac{\lambda L_j^2}{64s_kt_k^2}
 \ge\frac{\lambda L_j^2}{64s_kt_k^2}.
$$
若要比较实际整数半径，$x_k\ge1,\ U_j\ge1$ 时可用
$$
 \frac{R_k^3}{U_j^3}\ge
 \frac{\lambda L_j^2}{512s_kt_k^2}.
$$
证明只用 $\lfloor x\rfloor\ge x/2$（$x\ge1$）及 $U_j\le y_j$。$U_j=0$ 时直接比较各自的准入条件。对固定 $\lambda$，$k\to\infty$ 时两个连续半径均趋于无穷，取整相对误差趋于零，故整数半径的立方比也趋于无穷。

给实际整数半径做两个测试时，可完全避开比值。若 $x_k\ge1$，令 $r=\rho(p)\in\mathbb Z_{>0}$；一项既通过旧的短关系剩余条件、又被新的阶为 1 条件计费，当且仅当
$$
           32\lambda L_j^2 r^3>2^j,\qquad
           2048s_kt_k^2 r^3\le H .
$$
这里第二个判定仅指采用指定 $R_k$ 的阶为 1 检验。连续区间非空不保证内含整数立方，也不保证存在具有该最短关系的原生素数。这给出了冻结严格不等号与新半径的直接接口。

**FINITE COMPUTATION · FALSE（把分母 64 照搬给整数半径的读法）。** 取 $k=11,\lambda=1$。$H=177147,\ j=17,\ L_j=6$，由 $32\cdot36\cdot4^3\le2^{17}<32\cdot36\cdot5^3$ 得 $U_j=4$。又 $3<s_{11}<4,\ 12<s_{11}t_{11}^2<25$，可知 $1<x_{11}<2$，故 $R_{11}=1$。整数比为 $1/64$，原来实数下界为 $36/(64s_{11}t_{11}^2)>1/64$。这个反例只需要检验一个有关半径的数值命题，无须第 11 层存在相应的素数。若将原文“立方阈值”读作两个实数，原不等式本身 VERIFIED。这处消歧不改变 (10d)–(10f) 的任何质量常数。

## 6. 由整数候选给出的临界上、下界

**PROVED · VERIFIED（§5 的显式起点）。** 令 $\theta(x)=\sum_{q\le x}\log q$，$\psi(x)=\sum_{q^a\le x}\log q$。二项系数控制 $(\lceil n/2\rceil,n]$ 的素数乘积，对半迭代得 $\theta(x)\le3x\log2$，且 $x\ge1024$ 时 $\theta(x)\le1.4x$。更精细的双边常数来自阶乘权
$$
 c(n)=n-\lfloor n/2\rfloor-\lfloor n/3\rfloor-\lfloor n/5\rfloor+\lfloor n/30\rfloor .
$$
它按模 30 取 0 或 1，且 $c(1),\ldots,c(5)=1$。因此原文阶乘比的对数 $S(x)$ 满足 $S(x)\le\psi(x)\le S(x)+\psi(x/6)$。用 $\int\log t\,dt$ 夹逼每个阶乘，得 $|S(x)-Ax|\le5(1+\log x)$，其中 $30A=14\log2+9\log3+5\log5$。上界的几何主项为 $6A/5$。下界扣除高素数幂，损失至多 $2.1\sqrt x+2.1(\log_2 x-2)x^{1/3}$。在 $x=2^{24}$ 核算，之后相对误差递减，得 $0.92x<\theta(x)<1.106x$。

在 (D) 取 $U=H^{3/2},R=\sqrt H,\ B=\log Y,\sigma=1/2-1/B$。除以 $H$ 后的主因子恰为 $\exp(-k\log3/B)$。对 $q\le Y$ 的 Euler 因子，$q^{1/B}\le e$；若 $\theta(t)\le ct$ 对 $t\ge z>e^2$ 成立，分部求和把 $\sum_{z<q\le y}q^{-1/2}$ 控制在
$$
 c\left[1+\frac{1+2/\log z}{1-2/\log z}\right]\frac{\sqrt y}{\log y}.
$$
这是用 $1/(\sqrt t\log t)$ 对 $\theta$ 积分，再与 $(\sqrt t/\log t)'$ 比较。分在 $27,1024,2^{32}$，小端费用依次可放宽至 $105$（截至 1024）及 $36000$（截至 $2^{32}$）。其后系数至多 $17/2$。再分在 $2^{48}$，小端 $<4500000$，其后系数至多 $13/2$。大自由素因子用 (9)，其他 Euler 费用及外因子对数 $<6$。故分别取
$$
 (M,K,A,C)=(8,2^{26},17/2,38006),\quad(6,2^{38},13/2,5000000).
$$
从 $k=K$ 起 $\log(N_k/H)\le-(\log3-A/M)k/B+C$。直接有
$(\log3-(A+1/2000)/M)/2-C\log K/K>1/256$，包括 §4.2 放宽前驱的费用。所以每层 $\le e^{-k/(256\log k)}$。从 $K$ 起将 $\sqrt k/\log k$ 换为 $\sqrt K/\log K$ 再积分，取 $a_K=\sqrt K/(256\log K)$，尾和至多
$$
 E(K)=(1+2\sqrt K/a_K+2/a_K^2)e^{-a_K\sqrt K}.
$$
对于实际素数，(2) 给 $p\le1+2H^{5/2}$，故 $k\le5$ 无贡献；在 $6\le k<K$ 对 $\log p\ge\log\max(X,2H+1)$ 用 (B)，得有限桥段
$$
 \frac{19\log3}{3\log X}+\frac23\log((K-1)/14),\qquad K>15.
$$
因此两个起点分别给整个指定子族 $<11$ 和 $<17$ 的粗预算。$E(2^{26})<10^{-6000}$ 只是第一个极远起点以上的费用。

**PROVED · VERIFIED（§6 所需素数估计的内部依赖）。** 这里核对 §10 对 §§5–6 实际提供的输入，不给 §10 单独投票。需用的是对给定有理 $0<\delta\le1/100$ 可计算 $x_\delta$，使 $|\theta(x)/x-1|\le\delta$ 对全部 $x\ge x_\delta$ 成立。仅凭 (11) 固定的 Chebyshev 常数推不出这个精度。下面记录收缩链，便于核查起点。

1. 写 $\Lambda$ 为 von Mangoldt 函数，$b(n)=\Lambda(n)\log n+(\Lambda*\Lambda)(n)$，则 $b\ge0$ 且 $\sum_{r\mid n}b(r)=\log^2 n$。由 Möbius 反演和双曲线截断可得 $|\sum_{n\le x}b(n)-2x\log x|\le320x$。具体地，$\sum_{n\le y}1/n=\log y+c+O(2/y)$，$\sum_{n\le y}(\log n)/n=(\log y)^2/2+c_1+O(4(1+\log y)/y)$，这里及本条的 $O(C)$ 均表示绝对误差至多 $C$。前式用调和差的望远镜求和，后式用 $(\log t)/t$ 的总变差，$0\le c\le1,\ |c_1|\le1$。在 $\sqrt y$ 分割 $\sum_{ab\le y}1/(ab)$，余项至多 $20(1+\log y)/\sqrt y$。用 $\sum_{d\mid n}\mu(d)={\bf1}_{n=1}$，对 $M_i=\sum_{m\le x}\mu(m)m^{-1}\log^i(x/m)$ 依次得 $|M_0|\le2,|M_1|\le5,|M_2-2\log x|\le300$；最后的卷积误差至多 $20\int_0^1 t^{-1/2}(1-\log t)dt=120$。再对 $\sum_{v\le y}\log^2 v$ 作积分比较得额外 $6x$，合计 $300+10+4+6=320$。
2. 令 $r(t)=e^{-t}\psi(e^t)-1$。由 $\psi(x)\le5x$ 及阶乘恒等式 $\log(\lfloor x\rfloor!)=\sum_{n\le x}\Lambda(n)\lfloor x/n\rfloor$，有 $-1\le r\le4$、$|\sum_{n\le x}\Lambda(n)/n-\log x|\le7$、$|\int_0^t r|\le12$。分解上述 $\sum b(n)$，两次迭代不等式得
$$
 t^2|r(t)|\le\sum_{n\le e^t}\frac{b(n)}n|r(t-\log n)|+800t+2800.
$$
将 $b(n)/n$ 放在 $\log n$，得非负测度 $\nu$。前项估计给 $\nu([0,t])\le t^2+322t+320$、$\nu((t-T,t])\le(T+1)(2t+320)$，及 $\nu((s,s+h])\ge sh-640$（$0<h\le1$）。
3. 取正文的有理 $0<d\le1/1000$，$L=\lceil100/d\rceil,\ h=d/8,\ \gamma=h/(192L),\ \eta=d\gamma/2,\ C=\lceil10000/(d\gamma)\rceil$。在任意长度 $3L$ 的区间，首、末长度 $L$ 的段内分别有 $r\ge-d/2$、$r\le d/2$ 的点，否则积分绝对值 $>24$。首达 $r\le d/2$ 的时刻之前取长度 $h$ 的段，结合 $1+r(t')\ge e^{-(t'-t)}(1+r(t))$ 与右连续性；若首达时刻距离首点不足 $h$，从首点后 $h$ 起寻找首达时刻。由此取得一个闭区间，处处 $|r|\le d$。此论证允许 $\psi$ 上跳。
4. 若 $u\ge T$ 时 $|r(u)|\le a,\ 2d\le a\le4$，则对 $t\ge C(T+1)$，在 $[t/2,3t/4]$ 内有至少 $t/(24L)$ 个上述小区间。反射回 $\nu$ 的坐标后各得至少 $ht/8$ 的质量，总量 $\ge\gamma t^2$。两次迭代式中的改进至少 $(a-d)\gamma t^2$，边界和误差合计 $\le2200(T+1)t$。因 $2200/C<d\gamma/2$，上界降为 $a-\eta$。从 $a=4,T=0$ 开始，$N=\lceil(4-2d)/\eta\rceil$ 步后，$T_*=(2C)^N$ 足够。取 $d\le\min(1/1000,\delta/4)$、$x_\delta=\max(e^{T_*},(30/\delta)^4)$；由 $\psi(x)-\theta(x)\le3\sqrt x\log x$ 得所需双边界。

特别地，$M=5$ 时只用 $d=1/1000$ 的上侧 $\theta(x)\le1.002x$，令 $x_*=e^{T_*}$，从 $K_5=2^{3T_*}$ 起有 $k\ge x_*^2$。在 $x_*$ 分开 Euler 积，小端对数费用 $\le9\sqrt{x_*}$，大端系数 $<109/20$。固定费用 $(9\sqrt{x_*}+1806)\log k/k<1/4096$。代入 $(1.0986-(109/20+1/2000)/5)/2-1/4096>1/256$ 即得第三个起点。这个有效起点可符号指定，其巨大的有限桥段不能省略。

**PROVED · VERIFIED（§6 的一阶极限）。** 令 $B=\log Y,\ Z=Ye^{-\sqrt B},\ \sigma=1/2-h/B$。对固定 $h$ 以及 $Z\ge x_\delta$，有
$$
 2(1-\delta)\sqrt Y-2\sqrt Z
 \le \sum_{Z<q\le Y}(\log q)/\sqrt q
 \le 2(1+\delta)\sqrt Y .
$$
这是对 $\theta$ 分部求和，负的下端点用相反方向的 $\theta$ 界。带内 $q^{h/B}\in[e^{h-|h|/\sqrt B},e^{h+|h|/\sqrt B}]$，低端 $q\le Z$ 的 Euler 对数可用 $3e^{|h|}\sqrt Z$，粗前驱用 (9)。于是在 $(B/k)\log(N_k/H)$ 的上界中，主项是 $-h\log3+2e^h/M$；先令 $k\to\infty$ 再令 $\delta\downarrow0$。极小值在 $h_*=\log(M\log3/2)$，为 $(1-h_*)\log3$。这只证明上半边。

下半边在带 $Z<q\le Y$ 按 $q^{-\sigma}/(1+q^{-\sigma})$ 独立选素数，记乘积 $b$。对任意固定 $s>0$，在 $h=h_*\pm s$，$\mathbb E\log b$ 除以 $k$ 分别趋近 $\log3\,e^{\pm s}$（可先用上述 $\delta$ 双边界夹逼）。由连续性调到 $\log H-k^{2/3}$。方差 $\le B\mathbb E\log b$，因此 $[\log H-2k^{2/3},\log H]$ 的概率至少 $1/2$。取 $\mathcal Z=\prod(1+q^{-\sigma})$，单个乘积的概率 $b^{-\sigma}/\mathcal Z$，而 $\log\mathcal Z\ge(\mathbb E\log b)/B$。故互异 $b$ 的数目至少为 $\mathcal Z e^{\sigma(\log H-2k^{2/3})}/2$。再乘 $\sqrt H/8<q\le\sqrt H$ 的任一素数，至少 $\sqrt H/(2k)$ 种；这是 $m$ 中唯一大于 $Y$ 的素因子，故无碰撞且 $r\le\sqrt H$。归一化后下界为
$$
 (1-h_*-s)\log3-(1+2B)k^{-1/3}-(B/k)\log(4k).
$$
令 $s\downarrow0$ 即得等式。原式 (19) 为有效版本，取 $s=\xi/4,\ 0<\xi\le1$，有理 $\delta\le\min(1/100,(1-e^{-s})/8,\xi/16)$。搜索 $K=2^n,\ n\ge12$ 使两端均值夹住目标、方差小于半窗宽平方、上述上及下误差小于 $\xi\log3$。原式 (15)–(18) 给逐项界；$B\ge36$ 时 $Be^{-\sqrt B/2}$、$Bk^{-1/3}$ 递减，显式搜索终止。严格比较可将候选和精度交错递增。对 $M>2e/\log3$ 选 $0<\xi<h_*-1$，对 $M<2e/\log3$ 选 $0<\xi<1-h_*$，给出两侧的严格指数余量。原式 (14) 单独在等号处只给零首项。

## 7. 形式反例及临界等号

**NEGATIVE STRUCTURAL · VERIFIED（§§7.1–7.2）。** 取 $Y=(k/4)^2,\ B=\log Y,\ Z=Y^{0.99},\ k\ge2^{1024}$。在 $(Z,Y]$ 的素数上，每次按剩余的 $\ell^{-1/2}$ 比例不放回地选，乘积 $s$ 首次超过 $H/(7Y)$ 即止。用上一节分部求和及 $0.91t<\theta(t)<3t$，初始权 $>1.81\sqrt Y/B$。步数 $n$ 满足 $k\log3/B-2<n\le k\log3/(0.99B)$，在停止前已用权至多 $n/\sqrt Z$，所以每步可用权至少 $W=1.8\sqrt Y/B$。不会提前用尽。任一终点至多由 $n!$ 个次序产生，单终点概率至多 $n!/(\sqrt s\,W^n)$。积分给 $n!\le en(n/e)^n$，而 $eW/n\ge27/25>17/16$。由终点概率和为 1 得足够多的互异 $s$。再乘唯一的大素数 $q\in(\sqrt H/8,\sqrt H]$，以及 $c=1$ 或 7 以保证 $5\nmid1+2Hqsc$。素因子区间互不相交且 $s\le H/7$，故 $m=qsc$ squarefree，$H^{4/3}<m\le H^{3/2}$。构造给出的整数个数至少为
$$
 \frac{2H}{9k^3}(17/16)^{k\log3/B-2}\ge H .
$$
最后一步设 $d=\lfloor\log_2 k\rfloor\ge1024$，则指数至少 $3\cdot2^d/[4(d+1)]-2\ge16(3d+6)$，且 $(17/16)^{16}>2$。

令 $P=1+2Hm$。在抽象群 $\mathbb Z/(P-1)$ 中的 $2m,\ 2mu$ 均有阶 $H$，其中 $u^2\equiv-2\bmod 3^k$ 可从 $u=1\bmod3$ 逐次唯一提升。若有关系 $(a,b)\ne0$，则 $H\mid a^2+2b^2$，故半径 $\ge\sqrt{H/3}>U_j$。这些 $m$ 与 30 互素，原标记的 $d=m,\alpha+\beta=k$；$f(m)>k$。又 $m>H,\ P<H^3,\ R_{y_j}(m)\ge m/7>H$。取 $b=H,\ T_j\ge4(j+1)$，式 (3) 通过；最大素因子 $Q=q$ 时 $\eta(m/q)\ge m/(2q)$，故 (4) 左侧 $>80mT_j$，而 $Hg(q)^2\le H(j+1)^2<m$。这是 $K=0,J=\lambda=1$ 的形式接口。

每层仅保留 $\lfloor H/[10k(1+\lfloor\log_2k\rfloor)]\rfloor$ 项，$v_3(P-1)=k$ 保证不同层不重复。从 $i\le\lfloor k/2\rfloor$ 与其余层分算，累计 $\log\prod P$ 除以 $H$ 至多 $(3/2)3^{-k/2}+9\log3/[20(1+\lfloor\log_2(k/2)\rfloor)]$。然而每个 $2^n\le k<2^{n+1}$ 的形式质量至少 $1/[20(n+1)]-\sum 3^{-k}$。这就否定了“形式条件加上有效次线性对数乘积必给可求和质量”的推论。原生条件要求实际模 $p$ 的 9、25 具有相应阶；这里选定的抽象元素没有提供这个条件。

**NEGATIVE STRUCTURAL · VERIFIED（§7.3 的临界反例）。** 写 $M_*=2e/\log3,\ u=\log Y$，故 $\log H=2e\sqrt Y$。仅计一个大素因子、粗 radical 至多 $\sqrt H$ 的正奇数，取 $N_k^{\rm plain}$ 如原 §7.3。对每个 $U\ge200$，证明需要构造某个偶数 $k$，满足
$$
 U\le u\le\exp[24(U+100)^2/c]+1,\qquad
 \log(N_k^{\rm plain}/H)\ge\sqrt Y/(4000u^3),\qquad c=10^{-6}.
$$
下列四步逐项核对额外的正量、概率质量及整层选取。

1. 令 $F(v)=e^{-v/2}\sum_{p\le e^v}(\log p)/\sqrt p$。由 $\theta\le3x$ 有 $0\le F\le6$。写 $\sum n^{-1-s}=1/s+h(s)$，由整数计数的分部求和有 $h=1-(1+s)\int_1^\infty\{x\}x^{-2-s}dx$，故在 $0<s\le1/20$ 有 $0\le h\le1, |h'|\le3, |h''|\le5$。由唯一分解取 Euler 对数导数并减去高素数幂，得 $\sum_p(\log p)p^{-1-s}=1/s+A(s)$，其中 $|A|\le5, |A'|\le35$。高次项以 $2\sum_{n\ge2}(\log n)n^{-2}<3$、$6\sum_{n\ge2}(\log n)^2 n^{-2}<24$ 支配。于是 $F-2$ 的 Laplace transform 为 $(A(s)-2)/(s+1/2)$。其导数绝对值至多 $2\cdot35+4(5+2)<128$，这是一个带符号积分的界。
2. 取 $T=\exp[12(U+100)^2/c],\ s=1/T$。若 $[U,T^2]$ 上处处 $F(v)<2-c/v^2$，则 $\int_0^\infty v(F(v)-2)e^{-sv}dv\le2U^2-(c/e)\log(T/U)+4(T^3+T^2)e^{-T}<-128$，矛盾。因此有一个返回点 $v$。**向上**取最小偶数 $k\ge M_*e^{v/2}$，有 $0\le u-v\le e^{-v/2}$。累积素数权仍保留已计入的素数，归一化只损失 $e^{-(u-v)/2}$。删去 $2,3,5,7$ 后，令每个 $x=\log p/u$ 处的测度为 $(\log p)/\sqrt{Yp}$，总质量至少 $2-4c/u^2$。向下取整无法直接保证这一步。
3. 区间 $(Y/2,Y]$、$(Y/16,Y/8]$ 在此测度下各有 $>1/10$ 的质量，来自 $\theta$ 的 $0.91,1.11$ 夹逼。对 $z\in[1/4,3]$，两组 $zx$ 间距 $>1/(4u)$，故 $\int(zx-1)^2d\mu\ge1/(640u^2)$。以 $e^w\ge ew+(w-1)^2/2$ 及 $0<x\le1$ 得
$$
 \int e^{zx}/x\,d\mu-2ez
 \ge [1/1280-4ezc]/u^2>1/(2000u^2).
$$
取 $\sigma=1/2-z/u,\ \mathcal Z=\prod_{7<p\le Y}(1+p^{-\sigma})$，由 $\log(1+t)\ge t-t^2/2$，有
$\log\mathcal Z-(1/2-\sigma)\log H\ge\sqrt Y/(2000u^3)-365(1+u)$。这一步给等号处首项消失后的正量。
4. 用上述 Bernoulli 选素数法，令 $D=8Y^{1/4}\sqrt u$。在 $z=1/4,3$，期望 $\mathbb E\log b$ 分别 $<4\sqrt Y,>6\sqrt Y$，故能调到 $\log H-\log7-D$。方差至多 $6u\sqrt Y$，故 $[\log H-\log7-2D,\log H-\log7]$ 的质量 $>1/2$，其中互异 $b$ 的个数至少 $\mathcal Z e^{\sigma(\log H-\log7-2D)}/2$。乘上唯一的大素数及可恢复的 $1$ 或 $7$。于是对数增益至少 $\sqrt Y/(2000u^3)-380(1+u)-8e^{u/4}\sqrt u$。在 $u\ge200$ 两误差各至多 $e^{u/2}/(8000u^3)$，可先在 200 作整数比较，再对误差比求导。所得正量随 $u$ 无界，足以使 $\sum N_k^{\rm plain}/H$ 发散。证明没有给有利偶数层正密度或其倒数和发散。

再要求 $P$ 无不超过 $W=\lfloor\sqrt Y/(16000u^3)\rfloor$ 的素因子时，取 $C=\prod_{5\le r\le W,\ r\ {\rm prime}}r$，只从 $p>W$ 选乘积 $b$。损失的测度至多 $6\sqrt{W/Y}\le c/u^2$，两个分离的区间仍在。均值改为 $\log H-\log C-D$，因 $\log C\le3W$ 仍可调到。取 $m=qCb$，由 $C$ 固定及大素数唯一可恢复，计数仍是单射。新费用最多 $\sigma\log C\le3W/2<\sqrt Y/(8000u^3)$，等号处的常数可从 4000 换为 8000。每个 $r\le W$ 的奇素数都有 $P\equiv1\bmod r$，其中 3 由 $3\mid H$ 处理。这只提供增长的试除范围。

## 8. 实际剩余集的精确阶梯

**PROVED · VERIFIED（与冻结原文的接口）。** 只为核对符号与不等号，定点读取前件 R02 S2 报告的定义。对 $\ell=3$ 有 $s=1,\ E_\ell=3/2,\ e_H=1,\ D=H,\ I=v=m,\ d_\ell=8$，从而其 $J_\ell(a)=2304(a/\varphi(a))^2+160$。$K=1$ 时 $\mathcal L$ 去掉 $m^8\le H$，其余 $K$ 去掉 $m\le K$。余下要求 $p>X,\ b=\min(h_3,h_5)\ge2^J$，以及在 $(p-1)/2=d3^\alpha5^\beta,\ (d,30)=1$ 中满足 $\alpha+\beta\le n_Xw_df(d)$。这里 $n_X=\max(\{\lambda\}\cup\{u\ge1:2\cdot5^u+1\le X,\ u\in\mathbb Z\})$，$w_d$ 是满足 $3^{2w}\ge(2d)^3$ 的最小正整数，$f(1)=1,\ f(d)=2^{j(d)}j(d)(j(d)+1)$ 对 $d>1$。

置 $j(t)=\lfloor\log_2t\rfloor,\ j=j(H),\ i=j(b),\ L_j=1+\lceil\log_2(j+1)\rceil,\ c(k)=(j+1)L_j^2,\ T_j=\lambda c(k)$。另令 $g(t)=1+\lfloor j(t)/2\rfloor,\ y_j=\max(3,\lfloor\sqrt{j+1}\rfloor)$，
$$
 P_j=\prod_{3\le q\le y_j,\ q\ {\rm prime}}\left(1+\left\lfloor (T_j-1)/j(q)\right\rfloor\right),
 \quad W_j=\frac{2^j}{\lambda(j+1)^2P_j},\qquad
 U_j=\left\lfloor\left(\frac{2^j}{32\lambda L_j^2}\right)^{1/3}\right\rfloor.
$$
四条严格测试为 $mT_j>Hg(m),\ H j(p)<bT_i,\ R_{y_j}(m)>W_j,\ \rho(p)>U_j$。仅当 $m>1$ 另加 $\eta(a)J_\ell(a)QT_j>Hg(Q)^2$，其中 $Q=P^+(m), a=m/Q,\eta(1)=2,\eta(a)=2^{j(a)}j(a)(j(a)+1)$ 对 $a>1$。原文专门化逐项一致。这次引用只核对剩余集定义。[R02 原定义，固定提交，第 20–107 行](https://github.com/Samsen879/a303656/blob/32ed2395470ad4cf65fe8e19e0b98d7ddd9bf2b2/analysis/wave4/rounds/R02/S2-A-D-ARITH/original/W4-R02-S2_D-ARITH.md#L20-L107)

**FINITE COMPUTATION · VERIFIED（完整面板）。** 枚举 $1\le k\le30,\ 1\le m\le\lfloor(3^k)^{1/8}\rfloor$ 的奇整数 $m$，其中 $P=1+2Hm>10^7$。三次整数平方根给出精确上端，共 217 对、154 个不同模数。先检验两底在指数 $H$ 处都为 1，再求各自最小 3 幂阶并要求至少一个等于 $H$。只留下三对。对每行至少有一个满阶底数 $g$ 满足 $\gcd(g^{H/3}-1,P)=1$；对每个素因子 $l\mid P$ 有 $\operatorname{ord}_l(g)=H$，所以 $l\ge H+1$。三行 $P=2H+1<(H+1)^2$，素性即获证明。这里无需把对合数的 Fermat 同余成功误认成素性证书。

| $p$ | $(\log_3h_3,\log_3h_5)$ | $c(k)$ | 对满阶底数的另一底数之离散对数 | 最短关系半径 $\rho$ | 首次进入 $\lambda$ |
|---:|---:|---:|---:|---:|---:|
| 86,093,443 | $(16,16)$ | 936 | 24,212,572（底 9） | 4,450 | 45,991 |
| 258,280,327 | $(15,17)$ | 972 | 104,564,853（底 25） | 7,596 | 132,861 |
| 411,782,264,189,299 | $(30,30)$ | 2,352 | 84,686,327,651,192（底 9） | 13,959,020 | 87,538,746,639 |

对离散对数从低位逐次测试三个三进制提升。若其为 $d$，则在满阶元为第一坐标的顺序，关系为 $A+dB\equiv0\bmod H$。独立最短性检验对 $1\le B\le r$ 计数每列的 $A\in[-r,r]$，即对整数 $t$ 计 $dB-r\le tH\le dB+r$。所需两个 floor sum 可按 Euclid 算法求出，脚本另以直接枚举验证有符号输入。三个证书在 $r=\rho-1$ 的列计数均为 0，在 $r=\rho$ 均为 1；$B=0$ 的非零解至少长 $H$。原文的独立短证书也成立，给出的关系向量依次为 $(2737,-4450),(3773,7596),(387559,-13959020)$，均坐标互素，且 $\rho(|x|+|y|)<H$。任一更短关系与之的行列式是 $H$ 的倍数又严格小于 $H$，所以只能为零。

**FINITE COMPUTATION · VERIFIED（逐个严格测试）。** 以下整数各自是该子测试首次通过的 $\lambda$。最后一列单独含未标记条件，其余筛选在三行都已满足。

| $k$ | $mT_j>Hg(m)$ | $Hj(p)<bT_i$ | $R_{y_j}(m)>W_j$ | $\rho>U_j$ | 未标记 |
|---:|---:|---:|---:|---:|---:|
| 16 | 45,991 | 1 | 1 | 1 | 16 |
| 17 | 132,861 | 1 | 1 | 1 | 17 |
| 30 | 87,538,746,639 | 1 | 29 | 1 | 30 |

在 $m=1$ 的三行，$y_j=5,5,6$，故 $P_j=T_j^2/2$。$w_1=f(1)=1,\ n_X=\max(9,\lambda)$。短关系的严格条件可完全按整数写成 $32\lambda L_j^2\rho^3>2^j$。总体首入取各列最大值，三行均为 $\lfloor H/c(k)\rfloor+1$。把 $>$ 换成 $\ge$ 会丢失对端点的逻辑保证。

**PROVED · VERIFIED（从命中到整族等式）。** 对 $k\ge15$，$j$ 每次增加至多 2，$L_j$ 增加至多 1，且 $j+1\ge24,\ L_j\ge6$，所以 $c(k+1)/c(k)\le(26/24)(7/6)^2<2$。因 $3^{7/8}>2$，$H/c(k)$ 和 $H^{7/8}/c(k)$ 均严格递增。

- 对单位形状，窗口强制 $k\ge15$，而 $k=31$ 有 $5\mid(1+2\cdot3^{31})$。$k\ge32$ 时须有 $\lambda>3^{32}/2499$ 才可能通过第一测试。于是至 $\lfloor3^{32}/2499\rfloor=741504677411$，有且只有表中已达阈值的行。范围以外，较大层最多给出周期级数 $\sum_{a\in\{32,33,34,36,38,40,41,42\}}3^{-a}/(1-3^{-12})=21529/27354695810095066140$ 的宽度。
- 对增长形状，$m\le63$ 时 $m/g(m)\le21$，$m\ge64$ 时 $g(m)\ge4$。所以 $\lambda>\min\{H/(21c(k)),4H^{7/8}/c(k)\}$。两项递增，$k=31$ 时 $c(31)=2450,\ 3^{31}<84^8$，较小者的整数部分为 $12005313824$。这排除了范围内所有 $k\ge31$，低段正是完整的 217 对。$m=63$ 满足 $63^8\le3^{31}$，且 $63/g(63)=21$；端点加一时只能断言这条测试允许某个整数形状。

单位形状的四个平台依次为 $0,\ 1/43046721,\ 4/129140163,\ 6377293/205891132094649$。增长形状的已证区间只覆盖前三个平台。对其他 $K,J$，在相同两个区间内按 $K=0$ 与对应的 $j(b)=25,23,47$ 过滤三行即可，因为改变 $K,J$ 只进一步删项；$K=1$ 直接删去增长形状，$K\ge2$ 删去三个 $m=1$ 命中。

## 9. 陷阱、证据边界与复算

| 审核事项 | 结论 |
|---|---|
| P-z0、统一 targets | **PROVED · VERIFIED。** 原环面 $c=(1,0)$ 同时取所有 $z_p=0$，每个 fibre 恰有 $\min(h_3,h_5)$ 点。四类任意固定 target 的统一界由行列单射取得。零线已全计入。 |
| P-proj、共同 avoider、单类逆推 | **UNRESOLVED。** 这里没有使用到投影或任选 lift 的界。已有一阶质量没有产生同时避开所有素数的一个点、distorted second moment 或从单类覆盖反推 LP 失败的结论。 |
| 有效性和范围 | **PROVED · VERIFIED。** $4/9$、$1/20$、$9/1000$ 等从 $X=10^7$ 起成立。临界计数的其他显式尾界各有层数起点，原式 (13) 另付桥段。表中有重叠的原生子族可以按顺序只计尚未取走的项。 |
| 整数反例的解释 | **NEGATIVE STRUCTURAL · VERIFIED。** 从 $p$ 忘掉素性与两个实际阶，只有向整数候选的一个上界方向。反向构造需要逐个证明素性及 $p\mid Q_k$；抽象群的长关系、通过试除、累计乘积 $o(H)$ 均没有完成这种反向构造。 |
| 旧结果与外部引理 | Dossier 采用 ACP 固定提交 4548059e32dbbec29cc6bf597bea3591698a380c 的定义。R03-X06 的有限回执只作交叉对照。除 R02 定义的一次定点引文核对外，论证使用冻结附件和内部推导。Pomerance–Shparlinski Thm. 3 为 **UNVERIFIED、未使用**。没有以任何外部 PNT、gcd 或筛定理替代正文的有效常数。 |
| 审查状态 | R03 S2 的这次独立 AI 审查仅构成第一票。未咨询其他 referee，未对 R02 再投票。计算协助仅承担本槽有界整数复算。本稿没有重开 dossier §6 关闭的路线。 |

**FINITE COMPUTATION · VERIFIED（小环面与候选对照）。** 用随附的 fibrekit，关闭可选 FFT，对 $p=7,19,163,487$ 的四个类逐目标检查。全部目标的点数和为 $h_3h_5$，最大值 $\le\min(h_3,h_5)$；在 $(1,0)$ 零目标的质量依次为 $1/3,1/9,1/81,1/243$。后两例的两个阶不同，分别为 $(81,27)$ 和 $(243,27)$。另取小层 $k=1,\ldots,5,M=4$，在同一个 $m\le\lfloor H^{3/2}\rfloor$ 上对照两种 radical 计数。带前驱豁免的 $N_k$ 依次为 $3,13,48,169,543$，无前驱豁免的 plain 计数为 $1,4,8,14,37$。在这些小层中暂时撤去 $10^7$ 窗口，通过 $p\mid Q_k$ 且惰性的计数仅 $1,1,0,1,1$。此表只核对集合包含方向，不用于拟合渐近常数。

**UNRESOLVED（剩余输入）。** 令 $L_k$ 为已计费子族取走之后，仍通过全部冻结测试的不同原生惰性 $p\mid Q_k$ 的个数。缺的是从给定窗口出发对 $\sum_{k\ge1}L_k/3^k$ 的有效控制；若要随窗口增大把误差降至任意指定值，还要相应的尾模数。对全体实际素数发散的推论同样缺少证明。未发现冻结 dossier 所列原有定理的反例。

### 9.1 独立验证器

冻结输入的 SHA-256 为：被审报告 8a6550a844122390033678fc5e5772c590c159877545ed454032efd77618fbfe，原卡 db2834b45019669a0a64a0c3f1ea67e90e680d5ccb6cada24947f153c107c9f0，定义程序 ba5c91c8971d28ef3ff61d6d151133a4f4c2791ae86955a75363bb2b38c7e674。本槽附录验证器 SHA-256 为 cb5f480beddd5ed1ef7bf57080cbf3b4f5fc1a5ea0922482ffd6872efbce534a。

以下完整 Python 3 标准库程序亦随报告单独提供。用 Python 的隔离模式和禁用 site 的选项（-IS）运行，唯一可选参数是本次冻结 fibrekit 的文件路径。传入时同时验证四个小环面。不要使用 -O。有限测试的通过不代替上面的解析证明。


```python
"""W4-R04-S3 (REF-DARITH), independent bounded arithmetic certificates.
Run with python3 -IS W4-R04-S3-verify.py [path/to/frozen/fibrekit.py].
Tests use only the standard library. All acceptance comparisons are exact.
"""
from fractions import Fraction as F, Fraction
from hashlib import sha256
from itertools import combinations
from math import factorial, gcd, isqrt, prod
from pathlib import Path
from time import perf_counter, process_time
import importlib.util
import math
import sys

def ln_interval(x, n=72):
    x = F(x)
    assert 1 <= x <= 11
    y = (x-1)/(x+1)
    v = sum(2*y**(2*i+1)/(2*i+1) for i in range(n))
    return v, v+2*y**(2*n+1)/((2*n+1)*(1-y*y))

def exp_interval(x, n=24):
    x=F(x)
    assert 0 <= x <= 2
    partial=sum(x**i/factorial(i) for i in range(n+1))
    return partial,partial+x**(n+1)/factorial(n+1)/(1-x/(n+2))

def native_head():
    old=8
    quotients=[]
    for k in range(1,10):
        H=3**k
        new=gcd(9**H-1,25**H-1)
        q,r=divmod(new,old)
        assert not r
        quotients.append(q)
        old=new
    assert quotients==[7,19,109,163,487,1459,1,1,39367]
    print('Q_1..Q_9',quotients)
    # A prime q=2*3^a+1 through a=30 can be excluded by a single
    # Fermat witness, or certified by an element of exact order 3^a
    # modulo every prime divisor. No search outside the frozen prefix.
    admissible=[0]
    for a in range(1,31):
        h=3**a
        q=2*h+1
        if pow(2,q-1,q)!=1:
            continue
        witnesses=[t for t in (9,25) if pow(t,h,q)==1 and gcd(pow(t,h//3,q)-1,q)==1]
        assert witnesses and (h+1)**2>q
        admissible.append(a)
    assert admissible==[0,1,2,4,5,6,9,16,17,30]
    for a in range(31,61):
        if a%4!=3 and a%6!=1:
            p=2*3**a+1
            e=(8*a-1)//9
            assert pow(9,3**e,p)!=1 and pow(25,3**e,p)!=1 and e+1>=27
    print('generator exponents through 30',admissible)
    return admissible

def head_windows(aa):
    gen=[1+2*3**a for a in aa if a<=9]
    semi=[]; single=[]; mixed=[]; pair=[]; full=[]
    for k in range(5,10):
        H=3**k
        D=103859419 if k<=8 else 2094938071
        lo=(10**7-1)//(2*H); hi=(D-1)//(2*H)
        # Strip the seven permitted prime factors from consecutive odd m.
        # Only the three archived semigroup windows need this enumeration.
        if k>=7:
            fits=0
            for m in range(lo+1+(lo%2),hi+1,2):
                n=m
                for q in gen:
                    while n%q==0: n//=q
                fits+=n==1
            semi.append(fits)
        def power_count(bases,minimum):
            count=0
            for q in bases:
                n=q**minimum
                while n<=hi:
                    count+=n>lo
                    n*=q
            return count
        single.append(power_count(gen[1:],1))
        full.append(power_count((3,5,7,11),k))
        pair.append(sum(lo<a*b<=hi and gcd(1+2*H*a*b,35)==1
                        for a,b in combinations(gen,2)))
        mixed.append(sum(lo<1+2*3**a*5**b<=hi and (a-b)%6!=1 and
                         gcd(1+2*H*(1+2*3**a*5**b),35)==1
                         for a in range(1,11) for b in range(1,8)))
    assert semi==[44,32,89] and single==[4,4,3,3,9] and pair==[3,1,5,2,7]
    assert mixed==[8,8,0,6,13] and full==[5,3,2,1,1]
    print('archived windows: semigroup, power, two factors, mixed, k-full',
          semi,single,pair,mixed,full)

def middle_budget(aa):
    # Binary multiplicities: any v>=0 has one binary expansion.
    # Replace each unrestricted geometric factor by (1+z^w)(1+z^(2w))...
    # For each binary choice use a 0/1 descending update.
    N=5099
    weights=[5]
    weights.extend(5*a+3 for a in range(1,(N-3)//5+1)
                   if (a in aa if a<=30 else a%12 in (0,2,4,5,6,8,9,10)))
    C=[1]+[0]*N
    for w in weights:
        z=w
        while z<=N:
            for j in range(N,z-1,-1):
                C[j]+=C[j-z]
            z*=2
    assert C[-1]==9165099093088248042663
    # Two prefix sums give S(B)=sum_{j<B}(B-j)c_j.
    S=[0]; n=0
    for x in C:
        n+=x
        S.append(S[-1]+n)
    total=F()
    for k in range(10,61):
        b=k*(3*k-10)//2
        alpha=F(1) if k==10 else F(2,3)
        total+=(5*alpha+F(S[b],3**k))/(5*k+b)
    assert F(23402469,10**8)<total<F(23402470,10**8)
    print('degrees, weights, last coefficient, middle sum',len(C),len(weights),C[-1],total)
    return total

def analytic_margins(middle):
    l2,L2=ln_interval(2); l3,L3=ln_interval(3); l5,L5=ln_interval(5)
    el,eu=exp_interval(1)
    assert (F(8,3)<el<eu<F(27183,10000) and F(10986,10000)<l3<L3<F(11,10))
    assert 7*ln_interval(10)[0]>16
    r=F(43,50)
    assert exp_interval(F(17,18)+F(63,20000))[1]<3*r
    tail=r**61*(61/(1-r)+r/(1-r)**2)/7
    assert tail<F(7,1000)
    A=F(29,200)+F(47,200)+F(5,61**2)+F(10,183)+F(7,1000)
    assert eu**4<61 and l5>F(3,2)
    extra=6*L3*(F(1,61*62500)+F(2,3)/(2000*F(5,2)))
    assert extra<F(9,10000)
    assert F(4,9)-A-F(9,10000)==F(4,9)-(F(4945081,11163000)+F(9,10000))>0
    print('rounded cap before E fee; remaining certified margin', A, F(4,9)-A-F(9,10000))
    # theta range from the factorial weights, no prime count at 2^24.
    good=[n for n in range(30) if n-n//2-n//3-n//5+n//30==1]
    assert good==[1,2,3,4,5,7,8,9,11,13,14,17,19,23,29]
    t=2**24; lt=24*L2
    loA=(14*l2+9*l3+5*l5)/30
    hiA=(14*L2+9*L3+5*L5)/30
    lower=loA-5*(1+lt)/t-F(21,10)*(F(1,2**12)+F(22,2**16))
    upper=F(6,5)*hiA+5*(1+lt)**2/t
    assert F(92,100)<lower<upper<F(1106,1000)
    for M,n,A0,C in [(8,26,F(17,2),38006),(6,38,F(13,2),5000000)]:
        assert (l3-(A0+F(1,2000))/M)/2-C*n*L2/2**n>F(1,256)
    assert (l3-(F(109,20)+F(1,2000))/5)/2-F(1,4096)>F(1,256)
    # Actual integer radii in the ambiguous comparison in Section 4.6.
    H=3**11; j=H.bit_length()-1; L=1+j.bit_length()
    assert (j,L)==(17,6) and 32*L**2*4**3<=2**j<32*L**2*5**3
    assert ln_interval(11)[0]>2 and ln_interval(11)[1]<3
    assert l3>1 and 2*L2<F(3,2)
    # 12 < s*t^2 < 25 entails R_real in (1,2), quoted real ratio > 1/64.
    assert 2048*25<H<2048*12*8 and 36>25
    print('radius k=11 lambda=1: R=1, U=4. Real-radius comparison only.')

def odd_factors(n):
    assert n&1
    d=3
    fs=[]
    while d*d<=n:
        e=0
        while n%d==0:
            n//=d
            e+=1
        if e:
            fs.append((d,e))
        d+=2
    if n>1: fs.append((n,1))
    return fs

def stripped(t):
    for d in (2,3,5):
        while t%d==0: t//=d
    return t

def odd_candidates():
    # This toy census has M=4, k<=5. No primality test of P=1+2Hm.
    # Classify real primitive possibilities by the independently computed Q_k.
    for k in range(1,6):
        H=3**k; bound=isqrt(H**3)
        old=gcd(9**(H//3)-1,25**(H//3)-1)
        Qk=gcd(9**H-1,25**H-1)//old
        n=0; plain=0; native=[]; empty=0
        for m in range(1,bound+1,2):
            fs=odd_factors(m)
            coarse=[q for q,v in fs if 16*q>k*k]
            r=prod(q for q in coarse if stripped(q-1)**2>k)
            if r*r<=H:
                n+=1
                empty+=r==1
                plain+=prod(coarse)**2<=H
                P=1+2*H*m
                if Qk%P==0:
                    # In this control the Q_k themselves are 7,19,109,163,487.
                    assert P==Qk and all(P%d for d in range(2,isqrt(P)+1))
                    native.append(m)
        print('toy: k,U,N,plain,empty bad radical,actual inert cofactor',k,bound,n,plain,empty,native)
        assert len(native)==int(k!=3)
        assert plain<=n and n>len(native)

def series_constants():
    # 0<=x<2, positive Taylor terms, geometric bound for the remaining terms.
    def eup(x):
        x=F(x)
        return sum(x**i/factorial(i) for i in range(25))+x**25/factorial(25)/(1-x/26)
    def powersum(r,n): return r**n/(1-r)
    r=F(347,500)
    assert r**3>F(1,3)
    assert F(38,6561)<F(1,100)
    assert (F(1,100)-F(38,6561))**3>F(8,3)**3*F(10,3**20)
    assert (F(1,180)-F(1,243))**3>F(14,15)**3*F(10,3**20)
    assert F(377,252)**3<F(7,8)**3*5
    assert F(15,11*3**8)<F(1,16)**3
    joint=F(1090,19683)+F(7,8)*(r/27+(1+r+r*r)/(81*(1-r**4)))+F(1,2*3**9)+F(1,950)
    assert joint==F(41619917597887349,379926382189068000)<F(11,100)
    assert F(328,19683)+F(63,100)*r/(27*(1-r))<F(7,100)
    L=sum(F(1,3**k) for k in (16,17,30))
    A=F(53,2187)+F(19,2916)*(F(26,15)+F(7,5)*F(20,13))+L+F(30,3**27)+F(1,3000)
    assert A==F(133549431106208179,2676584717230437000)<F(1,20)
    fhead=F(508,19683); main=F(2,3)*sum(F(1,k) for k in (10,11,12))+F(1,3)*(F(1,10)-F(1,13))
    assert fhead+main+F(3,52)*powersum(F(4,5),10)==F(1359523532866,5497400390625)<F(1,4)
    # Exponential tails. Threshold 1/4 in the k-full bound.
    assert F(10986,10000)/3-1/(8*F(10986,10000))>F(1,4)
    assert eup(F(1,4))<F(4,3)
    assert F(2,3)*(1+F(1,4)+F(1,9)+F(1,16)+F(1,25)+F(1,5))<F(10,9)
    # Endpoint Laplace, two prime bands, tilt and trial division constants.
    c=F(1,10**6)
    assert 2*35+4*(5+2)<128
    assert F(91,100)-F(111,200)>F(1,10)
    assert 8*(F(91,800)-F(111,1600))**2>F(1,10)**2
    assert F(1,1280)-4*3*3*c>F(1,2000)
    u=200
    assert F(201,200)**2*2<3
    assert 64000**2*u**7<2**(u//2)
    assert 380*8000*u**3*(1+u)<2**(u//2)
    assert 6*u**2<c*2**(u//4)
    assert F(3,32000)<F(1,8000)
    # Test the boundary conditions of the abstract-group relation,
    # including odd and even k; its proof for every k is analytic.
    mod=3; v=1
    for level in range(2,15):
        roots=[v+b*mod for b in range(3) if ((v+b*mod)**2+2)%(3*mod)==0]
        assert len(roots)==1
        mod*=3;v=roots[0]
        if level<=9:
            boxes=isqrt((mod-1)//3)
            for b in range(1,boxes+1):
                s=b*v%mod
                assert min(s,mod-s)>boxes
    print('bounded rational and formal-order checks PASS')

def first_true(test):
    low, high = 0, 1
    while not test(high):
        low, high = high, 2 * high
    while low + 1 < high:
        mid = (low + high) // 2
        if test(mid):
            high = mid
        else:
            low = mid
    return high


def floor_sum(n, modulus, slope, offset):
    """Sum floor((slope*t+offset)/modulus), t=0,...,n-1."""
    total = 0
    while True:
        a, slope = divmod(slope, modulus)
        b, offset = divmod(offset, modulus)
        total += a * (n * (n - 1) // 2) + b * n
        last = slope * n + offset
        if last < modulus:
            return total
        n, offset = divmod(last, modulus)
        slope, modulus = modulus, slope


def positive_columns(H, d, r):
    """Relations A+dB=0 mod H with |A|<=r, 1<=B<=r."""
    return floor_sum(r, H, d, d + r) - floor_sum(r, H, d, d - r - 1)


def audit_floors():
    for n in range(9):
        for m in range(1, 9):
            for a in range(-3, 7):
                for b in range(-9, 10, 3):
                    assert floor_sum(n, m, a, b) == sum((a*i+b)//m for i in range(n))


def log3_order(base, p, k):
    for j in range(k+1):
        if pow(base, 3**j, p) == 1:
            return j
    raise ValueError('order does not divide H')


def full_generator_log(p, g, t, k):
    residue, place = 0, 1
    for i in range(k):
        # Enumerate all three lifts, using shrinking exponents.
        e = 3**(k-i-1)
        lifts = [r for r in (residue, residue+place, residue+2*place)
                 if pow(g, e*r, p) == pow(t, e, p)]
        assert len(lifts) == 1
        residue, place = lifts[0], place*3
    return residue


def j(n):
    return n.bit_length()-1


def c(k):
    jH = j(3**k)
    return (jH+1)*(1+jH.bit_length())**2


def entry_tests(p, k, small_k, rho):
    H, b = 3**k, 3**small_k
    z = j(H)
    y = max(3, math.isqrt(z+1))
    assert 5 <= y < 7
    # m=1, J=1 and K=0, so R_y=1 and no Q-test.
    def rough(lam):
        T = lam*c(k)
        P = math.prod(1+(T-1)//j(q) for q in (3,5))
        return lam*(z+1)**2*P > 2**z
    checks = [
        lambda lam: lam*c(k) > H,
        lambda lam: b*lam*c(small_k) > H*j(p),
        rough,
        lambda lam: 32*lam*(1+z.bit_length())**2*rho**3 > 2**z,
        lambda lam: max(9,lam) >= k,
    ]
    assert 2*5**9+1 <= 10**7 < 2*5**10+1
    return [first_true(fn) for fn in checks]


def main(reference=None):
    audit_floors()
    pairs, moduli, rows = [], set(), []
    for k in range(1,31):
        H = 3**k
        for m in range(1,math.isqrt(math.isqrt(math.isqrt(H)))+1,2):
            p = 2*H*m+1
            if p <= 10**7:
                continue
            pairs.append((k,m))
            moduli.add(p)
            if pow(9,H,p) != 1 or pow(25,H,p) != 1:
                continue
            l3, l5 = (log3_order(base,p,k) for base in (9,25))
            if max(l3,l5)!=k:
                continue
            assert m == 1
            g,t = (9,25) if l3==k else (25,9)
            # Every prime factor l has ord_l(g)=H, so l>=H+1.
            assert math.gcd(pow(g,H//3,p)-1,p) == 1 and (H+1)**2 > p
            assert p%4==3 and pow(9,(3**l3+1)//2,p)==p-3
            d = full_generator_log(p,g,t,k)
            rho = first_true(lambda r: positive_columns(H,d,r)>0)
            assert rho < H//2
            col_counts = [positive_columns(H,d,r) for r in (rho-1,rho)]
            checks = entry_tests(p,k,min(l3,l5),rho)
            certificates = {
                16: (24_212_572, 4_450, (2737,-4450), [45_991,1,1,1,16]),
                17: (104_564_853, 7_596, (3773,7596), [132_861,1,1,1,17]),
                30: (84_686_327_651_192, 13_959_020, (387559,-13959020),
                     [87_538_746_639,1,29,1,30]),
            }
            pinned_d, pinned_rho, (x,y), pinned_checks = certificates[k]
            assert (d,rho,checks)==(pinned_d,pinned_rho,pinned_checks)
            assert col_counts==[0,1] and gcd(x,y)==1
            assert pow(9,x,p)*pow(25,y,p)%p==1
            assert max(abs(x),abs(y))==rho and rho*(abs(x)+abs(y))<H
            assert j(3**min(l3,l5))=={16:25,17:23,30:47}[k]
            rows.append((p,k))
            print('p,k,logs,m,d,rho,columns(before/at),tests,T/lambda,weight:',
                  p,k,(l3,l5),m,d,rho,col_counts,checks,c(k),Fraction(1,H))
    assert (len(pairs),len(moduli),rows)==(217,154,[(86093443,16),(258280327,17),(411782264189299,30)])
    print('pairs,distinct moduli,primitive primes:',len(pairs),len(moduli),len(rows))
    print('unit endpoints:',3**32//c(32), 'growth endpoints:', 3**31//(21*c(31)))
    assert (2*3**31+1)%5 == 0
    assert 3**32//c(32)==741504677411 and 3**31//(21*c(31))==12005313824
    assert 63**8<=3**31<84**8
    allowed = [k for k in range(32,44) if math.gcd(2*3**k+1,35)==1]
    tail = sum(Fraction(1,3**k) for k in allowed)/(1-Fraction(1,3**12))
    assert tail == Fraction(21529,27354695810095066140)
    mass = sum(Fraction(1,3**k) for _,k in rows)
    print('tail first exponents,upper width,three-hit mass:',allowed,tail,mass)
    if reference is not None:
        file_path=Path(reference)
        assert sha256(file_path.read_bytes()).hexdigest()==(
            'ba5c91c8971d28ef3ff61d6d151133a4f4c2791ae86955a75363bb2b38c7e674')
        spec=importlib.util.spec_from_file_location('fibrekit',file_path)
        kit=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(kit)
        kit._np = None  # force exact integer fibre_counts
        for p, k, k3, k5 in ((86093443,16,16,16), (258280327,17,15,17),
                               (411782264189299,30,30,30)):
            assert kit.is_inert(p) and kit.top_prime(p)==3
            assert kit.periods(p)==(3**k3,3**k5)
            assert (p-1)//(2*3**k)==1
        for p in (7,19,163,487):
            h,t=kit.periods(p)
            counts=kit.fibre_counts(p,(1,0))
            assert counts[0]==max(counts)==min(h,t)
            for parity in kit.CLASSES:
                counts=kit.fibre_counts(p,parity)
                assert sum(counts)==h*t and max(counts)<=min(h,t)
            print('small torus, orders, zero mass:',p,(h,t),Fraction(1,max(h,t)))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O')
    if len(sys.argv) > 2:
        raise SystemExit('Expected optional path to frozen fibrekit.py')
    wall, cpu = perf_counter(), process_time()
    a = native_head()
    head_windows(a)
    mid = middle_budget(a)
    analytic_margins(mid)
    odd_candidates()
    series_constants()
    main(sys.argv[1] if len(sys.argv) == 2 else None)
    print('PASS combined wall_seconds', perf_counter()-wall,
          'process_seconds', process_time()-cpu)
```

## 10. 时间记录与平台限制

本槽第一次读取 UTC 时钟为 2026-12-07 17:44:20，完成数学审查并核对正文时为 18:07:19，可观察区间 22 分 59 秒。附录完整程序带冻结 fibrekit 的一次运行记录为 0.304423 秒墙钟、0.303669 秒 process CPU。两项计时的对象不同。平台没有可核验的净数学思考时长计数器，本槽未观察到强制运行时限。此次工作未达到用户提出的 90 分钟目标；没有用等待填补差额，也没有把其他会话或并行计算的时长相加。

=== REFEREE CARD ===
Claim ID / target: W4-R03-S2 / D-ARITH
Referee number: 1 of 2 (W4-R04-S3)
Verdict: ACCEPT WITH CORRECTIONS
Corrected statement (if any): 在 X=10^7、p>X 为惰性素数、h3=ord_p(9) 与 h5=ord_p(25) 均为 3 幂、H=max(h3,h5)=3^k>1、m=(p−1)/(2H) 下，只计互异 p。置 s_x=1+log x，t_x=1+log s_x，E_k=ceil(2000 s_k t_k²)，w(x)=1/(x s_x t_x²)。若每个 q|m 是形如 1+2·3^a 的生成素数(a≥0)，或 v_q(m)≥min(12k,E_k)，则 Σ1/H<4/9；其中 m=1 或单个生成素数的任意正次幂子和 <1/20。m>1、Q=P⁺(m)、a=m/Q 且 [2304(a/φ(a))²+160]Q/(1+log Q)²≤Hw(k)w(a)/100 的子和 <9/1000；H/min(h3,h5)≥243 s_k t_k² 的子和 <4/405。K=0,J=1 时，(*) 中 m=1 至 λ=741504677411、m⁸≤H 至 λ=12005313824 的整族子和各等于 3^(−16)1_{λ≥45991}+3^(−17)1_{λ≥132861}+3^(−30)1_{λ≥87538746639}。对原式 (2) 的奇整数计数，Y=(k/M)²、固定 M>0 时，(log Y)/(k log 3)·log(N_k/H)→1−log(M log 3/2)；M=2e/log 3 时整数包络的级数发散。§4.6 的 λL_j²/(64 s_k t_k²) 是取整前立方阈值比的下界；若 x³=H/(2048 s_k t_k²)、x≥1 且 U_j≥1，整数比 R_k³/U_j³ 可用下界 λL_j²/(512 s_k t_k²)。一般真实 (*) 尾和仍开放。
Most dangerous step: 累积乘积只约束不同的真实 p；Abel 分部求和在每个区间的首层系数为 1，后续的 2/3 不能逐层套用。整数 P=1+2Hm 与抽象群里的准确阶也不能反推出真实 p|Q_k。
Steps marked FALSE or UNJUSTIFIED (list): FALSE 仅指 §4.6 把分母 64 的界用于已取整半径的读法：k=11、λ=1 时 R=1、U=4，实际比 1/64 严格小于所称下界。实阈值读法 VERIFIED。未发现使主卡各限域结论失效的 UNJUSTIFIED 步骤。
Numerical tests run (what, result): Q_1…Q_9 直接整数 gcd；原三个半群窗口计数 44/32/89，5,100 个系数给中段 (0.23402469,0.23402470)。217 对、154 个模数只留三个原生素数；首入 λ=45991/132861/87538746639，最短关系半径 4450/7596/13959020，两项整族端点及周期余宽均复现。四个小环面全类全目标及五层 toy 整数计数通过。
Citations not verified: 无裁决所依赖的未核验外部定理。R02 的 (*) 已按固定提交核对；Pomerance–Shparlinski Thm. 3 未核验、未使用。大型目录未重筛，低层结论由九个精确 gcd 商直接核对。
=== END CARD ===
