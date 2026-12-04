# W3-R4-R4 冻结版审稿报告

**裁决为 TARGET REACHED，接受 L1–L4 的局部数学结论及 P1 正向，要求修正两处证明文字和一处全局量词。** 固定 \(A,q\) 时，一个真实 finite zero 必然给出至少一个完整 parity class 的普通 ACP covering。反向已经证明的充分条件是**同一组 targets 覆盖同一 \(\alpha\)-parity 的两个 classes**，并允许在 pretend 模型中选择相应的坏 lifts。README 与 handoff 写出的单 class `iff` 超出了证明范围。对原底数 \(3,5\)，该存在性逆命题的严格状态是 **UNJUSTIFIED**；本次审计没有得到其反例。

审稿基准为冻结 `main` `21ca85cc4eb2058ea165ceedabeb60425532a54d`。三份 Wave 2 文稿取自未合并 PR #50 的固定 head `4548059e32dbbec29cc6bf597bea3591698a380c`。producer 的 L1、L2、P1 位于 §1，L3、L4 位于 §2。后续 PR #3729 仅用于标明条件替代命题的出处。[冻结 main](https://github.com/Samsen879/a303656/tree/21ca85cc4eb2058ea165ceedabeb60425532a54d) · [#50 producer 原文](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L24-L102) · [#50 README](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/README.md#L34-L44) · [#50 handoff](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/docs/ALMOST_ALL_ROUTE_HANDOFF.md#L14-L58)

## 1. ACP 的独立组合陈述

