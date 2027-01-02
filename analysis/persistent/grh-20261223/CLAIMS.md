# RESULT CARD 索引

**全卡勘误。** 本分支旧 (1149) 漏了因子 2。所有直接或间接使用旧 (1144)、(1145)、(1219) 或相同零点估计的卡，统一服从 [CORRECTION](CORRECTION.md) 的适用范围，历史阈值不能直接引用。冻结结果不变。

A303656 尚未解决。P-GRH 按取得结果的顺序编号。基线引用 P-NTAIL 均指 746e4ff051208df29c8ecaf2069cc1875ced14c8。前置定义不另记成果卡。

合并索引（原卡见 31339ba9e）。P-GRH-04、12、56、59 是 P-GRH-84 的前缀分段，52、53、69 合入 82，64、72 合入 83。原号仍用于逐段引用，各段均为 FINITE COMPUTATION、PARTIAL。原卡见 ae94dd898 的第二组合并为 07 入 06、11 入 10、21 入 20，三组均为 CONDITIONAL、PARTIAL。每组两行界分别使用，不把它们的额度相加。各正文、编号、证明与引用保留。

第三组（原卡见 49b322579）按同文的引理与应用合并。18 入 17、27 入 26、29 入 28、31 入 30、61 入 60。每张卡的两段分别保留原量词与费用，原号用于定位正文。

第四组（原卡见 892258716）合并 66 入 65、78 入 74、92 入 91、94 入 97、102 入 101。方括号给出分项的原尾号，条件、依赖与结论各自对应，旧号仍可定位。

=== RESULT CARD ===
Claim ID: P-GRH-01
Lane / sub-task / target: A / 原价分窗 / N-COND
Headline (one sentence): 四十亿前缀的完整二进窗内项下降，增量增长来自两方向跨窗项。
Claim type: FINITE COMPUTATION
Polarity: NEUTRAL
Exact statement(s): GRH.md §5 两张表与三行整数区间。F0 有 94650316 个标签、400820586648 个有序项，F 再加 102372 项后 10^18 Y(F) 在 [5181480010946251,5181480011638148]。
Hypotheses / conditions (verbatim): 取 10^7 < p ≤ 4000000000 的全部惰性素数为 F0，另加 5415470351、8705089891 为 F。按 schedule C 和 1/H 计 (9)，每对按两端较大素数所在二进窗计入，额外两颗单列。无 GRH 输入。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P113 (Y5)、P208 生成器与两颗越界标签，D-CRIT §5。无外部定理。
Proof location (section numbers of this report): GRH.md §§5、5.1。
Most fragile step: 按窗反演时下整质量和人数分别作差，异组乘 2，同组全阵不乘。
Numerical checks done (what, code location, result): code/regen.sh、code/windows.sh。全量合并哈希一致，六段四类逐格与旧表相交，四门槛的小面板真实及形式项对照通过。
What this does NOT show: 不给任何无限尾部衰减率，未复证小共同阶枚举的完备性。
Inputs still missing for the target: (1) 的剩余原价及双向交叉上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 保留共同低位和两轴不平衡的 Euler 抽样，检查窄窗偏差。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-02
Lane / sub-task / target: A / (W5) 量级 / N-COND
Headline (one sentence): 保留低位 gcd 和双轴的主模型预估余价约 0.01279，支持继续研究。
Claim type: HEURISTIC
Polarity: POSITIVE (toward (N))
Exact statement(s): GRH.md §6 的 M4 对 q≤10^8 的 (W5) 左端模拟值 0.0127893212，两方向前缀交叉 0.0056628491，尾内 0.0071264721。后续十进段按 0.20 几何比外推后为 0.0127906162。
Hypotheses / conditions (verbatim): 对 p=2CD+1 用 GMP probable-prime 测试。C=1 时测真实两阶。C>1 时把 9、25 视作阶 CD 的循环群中两个独立均匀元素，不同 p 间独立。对角独立于异素数求和另算。q>10^8 的每十进段费用假设为前段的 0.20 倍。无 GRH 输入。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P113、P208、P211；P-GRH-01；无外部定理作为证明。
Proof location (section numbers of this report): GRH.md §§6.1–6.3，模型及检验。
Most fragile step: 大 C 上的随机元素模型和未观察到的极端价格，批间波动不能度量这些误差。
Numerical checks done (what, code location, result): bash code/model.sh，12 批 214800000 次，71528 对形式核等式，后四窗校准差约 −1.11%。
What this does NOT show: 不推出 T 或收敛，未给出数学意义上的置信上界。
Inputs still missing for the target: 显式的全范围加权证明。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 处理主导的跨窗及中等 top，并把指标数量估计与原价分开。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-03
Lane / sub-task / target: A / 显式惰性完全分裂计数 / N-COND
Headline (one sentence): 两域的平滑 explicit formula 给出从 X=2 起的双指标、附加同余一致上界。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): SPLIT §1 (3)。实数 X≥2，m 奇正整数，u,v|m，d=uvφ(m)，c=3^(1−1/u)5^(1−1/v)。X<p≤2X，p>3 惰性，m|M，u|M/h，v|M/g 的 log p 之和至多 1/(2d)+min{(29/40)X/d+(9/2)√X log(4dc),(59/100)X/d+(32/5)√X log(4dc)}。 同一范围还有 LOGSPLIT (1144c) 的直接估计与倒数权估计。特别当 $V=\log X\ge20,d\le\sqrt X/(120V)$ 时，(3) 支撑的素数个数和 $\sum 1/(p-1)$ 各至多 $.5322 X/(dV)$、$.3691/(dV)$。 对奇 m≥3 还有 ZETAR (1188) 的有限高度调和和留数公式，零点项模≤log(64dc)/(√y log y)，y≥65536；(1184) 的有限修正满足 (1193)。 PARITYEDGE (1218)、(1219c)、(1220) 在 3∤m、可解零目标的 (1144c) 两行主项各减半，log 内另乘 √20。 另在 (1292) 的完整格上有 (1293) 和 (1299)，只须第一族 (1,1,1),(f,1,1) 的 GRH，f 是对应非主 Dirichlet 字符导子。 (1382) 以自相关精确计入三角变换的零点模和，适用于完整格 k≥18g，g=4,8，r=1,2。 精确共同指标可用 (1563)–(1564)，同权容斥 (1567) 只对好素数幂要求非负。 POWERCLASS (2706) 的平滑一次素数和允许对 Frobenius 取任意正幂 k，单轴素数幂误差 ≤3{DT log(100M³(T+2))+37}。多混合根用 (2713) 的 3^J。 (2779) 给长对数区间完全分裂素数幂总质量，(2780) 在 X^.445≤ℓ≤2X^.445、log X≥256 时每轴对 p≤4X 至多 1.1 log X，(2781) 用固定支撑 100001 给高度权 <4 log n。 另有 RAYGAUSS (3123)–(3125)。在 $1<t\mid m$ 且 $m$ 奇时，每个模 $4m$ 角色与一个本原混合方向的乘积有次数 $\varphi(t)$ 的实部公式，$\ln Q\le2\varphi(t)\ln(30mt)$。 VERTICAL (3455)–(3458) 对每个复角色保留整重数，Q^(1/d)≤900mn³。 勘误 (1144c)、(1145c)、(1219c) 见 CORRECTION。另有 (3641) 的全质量两式，U<.51108，V<.353948，误差系数 √2·2.243 和 2.243，log 内 12b。原 (1144)、(1145)、(1219) 及 (1563)–(1564) 的左边统一乘 .99 即成立。 (3792)–(3795) 对 88 等分取主项 .505913、.350512，倒数权误差 $2.4652\sqrt X\log(15B_*)$，常权误差再乘 $\sqrt2$，$B_*$ 可按 (3780) 取。 HALFWEIGHT (4030)–(4037) 对每个奇 d，P^−(d)^4>d，L=ln d≥40，在 d|C_p、p^.24≤d≤e·p^.25 的整段，∑√p/M<1/2−1/(400L)。L≥510 时上端可用 e^1.09·p^.25，改为 1/2−1/(1000L)。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 (1219) 直接使用第一族 ([60,m],u,v)，中间域按 (1220) 推出。 (1382) 用第一族 (1,1,1),(f,1,1) 的同一零点假设，模数奇且全部素因子≤2^17，f 为非主字符的导子。 (1561) 中 224≤j<384，正奇数 C,d，2^l<C≤2^h，U≤j/2−lg(.693148j)−3h，lg d≤z≤U+48，(1563) 仅 z≤U。符号按 EXACTSIEVE §1 四列。 POWERCLASS §§1–3 只用下述子族。对每个正奇数 $M$，令 $t=1$ 或 $t$ 为整除 $M$ 的素数正次幂。对 $(u,v)=(t,1),(1,t)$，取 $\zeta_M=\exp(2\pi i/M)$ 和正实根。数域 $\mathbb Q(\zeta_M,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 其 §4 改为对每个正奇数 M 和正因子 u|M，第一族 (M,u,u) 的 Dedekind zeta 全部 0<Re s<1 的零点均有 Re s=1/2。 BANDMASS 用第一族中实际 (n,u,v)，n≥3 奇或4|n、u,v 是 n 的奇因子。(2780) 限第一族 (ℓ,ℓ,1) 或 (ℓ,1,ℓ)。形式版 (2781) 要非负局部有限对称点列，非负系数及对所列支撑全部测试的 (355)，log n≥256。 (3123)–(3125) 只取上文第二族的 $(m,t,t)$，$m$ 奇，$1<t\mid m,(w_1,w_2,t)=1$。 3≤n|m 均奇，取 VERTICAL §1，单个第二族 (m,n,n)。 (3641)–(3647) 的普通列仅用两族 (m,u,v)，符号列仅第一族 ([60,m],u,v)，容斥各项取 EXACTSIEVE (1565) 的 m_s,Cs,Cs。 (3792) 沿用本卡 GRH，$X\ge2,\ m$ 奇，$u,v\mid m$，普通和自动列两族 $(m,u,v)$，(1565) 需添加二次根的列第一族 $([60,m],u,v)$。各项先同权后作容斥。 HALFWEIGHT §1 第一族 (d,d,d)，仅对固定 d 作假设即可得该 d 的界。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P98 (Z1)–(Z2)、KUMMER (Z9)、P205 §§1.1–1.4、P206 §2 的边界乘积论证。无外部计数定理。 单位指数和体积用 MULTIPLICITY §3.1 的证明。 基线 WINDOWS §1.2 与 PRODUCTSIEVE §2 的导子及零点论证。 (1294)–(1295)，P-GRH-30 (121)。 P-GRH-34 (1218)–(1220)，基线 P-NTAIL-98。 P205、SPLIT §§2.3、3.1，SUBFIELD §1，HATSEAL §2，TRACEFIT §1.1 的真域反演。 (355)、(2313)、(2325) 的真域公式。 P-GRH-103 RAYTRACE §§2–4、104 TRACEFIT §1.1 的反演及 P205。 P-GRH-103 (3780)–(3791)、(3643)–(3646)。 P-GRH-103 (3780)–(3781)、104 (355)、03 (2779)、126 (2846) 的移位核证明。
Proof location (section numbers of this report): SPLIT §§2–4，具体 GRH 使用在 §4。 LOGSPLIT.md §§1–3，零点假设只在 §2。 ZETAR §§1–4.1，GRH 只在 (1188) 的零点项及 (1194) 的 (1144)，两个域都取本三元组。 PARITYEDGE.md §§1–3。 HATSEAL §§1–4。 AUTOHAT.md §§1–4。 EXACTSIEVE.md §§1–3。 POWERCLASS.md §§1–4，特别 (2709) 向固定域传递。 BANDMASS.md §§1–4。 RAYGAUSS.md §§1–4。 VERTICAL §§1–2。 CORRECTION、TRIANGLE47 §§1–4。 TRIANGLE88 §§1–3。 HALFWEIGHT §§1–4。
Most fragile step: χ4(NI) 的带权格积分在零频处严格抵消，给出按重数包含。m=1 的 Gamma 差单算。 (1148) 在实点区间的两个尾积分用端点有理函数放大。 (1188) 在移除 S 及高次幂时留正项 D，(1189) 的 0 极点不能丢。 (1220) 在开带只需处理 t→0 的非零频和，零频仅在 s=1 出现极点。 有符号列的 λ_a 在添 3 后可能不再是 1/2。通用列不筛 5。 (3126) 只在绝对剩余次数 1、2 用互反律；(3128) 的相位在对偶类变换下须一致。
Numerical checks done (what, code location, result): python3 -I -B -S code/split.py，分数及整数开方核表，70 个迹矩阵、107 个模 4 范数、9900 个局部系数、104315 个分裂判定和 5100 个实窗均 PASS。 code/logsplit.py 以有理端点、5100 组实窗检验 (1144)。 code/zetar.sh、zetar.py、zetacheck.py 对 118 个三元组取八个交叠区间；四群共 16000 次检查，通过。 parityedge.py 核对 188 个独立性分量、18465 个 Legendre 符号和 3978 个窗。 hatseal.py 核 72 个平凡和及 12528 个非主和，并用有理上下端验证 .193、3.1 等。 autohat.py 对 (1385)、(1387)、低段素数幂用有理数上界，另 12600 个格实测通过。 exactsieve 核 28350 个次数项和 26775 个局部素数幂。 code/powerclass.py 核 960 份密度和 916400 份平移、126400 个局部项、72 个实际平滑和。 code/bandmass.py 215 个域参数，645 条上界，最坏比值向上取 .913953，含 2741 个高幂。 raygauss.py 两次核 6 个圆分整数商环的有限变换及 1272 个实部读数。 vertical.py 核 3723 对模数、660 个移位乘积样本、9568 对相位。 code/triangle47.py 以 236 个整数系数和 32770 个有理点核全部频率，Gamma、极点和 2–32 的素理想误差合计上界 3.959788，双跑通过。 triangle88.py 的 65538 个有理点、插值、符号项和全部常数两次通过。 code/halfweight.py 有理比较两行全部 Taylor 系数及 2064 处端点和内点，缩尺 39321 颗中 32 个 (d,p) 分裂条件通过。
What this does NOT show: 不能把主项当作大模数真密度，不能把数值起点 X=2 用作加权尾界的起点。 (2713) 不能仅靠逐项估计排除 (2231) 的局部替换。 对全部 ℓ 求和仍未达到 (2743a)。
Inputs still missing for the target: 大指标例外及有权桥段。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 将分裂估计和同轮权结合，核算允许的模数范围。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-05
Lane / sub-task / target: A / 短轴例外矩 / N-COND
Headline (one sentence): 对一次 inflation 的例外权用小素因子整个前缀及平方因子，得到显式可调的加权界。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): MOMENTS §§2–2.4 的 (10) 和 (11)，X=2^j，V=log X，P=1+V，0<η≤1/4，b≥2，β≥1，ηβ>(1−η)log b，V≥max(100,16 exp(β)/(5η))，A≤X^(1/4−η/2)/P，w≥1，1≤y≤X^(η/4)。常数见 (9)，五组代入表均向外取整。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-GRH-03；746e4ff051208df29c8ecaf2069cc1875ced14c8 的 EXCESS §3、P228 §1 初等素数乘积，P209 及 D-CRIT §§2–5、10 仅用于接口。无外部定理。
Proof location (section numbers of this report): MOMENTS §§1–2.4。
Most fragile step: 计数约数 d 整除 M/a，模数 ad 的全部重数必须保留。平方因子来自两部分，不要求互素。
Numerical checks done (what, code location, result): python3 -I -B -S code/moments.py 五行有理核验、30000 个奇数、11526 个真实标签，全部通过。
What this does NOT show: 异常大 τ 的实际二阶矩上界不能反向用作原价 T。
Inputs still missing for the target: 正常部分的二阶计价、更大的 A 和桥段。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把 (10)–(11) 与双指标、真实 μ 和 Euler 小 top 合并。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-06
Lane / sub-task / target: A / 显式长轴起点及跨窗项 / N-COND
Headline (one sentence): 在第 524288 窗起分别控制长轴和至 (19) 余集的短轴。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): (06) MOMENTS §3 (13)。任意有限惰性面板、任意固定 parity 和每颗的固定 targets，在同一原始 schedule C 历史上，合并所有 X=2^j<p≤2X、j≥524288、A≤X^(1/8) exp(−0.39√log X) 的标签，∑κ_q E α_q² 的平方根至多 2·10^−6。 (07) SHORT §1 的 (19)–(20)。任意固定 parity、targets 及有限惰性面板的同一原始历史中，合并 j≥524288、X^0.115<A≤Z 且不满足 (19) 的标签，实际二阶矩的加权平方根至多 3·10^−7。两行参数逐项见 SHORT §1。加 P-GRH-06，所有 A≤Z_* 的合并范数至多 2.3·10^−6。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-GRH-03、P-GRH-05；746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P209 (W1)–(W4)、P212 (W7)、D-CRIT §§2–5、10。无外部输入。 另用基线 P20 (T1)、P216 §1、P217。
Proof location (section numbers of this report): (06) MOMENTS §§1、3.1–3.4，(16)–(18)。 (07) SHORT §§1.1–1.3。
Most fragile step: (06) 对所有窗的例外及小 top 合并再用真实二阶矩的线性界，不能逐项操作 (9)。 (07) P216 的实参数范围，允许 [a,b] 整除 M 而 ab 不整除 M。非零交点界只在完整环面调用。
Numerical checks done (what, code location, result): (06) python3 -I -B -S code/long.py 核有理常数、11518 个标签、83530 个有序项、2484 次光滑因子选择，全通过。 (07) python3 -I -B -S code/short.py 核两组常数、20989 个真实半指数因子对和 4727 组形式面板，全部通过。
What this does NOT show: (06) 不是原 (W6) 在同一起点的 Y 上界，也未将 p 起点降至可筛范围。 (07) 未处理 (19) 的全部非零目标，未证明任意更大半指数可接受。
Inputs still missing for the target: (06) 其它短轴、桥段与总余量。 (07) 极短阶、临界投影、计算终点至 2^524288 的桥段。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 尝试将固定短阶的整除上界与真实低位投影合并。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-08
Lane / sub-task / target: A / 分裂计数的双侧误差和同时选择 / N-COND
Headline (one sentence): 能在任意足够远的窗选取小因子满阶且余因子两两互素的真实惰性素数。
Claim type: CONDITIONAL
Polarity: NEUTRAL
Exact statement(s): RESOLUTION §§1–2，(23) 的 X≥exp(1000) 一致双侧估计，(3) 两误差乘子各有 0.01 余量。X=2^j，V=log X≥10^18，L=log V，Y=exp(V/(100L))，T=floor(V/(10000L))，给定至多 Y^0.1 个 D=3^i 5^k 7、T≤i,k≤2T 的带重位置，可取 (24) 的互异真实素数。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-GRH-03 及其全部数域依据；746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P228 §1 初等乘积上界。无外部输入。
Proof location (section numbers of this report): RESOLUTION §§1.1、2、5。
Most fragile step: 平滑下界须扣掉所有高素数幂和坏素数。截断筛用奇数层，Dd 的幂次不能降。
Numerical checks done (what, code location, result): python3 -I -B -S code/resolution.py 核常数、5750 组截断、1024 个局部主项，PASS。
What this does NOT show: D 是真实两阶的共同因子，不是其 lcm。
Inputs still missing for the target: 两阶自身异常缩小的原生频率。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用这批真实素数测量 (3) 与逐阶高度合用的分辨率。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-09
Lane / sub-task / target: A / 联合整除计数的分辨率 / N-COND
Headline (one sentence): 即使保留 (3)、逐阶高度与每个联合整除条件一颗的误差，换底类中实际 (12) 的平方费用仍能超过 0.10。
Claim type: CONDITIONAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): RESOLUTION §§3–4。X=2^j、log X≥10^18 时，允许在该窗口逐素数逐轴把局部底数换为原底数的幂。能满足 §3 的全部四项，包括 (25) 与对任何旧集历史的 (26)。对原生素数模型无反例断言。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-GRH-08，746e4ff051208df29c8ecaf2069cc1875ced14c8 中 D-CRIT §§2–5、10。P09 只作比较。
Proof location (section numbers of this report): RESOLUTION §§3.1–5。
Most fragile step: 同一个低位状态要能使用全部 6 个模 7 斜率。即使有旧集也须按每步核的密度下界付两次。
Numerical checks done (what, code location, result): python3 -I -B -S code/resolution.py，96 颗小规模真实素数做换底，25200 个实际局部解，全部单位低位均有 37 个命中。小例不验证高度。
What this does NOT show: 不证明 GRH 的逻辑不蕴涵，不否定真实 (12)、T 或 (N)，不宣称给出 covering。
Inputs still missing for the target: 利用原生两阶关系超越所列逐项计数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 停止只靠逐模数人数和两条单轴高度的极短阶路线，改查原生同步算术条件。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-10
Lane / sub-task / target: A / 临界带的 top 与两轴的素因子 / N-COND
Headline (one sentence): (27) 外有显式价格，配合约数权还可消去 (33) 的整个区间。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): (10) BALANCE (27)–(29)。V=log X≥10^15、X^0.115<A≤X^(9/40)/P，删去 (27) 之外的全部标签，在任意固定 targets、同一原历史下合计范数 <10^−14。余集在 A≤X^0.205 时 l1/l2<Q^201。 (11) BALANCE (33)。令 V=log X，L=log V≥100000，γ=2·8^(1/4)−3/4，Δ=V^(1/γ)/(e^160 L^6)，所有这样的窗中 X^0.115<A≤X^0.2 exp(Δ) 合并范数 <2·10^−14，对每个有限面板、所有 parity 和固定 targets、同一全体历史成立。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-GRH-03、05、07。746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P20、P216、P226–227。 另用基线 P228–229。
Proof location (section numbers of this report): (10) BALANCE.md §§1.1–1.4。 (11) BALANCE.md §§2.1–2.5。
Most fragile step: (10) q|AB 时 e 不能取走 q，q∤AB 时 v/n≤1/q，误差中分解数要计两种 b。 (11) 补集法 (37) 仅用于 Q 以上的素因子，B 的六颗大因子逐重剔除。两个不同的权用精确 3/4、1/4 合并。
Numerical checks done (what, code location, result): (10) code/balance.py，仿射边界、22,210 个真实 d 与 1,008 个形式行，六分支全覆盖。 (11) code/interpolate.py，常数、37945 个约数项、10868 个真实权重和 4500 次卷积 PASS。
What this does NOT show: (10) 没有从 (27) 排除 A>X^0.205，也没有得到 T 的原价上界。 (11) 不能把额外的 log 增量换成固定正幂，未证 T。
Inputs still missing for the target: (10) (27) 本身，超出 Z 的大指标及桥段。 (11) (27) 剩下的非零区间及更大指标、桥段。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 为很大的半指数比较共同分裂模数、短阶和 q 三种信息。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-13
Lane / sub-task / target: A / 大 top 的跨窗 Schur 估计 / N-COND
Headline (one sentence): 在真实素数上消去一个对数，得到适用于全部窗合并的逐颗并集二阶费用上界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): PRICE (42)–(48)，Y≥e^24，任一 M≥Y 的有限惰性素数子面板，第一矩和二阶矩按各自价格在同一标签处分配，κ 保持原值。整组只付第一矩亦可。ROWENERGY (859)–(866) 可按共同阶截顶；(G2) 保留至多 d 个坐标的边际，未计部分可用 2^(-d-1) 倍行和控制。 SHARPROW (3600) 将 (44) 的 6 降为至多 1.223。$L_a\ge176$ 时 (3601) 用 .972764，$Y\ge e^{176}$ 时 (42)、(47)–(48) 同位的 25/4 可换成 .973。 DIAGBIAS (3613) 逐颗固定真素数位置，取两轴均匀加法阶，远段净价均值小于 $2^{-39}$。
Hypotheses / conditions (verbatim): 真实底数 9 和 25，原递增 schedule C，统一 parity、各素数的 targets 固定。同一历史允许面板其它素数任意。无 GRH 输入。ROWENERGY 的并集取 D>300001；(862) 按 §1.2 取下限；(865) 对任一有限支撑实列，d≥0 为整数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P20、P135、P209、P218，R01 §4。 (3600)–(3602) 沿用 PRICE §1.1 和基线 P135 (A11) 的平方权，无外部有效估计。
Proof location (section numbers of this report): PRICE.md §§1.1–1.5；ROWENERGY.md §§1–2。后者用基线 P33、71 及 P-GRH-33、42、65。 SHARPROW §§1–6。 DIAGBIAS §§2、4。
Most fragile step: 条件配对转 Haar 后才使用独立性，(45) 中 n 下端的点质量和 (47) 中 J(d) 消去。 (3606) 的单调性用于原 K，(3607) 精确留下小约数；筛支撑外的小素数还须付费。
Numerical checks done (what, code location, result): code/price.py 的 55798 个筛命中、10000 个系数、14828 个大 M 行、37634 个投影及 36900 个分配比较通过。gaptest.py 以 37752 个上尾比较、6783 个有序项、26100 个差价比较自检。 code/sharprow.py 与 sharprowaudit.py 核全体 8193 行筛参数和 8064 格积分，另查 4250 个卷积和 323000 组计数。 code/diagbias.py 穷举 1823470 个指数对、3072 个门限和 1622 个权。
What this does NOT show: 不证明所有素数相加会收敛，不允许把各个 Z_i 替换进 T。 均匀参照不保证 9、25 的实际平均。
Inputs still missing for the target: 对保留标签总量的原生算术控制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 结合两轴分裂模数和整除高度，对大 p 列出可删除的明确范围。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-14
Lane / sub-task / target: A / 很大半指数与共同分裂 / N-COND
Headline (one sentence): 原历史中采用全部两轴分裂和短阶高度，零目标允许共同半指数至趋于 1/4 的指数，无须限制另一半指数的上端。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): PRICE (49)–(56)。在 log log X≥10 的所有二进窗，满足 (50) 的标签合并范数 <10^−13。尤其零目标 A≥X^0.026 且 C≤X^0.21 全覆盖，非零目标 X^0.115≤A≤X^0.31 且 B≤X^0.38 全覆盖。每个有限面板、固定 parity 与 targets，同一全体历史。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-GRH-03、06 (15)、13，746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P228、P236 (R2)、P246 的启发。
Proof location (section numbers of this report): PRICE.md §§2.1–2.6。
Most fragile step: m 取 lcm，不能要求 uv|M。跳过因子区间时必须证明跳跃素因子不能藏在 C 里。
Numerical checks done (what, code location, result): code/large.py，参数及 14214 个真实标签上的 25903 对分裂参数复核通过。
What this does NOT show: 大 C、小 q，尤其共同阶远小于素数时仍可能没有足够的分裂模数。未证 T。
Inputs still missing for the target: (27)、(50) 以外未付的标签，有限桥段及交叉。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用共同阶 Euler 乘积和显式素数筛缩短小指数桥段。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-15
Lane / sub-task / target: A / 桥段小指标的共同阶容量 / N-COND
Headline (one sentence): 逐共同阶的 exp(1.95 sqrt(log D)−96) 总量足以在全窗原价上支付小于 10^−20。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): JOIN (57)–(59)。原 C schedule、1/H、每个奇 D>1 上 ∑ D/H≤exp((39/20)√log D−96)。在 log X≥e^10 的所有二进窗同时取 A≤e^80(1+log X)^9 时满足该条件。
Hypotheses / conditions (verbatim): 原生算术标签，使用 P209 (W1) 按共同阶合并，不对余下标签强加重数上限。无 GRH 输入。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-GRH-05 的初等求和，746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P33 (G2)、(G5)，P209、P228。
Proof location (section numbers of this report): JOIN.md §§1、3。
Most fragile step: 各个 D 的共同阶权必须包括跨窗的全部 A/C，不能逐窗给同一个 D 另付一份。
Numerical checks done (what, code location, result): code/join.py，404 个局部截断、40669 个真实共同阶及两段尾和比较通过。
What this does NOT show: 不给其余每阶重数上界，不证明 T。
Inputs still missing for the target: 未被其他结果控制的大指标与早期窗。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 与短阶模数和大 q 的实际二阶矩拼接。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-16
Lane / sub-task / target: A / 原 (12) 的完整长轴 / N-COND
Headline (one sentence): 原历史长轴已从 j=31778 起连续覆盖至 A≤X^0.1187，允许指数随窗趋于 1/6。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): JOIN (60)，j≥31778、A≤X^a_*(V) 的全并在任何原历史下范数 <10^−9，a_*=( (1−s)(1/2−1/V)−(2+s)ε )/3，s, ε 取 PRICE (49)。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-GRH-03、05、13–15，746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P209 (W4)。
Proof location (section numbers of this report): JOIN.md §§2–3。
Most fragile step: q 补偿分裂模数的末次跳跃。小 q 的整面计数须有 uvmd≤√X/P²，而不仅是 m≤√X。
Numerical checks done (what, code location, result): code/join.py，最小窗号、41063 次 v 选择及 40717 个 (61) 标签通过。
What this does NOT show: 不是原 (9) 的全体长轴上界。仍有桥段及其余短轴，不能推出 GRH⇒(N)。
Inputs still missing for the target: j<31778 及大指标未控部分的原生算术控制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 缩小早期窗中需原生计数的集合。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-17
Lane / sub-task / target: A / 早期桥段的短模数 / N-COND
Headline (one sentence): 互补约数的短模数权与九个早期窗的逐共同阶上界可在相同 schedule 下使用。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): EARLY (64)、表和 (67)，log X≥640，每个奇 n≤X，奇平方自由 d≤X^eta 上一套非负权同时支配所有 2^ω(n)，以 1/φ(d) 计价。 EARLY (68)–(69) 及表。对所有奇 D>1，低于 t_0 的权为零，其余 a_D≤K(log D/t_0)^u，则共同阶平方费用 ≤K²e^−R。实际历史的 U_0 取零目标 C≤Y_0 或非零目标 A≤Y_1、B≤X^0.3。
Hypotheses / conditions (verbatim): 不需 GRH，仅适用于 (64) 所列 14 个 η（或放大对应支撑）。 原 P-GRH-18 段适用下述条件。(68) 用原 schedule C 和非负权，(69) 用任意有限原生面板、任意固定 parity 和 targets、同一原历史。不需 GRH。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-GRH-05、13、15 的初等和式，746e4ff051208df29c8ecaf2069cc1875ced14c8 的 EXCESS §3 阶乘估计。 基线 P33 (G5) 及前段。
Proof location (section numbers of this report): EARLY.md §§1.1–1.3。 EARLY.md §§2–2.3。
Most fragile step: 每个 k 都要事先加入权，配对只保证一个较小约数，不能直接假定大量约数落在短区间中。 (73) 中须取 log D 无上界的完整上确界 G_u，不能总取 t=t_0。
Numerical checks done (what, code location, result): code/complement.py，4900 次停点和 4339 组配对、方差核验，(65)–(67) 的有理数上界全部通过。 code/grid.py，九组比率均 <0.819，(69) 的小规模共同阶计数和倒数和上界均通过。
What this does NOT show: 不约束分裂模数高于误差分辨能力时的真实标签数。 不是从 j=960 起全体长轴的价格，未处理 U_0 外指标。
Inputs still missing for the target: 指标分裂的误差余量与更早的桥段。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用 (64) 及六阶矩补小指标以外的长轴部分。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-19
Lane / sub-task / target: A / 原 (12) 跨早期窗的长轴及部分短轴 / N-COND
Headline (one sentence): 整条 A≤X^0.115 从第 960 窗起有显式价格，第 1280 窗起连同两类短轴合计范数小于 0.0054。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): EARLY (74) 表全部九组。任意有限面板及原历史、固定 parity 和 targets，j≥J 的零目标 C≤X^β、非零目标 A≤X^α 或 (A≤X^0.27 且 B≤X^0.41) 之并，范数严格小于表末列。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-GRH-03、13、14、17–18，746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P33、EXCESS §3。
Proof location (section numbers of this report): EARLY.md §§3–3.6。
Most fragile step: (80) 与 (81) 的两种选法必须取同一标签的因子，后者以 ℓ>A 保证 q≥ℓ。跨窗使用 (42) 时 Y 固定为 exp(V_0−1)。
Numerical checks done (what, code location, result): code/early.py，有理 Euler 上界和九行 (84) 通过，77822 颗真实标签含直接、贪心和过大的三类因子选择通过。
What this does NOT show: 不计 j<960 的一般标签，也未控制很大共同半指数及其余非零目标。不能代回 T 的原价。
Inputs still missing for the target: 更早桥段与短轴残余的原生算术控制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 针对早期窗研究按共同阶、斜率和 inflation 选择的可核算术命题。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-20
Lane / sub-task / target: A / 原 (12) 的低位模数与分裂行和 / N-COND
Headline (one sentence): (85) 约束余集，(90) 则在明列的远窗支付超过 2/9 的一个区间。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): (20) RATIO (85)–(89)。log X≥10^15，X^0.115<A≤X^(9/40)/P，只保留 BALANCE (27) 兼 (85)。删去集合所有窗同一原历史合计范数 <2·10^−14，任意有限面板、固定 parity 及所有 targets。 (21) RATIO (90)，V=log X，log V≥200，Δ=V^ρ/(e^50(log V)^2)，ρ=3/(2·4^(1/3)+7/3)。每窗 X^0.115<A≤X^(2/9)exp(Δ) 的并在所有原历史下范数小于 3·10^−14。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-GRH-03、05、10，746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P226 (C4)、P337 (I7)–(I8)。 另用 P-GRH-11、17、19，基线 P20 (T1)、P228。
Proof location (section numbers of this report): (20) RATIO.md §§1–5。 (21) RATIO.md §§6.1–6.4。
Most fragile step: (20) (87) 须保留格内自项，(88) 中 q 已固定，可用在 b 或 n/v 至少一边，(89) 必须对混合乘积成立。 (21) (93) 的短约数只给 N_0 在 R 以上的部分；Euler 积要除去 J_odd(R)，每个有效 z_k 都必须超过 R。高度侧不能对所有 A 重计 f。
Numerical checks done (what, code location, result): (20) code/ratiorows.py，9042 个投影、5120 个合成行和 589824 个混合因子通过。 (21) code/four.py，534 个粗数支撑、10868 颗实际标签的幂次分配、4500 个卷积和常数均通过。
What this does NOT show: (20) 尚未支付 (85)，未覆盖 A>X^0.225/P。不能以此按 T 原价结账。 (21) ρ 是增量对数的指数，未覆盖 2/9 以上任何固定正幂，也不涉及零目标的大 C 难题。
Inputs still missing for the target: (20) 更大半指数、共同半指数以及早期窗。 (21) 其它短轴和桥段。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对 (85) 的剩余高 d 行区分其两轴共享的因子。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-22
Lane / sub-task / target: A / 原 (12) 的格内异点对 / N-COND
Headline (one sentence): 把固定长比转成同一目标的陪集对，按交群大小限制重复度，得到 (95)–(97)。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): TWO_RATIOS §1 对素域上非零目标、d|r 的投影证明 (95)。在 X<p≤2X、C<Q、B<Q√(AX) 与 Q≥1 下，A R_p(d)/d≤100 Q²(1+W)，W 如 (97)。
Hypotheses / conditions (verbatim): 固定非零目标，两轴为固定 parity 下完整的乘法陪集，给定两轴模 d 余数后仍按 Haar 计未读位置。无 GRH 输入。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-GRH-20 §2 的代数部分，746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P225 (C1)、P226、P337 (I8)。
Proof location (section numbers of this report): TWO_RATIOS.md §§1–1.3。
Most fragile step: 固定 λ 后两项能恢复 w 及 w'，不同 λ 对应的陪集对可能重复，必须分层计。短轴读完不消去自项。
Numerical checks done (what, code location, result): code/longratio.py，3351 个实际投影，28 个合成陪集族，88 个重复层全部通过。
What this does NOT show: 不适用于零目标，不是整面第一矩的同等节省。
Inputs still missing for the target: 在 (C4) 的实际行内与分裂误差匹配。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用 (97) 同时限制 q、d 和 A，在 3/13 的左侧排除全部未付行。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-23
Lane / sub-task / target: A / 原 (12) 在 3/13 左侧 / N-COND
Headline (one sentence): 短比与长比给出互补的 d 行限制，把原历史下的临界非零目标压到六颗加十六颗大素因子。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): TWO_RATIOS §2，V≥10^15，X^.115<A≤X^.231/P，除 (98) 外的全部标签在任意有限面板、同一完整历史下合计范数 <10^−17。特别是 A≤X^(3/13)/Q³ 无残余，Q=exp(2·10^10)P^10000。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-GRH-03、05、07、10、20 §3、22，746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P20 (T1)、P226 (C4)。
Proof location (section numbers of this report): TWO_RATIOS.md §§2–2.5，RATIO.md §3。
Most fragile step: dW 太大时由短比推出 h_* 很大，接着才能由长比压低 W。在补乘因子时 q 已给定这一点仍不可丢。
Numerical checks done (what, code location, result): code/sixteen.py，固定参数和仿射端点全通过，26 组 1196 项极值和 5120 个缩尺投影行过检。
What this does NOT show: (98) 本身的费用未知，未解大 C 和早期桥段。
Inputs still missing for the target: (98) 及其上方的短轴、早期桥段算术输入。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 查明 (98) 下的危险行，并核能否从 d 已含的素因子上获得额外节省。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-24
Lane / sub-task / target: A / 原 (12) 向 1/4 右侧推进 / N-COND
Headline (one sentence): 对大的三平移类补第五对，配合分裂和高度权，在 log log X≥180 处理非零目标到 X^.251279，极限指数 205/814。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): PAIRS (101)、(720)–(723) 可在 PRICE (42)、(50) 取代 Z_i，沿用 (51) 整笔范数 <10^−13。特别覆盖 (102) 非零目标 X^.22≤A≤X^.251 及 (103) 零目标 A≥X^.115、C≤X^.2494，并有 (724) 的非零目标 a≤205/814−2s/15−ε 或 B≤X^β 两区（均另需 a≥.22），以上均取 log log X≥180。再加 P-GRH-19、23 的费用，得到该起点后的完整 A≤X^.2494 范围。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-GRH-13–14，合并时 P-GRH-19、23。746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P298 (W1)、P299 (W2)、P301 (M1)。
Proof location (section numbers of this report): PAIRS.md §§1–2，PRICE.md §§1.3–2.4。
Most fragile step: 三平移第三项的类均值含空类，最后一项用真实参数总数，不能在同一低位格直接代八点计数。(721) 必须先固定三移位的点集，(722) 下界保留所有退化第五对。
Numerical checks done (what, code location, result): code/eight.py 全部端点、525 个原生完整周期、90 组三平移的 13260259 个类通过。code/branchpairs.py 核 (720) 的 2255387 个扩充、p=26251 的 14400 个补对和 (724) 的端点。
What this does NOT show: 没有得到 T 原价改进，没有消除大 C 零目标或早期窗。
Inputs still missing for the target: 大指数费用和更早的桥段。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 降低远端起点，量化能让 (101) 仍然有效的 inflation 成本。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-25
Lane / sub-task / target: A / 原 (12) 的非零目标 / N-COND
Headline (one sentence): 在共同低位的 Haar 积分中分离均值和协方差，可由三个逐共同阶的非负和控制整个非零目标价格。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): CENTER (104)–(106) 对所有有限非零目标子面板、原历史成立，包括自项、不等阶和任意窗口交叉。另有 SIGNENERGY (791)–(796)、(799)，全平方群得精确谱，(105) 的 T_D 通项可乘 2^(−1/4)。 CHORDS (6000)–(6009) 给所有非零目标的三解合计及同时标点。p>2^256 去除一次价<(13/16)2^-60 的部分后，在 L R²≤M^(2/3) 和 L R^5≤M^(13/8) 的每个分格分别至多一解和两解。
Hypotheses / conditions (verbatim): 惰性素数，固定 parity，每个目标固定且非零。集合外标签不作这项限制。原 schedule C，无 GRH 输入。 (6000)–(6009) 固定 parity 和每颗同一非零目标，H|h、G|g、R=lcm(H,G)、L=M²/(hg)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P140 (L3)、PINNED (R2)、D-CRIT (4)，P-GRH-13 §1.3，(104) 的可选整面值用 P-GRH-24 §1.1 的无条件部分。 SIGNENERGY (792) 的符号计数，D-CRIT (4)。
Proof location (section numbers of this report): CENTER.md §§1–1.2、SIGNENERGY.md §§1、2、4–5，单字符估计另用 SELECTOR §1.1 的独立 Jacobi 计算。 CHORDS §§1–3。
Most fragile step: 对非负的乘积先付 inflation，方可在 Haar 下中心化，单独的协方差可以为负。
Numerical checks done (what, code location, result): code/center.py 核 4733 个投影和 339 个同轮有序对，全部通过。signenergy.py 核 46072 个 fibre、62688 个等式层；signstrata.py 核 2628 个符号相关式。 chords.py 检验 (6006) 的 10 个小阶、(6007)–(6009) 常数及 751 组陪集。
What this does NOT show: 没有给零目标同样的方差衰减，不界定所有共同阶的三列总量。
Inputs still missing for the target: 三列的总费用、零目标及早期交叉。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对可界定的三列用离散 Euler 递推覆盖到新计算前缀。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-26
Lane / sub-task / target: A / 从新前缀接无穷和 / N-COND
Headline (one sentence): 同一套共同低位积分给出 (107) 的无筛界和 (111) 的筛后界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): CENTER (107) 的七行，每行独立给所有 M≥2^j、C≤c_*、k≤k_* 的非零目标一个严格范数上限。使用 (108) 的五列上界和全部大 top 尾项。 CENTER (111) 八行，各自在任意有限面板中同时取所有 M≥2^j，C≤c_*，M/(h,g)≤K 的非零目标标签。G_1(37)<0.001084230。
Hypotheses / conditions (verbatim): 原 schedule C、任意有限面板、固定 parity，所计部分目标非零，全部 targets 跨行固定。无 GRH 输入。 原 P-GRH-27 段适用下述条件。原 schedule C，固定 parity，所计部分非零目标，全体 targets 在所有行上固定，用全体历史。无 GRH 输入。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-GRH-25、17 (65)–(66)、18 §2.2，746e4ff051208df29c8ecaf2069cc1875ced14c8 的 EXCESS §3。 P-GRH-25、前段与基线 P140。
Proof location (section numbers of this report): CENTER.md §§2–2.4。 CENTER.md §§3–3.2。
Most fragile step: top 的两个幂必须为正，且不在 d 的幂里。均值项先去掉分母 I(d) 再用 Cauchy。截断上方所有素数的费用另计。 只在未来乘数与被移去的素数均互素时合并该素数的坐标，保留 c 自带的 gcd。最后按 t_0 的对应最大值延伸 Euler 积。
Numerical checks done (what, code location, result): bash code/center_tables.sh，1857858 和 148932 个奇素数的收据逐字节相同。另核 90 格和 29524 个有序对，有理数尾界通过。 code/sift_mean.sh，五列 61 个截点的两轮相同，74976 次合并及 11515 个直接枚举 D 通过，八个不等式有理核对通过。
What this does NOT show: 没有支付同一范围的零目标，也没有把范数直接当作 W5 原价。 未计零目标。偏差项仍用放掉素性的 P-GRH-26 表。
Inputs still missing for the target: 高重数、短阶及零目标。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 保留零线的方向因子，并单独估计一端零、一端非零的交叉项。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-28
Lane / sub-task / target: A / 零目标与非零目标的同轮交叉 / N-COND
Headline (one sentence): 由 (113)–(115) 的共同余类配对可同时支付 (116) 表中的零目标与非零目标。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): ANGLES (113)–(115)，在共同阶模 d=(r_p,r_t) 上用零端方向的生成元 (a,b)，非零端的乘法像重数为 k(d,bh,ag)/d。用方差界得到 D/t+k(d,bh,ag)√t/D。 ANGLES (116) 的八行及前三行的 R₉ 变式。一般填法按 (117)，仅 R_m 计不同低位和方向相合的额外价格。 RINGPAIR (2373)–(2385) 对两不同素数的非零目标异对给乘法子群平移交界，(2387) 对两边各有 h=g=D 的行，在均值以外有 1/111 次幂节省。 RINGPAIR §§6–7 可将单群幂次升到 1/28，(2397) 统一升到 1/57，同一低位方向还可用 (2398)。 PAIRORBIT (2400)–(2409) 在 D,D′>300001、e|(D,D′) 的同一目标自配对和任意目标异对给 W≤√(kk′) e^.751 c^.249，kk′>1 时 .249 可换 .25 并把 .751 换 .75。方向交数 c，非负平方和 (2408)，(2409) 系数随取约数不减。
Hypotheses / conditions (verbatim): 原 schedule C 的有限惰性面板，任一固定 parity，targets 对全部行固定，同轮 p 的目标为零、t 的目标非零。Haar 公式在历史中只乘 inflation 后作上界。无 GRH 输入。 原 P-GRH-29 段适用下述条件。原 schedule C，任一固定 parity，targets 对所有行固定，用全体历史。M≥2^j 且 C≤c_*，非零目标另限 C k≤K。或依 §2.1 用具有相同 D 的真实标签填位置，满足 (117) 全部四个条件。无 GRH 输入。 RINGPAIR §§1–2 单独取 p≠t 两素数、单位 a,b、单位群任意两子群。§3 用不同惰性素数，两个目标都非零，e|gcd(D,D′)，(2387) 还要求每端 h=g。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT (4),(9)，P26 (L1)–(L2)，可选第三界 P399 (C10)，同类配对 P-GRH-25。 P-GRH-25–27、前段与基线 D-CRIT (4),(9) 和 P26。 FREQMATCH §2 的 Haar 相容条件、SELECTOR (312) 的单字符估计、LINECHOICE (2239) 均值系数。 本卡旧式、P-GRH-93、UNIFORM (165)、BARE (1611) 的无 GRH 均值证明。
Proof location (section numbers of this report): ANGLES.md §§1–1.1。 ANGLES.md §§2–2.3。 RINGPAIR §§1–3。 RINGPAIR §§6–8。 PAIRORBIT §§1–5。
Most fragile step: 条件于共同低位时两端其余坐标独立，零端的条件把整环面限制为一个陪集，核的交数须按 px−qy 型线性式在原核上的像计算。 同低位时第二个 top 幂直接求完整和，异低位的方向余项不能据均值丢掉。混合项合计另需 (117) 中的 D/p。 两个投影各有核，(2380) 必须处理整个环的情况。 (2395) 保证少用两个和项，B 必须对选中四个乘子共同适用。 (2403) 排除非单位差，(2409) 另验一次幂升平方。
Numerical checks done (what, code location, result): code/angles.py，56 颗惰性素数、172 个相交数、36 个非平凡模数下的异素数核、12781 组混合命中数通过。 bash code/hybrid.sh，10473366150 个位置，61 行各五列逐字相同。八档有理核对通过，额外四个方向的合计上界 0.002717282。 code/ringpair.py，1954 图、44 个相容条件表、42528 对非零目标。 code/ringthree.py、ringwitness.py 核 73454 条三步路和 179 个相容层。四颗大素数逐素因子验阶。 code/pairorbit.py 的 28 组，14359 个有解目标，3891120 次比值与单位右端，以及 4096 内各素数局部系数。
What this does NOT show: 两端均为零时的方向相合仍可很大。 R₁ 或 R₉ 本身的价格及与余集的交叉仍然缺失。
Inputs still missing for the target: 有效的原生方向集中度或更强的重数控制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把 (108) 的 P₀ 延展过 80 bit，保留大 top 中低位乘积的大小限制。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-30
Lane / sub-task / target: A / 大 top 的两种 dyadic 权 / N-COND
Headline (one sentence): 在有理域 RH 下由 (121) 得到 (123)–(125) 对全部 801 个截点的上界。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): DYADIC (121)，x≥2^16 时 |ψ(x)−x|≤0.45x^(3/4)，R=2^k、k≥16 时两个上界依次为 (1+1.62 R^(−1/4))/k 及 (0.722+1.53 R^(−1/4))/(kR)。 DYADIC (123)–(125) 全部 801 个截点，含任意大的 top 及其全部高次幂。T(120)<0.009979，T(400)<1.889·10^−9，T(800)<1.157·10^−17。这里 T(l) 是表函数。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 本卡仅用 (1,1,1) 第一族。 原 P-GRH-31 段适用下述条件。只在 (121) 用 (1,1,1) 第一族。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-GRH-03 的 (6) 及反演证明，基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P205 §1.3。 P-GRH-26、前段及基线 P33 (G2)。
Proof location (section numbers of this report): DYADIC.md §§1–1.3。 DYADIC.md §§2–2.4。
Most fragile step: 从 1 开始的连续左肩令常数项消失，Gamma 的首项恰好抵消 W(0)，两个端点的 ψ 误差均须计。 先放大整个区间的正系数低位积，再计两个正 top 幂，位移和分母的方向相反。指数截断后必须付清所有余项。
Numerical checks done (what, code location, result): code/rational_primes.py，零点和上界 0.046314，平滑总系数 0.441900，295947 个素数，289715 个跳点及端点，六个区间通过。 bash code/dyadic.sh，22999 奇素数、222 大段、801 行价格及无穷尾。独立 Python 重算 6541 奇素数和 16 段，全部通过。
What this does NOT show: 无法据此给每个共同阶上的真实素数重数估计。 还没有把实际每个共同阶的多重标签视作至多一个标签。
Inputs still missing for the target: 各阶权的高值和较低共同阶上的桥段。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用平方阈值和 log 凹的增长曲线付同一共同阶的多份费用。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-32
Lane / sub-task / target: A / 按共同阶扣除的质量 / N-COND
Headline (one sentence): 共同阶质量可在 240 bit 后按 (126) 增长，这一份原判据的全程范数小于 0.00764。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): CAPACITY (126)–(127) 十二档。对任意非负质量满足每个共同阶的上限，含全部跨窗项。可给真实标签分配份额，仅余超出曲线的量。另见 ORDCAP (846)–(853)，以增长 (851) 的 J=92 为例，余下完整算术范数 ≤.00603332 即得 T，另一份 (12) 的 10 类余量可取 .02654848。 TWOSIDES (1223)–(1230) 的可解零目标，J=288,320 的 m₀=40 全表按非降 y_b 加总。y_b=8 时两个范数分别低于 .080592022、.031188832。 LINEPAIR (1304)、(1310)，同一共同阶的两候选筛及小指标整段上界。 SCHURROW (1333)–(1341) 在原 (12) 将 $39\le j<256,\ q>2^{60},\ C<2^{\lfloor j/12\rfloor}$ 的可解零型和 $AB\le\sqrt M/20$ 或 (1341) 的非零型合付范数至多 .00027389，同一历史含跨窗对。其余截点见 §6。 FLATROW (1344)–(1351) 将 (1342) 的中间 top 段改用 z、t、u 的上界，计 (1350) 的可选扩大。 FLATROW §6，b=48 时 (1351) ≤.025304270327。 对 (1313) 取 (1375)–(1381) 的 17 位试除，28 位平方自由支撑及 (1380)，替换 (1303) 保留 (1304)。 (1415)–(1417) 在 $J=236,\ b=48$ 时的 (1405) 可用 $5\cdot 2^{40}$ 后 $.02693476$ 的有限门槛。 同一充分条件可用 AUTOROW §5 (1431) 的 J=226,236 和表内门槛，J=226 在 3·2^40 以后有限端可用 .00216947。 (1438) 沿用 (1431) 的 J=226,236 与同一前缀。THIRDS §§6–7 修正行号后，3·2^41 之后 J=236 最小门槛 .03127745，J=226 本表未得正门槛。 (1448)–(1451) 同时改 (1307) 的两端权和 (1305) 以前小于 2^18 的共同列。已付 (1446) 时可在 k>8b₀ 换用 (1447)。 AUTOROW §6、THIRDS §8 用 e=384,v=9，J=236 的 (1438) 在 3072 块之后有最小门槛 .03452088。 (1466) 仍用 (1438) 和 (1406)，3072 块以后 J=226 最小门槛 .00154804，J=236 可取 .03665515。 (1500) 单支重算 J=226、236 的最小门槛可取 .00155945、.03666512，其余两类仍用 (1466)。 (1572)–(1575) 允许按附加列的分数与联合分数换用两个一次均值的积。 OWNHAT §6 表含 (1406) 扣额，(1438) 取 3072 块，J=226、236、246、256 的最小额 .01052692、.04310206、.06655877、.08355845。 (1655)–(1656) 可逐二进窗决定是否付 (1446)，只在正权支撑全覆盖时取 (1447)。扣 (1407) 后 1024 块 J=256 四列最小 .09440671，可在 (1612) 用 .094377009105。 OWNHAT §7.3 的 3584 块四个起点最小门槛 .00857792、.04102731、.06431579、.08124244。 OWNHAT §7.4 用第 4096 块的前 11 片和 (1446)，J=256 余下四列可取 .09369308、.10319968、.07901155、.08666366。 (2555) 的两种基本目标在 (1350) 第一行可把约数因子换为 (2562)。 (2569) 在 $10000(AB)^2\le M$ 和可解零型上给第二端使用 (2565) 的折扣。 (2569a) 在 (2555) 的 10691 组内将 (2554) 那一项降到 .010386871748，非零限 10000(AB)²≤M。 (2613) 可替换 (2562)、(2569) 的短约数和。 PINROW (2569b) 可改用上界 .010352230221。 TOPCUT (2613a) 在 (2569b) 同一范围得 .008146564760。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 只在 (121) 用 (1,1,1) 第一族。若应用到真实比例和，用原 schedule C、同一历史、任一固定 parity 和 targets。 (1224) 本身只用第一族 (1,1,1) 的 RH。 (1333) 要求原 schedule C、每颗事先固定目标。除 (1209) 的第一族 (1,1,1)，仅用 (1144) 的 $(Cw,C,C)$ 两族，其中 $w\mid r,\ w\le2^u$。 (1380) 用第一族 (1,1,1),(f,1,1)，f | m_s[d,e]，筛素数至 2^17，d,e≤2^28。 在原假设下另取 (1417) 对四个 parity 的同一份额和 (1406) 中 $G_0=1000$、$j\ge236$ 逐窗的 $R^\sharp_j$。 (1431) 取 (1415)–(1417) 的 e=288、v=9、b=48，按 J 逐行用 (1406) 的 G₀=1000。 同 (1431)，另用 (1432)–(1437) 逐项规定的 (Cw,C,C) 两域和 (1,1,1)、([60,Cw],C,C) 第一域的上述 GRH。 $b=48,g=8$, AUTOROW 的 J，$18\le b_0\le48$。GRH 新用 (1446) 所列域及第一族 $(1,1,1),(f,1,1)$，$f\mid m_s[e,e']$，$f\le255255\cdot 2^{56}$，奇导子素因子至多 $2^{17}$。 OWNHAT §§1–2 的固定格与原 (1313) 或已付款 (1447) 的范围。 QPIN 仍用同一 GRH，两族 $(Cw,C,C),(Cqw,C,C)$ 和第一族 $(1,1,1)$，真约数及长度如其 §1。 PINROW §1 和 QPIN 同一零点清单。 (2613) 范围同 QPIN 及 PINROW 的基本型，无新增用域。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-GRH-13、18、31，基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P33 (G2),(G5)。 TWOSIDES 再用 P-GRH-03 的 (1218) 和 P-GRH-34 的 (1210)。 P-GRH-03 (1293)、(1299)，P135。 P-GRH-03、13、33、34 和 (173),(234),(860)。 (1415)–(1417) 引 P-GRH-91、126 的 (1395)–(1414) 和 (1310)、(1374)–(1387)。 (1438) 另用 P-GRH-91 的 (1419)–(1437)。 P-GRH-33、91 的 (1440)、(1446)–(1447)，本卡 (1307)、(1377)、(1380)、(1415)。
Proof location (section numbers of this report): CAPACITY.md §§1–1.3；续 ORDCAP.md §§1–6，依赖 BRIDGE (284a)、FRONT (550a)、CAPRANGE (646),(648)、PAIREDSIFT (370)，后两者在 (121) 用第一族 (1,1,1)，(12) 的删除另用 ORDCAP §1 原列各域。 TWOSIDES.md §§1–4。 LINEPAIR.md §§1–4。 SCHURROW.md §§1–6。 FLATROW.md §§1–5，依赖同 SCHURROW。 PAIRGUARD.md §§1–4。 AUTOROW.md §§1–4。 AUTOROW §5。 THIRDS.md §6。 THIRDS.md §7，另用 P-GRH-127 的 FRONT §6.9。 WEIGHTEDSIEVE.md §§1–5。 AUTOROW §6、THIRDS §8。 WEIGHTEDSIEVE §6。 WEIGHTEDSIEVE §7。 OWNHAT §§1–4。 OWNHAT §5 复用长度列的代数式 (1577)。 OWNHAT.md §6。 OWNHAT §7。 QPIN.md §§1–3。 PINROW.md §§1–4。 QPIN §§1–3 和 PINROW §§1–5。 TOPCUT §§1–4。 PINROW §5.1。 TOPCUT §5。
Most fragile step: 使用 (68) 末行的逐对证明时只有共同阶几何平均的下界，尾项需对乘积取 tilting，不能假设各端都过 1377。 先对 top 用 (1210) 的非降检验，不把 (1230) 的格单独当上界。 带负号的 Selberg 主项在保留真实格质量时合起来，再以正上界替换。 z 只能在固定 a 的所有窗加总后选，(1349) 有额外下降项。 在同一三角分解的同一上端，整格筛前取小。 (1449) 固定两端小素数后才作 Cauchy，(1450) 先在相同的实际乘积上取上界。 (2558) 对任意删去的因子都成立，(2557) 只对增量外的基准项收费。 (2566) 将符号筛因子移至短约数展开，截点外没有小于等于 31 的例外素数。
Numerical checks done (what, code location, result): bash code/capacity.sh，2049 行，短表 801 行逐项相等。十二档比较均通过。ordverify、coupverify 三种方法各核 4823 个双尾和、15222 格、48 个价格，32 细分见 couple2_32.txt。 linecount.cpp、twocheck.py 核 292032 个计数、34572 个符号、93 个边际项、496 个外层累计和 231 个点积。twosides.py 两表。 linecheck.py 复核 2112 行与 704 格的关系、筛权及递推。 code/schurcheck.py、rowkernel.py、schurprice.py，24722 有序对、16641 截断尾和、2586 重叠检验与 95 行价格。 flatcheck 的局部行 30744、上限 92807、加权区间 4224、整数 1152 均通过。 flatbands.py 每个 z 有 13250 个 (j,a)。 guardcheck.py 的 13 级支撑、512 组余类、11067392 个前缀及 2130 项系数 PASS。 autovalid.py 核四表散列及 9537 格，autoaudit.py 独立核 144 个平方比较。 autolong.txt、longaudit.txt 核 288 个严格比较。 tap01.txt 的 240 格，tapfirst_check.txt 的 288 组严格比较。 tap01、tap27 共 960 行，tapcheck 重算 53197530 项，tapsum_check 核 336 个严格比较。 linemass.cpp、matchverify.cpp 独立得到相同 2112 行；slopecheck.py 核 1040、140041 个局部比较。 autoaudit 与 tapfull_check 核 576、672 项严格比较，tapcap.reference 已逐一复核物理区间。 code/matchaudit.py 复核 (1446) 及 1792 项严格比较。 match10_check.txt 核 448 个严格比较。 owncheck 的 16 个支撑子集、640 个块和 7953 格。 owntrial 的 28920 个位置及同一参数的 1446 个价格。 code/ownsum.py 核 80 份转移、3584 次严格比较，均 PASS。 code/bandplan.py、bandverify.py 独立复核 112 份选择，99 份改进，13 份相等，最小余量乘 10^16 下整为 402499。 bandverify 3584 11 验证 128 个见证。 bandverify_4096_11 复核 144 个见证含 32 行旧端点。 code/qpin.py 48 sample 的 56 行和 pincheck.py 的 90343 个矩下界、348627 个小集合均通过。 wheelspan.cpp、wheelcheck.py 核 9 个周期、18 个极值位、110 个级数和 256 个样本。 code/pinaudit.py 复核两表各 27 行和取整，前 9 行选 (2562)，其余选 (2569)。 code/topcheck.py 对 65792 个截点组合比对，code/topcut.py 取 51 行比较。 sievealt48、altprice、pinaudit_alt 三表通过。 topcut.py、sievepin.py、pinaudit.py 重建 27 个 a 的选列，根上整合计 8146564759516283263993 单位 10^-24。
What this does NOT show: 不能保证所有真实质量自动落入这条曲线。
Inputs still missing for the target: 较低共同阶和超出曲线的部分。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用单颗方差与多陪集界替换 D/H，计更多非零目标。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-33
Lane / sub-task / target: A / 桥段的单颗投影 / N-COND
Headline (one sentence): 当 AB≤√M/20 时，非零目标在同轮共同阶核中最多付 1/√C 份。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): PROJECT (128),(129)，包括所有共同低位 d|r 的二阶上界。AB≤√M/100 时 C W<0.515，q|n 时 <0.265。 (1440) 在 $100AB\le\sqrt M,\ M\ge400,\ 8C\le q,\ q\mid n$ 时逐个 $d\mid r$ 给 $C^2 W_p(d)\le.515^2$。
Hypotheses / conditions (verbatim): p≥11 惰性，任一固定 parity、非零目标在全部低位与行上固定。Haar 点先付原 schedule C 的 inflation 后用于真实历史。无 GRH 输入。 (1440) 限非零目标，$n=(h,g)$，$q=P^+(D)$，使用此行列明的四条件。不用 GRH。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-GRH-13、25，基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P225 (C2)、P226 投影公式。可选 P-GRH-24。
Proof location (section numbers of this report): PROJECT.md §§1–1.4。 MISSINGTOP.md §2。
Most fragile step: v/n 小时对未减中心的二阶界及真实方差取小，另支用 v/n 区间两端。不能把上界的平均值当作方差的中心。
Numerical checks done (what, code location, result): code/low_projection.py，三档有理比较，真实 33 颗共 7905 个投影全部通过，含 13 个凸性分支。 missingtest.py 直接重算 192 个投影。
What this does NOT show: 对零端只有一份的界。大的非零目标指标也不保证可付 1/√C。
Inputs still missing for the target: 中等 C 在桥段的总量及其它未付余集。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 将 C 的第一矩按两类目标分开，提前 (74) 的起点。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-34
Lane / sub-task / target: A / 较早桥段的原 inflation / N-COND
Headline (one sentence): 利用小素数折扣和有理域 RH，log X≥160 已有线性于 log X 的约数截断，其中 η=0.4 的常数仅 1.56。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): DISCOUNT (131) 十二档，支撑 d≤X^η，原 I(n) 对全部奇 n≤X 逐点成立。 REFILL (1150)–(1154) 对 $V\ge160,.16\le\eta<.5$ 给出新的统一覆盖；$.16,.17,\ldots,.46$ 各档常数取 refill.txt 相应行。 (1209) 至 (1211) 把素数的两种权改为 1/8 bit 的累计上界，(1208) 允许 θ=1 或 1/2，(1214) 在真共同阶光滑时额外压缩第一笔。 PARITYEDGE (1221)–(1222) 在 C 与 3 互素、可解零目标时可代替 (1213)。 CHARGED (1233)–(1236) 对 θ=1 的无限制 top 删去 u≤64 的要求，仍有 u≥36。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 只在 (132) 通过 P-GRH-30 使用 (1,1,1) 第一族。 (1208) 用 $j\ge288,X=2^j,V=\log X,C\le X^{1/6},H_0\le\lg(X/C)\le H_1$，整数 $K\ge1,36\le u<H_0/2,2^u C^3KV\le\sqrt X$，$18\le B\le64$ 整且 $P^+(D)\le2^B$，或 $B=0,u\le64$ 不限 top。 补用 (1219) 的第一族 ([60,Ca],C,C)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-GRH-17、30，基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 中 EXCESS §3 的 θ 初等界。 (1208) 另用 P-GRH-03 (1144)–(1145)。
Proof location (section numbers of this report): DISCOUNT.md §§1–1.4。 REFILL.md §§1–3，仅 §2.2 的 (132) 需要有理域 RH。 EDGEWEIGHT.md §§1–4。 PARITYEDGE.md §3。 CHARGED.md §2。
Most fragile step: 先给等概率子集与补集配对，再按小因子删减。条件于配对后取较小者时每个小素数被选的概率仍至多一半。 (1151) 从末位乘回，遇到超出容量时之前各指标的支撑也必须满足。 (1210) 是右端累计，合并格最后一格的额外权不计到下一个上限。 (1215) 中只转移不同素因子，高次幂用 (1216) 和 (1217) 另付。
Numerical checks done (what, code location, result): code/discount.py，至 65536 的素数网格和 12 条解析常数，22931 个有限分配路径，全部通过。 refill.py 核 74995 个小表和 62 个真范围例子，.40 的系数至多 .68312。 edgeweight、transferbit、edgecheck 核 512 个约数界、1056 个素数格、3283 个真实标签和 384 个合成例，重放见 EDGEWEIGHT §5。 parityedge.py 的 384 个短约数和核对通过。 chargedcheck.py 的 210 次补权比较及 1248 个有理短和。
What this does NOT show: 对 2^ω 或 τ(n) 没有相同的常数。尚未给出充分的总尾价。
Inputs still missing for the target: 表中支撑允许的分裂计数范围和更大 C 区域。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 联用 (3) 和 (126)–(131)，将中等 C 对接到更早窗口。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-35
Lane / sub-task / target: A / 早期共同半指数的两段桥 / N-COND
Headline (one sentence): 零目标从第 640 窗限 C≤X^0.18，非零目标从第 600 窗限 AB≤√M/20，两部分加远端 (74) 的实际范数小于 0.039340。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): BANDS §1 两表的全部 21 行以及 (135)，跨所有共同阶且含全部交叉。零目标第 960 窗至第 2048 窗前的上界为 0.003684，非零目标第 360 窗至第 2048 窗前为 0.009976。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 原 schedule C，任一 parity 和逐素数全行固定 targets，全部历史。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-GRH-03、19、31–34，基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT (4) 和 P26 (L1)。
Proof location (section numbers of this report): BANDS.md §§1–5。
Most fragile step: 截断模数须满足 C^3 d≤√X/(60V)。插值时先算真实共同半指数恰为 C 的标签，利用固定 C 时 D 互异。
Numerical checks done (what, code location, result): code/bandprice.py，21 行比较、两个 Euler 积、6093 个共同阶四次根截断和 53 组真实 Hölder 均通过。
What this does NOT show: 未控制更早的完整窗口，也未收取所有 AB 大的非零目标或 C 大的零目标。
Inputs still missing for the target: 过大共同半指数、长短悬殊的非零目标和余下桥段。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在有大素因子的 B 上用按素数幂调整的行权。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-36
Lane / sub-task / target: A / 长轴而短边半指数很大 / N-COND
Headline (one sentence): 在第 640 窗起非零目标 A≤X^.115 且 B>X^.30 的范数小于 .020312，因而同一起点的完整长轴小于 .059652。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): CROSSING §1 (147) 全部 20 行，任取一行，J 以上所有窗同时计费。第 720 窗起同一 .115 部分 <.006161，第 2048 窗起 a=.130 时 <.003589，第 3072 窗起 a=.134 时 <.009746。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 原 schedule C，任一 parity 和逐素数全行固定 targets，全部历史。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-GRH-03、13、19、30、35；基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT (4) 和 P20 (T1)。
Proof location (section numbers of this report): CROSSING.md §§1–6，长轴合并用 BANDS (135)。
Most fragile step: (150) 按降序且带重数。小因子剩积小于 L u^(1/3) 后，(154) 才能强制三颗大素因子，并要容许重复。
Numerical checks done (what, code location, result): code/crossing.py 有理比较 20 行。30525 组越线检查和 161 个大素因子积通过。
What this does NOT show: 未控制所有更短两轴，未给 Y 估值。
Inputs still missing for the target: 小窗和极短轴的原生价格。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 合并各次仅用第一矩的子集，在同一历史中联合付款。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-37
Lane / sub-task / target: A / 双端共同阶下限 / N-COND
Headline (one sentence): 共同阶同时至少 2^37 的全奇数集，单位质量的 (W2) 平方价小于 .659338。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): SQUARE_GRID (157) 和 §2 八组端点，含自项和有序交叉。各 D≥2^37 置质量 1/16 时小于 .00257554。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 仅需其中第一族 (1,1,1)。原 schedule C，使用 (W2) 的正系数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-GRH-30–31，基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P209 (W1)–(W2)。
Proof location (section numbers of this report): SQUARE_GRID.md §§1–2。
Most fragile step: top 幂各自付费，低位幂按最大值付费。最后一个 exponential 与三个 8 次截断的误差都乘未移动前的总权。
Numerical checks done (what, code location, result): bash code/paired_grid.sh，171 个小素数的独立复核，22999 个奇素数双网格，34 个大段和余项的有理核验。
What this does NOT show: 未证真实标签分布小于参照。该乘积不含素性筛。
Inputs still missing for the target: 超出参照的实际加权质量及非零特殊标签的修正。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 只把每个同轮共同约数上增加的费用留作一条算术条件。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-38
Lane / sub-task / target: A / 同轮混合方向平方和 / N-COND
Headline (one sentence): 以同一份 j(e) 正权同时收取零线和所有非零目标，把方差只在兼容方向上分配并消去目标。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): RAYS (160)–(164)。任意非负份额的实际比例和在全历史上的平方范数不超过 (163)。上端只用每个标签的阶、原始方向、活跃标志上界、均值与方差上界。
Hypotheses / conditions (verbatim): 无 GRH 假设。有限惰性面板，原 schedule C，任一 parity，逐素数全行固定 targets。先前全部事件形成的同一历史。奇数 e 取自低位 r 的约数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-GRH-13、25、28、33，基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P26 (L1)–(L3)、P209 (W2) 和 D-CRIT (4)。
Proof location (section numbers of this report): RAYS.md §§1–3。
Most fragile step: inflation 在 Fourier 分解之前。两零端跨 e 使用 P26 的整条相合链，不能逐方向把 φ(e)/I(e) 改为 j(e)。
Numerical checks done (what, code location, result): code/rays.py 在 3884 个真实配对核 20084 个方向分量，另核 881 组支撑相交和 30000 次子集选择。
What this does NOT show: 还未对 (163) 右边在真实稀疏指标上的总量给出小上界。
Inputs still missing for the target: 真实共同阶和方向的集中程度。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 以原生标签直接测各方向合并前后的费用。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-39
Lane / sub-task / target: A / 混合投影的单位费用 / N-COND
Headline (one sentence): 由多陪集降序前缀的积分，D>300001 且 D/(h,g)≤√D/4 时所有原低位投影可取 γ=1。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): UNIFORM (165)–(168)。命中数平均和二次矩分别取两项的 max，W_p(d) 上界只用真实均值的上界、k/√D 和 C。 (1541) 给完整两个陪集任何固定和的概率上界，(1542) 排除下降的共线三点并对上升方向给双递推。 (1550) 给非零目标的完整质量 W(U,V)/(nUV)。
Hypotheses / conditions (verbatim): (165) 对有限素域同一固定非零和的任意互异有序陪集对，子群固定。(167)–(168) 对惰性 p>5，完整非零目标，d|r。未用 GRH。 (1541) 取 p>5 惰性，2^j<p，2^s≤j<2^(s+1)，整数 s≥0，两轴为 9 和 25 的完整陪集，各自系数非零。 (1548) 要求 p>5 素数、2^j<p，整数 k≥1,q≥k,binom(q,k)>n,2k(k+1)≤j，系数及和均非零。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 PINNED (R2) 证明、P140、P225 §1.1，P-GRH-25、33。 同基线 P-NTAIL-288–289 的矩阵与赋值论证。
Proof location (section numbers of this report): UNIFORM.md §§1–3。 WINDOWCLIP.md §2。 RATIOHEIGHT.md §§1–3。
Most fragile step: (166) 第四式用区间上端度数和下端目标，投影只在 d≥3 时用含 8/(9C) 的项。 (1542) 在 5 处比较斜率倒数，取 b 最小的一对作基准。 同色多项式可有 k 次，常数项差须按另一坐标的跨度控制。
Numerical checks done (what, code location, result): code/uniform.py 覆盖 95674 个实区间，复核 327202 个陪集前缀、7888 个投影，含 11 颗 D>300001 的真素数。 boxheight、boxcheck，真实点对 264072 个，完整小面板 352 个的全部 166176 个目标。 ratioheight 核 78624 个位置、6399 个差式。
What this does NOT show: 单位费用仍须在真实共同阶上求和，不控制重数。
Inputs still missing for the target: 同一低位聚集和例外大 k 的总量。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 与双端的共同阶参照量相减，估尚须输入的余项。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-40
Lane / sub-task / target: A / 共同阶增长与局部偏差 / N-COND
Headline (one sentence): 先在每个共同阶扣除可付份额，再于相同 top 和共同低位约数内只收正偏差，前十组前缀与全参照范数 <.130758。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): DIFFERENCE (169)–(171)。前缀只取 10^7<p≤2^38 且 q≤9973，参照取所有奇 D≥2^37 的 1/16，不限 top。(169) 本身不需 GRH。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 此处只用第一族 (1,1,1)。原 schedule C，任意有限面板、任一 parity、每个素数全行固定目标，同一历史。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P209 (W2)、P33 (G2)、D-CRIT (4)–(5)，P-GRH-12、30、33、37。
Proof location (section numbers of this report): DIFFERENCE.md §§1–3。
Most fragile step: 单格正部在组内求和后才用，原历史只对非负乘积使用 (4)。高段余项在后续各组全额收取。
Numerical checks done (what, code location, result): code/compare.sh 重放小端 22999 个 top，合计与原表相等。含复制尾的总上界 .659337922697，两重截断在 347 个非空共同阶上同直接双循环比较。
What this does NOT show: (171) 尚不含较大 top 的前缀，也没有证出真实正偏差小。
Inputs still missing for the target: 真实正偏差、全前缀合并费用。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按 top 分配不同的可付增长率，在 (169) 里逐组扣除。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-41
Lane / sub-task / target: A / 新算前缀与方向价格对照 / N-COND
Headline (one sentence): 2^38 后含交叉的原费用预测 .00866–.00874，真阶混合模型在 q≤9973 的新算增量误差约 −.20% 和 +1.67%。
Claim type: HEURISTIC
Polarity: NEUTRAL
Exact statement(s): GRH §7 表。含原前缀与扩大前缀、两次跨界，及 2^38 后四类方向价格在 q≤10^8 的估计。
Hypotheses / conditions (verbatim): GRH §§6.1–6.2 的循环群抽样和 Euler 权，C=1 或 C≤7 替换为 GMP probable prime 与实际阶测试，超过者保留模型。不是由 GRH 推出。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-GRH-01、02、12、25、28、33；746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P113。
Proof location (section numbers of this report): GRH.md §7，仅估值。
Most fragile step: 大 C 的标签共现和高重数簇可能未被抽中，方向上界在不同模型中使用了不同数量的真实小素数测试。
Numerical checks done (what, code location, result): bash code/probe.sh，16 批 429600000 次，902 对真实方向核对。对实测 .00400189199 的两列预测 .00399404394 和 .00406875319。
What this does NOT show: 对无限尾、误差或 S_GRH 均不给严格上界。
Inputs still missing for the target: 聚集的可证算术控制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 独立抽样测与 (170) 的差，并在小 top 上穷举验证。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-42
Lane / sub-task / target: A / 大 k 投影加价 / N-COND
Headline (one sentence): 所有 D>300001 标签的投影价格可取 min(D/H,max(1,2.53(k/√D)^(2/3)))。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): UNIFORM (172)–(173)，d|r 同时成立的两个上界。
Hypotheses / conditions (verbatim): 惰性素数 p>5，D=[h,g]>300001，k=D/(h,g)，固定 parity 和目标，含零。无 GRH。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-GRH-25、33、39，基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P26。
Proof location (section numbers of this report): UNIFORM.md §4。
Most fragile step: x^(2/3)>6 时回到未合并的多陪集界。不把 (167) 中的 x² 直接放大。
Numerical checks done (what, code location, result): code/native.py 检验端点与 126 个三次根、7 颗真素数的 56 个投影，含 4 颗处于大值支。
What this does NOT show: 不能代替对同一个 D 的重数估计。
Inputs still missing for the target: 加价后共同约数质量的上偏差。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按小 top 完整计量，保留 C>1 标签。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-43
Lane / sub-task / target: A / 桥段光滑共同阶 / N-COND
Headline (one sentence): 在 2^38 后对 q≤31、D<2^54、C≤127 的真素数完整计费，原历史范数 <.000356423。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): NATIVE (174)–(175) 及 §3 第一张表。任一有限子集、固定 parity 与逐素数固定 targets，在全体历史下皆适用。
Hypotheses / conditions (verbatim): 取 (38,54,127,3,31)，原 schedule C。无需 GRH。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-GRH-33、40 的有限代数、42，746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P209 (W2) 和 fibrekit。
Proof location (section numbers of this report): NATIVE.md §§1–3。
Most fragile step: 每个 ℓ|D 选一轴证明每个素因子上存在足够的阶，最后再由 p<(D+1)^2 确认素性。
Numerical checks done (what, code location, result): code/native.sh 及 code/native.py。241318118 个候选、476926 颗入选，收费超过 1 的有 94 颗。独立核 24 行 1802 个低位格。
What this does NOT show: 正偏差下界只对算术价格，不对实际概率。未含大 C 和 D 余项。
Inputs still missing for the target: 更大的 top 与剩余重数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把这一有限面板纳入按轮比较。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-44
Lane / sub-task / target: A / 按 top 提前共同阶的可付区间 / N-COND
Headline (one sentence): (176) 的 23 段增长曲线在全部 D≥2^173 允许至少一单位，合计范数 <.033631。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): TRANCHES (176)–(178) 和 §1 表。另加 P-GRH-43 即可接上 q≤31、C≤127 的全零目标及文中列明的非零标签。ORDCAP (854) 将原 (176) 的每个 b 换成 min(b,150) 且另付极远两项，合计范数 ≤.033012019，利用 (852) 可留 .06227063 的 T 余量。 DIRECTIONCOUNT (1104)–(1115) 的同阶对检验及 §4 表。令 b 为该处 J=100 截顶列，S 检验只看大于 251 的素因子，可留 .04173511、.03870357、.03631288、.03750072。 JOINTORDER (1127)–(1137) 给出整份两型同付的另一充分条件，S 行以 (1128) 代替方向条件，额度不变。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 此处只用第一族 (1,1,1)。原 schedule C 及同一原历史，固定 parity 与逐素数固定 targets。 (1104)–(1115) 本身无 GRH，§4 核付款只用第一族 (1,1,1)。代入 (12) 另用 P-GRH-100、127 所列的两族原假设。每个 c、n 均须存在满足 (1114) 和 A 或 S 及该行剩余 (336) 的有理份额。 (1129) 只需 (1127)、(1128) 和 $16N_DT_D\le1$，(1135) 另需按该文 §4 的剩余部分满足 (336)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-GRH-18、30–32、40、43，基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P33 (G2)。 P-GRH-100、127 的前缀和删除。 P-GRH-109、SELECTOR §1.1、UNIFORM (165)–(172)，同基线 P-NTAIL-14、58。
Proof location (section numbers of this report): TRANCHES.md §§1–2，及 ORDCAP.md §7 (854)–(856)，另依赖 P-GRH-32 续。 DIRECTIONCOUNT.md §§1–4。 JOINTORDER.md §§1–4。
Most fragile step: (178) 对 DD' 的乘积取对数再平均，远端对每个组复用完整余项上界。组间只通过同轮内积平方和合并。 (1115) 先按共同低位的条件范数对两端分别估计，再对全部 D 求和。 (1130) 减去同一零线的低位投影，(1131) 按奇数序位同时付非零和混合项。
Numerical checks done (what, code location, result): bash code/tranches.sh 的 2049 行合计与原收据整表相同，23 组全部上界通过，合计上整前约 .033630695。ordwcheck 的 15222 格与 48 个含权价格通过，u=32 见 weighted3_32.txt。 ordacheck 两版各 15222 格、48 价，anglealgebra 的 31977 组分割和两个面板通过。 JOINTORDER §5 另核 7 个原生乘积及 64 个有向混合项。
What this does NOT show: 每个共同阶超过已付质量的部分尚有余项。
Inputs still missing for the target: 真实共同阶正偏差。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对固定 top 补充能随 D 快速增长的上界，减小极远段的算术条件。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-45
Lane / sub-task / target: A / 深 top 幂与光滑共同阶 / N-COND
Headline (one sentence): 低位核按对角归一后的精确范数给出补充价格 (179)，且 (181) 可收下全部 C≤D^(1/40) 的真标签。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): PRIMARY (179)–(181)。联合费用范数 <3/2048，q 固定时第一项仅由低位主因子个数、总指数和顶幂深度确定。 (966)–(972) 对 $D\le X,\ L=\log\log X\ge180$ 的非负支撑给 $\mathcal D\le\mathcal E\le e^{2.96\sqrt{(\log X)/L}}\mathcal D$。最优对数系数位于 (968) 两端，极限 $2\sqrt2$。 (2859)–(2866) 一组全支撑代数对角元同时控制各行与共同投影。在 log r≤V 上，其最大值对数除以 sqrt(V/log V) 趋于 2√2，下限 V≥8 给分段显式界。 (2950)–(2951) 在任意桥段子表上给相隔低位跨度的统一二阶交叉界，h=20 可取 r≥2^6594。 (2960) 同时允许各约数上多条真实方向；(2962) 只读每条完整线的最大权。 (3244) 中去掉常分量后压缩率可取 (3245) 或 1/2−1/ℓ（ℓ≥37），(3250) 在任意 k 后截断正交分量，(3252) ≤2.068024882948566。 不同整数各自送到一个整除它的约数，(3269) 的逐行相消给 (3270)，权 H 对这个任意向量不等式不能逐点降低。 RADIALHAAR (3311)–(3312) 按单个指数层作正交整除检验。普通核的非常层系数 ≤1/2，最大素因子补核 ≤.63，l≤31 或 l>31 另有 (h+1) 的 −1/2、−4/5 次幂上界。 RADIALJOINT (3332)–(3334) 逐素数保留头 H 个指数的交叉，所得正半定上界单调降至精确核。 (3347) 的 N 核在 μ 零均值上的收缩不超过 1.23/ℓ。 RADIALPOWER (3374)–(3375) 中 N⁰ 的余项按对角方差收缩，ℓ>31 时系数为 1/((ℓ+1)²+1)。 MARKEDCAP (3391)–(3393) 用 H_ℓ 的几何试验精确分层，K_ℓ 保持原概率，每个公共指数主元与两侧比值的幂级数均非负。 CIRCLEFILL (3466)–(3468)、(3470) 和 §4 的有限 Gram 延拓。 SIFTCROSS (5709)–(5723)、(5736)–(5745) 在强制 3 的核上按条件平均层数与素因子大小联合截断，共同端点对角化限在同一个步长组内。
Hypotheses / conditions (verbatim): 奇数 D>1，q=P^+(D)。 (181) 要求 log D≥10000 且 q≤(log D/300)^(4/3)。原 schedule C，真标签 p=2CD+1，两阶任意。无 GRH。 (966) 对任意非负列，D>1 为奇数，原 I、κ。形式下界允许选择非整数权。 (2859)–(2860) 任意奇素数 q，低位只含小于 q 的奇素数，实数列有限支撑，不需 GRH。 BRIDGEGAP §1，3≤q<2^255，U 非负有限支撑。 ANGLEDIAGONAL §1 的正行权，有限混合，每轮共用参数。 (3243)–(3250) 对任意有限奇素数集、关于行和概率平方可积的有限维向量列。不用 GRH。(3252) 后推论限 q>97、点态范数 ≤1/(q−1)。 §2 的 N 为正整数，0≤s≤N，任一闭区间内原点数≤N 倍长度+B，B≥0，M≥N。延拓只需已知块 Hermitian Toeplitz 正半定。 按 (5700) 的 10 类活动端，σ=1，q<2^24，截断用 (5718)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P33 (G2),(G5)、P35 (G12)–(G14)、P71 (Z1)、P209 (W2)，P-GRH-40、42。 EARLY (65) 及基线 EXCESS §3。 (968)、(971)、基线 EXCESS §3、(1608)。 (66) 后、(1874)、(1875)，MOMENTS §2.2。 本卡的 (2860) 核、CENTER (110) 及其后的无条件求和。 RADIALMARKOV (3243)–(3250)、RADIALHAAR (3308) 及 (3322)–(3324)，SIFTDIR、SIFTCOST。
Proof location (section numbers of this report): PRIMARY.md §§1–3。 LOWKERNEL.md §§1–4。 LOWDIAGONAL §§1–5。 BRIDGEGAP §1。 ANGLEDIAGONAL §1。 RADIALMARKOV.md §§1–4。 RADIALPUSH §1。 RADIALHAAR.md §§1–2。 RADIALJOINT.md §2。 RADIALSUBSET §2。 RADIALPOWER §2。 MARKEDCAP §2。 CIRCLEFILL §§2、3.2、4。 SIFTCROSS §§2、4。
Most fragile step: 第 0 行的系数为平方根修正。先归一化再取权，s=3/4 只在固定 q 的有限 Euler 乘积使用。 (969) 去列约束后仍需行支撑，(972) 截断按二次型有序项。 (3246) 先压 Lipschitz 常数再用自伴幂回到 L²，(3252) 不能直接付有同阶重数的 (3251)。 (3316) 例外是 z=0,h=1，须单独用 T₀ 计算。
Numerical checks done (what, code location, result): code/primary.py 600 行、233781 个有序项、618 个真实顶幂及同比扩大后的形式阶检查通过。 lowkernel.py 核 4200 行、256 维截断、3283 颗真素数的 49463 个有序项。 lowdiagonal、lowpolar。6912 段，137 个参数，250 组有号投影、17421 对。 bridgegap.py 核 17 行、3780 个局部赋值及 23040 组合。 anglediagonal.py 的 101 行 251 对，40 次有号内积。 radialmarkov.py 两次，有限差分、720 主元、682 跳转矩、16 正交分量、1077846 个 top。 radialpush.py check 1248 个局部式、4430 种约数选择。 24 个小素数按 (3353) 及 110 块有理差复核。 P-GRH-84，108 状态四种标记，全部有理系数比较。 circlefill.py 穷举 43757 组，2520 项复 Cauchy，184 组末矩不同。 siftcross_audit.py 逐对及末字母筛，siftcross_blockcheck.py 独立重算 20 个上端。
What this does NOT show: 极大 C 的增长仍未被完全控制。这些份额在每个 D 只使用一次。 (968) 的下界未用真实素数实现。
Inputs still missing for the target: 补充价格外的高重数和过渡窗标签。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 将这一项与 (176) 合并到剩余算术命题。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-46
Lane / sub-task / target: A / 共同约数偏差抽样 / N-COND
Headline (one sentence): 直接估计 (182) 的双侧平方和约 .000697，将 C≥9 的模拟频率加倍得 .000922。
Claim type: HEURISTIC
Polarity: NEUTRAL
Exact statement(s): GRH §8 第 2、4 列分别为 .00069663110、.00092234523。第 2 列的 G 约 .00487260。
Hypotheses / conditions (verbatim): p>2^38，300001<D<2^300，q≤10^8。真阶测至 C≤7。其余按 GRH §6.1 的两个独立均匀元素模拟，GMP probable prime 20。省略所有解析和原生面板扣除。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-GRH-02、13、25、39–40。无外部定理输入。
Proof location (section numbers of this report): GRH.md §8，实验。
Most fragile step: 异标签同 D、同 C 去除后，单端对角只乘一次出现概率。模拟不控制同 D 在许多 C 上的异常聚集。
Numerical checks done (what, code location, result): bash code/variance.sh，103200000 次，16 批，结果见 code/receipts/variance.txt。
What this does NOT show: 既非无穷算术正偏差的严格上界，也非其下界。
Inputs still missing for the target: 删减后真实标签的正偏差上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 与原生真素数在光滑面板上的正偏差逐段对照。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-47
Lane / sub-task / target: A / 对同一历史的一次和检验 / N-COND
Headline (one sentence): 原 (12) 的任一超支面板都给出一个有界非负检验，逐颗只收五倍平均命中率与共同约数权中较小的一项。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): CAPPED (183)–(187)。在 n≥1/5 时有 (185)，对有限 R 和非负 B 有 (186)。所有检验可按有限支撑和统一上界处理。 另有 (1843)–(1844) 的最优稀疏合并。对单格的分批非零平方范数 d_i 和每坐标的非零批数上限 c 给出所有有限维度上的紧界。 [跨批] (2515) 在每对的公共支撑上用 Cauchy；(2516) 无奇数解的 (2517) 逐项下界可作扣除。 (2570)–(2571) 将 (2515) 接到任一实际前缀，在单一交叉上可再排除原上端以外坐标。 DISJOINT §8 的 (2574) 是短倍数坐标允许搭档的必要条件，平方扣除在 (2515) 内逐对使用。 CONE (2653)–(2656),(2661)–(2663)。非负对称逐项上包 K 的三角合并 ν 等价于有限个正定主子式检验。三个份额可在同一支持向量 v 及每阶一个乘子下取对偶，真实三素数的 Cauchy 截断后 K 仍可不定，拆分严格改进所有整组划分。 (2993)–(2996) 在两表由公用单位及例外集联系时成立，可有不同两轴单位及不同 top。 BRIDGEGRAM (4405)–(4410) 给桥段任一子表在 (4406) 下的半正定上界与等价有理对偶下确界。 (4415)–(4418) 可对 (4405) 的任意可行点同时用 q≤31 的真阶额度、中低 top 平方额和 28 段真 top 抵扣。 (5015)、(5021) 将 (5007) 的极点和余下高幂分别界为 2^-21、2^-56。 按 (4948)–(4949) 对两个子表可直接使用任意 parity 非零价及活跃 10 的混合价。 SHAREDNORM (5603)–(5614) 给同一 P、A 面板的完整比例、指派比例及同轮残量的联合 Gram 必要条件，投影满足 (4405) 与 (4903)。 在 SHAREDNORM (5616)–(5617) 的每个可行点，(5620)–(5624) 成立，包括只用分段投影的 (5624)。 对 (5640) 全表的首次越线，(5644)–(5645) 强制所有轮的指派之和，(5647)、(5650)–(5653) 给相邻低位轨道的更新限制。 ZEROMASK (5666)–(5667) 对原 (5656) 的矩给跨轮资格界 (5664)。 TRANSPORT (6103) 任意允许流都可分到顶点，保持行均值、每个后继概率和原先满或空的真实末边，改善总量乘行量，二矩差在锥 C。对 (6107) 两种目标，(6109)–(6111) 的至多 mn 个增广段每个顺序只查段端和 d。
Hypotheses / conditions (verbatim): 有限惰性面板，原 schedule C，固定 parity 和每颗固定的 target。分组上界在同一全体历史下成立。0≤b_p≤γ_p 满足 (184)。无 GRH。 任意有限批同一内积空间的坐标向量，每一坐标至多 c 个非零批，d_i 为各批模长的平方。算术应用取同一 top 片，分格按 SPACING §1。 [跨批] 互不相交的素数块段，非负约数投影，(2517) 取 q>255 和 w≤255 的任意子集。无 GRH。 (2653) 中 n 有限、K 逐项非负、对角正，系数非负。对偶使用 (2658) 有非负额度和 (2542) 给出的凸斜率界。例子取 c=10、q=5497558180931、r=1,3,43，类型 1,0,1。 HISTORYMATCH §2 用 (2988)、(2992) 的代数条件，不取零点假设。 同 (185) 的真实首次越线整轮，按 BRIDGEGRAM §1 单价和固定 parity，所有见证比例同步乘 1/(5‖α‖)。 按 (5601) 的首次越线和 §1 的固定顺序；没有越线不需构造。 32 段取 (5615) 的交，按 (5618) 的逐行支撑，(5622) 使用二次型界而 (5624) 使用内积界。 此处用原 schedule C 的新旧全体历史，按首次越线截断，旧集用基线 §9.9 的四列上界。 §1.1 真实行各自一棵树到列，额外 0 行可填任意余列，0<d<1，平方型用实权，线性费用用非负权。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT (1),(4),(12)、P209 (W2)，P-GRH-13、33、40。 DUALORDER (2542)，P-GRH-93 ORDERGRID (2650)。 P-GRH-93，P208，UNIFORM (173)，AXISCOUPON §2。 P-GRH-93、98 的 (4401)–(4404)、(4903)、(5401)–(5402)。
Proof location (section numbers of this report): CAPPED.md §§1–2。 SPACING.md §1。 DISJOINT.md §§1–3。 DISJOINT.md §7。 CONE.md §§1,3,4。 HISTORYMATCH.md §2。 BRIDGEGRAM §§1–3。 BRIDGEGRAM §6.1。 HALFSTRIP §§3–4。 SIFTDIR §7.4，在 (4903) 加强后的真实 (4406) 见证上，按 P-GRH-84、98 取 (4944)、(4946)。 SHAREDNORM §§1–2。 SHAREDNORM §5。 SHAREDCUT §§3.1–3.3。 ZEROMASK §2.2。 TRANSPORT §§2、4。
Most fragile step: 支配只对非负组合逐对成立。用有限正锥上的最大化同时取得一个见证，截点 5 来自整个新集已达门槛的反设。 空轮若进入后续低位仍须计振幅。 改派 γ₊−β₊ 时只走到自由路径的第一列，保住原有固定末边。
Numerical checks done (what, code location, result): code/capped.py 在十素数三轮、四类 256 套上以有理数验证 6656 个有序项和共同见证，127 套达门槛。 P-GRH-84 核 1260 组最优性构造及 1335 个容量端点。 见 P-GRH-84 的 [跨批]。 P-GRH-84 的 36 个矩阵项。 code/conecheck.py 试除和 fibrekit 查真阶，以有理区间验负行列式和拆分价 4.7340085515954423…，两次通过。 code/historymatch.py 枚举 281448 组核参数、336 次历史比较，36 组只改旧颗时新集价格不同。 P-GRH-84 的 bridgegram.py 正定修正实测。 见 P-GRH-84 的 SHAREDNORM §3。 见 P-GRH-84 的 SHAREDNORM §6.3。 sharedcut.py 核 66304 个密度值、55741 条边及 32 次越线。 P-GRH-84 (6112) 前后的 493 个极值和 4069 个重权例。
What this does NOT show: (187) 不能直接作一批低于门槛的标签的范数上界。没有给高 C 的实际出现次数定界。
Inputs still missing for the target: 原生素数对全部允许检验的一致上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把此一次和在精确 Kummer 分裂函数上展开，区分标准零点误差与所缺抵消。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-48
Lane / sub-task / target: A / 一阶分裂误差的中心化 / N-COND
Headline (one sentence): 在单候选窗口把有界权求和精确化成 (190)，主项的两阶联合分布给出 (191)–(193)。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (188)–(190) 对任意奇数 M≥3、任意算术权成立。(191) 的主项由 (192) 的正系数共同阶质量支配。(193) 对任意 x>0 成立。
Hypotheses / conditions (verbatim): Θ 如 SPLIT §1，轴序 9、25。对 (191) 要求 M≥2^37、D>300001，0≤W≤d_D S_D(t)(1+(41/16)D^(−1/3)(il)^(2/3))，其余形状 W=0。t 为 (183) 有限支撑非负检验。无 GRH。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-GRH-03 的次数计算与定义、P-GRH-13 的初等 Euler 乘积、P-GRH-40、42、47。未用零点上界。
Proof location (section numbers of this report): CENTERING.md §§1–2。
Most fragile step: 即使 C 与 D 不互素也在各自的商上反演。独立性只用于主项中循环群的精确计数。
Numerical checks done (what, code location, result): code/centering.py 检查 1555 个模数、56251 组两阶；code/mainterm.py 的 constants 核有理界。
What this does NOT show: (190) 的带符号误差需额外抵消。没有逐真素数假设秩分布等于 (189)。
Inputs still missing for the target: 计算主项的共同阶范数，再对 (190) 求统一上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用作用在二维端点函数上的正算子保留 (192) 的对数分母。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-49
Lane / sub-task / target: A / 短窗误差的校准 / N-COND
Headline (one sentence): 固定模数的主项唯一确定 (194) 的乘法权，按小模数合并后其误差受 (196) 控制。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): CALIBRATION (194)–(197)，其中 (195) 对 X≥6 任意正奇数 m 成立，(196) 对 log X≥1000、m≤X、u,v|m 成立。(197) 使用与 (191) 相同的权范围。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 (196) 只用 (m,u,v) 两域。权唯一性限 c>0、z_ℓ≥0、∑ z_ℓ/ℓ 有限的 §2.2 形式。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-GRH-03、08、48。基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P98 (Z1)。
Proof location (section numbers of this report): CALIBRATION.md §§1–3。
Most fragile step: 星号区间只取奇倍数。D 的质因子已在 L(D) 里，C 的 Euler 乘积须只取其余素数。∆† 仅就整窗采用单候选计数。
Numerical checks done (what, code location, result): code/calibrated.py 的 aggregate() 复核 21056 个奇数、168 个区间、21468 次分裂，常数用双向有理上整和下整。
What this does NOT show: (196) 对指定的单个模数有效，不能直接给任意多带符号窗和定小界。
Inputs still missing for the target: 变化着的联合分裂条件与真实低位因子之间的相关。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在真实检验中逐项抽掉有限复杂度的固定模数部分。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-50
Lane / sub-task / target: A / 两套分裂主项全范围计算 / N-COND
Headline (one sentence): 对全部共同阶，校准版主项的变换范数小于 .084637858，原中心小于 .051810707。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): MAIN (198)–(200a) 与 §4 的 23 行。ℓ>2^18 时统一用 (121)，余项从 2^120 收到无穷。两套中心分别应用。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 此处仅用第一族 (1,1,1) 的 ζ_Q。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P209 (W2)，P-GRH-30、37、40、48–49。
Proof location (section numbers of this report): MAIN.md §§1–4。
Most fragile step: U 不是单调函数。封顶的对数大于等于真实值时只能用于小端，分母还要改用向下的 .963 校正。共同低位的两边同时为正时两个 s 都要计。
Numerical checks done (what, code location, result): bash code/mainterm.sh 及 bash code/calibrated.sh，逐表 22999 个奇素数，两个小网格各 30 行独立核验。总上界分别 51810706079、84637857073 个 10^−12 单位。
What this does NOT show: 尚不能把模型主项作为真素数总和上界，不能在两套中心间混用主项与偏差。
Inputs still missing for the target: 对应中心的一阶剩余误差。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在同一检验向量下，按 top 加上真实前缀及剩余误差。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-51
Lane / sub-task / target: A / 剔除固定模数的条件期望 / N-COND
Headline (one sentence): 第一窗起的每一个满足 (202) 的小模数联合类中，真质量与校准质量之比在 [.996,1.004]。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): ATOMS (201)–(204)。取 X=2^j、j≥38、K,U,V 正奇、U,V|K、K≤X 满足 (202)，分类为 (M,K)、(M/h,U)、(M/g,V)。任何非负单颗算术检验均可抽去每类的对数权均值。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 每次仅在 (201) 的 m,u,v 两域使用。(203) 用 (D_0 r,A_0 s,B_0 t)，范围同 ATOMS §2。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P98 (Z1)，P-GRH-03、48–49。
Proof location (section numbers of this report): ATOMS.md §§1–3。
Most fragile step: 归一 Euler 系数在奇素数的偶次幂上抵消。第一窗分母仍含左肩的所有模型标签。3 不整除 D_0 时的相对误差须单算。
Numerical checks done (what, code location, result): code/atoms.py 核 2940 类、11216 项、5466 个模型计数及 14694 个真原子事件。最早 j=38 可取 K=U=V=3。
What this does NOT show: 同一类的真总量与模型接近，尚未证明该类内部与大约数检验无偏。
Inputs still missing for the target: (204) 中的类内偏差上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 让类内偏差直接连接有限面板和 (185) 的截顶权。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-54
Lane / sub-task / target: A / 对极大共同半指数按目标类型截顶 / N-COND
Headline (one sentence): 给原 (185) 付 1/5000，可在每个固定素因子集合上最终只留 (212) 内的零目标。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): SUPPORT (206)–(214)。若 log₂ D 的整数部分至少 2^384 且 rad(D)≤D^.15，所有非零目标已付，剩余者必有 C>D^.84、j<3.2D^.16、两阶均 >D^.837。 (1162) 把 (209) 的总价改为 .000032075136。
Hypotheses / conditions (verbatim): 原 (185) 的同一历史，p>2^38 惰性，D=[ord_p 9,ord_p 25]>300001，截顶价格按 SUPPORT §1。不要求 GRH。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §10，P-GRH-39、42、47，另可用 P-GRH-24 的 (101)。
Proof location (section numbers of this report): SUPPORT.md §§1–2。 NEWBANDS.md §4。
Most fragile step: (211) 逐个短阶付一次整除高度，不能在每个轴序及长阶重新分配同一批素数的额度。截顶依赖 n≥1/5。
Numerical checks done (what, code location, result): code/support.py 对 12615 个指数向量、30077 组形状、15164 个后缀及 50107 颗小素数核算，另列 4 个具体通过的大 D。 code/newbands.py、newcheck.py 独立累加 212487 个奇平方自由 R。
What this does NOT show: 没有给单独子集的范数上界；没有排除剩下的零目标。
Inputs still missing for the target: 留下的共同阶在真素数上的联合聚集量。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在同一检验向量下扣除这些标签，再比较校准中心。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-55
Lane / sub-task / target: A / 已付类型和逐轮额度 / N-COND
Headline (one sentence): (185) 的目标筛除共用 .001642，另有可逐组扣除、总范数小于 .007297677 的增长参照。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): ALLOWANCE (215)–(217)。同一固定 parity 与同一全体历史，n≥1/5 时只对 p>2^38、D>300001 用 §1 的逐类型删除。对所有 t≥0，扣除 T(F°) 的内积最多按 §2 的各组 f_G|t|_G 付回。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 各个三元组按 ALLOWANCE §1.1 列表，§2 只要第一族 (1,1,1)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §10，P-GRH-14、19、23、24、30、35、36、44、45、47、54。
Proof location (section numbers of this report): ALLOWANCE.md §§1–2。
Most fragile step: (216) 中 V 的下界仅代入单调递减的整体，不能直接代入分子；同一 (51) 只取已付类型的并集。
Numerical checks done (what, code location, result): code/allowance.py 核 985 档 (216)、1152 窗的 .001052309 及 23 组份额。两单项全范数上界分别 .006565214 和 .001054706。
What this does NOT show: .007297677 不是全部未付标签的范数。参照超出的部分须另付。
Inputs still missing for the target: 相对于校准主项和增长参照的剩余价格。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 固定一个有理检验族，写出以类内偏差为唯一额外假设的界。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-57
Lane / sub-task / target: A / 类内偏差归约 / N-COND
Headline (one sentence): 在所列 GRH 下，任何原 (12) 的反例均推出某个非负有理检验的 (220) 失败。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): RESIDUE §§1–3，在 (221) 的 U+δ<.2 时，原新集范数 ≥.2 蕴涵存在 c,t 使 (220) 左边 >δ。特别 (218) 取 δ=.0296 可用。等价算术检验为 (224)，不是等价于 (N)。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 只使用 ALLOWANCE §1.1 所列域、(121) 的第一域 (1,1,1)、ATOMS §2 的各 (D_0 r,A_0 s,B_0 t) 两域。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §10 (12)、P-NTAIL-93，P-GRH-47–51、53–56。
Proof location (section numbers of this report): RESIDUE.md §§1–3。
Most fragile step: 在 (222) 内外候选完全不交，分母却要保留全类。按所有有限面板同一历史的 n≥1/5 导出 t，不能在单个子面板随意截顶。
Numerical checks done (what, code location, result): code/finalprice.py 17 1 给 U≤.170300889099。code/residue.py 核 12022 个形式阶对，25 个联合类，79 颗真素数，16 个有理恒等式，4 个严格截顶。
What this does NOT show: 未证 (220) 或 T。δ 也不是 W5 的原价余量。
Inputs still missing for the target: 仅 S₁₇，即 (218)、(220) 指定的算术不等式，或同一族中另一个合格实例。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 核 (220) 对局部集中障碍的敏感度，并将未收前缀移入 y_G。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-58
Lane / sub-task / target: A / 局部集中与余项 / N-COND
Headline (one sentence): 对逐模数估计和两轴高度都许可的形式表，单格有理数检验就能使 (220) 左边超过 5.41797。
Claim type: CONDITIONAL
Polarity: NEGATIVE (against a method)
Exact statement(s): OBSTRUCTION §1，对任意已核有限面板，在其后可用 P-GRH-09 的局部替代表保持 (3)、(23)、(25)、(201) 及使用的联合分类不变或在上界内，且有 (225)。真数据另有必要条件 (226)。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 使用 (24) 的 (Dd,u,v)，(3)、(23)、(201) 的各 (m,u,v)，(203) 的 (D_0r,A_0s,B_0t) 所对应的两域及 (121) 的第一域 (1,1,1)。全部 GRH 调用都在真实固定底数上。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P98、P228 经 P-GRH-03、08–09，另用 P-GRH-50–51、54–55、57。
Proof location (section numbers of this report): OBSTRUCTION.md §§1–2。
Most fragile step: 必须排除零类型的一切删项，并保留实际使用的 R 的分类，不能给换底表套原生 Euler 恒等式。
Numerical checks done (what, code location, result): code/escape.py 有理端点与 1137 个指数例，通过 96 个小规模局部改动和 25200 个 fibre 点。
What this does NOT show: 不是固定底数上的反例，也未证明 GRH 逻辑上推不出 (220)。
Inputs still missing for the target: 原生共同阶的带权集中界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 只保留能把原生底数和局部替代表区分开的新输入，核实际共同阶及 Euler 系数。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-60
Lane / sub-task / target: A / 有限高度的单候选校准 / N-COND
Headline (one sentence): 用 (227)–(229) 的有限高度零点可以等价表示 (220) 的算术输入。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): SPECTRUM (227)–(229)，每个奇正整数 M、N>10^7、每对 u,v∣M，按重数包括高度端点。 SPECTRUM §4 对每个获准 Q、面板、c、t 的 (230)–(232)，按 M 截断。Q=∞ 时总误差小于 3·10^(−16)。舍入后严格等价。 SPHERE (2273)–(2274) 对 N=2M+1>2^41 非完全幂的全体候选，仅第一族高度 11⌈lg N⌉，误差 <2^38 b^12 N^(7/2) 2^(−9b)，无实积分余项。 LINEARSPECTRUM (2283) 或 (2288) 只检验全尾同坐标的线性零点和；(2285) 域误差合计 <2^−43。 (2293) 将域进一步限至分母有整除关系者。测试为有序异对的双线性式加单颗一次项，价 .02623338。 FLATHEIGHT (2312)–(2323) 用纯线性零点和在常高度 32 得到每个非幂候选的误差 <3N^-4。附加单一不等式 (2322) 可推 (12)。 (2332)–(2345) 对每个非幂 N=2M+1>2^41，Y≥N，单轴素数幂和 1 的两族，用远处 p>(2Y)^95 的一次项矩阵，归一化中间特征值误差 <N^-5。准确恢复素性和两阶，(2345) 单独足够。(2346)–(2348) 支撑长至 1300ℓ(log Y)² 即排除单域的单调增改表。 (2349)–(2363) 用互不相交的两套远处素数测试，第一套给全部候选的共用移位权。误差逐行 <Y^-20，代入 T 原核或 (12) 的不舍入二次式 <Y^-11。T 等价于 (2362)，(2363) 单独足够得 (12)。 在 SHIFTWEIGHTS 同一假设下，(2365) 为真表逐行 Cauchy 估计的下界，(2372) 只用一个非零移位作价格且用标量校准。 SHIFTTOLERANCE (2623)–(2627) 的逐位舍入在距每个目标最小值 λ_N/8 内可靠，放宽至 2^21 b^6/√Y 时对给定尺度、除相对长度 ≤Y^−13 外每个 H 都存在两套同时失真的权。 TOEPLITZ (2666)–(2676) 在单轴假设下 T 与 (2668) 的有理行列式比较等价。每个 b 可任取合格舍入，单次对全表，近端不按特征值进行分裂位判别。 ANGULAR (2677) 在两族的单轴素数幂子假设下，给每个位长共用的标量重建，坏角比例 ≤1/(4b⁴)。T ⇔ (2678) ⇔ (2688)。 WITNESS 的 (2690) 对任意允许权给误差 <.484，(2701)–(2703) 总有公共有理权通过。T ⇔ (2691)，首次移位中心仅为 256Y²。 PRIMEBANDS (2714)–(2717) 在 b≥128 用首次中心 256Y² 的一次素数带代替 (2692)，V¹≤1/32 仍得误差 <.49。 MAJORITY (2722) 每个 (t,A) 单独有 >3/4 的好下标，误差 <.11，仅用 (2720) 的一次素数，L≤2^34 b^5 Y。T ⇔ (2723)。 (2988)–(2992) 给同一面板各层各轴一个 CRT 匹配；(2997) 是原 (12) 的充分条件。 ZEROBAND (4040)–(4047)，奇 d，L=ln d≥65536，0≤t_d≤.4 时的两族带符号低零点和 (4042) 逐 d 误差之加权绝对总量 <2^-1220。 TILTED (4060)–(4064)、(4068)–(4082) 的两族低零点代换，高度 9/2，全部行加权绝对误差 <2^-46，U=L^4 时未校正高幂 <2^-58。 CARDINALLIFT (4720) 的第一行用 (4726) 保留原 9/2 高度，校正的总误差小于 2^-90，无 Euler 系数输入。 (5008)–(5014) 用高度 1/2 以内两族零点，带稀疏局部校正的四列合计截断误差各小于 2^-49。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 对每次 (228) 只用 (M,u,v) 两域。 原 P-GRH-61 段适用下述条件。只用 (M,u,v)、ATOMS §2 的 (D_0r,A_0s,B_0t) 两域及 (1,1,1) 第一域。 SPHERE 只用其中 M 正奇、u,v∣M 的第一族对应域，L(M)∈[0,2M/φ(M)]。 (2283)–(2289) 用 SPHERE 开头的第一族奇 M，含 M=1。 (2293) 取第一族 M 正奇、u,v∣M 且 u∣v 或 v∣u，(2277) 的 L=0。 (2312) 只用第一族中模数为正偶数、两正奇分母可比的域。实际升级到 (12) 另须 (2322)，即 liminf Q^{32}(2^n)≤.02623338。 REMOTE 只用以下子族。对每个正奇数 $M$，令 $t=1$ 或 $t$ 为整除 $M$ 的素数正次幂。对 $(u,v)=(t,1),(1,t)$，取 $\zeta_M=\exp(2\pi i/M)$ 和正实根。数域 $\mathbb Q(\zeta_M,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_M,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。将 §6 应用到 (2229) 时，取真位置才另需原假设。 SHIFTWEIGHTS 仅对每个正奇数 M 及每对正因子 u,v|M 采用本卡开头两族的 GRH。 该篇 §§1–4 在 b≥128 的真奇模数两族，第二部分 R≥Y^24、uv≥128b。 对每个正奇数 $M$，令 $t=1$ 或 $t$ 为整除 $M$ 的素数正次幂。对 $(u,v)=(t,1),(1,t)$，取 $\zeta_M=\exp(2\pi i/M)$ 和正实根。数域 $\mathbb Q(\zeta_M,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_M,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 这是 (2668) 等价式用到的全部零点假设。b≥64，从 10^7 起。 ANGULAR 只用与 TOEPLITZ §1 相同的域。 WITNESS 只用如下子假设。对每个正奇数 $M$，令 $t=1$ 或 $t$ 为整除 $M$ 的素数正次幂。对 $(u,v)=(t,1),(1,t)$，取 $\zeta_M=\exp(2\pi i/M)$ 和正实根。数域 $\mathbb Q(\zeta_M,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 与 WITNESS §1 相同的第一族单轴子假设。 MAJORITY 只用如下假设。对 $t=1$ 和每个奇素数正次幂 $t$，取 $\zeta_t=\exp(2\pi i/t)$ 和正实根。数域 $\mathbb Q(\zeta_t)$、$\mathbb Q(\zeta_t,9^{1/t})$、$\mathbb Q(\zeta_t,25^{1/t})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 HISTORYMATCH §1 的 m 为面板任意奇素因子 ℓ 的最高幂，取两族 (m,1,1)、(m,ℓ,1)、(m,1,ℓ)，检验表满足 (2882) 等 §1.1 条件。 (4043) 只用两族 (d,d,d) 的 GRH。 (4068) 只用 (4060)–(4061) 行集的两族 (a,u,v)，a=md 奇。 只增加在 (4723)–(4724) 列出的原 GRH 子族，见 CARDINALLIFT §2.1，特别 2 取两个第一族。 HALFSTRIP 对 ([a,e],u,v) 两族用 GRH，e 按 (5001) 在 1、3、5、15 中取，a,u,v 见 (5000)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P98 (Z1)、P-GRH-03、48–49。 基线 P14 和 P93、P-GRH-48–51、55、57 及前段。 P-GRH-03、99，PRIMITIVE §2.1、§2.3。 P98 (Z2)、P205 §§1.1–1.4，(2290)–(2296)。 P-GRH-103 (869)、104 真式 (355)、03 (8)、127 FRONT §6.12 无条件前缀、P208、(2290)–(2292)。应用例另用 P-GRH-142 (2229)。 REMOTE §§2–4、(350)、(869)、P-GRH-127 的 FRONT §6.12 无条件部分。 本卡 SHIFTWEIGHTS，DYADIC (121)、SUBFIELD (492)、UNITTRACE §5、EARLY §1.2、EVENSPECTRUM §2.2。 (2350)–(2357)、P-GRH-03、TRACEFIT (355) 的真实域公式。 同卡 REMOTE (2332)–(2344)、SHIFTWEIGHTS (2361) 的核，MULTIPLICITY (869)，基线 P04 和 TARGET §§2–3。 SPLIT (8)、TRACEFIT (355) 的真域式、MULTIPLICITY (869)、SHIFTTOLERANCE (2630) 的第一域估计。 P-GRH-03 的 (2706) 在 k=2。 P-GRH-142 (2883)、P-GRH-103 (2839)、(2877)，P-GRH-47 (2996)。 (4043) 用 P-GRH-03 §§2–3、104 (355) 的真域等式和基线 P98。 (4068) 用 P-GRH-03 (6)、104 (355) 真域公式、SPHERE (2275)、FLATHEIGHT (2315) 和基线 P98。 (4720) 用 TILTED、P-GRH-103 (4700)–(4709)、TRACEFIT (355)、SPLIT (6)、SPHERE (2275)。
Proof location (section numbers of this report): SPECTRUM.md §§1–3。 SPECTRUM.md §4。 SPHERE.md §§1–5。 LINEARSPECTRUM §§1–4。 COMPARABLE §§1–5。 FLATHEIGHT §§1–7。 REMOTE.md §§1–6。 SHIFTWEIGHTS.md §§1–5。 CAUCHYSHIFT §§1–5。 SHIFTTOLERANCE §§1–4。 TOEPLITZ.md §§1–4。 ANGULAR.md §§1–4。 WITNESS.md §§1–5。 PRIMEBANDS.md §§1–3。 MAJORITY.md §§1–3。 HISTORYMATCH.md §§1、3。 ZEROBAND §§1–2、4。 TILTED §§1、3–5、7。 CARDINALLIFT §§2–4。 HALFSTRIP §§1–2。
Most fragile step: 只按与模数互素的 cyclotomic 部分判断可能混入的素数幂，随后消掉每个分歧底数至多一个候选。积分调主项时保留 s=0。 模型差在未收前缀有相反符号，所有 R、P 和 B 必须用整类，且只交换非负项。 (2277) 先平方根表再取导，(2281) 要同时估 s 与 s−1 的圆盘。 (2314) 配对先处理惯性群中的平移，再作模数整倍放大，保留真幂。 按 (869) 数相减后的不同纵坐标，(2343) 对整个正交组只增 R 一倍，极点只占两个秩。 每幂要先按两域的次数归一化取差，才可删掉未分歧的二次幂。 (4062) 对平滑测度先乘倾斜因子并归一，使 Fourier 变换在实轴取值；(4075) 保留 b,t,d 的不同幂次。
Numerical checks done (what, code location, result): code/spectral.py 反查 16382 个候选、115 个异位项、346 个大例、26 个权的归一化区间。没有数值求零。 code/joint_zeros.py 核 11046 颗素数的符号及 4869 个形式阶对上四种算术身份，人工加噪声核舍入和误差界。 sphere.py 精确核常数、1089 个球面矩、4290 个积分和 619 个分歧候选；spheretest.py 另作六次高精度诊断。 linearspectrum.py 有理数：全 21467 对及 366 个复原点，六个截断的 (2282) 正部上端至 .027670150644。 cmpverify.py 直接差分 68239 个因子对，39662 个系数按预期为零。 flatheight.py 27012 个交换子检查，10950 个圆分系数，1175 个根式分裂检验，2593 条路径三组。lowbeta.py 另对 m=4 作 mpmath 诊断，差 <.00000173。 code/remote.py 16288 个局部系数、11720 个分母。remotematrix.py 290 个秩试验，remotetoy.py 四次小域移位诊断相差均小于 .000093。 code/shiftweights.py 8773 个矩形反演界、19589 个阶还原格；code/shiftsim.py 48 组矩阵计价。 code/cauchyshift.py，5371 颗小素数，另 540 条有理信号与 120 个价格，均通过。 shifttolerance.py 核 (2638) 共 64 个分量和 4471 颗的局部关系。 code/tdet.py 核 961 个 b、12 组滤子、659 个近端候选的 22087 个标量行和三组非交换矩阵，全部通过。 code/angular.py 复查 270 次符号与消极点、45 个循环行列式、6360 个开弧。 code/witness.py 复核 189 份权、169200 个幂次和 332 颗惰性素数的 2088 个幂层。 code/primebands.py 核 3588 组余量、49999 个奇模数和 110 个主项系数合并。 code/majority.py 核 5382 组参数、12780 个开弧、38506 个误差端点读数和 634 颗真素数两阶。 code/historymatch.py 验 47616 对，含 29760 对不同深度。 code/zeroband.py 分数核对 405 组卷积、73956 组 Euler 项和高度、尾和不等式。 code/tilted.py 对照 561 个混合矩、136 个相消系数、33096 个 Euler 项和 2587 组奇模根数。 code/cardinallift.py 核 2089 次放大和 39736 个幂次，(4740) 末个上界乘 2^90 得 10537/16384。
What this does NOT show: 单颗舍入不提供各模数之间的相消。 给定谱的算术检验仍未证。没有实际求大判别式域的零点。 (2283) 未证，有限数据未测真零点。 (2345) 未证明，(2348) 不给真表跨域费用。 (2362) 的右边与 (2363) 仍未证，不允许把两套输入的符号当作独立。 (2365) 不是 T 下界，(2372) 仍需估计极值之差。 未对以同一权先作有号差分的结果给出否定。 未估出真实 (2668) 的比值。 (2678) 读数与乘积没有可行的桥段复杂度。 (2690) 总可过，不保证价格界。 (2723) 仍要控制同 top 的联合出现。 (2997) 本身尚未证明，不能把改过的价格当成真表价格。 未计算真零点，不控制正部总和。 没有对真零点或大整数环作数值求值。
Inputs still missing for the target: (231) 的带符号和上界或 (220)。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 分析能否统一控制联合和，在单格检验上先核对原生数据。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-62
Lane / sub-task / target: A / 单格残余的范围 / N-COND
Headline (one sentence): (226) 的实数表上，D≥2^96 且 C<2^20 的部分严格小于 3.28·10^−11，另有四段总计小于 .000990。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): NEEDLE §1 的范围表和 (233)。按 (219) 的已定义系数取值，仅评价单格必要检验中的子和。
Hypotheses / conditions (verbatim): 无 GRH 假设。只取真实惰性素数、共同阶 D=3^i 5^k 7^l，i≥20、k,l≥1，(219) 的 Q≥30001、任意许可面板与固定 parity。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P135 经 P-GRH-13，P-GRH-42、54、57、58 的系数定义与有限界。
Proof location (section numbers of this report): NEEDLE.md §§1.1–1.3。
Most fragile step: 先在最后不受截断的 7 指数上补尾，再在 5 指数上补尾。非零总计须含 2/C 项。
Numerical checks done (what, code location, result): code/needle.py，三个指数各 320 个几何分支，有理端点均通过，四行上界之和小于 .000990。
What this does NOT show: 未核整个单格，更不推出 (220)。
Inputs still missing for the target: 该单格中的大 C、较小共同阶和其它各格的联合上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 先核 D<2^96 的全部 C<2^20 候选，以及若干小 D 族的无 C 截断证书。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-63
Lane / sub-task / target: A / 联合检验的量级 / N-COND
Headline (one sentence): 在共同截断和已校准的模型中，双侧偏差范数估计约 .00898，大 C 频率加倍时约 .01056。
Claim type: HEURISTIC
Polarity: NEUTRAL
Exact statement(s): GRH §9，165120000 个样本，N>2^38、300001<D<2^300、q≤10^8 的两端同范围，Γ 按 (173)。无解析、有限面板或增长扣除。
Hypotheses / conditions (verbatim): 抽样模型不作为 GRH 的推论。模型端用独立 Euler 局部亏阶和边际频率 G(D)/C²，真实小 C 以 GMP probable prime 后的实际幂同余计。异候选按边际相乘，同一 N 的不同阶互斥。各项如 GRH §9.2。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P209 (W2)，P-GRH-02、40、42、46、48–51、57。
Proof location (section numbers of this report): GRH.md §9，给出模型与复查，无证明声称。
Most fragile step: 三项相减的抽样方差和大 C 高重数共现，不受单次频率加倍保证。
Numerical checks done (what, code location, result): code/residual.sh，6624 行批次结果，(m,t,ρ)=(0,2,.996) 平方量 .00008067664，批间 SE .00000869730。
What this does NOT show: 没有证明 (220)，没有给未采区域或极端共现的上界。
Inputs still missing for the target: 完整偏差的算术上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 直接用可核验的共同阶代替更大一段的条件模拟，核对真实截断。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-65
Lane / sub-task / target: A / 保留原价的主项交叉 / N-COND
Headline (one sentence): 给定 (224) 的余量，(235) 只在混合项上需要前缀投影，前缀内部可继续用原价。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): [65] MIXED §1 的 (234)–(235)。$P$ 的投影范数取 $h_0$，内部统一上界取 $y\le h_0$；交叉用 $c$。另有原核逐项下界和逐项上界，不以 (12) 投影作原核上界。 [66] MIXED §2 的 (236)–(238)，支撑 $q<2^{18}$，窗口起点 38 或 39。仅为形式主项，不在此使用实际分裂估计。
Hypotheses / conditions (verbatim): [65] 无 GRH 假设。固定原 schedule 及任意全体历史、相同目标。每个有限剩余子面板满足 MIXED §1.2 的最小值不等式，(184) 成立，所有上界非负。对前缀任意部分使用同一内部上界。 [66] 无 GRH 假设。按 (197) 的校准 Euler 权，$e$ 只含小于 $q$ 的奇素因子，模型取 $N>2^J,D>300001$，价格用 (173)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): [65] 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT (4)、(9)、P209 (W2) 和 P-GRH-40、42、47。 [66] 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P209 (W2)，P-GRH-40、42、48、49、50 §2 的有限递推、65。
Proof location (section numbers of this report): [65] MIXED.md §§1.1–1.3。 [66] MIXED.md §§2.1–2.3。
Most fragile step: [65] 只对 $1-\lambda$ 部分用界 5，剩余投影价格必须含 $2d\langle v+B,u/d\rangle$。 [66] 抽走 e 后，正指数的 w_ℓ 不能再乘一次；恢复时 (1+z)/(1+w_ℓ z) 对 z 递减。
Numerical checks done (what, code location, result): [65] code/cost39.py 和 code/mixcheck.py，40920 个有序项、两个实窗、1024 组非负向量、11264 次有理比较。 [66] code/mixed.py direct 按每项上整核 40704 个 D、62 格、两个 J；test 独立核 22999 个局部因子和四列整数。
What this does NOT show: [65] 尚未核实 (224)，也未证明 (235) 对给定主项一定优于 (221)。 [66] 主项的上界不约束真实样本的带符号和。
Inputs still missing for the target: [65] 实际混合价格和真标签余量。 [66] 混合全表、真实余项界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用校准 Euler 积逐格上界计算前缀与中心的内积。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-67
Lane / sub-task / target: A / 真实单格、完整小 C / N-COND
Headline (one sentence): (226) 中不限 D 的全部 C<2^20 项小于 3.2801·10^−11。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): NEEDLE (239)，使用 (233) 的解析无穷尾。有限区间的所有认证标签共 318 颗，收过 20 颗，剩余 298 颗按 Γ/D 计。
Hypotheses / conditions (verbatim): 无 GRH 假设。按 (218) 或同样包含 (38,54,127,3,31) 的 (220) 实例，取 q=7、3^20·5∣D 的惰性素数，b_p 如 (219)，固定任意 parity。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 fibrekit，P-GRH-42、53、57、58、62、64。
Proof location (section numbers of this report): NEEDLE.md §§2.1–2.2。
Most fragile step: 已收面板与前缀的排除、共同阶须在每个素因子上均达到 D。
Numerical checks done (what, code location, result): code/needle.sh 及 code/needle.py，2065170432 个候选，562448506 次预筛后检查，另有 935936 个不预筛的子表检验。
What this does NOT show: C≥2^20 仍有未付部分，未得整个 (226) 或 (220)。
Inputs still missing for the target: 大 C 及其它共同约数格的联合偏差。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 引入直接核验更大 C 的抽样，检验模型的高重数假设。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-68
Lane / sub-task / target: A / 更宽的 (220) 余量 / N-COND
Headline (one sentence): 保留第一面板，Q=30001 或 100001 的 (220) 允许误差分别增至 .0337 或 .0330。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): MIXED §3.2 的任一 (220) 在以下假设下足够推出原 (12) 的新集范数 <.2。确切分组和两个平方见 (240) 和表。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 在 (215) 限 ALLOWANCE §1.1，(203) 限 ATOMS §2 的 (D_0 r,A_0 s,B_0 t) 两域，(121) 限 (1,1,1) 第一域。另要求 (220) 的相应一行，未证。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 D-CRIT (12)，P-GRH-47、50–51、53、55–57、59、65–66。
Proof location (section numbers of this report): MIXED.md §§3.1–3.2。
Most fragile step: (224) 的同一 λ 用于每组，扣掉的面板内模型只能随 (205) 恢复一次，单向交叉要乘 2。
Numerical checks done (what, code location, result): code/jointprice.py first，66097611 个标签及解析部分合成，两个上界分别为 .199987388930、.199970587635。
What this does NOT show: 没有证明 (220)，也未把原门槛抬高。
Inputs still missing for the target: 仅一行 (220)。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 扩展实算交叉，进一步估计联合偏差。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-70
Lane / sub-task / target: A / 大 top 校准费用 / N-COND
Headline (one sentence): 对数分母与两端大素因子的数目一起保留后，(198) 校准版的总范数上界降到 .078012252。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): DAMP (241)，大 top 部分 <.012953644，仍只计形式模型。小 top 和 $R^\dagger$ 的费用沿用 (198)。 BRIDGEMODEL (1808)–(1820)。确定中心半径 .066852305。在下述随机表中 (1788) 超过 .094195 的概率 <.000315，两个抽样截断合计遗漏平方费用 >.000209 的概率 <.001735。 同一随机表取 (1821)–(1823) 权，(1824) 失败概率 <.000178，(1826) 失败概率 <.00025454。 同一随机表中 (1849) 失败概率小于 .000252351。 同一校准随机表内 (1860) 失败概率 <.000252351，(1873) 控制单行重复。 同一独立模型下 (2145) 两个无穷段失败概率分别 <.000436、.000372，第二种与 (1817) 有限段合计 <.000625。 (2160) 及 (1817) 给独立模型 (2147) 失败概率 <.0002531。 同一模型上的 (2165) 用小阶逆幂和，两个无穷段条件至少一处失败的概率 <2^-145。 (2177) 给桥段扣除近对后与 S_* 的模型失败率 <.001261。 同一模型在 (2182) 的失败概率 <.008602331，限模型内，(2188)。 (2201) 模型的无穷段向量平方范数期望 <5.8·10^-14，(2193) 失效概率 ≤.001231406726。 (2218) 全部窗不截断的模型 Γ 平方价均值 ≤.004552321，方差 ≤3.176615·10^−9，清单 II 一倍阈值任一 c 不通过的概率 <.0000092。 CMPMEAN (2297)–(2307)、CMPVAR (2308)–(2311)，可比分母判据在全尾独立行表的费用均值 ≤.014876873401488823，超过 .026233379 的概率 ≤.001573936857。 六段全算 (2324) 把同一概率上界降至 .001021273271。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 只用 (1,1,1) 第一域 $\zeta_{\mathbb Q}$ 的 RH，位置在 (121)。 概率结论的对象为任意奇数 $M\ge2^{40}$ 以 $L(M)/\log(2M+1)$ 保留行，$L$ 如 (194)，每个保留行用阶 $M$ 循环群中两个独立均匀元素的阶，不同行独立。有限段 $D\le300001$ 行取 0，其余按 (1808)，$R_*$ 为 (1788) 以保留行代入 (1784) 的第二项，使用 (1808) 前的约定。 模型变量取 BRIDGEMODEL §1.1 的独立行与条件独立均匀元素，用随机 S_j^* 代替 (1821)，其余按 (1822)–(1826)。 BRIDGEMODEL §1.1 的独立留行和行内两个均匀元素，有限与无穷段都只限该模型。 BRIDGEMODEL §1.1 的独立行，M>2^255 按 (2190) 取子集，D≤300001 的向量始终为零。 BRIDGEMODEL §1.1 独立模型，未留者和 D≤300001 取零，标志可任取。第一族 (1,1,1) 的 RH。 (2311) 只按 BRIDGEMODEL §1.1 在全部奇 M≥2^40 独立留行及取两独立均匀循环群元素，不用上端，删掉完全幂也可，所用 RH 同上。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P209 (W2)，P-GRH-30、49–50。 P-GRH-126 的 ABOVEWINDOW (1803)。 (1816)、(1817) 与 (1832) 的主项上界。 (1810)、(1817)、(2194)，(121) 在此仅第一族 (1,1,1)。 (1808)–(1815)、(2290)–(2294)。
Proof location (section numbers of this report): DAMP.md §§1.1–1.4。 BRIDGEMODEL §§1–4。 THREECOLORS §7。 QUARTERWEIGHT §5.1。 BEYOND §§5–6。 ORDERFOURTH.md §§5–6。 TWINCAP §§5–6。 INVERSE §3。 NEARGCD §4。 SHAREDPART §5。 CELLBUDGET.md §§5–6。 UNIONCAP §3.2。 CMPMEAN §§1–7、CMPVAR §§1–5。
Most fragile step: 先收顶层再更新低位，额外素数在两轴上的分配分别计数；只对非增包络向下取位移。
Numerical checks done (what, code location, result): code/damp.py test、report，独立小表 91 阶、20390 个素数，正式递推 1001 阶、22999 个小素数、3934809 个较大素数。 BRIDGEMODEL §5 的 1201 阶格和两种 1 维定点递推，另有 2749 个小群联合结果全枚举。 code/threecolors.py 的 model uppers 行。 quarterweight.py 得无穷段模型内失败概率 <.000000022。 beyond.py 验 128 因子矩、逐窗概率比较所用端点和总价上界。 code/orderfourth.py 以有理数核 (2146) 后各项。 twincap.py 核截尾、方差和单侧概率。 code/inverse.py 核首项与二次矩。 code/neargcd.py 重算。 sharedlimits.txt 的 same 105 行。 cellmodel.py 乘四个 Euler 积并用有理数界核 (2204)。 unioncheck.py 得概率上界 .000009164955。 cmpwave.py、cmptail.py、cmpbound.py、cmpvar.py 的五段与无限尾，100 个小群核 1305392 对，算子 18 个正幂截断。 第 5 表 5313 个顶层的上整值及 cmpbound、cmpvar 全部重加见 CMPMEAN §7.2。
What this does NOT show: 未估计真标签相对模型的偏差。 真实素数行不具备所假设的行间独立性。
Inputs still missing for the target: (220) 或阶计数的正偏差上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 接入 (240) 并把剩余量化为逐共同阶的有限有理检验。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-71
Lane / sub-task / target: A / 以有理数计逐阶正偏差 / N-COND
Headline (one sentence): 在指定 GRH 下，只要每个二进上端的 (244) 在 Q=30001 时以 .0478 成立，即有 (12)。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): RATIONAL (242)–(245)，或 Q=100001、.0471。输入每行有限，只用整数和有理数。与极限正部平方和界等价。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 只用 (1,1,1) 第一域的 $\zeta_{\mathbb Q}$，位置在 (121)。另要求 (244) 的相应一行，未证。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT (12)，P-GRH-42、50、56、59、65–66、68、70。
Proof location (section numbers of this report): RATIONAL.md §§1.1–1.5。
Most fragile step: 正部按格取，活跃格总权与逐格截断损失必须同时控制；(240) 混合组仍须用 h 而非 y 付误差。
Numerical checks done (what, code location, result): code/orderprice.py rational、code/rational_fee.py。450089878 行混合收据，两行上界 .199988750948、.199986166072，另核 29913 项小例。
What this does NOT show: 没有推导 (244) 或 T；此简化同时撤掉了短轴删项。
Inputs still missing for the target: 两行任一行的 (244)。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 区分一次和可付的稀疏误差与二次偏差，再检验单格必要条件。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-73
Lane / sub-task / target: A / 不截顶损失的单阶检验 / N-COND
Headline (one sentence): 一批对 (12) 任意便宜的孤立改动可以把有理版的单格残差范数推过 .424。
Claim type: CONDITIONAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): RATIONAL (246)–(247) 为原生必要条件。§2.2 是同时保留指定分裂数值约束的形式表，改变一批的截顶一次和 <24/√D，该批的实际历史平方价 <5/√D。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 仅构造形式表时使用，(24) 中 (Dm,u,v) 两域及 (3)、(23)、(201)、(203) 中和 P-GRH-58 相同的两域。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT (4)、(9)，P-GRH-08–09、58、62、67、71。
Proof location (section numbers of this report): RATIONAL.md §§2.1–2.3。
Most fragile step: 比较同一批在任意共同历史中的费用，未假定改动历史后旧活动的费用不变。
Numerical checks done (what, code location, result): code/spike.py，588 个指数对及 317 个高端标签。e=5·3^20、C<2^20 的实际子和 <3.60659·10^−11。
What this does NOT show: 不是固定底数的反例，也没有证明 GRH 与 (244) 逻辑独立。
Inputs still missing for the target: 需要固定底数的算术集中控制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对 (244) 以共同阶为单位截顶，并保留 (215) 的已付范围。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-74
Lane / sub-task / target: A / 保留截顶的有理数检验 / N-COND
Headline (one sentence): 在指定 GRH 下，逐格分段二次式的 (249) 只需 .0462 余量即可推出原 (12)。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): [74] CLIP (248)–(252)。用 G 版、Q=30001，或 §1.1 任一整行；孤立 √D 改动的增量趋零，原 P-GRH-58 多阶表仍可超支。 [78] RAYCAP (266)–(268)，G 或 U 的整行，验每个 n≥38 的有限有理检验。
Hypotheses / conditions (verbatim): [74] 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 在 (215) 只用 ALLOWANCE §1.1 的各域，(121) 用 (1,1,1) 第一域。方法限制部分构造用 P-GRH-73 中同一批域。归约另要求 (249) 的相应整行，未证。 [78] 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 (121) 用 (1,1,1) 的第一域，G 版另在 (215) 用 ALLOWANCE §1.1 各行。归约还要求 (267) 的一整行，未证。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): [74] 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT (12)，P-GRH-47、55、58、68、70–71、73。 [78] 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §10，P-GRH-47、54–55、65–66、68、71、74、77。
Proof location (section numbers of this report): [74] CLIP.md §§1.1–2.3。 [78] RAYCAP.md §§3–4。
Most fragile step: [74] 逐格上界放宽真价一次；有限上端的截断误差须在取单格最大值之后仍然一致。 [78] 单个命中点可以在三个份额间分开；同一点多个零标签共享最大值，非零标签的份额仍要另付一次。
Numerical checks done (what, code location, result): [74] code/clip.py test 与 price。2500 个分段式、3 个转折测试、803 个标签与 33 个向量；G 版前两价 .199985065993、.199982479947。 [78] code/raycap.py 的真实 112 次比较，价格常数与 CLIP 表相同；两处网格向下取整只增加一次和。
What this does NOT show: [74] 尚未控制真表多格联合集中，未证明 (249)。 [78] 未给出全部真实阶上的 (267)。
Inputs still missing for the target: [74] (249) 的一整行或对应 (251) 的第一式左侧不超过 δ。 [78] 任一组 (267) 的全截断上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 核查有限截断和各 top 组的真偏差，用完整前缀重算余量。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-75
Lane / sub-task / target: A / 从原 GRH 传递到混合方向 / N-COND
Headline (one sentence): 任意奇次混合幂系统的零点条件可由原假设传递，指定方向有显式双侧主项和误差。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): SUBFIELD (253)–(256)，含三角形窗。正奇 m、t|m，任意 W≤(Z/t)² 和循环 L，主项按 φ(|L|)/t² 分配。还可用 (492) 的任意实子区间双侧误差 40√X(log X)²，log X≥27。 RADIALBLIND (3298)–(3299) 的全部单素数中心化检验，m 奇，ℓ|m，三角形窗或锐截。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 对每个 m,t 只用 (m,u,u)、u|t 的相应一族或两族。 (3298) 只需两族 (m,u,u)，u=1 或 ℓ。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P26 (L1)、P98 (Z1)–(Z2)、P205 (F1)–(F3)，P-GRH-03、08、38、51。
Proof location (section numbers of this report): SUBFIELD.md §§1–5。 RADIALBLIND.md §1。
Most fragile step: (254) 在坏素数删项后要比较带内零点重数，双重归纳靠指数严格下降或同指数时群阶严格上升。
Numerical checks done (what, code location, result): code/subfield.py，571 子群，572900 次局部系数，106 格整数迹判别式，10164 个小窗，7278 项方向反演。code/sharpwindow.py 的 39240 个区间比较通过。
What this does NOT show: 指定投影不能恢复完整的共同指标或同轮广义二阶矩。
Inputs still missing for the target: 跨很多模数的同轮质量控制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 保留真实方向和全部无粗因子的幂检验，检验该方法是否仍有障碍。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-76
Lane / sub-task / target: A / 混合分裂检验是否足以控制原并集 / N-COND
Headline (one sentence): 形式表可保留投影的完整真实方向、混合分裂界、右半平面零极点和短混合高度，仍在任意原历史上超支。
Claim type: CONDITIONAL
Polarity: NEGATIVE (against a method)
Exact statement(s): DIRECTIONS §1 四条同时成立，无限多个 V≥10^60 的窗，每窗有限标签 (257) 的平方费用 >.10249。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 只对真实数据，筛用 (Dd,u,u)、u|D 两域，逐模数用 SUBFIELD §§1–3 的两族，扣款用 (1,1,1) 第一域及 ATOMS §2 的两域。局部可取同时依赖于 p 的同一个指数，仍固定 parity 10 和零 targets。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §3、P55 (D2)、P98–99，P-GRH-08–09、51、58、74、75。
Proof location (section numbers of this report): DIRECTIONS.md §§1–7。
Most fragile step: (259) 留出低位自由度以支付混合高度；真实向量方向与各阶的定义只在保留的直因子上相同。
Numerical checks done (what, code location, result): code/directions.py 的 405000 个筛组合，432 个真实素数改动，529200 个解，152064 个局部次数检验，均通过。
What this does NOT show: 形式表不保留原函数方程、原幂同余或全多项式次数小上界，不能判定 GRH 的逻辑蕴涵或反驳 (N)。
Inputs still missing for the target: 结合真实全局恒等式的同轮联合估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查 (249) 若再给全部次数上界还有哪些缺口，区别原历史与截顶上界。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-77
Lane / sub-task / target: A / 在同一轮按方向计零目标并集 / N-COND
Headline (one sentence): 给定单块密度上界后，逆序分数上尾平均给加权零线并集的最优上界，投影重数给近线性的替代。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): RAYCAP (262)–(265)，完整顺序和任意固定 parity，允许两轴不等和非原始坐标。TOPLINES (758)–(772) 对 b=1,…,8 各选至多 2^b 个方向，按 (759)、(765)、(768) 和直接分支同时支付零型，另加 (768) 的 t=1，合计原 (12) 范数 <2^−39。可从同轮见证对中逐行剔除 (774) 上界所容纳的部分，(775)、(778) 给出额外平方价上界。 ZEROMASK (5661)–(5670) 任意同一面板中零格子表的三个逆序上界及其有限极值算法。 (6107)–(6108) 可沿同一后继树分别估计有符号二次型与非负线性费用，任意逐行实价均可返还。
Hypotheses / conditions (verbatim): 原 schedule C，低位每块的条件密度不超过 I(ℓ)，本轮取 Haar；同一有限面板，所有 targets 固定。对 (768) 另限首次越线及其之前的整轮，用原 (12) 新旧全部转移及 (767)。无 GRH 输入。 (5661)–(5670) 限 w_i∈[0,1]、完整历史的非负零指派，(5665) 仅用于实际实现或 (5672) 加强。 保留 (6105)，行价按定义域返还，先前新旧历史相同。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §§2–4、9.9–10、P26 (L1)、P321 (A1)，P-GRH-47。
Proof location (section numbers of this report): RAYCAP.md §§1–2、4，TOPLINES.md §§1–7，TOPPAIR.md §§1–2、5.1。 ZEROMASK §§1–3。 TRANSPORT §3。
Most fragile step: (263) 必须先在整块的实际深度约去公因子；只对各单块密度约束的放宽类证明最优。(772) 先按进入本轮前的值分段，不能对已条件化的路径套用 (767)。
Numerical checks done (what, code location, result): code/raycap.py，63 个尾概率表，220 个投影最大值，112 个实际历史，28 组直接整环面和方向树相同。toplines.py、topcert.cjs 的 1904 个整数门槛全部通过，b=1 时最大正向门槛 1889。topverify.js 对 291 颗实际素数验证 4356048 个方向同余，核 371259 个三线交、117649 个逐行省略界及 705894 个下降乘积。 zeromasktest.py 在 800 张有理价格表比较 37087 个顶点和 5230 个排序点。 P-GRH-84 (6113)。
What this does NOT show: 该最坏核不必由原 targets 实现，不能仅凭某个放宽价格高推出原价高。
Inputs still missing for the target: 把此价格同时用于零和非零标签的证明。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 给候选保留单独的最小非零费用，接入投影超额。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-79
Lane / sub-task / target: A / 同一新集在首次达到前对历史的约束 / N-COND
Headline (one sentence): 以新集首次到达原门槛截断，通过所有早期核的平方费用约束，可以一次估计整个面板的加权方向价。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): HISTORY (269)–(272)，$r_\ell$ 用完整的实际前缀，(270) 是有限有理运算。
Hypotheses / conditions (verbatim): 有限新旧面板、原 schedule C、任一固定 parity 与逐颗固定 targets。若真实新集范数至少 1/5，截在累计平方价首次达到 1/25 的轮末。无 GRH 输入。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §§2–4、9.1、10，P-GRH-77。
Proof location (section numbers of this report): HISTORY.md §§1、3。
Most fragile step: 奖励用本轮均匀平均，传至未来才读实际核；从首次达到的这一轮起用均匀核延伸。
Numerical checks done (what, code location, result): code/flowcap.py 的 1285 个插值点、120 个最大值、64 次实际能量比较和四条长链，均通过。
What this does NOT show: 真实算术中没有统一的逐块 .51 限制；(272) 只为有该限制的子问题。
Inputs still missing for the target: 与其它方向及非零价合用的精确余量。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 代入 P-GRH-78 的最小化。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-80
Lane / sub-task / target: A / 对所有真实方向共用一个历史扣款 / N-COND
Headline (one sentence): 指定 GRH 下，单一有理算术命题 (274) 足以推出原 (12)，且被同参数 (267) 蕴涵。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): HISTORY (273)–(274)，CLIP §1.1 中任意一整行，原新集平方价 <.04。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 逐域使用点同 P-GRH-78。另需 (274) 的一整行，未证。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §10，P-GRH-65–66、68、71、74、77–79。
Proof location (section numbers of this report): HISTORY.md §§2–3。
Most fragile step: 原完整面板截断在首次达到的轮末后不改变较早条件概率；权重向下、惩罚系数向上取整。
Numerical checks done (what, code location, result): code/flowcap.py 的 64 次实际比较中，按同预算 21 次严格改进，连续到有理网格的增量见 HISTORY §2。
What this does NOT show: 未估计全部素数算出的 (274) 左边。
Inputs still missing for the target: 真实方向、阶和素数的联合算术限制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验包含多素因子的大阶上能否给严格改进。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-81
Lane / sub-task / target: A / 检验能否由联合次数和逐域估计推到 (12) / N-COND
Headline (one sentence): 保留所有扭点多项式的次数小上界、完整投影、右半平面零极点和混合分裂估计后，实际逐行核仍可在形式表上无限超支。
Claim type: CONDITIONAL
Polarity: NEGATIVE (against a method)
Exact statement(s): REPEATED §§1–6，(275)–(279) 同时成立；任意给定有界前缀后实际原核平方价 >.13F，形式表 (274) 四行均破坏。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 对真实数据选模数用 (1,1,1) 两域，筛用 (Dd,u,u)、u|D 两域，各 (255)–(256) 用 SUBFIELD §1.4 所列两族，参照用 (1,1,1) 第一域。形式信息类允许每处 3、5 同升到依赖 p 的正整数次幂，面板量词限 §1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §3、P55 (D2)、P92、P98–99；P-GRH-08–09、58、74–80。
Proof location (section numbers of this report): REPEATED.md §§1–7。
Most fragile step: N_D/φ(D) 求和必须包括全部先出现的轮次。只有已固定的低位事件的概率能保留，不对不同 q 的命中并集使用下界加法。
Numerical checks done (what, code location, result): code/repeated.sh 50 9 和 code/repeated.py，73008 颗互异素数逐个验幂、阶和投影，真实核平方价 1.1070283961，均匀核为 .5982987360，均在改动后计算。
What this does NOT show: 未保留完整函数方程和原整数幂同余；不能证明真实 GRH 不蕴涵 T 或 (N)。没有给出覆盖。
Inputs still missing for the target: 同时约束多轮的原生算术，例如 (274) 的一整行。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查 (274) 的真实候选和最适合利用原局部等式的范围。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-82
Lane / sub-task / target: A / 三段真实候选及校准偏差 / N-COND
Headline (one sentence): 三个受限面板上，扣 (205) 后的正偏差范数依次小于 .000118443、.000844845、.001886654。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): [52] 37≤q≤97 的受限面板含 44054970 颗真素数，原 (12) 范数 <.003825075。NATIVE (174) 的 (l,b,c,q₁,q₂)=(38,52,63,37,97)，(175) 三个区间见 §4。任意固定 targets、任一共同历史和有限子集。 [53] q≤31 的同一真素数面板按 .996 倍的同范围单位校准中心计，只须额外支付不到 .000118443。NATIVE §§5.1–5.2 的三组区间。相对 (205) 的正偏差范数在 q=3 为零，在 5≤q≤31 小于 .000118443。 [69] 37–97 的第一份面板扣 (205) 后，正偏差范数小于 .000844845。NATIVE §5.3 三个整数区间，面板 (38,52,63,37,97) 共有 44054970 颗真素数。 [82] 第三个面板有 79692407 颗，扣 (205) 后正偏差范数小于 .001886654。NATIVE §5.4 的三个整数区间，面板 $(38,44,7,101,241)$。
Hypotheses / conditions (verbatim): [52] 原 schedule C。p≡3 mod 4 为素数，p>2^38，D=[ord_p 9,ord_p 25]<2^52，C=(p−1)/(2D)≤63，37≤P⁺(D)≤97。 [53] (174) 以 (l,b,c,q₁,q₂)=(38,54,127,3,31) 定义，真质量用 (173)，参照含同范围合数候选，单价为 1，仅用 (205) 显式数值。不要求 GRH。 [69] 面板本身无 GRH 假设。按 (174)、(205) 取 $.996$ 倍的指定校准质量，不把估计中的 R/P 用在面板内。 [82] $2^{38}<p,\ D<2^{44},\ C\le7,\ 101\le q\le241$，按 (174)、(205) 取指定校准质量的 .996 倍。无 GRH 假设。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 fibrekit、D-CRIT §§2–6、10，P-GRH-39–40、42–43、48–49 的算术部分。连入混合判据时另需 P-GRH-68 的完整假设。
Proof location (section numbers of this report): NATIVE.md §§1–2、4–5。
Most fragile step: 候选表含同范围合数，实际质量只能计惰性素数。先保持各自的 D、C、q 端点，再作逐格比较和上整。
Numerical checks done (what, code location, result): [52] code/native.cpp 枚举 389027103 个 D 和 12384622456 个候选，code/native.py 按 2^160 还原并核完整 top 列表。大于单位价的有 7506 颗。 [53] code/panel.py 校验 3392 个对数格和 1802 个小表约数格，再核 10 行公共列和三项有理总计。 [69] code/panel.sh、code/panel.py，3392 个对数桶和 14 个公共行，输出上端 713762896188·10^−18。 [82] code/panel.sh、code/panel.py，3392 个对数桶，正部平方和上端 3559461722920·10^−18。
What this does NOT show: 面板外的正偏差及后续价格不由这些数字控制。
Inputs still missing for the target: 其它候选的总费用。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对照全部前缀的 (240) 份额。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-83
Lane / sub-task / target: A / 共同阶分段的全指标检验 / T
Headline (one sentence): 不限制 C 排除了小 top、有限共同阶的全部前缀外惰性素数，最远到 2^24。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): [64] 300001<D≤2^20、q≤97 时，全部惰性素数只有 2758 颗，p≤866745331，不限 C。COMPLETE §1 表，含小表的第二实现检验。以上共同阶在 (1) 中不贡献 R_N 标签。 [72] q≤31、300001<D≤2^22 的惰性素数全部 ≤2871284599。COMPLETE §2，新增 3672 个阶，不限 C；这些阶上有 836 颗惰性素数。 [83] 在 3–13 的 top 上，全 C 的检查连续接到共同阶 2^24。$300001<D\le2^{24},\ q\le13$ 的惰性素数一律 $p\le4\cdot10^9$。新段 $2^{22}<D\le2^{24}$ 有 121 颗，最大 342897787。 HGFLOOR §§1–2.4，p>2^39 时 hg≥2^27，全 top。
Hypotheses / conditions (verbatim): [64] 无 GRH 假设。D=[ord_p 9,ord_p 25]，q 为 D 的最大素因子，p>3 为 3 mod 4 素数。 [72] 无其它假设，D 是两阶最小公倍数，q 为其最大素因子。 [83] $D=[\operatorname{ord}_p9,\operatorname{ord}_p25]$，$q=P^+(D)$，$p>3$ 且 $p\equiv3\bmod4$。不使用 GRH。 h=ord_p 9，g=ord_p 25，p 为 3 mod 4 素数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P93 §6 及 fibrekit，素性用整除证书。
Proof location (section numbers of this report): COMPLETE.md §§1–3，衔接点在 CORRIDOR §2。 HGFLOOR.md (1599)–(1600) 全部 1≤u≤11585。 HGFLOOR §2.5。
Most fragile step: 需饱和去除非原生因子，并复核全部余数的素性、完整分解和实际共同阶。
Numerical checks done (what, code location, result): [64] code/complete.sh 与 code/complete.py，两张表 1190、12924 个 D，小表另核 10^5 内 391 颗。 [72] code/complete.sh 与 code/complete.py，970 个非空余数逐个分解，fibrekit 核两阶。 [83] code/complete.sh、code/complete.py，495 个 D，144 个非空余数，全部素因子逐一核共同阶。 code/hgfloor.sh、code/hgverify.py，小表支撑 195 项及实素数 120 颗全过，12 批 96 个超限余数全部拆成小因子，见 hgfinal.txt。 HGFLOOR §2.5 另用 hgfull.cpp 无压缩遍历 655441711 个指数，20035 个余数含空行均与原压缩表一致。
What this does NOT show: 不涉及上述共同阶和已核阶积区间之外的素数。
Inputs still missing for the target: 高位余段的统一算术付款。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在有限层实际运行截断 C 的枚举，远端按 (280)–(281)。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-84
Lane / sub-task / target: A / 同一前缀的分段与全表 / T
Headline (one sentence): 按原 (9) 从 2^34 接到 2^39，P211 尚余 .034158390296083964。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): [04] 将精确阶标签从四十亿扩展到 2^34，并核对所有旧记录和两颗越界素数。381138900 个标签，64194504 个 top，同轮有序项总数 3809080508036，最大轮 85017 人。 [12] 2^38 以内共有 5432816255 条新集标签，最小 24 轮相对 P211 前缀新增不足 0.000378529830。BRIDGE §4 两表，831680240 轮，285236105247603 个有序项。q≤97 的 83435983675 项计价完毕。 [56] 2^38 以内 q<30001 的 773766394 颗实际标签原 (9) 总价至多 .009233491034226634。BRIDGE §5 的 4 个整数区间，合计 233689492933182 项；在该 top 范围超过 F 的原价增量在 [.004061488351602988,.004061488375355134]。 [59] 原 (9) 在 2^38 前 q<100001 的上界为 .009257787757231802。10^7<p≤2^38 的惰性素数限 q<100001，1205330439 颗，见 BRIDGE §6 四行整数区间。 [84] 算完所有 top 至 2^38 后，P211 的充分额度还剩 .034735672147921183。BRIDGE §§8–8.1，$Y(P_{38})\le.009264327851967869$，$Y(L)+2Y(F,L)\le.004082847840329694$。按真实端点第 31–38 窗原价增量严格递减。续至 $2^{39}$ 有 $Y(P_{39})\le.009841609703805088$，(284a) 充分余额 .034158390296083964。§10 的 (284b) 将此后至 $2^{40}$ 的原价增量夹至 [.000246293147508925,.003538064202042279]，(284c) 余 .030620326094041685。至 $2^{41}$ 用 §11 的 $s_*=3$ 时，(W5) 可余 .020552371967028001。$s_*=4$ 余 .023050733973445065。§12 重算第 0、1 片的原价后可余 .023059966070227543，再加第 2 片可余 .023427785751364432。$s_*=5$ 余 .024190052548196201，重算前三片后可余 .024567104326115568。 第 3 片纳入后，原价 2^41 之外可用 .025498423333221466。 HOLDCHECK §§1–3 独立验证 j=38 至 42 的预筛在六个样本的结果，共 449692 颗。 (1609) 首和限制到 (2^41,3·2^41] 时，在 [.000018823936148,.000428055307911]。 HOLDCHECK §4 的 (1609) 第二和短窗测量在 j=38 为 [.006293895797,.006293915088]；SPLITROWS §5 的六个短样本核对 (1627)。 (1627) 在 10^7<p≤2^39 的 16 窗合计 10319240 颗、21069657 项，T_j/X^(17/18) 均≤.054188713。 FIRSTCAP §5 的 16 窗盒上界与 §5.1 的 449692 颗试表。 JOINTCASH §4 的 16 个缩小窗，X^(5/32)S_j≤.524030274。 FIRSTCAP §5.2 的 16 窗四列上端最大值分别 .017802239、.090556848、.024827001、.126216334。 HOLDCHECK §5 独立复核 38 窗、另加 39 窗。15168416458 颗，截断到 2^40 时 (1594) 的人数比值上界 3.74816984，39 窗 X^(5/32) S_j≤.438167485。 (1647) 在 23–38 窗共 38005724 项，W_j/X^(27/32) 最大上端 .163810157 在 j=24，38 窗≤.055090354。 LOGCASH §6 的 10319240 颗两阶之积的立方小于 M^5，(1657)、(1664) 分别 164386652、38955914 项。 EARLYSQUARE §6 计算 (1681)，十六窗 683352 颗 C^6>X、2383469 项，j=38 的 50V²U 在 [42.128378519330,42.128378529138]。 HIGHDEGREE §8 的 16 窗，(1700)–(1702) 共 728488 和 37277236 项，均按正式分界在高侧。 BARE 的 G(3584) 在 [.000020548113397,.000591189008812]。 HOLDCHECK §6 两窗第一、半次矩和分裂权定价，j=39 的缩小一次价至多 .005620129105。 TWODEGREES §7 的 16 窗四种计价共 7797688、5576309、36093310、43627 项，触发越线的测试第一类在 9 窗比完整 B(F) 贵。 HOLDCHECK §6.1 独立筛 2^40<p≤2^41 的 19556762339 颗，试算的一次价介于 .004985616945 和 .004985627241。 RANGESQUARE (1806)–(1807)，$G(3072)$ 在 [.000031316786120,.000412159324142]，$G_s$ 在 [.000022765655268,.000022765666125]。一项给理想对角标准误下界 .000006433714。 (1838) 的 130321 个截断样例；19 个实素数的改表，D=15,105，原两轮核的合计为 91744/540225，短幂支持集变差界最大 5087/5086。 THREECOLORS §6，(10^7,2^39] 的两类共 3290994、143335005 项，16 窗实际合价与部分主项之比上界最大 2.462834。 RANGESQUARE §5 第 1027 块头 2^22 个整数的 73753 颗中 Z_p>0 恰一颗，p=2205466942859，G=88。 三个 44 位缩小批含 3230 颗，逐格与原 Gram 分子核相符，合价上界从 356123167944 降至 181591447632（10^−24）。 QUARTERWEIGHT §6 的 16 个小窗按 (1849) 第二行试算，实际和与部分主项的整窗比值上界最大 2.525219。 BEYOND §6.1 对 16 窗的 129009 颗高 C 素数以 (1859) 的箱核齐 767453 个约数项。 (1880) 在 BARE 低段前三片对 1143137 颗重算节省为 [5143757609,5143760066]×10^−18。 HOLDCHECK §6.2 续至 $2^{42}$，第 41 窗共 38172244080 颗，$R_{41}^{\rm test}\in[.004433507667,.004433515246]$。 SPLITVARIANCE §6 在第 23–35 窗计算 (1913)，下端从 10^7 开始，计 1436870269 颗。 (1875) 在 2^41 至 3·2^41、q≤997 的部分 ≤.000022463699261860，节省大于原增量 95.25%。 (1914) 的 23–38 缩小窗均有 i 比值 <1、ii 比值 >2700，末三窗的最大上端行各只命中一颗。 (1940) 的 23–35 缩小窗中单次行均占 >96%，门槛比 <.009。 ROWCLIP §5 同算法加到 38 窗，总计 10575634156 颗，末三窗只命中一次的行占新价比例各 >.99。 SHAREDFACTORS §5.2 前缀 C>32 的 3242249 颗同窗同阶 712 对，其中两端最大 C 素因子均达 X^(1/6) 的 11 对两值分别不同。 CENSUS §§1–3 的真实第 38 窗有 2586 颗 AB>X^(16/25)，它们的 D 各异。将超过界线的约数行换成这部分真实行，其价占 (1940) 整窗值 .455258980 至 .455259051。 RANGESQUARE §5.2 的 1024–1536 块有 120464 个 Γ>1 的正项，全部 top 的对角 Γ²−1 增量在 .000000247817450 与 .000000247817458 之间。 CENSUS §4 在第 38 窗上，S∪H 设每阶先抵一单位，Γ 超额价占余价 >.98328。 CROSSCOUNTS §§6.1–6.3 在 10575634156 颗中按 (1988) 的两检验取并集 15628856 颗，(2023) 的上下界见分窗表。第 38 窗的 N² 在 500701451125 和 500701452322 之间。 (2024) 在 2^41<p≤3·2^41 同段的 G−G_ax ≥489703975000·10^−18，全部 top 相对单位权的对角增量至少减少 98.0886%。 CENSUS §5 的第 39 窗共 10025598557 颗，S∪H 381046 颗中同阶对 23，H 内部 0 对。(1988) 的并集 7032305 颗，263 对。 ORDERFOURTH §7 至 2^40 的 (2134) 并集有 22661161 颗。C^6>X 有 1061895 颗，297 个同阶对、192 对跨窗，假想扣首颗后跨窗对占对费 >81%。 TWINCAP §7 第 23–39 窗的 ∑U_p/X ≤.082561837；第 37 窗 207307865467 单颗占 >38%。 HOLDCHECK §6.5 收齐 2^42–2^43 的 74550310560 颗惰性素数，rare 25121358 颗，51452483 个分母项，R_42^test 在 [.003939325253,.003939330907]。 INVERSE §4 同样的 17 个低窗上 (2161) 的两和，第 39 窗上界 .046087751489、.002861662725。 NEARGCD §5 在 q≤997、2^41<p≤2^43 的 319363696 颗上，(2168) 可预付的真实首单位总价在 [4409238769814,4409239762564]·10^-18，非空可付部分仍需 ≤36327530393·10^-18。 CENSUS §5 和 CROSSCOUNTS §6.4 增至第 40 窗 19556762339 颗，两个口径分别有 37 和 311 个重复组。 INVERSE §4.3 的 (2178) 在第 40 窗精确补回 455 颗，S_* 的本窗类比 ≤.002647069346370。 (2189) 的 H=105 真异对抵扣在 [216839849582,216839853529]·10^-18。 第 41 窗 (2178) 补 29959 颗，单和新增价 ≤.000039332120743285。 (2205) 在 2^41<p≤2^43、q≤97 的 1524201 颗上给出 (2193) 超额 [50237961124,50237962775]·10^-18。 (2219) 在 q≤31、2^41<p≤2^43 的 6497774 个加数上均未截顶，一倍超额最大值 [130669027134,130669027135]·10^-20，来自 10。 第 42 窗按 (2178) 补入 87744 颗，两和各增 ≤.000075122727714035。 $2^{41}<p\le2^{43}$ 的 (1876) 全 top 上界 .000734239868574，低段原价的跨段占比 >.64259。 到 2^41 的 412 个 C 段同阶对中 270 对跨窗，(2154) 再核第 40 窗。 (2209) 的两窗 q≤97 四类都未触发截顶，10 类一倍超额 ≤.00000004218737764094。 (2241) 合并方向两窗 q≤31 下，10 类一倍超额在 [74649292199,88917704159]·10^-20。 FREQMATCH §4 同样的 24601 颗用 (2249) 的部分折扣，10 类一倍上端 73749917154·10^-20。 (2257) 的 A 介于 .002599898950449393 与 .002600236670232768 之间，无需 RH。(2259) 的 12 行分配表均通过。 两窗 q≤241、22120855 颗的 ρ 列一倍超额 ≤311903724540·10^-18，(2208) 的 10 类 ≤24884826185187·10^-20。 FREQMATCH §4.1，B^λ 粗方向的全体 16 个区间，上下端比 ≤1.003。 (2266) 的单单位全奇数和 ≤.011888892648801913。(2272) 各整数行通过，peak 的 10 类可用 .000550772。 第 41 窗并集 899566 颗，49 对同阶。较大表有 14725733 颗、371 对。两逆幂 S,S_* 上界为 .038648005925212 和 .002449138510529。 至 2^42 的 C^6>X 表有 558 个同阶异对，367 对跨窗；另在 38–41 窗的并表上跨窗使试扣后的 J 增加至少 912003535·10^−15。 COMPARABLE §6.1 两窗 q≤241 以 G 计异对、对角只取一次，真阶上包总价 ≤.000034089905022099。 COMPARABLE §6.2 到 q=397，包括 63284481 颗，(2292) 真表价在 [56510532973357,56542441426166]·10^-18。 两窗延至 q≤599，137015849 颗、695812842 格，不分 parity 的 ρ 超额在 [649188244684,649188272689]·10^-18。 PAIRORBIT §7 的 89258161 个同 top 异对中，215 对严格降价，截顶前合计差额在 [100457542599231795,100457542599232010]·10^-30，两个大例 c=1,3。 2^41 至 2^43 两窗 q≤743 共 203365406 颗，ρ 超额至多 721807021196·10^-18，q≤599 的 Q* 上界 .000077401351545326。 到 2^43、q≤31 的 89386 颗，1782 个同阶无序异对，800 对 b>1，26 对 b≥D^(1/4)，无 b≥D^(1/2)。 第 42 窗 74550310560 颗。CENSUS 并集 1391660 颗含 72 对同阶，(1988) 21326910 颗含 486 对。(2161) 两和在此替代域上界 .035392318003608、.002274931998730。 至 2^43 的 C^6>2^j 支有 770 对同阶，507 对跨窗。38–42 窗 CENSUS 两个差集有唯一跨窗同阶 D=10357720527。 COMPARABLE §6.4 在两窗内的 203365406 颗上 Q* 上界 .000088600701315830。 CENSUS §5.5 至 9·2^40 选中 3767340 颗，579 对同阶，373 对跨窗。 [GAP] 在 10^7 与 2^39 之间取 10575634156 颗，固定 (2493) 第一行，new/old ∈ [.491823,.491824]；j=38 时零型占 new 的 [.975472,.975473]。仅比较算式。 [格 8] 两窗 2^41 到 2^43、q≤997 的 319363696 颗，ρ 总价 ≤ .000032951019566401，ρ 超额 ≤ .000000824474302705。 [4608] G(4608) ∈ [.000023151043207,.001009848106667]，含 131130387225 颗。 [比较 8] 同两窗 q≤997，(2292) 的 Q* 在 [.000101381186331622,.000101445124317883]；自项也取全平方的上包 >.04457。 [跨批] 第 4、5 块 3001≤q<3200 的直接枚举与全筛 245313 颗全符，1407851 次访问的 128 格下端与独立 Möbius 反演全符。 [4608 续] 计低段和新分格，G(4608) ≤ .000808089100508286，Gax(4608) ≤ .000807554573866350。 DISJOINT §6.1 以第 11 片矩阵将 4608 块的 Gax 上端压至 .000657341151716591。 (2571) 使用第 11 片的 4608 块平方价四列均 ≤.003415611379661。 DISJOINT §7.2 增加第 8 片后最大平方上界 .003304724245291。 DISJOINT §7.2 第 12 片五段。合用第 8 到 12 片，(2571) 四列都 ≤.002911651956192。 DISJOINT §8.2，第 8–13 片合计的两个 G_ax 上界为 .000319209200049098 和 .000364335995641405。 DISJOINT §8.2 再用第 14 片（连续 8–14），第 4608 块的四列最大值 ≤.002708783041803，此处签名仍到第 11 片。 DISJOINT §8.2 再用第 15 片（连续 8–15），第 4608 块的四列最大值 ≤.002653149705873，此处签名仍到第 11 片。 DISJOINT §8.2 再用第 16 片（连续 8–16），第 4608 块的四列最大值 ≤.002577181108293，此处签名仍到第 11 片。 FRONT §6.15 再合并 451039998 颗的第 12 片，八个前缀达到表列的平方上界。 签名 0–12 及短倍数矩阵 8–16 后，4608 块最坏完整平方价 ≤.002561532329091。 DISJOINT §8.4 在 69991、69997 上直接筛出 13726 颗并核验四类数据。 DISJOINT §8.2 再用第 17 片（连续 8–17），第 4608 块的四列最大值 ≤.002513604106601，此处签名仍到第 11 片。 DISJOINT §8.3 的签名取 13、合计至 17 后，4608 块四列最大值为 .002497955327398394 以内。 FOLD §4.9，5120 块累计 189627829046 颗，前两片 94014 颗，(4608,5120) 块段低五片 7374964 颗。 DISJOINT §8.2 再用第 18 片（连续 8–18），第 4608 块的四列最大值 ≤.002485925334627，此处签名仍到第 11 片。 DISJOINT §8.3 的 13 / 8–18 四列最大值 ≤.002470276555425。 FIELDMOMENT §7 五窗 1658485 个非空分母行，截断后最高比例 .113829290。 DISJOINT §8.2 再用第 19 片（连续 8–19），第 4608 块的四列最大值 ≤.002464691923997，此处签名仍到第 11 片。 DISJOINT §8.3 的第 13 套签名、8–19 片前缀四列最大值 ≤.002449043144795。 DISJOINT §8.3 末行用 14 个签名片与矩阵 8–19，前缀四列最大平方价 ≤.002441077741383242645。 DISJOINT §8.2 再用第 20 片（连续 8–20），第 4608 块的四列最大值 ≤.002444320788805，此处签名仍到第 11 片。 DISJOINT §8.3 的签名与 8–20 合用，第 4608 块的四列最大前缀上界为 .002420706606192（签名含第 13 片）。 DISJOINT §8.2 再用第 21 片（连续 8–21），第 4608 块的四列最大值 ≤.002434281574037，此处签名仍到第 11 片。 DISJOINT §8.3 的签名与 8–21 合用，第 4608 块的四列最大前缀上界为 .002410667391424（签名含第 13 片）。 (3204) 实测 $2^{41}<p\le2^{41}+2^{33},101\le q\le241$ 真方向。10 类异对的费用不到忽略方向上界的千分之一，异对扣平均为负，01 类为正。 DISJOINT §8.2 再用第 22 片（连续 8–22），第 4608 块的四列最大值 ≤.002424473236915，此处签名仍到第 11 片。 DISJOINT §8.3 的签名与 8–22 合用，第 4608 块的四列最大前缀上界为 .002400859054302（签名含第 13 片）。 (3204a) 按 (3204) 同列扩大至 32 块，10 类异对超额绝对值小于自项超额的四千万分之一。 (3204b) 四块 405 个 top 的三列异对超额均严格为正。 (3238) 在首块指定的四个 top 上，比较有符号补全和绝对值的总增价。 RADIALTEST §4 的 (3266)–(3267)，同四轮用半周期和真阶两种分级，真阶的短矩阵差全来自异对。 同四轮的 (3294)–(3295)，单素数偏差仅靠幂剩余可核。 RADIALBLIND (3307) 三类首块的异对，另 32 块第 3 片的 262993 个保留活跃标签同时满足 (3301)。 RADIALHAAR §4 的 (3315)、(3317) 系数和 (3325) 四种截断上界。 DISJOINT §8.2 再用第 23 片（连续 8–23），第 4608 块的四列最大值 ≤.002416805158244，此处签名仍到第 11 片。 DISJOINT §8.3 的签名与 8–23 合用，第 4608 块的四列最大前缀上界为 .002393190975631（签名含第 13 片）。 DISJOINT §8.10 扩至第 24、25 片，单组 512 个 top，仍按 64 位一批，组内整数累计后才作输出截位。 RADIALJOINT (3335) 四轮中用 H=16 后三类完整上界对真价之比至多 1.000075。 DISJOINT §8.3 的 15 片签名合用 8–23，第 4608 块的四列最大前缀上界为 .002385203912255。 按 (3341) 的 J 在 Q=2^28,2^32,2^40 时分别 ≤.000032377201318,.000007535515110,.000000509351654，(3345) 所述四轮真值见表。 RADIALSUBSET §4 的 (3357) 上界和投影分度真表。 RADIALFILTER §4 的三份主表中，Q=2^28 的 10 类全次数上界 .115511292762922291，次数 11 以上单用新表为 .000040702925549790。 RADIALPOWERSIFT §3 的 26 组精确轨道与 17 次短表各格通过。 DISJOINT §8.2 再用第 24 片（连续 8–24），第 4608 块的四列最大值 ≤.002413644384744，此处签名仍到第 11 片。 RADIALMEAN §3 四种余类的 112 列与全部 r(i) 比对通过。 DISJOINT §8.3 的 15 片签名合用 8–24，第 4608 块的四列最大前缀上界为 .002382043138756。 RADIALMEAN §4 的主表各 39087128307 个递推位置，辅助无符号筛的 SHA 如收据。 RADIALPOWERSIFT §4 主表 Q=2^28、10 类的 16 次及以上 ≤.000000031216285489。 MARKEDCAP §5 的 89 标签模型和四个真轮 12 个样本核对通过。 (3403) 10 类在 1155,251,8,11,20 的五段合计 ≤.123058550159687793。 第七份主表 15015,251,8,17,15 给 .115397849336946383。 PAIRFLOW §6 四份计费表及 §5 八个下和，最细行下界 .070294368333311096。 PAIRCAP (3413) 全部后缀非负，(3411)、(3420) 的两份独立整数下和及 (3418) 上界如该文。 DISJOINT §8.2 再用第 25 片（连续 8–25），第 4608 块的四列最大值 ≤.002411335786316，此处签名仍到第 11 片。 DISJOINT §8.3 的 15 片签名合用 8–25，第 4608 块的四列最大前缀上界为 .002379734540328。 FIRSTSIEVE §4 的 u=4、h=24 平方价 ≤.127468240746093597；另核 h=64 的有理递推本身。 FIRSTSIEVE §4.1 的共同长度尾和，u=4，h=24。 FIRSTSIEVE §4 在 u=12、h=24 时合计 115651181580420605（乘 10^18 上整），饱和长度一项为 15443607182012913。 RESCURVE §4 在 u=4、h=24 的合并列为 .121484055503321639 上界。 RESCURVE §4 的 u=12 合并行在 h=24 为 .111806532402026746，h=64 为 .111878488924197921。 DISJOINT §8.3 的 16 片签名合用 8–25，第 4608 块的四列最大前缀上界为 .002375687063343。 DISJOINT §8.2 再用第 26 片（连续 8–26），第 4608 块的四列最大值 ≤.002408767547752，此处签名仍到第 11 片。 DISJOINT §8.3 的 16 片签名合用 8–26，第 4608 块的四列最大前缀上界为 .002373118824779。 FOLD §4.13 至第 6144 块共 226129417022 颗，第 0–1 片完整归并 97991 颗。 第 5632 至 6143 块第 2–4 片共 6718643 颗，同 top 有序项 1008572306055 个。 LOWDIRECT 两端全价 ≤.000917931267311，计入一半余量后 ≤.000916870614844。 BRIDGESIFT (3972) 两块上界 .049190072955299131、.033673178319733561。 (4112) 350 格筛前有 8676395 个 D、20463972558 个候选。 (4117) 取 H_{5,60}、H_{6,60} 得 .000235847594980364 和 .000017492062205578，按 3444566666 分 top 得 .000041485404240306。 (4204) 的三个下界按 10^-18 分别为 10394753740708597、10892934231228376、10872065008628048。 (4120) 的 180 格共 11762990 个非空 D，筛前候选 15477750718 个。 Q31RANGE (4122) 的一侧内积价小于 .000001017257098253。 BRIDGEGRAM §5 的 216 颗桥段真素数样本，q=10000019、00 的 24 颗用 (4409) 得平方上界 596495750512452·10^-36，较 (4408) 第一界降低至少 5.04464%。 FRONT §6.21 截至 3·2^42 的 226129417022 颗前缀，签名至第 15 片的四列平方上界最大 .005545494614339。 (4123) 扩展表另有 424455 颗，原表与扩展表合计 1385077 颗，统一内积界 <.000001017270502340。 BRIDGEGRAM §6.3 核对三段合计、分割上整差 13 格和 48 张交叠表。 (4625) 在 (241,9973] 给 .040742058618060256，连原高段共 .074415236937793817。八段各自小于 (3900) 整笔平方额，不能同时支付。 HALFSTRIP §5 在 19767 个真零型行缩尺验证四列指示，另核 4798 个幂及 10605 个区间点。 BRIDGEGRAM §7.4 的 61 与 46 颗真 top 下降素数。后一组 E>1 而 (4431) 逐行比小于 .772。前一组对应检验均未过。 COMMONLINE §8 的 377 颗、983 个低位投影、2036 个整除乘积及 4537 个粗糙阶形状，含 (4858) 真同阶同低位例。 SIFTDIR (4942)–(4947) 至 2^24 的 172 组真 top，(4903) 加强后中段任意 parity 的非零份额平方价 ≤.008844915889698844，10 的 (4949) 至多 min(.005583176943226228+𝓓,.010047237228700817+E₂(6/97))。 COMMONRECT §5 两组指定 2×2 的真阶与指标，255 颗小样本的 967 行，8192 张小型二元表，3360 个分段删除次序。 COMMONFIX §9 列出小规模真方向、整系数检验、相容性、重数和贪心去重的数值核验。 TOPTILT (5405) 样本 646 个表逐项一致，30760 个选择均被最后线性式控制。 SHAREDNORM §3 的 70 颗、1539 个状态与 6403491 个当前点满足 (5607)、(5611)–(5614)。 (5303) 的独立平方上界前两项分别为 .009224985196262247 和 .009293071221504066；(5315) 的常数为 .010219584532649270，另加 (96/97)Δ。 TOPTILT §4.2 的完整十轮四列平方价按 10^-18 上整为 4817047444722、11320573102134、40584876673097、36118071874086。 SHAREDNORM §6.3 四列合计，10 类 (5621) 独立可用 .101616680416，(5631) 的 nonzero 例给余项 .016525858103。 (5642) 的比值小于 .253448486331，(5657) 条件代回的严格余差大于 758414·10^-18，96 个小面板的 CRT 与轨道指派完全一致。 COMMONGRID §9 的三处、同向投影及真矩形的缩尺样本逐项满足所列等式。 ZEROMASK §5 的两份 q≤7 零格子表，P 的 10 列 (5665) 较 (5663) 节约下界 771387872081444937·10^-30，A′ 的同列仅 15196·10^-30。 SIFTCROSS §§5–8 的双端筛、172 组和 (5726)–(5727)、(5733)、(5775) 价格。 CHORDS §5 完整枚举 p>10^7 且 Q|R≤51 时三解的八个例外，应对 37、41、43、47 的真实 q 幂分别用表内上端。桥段在此范围无三解。 (6112)–(6113) 同一张七素数表比较两种行容量，局部省 304/302379，计早轮后两界之差 >39566447639·10^-26。 COMMONHIGH §11 的九行和四行、(5831)、(5872)、两种截止的比较及有限子群、层概率和投影测试。 FOLD §4.15 至 13·2^40 共 244302371699 颗、前两片 99795 颗；独立 PI4 数到 2^44 的惰性素数中扣掉 10^7 前者为 298557946511。
Hypotheses / conditions (verbatim): [04] 10^7 < p ≤ 2^34 的全部 p≡3 mod 4 素数。h=ord_p 9，g=ord_p 25，q=P^+([h,g])。无 GRH 输入。 [12] 取 10^7<p≤2^38 的全部惰性素数，按 schedule C 的原 (9) 与 1/H 计价。F 取 P211 含两额外标签的前缀。无 GRH 输入。 [56] p≡3 mod 4 为素数，10^7<p≤2^38，q=P⁺([ord_p 9,ord_p 25])<30001。原 schedule C、原 (9) 取 1/H。F 含两颗越界标签。 [59] 无 GRH 假设。schedule C，原价 (9) 取 1/H，自项和有序异项均计入。 [84] $P_{39},P_{40},P_{41}$ 同定义改右端为 $2^{39},2^{40},2^{41}$，$P_{38}$ 收全部 $10^7<p\le2^{38},p\equiv3\bmod4$ 素数，$F$ 如 GRH §2，$L=P_{38}\setminus F$。schedule C 和 (9) 取 $1/H$，无 GRH。 小样本逐个取 i=128,256,512,1024,2048,4095 的 2^31 i 与 2^31 i+2^22 间全部惰性素数。 §5 的人数按 3(d+f)<5j 扩大，除 V_z 未扣 U_z，取 23≤J≤39，不含 p≤10^7。 该表用 10^7<p≤2^39 全部惰性素数，(1657) 与 (1664) 两套短约数定义。 (1680)–(1681) 只代入至 2^39 的早窗，首窗限 p>10^7。 TWODEGREES §7 只检验 10^7<p≤2^39 的全部惰性素数，分别按 (1767) 及把 Z,T 换为 X^(.75),X^(1.5) 的参数。 $2^{41}<p\le3\cdot2^{41}$ 用 BARE (1608)，小片 $q\le997$。方差只针对 GRH §12 截至 C=4095 的理想独立抽样、101≤q≤997、N=10080000、倾斜指数 47/200，无 GRH。 按 ALLPOWERS §6 的行、每处两素因子、短幂 t≤256 及不超过三个活跃因子的非空支持，另验 p=17183。 仅为测试取 j=23,…,38、B_j=X/3、K_j=3，首窗实际和以 10^7 为下端，对照为整窗，分母截断同 THREECOLORS §6。 仅对 RANGESQUARE §5.1 这一个小段取原 (1608) 的 Γ，任意 top，保留五组 C。 块号 4096、4608 和 8188 起的各四块，只取每块首尾 8192 个整数。 $10^7<p\le2^{39}$，$X=2^{\lfloor\lg p\rfloor}$，$C^5>X$，惰性。 $2^{41}<p\le3\cdot2^{41},q\le97$，惰性。 CENSUS 的 H 以 AB>X^(16/25) 定义，S 以 C^6>X 定义，同阶只在指定子表内比较。 上项假想额度只用于第 38 窗该两表，价格见 CENSUS §4。 10^7<p≤2^39 全体惰性素数，(1988) 的两项原样下移，w=CΓ，第一窗截在 10^7，不做低阶删除。 (2024) 在同一段全体惰性素数、两边同一实际阶，G、G_ax 依 (1609)、(1875)。 2^41<p,p′≤2^43，q=q′≤997，C=C′=1，p≠p′。 仅此段真实惰性素数和 (2192) 的阈值，无 GRH。 BANDPIVOT 的乘积及分配验算仅用 (2192)、34 片前缀、(301) 的指定数值及 (1155) 中的 α。 此处用 parity 00、2^41<p<t≤2^43、q≤31，比较 PAIRORBIT §7.3 指定的两套公式；大例另按 RINGPAIR §8。 [GAP] GAPCOVER §6 范围和指标，不用 GRH。 [格 8] 同 CELLBUDGET §§7.1、7.8 和 UNIONCAP §4.7。 [跨批] DISJOINT §§1–4、P-GRH-47 的 (2515)。 (3204) 在 (3185) 的合格候选上，逐列取全部符号合格的零型 1/C 份额。 (3204a) 右端改成 2^41+2^36，其他不变。 (3204b) 用 (3204) 区间、97<q<3001。 (3238) 用 RADIALTEST 首块活跃候选，q=101,127,211,241。 (3266) 只取第一块 q=101,127,211,241，T=8192。 97<q≤2^24，J=40，ξ=2。两条较小 ξ 的收据只作辅助对照。 FIRSTSIEVE 表格 R=R0=105，97<q≤2^h，仅作数表，h>24 用作平方上界须另引 §3.3。 RESCURVE §§1–4，u=4，s=10，h=24 不需 GRH。 (3860)–(3862)、(3891) 和 §6 的正式区间，低表容许合数。 (3970) 的共同筛量，17+11 段，427/40 网格。 (4110)–(4112)，小表改为 2^18≤M<2^24 且 C<128。 Q31RANGE §§4–4.1 的 d、J 和口径。 SIFTEXT §§3–4、6，依次 z=163、29、41，三个试验不叠加。 这里限 (4110) 并用 (4111) 的 F。 (5104)–(5169) 只取文中 §9 的缩尺代数部分，不将真素数例拟作远段样本。 FRONT §4 前缀，TOPTILT §4.1 抽样。 SIFTCOST §1、§2.3、§6.3，前两行的集合不同。 FRONT §4 的 64785 颗全部同轮无序配对，TOPTILT §§1–4 的整数取整与更新顺序。 16_cut 的 m=0、原全质量 535 行代入 TOPTILT。 轨道检验只取 SHAREDCUT §5 的小面板。 TRANSPORT §5 的七颗、10 列、权及无行价，另按同节三类小表检验。 该文 §11 离散 α 与参数、合成轨道树及 7≤p<2^17 惰性素数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 fibrekit、P113、P208、P211 及 D-CRIT §5 (9)，P-GRH-01。 本卡原 p0–255.pack，P-GRH-126 (2021)–(2022)。 本卡 AXISCOUPON §3.3、(1876)、HOLDCHECK §§2、6.3。 P-GRH-126 的 (2191)–(2193) 定义。 P-GRH-126 的 (2206)–(2208) 定义。 P-GRH-28、93 及 LINECHOICE (2239)。 P-GRH-47，FRONT §6.14。 CENSUS §2–5 的原始约数行。 P-GRH-98 (3232)–(3237)。 P-GRH-45、98 的 (3248)、(3253)–(3257)。 P-GRH-98 (3403)。 (3404)–(3410)。 P-GRH-47、93、98。 P-GRH-47、77、93 的 (6100)–(6111)，ZEROMASK 38ff39938。
Proof location (section numbers of this report): BRIDGE.md §§1–6、8–12，GRH.md §2，MIXED.md §1.1。 HOLDCHECK.md §§1–3。 BARE.md §4。 HOLDCHECK §4，SPLITROWS §5。 SPLITROWS.md §5.3。 FIRSTCAP.md §5。 HOLDCHECK §5。 DUALSPLIT §5.1。 LOGCASH §§4–6。 EARLYSQUARE §§5–6。 HIGHDEGREE §8。 HOLDCHECK §6。 TWODEGREES.md §7。 HOLDCHECK.md §6.1。 RANGESQUARE §§1–2、4。 ALLPOWERS §6。 THREECOLORS §6。 RANGESQUARE §§5、5.1。 SPACING.md §2。 QUARTERWEIGHT §6。 BEYOND.md §6.1。 AXISCOUPON.md §3。 HOLDCHECK §6.2。 SPLITVARIANCE §§6.1–6.2。 AXISCOUPON.md §3.3。 SPLITVARIANCE §6.3。 ROWCLIP.md §5。 CENSUS §§1–3。 RANGESQUARE §5.2。 CENSUS.md §§4.1–4.2。 CROSSCOUNTS §6。 RANGESQUARE §5.3。 ORDERFOURTH §7。 TWINCAP §7。 HOLDCHECK §6.5。 INVERSE §4。 NEARGCD §5.1。 SHAREDPART.md §6。 CELLBUDGET.md §7。 UNIONCAP.md §4.1。 INVERSE §4.3 第 42 窗。 AXISCOUPON §3.4，RANGESQUARE §5.4。 ORDERFOURTH §7.3、TWINCAP §7。 UNIONCAP §4.2。 LINECHOICE.md §4。 FREQMATCH.md §4。 BANDPIVOT §§2–4。 CELLBUDGET §7.4、UNIONCAP §4.3。 OCCUPANCY §§2–4。 CENSUS §5、CROSSCOUNTS §6.4、INVERSE §4 和 TWINCAP §7，b=2048。 ORDERFOURTH §7.4、CENSUS §5.3。 COMPARABLE §6。 COMPARABLE.md §6.2。 CELLBUDGET §7.6、UNIONCAP §4.5。 PAIRORBIT §7。 CELLBUDGET §7.7、UNIONCAP §4.6、COMPARABLE §6.3。 OVERLAP §4。 CENSUS §5.2，CROSSCOUNTS §6.4，INVERSE §4。 CENSUS §5.4，ORDERFOURTH §7.5，TWINCAP §7。 CENSUS §5.5。 GAPCOVER.md §6。 CELLBUDGET §7.8、UNIONCAP §4.7。 FOLD §§4.6–4.7、BARE §4.1。 COMPARABLE §6.5。 DISJOINT.md §4。 DISJOINT §5。 DISJOINT §6.1，(2515)–(2519)。 DISJOINT.md §7.1。 DISJOINT §8.2。 FRONT §6.15。 DISJOINT §8.3。 DISJOINT §8.4。 FIELDMOMENT.md §7。 RADIALTEST.md §1。 RADIALTEST.md §2。 RADIALTEST.md §3。 RADIALSHORT.md §2.2。 RADIALTEST §4。 RADIALLEAD §4。 RADIALBLIND.md §4。 RADIALHAAR.md §4。 RADIALJOINT.md §3。 RADIALJUMP §2。 RADIALSUBSET §4。 RADIALFILTER §§3–5。 RADIALPOWERSIFT §3。 RADIALMEAN §3。 MARKEDCAP §§5–6。 CAPMOMENTS §4。 PAIRFLOW §§4–6。 PAIRCAP §§4–6。 FIRSTSIEVE §§3.1–4。 FIRSTSIEVE §4.1。 RESCURVE §4。 FOLD §4.13。 FOLD §4.14。 LOWDIRECT §§5–6、7.2、10、11.1。 BRIDGESIFT §6。 Q31RANGE §3。 Q31RANGE §4.1。 SIFTEXT §§3、4、6–7。 Q31RANGE §5.1。 Q31RANGE §§1–3、6。 BRIDGEGRAM §5。 FOLD §§4.13–4.14，FRONT §6.21。 Q31RANGE §7。 SIFTDIR §§5–7。 COMMONRECT §5。 COMMONFIX §9。 TOPTILT §4.1。 SHAREDNORM §3。 SIFTCOST §§4–6。 TOPTILT §4.2。 SHAREDNORM §6.3。 SHAREDCUT §5。 ZEROMASK §5。 SIFTCROSS §§5–8。 CHORDS §5。 TRANSPORT §5。 COMMONHIGH §11。 FOLD §4.15。
Most fragile step: 一律合计自项和有序异项，F 包含两颗越界素数，调整窗口时只移动格子，不得重复或取消计价。 (3199) 中异对单独的超额不保证非负。
Numerical checks done (what, code location, result): [04] bash code/extend.sh 0 8，bash code/profile.sh 8。写入回读全通过，94650316 条与 P208 相同，额外两颗确认，1445 个端点 PASS。 [12] code/profile.sh 128、code/price.sh 128 0 3 3 22、code/part.py，20289 个端点、94650316 行与前缀同格逐一 PASS。 [56] code/progress.py 17 核九份收据及基础标签表；code/bill.py 128 code/receipts 14 核前五个原 top 段对 F 的所有格子。 [59] code/price.sh 128 17 20 4 21 单段加 431564045 颗，code/progress.py 20 核 10 份，265246351729053 个有序项。 [84] code/progress.py、code/bill.py、code/chrono.py，5432816255 颗、285236105247603 个有序项，13 份整数收据，F 的每一格含自项重验相交。另重放 192868 项作分窗调整。code/raw39.py、code/gram.py 全 35 片，10575634156 颗，846341148057962 个有序项。code/ufront.py 512 核 35 片，至 20601232713 颗。urange.py 核同一 35 片至 40157995052 颗。FOLD §3.3 核额外的 19198752348 颗，仅计数。widecheck.sh 1024 5 另核 43429 个有序项，wideraw.py 跨锚点核原价。 wideraw.py 1024 5 1 1 1 8 覆盖新增第 3 片的 12902558914998 项。 code/holdout.cpp、code/holdcheck.py 逐格十项和停止轮人数一致，752 颗复用 fibrekit。 bare.py 3072 用 75662265998 颗逐批的 G_i，不含方向优化。 oldprice.sh、feeaudit.py 的 10575634156 颗，holdprice.sh 与 holdcheck.py pricing 的 24 份合计，divcheck.py 核 powers 与约数展开。 code/rowsold.sh、rowaudit.py 和 rowaudit0.txt，逐窗同完整周期费相容。 code/firsttest.py 0 0，code/cashsample.py，交集 19 颗。 code/receipts/jointcash0.txt，29283310 个盒中位置。 code/firsttest.py 0 1，cash 与原 ordbins 全部人数吻合。 holdcheck.py check 128 512 3072 及 jointcash.py 512，286 格、256 块总数与 139 格小 top 子集相容。 dualrows.sh 与 dualcheck.py full 核 10575634156 颗的 16 窗。 code/logcash.cpp、code/logread.py，16 窗、2 种定义，j=38 的 V³ 最大格上端分别 1445.9530852958 和 64.0000105706。 earlyread.py 对按 ℓ 与按 log2(dℓ) 的两种分组，每窗核两种口径的计数与平方和。 degreeprofile.sh、degreeaudit.py，8541008 项入格，样本逐对核平方和，16 窗一次量匹配独立分组。 code/bare.py 3584，94237202143 颗，按相同低片的上下端核对。 rowsrun、feeaudit、rowaudit、firsttest 至 512，j=38 全窗旧表完全相同。 twoprice.sh、twoprice.py 重算两份控制价，小样另按模幂复核 30 列。 rowsrun.sh 八批，hold1024_3072、fees1024、firsttest1024_1、rowaudit1024、jointcash1024。 rangesquare 的八张 Gram 子表、diagcheck 的 229675978 颗和 131 个非空格极值均核对。 code/allpowers.py 与收据 allpowers.txt，87552 个短幂排除、9177 个支持集，第二轮 5476/36015。 code/colorrows.sh、code/colorcheck.py，15546 颗直接幂对照、12872 个合数和 20298 个分拆。 rowsrun.sh 1027 1028 sample，rowextra.py sample，计价整数 677349。 code/spaced.sh 三批 sample 和 code/spacing.py sample。 quarterrows.cpp、quartercheck.py 复核 10575634156 颗，低 u 2537665 项、高 u 753329 项，15546 颗直接核对其中 55 项。 beyondrows.sh、beyondcheck.py full。可比的整格输入上最大比值上端 .148942。 axiscoupon.sh、axiscoupon.py 3072 3。直接比较 55182 个有序搭档。 hold2048_3072 等五项小收据，核 1792 个 fold 块。 splitvariance.cpp、splitvariance.py，首窗独立核 206709 颗、5452 次有序访问。 code/axiscoupon.py 3072 8 核 229675978 颗，原价收据逐字节相符。 code/splitvariance.py check 和 extremes，10575634156 颗及最大行的独立枚举。 code/rowclip.sh 0 32，code/rowclip.py first 与 short，首窗 2358 行有理数复核。 code/rowclip.sh 32 256 与原表逐字节一致，code/rowclip.py check 通过全部 16 窗。 code/sharedsample.py 读 RARE 压缩表，重复组的两端均经 fibrekit 重验。 censusold.sh、censusmerge.sh、censuscheck.py 两批 5142817901 颗，列 0、1 和旧表相同，重复组用 fibrekit 核对。 rowextra.py 1536 核 149 个见证和 20 个独立格。 ordview.sh 与 ordview.py 重验 2632 颗、2609 个阶。 code/cross*.{cpp,py,sh} 依 CROSSCOUNTS §6.2。第一窗 fibrekit 独立较全体 206709 颗的选取结果、矩和 45 行整数。见 crossref.txt、crosspeaks256.txt 与 crosssum_*。 code/{holdcheck,rowextra,peakdiag}.py，3072 块端点核到 586 个峰值；其中高 top 410 个用精确价格。 HOLDCHECK §6.4 第 42 窗至 3584 块，56064958063 颗，100 格对角与独立程序核对，code/receipts/hold3584_3584.txt、extra3584.txt。 第 39 窗 (1940) 的比值上界 .000733194，真实高指标 3495 颗贡献原价的 .505627968 至 .505628052。CROSSCOUNTS §6.4 的 N²/X^(3/2) 至多 .000002620。 code/orderpool.sh、orderpool.py 四段，206709 颗用 fibrekit 全核，逐颗检查全部重复组，T1 的 32 次幂独立核对。 twinview.sh 512 与 twinview.py direct，206709 颗完整首窗对照，全部窗上端峰值重算。 3840 个 fold、2322 个低 top 对照位置，feeaudit、firsttest、rowaudit、jointcash、rowextra 核过 4096。 code/inverseview.sh 512，inversedirect 重核首窗 206709 颗。 nearview.cpp 的 40 行在 nearview.py 用 diagcheck 与较小两片全对逐一核对，见 NEARGCD §5.1。 第 40 窗抽出的 4676 颗按真实轴核对。 inversegap 的筛与批号计数、联合幂与 fibrekit、逐颗八次幂相邻值独立检查。 code/sharedtrue.cpp、sharedtrue.py 对照 20960 条独立记录及 588784 次 gcd 定价。 INVERSE §4.3、code/receipts/inversegap_41_*.txt 六行全部过 fibrekit。 code/weightbands.py 4096 3，q≤31 共 476 交叉格及 311 行重建通过，14 项交叉核对通过。 unioncap.py 31 重建四个 parity 和未分符号的基准，基准落在 (2205) 的原区间。 code/linechoice.py、quantileprice.py 各核 6497774 次约数访问、24601 颗和 200571 格。 code/freqprice.py 31、freqpaircheck.py，混合与非零型分别 256、64 对严格缩小模数。 cellbudget 上下整，cellfar 至 2^32，独立重算 36848 颗的乘积。bandcheck.py 核算全部 156 个顶点，余量 ≥86455306·10^-18。 code/weightbands.py 4096 4，21 项累计比较一致；signedweight.py 同参数，无新增可能截顶。 code/choicehull.py 31，独立穷举 92070 个选择，上端 10659 格改进，下端 68805 格改进（按格和 parity 计）。 occcheck.py、rankverify.py 404 个权，1771 个排序，4656 个阈值，416 个分摊顶点；ranksample.py 31 两窗真表的 8 行与只扣抬高的 τ 相同（区间对照）。 view_1024_2048_run、ordview、crosspeaks2048、inversejoin41、twinview2048，含 6015 颗逐个对照。 orderpool_0_2048、orderpool_1024_2048 和 ordview_128_2048_run，后者逐颗验 17233 个位置。 CELLBUDGET §7.5、UNIONCAP §4.4，q≤397 的 63284481 颗，两窗 342907742 格，28 项累计检查。 cmpcost.cpp/.py，22120855 颗、原分子及自项同值，独立复核 23 颗的 485 个同轮有序对。 code/cmpcost.py 5，新增 25 个 top 的五项交叉一致。 code/weightbands.py 4096 6 核 35 项，signedweight.py 4096 6 核四类合计。 code/orbitfilter.sh、orbitprice.py、pairorbit.py，旧方向检验复用 linechoice.py。 weightbands.py 4096 7、signedweight.py 4096 7、cmpcost.py 6，42 项累计与 5 个独立分组整数复核。 code/overlap.py 逐层核 1782 对，16780 次小层独立编码。 ordview 核 7696 颗，inversegap.py join 42 对 96 格 87744 颗与原批数逐格一致。 ordview 128 4096 复核 25200 颗，orderpool 0 4096 计 68882787 颗入表，twinview4096 核 20 窗。 cmpcost.py 7，新增 23 个 top 与 weightbands 复核。 view_4096_4608_run.txt、ordview_128_4608_run.txt，26555 颗支撑复核。 gapdata.cpp、gapdata.py 与 ordbins 逐窗核对，fibrekit 独立检验首窗五个区间。 weightbands 4096 8 累计 49 项，signedweight 四种 parity。 low43.sh 4096 4608 逐片与 bare.py 4608。 cmpcost.py 8 核对 CELLBUDGET §7.8 的三组整数分子与计数。 qcheck.sh、qgrant.py 和同页四次试算。 qjoin.py 及 qtest.py 六组全矩阵。 qjoin.py 4096 11、4608 11 两个矩阵，128 批共同子阵逐格一致，949373465 颗直接核验。 grantfront.py 12 11、grantcheck.py 12 11，独立平方 140 项通过，此表不用 (2570) 的额外扣项。 qjoin 8 11，矩阵 66 和 95 批，共有部分一致，grantcheck.py 12 8 11 全通过。 第 9 片扣除新增 342686197 颗，(2571) 四列最大 ≤.003192699166953，见 DISJOINT §7.2。 DISJOINT §8.1 用 code/qmask.py 对六批 117793 颗逐个遍历候选，378234 个贡献的逐批扣除精确吻合。 第 10 片加入 539463461 颗；8–11 四片 (2571) 最大 .003085253564683，见 DISJOINT §7.2。 第 12 片核对 988821005 颗、6265425764 个访问，未扣 4 颗。散列、128×128 个共同项及 400 个区间对通过。 FOLD §4.8 至 4864 块的计数 180466139986 与 PI4 一致，仅计数。 第 13 片 5 段，867409620 颗参与扣减检查，核对共有的 128² 项。 第 14 片 1404938100 个短倍数标签，4485164941 次 w≤27 访问。qjoin 核两端 SHA、128×128 子矩阵和累计值，grantcheck 另核四列。 第 15 片 1157664820 个短倍数标签，3614712385 次 w≤27 访问。qjoin 核两端 SHA、128×128 子矩阵和累计值，grantcheck 另核四列。 第 16 片 1854362905 个短倍数标签，5664502856 次 w≤27 访问。qjoin 核两端 SHA、128×128 子矩阵和累计值，grantcheck 另核四列。 sign0_1024_12_13.csv 展开数 725622387403590，32 个上界核过。 grantfront13、grantcheck13 的自项和跨段合计。 qwide.py 两遍，超过 65535 的 q 和 36 个格一致。 第 17 片 2675248756 个短倍数标签，8003978662 次 w≤27 访问。qjoin 核两端 SHA、128×128 子矩阵和累计值，grantcheck 另核四列。 grantcheck 的整数最大值 2497955327398393709·10^-21。 front.py count、fused 与 spacing.py，32 个批的 SHA 及 PI4 复核。 FOLD §4.10 复核 4608–5120 剩余 7372749 颗的全片计算，五片合计 7374964。 第 18 片 1928709073 个短倍数标签，5690495073 次 w≤27 访问。qjoin 核两端 SHA、128×128 子矩阵和累计值，grantcheck 另核四列。 13 / 8–18 的 grantcheck 重算。 DISJOINT §8.5 的上界两颗 top，10183 个标签、36 格。 fieldrows.sh、fieldrows.py 以 2^-68 格和 fieldaudit.sh 的 10^-45 格独立包住全部计数。 第 19 片 2216152330 个短倍数标签，6481137154 次 w≤27 访问。qjoin 核两端 SHA、128×128 子矩阵和累计值，grantcheck 另核四列。 grantcheck13_8-…-19 及 statement.py 11 行。 DISJOINT §8.6 的 qwide3.py 交叉检查 7228 颗，重放 qwide2.py 亦通过。 grantfront14 表重生成两次一致，grantcheck14 在 32 个自身和 108 个三角选择上通过。 DISJOINT §8.7 把上端延至 200001，qwide4.py 独立核 5420 颗、36 格。 第 20 片 2665709669 个短倍数标签，7734802717 次 w≤27 访问。qjoin 核两端 SHA、128×128 子矩阵和累计值，grantcheck 另核四列。 grantcheck 独立核签名片数 13、14 与矩阵 8–20 的整表。 第 21 片 1990241381 个短倍数标签，5741250276 次 w≤27 访问。qjoin 核两端 SHA、128×128 子矩阵和累计值，grantcheck 另核四列。 grantcheck 独立核签名片数 13、14 与矩阵 8–21 的整表。 DISJOINT §8.8、qwide5.py 扩表至 300001，独立核最后两个 top 小样的 3535 颗和 36 个矩阵格。 radialrows.sh、radialrows.py，40898 个合格标签，另核首块 8376 颗和 101 的 12321 对、36 项总数。 第 22 片 2926683480 个短倍数标签，8400280404 次 w≤27 访问。qjoin 核两端 SHA、128×128 子矩阵和累计值，grantcheck 另核四列。 grantcheck 独立核签名片数 13、14 与矩阵 8–22 的整表。 DISJOINT §8.9，扩至 500001 先核末 53 颗小区间及最后两颗 2246 个命中，code/qwide6.py 两次一致。 radialrows.sh 1024 1056 3，radialrows32.txt 两遍一致。 radialrows.sh 1024 1028 的 3–10 片，radialrowsall.txt 两遍。 radialshort.py real，1219 颗、7014 次局部检验、241920 个异对，两次一致。 code/radiallevels.py 两张表，243139 个含对角无序对，48 格逐一核收据。 radialleadreal.py 两遍，7112 个素因子，186 个零向量。 code/radialblind.py 中按行求和与按对算的 (3295) 交叉核对了 6 组总价及异对区间。 code/radialhaar.py 17576 组、2184 个行界、四个含符号全表和 320 个小素数常数，均用有理数核验。 第 23 片 3908854610 个短倍数标签，11184477148 次 w≤27 访问。qjoin 核两端 SHA、128×128 子矩阵和累计值，grantcheck 另核四列。 grantcheck 独立核签名片数 13、14 与矩阵 8–23 的整表。 code/qwide7.py 末两颗 top 的 1121 个标签、末 512 个 top 的合计与 8 批独算，55 个标量及 768 格。 code/radialhaarreal.py 与 code/radialjoint.py，359173 个位置，160 个半正定检查。 grantcheck 独立核签名片数 15 与矩阵 8–23 的整表。 radialjump.py 与 radialjumpreal.py 各跑两遍，1077870 个奇素数系数，4570 组约数和，7112 个真实位置、7212 对幂与 243139 对。 radialsubset 与 radialsubsetreal 各两次。1077870 素数，24 个 Schur 行组，110 块，243139 对按度数的合计逐列与 (3345) 一致。 FOLD §4.11 至 5632 块累计 207906231035 颗，前两片合并 96106 颗、2494469506 个有序项，计数与 PI4 一致。 RADIALCOUNT §3，25211 个子集、1080 个组系数、317836 个端点与约数组合，三表次数上界由 code/radialcount.py 逐项核对。 RADIALFILTER §3 以独立幂求和核 52920 个单侧格和 135602 个端点约数组合，含 8 类例外积，见 radialcert.cpp、radialfilter.py。 FOLD §4.12，低片 2–4 的 7022974 颗、1098955416146 个有序项通过逐片核验。 RADIALPOWER §5，605 个系数、5500 个核元、110 块，k=16 的 269 个集合；1219 颗、243139 对三列与 radiallevels 原公式相符。 三份额外筛与分次数表、SHA 及两次 radialfilter.py price 一致。 40,006 个轨道项，137,389 个输出格，135,602 个端点约数组合。两次 radialpowersift.py check 一致。 第 24 片 2675088152 个短倍数标签，7629709501 次 w≤27 访问。qjoin 核两端 SHA、128×128 子矩阵和累计值，grantcheck 另核四列。 17640 个符号不限的独立余类格，5145 个 Δ，21610 个 n,d 组合，5363 个有重复。 grantcheck 独立核签名片数 13、14、15 与矩阵 8–24 的整表。 四表合价两次，恢复 (3201) 四项上整值。 三份主表及两遍 radialpowersift.py price。 markedcap.py 两遍快速实现，跨类 182 个真标签，97 个上提；markedmean.py 两遍。 code/capmoments.cpp、capmoments.py 与 capscale.sh。六份主表和两份对照表，7244 个短表标签，十六进制读回后按有理数定价。 capmoments_15015_251_8_40_17_2_15 的原始表和有理合价，两次合价一致。 pairflow、pairmove、pairfloor。14 组 35 颗按无穷乘积和有限动作双重比较。 pairsuffix 核 82000 颗、2880 列及 174 个参照点，paircapcheck 核四分位和八分位，paircap.py 单独核能量、截尾与收据。 第 25 片 2932834676 个短倍数标签，8257555933 次 w≤27 访问。qjoin 核两端 SHA、128×128 子矩阵和累计值，grantcheck 另核四列。 grantcheck 独立核签名片数 13、14、15 与矩阵 8–25 的整表。 DISJOINT §8.11 末两个 top 用 fibrekit 核 537 颗与 1363 次访问，16 个连续小批的统计及遮罩标量、768 个截位区间与大批一致。 firstsieve.cpp 16905 格、firstprice.cpp 66 列和 firstprice.py 的小表下界。 firstsplit.py 原 66 列复核，拆分多出的量逐段 <10^9·2^−150。 firstprice、firstsplit 两次独立跑 66 列，未拆分部分逐字节相同。 rescurve.cpp、resprice.cpp、rescurve.py；禁止项最小值 25725 个一致，97<q≤251 全部 319 个带项核对。 u=12 原两份扣款重放和条件表散列核准，rescurve.py join 12 核 319 笔直接价，输出逐字节相同。 grantcheck 独立核签名片数 16 与矩阵 8–25 的整表。 第 26 片 5964802187 个短倍数标签，16233466850 次 w≤27 访问。qjoin 核两端 SHA、128×128 子矩阵和累计值，grantcheck 另核四列。 grantcheck 独立核签名片数 13、14、15、16 与矩阵 8–26 的整表。 front.py count 6144 与 PI4 一致，fused 2597767239 项，spacing.py 核 32 批。 low43.sh 和 fold.py 三片重算，一致。 code/lowdirect.sh、lowdirect_extra.py、lowdirect_floor.sh 和六份同名收据，1477312111 个候选、144097855 个保留标签，三组小表逐一核对。 code/bridgesift* 和五份同名收据均复跑，28440 个方向、160 个向量测试、48 个价格和 4 个低段价格核对通过。 code/q31range.py 的 toy 与 universe、q31wide.cpp，2470 条真阶，344064 项宽乘，反向 350 格均重放。 code/q31quota.py 的 32640 格用整数重放，6 个素数的 2304 格另按指数向量直接核。 siftext.sh、siftext_cap.sh、siftext_check.py，含独立 43406 个有序对及 624 项局部恒等式。 code/q31plus.sh audit 和 q31plus.py 的 toy、universe，786432 项幂和 3395 个高位进位，110 格反向核对。 q31range.cpp、q31range.py 及 q31audit.txt，350 格按真 D 划分，20463972558 对中有 960622 颗真素数、73 颗 Γ>1。 code/bridgegram.py 核 82944 项，36 张表核小规模三值枚举及流割等值，证书重放一致。 fibrekit 全核低两片 97991 颗，selplus、topsel、polarprice、newcheck、puregram 通过。只取前缀分量。 code/q31plus.py 对照 180 格与 15477750718 个候选。code/q31unique.py 复核唯一重价所在 32477 颗整格的两阶、素性证书和单位数。 code/gramjoin.py 及 code/receipts/gramjoin.txt，两轮逐字一致。 SIFTREAL §9，code/siftreal*。28637988953 个筛前标签，9121098922 项模幂检验，3163923482 个保留者，GMP 核 120000 项，缩尺 3654 列及另 434 颗 1735 行收据重放一致。 code/halfstrip.py 与 code/receipts/halfstrip.txt，整数、分数多次一致。 code/gramdrop.sh、gramlift.sh、gramrows.py，独立验素、518 个有序对及 3072 个五点检验，收据多次一致。 code/commonline.py 与收据逐字重放两次一致。 code/siftdir* 的三张低表与五项 Python 重放均过。925 颗实测，64、256 两档方向各有 6060、83 个非零余项异对，样本不给总体界。 code/commonrect.py 两次重放一致，i=58 两个真阶均有指标 3,5 两列、10 全活跃，3,s,q 处方向相合指示量依次 1,0,0。 code/commonfix.py 两次重放通过，316 颗、16598 对、684241 低位状态、1762 项方向质量、584 次 (5158) 和 15240 组 (5168)。 code/toptilt.py sample 两遍，3–19 全表另重算一遍一致。 code/sharedzero.py 两遍，3265 对、5074 层、4617 森林。 code/siftcost*.sh、siftcost*.py 五份收据逐字复算通过。52 个合计以 2^-90 格重算，103936 个尾和，616 颗真素数及 32582 个无序异对。 code/toptilt.sh 三份完整表双算一致，code/toptilt.py 核 542342839 异对总数及逐轮比较。 code/sharednorm.py 逐行复加同替换式相等，32 个支撑例、10 行合并，复算逐字通过。 code/sharedcut.py 的 109497 个低位状态，两次相同。 code/commongrid.py 在 q=43,s=7 核 (23,2),(195,174) 的两行，13 个可用参数均过模 301 的四角检验，另核 6090 个共同差等式。两次重放一致。 maskfast.py 六组各两遍，zeromasktest.py 12000 价格表、96 小面板及 15908 个点。 三份 C++ 四种参数、四份 Python 收据，1077818 字母、9191 末字母拒绝核对、20 个独立高精度上界。 chordnorm.sh 与 chords.py 共 30330254 四元组，950605 轨道，9 候选中 1 颗因 Q=41³ 排除，八颗按四列核验。 code/transport.py 与收据 transport.txt。25378 个边缘组合、4069 组参数和 375583 次非零命中。 code/commonhigh.py 和收据。46625 个分拆、56277 个子群积分点、17133 笔截断损失、6155 颗真素数，23125 次 (5876) 投影。 code/last44.sh、pi4.py、front.py、spacing.py 和 fused.sh。 FOLD §4.16 的三片共 6451754 颗，932776236070 个有序项，三份收据复核通过。 FOLD §4.17 另核 80 块共 2835254973 个标签和 6656 块选择器。补充稿的数值与复核范围见 HANDOFF。
What this does NOT show: 这里的上界只覆盖至 2^41 的原价，后续窗口和双向交叉仍需另计。 未控制 (1613) 所余部分。 98.0886% 不适用于全部对角或异对。
Inputs still missing for the target: (284a) 对含更大端点的有序项或 (12) 的相应算术输入。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 继续比较 (284a) 与分方向后的 (336) 剩余预算。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-85
Lane / sub-task / target: A / 分裂和低位二阶矩 / N-COND
Headline (one sentence): 保留共同轴阶中的 top 幂，扩大原第六行的删除条件而总价仍为 .001642。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): (285)–(287) 及 POWER §2 全表，特别在 $j\ge2^{262},\ D>300001,\ C\le D,\ q\ge D^{.931}$ 的非零类型可不限轴比一并删除，零类型在 $R_p\le D^{.33}$ 时无需 q 条件。 由 (286) 得 (901)–(907)，未付 $Y>X^{x_0}$，$x_0$ 趋向 3/16，$Y\le X^{x_5}$ 只余二三分配的五个不同大素因子。 FOURGROUPS (919)–(932) 删除 (902) 整段，另付小于 2^−200，j≥2^128 时未付 x>.2−2^14(L+1)/j。 j≥2^262，x≤.201 只留 (950) 后两种非零型，q∥D。 按 (975) 迭代删除至唯一终集，新增范数合计 $<2^{-520}$。零型 (961) 在某个模 $d\mid r$ 同阶同方向者须 $>Q X^{-.001049}$。非零 (950) 共同一颗另三颗时，每个未空阶须有 $N_D>X^{.09763}$。 (983)–(995) 给出可同时更新的两组人数条件。第二种配置须同阶 >X^.0989374 且同组 >X^.4996874、任两颗 n 有 >X^.29669 的公因数。 (1017)–(1022) 给出按分裂模数分配剩余商的删除。(950) 未付时 (1026)–(1029)，n₀/rad n₀<X^.000626，至多去掉一个素数平方，例外限于八颗且 q|k。 (1030) 八颗 q<X^.100501，另一行共同素数 >X^.099999；(1034)–(1036) 限制同组因子与方向，q∤k 时任一对大因子之积比例 <X^−.199999。 (1053) 从 $j\ge2^{62}$ 已付 $Y\le X^{1/5}$ 的全部类型，增量 $<.0000000032+2^{-300}$。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 固定 schedule C、任意固定 parity、逐素固定目标及同一全体历史，删除条件限 $j\ge2^{15},\ D>300001$。 (901) 起还执行 (215) 第四行，按 (896) 定义 Y，(901) 的 s,e 用 (216)。 (973)–(979) 在 $j\ge2^{262}$ 原 (12) 下每种类型每窗至多两张互不重叠的初表，新增 GRH 仅 (977) 的两族 $([u,v],u,v)$ 和交换根次，$u\mid A,v\mid B$。两后果须先用 (960)–(961) 的额外条件和域。 DENSE §§1–2 依 PRUNE 的分表；§3 依 (950)、(960)。新增 (3) 的两域参数见 DENSE §§1、2.3、3.1、3.4–3.6。 (1017)–(1029) 取 j≥2^262，最多 j 套预定分配，每项至多 4τ₂₅₆(m) 个子群。仅追加 (255) 两域 (ma,u,u),(mat,u,u)，u|m、t≤X^(1/12)。 (1030)–(1036) 沿用 j≥2^262 的 (984) 与 (950)，另标记八颗大小的二进档。仅追加 (255) 两域 (b,u,u), u|m，b=qdv、m=q^(1−δ)v 或 q^(1−δ)ew，以及 b=qd[v,ℓ]、m=eℓ。 EARLYFIFTH §1 的 (933) 检验，基本删除如 (901) 及 ALLOWANCE 第五行；新增均用 (3) 两域 $(mf,u,v),(mt,u,v)$，$f\le X^{1/12}$，$t\le\exp(H/A_*), P^+(t)\le\exp(H/4)$，另用 (925) 两种根次和交换、$(a,u,v),uv=a$。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT (4)、(12)，P-GRH-13、14、24、39、42、54、55。 (923)、(925)、(931) 用 P-GRH-03。 P-GRH-45 (966)–(972)、P-GRH-120 (960)–(965)、P-GRH-122 (503)。 (1017) 用 (255)、(923) 与 DENSE §2.1，(1021) 只用有限正和。 (1030) 用 DENSE §3 的 (992)–(994)。 P-GRH-120、126 的 (1041)，(904)–(905)、(925)–(931)、基线 EXCESS §3。
Proof location (section numbers of this report): POWER.md §§1–3。 FIVEFACTORS.md §§1–4。 FOURGROUPS.md §§1–6。 OUTERSHAPE.md §§1–5。 PRUNE.md §§1–4。 DENSE.md §§1–4。 OUTSIDERAD.md §§1–3、5–6。 GROUPWIDTH.md §§1–4。 EARLYFIFTH.md §§1–6。
Most fragile step: 第二分支直接在 (46) 用条件二阶矩，保留 $q\nmid d$，对所有窗只应用一次 (47)。 对 k 的所有子积分别在两个指标都带 C 与都不带 C 时使用 (905)，再借 q 排除单颗越界。 (927) 中 q 不整除 k 时，额外的 q 必须由 n/(n,d) 抵消。 (954) 只在 q 不整除 k 的第二类用共同素因子计数。 (978) 按先删者计算，(982) 在同 D 的末表中先取 Y 最大者。 (994) 的标记必须与轴分配一起在同组固定，方能去掉 q。 (1057) 只在 d 为两低位真最大公因数时提取分母；(1064) 两颗不同的有序对只折半一次。
Numerical checks done (what, code location, result): code/power.py，有理端点、1045 颗最短关系及 11066 个真实投影均通过。 fivefactors.py 复核 15 行、143877 个子积、93632 个网格状态。 fourgroups.py 的 53369 个网格状态、8044 个有序项和 106476 个投影通过。 outershape.py 逐行核指数，四种幂次和 9803 个共同分裂键通过。 prune.py 穷举 2880 个逐次优先次序及数值外界。 dense.py 核 56 个精确仿射证书、435456 个整数及 2880 个次序。 code/outsiderad.py 核 4807 颗的 20589 次试验，含 1220 次模数重叠。 code/groupwidth.py 核 32 个仿射比较和 66589 条实际局部试验。 code/earlyfifth.py 验 50000 个奇数的 19 次矩、31252 个网格过筛样本、82024 个 Euler 因子。
What this does NOT show: 新增删除只用于原 (12)。不推出 T，尚未界 (919) 及更大指标的全部费用。
Inputs still missing for the target: (274) 在新增删除外的算术估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 核准低 top 的逐阶结果与 (215) 的可用差额。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-86
Lane / sub-task / target: A / 全前缀混合计价 / N-COND
Headline (one sentence): 只剩 2^38 以外标签，(274) 在 G+ 版允许 .0460，在 U 版允许 .0476。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): HISTORY §4 (288) 任一行的 (274) 可推出每个有限面板、同一全体历史上的 (12)，新集范数分别至多 .199913749354、.199917900642，故推出 (N)。备选 (220) 四组常数见该节。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 另需 (274) 即对每个整数 $n\ge38$、每个 $c\in\{0,1\}^2$ 有 $R_{\rm hist,grid}(n,7n^2)\le\delta+2^{1-2n}$，取 (288) 同一行、$Q=\infty$ 和该节给定的系数。备选输入用 (220) 替换此句，取 §4.2 指定的同一列面板及常数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT (12)，P-GRH-55、65–71、74、77–80、82、84、85。
Proof location (section numbers of this report): HISTORY.md §§2、4，MIXED.md §3.1。
Most fragile step: Q 变成无穷时把 100001 以上的参照另作平方和开方，前缀与参照双向混合只在确有计价的组使用。
Numerical checks done (what, code location, result): code/orderprice.py suite 35 3 有理重放六行，code/receipts/suite35.txt 逐字相同。
What this does NOT show: 还未排除超过算术界的真实尾部。
Inputs still missing for the target: (274) 或备选 (220) 的统一估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 让当前轮的零线奖励和该轮真实的转移核共用坏点集。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-87
Lane / sub-task / target: A / 两个起点的真阶比较 / N-COND
Headline (one sentence): 8256 万次配对抽样测得截止 C=4095 的偏差范数约 .00868 和 .00844，端点间的差异证据弱。
Claim type: HEURISTIC
Polarity: NEUTRAL
Exact statement(s): GRH §10.3 的各分量和配对差。平方偏差两端之差估约 .00000409，批间 SE .00000395。 §12 直接估 (1609) 有限和 .0036334540991，SE .00000901222633。 RANGESQUARE §3 的匹配子段对角差所报 SE 的 8.87 倍，约 74% 的差额来自 Γ 的额外权。 RANGESQUARE §4.1 的大 q 重放，原整段对角的 Γ²−1 增量估计不到已知下界的 1/4。 九段全范围抽样对角增量点估计至少低估 5.119 倍（由两窗的正项）。 原截断内 (1609) 约 92.68% 在 101–99991。 GRH §13，截断 (2651) 最紧 10 列的范数，Y=2^41，K^(1) 约 .0291253，K^(2) 约 .00813247，后者对角占 57.4153%。
Hypotheses / conditions (verbatim): 只取 $2^J<p=2CD+1,\ 300001<D<2^{300},\ q\le10^8,\ C\le C_0$，$J=38,39$，$C_0=1,7,31,127,511,4095$。采用 §10.1 分层和 .996 倍模型，GMP 验阶。 §12 改取实际 p 的两端 (2^41,2^256]、q≤99999989、C≤4095，按 §12 另报十个区间。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 fibrekit，P-GRH-41、42、49、62、63。
Proof location (section numbers of this report): GRH.md §§10.1–10.3，属估值。 GRH §12。 GRH §12.1、RANGESQUARE §§3–4。 RANGESQUARE §5.5。 GRH.md §13，ORDERGRID.md §5。
Most fragile step: C>511 的原始命中只有 43 次，最大单项与 SE 同量级。
Numerical checks done (what, code location, result): code/measured.cpp、code/measured.py 对照 10725 个候选，分批重读 3456 行，见 measured.txt。 rangeprobe 185760000 次，7020 行复算，见 probetotal.txt。 diagprobe 0–3 重放 3072 组，与原 rangeprobe 累计命中、总量、峰值相符，706 颗在 fibrekit 核验。 diagprobe 0–8 核 6912 个累计查询，1732 个小峰值。 GRH §12.3、probeshare.py 重合计 1152 项。 code/pairgrid.py 与 code/gridreport.py，185760000 次抽取，4608 个原字段逐字相符，五份 CSV 全核。
What this does NOT show: 非置信上界，不能替代 (274) 的全称量词。 SE 不覆盖截断风险。 真实两窗仅低段 (1609)−(1875) 对角节省就超过全截断同批估值的 5.64 倍。不把抽样作为误差界。
Inputs still missing for the target: 全部 C 和 D 上的统一控制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 以两个端点间的实算投影增量交叉核对。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-88
Lane / sub-task / target: A / 原核的当前命中与后续历史 / N-COND
Headline (one sentence): 当前的坏点同时限制零线贡献与下一步偏置，(297) 不再需要模型参照。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): (290)–(294) 不需 GRH。(297) 蕴涵原 (12) 全体历史的新集平方价 <.04，进而给 (N)。P-GRH-86 第一行假设 (274) 蕴涵 (297)。候选的 (295) 全投影范数 ≤.1021 是另一充分输入。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 另需对每个整数 $n\ge38$、$c\in\{0,1\}^2$，存在 (295) 三份变量、$0\le\beta<1$ 与 $0\le\rho,\sigma\le1$，均在 $2^{-6n}$ 网格，满足 $.001642+K+5C_1+5\mathcal H_{\beta,\rho,\sigma}((v_p)_p)<(1-\beta)/5$，定义见 HITFLOW §§1.1、2.1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §§2–4、10，P-GRH-47、55、65、77–80、84–86。
Proof location (section numbers of this report): HITFLOW.md §§1–2。
Most fragile step: 本轮的乘子为新集比例，转移用新旧并集，(290) 两份罚项在停止轮前终止。
Numerical checks done (what, code location, result): code/hitflow.py 核 1392 组数量，144 个停止实例，3366 个一次和分配及表中常数。
What this does NOT show: 模型吻合不能替代 (297)。形式表的原历史超支仍在。
Inputs still missing for the target: 在真实大阶和大 C 上验证 (297)。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用真前缀实算的全投影增量核对 (297) 的首个非空实例。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-89
Lane / sub-task / target: A / 原生小 top 桥段 / N-COND
Headline (one sentence): 3–13 的六段有限部分共有 61766 颗，连同增长上限 (280) 的无穷段总价可纳入原有余量。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): COMPLETE §4 及 CORRIDOR §3 的全部计数。$p>2^{38},D<2^{96}$ 按 CORRIDOR §1 两行筛，全部 $\Gamma=1$，价 ≤.000000085545772794。用 (281) 得 (298)。
Hypotheses / conditions (verbatim): 惰性素数 $p$, $D=[h,g]>300001$, $C=(p-1)/(2D)$，$q=P^+(D)$。3–7 取 $C<2^{20}$ 或 $p\le2^{52}$，11–13 取 $C<4096$ 或 $p\le2^{48}$。共同阶检查不限 C 的另段为 $2^{24}<D\le2^{27},q\le5$。计算和 (281) 均不用 GRH。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P93 和 fibrekit，P-GRH-42、62、64、67、72、83。
Proof location (section numbers of this report): COMPLETE.md §§1–4，CORRIDOR.md §§1–3。
Most fragile step: 复用只取三种素因子和原 C 区间，增长段的相邻比先放掉下整，计算上整放在各有限和最后。
Numerical checks done (what, code location, result): code/complete.sh、code/corridor.sh 及对应 Python。新增全 C 的 23 个 D，有限六段和复用 3939 个 D，最大 C=41825。
What this does NOT show: 未控制无穷多阶上的剩余大 C。
Inputs still missing for the target: (297) 的其它候选，尤其未删去的零线。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在不增加 (215) 费用下继续约束大 C 例外。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-90
Lane / sub-task / target: A / 真实阶投影基准 / N-COND
Headline (one sentence): 全 35 片在第 37 窗的投影增量约 95.23% 来自两个方向的跨窗项。
Claim type: FINITE COMPUTATION
Polarity: NEUTRAL
Exact statement(s): (299) 在 J=38 的区间见 GRAM §2，$G_c/(G_c+G_i)\in[.952317208,.952317211]$，$\|v(P_{38})\|\le.107977899031560$，$\sqrt{G_i}\le.006040171248834$。
Hypotheses / conditions (verbatim): 全部 $10^7<p\le2^{38}$ 惰性素数，$W$ 为其中 $p>2^{37}$，用 MIXED §1 (234) 的 $v$，不使用 GRH。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 fibrekit，P-GRH-65、84。
Proof location (section numbers of this report): GRAM.md §§1–2。
Most fragile step: 原价用另两列夹逼，G 列只用已证的投影范数比较，不能代替对原价的夹逼。
Numerical checks done (what, code location, result): code/cost39.sh、code/mixed.sh、code/gram.py，44388385264 次约数访问，188771988725193 个含新端有序项核对通过。
What this does NOT show: 跨窗比例不能外推，也不保证尾部算术命题。
Inputs still missing for the target: 全体大于 2^38 的候选。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在 2^39 重用每个切片的三个整数分子之和作为旧端校验。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-91
Lane / sub-task / target: A / 与前缀共同计价的桥段 / N-COND
Headline (one sentence): (301) 将零端和非零端的两段起点提前到 768、288，保留 .1022 的余项充分范数。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): [91] 在原 (12) 的首次 $n\ge1/5$ 轮用 (300) 代替 (215) 前两行时，(297) 的 $.001642+K$ 可换为 $a+\min(K^\sharp(U),K^\sharp(0)+\|U\|)$，且 (302) 成立。非零限 $AB\le\sqrt M/20$，零限 $C\le X^{.18}$，在 $j\ge2048$ 用旧行续接。 [92] 在 (301) 中同时增加 QUARTER §1 表、(306)、(460) 指定的零目标和 (309) 指定的两类目标，$a$ 改为 .00127534 即可。特别 $j\ge2^{224}$ 的零端 $C\le X^{.2494}$，以及 $j\ge768$、$q\ge D^{.9}$ 的零端 $C\le X^{.320}$ 都在内。余项全投影范数 .1022 的充分性不变。进一步限制斜率后的 (277) 形式表仍可超支。 (1155) 在 BLEND 的同一已付集合上取 a=.000369633，原六组和 b 不变。 EDGEWEIGHT §1 在 j=288，128<C≤256，B=40 取得第一矩系数 21.5741188。 CHARGED (1231)–(1241) 的十行。2^42 后的 (336) 若把 j≥288 的 C≤X^(1/6) 零型同时删除后仍≤.04921956，则足够；起点改为 320 可用 .09878409。 LINEPAIR (1311) 在 5·2^40 前缀给 J=288、320 余项统一额度 .07416278、.11079762。 BOTH (1312) 对 J=256 把可解零型与部分非零型放到同一共同阶，最大前缀 (336) 尚有 .00659067。 在 (1312) 的 J=256 上用 (1321) 与 (1332) 替换部分常值历史上界，(1241) 中 F≤.088023728262、R≤.078915471560，5·2^40 前缀可用四类统一 .00995542。 (1342)–(1343) 在 b=52 时可再付一批早段与晚段的高 top，5·2^40 前缀四类统一 .02662271。 (1354)–(1360) 以同一积分表的两个端点改进 (1314) 版本的 (1235)，实际短约数范围 36≤u≤256、0≤t≤u、46<h≤512。 (1352)–(1353) 用 (1351)、(1310) 和 (1332) 在 J=256、246 合算。 (1361)–(1365) 对 (1236) 的 i≥2 项再限 dP(d)^i<2^(H1−u)，在 (1363) 以整组余量减少主项及误差。 (1366)–(1373) 保留非平方自由项，若 18≤B≤64、t=u−B≥14、λ>0，用 (1372) 给 (1236) 的 A 付款。 另有 (1388)–(1396) 的逐约数递推，224≤j<768，有 top 限制 18≤B≤64，36≤u0≤256；(1395) 付短段，(1396) 可同 (1365) 等上界取小。 (1397)–(1403) 可在 (1361) 各补项限制停止后的互异素因子及其积，并以短区间和斜权减价，首项的转移不变。 (1374) 在原 (1353) 取 $b=48$ 时，$5\cdot2^{40}$ 后 $J=256,246$ 两行提高至 $.06082294,.03453913$，$2^{41}$ 后 $J=236$ 可用 $.00269335$。 对 (1419) 的条带，(1421) 给 (1423) 价格，(1426)–(1430) 给分裂列更细的格。 在 (1419) 上限内且 $226\le j<288,\ h\le17,\ H\ge101$，(1432)–(1437) 成立，可用原 (1421) 的证书条件按每个真 C 取小。 (1439) 中 $q\nmid n$ 的一次费由 (1446) 支付；$J=226,b_0=18$ 时至多 $.0006632505$。可随后用 (1447)。 (1536) 在 3072 块前缀用 48 对附加条带，逐支版 J=226、236 的最小有限额度 .00561795、.03942097。 (1569) 给 (1427) 四种列与 (1436) 两项替代。 签名至第 10 片，(1406) 的 226、236、246、256 逐支最低额度 .00594382、.03977506、.06416068、.08206364；改用 (1539) 时见 (1576)。 EXACTSIEVE §6 的 4640 格全部代入，(1406) 在 J=226、236、246、256 四行的新最低额度分别 .01047153、.04305264、.06652141、.08351475，换作 (1539) 看 (1592)。
Hypotheses / conditions (verbatim): [91] 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 其余为原 schedule C、同一新旧历史、每颗目标固定、任意固定 parity、$P_{38}$ 与所有 $p>2^{38}$ 的候选，移出标签限 $D>300001$。本卡只给上述估计，不假设 $\|U\|\le.1022$。 [92] 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 取原 schedule C、同一个新旧全体历史、固定 parity 和逐素数固定的目标；只在首次实际新集范数 $\ge1/5$ 的论证中，移出标签限 $p>2^{38}$、$D>300001$。第 4 节的形式变更只对变更前的真域使用 GRH，不把变更表当作真域。 (1155) 按 BLEND §§1–2 的首次超支历史和集合，GRH 同 [91]。 (1208) 的假设同 P-GRH-34。 (1231) 追加的使用范围为 $(Ca,C,C)$ 两族及第一族 $([60,Ca],C,C)$，$a$ 照 CHARGED §§1–4，和第一族 $(1,1,1)$。 (1320)–(1332) 同一面板首次越线，增加的 GRH 使用为 (1144) 两族 $(Cwa,C,C)$、$3\nmid Cwa$ 的第一族 $([60,Cwa],C,C)$、第一族 $(1,1,1)$，$w=\ell v$、$a$ 及各参数如 LIFTCREDIT §3。 (1342) 为 $39\le j<768,\ C<2^{d_j},\ q>2^{52}$ 上可解零型、$AB\le\sqrt M/20$ 或 (1341) 的非零型，$d_j=\lfloor j/12\rfloor$ 若 $j<256$，否则 $14+\lceil(j-256)/40\rceil$；另用 (1334) 两族 $(Cw,C,C)$ 和第一族 $(1,1,1)$。 (1389)–(1396) 取 (Cw,C,C) 两族，w=d,dℓ^r，3∤Cw 的符号条件再取 ([60,Cw],C,C) 第一族，首幂累计等取第一族 (1,1,1)。 (1397)–(1403) 仅用 SLACKSTEP §1 条带，$u-B\ge14,\ 46<b_i\le512,\ u\le256,\ 1\le i\le8$，GRH 同上。 (1374) 假定存在同一份额 $U$ 在四个 parity 上按 (1353) 逐列通过，且每个 $j\ge J$ 的 (1316) 满足 $R_j\le1000\,2^{(j-J)/90}$。 (1419)–(1430) 用 COUNTMEAN §1 的同一原历史和区间，(1427) 限 H≥100、1≤E≤42。只用两族 (Cw,C,C)、第一族 ([60,Cw],C,C) 及 (1,1,1) 的上述 GRH。 同 (1419)–(1430)，w 还包括 3 | d 时的 d/3 及其转移乘积。 (1439)–(1447) 取整数 $226\le J\le j<288,\ 18\le b_0\le48$，$2^{b_0}<q\le2^{48}$，非零型 $C\le2^{15},100AB\le\sqrt M$。GRH 新用两族 $(qd,q,1),(qd,1,q)$ 和第一族 $(1,1,1)$，$d\mid r$ 平方自由，$d\le 2^U$。 (1592) 用同一 GRH，保持 THIRDS §9.3、(1438) 及 WINDOWCLIP §1，签名至第 10 片、前缀 3·2^41。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): [91] 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §§2–4、10，P-GRH-03、25、30–35、44、47、55、65、84、85、88–90。 [92] 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §§2–4、10；P-GRH-03、13–14、30、35、81、85、91。 (1155) 另据 P-GRH-03 (1145)、34 (1154)、54 (1162)、BLEND §2 的原按项分配。 P-GRH-34 (1208)。 P-GRH-03、32、34、127 的 (1219)、(1224)、(1236) 输入与 (550a)。 P-GRH-32 (1310)，(1241)，FRONT §6.7。 (129)、(136)、(1237)、(1310)。 (269)、PAST §4、(1037)–(1039)、(1295)、(1298)、(1312)–(1315)。 P-GRH-32 (1334) 与 (1341)。 INTERVAL 依赖 (1209)、(1212)、(1221)、(1234)、(1314)、(1332)。 FLATROW 依赖 P-GRH-32、BOTH、LIFTCREDIT。 (1144)–(1145)、(1209)、(1216)–(1217)、(1314)、(1332)、(1360)，附加项不用符号折扣。 (1397) 续用 (1144)、(1209)、(1219)、(1359)、(1361)–(1364)、(1388)–(1396)。 THIRDS 另用 (1315)、(1332)、(1416)、(1419)–(1430)。 P-GRH-03、33 的 (1145)、(128)、(1440) 和 (1209)、(136)。 P-GRH-03 (1563)。 真指标立方分母的替换取 P-GRH-03 (1563)–(1569)，其它参数沿 (1576)。
Proof location (section numbers of this report): [91] UNIONBANDS.md §§1–5。 [92] QUARTER.md §§1–5。 NEWBANDS.md §§1–5。 EDGEWEIGHT.md §§1–5。 CHARGED.md §§1–5。 LINEPAIR.md §5。 BOTH.md §§1、3。 LIFTCREDIT.md §§1–5。 SCHURROW.md §7。 INTERVAL.md §§1–5。 FLATROW §§6–7。 JOINTCUT §§1–4，依赖 (1354)–(1360)、(1329)、(1332)。 POWERWALK.md §§1–6。 SLACKSTEP.md §§1–5。 STOPPING.md §§1–5。 POWERWALK §7。 COUNTMEAN §§1–6。 THIRDS.md §§1–5。 MISSINGTOP.md §§1、3–5。 THIRDS §§9、9.1。 EXACTSIEVE.md §4。 THIRDS §9.3，前缀依赖 FRONT §6.10。 EXACTSIEVE §6。
Most fragile step: [91] (303) 大素因子可以不是 top，仍须先验 $I(r)\le I(M/\ell)$。逐组范数平方与总 Y 不能混用，(304) 必须先作 inflation。 [92] 在 (307) 固定真 C 后应用 Hölder，(309) 的一次矩与平方范数的付款各自不同，非本原关系必须按公因子计。 (1359) 的减项来自同一虚质量的下长度尾，不是另一个上界；(1332) 先于 (1214)。 (1364) 保留整整一位，(1365) 在无 3 列只减一半。 (1368) 仍有越界 dℓ^r，其误差在固定 d、ℓ 后按一个积分计算。 当 $a(d_*)=1$ 时可省最终层；(1402) 扣的是改价后留存的下界。 (1424) 的乘数在总下长度计算，分裂误差在总上长度计算。(1427) 的 12.5 仅在 y≥B 时用。 (1434) 先在原命题删 3，再取有符号列。(1435) 降 H 一格。 (1441) 在 p−1 分母时要有 5.15 而非 2.575。 逐支版只采用 matchaudit 在 (1536) 所标列的非 NA 结果。
Numerical checks done (what, code location, result): [91] code/unionbands.py，9240 格、5686 个小素数分支、601 个实际条件投影及六组前缀。收据终值 .199972581437655。 [92] code/quarter.py 的 18 行有理核算、R=12 至 2000、3233 颗实际惰性素数样本和 26098 组短关系，见 code/receipts/quarter.txt。code/saddle.py 以有理数核实 (461) 和 12 行 (460) 的比较，见 code/receipts/saddle.txt。 code/newbands.py、newcheck.py，9240 格和逐窗重算，第一矩部分 .000121213991。 charged.py、chargedcheck.py、chargeplan.py 合算十行，另对 (1235) 的 1248 个有理短和及 11101 个条带或截点核对。 linecost.py 用五张整格表，正式两表均取 g=8、b=16。 bothcheck.py 和 bothprice.py，六表双算。 code/{shortlift,liftcredit,liftcheck,liftprice}.py，214210 个见证、720 段、968 组、1506 条带及全表。 code/schurmix.py、schuraudit.py 核 160 项。 intervalcheck.py 核高段 8256 个区间，低段 3402 个区间，端点 131072 个、条带 2048 个。 15 张表与诊断逐字节相等，flataudit 独立重加 480 项。 jointcut.py 1563691 个终点，cutcheck.py 441 个虚区间与 8182 组价格核对通过。 walkcheck.py 核 185146 个约数项、65536 个奇数、8790 个价格和 762 个积分。 INTERVAL §6 在 (1353) 新算四组条带，480 个严格平方比较全部通过。 slackstep、slackcheck、slackcost 的 88807 个真实约数、192 组完整参数及 308 组条带比较 PASS。 stopping.py、stopcheck.py、gapcost.py，1563691 个终点、2184 个区间、336 个二维组合、308 个价格皆通过。 fullinterval.py 226 walk、flatcap.py walk、flataudit.py walkcap，四张表及 480 个严格平方比较通过。 code/countcover.py、countcheck.py、fineslack.py 与 fineprice.py 在 8 组证书上核 5760 条有理约束、81446 个直接乘积、99300 个递推位置。 thirdprice.py 的 540 段、18127 个 C、3456 组 Euler 函数比较均通过。 missingtop.py 的 1860 行和 119040 个二项式覆盖比较，missingtest.py 9911 颗实际轴序。 tapdeep、tapalign 两段共 2784 格，matchnew、matchnew0/1/2 的 2688 项严格比较全部通过。 exacttap 在原八组的通用与 10 支重算两列。 match110,111,112,114 的 3584 次严格比较。 code/exactcheck.py 与 exactsum.py，960 个端点、287245231 个权位置，专用和通用分别有 4408 和 4390 格严格下降。
What this does NOT show: [91] 两段以外还有很大的共同半指数。本卡没有给出 $\|U\|$ 或 (297) 余下算术部分的上界。 [92] 指数趋近 1/4 不包含完整的 1/4 端点，更未包含大共同指标的零目标。
Inputs still missing for the target: [91] (301) 的余项，尤其集中的大 C 零线。 [92] 按剩余实际阶和方向验证 (301) 版本的有限不等式。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 直接按 $I(r)$ 付有利的大 C，比较高矩界与逐标签界的适用范围。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-93
Lane / sub-task / target: A / 固定目标的配对与共享选择 / N-COND
Headline (one sentence): 在两轴公周期上，非零端的特殊 Jacobi 项和每颗只选择一次的约束都能保留。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (311)–(313) 的三种配对上界、(314) 及其三值线性规划加强均成立。对原 (12) 的实际加权并集，TOPPAIR (779)–(782) 成立，取空森林可把 (780) 乘性折扣直接用于异素数零零项。 (2640)–(2650) 给共同矩形中的三种类型价格，包括整数斜率、方差及只按真阶可确定的交点层数。 BRIDGEGRAM (4401)–(4404) 为同一历史逐项上界，(4411)–(4414) 用有向割精确计算任意带符号表的两格概率规划。 在 SIFTDIR (4900) 对 (4405) 另加 (4903)，(4926)–(4934) 控制三种非零份额，保留 m=(v,v′) 后可排除 3 同时整除两个余因子。 (5400)–(5405) 的矩形、截断和符号转移上界适用于整批份额 1 的同轮见证。 按 (5601) 后的顺序，(5607) 的较浅方向相合使异对指派乘积为零，(5610)–(5611) 逐点精确，(5614) 对任意森林成立。 (5303) 的前两项分别适用于 C=Γ=1 的对应整张子表与任一端落入所示列的有序对，范围不同。 (5646)、(5648)–(5649) 给原始方向轨道的精确指派，允许较深的零格在前。(5654)–(5655) 给任意真阶和深度的共同投影上界。 (5672) 把同一坏集的更新和当前零指派在同一局部 Gram 上分解，真实值不丢失。 SIFTCROSS (5769)–(5775) 同一份额跨 top 相交比例的逐列扣款，(5774) 给 (5631) 的线性充分条件。 (6010)–(6015) 对共享 Gram 的同一指派加同时分格约束，原越线实例不丢。 (6101) 非零格在当前轨道内按相同目标的有向差限流。对 (5648) 可同时加 (6105)–(6106)，完整零格与其它行的交叉矩保留。
Hypotheses / conditions (verbatim): 任意有限惰性素数面板，采用 D-CRIT 的原 (12)、原 schedule C 及同一个新旧全体历史。任一共同 parity，每颗各取一个在所有低位与行上固定的目标。上界计算时 $1\le c_-\le c\le c_+$。不需要 GRH。 本续取 p,t>5、3 mod 4 的同 top 素数，允许自项。D≤300001 时 Γ 取 D/max(h,g)。 SIFTDIR §§1、4 取其 (4900)–(4904)、(4926) 的同一实际历史与 K、T 和份额，未用 GRH。 TOPTILT §1 的同一历史、同一目标，(779) 取空森林。 (5648) 原真实历史，(6106) 需保留零格原轨道列。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT (4)、P19 (R2)、P26 (L1)–(L2)，P-GRH-28、38。 本续用 P-GRH-28、42、95 的 (114)、(115)、(173)、(792)、(795)。 BRIDGEGRAM (4401)–(4407)、SIGNENERGY (791)–(792) 和本卡 (313)。 P-GRH-42 的 (173)，本卡 (312)、(779)–(780) 与 SIGNENERGY (792)。 SHAREDCUT c07ed4c38，CHORDS 113e30536，P-GRH-47 (6103)。
Proof location (section numbers of this report): SELECTOR.md §§1–2，TOPPAIR.md §§1、3–5。 ORDERGRID.md §§1–3、5。 BRIDGEGRAM §§1、4。 SIFTDIR §§1、4。 TOPTILT §§1–3。 SHAREDNORM §§1–2。 SIFTCOST §1、§§3–6。 SHAREDCUT §§3.1–3.4。 ZEROMASK §4。 SIFTCROSS §8。 CHORDS §4。 TRANSPORT §§1、3。
Most fragile step: (313) 扣除三种字符对，频率条件本身可有交。在混合项需要相合阶下界。(781) 只能把子项差整体转到 Haar。 异对只用 1/2，即使一端 h=g。截断前 (780) 只控制整轮展开的非负项。 (5610) 中深度 j 不大于 i，除以 q^t 后的原始点才决定较浅层方向；模 1 单独读。
Numerical checks done (what, code location, result): code/selector.py 核 488446 次真实配对，大小面板 59、14146 条选择串，全部通过。toppair.py 核 2304 个二元等式、110592 个三元界、2336 组实际 CRT 投影和 270 个有权零零对。topsel.py 新计价至 2^41 的 64785 颗小 top，按 606 个样本表核整数公式。 pairgridcheck.py 枚举 181160 个局部法向量对与 49 颗小素数的 604 个有序对及 parity，另核 21065 对真阶，合验 381888 个数值。 P-GRH-84 的 36 张表和 13 个合成例。 code/siftdir_audit.py，见 P-GRH-84 (4942)–(4947)。 TOPTILT §4.1，见 P-GRH-84。 见 P-GRH-84 的 SHAREDNORM §3。 P-GRH-84，52 个价格以两种精度核验。 sharedcut.py 核 5303001 个当前点，139038 次部分投影。 zeromasktest.py 验 (5673) 分解及单位坐标强制。 siftcross_joint.py 两个小素数共 18769 对线和 (5775) 有理合成。 chords.py 两列四份额。 code/transport.py 的 4021 个真实轨道。
What this does NOT show: 线性规划没有声称能取到原二元问题的极值。对 T 不作扣除。
Inputs still missing for the target: 大面板上 (297) 一类的总尾价。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在完整小 top 组和较大 top 的稀疏方向上核算。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-95
Lane / sub-task / target: A / 约数和零线方向共用的上界 / N-COND
Headline (one sentence): 三个非零 Fourier 上界可以与部分辨认的零线方向一起用于原 (12)。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 按 (316) 赋价且同一方向必同号，(317) 给所选子面板的平方费用上界。可独立给零、非零类型非负份额。可换用 (783)–(788)。在已分配实际见证的 (12) 并集上，(789)、(790) 可逐分母取小。e>1 可按 (797)、(798) 替换 (316) 右端。
Hypotheses / conditions (verbatim): 原 schedule C 和 D-CRIT (12)，任意有限惰性素数面板、任何共同 parity，每颗的目标固定于全部低位与行，历史包括新旧两集。只对所需的一个子面板 $P$ 计费。取 $A_p\ge I(r_p)/D_p$ 和满足 (316) 或 SIGNENERGY §3 替代式的非负 $R_{pe}$。使用份额时再对两型分别缩放。(789)、(790) 的折扣组限定 $Q_p=q$ 及相等的零型份额。不使用 GRH。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT (4)、P19 (R2)、P26，P-GRH-25、38、42、47、93。
Proof location (section numbers of this report): ORIENT.md §§1–2，POLAR.md §§1–6，SIGNENERGY.md §§1–5。
Most fragile step: (164) 在跨分母后成立。合并只容许把不同方向放在一起，不能把同一方向的贡献拆散。
Numerical checks done (what, code location, result): signenergy.py 核 150248 个非常数层，signstrata.py 核 2188 个正权，polartable.py sign 每种 cutoff 核 21636 格。code/orient.py test，三种截断下逐一核对 710 颗、18217 个约数格，13 段 11 个累积整数分别相等，parity 位至 50000 通过。polarprobe.py 比较 2318 组 154821 项，polartable.py 在同 710 颗逐格核算，三组各 21636 格，均通过。
What this does NOT show: 没有证明足量的真方向在任意远的截断上分散。
Inputs still missing for the target: 未付部分在同一历史中的统一上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 分组计算至 2^39，对比实际跨窗与未分方向的 Gram 上界。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-96
Lane / sub-task / target: A / 同时分裂指标的素因子大小 / N-COND
Headline (one sentence): 共同指标上的同一组权允许把 (320) 的两组一起按 .000000703 计入 (301)。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): 在相同的首次超支检验中，原 $a=.00127534$ 增为 $.001276043$，可一并扣除 (320)。特别地对 $j\ge2^{64}$、$P^+(C)\le j$ 的零目标，所有轮可至 $C\le X^{.4686}$，$q\ge D^{.9}$ 可至 $C\le X^{.8072}$。其它参数见 (322)–(323)。同额度可用 (451)–(452) 扩张 (320)。按 (454)，对 $j\ge 2^{64},P^+(D)\le j$，零型可付至 $C\le X^{.4659}$，非零型至 $C\le X^{.3525}$。可再用 (455)–(459)，$j\ge512,q\le97$ 两型分别至 $.3596,.2214$ 次幂。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 原 schedule C、共同 parity、每颗固定目标、全体新旧历史，$p>2^{38}$ 为惰性素数，$D>300001$，$X=2^j<p\le 2X$，按 (285)、(318)–(320) 的实际类型付款，可将两个 $A_i$ 同时改用 (452) 或 (455)，使用 $(nw,u,v)$ 两域，$n=[u,v],nw\mid M$，重叠只取一次。使用 (290) 的首次超支或 (185) 的 $n\ge1/5$ 检验。指数推论用 (300) 处理 $C<X^{1/6}$。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT (4)、P209 (W2)，P-GRH-03、13、47、85、88、91–92。
Proof location (section numbers of this report): INDEXSCALE.md §§1–3、5–6，§4 给检验和限制。
Most fragile step: 同窗 $D_t=qdw$ 后必须保留 $C_t$，行权的分子为 $C_t\pi(C_t)$。$W$ 的负幂损失在两次 Hölder 中均需扣除。
Numerical checks done (what, code location, result): code/indexscale.py 的有理常数、指数表、6147 个真阶行和与 11199 个整除组合通过。code/coupled.py 在 3275 颗上检查 17593 个分裂三元组，含 2518 个共因子情形。code/primeweights.py 和 earlyweights.py 的 248 个参数、1138 颗和 24804 个混合项通过。
What this does NOT show: 不能把光滑 $C$ 的特例用于 P-GRH-81 的大素因子 $C$。不证明真实底数的 GRH 不足。
Inputs still missing for the target: (301) 的余下跨轮费用。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对 $C$ 含很大素因子的部分保留真实阶对应的整数整除信息。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-97
Lane / sub-task / target: A / 2^39 的完整投影和前缀交叉 / N-COND
Headline (one sentence): 所有 10575634156 颗标签在 (12) 的平方价至多 .009991316980514641，(297) 已验至 n=39。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): [97] (324)，新窗投影范数 ≤.005640781231496，新增投影平方价的交叉占比在 [.956232613,.956232617]。保留原前缀价格后，全取投影的 (297) 左端 ≤.101598575474126。ROWENERGY §3 的 503352305 颗，502578642 个不同的 D，(861) 的 G 列 ≤.006189227536041790。(865) 在 q<251、d=3 时 ≤.000116323636387083，251≤q<1001、d=2 时 ≤.000478865975751567；再加 1001≤q<3001、d=2 后总计 ≤.000899730357047689。 [94] 46030 颗，263261306 个含对角半矩阵项，按 (312)–(314) 的四种上界如 SELECTOR §3。替换后 (315) 的分数版本 ≤.009091124935034729，§3.3 的合计为 .199984687445425 以内。
Hypotheses / conditions (verbatim): [97] 仅取惰性素数 $10^7<p\le2^{39}$，按 (299) 在 $2^{38}$ 分段。任一共同 parity、每颗固定目标、原 schedule C 下的任一新旧全体历史，所有标签及自项均计。费用界不使用 GRH。ROWENERGY §§3–4 另取 2^39<p≤2^41、q<3001 的全部惰性素数，仅计内部。(297) 的数值检验将所有类型保留，删除只使本次左端变小。 [94] 全部 $10^7<p\le 2^{39},\ q\le31$ 的惰性素数，原 (12)、原 schedule C、任一共同 parity、每颗固定目标、原全体历史。不从价格中删除任何类型。数值合计用 (301) 的各组常数、$a=.00127534$、余项范数参数 $.1031$，没有假设已证真实余项满足它。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): [97] 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 fibrekit、D-CRIT (4)，P-GRH-65、84、88、90 及 d2c1cc3ab 的 256 块。 [94] 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 fibrekit，P-GRH-84、91–93 和 d2c1cc3ab 的全块核对。
Proof location (section numbers of this report): [97] BRIDGE.md §§2、8–9，GRAM.md §§1–3；ROWENERGY.md §§3–4 用 P-GRH-13 的 (859)–(866)，rowcheck.sh 复核 58420 颗，margcheck.py 另核 12935 张边际表。独立计数见 FOLD.md §1。 [94] BRIDGE.md §§2、8–9，SELECTOR.md §3。
Most fragile step: [97] 旧前缀平方价与含新端的两项分别给上界，不能从投影总价直接减原前缀价。 [94] 上端与负项内的下端分开取整。首十轮替换时先从原价扣除其下界。
Numerical checks done (what, code location, result): [97] code/gram.py 256 35 8 核全部片逐整数衔接、88682123880 次约数访问及 8 片独立原价相交，PASS。code/pi4.sh 从模 4 计数独立核对 10575634156，另用 code/ramcheck.sh 核 6623 个扩位算例。 [94] bash code/selector_rows.sh、bash code/selector.sh 3 13、bash code/selector.sh 17 31，code/selector.py 对照全部真阶并独立核对 2202 张表。
What this does NOT show: [97] 未给出整个第 38 窗的原 (9) 精确增量，不证明任意 n。 [94] 不能据此减少 W5 左边。没有针对单独真目标作等号断言。
Inputs still missing for the target: [97] 大于 $2^{39}$ 的无穷尾。 [94] 其它 top 与无穷尾。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用识别方向的前缀替换内部价，并给剩余 (12) 输入留下更多余量。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-98
Lane / sub-task / target: A / 零方向平均与偏差的分离 / N-COND
Headline (one sentence): 通过对共同模数的素数幂作有限平均，抽出零线的方向偏差且保持非零端 (105) 的方差价格。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (325)–(326)。对 $p>2^{39},C=1$ 的全部零型以及 $k\le31$ 的非零型，(327) 的三项成立。代入 $\Delta=.02$ 时上界为 .059266098027 以内。 (3178)–(3184) 给实际零型的另一方向分解，取原支撑时逐对不超过 (L3)。 (3185)–(3189) 在所有 $p>2^{41}, P^+(M)=q>97$ 上同时付四类零型 $1/C$ 份额的平均部分，每类的范数不超过 .019375283872。 (3207) 对 (3199) 同时控制去 top 后的小比率与共同方向的小约数，显式常数 (3214)，其余为 (3206)。 (3217)–(3224) 在每个约数上有精确对角系数 η，按 q,e,M/(qe),M 截断。两种方向核可以整体取小。 (3230)–(3237) 把每行的方向模数压至 max(P⁺(e),4T²)，平均补项的系数至多 j(e)/T。 (3253)–(3261) 将低方向上的条件平均限制在小于 k 个素数，其它分量合计至多 2^-k√(B*U)。 (3271)–(3280) 在真方向上只放宽低位约数，允许保留真阶重数。10 类 k=16 全真高阶 ≤.000013802178314390，改用全部低位半周期时 ≤.000004559329962492。 (3285)、(3288) 以一个或两个素数上的方向给出新上界，(3288) 可只用半周期及单个素数上的混合幂分裂位。零向量按 (3289) 单射到高一层。 RADIALHAAR (3320)–(3324) 把 P₁ 限到符合 (3321) 的加权线性检验，全部被截部分合计 ≤2^{−k}𝔙_{s,0}。 RADIALJOINT (3327)–(3331) 用原保留检验之间的差平方扣款并给同一 P₁ 的双侧根号区间。 对 (3282) 中每个 e 任取非空素因子集 S，(3339) 读到有限幂即可用 (3342) 的非负列扩大，所有 S 合用同一 J。 (3340) 全素数版 (3349) 的双侧截断 (3358) 将 T 的大小和 E 的乘积同时限制，单端总价共用 (3279)。 RADIALCOUNT (3361)–(3362) 的正系数按方向素数个数分别控制 (3349) 的次数部分。 RADIALFILTER (3367)–(3370) 在不记录整个扩展模数时仍可筛除每端的额外合数，包括额外素数已整除共同约数的情况。 (3371)–(3373)、(3376)–(3380) 在 x=u 对每个非空方向集合和素数幂分行，另取未读端点的 Euler 平方价。 RADIALPOWERSIFT (3382)–(3383) 以各 ℓ^h 的 β_h+(j_h−β_h)z 控制 (3373) 和截端后的同次数，二者各自不超过 W^0_r。 RADIALMEAN (3386)–(3389) 从均匀项重复权中去掉 (d,v,R) 的因子并用 r(i) 转移扣款，按 d 取两套界较小者。 MARKEDCAP (3390)、(3394)–(3396) 把零型 1/C 份在凸重排后移到 u，按 H_ℓ 的总标记截断，另对有非零端的均值配方。 (3398)–(3403) 联合标记长度与次数，用两种相反的随机移位对五个分段分别估截断平方。 在 (3404) 把共同历史的实际零比例放到带惩罚的几何路径。成对时 (3405)–(3407) 可在每次成功以后重分配同一份能量的价格。 FIRSTSIEVE (3484)–(3490) 的活跃零型价格、最早拒绝和二标记补回。 RESCURVE (3492)–(3496) 以共同约数在长度、余数格中的最小 k 类条件质量代替两端主列。 无零点假设，(3497)–(3499) 在任意 1≤D≤X^(3/4) 的候选位置成立。 LOWDIRECT (3860)–(3867)、(3869)–(3894) 对 37≤q≤241 的实际高低两端，给出 G0≤Grest+(.030279871447+𝓓)²，𝓓 只读高表外的 C>1 或 Γ>1 例外。 BRIDGESIFT (3970)–(3997)，对 241<q<2^24 逐对减共同筛量有 (3973)，实际命中比例另可用 (3974)。 Q31RANGE (4110)–(4114) 的桥段标签在单位见证上的内积至多 5∑I(D)Γ/D，逐颗可整数上整。 Q31RANGE (4115)–(4119) 在桥段 q≤31 按真实 D 一次扣除，若 M≥2^J 且 CΓ≤M^(1/d)，全部 Γ 的质量落在 H 的额度内。 (4120) 追加 C³≤D 及 2^60≤M<2^63，真素性和费用仍服从 (4113)–(4114)，大模数操作按 (4121)。 (4419)–(4422) 用半正定约束将多张交叠的非负行表共同用于 (4409)、(4410) 的割，每一组只按其系数付费一次。 (4600)–(4638) 在辅助表两端分别作素性必要筛，(4627) 放宽到所有真 q≤P⁺(M)，允许按各真 q,e 混合完整 top 行。 (4423)–(4432) 允许按真 q 混合 Q=P⁺(M) 的行，保留 q 的整幂，(4430) 同时整笔抵扣两类内部的真价。相同组内的分层倍率有 (4427) 精确常数，也可改用 (4432) 的实际重数。 (4905)–(4925)、(4948)–(4949) 只需支付 c>B 且 d/c<H 的异对或两种高浓度同时发生时的超额。两种 D 按全表选较小的余量。 SIFTCOST (5304)、(5310)–(5319) 与 (5320)–(5329) 给 SIFTDIR 的二次型整列付款及活跃异对第一层方向差上界，(5315) 把剩余 Δ 限于 q<2^22、q∥M、M<min(q^9,2^160) 的 ℓ≥17。 (5625)–(5628) 的三段支付可用在同一 Gram 点，余下 (5630) 按各自的权另收。 (5704)–(5708)、(5724)–(5735) 在 10 类的 (5701) 份额上，K=4096 的 D 行 ν=1 平方价≤.009944634154406366+R_1，或 Dcost 的 H 行≤.009918305911942455+(96/97)L_1^+。未知平均仍须支付。
Hypotheses / conditions (verbatim): 原 schedule C，原 D-CRIT (12) 同一个新旧全体历史，任一共同 parity、每颗固定目标、任一有限惰性面板及子面板，两类型任意非负份额。$b_p$ 为非零型整体均值乘 $D_p$ 的上界，$v_p(d)$ 同时上界所有非零目标的 $V_p(m),m\mid d$，定义见 CENTER (106)。不使用 GRH。 (3181) 用同一历史、任意有限表，$w_p\ge0,\ r_p\mid x_p,\ P^+(x_p)<q_p$，含 $x_p=1$，可任选提升概率分布。 (3186) 须 $r_p\mid x_p\mid M/q^{v_q(M)},0\le w_p\le1/C$，按各自固定 parity 的符号合格表。 (3207) 对 (3185) 的任意有限子表 B，用真 r 和权 1/C，每个 s，奇数 1≤J,Z≤55，不用 GRH。 (3223) 对 (3185) 的任意有限表、真 r、1/C 权，(3222) 四笔取给定上界，截断如 (3221)，不需要 GRH。 对 (3217) 的任一行，T>1，截断按 (3236)，不需要 GRH。 对 (3185) 任一有限子表，取 x=u 和真方向均匀提升。T>1，整数 k≥1，U 满足 (3258)。只允许与尾约数 d 无关的端点截止，无 GRH。 CAPMOMENTS §1 的有限参数，ξ<2 只算辅助分布。 首次越线前，10 类，97<q<2^H，m 见 PAIRFLOW §§1–3。 (3185)，0≤权≤1/C，R0|R|15015 且 15|R0，13≤z≤P0≤97，额外素数按固定次序。 FIRSTSIEVE §1，同一放宽 q>max(97,P1)，P1≥P0，(3494) 分母保留非单位质量。 LOWDIRECT §1 的 42 个 top，Y=2^46，(3880)–(3881) 用 29–997，(3894) α=1/2。 (3970) 同时要求 3|M 和 P⁺(M)=P⁺(D)=q，(3973) 对不合格端取零抵扣。 q≤31，2^40≤M<2^60，C<2^15，不限 P⁺(M)。 d≥3、J≥60 为整数，h_D 与实际剩余份 τ_p 按 §4 取值。 在 (4900)–(4904) 的同一历史中，B≥1、3≤H≤97 为整数，按 (4907)–(4908) 给各项上界，单用非零份额时任意 parity，混合时取 10，无 GRH。 SIFTCOST 中 (5300)–(5308) 的实际桥段、同一历史、(4903) 测试深度至少 2^24，方向项限 10 列，未检验的高幂只作放大。 组 0 的 H_{5,63} 只读去掉 (4110)、(4120) 的余表，组 1 用 (3880)、α=1，组 2 的四种选择分别使用。 SIFTCROSS (5700) 的 R 真子表，σ=1 表示两端 3|M，使用 (4903) 到 2^24 或更深，同一历史。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT (4)、P26，P-GRH-25–27、38、65。 其符号检验用本目录 ORIENT §1.2。 本卡 (3178)–(3189)，P-GRH-38 的 j，CENTER (110)。 本卡 (3179)–(3183)、(3212)。 本卡 (3180)、(3232)–(3236)，P-GRH-45 (3249)–(3252)。 P-GRH-45 (3270)，(3257)，(110)。 P-GRH-45 (3311)，(3287)，(3275)。 (3371)–(3373)、(3282)。 (3187)–(3188)、(3367)–(3369)。 (418)、(3192)、P-GRH-45 (3392)。 P-GRH-45 (3392)、P-GRH-106 的有限正递推 (366)–(369)。 PAIREDSIFT (365)–(368) 与径向 (3182)–(3184)。 BARE §2.1、AXISCOUPON (1875)、P-GRH-84 同文收据。 FIRSTSIEVE (3484)、(1875)、P-GRH-84 的 (3972) 及 28 段表。 D-CRIT (4)、UNIFORM (173)、NATIVE §2.1。 P208、P211、COMPLETE §1、AXISCOUPON (1875)。 P-GRH-93 (4903)、(4926)–(4934)、P-GRH-84 (4625)、(4942)–(4947)。 P-GRH-93、98 的 BRIDGESIFT、SIFTREAL、SIFTDIR 及 P-GRH-84 的 (5303)、(5332)–(5335)。 P-GRH-47、84 的 (5616)–(5624) 和表格，本卡 (3891)、(4123)、(4944)、(5303)、(5315)、(5318)。 (4903)、(5306)、(5713)–(5723)、(5757)、(5766)、(5767)。
Proof location (section numbers of this report): SPREAD.md §§1–2。 RADIAL.md §1。 RADIAL.md §2。 RADIALTWIN.md §§1–2。 RADIALGRID.md §1。 RADIALSHORT.md §§1–2。 RADIALDEGREE.md §§1–2。 RADIALPUSH §§2–4。 RADIALLEAD §§1–2。 RADIALHAAR.md §3。 RADIALJOINT.md §1。 RADIALJUMP §1 (3339)–(3344)。 RADIALSUBSET §§1、3。 RADIALCOUNT §1。 RADIALFILTER §1。 RADIALPOWER §§1、3、4。 RADIALPOWERSIFT §1。 RADIALMEAN §§1–2。 MARKEDCAP §§1、3、4。 CAPMOMENTS.md §§1–3。 PAIRFLOW §§1–3。 FIRSTSIEVE §§1–3.2。 RESCURVE §§1–2。 CUBICREAD §3。 LOWDIRECT §§1、3–4、7–11。 BRIDGESIFT §§1–6。 Q31RANGE §§1–2。 Q31RANGE §4。 Q31RANGE §5。 BRIDGEGRAM §6.2。 SIFTREAL §§1–4、6–8。 BRIDGEGRAM §§6.4、7.1–7.3。 SIFTDIR §§2–3、7.4。 SIFTCOST §§1–5。 SHAREDNORM §§5–6.2。 SIFTCROSS §§1、3、8。
Most fragile step: 随机因子仅作有限恒等式，须按整块保留。实际并集与零型子表扩大只对未拆分的非负方向平方和单调。 (3182) 允许同一颗取两次独立提升，乘积核本身非负，单独的方向偏差不得按子表减去。 (3218) 第二步仅对整套约数，不能逐行取小，如 e=15。 缩短层后 rℓ 仍按 e 取，读到的幂指数还要处理 (3237) 的 ν。 (3253) 要含 v 的末素因子的所有剩余幂次，(3254) 按 v 取局部常数。 (3323) 在最大素数上使用去掉零指数后的 Schur 补，才能将所有行的单端价相消。 (3867) 限实际命中函数，(3894) 用 (3883)、(3892) 的算术上界。 (3991) 两端须共用 q，(3974) 是实际函数范数。 (5309) 用累计上界必须先合系数；(5313) 直接在同一二次型处分割。Δ 不是正和，不能对子表随意放大。
Numerical checks done (what, code location, result): code/spread.py，10108 个分布恒等式、528 个真实标签和各类比较通过。原已算 (108)、(112) 表按有理数重用，e>65535 有解析上界。 code/radial.py check 两次核 3348 个局部输入和 2855 对真方向。 code/radialsieve.sh 1、2、3，code/radial.py price 两次一致，3 张各 39087128307 个位置的表和 84 个下界检验。 radialtwin.py 两次，37776 个正项、2168 个约数对、228600 次指数与符号切分，12 行向上价格经逐行核对。 radialcore.py 2048 个模数，497 颗真素数，12 组，重复一致。 radialshort.py check 10107 次局部核对、14329 个计划。 radialdegree.py check，264 颗、27 个非平凡提升、四套 T、30 张表逐级核对。 code/radialpush.sh 1–3，两个单端筛各三表；radialpush.py check、price 各两次，312 颗小惰性素数和 656 个半周期。 radiallead.py 1159 个混合幂测试，含 45 个零向量。 见 P-GRH-84 RADIALJUMP §2。 见 P-GRH-84 对 (3357) 和真表的核验。 P-GRH-84 的 10875 个子集权。 P-GRH-84 在 R=105 的实项枚举和 668 个正格核对。 2916 次凸替换、10001 个配方。 CAPMOMENTS §4，短表逐项比较 57 个累计界。 PAIRFLOW §4 两组直接对照 6370 和 8400 格。 firstaudit.cpp 1443280 个小乘子、102900 项下和，firstprice.py 7052 组标记。 rescurve.py check 核 24414 个条件质量下界。 cubicread.py 验 54 组 Selberg 权，300 组位移。 LOWDIRECT §§6、11.1 的 42 轮。 (3997) 和 16 组短表。 P-GRH-84 的反向枚举及高位模乘检验。 P-GRH-84 复核 38073 个非空区间。 P-GRH-84 同文 §5.1。 27 个分段线性端点、1864 组方向统计，见 code/siftdir_audit.py、siftdir_real.py。 见 P-GRH-84 的 SIFTCOST §6。 见 P-GRH-84 的 SHAREDNORM §6.3。 (5768) 真表 5016 无序异对。
What this does NOT show: 未证真实方向偏差 ≤.02。仅用方向平均不足以计价。 (3186) 没有给 $\mathcal D^2$ 作上界。 (3206) 没有小量估计。 Δ、δ_Y 的全范围界、未付份额和其它轮均未由 (5315) 控制。
Inputs still missing for the target: 未付标签的方向偏差及其余投影。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 实测含真实素数和共同阶的两个偏差部分。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-99
Lane / sub-task / target: A / 方向的联合零点和 / N-COND
Headline (one sentence): 第一族高度 $16\lceil\log_2 N\rceil$ 的零点已给出方向偏差范数至 $2^{-42}$ 的统一精度。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): (329)–(333)。对单个候选，(330) 恢复任一混合子群的完全分裂指示。对任意有限上端的所有候选合并，(333) 与 (325) 的偏差范数误差 $<2^{-42} R^{-159}$，$1\le R\le16$。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。$M$ 奇，$N=2M+1>2^{39}$，$t\mid M$，$W\le(\mathbb Z/t)^2$。真幂候选直接跳过。对任意有限上端 $Y$，$N\le Y$ 和 $D\mid M$ 各给定 $0\le\alpha(N,D)\le1$，在真标签上代表已含 parity 标志的零目标份额。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P98、205，P-GRH-03、60、75、98。
Proof location (section numbers of this report): PRIMITIVE.md §§1–4。
Most fragile step: 忽略第二族时保留实积分。$P_f$ 只在方向的模 $f/\ell$ 纤维上取平均后去掉含 $\ell\mid(f,F)$ 的反演项。
Numerical checks done (what, code location, result): code/primitive.py，16128 个候选、299 次大范围距离检查、184 次正交分拆、260 个群、2220 组方向反演均通过。
What this does NOT show: 未控制不同域的联合零点和，不构成已证的 GRH ⇒ (N)。
Inputs still missing for the target: 真底数上方向偏差与非零型的费用上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 保留 (333) 的投影后对同一总域内的零点重数与权进行归并。
=== END CARD ===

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

=== RESULT CARD ===
Claim ID: P-GRH-101
Lane / sub-task / target: A / 同次数域的方向相关 / N-COND
Headline (one sentence): 两种相互分开的提升之差在 (340) 恢复指定阶和方向，(341) 只读第一族导出的单混合根域。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): [101] 在零点假设下，(339)–(342) 对任意有限 $Y\ge2^{39},1\le R\le16,0\le w\le\Gamma$，全投影加权范数的绝对误差小于 $2^{-13}R^{-159}$。再加 (343) 即得原 (12) 和 (N)。 [102] (344)–(348) 在下列零点假设下，$\mathcal B(Y)\le\mathcal P(Y),\ |\mathcal P(Y)-\mathcal P_{\rm z}(Y)|<2^{-15}R^{-159}$。加下列谱不等式得原 (12) 和 (N)。
Hypotheses / conditions (verbatim): [101] 对每个正奇数 $M$ 和每个正因子 $u\mid M$，取 $\zeta_M=\exp(2\pi i/M)$ 和正实根。数域 $\mathbb Q(\zeta_M,9^{1/u},25^{1/u})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 (343) 为对每个整数 $n\ge39$，(341) 用 $Y=2^n,\ R=2,\ w=\Gamma_{d,\theta}$ 时 $\mathcal B_{\rm z}(2^n)\le .1627$。可在每个 $n$ 存在 TWIN §1 允许的提升和凸平均。 [102] 对每个正奇数 $M$ 和每个正因子 $u\mid M$，取 $\zeta_M=\exp(2\pi i/M)$ 和正实根。数域 $\mathbb Q(\zeta_M,9^{1/u},25^{1/u})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 谱不等式为对每个整数 $n\ge39$，按 PACKET §§1–2 在 $R=2$ 有 $\mathcal P_{\rm z}(2^n)\le.1627$。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): [101] 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §§2–4、10，P-GRH-65、75、99、100 的前缀部分。 [102] 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §§2–4、10、P208，P-GRH-65、89、99、100 的前缀部分、101 的 (339)。
Proof location (section numbers of this report): [101] TWIN.md §§1–3。 [102] PACKET.md §§1–4。
Most fragile step: [101] 纤维在每处至少有三个方向。两个正项须在实阶更高时互异，两个负项已在所求层互异，且两次差分别去掉所有常数项。 [102] 局部块同时要有逐层差的精确对角、零行和与正半定性。$f\nmid D$ 时消去，$f\mid D$ 才能按真实阶望远镜。
Numerical checks done (what, code location, result): [101] code/twin.py 核 6074 对泛函，25 个素数位置，2233810 组形式标签和 9999 个模数的常数上界，通过。 [102] code/packet.py 核 144 套局部块、2608 个合计。code/smallpacket.py 实算 61570 颗小 top 真素数，$\mathcal P/\mathcal B\in(1.00773517999,1.00773518000)$。
What this does NOT show: [101] 未核验零点，未从 GRH 证明 (343)。混合域次数较低不改变最初假设的域。 [102] 没有对任意候选的 (346) 给上界，小 top 放大比不能外推。
Inputs still missing for the target: [101] 同一 M 上单根域间的带权相关估计。 [102] 第一族方向零点和在 (346) 上的加权平方平均。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 寻找有正系数且可按素因子分解的谱二次型上界。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-103
Lane / sub-task / target: A / 共同显式公式的次数和判别式 / N-COND
Headline (one sentence): 圆分模数与 Kummer 循环子群同时反演后，各层仍有正次数和 (351) 的判别式下界。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): LAYERS (349)–(354)。$\widetilde d>0,\ \widetilde A/\widetilde d\ge(\log M)/4-2$。原极点重数、次数、判别式对数和每个局部 Dirichlet 系数均满足 (350)。MULTIPLICITY (869) 对开带任一点的真实零点重数作两种反演，所得有符号整数均被 φ(t) 整除。 (1204)–(1206) 将原不完全留数比例降到次数至多 2m 的子域。t=2 时达到 2m 的项至少 m∏_{ℓ|m}(1+1/ℓ)，在逐元素置换表达中取到。 JOINTRES (1251) 对奇 m≥7、任意 u,v|m 保持 (1205) 的留数恒等式与 2m 次上限。 PRIMEFIELD (1270)–(1271)、(1275)–(1277) 对所有 $p\ge7,\ p\equiv3\bmod4,\ d\mid(p-1)/2$ 从一个整数行列式的八个区间判读真实素数 2、3、5 在相应子群内的成员资格。 (2774)–(2775) 对任意带原子测度，只要密度下界 >10kB，可取对称、各重数为 k 倍的点列，在 [-B,B] 对所有 C_c^4 测试保持 Fourier 公式且区间误差 ≤3k。 (2820) 规范 n 和正奇 a,b|n 的真零点，同时按分母及圆分模数反演，在 1/3<Re ρ<1 上每层非负并被 φ([a,b]) 整除。 PAIRRAY (2836)–(2840)，两位置整数约束 (2837) 唯一确定 $V$，(2838) 与两处真指数的指定线性关系等价。 (2876)–(2880) 给 m=a^k、a=3 或 5 的两位置分歧检验。另一底数 c=8−a 的同一整数证书，经逐层局部幂判别，在精度 a^L 准确比较模 a^(L−1) 的固定底数条件。 ALLFIXED (2912)–(2915) 给素分母双根域加 i 的每个子群固定域按投影直线和符号分解。每线两层在 1/3<Re ρ<1 的重数均非负且为 ℓ−1 的倍数。 DUALRAY (3527) 的真射线角色投影，$mT\le X^{2/\varphi(n)}/(2^{30}n^3)$ 足够。模 3 的 (3535) 在 $p\ge e^{128}$ 不用近邻例外，模 5 的 (3536) 只需 (3498)。 (3780)–(3781) 给两族域的逐素数根判别式，(3791) 在共同指标 $H$ 上从 $\ln(cH^3w)$ 节约至少 $(11/6)\ln H-\mathbf1_{3\mid H}(3/2)\ln3-\mathbf1_{5\mid H}(3/4)\ln5$。 LOCALFACTOR (4700)–(4709) 给两个分裂域在每个有理素数的归一化对数导数系数，差均非负。
Hypotheses / conditions (verbatim): $M$ 为任意正奇数，$W\le (M^{-1}\mathbb Z/\mathbb Z)^2\oplus\mathbb Z/2$，$H\le W$ 循环，域为 LAYERS §1 的 $E(M,W)$。$g^\circ,\widetilde g$ 依 (349)。对 (352) 另要求 $\log M\ge2^{1024}$。无 GRH 假设。 (1204)–(1206) 用奇 m≥7，(u,v)=(m,1),(1,m),(m,m)，次数上限 2m，最小性限于 G×C₂ 上同一指示函数的实系数传递置换固定点展开。 (2774) B>0，k 为正整数，μ 对称非负局部有限，∫(1+|s|)^(-4)dμ 有限，μ≥a ds、a>10kB。无 GRH。 (2820) 包括任意 2 部，n≡2 mod4 时先除去多余的 2。无 GRH。 此项 $a=3,5$，奇 $m>1$ 与 $a$ 互素，位置互异素数 $p>5,\ m\mid p-1$，每处给本原 $m$ 次单位根，乘子依次为 $1,-h$，$h\bmod m$ 任意。 (2877) 的 k≥1、1≤L≤k+1，位置 p>5、p≡1 mod m，乘子 1 与任意 −h，§§1–3 不用 GRH。 ALLFIXED §1，ℓ 任意奇素数、H 为 V⋊T 的任意子群。 DUALRAY §§1–4.2 的 (3525)–(3526) 与逐颗取参，需真 $Q,\epsilon_\psi$ 和 $Y$ 内的局部因子，不要求额外零点假设。 (3780)–(3791) 对任意正奇数 $m$ 与 $u,v\mid m$，两域取 $K=\mathbb Q(\zeta_m,9^{1/u},25^{1/v}),\,K(i)$，根取正实。共同指标式取 $m=Hw,u=v=H$，$H,w$ 为奇正整数。无 GRH 假设。 (4700)–(4709) 中 a 正奇，u,v 为 a 正因数，ℓ 为素数，s 正整数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P98、205，P-GRH-75 的次数、迹配对及延拓部分。 MULTIPLICITY §§2–3.1 和 ZETAR §2 的局部固定点系数证明，均不需 GRH。 TRACEFIT §1.1 的 Fourier 约定与反演，(2777) 不动点见自证。 (2820) 用基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 P98、P205 格积分的证明，(2313) 及 SPLIT §2.3。 (2836)–(2840)。 P-GRH-103 RAYTRACE §4、MULTIPLICITY §3、LAYERS §1.1。 基线 P205，RAYGAUSS (3127)–(3129)、VERTICAL §2.1 的有限角色、(3477) 的正交性，CUBICREAD §§1–2 的初等核。 (Z2)、(F1) 的全虚格证明，基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P-NTAIL-98、205。 (4700) 另见 P98 (Z2)、P205 §1.1、LIFTPOWER §3。
Proof location (section numbers of this report): LAYERS.md §§1–2，另 MULTIPLICITY.md §§1–3，经 (871) 以整数个置换分解证明 (874)，不要求辅助域有 GRH。 TRIAD.md §5–5.1。 JOINTRES.md §5。 PRIMEFIELD.md §2。 ATOMROUND.md §§1–4。 RAYTRACE §§1–5。 PAIRRAY §§1–3，自证。 RAMIFIEDPAIR §§1–3。 ALLFIXED §§1.1–1.3。 DUALRAY §§1–4.2、5。 RADICALDISC §§1–6。 LOCALFACTOR §§1–4。
Most fragile step: 在 $\ell$ 处只对与 $\ell$ 互素的部分作整投影。用小格的相对迹提出其行列式后，余行的圆分整除给足秩差。反演圆分模数时还需要 (353) 的上界。 在阶 2m 角色上必须有一条满长的平移轨道，其余方向不能同时出现。 在半整数跳点按左右极限定义重数，R 只需几乎处处为奇。 (2824) 以辅助圆分域的图像比较同一原范数商，只需剩余次数 1、2。 (3528) 的根数相位，(3530) 移动 $2k$ 次，合数因子严格在 $Y$ 之内。 (3785) 从有限 Euler 积的反射消去全部坏素数，(3790) 先证落在局部整数环再取迹。 (4707) 先选惯性群含 (0,−1) 的约化，(4709) 额外的根分母与 e(A) 互素。
Numerical checks done (what, code location, result): code/layers.py 核 462 个子群、29 个圆分迹矩阵、289564 次角色和、30456 个局部区间及相关赋值，均通过。zeromult.py 直接核 1165776 个群元素及 10260 行赋值。 code/triadsplit.py 验 18 个秩、模数组合的平移、CRT 分解及最高次数的项数。 jointsmall.py 在 61 组核 8945 个平移值。 detfour.py 在 517 颗素数上核 1591 个行列式，含 904 次直接排列对照。 code/atomround.py 1463 个有理周期例，101722 个单侧值，含 100 个端点例。 raytrace.py，298 个见证，96 个规范模数的 5234 个相对角色比较。 pairray.py 核 288 个单位置、4850 对和 221224 项赋值。 ramifiedpair 的三个模数穷举单位像与 2922 项逐层比较。 allfixed.py 核 411480 个逐元素不动点等式和 10462 个局部向量。 code/dualray.py（mpmath 1.3.0），140 项有理数测试及 48 项复数缩放诊断通过。 radicaldisc.py 核 32 个迹行列式、81216 个好处系数、3029 个幂等式系数、3078 项投影迹及 298296 组指数。 code/localfactor.py 的 26 和 12 行整环、630696 个字符及 93984 个局部差。
What this does NOT show: (869) 不要求相应的每个 zeta 商全纯。(2820) 只对列明的模数和区域。判别式下界不控制方向相关。 未限定只在留数值上相等的恒等式。 取整点列不一定属于真实 L 函数。 未从有限精度的假谱推出函数方程，不保证高分母真预测的大小。
Inputs still missing for the target: 能够排除 (338) 式稀疏聚集的整体解析控制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 核对这些层在有限 Fourier 支撑显式公式中的相容性。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-104
Lane / sub-task / target: A / 有限支撑的共同显式公式 / N-COND
Headline (one sentence): 多个子域相容的中心线整数点列即使通过了 (355) 的全部检验，也能令 (343) 与 (346) 的价格无界。
Claim type: CONDITIONAL
Polarity: NEGATIVE (against a method)
Exact statement(s): TRACEFIT §§1、5 的 (355)–(363)。对每个奇数 $M$ 且 $\log M=L\ge2^{1024}$，$W\le\mathcal A_M$，对所有 $g\in C_c^4(\mathbb R)$、支撑在 $[-B,B]$，$B=2L-12\log L$，用真实常数与指定的局部系数精确实现 (355)。同时有 (350) 的点列叠加和 (356)。可选取局部改动使 (363) 无界。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 限真域之公式及稀疏位置的选取。点列构造本身无 GRH 假设。在每颗 $p>5$ 同选两个非零剩余类，$p\nmid30M$ 按 LAYERS §1.1 读出该域上所有幂次，$p\mid30M$ 保留真系数。(363) 取 REPEATED §§1–4、QUARTER §4 的选择，首窗 $\log X_0\ge2^{2048}$，$R=2$，(341) 取全 $\Gamma$。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P98、P205，P-GRH-02、47、65、75、76、81、92、99–103。
Proof location (section numbers of this report): TRACEFIT.md §§1–5。
Most fragile step: 量化后用 (357) 消掉全部指定频率，(360) 先卷积再作 Möbius 差以校正真因子的点列，(356) 处理支撑外的纵坐标。
Numerical checks done (what, code location, result): code/tracefit.py 核常数、28728 个层次中 13119 次指定频率匹配，五例周期小模型校正后低频误差均小于 10^-10。
What this does NOT show: 形式点列不满足已知的完整 Euler 乘积要求。没有证明真 GRH 不蕴涵 (336)，也没有得到真表的下界反例。
Inputs still missing for the target: 必须对真实底数排除 (338) 型聚集，或控制同一整体亚纯函数所强迫的相关。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 停止仅由 (355) 推导统一上界的路线，回到直接控制真素数及未付方向。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-105
Lane / sub-task / target: A / (326) 真方向抽样 / N-COND
Headline (one sentence): 同批真阶试验中，全投影范数约 .06655，按 (326) 保留方向的上侧处理最坏约 .01251。
Claim type: HEURISTIC
Polarity: POSITIVE (toward (N))
Exact statement(s): GRH §11 表是截断抽样结果。最坏为 10，$C\le4095$ 时 $\mathcal T_{10}$ 的两种提升处理得到 .01172313 和 .01250630，后者批间 SE 约 .00006100。
Hypotheses / conditions (verbatim): $p>2^{39},\ 300001<D<2^{300},\ q\le10^8,\ C\le C_0\in\{1,7,127,4095\}$。不作解析删除，取 (334)，按 §11.1 取局部方向至 4096。依 §11.2 给定种子及浮点程序。无需 GRH 假设。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 fibrekit，P-GRH-01、87、98、100。
Proof location (section numbers of this report): GRH.md §§11.1–11.3 给出估计量和样本，没有将抽样当作证明。
Most fragile step: 单端自项只乘一次抽样长度。大 C 稀有命中及未决提升使样本对集中现象不敏感。
Numerical checks done (what, code location, result): code/polar.cpp 和 code/polar.py，123840000 次抽取、6116042 次命中，另核 2561 个候选及 24114 次方向比较，见 code/receipts/polar.txt。
What this does NOT show: 不是有保证的截断上界。$C>511$ 仅 30 次命中，无无限尾证明。
Inputs still missing for the target: (336) 的真素数控制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用真筛出的阶独立支付更多桥段，同时保留方向。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-106
Lane / sub-task / target: A / 共同指标一的零型桥段 / N-COND
Headline (one sentence): 在共同低位约数上分开两端作剩余类筛，付掉 $C=1,\ D\ge2^{68}$ 的所有零目标后仍可留出严格正的范数余额。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): PAIREDSIFT §§3–4 两表及 §6 的 45 行逐位起点。§7.2 在 $P^+(M)=q>2^{24}$ 给 (711)–(712)，用 $M$ 作双端筛，带符号时还要求 $a_c(M)=1$。§8 (713)–(717) 在 $q>2^{24}$ 给无符号表的范数 .026392297037457。在 J=47 对 10 的高六组范数至多 .023977260261025。$q>31$ 的 (364) 开根在 $J=68,80,120$ 对全部 $c$ 分别不超过 $.147223505833,.099978173568,.027466974924$。合用 (372) 后，余下类型验证 (336) 的充分上限可统一取 $.0047,.0524,.1186$。另由 NATIVE §6 (857)–(858) 仅用两端剩余类给前两行范数 .001450616346777、.005180174507544。 (3225)–(3228) 限 q、e、v 和 M，扩展至 192 位。两套共六行的正交价和端点范数按 (3228)。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 原 schedule C、共同 parity、每颗固定目标、同一新旧历史，初始前缀 $10^7<p\le 2^{39}$。额外付款只在 $p>2^{39}$ 按 PAIREDSIFT §4 的四条，已付类型不得再收费。前一个范数命题只用 $(1,1,1)$ 第一域。§7.2 单独的 (711)–(712) 在第 38 行取 $M=(p-1)/2$，普通核不使用首轮折减，10 的改进核另用 THREE §6 的三种条件。 (3225)–(3228) 取 (3185) 任意有限候选表，三种 σ_s；仅第一族 (1,1,1) 的 ζ_Q 用于 (370)、(176)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §10。P-GRH-30、43–44、52、65、95、98、100。 本卡 (365)–(370)、(712)，P-GRH-98 (3219)。
Proof location (section numbers of this report): PAIREDSIFT.md §§1–4、6、7.2、8，重放 §§5–6、7.4、8.3。§7.2 还用 P-GRH-85 的逐点上界，(653) 的逐点证明见 THREE §6.1。 RADIALGRID.md §2。
Most fragile step: 用上侧步长重新分组后才更新范数。乘法不是每个剩余类上的置换，直至越过筛积里全部素数才能在 gcd 类内用 (369)。
Numerical checks done (what, code location, result): code/pairedsift.py 核 21150 对局部真权及 290 行素数权。code/siftcheck.py 独立复算 253 项整数，code/siftsum.py 复价 23 个起点的 4 种 parity。closecheck.py 核 418 组，siftcheck.py 另验 165 项。§7.2 的无符号表再验 17400 对与 165 项。carrytest.py 在 41010 颗上核 59454 对，691 对专用补出的 3。conservecheck.py 用 116 位分母及逐次 Euler 和核 3 个实例、104 个平移。nativecheck.py 以独立几何和核 24 个小 top。 radialgrid.cpp 三表；radialgridcheck.py 独立验 429 个价格、230 与 290 个范围。radialgrid.py 和核对均跑两遍，(3228) 六行逐格核对。
What this does NOT show: $J=38$ 用同法会超支。上界偏大不能当作失败的下界。
Inputs still missing for the target: 未付近端，尤其 $q>97$ 的零线，以及其它 $C,k_p$ 的未付类型。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 刻画 (367) 在较大剩余类筛下的损失，优先处理大 $C$ 共阶重数。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-107
Lane / sub-task / target: A / 同一历史内去掉部分 inflation / N-COND
Headline (one sentence): 首次达到新集门槛前的同一份二阶预算可同时约束各有序对的低位重排和前缀增量。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): CONTROL §§1–3 的 (375)–(378)。任意非负递增 supermodular 到达奖励用一次 (376)。任意非负低位函数分任意坐标子集用 (377)，旧部分的范数取 .8 时根号系数为 1。
Hypotheses / conditions (verbatim): 原 schedule C、同一 parity、每颗固定目标、全体新旧实际历史，停在累计新集 (12) 平方价首次达到 $1/25$ 的整轮，末轮之后不再收费。指标的本块集合在 Haar 下比例 $0<b_{u\ell}\le1/\ell$，总代价期望至多 $B$，$C_\ell\ge0,C_\ell(1)=0$。所有表有限，(377) 只需 CONTROL §3 的非负低位函数及其上界。无 GRH。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §§3–5、10，P-NTAIL-181。P-GRH-79、88、100。
Proof location (section numbers of this report): CONTROL.md §§1–3。
Most fragile step: 只给定过去。固定 $r$ 的未来值用同一均匀数保留下标，$r$ 的系数对保留集不减，故优化后仍有 supermodularity。
Numerical checks done (what, code location, result): code/controlcheck.py，36 个小面板、329 个局部条件、45 个双条件、19920 个二元增量。真子点排序值不超过付费嵌套值，再不超过免费嵌套值。
What this does NOT show: 不允许把任意非零目标当成一条线。不能把 (377) 直接代回 (9) 的算术价格。
Inputs still missing for the target: 高度重合的真实方向上的算术重数仍未控制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验两层先前坐标同时去掉 inflation 时是否仍能节省。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-108
Lane / sub-task / target: A / (377) 双层实例 / N-COND
Headline (one sentence): 在 119415 颗真素数上，即使付足异素数有序项，(377) 的估计也低于原 (9) 单算对角的 .433867 倍。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): CONTROL §4.2 (379)。两轴均满阶的指定面板或其任意子表，在 P-GRH-107 场景的 (12) 自身平方价至多 $964319602199\cdot10^{-24}$。
Hypotheses / conditions (verbatim): $q=65537$，$1000<\ell\le5000<s\le60000$ 中的素数，$D=\ell s q$，$p=2D+1$ 为素数，$\operatorname{ord}_p9=\operatorname{ord}_p25=D$。任意固定 targets，真实新旧全体历史，schedule C，$q$ 不晚于 (373) 的首次达到轮。无需 GRH。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 fibrekit、D-CRIT (4)、(7)、(9)，P-GRH-107。
Proof location (section numbers of this report): CONTROL.md §§4.2–4.3。
Most fragile step: 固定第一层后 Haar 平均的上界是 $1/s$，从而第二层平方和中同一第一层的系数只需 $2\ell$。
Numerical checks done (what, code location, result): code/control.py panel 穷举 2699388 个候选，两轴全部幂与 gcd 测试，另直接核验 3600 个有序项。
What this does NOT show: 不估计这张表与其余同轮标签的交叉。绝对费用很小，不能把节省比例外推到大指标。
Inputs still missing for the target: (336) 余下的大尺度同轮重数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 将 (377) 的条件平均进一步用于 GRH 分裂项，测试能否省下一整个素数区间的最坏 inflation。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-109
Lane / sub-task / target: A / 首批因子和真实历史下的重数额度 / N-COND
Headline (one sentence): 原 schedule C 不改参数，用同一历史的前缀平均可以把逐阶重数额度付到临界常数 $-2-\log2$。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): FIRSTFACTORS (380)。$F(D)=\exp\sqrt{t(\log t+\log\log t-2-\log2)_+/2}$，$t=\log D$。在下列假设下，各轮所选单颗比例和的累计平方价至多 $4/X^8$。 另在 PRIMEMEAN (1116)–(1121) 的两类正核中，给定 (1117) 的人数及同阶重合上界，有 Z≤X^−8。两个临界常数含等号，超过时相应的抽象级数发散。 OVERLAP (2412)–(2427) 给同阶方向重合大小的连续界，ρ=1−β/2，m=2P^(−P)R^(−R)，cβ=−2−log(m²/ρ)。若 (2414) 则该表在同一历史上的平方价格 ≤X^−8。 (2428) 的两种正价格在 0<β<1 的任一左邻域统一抬高 cγ 任意正量即有发散表，仍满足全部改后 (2414)。 HISTORYLINE (2435)–(2449) 在 (373) 首次达到的同一历史上，对可解零型把 (2414) 的 cβ 增大 log 4，起点改为 X≥exp(exp(10^6))、D>exp(X^4)，其余网点不变。仍给平方价 ≤X^−8。 LINELOWER (2450)–(2462) 表明 (2436) 的常数在任意内点的左邻域统一上移，即有形式零线表满足新曲线而原核实际并集的平方价任意大。 (2463) 对 B=15^T，可在 (2462) 减半后同时限制每个本原方向及准确阶的人数。 ACTUALCURVE (2469)–(2471) 在同一 (373) 的实际历史把 A 表的常数也提高 log 4，并将 b 上乘的因子降至 Xi^(1+θ)，Xi=max(A²,A⁴/K)，K=√(kk′)，A=K/(ΓΓ′)。 (2470) 的非零异对还可用 (2489)；每颗 h=g 的非零型逐阶仅需 (2490)，不读方向。 (3000)–(3006) 两种逐阶额度 W1,W2 同时满足 (3002)，可用低位约数权或逐行取大的指数网格。 对任意惰性素数子集 $p>5$，定义 (3010) 的两阶对数质量。HEIGHTFOUR (3011)–(3013) 给 $\|A\|_{4,b}\le44(b+1)^{1/4}$ 和 $\sum_D D^{1/12}B_D^4\le2^{192}$，含 $3<\rho\le4$ 的一般式。 (3690) 对指数不超过 $X$ 的同核包按 $T$ 截断后总对数质量至多 $10^{49}T(X/T^2)^5\ln X$。
Hypotheses / conditions (verbatim): $X\ge\exp(\exp(10000))$。原 schedule C，同一 parity，任意固定真实目标和有限新旧全体历史，停在 (373) 首次达到的整轮。$v_p\ge0$ 仅在 $D_p>\exp(X^4)$ 非零，零型只取有解者。$c_p=1$ 对零型，$c_p=D_p/\max(h_p,g_p)$ 对非零型。每阶 $\sum_{p:D_p=D}v_p c_p\le F(D)$。无需 GRH。 后一结论只取可解零型候选，X≥4 exp(2^30)，仅 D>exp(X^4) 有非零的 0≤v_p≤1。N_D≤M(D)，对 ℓ|r、ℓ>q^θ_q 的每个素数 U_D(ℓ)≤3R(D,ℓ)²。分界只涉及 (1119) 的全体奇阶求和。 (2414) 另取 X≥4 exp(2^30)，D>exp(X^4)，原 schedule C 及一份完整新旧历史的任意子面板，Z 表仅可解零型，A 表任意固定目标，份额和网点见 OVERLAP §1。 (2434) 只在 OVERLAP §6.1 所定义的形式斜率表和两种正价格中。 (2436) 只用于首次达到时截至该整轮的零型 Z 表。 反向界 0<β<1，0<d₀≤β，ε>0，参数 (2451)，parity 10，目标 0，全部标签均为形式新集。 条件 (2470)，X≥exp(exp(10^6))，D>exp(X⁴)，单一 parity、每颗一次指定非零目标。混合目标另付 (2436)。 在 (3690)，$X\ge10^6,\ T\ge100\ln(100X)$。有限多个不同满秩子格 $\Lambda\subseteq\mathbb Z^2$ 的指数各不超过 $X$。每个非空有限包的素数互异，包两两不交，每颗 $p\nmid15$，在对应整格的所有 $(u,v)$ 上有 $9^u25^v\equiv1\bmod p$。只收包内 $\ln p$ 合计至少 $T$ 的包。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT (4)、(12)，P-NTAIL-33、180，P-GRH-107。P-NTAIL-168 仅作常数比较。 P-GRH-44 续的 (1105)–(1107)，752b393f1。 P-GRH-28、44、93，PRIMEMEAN (1122)，基线 P-NTAIL-33 的初等素数和。 P-GRH-107 (373)、(377)，P-GRH-28，OVERLAP §2。 本卡 (2436)、(2430)–(2434)，GROWTH §2，原 C 核。 本卡 (2440)–(2444)，P-GRH-28 (2404)、42 (173)、39 (165)、107 (377)。 RINGPAIR (2391)，PAIRORBIT §4。 P-NTAIL-33 (G5)，P-GRH-45 (2860) 前的核展开，ORDTRIM (1993)、(1996)。 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P-NTAIL-360 (M2)，辅助阶用法同 RATIOPRICE §2。 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P-NTAIL-317 (U1)、UNIT_BOX §§4、6.1、P-NTAIL-345 (N1) 与 346 (U12) 的逐组证明。
Proof location (section numbers of this report): FIRSTFACTORS.md §§1–5。§6 给出与 P-GRH-100 合用的条件推论。 PRIMEMEAN.md §§1–4。 OVERLAP §§1–3。 OVERLAP §6。 HISTORYLINE §§1–4。 LINELOWER.md §§1–4。 LINELOWER §5。 ACTUALCURVE §§1–6.2。 ACTUALCURVE §7。 ORDERRESERVE.md §1。 HEIGHTFOUR §§1、3。 PACKETWIDTH §§1–4。
Most fragile step: (381) 对已揭示的两对共用一次先前坐标，两个未来独立，故 (386) 在当前因子得到 $A_\ell^2$，此前的占位数在每一对各限一次。 (1123) 两类低位因子，以及 (1125) 之后每端独立取参数时的网格损失。 (2417) 对每一对先求局部指数距离矩，(2419) Cauchy 先保留 I(r)，两条斜率按 P,R 消去一次项。 (2447) 先在去掉大平方的对上插入 v，之后才扩回全表；两对未来各自独立平均。 (2460) 对给定一对到达后的私有因子重合收费。 按 (2473) 从整个条件表先去掉每个模数的大值，(2482) 对固定的共享深度逐颗投影。(2477) 第二式不对逐项开根的 Gram 矩阵假设半正定。 (3003) 只限一端，(3006) 的权放在根外。 (3012) 要在两轴精确 lcm 上归一，(3013) 最后才跨行列用 Cauchy。
Numerical checks done (what, code location, result): code/firstfactors.py 复查常数、132 个归并支撑配对、249200 个真实前缀平均的乘积，含 53648 个共享过去且有未来的情形，均通过。 primemean.py 核 5724 个局部项、37184 个有序对和 660 个子集。 code/overlap.py，2024 个局部项、230 格的两个有理 Cauchy 和 101 个参数。 code/overlapsharp.py 核 6300 个非空三元组项、1088 种标记、24720 对斜率。 code/historyline.py 核 960 个 Euler 因子比较、139 对、5021 个四标签投影。 linelower.py 穷举低位压缩后的 64 种到达集合、120 个条件均值和两个 top 的子集组合。 lineheight.py 核 506880 个 CRT 阶和 4658 个概率。 actualcurve.cpp 与 actualcurve.py 以实际两轴全周期核验 1661054 次命中和 1702 个四标签投影。 linecap.py 4096，39 个真实模数、264 个局部比较，1782 对中 72 对缩小。 ACTUALCURVE §7.4 以 linecap.py 4608 扩至 1832 个无序对，严格降低 74 个。 code/orderreserve.py 核 98 个局部因子，364 行，132860 个低位有序项，另核 j=2048、q=181 的实际素数。 heightfour.py 对 75 级、三组各 6541 个奇素数、11526 颗真表逐窗核对。 packetwidth.py 核 245 组尺度和三个网格各 177288 个位置。
What this does NOT show: 不估计超过该额度的部分。不推出 (9) 的相同改进，也没有给出最佳性。 (1121) 的最佳性只限两类正核，真实素数并未达到这里的上下界。 不从 (2434) 推断真目标、原 (9) 或实际 (12) 超支。 未否定真实 T 或 (12)。
Inputs still missing for the target: (389) 允许抽去一部分后的 (336)。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在较小 top 的一段区间用具体的低位乘积和 GRH 分裂项，测试能否实际扩大删除表。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-110
Lane / sub-task / target: A / 逐轮重数与 GRH 已付表 / N-COND
Headline (one sentence): 同一历史上可以每轮用 $290(\log q)^3/(q-1)^2$ 乘逐阶加权重数的平方，给出从 $q>2^{40}$ 起的 (402) 额外删除。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): ADAPT §§1–6 的 (390)、(400)–(402)。$q>5000000$ 每阶额度 $A$ 时平方价格至多 $290 A^2(\log q)^3/(q-1)^2$。$q>2^{40}$ 每阶可按 (400) 之前的 $W_q$ 付款，总范数 ≤.002376。另在以下剩余命题成立时得到 (N)。 另在 (3015) 中只用 (3017)，若 $t=\ln D,\ L=\ln t\ge512$，有 SMOOTHHEIGHT (3023)–(3027)、(3032)、(3035)。特别对 $q\le y_+$，$\ln\ln p\ge t/2-t/L^4$ 即全部删除；$q\ge y_-$ 时这一笔单独覆盖 (3014) 的 $H_p$ 已不可能。 对 (3015) 可直接去掉 (3037) 上两类及 (3039) 上的非零类，含 (3038) 的连续选择；共同指标不限。 (3054) 对任意奇 D≥exp(128)、√D≤H≤D² 及 n=min(ω(C),⌊4L⌋) 逐类给 2^14 J(D)H/t^(1+F(n/L)) 上界。 独立地有 PASTTRACE (3073)–(3074)，仅给真表较小系数即可预测下一段加权和，并由 (3083) 排除 (3066) 首段只增加分裂的改表。 NEARSPLIT (3086)–(3087) 可同步匹配 (3085) 的全部分量，(3094)–(3095) 给首层所需的额外互异位置。 ORBITMATCH (3100) 同时保留 (3099) 的整个单位轨道，检验 II 将模数提高到 λ/(2^21(ln λ)^2)，并有 (3108)–(3109)。 PASTMOMENT (3111) 只读 $j<e^L$，预测到 $\lambda\le L\exp(L/(128U))$，误差至多 $8Ue^{-L/32}$。其 (3118) 在允许更早改动时仍有逐方向的互异配对。 TWISTMATCH (3131)–(3132) 预测大进程模数内小混合方向的中心化和。再加比较表条件有 (3136)，(3139) 给首层补偿位置的两条真阶下界。 (3160) 在每个标号组成立，(3156) 和 (3157) 的剩余第一项由 (3162) 付清。 (3166) 以一批真阶上大约数的覆盖概率控制带权对数质量，允许粗部分上界 e^j，j≤T/5+1。 WIDEMOMENT (3421)–(3431) 给 (3422) 的 X^(1/4) 以内低段预测以及 (3428) 的累计计数检验。首段有差时 (3430) 必变号超过 W/512 次，因而 (3141) 不能全部通过。 FIRSTCHANGE (3432)–(3438) 在 h≤W/4096 时把累计变号中的 h 次限制在首个改动之后长 H 的对数区间。 ORBITCOUNT (3441) 有限平移的整数界直接夹住真素数人数，含任意取逆封闭的惰性类和单位轨道并。同窗可按 (3453) 有符号组合，约束 (2873) 中的联合真重数。 在 (3459) 下有 (3460) 的每一竖直区间容量，含 (3461) 的范围。 CIRCLEFILL (3465) 由 X/e 以内的系数延拓到 α∈[λ,λ+1]，误差 e^(−14000λ)+δe^(7800λ)。 LARGERAY (3473)–(3483) 读到 exp(L−1)，保留非逆闭同余类，频率 R 的误差 e^(−38T)，整数夹逼和带符号价格。 CUBICREAD (3497)–(3502) 从窗前的局部因子和例外位逐颗还原模 3 的五个联合轨道。 RAYFLEX (3512)–(3514) 给每个模 $4L_*$ 的单位类和真轨道的角色加权区间误差 $X^{-.49}$（按 (3513) 归一）。 FARPRIMES (3546)、(3556)。对任意奇分母 $3\le n\le e^J$，一个本原方向，只读 (3542) 远处惰性素数的一位可恢复 $5<p\le e^J$ 的全部该位，$B\ge192J$ 任意。 THINREAD (3558)–(3563) 在两个互逆类传回一位。对任意正整数 $b,H_0$，(3561) 的稀疏表上每颗一位、分母不超过 $\ln\ln r$，可恢复所有惰性 $p>5$ 的两个真阶。 REMOTECHANGE (3575)–(3576) 每一改位若须通过全部整数步长，就有逐段的倒平方根质量下界。 对 (3578) 的全体面板，在 (3581) 同时表示每颗任意一个有界的双轴阶函数，误差和余维为 (3582)，配对按 (3593)。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 原 schedule C、固定 parity、每颗固定目标、同一新旧全体历史，首次达到 (373) 门槛的整轮及之前。$v_p\ge0$，$\sum_{p:D_p=D} v_p c_p\le A$，任一 $d\mid r_p$ 和模 $d$ 的两个指数余类上 Haar 命中率至多 $c_p d/D_p$。(390)、(400) 只用第一族 $(1,1,1)$。只有推出 (N) 时再需对每个 $c=00,01,10,11$ 和整数 $n\ge39$，在 BLEND §1 的三组付款后有有理数 $0\le w_{ip}\le\chi_{ip}$，仅在 $q>2^{40}$ 非零，每阶 $\sum_{p:D_p=D}\max(w_{0p},c_p w_{1p})\le W_q$，$c_p$ 取 (391)，有有理数 $0\le u_{ip}\le\chi_{ip}-w_{ip}$ 使 (334)–(336) 换 $\chi$ 为 $\chi-w$ 后 $5L+\sqrt{\sum_q\min\{G_q,M_{0q}+Z'_q+2\sqrt{Z_qB_{0q}}+B_{0q}\}}\le t'_c$，依次取 $(.1810,.1690,.1601,.1639)$。 (3022)–(3035) 只需上述逐字 GRH。应用时 $p>2^{256}$ 为惰性素数，$D=[\operatorname{ord}_p9,\operatorname{ord}_p25],\ q=P^+(D)$，$t=\ln D,\ L=\ln t\ge512,\ c=2^{4/3}$，$y_\pm=(t/(3ec))^3\exp(-3(1/2\pm24/L)/L^2)$。 (3036)–(3051) 各记录参数逐字见 ROUGHORDER §§1–2，保持 (3015) 的假设，§3 唯一另用第一族 (1,1,1)。 OMEGAC §§1–2 的假设及参数，§2.1、§4 的素数和另用第一族 (1,1,1) RH。 (3073) 每次用一个奇 $m\ge3$ 的上述域，$\lambda>2k\tau,k\in\mathbb Z_{\ge3}$，比较表在 $n<e^\lambda$ 相同并在 $[-\lambda-2k\tau,\lambda+2k\tau]$ 满足 (3075) 的非负谱条件。(3083) 另取 (3064)–(3065)、(3068) 的首层，改值如 THREECHAIN §3。 (3086) 对给定奇 $n\ge3$ 用两族 $3\le m\mid n,u,v\mid m$，参数 (3084)。在 $p\ge X$ 可逐处换同一对剩余，$p<X$ 整行不动，各域在 $[-\lambda-S,\lambda+S]$ 通过 (3075) 的非负谱检验。(3094) 还需按 NEARSPLIT §4 选取 (3065) 首层及其改值。 (3100) 用两族的 $3\le m\mid n,\ u=v\mid m$，参数 (3098)，在 $p\ge X$ 各处同一对剩余，其他整行不动，所有 (3096) 都在 $[-\lambda-S,\lambda+S]$ 通过 (3075) 的非负谱检验。检验 I 用 $D_*=2n\tau_0(n)$，检验 II 另加 (3097) 的比较谱非负，取 $D_*=2n$，(3108) 用 II 并保留 (3065) 首层改值。 (3111) 用 PASTTRACE 单域及 (3110)，比较表在 $j<e^L$ 相同，在 $[-\lambda-S,\lambda+S]$ 通过 (3075) 的非负谱检验。(3118) 用 ORBITMATCH §1 的同两族和检验 I 或 II，参数 (3117)，整行从 $p\ge e^L$ 起才可改，幂次在同域同源。 (3131)–(3136) 用 (3130)、$3\le n\mid m$ 奇、第二族 $(m,t,t),1<t\mid n$。(3136) 另要求 TWISTMATCH §2 的共用局部表、(3123) 一次项、字符提出的二次项、各幂次绝对值界、$p<e^L$ 整行不改及 $[-\lambda-S,\lambda+S]$ 上 (3124) 的非负谱条件。(3139) 用 (3138) 和 (3065) 的首层及其改值。 POWERBOXES §1 的 s,U,y,R,d 与两型，素数求和只用第一族 (1,1,1)。 (3166) 中 T 为整数，H=ln T≥48，T−1<ln D≤T。§2.1 的零点使用限于第一族 (1,1,1)。 W 为整数 ≥4096，λ≥8192U，(3421) 的两类输入逐次取其一，假设及全部测试按 WIDEMOMENT §§1、3、4.1。 两列按 FIRSTCHANGE §1，首个差异位于 [X,X exp(λ/W²)]，支撑达到 λ+S。 按 ORBITCOUNT §§1、5 的全部范围、数据和共同权条件，逐份只用第二族 (m,n,n)。 按 VERTICAL §§1、3，d=φ(n)，λ≥e^32 d²，R=2^16 λ，仅第二族 (m,n,n)。 (3462) 和 (3464) 的逐项容差、正半定，GRH 取第二族 (m,n,n)。 (3473)，每份只用第二族 (m,n,n)；同频率、同窗才能合用 (3481)。 j≥2^200，只用第二族 (3,3,3)，输入在 CUBICREAD §1。 RAYFLEX §2 用第二族 (3510)，$\lambda\ge e^{40}$，其余输入范围见 (3509)、(3512)–(3514)。 FARPRIMES (3539) 只用第二族 $(n,t,t),1<t\mid n$ 的真域 GRH，以及 (3540)–(3542) 的取参和位。 THINREAD §1 取第二族 (3557)，参数 (3559)。 (3577)–(3593) 只在第二族 $(M,t,t),1<t\mid M$ 使用上述 GRH。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §§2–4、10，P-GRH-30、39、42、91、100、107、109。 P-GRH-30 (121) 只用第一族 (1,1,1)，P-GRH-126 (3015)、P-GRH-85 POWER §1.1。 P-GRH-30 (121)、109 (3011)、126 (3015)。 P-GRH-13 (43)、30 (121)、PRIMEINDEX §2.1 的 (515) 筛恒等式。 P-GRH-03 (6)、104 (355) 真公式、142 (3064)–(3068)。 P-GRH-75 (253)、103 RAYTRACE §4。 P-GRH-03 (3122)–(3125)。 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P50 (B4) 及本卡 (3042)–(3048)。 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P50 (B4)，本卡 (3047)–(3048) 和 P-GRH-30 (121)。 P-GRH-03 (3124)、(3125)，(3075)、(3115)，P-GRH-142 (3141)。 P-GRH-03 RAYGAUSS §2 的全部相对角色，WIDEMOMENT §§1–2。 P-GRH-03 (3455)–(3458)。 VERTICAL (3456)、(3458)、(3460) @ f97bcd193，P-GRH-45。 VERTICAL @ f97bcd193、CIRCLEFILL @ 57f10d25c、ORBITCOUNT @ 030cf66f8。 P-GRH-03 (3456)、(3458) 及基线 P98 (Z2)，(3477) 的复投影。 P-GRH-03 (3456)–(3458)、RAYGAUSS §2.1、(3477)，检验 (2229) 时另用 P-GRH-142 JOINTTRACE。 (3546)、基线 P135、CUBICREAD (3503)。 (3546)、(3558)。 本卡 VERTICAL、FARPRIMES，RAYGAUSS §2.1，P-GRH-60 的 REMOTE (2335)。
Proof location (section numbers of this report): ADAPT.md §§1–7。 SMOOTHHEIGHT §§1–6。 ROUGHORDER §§1–4。 OMEGAC §§1–5。 PASTTRACE.md §§1–5。 NEARSPLIT.md §§1–5。 ORBITMATCH.md §§1–5。 PASTMOMENT.md §§1–4。 TWISTMATCH.md §§1–4。 POWERBOXES.md §§1–4。 DIVISORCOVER.md §§1–3、5。 WIDEMOMENT §§1–5。 FIRSTCHANGE §§1–3。 ORBITCOUNT §§1–6。 VERTICAL §§3–4。 CIRCLEFILL §§1、3–4。 LARGERAY §§1–5。 CUBICREAD §§1–2。 RAYFLEX §§1–2。 FARPRIMES §§1–6。 THINREAD §§1–3、5。 REMOTECHANGE §5。 REALBLOCK §§1–4、6。
Most fragile step: (394) 用第一对的前缀函数作权，用第二对的已付深度算条件期望上界。对其余先前因子只在 (398) 用移位估计。 (3033) 用二次项控制非线性，$c>2$。下界在乘积概率上把截断前均值移到 $t-t^{3/5}$，不是截断后取独立指数。 (3092) 之后按左端权重缩放，右端需另付距离因子，最后整化。 (3114) 先对真谱找试验多项式，再用两表的已知矩相同来转移最小值。(3119) 后先消去偶次幂才用绝对值。 (3174) 从给定总指数恢复原概率，(3175) 的 Cauchy 必须分格点做。 两列相减只留下惰性一次项，远端高次幂从三次算起。局部秩按两列全部零点计，取中间特征值。 (3587a) 在全部坏素理想处本原化，重取延拓不能增加 (3590) 的列数。
Numerical checks done (what, code location, result): code/adapt.py 的整数上整给 289.685186205981，code/adaptcheck.py 独立展开 45 个局部乘积、60 个截顶和与 56 个真实低位条件最大值，并核对原 17 片的 (337) 更改。 smoothheight.py 的 84 个有限上界和 2048 位真阶两次网格外舍入通过。 code/roughorder.py 两次核 1739 组、94077 个奇素数、3283 颗真惰性素数的分解，收据相同。 code/omegac.py 验 330 套随机取根的平方权、19894 个有序项、19 个截断、5205 个阶对及 15 个指标指数。 pasttrace.py 两次核 170 个核值、36 个缩小系统、288 组扰动。 nearsplit.py 两次核 1928 组等号和 2430 组离散配额。 orbitmatch.py 两次核 45362 个逆矩阵元素与 43868 个分裂读数。 pastmoment.py 核 135 个小模型、10 个 67 阶例、19836 次幂次读数与 16 个核值，两次一致。 twistmatch.py 15584 次字符读值、614 组共同指标，两次一致。 code/powerboxes.py 验 1740 组与 6155 个真标签的分组。 code/divisorcover.py，525 次局部模型与 4500 个向量的条件概率还原，8111 个真实包含关系核对。 widemoment.py 检 84 次平方除法、288 个截面点、253 条累计路径和 144 对位置。 firstchange.py 核 720 个值、144 个范数、1133 个位置与 3496 次变号。 orbitcount.py 核 1468 个同余类、20252 个 Fourier 值和 25979 项阶比较。 vertical.py 核主列、非主列两项常数和 2^42 的充分条件。 circlefill.py §5，240 项扰动和指数常数。 largeray.py 核 2712 投影和 4516 颗素数的 3 部分，§6 两种错向实例。 cubicread.py 中 49 个等比和恒等式、45 份 Laurent 乘积、五类真位。 见 code/rayflex.py 的指数裕度检验。 code/farprimes.py 核 20130 项模幂及 1875 个精确整矩阵，另用 NumPy 诊断 1023 个矩阵。 code/thinread.py，13778 个角色投影和 2776 个真轴阶复核通过。 code/remotechange.py 的全部步长重叠 48 组通过。 code/realblock.py 反演 3537 次，投影 2472 次，坏幂同余 3423 个候选中 18 个保留。
What this does NOT show: 有高重数的剩余共同阶仍未付完。不能从 (9) 扣除本表金额。 (3025) 不保证该区间有相应大素数，(3035) 不排除四笔的合计。 (3073) 未限制预测值与分裂主项之差。 (3132) 尚须估计早期矩所给的预测值。 不限制超过所给变号数的补偿，不给真预测值上界。 未估 (3453) 中的未取整预测值，没有完成 (2873)。 不从模 3 位还原完整阶。 未估计 (3544) 这些高频输入的非线性组合，未实际算到 (3542) 的位置。
Inputs still missing for the target: 在 (402) 取走份额后剩余的 (336)。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 尝试只在高密度标签所在的少数低位上花掉 (390) 的均匀额，改进对大指标的覆盖。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-111
Lane / sub-task / target: A / GRH 下逐阶重数方法的界限 / N-COND
Headline (one sentence): 只保留所列 GRH 分裂估计等信息，原历史 (380) 的逐阶重数常数 $-2-\log2$ 已不能再提高。
Claim type: CONDITIONAL
Polarity: NEGATIVE (against a method)
Exact statement(s): 每个 $c>-2-\log2$、每个满足 (403) 的 $a$，可在一个真素数窗局部改底数实现 (404)–(405)、(413)–(416)。保留 (255)、(256)、(260)、(261) 和改动集的 (275)，但在原 schedule C 上固定零目标的实际平方价至少 $V^8/2$，抽去 (389)、(402) 两份后 (336) 左端仍大于 $.69 V^4$。逐阶上限只对该改动面板。 对 (2451) 的 B=15^T，还可在真惰性素数上改出满足 (2450)、(2463) 并使原核满足 (2468) 的形式表。保留 (255)、(256)、(492)、(260)、(261)；未改处真实，所选真标号改动前 (9) <X^(-.1)。 RAYFLEX (3511)。固定 $\lambda\ge e^{40}$，保留模 3、5，任意至多 $X^{.66}$ 颗允许指定深层轨道，使用至多 $X^{.34}$ 个分数位置仍同时满足 (3475)。 REMOTECHANGE (3567)–(3574) 允许任意有限初值，按预先指定的 (3559) 所有询问自洽，新增的累积对数权除以平方根趋零。初值可取 (3573) 或 (2229)。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 零点条件只用于改动前的真数域。取 $\eta=\min(1,c+2+\log2),\ a\ge\max(2^{30},(1024/\eta)^2),\ x=e^a,\ j=\lceil4000x^2/\log2\rceil,\ X=2^j,\ V=\log X$，改动处同升到依赖素数的幂，只取该改动集、parity 10、每颗目标固定 0。 (2450)–(2451)，GRH 同上，只在真实域采用。 该线性松弛只需真第二族 (3473) 及 (3510)，位置、轨道、基点及给定检验如 RAYFLEX §1。 真 GRH 调用为每个 i 的 (3557)，另 §4.2 取 (201) 两族 $(3,1,1)$；§4.3 沿用 (2229)–(2231) 的全部真域。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P-NTAIL-33、34、55、98、99、D-CRIT §§2–4、10，P-GRH-08、75、76、81、92、96、100、104、109、110。 P-GRH-109 (2463)，THRESHOLD §3.3，SUBFIELD §5，DIRECTIONS §§4–5，REPEATED §4.4，基线 P-NTAIL-55。 P-GRH-110 (3475)、(3514)。 P-GRH-110 (3512)、(3546)、(3562)，P-GRH-142 JOINTTRACE。
Proof location (section numbers of this report): THRESHOLD.md §§1–7。 LINELOWER §6。 RAYFLEX §§1、3–6。 REMOTECHANGE §§1–4、6。
Most fragile step: (406) 的偏移须同时保证 (407)、(408)。先在整个 $R$ 上排除非本原短关系，随后只在不同 $(q,R)$ 之间用独立性。在 (416) 抽出先行轮份额时保留原转移。 (2467) 先按轮截去过大值再用相互独立性。 (3518) 的两种范数须同时可用，(3521) 按有序对两方向分开固定。 (3571) 中两段同号，对角由减单位阵空出；后续各段须和此前位置完全错开。
Numerical checks done (what, code location, result): code/threshold.py 核 49 个短关系格、928 个低位组合、2224 个混合方向。缩小示例限制状态的平方价至少 .099282626803，见证损失乘范数 ≤.000002763149。 lineheight.py 同 P-GRH-109；截断和另核 19530 组。 code/rayflex.py 的有理流量 196 项、Legendre 内积 378 项均过。 code/remotechange.py，261 位素数、5985 项 CRT、3465 个矩阵。
What this does NOT show: 未证明真实素数存在这些标签，未否定原生 GRH 推出 (336) 或 (12)，未给无条件障碍升档。 (2468) 版本未保留 (275)，也不是对真实 3、5 的反例。 (3511) 不保证整数表或跨窗一致。 非真实整数表，不能通过所有步长的检验。
Inputs still missing for the target: 在真实整数底数上对大量不同共同阶的联合约束。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查原数域不同分母间可区分 (411) 投影与真实全阶的带符号相关性。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-112
Lane / sub-task / target: A / 用原历史控制 (12) 的剩余算术条件 / N-COND
Headline (one sentence): (417) 同时计算当前零线与分布变化，给 (336) 的可选放宽 (421) 及旧集 17 段历史费用。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): 同一历史上 (419) 成立，不用 GRH。下述两个条件足以推出 (12) 的新集部分和 (N)。第二个条件包含 P-GRH-100 的充分范围。PASTFIX (632) 及其 §2 可上界旧集在 (419) 中的转移价，$q>997$ 的四种范数 ≤.015223953595。另可用 (829)–(831) 逐行计价，取 OLDSHIFT §3 的 10 例，旧集前十二段加权上界为 .001424248347954，同时改动 (418) 的奖励。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 另需对每个 $c=00,01,10,11$ 与整数 $n\ge39$，在 BLEND §1 三组付款后可取有理数 $0\le v_p\le\chi_{0p}$，把零型权 $v_p/q_p^{v_{q_p}(D_p)}$ 按 (418) 计算，(334)–(336) 在 $\chi_{0p}-v_p,\chi_{1p}$ 上可取合格有理份额 $u_{ip}$。按 PAST §3 任一套参数，$A\le1/5$，$B+W_*+.4A-\rho A^2<.04$，各常数、分组与插值同该处。固定原 schedule C、parity、每颗一次指定目标及同一全体新旧历史。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §§2–6、10 和 fibrekit，P-GRH-79、91、95、100、107。旧集改进另用 P-GRH-93、94。
Proof location (section numbers of this report): PAST.md §§1–4，PASTFIX.md §§1–2，OLDSHIFT.md §§1–3。
Most fragile step: (420) 在 $wx<h$ 的二阶系数用 $s\le1$，对 $r$ 取上确界时必须有联合的 supermodularity。最外层内积界不能当成范数。
Numerical checks done (what, code location, result): code/past.sh 核旧集 330252 颗、53016710 个有序项，$q>997$ 旧项四类范数均 ≤.015829065077。code/allowold.py 核 46512 个标量点、36 个小面板、3936 个集合不等式。pastfixed.sh、pastfixed.py 复核 77638 轮及样本 2648 项与 1628 组选择。oldshift.sh 复核 658 轮，独立样本 13272 次选择与 k 组合全部通过。
What this does NOT show: 未在真实无穷尾部得到 (421)，未更改旧集证书或 1/25 门槛。
Inputs still missing for the target: 无界截断上 (421) 所需的剩余标签上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在共同指标为一的活跃零型上，保留历史能量和粗糙算术筛共同的节约。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-113
Lane / sub-task / target: A / 原 (12) 的同余条件与历史 / N-COND
Headline (one sentence): (423) 用所有未跳段的后缀筛控制活跃零型，末端补偿只需计一次。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): CREDIT §1 表的 1056 个系数满足 (422)，因而对 §2 的完整区间、按实际历史选转移的策略有 (423) 和正权替换 (424)。
Hypotheses / conditions (verbatim): 取 $c=01,10,11$，$R=15015,Q=2^{24},K=2^{-35}$，$s\in\{101,151,251,401,601,1009,2003,4001,10007,30011,100003\}$。$s\le q\le Q$ 逐素数，$w_q\ge1$ 非降，$H_q$ 如 (417)。列表 $(z_i,d_i,Y_i,a_i)$ 有限，$z_i$ 整数，$d_i,Y_i>0,a_i\ge0$，只在跳转时改变，给定历史下跳转概率至多 $r_q/q$，$1\le r_q\le2$。$B\ge0$，不要求独立。无 GRH。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 fibrekit，P-GRH-106、112。
Proof location (section numbers of this report): CREDIT.md §§1–3。
Most fragile step: 续段概率要除以 $D_q^0$ 才非降；补偿的概率须含末轮也未跳转，只有最后一段能收费。
Numerical checks done (what, code location, result): code/blocked.sh 对 1077846 颗算 1398 组。code/blocked.py 重算全部取小见证，code/credit.py 用真分数核 9207 个有限节点及一个不可省终点补偿的例子。
What this does NOT show: 未控制所有奇指标的联合费用，未证明原无界 (421)。
Inputs still missing for the target: 真实余表通过 (336) 或 (421) 的一致估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在多轮压缩中保留 (423) 的扣款和原密度上限。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-114
Lane / sub-task / target: A / 共同指标为一的桥段与原 (12) / N-COND
Headline (one sentence): 用两个随机约数和同余筛把共同指标为一的全零型续接点推进到 $D=2^{55}$。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): (425) 在 $(J,u,s)=(56,4,401)$ 时 (418) 的三类非平凡递推价格分别不超过 $.008763738935983,.022479829672345,.021355413568570$；改取 $(55,8,401)$ 时不超过 $.009154673429747,.023421563964204,.022267771232647$。本项无 GRH。按 (431) 与 (432) 合并，以下假设蕴含 (12) 的新集部分，因而 (N)。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 对每个 $c=00,01,10,11$ 及每个整数 $n\ge39$，从 $2^{39}<p\le2^n$ 的惰性素数表按 BLEND §1 三条和 TWOMARKS §6 四行（$J=56$）删除已付类型后，存在 (335) 所许的有理份额使 (336) 左端 $R'$ 分别不超过 $.0752,.0445,.0035,.0095$，或整套改为 $J=55$ 与 $.0752,.0434,.0011,.0072$。原 schedule C，每颗一次指定目标，同一 parity、同一全体新旧历史。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §§2–6、10 及 fibrekit，P-GRH-100、106、112、113。
Proof location (section numbers of this report): TWOMARKS.md §§1–7。
Most fragile step: 压缩之前固定策略，对压缩的期望用 (417) 的凸性后才改为可观察两枚标记。扣款 (423) 在扩大后用，角点按效率系数插值。已付的外层内积按 (419) 处理。
Numerical checks done (what, code location, result): code/twomarks.sh、code/markscheck.py、code/marksinitial.py 和 code/marksum.py。228 和 252 组，各 1077865 颗，766374 个动作测试，独立小表 5184 个输出、44361 个初始积、22545579 个约数和三类初值一致。
What this does NOT show: 不是 (9) 上界，尚未付完其余 $C>1$、小 $D$ 和非零型。
Inputs still missing for the target: 余表在每个有限截断均有满足条件的份额。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查不同共同指标和低位方向条件能否同时用于剩余表的计数。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-115
Lane / sub-task / target: A / (336) 所余的大共同指标 / N-COND
Headline (one sentence): $2^{39}$ 前缀中共同指标大于 511 的 12383 颗共同阶两两不同，补入小指标后最大重数为三。
Claim type: FINITE COMPUTATION
Polarity: NEUTRAL
Exact statement(s): RARE §§1–2 的 12 个阈值重数表、同轮共同低位和方向的二张表，包括 6073 个大指标内部的异素数对、1617 个同阶小指标搭配和全部自项。另在 §4 对已出现的 3240702 个阶追查 $C<16384$，有 1441 个阶各补入一颗，含 $C<4096$ 时 1414 个。对原 12383 个大指标阶另查 $512<C<2^{20}$，未添同阶素数。 ONEPRICE (2589) 的 14000 颗忽略符号时，分阶最大值合计至少 .004625132202961，共同上界 .001103983303782。 (2607) 和 RAYPRICE §6 的方向表及分配结果。
Hypotheses / conditions (verbatim): $10^7<p\le2^{39}$ 的惰性素数，$D=[h,g],C=(p-1)/(2D)$，原 schedule C，$E=\{p:C>511\}$，同阶搭配限一端在 $E$、一端 $C\le511$。§4 单独从前缀 $C>31$ 的共同阶出发，查同阶 $p>2^{39}$、$32<C<16384$ 及其与前缀 $C>31$ 的同阶交叉。§4.4 只取原 $C>511$ 的 $D$，在 $p>2^{39}$ 上查 $512<C<2^{20}$。无 GRH。 方向表同 (2589)；分配另为 RAYPRICE §6.2 的固定种子生成数据。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 fibrekit 和 D-CRIT §§2–6，P-GRH-97、98、100。
Proof location (section numbers of this report): RARE.md §§1–4。 ONEPRICE §6。 RAYPRICE §§4、6。
Most fragile step: 交换坐标时斜率的模素数归一化不同，不能直接比整数；同阶搭配不是小指标与大指标的全部交叉。
Numerical checks done (what, code location, result): code/rare.sh、rareclusters.sh、rarecheck.py、rarejoins.py。读 10575634156 颗，独立解码 3242249 颗，fibrekit 复算大指标全体，另试 3169275 个小指标，核 9771 个方向局部值。code/again.sh 与 code/againcheck.py 再验 6104087036 和 19740439529 个候选、1524 和 53 个幂同余命中。§4.4 另查 6436662685 个候选和 7 个命中，code/seven.py 复验。 code/oneprice.py 从原 RARE 的逐颗表重算，四组上下端分别仅差 10⁻¹⁵。 code/rayprice.py、raypack.py。9521 对有 4356 对严格下降，2304 份分配亏量全同，1002 份仅中间子集超限。
What this does NOT show: 没有证明重数在远端受控，不能把异素数上的平均分摊用于自项。
Inputs still missing for the target: (336) 在真实余表上的一致估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在此前出现重数风险的共同阶上向计算前缀以外作定向复查。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-116
Lane / sub-task / target: A / 非零目标真实条件均值及偏差 / N-COND
Headline (one sentence): 共同指标一、$k\le31,q>97$ 的非零型在 $2^{39}$ 后的范数至多 .013218385025235。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): NONZERO (433)–(440) 及 §4 的 (432) 新额度。J=55 四类余项上限 .0821、.0503、.0079、.0140。J=54 改取 .0821、.0482、.0031、.0093。§6 分片 (446) 对 J=54 进一步放至 .0903、.0539、.0076、.0145，对 J=53 可取 .0903、.0532、.0056、.0120，对 J=52 可取 .0903、.0503、.0003、.0056，(449) 进一步把 10 放至 .0026。§6.6 对 J=51 可取 .0903、.0509、.0006、.0114。再用 (537) 可取 .0904、.0520、.0025、.0130。J=50 以 (538) 及 (537) 可取 .0904、.0493、.0014、.0075，10 类按 EIGHT §§3、4.1 可放至 .0090。J=49 结合 REST (539)–(540)，四类可取 .0904、.0459、.0036、.0008。J=48 用 (567)–(572) 和 (538) 可取 .0904、.0498、.0006、.0099。(630) 把 J=48、49 的 10 分别放至 .0059、.0085。加入 (632) 后，J=48 的四类可取 .0904、.0512、.0074、.0114，J=49 的 10 可取 .0100。J=47 按 TANGENT §7.2 的八表，10 的上限为 .0037。按 (652)–(654) 可把 10 的 J=47、48、49 分别放至 .0048、.0083、.0109。EIGHT §5.3 使 J=47 的四类可取 .0904、.0480、.0048、.0048。J=46 时 01 可取 .0444（EIGHT §5.4）。再按 ROTATION (718) 用 .0904、.0462、.0006、.0009。或按 (719) 取完整半周期余表的 .1583、.0453、.0005、.0006。按 (732)–(733) 的七支，10 对 J=46、47 的 $R'$ 上限为 .0015、.0074，$R_M$ 为 .0015、.0075（PAIREDSIFT §8.4 的 R=255255，J=46 未改首轮时四类上限 .1593、.0455、.0007、.0008）。按 (734)–(735) 的五支，01 对 J=38 的 $R'$ 上限为 .0041 或 $R_M$ 上限为 .0034（THREE §8.4 和 PAIREDSIFT §8.4），全部 $C=1$ 零型均已付。SIGNVAR (800)–(803) 把 (440) 降至 .012927072356845。按其 §3，J=46 的 01、10、11 对 $R'$ 取 .0467、.0022、.0015，10 对 J=47 的 $R_M$ 可取 .0082；J=38 的 01 对 $R'$ 可取 .0045。ROUNDMASS (804)–(809) 得 J=46、47 的 10 对 $R_M$ 取 .0026、.0090，对 $R'$ 取 .0025、.0089；J=38 的 01 分别取 .0042、.0050。再换第 4 片后对 10 的 $R'$ 在 46、47 各取 .0026、.0090，01 的 $R_M$ 在 38 取 .0043。HALF (810) 在相同的 $p>2^{39},q>97$、非零目标条件下，将 $C=1,k\le31$ 扩为 $C^2 k\le31$，整组范数 $\le.013027136100799$。按 (811) 的 K=97 时得 (813) 的 .013644830743148，按 HALF §4.1–4.3 合付所有 top 的 (811) 非零。K=97 在 (00,38)、(01,38)、(10,47)、(11,47) 的 $R'$ 可取 .1694、.0035、.0072、.0056，$R_M$ 取 .1595、.0027、.0072、.0055。RISING (815)–(822) 付所有 $q>97,P^+(M)=q,Cq\le\rho g_B(C),C^2 k\sqrt p/M\le.000084$ 的非零型及 (819) 的零端份额。$B=15$ 的 $(00,38),(01,46),(10,49),(11,48)$ 对 $R_M$ 各取 .1513、.0359、.0034、.0026。另按 TOPLOSS (835)–(838) 取 $B=3,r_0=7$，同四组 $R_M$ 可取 .1513、.0336、.0012、.0004。按 (839)–(842) 取 $r_0=1$，模 1155 则四行各可取 .1520、.0351、.0028、.0019。10 在 $J=48$ 的 $R_M$ 可取 .0001。另有 (843)–(845) 的 $K_0=3$ 扩张，额度依 TOPLOSS §§6.3–6.4 已通过行，模 1155 时四行各可余 .1510、.0338、.0013、.0005。取 $K_0=1$ 时 §7 在 $q\le2^{16}$ 再筛 13，四行 $R_M$ 各可取 .1523、.0356、.0033、.0024，10 的 $J=48$ 可取 .0006。原 (808) 配 (857)，10 在 $J=46,47$ 两余表各可取 .0031、.0095，01 在 $J=38$ 分别可取 .0053、.0046。10 加上 (831) 在 $J=45$ 的两余表分别可取 .0026，见 OLDSHIFT §5.3。 FIVE (878)–(886) 在 10 的 (425) 上保留首两轮真实条件，七支的后五支可用右端点 (882)。 联用 (894)–(895) 后，45,3,38 粗表在 R′≤.0002 或 R_M≤.0003 也通过。 FIVE §4.3 的 10 类取 $J=45,u=14,B=50$，$R'\le.0030$ 或 $R_M\le.0031$ 即过 (12)，总价各 .039965116393181、.039990206920986。 DEEPFIVE (1142)–(1143) 在 parity 10、J44u9 或 J45u14、B50 时，$R'$ 或 $R_M$ 充分额度各为 .0001 或 .0035。 FIVE §5.6 在同样前提下用 J44u14B50，两余表均可取 .0008。 (1163) 允许 10 的 J=44、45 取 R′=.00157、.00433 或 R_M=.00161、.004365，J=47 均可取 .01040641。 (3190)–(3201) 在 (3185) 的同一候选表同时控制零型和非零型，平方范数至多 $\mathcal D_s^2+.000630413999980905$，00 的偏差为零且常数可取 .000253656697373490。 (3240) 仅用短模数方向，(3241) 给出六套显式费用。 (3262)–(3264) 只留小方向行和至多 k−1 个低位素数的条件平均。 (3281) 同价用真阶上的分级，或在均匀提升上以单端筛减少 E_k。 (3290)、(3296) 限 Q=2^28 时可按 (3297) 用真方向或纯混合幂偏差。 按 (3363)–(3364) 在 (365) 上逐次数作正项递推，超过上限的次数合并。 按 RADIALFILTER §2 在 (3363) 用 (3370) 仍是各次上界。 RADIALPOWERSIFT (3384)–(3385) 为 W^0_r 的逐次双端筛，采用同一旧上界的两种几何和，大素数组未选项以 1/[L(L−1)] 代 1/L。 RADIALMEAN §4 在 (3191) 取 10 类 R≤.000540981040200965，余三类见表。 FIRSTSIEVE §3.3，(3491) 合并不同端点列。 按 RESCURVE §3，(3496) 可逐带按 (3491) 估至 q<2^64。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 原 D-CRIT (12) 同一 history、固定 parity 及各标签一个固定目标。对每个只含 $p>2^{39},C=1,k=D/(h,g)\le31,z_p\ne0,q>97$ 的有限子表用 (440)，只需 $(1,1,1)$ 第一族。(810) 用同一族，在本句其余条件下把共同指标与阶比限制替换为 $C^2 k\le31$。(813) 改为 $C^2 k\le97, C^2 k\sqrt p/M\le.000084$，合并按 HALF §4 对每个截断的余表条件。RISING §6 取同一历史，每颗一次选定目标。$B=3,5,9,15,31$，$g_B(C)=\max\{i\le B:i\mid C\},\rho=q^{v_q((h,g))}$，按该节逐行付款并对每个截断要求 (336) 有份额使相应余表不超过该格限额。合并用 TWOMARKS §6 的原全部条件和相应 GRH 域，要求每个 parity、每个 $n\ge39$ 余表的 (336) 左端有有理份额符合 §4 或 §6 对应上限。首轮修正在 10 取 THREE §§1、7 的 $0\le R'\le T\le .03$ 或 $0\le R_M\le T\le .03$ 及 (630)、(652) 或 (733) 的相应检验，旧集限 $10^7$。01 用 THREE §8 的五支，$J=38,0\le R'\le T\le .03$ 或按 PAIREDSIFT §8.4 用 $0\le R_M\le T\le.03$。TOPLOSS 另取 RISING §6 全部付款与 GRH 范围，在 $97<q=P^+(M)=P^+(D)\le2^{24}$ 依 (835) 择大，按 TOPLOSS §4、§§5.4–5.5、§§6.3–6.4 或 §7 的 $R'$ 或 $R_M$ 逐截断要求。 FIVE 仅用于 OLDSHIFT §5 逐字假设下的 10、$0\le T\le.03$，前缀 $2^{39}$。 同 OLDSHIFT §5.3、FIVE §1 的全部条件，首轮按 (886) 和 (857) 合用，余表要求在每个有限截断成立。 各行须对应所有有限截断的同一个余表检验，(857)、(808) 与 FIVE 的全部条件保留。 (3191) 取 $p>2^{41},\ P^+(D)=P^+(M)>97$，同一历史、固定 parity、一次选定目标，份额至多 (3190)，GRH 只用第一族 $(1,1,1)$。 逐字 GRH 见 RADIALSHORT §3，只用第一族 (1,1,1) 的 (370)、(176)。取 (3185) 的有限表和 (3190) 的份额。 (3263) 见 RADIALDEGREE §3 逐字 GRH，第一族 (1,1,1) 的 (370)、(176)，(3185)、(3190)，用 x=u。 本步只用第一族 (1,1,1) 于 (370)。 (3370) 递推同 (3364)，仅在 (370) 用第一族 (1,1,1)。 同 (3370)，只在 (370) 用第一族 (1,1,1)，次数计到 16。 同 (3191) 和 (3201)，只在原付款用第一族 (1,1,1)。 仅 2^24 到 2^64 分组用第一族 (1,1,1)；保持 (3484) 范围。 RESCURVE §3，2^24<q<2^64 的分组只用第一族 (1,1,1)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8 中 D-CRIT §§2–5、10 和 P140 所引 PINNED (R2)，P-GRH-25、26、39、44、100、106、114。SIGNVAR 用 P-GRH-25、93、95、127、138 的相应增强。 FIVE 另用 P-GRH-112、119、129。 P-GRH-54、91、129 续。 P-GRH-91 (1155)。 P-GRH-98、106、44，HALF (812) 的计数和方差收据。 P-GRH-98 (3235)–(3236)、P-GRH-106 (3226)–(3228)、本卡 (3191)。 P-GRH-98 (3260)、P-GRH-106 (3226)、本卡 (3191)。 (3273)、(3276)，同 (3263) 的第一族 (1,1,1)。 (3285)、(3288)、(370)、(176)，只需第一族 (1,1,1)。 P-GRH-98 (3383)、(3370)、(3364)。 P-GRH-98 (3389)、84、(3195)、(3198)。 P-GRH-98，PAIREDSIFT (369)–(370)。
Proof location (section numbers of this report): NONZERO.md §§1–6、SIGNVAR.md §§1–4、ROUNDMASS.md §§1–4、HALF.md §§1–4、RISING.md §§1–7，TOPLOSS.md §§1–7，OLDSHIFT.md §5（另用 P-GRH-106、112、127、129）。§6 的 53、52、51 行另用后续 P-GRH-117，51 及 52 的 (449) 比较另用 P-GRH-119。EIGHT.md §1 的 (537) 用同样的递推，§4 的 J=50 另用 §2 的 (538)。J=49 用 EIGHT §4.2、REST §5 及 P-GRH-125。J=48 用 TANGENT §5.1、P-GRH-129 及 EIGHT §5.2。首轮修正用 THREE.md §§1–8。旧集改进用 P-GRH-112 与 PASTFIX §3。J=47 另用 TANGENT §7.2、EIGHT §5.3。J=46 时 10 按 P-GRH-138 的 (706)–(709) 及 ROTATION §3.1 得 .0006。ROTATION §§3.2–3.4 另用 P-GRH-129 的斜率及 PAIREDSIFT §§7–8，(719) 严格按该文 $R_M$ 余表及 $\delta=6$ 的检验，逐有限截断要求。 FIVE §§1–4。 FIVE §5.3。 FIVE §4.3。 DEEPFIVE §§1、3–5。 NEWBANDS.md §6。 RADIAL.md §§3.1–3.5。 RADIALSHORT.md §3。 RADIALDEGREE.md §3。 RADIALPUSH §5。 RADIALLEAD §§3、5。 RADIALCOUNT §2。 RADIALFILTER §2。 RADIALPOWERSIFT §2。 RADIALMEAN §4。 FIRSTSIEVE §§3.3–4。 RESCURVE §3、PAIREDSIFT (370)。
Most fragile step: 两截止之后若仍有共同低位必须先对非负乘积用 (4)，否则按较晚截止、较早截止依次作 Haar 条件平均。不能从偏置期望直接减去完整均值。 (3196) 须先取 $H\mid L$ 才可去掉 $q$，(3194) 对互斥的两组取一次。
Numerical checks done (what, code location, result): halfvar.py 核 133492 个模数和 1356 个条件矩、97 版小表和 231 组，halfpay.sh 对 24 格重算，23 格通过（含零额度）。risecheck.py 核 45868 个分母和 10288 个投影，divweight.py 验五组各 21945 格并重算余额。oldjoint.py 核 174999 个旧目标三元组及 45 个条件桶；masscheck.py 核 13365 个二次上包络样点和全部 256 段。signvar.py 核 8610 个实扣整数及 231 个尾组，signprice.py 按旧表及新整数重算。code/firstmean.sh、nonzerovar.sh、firstmean.py、nonzerovar.py、histcheck.py、joint.py。均值 149205 格和偏差 624225 格的独立精确幂循环检查，231 个大素数组、6520 个真实投影对的截止组合通过。code/nonzeroparts.py 核 377 组及 (446)，包含 J=51 时三份独立计算的上整价格。code/intersections.py 核对全部 6 组范围及 11 个 (537) 价。J=50 再由 code/firsteight.py 核对 451903 和 586302 个初值乘积及两个 (537) 价。J=49 四类用 code/receipts/pricepriority_49_12_815_4.txt、pricebonus_49_12_50.txt 和 (537)。J=48 在 pricemany_48_12_50.txt 和 pricetangent0_48_12_50.txt 再核 299、298 组。three.py 筛出六颗旧标签，核 43680 个齐次条件对和两行费用。fixedcaps.py 核 PASTFIX §3 的四行。no3.py 核 24078 颗真实零型候选及 114868 格，switch3.py 核 3 个分支及 EIGHT §5.3 的三行。kernel3.py 核六颗旧素数对 01、10、11 的全目标计数，kernelprice3.py 核 10 的四套七支及 01 的五支检验。topverify.py 核 32670 格和 28 价，topgprice.py 核原表 470 个组及附加 310 个组。factverify.py 核实际 1805 个约数及 212 格。 linefive.py、fivefront.py、threeoutside.py 核 20 个旧、27 个前缀和 16065 个再延展候选，fivecheck.py 另验 20 个双核面板。 midprice_45_3_38.txt 的两份 16 段价格。 gateprice.py 重放 16、256 段各七状态。 deepprice.py 分 16 及 256 段复核，J44 两价分别至多 .039984739573034、.039967269471878。 FIVE §5.6 两段及 56 格通过，最终两式上界 .039981912567721、.039964400952333。 code/newdeep.py 对 3 行各两个余表的 256 段、七分支核验，另复算两份未改上界。 radialmix.py 两次，37353 颗真素数和 460 个条件矩，核新四张 28 行筛表、无符号筛的 26250 对及 290 个区间。 radiallimit.py 两遍，(3241) 逐格复核。 radialdegree.py price 144 行，两遍；(3264) 六行逐格核对。 code/radiallead.sh 1–3 和 radiallead.py，313676 个标签与约数组合。 P-GRH-84 的 1020 个组系数及两种 H 的精确轨道比较。 radialmean_price.txt 的四行 row。 firstprice.cpp 三范数和取小，见 §4。 RESCURVE §4 两种带宽。
What this does NOT show: 未支付非零型的任意指标，也没有由 GRH 证明 (336)。 (3199) 的方向偏差未付。
Inputs still missing for the target: (336) 或 §4 余表的统一验证。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 合入更低 J 的零型和更长的实算前缀。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-117
Lane / sub-task / target: A / 原 (12) 逐轮支出的变权筛 / N-COND
Headline (one sentence): 在 401 改变轮权时仍能从 101 起作后缀扣款，保留一次终点补偿。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): CURVE (441)–(443)，在原三类符号和 32 个 gcd 类上取同一组 61 段时间系数，(442) 对所有列表成立。另有 (450) 在 10 上增强的 (441)–(442)。
Hypotheses / conditions (verbatim): 无 GRH。$Q=2^{24},R=15015,K=2^{-35}$，$101\le q\le Q$ 逐素数，$w_q=2$ 对 $q<401$，其余 $5/4$。列表每项为 $(z_i,d_i,Y_i,a_i)$，$z_i$ 整数，$d_i,Y_i>0,a_i\ge0$，可依先前历史选择，未跳转不变，条件跳转概率不超过 $r_q/q,\ 1\le r_q\le2$，每次跳转可任意改变列表。用 (417) 和 CREDIT §2.1 的 $X,X',B\ge0,A_i,\mathcal A$，一次固定 $c=01,10,11$。$b,\xi$ 按 CURVE §2。增强版只取 $c=10$，$3\mid d$，用 $(s,R_s)=(6,1616615)$ 或 $(7,37182145)$，$\mathcal M_{10,s}(dq)=\mathbf1_{(2dq+1,R_s)=1}$，以 §5 的 $b(d),\xi_q$ 替换原系数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8 中 D-CRIT §3 和 fibrekit，P-GRH-112、113，P-GRH-114 的无条件递推。
Proof location (section numbers of this report): CURVE.md §§1–5。含缩短角点距离时的相同不等式。
Most fragile step: 先把 $w_q/(5/4)$ 放进阻塞后缀，再对除掉这个因子的非降量分部求和。不能把 $\xi_q$ 当作非降函数。
Numerical checks done (what, code location, result): code/curve.sh、curve.py、curveproof.py、twomarks.sh、markscheck.py。134208 个后缀约束、96 个限制位置、12276 个短树节点和 5616 个小动态表输出，均通过。code/sign10.sh、sign10.py 与 auxmarks.sh 的 六因子 89472 个新约束、68900596 次试除和 5472 个表项均通过。七因子再核 178944 个约束、137770147 次试除及 5616 个表项。
What this does NOT show: 算术筛本身不给所有 $C$ 的剩余费用估计。
Inputs still missing for the target: (336) 或 (421) 的全体有限余表验证。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用该筛重算 (425) 并比较可用下限。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-118
Lane / sub-task / target: A / 原 (12) 独立抽样的比较 / N-COND
Headline (one sentence): 后缀筛后允许改用独立的两个约数，但在 J=52、每位四格的测试中，三类的递推上界都较大。
Claim type: PROVED
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): IID (444)–(445) 的上界及 §4 两列 $W_*$ 的有限比较。§4 总计两列只是按 P-GRH-116 同一份数字比较，不声称真实费用达到这些值。
Hypotheses / conditions (verbatim): 无 GRH。原 (425)，$C=1,D\ge2^J,97<q\le2^{24},(3^{c_1}5^{c_2})^D=-1\bmod p$ 的零型。按 TWOMARKS §§1–2 取轮权与动作，对每条路径先以相同权保留所有约数，按 CURVE §2 与 (442) 付筛，后取两个条件独立均匀约数。$A>0,\ 0\le l,\tau\le1$ 在本轮抽取前固定，大小坐标上整。比较取 $J=52,u=4,s=101,\ \tau=.4\min(1,2/A_0)$ 和 §3 所列截断。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §§3、10，P-GRH-112、113、114 的无条件递推，P-GRH-117。
Proof location (section numbers of this report): IID.md §§1–4。
Most fragile step: 动作必须先沿原路径固定。只能在扣款以前用凸性，不能把扣款后关于列表的函数当作凸函数。
Numerical checks done (what, code location, result): code/iidproof.py 核 2500 张列表，code/iidcheck.py 核 5616 个表项、44361 个乘积的初值，code/iid.sh 与 code/twomarks.sh 的同网格价格均存收据。
What this does NOT show: 不是独立配对在所有上界或全部参数下都无用，也没有得到真费用下界。
Inputs still missing for the target: 对未付阶的统一估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用反向配对配合分轮付款，检查能否降低 J。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-119
Lane / sub-task / target: A / (12) 的逐约数概率和交叉扣款 / N-COND
Headline (one sentence): 一或两条记录允许依状态改变概率，分配筛除的交叉项时可优先计入扣款系数较大的一端。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): WEIGHTMARK (447)–(449)，包括 (442) 的加权扣款替换和不变的终点项，及 §5 中基于同一 00 角点的两记录更新。EIGHT (538) 允许先读至 23，再按约数独立标记整除类。EIGHT §5 用五类剩余质量在 01 与 11 上计算同一公式。THREE §8.2 的 (735) 在 01 与 11 的不读 3 子表给 .003948379902702。
Hypotheses / conditions (verbatim): 无 GRH。固定原 (12) 的同一历史，(425) 取 $C=1,D\ge2^J,97<q\le2^{24},(3^{c_1}5^{c_2})^D=-1\bmod p$ 的零型。抽取时对每个扩展或每对扩展有 $\pi_{v,j}\ge0,\sum_j\pi_{v,j}=1,\sum_{v,j}2^{-j}\pi_{v,j}\le1$，$j$ 为非负整数且选择只看已知状态。按 (442) 取 $Q=2^{24},R=15015,K=2^{-35}$、CURVE §2 的 $b,\xi$，允许把 $b$ 截小，采用有序插值时 $l=475,815$。或取 P-GRH-117 的增强版，$s=6,7$ 分别用 $l=530,550$，正跳转时按 CURVE §5.2 公共缩小两记录的扣款。单独 (449) 适用 P-GRH-117 的任意列表，每段有固定顺序。对 (538) 取 10，七轴 5 至 23 的 (450) 原质量或 EIGHT §3 的 $w_0=23/20$ 及其完整权表，$l=550$，三角形内插值，$B=48,50$。对 (538) 的 01、11 用 EIGHT §3 权、§5 的 A 和 F 及 83 段 $x_j$，$l=855$，$B=50$。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §§3、10，P-GRH-112、113、114 的无条件递推及 P-GRH-117。
Proof location (section numbers of this report): WEIGHTMARK.md §§1–6、CURVE.md §5.2、EIGHT.md §§2–3、5、THREE.md §8.2。
Most fragile step: 先对原策略做无偏抽取，再优化动作。同一组的各次转移和三个角点用同一抽取决定。(449) 的末项取满列表增量之和。
Numerical checks done (what, code location, result): code/priorityproof.py 核 127500 种掩码，code/weightcheck.py 和 code/markscheck.py 分别核 7488 项、两次 5616 项及 1226 个初值积；两记录普通扣款 52 4 475 4 的 10 递推上界 .029683295239175，有序 52 10 475 4 为 .027356487226734。加 17、19、23 的 51 10 7 4 为 .028112158322357。code/eightbeta.py 核 178944 项，code/firsteight.py 普通及变权小表各 5400 格及 28774 次初始分配均通过。code/slopecert.py 另验 178944 项及 137748933 个实余类整除测试。code/multibeta.py 核 447360 个比较、328090096 次直接互素检验，另核 5400 格及两组初值。
What this does NOT show: 不保证最优，不给真费用下界，尚未付清大 C。
Inputs still missing for the target: 真实的 (336) 或分项付款后的余表估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在同一 (446) 下比较更低的 J，勿将三种初值的不同轮拼接。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-120
Lane / sub-task / target: A / GRH 下的真实历史方向平均 / N-COND
Headline (one sentence): 在 (478) 中，分裂主项的 1/log X 可以在原历史平均以后保留，未付零型出现 (491) 的因子限制。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): $\sum_{X<p\le2X,\ p\ {\rm inert},\ u\mid C_p}D_pP_p\le2^{2A^2+30\cdot2^A}X/(u^2\varphi(u)\log X)$。在 (336) 增用 (486)–(488) 后原 $t_c$ 仍够，总价至多 .199993354954742，(338) 仍适用；(489)–(490) 下未付零型满足 (491)。 ZEROFRONT 的 (908)–(918) 在同一 .00000141 内加两行。j≥2^28，零型 C≤X^(1/4−Δ_j) 有 d|C, √C≤d≤X^.135 即可删。j≥2^1000000，C≤X^(1/4+w_j) 的未付零型只余该文第一分支。 (933) 下，逐个 m,u,v 的 (934) 对零型、非零型均保留分裂主项的一次对数。 ACROSS (943) 在 L≥67108945 达到 1/5，另付检验内积小于 2^−4100000。 (956) 在 $A_*=8.01$、$m_0$ 截点 $(X/m)^{1/10}$ 时可将 (934) 的常数改为 $2^{128}$。 (960) 在 (950) 八颗、共同一颗另三颗两行分别取 $r=2,1$，仍未付时 $x>1/5+8(rL-2k_L-320)/(5j)$。零型 $c\le1/4+2^{-200}/(L+1)^2$ 未付者必有 (961) 的一颗大素因子配置。费用分别 $<2^{-127},<2^{-52}$，额度不变。 (996)–(1009) 允许对 (961) 在终表取 ℓ∤D、Q<X^.251033、dQ<X^.252670 或 d>X^.247330 的人数见证，且 (1005) 对所有 v 同时成立。 (1011) 的约数空区、(1015) 的分配约束和 (1016) 同时适用于同一 d。 (961) 剩余零型有 (1023)–(1025)，rad D>X^(.5−2^−99)，T₀ 的全部约数要避开按 Q,q 定的区间。 在 (956) 的同一条件下可改用 $2^{72}I(m_0)^{3/2}\sqrt{m_0}I(m/m_0)$。 (1048) 在 $L\ge262$ 统一得到未付非零型 $Y>X^{1/5}$，(1049) 以 $2^{-94}/(L+1)^2$ 替换 (961) 的宽度。新增两价分别小于 $2^{-96},2^{-53}$，替代 (960)、(965)。 (1041) 前两行的 $H\ge2^{59}$ 时可取 $K=148,3163$，另有 $H\ge2^{61},A_*=5.5$ 的一行。 HIGHHISTORY (1077) 在 (1037)、(1076)、(933) 下给出实际放大倍数全部实阶 R≥2 的显式矩，不依赖 H。 HIGHHISTORY (1084) 在 H≥2^250、A*=16/5、g*=4 时有低阶常数，(1090) 允许每窗支付 (950) 中 X^.798988 颗，或 ∑Y≤2^-100 X^(1−.00318/L)/(j(L+1)²) 的一批。 (1166) 带权约数平均常数 K_j 可取 2^27 或 23√j，(1181) 证明首项放宽到固定 Q 的边界时 (1038) 的正项界无统一常数。 (1951) 的近平衡约数下，(1952)–(1956)、(1963) 对同一终表和同一个 d 成立。删除合计 <2^-300。 (1970)–(1973) 删除的费用 <2^-1000，留下的零型有 (1965)–(1968) 的因子限制和同阶同向组的不同值数目下界。 (1980)–(1987) 再付 <2^-1000，L≥262 时三处端点 .299572、.332388、.332623。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 $j\ge39,\ X=2^j,\ A\ge6$，$j,A$ 整数，$u$ 正奇数，$H=\log(X/u)\ge2A^2,\ u^3\exp((2/A+1/A^2)H)(\log X)^2\le\sqrt X$。$P_p$ 是固定 parity 和原 schedule C 同一新旧全体历史下，只检验该颗零型的平均比例，本轮用 Haar。总价上界还假设 P-GRH-100 的 (336) 在允许 ANGLEMEAN §§5–5.1 的额外置零之后成立。 (908) 起执行 (286)，j≥2^15；Δ_j=2^16(⌊lg j⌋+1)/j，w_j=2^(-983700)/(⌊lg j⌋+1)^2。 (934) 取 j≥2048、D>300001、A₀=4,…,256，m≤√X，muv(X/m)^{1/A₀}≤√X/(60 log X)。 (956) 同 (934) 的 (933)、轴序和候选条件，改为 $j\ge2^{128}$，$m\le\sqrt X$，$muv (X/m)^{1/8.01}\le\sqrt X/(60V)$。仅用两域 $(ma,u,v)$，奇 $1\le a\le(X/m)^{1/8.01}$。 (960)–(965) 取 $j\ge2^{262},\ L=\lfloor\log_2 j\rfloor,\ k_L=\lceil\log_2(L+1)\rceil$，(950) 的前置删除和完整 (933) 检验。新增仅用 (956) 的原域。 (996)–(1009) 用 ZEROCELLS §§1、3 的全部范围，GRH 两域参数见 (999) 及 §3.3。 DIRECTIONGAP §1 的 GRH 三元组及 §§2–4 的删前标记。 (1023)–(1025) 取 j≥2^262，(1017) 的至多 j 套分配，(758) 每个 Q,ℓ 至多 256 个本原对。仅追加 (255) 的两域 (ma,u,u),(mat,u,u)，u|m、t≤X^(1/12)。 (1048)–(1052) 同 TWOWINDOWS §1 的起点、历史、(950) 及 (933)，仅在 (940) 用两族 $(mt,u,v)$，$t\le e^{H/A_*},P^+(t)\le e^{H/g_*}$，非零 $uv=bs,m=[u,v]$，零型 $m=u=v=\ell_1a$，$(H/V,A_*,g_*)$ 依次 $(.200001,2.01,4),(.300001,3.1,4),(.751,6.25,8)$。 新增三行取 EARLYFIFTH §2，(1040) 不动，末行 g_* 是 8 到 21 的任一整数。 (1077) 本身不用 GRH。 (1166) 按 LOOSE §2，j≥2^62、同一 (933) 和 (1037)，(1181) 仅为整数表。两项本身不用 GRH。 (1951) 取整数 $A\ge20,\ j\ge2^{4A}$，$X^{1/5}<C\le X^{1/3-1/A}$，有 $\sqrt C\le u\le X^{1/6-9/(20A)},\ u\mid C$。保持原 (12) 全历史、固定 parity 的可解零型。各组在逐颗删除前按 BALANCEDWINDOW §4 固定一份总质量至多 1/2 的分配和每奇素数至多 256 个含两轴的本原向量。 (1964) 取 $j\ge2^{262}$，保持原 (12) 同一个完整历史，固定 parity、每颗预定一个目标。每窗每型一张表，按 SHAREDFACTORS §§2.2–2.3 对每个 (D,d,方向) 取一份总质量至多 1 的分配、至多 $j^4$ 个标记，(1965)–(1966) 要求 $c+\delta\le1/3$。 同 SHAREDFACTORS §2，§6 去掉 V 截断并以 (1983) 的 F′ 代 F。每 D 另给非负质量 γ_D(C) 合计 ≤1，c≤(1981) 对应一列。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §§2–6、10，P135 及 EXCESS §3；P-GRH-13、17、51、75、92、96、100。 新增两行用 P-GRH-85、92 及 BANDS (138) 两域。 P-GRH-03、42、79 及 TOPLINES (767)。 P-GRH-85 (919)。 (950) 见 P-GRH-85 在 95596aaf8 的扩展。 (999) 用 P-GRH-85 的 (285)、P-GRH-45 的 (967) 用于 (1002)，不依赖 DENSE §3。 (1017) 用 (255)、(923) 与 DENSE §2.1，(1021) 只用有限正和。 (1037)–(1047) 及 (940)。 (1041)、(950)、(962)–(964)、(917)。 另用 P-GRH-126 的 (1037) 与 MARGINAL §1，基线 EXCESS §3。 (1090) 另用 P-GRH-85 的 (950) 和 P-GRH-120 的 (940)。 P-GRH-122 (502)–(503)、75 (255)。 P-GRH-45 (967)、85 (976)、122 (503)。
Proof location (section numbers of this report): ANGLEMEAN.md §§1–7。 ZEROFRONT.md §§1–5。 SPENT.md §§1–5。 ACROSS.md §§1–4。 SMALLK.md §§1–5。 TWOWINDOWS.md §§1–4。 ZEROCELLS.md §§1–4。 DIRECTIONGAP.md §§1–5。 OUTSIDERAD.md §§1–4、6。 MARGINAL.md §6。 SMALLQUOTIENT.md §§1–5。 EARLYFIFTH.md §2。 HIGHHISTORY.md §§1–4。 HIGHHISTORY.md §§5、6。 LOOSE.md §§2–4、6–7。 BALANCEDWINDOW.md §§1–5。 SHAREDFACTORS.md §§1–5.1。 SHAREDFACTORS §§6.1–6.6。
Most fragile step: 先固定同一历史和一处低位，再用整个子群筛。必须把小素数在 $M/u$ 中的幂次全部纳入，不能只筛根基或把终点当成一般转移。 (917) 中先按同一 u 用 (478)，另一颗素因子不重复计数。 (938) 保留夹在中间的 m 坐标，(942) 对每个先行轮都取同一历史。 (959) 迟轮只丢半次幂，保留可和尾。 (997) 是整组一次删除，在整组上限用同一 q。 (1050) 只筛 n，已去的 q 与共同素数都不加入第二行 B_p。 (1961) 的两种收费分别按同组和同阶的最早删除时刻，(1963) 按整组共用分配。
Numerical checks done (what, code location, result): code/anglemean.py 核 72 组筛权、26401 个子群、2057 个真实投影、124 个带历史的例子、15484 个截点、53994 组因子对和 20 行端点，均通过。 zeroforms.py 核起点、费用、9644 个网格状态及 7686 个实际因子证据。 spent.py 的 15040 个正展开、4416 个实际投影对通过。 across.py 的 9000 项含重复大素数与七个短区间分解。 smallk.py 核级数和 11530 个局部比较，17994 个截点例有 1085 个真扩充。 twowindows.py 核 2880 组幂次、891 个格和起点。 zerocells.py 核 1434 颗、7255 个投影和 7155 次混合分裂。 directiongap.py 核 91757 次约数分配与 25860 个真实分裂条件。 code/outsiderad.py 核 4807 颗的 20589 次试验，含 1220 次模数重叠。 code/marginal.py 末行常数核算通过。 code/smallquotient.py，29470 次覆盖，10732+6312 次整除，82024 个 Euler 因子；zerocells.py 扩宽后全过。 code/earlyfifth.py 三行和小 z 余项通过。 code/highhistory.py 验 402 个真实转移差、2412 次幂差和 288 个面板矩。 code/higheuler.py 核 22999 个奇素数的四次 Euler 和，highapply.py 核 19739 个窗指数、30468 次模数。 code/loose.py，(1178) 在 B=28 时上整 129642978，独立试验 2048 组。 code/balancedwindow.py 验 905 个端点、3421 个实际分裂条件和 117674 个子群元素。 code/sharedfactors.py 核 7931 个端点、4231 个指数分拆余项、1781 个真分裂条件和 2400 个删除权和界。 code/sharedloss.py 四组有限 Euler 积、7931 个端点和 1086640 个指数格点；两个分支各一个形式点通过 (1985)。
What this does NOT show: 没有排除 (491) 的两支。K_A 很大，不是对全体 C 或全部早窗的上界。 (918) 仍未排除第一分支，正向扩展宽度趋于零。
Inputs still missing for the target: (336) 中未付标签的合计估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验近等因子时能否强制得到第二次分裂或同一批低位上的平均。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-121
Lane / sub-task / target: A / GRH 分裂计数的一次和障碍 / N-COND
Headline (one sentence): 保留每个奇模数、每个混合子群、每个子区间的分裂估计，仍容许 $C$ 恰为两个近等素数之积时，$1/4$ 右方任意小的幂次带内零型的一次和发散。
Claim type: CONDITIONAL
Polarity: NEGATIVE (against a method)
Exact statement(s): 在 BALANCED §1 的真实惰性素数位置上，一次性指定一对局部底数，至 $2^J$ 不改，其后保留两符号和至 $B$ 的完整素数幂投影。对每个 $x\ge2^{J+1}$ 保持 (255)、(492) 和混合 (201) 的第一行。对所有 $j\ge J$ 同时有 (493)，$\sum_{p\in E_j}1/\widetilde D\ge \epsilon/(2^{25}j)$，每项均为 parity 10 的完整零型 Haar 概率且不通过 (486)–(488)。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 用在真域。$0<\epsilon\le1/1024$，整数 $J\ge2^{20}/\epsilon^2$，$31\le B\le2^{J/100}$。$E_j$ 要求 $2^j<p\le2^{j+1}$ 惰性，$3\mid M$，$\widetilde C=uv$，$2^k<u<v\le2^{k+1}$ 均为素数，整数 $\lceil(1/8+\epsilon)j\rceil\le k\le\lfloor(1/8+2\epsilon)j\rfloor-1$。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 fibrekit 定义；P-GRH-03、30、51、75、120。
Proof location (section numbers of this report): BALANCED.md §§1–4。
Most fragile step: 只含一颗段内素数时，用 $mv$ 与 $m$ 两个真实主项消去联合动作带来的变化。取整必须同时保留所有前缀，并在分裂检验中保持 $W_0$ 跨窗相同。
Numerical checks done (what, code location, result): code/balanced.py 核 513 个动作状态、32 个单项边际、24 个联合增益、992 个投影符号向量、40 个前缀和 306 份 CRT 指定，其中 184 份逐点数零线。全通过。
What this does NOT show: 不是真底数的反例，不给平方或并集下界，没有证明 GRH 对真实算术在逻辑上不能推出 (336)。
Inputs still missing for the target: 真实 (336) 的合计估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在 (12) 中对这些标签保留不同 D 的低位交叉项。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-122
Lane / sub-task / target: A / GRH 下把零型的跨阶项压至同阶方向重数 / N-COND
Headline (one sentence): 在 (498)–(499) 内，未付零型必须满足同一阶同方向的 (501)，从而把 (491) 的 I 收到 (509)。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): 对 (499) 的全体或指定子集，在小 top、约数过多或每个 $e\mid r,\ e>F$ 的组内同阶同向重数 $\le q^{v_q(D)}/W$ 时允许置零，(500) 全部组的检验内积合计 $<2^{-110}$。在 $j\ge2^{64}, C\le X^{.296329}$ 若未付者属于 (491) 的 I，则在 (509) 有 $e>X^{.047}$，组内同阶同向标号数 $>Q_D^{63/64}$。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 原 (12)、schedule C、同一全体历史，只取零型。$X=2^j,\ L=\lceil\lg j\rceil,\ j\ge2^{20},\ 6\le A\le j,\ 1\le b\le j$ 均取整数参数。$U=2^b,\ N=A(2A^2+56\cdot2^A+16L), T=2^{2N+14+18L}, W=T^3 2^{24L}, Q=2^{5j/(6N)}, F=\sqrt X/(U^3 W)$。$Q\ge W,\ U^3(X/U)^{1/A}j^2\le\sqrt X$。$X<p\le2X$ 惰性，有 $u\mid C,\ U/2\le u<U,\ C\le j^2u^2$。小 top 与约数多分别为 $q\le Q,\ \tau(D)>T$。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §§2–6、10，P-GRH-03、47、92、100、115、120 及 SPREAD §1。
Proof location (section numbers of this report): ALIGN.md §§1–4。
Most fragile step: (502) 只固定整除，保留整段小素数幂。(505) 在每个被加的 D' 上另选一颗代表，不能只要求本颗的 D 通过重数检验。
Numerical checks done (what, code location, result): code/align.py 核 18 行端点、33243 个迟截点和 40401 个有序直线对。code/alignsample.py 在 P-GRH-115 样本提取全部 1548 个同阶异素数对，712 对同窗，最大共同方向模数 69。
What this does NOT show: 未证明 (501) 对真值不能出现，不排除 (491) 的 II，不处理全部非零型。
Inputs still missing for the target: (336) 中余下标签的合计估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 研究 C 仅有一个大素因子时，能否在同一历史保留大分母方向的联合限制。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-123
Lane / sub-task / target: A / 大素数共同指标与分裂计数的极限 / N-COND
Headline (one sentence): 即使两轴阶逐颗超过 $p^{.67}$，保持混合分裂计数、大阶例外界和符号仍允许一大素指标的形式表每窗违反原 (12) 及扩张后的 (336)。
Claim type: CONDITIONAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): 每颗惰性素数 $p>2^J$ 同时固定一对非零局部值，替代 3、5，保留平方剩余符号。在 $x\ge2^{J+1}$ 保留 (255)、(256)、(492)、(201) 第一行的上、下界。对 $j\ge J$ 的每窗有 (510)–(511)，且有 (512) 的 parity 10 零型面板，原历史实际并集满足 (513) 的平方下界 $>X^{.0009}$。在 $j\ge J+1,n\ge j+1$ 时对任意份额 (336) 左端 $>X^{.00045}$，含 PRIMEINDEX §8 各项删除。 TRIM §2 构造两表保持彼此逐颗 C,D,q,r、(511)、(897) 及上述分裂界，两阶 >p^.45，改变 (1072) 可在 (1073) 超出 (1066)，去掉这批即通过。 PRODUCTSIEVE (1094) 真实位置每窗至少 $X/j^4$。在另一张局部表上有 (1095)–(1096)，含 (527)–(528)，取 $k=20$ 可逐颗超过 $p^{.70353}$。 TRIM §2 的两表均通过 (1165)，即使不先删 (1070)。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 只在改动前使用真实两族 $(m,1,1)$ 及第一族 $(1,1,1)$。$J=2^{1000000},\ X=2^j$，$X<p\le 2X$，$j$ 为整数。采用 D-CRIT 原 schedule C、每颗固定目标、无其它标签。改后局部值不要求来自一对共同整数。 (1093)–(1103) 用 $k\ge18$ 整数，$\epsilon=2^{-k}$，把 $J$ 换成 $J_k=2^{2^{4k}}$，再用第一族 $(b,1,1)$（奇或二倍奇 $b$）推 (1098)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §§2–6、10，P135 §2.1，P-GRH-03、54、55、75、85、92、96、100、109、110、120–122。 比较 P-GRH-126 的 (897)、(1066)，构造不依赖这两式的成立性。 乘积筛另用基线 HIGH §2.1、SMOOTH §1.1、P-GRH-30、P-GRH-124 的 (527)–(528) 数值检验形式。
Proof location (section numbers of this report): PRIMEINDEX.md §§1–8，数值见 §9。 TRIM.md §§2、3。 PRODUCTSIEVE.md §§1–5。 LOOSE.md §6.1。
Most fragile step: 先为整组低位方向耦合保留一批单位位置，最后才同时将两个指数在大素指标上置零。(517) 保证所有 B_D 保持联合 Haar。(526) 必须两支都留下同阶块。 (1100) 中奇数投影、(1102) 中常数 4 与每对强制因子的总数归一化。
Numerical checks done (what, code location, result): code/primeindex.py 检查 56 套筛、975 个投影、741 个子群、199 次整组取整、62084 个短关系方向、830340 个 fibre 点和 245106 个并集点，精确分数通过。 code/trim.py 核 1015 个配置和 36540 次幂关系。 code/productsieve.py 三盒 2253 个字符、21 套筛、5 个小窗通过。 code/loose.py 核 41^9>28^10。
What this does NOT show: 没有真实底数的反例，未证明 GRH 逻辑上不蕴涵 (336)，也未为形式局部值构造真数域。
Inputs still missing for the target: 真底数下的同向重数和剩余总和的估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在正向判据中按完整 top 幂和真实的同阶重数计费，分出不能由现有 GRH 计数消去的窄区间。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-124
Lane / sub-task / target: A / 完整 top 幂与实际阶计数 / N-COND
Headline (one sentence): 在原范数预算内，按完整 top 幂扩张 (463)、(473) 并加入 (528)，得到非零型全部 C 的 (536) 范围。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): 在原 (336) 中可把 (463)、(473) 右边的 q 换成 (527) 的 $\widehat Q$，另可删 $B\ge128$ 且逐组满足 (528) 者，两笔范数仍小于 $.000048,.0000011$。非零型 $\lg D\ge512$ 时，$Q\ge D^{.963238}$ 对全部阶比足够，$k=1$ 时 $Q\ge D^{.880693}$ 即可。对每个 $\epsilon>0$，在 TOPPOWER §4 的 $L_\epsilon$ 后两指数可换成 $16/19+\epsilon,2/3+\epsilon$，排除 $a=2$ 时全体阶比的指数可取 $5/6+\epsilon$。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 原 (12)、schedule C、同一全体历史、$p>2^{39}$ 惰性、$D=[h,g]>300001,\ n=(h,g), k=D/n,\ h=\operatorname{ord}_p9,\ g=\operatorname{ord}_p25,\ q=P^+(D),\ a=v_q(D),\ Q=q^a,\ r=D/Q,\ B=\lfloor\lg D\rfloor$。$t,\alpha_t,\Lambda_t,G$ 按 KERNELPRICE §1，(473) 连同原来的 $B\ge128$ 按整组检查。(528) 要求 $2^{44}B^3(a+1)^2q(\Lambda_t/\alpha_t)r^t A_{D,t}^2\le\widehat Q Q$，$A_{D,t}$ 为该组每颗所选类型中最大 $\sqrt G$ 的和。$\widehat Q=q+(257/(128\kappa_q)-q/(q-1))Q/(a(a+1))$。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §§2–6、10，P-NTAIL-360，P-GRH-03、42–43、85、96、100、115、120、123。
Proof location (section numbers of this report): TOPPOWER.md §§1–5。
Most fragile step: (529) 在同一轮先按所有幂次做带权 Cauchy，(534) 对固定 D,U 的所有窗只算一次人数。分半针对 A 而非平方。
Numerical checks done (what, code location, result): code/toppower.py 核 6012 个幂次前缀、13321 对阶、21730 颗小惰性素数及 P-GRH-115 的 3242249 行，后者中高幂 2171 行。两笔范数至多 $.000047973340121$ 和 $.000001096261885$。
What this does NOT show: 零型不享受 (536) 的无 C 上限结论。P-GRH-123 的方法限制可同时容纳本改进。
Inputs still missing for the target: 全部真素数余项在 (336) 的合计费用。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把真底数可提供的方向及同阶重数信息直接同 (528) 比较，尤其检查 $a=1$ 的大素指标。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-125
Lane / sub-task / target: A / 不跳段筛及两端点转移 / N-COND
Headline (one sentence): 对 (425) 额外使用 29 至 97 共 16 颗素数，六张角点表能控制两个不同约数的全部跳转数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): REST (539) 在有序 (449) 中有效，终点补偿不增加。对前 n 颗已有 s 次正跳转，两个端点 0,n 的线性插值及 (540) 给续表的上界。
Hypotheses / conditions (verbatim): 无 GRH。原 (12) 同一新旧历史，parity 10，零目标，$C=1,D\ge2^J,97<q\le Q=2^{24},3^D=-1\bmod p$。$w,\sigma$ 按 EIGHT §3，$K=2^{-35}$，初值为 3 至 23 的八颗素数，$3\mid z$，两个有序记录的 $\beta_F$ 按 (538)，$l=550$，$(x_j,\beta_F)$ 取 slopebeta.txt。$R=(29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97)$，$K'=5$，$g_j$ 按 bonus.txt，10007 以前为零。各表采用同一对称抽取政策。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §§2–5、10，P-GRH-112–114、117、119。EIGHT §§2–3 在 e65f4f9e6、00213167b。
Proof location (section numbers of this report): REST.md §§1–4。
Most fragile step: (539) 可以为负。筛除的交集按两端各付一半，先舍非正项再论并集。未枚举初值仍有 s=0。不能在实际跳转发生以前按其结果选动作。
Numerical checks done (what, code location, result): code/rest.sh、restcross.sh 全验 128112 个整数最小值，restcurve.py 核 16014 项。code/bonus.sh 与 firsteight.py 小表比对 534 次正转移的 10800 格和 28774 次初始分配。
What this does NOT show: 未将有限测试中人为取的 $g=100$ 当作扣款结论。未证明非零型或 $C>1$ 的全额预算。
Inputs still missing for the target: 对付费之后的真实标签继续验证统一余项条件。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 继续检查 J=48 的 10 类及共同补偿。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-126
Lane / sub-task / target: A / 两指标与全周期表示数 / N-COND
Headline (one sentence): 每窗余下至多 10 X^.9 个例外素数，另有两个大素因子分居两轴且非零表示数超过 (549) 的形状。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): (542) 的整批实际类型给原 (12) 贡献的范数小于 2^-22。(544) 与 (548) 中 R 不超过 (549) 首项的部分合计满足 (542)。按 (615)–(618) 同价把 (544) 扩至 (617)，C≥X^.2、j≥2048 的行和可乘 .132344231。在 (336) 相应地扩大删除范围，四个 t_c 不变。使用全部自动删除后，不在 (546) 中的未付标签必满足 (548)–(549)。(725)–(729) 允许逐个删除，合计新加范数 <.00000000654，连 (606) 及 TOPLINES §7 的 2^−39 仍在 2^-22 内。删到底须 (730)–(731)，包括 j≥2^128、X^.326<C≤4X^.326、Q≥X^.1739 下同窗同阶超过 X^.010071 条不同的完整零线（先按 §1.1 合并）。 另由 (888) 即得有限化 (889)，J=1280 可取 FRONT §5.2 全额度。 (897) 单独成立时可用 (896)–(900) 的有限化，J=4096 保留 FRONT §5.2 全额度。 (1037)–(1047) 将实际费用控制到一阶整除和，$\mathcal S_0<.994$。 (1066) 连同上端点 $2^{2^{62}}$ 的片段 (336) 足以得到原 (12)，远端大 Y 内积 $<.00000000017$；(1068) 给出保留 (510)–(513) 时的违反。 TRIM (1069)–(1071) 允许从 (1066) 整窗扣掉 ∑(Y^{3/2}/√M)^{100/147}≤X^.6595 的任意部分，同一总额度。 (1164)–(1165) 允许两个约数截点的指数都趋零，局部放宽系数的积可无界，可先删同一份 (1070)。 (1066) 也可由 ZETAR (1185) 代替，总内积 (1192) <.00000000017。若只扣 p≤√m，改后的算术条件必失败。 TRIAD (1195)–(1196) 只剩 (m,m,1)、(m,1,m)、(m,m,m) 三类不完全留数和。J≥768，行 ii 的加权和若≤4096，则 (336) 只须核到 2^J，J=768 的额外扣减 <.000078995，J=1280 时 <1.554·10^-12。 JOINTRES (1242)–(1250) 将 (12) 的充分条件降至一次有限表至 2^288 或 2^320 加两族留数的单个不等式 (1245)。(1246) 的版本用加权平均对数 ≤10^9，2^42 后最小额度 .04859956、.09876827。§4 改表即使保留全部 (1144)、(1219)，(1249) 的数值版本也迫使改表的平均对数为正无穷。 PRIMEFIELD (1272)–(1274)、(1278)–(1281) 可改用每窗一个整数矩阵分裂条件的线性和。$2^{42}$ 至 $2^{288}$ 或 $2^{320}$ 的 (1281) 范数分别容许 .04825728、.09796567，后面逐窗要求 (1274) 中 $G=10^4,10^5$ 的相应上界。 同一逐字 GRH 及 (1244) 下，(1284) 可改用只含 X^.283<B≤X^.825 和 C>X^.174 的 (1283)。J=288、320 在 (1274) 上各扣 .003358、.000612。 BOTH (1317)、(1319)，5·2^40 版只需 F_c(U)≤.00545859 到 2^256，及 R_j≤1000·2^((j−256)/90) 对所有 j≥256。 在 LIFTCREDIT §5 所给 5·2^40 表取 (1319)，直到 2^256 的同一有限检验上限可用 .00882334。 (1342)–(1343) 用 (1319) 时，$5\cdot2^{40}$ 前缀、$b=52$ 的有限端 $F_c^\circ(U)$ 可取 .02549063。 (1353) 用 b=48 的基本删除，5·2^40 至 2^256 的有限门槛 .03307747，仍需 (1319)。2^42 至 2^246 时用 .00055169，(1319) 改 J=246。 INTERVAL §6 的 (1353) 以 5·2^40 为前缀，J=256,246 时有限门槛分别可取 .05452311,.02644007。 (1405) 或将其中 $\widehat R_j$ 换为 (1410) 的 $R^\sharp_j$ 后即得原 (12) 和 (N)，且 $R^\sharp_j\le\widehat R_j\le R_j$。配合 (1374) 的 $b=48$、$5\cdot2^{40}$ 前缀和 (1406) 后，$J=256,246,236$ 所需有限额度分别可取 $.06133193,.03581338,.00174799$。 按 SHORTEDGE §5 延用表达式，(1418) 在 16 个前缀小窗成立，无需 GRH。 (1519) 两个不带 I 的普通矩与 (1521) 的有限验算联立可推出原 (12)，i=0 可取 (1520) 单矩。 (1526)–(1535) 按 (1527) 和 (1530) 下调费用，J=226 的 (1532) 可与 (1533) 第 2 行联用。 (1539) 与 (1540) 的 (1438) 联立即可推原 (12)；在 2^s≤j<2^(s+1)、s≥18 各组允许任意删至 floor(2^(3(s−18)/2)) 颗。 (1539) 的 d_p 可再与 (1554) 取小，在 (1555) 区间每颗至多 j^−.1。 (1558) 两型分别去项，(1560) 为无需表的范围，(1540) 不变。 ORDSCALE (1593)–(1598) 将 (1406) 换成只按两阶分组的一个人数条件 (1595)，不用目标或方向。J=226,236,246,256、G=4 时，(1438) 相应四行最小额度 .00927741、.04103058、.06443618、.08162398。 (1601) 改为同一档按位置加权计数，配 (1438) 同样足够，16 组选项各付 (1606)；由 P-GRH-83 的 (1599) 可用 (1607) 代最低诸档。 按 (1608)–(1612)，用 2^41 的前缀只需单一的真实阶输入 (1610)。也可取 (1613) 和 (1601) 在 (256,256,5) 的版本。 SPLITROWS (1625) 配 (1613) 即可，或只验 (1634) 的高次域。超支时仍有 (1610) 本身可选。 (1635) 的两笔付款小于 .004169，(1636) 任一列小于 .0043，同各自 G(J)≤.0081 推出原 (12)。 (1642) 蕴涵 (1610)，(1644) 在每窗直接给 R_j 上界。 (1646)–(1654) 只需 G≤.0081 和每窗 W_j≤X^(27/32)/6，余项实际付款≤.004065369109398。次数范围及更强充分条件见 (1651)、(1649)。 LOGCASH (1658) 的 log³ 逐类条件蕴涵 (1659) 的单一平方和条件，后者给 (1610)。无穷端只含 p−1 与 hg。 (1664) 的较小约数集也足够。(1665) 给 D>300001 的奇数上 κ_q I(r)/D^(1/6) 的精确最大值，严格小于 .79227139。 (1667)–(1679) 中低次数 b≤X^(2/3)/(2j⁴) 的和每个 d 归一至多 .133。剩余 (1669) 蕴涵 R≤.004239986890001，(1670) 蕴涵 (1669) 第二式。 EARLYSQUARE (1682) 用 G+115Σ V²U_j²≤.00849 直接得 (12)，从第 256 窗起，亦可取 (1683) 或 (1684)。 HIGHDEGREE (1703) 对 (12) 只需 G 和高次数分裂平均，(1704) 为逐模数充分式。第一类次数 b>B_j(a)，第二类 b>X^(3/4)/(1682V)。 (1721) 可代替 (1703)，第二类只取 (1719)，其次数满足 (1720)。对应的 (1704) 逐项额度不变。 JUMP 的 (1740) 可代替 (1721)，j≥1024 对第二类只留 (1739) 或其中的逐颗版本，(1741) 给出次数的幂次改进。 (1750)–(1766) 将第一类收缩为 $b>B_j(a),\ u^3 a>X^{3/4}/(2^{87}j^3 L^2)$，和第二类 (1739) 同用，仍只需 (1752) 的 .09205。 (1767)–(1783) 给出另一充分条件 (1770)，只余高次数的一次分裂差，$\epsilon=.01$ 时分别在 $j\ge7658,93288$ 达到 $.74,1.49$。 ABOVEWINDOW (1788) 只取两类 $b>Xj/(1.65\log V)>X$ 的正分裂差，另一个足够的全窗平均为 (1804)。 BRIDGEMODEL (1818) 可用作 (1788) 的确定充分条件。 另一独立充分条件为 THREECOLORS (1824)；(1826) 也充分。所有分裂次数 b>X，(1831) 全价有余量，(1832) 真主项上界合计 <2.149·10^−11，乘 X^.1 后合计 <.00265。 另有 (1848) 或 (1849) 充分。后一版只看 $\mathfrak G\le.0081$ 和 $b>X$ 的逐窗分裂总和一次比较，$j\ge512$ 可容许主项倍数 $X^{1/4}/(2^{29}j^{5/2})$，无穷段还须计 (1831) 的四组。 在 (1860) 下，$j\ge2^{18}$ 的 (1865) 合计 $<1/(2^{18}-1)$，仍足以推出原 (12)。 (1874)–(1879) 用剩余轴长的最大值改进 (1610) 以及继承其有限段支付方式的各版本。$\mathfrak G_1\le\mathfrak G_{\rm ax}\le\mathfrak G$，对角降一重 $\Gamma$。 (1911)–(1928) 另以 $\mathfrak G_{\rm ax}\le.0081$ 加整段二选一的统一输入，分裂计数的正偏差平方按根式次数加权 $\mathcal E_j\le X^{5/4}$，或取低位权后 $\mathcal E_j^I\le X^{3/2}/j^4$（整段固定同一列），分别给 $\mathfrak R<.00316,.001756$。模型结论仅见 (1927)，(1928) 为方法限制。 在 (1877) 有限项平方 ≤.0081 下，(1931) 或 (1932) 足以推出 (1914) 第一行。去掉 (1932) 的高次幂校正项时每个 j≥256 都错，详 (1936)–(1937)。 仍取有限平方 ≤.0081，(1940) 先扣每行 f 再按平方与一次取小，无穷端费用 ≤.003744960151533。允许 §4.3 的高度 2048j 版本。(1950) 为原数值性质的限制。 (1991) 共享全窗共同阶额度 $sH(D)$，$s=1$ 时从 $2^{216}$ 起至少一单位。(1940) 的无穷段推出 (2000)，从而同一有限端条件下连同 (1991) 的两例都成立。 (2013) 的每一整行及 (2018) 的变体均蕴涵原 (12)，三行总价见 CROSSCOUNTS §1。 (2013) 的三行中可把左端改为 (2020) 的 N_j²。最优逐行逐列分配恰为 (2021)，任意正行向量给 (2022)。 (2026)–(2033) 以每行至多 $(j+1)3^{\omega(m)}$ 对标明子域的零点至高度 $2048j(j+1)$，加上只在 $l\mid30m$ 的 Euler 因子，构造 $J$，对 $A^*$ 的误差小于 $X^{-5}$。若 (2028) 成立则得原 (12)。 (2035)–(2045) 只用三元组 $(d,u,v)$ 的原两族未标子域的零点，$d\le18X^2$，高度 $2048j$，得 (2036) 及 (2037) 的充分性。提高模数处的素数幂时有未归一化的 (2040)。 (2135)、(2138) 分别充分。D≥2^216 时 (2138) 取 s=1 只须同阶重复及非零型的一次和，(2142) 的系数 31200。 (2151) 任意一倍区间有局部九次矩上界 250000000。(2148) ⇒ (12)，新增范数 ≤.094289842036258。(2147)、(2150) 各可替换无穷段。 (2162) 只要求桥段平方价开根后加小阶区的 190 S_* ≤.0943。两个分开付款的版本见 (2163)。 (2169) 只用第一族 (1,1,1) 的 RH，全部奇阶按 (2168) 预付 ≤.002458316396450，故 (2171) 足以给 (12)。 SHAREDPART (2179)–(2187) 对 2^41 至 2^256 桥段先计任意比例、共同低位在 H 上的 J 权。H=105 与同阶首单位合计 ≤.003432456226685183，(2182) 充分。 (2193) 对 (2190) 的单一按约数超额 ≤.00618 即足。已证不截 top 的全部分配额 (2194) ≤.002711200935855。 (2209) 只要求一次按格累加的截顶超额。清单 I 用到第 256 窗，(2193) 充分；清单 II 在 (300) 下保留更长的桥段，一倍阈值的共同充分额为 .02316964。 (2242) 可用同一 (2209) 额度，仅比较两阶、符号和幂同余，逐格不大于 (2208)。 (2248)–(2252) 把两端共同频率和逐颗截顶同时用于未付余项。有 B^f≤B^λ≤B*，(2251) 蕴涵原 (12)。(2253)–(2254) 凸壳法精确给出放大混合项后的最大值。 (2255)–(2260) 在清单 II 只需 (2256)，四种 parity 均可用一倍 .023298474 或三倍 .003582492，或用 (2260) 的分布条件。 (2265) 用共同阶重数与辅助整数 f 的前 n 大权给单一充分输入。取 peak，10 类可用 .000550772，只看超过 (2270) 和 (2271) 较大值的格。独立地，按全奇数阶付两单位后只需 (2267)。 另以 (2283) 代 (1610) 即足，单一门槛 .095114935。允许中心内积时可改用 (2288)。 可替换为 COMPARABLE (2293)，(2296) 未用对角平方和有界。 RINGPAIR (2390) 充分，允许 (2389) 同时取小。 (2389) 允许 (2391)、(2398) 和 SELECTOR (312) 的 B 支同时取小。 同假设下还可单独用 PAIRORBIT (2411)，三种分配方式允许整对作凸组合。 OVERLAP §5 给 (336) 的独立放宽，允许按 (2414) 两表或合表支付 D>exp(X^4) 的份额。 HISTORYLINE §5.2 对分表版本的零型可按 (2436) 放宽。 ACTUALCURVE §6.3 允许远端 A 表也改按 (2470) 检验，仍用原 (336) 额度。 ACTUALCURVE §7.2 的非零异对允许改取 (2489)，§7.3 的 h=g 非零表可用 (2490)。 (2491) 从第 256 窗起的非零型合计检验内积 ≤.000270813941。按 (2493) 用剩余价格和有限项可取 .094。 (2506) 仍取 .094，用 (2504) 的逐约数抵扣和 (2505) 的二阶折减，逐项不高于 (2493)。 [分格] 保持 (2506) 的完整左端，右边可取 .09414545。分裂覆盖与 Schur 切线合计至多 .000126390557。 (2530) 以 1024 块第 11 片签名替换 (1612) 前缀，四列最小 .094469789105；(2531) 同阶额度价格 ≤.000274640529097690。 (2532)–(2538) 的逐约数上界替代 (2512) 未付一侧，允许逐颗线性规划，保持 (2521) 的已付价格。 (2540) 单一不等式足以给原 (12)，按 (2541) 逐项不高于 (2506)，(2545) 判定整阶无余价。 (2548)–(2553) 同时按真实 top 支撑合并五类已付费用，(2549) 四个可选共同阶额度，m=2 在 D≥2^216 至少一整单位且余 .094015854372。 PAIDMIX §4 用 (2554) 把 m=1、2 最紧额度增至 .096470373981、.094889226733，四行同 (2549) 逐列选用。 (2573) 允许把两真实阶的有限检验下端提到 9·2^40，同时对 m=1 统一用 .082491878233。 PAIDMIX §6 在 (2569a) 后对 (2549)、(2573) 的 m=1 分别可取 .100359432397、.087150797829。 ONEPRICE (2580) 单独可作充分输入，(2585) 逐阶上界允许 (2586) 中高于 2^255 的 top 免除 ε/2 以外的一切附加费。 PAIDMIX §7 短倍数第 8 至 11 片与 (2569a) 合用，(2573) 的 m=1 至少 .087880752053。 (2594) 和 (2601) 各足够，(2580) 推出 (2594)，(2585) 推出 (2601)。子集条件等价于 (2605) 左侧为零。 第 8–12 片合用按 PAIDMIX §7，m=1 四列通用门槛 .089075816549。 (2617) 将多套 (1655) 和 P、A、B、H、高端 R 一起付。MIXPLAN §3 的 (2549) 和 (2573)，m=1 四列通用 .100647463601 和 .089139209314。 BRIDGESHARE (2618)–(2622) 给出三段或五段的充分条件，第一套前缀 m=1、r=.07 且受 e_C 限制时可用 S≤.037374253060。 (2617) 采用 (2613a) 和 12_cut 的 10 列 m=1 可用 .101072611534，(2622) 第三组且 r=.07 在 (2619) 可给 S_mc .037656020209。 (2652) 仍给原 (12)，(2651) 可逐段换入 (2619)。 DUALORDER (2543a) 对全阶单边代数化，CONE §2 将新旧桥段与未付远段在同一组 x,s,z 上合并。(2652) 蕴涵 (2660)，后者在原零点假设下仍足以给出 (12)。 MIXPLAN §§3–4 和 BRIDGESHARE §§2–3 增列 12_cut_8-9-10-11-12-13-14，m=1 时列 10 可用 .090894098388。 在 12_cut_8-9-10-11-12-13-14-15 的 m=1，最小余额 .091290990032，仍在 10 列。 ENVELOPE (2744) 对共同指标的两笔一次费用分别 ≤.000037002502 和 .000018382353。与 12_cut 的 m=0 同用，(2743) 的 v=0 或 1、(2753) 任一项成立即得原 (12) 和 (N)。 (2755) 可把共同指标的全部约数同时计入，允许 (2754) 的大矩，原 (12) 新充分条件为 (2756)。在 (2761) 下 j≥2^23 可扣 X^.292295003，含某些 C>X^(.25) 的位置。 MIXPLAN 和 BRIDGESHARE 以 8–16 片重算，尾端 9·2^40、签名到第 11 片、m=1 时四类共同可用 .091837455925，仍需该端点对应的余项界。 (2764) 同时支付所有小公倍数指标对，(2765) 或 (2766) 各足以给 (12)，[A,B] 最大素因子≤X^.02 且 j≥4096 时非零型还需 (2773) 才有正费。 13_cut 的 m=0 可把 (2664) 右边放宽到 .101350033242，13_cut_8 至 16 的 m=1 见 REPORT §3.2。 (2797) 付整段的 .00008125。13_cut 下 (2798) 或 (2799) 足够。j≥4096、K≤j² 时 (2803) 使零型无余费。 (2808) 对两指标的所有合格约数对付 .000006。(2809)、(2810) 任一充分。j≥4096、K≤j² 且 (2817) 时非零型剩余要求 (2819)。 13_cut 合计 8–17，MIXPLAN m=1 最小额度 .092413452802。 (2845) 将同一 Z_p 的总价降到 .0000544，故 (2809) 的右侧可取 .101302713641。 (2851)–(2858) 给同阶额度、超额积分和仅用单颗与异对的界。原 (2809) 蕴涵 (2854)，后者足推 (12)，未证其算术输入。 (2867)–(2875) 以 (2859) 对同一 q,r 的各幂次共同优化，(2854)⇒(2869)⇒(12)，另有 (2874)、(2875) 的超额平方和条件。 MIXPLAN 的 13_cut_8–18 在 m=1 时最小余量 .092616224389，BRIDGESHARE 给相应的分段选择。 CYCLICPRIMES (2889)–(2895) 只读高度 16384j(j+1) 内的子域零点及 l|30m 的局部因子，消去所有好素数幂；(2895) 足够。 在 (2896) 的减少行集上，要求 (2898) 的截断均方或方和 ≤.99 X^γ 的零点条件，γ 从 1/3 逐段升至趋于 1/2。若桥段开根 ≤.0946 即充分。 NETDUAL (2920)–(2926)，在相同右端以 R^net 代替 (2869) 的 R°。已证明 (2869) 蕴涵 (2924)，后者蕴涵 (12)，两项输入本身均未证。 NETDUAL (2927) 两个未限上端的 C 范围满足 (2926)。D=q、P^-(C)^4>C、b(C)≥30 时 (2932) 包含 p^(.375)，限所列类型。 (2924) 可用 (2933) 的 δ''，同列五笔总额中的 (2934) 仍小于 .0000544。(2935) 只占 (2926) 半额，(2938) 在 D=q 的 C、D 两行分别从 b≥42、29 起覆盖 C≤p^(4/9)，仍限所列的类型和附加条件。 (2941) 在低 top 同轮扣平方，或用 (2949) 的逐轮交叉，任一条在原 GRH 下蕴涵 (12)。 MIXPLAN 及 BRIDGESHARE 的 13_cut_8–19 各行亦可分别用于 (2660) 对应版本；m=1 时取最小列 .092772591904。 同样可把 (2924) 换成 (2957)，大 r 的低轮也可按 (2956) 取二阶系数。 (2967) 允许在同一轮用实际零方向吸收部分单颗平方价。 (2971)–(2976) 可在 (2967) 同时计入桥段和远段。§2 五类中通过条件者均可移走，(2978) 可趋近平方根。 (2981)–(2987) 把不同素数及同素数的不同深度一起计入。第六至八类可与 (2976) 同时用。 (2999) 将 (2854) 及 (2967) 基数改为 .101319824399，(2874) 与 (2949) 改为 .101320746899。 在 (2999) 中按 (3007) 同时加入 (3001) 及 (3008) 里的两种额度后，(2854) 等可取 .101285492123，(2874) 等可取 .101286414623。 (3015) 在 (2998) 逐颗用 (3016)、(3017)、(3020)、(3021) 之和作扣款并取正部，右端相同。 (3015) 再允许每个整数 s≥5 各 s² 组 (3041)、(3044) 的同价剔除，总新增小于 2^-55。 (3059)、(3060) 对全部奇阶的同一预算，(3053) 涵盖部分 C>D 且不限制非零型的 C，与 (3015)、(3037) 合计 (3061)。 (3147) 可去掉非零型，(3148) 可去掉两型，(3155) 与 (3061) 同用。 可同时删除 (3156)–(3157)，合计 (3164)。 (3165) 的全部标签可去掉，与 (3164) 合计 (3177)。 也可将 (2998) 的桥段换成 (3202)，充分条件 (3203) 仍未证。 也可以在 (3203) 使用 (3216)，把方向条件只放在大的同向异对上。 内根号还可用 (3229) 分别截断 q、e、M/(qe)、M，余项只查核心行。 (3242) 可取代 (3202) 的内根号被开方数，仍是 (3203) 的充分条件。 (3265) 也可代 (3202) 的内根号被开方数。 把 (3281) 整体代入 (3202) 后仍只需 (3203)；未证。 (3296) 在 (3202) 内取代方向价格后仍只需 (3203)，见 RADIALLEAD §5。 给定同一扩表，(3296) 的 B 行还可取 (3326)。 在 (3326) 同表同 k 下，(3336) 的充分条件更宽。 15_cut 使 (2858) 可用 (3338) 两项替换，GRH 域与所有后继条件不变。 (3346) 对 (3202) 的联合方向替换只依赖 (3339) 所给分母的幂检验，取 h≥2 可按 W₂ 付均值。 (3360) 在 (3346) 可用。10 类 K=k=16、Q=2^28 时 D≤.000005123496312409。 按 RADIALCOUNT (3365)–(3366) 在 h=∞ 可改用各次数的双端正权，10 类 Q=2^28 时 A_*≤.001009137353821376，保留前十个正次数、k=16 时附加平方价≤.000044855636031749。 (3381) 可在 (3202) 内使用，x=u 时按原素数幂测试，无需另付 w₂。10 类 Q=2^28 的 R_s+U_>≤.000706137229990556。 RADIALFILTER §5 把 (3365) 的 10 类常数降到 .000973488162781391（Q=2^28），K=16 时 (3366) 附加 ≤.000004582863818664。 RADIALMEAN §4 将 (3381) 的 10 类 Q=2^28 固定项降至 .000616704270210616。 RADIALPOWERSIFT §4 在新均匀项下给 P^0_{16,<K} 附加支付，10 类 K=16、Q=2^28 取 .000004590546247981。 MARKEDCAP (3397) 只用完整零零项 L_q 以外固定费用 .000247497446964591，00 为 .000181672773982824。 同一逐字 GRH 加 CUBICREAD (3506) 也足够，满足 (3498)、(3505) 的例外无须保留。 MIXPLAN、BRIDGESHARE 的 16_cut 四个 m 均可使用，重选 STAIRCREDIT (3508) 两个额度分别为 .101385176522 和 .101386099022。 DUALRAY (3537) 同取两浅层，(3538) 的充分输入仍只付 CUBICREAD 那一份例外。 THINREAD (3566) 在同一 GRH 下与 (3507) 等价。 (3507) 与 (3597) 在 (3577) 的 GRH 下等价，取整数比较版本也成立。 (3610) 放宽 (3507) 右端至 .101532720224。(3618) 足够，(3619) 给出非对角部分的必要偏差。 INDEXHOLDER (3620)–(3627) 以实际 A 的 3/2 次矩和 (Iτ)³ 控制大 top，再以递减权合并全部 256–1023 窗搭档。 (3630) 非零覆盖在乘统一质量 .99 后总上界 .000003191568350。SCALEDCHAIN (3670)–(3681) 经更正的 G_ax 开根与远段净价的充分上界为 .101182810893。旧 (3632) 还须未证的全质量条件。 BRIDGETOP (3700) 给桥段 $q>2^b$ 的 (1609) 第一和开根 $<.095\cdot2^{320-2b}$，整数 $160\le b\le180$。(3701) 的 $E_s$ 总范数 $<2^{2s-42}$，整轮、单轴和两个真指标区域一同截断，取一个整数 $0\le s\le19$。 (3723)–(3729) 与 (3748) 把 (3682) 反证中的远段各项换成截零余量，新增内积 $<2^{-46}$。(3749) 给真阶 $D$ 的四种整颗删除界。 WORDPAIRS (3760)–(3779) 在每个 j≥2^(2^72) 的真惰性素数窗内，局部改幂提高远段算术左侧，仍满足任意两素数交错 Frobenius 字的指定共轭平均误差、非零指数和的原迹误差和不同域的分裂比较。§6 版可从真 C=1、两费用皆零变为 C'=ℓ∈(X^.25,(1+η)X^.25] 素数，两轴 >p^.749，同一 top 二进窗的两费用超过 (ln X)^10。仅说明给定精度下比较不足，不能推翻真阶和 GRH 推论。 FULLMASS (3800)–(3841) 对 16 片 m=0 方案实际所需的总和按全质量支付。若 (3800) ≤.101611277229 则原 (12)、(N)、LP，另加 A2、V 有零密度。没有恢复旧 (1149) 或全参数的 (3671)，(3801) 待证。 ZEROBAND (4048)–(4053) 对 (3900) 的可选替换，支付 3Ξ 时可从远段逐颗扣 Δ_p。 COMMONPAIR (3910)–(3952)，在 (3912) 额外扣 (3943)，新增检验内积 <2^-60；真 C 固定的增幅截断见 (3944)。 TILTED (4065)、(4083)、(4084) 三种替代输入均足以推出原 (12)。远段只需低至 9/2 的零点表和 (4076) 稀疏局部位置。 同一 GRH 下 (3868) 或 (3895) 各足以推出原 (12) 和 (N)，输入仍 OPEN。 同一 GRH 加 BRIDGESIFT (3998) 蕴涵 (12) 及 (N)。 (3969) 在 (4100) 同一正部内再减 J₉ 且只把 E₁₀ 的零型置零。对任意 q、K 有 (3960) 以及 (3957) 后和 (3969) 末的删法。 (4721) 在原 GRH 下足以推出 (12)，远端输入只用真零点的线性函数。 COMMONPRIME (4503) 从 (3969) 另扣大素因子和光滑真阶情形，另费不足 2^-70+2^-100，累计仍不到 2^-60。 (4450) 在全部 j≥256 支付 C^6>X、10000P²≤M 的非零型，(4456) 的全质量净额每列节约 698·10^-12，零项可按 (4458) 分 parity。 (5007) 将 (4400) 换为四列带符号低零点、稀疏局部项与有限桥段算术量。可另付 2^-20 省掉极点。未证该输入。 (4800)–(4857) 在 (4503) 上再删 (4801)，对 (4511) 的 S 支可用 (4828) 逐投影选择搭档名单，合计仍在 2^-60 内。对原 (4533) 专表按 (4854)–(4855) 限制多个真阶的重投影，对 (4808) 一般子表有 (4857)。 COMMONRECT (5200)–(5212)。对 (5200) 中活跃零型取 (5201) 的整表删法。余下任一颗须与至少三个不同 C 同格，同一列组在 >Y^.0499 个不同真阶上同时出现，各行四条完整方向不同且有同一因数位置和方向分组。保留真 q,d,ξ 等再取 (5212) 的相应下界。 在 COMMONFIX 的 (5140) 用同一真方向付款，余表上有同时的 (5143)–(5145)。在 (5117) 内，(5153)、(5169) 可整组删去零型，重键须有 (5159) 同阶大量线或 (5160) 两两 gcd 为 qd 的许多真阶，且同一组小整数都满足 (5158)。 (5617) 在指定全质量计划中上界前缀、去掉 E0 的桥段、其他已付平方项的合计。 原 (4400) 蕴涵 (5600)。(5600) 只需统一所有 J≥257 的最大值，允许 (5642) 四批额外删格，仍推出原 (12)。 (5505) 的额外零型删除可和 (5201) 各用一次。终表上在 (5504) 任取三条同格不同 top 的列及一个低位素数，还要求 (5555)–(5567) 的整份真素数矩形。 COMMONHIGH (5879)–(5880) 在每个 (5659) 可行点按原可行域一次去掉 (5842)、(5804)、(5837)、(5853)、(5858)、(5875) 指定零格，合计 b_i<2^-400。H≥128 的 (5842) 不限 C≥X^.25 上端。H≥2^(4N)，128≤N，.25≤α≤1/3−2/N 且 d_N≥√C 时，余表须 (5840)、(5847)、(5857) 和 Q<C/V^1.40，可同时排除三类方向名单。另支 (5841)、(5848)。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 原 schedule C，原 (12) 的同一新旧历史，固定 parity，每颗固定一个目标。$j\ge2048,\ X=2^j<p\le2X,\ p\equiv3\bmod4$ 为素数，$M=(p-1)/2,\ h=\operatorname{ord}_p9,\ g=\operatorname{ord}_p25,\ D=[h,g]>300001$。余表按 BLEND §1 三组表先付，(542) 的集合与其它所选删项和份额同时存在。人数 (547) 本身不要求 D 下限。 (888)–(893) 单独从 j≥J≥768 起，A=M/h,B=M/g 不排序，大于 2^J 的部分只用 (300)、QUARTER §1 必付行。 (896)–(900) 从 j≥J≥2048 起，不要求 (888)。 (1038)–(1047) 仅用 (933)、(1037)、§§1–2 的前缀与权定义，短约数版另要求 (1040)、$H\ge 2^{80}$、$r\mid bN_pB_p,\ \log N_p\le H,\ P^-(B_p)>\exp(H/g),\ \omega(B_p)\le w$，用 §2 五行之一，不依赖 GRH。 (1066) 取每个 $j\ge2^{62}$ 的惰性素数窗，$Y>X^{1/5},D>300001$，对 $a\le X^{2/11},P^+(a)\le X^{1/21}$ 的正奇数要求 $\varphi(a)\sum_{a\mid r}Y/M\le j^{-2}$。别无新的 GRH 域。 (1165) 对 j≥2^62，量词如 LOOSE §1，仍须有限段 (336)。 (1196) 必须和对应有限段同时成立，详见 TRIAD §1。 对 (12) 的新充分性另需 $J=288$ 或 320 及 (1241) 的某一整行，存在有限表的合法有理份额 $U$ 使 $\max_c(F_c(U)-t_c)+10.01(\mathscr L_J+9D_J(1/128))\le0$，权和范围按 (1242)–(1244)。质量、误差及 §4 不假设这个输入。 (1405) 用 (1353) 同一有限端、开头 GRH、原 schedule C。数表例假定存在 $U$ 通过四个 $F^\circ_{c,J,48}$ 限额，且每个 $j\ge J$ 满足 $R^\sharp_j\le1000\,2^{(j-J)/90}$。 (1519)、(1438) 取同一行，整数 j≥J，X=2^j，X<p≤2X 惰性素数，固定 parity 和真实全历史如 PLAINPOWER §1。 (1533) 仍用 (1438) 每个 parity、(1519) 全窗与 (1526) 的 GRH 范围。 (1537)–(1540) 使用 THIRDS §9 的逐支版与 PLAINPOWER 的 (1519)，G_C=G_P=1 只在各自选中子集上使用。 同 (1539) 且 s0=18，仅在 (1556) 替换。 同一 GRH，3·2^41 前缀、签名第 10 片。对每个整数 z≥1，(hg)^3<M^5 且按 (1593) 归到 z 的 p>2^J 惰性素数人数 ≤U_z+G V_z(J)，按 (1594) 原文，(1438) 取 ORDSCALE §1 对应整行，均尚未证明。 JOINTSCALE §1 原样沿用两族，另需 (1601)、表中对应的 (1438)，用 §4 时按 (1607) 替换低档，(1599) 见 P-GRH-83。 BARE 的版本只需原两族和 (1609) 两个非负和满足 sqrt(𝔊)+ℜ≤.0943。 同两族与 (1613)；另对每个 j≥256，(1623a) 的正权和满足 (1625) 或 (1634)（整套择一）。 在 (1608) 及同一 GRH 下 J=256、512、1024，取 FIRSTCAP §1 所列的对应界。 J=256、采用原 G，S_j 只取 (hg)^3<M^5 的惰性素数，另要求 G≤.0081 及对全部 j≥256 有 S_j≤2^(-5j/32)，或单窗条件统一换为 6·2^(-j/6)。 (1648) 的两项均 OPEN，Z0j 的 GRH 限于两族 (u,u,u)，其余如 BARE §2.3。 (1657) 取 d 奇平方自由、d^4≤hg、d|p−1，(1658) 和 (1659) 均 OPEN。GRH 仍按 BARE §2.3。 (1669)–(1670) 为 OPEN。低次数只用两族 (md,u,v) 的 (1144)，其余同 BARE。 (1680)–(1684) 取 BARE 的 G 和 GRH，U_j 只计 p,h,g 及共同低位。 (1698)–(1704)，用 (1612) 的 GRH 和两族 (ua,u,u)。 NEARDEGREE 原样沿用两族，另需 (1721)，即 sqrt(𝔊)+10Σ X/(X−1)(ℬ(F_j^>)+1.664Y_j^⋆)≤.09205，X=2^j，j≥256。 同两族，(1721) 中 Y_j^⋆ 换为 (1739) 的 Y_j^†。 DUALDIV §1 第一类取 (1751)，附加算术条件为 (1752)，有 (1704) 双匕首替代项。 TWODEGREES §1.1 取 (1770) 的算术假设，GRH 范围见 §1.2。 (1788) 版仍是同一逐字 GRH，另需 $\sqrt{\mathfrak G}+10\sum_{j\ge256}X(\mathcal U_j^++\mathcal V_j^+)/(X-1)\le.094195$，符号完全按 (1784)–(1787)；或 (1804) 的 $\mathfrak G\le.0081,\ \mathcal U_j^++\mathcal V_j^+\le X^{1/16}\mathcal M_j$ 对每个整数 $j\ge256$。 若用 (1818)，(1808) 的真阶向量和减去按 P-GRH-70 精确定义的模型中心所得的范数，加上 $10\sum_{j\ge256}X(\mathcal U_j^++\mathcal V_j^+)/(X-1)$，合计不超过 .027342695。 对 (1824)，照 (1608)–(1609) 取有限有序和 G；照 (1821)–(1823) 在每个整数 j≥256，X=2^j 上定义实际分裂倒数和及 A_j,F_j。附加假设为 √G+10∑_{j≥256} X/(X−1)(A_j+F_j)≤.09389。独立替换可取 G≤.0081 且每个整数 j≥256 均有 A_j+F_j≤X^(1/10)H_j，其中 H_j 逐项以 1/(2jb) 替换 S_j，b=uvφ(s)。两种尚未解决。 此版取 (1848)，即用 QUARTERWEIGHT §1 逐项定义的 $\sqrt{\mathfrak G}+10\sum_{j\ge256}X(W_j^{7/19}\mathcal D_j^{12/19}+\mathcal B_j+\mathcal F'_j)/(X-1)\le .09389$。也可只假设 $\mathfrak G\le.0081$ 且对所有 $j\ge256$ 有 $\lambda_j\mathcal D_j+\mathcal B_j+\mathcal F'_j\le Z_j(\lambda_j\overline{\mathcal D}_j+\overline{\mathcal B}_j+\overline{\mathcal F}'_j)$，同一 §1 的三个和、三主项与参数。 此版另需 $\mathfrak G\le.0081$、$256\le j<2^{18}$ 时逐窗 (1849) 第二行、对所有 $j\ge2^{18}$ 有 $\lambda\mathcal D^{(3)}+\mathcal V\le X^{1/4}2^{\sqrt{j\lg j}/8}(\lambda\overline{\mathcal D^{(3)}}+\overline{\mathcal V})$，各项按 BEYOND §§1.1–1.3 及该文 (1856)–(1859)。 (1877) 单独要求 $\sqrt{\mathfrak G_{\rm ax}}+\mathfrak R\le .0943$，两和、$\Gamma$ 取 (1608)–(1609)、(1874)–(1875)，原 schedule C，原 (12)。 (1914) 只用同一 GRH，第一和按 (1875) 的 $2^{41}<p,p'\le2^{256}$，第二项取所有整数 $j\ge256$，两种未证额外假设见 (1911)–(1914)。 (1930)–(1937) 增用两族 ([u,v],u,v) 及两族 (1,1,1)，均含在本卡假设内。 (1938)–(1950) 的 (1943) 用 d|u、e|v 的两族 ([d,e],d,e)。 (1991) 取 (1875) 与 (1988)–(1990)、(1994)–(1996)，某组实数 $s,z\ge0$ 合价不超过 .0943。只证明充分性。 按 (1988) 的各真实窗取 (2011)，(2013) 取有限段 $\mathfrak G_{\rm ax}\le.0081$ 及 $(a,b)=(16,68),(14,50),(12,30)$ 任一固定行的全部逐窗条件，或 §2.3 逐字削减。 (2020)–(2022) 沿用 (2013) 或 (2018) 的同一窗口、基本权或削减权，矩阵仅保留正权和相应顶点。 (2027) 用两族 $(m,U,B)$ 如 (2029)，含子域的 GRH 由其推出；应用到 (12) 时另需 (2028) 两项，并继承 (1914) 的域清单。 (2036) 用 (2038) 列明的全部原域两族，(2037) 的应用仍继承 (1914)，两项输入尚未证。 TWINCAP 的输入为 (1875) 原区间上 G_ax≤.0081 及对 j≥256、X=2^j、X<p≤2X 惰性素数，跨窗合计 ∑ 2^{-(499/6525)(j−256)} max(C^{19/10} 1_{C>X^.172},(2/3)P^{11/20} 1_{10000P²>M})/(p−1)≤24，M=(p−1)/2、C=M/[h,g]、P=M²/(hg)。 (2180) 本身只用第一族 (1,1,1)，(2182) 到 (12) 另用 SHAREDPART §1 列出的 INVERSE 依赖。 (2190) 中 p>2^41 取 p≤2^256 或 C^6>X 或 10000P²>M。每组用 (2191) 真单颗权及 (2192) 两支的较大值，(2193) 未证。 UNIONCAP §1 的逐字 GRH，不增域。清单 I 或 II 任选一整行，要求四个 c 的 ∑ w(B−a²τ²)_+≤各列 s_c^*，B=∑ V min(b T,q m)，T=∑ V b，标志按 §1.1，m,b,V 逐字取 (2206)–(2208)，(a,s_c^*) 逐字见 (2209) 后四行。 用该版时同一 GRH 及 UNIONCAP 任一整行、(2390) 按 (2389) 与 (2250) 代入。 这一替代版用同一两族 GRH，另需存在 (2209) 一整行对每个有限子表有一组 §6 合法系数使 (2411) 通过。 该版本用同样两族 GRH 及 (336) 的四个原额度，对每个 n,c 须有 OVERLAP §5 的有理份额使 (2414) 与余项 (336) 同时成立。 此版本要求同样两族 GRH，对每个 c,n 有 HISTORYLINE §5.2 两表及未付 (336) 同时通过的有理份额。 (2491)–(2503) 仍取本卡两族，(2493) 的额外算术条件为 $\sqrt{\mathfrak G_{\rm ax}}+\mathfrak R_{\rm cut}\le .094$，指标和十二行参数原样取 GAPCOVER §1。 (2506) 同本卡 GRH，实数条件为 RESIDUALPRICE §1 所列 (2506) 的整式。 [分格] 原 (12)、(2504)–(2512)，GRH 同前。新用 (121) 时仅第一族 (1,1,1)。 同一 GRH 下，按起点取 PAIDMIX §6 对应的整行门槛及左边，逐列满足。 独立版本取同一 GRH，ONEPRICE §§1–2 的 (2575) 每一有限支撑非负实向量和每个 parity 都满足 (2580)，取 PAIDMIX §6 支付输入。 方向版另需 RAYPRICE §1.3 的 (2594)，或同文 §3 的 (2601)，同一 GRH。 (2614)–(2617) 同先前逐字 GRH；(2549)、(2573) 分别使用其完整 (2617) 行。 同 (2617)，使用 BRIDGESHARE §1 的完整 G 与 S，比例设在总上界 r 上。 (2652) 另假设每个 parity c 存在 MIXPLAN §3 的一整行 (Y,m,b'_{mc}) 使 √G_c^(1)(Y)+∑_D R^(m)_{D,c}≤ b'_{mc}。 沿用逐字 GRH，不增加域。额外要求 (2660)，对每列各选 MIXPLAN §3 的一整行，对任意有限的桥段与保留远段表及其允许类型，(2658) 下 (2659) 至多该行的 b'。 新付款仅用两族 (C,C,C)，C≤X^{1/4}。另须 (2743) 中存在 v∈{0,1} 使 √G_ax + 5∑_{p>2^256} (K/M)[f−L_j(C)−vU_j(C)]_+≤.101304189611−.000018382353v，或 (2753) 中 √G_ax+5∑_{p>2^256}(1/M)[K(max_i f_i χ(t_i)−L_j(C)−U_j(C))−W_p/8]_+≤.101270159787。求和只取惰性素数，参数按 ENVELOPE §§1–4，继承全清单按 USEFIELDS、MIXPLAN §1、TOPCUT §1。 SOFTMOMENT 用 P212 两族 (d,d,d) 对每个奇数 1≤d≤X^(1/4) 及第一族 (1,1,1)，沿用 ENVELOPE 全清单。由 (2756) 作充分条件时另需 (2756) 本身。 ALLINDICES 除 (2755) 外用每个奇 m≤√X、[u,v]=m 的两族 (m,u,v)，(2766) 还继承 (2510) 每个奇 d≤X 的两族 (d,d,d) 及第一族 (1,1,1)。用于 (12) 时另假设 (2765) 或 (2766)。 (2797) 用第一族 (d,d,d) 和 (1,1,1)，d 为 (2796) 的奇约数。 (2808) 用 (2805) 的两族 (m,u,v) 和第一族 (1,1,1)。 (2845) 本身只用 P212 第一族 (d,d,d)，d≥p^.18 的奇数和 d=1，(2809) 推论仍取所有继承域。 (2854) 沿用 (2809) 的全表及同一历史，(2857) 只需第一族 (1,1,1)。 (2869) 沿用 (2854) 的逐域假设及全历史。 (2891) 只用各行两母域 ([u,v],u,v)，(2895) 另继承报告所列输入。 (2898) i 不增加 (2743a) 的域，ii、iii 另用每行 ([u,v],u,v) 的两族。 同 POWERDUAL §1，(2921) 在 (2846)、(2848) 分别用第一族 (d,d,d)、(1,1,1)。 NETDUAL §2，p>2^4096，C≥p^.18，G_D 非减，(2931)–(2932) 取 G_D=1 和 ε_q≥1/16。 NETDUAL §3，C≥p^(1/3) 的选择，N 用两族 (d,d,d) 和第一族 (1,1,1)。 BRIDGESHIFT §1 逐字 GRH，不扩充。 BRIDGEGAP §2 所列 GRH。 ANGLEDIAGONAL §2 所列 GRH。 (2971)–(2980) 补用同一原文两族 (m,v,v)，v|t，其中正奇数 t|m≤X，详 SPARSEDIRECTIONS §§1、2.1。 MIXEDLAYERS 增用两族 (m,v,v) 的 v|m 及第一族 (1,1,1)。 减款版只另需 (3015)，即按 (3014) 取 $T_p$，存在符合 (3016)、(3017)、(3020)、(3021) 的各一套（允许放弃任意种），$\sqrt{\mathfrak G_{\rm ax}}+\sum_{p>2^{256}}[T_p-\sum_iY_{ip}]_+\le.101430127144$。 (3036)–(3051) 各记录参数逐字见 ROUGHORDER §§1–2，保持 (3015) 的假设，§3 唯一另用第一族 (1,1,1)。 OMEGAC §§1–2 的假设及参数，§2.1、§4 的素数和另用第一族 (1,1,1) RH。 (3147)–(3155) 取 t=ln D≥1024，T=2^floor(lg t)，ℓ^a 恰除 D，w=D/ℓ^a≤exp(T/8)，ℓw≤exp(3T/16)。GRH 同报告 §2，新增第一族 (1,1,1) 的 (3047)。 POWERBOXES §1，s≥96 或 U≥48，新增零点调用为第一族 (1,1,1)。 DIVISORCOVER §1 的 L≥48，d≤t/5 和高度下界，新增零点调用仅第一族 (1,1,1)。 (3203) 逐 parity 选 (3185) 的桥段子表及轮，(3199) 全表扣平均，新增只用第一族 $(1,1,1)$。 (3216) 继承 (3203) 的全部假设，逐字假设见 RADIALTWIN.md §3，J,Z 如 (3207)。 (3229) 继承 (3203) 及 P-GRH-106 (3228)，本步另用第一族 (1,1,1)。 同 (3203)，新使用见 RADIALSHORT §3 的第一族 (1,1,1)。 (3203) 的假设及 RADIALDEGREE.md §3 第一族 (1,1,1)。 (3326) 用 (3296) 的原 GRH 域清单，以 (3326) 的 Λ₁ 代入 (3203) 的充分条件。 (3336) 使用 (3326) 的假设，把 Λ₁ 改为 (3336) 的右侧。 (3346) 沿用 (3296) 及 (3337) 的条件，保留未付部分并用 (3203) 换入新常数所成的不等式另作假设。 (3365)–(3366) 按 (3346) 的同一范围，只增用第一族 (1,1,1)。 (3381) 按 RADIALPOWER §6 只在 (370)、(176) 调用第一族 (1,1,1)，组装另继承具体域。 同 (3366)，取该文 §5 各个 K，GRH 调用同前。 同 (3191) 和 (3202)，L_q 用同一历史，GRH 仅继承第一族 (1,1,1) 的两处素数上界及原总预算。 CUBICREAD §4 的 (3338) 第一行与全部继承假设，(3501) 另用第二族 (3,3,3)。 同 (3338) 的全部继承 GRH、原上端和支持，第 0 至 15 片。 同 (3507) 并用 (3557) 在 (3559) 的参数。 (3597) 的 GRH 范围为第二族 $(M,t,t),1<t\mid M$。 (3610) 沿用 REPORT §§2、4.1 的 GRH 清单。(3619) 在第二族 $(M,t,t),1<t\mid M$ 用 GRH。 (3620)–(3627) 的新调用限两族 (a,a,1),(a,1,a) 及第一族 (1,1,1)，范围见 INDEXHOLDER §1。 以 CORRECTION、TRIANGLE47 的 (3641)–(3647) 代旧分裂输入，另须 (3673) 在 θ=.99 成立。 (3700)–(3719) 桥段 $2^{41}<p\le2^{256},\ p\equiv3\bmod4$；只用所列 GRH 两族中的 $(Cr,C,C)$，以 (3701) 的同一个 $s$ 及同一份实际历史使用 (3702) 第二行。 (3720)–(3749) 限 $p>2^{256},\,p\equiv3\bmod4,\ b=\lfloor\lg D\rfloor\ge256$，$b<256$ 时保留原价。固定同一实际目标、面板和历史，(3748) 只在 $10000P^2>M$ 的零目标启用。新增调用仅第一族 $(1,1,1)$。 WORDPAIRS §1 两族，§§2、6 逐处指定，m、ρ 逐检验固定。§6.4 的 d* 仅在两端均含 K0 时用完整 gcd。 FULLMASS §1 两族及各节所列三元组。只在固定计划和同一新旧先前历史内使用。 (4049) 继承 (3900) 的全套假设并以所列新输入代原不等式。 (3943) 继承 (3900) 证明的假设，在 (3912) 每颗用 (3918)、(3942) 及 (3748) 给出的非负份额。新增 GRH 仅两族 (C,C,C) 和方向列两族 (Qd,u,u), u∣d∣r。 (4065) 等继承 REPORT 证明 (3900) 的用域清单，另用 (4060)–(4061) 两族。充分输入见 (4065) 或 (4083) 的同一门槛，或 (4084)。 LOWDIRECT §§2、11.2，(3895) 取 (3900) 的远段。 BRIDGESIFT §7 的互不相交完整子段。 COMMONPAIR §§9–10 取 j≥2^8192、(3912)，用 W=2^-580 V/H^17 版本，(3960) 采用 X^.21≤C≤X^.25 exp(W)。 同 (3900) 加 CARDINALLIFT §2.1 精列的两族 GRH 用途，另设 (4721)。 (4500)–(4542) 同 (3969)，另按 COMMONPRIME §1 用第一族 (ℓ,ℓ,ℓ) 及两族 (Qd,u,u), u|d,d|r。 同 (3840) 的 16 片 cut、m=0；(4450) 新增只用两族 (C,C,C) 的 Dedekind zeta 的 GRH。 包括 (4400) 和 HALFSTRIP (5000)–(5001) 的两族。 COMMONLINE §1 的范围。新增两族 (Qd,u,u), u|d|r 及 (C,u,u), u|C，(4535) 用第一族 (ℓ,ℓ,ℓ)。 同 (4400) 及本卡 GRH 原文，(5200) 限真阶最小素因子大于 D^(1/6)，C≤e p^(1/4) 且有素因子 ℓ≥p^.24，j≥2^8192。 (5103) 只从 (4400) 的零型删，(5117)、(5140) 等范围分别如 COMMONFIX，第一族 (ℓ,ℓ,ℓ) 用于 (5114)，两族 (Qd,u,u)、u|d 用于 (4524)。仅选读 §2.2 另用两族 (m,1,1) 与第一族 (m,s,1)、(m,1,s)。 SHAREDNORM §4 的 GRH，沿用 FULLMASS §6、USEFIELDS、SCALEDCHAIN 的同一用域，不扩充。 仅充分性方向加 P-GRH-100 的算术假设。新增分裂调用限第一族 (ℓ,ℓ,ℓ) 及两族 (Qd,u,u)，u|d|r。 初表、行、格、可选的族按 COMMONGRID §§1、4、6–8。新支出只用第一族 (ℓ,ℓ,ℓ) 及两族 (Qd,u,u)，u|d|r。 COMMONHIGH §§1、7、8、9、10 中所有范围。额外仍取开头逐字两族，具体为 (d,d,d)、(dw,d,d)、(dw[i₁,i₂],v,v) 且 v|dE、(5844) 全体奇 m≤X 及 u,v|m 包括 (5855) 表，(5876) 的 (dF[i₁,i₂],v,v) 且 v|dF。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8 中 D-CRIT §§2–5、10、P209 (W2)，P-GRH-03、13、55、85、92、100。扩张另用 P-GRH-133 的 (607) 和 PRICE (43)，P-GRH-122 的 (503)、P-GRH-132 的 (606)、P-GRH-77 的 (759)、(765)、(768)。 有限化另用 P-GRH-42、91、127，方法限制引用 P-GRH-123。 P-GRH-120 的 SPENT (938) 及 (941) 乘积，EARLY (65)–(66)。 P-GRH-85 (1053) 和 P-GRH-120 的短约数平均，P-GRH-123 的 (513)。 另用 P-GRH-120 的 (1037) 及 (1058) 同式。 P-GRH-120 的 (1166)。 P-GRH-03 的 (1188)，(1053)、(1067) 和 TRIM §1 的单颗检验。 P-GRH-03 (1188)、P-GRH-39、P-GRH-100、(300)、ALLOWANCE §1。形式限制用 P-GRH-123。 P-GRH-03、34、91、103、123，新增域参数见 JOINTRES §§1–4。 另用 P-GRH-103 (1271)、P-GRH-91 (1241)。 P-GRH-03 的 (1144)、(1157)、(1239) 与本卡的 (1277)。 P-GRH-91 (1312)，(1278)。 (1405) 引 P-GRH-39、91、100、142，尤其 (166)、(1144)、(1219)、(1353)、(1359)、(1364) 与 (1374)。 (1519)–(1525) 用 P-GRH-39、91、103、120、123 及 (1286)、(1312)、(1466)。 P-GRH-39 的 (1541)，P-GRH-91 的 (1536)。 P-GRH-39 (1550)。 P-GRH-109 (3690)、P-GRH-39 (1541)、(1550)。 P-GRH-91 的 EXACTSIEVE §6，PLAINPOWER §§2、5–7，P-GRH-142 的 (1578)–(1591) 只用于误差限制。 另依 P-GRH-84、91、100 及 (1592) 同次检验的 1024 块行。 P-GRH-03 的 (1144)，P-GRH-142 的 (1502)–(1503) 只用于估计局限。 (1144)、(1631)、(1643)、FIRSTCAP §§1–2、4。 P-GRH-34 的 (133) 第一行、(1637) 与 (1612)。 (1631)、(1144)、(1662)、(1666)。 MARGINAL (1038)–(1039) 的展开，BARE (1612)，ORDSCALE §2.1。 (1144)、(1612)、(1674)、(1692)。 P-GRH-03、120、142，JUMP、HIGHDEGREE、NEARDEGREE、MARGINAL。 (1608)–(1612)、(1692)、(1708)、(1729)、(1790)–(1791) 与 THREECOLORS §1.2 的 GRH 清单。 P-GRH-126 在 THREECOLORS §§1–5 和 DUALDIV (1762) 的证明。 P-GRH-100 的 (335)，P-GRH-126 的 (1831)、(1849)，EARLY (65)–(66)。 D-CRIT (4)、UNIFORM (173)、BARE §2。 (1610)、(1877)、(1631)、(1708)、(1729)，模型另用 P-GRH-03 (1145)，限制另用 P-GRH-142 (1890)。 同分支 P-GRH-03、75、(1708)、(1914)。 P-GRH-03、142，本分支 (1744)、(1914)、(1934)。 同卡 (1612)、(1875)、(1941)–(1946)，P-GRH-32 (851)–(853)，JOINTCASH §2。 同卡 (1988)–(1991)、(1612)、(1875)。 (2013)–(2018) 在 b87d2dd3d。 (2027) 用基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P98、P205，SPLIT (6)–(8)，(1220)、(1914)、(1929)、(1935)。 (2036) 还用基线同一提交的 P98、P205 和本分支 (514)、(1933)–(1935)。 本分支 (1612)、(1639)、(1875)、(1994)–(1997) 及 13b643c33 以前的各次支付。 (2148) 新付款用 P-GRH-03 的 (1144)，其余按 (1612)。 P-GRH-106、126 的先前 (1875)、(2162)、(2169) 及第一族 (1,1,1) 的 (121)。 P-GRH-30、42、84，(1612)、(1878)、(2184)。 P-GRH-127 的 FRONT §6.12、P-GRH-91 的 (300)、(1155)、P-GRH-33 的 (129)、本卡 (1612) 及 (2194)。 P-GRH-25、39、77、93、100、127，(2194)、(2215)–(2216)。 df8510b83 (2239)–(2247)、P-GRH-93 (311)–(312)、eeaf1d9dc (2213)–(2216)。 edb80be10 (2250)、P-GRH-84 的 §§2、4 证书、(301) 和 (1155)。 ebb3cbc61 (2259)–(2260)、(1997)、(2184)、P208 和 P-GRH-84 的 32 张整数证书。 P-GRH-60 (2273)–(2281)、70 (2218)、127 FRONT §6.12。 P-GRH-28 的 RINGPAIR §§1–3，本卡 FREQMATCH 及 UNIONCAP。 P-GRH-28 的 (2405)–(2409) 和本卡 (2209)、(2250)、(2390)。 P-GRH-100、109。 P-GRH-109 (2436)。 P-GRH-109 (2471)。 (2492) 用 P-GRH-03、13、36、39，(2493) 继承本卡 BARE §2.3 的 GRH 清单和 AXISCOUPON §2。 (2504)–(2514) 新用 P-GRH-03 的 (1144)、第一族 (1,1,1) 的 (121)，并保留 GAPCOVER §§1–4。 (1612)、(1993)–(1997)、(2522)、P-GRH-127 FRONT §6.12、P-GRH-32 ORDCAP §6。 (45)–(48)、(104)、(165)、(173)、(1874)、(2494)。 (1612)、(2530) 继承的 GRH 调用逐项见 USEFIELDS.md，补入早表简写中漏列的 (300)、(1155)、(1415)、(1446)。 (1241)、(1292)、(1351)、(1415)、(1438)、(2530)、(2539)、USEFIELDS.md。 P-GRH-84 的 DISJOINT §7.1。 P-GRH-47 (185)、P-GRH-32 (1344) 及 PAIDMIX §6。 (2614)–(2617) 还用 P-GRH-32 的 (1574)、(1655)。 (2652) 用 P-GRH-93 续的 (2650)。 P-GRH-47 (2653)–(2656)，P-GRH-93 (2650)，同卡 (2534)–(2548),(2617)。 (2742)–(2753)、QUARTER §5、DYADIC (121)。 (1144)、(2512)、(2522)、(2755)。 P-GRH-03 (2779)、30 (121)、84 及 13_cut 证书 b5e290ce3。 P-GRH-03 (1144)、(2779)、P-GRH-30 (121)、(2797)。 P-GRH-03 (2779)、126 (2509)、(2796)。 (1993)–(1997)、(2531)、(2614)–(2617)、(2752)、(2808)、(2845)。 (45)、(2500)、(2529)、(2536)–(2538)、(2581)–(2582)、(2858)、P-GRH-45 (2859)。 P-GRH-103 的 (2824)，POWERCORR (1935)、SPLITVARIANCE (1925)。 (2891)、(1916)–(1919)、(1935)、(2743a)。 (43) 和 (515) 的筛权恒等式，P-GRH-45 (2863)。 P-GRH-47，(1875)、(2859)、(2933)–(2934)。 P-GRH-45 的 (2950)，(2941) 的证明。 P-GRH-45 的 (2960)、RAYPRICE §2.1、(2958)。 SUBFIELD (255)、HIGHDEGREE (1708)、BALANCEDWINDOW (1963)。 DYADIC (121)、(2971)–(2980)。 P-GRH-109 (3002)。 P-GRH-109 (3010)–(3013)、P-GRH-100 (2998)、基线 P-NTAIL-360 (M2)。 (3040)–(3046) 用 P-GRH-109 (3011)，数值范围用 P-GRH-30 (121)。 P-GRH-110 (3047)、(3054)。 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P50 (B4)、P26 (L1)–(L2)，本卡 (3015)、(3061)。 P-GRH-110 (3160)–(3163)，本卡 (3155)。 P-GRH-110 (3166) 及本卡 (3060) 后、(3164)。 P-GRH-98、116 的 (3181)、(3191)。 P-GRH-98 (3207)，本卡 (3202)–(3203)。 P-GRH-98 (3223)、P-GRH-106 (3228)。 P-GRH-116 (3240)。 P-GRH-116 (3263)。 (3276)、(3281)，沿用 (3265) 的 GRH 清单。 (3296) 的全部 GRH 使用同 (3265)。 P-GRH-98、84 (3339)–(3345)，P-GRH-116 (3296)。 P-GRH-98 (3369)、116、84。 P-GRH-116 的 (3389) 合价及 (3381)。 (3381)–(3385)、(3389)、P-GRH-84。 P-GRH-98 (3396)、116 (3195)、(3198)、(3389)。 P-GRH-103 (3535)–(3536)，CUBICREAD §4 与 (3508)。 P-GRH-100 (3507) 与 P-GRH-110 (3563)。 P-GRH-110 (3582)–(3593)，P-GRH-100 的 (3507) 定义。 P-GRH-13 的 (3602)、(3613) 以及 P-GRH-110 的 (3593)。 P-GRH-03 (4)–(8)、PRICE (43)、AXISCOUPON (1875)–(1878)。 基线 P-NTAIL-350 (L5)、360 (M2)，本分支 P-GRH-109 (3690)、HEIGHTFOUR、UNIFORM (173)、RATIOHEIGHT (1550) 和 DYADIC (121)。 基线 P98 (Z2)，(3)、(121)、(492)、(515)、(1097)–(1102)、(1583)、(3720)–(3729)、(3748)，不用 (1144)。 P-GRH-03 (3641)、(3792)，P-GRH-103 (3780)–(3791)，(3670)–(3681) 的结构及 FULLMASS §§2–6 逐项所列证明和原表，不以旧 (1149) 为据。 (4049) 用 P-GRH-60 (4043)、100 的 (3900) 证明余量。 (3943) 用 P-GRH-03 (3)、75 (255)、123 (515)、COMMONHEIGHT (3724)、(3727)、(3748)、ORDSCALE (1596)、FIRSTCAP §2.1、RADICAL (696)、UNIFORM (173)、AXISCOUPON (1874)。 (4065) 等用 P-GRH-60 (4068)、100 的 (3900) 余量。 P-GRH-100 (3750)、(3900) 及 P-GRH-98 (3894)。 (3900)、P-GRH-98 (3973)–(3974)。 同一 GRH 于两族 (d,d,d)、(uw,u,u)、(uEb[i,l],v,v) 及 (C,C,C)，范围按 COMMONPAIR §§9、10.1、10.4。SPLIT (3)、SUBFIELD §2 后 ATOMS (201) 第一行、ANGLEMEAN (480)–(483) 的投影及筛。 P-GRH-60 (4720)、TILTED (4067)、REPORT §4。 (4503) 另用 (2846) 第一式、(4030)、(515)、(3931)、(3938)、(3939)、SUBFIELD (253)–(255)。 (4400)、(4505)、(4511)–(4514)、(4534)、(4846)，新增付费用第一族 (ℓ,ℓ,ℓ) 和两族 (Qd,u,u)，u|d|r。 P-GRH-126 的 COMMONPRIME、COMMONLINE、HALFWEIGHT 与 P-GRH-47。 P-GRH-47、84、93、98 的 (5601)–(5628) 和本卡的 FULLMASS 合计。 P-GRH-47、84、93，SHAREDNORM (5601)–(5631) 和 SHAREDCUT §2 所列各删格证明。 P-GRH-103、COMMONRECT (5207)–(5211)、COMMONPRIME (4505)、(4511)–(4514)。 SHAREDCUT c07ed4c38、COMMONPAIR 2eab5323a 及 de1aa4b59、ANGLEMEAN (480)–(484)、SUBFIELD §2、SPLIT (3)，不使用 (1144)。
Proof location (section numbers of this report): TWOINDICES.md §§1–3.1，ARITHROW.md §§1–3，ORDERLOAD.md §§1–3。 SCALAR.md §§1–2。 SCALAR §3。 SCALAR §4。 MARGINAL.md §§1–5。 AXISDIV.md §§1–1.2。 TRIM.md §§1、3。 LOOSE.md §§1、5、7。 ZETAR §§1、4–5。 TRIAD.md §§1–4。 JOINTRES.md §§2–4。 PRIMEFIELD.md §§1–6。 AXISCREDIT §§1–4，前缀更新 52230c609。 BOTH.md §§2–4。 LIFTCREDIT.md §5，依赖 P-GRH-91 (1320)–(1332)。 SCHURROW.md §7，依赖 P-GRH-91 的 (1342)。 FLATROW §7，合并 P-GRH-32、91 和 (1317)。 INTERVAL §6。 SHORTEDGE.md §§1–4。 SHORTEDGE §5。 PLAINPOWER.md §§1–4。 PLAINPOWER §§5–8。 WINDOWCLIP.md §§1、3–5。 RATIOHEIGHT.md §4。 KERNELCUT.md §§1–3。 ORDSCALE §§1–5。 JOINTSCALE.md §§1–4。 BARE.md §§1–3。 SPLITROWS.md §§1–4。 FIRSTCAP.md §§1–4。 JOINTCASH.md §§1–4。 DUALSPLIT.md §§1–5。 LOGCASH §§1–4。 LOGCASH §5。 DEGREECASH.md §§1–6。 EARLYSQUARE §§1–5。 HIGHDEGREE §§1–7。 NEARDEGREE §§1–6。 JUMP §§1–6。 DUALDIV §§1–6。 TWODEGREES §§1–6。 ABOVEWINDOW.md §§1–6。 BRIDGEMODEL §3.3，仅用 P-GRH-70 的确定中心界。 THREECOLORS.md §§1–5。 QUARTERWEIGHT §§1–5。 BEYOND §§1–4、6。 AXISCOUPON.md §§1–2.1。 SPLITVARIANCE.md §§1–5。 POWERCORR.md §§1–5。 ROWCLIP.md §§1–4。 ORDTRIM.md §§1–5。 CROSSCOUNTS.md §§1–2、4。 CROSSCOUNTS §5。 POWERCLEAN.md §§1–5。 LIFTPOWER.md §§1–6。 ORDERFOURTH.md §§1–3、6。 TWINCAP §§1–3、6。 INVERSE §§1–2。 NEARGCD §§1–3。 SHAREDPART §§1–4。 CELLBUDGET.md §§1–3、6。 UNIONCAP.md §§1–2。 LINECHOICE.md §§1–3。 FREQMATCH.md §§1–3。 BANDPIVOT.md §§1–4。 OCCUPANCY.md §§1–3。 LINEARSPECTRUM §§1–4。 COMPARABLE §§1–5。 RINGPAIR §4。 RINGPAIR §§6–8。 PAIRORBIT §6。 OVERLAP §5。 HISTORYLINE §5.2。 ACTUALCURVE §6.3。 ACTUALCURVE §§6.3、7。 GAPCOVER §§1–5。 RESIDUALPRICE §§1–5。 LOGGRID.md §§1–5 (2521)–(2529)。 DUALORDER.md §1。 DUALORDER.md §2。 DUALORDER.md §3。 PAIDMIX.md §§1–3。 PAIDMIX.md §4。 PAIDMIX.md §5。 ONEPRICE §§1–4。 RAYPRICE §§1–4。 MIXPLAN §§1–4。 BRIDGESHARE §§1–3。 ORDERGRID.md §4。 DUALORDER.md §3.1，CONE.md §§2–2.1。 ENVELOPE.md §§1–4。 SOFTMOMENT.md §§1–5。 ALLINDICES.md §§1–5。 MIXPLAN、BRIDGESHARE 的两组 13_cut 表。 ROUGHDIVISOR §§1–5。 EDGEKERNEL §§1–6。 FACTORINTEGRAL §§1–4。 STAIRCREDIT §§1–4。 POWERDUAL §§1–5。 CYCLICPRIMES.md §§1–6。 FIELDMOMENT.md §§1–6。 NETDUAL §§1.1–1.3。 NETDUAL §§2.1–2.3。 NETDUAL §§3.1–3.5。 BRIDGESHIFT §§1–2。 BRIDGEGAP §§2–3。 ANGLEDIAGONAL §2。 SPARSEDIRECTIONS.md §§1–2.2。 MIXEDLAYERS.md §§1–3。 STAIRCREDIT.md §5，MIXPLAN、BRIDGESHARE 中两个签名 14 的相应行。 ORDERRESERVE.md §2。 HEIGHTFOUR §§2–3。 ROUGHORDER §§1–4。 OMEGAC §§1–5。 TOWERPRICE.md §§1–4。 POWERBOXES.md §§1–4。 DIVISORCOVER.md §§1、4–5。 RADIAL.md §4。 RADIALTWIN.md §3。 RADIALGRID.md §3。 RADIALSHORT.md §4。 RADIALDEGREE.md §4。 RADIALPUSH §5。 RADIALHAAR.md §5。 RADIALJOINT.md §4。 STAIRCREDIT §6、MIXPLAN §3。 RADIALJUMP §3。 RADIALSUBSET §5。 RADIALCOUNT §4。 RADIALPOWER §6。 RADIALFILTER §5。 RADIALMEAN §4。 RADIALPOWERSIFT §4。 MARKEDCAP §6。 CUBICREAD §4。 STAIRCREDIT §7 与 MIXPLAN、BRIDGESHARE 16_cut。 DUALRAY §§4–5。 THINREAD §4。 REALBLOCK §§5–6。 DIAGBIAS §§1、3–4。 INDEXHOLDER §§1–3。 DESCENDCOST §§1–5、SCALEDCHAIN §§1–4。 BRIDGETOP §§1–5.3。 COMMONHEIGHT §§1–6。 WORDPAIRS §§1–6。 FULLMASS §§1–6，CORRECTION §6。 ZEROBAND §§3–4。 COMMONPAIR §§2–8。 TILTED §§1–2、3.4、6–7。 LOWDIRECT §§2、11.2。 BRIDGESIFT §7。 COMMONPAIR §§9–10。 CARDINALLIFT §§1、4.4。 COMMONPRIME §§1–8。 FARPARITY §§1–2。 HALFSTRIP §§1–4。 COMMONLINE §§1–7。 COMMONRECT §§1–4。 COMMONFIX §§1–8。 SHAREDNORM §§4–6。 SHAREDCUT §§1–4。 COMMONGRID §§1–8。 COMMONHIGH §§1–10。 交接另存 LOWEXCEPTION §16、SIFTLOW §3、SIFTREST §7、COMMONSMALL §1 的可选条件稿，独立核查未完，均不用作 (5600) 主线的依据。
Most fragile step: 同窗同 q 同幂次的行和中必须有 Qe 整除 M'，不同幂次另用 Cauchy。(550) 先对 (b,u,v) 用两域，才按 b 忘掉分解；形式上允许的 b 不一定真有对应素数。(729) 取同一阶最后一次用第二支时的 H*。 溢出所在素幂整块舍掉，已取部分仍可进入 (1043)。 (1190) 用两个指标的最小值，负部可和后才取上端极限。 两个最大项分别从 T,T′ 选择；(1195) 内两次 min 各自有共同选择。W₀ 的替换在非负 H 上。 第 0 表可有 e 与 C 不互素，仍有 Ce|M；第 1 表 k 和 n 同时保留。极限的负部用 (1250)。 在 (1410) 保留 $X/(2M)$，(1413) 的误差不截到 3.15。 改 (1361) 的停层同时调整奇素数积阈值，主项与误差按每颗同一份额分开用七、九阶。 格包合并同 s 内所有 j，按实际目标只付一项。 先从最远处用完同一份 U_z，所有子窗同时留下正部，近端按不同的 C 逐个 D 放大九次幂。 回填 (1407) 前核对 exactcap 逐列为相同的 1024 块前缀，合并 (1607) 时按 2.1 重估首档。 d 与 k 互素，允许与 C 有公因子。只有 (1633) 的小次数可从 (1144) 直接给付。 (1660) 第一支只要 n 的短约数，第二支要 D 的短约数。两支取大。 (1685) 的额外 I 不能删，(1687) 只乘晚于 ℓ 的单轴因子。 只用 (1710) 的相应一支，(1714) 按 ℓ 分开且对全体 a 成立。 先在 C^6>X 处并入全部 Γ=1 的相关非零目标，(1723) 用完整均值而非条件均值。 在 C²z 首次越 K 时先按两轴乘共同因子，跳过则用单素数再判一次。 (1760) 必须用全表含短约数，(1765) 先在有限多个窗解不等式。 (1776) 两个约数区间先后使用。(1769) 真正补模数时必须取 a|n，允许重幂。 (1830) 真约数的不满因子、(1829) 的 Ω≤5 和新提升 s≤X/3。 (1852) 的倒数必须先限在真实 C=u。(1855) 要在总价中取切线。 (1864) 第二类中的最小素因子由 d 唯一确定，按箱合并时有 (1868)。 (1933) 在 2 处有 1/2，所有分歧高次幂也要计。 在真指标行上用 (1941)，(1944) 只按实颗计，平方列中心限制在自己那一组。 (1999) 每个阶在全部窗只用一份，(2004) 在真实行分配中心，(2006) 用整数性。 在 (2031) 用维数核模素数后的群不动函数，(2032) 的右端才只依赖合成幂次，分歧项先减再反演。 (2040) 的平移分量须用交换子在实际惯性群里消去，(2043) 须按合成幂值去重。 (2141) 第一列的小素数补项用 s=0。N_d、m_d 都是不分窗的全体人数。 桥段与远段先合成同一个组，超额只扣一次，饱和格作一次移项。 (2213) 只在 d|u 的关系列上截顶，不能对任意几项的和这样做。 (2252) 只截非常数频率，零线法向量先投到共同的 s，再按 J 分配。 同一根号内有跨段支撑的项须按涉及的最小份额扣全价，根号外 α 保留。 (2263) 限每个 d 的总计，不能将同阶两颗当两个不同 f。先给每格的最大额付全价，超额不与其它扣款重复。 (2512) 的两组必须同用 Y=2^255。 不同方向的投影各有自己的坐标范数限额，但都使用同一实际检验向量。截顶超出量须整批用一次 (2537)。 分方案的固定项用一次权，平方项按类别分别用平方权，不能将不同方案平方价直接相加当作平均向量的平方费用。 在恢复准确 C 后再对 D 去重，(2749) 必须逐 C 统一。 固定 d 后互异的是 M/d，D 只要求整除 M/d。 在 (2769) 用 D|ty，不可把 t 去掉。 各子域的零点按重数在母域出现，不能仅靠母域未标记的纵坐标表读出新式。 线性支与平方支共用相同预算，(2901) 只取一次共同指标。 (2973) 按全部 j、T 给一份权；(2977) 只用单向蕴涵。 (2982) 末生成元在商中阶 ℓ^d；表只能按统一层数选。 (3151) 只对 q=ℓ 使用，各 D 先选取实现最大值的一个约数再合用 (B4)。 要同时检验 (3596) 两块，包含 (3507) 取等。 按正部换序，新增 3·2^-1220 由原推论净余量支付。 (3931) 先给实际投影配合再展开非负平方，按同一 q 跨窗 Cauchy。(3945) 在每个真 C 上去重 D，(3948) 先支付低 P 实际非零拆出零型槽。 (4067) 用短平方自由约数支付 I；(4083) 和 (4084)须先合并有限行，再取极限。 (3965) 对带符号的平方筛权同时用双侧误差，保留 w=Eb 及 E²b。 先在同一 D 和完整低位线上分配逆序 top 并集，再按删除前的后缀界记 (4511) 两支。 (5124) 取同一低位状态下最早的命中，(5143) 按 n 的顺序只计已删的质量，(5159) 需 (4512) 的同阶行分摊，(5160) 同时排除大的素指标和余因子的冲突。 (5616) 的 P 是整轮前缀平方，未知分摊的其余行仅约束总平方。已带计划份额的平方行不再另乘。 (5520) 对参数取平均时按同一段第一次失败收费。(5551) 先固定方向数的二倍段。(5559) 抽行后才按余数和指标相等关系同步抽列。 (5860) 逐层截断只改向量，(5865) 的偏差权在对该组素数计数前固定；动态名单不能交换极值次序。
Numerical checks done (what, code location, result): code/twoindices.py 核对 10000 个奇数、196 个真实 parity 面板、88904 次条件投影与 55 个行和配对。code/twoindices.sh 的前缀形状统计见 §4。code/arithrow.py 核 2480 组余数、5102 实际有序对、548 个大标签样本。orderload.py 核 10080 个顺序截断、14300 个零线点和 1981 个重复阶投影。 scalar.py 复核五个起点和 1995 组形式参数。 pairmoment 对 10575634156 颗实测，16 窗和 46030 颗小 top 复核通过；这批窗不在 (888) 的量词内。 lightprice.py 复核 6 个起点，lightmoment.py 对同样 16 窗和 46030 颗作计数与小样重算。 code/marginal.py，82024 个奇素数、90515 处截点、80 张小表、5 行上界。 code/trim.py 复验 175 颗 Y>C、Y^5>X 的真样本，两项易验条件全过。 loosereal.py 核 129164 颗，原两截点最大 .53023223，1/8 试验 .55589207。 ZETAR §5.1，code/zetacheck.py 验 19667 颗的漏项，有限修正有 2 个全正区间。 code/triad.sh、triad.py、triadlocal.py、triadsplit.py 按三组重扫至 2^39 的全部 10575634156 颗，46030 个选择器标签、72 个大整数阶表、60 个留数区间。 jointres.py 核 (1250)、46030 个标签及 120 个合成数据，jointsmall.py 核小模数 235 个区间，57、175 项两个平均值均全负，所有样本均在 (1245) 下限以下。 primefield.py 和 puregram.py 核验 10575634156 颗及另 67754604976 颗的前段数据，(1272) 早窗最大 5.673630。 axiscredit.py check，七阶矩端点有理复核，16 窗 10575634156 颗中 (1283) 最高 3.661747。 两笔价格由 bothprice.py 以有理向上取整合并。 code/receipts/liftprice256.txt，五个前缀均为严格余量。 flataudit.py 核 480 项。 shortedge.py 与 shortcheck.py，独立核 369 条带、35999 组实参数取点和全部四组 (1407) 费用。 shortreal.sh 及 shortreal.py 核全体 10575634156 颗，另用 360 次幂复核 46030 颗。 plainpower.py 和 ordmoment.py 核四个 J 与 10575634156 颗，联合矩 (1520) 实测窗最大上界 .09173386。 primecut、primecheck 双算 7520 格。windoweta、windowcheck 的 28 行均一致，K7=60，K9=32。 boxheight、boxcheck 核验 116116 项和 11 个起点，(1540) 两行最小额度 .00559488、.03874845。 ratioheight 核 195 个端点、另七组构造参数只比较公式。 kernelcut 12 组分界、162 个比值端点、618 个核。 ordbins、ordscale、scalecheck 共 10575634156 颗，缩小版 406 格所需 G 上界 3.40719007。 jointscale.py、jointverify.py 的 7184 次幂、128 个预算和 812 个缩小比值均过。 bare.py 复核 4 个严格额度及 (1614) 加价。 splitlimit.py 外取整得 (1632) 系数 .377327021203；divcheck.py 六个样本展开 4636 个三元组。 code/firstcap.py，见 firstcap.txt、P-GRH-84。 code/jointcash.py 0，12250 个奇素因子的两套外取整、尾积分和几何和。 code/dualcaps.py 核 (1650)–(1654)，dualcheck.py sample 比对 15546 颗。 logcaps.py 双算 1024 个支持最大遗漏 52600/59049。197 颗小窗 1532 项逐项与 logcash.cpp 分档相同。 logcaps.py common 核 (1665) 及 547 项小窗合计。 degreecaps.py 核 .672、.124 和总价，15546 颗小窗有 1380 项及 547 个全指标位置。 code/earlycaps.py 验 11503 个局部对、两个小窗配对和及 (1697)。 code/degreeweight.py 的 (1713) 头部 82024 颗及 15546 颗的小窗模拟，94 个真实键覆盖，模幂分裂与两阶枚举相合。 neardegree.py，43206 格，42207 个约数下界检验，新增付款至多 .000124385348127。 jump.py 以有理界检查 (1744)、(1747)–(1749)，97722 组和 1596 颗真素数的因子法与穷举一致。 dualdiv.py 的 6541 个局部因子，dualsample.py 检查 74 个合成和 20 个真实行的四次截断。 twodegrees、twosample 复核常数、756 合成分解及 15546 颗真素数。 abovewindow.py 合计 .094337094766750；abovesample.py 对 37864 个约数门槛、120 份真样及 32 份大整数分解复核。 code/threecolors.py 验四项及主项放大，code/colorcheck.py 与 P-GRH-84 复算低窗。 quarterweight.py 的周期 30030、Euler 因子、有理数幂和六笔合计上界 .003323536361833。 beyond.py 验常数、40920 组箱和 40408 个奇合数。 P-GRH-84 的 (1880) 与 §3.2 的直接核验。 SPLITVARIANCE §6，splitvariance.py 两组端点及 (1923) 有理核验，另见 P-GRH-84。 code/powercorr.py 的 104136 例 Frobenius 核验通过。 code/rowclip.py constants，整数上端价和通过。 code/ordtrim.py 收据中 20 个范数、65450 组平方与 8640 组分数分配已核。 code/crosscounts.py 核 563 个 Euler 因子、2047 个子表。 CROSSCOUNTS §6 三边路径给 4.799604<N²<4.799605，M=2+2√2；十个星形图的等号通过。 code/powerclean.py 对 2439 行次数、48335 个群元素、140352 个素数幂与行组合及 6096 个商环算例通过。 code/liftpower.py 对 9012 行和 35155 个交换子，code/localorder.py 对 13 对模数的整数环。 code/orderfourth.py 两个 Euler 积与 46856 个实际位置通过。 localninth.sh 两种位移网格，twincap.py 对数、几何级数及共用斜率。 code/inverse.py 验两组系数。 code/neargcd.sh，Python 和 C++ 两种实现逐列 2041 格相合，含小素数 6541 项和大窗 239 项。 sharedpart、sharedverify、sharedlimits 对全部 32 支撑两网格、独立小表和 497 组局部系数检验。 cellbudget、cellverify 对 485 格、75483 颗分组素数和 378 个下整端点复核。 unioncheck.py 复核 16 个额度、1806 行及 120 个条件平方界。 choicecheck.py 在 5578 个真实有序对验证 (2243)，quantileprice.py 穷举 4573 种选择。 FREQMATCH §4 比较 5578 个有序对。两窗 q≤31 的 10 类一倍格价在 B^λ 合并方向下 ≤73749917154·10^-20。 156 个顶点的有理数差都为正。 (2272) 的 416 个顶点，独立有理数检查。 (2287) 右端严格小于 .199999999866，(2289) 只在模型内。 对角一次项和总误差已核不等式常数。 code/ringpair.py 核真实小表 (2383)。 PAIRORBIT §7，见 P-GRH-84。 OVERLAP §4、原 (337) 最小余量 >.00000452。 code/historyline.py 及 (337) 的余量。 同 (2471) 的 810 个局部权和两组实际非零投影。 code/gapcover.py 的 10200 组和 12 行，两个上界合计 ≤.000270813941。 code/residualprice.py 的 50 个起点、12650 次二次式和 6597 次约数比较通过。 loggrid.py 逐窗核 256 至 608，直接核 262144 个奇数及 13 个区间。 code/match12.sh 三次合计 192 个严格比较，code/dualorder.py 12 逐阶和 52 段合计核对通过。 code/dualprojection.py 1140 个零型例、54 个非零投影，取整后的原对偶同值。 code/dualshare.py 512 次固定类型的分段优化同值，四列最少剩 3321·10⁻¹²。 code/paidmix.py 12 只选权重，code/paidcheck.py 12 独立读原格和证书，16 次严格不等式通过。 lateflat.py、paidmix.py 和 paidcheck.py 的 late12 收据，16 个余量下端至少 1513831·10⁻¹⁸。 paidfront.py 12 late 11 和 -- 核算，16 个余量至少 1503935·10⁻¹⁸。 code/paidfront.py 的 sieve 版两起点各 16 个 (2553) 通过。 code/orderquad.py 核 380700 个有序项、320 个投影及 2048 个二次扣款，另见 P-GRH-115。 paidfrontcheck12_sieve_8-9-10-11 的 16 个严格不等式通过。 P-GRH-115 的 (2605)、(2607) 测试。 12_sieve_8-9-10-11-12 的 16 个严格比较均留至少 1380754 个 10^−18。 code/mixplancheck.py 对两端分别重建 43 和 51 套方案，32 个严格比较在 10^−18 单位至少留 11230。 bridgeshare.py、bridgeaudit.py 对 32 行共 96 组限制核价。 cut 两套共 32 行与各三组限制的 mixplancheck、bridgeaudit 均通过。 局部核验见 ORDERGRID §5，全段 (2652) 未证。 code/conecheck.py 625 组 H2 单边舍入及误差系数通过。未对无穷表验证 (2660)。 mixplancheck 和 bridgeaudit 均 PASS，第 14 片的扩展不改变短前缀的余额。 55 份混合方案与相应桥段分量由 mixplancheck 和 bridgeaudit 另核。 code/envelope.py 和 code/checkenvelope.py 两次独立核 30 行、26 组乘积，21696 个真标签。 code/softmoment.py 验证 (2759) 积分的 1280 格、6542 个小素数、15 行指数和 43992 个真实整除对。 12_cut_8-9-10-11-12-13-14-15-16 的 59 份表格，mixplancheck 与 bridgeaudit 核算通过。 code/allindices.py 核奇最小公倍数≤32768 的 311566 对，真阶 74039 对及 (2772) 的 17 行指数，(2766) 必须按费用的分数上界取整。 高端常数不变。32 份定价及拆桥证书，42、61 个组合方案，statement.py 核 8 行。 roughdivisor.py 核 742 个格、10 个指数和 39321 颗中的 107 个例子。 edgekernel.py 两次，140202 对与 993 个见证。 61 个方案经 mixplancheck，四列及三种桥段拆账另由 bridgeaudit 复核。 factorintegral.py 核 1288 个整数与全部端点、积分、对数上界，合计 ≤.000054386747083。 stairshare、stairaudit、primetopup、stairloss。四列最小余量大于 51391·10^-18，1146 组分配式通过。 powerdual 在 9005 个惰性位置核实完整幂，4950 组斜率与 375 组合成费用通过。 第 18 片与 13_cut 的 56 项方案和桥段均重算，statement 十行 PASS。 code/cyclicprimes.py 23 个群和 57528 个素数幂行。 code/fieldmoment.py 双次复核前三段与极远分组，无穷上界 .006534135809796。 netdual.py 对 12241 个有理实例核 (2922)、(2925)，582 个有限二次常数取等。 netcut.py 正反向核 1172 个真位的筛选包含及常数。 netmiddle.py 核 66072 组候选 C、50359 个分解及两次计数。 bridgeshift.py 检验 1386 段与 240 个真素数处的核，未检验整个 (2941)。 61 组分配，16 行严格余量至少 187475·10^-18，bridgeaudit 通过。 (2934) 加 (2958) 已核 <.0000544。 真表的 150 个键均不同，另以 450 项人工权测试合并。 code/sparsedirections.py 核起点，j=2048 直接证 3 颗素性并验两阶和分裂，j=41 筛出固定 m 的 11981 颗，3 个峰的实际数 12,4,2 和分裂数 16,5,2。 code/mixedlayers.py 核 13512 个记录、1112 个多方向样本和 j=2048 三颗的实际权重。 code/stairaudit.py 核 14_cut 四列插入 H 后的最小值 .101367249999 与末项减款。两张新表共 101 套网格计划。 orderreserve.py 独立核 (3007) 差额，下整至 10^-18 为 .101285492123609375。 heightfour.py 代入四笔合计并核验 3186 个批的窄段估计。 MIXPLAN 与 BRIDGESHARE 的两套 8–20 合计 109 份计划经独立有理复算。$m=1$ 的 10 列分别为 .092922769152、.092981898453。 code/roughorder.py 两次核 1739 组、94077 个奇素数、3283 颗真惰性素数的分解，收据相同。 code/omegac.py 验 330 套随机取根的平方权、19894 个有序项、19 个截断、5205 个阶对及 15 个指标指数。 MIXPLAN 与 BRIDGESHARE 的两套 8–21 合计 114 份计划经独立有理复算。$m=1$ 的 10 列分别为 .092997251590、.093056266793。 code/towerprice.py 核 146797 个方向对、8138 颗真素数、5 个指数端点和合计。 code/powerboxes.py 核 114880 个奇素数、1740 组，(3162) 和 (3044) 最小余量各超过 .309 和 8.236。 code/divisorcover.py 核高度界常数、余量与小样本。 (3201) 八行合并和单型表的根式取整均另作有理比较。 MIXPLAN 与 BRIDGESHARE 的两套 8–22 合计 111 份计划经独立有理复算。$m=1$ 的 10 列分别为 .093090571378、.093149698380。 (3214) 及 radialtwin.txt。 radialgrid.txt。 (3241) 的两套格。 (3264)。 MIXPLAN 与 BRIDGESHARE 的两套 8–23 合计 111 份计划经独立有理复算。$m=1$ 的 10 列分别为 .093166036351、.093225254154。 15_cut 的 41 份混合方案和同阶版四列以整数复核，stairaudit15 最小余量下界 71171·10^-18。 MIXPLAN 与 BRIDGESHARE 的 8–23 签名片数 15 共 53 份计划通过独立有理复算，$m=1$ 之 10 列为 .093284705100。 18 组系数，10 类所列四行另按有理数复核。 radialsubsetcost 45 行和报表 7 行的双重比较通过。 code/radialcount.py price 和 RADIALCOUNT §§3、4 的两表。 radialpowercost.py 三列三档和示例范数。 同次取小核对见 radialfilter_price.txt。 MIXPLAN 与 BRIDGESHARE 的 8–24 签名片数 13、14、15 共 162 份计划通过独立有理复算，$m=1$ 之 10 列为 .093201125642、.093260385769、.093319879326。 radialmean_price.txt 的九行 fixed，未证示例假设。 radialpowersift_price.txt 的 keep 行。 markedmean.txt，00 类 d=1 提取。 MIXPLAN 与 BRIDGESHARE 的 8–25 签名片数 13、14、15 共 160 份计划通过独立有理复算，$m=1$ 之 10 列为 .093228081042、.093287373740、.093346900078。 cubicread.py 验 1654 个端点，余量乘 10^18 下整 571568。 41 份条带方案、16 个上限和两种分段逐列复核，stairaudit16.txt 最小严格余量 46821·10^-18。 code/dualray.py 在 63857 对中保留全部 8177 个真阶。 MIXPLAN 与 BRIDGESHARE 的 8–25 签名片数 16 共 53 份计划通过独立有理复算，$m=1$ 之 10 列为 .093377093067。 code/thinread.py 核 (3563) 具体取整后的因子合并。 code/realblock.py 和 blockcompress.py 的 72 组 64 阶双块例子中达标者负惯性最大 2，未达标者最小 62。 code/diagbias.py 核第二类支出 .000024259115 与四列最小余量。 code/indexholder.py 逐数核 65536 个奇数的卷积与 17 窗，收据双跑相同。 descendcost.py、descendcheck.py 的 768 窗、24,000 约数例与 278,771 有序搭档，scaledchain.py 用原两计划重加 20 项严格比较。 bridgetop.py 核 21 条整轮、20 条分层界，6155 颗惰性素数与 9196 个有序项，另 100 次权和比较。 commonheight.py 核 11526 颗真素数、71829 个有序项、476 个投影线对与 234 次 RH 区间分支。 MIXPLAN 与 BRIDGESHARE 的 8–26 签名片数 13、14、15、16 共 208 份计划通过独立有理复算，以下只作未缩放历史表的代数比较，$m=1$ 之 10 列为 .093265699389、.093325037600、.093384609756、.093414826032。 code/wordpairs.py 两次重放一致，612 个 CRT 类、548 个真位置、299756 个有序互异对、422 个指定首端、8226 个仿射字组合。 code/fullmass.py 各 2240 个换价格，100 母带组、1134 联合主项、10691 高端窗段及 256 个短约数格，四列重放两次。限制列 10，严格差下界为 423357·10^-18。 code/zeroband.py 核阶乘下界、平台和两个分界指数。 code/commonpair.py 核 256 个筛支撑、6155 颗真表、12784 对、7046 组 Cauchy、378 个截断及 (3951)–(3952) 表。 code/tilted.py 的 6155 颗有 19767 和 15179 次短约数检验，两型截断合计乘 2^60 上整得 15421。 P-GRH-84，未核全体例外。 只核所用 b_B，(3998) 未证。 code/commonpair.py 逐字复核，40955 例分类、171201 个保留子集、45 次筛恒等式、19794 个真实投影。 cardinallift.py 的 (4741) 和 17 个大幂，未取真零点值。 code/commonprime.py 的 209 颗、973 有序对、784 个键、25378 个局部数及 (4528) 六行比较。 code/farparity.py 核两级数、41 个素因子、6155 颗真素数和 320 个全周期交集。两份旧表程序逐字复验。 P-GRH-84 COMMONRECT §5。 见 P-GRH-84 的 COMMONFIX §9。 P-GRH-84 的 SHAREDNORM §6.3。 sharedcut.py 两次通过，(5656) 未计算。 commongrid.py 重核 1250 个标记例、14641 张表、51975 个 CRT 四角。 P-GRH-84、COMMONHIGH §11。
What this does NOT show: (547) 的例外并未付费，不能将其人数上界作为费用。未得 (549) 右侧对实际最大非零表示数的统一上界。 无权矩 (888) 仍是未证明的充分条件。 (897) 的矩次数趋近于 1 也没有被 GRH 下的人数界证明。 没有证明 (1066)，(1068) 仅为方法限制。 完整精度的 (1185) 未得。 行 i、ii 的新算术输入及至 2^768 的有限段均未证。 没有给出 (1245) 任何一个端点的证明。 (1281) 两段均未证。 (1254) 的改表仍否定较小和的上界，原域问题开放。 (512) 已排除仅由该条目保留的分裂界推出 (1519) 第一行，真实两底数的条件未证。 (512) 允许的形式表仍能违背 (1539)，未得到真实底数矩。 小样上端固定为 2^39，未证 J≥226 的人数条件。 该样本没有测到权的上限，(1601) OPEN。 (1610) 仍 OPEN，不需与 (336) 同时成立。 (1625)、(1634) 均待证，(1503) 的改表不能用于否定真值。 未证 (1635) 或 (1636) 的算术估计。 没有得到 (1752) 本身。 (1770) 对真实数域仍未证。 (1848)、(1849) 仍 OPEN。 未证高次数的 (1860)。 没有从逐域 GRH 证明 (1914)。 未证校正后的 (1931)。 没有证 (1940) 的实际算术输入。 未估 (2028)，未计算真实零点。 有限高度的原零点写法仍缺 (2037) 的两项。 未得 (2251) 对全部真表。 (2256) 仍为额外算术输入。 未得 (2265)、(2267) 对真实阶的总估计。 前述节省限非零目标异对，(2390) 未证。 (2493) 的零型、未付非零型和有限项仍未控制。 (2506) 尚未在全部真素数上核实。 三角合并不是对所有实际 Gram 矩阵取最优，(2660) 仍缺真阶算术。 不保证真方向均集中在给定清单。 (3148) 只对原 (12) 的同一历史付款，不能直接上界 (2998) 本身。 (3566) 仍未证，(3561) 不直接控制 (3544)。 没有以 GRH 证明 (3597)。 (4049) 仍未证，过线的 Δ_p 并非免费。 (3951) 仍未达到任意 q 上的整个四次根带。 (4065)、(4084) 及 (4100) 均尚无证。 (5210) 为留下时必须出现的真阶数下界。未控制此类排列的实际总量。 (5159)、(5160) 任一高重数的实际总质量仍缺界。 未付清 (5841) 的小 Q 大素指标或 (5840) 的大模方向重数。
Inputs still missing for the target: (336) 对有限桥段与两类远端余表的联合估计。 (2540) 仍未证。 (2594) 在固定底数 3,5 的表上仍未证。 (2756) 未证。 (2765)、(2766) 均未证。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对 (731) 中仍有大量不同完整方向的同阶簇控制其总量。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-127
Lane / sub-task / target: A / 真实前缀与 (12) 六组交叉 / N-COND
Headline (one sentence): (12) 的完整前缀至 2^43 共 152880549692 颗，四种 parity 的平方费用均不超过 .003475433384994。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): 前缀上界本身不使用 GRH。在下列假设和 FRONT (550a) 下得原 (12) 及 (N)。若用 TOPPAIR §5.2，2^39 后可取 .18294743、.17002405、.16081616、.16474871。至 2^40 的上界可降到 .001489562392986，四种余项阈值可改取 .18225432、.16881016、.15945733、.16350474。POLAR §6.3 另得 2^39 后 .18294743、.17007133、.16098999、.16489128。§6.4 在 2^40 后可取 .18225432、.16891195、.15979541、.16377369。用 SIGNENERGY §6，在 2^39、2^40 后分别可取 (.18335058,.17032904,.16121952,.16514245)、(.18264101,.16910059,.15984003,.16388033)。另用第 3 片的 2^39 行取 (.18368201,.17062457,.16161700,.16551462)，2^40 行取 (.18295943,.16938589,.16022659,.16424194)。改第 4 片的 2^39 行取 (.18380145,.17073175,.16175664,.16564417)。第 5 片后取 (.18383900,.17077680,.16182392,.16570372)。第 6 片后取 (.18385917,.17079840,.16185445,.16573097)。第 7 片后取 (.18387435,.17081686,.16188164,.16575486)。第 8 片后取 (.18389038,.17083425,.16190608,.16577653)。第 9 片后取 (.18390495,.17084872,.16192553,.16579395)。仅在 2^39 之后取余项时，也可按该式使用 .18294743、.17002402、.16081570、.16474833。2^41 后按 FRONT §5 可取 (.18163115,.16709498,.15749725,.16174144)。§5.1 给出 (.18167699,.16732792,.15787362,.16207327)。§5.2 给出 (.18180686,.16760665,.15826810,.16242477)。 3·2^40 后按 FRONT §6 可取 (.17748118,.16260423,.15268678,.15707939)。 同端点 §6.1 给 (.17821244,.16363387,.15422177,.15848191)。 FRONT §6.2 更新至第 5 片，2^41 及 3·2^40 后的通用 t_c 可分别用 .15855390、.15449454。 $10^7<p\le2^{39}$ 的 $Y^5>X$ 共 129164 颗，小窗 (1066) 左乘 $j^2$ 的最大上界 .53023223，改成 $X^{1/8}$ 为 .61148128。 FRONT §6.3 至第 6 片后，2^41、3·2^40 的四类最小额度分别为 .15870352、.15463779。 DIRECTIONCOUNT §5 的无 GRH 有限计数，至 2^42 未删标签、251≤q<3001、ℓ>251 时每个 C_D(ℓ)≤2N_D。 JOINTORDER §5 的有限核验在 $10^7<p\le2^{42},q<3001$ 取全部重复阶，有 9348354 个通过 (1127) 的乘积门槛；未用于远端扣款。 FRONT §6.4 把符号表延至 $751\le q<1001$，$2^{41}$、$3\cdot2^{40}$ 的四类最大平方价各为 .001532903425335、.001869933131031 以下。 (1155) 后各原价 (550a) 的 t 增加 .00090641，四个端点见 NEWBANDS §5。 FRONT §6.5 完整前缀至 2^42，(1155) 后四种余项额度 .17523747、.16104158、.15185148、.15606827。 FRONT §6.6 按 (1155) 将 2^41、3·2^40、2^42 后的最小额度依次放宽至 .16009717、.15601172、.15214968，至 2^42 的平方上界 .002190947872765。 同样的假设在 5·2^40 后按 FRONT §6.7 给原价最小额度 .14757700，(1155) 改价给 .14848341，(1241) 取 J=288、320 后给 .04697087、.09617596。 同前缀 5·2^40、签名计至第 9 片，(1155) 后 (336) 用 (.17184065,.15782420,.14878462,.15296778)。 至 3·2^41 采用相同签名，还有 (1155) 后的 (.16853219,.15442545,.14541133,.14961776)。 FRONT §6.10 第 10 片止，(1155) 下 1024、1536、2048、2560、3072 块对应最小 t_c 为 .16064718、.15654053、.15265806、.14904518、.14569109。 FRONT §6.11 至 7·2^40 的四种上界，按 (1155) 可用 t_c=.16542286、.15151275、.14258740、.14677591。 FOLD §4.2 另核至 $9\cdot2^{40}$ 的计数目标 171288382277 及 44 位预检。 签名第 11 片后用 FRONT §6.12 的六行额度，最末一行最小额度 .14296763。 FOLD §4.3 从 10^7 开始至 2^43 的标签共 152880549692 颗，完成全部批内分片。 FRONT §6.13 在 2^43 上端给 (1155) 的 t=(.16249739,.14891205,.14006841,.14423810)。 PI4 两类端点延至第 6144 块，扣去 10^7 后惰性素数 226129417022 颗，只计数量。 至 4608 块新增 18407832585、累计 171288382277 颗。 FRONT §6.14 的 4608 块四列，签名到片 11 时前缀平方不超过 .003909427776946，(1155) 最小额度 .13651084。 第 12 片后 (1155) 在 2^41、9·2^40 的最小额度各为 .16099556、.13673144，另有六个中间端点。 FRONT §6.16 的 10·2^40 端点共 189627829046 颗，签名至第 12 片。四种平方上界最大 .004440209877627。(1155) 下四个 t 可取 .15456912、.14110034、.13241871、.13656806，n≥44。 FRONT §6.17 将第 13 片在 1024 块合并后，九个完整上端至 5·2^41 的平方价格上界均 ≤.004424071365768。 FRONT §6.18 整合前 1024 块中第 14 片的签名。对 (10^7, 10·2^40] 的 189627829046 颗，(336) 的四列前缀平方价均 ≤.004407576238781。 FRONT §6.19 完整到 11·2^40，207906231035 颗，(336) 四个平方价至多 .002337553066792、.003826126978682、.004974605780943、.004404393633959。(1155) 对应四列可用 .15050814、.13714748、.12853729、.13267345。 FRONT §6.20 补到第 15 片，十个端点，11·2^40 处最大前缀平方上界 .004965430317780。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 对每个 $c=00,01,10,11$、每个整数 $n\ge40$，考虑 $2^{40}<p\le2^n$ 的全部惰性素数，按 REPORT §3.2 的同时删除及 BLEND (334)–(335) 取有理数 $0\le u_{ip}\le\chi_{ip}$，要求存在选择使 $5L+\sqrt{\sum_q\min\{G_q,M_{0q}+Z'_q+2\sqrt{Z_qB_{0q}}+B_{0q}\}}\le t_c$，顺序为 $(.18225432,.16881013,.15945688,.16350438)$。较小前缀的版本改为 $n\ge39,\ 2^{39}<p\le2^n$ 及上列相应数字。2^41 版取 $n\ge41,\ 2^{41}<p\le2^n$ 及 FRONT §5 的 $t_c$。所有定价用原 (12) 共同新旧历史及每颗一次指定的目标。 3·2^40 版取 $n\ge42,\ 3\cdot 2^{40}<p\le 2^n$ 及 FRONT §6 的 $t_c$。 小窗 $j=23,\ldots,38$，包括 $D\le300001$，$j=23$ 只取 $p>10^7$。 2^42 版取 $n\ge42,\ 2^{42}<p\le2^n$ 与 FRONT §6.5 同一行的原价或改价。 至 $b=5\cdot2^{40},3\cdot2^{41}$ 均取 $n\ge43,\ b<p\le2^n$，用 FRONT §§6.7–6.9 同一行的 $t_c$。 第 3584 块上端后的 (336) 对 n≥43 及 §6.11 的 t_c 成立，沿用 (1155) 的 GRH 清单。 本次上端 11·2^40、n≥44，仍按 §6.11 的同一 GRH 清单和目标历史。 同 §6.18 及 §6.19，签名取至第 15 片，完整上端 5632。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8 中 fibrekit 和 D-CRIT §§2–6、10，P-GRH-91、93–95、97、100、109、120、122、124、126。FOLD 和 FRONT 的前 8 片至 d88e80975。
Proof location (section numbers of this report): FOLD.md §§1–3 及 FRONT.md §§1–6、TOPPAIR.md §5、POLAR.md §6、SIGNENERGY.md §§5–6。 FOLD §4 预检。 AXISDIV.md §2。 FRONT §6.3。 DIRECTIONCOUNT.md §5。 JOINTORDER.md §5。 NEWBANDS.md §§1、5。 FOLD §3.5、FRONT §6.5。 FOLD §4，FRONT §6.7。 FRONT §6.8。 FOLD §4、FRONT §6.9。 FRONT §6.10。 FOLD §4、FRONT §6.11。 FRONT §6.12。 FOLD §§4.1、4.3–4.4。 FOLD §§4.4、4.6。 FRONT §6.14、FOLD §§4.4–4.7。 FRONT §6.15。 FOLD §§4.9–10，FRONT §6.16。 FRONT.md §6.17，余项与 §6.15 同。 FRONT §6.18。 FRONT §6.19，FOLD §§4.11–4.12。 FRONT §6.20。
Most fragile step: 在同一历史中按 top 分配实际平方价。片 22、27、31、32 可跨界，(550a) 用支持上的最大系数，每片在每个线性上界内只收一次。
Numerical checks done (what, code location, result): code/fold.py、front.py、frontbands.py。旧前缀和增段 10025598557 颗的计数独立复核，54727 个 q≤31 标签用 fibrekit 复算。三前缀 12 行的两项交叉和均与可行分配相差 ≤10^−20。2^41 版另核 64785 个 q≤31 标签及 15 片八部分的合并。 end43.sh 复核 1992910 颗的两种算法、2776 颗的短区间，2^43 的目标人数 152880549692。 3·2^40 另核 71303 个 q≤31 标签、第 10 片三份及总人数。 topsel.py 1536 核小轮，polarprice.py 1536 4 5 sign 试第 2 至 4 片。 sign0_1024_5_6.csv，56112922 颗，polarprice.py 1024 及 1536，见 §6.2。 code/axisflow.cpp、axisflow.sh、axischeck.py 验 16 窗 112 组共 129164 颗过线标签的两阶及所有群内约数。 8 份汇合 47269613 颗，97194683688949 个有序对，双端点四类全部通过。 FOLD §3.5 至 2^42 核 78330239132 颗、前两片 76187 颗逐一对照 fibrekit。 anglepairs 的 1282275233 颗，angleverify 独立复算 44805 颗，17406 次重合，最大有序比 2。 joinscan、joincheck、joingcd、joinphase；7 个小阶和大表的 1019 个样本阶独立核对。 shard、front、polarprice 合并 8 份，含 171977769811117 个同轮有序项。 code/newcheck.py 按 16 个整数等式核对。 第 10 片 85310219 颗按三份合并。topsel.py 2048 bands、polarprice.py 2048 4 8 sign 及 newcheck.py 2048_4_8 四行均验。 sign0_1024_8_9 八份 122998376 颗，三次重算 signprice 与 newcheck。 97139598054 颗与 PI4 一致，80284 颗小 top 用 fibrekit 核，整数合并见 domaincap9_2560。 第 9 片 8 分片的 183719711 颗合并后，核 4 个前缀共 16 项。 3072 块与 PI4 对齐；fibrekit 83770 颗，独立核 774+23 个整数表；newcheck.py 3072_4_10 四项通过。 第 10 片 272595613 颗，8 片合并和 5 组 signprice、newcheck 一致。 第 3584 块累计与 PI4 相同，86696 颗 q≤31 单独核对，四列用 newcheck.py 核算。 end44.sh 交叉算 1961576 颗，另有 2742 颗与 fibrekit 全部匹配。 code/shard.py 和 front.py 对 452776959 颗，polarprice.py、newcheck.py 对六个端点。 lasttop.cpp 补片 174100824 颗，上一批的 174193845 颗独立重算，分片行逐字节相符。front.py count 4096 与 pi4 相符。 FOLD §4 的 4096 块，fibrekit 核头两片 89386 颗，front_4096_4_12 各行 <.2，BARE §4 复核到 2^43。 FOLD §4.5 在 4208 块的前两片逐颗核对 89917 颗，另核 7955 颗，4096 块旧总表重放一致。 FOLD §4.4 再核 4208 至 4228 的 719782274 颗，仍未计完整高段价。 code/count44.sh 核 13 个端点，首行双列同 pi44，旧价计数重放。 独立 PI4，前两片 91799 颗、2265007625 个有序项。 171288382277 颗，91799 颗低片同 fibrekit，code/newcheck.py 4608_4_12。 polarprice、newcheck 各 8 张表。 前两片全 94014 颗逐颗用 fibrekit 复核，front_5120_4_12、13 均每行 <.20。 第 13 片 24 分片 384413010 颗，8440607560 次约数访问，530482775591604 个展开项。重放 §§6.15、6.17 的共 17 对价格，逐份一致。 第 14 片 48 份合计 604272332 颗，前缀两个程序逐列核对九个上端，grantfront15 另重放两遍。 两次选出的 96106 行逐字节一致，fibrekit 独立核第一、二片和 50076 个键。5632 的 9 份 Python 合价、核价收据逐份重放。 48 片合计 480448827 颗，8924825922 次约数访问。十行各四个单向核验通过。
What this does NOT show: 前缀价格没有用于 P211 的原价。(336) 还没有对无界截断证明。
Inputs still missing for the target: 从任一对应端点起的 (336)，或其它保留原 (12) 的足量估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用后续批次检验余表的实算成本和集中程度。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-128
Lane / sub-task / target: A / 共同显式公式与真实并集的距离 / N-COND
Headline (one sentence): 即使显式公式的整数支撑达到 exp(√M)，各层点列相容、分裂计数和指定混合高度也能同一份满足，同时形式 (12) 无界。
Claim type: CONDITIONAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): LONGTRACE §1 及 §7。有同一套局部选择及正整数重数的相容中线点列，同时有 (552)、(356)、(564)–(565)、规定范围的 (255)、(256)、(492) 和三角形素数估计，(276) 及 (363) 仍成立。按 (875)–(877) 可再同时要求每个反演层的点列重数被 φ(t) 整除，支撑不变。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 仅对真实域。奇 M，$L=\log M\ge 2^{1024}$，$H$ 遍历 $W\le\mathcal A_M$ 的循环子群，$t$ 为 $|H|$ 的奇部。$B(M,W)$ 是 $2^{-48}\sqrt{L\varphi(M)\varphi(t)}\prod_{\ell\mid M,\ \ell\text{ 素}}(1-2/\ell)$ 在 $t>1$ 上的最小值，空时为无穷大。(552) 用所有 $g\in C_c^4(\mathbb R)$ 且支撑在 $[-B(M,W),B(M,W)]$ 的测试。$p\mid30M$ 保留真系数。分裂检验取 $X\ge 2^{J+2},\ J=2^{2^{2048}}$。混合高度用 $V_*=2^{300},\ j_*=2^{320}$。超支面板取 REPEATED §1 的 $j_0\ge4J$，原 schedule C、parity 10、零目标、同一历史。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §§2–5、10、P135 (A11)，P-GRH-03、13、75、76、81、99、101–104。
Proof location (section numbers of this report): LONGTRACE.md §§1–7，及 MULTIPLICITY.md §4。
Most fragile step: 不放回排列须拆成两半以保存 1/φ(t) 方差，平方项 p≡−1 mod t 要按均值支付。反演用 (560) 的局部折扣，重抽须同时复核频率、分裂计数及所有本原方向。
Numerical checks done (what, code location, result): code/longtrace.py，18234 种半块、44922 次揭示、15363 个反演行、48786 对支撑、2656000 个小素数混合幂。code/tracefit.py 原收据复核相同。zeromult.py 核 (875) 的局部上界和 (876)–(877) 的乘子。
What this does NOT show: 没有让点列成为改后 Euler 乘积的零点，没有给非平凡混合域任意支撑的公式。不是 GRH 对真实底数不蕴涵 (N) 的证明。
Inputs still missing for the target: 要用真实全局算术或比 (552) 及上述条件更强的信息控制 (336)。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 停止只把截断延长的尝试，检查真实整数在不同阶共同方向上的约束。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-129
Lane / sub-task / target: A / 原历史的饱和费用及后缀筛 / N-COND
Headline (one sentence): 用上端支撑线和另一条增量下界，保留原角点递推并在同参数下严格减少 (425) 的证书价格。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): TANGENT §§1–4 的 (567) 可代替 (417)，用 (568)–(569) 扣款；在 (570) 下 (571) 仍可用组首及合并层的界，取整按 (572)。§5 首例在 $J=45$ 对 10 给 $W_*\le.041611028884231$。§6 的 (575) 另给同轮一次幂交叉一笔 CRT 扣款及第四个角点，改权例 $W_*\le.032227486281439$。§7 (597) 允许再加入十六颗的共同筛除。§8 在上限 .855 时给 01、11 的另一组合法斜率。CLONE (623)–(625) 对等长任意两列成立，(626)–(627) 增加保留两种指数的选项，§5 得 $W_*\le.037482225567395$。(823)–(824) 按七坐标掩码使用同一截距并允许负扣款。(825)–(827) 用严格阈值、组内位置及不跳概率得到 (828)，45 位粗表 $W_*\le.035422514785591$。(829)–(833) 后以 (834) 代价保留旧集删项收益。未删的 (823) 在 u=14、B=50 时给 $W_*\le.032180795997449$，再按 (831) 给 .032539000587959，见 OLDSHIFT §§5.2–5.3。 FIVE §4.2 把 (834) 的初始和分 56 格重算，用 (886) 及 (857) 得 10 在 $T=0$ 的两总价 .041573608311133、.041557267406755。 按 (894)–(895) 先选两套等比格的有向对，45,3,38 粗表的 W_*≤.033841490456927。 J=45,u=14,B=50 的 (887) 六组合计价格逐项上界见 FIVE §4.3。 DEEPFIVE (1138)–(1141) 及 §2.1 的四行格子表。
Hypotheses / conditions (verbatim): D-CRIT §10 原 (12) 同一历史、同一 parity，一颗一个目标。PAST (419) 取 $\rho=y_q=0$，在 $101\le q\le2^{24}$ 取 $1<m_q<\infty,\ w_q=m_q/(m_q-1),\ \sigma_q\ge0$，$1<v_q\le2,\ t_q=v_q/2,\ b_q=t_q^2-w_q(1-t_q)^2\ge0$。用筛时 $v_q q/w_q$ 非降、EIGHT §3 的权和 (538)，用组时 $0\le c_i(q)\le c_*,\ c_* t_q^2\le b_q$，组内切线参数不变。首例为 TANGENT §5 分段和 $u=3,B=38$。§6 另用 (573)–(574) 的两条非降条件及 $g_q\le w_0$，(575) 用原 §3 同一 CRT 表、$F_3=F_1\cap F_2$，取 §6.4 的整套参数。§7 改取 §7.1 参数，在三个乘子上均用 REST §2 的附加项，$s$ 取 REST §3 定义，此时允许 $c_i$ 带符号，(570) 只用上界。CLONE 用 §7，另要求 $v_q/w_q$ 非降及 $w_q\ge23/20$，复制只在 $q>97,\ k=1$ 做一次，示例 $J=45,u=3,B=38,\Delta=24$。OFFSET 仅在 parity 10 的 (425)，取 TANGENT §7 全部参数及 offset.txt 表。OLDSHIFT 另取该文 §3 的分段，$q>31$ 用 (831)，$y=k/q$。这些局部断言不需要 GRH。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §§2–4、10，P-GRH-112、113、114 的无条件递推及 P-GRH-117、119。八表另用 P-GRH-125。
Proof location (section numbers of this report): TANGENT.md §§1–8，CLONE.md §§1–5，OFFSET.md §§1–4，OLDSHIFT.md §§1–4。 FIVE §§4.1–4.2。 FIVE §5。 FIVE §4.3。 DEEPFIVE §§2、5。
Most fragile step: 不能直接在 (567) 的尖角使用 (449) 的单调性，须换成 (568) 并分别检查 (571) 的两项对组参数的单调性。 (1140) 对 5 轮后加项须用 4/3 倍。
Numerical checks done (what, code location, result): OLDSHIFT 核 58212 个动作点、14592 个输出格及 164178 个非均匀选择。OFFSET §§1、4 核 178944 个约束及 14592 个状态格、5120 个整组平均。code/tangent.py 核 64035 个标量点、57888 次归一费率；code/firsteight.py 逆像重算小表 5400 格及 28774 次初始分配。斜率 2 逐整数复现原表，改斜率后 $W_*$ 证书上端降低 .00282954 以上。四角点另验 7200 格、16384 组系数。combinedparam.py 与 firsteight.py 核八表的 14400 个输出及 28774 次初始分配。上限 .855 的小表另核 5400 格、85705 次初始分配。(623) 穷举 401408 个例子，两种保留法各验 25728 格，见 CLONE §§4–5。 gatecheck.py 独立核小表的分格和，gateprice.py 重算 $J=45,u=3,B=38$。 midcheck.py 复算 618 个有效初态和两套表的转移。 fivegate.sh 与 gatecheck.py 在 586302 个初始点核对 56 格及 OLDSHIFT 原表。 FIVE §5.5 的 44,9,50 即使余量取零也未通过 (808)，256 段分别 .040330191220421、.040312727107394。 deepfive.cpp、deepcheck.py 复核 7 条最坏线的 21 个格子。 FIVE §5.6 J44u14B50 的双网格初始价格改进向下 .001920439156574。
What this does NOT show: 第一行的价格未通过 .04 门槛，不能推断真实的 (12) 超支。
Inputs still missing for the target: 覆盖余下的桥段及全部指标的无界估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用细格计算同一支撑线的起点，接到 (537)。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-130
Lane / sub-task / target: A / 双指标未付素数的必要和充分费用 / N-COND
Headline (one sentence): 在 (548) 的 $b=1$ 子表上，Haar 并集范数与真实历史双向可比，(12) 必须给出 (579) 的表示数平均。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): HARDY (578) 和 (579)，包括首次达到 $1/25$ 时对所选子表 $\|M\|_2+2^{-167}$ 的充分价格及 (585) 的必要平方可和性。
Hypotheses / conditions (verbatim): 无 GRH。原 (12)、schedule C、同一新旧历史、固定 parity 和每颗一个固定目标，任一有限面板中任取满足 $X=2^j<p\le2X,\ j\ge2048,\ p=2qt+1,\ q>t>X^{2/5}$ 为素数、$\{\operatorname{ord}_p9,\operatorname{ord}_p25\}=\{q,t\}$ 的子表。(579)、(585) 以所有有限面板的原 (12) 成立为前件。充分价格用于首次到达，前面各轮新集范数严格小于 1/5。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 中 D-CRIT §§2–4、10、n-tail-20261213/WINDOWS.md §2.1 的权恒等式，P-GRH-39、79。接入 P-GRH-100 不改变该卡 GRH。
Proof location (section numbers of this report): HARDY.md §§1–3。
Most fragile step: (582) 只把未来因子换成 Haar，过去因子取原核的实际值。每个 $(q,t)$ 至多一颗才能在 (583) 直接用 $1/q$。允许同一 q 在不同轴上。
Numerical checks done (what, code location, result): code/hardy.py 核 7349 个 Selberg 权对、32 个合成行的 8736 条路径及 3200 个条件核。真实小样本中有 21728 颗 $M=qt$，其中两个阶恰好分居两轴的为 0。
What this does NOT show: 没有从 GRH 推出 (579)，没有说明满足 (576) 的真素数存在，亦未单靠必要条件证明 (12)。
Inputs still missing for the target: (336) 中的余表估计，包括对 $M$ 或 $F^*$ 的足够上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 控制同一个 $(q,t)$ 对应多个 $b$ 的重叠和任意较小共同低位。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-131
Lane / sub-task / target: A / 同一 top 的多颗双指标素数 / N-COND
Headline (one sentence): 对全部 (548) 可在原 (12) 历史上只按小因子收费，$j\ge2^{24}$ 时密度偏差的检验费用小于 $2^{-24000}$。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): TWOLEVEL (587)–(588)、(590)–(596)。可用 $P+P^{\rm near}+2^{-80}$ 替换 (336) 中所选类型的价格，$P^{\rm near}$ 只计 $2048\le j<2^{24}$ 的两端。
Hypotheses / conditions (verbatim): 无 GRH。原 (12)、schedule C、同一新旧历史在首次到达 $1/25$ 的整轮截断，固定 parity 及每颗一个固定目标。任意子表满足 $2^j=X<p=2qtb+1\le2X,\ j\ge2048,\ q>t>X^{2/5}$ 为素数，$b<X^{1/5}$，$h=\ell_2 b/u,\ g=\ell_1 b/v,\ \{\ell_1,\ell_2\}=\{q,t\}$，$u,v\mid b$ 且均小于 $X^{1/10}$。$R_p$ 对应所抽的全部类型。$0\le f_q\le5,\ \|f\|=1$，各使用的 $t$ 的新集平方费用和小于 $1/25$。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 中 D-CRIT §§2–5、10、n-tail-20261213/WINDOWS.md §1.2，P-GRH-39、79、100、126。局部上界不调用 (547) 的 GRH。
Proof location (section numbers of this report): TWOLEVEL.md §§1–5。
Most fragile step: (590) 先付真实共同的 $t$ 块，再平均未固定的小轴。只有在 (593) 中已取 $t$ 块单颗均值才分别积分，重复的 $b$ 由逐次最小公倍数的商计重数。
Numerical checks done (what, code location, result): code/twolevel.py 核有理常数，四个小素数的指定阶陪集共 120 个目标、9624 个有序对及 4096 个重复六元组。均通过，不把合成底数当作真实的 9、25。
What this does NOT show: 未估计 (587) 的真素数总价，也未支付 (546) 或小于 2048 窗的全部费用。
Inputs still missing for the target: (336) 的实际算术上界，可带 (588) 的可选替换。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 研究 (587) 对表示数的对数节省及对两个指标的真实平均。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-132
Lane / sub-task / target: A / 双指标非零表示数门槛 / N-COND
Headline (one sentence): 在 (543) 原预算内，按 $\omega(b)$ 添加 (598) 的八个可选删除范围。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): LAYERSHAPE (598)–(606)，在 (336) 中允许同时删去 (542) 和 (598) 所选类型，总价仍小于 $2^{-22}$。包括 $b=1$ 时 $R\le2^{-22+7i/8}\sqrt q$，任一 $b$ 时 $R\le2^{-108-8i}\sqrt{qd}$。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 原 (12) 同一历史、原 schedule C、每颗一个目标，固定 parity。$j\ge2048,\ X=2^j<p=2qtb+1\le2X,\ q>t>X^{2/5}$ 为素数、$b<X^{1/5},\ u,v\mid b,\ u,v<X^{1/10}$，$h=\ell_2 b/u,\ g=\ell_1 b/v,\ \{\ell_1,\ell_2\}=\{q,t\}$。只取非零型，$d=[b/u,b/v]$，$800\cdot2^i\le\log_2 q<1600\cdot2^i$。新增范围只用 $(b,u,v)$ 两族及 $(1,1,1)$ 第一族。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 中 D-CRIT §§2–5、10 及 n-tail-20261213/WINDOWS §2.1，P-GRH-03、17、30、100、120、126、130、131。
Proof location (section numbers of this report): LAYERSHAPE.md §§1–4。
Most fragile step: 在 (601) 先对给定的两套小周期作 q 上的 Cauchy，局部取 (587) 两种价格的较大者。$k=0$ 的局部项不可除去 $I(\ell)$。
Numerical checks done (what, code location, result): code/layershape.py 有理数核 193600 个局部非零对、至 10000 的奇素数 Euler 因子及正尾、七列范数。另对 25281 组小因子核分解，1324 组中仅取第二支不够。
What this does NOT show: 仍缺 (598) 以外的表示数或人数控制，未证明 (336)。
Inputs still missing for the target: 余表的算术上界与近端未付群。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查能否把表示数的稀疏大值与一次低位多重性同时估计。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-133
Lane / sub-task / target: A / 两轴共同约数截断 / T 与 N-COND
Headline (one sentence): 把两条轴各自的条件上界放进 (W2) 得逐项更小或相同的非负 Gram 核，并允许在 (336) 的每轮内使用 (612)–(614)。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): AXISCUT (607)–(610) 对 (9)，(611)–(614) 对 (12)，允许用公共有理参数，在每个 q,e 中单独选取，取 1 时两步均不涨价。
Hypotheses / conditions (verbatim): (9) 用原 schedule C、单颗权 1/H、任意有限奇阶对、D>1。对 (12) 固定任意 parity、任意有限惰性面板和每颗一次指定的目标，沿用原 schedule C 的同一个新旧全体历史。候选为 p>2^39 的惰性素数，份额与 (334)–(336) 相同，(184) 与 (334) 的单颗界按原范围使用。无零点假设。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT (4)–(5)、P113 (Y3)、P209 (W2)，P-GRH-47、65、84、98、100。
Proof location (section numbers of this report): AXISCUT.md §§1–2。
Most fragile step: (611) 先对非负乘积用原历史的 inflation，再转 Haar 条件化。两种类型取最大值后，(614) 的单调性须对整个初段的积分证明。
Numerical checks done (what, code location, result): python3 -I -B -S code/axiscut.py 逐对核两组 P51 反例及 3134 个实际有序项，976 组实际投影，20480 个参数与类型核对全过。
What this does NOT show: 没有将 (9) 本身作半正定处理。D=H 时 (608) 的新核仍等于 (W1)，无法排除 P123 所示的集中。
Inputs still missing for the target: 短轴与桥段的余项，尤其大共同指标的零型与双指标大表示数的非零型。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 将实际方差按共同约数直接送入 (542) 的行和，再接已核的分裂权。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-134
Lane / sub-task / target: A / 按阶的带权矩 / N-COND
Headline (one sentence): 用并集上界、按阶选组和同一历史的核差估计，将原临界常数推广到带权二次矩、三次矩及趋向一次的矩。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): AVERAGECAP §§1–4 的 (633)–(642)，特别是新集按实际见证抽取的平方费用至多 $2Z_m^{1-1/m}(4/X^8)^{1/m}$，$Z_m=\sum_D\kappa_q A_D(B_D/F(D))^{2/(m-1)}/D$。§6 给 (643) 的范数付款，允许随尺度换 $m$。CAPRANGE §1 (644) 将 (634) 右侧的 2 换成 1。
Hypotheses / conditions (verbatim): 原 (12)、原 schedule C、固定 parity、每颗一个固定目标、新旧同一历史。计至新集首次达到 $1/25$ 的整轮，若始终未达到则到最后。只对新集坏点的一个实际见证取给定的 $0\le v_p\le1$ 份额，正份额限 $\log D>X^4$。整数 $m\ge2$，$X\ge\exp(\exp(\max(10000,1024m^2)))$。$F$ 为 (380) 的 $c=-2-\log2$，$A_D,B_D$ 用 (633)，$L_p=J_p=1$ 对可解零型。范数付款要求 $Z_m\le1$。这些局部不等式无 GRH 假设。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §§2–5、10、GROWTH §2，P-GRH-25、38、42、107、109。
Proof location (section numbers of this report): AVERAGECAP.md §§1–4、6 及 CAPRANGE.md §§1–2。向 (336) 的条件应用沿用 P-GRH-100 的假设。
Most fragile step: (637) 对一对标签的平方上界用一次条件最大值和一次 Haar 均值。(639) 只对一个因子的差取平方，其余先付最坏价格。(641) 在 $i=0$ 必须用总个数限制。
Numerical checks done (what, code location, result): code/avgcheck.py 核端点、大 k 的 56 格、1932 个公共约数和 800 次 (639) 核差。code/avgdata.cpp 对 P115 样本作诊断，未用浮点作为证明。
What this does NOT show: 这是充分的算术输入，未证明真实尾部满足它，不能将其价格转到 (9)。
Inputs still missing for the target: 真实表上同阶素数的矩及 (643) 下端以前的估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在 (638) 保留 top 分组，求较小尺度的显式允许权。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-135
Lane / sub-task / target: A / 带权矩的常数反向检验 / N-COND
Headline (one sentence): 在保留 P111 各项检验的形式表中，(634) 的常数不能提高任意正量。
Claim type: CONDITIONAL
Polarity: NEGATIVE (against a method)
Exact statement(s): 固定 $m\ge2$，任取 $c>-2-\log2$、$X\ge X_m$，存在 P111 的形式改动，改后 $F_c$ 的 $Z_m\le1$，原历史在停止轮已达 $1/25$，违反用该 $F_c$ 的 (634)。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 仅改动前用。$m$ 在结论中为整数矩参数，和域的模数分开取值。$X_m=\exp(\exp(\max(10000,1024m^2)))$。取 THRESHOLD (403) 的 $a\ge\max(X,m,2^{30},(1024/\min(1,c+2+\log2))^2)$，面板只含改动标号，目标全零，parity 10，$v_p=1$。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §10，P-GRH-111、134。
Proof location (section numbers of this report): AVERAGECAP.md §5，THRESHOLD.md §§1–5。
Most fragile step: 要用 (409) 的上界限制末轮全部阶的调和和，并保留 (408) 中指数级余量。停止时只取门槛下界。
Numerical checks done (what, code location, result): code/threshold.py 的选择参数及 §5 的不等式按 code/avgcheck.py 和 AVERAGECAP §7 核对。未构造此巨大素数窗。
What this does NOT show: 形式表没有真实的有理整数相容性，未否定 GRH 对真表的其它推论。
Inputs still missing for the target: 排除真实阶在这些窄带中的集中。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 为算术输入使用涉及不同阶的相容性，不能仅把 (634) 的常数调大。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-136
Lane / sub-task / target: A / 带权矩在有限起点的付款 / N-COND
Headline (one sentence): 原 (12) 从 D≥2^1024 可按一阶一单位给平方价 2^-65，也可按 (651) 同时取六类份额并付范数 .0000000028 以内。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): CAPRANGE (648) 的 53 个常数行及两种无限行；(651) 在该文 §6 的段划分、次数及方向下成立。只用第一类固定一单位时，(W1) 对系数 D/H 的同阶总量≤1 也给 2^-65。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 其中 (648) 只用第一族 $(1,1,1)$。原 (12)、原 schedule C、固定 parity、新旧同一历史、每颗一个固定目标、每个坏点取一个实际见证。段内 $A_D,B_D$ 为 (645) 的上界，$H_*,m,\eta$ 用 §6 表和相应的 (648) 行，份额非负、不重复、总和不超过对应未付标志。$m=1$ 要求逐阶 $B_D\le H_*(D)$，$m=2,3$ 各段要求 $\sum_D\kappa_q I(r)A_D(B_D/H_*(D))^{2/(m-1)}/D\le1$。只付固定一单位的情形 $D\ge2^{1024},\eta=0,B_D\le1$。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT (4) 及 P209 (W1)，P-GRH-30、42、65、112、127、134。
Proof location (section numbers of this report): CAPRANGE.md §§1–6。
Most fragile step: 每个 top 的 k 段先对整个小素数乘积固定 s，再取最小值。(645) 引入的方向因子改变非共同幂次的比值，不能只收最小指数。
Numerical checks done (what, code location, result): code/caprange.py 的 54 个局部展开和整数表。code/capcheck.py 核两套各 29149 格及 32 组方向模数。证明不依赖浮点值。
What this does NOT show: 没有证明全部真标签符合 (651)，也未处理 (W1) 该子表与其余标签的交叉项。
Inputs still missing for the target: 余下重数、方向分散及 D<2^1024 的未付费用。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用真实阶和方向将未付部分压到这些可验证的矩以内。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-137
Lane / sub-task / target: A / (418) 中跨块的非零目标 / N-COND
Headline (one sentence): 原始零线和输出可依赖未来输入的图像能在同一张表上逐位重排，所需的非零到期重量由 (657) 的最大行和决定。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): FIBREGRAPH §§1–3 (655)–(659)。局部条件与图像条件可合用 (418)，系数为每块深度的倒幂。以第一轴为输入时，非零到期重量可取 $D/(gQ_p)$。所有局部零线仍用 $1/Q_p$。
Hypotheses / conditions (verbatim): 无 GRH。原 D-CRIT (12)、schedule C、同一新旧全体历史、每颗一次固定目标、同一 parity，在 (373) 首次达到时含当轮停止，保留 (418) 或 (375) 的奖励及各自条件。有限表，各块改写在每个深度都是双射且为全表公用。局部要求的每个通过前缀至多有 $\ell$ 个通过的子位对。图像的本块输入与输出深度一致，恰为 $a_{i\ell}$，不读到期或更晚各块，全部函数固定于实际表。各张表可作共同凸组合。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §§2–4、10 和 P-NTAIL-181。P-GRH-107、112、129 的无条件局部递推。
Proof location (section numbers of this report): FIBREGRAPH.md §§1–4。
Most fragile step: 直接给定真实未来会改变核。只对非负增量在 (656) 收一次密度上界，辅助积分中每位先处理局部条件，才固定该位输入处理图像。
Numerical checks done (what, code location, result): code/fibregraph.py 的 7776 个真实状态和 96 个首轮上界比较全部通过。另核 99 颗真素数和 3719766 个非空行。
What this does NOT show: 两个相反输出方向的非零图像不能由本证明任意逐颗混用，未证一般 $\mathcal L_p\le1$。
Inputs still missing for the target: 用于余表的实际各阶总重量和方向重数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在已经结算的 (425) 各格中分配到期重量，允许真实指标大于一。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-138
Lane / sub-task / target: A / (425) 内的跨阶分配 / N-COND
Headline (one sentence): 在四十七位起点的原价内，允许把 (425) 的整颗零线、非零目标份额和不属于共同指标一的标签共同分配到 (660) 的模数。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): SLOTS §§1–4、6 (660)–(665)、(673)–(676)。10 另可用 (673)，取 $J=47,\beta=.9082$ 时余表 $.0048$ 不变，(676) 允许 $3\mid C$。通过该分配和余表检验即可推出原 (12) 与 (N)。$J=47,\theta=.18$ 在 10 仍可用 $.0048$，$J=48,49,\theta=1$ 在 10 可用 $.0024,.0054$。01、11 在 $J=47$ 各可取 $\theta=1$，上限不变。真 $M$ 及其余合数位置允许同时使用。另按 ROTATION (706)–(707)，在原 (425) 表可把合格的 $C=1,k\le31$ 非零项至少 $16/31$ 的份额并入，并将 (435) 的均值按余额计价。PAIREDSIFT §7 用真 $M$ 在上下两段同时给 (710)–(711)。$J=46$ 的 10 在 $q>2^{40}$ 去符号后仍可留 .0006，00 可用 .1536。§8 从 $2^{24}$ 起便无需符号，10 在 $J=46,47$ 分别余 .0005、.0065，00 余 .1583。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 原 D-CRIT (12)、schedule C、同一新旧全体历史、固定 parity、每颗一次指定的目标。对每个 $n\ge39,c$ 按 EIGHT §1 的 $2^{39}$ 前缀及各项付款，在 (425) 那一笔**改用** SLOTS (660)–(663)，每张表固定共同坐标，10 的第一张表只用齐次 3 条件，凸组合如 §2。10 也可单独改用 §6 的整张表，$\beta$ 如 §6.4。另要求对该截断存在上述有理分配和 (336) 的有理份额，使替换后的余表价格不超过所选上限。00 的 $.0904$ 不变。ROTATION 单独使用原 (425) 的整表，$38\le J\le52$，(706) 限 $97<q\le2^{24}$ 且 $D\ge2^J,\ a_c(D)=1$，10 用 (652)，01、11 用 (537)。PAIREDSIFT §7 是另一种取法，新增部分只给 $q=P^+(M)$，$M=(p-1)/2$，10 在 $97<q\le2^{24}$ 按 (710) 取 $\beta=3/4$，在 $q>2^{24}$ 取第 38 行，$\delta=9$，00 取 $\delta=6$，余表用 $R_M$。§8 始终取 $\delta=6$，$U_{30}=0$，10 按 (597) 所用的 J 同时取 (706)、(710)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §§2–5、10 和 fibrekit。P-GRH-100、106、112、114、116、119、125、129、137、139（仅 §6 用）。
Proof location (section numbers of this report): SLOTS.md §§1–6、EIGHT.md §5.3、THREE.md §6、ROTATION.md §§1–3、PAIREDSIFT.md §§7–8。
Most fragile step: 在真实动作上先作整表凸组合，原始零目标与非零目标不并存。只在同一模数、同样深度的离散重排后合并到期权，§2 第一张表不得在 3 增深。§6 在辅助积分中按 (675) 另计保留概率，不能对真实未来条件化。
Numerical checks done (what, code location, result): code/slots.py 的 30 组、slotcheck.py 的 96 对低位模数及 69120 次提升核验。6954 颗已认证真素数中，另给 134 颗 $C>1$ 找到互异的合数位置。rootshare.py 核三行额度和 (676)，rootcheck.py 核 300 张表、24300 个历史。rotcheck.py 核 114807 次符号、33926 次轴比及 (708)–(709) 三个小表 694260 格。另用 carry.py 和 conserve.py 对 00、10 复价。
What this does NOT show: 未证明 (663) 模数充足，未证明真实余表小于该上限。样本有意选在光滑的 $M$，不估计全体密度。
Inputs still missing for the target: 为全部截断证明可用分配及其余表的界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验其它初始轮能否同样利用均值并支付更大共同指标。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-139
Lane / sub-task / target: A / 共同投影、非零目标 / N-COND
Headline (one sentence): 在整个表上共用一次本原投影，非零目标的最小图像覆盖由 (666) 的割给出，并有仅依赖两轴阶和素数的 (670)–(671)。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): ROWMIX §§1–3 (666)–(672)。固定每个块共有的投影分布，允许每个输入点抽至多一列时最小价为 (666)。对实际非零目标，用均匀本原方向可以在 (657) 用 $b_p^{\rm row}$ 代替最大行和，在 (661) 用 (667)。$q\nmid k, Q\ge2^{20}, k\le125,\Omega(r)\le5$ 时此价 $b_p^{\rm row}\le.931410894$。
Hypotheses / conditions (verbatim): 有限表、非负有理权、每个素数块对所有标签使用同一次可逆坐标改写、各约数上由约化得到。D-CRIT (12) 原 schedule C，同一新旧全体历史、固定 parity、每颗先定的实际目标和 (373) 停止规则，按 (418) 或 (375) 使用。$D=[h,g], k=D/(h,g), q=P^+(D), Q=q^{v_q(D)}, r=D/Q$。不使用 GRH。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 PINNED (R2) 证明及 fibrekit，P-GRH-137，UNIFORM (165)。应用到 (661) 时还需 P-GRH-138 的全部条件。
Proof location (section numbers of this report): ROWMIX.md §§1–4。
Most fragile step: (668) 先对共用方向求期望再取最坏点。(667) 在已经实现的每张图像上投影再扩张，方向不能因颗而异。
Numerical checks done (what, code location, result): code/rowmix.py、rowlarge.py、rowrange.py。17429 个差向量、36468 个割、3300 个实际目标、94926 个非空低位点、6426 个局部恒等式。另有 3168 颗经认证的大 top 样本都通过 (670) 的单位检验，含 80 颗两轴均非满阶。
What this does NOT show: 有小例子 (666) 大于 1。未证明所有大 top 通过或同阶重数可控，未证明完整尾界。
Inputs still missing for the target: 对 (336) 证明全截断的算术估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在 3 的首轮直接按到期权折算非齐次项，减少分表损失。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-140
Lane / sub-task / target: A / 同阶矩中的重复 top 幂 / N-COND
Headline (one sentence): 沿完整 top 幂限制共同阶下标，可以在 (529) 的原价内按 (677)–(681) 增删两型，并将顶幂高于一次时的非零型缺口进一步集中到具体阶对。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): POWERSTRIP §§1–3 全部六行，(681) 可整组判定。(683) 的下端后，对每个 $\epsilon>0$，$Q\ge D^{z_0+\epsilon}$ 时可移出所列类型。$a\ge A\ge2$ 的所有非零型可取 (678)，$A=6,16$ 时分别 $4/5,96/125$。$a=2$ 时，若两轴都含 $Q$，非零型可取 $4/5$；一轴少一个 $q$ 时零型也可取 $4/5$，非零型在 $5/6$ 一行还需余下的同阶情形 (680)。合计另付 $<2^{-34}$ 范数，在 TOPPOWER 原 $.0000011$ 以内。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 本篇只用其中第一族 $(1,1,1)$。原 (12)、schedule C、同一整个新旧历史、固定 parity、每颗一次指定目标。惰性 $p>2^{39}$，$D=[h,g],k=D/(h,g),q=P^+(D),Q=q^a\Vert D,r=D/Q,U=q^b=(k,Q),a\ge2,Q\ge r,B=\lfloor\lg D\rfloor\ge512$。每个 $(B,s_0,a,b)$ 每行按 (681) 选一对参数，I 只能用一版，V 只按 (680) 前后的删项规则。其余各笔保留原有假设。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P-NTAIL-360 (M2)，P-GRH-85、100、124、139。
Proof location (section numbers of this report): POWERSTRIP.md §§1–5。
Most fragile step: (688) 的弱界不按不同 q 重付。I 在已有矩估计的距离集合中同乘 Q，III 固定阶比已定 q。按 (529) 合并同阶权后先对 b 和行收 $6(B+1)$，再按 t 计跨组 Cauchy。
Numerical checks done (what, code location, result): code/powerstrip.py 核 1998 个 a 的端点、有限常数表、77830 颗惰性素数。powerpartial.py 有 834367 个定向候选及 12 颗证书，partialhit.cpp 在 $p=14112071$ 的四类各计 633631943 对，最大非零表示数都为 70。
What this does NOT show: 未排除 (680) 的组，未解决 $a=1$ 或两轴都含完整顶幂的零型一般情形。P-GRH-123 仍相容。
Inputs still missing for the target: 真实 $a=1$ 等候选在全部有限截断的余表估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在 (529) 保留 r 的形状筛，特别考察一次 top 下仍含大幂的低位部分。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-141
Lane / sub-task / target: A / 低位根基与指定轴 / N-COND
Headline (one sentence): 在 (336) 中可按指定一轴的根基及同阶的四种矩估计同时删项，一次 top 且两轴都含 q 的非零型在 rad(k)≤√r 时把主指数降至 7/9。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): RADICAL (690)、(694)、(695) 的新增检验内积合计小于 $2^{-34}$，在 TOPPOWER $.0000011$ 以内。有限起点见 (701)–(702)，任意正余量见 (703)–(705)。一轴完全缺 q 时，零型和任意非零型主指数为 $1/2,2/3$，若另有 $\operatorname{rad}(r)\le\sqrt r$ 则为 $1/3,5/9$。该根基限制下两轴任意、$a\ge2$ 的全部非零型可用 $13/16$。这些主指数均需加正余量。 (2075)–(2086) 新删项的范数少于 $2^{-40}$。$B\ge2^{2048},Y=2^B$，一次 top 且 $q\ge D^{4/5}$ 的非零型余下须有三个固定的 $(h/q,g/q)$，阶比互异，共同邻点数 $>Y^{.12}$，每条边人数 $>Y^{.698}$，其余条件见 (2076) 及 §1。 (2087)–(2101) 对 $B\ge512,\ Q\ge r$ 的额外类型范数 $<2^{-42}$，仍用同一笔。$Q^{2-1/a}\ge 2^{124+4B/3}B^{22}$ 时全 C、任意缺幂的非零型均可付。$a\ge A\ge3$ 的显式指数为 (2089)。 SQUAREDEGREE §§1–4 再付 $<2^{-40}$。$B\ge2^{2048}, a\ge2,Q\ge D^{5/6}$ 的非零型未付部分只需 (2102)，每条剩余边须参加含 21 列、$>Y^{.006}$ 个共同 top 的 (2103)，每格重数 $>Y^{.569}$。另有 $Q\ge D^{.8}$ 的第 1、2 行。 (2113) 的 10 行再付 $<2^{-40}$。$B\ge512,\ Q\ge D^{.997722}$，或 $B\ge4096,\ Q\ge D^{.856812}$，或 $B\ge65536,\ Q\ge D^{.842879}$ 的全部非零型无 C 或幂次限制。 (2122) 可在同一 (336) 追加，全部非零型的 (2123) 用 min(2^88 B^8,2^100 B^7)(3/a)^(17/3) 替代 (2088) 的 2^124 B^22，新增范数 <2^−32。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 新增项仅在 (529) 使用第一族 (1,1,1)。原 (12)、schedule C、同一新旧全体历史，每个固定 parity、每颗一个固定目标，惰性 $p>2^{39},D>300001$，记号同 RADICAL §§1、4。(690) 的 f 为任一轴的阶，在 (701) 选缺 q 的轴。(694) 要求 $B\ge512$，按同一 $(D,t)$ 查并组，$g_p$ 的 (693) 替换和 (695) 限 $Q\ge r$ 的非零型。主指数还需 (703) 的下端。其余原付款保留各自假设。 PAIRDEGREES §1 取同一两族，(463) 只用 $(C,C,C)$ 两族及 $(1,1,1)$ 第一族。(2078)–(2086) 本身无零点条件。 AXISMASS §1 沿用原历史与目标。新增费用不用 GRH，只在接回 (336) 时用原假设。 (2102) 只经 (677) 用第一族 (1,1,1)，沿用同一原 (336) 的假设。 (2113)–(2121) 同一历史与目标，无额外零点条件。 (2122) 用 B≥512，Q≥r，零型的分子为 k₀^(1/4)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P-NTAIL-360 (M2)，P-GRH-85、100、124、140。 P-GRH-100、124、140，(167) 证明，P-NTAIL-360 (M2)。 (167) 证明、(679)、(773)、(2078) 推导及 (2100) 的有理有限计算。 (677) II、IV，(2079) 推导，(2087)–(2093)。 基线 P-NTAIL-360 (M2)、(474)、(2082)、(2091)、(2093)、(773) 及 (2121) 有理计算。 982f261f2 (2113) 后原预算、(2125) 所引 a6676254f (2093)，EARLY (65)–(66)。
Proof location (section numbers of this report): RADICAL.md §§1–5。 PAIRDEGREES.md §§1–5。 AXISMASS.md §§1–6。 SQUAREDEGREE.md §§1–5。 LOWPOWER.md §§1–4。 CUBICMASS.md §§1–6。
Most fragile step: 若 K 和 w 共享素因子，(697) 需在联合乘积中只计一次。主项按 (699) 先合并不同行对同一阶比的对数质量。短轴不足以代替指定轴。 (2083) 用每一左点的阶比数，(2084) 用完整有序阶对除以 Q 后的度，删除合并时两种计数分开。 (2091) 的第二式必须固定高次幂完整那条轴的阶，合并时还要对所有 b 求和。(2093) 零型没有天然低位折扣。 (2110) 只从每个有序组首次被第 5 步收费时起算，必须要求删除首边并优先保证其左点度。 (2118) 固定低位的公因数 w，在所有可用的 q 上同时取平方和，(2120) 将它和 e 的公因子保留。 (2124) 第二轴固定的是 a−b，(2127) 先消双和后才做三次 Hölder。
Numerical checks done (what, code location, result): code/radical.py 在 140202 个有序分解上核两种根基权和最大式，77830 颗惰性素数、77488 个阶对核对 (698) 和 (702) 的逐行代数，42107 次高次幂比较。首次检出 5 颗错误轴序，按缺 q 的轴修正后通过。 code/pairdegrees.py 逐个核 5055186 个低位与目标组合，305 图 6277 边按完整右点剥离，合成对照 72 项。 code/axismass.py 查 (2100) 两项欧拉积及常数，11883 真位置、5379 个低位行和项和 1657368 个非零表示投影通过。 code/squaredegree.py 核 519 颗顶因子二次的真惰性素数，120 个测试图计 7542 次补全，另有 47 个共同邻点的 21 列样本。 code/lowpower.py 核 884 个局部展开和 61940 个投影因子，两个 Euler 积的部分积各小于 2^9、2^3。 code/cubicmass.py 以有理数核 (2130) 局部乘积及常数，315 个局部行、13040 个实际位置。
What this does NOT show: q 同时整除两轴的一般零型和真实大素指标仍未控制，也没有由此证明 (12)。 (2086) 不排除真阶出现此图。 (2088) 的主指数不含边界等号，未删尽一次与二次 top。 未排除 (2103) 在真实阶上成立。
Inputs still missing for the target: (336) 的剩余算术估计及低位桥段。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 针对真实的同阶零线，检查除了低位根基外还有哪些方向信息可和分裂误差合用。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-142
Lane / sub-task / target: A / 接近平方根的零型和先行轮 / N-COND
Headline (one sentence): 在真实惰性素数的两个窗中，保留小分量、混合分裂界、混合高度及全多项式次数检验的局部替换，仍能把同一组标签的 (12) 平方价从小于 $s^{-390}$ 变至大于 $s^{100}/4$。
Claim type: CONDITIONAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): NEARHALF §§1–6，含 (737)–(745)。任意整数 $a\ge2^{20}$，$s=2^a$，在 $j=s,s^4$ 各改至多 $\sqrt X/s^{1400}$ 个位置，改后阶均超过 $\sqrt p/(\log p)^{2002}$。对 $c=10$ 和每个 $n\ge s^4+1$，允许 REPORT §3 的额外删除后，(336) 左侧仍大于 $s^{50}/2-2$。第二张表按 FULLPROJECTION (746)–(757)，窗号换成 $10s,10s^5$、截断 $n\ge10s^5+1$，每窗改动小于 $X^{.30}$，阶超过 $p^{.299}$，并保留完整改后阶上的真实投影。费用对照与剩余下界相同。 另有独立版本 ABOVEHALF (1252)–(1269)。$J_*\ge2^{2^{2000}}$ 每窗仅在真 $h=g=M$ 处动，改后两阶同为 $D>\sqrt p\,\log^2p$，共同指标一颗素数，每指标每窗至多 $V^6$ 颗。仍有混合计数、(261)、(1144)、(1219)、同一组形式乘积在所有 $y\ge2^{16}$ 的 (1188) 区间和右半平面零点重数。面板在真值下费用 $\le4V^4/\sqrt X$，改表后 $>\log V$，(1245) 无穷端发散。 另有 (1452)–(1465)，$J_*\ge2^{2^{2000}}$，每窗保留整个模 $r$ 的真投影和第一轴模 $q$ 的真值，两阶均 $>\sqrt p\log^2p$。同时保留 ABOVEHALF §1 第 2 项数值性质及 (261)，(12) 从 $\le4V^{30}/\sqrt X$ 变成 $>V^5$。 (1467)–(1479) 是独立真素数引理。按 PLACEMENT §1 的参数，至少 $X/(K V^{80})$ 颗真双满阶位置有该处 (1468) 的约数 $D$，包括 $P=1$ 的 (1470) 同时限制。 (1481)–(1499) 可另在一张表上同时保留两条真低位和一条真顶层、双阶 $>\sqrt p\log^2p$、(1482) 的全多项式次数上界、(261)、(1144)、(1188) 和全部右半平面零极点。改后两窗所有标签的均匀质量总和 $<V_0^{-105}$，真实转移下 (12) 却有 (1483)。 (1501)–(1518) 另取 j₀=8s,j₁=8s⁹。两条投影模整个 2D 为真，新阶 p^(3/8−1/a)<D<X^(3/8)，保留 (738)、(261)、(1188)、混合分裂和形式零极点。真费用 <s^−390，改后实际并集平方价 >2^s。 独立构造 SINGLETRACE (1578)–(1591) 在每个指定素因子上保留其余全部真投影，对任意合成域表示的归一化迹幂次误差 ≤2b 或 5bt。b=1 即可让 (1539) 失败，b=X^{1/4}j^{44} 令 (9) 超支，保持 (1591) 所列真计数界。 (1615)–(1622) 即使每个大素因子只改一颗、初次归一化迹全窗绝对差之和至多 L/(L−1) 且可取等，仍会同时使 (W5) 和 (1610) 超支。 ALLPOWERS (1833)–(1842) 另给一张表，对每个 m、任意非零复表示、所有好素数把逐点归一化迹差绝对值除 t^(1/H) 的上确界求和，最大值恰 L/(L−1)。同时满足 (261)、(738)、完整真投影、(1514) 的逐域限制及 (1834) 的实际并集超支。 (1881)–(1888) 另给真位置，在 $X<p\le2X$ 有至少 $X/(K V^{210})$ 颗同一对小指标的惰性素数，$\ell\asymp X^{.455}$ 的准确区间及 $F_{\le S}\le X^{.246}$ 等同时条件见 (1882)–(1883)。 (1889)–(1910) 以 $p^{.544}<\min(\widetilde h,\widetilde g)\le D\le X^{.545}$、两真阶各除同一 $\ell$，同时保留 (1891)、(261)、(1900)、(1904)–(1905) 及 EMPIRICAL §1 第 2 条的分裂界。原 (12) 真平方价 $<X_0^{-.44}$，改后均匀总量 $<V_0^{-800}$，实际并集平方价 $>\exp(V_0^{3000})$。 (2008) 在 (1890) 的 $E_1$ 上全体 $\Gamma=1$，而 (1991) 后三项在所有 $s,z\ge0$ 的下确界仍超过 $\exp(V_0^{4900})$。 同一 E1 破坏 (2013) 三行，见 (2019)。 原 E₁ 的 (2020) 平方仍大于 X^1.522。 (2034) 的改表每行差至多 $2V X^{-.409}$，$P^{2/5}$ 权平方差合计至多 $V^{-717}$，而 $P$ 权正偏差平方和超过 $X^{.544}$。 (2046) 下，(2047) 有至少 X/(φ(K) V L²) 颗真素数，可同时取至多 V^3000 个 top 彼此不整除对方的商，各自任选至多 R 颗，所有大素因子互异。 (2051)–(2068) 两张同阶局部表，原两族 Euler 系数逐个相同，固定商上任意漏读一位的斜率投影相同，删任一指定位的整轮后，连实际历史都可由单坐标置换对应。但完整 (12) 的一正表平方价 $>U^8$，一负表及真表在该面板均 $<U^{-1000}$，保留 (2053)、(261)、(2065) 和 §6.2 的真分裂误差。 (2069)–(2074) 两表在奇模数原两族可共用有限支撑点列，$(uv,\Delta)=1$ 保留全部真点，越过 (2037) 的平方上界。另在不保留小域真点列的版本，可分别检验所有大奇模数的混合层、含 (869)。 (2008) 的 E₁ 同时给出 (2144)，不排除同阶聚集时不能推 (2135)、(2138) 的 s=1 条件。 (2008) 的同一形式表破坏 (2148)，见 (2159)。 (2164) 排除只从 (2008) 保留的数值条件推出 (2163)。 (2200) 同一 E1 的 A+Z>exp(V0^4900)，保留 (1891) 也不排除 (2193) 的形式违例。 (2217) 的截顶及符号不能单靠 EMPIRICAL 的信息闭合 (2209)。 (2221) 在真素数上同时有 $qF_{\le X^{.028}}\le X^{.4448}$ 和 $X^{.445}<\ell\le1.000001X^{.445}$，留 $X/(KV^{210})$ 个位置。 (2229)–(2231) 的同一局部表，双阶 $>p^{.554}$、保留 $s\le X^{.028}$ 的所有真实分量和 (1891)、(261)，各归一化迹按幂次除以 t 后的逐点上确界之和 $<X^{.4995}$，而原 (12) 的平方价 $>\exp(V_0^{3000})$。 (2325)–(2331) 同 (2229) 的两窗。任意 2 部、奇分母，避开 Δ 的分母保留所有真点，其余域支撑至 n²(log n)²/(log log n)^12，(355) 与 (356)、共同整数层及指定重数整除仍许 (2327) 违反 (2322)。 (2547) 两个改动窗内 (2540) 的余项超过 exp(V₀^3000/3)，同时保留 (2231) 的逐表示界。 同一改表下，存在 (2575) 的一份检验使 (2588) 违背 (2580)。 在 (2229) 的局部表上，(2606) 同时对全部选轮参数成立。 SHIFTTOLERANCE §5 原真实远区间输入每窗两份权，在 (2626) 下逐位选择并截断可给出 (2229) 全部改后阶。 CONE (2665) 在同一张改表上令 K 取见证分配后的实际 Gram，允许最小三角合并且给到 (1996) 全额，四种分配的价格仍大于 exp(V0^3000/3)。 RIGIDITY (2730)–(2732) 又给出稀疏改表的限制。动一个一次分裂位，若同一单轴域的 (2729) 在 [−Bn,Bn] 全成立且具有对称整数重数，则在显式 n 下限以上，每组 [n,Bn] 的远端 (2730) 成立，并有一段 [k−1,k+2) 两种符号均至少 (2732) 颗。故不能用全局 (2231) 延伸该反例。 (2782)–(2785) 将 (2229) 所在两窗的支撑至少延至 log(4X_i)，每处 (2782) 改动数 <X_i^.559，所有 (2231) 仍成立，而且 (2783) 同一面板超支。固定奇根分母时保证 (2795) 的圆分模数包含和整除，未受影响的域保留所有真零点。 (2828)–(2829) 将 (2783)–(2785) 与规范圆分模数、两奇根分母共同反演后的非负整数层及 φ([a,b]) 重数整除同时实现，且高度 32 仍可超支。 (2841)–(2844) 的两处相容性和有限支撑迫使每轴在给定素数幂上的整列只差一个单位，排除 (2828) 那张表。 (2842) 接入 (2877) 后也适用于 ℓ=a 的分歧幂，单位倍结论不变。 STABLEPAIR (2883)–(2888) 在每个素数幂上给出两位置检验的带权恢复，错误行需失败率 >.1616；(2828) 每个指定大素模数整窗失败率 <X^−.4429。 CYCLICGAP (2906) 保留受影响大素数的对角行循环子域重数与有限支撑公式，仍违反 (2898)，每行可另免 X^.109 颗。 ALLFIXED (2916)–(2919) 对每个 ℓ∈Δ_i 的 L 同时保留其所有子域、逐线符号与相同支撑，(2906) 仍成立。全部改值位置上限放宽至 X^.614，改阶位置仍 <X^.559。 THREECHAIN (3064)–(3071) 在一列 D=3^a 上实现任小的 (3067) 与 ω(C) 偏差限制；实际新表平方≥4/75，旧底数同面板<.008。该构造不通过 (275) 和 (2842)。 CLOSESWAP (3141)–(3146) 在所有 (3065) 的改动上增加逐颗补偿，仍有 (3066)，同时保留同塔所有 (3142)、(3111) 与 (3131) 的误差上界。 对 (3298) 的全体中心化约束，满足 (3301) 的任意非零方向指定可同时补全，保持真实位置、O、D、C。单行 (3305)，整表 (3306)。 (3410) 的人工几何过程产生能量 <.04 且未筛未截断平方和 >.07029，故仅此扩大表和能量约束不足。 即使在 (3404) 中保留 Φ、R=15015 和能量 ≤.04，取 J=40、H=20、10 列，仅 b=1、v≤2^235，仍存在策略使扩大表奖励 ≥.010589738948466307>(.101473512206)^2。 SIFTEXT (4204) 三个分开的形式候选表下界，各超过 (4200)。大模数检验 (4226) 不能排除第二个表。直接上界 (3971) 须满足单端必要量 (4235)。 在指定 GRH 下，(4065)、(4084) 若只漏一型和一个固定底数及模数赋值的 (4710) 这列幂，左边即为正无穷。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 只在真实底数下使用。两张局部表分别按 NEARHALF §§2、4.2 或 FULLPROJECTION §§2–4，原 schedule C，空旧面板，所有改动标签为整个新面板，目标均为零。 ABOVEHALF 仅用同一逐字 GRH，未假设改表是数域。 LOWTRUE 也仅用上述真域 GRH，改动面板条件同 (1452)–(1453)。 (1467) 取 $j\ge2^{2^{2000}},X=2^j,V=\log X$，$P$ 平方自由、各素因子 $>V^{1000}$、$\log P\le V^{.01}$，$V^{50}\le Z_0\le\exp(V^{.01})$。 (1480) 取 $j_0\ge 2^{2^{2000}}$ 整数，$j_1=j_0^{1000000}$；原 schedule C、空旧集、parity 10、两窗全部改动处取零目标。 (1501) 取 a≥2^20，原假设不变，真域的分母逐项在 PAIRPROJECTION §§2–4 指明。 此独立构造用同一 GRH，s≥64 偶，j=2^s，X=2^j，1≤b≤X^{1/4}j^{44} 为整数，局部位置如 (1578)–(1579)，只声称 §4.3 指定的误差限制。 UNITTRACE 取 j=1000·2^s，整数 s≥s0≥64，L 为最小被抹去的素因子，原两族清单见 §1。 对 (1833) 另取整数 a≥2^20，s=2^a，任取整数 1≤H≤s³，使用同一两族的上述零点条件，无其它假设。 (1881) 用同一 GRH，取整数 $j\ge2^{2^{2000}}$，$P,Z_0$ 如 (1467) 且 $P$ 的所有素因子不超过 $Z_0$。 (1889) 用同一 GRH、$j_0,j_1$ 及面板条件同 (1480)，另设 $k=\lceil V_0^{5000}\rceil$。 (2008) 只代 (1889) 两窗的第 1 窗改表 $E_1$。 (2034) 用 (1889) 第 1 窗与 (2027) 的 GRH。 FULLFACTOR §1，$L=\log\log X\ge2^{2^{3000}}$，只用 (492) 的两族 $(m,i,i)$ 和 (121) 的第一族 $(1,1,1)$。 (2051) 取 $s\ge2^{2^{4096}}$，空旧、两窗同一新集、parity 10、固定零目标。真域列于 FULLFACTOR 和 PARITYPAIR §§1、6，改表不假定 GRH。 (2069)–(2074) 在未改域用各自 $(m,u_0,v_0)$ 的两族。 仅用 (1889)–(1892) 那张形式表，GRH 仅施于真域。 同一张 E1 表，parity 10，GRH 仅在真域。 (2220)–(2221) 取 ORDERBINS (1881) 的 $j\ge 2^{2^{2000}}$ 及 $K,P,Z_0$。 JOINTTRACE §1 的两窗及其 (2220)，GRH 只在改前真域。 同一逐字 GRH，仅在 (2229)–(2231) 供给与真表检验及第一族 (1,1,1) 的 (1995)。取该定理的 E，parity 10、空旧集、全零目标。 固定奇素数正次幂 $t$ 和 $a=9$ 或 $25$，取 $\zeta_t=\exp(2\pi i/t)$ 和正实根。数域 $E=\mathbb Q(\zeta_t,a^{1/t})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 RIGIDITY §§1–5 每次只用这个域，另假设该篇 (2727)–(2729) 所列系数范围、同次数及判别式、支撑内等式和对称非负整数重数。 THINBAND 继承 JOINTBINS §1、JOINTTRACE §§1–3、5–7 的真域清单，另用第一族 (ℓ,ℓ,1)、(ℓ,1,ℓ) 对每个 ℓ∈Δ_i 及第一族所有规范 n、奇 u,v|n 的 (n,u,v)，含两分母去指定素因子及固定分母、圆分模数整除 n 的各域。j₀≥2^(2^2000)，j₁=j₀^1000000。 (2828) 的 GRH 用域同 (2783)–(2785)，(2829) 中未动层直接用第一族的真 GRH。 该项取 $m=\ell^e$，奇素数 $\ell\ne a,\ a=3,5,\ e\ge1$，上述 GRH 的 $(m,1,1)$ 两族及第一族中底数 $a^2$ 上根分母为 $\ell$、另一轴为 1，表含 (2841) 全部位置且满足 PAIRRAY §4 第 1 项及 (2842)。 (2877) 接口用两族 (a^k,1,1) 和第一族 (3^k,3,1) 或 (5^k,1,5)，k≥1，正实根，开带的零点实部均为 1/2。 (2881)–(2884) 用两族 (m,1,1) 及两族对应单轴分母 ℓ 的域与 (2882)。(2885) 继承 (2828)。 (2906) 继承 (2828)，另用两族 (ℓ,1,1)、(ℓ,ℓ,ℓ) 推出子域 GRH。 ALLFIXED §2 在 JOINTBAND §1 之外只用两族 (ℓ,1,1)、(ℓ,ℓ,ℓ)。 THREECHAIN §§1–2、4、5 逐项列出的原 GRH，两族 (m,u,u) 的混合根归约、第一族 (1,1,1) 和两族 (R,1,1),(R,R,1)，只用于真表。参数完全按 (3064)。 (3141)–(3146) 用 (3064)–(3070) 的条件和其真域假设，加两族 $(m_a,t,t),\ t\mid m_a$，$m_a$ 见 (3140)，比较预测时只用第二族 $(m,t,t)$，$1<t\mid m\mid m_A$。(3142) 的 $G$ 支撑在 $[\lambda/2,3\lambda/2]$，模不超过 1，Lipschitz 常数至多 $X^{1/16}$。 (3301)–(3306) 为形式表构造，无需 GRH。 PAIRFLOW (3404) 最右端的扩大表 J=40,H=24。不是实际策略存在性。 策略、动作及扩大表如 PAIRFLOW §1、PAIRCAP §§1–3，(3415) 取 u=8 行。 (4201)–(4203) 允许合数、相同的抽象生成元，只有 $H_{29}^{\ne,\circ}$ 另谈大模数计数。 LOCALFACTOR §5 用 (4060)–(4061) 两族的原 GRH。固定 ℓ=2,w₀=0 或素数 ℓ>5 且 ℓ≡3 (mod 4), w₀ 任意非负整数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §§2–6、10 和 P-NTAIL-55、98–99。P-GRH-08、30、75–76、81、96、100、111、124、126、141。 另用 P-GRH-03、75、123、126 和基线 P98–99 的 Euler 因子公式。 另用 P-GRH-75、123、126 和 (1209) 的 (121) 推导。 另用 P-GRH-05、75、123 和基线 P55 (D1)–(D2)。 SINGLETRACE 用基线 P98、P209、TARGET §2、(121)、(253)、(492)、(1144)、(1219) 及 NEARHALF §4.1。 P-GRH-30、75，(515)、(1582) 和基线 P98、P135。 本卡 (1501)–(1518)，UNITTRACE §4，SINGLETRACE §3，P-GRH-75、76，基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P55 (D2)。 P-GRH-123 的 (1098)–(1102)、(515)、(492)、(1144) 及基线 GROWTH §2。 上述 (1882)，(1260)、(1478)、ABOVEHALF §5 及基线 P55。 同卡 (1881)–(1892)，P-GRH-126 (1988)–(1996)。 (2019) 同一改表与 (2021) 常数向量下界。 (1889)–(1905)、(2027) P-GRH-126。 (43)、(121)、(492)、(515)、(1619)。 (2046)–(2050)、(261)、(253)、(492)、ABOVEHALF §5.1、基线 P55、P98、D-CRIT §§2–4、10。 (355)–(362)、(869)、(2035)–(2044)、PARITYEDGE §2.1。 (2008)、(2190)–(2196)。 P-GRH-75、123 的 (255)、(492)、(1098)，(1144)、(121)、(1886)、(1888)，详见 JOINTBINS §1。 (2221)、(255)、(1478)、(1260)、(1583)、(1906)–(1909)、基线 P55、P98。 (2229)–(2230)、P-GRH-103–104 (349)–(362)、(869)、(554)、(66)、P-GRH-60 (2312)–(2323)、(2296)。 JOINTTRACE (2229)–(2231)、(514)、(2531)、(2538)–(2544)。 P-GRH-60 (2625)–(2639)。 P-GRH-47 (2653)，P-GRH-126 (1997)、(2537)，同卡 (2230)、(2547)。 RIGIDITY 另用 P-GRH-104 真表 (355) 的推导、P-GRH-03 HATSEAL §3 的初等素数和及 POWERCLASS §1。 (2229)–(2235)、(2325)–(2329)、P-GRH-03 (2779)–(2781)、P-GRH-103 (2775)。 P-GRH-103 (2820) 095bf1462、(2774)–(2776)、(2328)。 P-GRH-103 (2839)、51 (201)、03 (2779)。 P-GRH-103 (2877)、(201)、(2313)、(2843)。 P-GRH-51、75、103 与本卡 (2789)、(2828)、(2842)。 (2781)、(2828)、(2891)、(2898)。 P-GRH-103 (2912)–(2915)、(2774)–(2775)，P-GRH-75 (253)。 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 P-NTAIL-55 (D2)、98 (Z2)，P-GRH-51、75、110 (3054)，SINGLETRACE (1583)、STABLEPAIR (2883)。 P-GRH-75 (492)、03 (3124)、110 (3111)、(3131)。 P-GRH-84 的 PAIRCAP §4、§6。 BRIDGESIFT (3970)–(3971)、RADIAL (3178)–(3183)、MARKEDCAP (3390)，P-GRH-84 的 (4204)。比较检验的右端，不假设 GRH。 此处只依 P-GRH-103 的 (4704) 与 P-GRH-60 在 TILTED 的 (4068)、(4071)、(4077)。
Proof location (section numbers of this report): NEARHALF.md §§1–6、FULLPROJECTION.md §§1–6，各自计算 §7。 ABOVEHALF.md §§1–5。 LOWTRUE.md §§1–5。 PLACEMENT.md §§1–4。 TWOANCHORS.md §§1–6。 PAIRPROJECTION.md §§1–5。 SINGLETRACE §§1–6。 UNITTRACE.md §§1–5。 ALLPOWERS.md §§1–5。 ORDERBINS.md §§1–4。 EMPIRICAL.md §§1–7。 ORDTRIM.md §6。 CROSSCOUNTS.md §3。 CROSSCOUNTS §5.2。 POWERCLEAN.md §6。 FULLFACTOR.md §§1–4。 PARITYPAIR.md §§1–7。 FIXEDSPECTRUM.md §§1–4。 ORDERFOURTH.md §4。 TWINCAP §4。 INVERSE §2。 CELLBUDGET.md §4。 UNIONCAP §3.1。 JOINTBINS §§1–5。 JOINTTRACE §§1–8。 EVENSPECTRUM.md §§1–6。 DUALORDER.md §4。 ONEPRICE §5。 RAYPRICE §5。 SHIFTTOLERANCE §§1–5。 CONE.md §5。 RIGIDITY.md §§1–5。 THINBAND.md §§1–8。 JOINTBAND §§1–6。 PAIRRAY §4。 RAMIFIEDPAIR §4。 STABLEPAIR.md §§1–5。 CYCLICGAP.md §§1–5。 ALLFIXED §§2.1–2.4，先随机化每个 ℓ 分量的非零比值，再把共同层按直线逐条取整。 THREECHAIN §§1–6。 CLOSESWAP.md §§1–5。 RADIALBLIND.md §§2–3。 PAIRFLOW §5。 PAIRCAP §§1–6 (3411)–(3420)。 SIFTEXT §§1–7。 LOCALFACTOR §5 (4710)–(4712)。
Most fragile step: 取两个窗分别提供低位分支和后组；后组完整遍历未被先行轮删去的每项斜率组合。只用未改的域筛选真实位置，第一张放弃模整个 D 的真分量。第二张用容量匹配控制辅助斜率，(755) 在共用低位下用凸性。两张都不保留原函数方程。 (1263) 先对每一张表只取同轮唯一命中的低位，独立性只用于不同阶的激活。 (1463) 和 (1464) 所选真分母不同，后一情形才可计顶层命中概率。 (1491) 的子约数需除去与 e′ 的公因数，(1493) 的二阶矩必须带公共低位的补偿权。 (1507) 在选择任一 q 前删短关系，(1517) 给定 G 后先行斜率均匀才允许后窗缺行。 每块所有会贡献的素因子都整除最小者所对应的 p^t−1；平均前须能单独改变圆分乘数。 (1840) 只从早向晚排除，(1842) 要使用块内最后一个允许位置，另排除其 t=1。 (1898) 按真代表求和后不能再乘可行 F 个数。(1900) 是有号和，每个低位组最多截断一份。 (2062) 在两坐标同被 top 整除时要先消去共同幂再作交换；(2061) 在没有删除任一前组的同一历史中计。 (2072) 替换的是去除 Δ 主分量后的完整子群。支撑限制只对实际使用的每一个模数单独核。 局部表的 W_p 单独按窗计费，不将真实域分裂密度用在新表。 (2738) 转移的是多项式余项的上界，须在两种均值下分别给出 telescoping 的乘积二范数。 (2791) 的极点为 η−1 份，(2794) 先在当前支撑用旧层误差再反演，含原子测度按 (2774) 取整。 (2831) 跨窗口补偿和 (2833) 仅对真远处一次项先消去分母。 (2886) 保留辅助素数上的新增修正，不能一律忽略。 (3301) 需检查每个 ℓ 的并集。每次只保持未冻列权和大于 2t 的行。 (4212) 三类项同用 c_*，(4221) 把凸截断后的损失扣回。
Numerical checks done (what, code location, result): code/nearhalf.py 用 2438 个真实素数核对缩小构造、两种符号、起始投影、零型与邻点和原核转移。两先行轮 δ=1/4，含原点的后组低位支撑质量 45539/2462229，总平方价在 (.16728899,.16728900)。第二张 code/fullprojection.sh、.py 在 3993 颗候选上匹配 1331 条方向，枚举共用的 49 个状态并核覆盖和原点，总价在 (.002285863918108,.002285863918109)。 ABOVEHALF §6 的 abovehalf.py 在 5 窗筛得 39、119、451、1438、5005 颗，另核 30 处真分量、416 组同轮并集、8400 个 Euler 参数。 code/lowtrue.py 核 (1457) ≤.4033585408、20 处非单位低位、7360 个混合阶、160 组真实并集。 code/placement.py 核两组真位置合计 343 颗、2780 个间距比较。 code/twoanchors.py 核 19469 个区间、184 个格切片、18225 个联合 Haar 状态及 1458 个后组并集。 code/pairprojection.py 核 11588 颗、2897 个辅助图、1008 个先行和 517033 个后组模式。 code/singletrace.py 的 462 颗、333040 个归一化迹样本均通过。 unittrace.py 在五窗 565 个位置、45200 个局部量和 49185 个组合上过，峰值 359/358。 ALLPOWERS §6，P-GRH-84。 ORDERBINS §5 的 25 个单根筛、2221 个字符、41190 项混合判断及两项常数均通过。 EMPIRICAL §8 以 36 真位置、41472 个截断和 1372 个历史并集核对。 code/trimbarrier.py 核对 36 颗的阶及 504 个分支。 code/powershift.py 核 504 对分母及有理指数。 code/fullfactor.py 六个缩小样本中同时满阶及低同余的按行共 5243 个，抽出 156 个商。 code/paritypair.py 在 4003 颗素数上核了两张表，完整平方价一张约 .0305212，一张约 .0885349，1536 个省略前组的子面板等价。 code/fixedspectrum.py 核 53844 次局部检验，3864 个群。 code/jointbins.py 的 (2228) ≤.958425199604812936，502539 次节点与 990 个字符项。 code/jointtrace.py 的 24 个实际位置、13176 次幂检验、两例原历史。 code/evenspectrum.py 核 1326 个模数差、18132 个 Ramanujan 界、4365 个校正频率及 4968 个分裂位置。 原 JOINTTRACE §8 的局部表以及 ONEPRICE §6 的共同约束样本。 小模数分配核验见 RAYPRICE §6.2，不把缩小算例视为 (2606) 的存在证明。 同 (2639) 的 shifttolerance.py，未实算巨大矩阵。 code/jointtrace.py 与 code/dualorder.py 12 重放一致，包括 13176 次幂及小型二次规划比较。 code/rigidity.py 核六重卷积、频率、6561 个 Gram 例及相位和尺度，见 RIGIDITY §6。 code/thinband.py 核 6178 个域参数、115434 个小层、12248 颗真素数、35005 个一次项和 72585 个高次项。 jointband.py 核 1955 个三元组、851 个非零差及 6400 个根分母和。 pairray.py 核 (2843) 有理常数及非单位乘子。 code/stablepair.py 的 24309 四元组、123552 对和 1205 个 gcd 错行。 cyclicgap.py 3126 个直接和 650976 个按坐标的 (2908)。 fixedrows.py 核 410 个实际惰性位置、62248 个斜率。 code/threechain.py 两次核 79 个真实位置，42579 个唯一根及模 729 的 531441 个坐标对。 closeswap.py 核 144 对、17136 个方向读数，两次一致。 pairmove.py 按 2^−128 逐流上整，见 §5 表。 独立整数 747、764 组均过线。 code/siftext* 及三份收据完全重放。 code/localfactor.py 的 3405 个大幂。
What this does NOT show: 没有真底数反例，未证明 GRH 在逻辑上不蕴涵 (12) 或 (336)，未保留与每个原 Euler 因子相同的数域。 (1254) 不同时主张 (275)，(1267) 没有保留真留数和原函数方程。 (1481) 不保证 C 为素数，也允许改变顶层的第二个指数。 (1502) 没有达到 (1481) 的双阶高度。 局部底数随 p 变化，不推翻真整数的 (1539)、T 或 (12)。 (1615) 这张表违背 (261)，也未得其真实并集费用越界。 未保留函数方程，未断言改后阶在 (1502) 的高幂次区间。 (1890) 没有保留模整个 r 的真低位。 (2034) 的改动只在合并后实数表上。 (2062) 不含任意单标签子集；(2064) 在两改表间相等，非逐项等于真表。 (2072) 点列并非改表 Euler 乘积的零点。 (2327) 的点不能充当同时满足完整函数方程的改后乘积的实际零点。 最优局部交集仍不足以排除改表，未证明固定底数失败。 (2795) 只保证固定分母时的圆分相容性；点列不是有限改动的 Euler 乘积的零点。 对任意合数模数未加其所有子域的点列。 (3142) 没有证明原谱可非负实现，也不涉及任意大模数。 (3301) 不保留未中心化检验及不同 ℓ 的高阶混合要求。 不能从扩大表的下界推断真素数桥段超支。 无真素数表超支或 GRH 逻辑独立结论。 没有否定带校正的检验或真素数预算。
Inputs still missing for the target: 真实底数下排除同方向簇的总量或直接估计 (336)。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 利用真实底数在 C 部分的必须消失条件，检查哪些加权联合整除关系能够排除 (756) 中的聚集。
=== END CARD ===
