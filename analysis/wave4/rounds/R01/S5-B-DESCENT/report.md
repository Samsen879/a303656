# A303656 · Wave 4 R01 S5 · B0 独立审稿

## 1　裁决、命题与来源

**ACCEPT WITH CORRECTIONS。** N2a 的主要数学结论通过本次单份 AI referee。最重要的限定是 **有一个完整的真实 $M$-primary fibre 被 top family 盖满**。在 N2a 的全局表述中，ACP 与 $S_L\ne\varnothing$ 共同保证这一点。若只知道 $t=M$ 和 $S_L\ne\varnothing$，top 的线型没有这样的限制。冻结报告正文基本保留了正确的前提，frontier 的压缩句必须补齐。另须收窄 Proposition H 对 second moment 的表述。没有发现推翻 dossier 中冻结结果的错误。

**主裁决 [PROVED]。** 固定一个 parity $c$，每个互异 inert prime 固定一个 target，在两轴完整的 native 指数商上使用同一对指数。令 $M$ 是 orders 中最大的素因子，$P$ 为 $M$ 整除至少一轴 order 的 primes，$t=|P|$。若 $t=M$ 且有一个真实的 prime-to-$M$ base state 的整层由 $P$ 覆盖，则 $P$ 中每个 prime 都恰在同一条轴上具有 valuation 1，在另一轴具有 valuation 0。写这两轴为 $x,y$，$h_x(p)=M m_p$，$m=\operatorname{lcm}_{p\in P}m_p$。有 $m\ge3$，每个真实 $y$ 上能盖满整层的 $x$ 至多占一个模 $m$ 类。若 $m\nmid A_0$ 则 $K=\varnothing$。命题中的“至多一个”允许零个。该命题是一般性结果。

**身份与输入。** 本文按附件的 P00、B0、frontier 与 REFEREE 规则执行。VERIFIED、FIXABLE、FALSE、UNJUSTIFIED 是审稿步骤判定。方括号中的词是该项唯一的 P00 claim tag。PROVED 表示这里给出了证明，仅记录这一次独立 AI 审稿。没有第二份独立 referee 或人工签署。A303656 与 (N) 仍为 UNRESOLVED。

| 可核来源 | 核对范围 |
|---|---|
| 附件 N2a card、report、replay，标注 pin `eb24e40d765d1a0129b92f494878d22613a6d346` | 逐项审查提供的文本和 Python，原回放及独立实现均已运行。离线未将附件字节与远端 Git object 再比对。 |
| 本轮 dossier §§2–3、§6、frontier B、`fibrekit` | 核对 native 定义、L3 两版、L4、SC、Theorem F、§5.3 计数、P-z0、P-proj 与禁入范围。§5.3 计数指 ACP 路线的 first-level count。 |
| ACP packet `4548059e32dbbec29cc6bf597bea3591698a380c`，§§1–2、3.5、4、5.3 | 原件未随附，原文引证 **UNVERIFIED AT SOURCE**。本文重建实际使用的局部结论，复算所附 18-prime 数据。§4 的具名 23-line 历史实例未获得其完整数据。 |
| N1a `75a9f606000b77cfa6592e15880e9d2fdc8e21af`、REF-N1a `2e06e5c57bebe50bf911c9de83e01bdb0294f0bb`、W3 integration `b8c83cdd85da440eb3ee5064b83f94a16f4ab3fa` | dossier 记载 SC 已获 AI ACCEPT。历史原件及 Betsumiya–Hirasaka–Komatsu–Munemasa, Thm 1.1(i) 均 **UNVERIFIED AT SOURCE**。§3 在本题所需范围给出有限域证明。 |
| N2a 所列历史 main `21ca85cc4eb2058ea165ceedabeb60425532a54d`、P1、Proposition H | 仅据附件识别其用途。P1 只用作背景；Proposition H 的范围见 §9。两者均非本文正向证明的引理。 |

## 2　完整商、下降等价式和 L3

**[PROVED]** 令 $C_n=\mathbb Z/n\mathbb Z$，$C_1$ 为单点。取 $p>3, p\equiv3\pmod4$，令 $h_3(p)=\operatorname{ord}_p9, h_5(p)=\operatorname{ord}_p25$。二者整除奇数 $(p-1)/2$。取 $N_i=\operatorname{lcm}_p h_i(p)$，空 lcm 为 1。对固定 $z_p\in\mathbb F_p$，在 $G=C_{N_3}\times C_{N_5}$ 上的事件为
$$
 3^{c_1}9^a+5^{c_2}25^b=z_p\pmod p .
$$
CRT 给 $G=E\times W$，其中 $E$ 是 prime-to-$M$ 部分，$W=C_{M^{J_3}}\times C_{M^{J_5}}$，$J_i=v_M(N_i)$。lower 集 $L=T\setminus P$ 只读取 $E$ 的商 $E_L=C_{\operatorname{lcm}_{q\in L}h_3(q)}\times C_{\operatorname{lcm}_{q\in L}h_5(q)}$。记自然投影为 $\pi$。$S_L\subset E_L$ 是避开全部原定 lower targets 的点，$U=\pi^{-1}(S_L)$。定义
$$
 D=\{e\in E:\forall w\in W\ \exists p\in P,\ (e,w)\in F_p\},\quad
 K=\{u\in E_L:\pi^{-1}(u)\subset D\}.
$$
则对任意 $t$，甚至对任意选定的 order prime $M$，
$$
 \mathrm{ACP}\iff U\subseteq D\iff S_L\subseteq K.                 \tag{1}
$$
证明：$e\notin U$ 时某个 lower event 已覆盖整层；$e\in U$ 时 lower 全部缺席，在该层覆盖恰要求 $e\in D$。对各 $u$ 合并其所有 lifts 即得第二个等价。取 $u\in S_L\setminus K$，依次取 $e\in\pi^{-1}(u)\setminus D$ 和一个所有 top events 均漏掉的 $w$。CRT 的同一点 $(e,w)$ 同时避开全部 primes。反向投影同理。$S_L=\varnothing$ 时 lower 已覆盖；若 $P\ne\varnothing$ 且 cover inclusion-minimal，这种情况不可能。空 $T$ 有 survivor。

**[PROVED]** 对 $j=v_M(h_3(p)), k=v_M(h_5(p))$，任意真实层上的单个 active trace 的均匀质量至多 $M^{-\max(j,k)}$。固定另一轴，较高轴的局部 primary 坐标给 $M^{\max(j,k)}$ 个互异的乘法值，每个在共同轴周期重复同样多次，其中至多一个满足方程。因此有一张满层便要求 $t\ge M$。这给出 L3 的 active 数版本在此处的用法。在 inclusion-minimal cover 中，L3 的分轴版本也可直接核验：取一个达到 $J_i>0$ 的 prime 的私有点（删除该 prime 后留下的点），固定另一轴、该轴的 prime-to-$M$ 坐标和最低 $J_i-1$ 位，变动最后一位。未到顶的 primes 在整条 $M$ 点直线上恒定，且在私有点不中。每个到顶 prime 最多命中其中一点，故该轴至少有 $M$ 个到顶 primes。此计数对任意 $t$ 适用。下节的局部等号分类本身不需要 minimality。

## 3　恰好饱和的真实层，及零目标的共同交点

**[PROVED]** 在一个已固定的真实 base fibre 上，假设某个选定的 $M$ 元 active 子族盖满该层。由 §2，各质量至多 $1/M$。它们的并的质量为 1 迫使每个质量等于 $1/M$，且两两不交；任一 positive overlap 都会使并的质量严格小于和。因此每个入选 prime 都有 $\max(j,k)=1$。即使外围其他 primes 的 valuation 更高，入选 traces 也只是模 $M$ 图形的完整原像。若某轴全不活动，可加一个不被读取的 $C_M$ 坐标作平面展示，所有比例保持相同。

这里使用的有限域乘法群分解可直接说明：有限域的乘法群交换；从各素数的最大阶幂中分别取相应素幂阶元素，乘起来得到阶等于群指数 $e$ 的元素。全群元素都是 $X^e-1$ 的根，故群大小至多 $e$，而该阶为 $e$ 的元素生成 $e$ 个互异元素，故全群循环。于是 primary 投影、同阶子群的唯一性及奇阶分量中的平方根都合法。

单轴活动给空集或一条 V/H 线。双轴活动时，两个 primary digits 独立双射到同一阶 $M$ 子群的两个乘法 cosets $A,B$。若有 $M$ 解，每个 $x\in A$ 的 $z-x$ 恰遍历 $B$。两 cosets 的元素和均为 0（乘以非平凡群元素的置换即可证明），故 $Mz=0$，即 $z=0$。此时 $B=-A$ 才有解，一旦有解便有一条完整 S-line。两个方向不同的仿射直线在 $\mathbb F_M^2$ 恰有一个公共点；同一直线的两份也重叠。所以铺满的 $M$ 条线必须同一方向且其截距互异。反过来 $M$ 条如此排列的直线确实铺满。这是 Theorem F 在实际使用处的等号论证。

对原生双轴零等式，投影到域乘法群的 $M$-primary 分量。负号投影为 1，9、25 的投影 $g,h$ 的阶均为 $M$；它们在这个奇阶分量中各有唯一平方根。因此
$$
  g^{a+c_1/2}=h^{b+c_2/2}.
$$
分母 2 在 $C_M$ 中可逆。其余分量由固定 $e$ 决定，非空性保证它们已经满足零等式。每条非空 S-line 均经过 **绝对指数** 的同一点 $w_*=(-c_1/2,-c_2/2)\bmod M$。不同域可有不同的斜率，它们仍共享这个指数点。于是等号铺法只能全 V 或全 H。这个论证也适用于大族中某个独立盖满一层的 $M$ 元子族。若多个 S-traces 存在而总容量有余，它们仍须计入覆盖。

**[PROVED] 局部半阶上界的离线核验。** 这一段只验证 §5.3 计数实际调用的 SC/L4 常数。设 $M=2k+1\ge3$ 为奇素数，$p$ 为素数，$M\mid p-1$。则 $p\ge2M+1$。在 $z\ne0$ 时除以 $z$，将两 cosets 写为 $X^M=A, (1-X)^M=B$ 的条件，其中 $A,B\ne0$。令 $D_*=\gcd(X^M-A,(1-X)^M-B)$；原多项式在各自的完全分裂 coset 上无重根，解数就是 $n=\deg D_*$。

若 $n\ge k+1$，取 $U_*=(X^M-A)/D_*, V_*=((1-X)^M-B)/D_*$，次数至多 $k$，且
$$
 X^M V_*-(1-X)^M U_*=A V_*-B U_* .                                 \tag{2}
