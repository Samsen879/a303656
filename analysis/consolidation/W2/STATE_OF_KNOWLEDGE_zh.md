# A303656 — 研究现状

## 1. Sun 猜想与精确有限核验

**未解决（OPEN）。** 孙智伟在 OEIS A303656 中问：是否每个整数 $n>1$ 都有下式表示？四个变量均为非负整数。冻结记录给出有限范围核验及例外比例上界。无条件的密度一结论与逐整数命题均未解决。 [#165][p165] · [#3736][p3736] · [#3734][p3734]

$$n=a^2+b^2+3^c+5^d,\qquad a,b,c,d\in\mathbb Z_{\ge0}.$$

以 $\mathcal E$ 表示无此表示的整数 $n>1$ 的集合。固定 $n$ 后，活跃标签是满足 $3^c+5^d\le n$ 的指数对 $(c,d)$。余数 $n-3^c-5^d$ 须为两平方和；余数可以为零，同一数值位移也可对应两个不同标签。 [#165][p165] · [#3449][p3449]

| 编号 | 精确有限结果 | 冻结来源与核验等级 |
| --- | --- | --- |
| F01 | 普查含两端点 $3\le n\le21{,}000{,}000{,}000$。原文的初筛（P1）留下 $2387+13+83=2483$ 个目标，每个目标都有严格双轴配对。原始 G1 的 gcd 上界为 894，F 的上界为 7858。另行处理的 $n=2$ 具有零余数。 | [#165][p165] `FINITE / SELF_CHECK` |
| F02 | 输入为同一份冻结的 2,483 个目标。对同一目标取正余数 $r,R$，两轴均须改变，并要求 $1<h<\min(r,R)$。严格 norm-gcd G1 与 F 的最小值逐目标相等，共同的锐上界为 7858。与原始捕获结果有差别的目标恰有 19 个。 | [#175][p175] `FINITE / SELF_CHECK` |

**证据范围。** 九份资料包内有 29 个已核对哈希的文件：K04 报告及表格、K03c 门审及统计、五组 README、17 条活跃路线的详细摘要，以及 #3736、#3737 与补充 W3a 记录。主线快照为 `21ca85cc4eb2058ea165ceedabeb60425532a54d`，C4 整合提交为 `9e742b82d312027290d4824b9e798146c7418af7`，分组摘要采用 `0d2986aa7aeba37d9f40a87f31aae860998838cc`。K03c 记录的唯一最终账本 SHA-256 为 `33280214373a7a0e988c30490a9c6b68dfdf78ad0173ea2ec725169ee716f28c`。资料包未附账本原始文件。 [K03c][gate] · [K04][spine] · [#3736][p3736] · [#3737][p3737]

## 2. 已建立的无条件结果

两版均对 U01–U22 和 C01–C06 各计一次。同一结果中的各格上界、不同起点，以及在路线表或登记表中的再次出现，共用同一编号。F01–F02 单列为有限核验。来源所附等级沿用冻结账本字段。主张类型为 `NONE` 的审稿卡也可记录其对另一来源的裁决。 [K03c][gate] · [K04][spine]

### 从局部模型到原整数

| 编号 | 结论及证明输入 | 来源与核验 |
| --- | --- | --- |
| U01 | 在共享指数的 squarefree 模型中，36 个固定相位各自的终端零概率均 $\le664.964$ ppm，因此 $<665$ ppm。逆矩上界为 $10769/9040$。 | [#166][p166] `PROVED / INDEPENDENT_REPLAY` |
| U02 | 真实移位 Gaussian 二阶矩满足 $D(X)/(XM^2)\to L=4\sum_{q\ {\rm odd}}\rho(q)/q+24\sum_{4\mid q}\rho(q)/q$。这里 $\rho(q)$ 是按完整模数 $q$ 计算的标签碰撞概率。两级数均收敛。计入全部相等标签的对角项或仅保留数值不同的标签，所得极限相同。解析输入为 Chamizo（2022）定理 1.1。 | [#197][p197] `PROVED / REFEREED` |
| U03 | 对加权计数 $V_X$ 有 $\mathbb E\lvert V_X-\pi H_{Q(X)}\rvert^2\to0$。Fourier 能量为 $L/\pi^2$。对 $q\le(\log X)^{1/8}$ 的一致控制允许取 $Q(X)=\operatorname{lcm}(1,\ldots,\max(1,\lfloor\sqrt{\log\log X}\rfloor))$。示性函数的逼近仍需另证。 | [#208][p208] `PROVED / REFEREED` |
| U04 | 定理 V 在其整数闭窗上给出单向转移，由模型零集的测度控制原整数例外比例的上极限。内部审阅在书面修正后接受 V。资料包未抄录该闭窗的精确端点与分母。 | [#3730][p3730] `INFRA / NONE / SELF_CHECK` |

对实参数倍增窗 $(X,2X]$，令 $N_X=\lfloor2X\rfloor-\lfloor X\rfloor$，当分母为正时，$e(X)=\#(\mathcal E\cap(X,2X])/N_X$。固定 $r\bmod216$ 后，在分子中只数该格的例外；当下式的 $N_r>0$ 时，除以 $N_r$ 得 $e_r(X)$。有限 $X$ 时该格的权重为 $N_r/N_X$。每格含 3,220,063 个模型地址。以下表格中的 1 ppm 表示比例 $10^{-6}$。 [#212][p212] · [#1529][p1529] · [#2091][p2091]

$$N_r=\left\lfloor\frac{2X-r}{216}\right\rfloor-\left\lfloor\frac{X-r}{216}\right\rfloor.$$

### 真实整数例外比例的上极限（ppm）

| 编号 | 整窗 | 每一固定偶格 | 每一固定奇格 | 来源与等级 |
| --- | --- | --- | --- | --- |
| U05 | `≤664.964` | `≤664.964` | `≤664.964` | [#212][p212] `PROVED / REFEREED` |
| U06 | `≤227.803047565269` | `≤230.534015944024` | `≤230.534015944024` | [#238][p238] `PROVED / INDEPENDENT_REPLAY` |
| U07 | `≤226.436847965759` | `≤229.147939726336` | `≤229.147939726336` | [#327][p327] `PROVED / INDEPENDENT_REPLAY` |
| U08 | `<224.201827084073` | `<225.001625411569` | `<226.886806759915` | [#2056][p2056] `PROVED / INDEPENDENT_REPLAY` |
| U09 | `<224.201585006408` | `<225.001345387602` | `<226.886602299471` | [#2059][p2059] `PROVED / SELF_CHECK` |
| U10 | `<224.201493278458` | `<225.001243810654` | `<226.886520398753` | [#2060][p2060] `PROVED / SELF_CHECK` |

U05 按比例计为 $\le664964/10^9$。在 U05 中，U02、U03 与余类等分布和 Haar 均方极限结合，在同一 $Q(X)$ 上给出弱收敛。最终有 $216\mid Q(X)$。闭零集不等式给出上界方向，数值来自 U01。U06 结合相位选择、Rosser–Schoenfeld 乘积估计与 Montgomery–Vaughan Brun–Titchmarsh 不等式。U07 对 fully fresh 行用条件二阶矩替代线性尾估计。U08 将 all-43 扣量计入一次；最坏偶格是 118，最坏奇格是 71、179。胜出指数相位 $c+d$ 的奇偶性决定扣量，整数格的奇偶性决定适用的上界。U09 按地址细分模 43 的扣量，U10 保留 43/127 的联合依赖。 [#212][p212] · [#238][p238] · [#327][p327] · [#2056][p2056] · [#2059][p2059] · [#2060][p2060]

### 对每个实数 $X\ge2^{2^s}$ 成立的有效界（ppm）

| 编号 | 适用范围或参数 | 充分起点指数 $s$ | 严格上界 | 来源与等级 |
| --- | --- | --- | --- | --- |
| U11 | 每一固定偶格 | 196 | `<225.001963952546` | [#2057][p2057] `PROVED` |
| ↳ | 每一固定奇格 | 192 | `<226.887155599480` | [#2057][p2057] `PROVED` |
| U12 | 整窗，联合 43/127 | 117 | `<224.202311948323` | [#2091][p2091] `PROVED / SELF_CHECK` |
| ↳ | 整窗，all-43 | 118 | `<224.202356135645` | [#2091][p2091] `PROVED / SELF_CHECK` |
| U13 | 整窗，第一组参数 | 68 | `<224.202340770387` | [#2219][p2219] `PROVED / SELF_CHECK` |
| ↳ | 整窗，第二组参数 | 69 | `<224.202035273588` | [#2219][p2219] `PROVED / SELF_CHECK` |
| U14 | 整窗，改进界 | 64 | `<224.202331699700` | [#2401][p2401] `PROVED / INDEPENDENT_REPLAY` |
| ↳ | 整窗，改进界 | 65 | `<224.202112441697` | [#2401][p2401] `PROVED / INDEPENDENT_REPLAY` |

W3a 经修正后接受 U07、U08 以及 U12 的两支。U12 每支都在自己的参考模数上分别计入两个实前缀的误差。U11 在依赖图中为 `PROVED`，未列入 spine 核验表。Wave 262 审计属于 U13。其 $s=68$ 界比 $s=117$ 界宽、比 $s=118$ 界紧；$s=69$ 界比二者都紧。U13 的两个起点都更早。该来源中 $s=67$ 仅为诊断。U14 有独立的存档精确复跑。表中起点均为各自上界的充分起点。 [#2057][p2057] · [#2091][p2091] · [#2219][p2219] · [#2401][p2401] · [K03c][gate]

### 局部正性与逐整数结论的范围

| 编号 | 指定范围内的结论 | 来源与等级 |
| --- | --- | --- |
| U15 | A2：极限零集与所有有限零点柱集之并仅相差一个 Haar 零测集。因此，极限 Haar 几乎处处为正（POS），等价于原生轮廓中每个可容许有限模数及目标 $(q,A)$ 都满足 $f_q(A)>0$（LP）。 | [#3729][p3729] · [#3737][p3737] `INFRA / NONE / SELF_CHECK` |
| U16 | 定理 A：适用范围内的每个普通覆盖都须使用一个半周期满足 $H_p\ge16384$ 的素数。 | [#50][p50] `PROVED / REFEREED` |
| U17 | 纯模型 $R(146)$，$Q=\varnothing$。对每一固定奇偶类，任取至多 146 个惰性素数，每个素数选一个 target，仍有正 Haar 测度未被覆盖。该计数允许正则惰性素数。 | [#50][p50] `PROVED / REFEREED` · [#3731][p3731] · [#3737][p3737] |
| U18 | P1：真实有限零点推出至少一个奇偶类存在普通覆盖，故普通非覆盖断言 (N) 推出 LP。在 pretend model 中，同一组 targets 若覆盖同一 $\alpha$ 奇偶性下的两个 sibling classes，便足以在该模型中产生有限零点。 | [#50][p50] `PROVED / REFEREED` · [#3729][p3729] · [#3732][p3732] |
| U19 | 命题 H：对归一化测度 $\mu$，$\sum_p\max_z\mu(F_p(z))\ge\sum_p1/p$。从 7 到 473899 的 19,789 个惰性素数，其倒数和已至少为一。均匀剩余类权重给出分数覆盖（fractional covering）。 | [#50][p50] `PROVED / REFEREED` · [#3734, Prop. H][propH] |
| U20 | 在原生偶指数轮廓中，对每个固定的 zero-bit 序列，极限为零与有限步灭绝几乎处处等价。存活判据用到首位碰撞方差可求和性，完整碰撞尾估计给出所需的可求和界。 | [#1674][p1674] · [#1684][p1684] `PROVED / NONE` |
| U21 | 在两个原生偶指数切片上，允许任意普通门的有限面板只要至多含 151 个活跃的 simultaneous-Wieferich 门，存活质量就严格为正。灭绝至少需要 152 个活跃门。152 个是否足够仍未决。 | [#1694][p1694] `PROVED / SELF_CHECK` |
| U22 | 对每个原整数 $n>1$ 及任一至多含两个惰性素数的 palette，均有活跃指数对避开 Q4 与这些素数。证明在 $2\le n\le3125$ 使用 3,124 个精确表示，从 $n=3126$ 起使用 864 个 CRT 类。第三个惰性素数仍可能阻断留下的指数对。 | [#3521][p3521] `PROVED / SELF_CHECK` |

## 3. 条件性结果及其假设

| 编号 | 所需假设 | 结论与证据 |
| --- | --- | --- |
| C01 | 同时满足 $3^{p-1}\equiv1\bmod p^2$ 和 $5^{p-1}\equiv1\bmod p^2$ 的 $p\equiv3\bmod4$ 素数至多有 22 个。 | C22 的有限步灭绝至少需要 23 个此类素数。复跑所得最大预算为 $4238011529/4390848000$。结合 A2 与 V，原表示计数 $R$ 满足 $\#\{n\le X:R(n)=0\}=o(X)$。全局数量上界仍待证。 [#49][p49] `CONDITIONAL / SELF_CHECK` |
| C02 | 真实模型的 $R(146)$ 使用 H1（正则素数消元，A2 §8）、H2（正则平均，C21 证明 §§1–2）、按类型恢复（typed restoration）及有限计算。资料包未附恢复引理的完整量化表述。 | 真实零点 $f_q(A)=0$ 至少需要 147 个不同的原生共同非正则惰性素数 $p>3$，且对同一个 $q$ 均有 $p^2\mid q$。内部审阅接受 H1/H2 及恢复步骤。Claude 在给定 H1/H2 的条件下接受真实模型中的推论。该数量能否保证灭绝仍未决。 [#50][p50] `PROVED / REFEREED` · [#3731][p3731] · [#3737][p3737] |
| C03 | 令 $\mathcal W$ 为底数 $3,5$ 的所有原生共同非正则惰性素数 $p>3$、$p\equiv3\bmod4$ 构成的集合。使用 C02，并假设全局 $\#\mathcal W<147$。 | 由此得到 LP，进而得到 POS。V 和二进分半论证给出 $\mathcal E$ 的自然密度为零。全局前提未获证明。该条件定理载于账本主张类型为 NONE 的稿件。 [#3734][p3734] `INFRA / NONE / SELF_CHECK` |
| C04 | 在令 47 个负向形式各有赋值恰为一的惰性素数障碍的同一算术级数上，对 16 个可容许约化线性形式使用 Dickson 素数组猜想，使其同时取分裂素数值。 | 在 $H=91$ 时，指定 H91 构型 $(16,43)$ 出现无穷多次。无条件出现性未决。#184 的必要条件尚不足以判定该问题。 [#189][p189] `CONDITIONAL / SELF_CHECK` · [#184][p184] |
| C05 | 对标签 `1694572635` 的 fixed-$U$ receiver，假设原见证进入正迹、下方根为负、高 $t$ 的 mixed qp3 chart，且相位 $j=9$。保留原见证到精确商的转换、signed tags、原 stock 的 $\gcd(e,C)=1$ 及存档剩余素因子下界 `B=296728550909`。 | 在这些前提下，指定 D13 chart 内无候选。其 33 个计算包覆盖 74 个低 $s$ 键以及 12 个高 $s$ 扇区中的 5,000 条带符号分支。进入该 chart 仍是前提。#3156 复跑的范围为 #3153 的终端审计及各 stock 的 gcd。 [#3230][p3230] `CONDITIONAL / SELF_CHECK` · [#3153][p3153] · [#3156][p3156] |
| C06 | 真实共同非正则素数存在同一组相容的固定提升（fixed lifts），使每一对原始非负指数都出现所需的、赋值恰为一的障碍。 | 由中国剩余定理（CRT）得到一个整类原整数反例。该推论已有记录，满足全域前提的见证仍未找到。 [#3732][p3732] `INFRA / NONE / SELF_CHECK` |

## 4. 尚未解决的推论

**全局正性。** 一个真实有限零点即可否定 LP，从而否定 POS。若能直接证明 LP，就可使用 A2 与 V，无须全局素数计数。若证得 C03 的数量上界，则可经 C02 得到 LP。即使列出 147 个合格素数，也只是推翻这项充分上界；是否存在相容的有限零点仍需另证。 [#3729][p3729] · [#3731][p3731] · [#3734][p3734]

**覆盖。** 普通 ACP 在一个指数类中为每个惰性素数固定一个 target。U18 的原生单类逆向仍为 `UNJUSTIFIED`，缺少共同的 sibling lifts、固定的奇素数输出和共享的 3-primary phase。命题 H 排除了依赖各素数最大纤维测度之和小于一的测度证书。整覆盖的相容性、(N)、Y-finite 和 Y-infinite 均未裁决。N2a 分类假设 $t=M$、存在低层存活者且顶层素数实现覆盖。纵向或横向二择结论及 123 行面板复跑均保留 #3735 的候选范围（`PROVED / SELF_CHECK`）。独立复核尚待完成，任意低层族的逃逸问题和 $t>M$ 的情形仍未解决。 [#50][p50] · [#3729][p3729] · [#3732][p3732] · [#3735][p3735]

**反向转移与原整数。** 模型零集具有正 Haar 测度，无法通过 U04/U05 的单向上界推出原整数例外密度的下界。反向的整数密度定理仍未建立。若要直接得到 CRT 反例类，须满足 C06。密度为一仍允许个别例外。冻结记录中，逐整数证明与经过认证的原整数反例均付阙如。 [#212][p212] · [#3732][p3732] · [#3733][p3733] · [#3521][p3521]

## 5. 十九条冻结研究路线

五组共 3,734 条账本记录。下表计数为账本行数／spine 候选数。分组总数依次为 608/43、779/7、923/17、786/9、638/3。状态描述冻结时的路线；末列说明代表成果的适用边界。17 条 ACTIVE 路线均有详细摘要，两条 UNCLEAR 路线在本次材料中只有组 README。 [K03c][stats] · [G1][g1] · [G2][g2] · [G3][g3] · [G4][g4] · [G5][g5]

| 组别 · 路线 | 状态 | 行数／spine | 有范围的结论或证据限制 | 结论边界 |
| --- | --- | --- | --- | --- |
| G1 · [`TRANSFER_DENSITY`][s-transfer_density] | `ACTIVE` | 402/38 | 已审的原整数严格上极限，见 U08。 [#2056][p2056] `PROVED / INDEPENDENT_REPLAY` | 有效界各自使用独立起点。 |
| G1 · [`LOCAL_POSITIVITY`][s-local_positivity] | `ACTIVE` | 93/4 | 纯模型固定奇偶类的 146 素数非覆盖结论，见 U17。 [#50][p50] `PROVED / REFEREED` | 真实恢复与全局 LP 分属 C02/G1。 |
| G1 · `EARLY_PHASES` | `UNCLEAR` | 46/0 | 组 README 载有七根门槛及冻结 I7 闭包。 [G1][g1] | 终端实现与无限制 AJT5 仍未决。 |
| G1 · [`POINTWISE`][s-pointwise] | `ACTIVE` | 67/1 | 精确有限覆盖，见 F01。 [#165][p165] `FINITE / SELF_CHECK` | 唯一的 spine 条目 #45 证明给定递推只可到达一个密度为零的集合。 |
| G2 · [`PELL_JR`][s-pell_jr] | `ACTIVE` | 178/3 | 对 $s=3^a+5^b>32$，$15(s-4)(s-32)$ 为平方数恰发生在 $s=34,52,754$。 [#3563][p3563] `PROVED / SELF_CHECK` | 全模数 JR3 仍未决。 |
| G2 · [`H91`][s-h91] | `ACTIVE` | 561/4 | 对整数 $x\ge34$、$33\le H\le90$，有 $U\ge\lceil35B_{\rm in}/13\rceil$。$H=91$ 时若失效，须有 $(16,43)$、空位 $41,44,45$ 及 $28224\mid t$。 [#184][p184] `PROVED / SELF_CHECK` | 该高度的无穷多次出现性依赖 C04。 |
| G2 · [`N_SERIES`][s-n_series] | `ACTIVE` | 40/0 | 对 N3 的 balanced-opposite 分配，以周期 7560 排除六对分裂素数。 [#2158][p2158] `FINITE / INDEPENDENT_REPLAY` | N1 分配、N3 字面 C、N4 符号及 N6 的第七项仍未决。 |
| G3 · [`D13`][s-d13] | `ACTIVE` | 387/5 | 两个原问题正整数见证，模 $2^{32}$ 的标签为 1694572635 和 337744603，各通过 49 个赋值格与 42 项惰性测试。 [#2339][p2339] `FINITE / INDEPENDENT_REPLAY` | C05 另有 chart 进入条件。 |
| G3 · [`GAP24`][s-gap24] | `ACTIVE` | 174/10 | 固定 $2/3<\theta\le1$，当 $X$ 充分大时，对每个 $Z\in[X/3,X]$ 及 $X^\theta\le H\le X$，两个行列式为 24 的相位均有下界 $\gg_\theta H/\log X$。 [#2276][p2276] `PROVED / SELF_CHECK` | 临界宽度仅覆盖有利起点。 |
| G3 · [`CLASS8_Q4`][s-class8_q4] | `ACTIVE` | 99/2 | 对每个实数 $X\ge2^{4096}$，在 $(0,\lfloor X\rfloor]$ 及 $(\lfloor X\rfloor,\lfloor2X\rfloor]$ 内，class-8 支撑比例均超过 86.89629375%。加权商严格大于未加权商。 [#2981][p2981] `PROVED / INDEPENDENT_REPLAY` | Q4 双高区带符号余项仍未决。 |
| G3 · [`RANK7`][s-rank7] | `ACTIVE` | 263/0 | 832 位辅助整数 $M=C-2370^2$ 为素数。 [#1178][p1178] `PROVED / INDEPENDENT_REPLAY` | 字面 $C$ 的两平方状态为 UNKNOWN。 |
| G4 · [`PADIC_LIFTS`][s-padic_lifts] | `ACTIVE` | 240/0 | 指标 7、twist 1、$x_1=1$ 时，从 231 个第四层父点出发，模 $11^{11}$ 无根。 [#439][p439] `FINITE / SELF_CHECK` | 仅限该 seed。 |
| G4 · [`BOOLEAN_SIEVE`][s-boolean_sieve] | `ACTIVE` | 295/8 | 在 $4\bmod216$ 切片与共同模 16 支撑上，投影下界 $\mathcal H/16$ 和 Selberg 上界 $\pi\mathcal H/32$ 相差因子 $\pi/2$。 [#553][p553] `PROVED / SELF_CHECK` | 限该支撑。 |
| G4 · [`ALGEBRAIC`][s-algebraic] | `ACTIVE` | 251/1 | 亏格 16 的 Picard 条件等价于一个指定有理 Kummer 类的实现。 [#1944][p1944] `PROVED / SELF_CHECK` | 该类的实现性仍未决。 |
| G5 · [`NATIVE_MISC`][s-native_misc] | `ACTIVE` | 294/0 | 按 $0\le u\le v$、$c,d\ge0$ 计数并保留两个位移 28 标签，有 $\limsup_{N\to\infty}\log(\max(1,a(N)))\log\log N/\log N=\log2$。 [#2710][p2710] `PROVED / SELF_CHECK` | 描述实际见证数的最大阶。 |
| G5 · `OTHER` | `UNCLEAR` | 18/0 | 组 README 涵盖五个独立专题，包括查询最优性、信息障碍及合成结果。 [G5][g5] | 仅保留分专题结论。 |
| G5 · [`LEAN`][s-lean] | `ACTIVE` | 194/3 | 当 $m\ge2$ 时，模 $y_m$ 的整矩阵恰在 $2m$ 的倍数处返回；指定原生例的最小阶为 23782。 [#3678][p3678] `PROVED / SELF_CHECK` | 形式化范围限于该矩阵问题。 |
| G5 · [`META`][s-meta] | `ACTIVE` | 124/0 | Wave 3 分诊记录为 STOP。 [#3733][p3733] `INFRA / NONE / NONE` | 这是该轮的行动裁决。 |
| G5 · [`TOOLING`][s-tooling] | `ACTIVE` | 8/0 | 完整标签检查器接受 8 个示例，拒绝 14 个反向对照变体。 [#3449][p3449] `INFRA / NONE / SELF_CHECK` | 尚无完整原整数反例记录。 |

### 路线记录中的差异

G1 保留 #51 固定范围复跑值 2 与参考值 47 的差异。#3723 的三个 CP-SAT 对照仍为 UNKNOWN：alpha-line 的 $N=3465$ 以及 base-2 的 $N=630,6930$。K04 给 #327 标了 X5 引用，G1 的简短回顾只列 #166、#238、#1529、#2056。#2056、#2059 仍是 spine 候选，但其取代字段使其不在另行定义的 frontier 内。 [G1][g1] · [K04][spine] · [#3723][p3723]

G2 记录 #702 对 #213 的九个恒等式与 47 个负向门的复跑，以及 #2192 对 #2172 两个印出根的更正。在 D13 中，#3230 引用了较早的 #3209 修订；回执相同是来源中的记录。#3236 正文中有两个 head 仅含 39 位十六进制数。#3366 更正 #3355 测试样本的指数注释。#3386 印出的两个证明哈希均与冻结的 #3366/#3381 字节不符。#2652 的高位尾项证据见 `HIGH-MASK.md`，#2654 缺少预期的同级 checker。#2430 更正后的半径 $X^{-13/6000}$ 仍未达到原目标。#2373 自述 C++ 复跑，账本保留 `SELF_CHECK`。 [G2][g2] · [G3][g3] · [#3236][p3236]

G4 保留 #346/#598 的未决冲突。同一指标 1、twist 1、$x_2=1$ 的秩零平面上，两条直线每个父点的第五层计数分别记为 $(p^{13},p^{14})$ 和 $(p^{14},p^{14})$。#439 的第七层链接指向第六层 #410；第七层陈述见 #415。#2063 已更正平方根截断值。#1944 的补充 Frobenius 计数只有原执行环境的记录。在 G5，#2120 的备注遗漏了 refs 所列的 #2140 复跑（52 个类、276 个目标、零命中）。#10/#25 有 PR_BODY 账本引文，另有冻结的工作流／测试证据。三个 Lean spine 条目有九条跨状态依赖边，保留原核验等级。 [G4][g4] · [G5][g5]

## 6. 79 项 spine 核验登记表

producer head 链接指向该修订版所引的源文件。79 行均保留 `SPINE_CANDIDATE` 状态。主张类型为 73 项 `PROVED`、4 项 `FINITE`、2 项 `CONDITIONAL`。核验等级为 61 项 `SELF_CHECK`、10 项 `INDEPENDENT_REPLAY`、4 项 `REFEREED`、4 项 `NONE`。14 个核验引用字段有条目，65 个为空（—）。两条条件性 spine 记录为 #49 与 #3230。K03c 最终的 88 条限定依赖例外、早先的 85 条，以及仅核摘要产生的 687 条警告（599 + 88），分属不同的验证运行。 [K04][spine] · [spine_table][register] · [K03c][gate]

**审阅栏。** `ND` 表示本次材料中没有该类审阅记录。`R146` 表示 Claude 接受并复算纯模型分支，且在给定 H1/H2 下接受真实模型的推论。`ACCEPT` 表示 Claude 接受 #197 或 #208。`GIVEN-166` 表示把 #166 作为输入后接受 #212 的归约。`INPUT` 表示使用了 #166，未逐行审阅。每一行的人类审阅栏均为 ND。W3a 的 AI 审阅和数值复跑各自保留其范围。 [#3736][p3736] · [#3737][p3737] · [K03c][gate]

| K04 序号 | PR · producer head | 路线 | 主张类型 | 核验等级 | 核验引用 | GPT 流程之外 | 人类 |
| --- | --- | --- | --- | --- | --- | --- | --- |
|1| [#45 · cae74bb74b3fe4d9af6ba3415e50492b78812b5b][p45] | `POINTWISE` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|2| [#49 · 59ac2911af5c8d0c1e0b2a1ad570fa96c2b63d82][p49] | `TRANSFER_DENSITY` | `CONDITIONAL` | `SELF_CHECK` | — | ND | ND |
|3| [#50 · 4548059e32dbbec29cc6bf597bea3591698a380c][p50] | `LOCAL_POSITIVITY` | `PROVED` | `REFEREED` | `#3731 wave3 R3`, `#3732 wave3 R4`, `#3737` | R146 | ND |
|4| [#166 · e758a42be8f61cc3ee5091f3ee6e2b04a195aefe][p166] | `TRANSFER_DENSITY` | `PROVED` | `INDEPENDENT_REPLAY` | `#3725 wave3 X5` | INPUT | ND |
|5| [#197 · 9fdecea0dffc32192dba31318407beedea1d32eb][p197] | `TRANSFER_DENSITY` | `PROVED` | `REFEREED` | `#3730 wave3 R1`, `#3737` | ACCEPT | ND |
|6| [#208 · 44bbb5b97bad5ff75649cb48895be9ed92d0f390][p208] | `TRANSFER_DENSITY` | `PROVED` | `REFEREED` | `#3730 wave3 R1`, `#3737` | ACCEPT | ND |
|7| [#212 · 6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60][p212] | `TRANSFER_DENSITY` | `PROVED` | `REFEREED` | `#3730 wave3 R1`, `#3737` | GIVEN-166 | ND |
|8| [#238 · 2fb236f820e5e9cea70e4fa71f9f661f1abf6f4a][p238] | `TRANSFER_DENSITY` | `PROVED` | `INDEPENDENT_REPLAY` | `#3725 wave3 X5` | ND | ND |
|9| [#326 · d500629173b741501781f839e681b50d8471c9e7][p326] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|10| [#327 · 1fb41d9aaa02ae0846f49dac903a61c83c8bdd8b][p327] | `TRANSFER_DENSITY` | `PROVED` | `INDEPENDENT_REPLAY` | `#3725 wave3 X5` | ND | ND |
|11| [#553 · d0fe6d7d58254808cf6b1e792a6a8f70dfb93614][p553] | `BOOLEAN_SIEVE` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|12| [#661 · f307bfd85f6d8f97173e1b71c0a49a83a0c9c834][p661] | `BOOLEAN_SIEVE` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|13| [#769 · 92c2a50c4eb015331ab439a556666e93cc0238c9][p769] | `BOOLEAN_SIEVE` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|14| [#1484 · 07fae0785f49e42c7834d71d8e4ace1ab4853c81][p1484] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|15| [#1491 · 8fc36471b3d8b48e5e61a4cb7991e8ab696d0a4c][p1491] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|16| [#1529 · dde725a74d7c85258f0a086ea28888298dd135af][p1529] | `TRANSFER_DENSITY` | `FINITE` | `INDEPENDENT_REPLAY` | `#3725 wave3 X5` | ND | ND |
|17| [#1548 · 635fd6d6e473fec8aa9da730e89c61599eefafb4][p1548] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|18| [#1629 · f1834f55f37f11fee90d809ce113af5555fb6618][p1629] | `TRANSFER_DENSITY` | `PROVED` | `INDEPENDENT_REPLAY` | `#787 Wave 131` | ND | ND |
|19| [#1664 · ac355b91da74bad52030bc287cc7196a08e19565][p1664] | `BOOLEAN_SIEVE` | `PROVED` | `NONE` | — | ND | ND |
|20| [#1674 · d424a6f1c64204019ff4058943373ab21f732656][p1674] | `LOCAL_POSITIVITY` | `PROVED` | `NONE` | — | ND | ND |
|21| [#1684 · 0e4be2b37fc484d6853b79b950c81901f709e3b6][p1684] | `LOCAL_POSITIVITY` | `PROVED` | `NONE` | — | ND | ND |
|22| [#1694 · 78c71d3165aeb4541abe9ff929a88aa732919f1a][p1694] | `LOCAL_POSITIVITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|23| [#1765 · 5b6f9b99106657f50c83059e9fb926ccbf3451c6][p1765] | `TRANSFER_DENSITY` | `PROVED` | `NONE` | — | ND | ND |
|24| [#1771 · da57c8c8020685941bb7dcae6ac63dfabe7453a2][p1771] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|25| [#1819 · 8c3b4a873d7412de90402928f78a08020724ebb0][p1819] | `BOOLEAN_SIEVE` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|26| [#1897 · fa852fcda120256ec473d1c5f6ace7622f155da1][p1897] | `BOOLEAN_SIEVE` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|27| [#1944 · 6a56d019fded8439dfdb6e48a10f8e3856c00417][p1944] | `ALGEBRAIC` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|28| [#2056 · adbde2cf4290dd8c2b7bee74fcd436da6edc9ccc][p2056] | `TRANSFER_DENSITY` | `PROVED` | `INDEPENDENT_REPLAY` | `#3725 wave3 X5` | ND | ND |
|29| [#2059 · 60f7891f82f381e59958a003c8b7a4dad67c67da][p2059] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|30| [#2060 · 33075aeebf44e6392d59cb35d9ada86ae17f3936][p2060] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|31| [#2063 · ade80b3df00823b1f638c37b96dda91706498397][p2063] | `BOOLEAN_SIEVE` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|32| [#2091 · 997ba505b28b4379bc48152b0cb01557d4a26d4d][p2091] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|33| [#2111 · aeeab7e11c4711ee9c19a75d4ed8ed5ef94f727a][p2111] | `BOOLEAN_SIEVE` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|34| [#2213 · 279becedc20f4b8b3c21aa1f5827177aedee8070][p2213] | `GAP24` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|35| [#2214 · 538f323a0cb45a67421905ebdae3b4b61383e5e6][p2214] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|36| [#2219 · 829974319f71a3ece53c681ed93c103d74a78942][p2219] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|37| [#2276 · e2909766b4ebc89e1dfbc4ea46c0225ff45d23eb][p2276] | `GAP24` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|38| [#2284 · 2652960b5d2ea8c730a7632e836ae50dcace2c75][p2284] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|39| [#2339 · 541339a9b57c213cdcf2bb21b1c9ccc3a9db7b24][p2339] | `D13` | `FINITE` | `INDEPENDENT_REPLAY` | `#2416`, `#2427` | ND | ND |
|40| [#2341 · 02375213fdf29c98b6a377e68ec123abc017d367][p2341] | `GAP24` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|41| [#2349 · e0e5c24c3a2103f5664ce9d66754c6b117b4c60b][p2349] | `H91` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|42| [#2401 · 68329d6782048a6c3bcc5ae673f1425a5381cce5][p2401] | `TRANSFER_DENSITY` | `PROVED` | `INDEPENDENT_REPLAY` | `#787 Wave 291 independent exact archive and whole-window replay` | ND | ND |
|43| [#2487 · 714e8cba2162736845f222e4658fcf2a62877618][p2487] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|44| [#2529 · 3954415a46f0db6fdbf4cb9a6152d603aecb6073][p2529] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|45| [#2556 · cf7ba210a0b9397fb3a311e0e6f4c9e3b0d9b95c][p2556] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|46| [#2560 · f325c17cc9fb90c74a129c3ffc346245afd73f85][p2560] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|47| [#2605 · 9424aa427fd11efaf9a12e03e1082d667c40597c][p2605] | `H91` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|48| [#2646 · 58090ac5fdd5f11a5966d34c7b6c2cc4fc031f1e][p2646] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|49| [#2704 · 9742e40495cdebf8fd8c3569e4ed6daa804570b5][p2704] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|50| [#2748 · 67cb0a88fd9d52148ff432d9dcbb0df08e3117b0][p2748] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|51| [#2752 · 58f46317fc04c9bb8d73e7a9086c0b9e0000d6ac][p2752] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|52| [#2773 · a4e56267fb257f807531df2977ebb01d36592f57][p2773] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|53| [#2784 · 22fa31a1606c3303b36bd6314a504888d1668b92][p2784] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|54| [#2790 · 910235b00ee22e5b9322266679ee0b4531e167ae][p2790] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|55| [#2792 · 26832d368733bf1a9aab811764879591a6e2efd5][p2792] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|56| [#2885 · d6e3bd2c6de7cfe1dd281085f32576d045dcea3d][p2885] | `CLASS8_Q4` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|57| [#2981 · b382c96b921f955832888b1ab9630adcca05c14e][p2981] | `CLASS8_Q4` | `PROVED` | `INDEPENDENT_REPLAY` | `#2985` | ND | ND |
|58| [#3066 · 6d807438f67e87e01c70657f0e652c2429ac0e2e][p3066] | `GAP24` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|59| [#3153 · 9a05d4e98b4994b7d2ff48e85abf04fabc7c8c43][p3153] | `D13` | `FINITE` | `INDEPENDENT_REPLAY` | `#3156 (pinned terminal audit and individual stock gcds)` | ND | ND |
|60| [#3164 · 37f1eef3cb7d4a50e40096ea33fadbf121f9b2a6][p3164] | `H91` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|61| [#3230 · ed8eef6311fb0dd96d3756247f3ff97250f2c59c][p3230] | `D13` | `CONDITIONAL` | `SELF_CHECK` | — | ND | ND |
|62| [#3251 · aaac3249ae5f394900181f35cc8973f78ef464f0][p3251] | `GAP24` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|63| [#3285 · d92dd047874722ffc07c0d06e0152343e672473d][p3285] | `D13` | `FINITE` | `SELF_CHECK` | — | ND | ND |
|64| [#3286 · 0589bedbea4f136589ead325322b30aaa39a92a6][p3286] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|65| [#3350 · 3f58ad0bc5b88163a4cce666756dba7e56a90d5a][p3350] | `H91` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|66| [#3355 · b8267c91eb5973d27beb1aac70e60b908d6a74db][p3355] | `GAP24` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|67| [#3366 · 19dad4590770741f1e084c2637477cedd0a15218][p3366] | `GAP24` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|68| [#3381 · 346505f1d767f72c5d56e10c124d87f16957285b][p3381] | `GAP24` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|69| [#3398 · 29a1ab1f97daf05f8bcf342268887bc92ef4c5ab][p3398] | `GAP24` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|70| [#3457 · 337cbdaaecc50d16d571f14977f977f8d46f3803][p3457] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|71| [#3536 · 836925fcd701228b11ccfadc9731c90cf5fc2ea4][p3536] | `PELL_JR` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|72| [#3540 · 9a78e5f3399be5d05f06c37ad9ba36d08a96295c][p3540] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|73| [#3563 · 4aa5f66b167ed03eefc2000f4f4ecaa66a6d4e60][p3563] | `PELL_JR` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|74| [#3569 · d60451eee997c05a936afb636c46af5f9a0eefb5][p3569] | `PELL_JR` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|75| [#3570 · 10735c66c4be74b6ab104a4b3ae01f8bc9554864][p3570] | `D13` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|76| [#3599 · f11183a12389ff8662b000f7310f55f533f279a4][p3599] | `LEAN` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|77| [#3622 · c8d3c85d4701985c003dc958411d345ad4f88966][p3622] | `LEAN` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|78| [#3661 · dfb83b9b3512e77bf84b1c21252cd0271922e328][p3661] | `GAP24` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|79| [#3678 · 7e56ff680539c5a088e8c1aba18a5912c332e295][p3678] | `LEAN` | `PROVED` | `SELF_CHECK` | — | ND | ND |

### 已记录的审阅、修正与待核凭据

#3736 的状态记录早于 #3737 的外部 AI Claude 审稿卡（2026-12-05）。A2 报告自身的 pin 仅给出 `ba7f028`。在给定 PS02 定理 3 并修正分壳示性函数及有界 $u$ 的引用后，Claude 接受引理 8、定理 9–12 及命题 13。对纯 $R(146)$，Claude 重建 5,709 个目录素因子、4,161 个惰性阶及 $4\times2301=9204$ 项预算，核对 525 个素数的质量与 805 对较大的类／素数组合。$K=146$ 时最坏值为第 11 类的 0.998929394815141；$K=147$ 时的 1.000564596242226 表示该预算未通过。仅用 Haar 测度的预算在 29 时通过，在 30 时失效。这些复算针对模型预算。对 #208 和 #212，审稿卡还记录了对照值及相位／核计数的复现。 [#3729][p3729] · [#3736][p3736] · [#3737][p3737]

补充 W3a 审稿卡（SHA-256 `ba4e6b69efc0f8413e67e33c76ec607e59061784721f6efc574b4dc0248a162f`）对 #327/#2056 的渐近界及 #2091 的两条有效整窗界给出 `ACCEPT WITH CORRECTIONS`。材料中缺少 `W3/card.md`。W3a 记录的复跑核对了有限输入和有理数结算。#166 在 $10^7$ 以外的惰性素数解析尾项占其**局部** 664.964 ppm 上界的 97.918385879233%。X5 复跑了数值阶段；无限尾、谱估计及从 Haar 测度到整数的转移仍依赖原证明。 [#166][p166] · [#327][p327] · [#2056][p2056] · [#2091][p2091] · [#3725][p3725] · [K03c][gate]

W3a 将 Chamizo（1999）命题 2.3 的分母更正为 $4\pi\sinh^2(\Delta/2)$，将 Chamizo（2022）引理 3.1 的热权比较因子更正为 $e^{-4}$。取 $D_{32}=2^{20\cdot2^{32}}$ 时，平滑指数恰为 $31/32$。Rosser–Schoenfeld 定理 7 中，取倒数后的修正因子为 $1/(1-v)$，其中 $v=1/(2\log^2 x)$。有效界论证使用 Grigor’yan–Noguchi 的显式热核，分别计入两个实前缀，并在 #1548→#2057 中使用同一参考模数 $Q$ 进行比较。两条 #2091 支线均使用系数 24 和 #2077 的 Hermite gap，全窗公式没有额外的除数 216。这些修正保留所列上界与起点。 [#1548][p1548] · [#2057][p2057] · [#2077][p2077] · [#2091][p2091] · [W3a scope][w3ascope]

**待核凭据。** W3a 缺少 2020-05-25 的 LMFDB 快照，以及 Müller（1992）定理 6.2 的同版正文。#2056 历史程序及 68 项分阶段哈希、#2057 部分旧程序、#1548 另一套 896 次移位程序的身份仍未核实。历史 R9 Markdown 的已有回执对应 71,398 字节版本；71,927 字节终稿缺少与之相符的既有摘要。这些字节数指 W3a 的历史文件。 [#2056 audit][old2056] · [#1548][p1548] · [#2057][p2057] · [W3a scope][w3ascope]

## 7. 哪些条件会改变现有结论

| 门槛 | 可核验的条件 | 后果与现状 |
| --- | --- | --- |
| G1 | 对每个可容许有限 $(q,A)$ 证明原生 LP，或给出一个真实零点。 | LP 推出 POS，再经 V 与二进分半得到密度一可表示性。一个真实零点即可否定 LP 和 POS。LP 未决。 [#3729][p3729] · [#3730][p3730] · [#3734][p3734] |
| G2 | 对全部相关素数证明 $\#\mathcal W<147$，并在 H1/H2 与 typed restoration 下应用 C02。 | C03 随即推出原整数例外集自然密度为零。找到 147 个成员只会推翻数量上界。该上界未决。 [#3731][p3731] · [#3734][p3734] |
| G3 | 证明每个素数固定一个 target 时的全局非覆盖断言 (N)。 | 正向 ACP 归约推出 LP。一个普通覆盖只认证其指定覆盖域。全局 ACP 未裁决。 [#50][p50] · [#3732][p3732] |
| G4 | 对同一可容许目标核实原生共同提升、固定奇素数输出、共享 3-primary phase，并认证其有限零点。 | 这将否定 LP。原生单类逆命题尚无充分论证。同目标双 sibling 的充分性限于 pretend model。 [#3729][p3729] · [#3732][p3732] |
| G5 | 证明反向定理：由模型零集具有正 Haar 测度推出原整数例外具有指定正密度，明确窗口与分母。 | 再有模型零集正测度，即可得到所述整数下界。反向转移未决。 [#212][p212] · [#3730][p3730] |
| G6 | 给出 C06 所需的相容固定提升，对所有原始指数对都产生赋值恰为一的障碍。 | 由 CRT 直接得到一个原整数反例类。该见证仍未找到。 [#3732][p3732] |
| G7 | 对每个 $n>1$ 证明存在表示，或对一个原整数 $n>1$ 认证其所有活跃标签均失败。 | 任一结果均可裁决猜想。扩展普查只扩大有限核验区间。逐整数问题未决。 [#165][p165] · [#3449][p3449] · [#3521][p3521] |
| G8 | 给出具有自身起点、窗口或固定格、整数分母及已认证误差项的有效不等式。 | 结论适用于所述半直线。W3a 审阅了 U12 的两条整窗界。U08 的上极限没有给出起点。 [#2056][p2056] · [#2057][p2057] · [#2091][p2091] |
| G9 | 确认审阅人、冻结来源、具体对象、已查前提及裁决，或将缺失的历史回执匹配到其精确版本。 | 相应审阅或溯源字段才会获得新凭据。人类审阅仍待进行。A303656 仍未解决。 [#3736][p3736] · [#3737][p3737] |

[p165]: https://github.com/Samsen879/a303656/blob/a0a21bc1e24da78e2effbaafdb093299bca9b691/analysis/strict_two_axis_21b/README.md
[p3736]: https://github.com/Samsen879/a303656/commit/b8c83cdd85da440eb3ee5064b83f94a16f4ab3fa
[p3734]: https://github.com/Samsen879/a303656/blob/d9f9a98f2657283e822c50981129b37e4ebd5d88/analysis/wave3/W/A303656-Wave3.tex#L119
[p3449]: https://github.com/Samsen879/a303656/blob/b76cb0296e58b87ae2611dd3bc35757bff3e321a/analysis/r8-05-original-menu-certificate-kernel/README.md#L3
[p175]: https://github.com/Samsen879/a303656/blob/9bd5b3395b8f3925335edeffd0a3e92128ef55c4/analysis/r8_norm_gcd_shadow_21b/README.md
[gate]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K03c/GATE_G1.md
[spine]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04/SPINE_REPORT.md
[p3737]: https://github.com/Samsen879/a303656/blob/7170b250758533c927ee6398175cf64c4c626361/analysis/claude_referee_2026_12_05/README.md
[p166]: https://github.com/Samsen879/a303656/blob/e758a42be8f61cc3ee5091f3ee6e2b04a195aefe/analysis/squarefree_zero_665/README.md#L3
[p197]: https://github.com/Samsen879/a303656/blob/9fdecea0dffc32192dba31318407beedea1d32eb/analysis/r9_actual_gaussian_correlation/README.md#L7
[p208]: https://github.com/Samsen879/a303656/blob/44bbb5b97bad5ff75649cb48895be9ed92d0f390/analysis/r10_actual_gaussian_growing_profile/README.md#L11
[p3730]: https://github.com/Samsen879/a303656/blob/fa27c5442f05935568fc614fd261ce3909920646/analysis/wave3/R1/card.md
[p212]: https://github.com/Samsen879/a303656/blob/6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60/analysis/r10_actual_sun_exception_density/README.md#L3
[p1529]: https://github.com/Samsen879/a303656/blob/dde725a74d7c85258f0a086ea28888298dd135af/analysis/crt-three-row-all-physical-addresses/README.md#L5
[p2091]: https://github.com/Samsen879/a303656/blob/997ba505b28b4379bc48152b0cb01557d4a26d4d/analysis/selected-marked-primes-reference-effective-window-117/README.md#L3
[p238]: https://github.com/Samsen879/a303656/blob/2fb236f820e5e9cea70e4fa71f9f661f1abf6f4a/analysis/r12_joint_phase_228ppm/README.md#L3
[p327]: https://github.com/Samsen879/a303656/blob/1fb41d9aaa02ae0846f49dac903a61c83c8bdd8b/analysis/r12_fully_fresh_second_moment/README.md#L21
[p2056]: https://github.com/Samsen879/a303656/blob/adbde2cf4290dd8c2b7bee74fcd436da6edc9ccc/analysis/analysis/pro_all43_strict_asymptotic/README.md#L3
[p2059]: https://github.com/Samsen879/a303656/blob/60f7891f82f381e59958a003c8b7a4dad67c67da/analysis/profiled-mod43-global-224201585006408/README.md#L17
[p2060]: https://github.com/Samsen879/a303656/blob/33075aeebf44e6392d59cb35d9ada86ae17f3936/analysis/shared-43-127-actual-window-224201493278458/README.md#L7
[p2057]: https://github.com/Samsen879/a303656/blob/44316a4502ed45df8908caa74749ac0c0664dcf1/analysis/analysis/pro_effective_window_174/FINITE_WINDOW_THEOREM.md#L271-L297
[p2219]: https://github.com/Samsen879/a303656/blob/829974319f71a3ece53c681ed93c103d74a78942/analysis/actual-window-s68-bandwise-signed-clipping/README.md#L3
[p2401]: https://github.com/Samsen879/a303656/blob/68329d6782048a6c3bcc5ae673f1425a5381cce5/analysis/r6_webq1_tighter_s64_s65_whole_window/README.md#L8
[p3729]: https://github.com/Samsen879/a303656/blob/4812922ceaaca845b59d21f87cdb61acac6e1da2/analysis/wave3/R2/card.md
[p50]: https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/README.md#L41
[p3731]: https://github.com/Samsen879/a303656/blob/d7100501ad1a6bce88999055966fcb2d01354c4d/analysis/wave3/R3/card.md
[p3732]: https://github.com/Samsen879/a303656/blob/4641caa8b62bd9abf8da5a14e8c7c31fcf3c8520/analysis/wave3/R4/card.md
[propH]: https://github.com/Samsen879/a303656/blob/d9f9a98f2657283e822c50981129b37e4ebd5d88/analysis/wave3/W/A303656-Wave3.tex#L431
[p1674]: https://github.com/Samsen879/a303656/blob/d424a6f1c64204019ff4058943373ab21f732656/analysis/analysis/native-even-profile-extinction-criterion/README.md#L1
[p1684]: https://github.com/Samsen879/a303656/blob/0e4be2b37fc484d6853b79b950c81901f709e3b6/analysis/analysis/native-even-complete-collision-summability/README.md#L3
[p1694]: https://github.com/Samsen879/a303656/blob/78c71d3165aeb4541abe9ff929a88aa732919f1a/analysis/analysis/native-ancestor-extinction-threshold-152/README.md#L1
[p3521]: https://github.com/Samsen879/a303656/blob/dbeb81e0db7b95ffcb73456d846873ef8ff1dc1b/analysis/r9-05-uniform-two-inert-primes/README.md
[p49]: https://github.com/Samsen879/a303656/blob/59ac2911af5c8d0c1e0b2a1ad570fa96c2b63d82/analysis/triage_wave_2026_11_14/README.md#L70
[p189]: https://github.com/Samsen879/a303656/blob/c09169e1401a8aded33403dc857175c9d7a0c657/analysis/r9_h91_negative_crt/README.md
[p184]: https://github.com/Samsen879/a303656/blob/16fede18a64cf24b70648555b2ab71d2f2929e51/analysis/r8_short_window_90_and_gate_91/README.md
[p3230]: https://github.com/Samsen879/a303656/blob/ed8eef6311fb0dd96d3756247f3ff97250f2c59c/analysis/d13-fixed-u-mixed-qp3-j9-composition/A303656_Wave450.txt#L5
[p3153]: https://github.com/Samsen879/a303656/blob/9a05d4e98b4994b7d2ff48e85abf04fabc7c8c43/analysis/d13_j9_final_two_signed_keys/README.md#L5
[p3156]: https://github.com/Samsen879/a303656/blob/f322c99910898fdacf286f45d6f5dee57e2db255/analysis/wave432-d13-independent-terminal-ledger/AUDIT.md#L5
[p3735]: https://github.com/Samsen879/a303656/blob/eb24e40d765d1a0129b92f494878d22613a6d346/analysis/wave3/N2a/card.zh.md
[p3733]: https://github.com/Samsen879/a303656/blob/d02d4ead2f4a93c640d17040f42cc0ee838a32f6/analysis/wave3/TRIAGE/STATUS.md
[stats]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K03c/STATS.md
[g1]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G1/README.md
[g2]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G2/README.md
[g3]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G3/README.md
[g4]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G4/README.md
[g5]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G5/README.md
[s-transfer_density]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G1/ROUTE_SUMMARY_TRANSFER_DENSITY.md
[s-local_positivity]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G1/ROUTE_SUMMARY_LOCAL_POSITIVITY.md
[s-pointwise]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G1/ROUTE_SUMMARY_POINTWISE.md
[s-pell_jr]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G2/ROUTE_SUMMARY_PELL_JR.md
[p3563]: https://github.com/Samsen879/a303656/blob/4aa5f66b167ed03eefc2000f4f4ecaa66a6d4e60/analysis/pell-split-label-full-classification/PROOF.md#L3
[s-h91]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G2/ROUTE_SUMMARY_H91.md
[s-n_series]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G2/ROUTE_SUMMARY_N_SERIES.md
[p2158]: https://github.com/Samsen879/a303656/blob/076f8b201992910ffa1c3770bac71027b09fbcbe/analysis/n3-all-six-opposite-split-support-covers/README.md
[s-d13]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G3/ROUTE_SUMMARY_D13.md
[p2339]: https://github.com/Samsen879/a303656/blob/541339a9b57c213cdcf2bb21b1c9ccc3a9db7b24/analysis/r5-p6-original-d13-seven-two-middle-witnesses/README.md#L5
[s-gap24]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G3/ROUTE_SUMMARY_GAP24.md
[p2276]: https://github.com/Samsen879/a303656/blob/e2909766b4ebc89e1dfbc4ea46c0225ff45d23eb/analysis/web4-o4-gap24-boolean-two-thirds/README.md#L3
[s-class8_q4]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G3/ROUTE_SUMMARY_CLASS8_Q4.md
[p2981]: https://github.com/Samsen879/a303656/blob/b382c96b921f955832888b1ab9630adcca05c14e/analysis/class8-positive-double-fibre-4096/PROOF.md#L259
[s-rank7]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G3/ROUTE_SUMMARY_RANK7.md
[p1178]: https://github.com/Samsen879/a303656/blob/be9f280ca12a218554c8fdfa7d69ccb66cf95207/analysis/rank7-prime-real-disc-2370/README.md#L3
[s-padic_lifts]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G4/ROUTE_SUMMARY_PADIC_LIFTS.md
[p439]: https://github.com/Samsen879/a303656/blob/26c05f3a53d0671e1f62a639762d2c4968f71d4d/analysis/index7_cubic_jet_closure/README.md#L1
[s-boolean_sieve]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G4/ROUTE_SUMMARY_BOOLEAN_SIEVE.md
[p553]: https://github.com/Samsen879/a303656/blob/d0fe6d7d58254808cf6b1e792a6a8f70dfb93614/analysis/native-boolean-pair-sieve-pi-gap/README.md#L4
[s-algebraic]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G4/ROUTE_SUMMARY_ALGEBRAIC.md
[p1944]: https://github.com/Samsen879/a303656/blob/6a56d019fded8439dfdb6e48a10f8e3856c00417/analysis/analysis/original_genus16_kummer_trace_wave201/theorem.md#L1
[s-native_misc]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G5/ROUTE_SUMMARY_NATIVE_MISC.md
[p2710]: https://github.com/Samsen879/a303656/blob/1f7965b81a53d467d4b0ba72e9b7024e4fd08fed/analysis/ordinary-witness-maximal-order/PROOF.md#L17
[s-lean]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G5/ROUTE_SUMMARY_LEAN.md
[p3678]: https://github.com/Samsen879/a303656/blob/7e56ff680539c5a088e8c1aba18a5912c332e295/analysis/lean-exact-native-pell-fundamental-order/README.md#L20
[s-meta]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G5/ROUTE_SUMMARY_META.md
[s-tooling]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G5/ROUTE_SUMMARY_TOOLING.md
[p3723]: https://github.com/Samsen879/a303656/blob/ac33b20b8eec2ab8220ac62a9302a57cb6abe32a/analysis/wave3/X2/README.md
[p3236]: https://github.com/Samsen879/a303656/blob/fad8d9ae2b86c030055841e1abd0b5cdedb43775/analysis/d13-literal-chart-entry-audit/A303656_Wave451.txt#L97
[register]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04/spine_table.md
[p45]: https://github.com/Samsen879/a303656/blob/cae74bb74b3fe4d9af6ba3415e50492b78812b5b/analysis/finite_recursion_no_go/README.md#L20
[p326]: https://github.com/Samsen879/a303656/blob/d500629173b741501781f839e681b50d8471c9e7/analysis/research/r12_combined_tail_226779ppm/README.md#L3
[p661]: https://github.com/Samsen879/a303656/blob/f307bfd85f6d8f97173e1b71c0a49a83a0c9c834/analysis/r12-cross-label-absolute-boolean-barrier/proof.md#L1
[p769]: https://github.com/Samsen879/a303656/blob/92c2a50c4eb015331ab439a556666e93cc0238c9/analysis/r12-boolean-sieve-growing-precision-mean-saturation/README.md#L3
[p1484]: https://github.com/Samsen879/a303656/blob/07fae0785f49e42c7834d71d8e4ace1ab4853c81/analysis/a303656-zero-event-paid-seven-marker-capacity/README.md#L22
[p1491]: https://github.com/Samsen879/a303656/blob/8fc36471b3d8b48e5e61a4cb7991e8ab696d0a4c/analysis/a303656-zero-event-paid-seven-two-row-capacity/README.md#L3
[p1548]: https://github.com/Samsen879/a303656/blob/635fd6d6e473fec8aa9da730e89c61599eefafb4/analysis/actual-gaussian-shift-effective-raw-moment/README.md#L26
[p1629]: https://github.com/Samsen879/a303656/blob/f1834f55f37f11fee90d809ce113af5555fb6618/analysis/euler-weighted-physical-window-smaller-double-exponential-threshold/README.md#L9
[p1664]: https://github.com/Samsen879/a303656/blob/ac355b91da74bad52030bc287cc7196a08e19565/analysis/analysis/native-complete-local-l2-projection/README.md#L1
[p1765]: https://github.com/Samsen879/a303656/blob/5b6f9b99106657f50c83059e9fb926ccbf3451c6/analysis/analysis/native-all-inert-conductor-spectral-tail/README.md#L3
[p1771]: https://github.com/Samsen879/a303656/blob/da57c8c8020685941bb7dcae6ac63dfabe7453a2/analysis/analysis/moving_first_moment_all_fixed_log_powers/README.md#L1
[p1819]: https://github.com/Samsen879/a303656/blob/8c3b4a873d7412de90402928f78a08020724ebb0/analysis/analysis/native_kappa_one_direction_natural_order/README.md#L15
[p1897]: https://github.com/Samsen879/a303656/blob/fa852fcda120256ec473d1c5f6ace7622f155da1/analysis/analysis/native-sieve-sos-restriction-optimality/README.md#L19
[p2063]: https://github.com/Samsen879/a303656/blob/ade80b3df00823b1f638c37b96dda91706498397/analysis/native-boolean-split-smooth-moving-shift/README.md#L3
[p2111]: https://github.com/Samsen879/a303656/blob/aeeab7e11c4711ee9c19a75d4ed8ed5ef94f727a/analysis/native-pair-selberg-square-level-obstruction/README.md#L13
[p2213]: https://github.com/Samsen879/a303656/blob/279becedc20f4b8b3c21aa1f5827177aedee8070/analysis/native-gap24-boolean-long-window-entrance/README.md#L3
[p2214]: https://github.com/Samsen879/a303656/blob/538f323a0cb45a67421905ebdae3b4b61383e5e6/analysis/actual-weighted-raw-m1-effective-s70/README.md#L3
[p2284]: https://github.com/Samsen879/a303656/blob/2652960b5d2ea8c730a7632e836ae50dcace2c75/analysis/web4-o1-convolution-joint-tail/README.md#L3
[p2341]: https://github.com/Samsen879/a303656/blob/02375213fdf29c98b6a377e68ec123abc017d367/analysis/r5-p4-actual-brun-critical-window-obstruction/README.md#L3
[p2349]: https://github.com/Samsen879/a303656/blob/e0e5c24c3a2103f5664ce9d66754c6b117b4c60b/analysis/r5-p5-native-two-trace-thickening/README.md#L5
[p2487]: https://github.com/Samsen879/a303656/blob/714e8cba2162736845f222e4658fcf2a62877618/analysis/whole-window-deep-power-onset-1/README.md#L3
[p2529]: https://github.com/Samsen879/a303656/blob/3954415a46f0db6fdbf4cb9a6152d603aecb6073/analysis/whole-window-L20-uniform-factor-one/ONE_THEOREM.md#L5
[p2556]: https://github.com/Samsen879/a303656/blob/cf7ba210a0b9397fb3a311e0e6f4c9e3b0d9b95c/analysis/whole-window-L20-actual-lcm-gaps/ORDER_GAP_THEOREM.md#L3
[p2560]: https://github.com/Samsen879/a303656/blob/f325c17cc9fb90c74a129c3ffc346245afd73f85/analysis/l20-weighted-hexagon-joint-order/WEIGHTED_HEXAGON.md#L57
[p2605]: https://github.com/Samsen879/a303656/blob/9424aa427fd11efaf9a12e03e1082d667c40597c/analysis/h91-complete-marked-progression-moving-offset/PROOF.md#L5
[p2646]: https://github.com/Samsen879/a303656/blob/58090ac5fdd5f11a5966d34c7b6c2cc4fc031f1e/analysis/l20-adaptive-signed-bonferroni/SIGNED_BONFERRONI_CAP.md#L1
[p2704]: https://github.com/Samsen879/a303656/blob/9742e40495cdebf8fd8c3569e4ed6daa804570b5/analysis/q1-conditional-mod8-bulk-at-79m/README.md#L3
[p2748]: https://github.com/Samsen879/a303656/blob/67cb0a88fd9d52148ff432d9dcbb0df08e3117b0/analysis/ordinary-second-moment-leading-constant/MOMENT.md#L12
[p2752]: https://github.com/Samsen879/a303656/blob/58f46317fc04c9bb8d73e7a9086c0b9e0000d6ac/analysis/ordinary-moment-leading-constant-interval/PROOF.md#L5
[p2773]: https://github.com/Samsen879/a303656/blob/a4e56267fb257f807531df2977ebb01d36592f57/analysis/ordinary-mod3-even-half-gap-canonical-charts/PROOF.md#L12
[p2784]: https://github.com/Samsen879/a303656/blob/22fa31a1606c3303b36bd6314a504888d1668b92/analysis/ordinary-joint-mod15-squarefree-determinant-correlation/PROOF.md#L24
[p2790]: https://github.com/Samsen879/a303656/blob/910235b00ee22e5b9322266679ee0b4531e167ae/analysis/individual-ordinary-norm-mod60/PROOF.md#L13
[p2792]: https://github.com/Samsen879/a303656/blob/26832d368733bf1a9aab811764879591a6e2efd5/analysis/aggregate-mod60-ordinary-norm-moments/PROOF.md#L8
[p2885]: https://github.com/Samsen879/a303656/blob/d6e3bd2c6de7cfe1dd281085f32576d045dcea3d/analysis/class8-exact-bit-onset-1402086/PROOF.md#L203
[p3066]: https://github.com/Samsen879/a303656/blob/6d807438f67e87e01c70657f0e652c2429ac0e2e/analysis/gap24_all_nonzero_balanced_bulk/PROOF.md#L5
[p3164]: https://github.com/Samsen879/a303656/blob/37f1eef3cb7d4a50e40096ea33fadbf121f9b2a6/analysis/h91-bounded-oriented-relative-norm/PROOF.md#L3
[p3251]: https://github.com/Samsen879/a303656/blob/aaac3249ae5f394900181f35cc8973f78ef464f0/analysis/gap24-macroscopic-absolute-barrier/PROOF.md#L25
[p3285]: https://github.com/Samsen879/a303656/blob/d92dd047874722ffc07c0d06e0152343e672473d/analysis/d13-complete-reduced-owner33-prime-floor/PROOF.md#L13
[p3286]: https://github.com/Samsen879/a303656/blob/0589bedbea4f136589ead325322b30aaa39a92a6/analysis/wave461-s77-joint-head-explicit-improvement/A303656_Wave461_joint_head.txt#L8
[p3350]: https://github.com/Samsen879/a303656/blob/3f58ad0bc5b88163a4cce666756dba7e56a90d5a/analysis/h91-locked-clock-exact-two-prime-and-panel-coverage/PROOF.md#L7
[p3355]: https://github.com/Samsen879/a303656/blob/b8267c91eb5973d27beb1aac70e60b908d6a74db/analysis/a303656-gap24-shorter-good-start-gaps/PROOF.md#L12
[p3366]: https://github.com/Samsen879/a303656/blob/19dad4590770741f1e084c2637477cedd0a15218/analysis/a303656-gap24-log-scale-transfer-audit/PROOF.md#L5
[p3381]: https://github.com/Samsen879/a303656/blob/346505f1d767f72c5d56e10c124d87f16957285b/analysis/a303656-gap24-origin-radius-barrier/PROOF.md#L12
[p3398]: https://github.com/Samsen879/a303656/blob/29a1ab1f97daf05f8bcf342268887bc92ef4c5ab/analysis/r7-04-negative-brun-every-true-window/PROOF.md#L44
[p3457]: https://github.com/Samsen879/a303656/blob/337cbdaaecc50d16d571f14977f977f8d46f3803/analysis/r8-06-complete-window-seven-thirtieths/README.md#L3
[p3536]: https://github.com/Samsen879/a303656/blob/836925fcd701228b11ccfadc9731c90cf5fc2ea4/analysis/r10-05-fresh-lr34-jr3-reduction/PROOF.md#L85
[p3540]: https://github.com/Samsen879/a303656/blob/9a78e5f3399be5d05f06c37ad9ba36d08a96295c/analysis/r10-06-shared-conductor-early-window/AUDIT.zh.md#L5
[p3569]: https://github.com/Samsen879/a303656/blob/d60451eee997c05a936afb636c46af5f9a0eefb5/analysis/jr6-native-lcm-return-tower/PROOF.md#L21
[p3570]: https://github.com/Samsen879/a303656/blob/10735c66c4be74b6ab104a4b3ae01f8bc9554864/analysis/d13-zero-gaussian-descent/README.md#L11
[p3599]: https://github.com/Samsen879/a303656/blob/f11183a12389ff8662b000f7310f55f533f279a4/analysis/lean-complete-split-label-classification/README.md#L6
[p3622]: https://github.com/Samsen879/a303656/blob/c8d3c85d4701985c003dc958411d345ad4f88966/analysis/lean-odd-inert-norm-exclusion/README.md#L7
[p3661]: https://github.com/Samsen879/a303656/blob/dfb83b9b3512e77bf84b1c21252cd0271922e328/analysis/gap24-endpoint-paired-absolute-gram-crossings/README.md#L7
[p3725]: https://github.com/Samsen879/a303656/blob/9d78cf8cc177790d847ec9266b3ff837cdcc1cef/analysis/wave3/X5/README.md
[p2077]: https://github.com/Samsen879/a303656/blob/5f185f872d60bcf0a21708edd9cb3858251b1278/analysis/quadratic-hermite-gap-effective-window-135/README.md#L46-L56
[w3ascope]: https://github.com/Samsen879/a303656/blob/ed00eaa716c576f4b834d33aba66968f378f70da/analysis/consolidation/K05/W3_packet.md#L3-L30
[old2056]: https://github.com/Samsen879/a303656/blob/adbde2cf4290dd8c2b7bee74fcd436da6edc9ccc/analysis/analysis/pro_all43_strict_asymptotic/independent-audit.md#L17-L35