固定 \(c=(c_1,c_2)\in\{0,1\}^2\)。任取有限个不同素数 \(p>3,\ p\equiv3\bmod4\) 组成的集合 \(T\)，并为每个 \(p\) 预先指定**一个** \(z_p\in\mathbb F_p\)。令 \(h_3(p)=\operatorname{ord}_p9,\ h_5(p)=\operatorname{ord}_p25\)，以及 \(N_i=\operatorname{lcm}_{p\in T}h_i(p)\)。问是否总存在**同一个** \((u,v)\in\mathbb Z/N_3\times\mathbb Z/N_5\)，使所有 \(p\in T\) 同时满足 \(3^{c_1}9^u+5^{c_2}25^v\ne z_p\bmod p\)。对所有 \(c,T,(z_p)\) 的肯定回答即为 **(N)**。一个否定实例意味着相应 fibres 覆盖整个指定 class。有限 quotient 的每个点都有非负整数代表。[#50 对 ACP 的定义](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L54-L59)

## 2. L1：坏集包含、有效深度与正确球心

写 \(F_q(A)=f_q(A)/\pi\)，并记
\[
\beta_{p^k}(r)=p^{-k}\#\{(x,y)\bmod p^k:x^2+y^2\equiv r\bmod p^k\},
\qquad \beta_1=1.
\]
在 eventual 模型中，\(T_3\) 的 \(3\)-分量是零，\(T_5\) 的 \(5\)-分量是零。所有局部因子使用同一对 Haar 指数 \((\alpha,\beta)\)。[固定版模型定义](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py#L2-L10)

### 点、单个 prime 的 tame class、共同 tame cell

**在一个指数点上**，对任意 inert \(p\) 和 \(k\ge1\)，
\[
\beta_{p^k}(r)=0
\quad\Longleftrightarrow\quad
v_p(r)\text{ 为奇数且 }v_p(r)<k .
\]
因为 \(p\mid x^2+y^2\) 强制 \(p\mid x,y\)，可以逐次除以 \(p^2\)；每个 unit 是模 \(p\) 的非奇异 norm，因而可逐层提升。\(r=0\bmod p^k\) 有解。故对所有 inert \(p>3\)，regular 与 joint-nonregular 均有
\[
 B_{p,k}^{c}(A)\subseteq \widehat F_p^c(A\bmod p).
\]
这里没有 \(p\nmid A\) 的前提。即使 \(A=0\bmod p^k\)，检验的仍是残差 \(A-s(e)_p\)。当 \(k=1\) 时坏集为空。

**只固定 \(p\) 自己的 tame class** 时，令
\[
w_i=v_p(i^{p-1}-1)\quad(i=3,5),\qquad w=\min(w_3,w_5).
\]
若 \(\alpha,\beta\) 的 tame 指标为 \(a_0,b_0\)，则幂和均匀分布于
\[
\tau+p^w\mathbb Z_p,\qquad
\tau=\omega(3)^{a_0}+\omega(5)^{b_0},
\]
其中 \(\omega\) 是 Teichmüller lift。每个 principal-unit 幂在其相应球上为 Haar；两个独立球相加，取较小的 valuation 深度。**整个 tame class 被杀死**当且仅当
\[
v_p(A-\tau)\text{ 为奇数且 }v_p(A-\tau)<\min(k,w).
\tag{1}
\]
若 valuation 达到 \(k\)，零剩余通过。若达到 \(w<k\)，球中仍有正比例的 lifts 给出 \(0\bmod p^k\)。因此两个端点都必须用严格小于。原文第 45 行关于 \(s\equiv A\bmod p^2\) 的简写在 \(k=2,3\) 对该点有效；从 \(k=4\) 开始，valuation 3 已可使该点失败。[#50 L1(a)–(c) 及第 45 行](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L32-L45)

**固定多个 primes 的共同 tame cell** 时，深度与球心须一起恢复。对一般有限 \(q\)，取
\[
N_i=\operatorname{lcm}_{p\mid q,\ p\ {\rm odd},\ p\ne i}
          \operatorname{ord}_p(i^2),
\]
空 lcm 取 1。固定 \(c,a\bmod N_3,b\bmod N_5\)，写
\[
\alpha=c_1+2(a+N_3U),\qquad
\beta=c_2+2(b+N_5V).
\]
令 \(s_{p,0}\) 为 \(U=V=0\) 时的**实际局部幂和**，按 eventual 约定处理底数等于 \(p\) 的项。对 \(p^k\Vert q\) 令
\[
D_p=\min_{i\in\{3,5\},\,i\ne p}v_p(i^{2N_i}-1),
\qquad d_p=\min(k,D_p).
\]
在 inert \(p>3\)，两个候选深度分别是 \(w_3+v_p(N_3)\) 与 \(w_5+v_p(N_5)\)。其他 prime 的 tame 周期可以提高这里的有效深度。共同 cell 上的球为 \(s_{p,0}+p^{D_p}\mathbb Z_p\)，式 (1) 相应改用 \(s_{p,0},d_p\)。

这给出固定目标的精确数值公式
\[
\boxed{\displaystyle
F_q(A)=\frac{1}{4N_3N_5}
  \sum_{c}\sum_{\substack{a\bmod N_3\\ b\bmod N_5}}
  \prod_{p^k\Vert q}\beta_{p^{d_p}}(A-s_{p,0}).}
\tag{2}
\]
证明只需两步。在一个模 \(p^{d_p}\) 的剩余球上平均 \(\beta_{p^k}\)，得到 \(\beta_{p^{d_p}}\)，因为每对低精度坐标解有 \(p^{2(k-d_p)}\) 个坐标 lifts。固定同一 \(c,a,b\) 后，各 prime 只读余下变量 \(U_p,V_p\)，CRT 可以把它们的局部选择拼成同一对指数。这是式 (2) 中可以相乘的理由。

### 何时能杀掉整条普通 fibre

若 \(p\) genuinely joint-nonregular，则 \(3^{p-1}\equiv5^{p-1}\equiv1\bmod p^2\)，每个 tame pair 只占用一个模 \(p^2\) 的幂和。给定 \(z\bmod p\)，在所有 parities 合起来的 fibre 上，给定 \(x=3^\alpha\bmod p\) 就唯一决定 \(y=z-x\)，故至多有 \(p-1\) 个 tame pairs。\(z\) 有 \(p\) 个 lifts。选一个未被占用的 \(A_p\)，则 fibre 内残差 valuation 全为 1，fibre 外全为 0。**同一个 \(A_p\) 对四个 parities 有效。**

若 \(A_p\) 已经指定，而且恰与某个幂和模 \(p^2\) 相等，该点在精度 2 有正支撑。pretend 模型允许选择刚才的未占用 lift。真实固定数据必须按式 (1) 或式 (2) 判断。

## 3. L2：有限 support、存活比例与精确 norm mass

固定 \(c\) 后，\(s_2\) 在 \(r_c+8\mathbb Z_2\) 上为 Haar，其中
\[
r_{00}=2,\qquad r_{01}=6,\qquad r_{10}=4,\qquad r_{11}=0.
\]
这是因为 \(9,25\) 均生成 \(1+8\mathbb Z_2\)。若 \(k=v_2(q)\ge3\)，以下是有正 \(2\)-adic 支撑的**全部** classes。

| \(A\bmod8\) | 存活 classes | \(A\bmod8\) | 存活 classes |
|---:|---|---:|---|
| 0 | 01、10、11 | 4 | 00、10、11 |
| 1 | 10、11 | 5 | 10、11 |
| 2 | 00、01、11 | 6 | 00、01、10 |
| 3 | 00、01 | 7 | 00、01 |

\(k=0,1\) 时四个 classes 全部存活；\(k=2\) 时恰排除 \(A-r_c\equiv3\bmod4\) 的 classes。

令 \(d=(A-r_c)\bmod8\)。下表区分了“class 内多少指数通过”与“归一化 norm factor 平均是多少”。表中的条件只固定 parity。

| \(d\) | \(k\ge3\) 时的存活比例 | 条件平均 \(\mathbb E[\beta_{2^k}\mid c]\) |
|---|---|---:|
| \(1,2,5\) | \(1\) | \(2\) |
| \(3,6,7\) | \(0\) | \(0\) |
| \(4\) | \(k=3\) 为 \(1\)，\(k\ge4\) 为 \(1/2\) | \(1\) |
| \(0\) | \(k=3\) 为 \(1\)，\(k\ge4\) 为 \(1/2+2^{-(k-3)}\) | \(1\) |

例如 \(d=4,k=4\) 时，残差 4 与 12 等频，只有 4 有支撑，其归一化密度为 2，故平均为 1。表中最后一行可由 \(r=8t\) 直接数得：若 \(v_2(t)=j\)，仅当剩余精度看得见 odd part 模 4 且该 odd part 为 3 时失败。

在 \(p=3\)，\(s_3=5^\beta\)。令 \(k=v_3(q)\)。\(k=0,1\) 时没有坏点。对 \(k\ge1\)，若 \(3\mid A\) 或 \((-1)^\beta\ne A\bmod3\)，残差恒为 unit，条件 norm mass 为 \(4/3\)。对 unit \(A\) 的匹配 parity，取
\(5^{\beta_0}\equiv A\bmod3^k\)。利用 \(v_3(25^t-1)=1+v_3(t)\)，坏点恰为
\[
\beta\equiv\beta_0\bmod2,\qquad
v_3(\beta-\beta_0)\text{ 为偶数且 }v_3(\beta-\beta_0)\le k-2 .
\]
在该 parity 内，精确坏比例与条件 norm mass 分别为
\[
\frac34\left(1-9^{-\lfloor k/2\rfloor}\right),
\qquad
\mathbb E[\beta_{3^k}\mid\beta\equiv\beta_0\bmod2]=\frac13.
\]
前式是有限个 shells 的和；后式来自在 \(3\mathbb Z_3\) 上平均，等于 \(\beta_3(0)\)。因此 **3 在任何有限精度都不会杀死整个匹配 parity**。

模 9 的全部条件可简记为：\(A\equiv0,3,6\bmod9\) 时所有 \(\beta\) 通过；\(A\equiv1,5,7,8,4,2\bmod9\) 时，匹配 parity 中分别仅保留 \(\beta\equiv0,1,2,3,4,5\bmod6\)，另一 parity 全部通过。与上面的 dyadic 表取交就是两个小素数的共同要求。[#50 L2 与 P1](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L47-L57)

**固定完整奇数输出后的截断。** 若 \(q=2^\lambda3^\kappa m\)，\(m\) 仅含 inert \(p>3\) 的幂，令 \(h=v_3(\operatorname{ord}_m25)\)，空积取 \(h=0\)。把**同一个** \(A\) 投影到较小模数，保留相同 \(A\bmod m\)，则有

| 所保留的量 | 所需 \(2\)-深度 | 所需 \(3\)-深度 |
|---|---:|---:|
| \(F_q(A)\) 的精确值 | \(\min(\lambda,3)\) | \(\min(\kappa,h+1)\) |
| \(F_q(A)>0\) 的真值 | \(\min(\lambda,3)\) | \(\min(\kappa,2\lceil h/2\rceil)\) |

固定模 \(m\) 的完整指数数据后，第二 half-exponent 可写为 \(v=v_0+Nt\)，\(N=\operatorname{ord}_m25\) 为奇数。由于 \(v_2(25^N-1)=3\)、\(v_3(25^N-1)=h+1\)，同一 \(t\) 可通过 CRT 同时实现所需高位。若 \(h\) 为偶数，最后一层区分的是 valuation 恰为 \(h\) 与零剩余，两者均有支撑，所以 positivity 可再降一位。数值未必相等：取 \(m=19,h=2,A=1\)，有 \(F_{9\cdot19}(1)=7739/9234\)，而 \(F_{27\cdot19}(1)=F_{81\cdot19}(1)=3860/4617\)。一般 \(q\) 若含 split primes，支撑判定可删去其正因子，精确质量使用式 (2)。[后续条件截断的固定出处，#3729](https://github.com/Samsen879/a303656/blob/4812922ceaaca845b59d21f87cdb61acac6e1da2/analysis/wave3/R2/report.md#L17-L23)

## 4. L3：整条 fibre 的下界与真正的最高位下界

令 \(T\) 为指定 \(c,(z_p)\) 下的 inclusion-minimal covering。固定出现于某个 \(h_3(p)h_5(p)\) 的奇素数 \(\ell\)，置
\[
j_i(p)=v_\ell(h_i(p)),\quad J_i=v_\ell(N_i),\quad
T_\ell=\{p:\max(j_3(p),j_5(p))>0\}.
\]

**整条 fibre。** 删去 \(T_\ell\)，由最小性留下一个未覆盖点 \(x\)。固定 \(x\) 全部 prime-to-\(\ell\) 坐标，所得
\[
D_x\simeq\mathbb Z/\ell^{J_3}\times\mathbb Z/\ell^{J_5}
\]
整块均须由 \(T_\ell\) 覆盖。对每个 \(p\)，固定第二坐标，第一坐标给出 \(\ell^{j_3(p)}\) 个等频且互异的 \(9^u\bmod p\)，至多一个命中目标；交换两坐标同理。因此
\[
1\le\sum_{p\in T_\ell}\ell^{-\max(j_3(p),j_5(p))}
\le |T_\ell|/\ell .
\]
这证明了原文的 \(\boxed{|T_\ell|\ge\ell}\)，对任意高的 \(\ell\)-进阶数成立。

**真正的最高位。** 对任一 \(J_i>0\) 的坐标，选 \(p_*\) 满足 \(j_i(p_*)=J_i\)，再选只由 \(p_*\) 覆盖的 private point \(x_*\)。只改变这一个坐标，考察
\[
x_*+t(N_i/\ell)e_i,\qquad 0\le t<\ell .
\]
所有 \(j_i(p)<J_i\) 的 primes 看不见这一步，而且它们在 \(x_*\) 处均未命中。每个达到 \(J_i\) 的 prime 看见 \(\ell\) 个不同幂值，至多命中一点。于是还有更精确的结论
\[
\boxed{\#\{p\in T:j_i(p)=J_i\}\ge\ell .}
\]
若考察的是较低局部阶 \(j\)，保持 prime-to-\(\ell\) 数据并改变该局部最高位的步长可取 \((N_i/\ell^{J_i})\ell^{j-1}\)。这一步可能同时改变另一 prime 的更高位。也不能沿两坐标的对角线使用单坐标计数：在原底数 \(p=163,\ c=10,\ z=0\) 上，\((40,0),(175,18),(310,9)\) 三点均命中同一 fibre。以上结论限于普通 fibres 的 minimal covering。[#50 L3](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L83-L89)

## 5. L4：单个有限域内的精确范围

设 \(M\) 为奇素数，\(p\) 为素数且 \(M\mid p-1\)，令 \(H=\mu_M\subset\mathbb F_p^\times\)，\(C=uH,\ D=vH\)。定义
\[
n(z)=\#\{(x,y)\in C\times D:x+y=z\}.
\]
这里不要求 \(p\equiv3\bmod4\)。冻结 L4 所证范围如下。[#50 L4，第 91–102 行](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L91-L102)

| 条件 | 结论 |
|---|---|
| \(z=0\) | \(C=-D\) 时 \(n(0)=M\)，其他情况为 0。非空时在两个循环指数坐标中是一条完整仿射直线。 |
| \(z\ne0\) | \(n(z)\le M-1\)。 |
| \(z\ne0,\ C\ne D\) | \(n(z)\le(M-1)/2\)。 |
| \(z\ne0,\ C=D,\ M\ge5\) | \(n(z)\le M-2\)。 |

证明取
\[
P(T)=(z-T)^M+T^M-u^M-v^M .
\]
每个解的第二坐标都是 \(P\) 的根。\(z\ne0\) 时它的次数恰为 \(M-1\)，首项系数为 \(Mz\)。又 \(P(z-T)=P(T)\)。若 \(C\ne D\)，解的第二坐标与其反射位于不交陪集，给出 \(2n(z)\) 个不同根。

同陪集情形有一处文字须补全。若 \(n(z)=M-1\)，设 \(t_0\) 为唯一漏掉的元素，并置 \(\gamma=v^M\)，则
\[
P(T)=Mz\,\frac{T^M-\gamma}{T-t_0}.
\]
先比较 \(T^{M-2}\)，再比较 **\(T^{M-3}\)**，得到
\[
t_0=-\frac{M-1}{2}z,\qquad
t_0^2=\frac{(M-1)(M-2)}6z^2.
\]
两式迫使 \(M(M-1)(M+1)z^3/12=0\)。因 \(p\ge2M+1\)，这是矛盾。\(M\ge5\) 保证第二次比较尚未碰到常数项。\(M=3\) 的边界确实不同：在 \(\mathbb F_7\) 取 \(C=D=\{1,2,4\}\)、\(z=3\)，有两个有序解，达到 \(M-1\)。

**有限复验。** 对 \(M=3,5,7,11,13,17,19,23\) 及全部 \(p<20000,\ p\equiv1\bmod M\)，我用 \(x^M\) 标记陪集，把所有非零 \(z\) 缩放至 1，独立重建了证书中的 **2,837 行**，逐行零差异。同陪集最大值依次为 \(2,3,3,6,6,6,6,12\)，不同陪集为 \(1,2,3,5,4,4,4,11\)。L4 约束的是**一个 \(p\)、两个等阶陪集、一个 \(z\)**；它不提供跨 primes 的共同避让指数。[原检查范围](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/src/frontier.py#L44-L80) · [冻结逐行证书](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/certs/frontier.json)

## 6. P1：成立的方向、精确替代及剩余缺口

**正向成立，且 \((N)\Rightarrow\mathrm{LP}\) 无需 H1/H2。** 固定 \(q,A\)，取 \(T=\{p>3:p\equiv3\bmod4,\ p^2\mid q\}\)，令 \(z_p=A\bmod p\)。先选在 3 处整条安全的 \(\beta\)-parity，再在其中选一个于 2 处存活的 \(\alpha\)-parity。第 3 节的表保证可选。若在该 class 上存在共同 ACP avoider \((a,b)\)，它固定的是奇数周期 \(N_3,N_5\) 的数据。取一对通过 2 条件的 \(2\)-primary 相位，由 CRT 与 \((a,b)\) 同时实现。由此得到的整条 cylinder 通过 \(2,3\)，并在每个 \(p\in T\) 给出 unit 残差。其余局部因子均有支撑，所以 \(f_q(A)>0\)。取逆否即得 P1。这里“在 2 处存活”的准确含义是可拼接一个正测度 cylinder；不要求该 parity 内每个点都通过 2。[#50 P1 原文](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L47-L57) · [README 第一条 observation](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/README.md#L69-L75)

**已证的反向充分条件。** 若同一组 \(T,(z_p)\) 覆盖同一 \(\alpha\)-parity 的两个 classes，则逐 prime 取 L1 的整 fibre 坏 lift。要只保留偶 \(\alpha\) 行，取 \(A\equiv3\bmod4\)；要只保留奇 \(\alpha\) 行，取 \(A\equiv1\bmod4\)。可同时取 \(3\mid A\)。CRT 给出一个 pretend finite zero。若这些 primes 确实全部 genuine joint-nonregular，同一 lift 构造才可直接用于相应的真实模型。

**单 class 逆向缺少的恰是 sibling 条件。** 固定完整奇数目标 \(y\bmod m\)。令 \(W_{ij}(y)\subseteq\mathbb Z/3^h\) 为 parity \((i,j)\) 中，至少容许一对共同指数通过**所有真实奇素数 norm 条件**的第二 half-exponent 标签。允许自由选择小素数目标与精度时，零点的精确条件为
\[
\exists\,i,b,L:\qquad
W_{i,1-b}(y)=\varnothing,\qquad
W_{ib}(y)\subseteq
\{t\bmod3^h:t\ne L,\ v_3(t-L)\text{ 为偶数}\}.
\tag{3}
\]
\(h=0\) 时右侧集合为空。若小素数目标已经给定，则必须检验**每一个** dyadic 存活 class：不匹配的 \(\beta\)-parity 须有空 \(W\)；匹配的须由同一中心 \(L\) 杀尽，且还需 \(v_3(t-L)<\min(\kappa,h+1)-1\)。式 (3) 来自有限 \(3\)-adic 坏集和 dyadic 选行性质。它以同一组完整输出 \(y\) 为前提。[后续 #3729 的条件替代](https://github.com/Samsen879/a303656/blob/4812922ceaaca845b59d21f87cdb61acac6e1da2/analysis/wave3/R2/card.md#L11-L24)

因此，**一个指定 class 的普通 fibre covering，只提供了一个 class 的 mod-\(p\) 命中信息**。它没有给出其他存活指数的覆盖，也没有给出让所有必要命中变成严格奇 valuation 的共同真实 lifts。#50 handoff §2 的正向推论可保留；§1 结果表及 README 的单 class `iff` 应收窄。README 的第二条 observation 仍是条件逻辑：若一般型 R(146) 的真实零点下界成立，则 genuine primes 总数至多 146 会排除有限零点；进一步的 almost-all 结论还使用 A2 与 V。[handoff 表格](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/docs/ALMOST_ALL_ROUTE_HANDOFF.md#L19-L29) · [handoff §2](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/docs/ALMOST_ALL_ROUTE_HANDOFF.md#L44-L58) · [README 第二条 observation](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/README.md#L69-L77)

### 整数 CRT 推论

设有限个不同的 genuine joint-nonregular inert primes \(p>5\) 各有一个**事先固定**的 \(A_p\bmod p^2\)，且对**每个**非负整数指数对 \((\alpha,\beta)\)，同一列表中都有某个 \(p\) 满足
\[
p\mid A_p-3^\alpha-5^\beta,\qquad
p^2\nmid A_p-3^\alpha-5^\beta .
\]
取 \(M=\prod p^2\)，以 CRT 合并为 \(A\bmod M\)。对每个 \(n>1,\ n\equiv A\bmod M\)，令实际整数残差 \(r=n-3^\alpha-5^\beta\)。若幂和大于 \(n\)，则 \(r<0\)；若等于 \(n\)，则 \(r=0\) 与保证的 \(p^2\nmid r\) 矛盾；若小于 \(n\)，则 \(r>0\) 含 valuation 恰为 1 的 inert prime，不能为两平方和。因此该 progression 中每个 \(n>1\) 都是整数反例。\(p>5\) 保证两个底数在这些局部位置均为 unit，包含指数为零的情形。这个推论需要覆盖全部非负指数对。

## 7. 最短 adverse replay 与计时

下面的标准库片段同时检查四个容易误判的端点，并复算一个完整 native profile。该例取 \(q=32\cdot81\cdot49\cdot1849,\ A=52\,552\,558\)。共同 tame 周期为 \(N_3=N_5=21\)，有效模数依次为 \(8,9,49,43\)。前三轮还在完整的 \(7224\times65016\) 个 raw 指数相位上逐 cell 核对了结果：共 1,764 个 cells，其中 1,113 个为零、651 个为正。

```python
from collections import Counter
from fractions import Fraction
from itertools import product
from math import prod

# L1：valuation 等于奇数球深度 3，七个 lifts 中仍有一个通过。
assert sorted((345-1-pow(19,6*t,2401)) % 2401 for t in range(7)) == list(range(0,2401,343))

# L3：对角线上的三个点全被同一个 fibre 命中。L4：M=3 的同陪集达到 M-1。
assert all((3*pow(9,(40+135*t)%405,163)+pow(25,(-9*t)%27,163)) % 163 == 0 for t in range(3))
assert sum((3-x)%7 in {1,2,4} for x in (1,2,4)) == 2

# P1：此切片上，3-support 与避开 271 的 target 195 各自非空，交集为空。
assert [(5-pow(5,b,81)) % 81 for b in (1,19,37)] == [0,54,27]
assert [(pow(3,19,271)+pow(5,b,271)) % 271 for b in (1,19,37)] == [195,45,59]

D = (8,9,49,43)
T = {m: Counter((x*x+y*y)%m for x,y in product(range(m),repeat=2)) for m in D}
A = 52552558
def weight(i,j):
    return prod(T[m][(A-(0 if m==9 else pow(3,i,m))-pow(5,j,m)) % m] for m in D)

assert (weight(0,0), Fraction(weight(36,0),prod(D))) == (0,Fraction(1,43))
assert Fraction(sum(weight(i,j) for i,j in product(range(42),repeat=2)),
                42**2*prod(D)) == Fraction(961501,1592892)
```

在最后一个例子里，\((0,0)\) 和 \((36,0)\) 有相同的模 7 tame 输入，却有不同的模 49 实际球心。后者所在 cell 可取共同指数 \((3606,0)\)，四个原始模数下的残差恰为 \((20,0,0,0)\)。这直接见证了真实局部恢复。


## Independent root replay

The literal adverse calculations and finite profile in §7 were independently replayed, including the strict endpoint, true diagonal, shared 3-primary data, and positive alternate cell. This is not an independent rebuild of the entire 2,837-row frontier.