$$
考察所有次数至多 $k$ 的多项式对 $(U,V)$，使左式次数至多 $k$。其空间是一维。事实上 $U$ 的约束恰是 $(1-X)^M U$ 的第 $i=k+1,\ldots,2k$ 个系数全零；更高次系数唯一决定 $V$。在 $U$ 的列 $j=0,\ldots,k-1$ 上，对应的方阵去掉行列符号后为 $\binom M{i-j}$。每行除以 $\binom Mi$，乘 $\prod_{d=1}^{k-1}(M-i+d)$，得到在上述 $i$ 处对多项式
$$
 P_j(T)=T(T-1)\cdots(T-j+1)\prod_{d=j+1}^{k-1}(M-T+d)
$$
的取值矩阵。它们次数至多 $k-1$，在 $T=0,\ldots,k-1$ 处的矩阵是对角非零的三角矩阵。这里的阶乘和正整数因子均小于 $p$；空积为 1。故这些多项式线性无关，在另 $k$ 个不同点的取值矩阵也可逆。这还说明若 $\deg U\le k-1$，则 $U=V=0$。所以 $n\le k+1$。

交换 $X\leftrightarrow1-X, U\leftrightarrow V$ 保持该一维空间，故作用为某个非零标量。把交换后的 (2) 与原式比较，得到 $(A-B)(U_*+V_*)=0$。其中 $U_*+V_*\ne0$，因为 $X^M+(1-X)^M-A-B$ 的 $X^{M-1}$ 系数为 $M\ne0$。因此 $n=k+1$ 时必须 $A=B$，即两 cosets 相同。得到同 coset 的 $(M+1)/2$ 和不同 cosets 的 $(M-1)/2$ 上界，也给出 L4 的 $M-1$ 以及 $M\ge5$ 时同 coset 的 $M-2$ 上界。对 $z=0$ 用上面的 $0$ 或 $M$ 分支。这里没有调用未查原文的外部定理。

**[PROVED]** 在一张真正的 first-level $M\times M$ 平面，若 $M+s$ 条 traces 盖满，有 $L_1$ 条满线，余者各至多 $(M+1)/2$ 点，则
$$
 2M^2\le (M-1)L_1+(M+s)(M+1),\qquad
 L_1\ge M-s-\left\lfloor\frac{2s}{M-1}\right\rfloor .
$$
最后一步是对实数下界向上取整。$s>0$ 时该不等式不要求每一步取等。若上界来自上述有限域论证，必须分别且联合双射到 cosets 的笛卡尔积。$p=19$ 的 adverse 在 §8 给出。这里不把 §5.3 用在 $M^j\times M^k$ 全商、低位投影或自行选取的 lift section 上。

## 4　可供 distortion 引用的 row gate 与 CRT escape

**[PROVED]** 设 $I$ 是 $M$ 个互异的、同轴且一级活动的 native primes，$h_x(p)=M m_p, M\nmid m_p h_y(p)$。允许 $I$ 是更大族的子族。给定完整真实的 $y$，将 $p$ 的方程移项并除以 active parity 因子；离散对数或不存在，或唯一给出 $a_p(y)\bmod M m_p$。令 $m_I=\operatorname{lcm}_{p\in I}m_p$。子族 $I$ 在这一行能盖满整个 primary digit 的 base states 恰由下列条件刻画。

1. 全部 logs 存在，且 $r_p=a_p(y)\bmod M$ 构成 $C_M$ 的一个排列。
2. 各 $a_p(y)\bmod m_p$ 两两在 $\gcd(m_p,m_q)$ 上相同。
3. 当前 base 坐标 $x'$ 属于它们合成的类 $R_I(y)\bmod m_I$。

证明：每个 $p$ 只可能供给 digit $r_p$，且仅当第二部分的本地同余在 $x'$ 处满足。覆盖所有 $M$ 个 digit 必须每 prime 供给一个、各不相同。一般化 CRT 的兼容准则可逐素幂证明：选定该素数最大幂对应的 residue，其余较小幂在两两相容时全部等于它的约化，跨不同素数的条件再作互素 CRT。故兼容则得到唯一的类，反之无类。三条件充分性也逐 digit 成立。

**[PROVED]** 若 $I=P$ 是唯一需考虑的 $M$ 个 primes，写 $m=m_I$。每行 $D_y$ 为空或一个上述 cylinder，在完整 prime-to-$M$ base 的均匀测度下 $\mu(D)\le1/m$。设 $A_0,B_0$ 分别为两轴 lower orders 的 lcm。若 $m\nmid A_0$，任一 lower state 在同一真实 $y$ 有 $x',x'+A_0$ 两个 lifts，二者模 $m$ 不同，所以 $K=\varnothing$。有 survivor 时由 (1) 逃逸。若 $m\mid A_0$，同一真实行有两个模 $m$ 不同的 lower survivors，至少一个在 $D$ 外；此判据不要求 $d_p=1$。若 lower targets 全为零，可显式取 $y+c_y/2=0, x+c_x/2=\pm1$ 于各奇周期。若 lower 零等式成立，投影至乘法群的奇阶部分，$y$ 侧为 1，$x$ 侧为 $(b_x^2)^{\pm1}$。这里 $b_x\in\{3,5\}$，任何 inert $q>3$ 均不整除 $b_x^2-1\in\{8,24\}$，故二点均存活。奇 $m>1$ 下两点模 $m$ 不同。

**[PROVED]** 对任意 $M$ 个上述同轴、一级的互异 inert primes，有 $m_I\ge3$。若 $m_I=1$，每个 $p\in I$ 的 $b_x^2$ 的阶都为 $M$，故 $\prod_{p\in I}p\mid b_x^{2M}-1$。又 $p=1+2Mk$，且 $p\equiv3\pmod4$ 强制 $k$ 为正奇数。从小到大 $p_i\ge1+(4i-2)M$。当 $M\ge5$，$p_1p_M\ge11\cdot91>25^2$，另 $M-2$ 项各 $\ge31>25$。因此 $\prod p>25^M\ge b_x^{2M}>b_x^{2M}-1$，矛盾。当 $M=3$，$3^6-1=2^3\cdot7\cdot13, 5^6-1=2^3\cdot3^2\cdot7\cdot31$，最多有一或两个合资格的 $p$。这一步无需存在 lower family。于是 $t=M$ 时，对每个奇素 $M$，若 $\mu(U)>1/3$ 就有逃逸：要么 $D=\varnothing$，要么 $\mu(D)\le1/m\le1/3$。严格不等式不能从这个比较改为非严格不等式。

