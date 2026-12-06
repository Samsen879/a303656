# A303656 · Wave 3 · N2a 候选研究报告

**W3-N2a-R7 REPORT｜冻结范围 R1–R6｜2026-12-04｜STOP**

**结论。** 在完整的 native exponent torus 上，若恰有 \(t=M\) 个 top-active primes，去掉这些 primes 后确有 survivor，则精确覆盖只可能由全 V 或全 H 实现。对每个固定的另一坐标，能被这 \(M\) 个 primes 盖满的 base states 至多占一个模 \(m\) 类，且 \(m=1\) 已排除。九素数和十素数 lower families 能在规定方向上强制出现同一行、不同模 3 类的两个 survivors。将这个结论用于 top descent 仍需要实际的 top family 和兼容的 periods。任意固定 \(M\) 的 lower family 与 \(t>M\) 均有缺口。

**审稿状态。** 本文的 **PROVED** 指本 lane 提供了证明，**FINITE COMPUTATION** 指下文给出的固定输入或明确量化的有限集合已精确回放。两种标签均不授予 N2a 独立审稿通过状态。**CONDITIONAL** 后给出所需假设，**FALSE** 附 adverse，**GAP** 指未完成的数学步骤。已有独立 ACCEPT 的输入是 N1a 的 (SC) 及其 referee card 明列的推论。R6 执行收束，R7 只整理和回放。

## 1　对象、量词与上游依赖

固定 \(c=(c_1,c_2)\in\{0,1\}^2\)。取有限个互异的 \(p>3,\ p\equiv3\bmod4\)。令 \(h_3(p)=\operatorname{ord}_p(9),\ h_5(p)=\operatorname{ord}_p(25)\)，两者均为奇数。原指数为 \(c_1+2a,c_2+2b\)。每个 prime 从开始到结束只取一个 \(z_p\in\mathbb F_p\)。设

\[
 G=\mathbb Z/N_3\times\mathbb Z/N_5,\quad N_i=\operatorname{lcm}_{p\in T}h_i(p),\qquad
 F_p=\{(a,b)\in G:3^{c_1}9^a+5^{c_2}25^b=z_p\bmod p\}.
\]

空 lcm 取 1。ACP 是 \(\bigcup_{p\in T}F_p=G\)；(N) 要求对所有 \(c,T,(z_p)\)，这等式均不成立。有限商中的一点有非负整数代表。一对指数同时作用于全部 primes。下文所谓 native 均使用这完整商和原底数。

原陈述要求每个 \(n>1\) 都能表示为 \(u^2+v^2+3^\alpha+5^\beta\)，四个变量非负。这里研究 pure/pretend finite cover。固定 packet 的 P1 给出 genuine finite norm zero 推出某个 parity class 的 cover。单个 parity class 被覆盖不能经 P1 反推 genuine zero。本文没有判定 (N)、eventual 表示、genuine finite norm extinction 或原陈述。