**[PROVED] 对任意同轴一级子族数的正确推广。** 设 $P'$ 的每个 prime 具有本节的 order 形式，$t'=|P'|$ 任意。固定 $y$，忽略没有 log 的 prime，记 $C_p=\{x':x'\equiv a_p(y)\pmod {m_p}\}$。仅由这个族盖满 active digit 的行截面精确等于
$$
 D_y(P')=\bigcap_{r\in C_M}\ \bigcup_{p:r_p=r} C_p
        =\bigcup_{I}\{x':x'\equiv R_I(y)\pmod {m_I}\}.             \tag{3}
$$
右端只取每个 $r$ 选一个 prime 且 CRT 相容的 $I$。证明：对已给定的 **同一个** $x'$，每个 digit 必须有一个可用 prime。分别选取供给者，得到 $M$ 个互异 witnesses。在第二个集合中反向逐一读取 witnesses 即得覆盖。空的 digit 桶使整截面为空。不同 $x'$ 的 witness 子族可不同。 具体地，若 $m_*=\operatorname{lcm}_{p\in P'}m_p$，一行中可填满的模 $m_*$ 类数至多 $\min(m_*,\sum_I m_*/m_I)$，因为每个非空 cylinder 含恰好 $m_*/m_I$ 个这种类。

在 lower 类 $x'\equiv x_0\bmod A_0$ 内均匀取 lift，单个 $I$ 的 cylinder 与该类不相容时质量为 0，相容时恰为 $\gcd(m_I,A_0)/m_I$。因为所有允许的模 $m_I$ residues 有 $m_I/\gcd(m_I,A_0)$ 个且等频。若这些质量之和小于 1，该行该 lower 类有未被 $P'$ 填满的 lift。如果还有其他类型的 top primes，仍须把它们计入同一点的覆盖测试。对非均匀 distortion measure 可直接使用 (3) 的集合恒等式；数值比例需要相应的条件分布。**单一 $R(y)$、单一 $m\nmid A_0$ 逃逸，只能在一个 cylinder 足以约束所有填满状态时使用。** (3) 没有判定任何新的 $t>M$ 配置。

## 5　同一 lower state 上的 invisible periods 与 resultant

**[PROVED]** 暂取 $t=M$、全 V/H、$m\mid A_0$。固定 $u=(x_0,y_0)$。取 $x(0)\equiv x_0\bmod A_0,\ x(0)\equiv0\bmod M$ 以及 $e\equiv0\bmod A_0,\ e\equiv1\bmod M$，令 $x(r)=x(0)+er,\ y(j)=y_0+B_0j$。于是对每个 $p$，lift 方程是
$$
 U_p g_p^r+Y_p v_p^j=z_p,\quad
 g_p=(b_x^2)^e,\ |g_p|=M,\quad
 v_p=(b_y^2)^{B_0},\ d_p=|v_p|=\frac{h_y(p)}{\gcd(h_y(p),B_0)} .
$$
$U_p=b_x^{c_x}(b_x^2)^{x(0)},\,Y_p=b_y^{c_y}(b_y^2)^{y_0}$ 均非零。令 $d=\operatorname{lcm}_p d_p$。$m_p\mid A_0$ 保证 $r,j$ 枚举了此 state 的所有可见 top 可能性。对一个 $p$，匹配是 $C_{d_p}$ 与 $C_M$ 间的部分一一对应：固定一边，另一边的乘法值唯一。令 $J_p\subseteq C_M$ 为可命中的 $r$，$\tau_{p,r}$ 为相应 $j\bmod d_p$。则
$$
 u\in K \ \Longleftrightarrow\
 \begin{cases}
 |J_p|=d_p&(\text{每个 }p),\\
 \tau_{p,r}\not\equiv\tau_{q,r}\pmod{\gcd(d_p,d_q)}
 &(p\ne q,\ r\in J_p\cap J_q).
 \end{cases}                                                       \tag{4}
$$
第一项等价于每个 $p$ 在每个 $j$ 有线；特别地 $d_p\le M$。第二项按 CRT 等价于无法在同一 $j$ 给出同一 $r$。有 $M$ 个不同截距就填满，反之缺一条或碰撞即留下一个共同未覆盖的 $r$。当各 $d_p=1$，只剩单 state 的排列测试。若 top family 已给而 top targets 尚可选择，在 **一个预先指定的** $u$ 上给每个 $p$ 指派不同 $r_p$，一次性设 $z_p=U_pg_p^{r_p}+Y_p$，确实使 $u\in K$。换 state 时必须沿用原 targets。对于更大系统，(4) 仍可检测一个指定 $M$ 元子族是否独立通过所有 lifts；某子族的失败不能代替全体失败。

**[PROVED]** 在 (4) 成立时，每个 $j$ 的截距排列满足 $\prod_p(Z-r_p(j))=Z^M-Z$ 于 $\mathbb F_M[Z]$，因为两边均为根集恰为 $\mathbb F_M$ 的首一 $M$ 次多项式。若素数 $\ell\mid d$，置 $C=\{p:v_\ell(d_p)=v_\ell(d)\}$。沿 $j\mapsto j+d/\ell$ 的 $\ell$ 步 orbit，$p\notin C$ 不变；$p\in C$ 的 passive term 遍历 $\ell$ 个不同值，从而其截距也互异。每一步未被外部截距占据的位置只有 $|C|$ 个，故 $|C|\ge\ell$。若恰等于 $\ell$，所有 movers 在此 orbit 都遍历同一组 $\ell$ 个位置 $S\subset C_M$。

对每个 mover 分别在本域 $\mathbb F_p$ 计算。$\{U_p g_p^r:r\in S\}=\{z_p-c\eta^i:0\le i<\ell\}$，其中 $c\ne0$，$\eta$ 阶为 $\ell$。所有 $h_y$ 为奇数，故 $\ell$ 为奇数，$\sum_i\eta^i=\sum_i\eta^{2i}=0$。于是这 $\ell$ 个数的一次和为 $\ell z_p$，平方和为 $\ell z_p^2$。消去 $U_p^2$ 得 $F_S(g_p)=0$，其中
$$
 F_S(X)=\ell\sum_{r\in S}X^{2r}-\Bigl(\sum_{r\in S}X^r\Bigr)^2,\qquad 0\le r<M.
$$
因此 $\prod_{p\in C}p$ 整除非零整数 $|\operatorname{Res}(\Phi_M,F_S)|$。细节如下。此 resultant 可定义为乘 $F_S$ 在 $\mathbb Z[X]/(\Phi_M)$ 的整数矩阵行列式。模 $p$ 后，在共同根 $g_p$ 的求值是非零线性泛函，消掉乘法像，因此行列式为零模 $p$。诸 $p$ 互异，故乘积整除。

若整数行列式为零，有共同复根，$\Phi_M=1+X+\cdots+X^{M-1}$ 必整除 $F_S$：将 $X$ 平移 1 后，$\Phi_M(X+1)$ 是首一多项式，所有非首项被 $M$ 整除，常数项为 $M$。任何首一整数非平凡分解模 $M$ 都分解成两个正次单项式，两个常数项都被 $M$ 整除，矛盾；故它在有理数域不可约（首一整数多项式的有理首一因子有整数系数，可由清分母及本原多项式乘积本原得到）。将 $F_S$ 对 $X^M-1$ 取余，次数至多 $M-1$，且仍被 $\Phi_M$ 整除。余式取 $X=1$ 等于 $0$，而 $\Phi_M(1)=M$，故余式恒零。对 $2S=\{2r:r\in S\}$ 之外的每个指数，余式系数是负的有序和表示数，故 $S+S\subseteq2S$。因 $M$ 奇，$|2S|=|S|$，每个 $s+S$ 必等于 $2S$。两个不同 $s$ 的差给出 $S$ 的非零平移对称，素阶加法群中这将强制 $S=C_M$。实际 $1<\ell<M$，因 $\ell$ 整除某个 passive order，$M$ 为最大 order prime 而 $M\nmid d$。矛盾。此式是必要条件，未产生统一的 fixed-$M$ 矛盾。若把它用作其他配置的局部证书，必须有同一组 movers 在完整 orbit 上满足上述排列和基数条件。

**[CONDITIONAL]** 条件为“实际全 V、$t=M=23,\ m\mid A_0$ 的 family 中，若含 $p=31051$ 且 $27\nmid B_0$”。则 $K=\varnothing$。证明：该 prime 的 orders 是 $(5175,27)=(23\cdot225,27)$。$27\nmid B_0$ 使 invisible passive 群含一个阶 3 元 $v$。固定任意 state，取三个实际 lifts，使 passive term 为 $Y,Yv,Yv^2$。若该 prime 在三处都有线，$A_i=z_p-Yv^i$ 均在同一非零 $\mu_{23}$-coset，且 $A_2-A_1=v(A_1-A_0)$。此式的 $A_0$ 表示第零项，此处与 lower period 同名，仅在本式使用。$x=A_1/A_0\in\mu_{23}\setminus\{1\}$，并有 $((1+v)x-v)^{23}=1$。取 $g=9^{225}$；$v=3087,27963$ 两种情形，遍历 $x=g^1,\ldots,g^{22}$ 的 22 个左式减一的乘积均为 $8943\bmod31051$，故每项非零。至少一个实际 lift 缺线，$t=M$ 时 (4) 失败。有 lower survivor 才推出整个系统逃逸。对更大族，可复用这里的单 prime 三相 obstruction，其他 primes 仍可能补线。

**[FINITE COMPUTATION]** 冻结的边界对照取 $c=00,u=(0,0),z_{31051}=2$。对 $19,151$ 各取 target 10，两轴 lower periods 均为 225，$b=0,225,450$ 的 intercepts 为 $0,\varnothing,\varnothing$。再加 $271$ 及 target 10 后，$B_0=675$，因 $27\mid675$，此 state 上该 prime 的全部 lifts 有相同截距 0。程序中用 $a=225j$ 遍历 active digit，这相当于将 $r$ 乘以 $225\bmod23$ 的逆元重新编号；截距零及缺线均保持。这个控制只检验 $31051$ 的作用。代码为 §11 的 native。独立的 resultant 检验又直接枚举 $\mu_{23}$ 的全部 $\binom{23}{3}=1771$ 个无序三元组，均不满足 $3\sum x_i^2=(\sum x_i)^2$。在指数仿射变换 $S\mapsto aS+b,\ a\ne0\bmod23$ 下，$F_{aS+b}(\zeta)=\zeta^{2b}F_S(\zeta^a)$，故在全部 primitive roots 上乘积不变。四个 orbit 代表 $(0,1,2),(0,1,3),(0,1,4),(0,1,5)$ 的大小分别为 253、506、506、506；从整数乘法矩阵算出的 resultant 模 31051 依序为 6560、10846、26911、1798，均非零，且与逐根乘积一致。这是在原报告同一个 prime 上对 §5 系数关系和三相 obstruction 的交叉检验。

## 6　任意 lower family 的可复用行计数

**[PROVED]** 无需假设 top primes 的数目或方向。固定真实行 $y$，lower prime $q$ 的事件或空、或删去唯一 $x=e_q(y)\bmod h_x(q)$。这是 active 轴平方底数有精确阶 $h_x(q)$ 的直接结果。以下两引理只使用这一条件。

**行上的 CRT orbit。** 给定 $m\mid A_0,\ D_0\mid A_0,\ g=m/\gcd(m,D_0)>1$。若一个 $x_*$ 躲开所有 $h_x(q)\mid D_0$ 的事件，且
$$
 \sum_{h_x(q)\nmid D_0}\frac{\gcd(D_0,h_x(q))}{h_x(q)}<1-\frac1g ,
$$
则该行有两个模 $m$ 不同的 survivors。沿 $x=x_*+D_0i$ 的完整 orbit，已躲开的 prime 恒不中。余下每个非空事件与 orbit 不相容时删去零点，相容时删去的比例等于上述分数。幸存比例严格大于 $1/g$，每个可达的模 $m$ 类恰占 $1/g$。两点结论由此成立。

**低位树的精确公式。** 写 $A_0=\ell^h A'$，其中 $\ell$ 为素数，$h\ge1$，$(\ell,A')=1$。在 $s=x\bmod A'$、$v=x\bmod\ell^h$ 的共同 CRT 坐标下写 $h_x(q)=\ell^{k_q}u_q$。每个非空、$k_q=0$ 的事件删除满足 $s=e_q\bmod u_q$ 的整格；记其余格为 $C_y$。对每个 $s\in C_y$ 只收集同余相容的 $k_q>0$ 事件，其在 $v$ 上各删一个低位 prefix。去掉重复及被更短 prefix 包含的项，所得 $P_y(s)$ 两两无交（两个 prime-power 同余类若相交必嵌套）。于是首位 $r\bmod\ell$ 中的 survivor 数精确为
$$
 N_y(r)=\sum_{s\in C_y}\left[\ell^{h-1}-
  \sum_{\substack{(v,k)\in P_y(s)\\v\equiv r\bmod\ell}}\ell^{h-k}\right].
$$
两个数 $N_y(r)$ 为正就有两个不同首位的真实点，反向也成立；$\ell\mid m$ 时它们模 $m$ 也不同。只用一个 $\ell$ 失败不能推得 $u\in K$，两个模 $m$ 不同的 residues 甚至可以有相同的模 $\ell$ 首位。若只保留深度而允许一个 cell 内任意放置，按大小递减排列 $\ell^{h-k}$ 个叶子的块，在低位优先的叶序上连续排放。每个先前块的长度均为当前块大小的倍数，故起点对齐；$(\ell-1)\ell^{h-1}$ 这个目标长度也是每个块大小的倍数，总容量足够时可正好铺到边界。这个 order-only 结论只涉及一个 cell，未指定同一 prime 在其他行的 targets。

## 7　九素数与十素数的全称命题

**[PROVED] 九素数。** 令 $x=b,y=a$。lower primes 顺序为 $11,71,7,19,5167,163,271,1171,169831$，对应 $h_x=(5,5,3,9,9,27,27,45,45)$，$h_y=(5,35,3,9,369,81,15,117,9435)$。对 **每个** parity、**每份**固定 targets、**每条**真实行，模 135 的 $b$ 至少有 24 个 survivors，且至少分属两个模 3 类。证明：按 $s=b\bmod5$ 把行分成五个 cell，每个可含 $27$ 个 $b\bmod27$。前两 primes 至多删两整格。两个周期 45 的 mixed primes 各至多触及一格，至少有一个保留格全不受二者影响。在任何保留格里，五个 pure primes 最多删 $9+3+3+1+1=17$ 点，至少剩 10；一个模 3 类只能装 9。在所有保留格上，mixed primes 各再删至多 3 点，故总下界 $3\cdot10-2\cdot3=24$。这同时证明了两个断言。取 $m=3$ 时 §6 的 scalar criterion 仅须考察 $D_0=1,5$，其和为 $29/27,23/27$，均 $\ge2/3$，说明单行树证书在此例确有额外判别力。

**[PROVED] 十素数。** 添加 $487$，$(h_y,h_x)=(243,27)$。按同一方式找一个不受两个 mixed primes 影响的保留格。在这个格里，六个 pure primes 总容量是 18。如果该行只剩一个首位类，另两个类的 18 个点必须全删，所以六个事件均非空、互不重叠，且正好铺满这 18 点。7 占整类；19、5167 在另一个首位类中各占一个不同的模 9 子类；163、271、487 恰占剩下子类的三个模 27 residues。反过来，此形状使所有格的 survivors 都局限在余下首位类，而且干净格确实保留该类九点。整行完全没有 survivor 的情形也由此格排除。

$B_9=950453595,\ B_{10}=2851360785,\ J=B_{10}/123=23181795$。固定 $a_*\bmod J$，只变动同一个 $j$，取 $a=a_*+Jj,\ j\bmod123$。$h_y/\gcd(h_y,J)$ 按十个 primes 的原顺序为 $(1,1,1,1,41,1,1,1,1,3)$。若四个固定 pure primes 的行为允许坏行，163、271 必须占同一模 9 子类中两个不同的模 27 residues，故 487 所需命中的第三个 residue 唯一。19 删去同首位类中另一模 9 子类，便也唯一决定 5167 所需的模 9 residue。7 必须占不同首位类。若固定信息不合这些要求，整组无坏行。对指定的 $b$，$3^{c_1}9^{a_*+Jj}=z_p-5^{c_2}25^b$ 至多指定一个 $j$ 类，分别模 41 和模 3。两约束必须由 **同一个** $j$ 满足，故坏行至多一个模 123。这证明每一组至少 122 条行都各有两个不同模 3 的 survivors。固定 targets、$a_*$ 均任意。

**[FINITE COMPUTATION]** 九素数回放用 $c=00$，依序 $r=(0,1,0,1,4,7,16,7,43)$，$z_q=1+25^{r_q}\bmod q$。$a=0$ 有 28 个 survivors，主类 $b=2\bmod3$ 外仅 $b=79$。将末两 residues 改为 2、38 则有 24 个。原九组加 $487,r=25,z_{487}=61$，行 0 有 27 个且全在同一类。$a_*=0$ 的 123 行中，5167 的必要命中给 $j=0,41,82$，487 给 $j=0\bmod3$，仅 $j=0$ 失败。故“十组每一行都好”为 FALSE。独立验证器另枚举含空事件的全部 313,600 种五个 pure 行事件形状和 8,780,800 种六个 pure 形状，确认后者恰 216 种能把干净格限制在一类；每一种都满足上述两个唯一指定 residue 的必要条件。这个枚举是 **一行的 residue 形状**，跨行的全称结论由上一段的固定-target 证明给出。对指定十组 targets 还核了全部 49,815 个 pure 行相位，只有 $a=0\bmod49815$ 被限制在一类；因为 $\gcd(J,49815)=405$，405 种不同的分组投影都符合每组至多一条。代码为 panels、shape、groups。

**[CONDITIONAL]** 冻结 top 应用的条件为“实际全 H、$t=M$ 的 top family，与上述 lower family 互不重复，且 $d_p=1$ 对每个 active 成立，$3\mid m\mid A_0=135$”；lower family 恰为所述九组或十组。由 $B_9=3^4\cdot5\cdot7\cdot13\cdot17\cdot37\cdot41,\ B_{10}=3B_9$，表内最大的 order prime 为 41，因此还需 $M>41$ 才能作为这个分层中的 lower family。取一条 good row 得两个不同模 3 因而不同模 $m$ 的 survivors，§4 给出共同逃逸。证明这最后一步不需要 $d_p=1$，冻结端点保留它。未构造满足这些 orders 的真实 top family。加其他 lower targets 可能删去所用两点。

## 8　十八素数、sharp unions 与原生坐标的 adverse controls

**[PROVED] 十八素数的全称密度界。** 素数、两轴 orders、原行 residues 完整列于 §11 代码的 P18。两轴共同周期为 $A=19554315445665,\ B=315$。对所有 parity 和每份固定 targets，
$$
 \mu(S_{18})\ge\sigma=\frac{26090215879394}{76044560066475}
 =\frac13+\frac{247343063523}{25348186688825}>\frac13 .
$$
这里 $S_{18}$ 表示这 18 个 prime 的全商 survivor 集。以下重建原来的保守分数。

在 $p=7,19,43$，两轴各遍历全部非零平方的一个 coset，令其二次特征符号为 $s,t$，$\chi(0)=0$。$z\ne0$ 时有序解数为 $[p-2-(s+t)\chi(z)+st]/4$。事实上在 $x\ne0,z$ 上展开 $(1+s\chi(x))(1+t\chi(z-x))/4$。两个线性特征和都是 $-\chi(z)$，而 $\sum_x\chi(x(z-x))=1$：用 $T=2x-z$ 及 $\chi(-1)=-1$，再数 $(T-v)(T+v)=z^2$ 的 $p-1$ 组解，得 $\sum_T\chi(T^2-z^2)=-1$。

令 $u=a+c_1/2,\ v=b+c_2/2$，各奇数 order 下取值。非空零线的斜率满足 $u=2v\bmod3,\ u=4v\bmod9,\ u=4v\bmod21$，依次使用 $25=9^2,9^4,9^4$ 在三域的等式和 §3 的零目标论证。分三种情况：

1. 7 未给完整零线时，三者 union 至多 $2/9+1/9+1/21=8/21$。
2. 7 给零线且 19 未给时，19 最多 $5/81$。43 若给零线，它与 7 的斜率模 3 不同，故只有 $2/3$ 的 43 零线能新增；若给非零 fibre，则由特征式最多 $11/441\le2/63$。总界为 $1/3+5/81+2/63=242/567$。
3. 7、19 都给零线只可能在 $c=10$（分别检验 $\chi(3),\chi(5)$）。两线在 19 的 9 个参数中相交 3 个，故并的比例为 $1/3+1/9-1/27=11/27$。在 43 的零线上，要避开 7，需 $v\not\equiv0\bmod3$；对每个这样的 $v$，提升到模 9 的 $u$ 有三个相容值，两个避开 19。因此 43 新增至多 $(1/21)(2/3)^2=4/189$。若 $z_{43}\ne0$，在此 parity 两 cosets 异号，至多 $10/441$。

三个上界统一可取 $569/1323=11/27+10/441$。11 的轴周期均为 5，和三组的共同周期 63 互素。11 中 3、5 都是平方，零目标没有解，非零最多 3 个模 $5\times5$ 的格点（同一特征公式适用）。CRT 因此给四组后至少 $(1-569/1323)(22/25)$ 的 survivor 比例。任意其余 prime 的全商质量至多 $1/\max(h_3,h_5)$：固定短轴后，长轴至多一个解。14 项和恰为 $3098101241374/19554315445665$；从前式减去即得 $\sigma$。只有模 5 与模 63 的独立性被用到。14 个 tail events 只做 union bound。若这整个 18-prime panel 要置于指定 $M$ 以下，需 $M>181$；因为 $A=3^3\cdot5\cdot7\cdot11\cdot13\cdot17\cdot31\cdot37\cdot41\cdot181$，$B=315$。不要把九／十组的界 $M>41$ 移到这里。

对行取平均，某条固定 $a$ 的行至少 $\lceil B\sigma\rceil=109$ 点，某条固定 $b$ 的行至少 $\lceil A\sigma\rceil=6708912654702$ 点；任一对应周期的非平凡模 $m$ 类至多 $105$ 和 $6518105148555$ 点，两条行可不同。若原 18 个 targets 取 $z_q=1+25^{r_q}$，$c=00$ 的 $a=0$ 行全盖。只改 $z_{23311}=10$，行 0 恰剩 $b=274\bmod315$；相邻行 1 恰剩 $9\nmid b$ 的 280 点。对任何指定的 $(a_*,b_*)$ 和 parity，将已改 targets 一次性换成
$$
 z'_q=3^{c_1}9^{a_*}+5^{c_2}25^{b_*-274}(z_q-1)\pmod q .
$$
在该行，对 $z'_q$ 的命中等价于原 00 行在 $b-(b_*-274)$ 处命中原 $z_q$，故 singleton 平移到所指位置。每次构造是一份新的固定实例。

**[FINITE COMPUTATION] 小组的所有固定 targets。** 三组是 $7,19,43$；四组加入 11；五组再加 31。三组有 $63^2=3969$ 个原生点，四、五组有 $315^2=99225$ 个原生点。下表是每个 parity 对所有 targets 的最大 union 分子。

| parity | 三组 /3969 | 四组 /99225 | 五组 /99225 |
|---|---:|---:|---:|
| 00 | 1205 | 38417 | 43790 |
| 01 | 1673 | 48713 | 52878 |
| 10 | 1701 | 49329 | 53739 |
| 11 | 1398 | 42663 | 48657 |

三组全局最大 $3/7$，唯一在 $c=10$ 且 targets 全零达到。四组全局最大 $87/175$；五组全局最大 $853/1575$，唯一在 $c=10$、以 $(7,11,19,31,43)$ 为序取 $(0,6,0,23,0)$ 达到。

候选的 CRT 压缩也成立。固定一个 $(a,b)\bmod3$ cell，7、19、43 的当地命中数为 $i,j,k$ 时，三组未覆盖数是 $W=(1-i)(9-j)(49-k)$。此处 9 是两轴各三种模 9 的 lifts，49 是两轴各七种模 21 的 lifts；固定模 3 后它们按 CRT 作笛卡尔积。11 在模 5 的每个命中 $a$ 上有唯一 $b$，这些 $a$ 集为 $I$。31 的 $h_3=15,h_5=3$，在所选 cell 至多指定一个 $a\bmod5$ 值 $v$；若存在，模 5 的未覆盖数为 $25-|I|-(5-\mathbf1_{v\in I})$，否则为 $25-|I|$。逐 cell 乘 $W$ 再求和恰给全商未覆盖数，labels 在各 cell 一致。

独立程序 sharp 逐点建立每个 prime、每个原始 target 的整张 $315\times315$ bit mask，不合并 profiles。对每个 parity 枚举 $7\cdot11\cdot19\cdot31\cdot43=1950179$ 个五元组，四个 parity 共 7,800,716 个；直接用按位并集的置位数计数。三组及四组同时取极值，三组从 $315^2$ 约回 $63^2$ 要除以 25。四个 parity 下三组取等数依序为 $42,3,1,14$，五组为 $21,18,1,7$。原始 replay 与本实现全表一致。

两项手算 cross-check 也通过。7 无零线时，四组加 31 至多 $8/21+(1-8/21)(3/25)+1/15=274/525$。7 给零线时，它在 $c=01,10$ 均为 $a=1+2b\bmod3$。31 中 $c=01$ 的三点 labels $2,10,19$ 各与此线交一点；$c=10$ 的三点 labels $0,16,18,28$ 各交 $3,2,2,2$ 点；其余 labels 自身至多两点。因此 31 新增至多 $2/45$，有 $87/175+2/45=853/1575$。对 $c=10$ 的 43 非零 fibres，$(z,u,v)=(1,1,17),(9,9,0),(38,12,9)$ 满足 $9^{4v}-9^u=z,\ u=2v\bmod3$。平移两指数同乘以 $\mu_7=\langle9^3\rangle$ 中的一个元素，模 3 关系保留；交换两项后新指数满足 $u'=4v,\ v'=4^{-1}u\bmod21$，从 $u=2v\bmod3$ 得 $u'=2v'\bmod3$。取负与同乘得到三个 $\pm\mu_7$ cosets，正好遍历 42 个非零 labels。这使 43 的 10 个点至少一个落在 7 的线上，新增至多 $9/441<4/189$。于是三组两个零线时最多 $11/27+4/189=3/7$；前两种情况的界均严格更小。§11 的 phase 检验了这些具体相位。

**[FINITE COMPUTATION] P-proj 及子格 controls。** $p=19,c=00,z=2$ 的全部点为 $(0,0),(2,8),(5,5),(7,2),(8,4)$。整商是 5 点，模 3 投影是 4 点，选取 $\{0,7,8\}\times\{0,4,2\}$ 的 section 有 3 点，真实块 $a=b=2\bmod3$ 有 2 点。$p=31,c=00,z=2$ 的原生点为 $(0,0),(6,1),(8,2)$，投影为 $(0,0),(0,1),(2,2)$。7 在这三格上的输出集合为 $\{2,5,6\}$；对每格的 $a+3j$、$0\le j<3$，19 的三个输出两两不同。故一个固定的 $z_7$ 至多击中一格，余格上的一个固定 $z_{19}$ 无法全取三个 lifts。

对 $P=(11,31,71,211,331)$ 固定 targets $(2,9,55,72,324)$，$c=00$。在 $(a,b)=(231i,385j)$ 上，与 lower $(7,43)$ 的 targets $(5,7)$ 一起，实际子商是 $5\times3$，只在 $j=0$ lower 缺席，而此时恰有一个 upper 命中。改用 $(77i,1155j)$ 与 lower targets $(5,37)$，子商是 $15\times1$，在 $i=0\bmod3$ lower 缺席而 upper 恰命中一次。在完整商的同一点 $(1,0)$，每个 prime 的输出是整数 10 的约化，避开全部指定 targets。代码 native 独立由各个 step 的 order 求出两个子商大小，并逐点检验。另有一个归档时容易混淆的区别：原商是 $1155^2$，$1155=3\cdot5\cdot7\cdot11$，331 的 orders 为 $(165,165)$。按“最大 order prime”定义，原商的 $M=11$，只有 331 到顶；候选中那五个指定的 upper primes 是针对因子 5 或变步长子格来分的组。完整枚举两份原生 targets 分别有 810195 和 804994 个共同 survivors。代码 layers 分别沿 11 和 5 分解全部原商，两组 targets 在两种分解中都得到 $D=K=\varnothing$。因此两个正向子格铺法均不能作为原商 $t=M=5$ 的 tiling witness。

## 9　逐项判决与不能越过的边界

| 候选的断言或步骤 | P00 tag | 本次判决及所据章节 |
|---|---|---|
| 完整商上 ACP、$U\subseteq D$、$S_L\subseteq K$ 等价；任意 $t$ | PROVED | VERIFIED / ACCEPT，§2。空 survivor 情形单列。 |
| 只有 $t=M$ 和 lower survivor 便强制全 V/H 的简写 | NEGATIVE STRUCTURAL | FALSE / REJECT 此读法。取附件内的 $T=\{7,19,163\}$，两轴 orders 为 $(3,3),(9,9),(81,27)$，故 $M=t=3$，lower 为空族且有 survivor，三者均双轴活动。在真实满层前提下的正确版本 ACCEPT，§§1–3。 |
| 质量等号、Theorem F、S 共点、高阶和混合方向排除 | PROVED | VERIFIED / ACCEPT，§§2–3。共点使用同一 parity 与绝对 primary digits。 |
| 固定行唯一类、$m\ge3$、两种 CRT escape、零 lower targets 的两点 | PROVED | VERIFIED / ACCEPT，§4。$m_I=1$ 的乘积反证独立于 lower。 |
| invisible periods、碰撞、单 state 排列、movers 和 resultant | PROVED | VERIFIED / ACCEPT，§5。二次幂和使用奇素 $\ell$，resultant 对每个 $p$ 分别约化。 |
| $31051$ 的三相 obstruction | CONDITIONAL | VERIFIED / ACCEPT 给定 family 的蕴含，§5。数值 witness 不能补上实际 top family 的存在性。 |
| 行 orbit、prefix 树公式与单格自由放置 | PROVED | VERIFIED / ACCEPT，§6。树公式与 orbit 引理可独立于 $t$ 引用。 |
| 18 primes 对所有 targets 的密度、两方向的存在性、singleton 的平移 | PROVED | VERIFIED / ACCEPT，§8。两个方向的存在性可由不同的行见证；行样例是指定 targets 的有限事实。 |
| 三、四、五组 sharp 值及全局唯一 labels；R1–R5 所列固定 controls | FINITE COMPUTATION | VERIFIED / ACCEPT，§§5、7、8、11。区分全 targets、一个组和全部行相位的不同枚举范围。 |
| 指定行总有两类 survivors；十素数对每份 targets 每条行都好 | FINITE COMPUTATION | FALSE / REJECT，分别由 18-prime singleton、10-prime 的 $a=0$ 坏行推翻。原候选已将两条标为 adverse。 |
| 九素数每行、十素数每组的全称定理 | PROVED | VERIFIED / ACCEPT，§7。保证来自对任意 targets 的证明。 |
| 九／十组 top 应用和 $M>41$ | CONDITIONAL | VERIFIED / ACCEPT，§7。$d_p=1$ 属于冻结端点的额外假设；$M>41$ 只是必要条件。 |
| 两点受保护仍可降低总体密度，order support 可变 | NEGATIVE STRUCTURAL | VERIFIED / ACCEPT，见本节下段。对预先固定 $M$ 的加强版 UNJUSTIFIED。 |
| §5.3 满线数、SC transport 的适用域 | PROVED | VERIFIED / ACCEPT，§3。放到投影或任意 section 的推广 FALSE，见 §8。 |
| Proposition H 排除任意 second moment 或适应 targets 的证明的强读法 | UNRESOLVED | FIXABLE / ACCEPT WITH CORRECTIONS 的是关于方法适用范围的措辞。H 只给固定 measure 的 $\sum_p\max_z\mu(F_p(z))\ge\sum_p1/p$；从此断言推出一般二阶或 adaptive 方法不可能是 UNJUSTIFIED。 |
| 历史 ACP §4 具名 23-line 实例、frontier 的 7/43 之 15、267 标签 | UNRESOLVED | UNVERIFIED AT SOURCE，所附 Python 没有这两项历史原件的完整输入；未据此证明任何正结论。固定一个已有全同轴 top 族可在一个 state 选择截距排列的抽象构造，已由 §5 直接证明。 |
| 任意 fixed-$M$ lower family；从单个 parity 反推 genuine zero | UNRESOLVED | UNJUSTIFIED。缺跨真实 lower states 的证明；P1 历史记录作 forward implication 使用。 |

**[NEGATIVE STRUCTURAL] 两点保护与密度。** 固定一个 parity 和同一行两个实际整数点，起始 lower family 取空或要求两点原已存活。若当前 survivor 密度 $\delta\ge1/3$，引入一个未用的 inert $q$，其中 $H_q=\max(h_3,h_5)\ge12$。把旧集合拉回到扩大后的完整商不改密度。两点仅禁止至多两个 labels，各 label 质量至多 $1/H_q$。其余 labels 中可删的 survivor 质量之和 $\ge\delta-2/H_q\ge1/6$，故至少一项 $\ge1/(6q)$；固定此 label 可保住两点。$H_q<12$ 的 $q$ 只可能整除 $\prod_{k=1}^{11}(9^k-1)$，仅有限个。

为核验只在不限定 order support 时用到的发散性，取实数 $s>1$。由绝对收敛和唯一分解展开 Euler products，
$$
 \log\zeta(s)-\log L(s,\chi_4)
 =2\sum_{q\equiv3(4)}q^{-s}+R(s),\quad 0\le R(s)\le\log2+2 .
$$
素数 2 的项 $\le\log2$；奇素数较高项至多 $2\sum_{n\ge2}\sum_{j\ge3}n^{-j}\le2\sum_{n\ge2}1/[n(n-1)]=2$。交错级数给 $2/3\le1-3^{-s}\le L(s,\chi_4)\le1$，而 $\zeta(s)\ge1/(s-1)$。因此 $\sum_{q\equiv3(4)}1/q$ 发散，删去有限项仍发散。密度若一直 $\ge1/3$，累计扣除的质量最终超过 1，矛盾。每个新 $q$ 的 target 只固定一次，两点一直保有。这一存在性结果没有把超过某个未知 onset 的估计接到有限头部。它不保证所用 $q$ 的全部 order primes 小于一个预先指定的 $M$。**没有得到固定 $M$ 的 density adverse。**

## 10　给 DESCENT 的结论与给 distortion 的引用范围

**[PROVED]** 除 (1)、(3) 外，(4) 的计数版本也可在任意同轴一级 family 上使用。设该族有任意个 primes，$m=\operatorname{lcm}_p m_p\mid A_0$，仍取 §5 的同一 $u$、$d$ 和部分匹配。对每个 $r$ 定义
$$
 H_{p,r}=\{j\bmod d:j\equiv\tau_{p,r}\pmod{d_p}\},
$$
不存在 $\tau_{p,r}$ 时取空集。则该族盖满 $u$ 的所有 lifts，充要条件是 **每一个** $r$ 都有 $\bigcup_p H_{p,r}=C_d$。这是逐对 $(j,r)$ 代入原等式。若某个 $r$ 满足 $\sum_{p:r\in J_p}1/d_p<1$，该 digit 一定有未命中的 $j$；在 $u\in S_L$ 且这已包括全部 top events 时即得 common escape。只有供应者恰好饱和时，一次缺线或碰撞才必然漏点。这里记录的是 B0 引理的有效适用范围。

| 可单独引用的结论 | 需要保留的条件 |
|---|---|
| 完整 lift 等价式、单 trace 质量界、L3 两版 | §2；分轴 L3 的私有点论证用 inclusion-minimal cover。 |
| $M$ 条局部 traces 的等号分类、native S 共点、$M+s$ 容量计数 | §3；等号分类可用于更大族中的饱和子族。共点须使用绝对 digits，半阶界须在真实独立的 terminal block。 |
| 每行 CRT cylinder、$m_I\ge3$、来自 invisible $x$ 的逃逸 | §4；每个 $M$ 元 transversal 有自己的 $R_I,m_I$。多于一个 transversal 时用 (3)，uniform 比例须指明 measure。 |
| passive invisible classes、三相 obstruction、mover 轨道和系数式 | §§5、10；一般族用同一 $j$ 的 union，resultant 须有同一 orbit 上的精确排列。 |
| row orbit、全零 lower 两点、prefix 树、指定 panels 的行与密度界 | §§4、6–9；这些是 lower-side 结论。将它们用于逃逸须另接真实的 top 约束。 |

**[UNRESOLVED] B1 判断。** 在 $t=M$、全 V/H、$m\mid A_0$、各 $d_p=1$ 的端点，$K$ 可直接在 lower 商上逐行读取。对给定 $u=(x_0,y_0)$，所有 active 在该 state 看到的 prime-to-$M$ 坐标已经确定，只需测试其有效性及截距排列。尤其每个 $y_0$ 的 $K$ 只是空集或一个模 $m$ 类，但这个类可以随 $y_0$ 改变。一旦 $S_L\ne\varnothing$，证明某条实际行出现两个不同模 $m$ 的 survivors 是充分条件；直接证明一个单独 survivor 落在错误的 residue 或所在行排列失败也足够。18-prime 例允许预先指定行只留一点；单个 state 又可由已给 top 族选择 targets 实现排列。九、十素数证明使用的干净模 5 cell 与紧容量依赖完整的 lower 名单，添加 primes 后没有可用的保留定理。故 B1 目前没有可直接完成的一步。它需要对任意 lower family 的跨行约束，或使用同一份 top targets 的跨行不相容性。没有提出一个实际 fixed-$M$ counterexample。DESCENT 状态建议 PARTIAL；B0 的 referee 任务已完成。

本次只审 N2a 和上表中由其证明直接抽取的引理。未增加轮次、开展 B1/B2 搜索、改变目标或提出 manuscript 升级。没有触发冻结结果错误的停止条件。单个 parity 的覆盖没有被用于反推 genuine finite zero，A303656 的整数表示与几乎处处表示均未由 B0 判定。

## 11　回放、代码与计时

独立验证器以整数幂轨道、集合、bit masks、整数矩阵与有理分数计算，Python 3.10 或更高版本，运行时无需第三方程序包。下面两条命令分别回放附件和本次独立实现；保留 assertions。使用原始上传文件名的 shell 示例为

~~~bash
python3 -S 'n2a_replay(1).py' all
python3 -S b0_verify.py all --reference 'fibrekit(3).py'
~~~

单独下载本次代码，运行 `python3 -S b0_verify.py all` 即可自行验证全部计算；可选 `--reference` 额外比对附件的 native 定义。独立实现没有 import 候选 replay。18-prime 的巨大二维商通过证明和精确分解处理；只对明确列出的行做直接行扫描。九／十组枚举中的空事件是一个独立形状。原生全商与受限子商、原始 target labels 与压缩 profiles 分别计数。

| 项目 | 本次记录 |
|---|---|
| 冻结原程序 | CPython 3.12.16，退出码 0，进程墙钟 0.255385 秒。 |
| 最终独立程序（含 reference 比对） | CPython 3.12.16，退出码 0，进程墙钟 30.029125 秒，其中五组的全 targets 枚举 27.448702 秒。以上为这两次指定命令的耗时，分别记录；开发期间的重跑不叠加为研究时间。 |
| 实质审稿的外部可见记录区间 | 2026-12-07 07:16:08 至 07:35:25 UTC，共 19 分 17 秒，含阅读、证明、运行及审稿文本核验。随后的交付操作未计入。 |
| 净时长与平台限制 | 没有可独立核验的净思考计时器，本次未达到 90 分钟的可观察目标。没有观察到一个强制 90 分钟的运行上限。依冻结范围完成审稿，没有用等待、其他轮次、历史 N2a 的 37:56 或证书时间叠加补足时长。原始论文和未附历史文件受本轮禁止浏览的限制。 |

输入字节的 SHA-256：N2a card 为 `1a6a53cdd23a4f54de63bd9ddafb654dc1e600fb25e759842e8394266c2c7935`，report 为 `f396b995f292ea313cd15d2f4f8617a479fe54b32d573e91302f3bea8c65cc7a`，原 replay 为 `308b607019a92fbd90a9e534e086c7d2135f4b9e1af2017cd07860343ce8a57f`，本轮 assembled prompt 为 `744e10370040c4a8214122a495f793960ae85f1bb3cefa2c3eeaac09e1882212`。下列独立程序的 SHA-256 为 `5062408a7a737a028f8da66cb8de1354ef4b87cab91609a1d0c2f632dcf3a610`。

~~~python
#!/usr/bin/env python3
"""A303656 W4 R01 S5. Frozen B0 referee. Python 3.10+, standard library only.
python3 -S b0_verify.py all
No files, third-party modules or network are needed. 'sharp' is the slow part.
"""
import argparse
from fractions import Fraction as F
from itertools import product
from math import ceil, gcd, isqrt, lcm, prod
from time import perf_counter

# Fixed data transcribed from the candidate. Final columns are row-0 residues.
P18 = ((7,3,3,0),(11,5,5,3),(19,9,9,7),(31,15,3,2),(43,21,21,7),
       (71,35,5,1),(127,63,21,4),(211,105,35,22),(379,189,21,19),
       (631,315,35,15),(883,63,63,31),(1171,117,45,34),(5167,369,9,1),
       (7603,3801,21,16),(19531,3255,7,6),(23311,11655,315,274),
       (34651,693,315,314),(169831,9435,45,20))
P10 = ((11,5,5,0),(71,35,5,1),(7,3,3,0),(19,9,9,1),(5167,369,9,4),
       (163,81,27,7),(271,15,27,16),(1171,117,45,7),(169831,9435,45,43),
       (487,243,27,25))
CLASSES = tuple(product(range(2),repeat=2))

def prime(p):
    return p >= 2 and all(p % d for d in range(2,isqrt(p)+1))

def orbit(g,p):
    values = [1]
    v = g % p
    while v != 1:
        values.append(v)
        v = v*g % p
    return values

def val(p,c,a,b):
    return (3**c[0]*pow(9,a,p) + 5**c[1]*pow(25,b,p)) % p

def labels(data):
    return {p:val(p,(0,0),0,r) for p,_,_,r in data}

def survivors(data,c,z,a):
    """Strike one progression for each prime using its full discrete-log table."""
    length = lcm(*(v for _,_,v,_ in data))
    keep = set(range(length))
    for p,_,_,_ in data:
        offset = (z[p]-3**c[0]*pow(9,a,p)) % p
        lookup = {5**c[1]*v % p:i for i,v in enumerate(orbit(25,p))}
        if offset in lookup:
            keep.difference_update(range(lookup[offset],length,len(lookup)))
    return keep

def native():
    for p,h,k,*_ in (*P18,*P10,(31051,5175,27),(151,25,75)):
        assert prime(p) and p%4==3 and p>3
        assert (len(orbit(9,p)),len(orbit(25,p)))==(h,k)
    a = {(i,j) for i,j in product(range(9),repeat=2) if val(19,(0,0),i,j)==2}
    assert (len(a),len({(i%3,j%3) for i,j in a}),
            len(a & set(product((0,7,8),(0,4,2)))),
            sum(i%3==j%3==2 for i,j in a)) == (5,4,3,2)
    pts = {(i%3,j) for i,j in product(range(15),range(3)) if val(31,(0,0),i,j)==2}
    assert pts=={(0,0),(0,1),(2,2)}
    assert {val(7,(0,0),i,j) for i,j in pts}=={2,5,6}
    assert all(len({val(19,(0,0),i+3*d,j) for d in range(3)})==3 for i,j in pts)
    top = {11:2,31:9,71:55,211:72,331:324}
    for da,db,lo,size in [(231,385,{7:5,43:7},(5,3)),(77,1155,{7:5,43:37},(15,1))]:
        all_p = list(top)+list(lo)
        period = tuple(lcm(*(len(orbit(g,p))//gcd(len(orbit(g,p)),d) for p in all_p))
                       for g,d in ((9,da),(25,db)))
        assert period==size
        for i,j in product(range(size[0]),range(size[1])):
            low = any(val(p,(0,0),da*i,db*j)==z for p,z in lo.items())
            assert (not low) == (j==0 if size==(5,3) else i%3==0)
            if not low:
                assert sum(val(p,(0,0),da*i,db*j)==z for p,z in top.items())==1
        assert all(val(p,(0,0),1,0)!=z for p,z in (top|lo).items())
    p=31051
    H=orbit(pow(9,225,p),p)
    assert len(H)==23
    vset={v for v in orbit(25,p) if v!=1 and pow(v,3,p)==1}
    assert vset=={3087,27963}
    for v in vset:
        factors=[(pow((1+v)*h-v,23,p)-1)%p for h in H if h!=1]
        assert all(factors) and prod(factors)%p==8943
    for b_list,want in [((0,225,450),[[0],[],[]]),((0,675,1350),[[0],[0],[0]])]:
        assert [[r for r in range(23) if val(p,(0,0),225*r,b)==2] for b in b_list]==want
    assert all(val(q,(0,0),0,0)!=10 for q in (19,151,271))
    assert 3**6-1==2**3*7*13 and 5**6-1==2**3*3**2*7*31
    print('native: orders, P-proj 5/4/3/2, p31, both subgrids, p31051, M=3 OK')

def native_layers():
    """Compare full native fibres with both frozen R1 restricted grids.
    Project actual integer indices, keeping precisely the complete primary factor.
    """
    top={11:2,31:9,71:55,211:72,331:324}
    pset=(*top,7,43)
    powers={p:(orbit(9,p),orbit(25,p)) for p in pset}
    A,B=(lcm(*(len(pair[i]) for pair in powers.values())) for i in (0,1))
    assert A==B==1155 and (len(powers[331][0]),len(powers[331][1]))==(165,165)
    assert A==3*5*7*11
    # A row is stored as a bit mask in the *unpermuted* native b-coordinate.
    def hit_rows(p,z):
        aa,bb=powers[p]
        lookup={v:i for i,v in enumerate(bb)}
        b_masks=[sum(1<<i for i in range(k,B,len(bb))) for k in range(len(bb))]
        out=[]
        for x in aa:
            k=lookup.get((z-x)%p)
            out.append(0 if k is None else b_masks[k])
        return out
    whole=(1<<B)-1
    for z43 in (7,37):
        targets=top|{7:5,43:z43}
        hits={p:hit_rows(p,z) for p,z in targets.items()}
        for ell in (11,5):
            active={p for p,ab in powers.items() if any(len(o)%ell==0 for o in ab)}
            assert active==({331} if ell==11 else set(top))
            lo=set(pset)-active
            n=A//ell
            lower_A,lower_B=(lcm(*(len(powers[p][axis]) for p in lo)) for axis in (0,1))
            def projected(a,primes):
                mask=0
                for p in primes:
                    mask|=hits[p][a%len(hits[p])]
                return mask
            # Intersect all b-lifts to mark which prime-to-ell b-states fill.
            complete_b=[]
            for a0 in range(n):
                combined=whole
                for a in range(a0,A,n):
                    combined &= projected(a,active)
                bits=(1<<n)-1
                for k in range(ell):
                    bits &= combined>>(n*k)
                complete_b.append(bits)
            # The E to E_L projection is tested explicitly on its full fibres.
            D={(i,j) for i in range(n) for j in range(n) if (complete_b[i]>>j)&1}
            assert not D
            lower_surv={(i,j) for i in range(lower_A) for j in range(lower_B)
                        if not (projected(i,lo)>>j)&1}
            K={(i,j) for i in range(lower_A) for j in range(lower_B)
               if all((a,b) in D for a in range(i,n,lower_A) for b in range(j,n,lower_B))}
            escaped=sum((whole^projected(a,pset)).bit_count() for a in range(A))
            assert (escaped==0)==(lower_surv<=K)
            assert escaped>0 and (1%lower_A,0) in lower_surv and not K
            print('R1 native:',z43,'factor',ell,'D/K empty, survivors',escaped)


def resultant_check():
    """Independently verify the frozen p=31051 three-phase obstruction in
    the group ring (integer resultants), without its supplied product 8943."""
    from itertools import combinations
    M,p=23,31051
    H=orbit(pow(9,225,p),p)
    subsets=set(combinations(range(M),3))
    representatives=[]
    while subsets:
        S=min(subsets)
        family={tuple(sorted((a*r+b)%M for r in S))
                for a in range(1,M) for b in range(M)}
        assert family<=subsets
        subsets.difference_update(family)
        # Multiplication by F_S in Z[X]/Phi_23, with columns X^j F_S.
        poly=[0]*M
        for i in S:
            poly[(2*i)%M]+=3
            for j in S:
                poly[(i+j)%M]-=1
        matrix=[]
        for i in range(M-1):
            matrix.append([poly[(i-j)%M]-poly[(M-1-j)%M] for j in range(M-1)])
        # Fraction-free determinant, with row pivoting.
        d,sign=1,1
        for j in range(M-2):
            pivot=next(i for i in range(j,M-1) if matrix[i][j])
            if j!=pivot:
                matrix[j],matrix[pivot]=matrix[pivot],matrix[j]
                sign=-sign
            u=matrix[j][j]
            for i in range(j+1,M-1):
                for k in range(j+1,M-1):
                    w=matrix[i][k]*u-matrix[i][j]*matrix[j][k]
                    assert w%d==0
                    matrix[i][k]=w//d
            d=u
        determinant=sign*matrix[-1][-1]
        values=[(3*sum(x*x for x in t)-sum(t)**2)%p for t in
                ([H[(r*j)%M] for r in S] for j in range(1,M))]
        assert determinant%p==prod(values)%p!=0
        representatives.append((S,len(family),determinant%p))
    # Check all individual root triples without using orbit reduction.
    assert all((3*sum(x*x for x in t)-sum(t)**2)%p for t in combinations(H,3))
    assert sum(n for _,n,_ in representatives)==1771
    print('p31051: all 1771 triples fail the moment equation;',representatives)



def panels():
    A,B=(lcm(*(v[k] for v in P18)) for k in (1,2))
    tail=sum((F(1,max(i,j)) for p,i,j,_ in P18 if p not in (7,11,19,43)),F())
    sigma=(1-F(569,1323))*F(22,25)-tail
    assert (A,B,tail)==(19554315445665,315,F(3098101241374,19554315445665))
    assert sigma==F(26090215879394,76044560066475)>F(1,3)
    assert (ceil(sigma*B),ceil(sigma*A))==(109,6708912654702)
    z=labels(P18)
    assert not survivors(P18,(0,0),z,0)
    z[23311]=10
    assert survivors(P18,(0,0),z,0)=={274}
    assert survivors(P18,(0,0),z,1)=={b for b in range(315) if b%9}
    nine=P10[:-1]
    z=labels(P10)
    kept=survivors(nine,(0,0),z,0)
    assert len(kept)==28 and {b for b in kept if b%3!=2}=={79}
    sharp=z|{1171:val(1171,(0,0),0,2),169831:val(169831,(0,0),0,38)}
    assert len(survivors(nine,(0,0),sharp,0))==24
    B9,B10=(lcm(*(i for _,i,_,_ in data)) for data in (nine,P10))
    J=B10//123
    assert (B9,B10,J)==(950453595,2851360785,23181795)
    assert B9==3**4*5*7*13*17*37*41 and B10==3*B9
    assert A==3**3*5*7*11*13*17*31*37*41*181
    assert [i//gcd(i,J) for _,i,_,_ in P10]==[1,1,1,1,41,1,1,1,1,3]
    assert z[487]==61
    hits=lambda p,b:[j for j in range(123) if val(p,(0,0),J*j,b)==z[p]]
    assert hits(5167,4)==[0,41,82] and hits(487,25)==list(range(0,123,3))
    census=[survivors(P10,(0,0),z,J*j) for j in range(123)]
    assert [j for j,s in enumerate(census) if len({b%3 for b in s})<2]==[0]
    assert len(census[0])==27 and {b%3 for b in census[0]}=={2}
    assert [sum((F(gcd(d,k),k) for _,_,k,_ in nine if d%k),F())
            for d in (1,5)]==[F(29,27),F(23,27)]
    print('panels: sigma, 109/6708912654702, 0/1/280, 28/24, 27, 122 of 123 OK')

def phase():
    # Use the native coordinates to test the hand proof as well as the maxima.
    for c in CLASSES:
        for p,k,slope in [(7,3,2),(19,9,4),(43,21,4)]:
            assert pow(9,slope,p)==25%p
            hits=[0]*p
            chi=lambda x: 1 if pow(x,(p-1)//2,p)==1 else -1
            s,t=chi(3**c[0]),chi(5**c[1])
            for a,b in product(range(k),repeat=2):
                z=val(p,c,a,b)
                hits[z]+=1
                if z==0:
                    assert (2*a+c[0]-slope*(2*b+c[1]))%k==0
            assert hits[0] in (0,k)
            assert all(4*hits[z]==p-2-(s+t)*chi(z)+s*t for z in range(1,p))
    for c,expected in [((0,1),{2:1,10:1,19:1}),((1,0),{0:3,16:2,18:2,28:2})]:
        points={z:[] for z in range(31)}
        for a,b in product(range(15),range(3)):
            points[val(31,c,a,b)].append((a,b))
        out={z:sum(val(7,c,a,b)==0 for a,b in group)
             for z,group in points.items() if len(group)==3}
        assert out==expected
    roots={v for v in range(1,43) if pow(v,7,43)==1}
    signed=roots|{-v%43 for v in roots}
    assert len({z*v%43 for z in (1,9,38) for v in signed})==42
    for z,u,v in [(1,1,17),(9,9,0),(38,12,9)]:
        assert (pow(9,4*v,43)-pow(9,u,43))%43==z and (u-2*v)%3==0
    print('phase: character formula, common-3 slopes, 31 overlaps, 43 witnesses OK')

def masks(p,c,n):
    # One bit per actual point; one integer per original target label.
    nbytes=(n*n+7)//8
    data=[bytearray(nbytes) for _ in range(p)]
    rows=[3**c[0]*pow(9,i,p) for i in range(n)]
    cols=[5**c[1]*pow(25,j,p) for j in range(n)]
    for i,x in enumerate(rows):
        for j,y in enumerate(cols):
            b=i*n+j
            data[(x+y)%p][b//8] |= 1<<(b%8)
    return [int.from_bytes(v,'little') for v in data]

def sharp():
    expected=[(1205,43790),(1673,52878),(1701,53739),(1398,48657)]
    for c,(target3,target5) in zip(CLASSES,expected):
        # Process *all* raw labels, even equal or empty masks; no cell profiles.
        m7,m19,m43,m11,m31=(masks(p,c,315) for p in (7,19,43,11,31))
        scale=(315//63)**2
        best3=best4=best5=-1
        win3=win5=0
        first3=first5=None
        for i,a in enumerate(m7):
            for j,b in enumerate(m19):
                ab=a|b
                for k,d in enumerate(m43):
                    triple=ab|d
                    count=triple.bit_count()
                    if count>best3:
                        best3,win3,first3=count,0,(i,j,k)
                    if count==best3:
                        win3+=1
                    for l,e in enumerate(m11):
                        four=triple|e
                        best4=max(best4,four.bit_count())
                        for h,f in enumerate(m31):
                            count=(four|f).bit_count()
                            if count>best5:
                                best5,win5,first5=count,0,(i,l,j,h,k)
                            if count==best5:
                                win5+=1
        assert (best3,best5)==(scale*target3,target5)
        if c==(1,0):
            assert (first3,win3)==((0,0,0),1)
            assert (first5,win5)==((0,6,0,23,0),1)
            assert F(best4,315**2)==F(87,175)
        assert F(best4,315**2)<=F(87,175)
        print('sharp:',c,'max3/3969, max4/99225, max5/99225:',
              best3//scale,best4,best5,'number of ties (3,5):',win3,win5,flush=True)

def row_shapes():
    """Exhaust exactly the six pure prefix labels in the frozen 9/10 panels.
    Missing row hit is label -1. Mixed primes are handled by the clean-cell proof.
    Check both directions of the necessary tree shape and its two forced residues.
    """
    full=(1<<27)-1
    periods=(3,9,9,27,27,27)
    mask={k:{r:sum(1<<t for t in range(r,27,k)) for r in range(k)}
          for k in set(periods)}
    for table in mask.values():
        table[-1]=0
    digit=list(mask[3][r] for r in range(3))
    counts=[0,0]
    bad=0
    min_nine=27
    for r7,r19,r51,r16,r27 in product(*(range(-1,k) for k in periods[:-1])):
        counts[0]+=1
        nine=full^(mask[3][r7]|mask[9][r19]|mask[9][r51]|mask[27][r16]|mask[27][r27])
        min_nine=min(min_nine,nine.bit_count())
        assert nine.bit_count()>9
        for r48 in range(-1,27):
            counts[1]+=1
            left=nine & ~mask[27][r48]
            confined=left in digit
            # If survivors in one digit, the clean cell always retains >=9.
            assert left.bit_count()>=9
            valid=(min(r7,r19,r51,r16,r27,r48)>=0 and r19!=r51
                   and r19%3==r51%3!=r7 and r16%9==r27%9==r48%9
                   and r16%3==r19%3 and r16%9 not in (r19,r51)
                   and len({r16,r27,r48})==3)
            assert confined==valid
            if confined:
                bad+=1
                missing9={r for r in range(r19%3,9,3)}-{r19,r16%9}
                missing27={r for r in range(r16%9,27,9)}-{r16,r27}
                assert missing9=={r51} and missing27=={r48}
    assert (counts,min_nine,bad)==([313600,8780800],10,216)
    print('row shapes: 313600 nine, 8780800 ten; clean minimum 10; 216 exact tilings')


def fixed_row_groups():
    """All rows of six pure prefixes, for the given ten-prime target vector.
    The mixed/5-only events leave a clean mod-5 cell on every row (see report).
    """
    pure=[row for row in P10 if row[2] in (3,9,27)]
    period=lcm(*(i for _,i,_,_ in pure))
    J=23181795
    assert (period,gcd(J,period))==(49815,405)
    z=labels(P10)
    tables=[]
    for p,h,k,_ in pure:
        log={v:i for i,v in enumerate(orbit(25,p))}
        clear=[sum(1<<j for j in range(r,27,k)) for r in range(k)]
        tables.append([clear[log[y]] if y in log else 0
                       for y in ((z[p]-x)%p for x in orbit(9,p))])
    bad=set()
    full=(1<<27)-1
    digits={sum(1<<j for j in range(r,27,3)) for r in range(3)}
    for a in range(period):
        keep=full
        for table in tables:
            keep &= ~table[a%len(table)]
        if keep in digits:
            bad.add(a)
    counts=[sum((a+J*j)%period in bad for j in range(123)) for a in range(405)]
    assert max(counts)==1 and sum(counts)==len(bad) and 0 in bad
    print('fixed ten: 49815 pure rows;',len(bad),'confined;',sum(v==1 for v in counts),
          'of 405 offset classes have one, remainder zero; maximum 1')

def compare_reference(path):
    import importlib.util
    spec=importlib.util.spec_from_file_location('frozen_fibrekit',path)
    ref=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ref)
    assert ref.CLASSES==CLASSES
    for p,_,_,_ in (*P18,*P10):
        assert ref.is_inert(p) and ref.periods(p)==(len(orbit(9,p)),len(orbit(25,p)))
    for p in (7,11,19,31,43):
        h,k=ref.periods(p)
        for c in CLASSES:
            groups=[set() for _ in range(p)]
            for a,b in product(range(h),range(k)):
                groups[val(p,c,a,b)].add((a,b))
            assert [len(g) for g in groups]==ref.fibre_counts(p,c)
            for z,group in enumerate(groups):
                assert group==set(ref.fibre(p,c,z))
    print('fibrekit: 444 native fibres on 5 primes and 4 parities, plus panel orders OK')


if __name__=='__main__':
    choices={'native':native,'layers':native_layers,'resultant':resultant_check,'panels':panels,'phase':phase,'shape':row_shapes,'groups':fixed_row_groups,'sharp':sharp}
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('mode',nargs='?',default='all',choices=['all',*choices])
    ap.add_argument("--reference",help="optional path to the supplied fibrekit.py")
    args=ap.parse_args()
    mode=args.mode
    if not __debug__:
        raise RuntimeError('Run without -O so all checks execute.')
    if args.reference:
        compare_reference(args.reference)
    for name,test in choices.items():
        if mode in ('all',name):
            start=perf_counter()
            test()
            print(name,'seconds',round(perf_counter()-start,6),flush=True)
~~~

=== REFEREE CARD ===
Claim ID / target: W3-N2a / DESCENT；复核记录 W4-R01-S5。
Referee number: B0 独立 AI referee 一份；冻结 TASK 未指派 K/N 序号。
Verdict: ACCEPT WITH CORRECTIONS
Corrected statement (if any): 在完整 native 商、共同 parity 和固定 targets 下，若恰有 M 个 actives 且某张真实 M-primary fibre 被它们整张覆盖，则全 V 或全 H。每个真实 y 的 fillable states 至多构成一个模 m 类，m≥3。ACP 与 lower survivor 可保证满层前提。任意 t 有 ACP iff S_L⊆K。同轴一级任意 t 的行截面用所有可行 transversals 的 CRT 类之并。Proposition H 的结论限于固定 measure 的 obstruction。
Most dangerous step: 对每个 survivor 的所有真实 lifts 必须保持同一组 targets；当见证子族随 lift 改变时，不能沿用单一 R(y)。
Steps marked FALSE or UNJUSTIFIED (list): 仅凭 t=M 和一个 lower survivor 就强制同轴为 FALSE。指定行总有 survivor pair、十素数每行均好、任意 lift section 沿用 SC 均为 FALSE。固定 M 下的稀释、任意 lower family 的 B1、t>M 时由一次碰撞推出缺点、单 parity 的 genuine converse、由 H 排除一般二阶法均为 UNJUSTIFIED。
Numerical tests run (what, result): 冻结 R1–R5 全过；独立在 444 个 native fibres 与 fibrekit 一致。完整五组 7800716 个 targets 复原全表；九／十组 prefix 和 123 行裁决通过；18 组 σ 与相邻行通过；31051 的两种 obstruction 与四个 resultant orbit 均通过。范围见 §§5、7–8、11。
Citations not verified: ACP 4548059、W3 integration b8c83cd、N1a 75a9f60、REF-N1a 2e06e5c 的远端原件及外部 Thm 1.1(i) 未查；历史 23-line 和 7/43 的 15、267 输入未核。正向证明不依赖这些无法核对的历史实例。
=== END CARD ===

=== RESULT CARD ===
Claim ID: W4-R01-S5
Lane / sub-task / target: B / B0 / DESCENT
Headline (one sentence): N2a 经补明满层前提后通过本次独立审稿，精确铺满时的单行 CRT 限制可按见证子族推广，一般 B1 仍开放。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 对任意 t，ACP iff S_L⊆K。恰 M 个 native actives 盖满某张完整真实层时，只能全 V 或全 H；每个真实 y 至多一个模 m 的 fillable 类，m≥3。m∤A₀ 时 K=∅；有 lower survivor 即逃逸。m∣A₀ 时同一真实行两个不同模 m 的 lower survivors 足以逃逸。同轴一级任意 t 的 fillable 行截面是逐截距选取一个 prime 的所有相容 CRT 类之并。九、十、十八素数的结论限于 §§7–8 的名单与量词。
Hypotheses / conditions (verbatim): “固定 \(c=(c_1,c_2)\in\{0,1\}^2\)。取有限个互异的 \(p>3,\ p\equiv3\bmod4\)。” “每个 prime 从开始到结束只取一个 \(z_p\in\mathbb F_p\)。” “当 \(t=M\) 且某个 \(e\in D\)”；使用完整 native 指数商。对 (3) 的推广，每个入选 prime 满足 \(h_x(p)=Mm_p,\ M\nmid m_ph_y(p)\)，且在同一条轴活动。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): N2a 候选 eb24e40d765d1a0129b92f494878d22613a6d346；ACP 4548059e32dbbec29cc6bf597bea3591698a380c 的 L3/L4/F 与 §5.3；N1a 75a9f606000b77cfa6592e15880e9d2fdc8e21af、REF-N1a 2e06e5c57bebe50bf911c9de83e01bdb0294f0bb 的 SC 记录。所需局部步骤在 §§2–5 重建。无外部未核定理或较早 W4 claim 作为证明前提。
Proof location (section numbers of this report): §§2–4 为主定理与任意 t 的行公式，§5 为 invisible phases 与 resultant，§§6–8 为 lower 引理及三个 panels，§§9–10 为逐项判决与推广边界；§11 为代码及计时。
Most fragile step: 同一个 lower state 的所有 lifts 与每个 lift 上共同有效的截距排列具有不同量词；多于 M 个供给者时可能换用不同的见证子族。
Numerical checks done (what, code location, result): §11 的 Python 标准库原回放与独立验证器全部通过。后者包括五组全 targets、九／十组 prefix 形状、固定十组全部 49815 个 pure 相位、18 组的精确分数及相邻行、两套原商和子格、31051 的 1771 个三元组。全称行定理由证明支持。
What this does NOT show: 任意 fixed-M lower family 的 S_L∖K 非空、一般 t>M 的下降、(N)、genuine finite zero、几乎处处表示及 A303656 均未由此判定；未获人工或双 referee 签署。
Inputs still missing for the target: 对任意实际 lower family 强制存在一个未通过共同 row gate 的 survivor，或固定 top targets 跨实际行的不相容定理；t>M 还缺控制所有可行见证子族之并的输入。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): B1 仅建议在 m∣A₀、全部 d_p=1 下检验能否强制某一实际 survivor 违反排列或 residue 条件；本轮停在 B0。
=== END CARD ===