| 冻结依据 | 在本文中使用的内容 |
|---|---|
| [main 快照](https://github.com/Samsen879/a303656/tree/21ca85cc4eb2058ea165ceedabeb60425532a54d)；[未合并 PR #50 的 ACP packet](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md) | §§1.3–1.4 的 P1、有限模型；§2 的 L3、L4、F；Proposition H；§3.5 的 18-prime 单行；§4 的实际局部 tiling；§5.3 的 first-level 问题。所有 packet 引用均取此 PR head。 |
| [N1a 证明](https://github.com/Samsen879/a303656/blob/75a9f606000b77cfa6592e15880e9d2fdc8e21af/analysis/wave3/N1a/REPORT.md)；[独立 referee card](https://github.com/Samsen879/a303656/blob/2e06e5c57bebe50bf911c9de83e01bdb0294f0bb/analysis/wave3/REF-N1a/card.md) | 若 \(H\) 的阶为奇素数 \(M\)，\(A=uH,\ z\ne0\)，则 \(A^2\) 中有序解数至多 \((M+1)/2\)。不同 cosets 用 L4 的 \((M-1)/2\)。在 \(z=0,\ B=-A\) 时有整条 \(M\)-point line。 |

(SC) 的 transport 要求两个 terminal digits **分别双射**到真正的 cosets，**联合双射**到其笛卡尔积。例 \(p=19,M=3,c=00,z=2\)，整个 \(9\times9\) 商有五解，模 3 投影有四点，特殊 lift 截面有三解，合法 terminal block \(a\equiv b\equiv2\bmod3\) 有两解。前两个计数和截面计数都不能代入 (SC)。这个 adverse 由 N1a referee card 给出。L3、L4、F 已足够分析 \(t=M\) 的等号；较强的 (SC) 明确进入 §7 的有余量计数。Proposition H 的 fractional covering 排除了把单一全局 measure、union bound、plain second moment 或 LP dual 当成一般性下降。本文局部计数始终在固定 targets 和实际相容的 cells 上进行。

## 2　R1：完整下降等价式和必须通过的 gate

**PROVED（候选）。** 若 \(T\) 的 orders 有素因子，令 \(M\) 为其中最大的一个。对 \(p\in T\) 以 \(M\mid h_3(p)h_5(p)\) 定义 active 集 \(P\)，其余为 lower 集 \(L\)，\(t=|P|\)。CRT 把 \(G\) 分解为 \(E\times W_M\)，其中 \(E\) 为全部 prime-to-\(M\) 坐标，\(W_M\) 为两轴的完整 \(M\)-primary 坐标。给定 \(e\in E\)，写 \(F_{p,e}=\{w:(e,w)\in F_p\}\)。定义

\[
 D=\{e:\bigcup_{p\in P}F_{p,e}=W_M\},\qquad
 U=\{e:\text{每个 }q\in L\text{ 的已选 fibre 都未击中 }e\}.
\]

于是 ACP 当且仅当 \(U\subseteq D\)，等价地要求 lower primes 的**原定** fibres 同时盖住 \(E\setminus D\)。再令 \(\pi:E\to E_L\) 忘掉 lower orders 看不见的全部坐标，\(S_L\subset E_L\) 为 lower survivors。设
\[
 K=\{u\in E_L:\pi^{-1}(u)\subseteq D\}.
\]
则 \(U=\pi^{-1}(S_L)\)，**ACP 当且仅当 \(S_L\subseteq K\)**。证明直接检查同一个 \(e\) 的整层。要逃逸，只需一个 \(u\in S_L\)、一个实际 lift \(e\) 和一个所有 upper traces 均未击中的 \(w\)。每个 upper fibre 各有某个 lift 与所有 upper fibres 在同一个 lift 上铺满是不同的量词。若 \(S_L=\varnothing\)，lower family 已独自覆盖；在 minimal cover 的下降步骤中先排除此情形。空 \(T\) 显然有 survivor。

**L3 / F 的等号。** 固定 \(e\)，若 \(j=v_M(h_3(p)),k=v_M(h_5(p))\)，固定另一轴，变动较高一轴给出互异的 \(M^{\max(j,k)}\) 个值，故 trace 比例至多 \(M^{-\max(j,k)}\)。当 \(S_L\ne\varnothing\) 且 \(t<M\) 时立刻逃逸。当 \(t=M\) 且某个 \(e\in D\)，各 trace 必须大小恰为 \(1/M\) 且两两不交，因而 \(\max(j,k)=1\)。F 给出 V、H、S 三类直线，并要求它们属于同一 parallel class。只有双轴 active 且 \(z_p=0\) 才能出现 S。

**Native S 排除。** 在非空 S-line 上，将乘法等式 \(3^{c_1}9^a=-5^{c_2}25^b\) 投影到 \(p\) 的 \(M\)-primary 乘法分量，负号消失。对 \(9,25\) 的投影 \(g_p,h_p\)（阶均为 \(M\)）得到
\[
 g_p^{X+c_1/2}=h_p^{Y+c_2/2},\qquad X=a\bmod M,\quad Y=b\bmod M.
\]
分量的阶为奇数，所以这里除以 2 合法；若 \(p-1\) 含更高 \(M\) 次幂，其上的这两个元素依然只有阶 \(M\)。非 \(M\) 分量已由直线非空性满足。每条非空 S-line 均经过同一个 \((-c_1/2,-c_2/2)\)。故 \(M\) 条不能无交地铺满，同型只剩全 V 或全 H。该并点用到了 native bases 和同一个 parity class。

**同型 row gate。** 以下把 top-active 的轴写成 \(x\)，另一轴写成 \(y\)；全 V 为 \((a,b)\)，全 H 为 \((b,a)\)。写 \(h_x(p)=Mm_p,\ M\nmid m_ph_y(p)\)，\(m=\operatorname{lcm}_{p\in P}m_p\)。令 \(A_0=\operatorname{lcm}_{q\in L}h_x(q),\ B_0=\operatorname{lcm}_{q\in L}h_y(q)\)。固定一个真实 \(y\)。每个 \(p\) 的方程指定 active base 的一个值，故或无解，或给出唯一 \(x=a_p(y)\bmod Mm_p\)。整层满覆盖等价于以下三步同时成立：

1. 每个 \(a_p(y)\) 都存在。
2. 模 \(m_p\) 的这些 residues 在各对 gcd 上相容，合成唯一 \(R(y)\bmod m\)。
3. \(a_p(y)\bmod M\) 恰好遍历 \(\mathbb F_M\)，且当前 base state 满足 \(x\equiv R(y)\bmod m\)。

尤其 \(\mu(D)\le 1/m\)。若 \(m\nmid A_0\)，同一 lower state 的两次 \(x\)-lift 相差 \(A_0\)，不可能都命中该唯一类，故 \(K=\varnothing\)。若 \(m\mid A_0\)，要有 \(u\in K\)，该 \(u\) 的**每个** \(y\)-lift 都须通过上述测试且 \(R(y)=x_0\bmod m\)。同一真实行的两个 lower survivors 若 \(x\) 模 \(m\) 不同，则其中至少一个有逃逸。特别地，当 \(m>1,\ m\mid A_0\) 且所有 lower targets 均为零时，取 \(y+c_y/2=0,\ x+c_x/2=\pm1\)（在各奇周期上用 CRT）。若某个 lower 零等式成立，投影到奇阶乘法分量将迫使其 active-axis square base 的 \(\pm1\) 次幂等于 1；但 inert \(q>3\) 不能整除 \(9-1\) 或 \(25-1\)。两点均存活且模 \(m\) 有别。

**FINITE COMPUTATION / adverse。** \(c=00,p=31,z=2\) 的 fibre 投影到 \((a\bmod3,b\bmod3)\) 得 \(\{(0,0),(0,1),(2,2)\}\)，在 7 下函数值分别为 \(2,5,6\)（作为集合）。固定一个 \(z_7\) 至多击中其中一格。在其余一格上，三个 \(a+3j\) lifts 在 19 下给出三个不同值，一个 \(z_{19}\) 无法全取。这个例子只有一个 \(M=5\) active。另取 \(P=(11,31,71,211,331)\)，targets 顺次为 \((2,9,55,72,324)\)，\(L=(7,43)\)，\(c=00\)：

| 指数子格 | lower targets | 在有效子商上发生的事 |
|---|---|---|
| \((a,b)=(231i,385j)\) | \((5,7)\) | \(5\times3\)，lower 遮住 \(j=1,2\)，upper 在 \(j=0\) 精确铺满。 |
| \((a,b)=(77i,1155j)\) | \((5,37)\) | \(15\times1\)，lower 遮住 \(i=1,2\bmod3\)，upper 在 \(i=0\bmod3\) 精确铺满。 |

两例回到完整 native 域后，\((1,0)\) 的函数值为 10，避开全部所选 targets。子格改变了有效 orders。固定 packet §4 的 native 23-line 例还说明，即使在完整模型，一处 lower point 的 intercepts 确实可以排成一个 permutation。递减 active 数量或 order-prime 大小并不能把 \(E\setminus D\) 上的覆盖自动升级成整个 lower 商上的覆盖。


## 3　R2：用 lower-invisible periods 检查同一 survivor 的全部 lifts

**PROVED（候选）**。继续假设 \(t=M\)、同型且 \(m\mid A_0\)。固定 \(u=(x_0,y_0)\in S_L\)。写 \(y=y_0+B_0 j\)，在 active 轴联立 \(x=x_0\bmod A_0,\ x=r\bmod M\)。由于 \((A_0,M)=1\)，这是真实指数。把各域中的方程写成
\[
 U_pg_p^r+Y_p v_p^j=z_p,\quad |g_p|=M,\quad
 v_p=b_y^{\,2B_0},\quad d_p=|v_p|=h_y(p)/\gcd(h_y(p),B_0),\quad d=\operatorname{lcm}_p d_p .
\]
这里 \(b_y\) 为 3 或 5，\(U_p,Y_p\ne0\) 吸收 parity 和已固定的 CRT 坐标。具体可取 \(x(r)=x(0)+er\)，其中 \(e=0\bmod A_0,\ e=1\bmod M\)；\(g_p=(b_x^2)^e\)。对给定 \(p,r\) 至多有一个 \(j\bmod d_p\) 命中，记为 \(\tau_{p,r}\)，其存在的 \(r\) 集为 \(J_p\)。反过来每个 \(p,j\) 也至多命中一个 \(r\)。

\(u\in K\) 的**充要条件**是：每个 \(|J_p|=d_p\)，且对 \(p\ne q,\ r\in J_p\cap J_q\)，
\[
 \tau_{p,r}\not\equiv\tau_{q,r}\pmod{\gcd(d_p,d_q)} .
\]
第一条保证每个 prime 在每个 lift 都给一条线；第二条按 generalized CRT 正好禁止两条线在同一实际 lift 上重合。若任一失效，存在某个 \(j\) 缺少一条线或两线重合，因 \(t=M\)，必有一个未覆盖的 \(r\)。若 \(d_p=1\) 对所有 active 成立，此测试在一个 \(u\) 上退化为截距互异；给定这一点后可一次选好 upper targets 以实现任何截距排列。因此从一个 lower state 寻找 invisible phase 的方法到此终止，必须比较不同的实际 lower survivors。

**必要的 coefficient relation（候选）。** 若 \(u\in K\)，对每个 \(j\)，截距满足 \(\prod_p(Z-r_p(j))=Z^M-Z\) 于 \(\mathbb F_M[Z]\)。取 \(\ell\mid d\) 为素数，令 \(C=\{p:v_\ell(d_p)=v_\ell(d)\}\)。沿 \(j\mapsto j+d/\ell\) 的 \(\ell\)-cycle，外部截距全冻结，内部各 prime 得到 \(\ell\) 个互异截距。因而 \(|C|\ge\ell\)。若 \(|C|=\ell\)，每个 mover 遍历同一 \(\ell\)-元截距集 \(S\subset\mathbb F_M\)。在**各自**的 \(\mathbb F_p\) 内，\(U_pg_p^r\ (r\in S)\) 是 \(\ell\) 次单位根某个 coset 的平移；一阶和、二阶和给出
\[
 F_S(g_p)=0,\qquad F_S(X)=\ell\sum_{r\in S} X^{2r}-\Big(\sum_{r\in S}X^r\Big)^2 .
\]
指数取 \(0,\ldots,M-1\)。由于 \(g_p\) 是 primitive \(M\)-th root，\(\prod_{p\in C}p\) 整除 \(|\mathrm{Res}(\Phi_M,F_S)|\)。此整数非零：若 \(\Phi_M\mid F_S\)，将 \(F_S\) 对 \(X^M-1\) 取余，余式次数至多 \(M-1\)，只能是常数乘 \(\Phi_M\)；在 1 处取值得余式为零。在群环中看 \(2\cdot S=\{2r:r\in S\}\) 之外的系数，得到 \(S+S\subseteq2\cdot S\)。每个 \(s+S\) 必等于这个同样大小的集合。于是 \(S\) 被非零平移保持，与 \(M\) 为素数、\(1<\ell<M\) 矛盾。这里 \(\ell<M\) 因为 \(M\) 是最大 order prime 且 \(M\nmid d\)。这是必要筛法；它本身未给出对所有 fixed \(M\) 的矛盾。

**CONDITIONAL / FINITE COMPUTATION。** 在实际全 V、\(t=M=23,\ m\mid A_0\) 的 family 中，若含 \(p=31051\) 且 \(27\nmid B_0\)，则 \(K=\varnothing\)。其 orders 为 \((5175,27)\)。从任一 lower state 可沿 \(B_0\) 的倍数作三次 passive lifts，使 passive terms 为 \(Y,Yv,Yv^2\)，\(v\) 的阶为 3。若三处都命中，active terms \(A_i=z_p-Yv^i\) 属于同一非零 \(\mu_{23}\)-coset，且
\[
 A_2-A_1=v(A_1-A_0),\quad x=A_1/A_0\in\mu_{23}\setminus\{1\},\quad ((1+v)x-v)^{23}=1.
\]
取 \(g=9^{225}\)，两种 \(v=3087,27963\) 的 \(\prod_{j=1}^{22}(((1+v)g^j-v)^{23}-1)\) 均为 \(8943\bmod31051\)，所以不可能。此处有一个 lower survivor 才推出该 family 逃逸。边界控制取 \(c=00,u=(0,0),z_{31051}=2\)，在 \(19,151\) 各给 target 10 时 \(A_0=B_0=225\)，\(b=0,225,450\) 的截距依次为 \(0,\varnothing,\varnothing\)。再加 \(271\) 且 target 10，\(B_0=675\)，该 survivor 的所有 lifts 对 31051 都是截距 0。这些数值只检验所列 prime 的动作。

## 4　R3：跨 survivor 的行证书与指定的 18-prime family

**PROVED（充分条件）。** 设 \(m\mid A_0,\ D_0\mid A_0,\ g=m/\gcd(m,D_0)>1\)。在某行 \(y_*\)，若所有满足 \(h_x(q)\mid D_0\) 的 lower primes 留下 \(x_*\)，且其余 lower primes 满足
\[
 \sum_{q:\ h_x(q)\nmid D_0}\frac{\gcd(D_0,h_x(q))}{h_x(q)}
     <1-\frac1g ,
\]
则该行有两个 survivors 的 \(x\bmod m\) 不同。证明：在 \(x=x_*+D_0i\) 的完整 orbit 上，已避开的 fibres 恒定，其余每个 prime 至多删去所示比例。留下比例严格大于 \(1/g\)，而任何一个模 \(m\) 类仅占 \(1/g\)。这是跨真实 lower states 的证书，即使所有 \(d_p=1\) 也能用。严格不等式是该计数给出的充分条件。

**指定 18 个 lower primes。** 名单、两轴 orders、单行 residues 全部列在回放的 EIGHTEEN 常量，对应 packet §3.5。原轴周期为 \(19554315445665\times315\)。任意 parity、每个 prime 任取一个固定 target，整体 survivor 比例至少
\[
 \sigma=\frac{26090215879394}{76044560066475}>\frac13.
\]
故某条变动 \(b\) 的行至少有 109 个 survivors（单一非平凡模 \(m\mid315\) 类至多 105 个）；变动 \(a\) 时，某行至少有 \(6708912654702\) 个（相应上限 \(6518105148555\)）。两条存在性结论可以取不同的行。

指定数据按 \((q,h_3,h_5,r_q)\) 排列如下。第四列规定 \(c=00\) 回放实例在 \(a=0\) 行的目标，通用密度证明允许任意 targets。

    (7,3,3,0)          (11,5,5,3)         (19,9,9,7)
    (31,15,3,2)        (43,21,21,7)       (71,35,5,1)
    (127,63,21,4)      (211,105,35,22)    (379,189,21,19)
    (631,315,35,15)    (883,63,63,31)     (1171,117,45,34)
    (5167,369,9,1)     (7603,3801,21,16)  (19531,3255,7,6)
    (23311,11655,315,274)  (34651,693,315,314)  (169831,9435,45,20)

证明的 arithmetic 核心是 \(7,19,43\)。在这三个域内，两轴经幂映射均遍历全体非零平方的一个 coset。给定两个 coset 符号 \(s,t\)，非零 \(z\) 的有序解数为
\[
 [p-2-(s+t)\chi(z)+st]/4 .
\]
这是展开指标函数所得，排除 \(0,z\)，并用 \(\sum_x\chi(x(z-x))=1\)（因 \(p=3\bmod4\)）。非空零线在 \(u=a+c_1/2,\ v=b+c_2/2\) 中，分别为 \(u=2v\bmod3,\ u=4v\bmod9,\ u=4v\bmod21\)。对 7、19、43 的联合覆盖：

- 7 没有给出完整零线时，用 \(2/9+1/9+1/21=8/21\)。
- 7 是完整零线而 19 不是时，用 \(1/3+5/81+2/63=242/567\)。43 若给完整零线，有三分之一在 7 的线上，若给非零 fibre 则单独大小已足够小。
- 7、19 同时给完整零线只在 \(c=10\) 出现，两者并为 \(11/27\)。43 的零线额外给 \(4/189\)：沿它先保留 \(v\ne0\bmod3\) 的 \(2/3\)，再按模 9 的剩余提升保留 \(2/3\)。43 的非零 fibre 至多 \(10/441\)。故统一上界 \(569/1323\)。

11 的两轴均为 5，与这三者独立，最大覆盖 \(3/25\)。其余 14 primes 用 \(1/\max(h_3,h_5)\) 之和 \(3098101241374/19554315445665\)。因此下界为 \((1-569/1323)(22/25)\) 减去此和，得 \(\sigma\)。这些 upper bounds 对每一份固定 labels 同时成立。若将此 family 嵌入 \(t=M\) 的下降，须由指定配置提供真实 top family，且 lower 系统确为这组或已另证相同存活界的系统。

**FALSE：预先指定的行一定有两个不同 residue 的 survivors。** 固定 \(c=00\)，先取 \(z_q=1+25^{r_q}\)（见 EIGHTEEN）。packet 的 \(a=0\) 行被全盖。单把 \(z_{23311}\) 换成 10，\(a=0\) 恰剩 \(b=274\bmod315\)，\(a=1\) 恰剩 \(9\nmid b\) 的 280 点，含 1、2。上述数据是固定两个 target vectors 各自的结果。把 singleton 放到给定 \((a_*,b_*)\) 亦可：从已改过的 \(z_q\) 取
\[
 z'_q=3^{c_1}9^{a_*}+5^{c_2}25^{b_*-274}(z_q-1)\pmod q .
\]
这只是定义一份新的整组 targets，使其在指定行上等同于原 \(a=0\) 行平移；在该实例中不能再随行换 targets。

## 5　R4：排除 \(m=1\)、小 family 的相位计算与密度障碍

**PROVED（候选）。** 全 V 或全 H 的 \(t=M\) 配置不可能有 \(m=1\)。否则 active-axis 底数 \(b\in\{3,5\}\) 对每个 active 都有 \(\operatorname{ord}_p(b^2)=M\)。这 \(M\) 个互异 primes 都整除 \(b^{2M}-1\)，且 \(p\equiv1+2M\bmod4M\)。排序后 \(p_i\ge1+(4i-2)M\)。若 \(M\ge5\)，首尾之积至少 \(11\cdot91>25^2\)，其余每个至少 \(31>25\)。乘积大于 \(25^M>b^{2M}-1\)，矛盾。若 \(M=3\)，\(3^6-1=2^3\cdot7\cdot13\)，\(5^6-1=2^3\cdot3^2\cdot7\cdot31\)，分别只容许一个、两个 inert \(p>3\)。所以 \(m\ge3,\ \mu(D)\le1/m\le1/3\)。对任意奇素数 \(M\)，在 \(t=M\) 时 \(\mu(U)>1/3\) 足以逃逸，且不要求 \(d_p=1\)。若 \(\mu(U)=1/3\)，该严格比较不能下结论。

**FINITE COMPUTATION（小 family 的 sharp union）。** 仍用同一对 \((a,b)\)。三组与五组分别指 \((7,19,43)\) 及 \((7,11,19,31,43)\)。下表为每一 parity 在所有固定 target vectors 上的最大 union，列标题给出共同分母。

| \(c\) | 三组分子 / 3969 | 五组分子 / 99225 |
|---|---:|---:|
| 00 | 1205 | 43790 |
| 01 | 1673 | 52878 |
| 10 | 1701 | 53739 |
| 11 | 1398 | 48657 |

三组最大 \(3/7\)，只在 \(c=10\) 且三 targets 为零时达到。再独立加入 11，四组最大 \(87/175\)。五组最大 \(853/1575\)，唯一最大 vector 按表中 prime 顺序为 \((0,6,0,23,0)\)。

精确计数的证明如下。固定九个 \((a\bmod3,b\bmod3)\) cells。对 7、19、43 各个 target，在每格记录命中数 \(i,j,k\)；该格的三组未覆盖数为 \(W=(1-i)(9-j)(49-k)\)。模 9 与模 21 在固定模 3 后的 lifts 按 CRT 独立。对 11 的 target，令 \(I\) 为有解的 \(a\bmod5\) 类，每一类唯一 \(b\bmod5\)。对 31 的 target，在一个公共模 3 cell 至多有一个 \(a\bmod5\) 值 \(v\) 命中，因为 \(h_3=15,\ h_5=3\)。该 cell 的 5-primary 未覆盖数为 \(V=25-|I|\)；若 \(v\) 存在则再减 \(5-\mathbf1_{v\in I}\)。于是全商未覆盖数恰为 \(\sum WV\)。回放逐个生成每个 prime 的完整 target profiles，按相同 profile 合并后计算此式，保留达到最大值的原 labels。它保留了三组与 31 的公共相位。五组的两个坐标实际均为 315；三组均为 63。

31 的增量也有直接的局部核对。若 7 不是完整零线，把三组的 \(8/21\)、独立的 \(3/25\) 和 31 的 \(1/15\) 合并得 \(274/525<853/1575\)。若 7 给出零线，则 \(c=01,10\) 时都满足 \(a=1+2b\bmod3\)。在 31 的 \(15\times3\) 商上，\(c=01\) 时三个满三点 labels \(2,10,19\) 各有一点已在该线上；\(c=10\) 的满三点 labels \(0,16,18,28\) 各有 \(3,2,2,2\) 点已在该线上。故在任何已包含此 7-fibre 的 union 上，31 的增量至多 \(2/45\)。结合四组尖界给出 \(87/175+2/45=853/1575\)。共享模 3 和模 5 的精确计数再给出上表中的取等配置。

三组尖界也可由相位解释。前两种 7、19 情形上界都小于 \(3/7\)。两零线并为 \(11/27\) 时，43 的零线新增 \(4/189\)。若 \(z_{43}\ne0\)，十个解中至少一个落入 7 的零线。写作 \(9^{4v}-9^u=z\)，三组 \((z,u,v)=(1,1,17),(9,9,0),(38,12,9)\) 各满足 \(u=2v\bmod3\)。同时乘以阶 7 的元素可保留该关系，交换两项给负号也保留该关系，\(\pm\mu_7\) 的三个 cosets 遍历非零 \(z\)。新增至多 \(9/441<4/189\)。上述 sharp 值只涉及明列的 families。

**FALSE：任意多加 lower primes 时，保有两个实际 survivors 就能保证总密度 \(>1/3\)。** 固定两个同一行的保护点。加入未使用的 inert \(q\)，每个保护点禁止一个 target label，而每个 label 的全商质量至多 \(1/H_q,\ H_q=\max(h_3,h_5)\)。将原 survivor 集拉回扩大后的商，密度 \(\delta\) 不变。若 \(H_q\ge12,\ \delta\ge1/3\)，余下的可删质量至少 \(1/6\)，在至多 \(q\) 个 labels 中可一次固定一个，删去至少 \(1/(6q)\)，同时保留两个点。\(H_q<12\) 只可能出现在有限多个 \(q\)（例如都须整除有限个 \(9^j-1\) 的乘积）。inert primes 的倒数和发散：对 \(s\downarrow1\)，取 \(\log\zeta(s)-\log L(s,\chi_4)\)，Euler products 的一次项给 \(2\sum_{q=3\bmod4}q^{-s}+O(1)\)；\(L(s,\chi_4)\) 的交错级数保持有界且远离 0。于是有限步后 \(\delta<1/3\)。每个新增 prime 的选择一经作出便保持不变。这个障碍允许 order support 随所加 primes 改变；在**预先给定的 \(M\)** 下，没有证明能用仅含小于 \(M\) 的 order primes 实现这次延拓。两保护点仍然是真实 survivors。


## 6　R5–R6：固定行上的精确 \(\ell\)-digit 计算

**PROVED（候选）。** 延续同型配置，\(m\mid A_0\)，取 \(\ell\mid m\)。写 \(A_0=\ell^h A'\)，\((\ell,A')=1\)。在一个给定的真实行 \(y\) 上，lower prime \(q\) 要么无解，要么删一个唯一的 \(x=e_q(y)\bmod h_x(q)\)，这是用固定 \(z_q\) 解出的 residue。分解 \(h_x(q)=\ell^{k_q}u_q,\ (\ell,u_q)=1\)。CRT 将 \(x\) 写为 \((s,t)=(x\bmod A',x\bmod\ell^h)\)。

1. \(k_q=0\) 的每个非空事件删去所有 \(s=e_q(y)\bmod u_q\) 的 cells。记未删的 \(s\) 集为 \(C_y\)。
2. 对 \(s\in C_y\)，只收集满足 \(s=e_q(y)\bmod u_q,\ k_q>0\) 的非空事件。每个事件删去 \(t=e_q(y)\bmod\ell^{k_q}\) 的低位 prefix。重复 prefix 只记一次；若已经有较短 prefix 包含它，则丢弃较长的。记所得彼此无交的 prefix 集为 \(P_y(s)\)。
3. 对每个 \(r\bmod\ell\)，该行模 \(\ell\) 为 \(r\) 的实际 survivor 数是
\[
 N_y(r)=\sum_{s\in C_y}\left[
 \ell^{h-1}-\sum_{\substack{(v,k)\in P_y(s)\\v=r\bmod\ell}}\ell^{h-k}\right].
\]
其中 \((v,k)\) 表示删去 \(t=v\bmod\ell^k\)。在同一行出现模 \(\ell\) 不同的两个 survivors，当且仅当至少两个 \(N_y(r)>0\)；这对模 \(m\) 的逃逸给出充分条件。单个 \(\ell\) 的失败不能证实 \(S_L\subseteq K\)。

公式来自无交子树的叶子计数，允许多个 primes 同时有高 \(\ell\)-adic level。在只保留某一 cell 的各节点深度、且允许任意指定各 prefix 时，容量足以盖满 \(\ell-1\) 个首位类便可如此放置：按子树从大到小排列，在按低位优先排好的叶序上从起点逐块放置，每块起点与其大小对齐，直到盖满所需的整类。这个单元格内的 order-only adverse 不给出同一列 targets 在其他 cells 或其他行的摆放；那里仍须使用实际 \(e_q(y)\)。

### 6.1　九素数：任意 targets、每一行都能逃出单一模 3 类

取全 H 方向 \(x=b,y=a\)，\(\ell=3\)。下表列出 lower controls；最后一列仅指定 \(c=00,a=0\) 时回放用的 \(z_q=1+25^{r_q}\bmod q\)。前九行组成九素数 family，第十行才加入 487。

| \(q\) | \(h_y=\operatorname{ord}_q9\) | \(h_x=\operatorname{ord}_q25\) | \(r_q\) |
|---:|---:|---:|---:|
| 11 | 5 | 5 | 0 |
| 71 | 35 | 5 | 1 |
| 7 | 3 | 3 | 0 |
| 19 | 9 | 9 | 1 |
| 5167 | 369 | 9 | 4 |
| 163 | 81 | 27 | 7 |
| 271 | 15 | 27 | 16 |
| 1171 | 117 | 45 | 7 |
| 169831 | 9435 | 45 | 43 |
| 487 | 243 | 27 | 25 |

**PROVED 加固定回放。** \(A_0=135=5\cdot27\)。在每一行，11、71 最多删去两个 \(s=b\bmod5\)；至少三个 \(s\) 保留。两个 mixed primes 1171、169831 各至多接触一个 \(s\)，故至少有一个保留下来的 \(s\) 二者都不触及。该 cell 上，7、19、5167、163、271 最多删 \(9+3+3+1+1=17\) 个 \(b\bmod27\)。留下至少 10，大于一个模 3 类的容量 9。在所有保留 cells 中，两个 mixed primes 总共至多再删 \(3+3\) 点，故全行至少 \(3\cdot10-6=24\) 点。

界 24 可达。在表中 targets 下，\(a=0\) 留下 28 点，其中模 3 不等于 2 的只有 \(b=79\)。将九素数表中最后两个 \(r_q\) 分别改为 2、38，固定新 targets 后该行恰剩 24 点。对 \(m=3\)，§4 的 scalar criterion 在 \(D_0=1,5\) 的余量和分别为 \(29/27,23/27\)，均未低于 \(2/3\)；其他使 \(g>1\) 的 \(D_0\mid135\) 已穷尽。这是该固定 family 上严格额外的判别力。

### 6.2　十素数：一个真实坏行，以及每个 123 行组至多一个坏行

在表中原九组 targets 上添 \(487,\ z_{487}=61\)。此时 \(a=0\) 只剩 27 点，全部 \(b=2\bmod3\)。**FALSE**：十素数在任意 targets 下每一行均有不同模 3 的两个 survivors。

**PROVED（候选；任意 parity 和任意固定 targets）。** 仍至少有一个不受两个 mixed primes 影响的保留 cell。若整行 survivors 被限制在一个模 3 类，则 pure primes 在这个 cell 内必须无交地盖满另外两个首位类的 18 点。其最大容量恰为 \(9+3+3+1+1+1=18\)。这迫使六个事件全部非空且不重叠。7 占一个完整模 3 类；19、5167 占另一个模 3 类下两个不同的模 9 子类；163、271、487 占该类剩下的模 9 子类中的三个不同模 27 residues。反过来，这种铺法确实把所有 cells 的 survivors 限在余下的一个首位类，因为六个 pure primes 在每个 cell 上删相同的 prefixes，且干净 cell 留下这个首位类的九点。

令 \(B_9=950453595,\ B_{10}=2851360785\) 为两种 lower families 的 \(a\)-period，\(J=B_{10}/123=23181795\)。固定 \(a_*\bmod J\)，看 **所有** \(a=a_*+Jj,\ j\bmod123\)。除 5167、487 外的八个 primes 在这些行上的函数完全相同。按以下次序检查必要的 hitting residues：

- 若冻结的 7、19、163、271 任一个没有 row hit，或其 prefixes 与所需铺法矛盾，整组没有坏行。
- 否则 163、271 的两个不同模 27 residues 必须位于同一个模 9 子类。它们指定了 487 唯一还需击中的 \(b\bmod27\)。19 必须占同首位类下另一个模 9 子类，于是 5167 唯一还需击中的 \(b\bmod9\) 也被指定；7 必须占不同首位类。这两个指定值不随 \(j\) 改变。
- 对上一步指定的一个 \(b\)，原方程把 \(9^{a_*+Jj}\) 固定为一个值。故每个 prime 可以没有合适的 \(j\)，否则给唯一的 \(j\bmod h_y/\gcd(h_y,J)\)。这两个模数对 5167、487 分别为 \(41,3\)。因此能同时击中两指定值的 \(j\) 至多一个模 123。这里没有把不同 rows 的自由选择相乘；相乘的是同一整数 \(j\) 上两个互素的周期。

所以对**每份固定 targets 和每个** \(a_*\bmod J\)，至少 122 个 \(j\bmod123\) 的行各自有两个不同模 3 类的 survivors。坏行数可能是零。**FINITE COMPUTATION 的范围较窄**：表中 \(c=00\) 的 targets，\(a_*=0\)，逐一检查全部 123 行。两个必需的 \(b\) 分别为 \(4\bmod9,25\bmod27\)。第一个条件给 \(j=0,41,82\)，第二个给 \(j=0\bmod3\)，交集只有 0。该行的 27 个 survivors 如上，其余 122 行都通过。其他组、其他 labels 的保证来自前面的证明。

**CONDITIONAL（top 应用的确切范围）。** 九、十素数结论本身是完整 native lower 商的陈述。R3–R5 指定的端点若另给一个实际全 H、\(t=M\) 的 top family，与上述 lower family 互不重复，且 \(d_p=1\) 对每个 active 成立，\(3\mid m\mid A_0=135\)，则在一条 good row 上的不同模 3 survivors 也不同模 \(m\)，§2 的 \(R(y)\) 至多容纳其中一个，从而该配置不能覆盖。这里取 lower family 恰为所列九个或十个；额外 lower fibres 须另证仍保有这样的 pair。表中 lower order 最大素因子为 41，故这种嵌入必须有 \(M>41\)，还须恰有 \(M\) 个符合 orders 的真实 distinct actives。\(\,M>41\) 单独不足以保证存在。行中两点的几何论证只用唯一 \(R(y)\)，\(d_p=1\) 是指派端点的假设。数值回放未构造一个这样的 top family。

## 7　R6 的 STOP：余项与进入 manuscript 的条件

| 对象 | 停止时的结论 | 仍缺什么 |
|---|---|---|
| 固定 \(M,\ t=M\)，minimal cover 假设 | \(S_L\ne\varnothing\)；高 valuation、混合线型、全 S 及 \(m=1\) 已排除；\(m\nmid A_0\) 或 \(\mu(U)>1/3\) 足以逃逸。 | 当全 V/H、\(m\mid A_0,\ m\ge3\) 时，一般仍须证 \(S_L\setminus K\ne\varnothing\)。即使所有 \(d_p=1\)，也没有对任意实际 lower family 强制两个合适 survivors 的定理。 |
| 固定 \(M\) 的 density adverse | 能用不受 top support 限制的 inert primes 把密度降到 \(1/3\) 以下并保有两点。 | 加入的每个 lower prime 都须满足其 order 的所有素因子小于这个 \(M\)。倒数和论证没有在此限制下完成。 |
| \(t=M+s>M\) | §2 的 \(U\subseteq D\iff S_L\subseteq K\) 仍精确。在同一张真实 first-level \(M\times M\) 平面，若 \(L_1\) 条完整直线外的每条 trace 至多 \((M+1)/2\) 点，容量给 \(M^2\le L_1M+(M+s-L_1)(M+1)/2\)，故 \(L_1\ge M-s-\lfloor2s/(M-1)\rfloor\)。 | \(s>0\) 时不再由等号强制全体互不相交、同向或满线；一般 \(D\) 未必是一行一个模 \(m\) 类。高层及任意截面不满足 (SC) transport 前提。缺少跨 lower states 的下降量。 |
| manuscript 状态 | N1a (SC) 与 card 明列结论已有独立 ACCEPT；L3/L4/F/H 按给定 packet 引用。 | N2a §2 的并点及 row gate、§3 的 CRT 与系数关系、§§4–5 的算术界、§6 的树计数与 hitting-residue 论证全部是候选。优先独立复核 \(m=1\) 排除和九／十素数全称量词。若引用任何有限数据，应另核固定输入、相位压缩及分母。N2a 各项均不能以 accepted theorem 身份进入稿件。 |

## 8　冻结回放和计时

将本报告附带的 n2a_replay.py 放在当前目录，使用 Python 3.9 或较新版本，无需第三方包、网络、repository checkout 或随机种子。通常的 Python 模式保留全部 assertions。

    python3 n2a_replay.py all
    python3 n2a_replay.py r1
    python3 n2a_replay.py r2
    python3 n2a_replay.py r3
    python3 n2a_replay.py r4
    python3 n2a_replay.py r5

| 命令 | 判定范围及应见结果 |
|---|---|
| r1 | 31 的投影、两套指定子格及同一个 native escape \((1,0)\)。 |
| r2 | 31051 的两项 obstruction products 均为 8943；lower periods 两侧的指定 lift 对照。 |
| r3 | 核对 18 个 orders、tail、\(\sigma\)、两方向的存在性下界、原 \(a=0\) 覆盖及改 target 后两行的完整 survivors。 |
| r4 | \(M=3\) 两项精确分解；对小三组、五组的四个 parity 穷尽 targets，复现 §5 表与唯一五组最大 vector。 |
| r5 | 核对十个 primes 的 orders、九素数的 28 与 24、十素数坏行的 27、两个 hitting-residue 条件及指定组的全部 123 行。 |

这里的 Python 是同一 lane 的回放材料，不构成独立实现审稿。all 只执行表中既有 controls。高基数的全商经证明和精确 CRT 分解处理，未声称逐点遍历 18-prime 的二维全商。未新增阈值或启动搜索。

**计时口径。** 下表是 2026-12-04 已记录的 UTC 墙钟区间；各轮之间的空档不计。平台未提供可独立验证的净研究分钟计量。

| 轮次 | 开始 UTC | 结束 UTC | 记录区间 |
|---|---|---|---:|
| R1 | 20:26:45 | 20:34:50 | 8:05 |
| R2 | 20:57:56 | 21:05:31 | 7:35 |
| R3 | 21:25:38 | 21:32:45 | 7:07 |
| R4 | 21:54:51 | 22:01:16 | 6:25 |
| R5 | 22:27:30 | 22:34:46 | 7:16 |
| R6 | 22:56:50 | 22:58:18 | 1:28 |
| **合计** | | | **37:56** |

90 分钟的实质研究时长未获证实。R7 的材料整理、定稿和回放单列，不补入 R1–R6 的区间，也不按轮间空档补时。该 lane 保持 STOP。

