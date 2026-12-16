# (N) 无穷尾部的 RESULT CARD

全部为本地研究记录，未经外审。基线为 `8f548b4f0b8222cc48808a6609aefc6d57b082e7`。重放目录为本文件所在目录。

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-01
Lane / sub-task / target: A / 同时插值的非零性输入 / D-ARITH
Headline (one sentence): 用整数子式给出自足的两对数分离界，使跨层插值有有效起点。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 整数 B>=2，1<=a,b<=B 时 |a log 3-b log 5|>=exp(-2^22 log^2(2B))，自然对数。
Hypotheses / conditions (verbatim): B,a,b 为整数，B>=2，1<=a,b<=B。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 无项目依赖，不调用外部对数线性型定理，整数子式证明见下。
Proof location (section numbers of this report): TOWER.md §1。
Most fragile step: 保证整数子式非零时须同时处理纯 X 因子及 Y 因子。Taylor 展开只在解析列之间排重。
Numerical checks done (what, code location, result): python3 -I -B code/log_gap.py。B=65536 的最小差 >1.11e-5，另测三对、六个尺度和 15 个小矩阵，PASS。
What this does NOT show: 没有得到单层 gcd 的大小或 (9) 费用。
Inputs still missing for the target: 跨层整除和总量控制，尤其是两轴任意奇阶的同轮 pair。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 让多层 Q 的幂同时整除一个受控非零整数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-02
Lane / sub-task / target: A / 原生 gcd 跨层求和 / D-ARITH
Headline (one sentence): 整个 round 3 的一阶质量有效可求和，无需切去任何光滑性或关系深度子族。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): TOWER.md 引理 2 的矩形整除平方和界。对整数 K>=2^34，sum_{k>=K} log_3(Q_k)/(k 3^k)<=1080 K^(-1/4)，只计 Q_k 中惰性素因子幂时常数 768。二者各控制相应的 sum omega(Q_k)/3^k。全 round 3 的 (9) 费用为一阶质量平方的 4/3。
Hypotheses / conditions (verbatim): 引理 2 中 x=9 或 -3，L,Z 正整数，B=256Z，L>=2^17，L exp(-2^22 log^2(2B))>386 B。有限正整数族 (r_i,s_i,D_i) 满足 D_i|gcd(x^{L r_i}-1,25^{L s_i}-1)，D_i 两两互素，sum r_i s_i<=Z^2。定理 3 中 K 为整数且 K>=2^34，G_k=gcd(9^{3^k}-1,25^{3^k}-1)，Q_k=G_k/G_{k-1}，k>=1。费用按 TARGET.md §2。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-01。基线 8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 W4-R01-S1 §§2–6 的定义。R02/S2 的精确分桶及 R06/S1 §§3–5 是方法来源，所需步骤在此独立给出。
Proof location (section numbers of this report): TOWER.md §§2–3。
Most fragile step: 按商指数作重数条件，在同一评价点证明非零，且 -3 只替换已满足符号条件的因子。前层素因子的赋值稳定使跨层相乘合法。
Numerical checks done (what, code location, result): python3 -I -B code/block.py。9 组有理核、Hasse 条件和原生整除，11 组尺度、5 个 K 的舍入、行数和几何常数，PASS。另验 109 的错误符号。
What this does NOT show: 768 K^(-1/4) 不能从当前可算前缀起给出所需 0.044，且未处理一般混合阶。
Inputs still missing for the target: 有效且足够小的中间层总量和跨小素因子相交的同轮 pair 总量。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查任意两轴阶的相关费用能否转成可单独核验的算术平方和，评估新插值能提供的范围。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-03
Lane / sub-task / target: A / 改揭示顺序的实际素数障碍 / D-CRIT 尾部
Headline (one sentence): 若在第一轴第二个三进数字之前已揭示几乎全部大素数的第一位，真实素数上的 Haar 二阶和判据必有无界费用。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): DEPTH.md (2) 的 V_y、c=(1,0)、全部零目标，费用至少为 (log(y)/72-52)^2/(122880+s_*)，对 log(y)>72*52 有效。对任意固定 b>=0，s_*<=b 的全部次序取 y=exp(72(53+sqrt(122880+b))) 即费用 >1。
Hypotheses / conditions (verbatim): 环面数字按轮揭示，同轴同素数低位不晚于高位，次序可以依赖面板与 targets 但不依赖低位状态。p 按最后所读轮分配。s_* 是 q>=4097 在两轴的第一位中处于第一轴第二个三进数字所在轮或更晚的不同轮数。0<delta_j<=1/2，判据逐轮支付至少 DEPTH.md (1) 的 Haar 下界。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 W4-R01-S1 §§2–5 定义和 fibrekit。密度、行列式与上筛步骤均自证。
Proof location (section numbers of this report): DEPTH.md §§1–4，核对见 §5。
Most fragile step: 估计 3 为立方的例外时，须同时计同一 d 的多组模 p 求值，不能只计一个范数。筛去大平方后才得到有界末位集合。
Numerical checks done (what, code location, result): python3 -I -B code/depth.py。25 组筛权、33 个满秩矩阵和 (10^7,3*10^7] 中全部 66076 个入选素数的周期、零解、末位标签，PASS。
What this does NOT show: 递增完整 primary 顺序或按 q^j 大小混排没有被否定。未证明覆盖，不排除真并集、正部或直接适应测度的细化。
Inputs still missing for the target: 原顺序或不受此障碍的改进顺序仍需尾部上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对原顺序找单个可核验的算术矩条件，保留同轮不同支撑和同一支撑两种费用。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-04
Lane / sub-task / target: A / 旧集余量重放 / D-CRIT 尾部
Headline (one sentence): 从空目录重算旧集证书并另行合计，都保留了 0.043 和 0.044 两个门槛。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): 逐项小块和 (15) 的四类最大 K_O(0.78) 上界为 0.803312181713178，目标轨道小块和二阶式为 0.7981364602947585。另行合计二阶式分别给 0.8033121818911396 和 0.7981364604729898。
Hypotheses / conditions (verbatim): O 为 p<=10^7 的全部惰性素数，p<=30000 用各类真实最大权重，其余用 1/H_p。同一 schedule C，lambda=39/50，适用任意先前新旧固定 targets。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 8f548b4f0b8222cc48808a6609aefc6d57b082e7，W4-R01-S1 §§2–6、9.1、9.4、10 及 code/replay.zip，fibrekit。§§9–10 的输入超出 G1 双票共同范围。
Proof location (section numbers of this report): RESERVE.md §§1–3。
Most fragile step: 从带本轮归一化的 coupled_ceiling 转回 s_j，保留低位支撑并集。两种合计仍共用小素数证书源代码。
Numerical checks done (what, code location, result): python3 -I -B code/old_replay.py .work/old，python3 -I -B code/audit_reserve.py .work/old。重建 332397 个周期、6528 个权重及两套 2272 个 class-round。11 个 JSON 除耗时逐字段相等，另行合计 140 轮均通过。
What this does NOT show: 不是第二份从头实现的轨道算法，不改变原审票，没有重放 0.626804 或证明 T。
Inputs still missing for the target: 仅新集的 (9) 显式无穷预算。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 保持 0.044，把尾部化为关于精确共同阶计数的算术命题。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-05
Lane / sub-task / target: A / 全阶原生计数的充要式与正项式 / D-ARITH
Headline (one sentence): T 等价于原生双阶 gcd 计数的有限阶梯平方和界，也可由只有两个整除参数的正项平方和界推出。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): ENERGY.md (E1)–(E3) 中 S_= 等价于 T，S_+ 蕴含 T。可用 (E8) 切掉已验证前缀。T 必须满足 (E5)–(E7)。
Hypotheses / conditions (verbatim): P=10^7，c(h,g) 为 (E1) 中按不同惰性素因子计的 Möbius 差分。h,g 奇正整数，[h,g]>1。按 TARGET.md §2 的 schedule C 及 1/H_p 费用。M 为任意正整数。无额外分布假设。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 W4-R01-S1 §§2、4–6、10 定义。无外部定理输入。
Proof location (section numbers of this report): ENERGY.md §§1–4。
Most fragile step: 展开 (E2) 后先在有限截断内对 a,b 相消，再处理 f 和支撑并集的 inflation。由无限上确界到严格有限界须增添一个新素数。
Numerical checks done (what, code location, result): code/energy.py test .work/exterior 的 5 个小窗，含 3 个有理阶梯对照。code/tensor.py 验 112 个正系数、两面板与一组混合及重复格子的根式平方和与展开式。均 PASS。
What this does NOT show: 两个算术不等式的真值都未确立。等价归约本身未证明 (N)。
Inputs still missing for the target: 有效证明 (E2) 或 (E3) 的总量足够小，尤其高重复的混合共同阶。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 给原生计数和算术矩作无素数上限的有限共同阶前缀，并另从全素数窗验证 (E8) 的显式剩余门槛。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-06
Lane / sub-task / target: A / 双截断前缀 / D-ARITH
Headline (one sentence): 精确原生枚举覆盖全部 D<=100001，并向外包络了 (10^7,160000000] 的直接费用和两轴平方和。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): 素数窗 4155336 项，(9) 在 [0.001910187542832,0.001910190696513]，(E3)<=0.003712660824126。所有 p>10^7、D<=100001 的惰性素数共 37 个，其中 3 个在此窗外，窗外三项 (E3)<=0.000000067921869744。另一个 Schur 上界在首窗已严格超过 0.1811383。
Hypotheses / conditions (verbatim): D=lcm(ord_p 9,ord_p 25)。按 schedule C，1/H 及完整 (9) 收取每个给定子面板的内项。首窗为 10^7<p<=2*10^7 的惰性素数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-05，8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 fibrekit 和 W4-R01-S1 (9)。GMP、GCC、Python 3.12。
Proof location (section numbers of this report): PREFIX.md §§1–3、5–6。
Most fragile step: 去尽早层素因子而非只除一次。两轴平方和使用 I(uv) 的折扣，和原 (9) 不同。四次根用整数向上开方。
Numerical checks done (what, code location, result): PREFIX.md §5 给出完整命令。2427434774 个有序异素数对。GMP 全奇数 D 至 100001，96 个余积、97 个素因子，逐个试除及复验阶与重数。3 个额外素数按 (E2) 和直接有理数对照。
What this does NOT show: 未对无穷部分作数值外推。Schur 超支只限于给出的特定表达式。
Inputs still missing for the target: 剩余 p>160000000 且 D>100001 的算术量。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用正系数的范数合计三个部分，明确单一剩余假设。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-07
Lane / sub-task / target: A / 正项剩余命题 / D-ARITH
Headline (one sentence): 单一原生算术平方和 S_160 足以使 T 的总费用小于 0.043923194227。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): 在 S_160 下，每个有限惰性素数集 V、所有 p>10^7，均有 B_V<0.043923194227<0.044。
Hypotheses / conditions (verbatim): 在 ENERGY.md (E1) 中只计 p>160000000 的不同惰性素因子，把 [h,g]<=100001 的 c(h,g) 全部置零。用这个计数计算 ENERGY.md (E3) 的非负平方和，其上确界不超过 233/10000。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-05、P-NTAIL-06。后续应用另需 P-NTAIL-04 和 8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 W4-R01-S1 §§2–5、10。
Proof location (section numbers of this report): PREFIX.md §4。
Most fragile step: 调用 (E8) 时交叉项须用已知部分的 (E3) 范数，不能把较小的直接 (9) 费用放在根号内。
Numerical checks done (what, code location, result): python3 -I -B code/bridge.py .work/ex160.txt .work/native100.csv 100001 23300，全有理数与向上平方根复核通过。
What this does NOT show: 没有给 S_160 的证明，也不将它命名为已有的标准猜想。
Inputs still missing for the target: S_160 或其它充分的有效算术总量估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验仅含单阶计数的命题能给出多大范围，区分 GRH 的输入和所需的额外均匀性。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-08
Lane / sub-task / target: A / 加权单阶计数的充分收敛条件 / D-ARITH
Headline (one sentence): 在每轴的加权阶重数均为显式对数级的假设下，全轮费用包括跨段 pair 都有有效截断。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): 对 N>=1，共同阶 D>N 的内部费用满足 ONE_ORDER.md (U1)，含至少一个 D>N 成员的所有有序项满足 (U4)。N=3^600000000 时后者 <2*10^(-16)。
Hypotheses / conditions (verbatim): 对 i=3,5 和每个奇正整数 n，有 W_i(n)<=10 log(2n)，其中 log 为自然对数。W_i(n) 是 p>10^7、p=3 mod 4、ord_p(i^2)=n 的各素数按 (min(h_p,g_p)/H_p)^(1/4) 的加权和。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-05，8f548b4f0b8222cc48808a6609aefc6d57b082e7 中 W4-R01-S1 §7 的 F 函数，所需反演及 Euler 界在此自证。
Proof location (section numbers of this report): ONE_ORDER.md §§1–5。
Most fragile step: 先有向支付时保留 1/4 次权重使两端恰能使用同一边际。内层远端不得直接从固定一轴阶推出另一阶大小，须用 (U5)。
Numerical checks done (what, code location, result): python3 -I -B code/one_order.py，3 个真实小面板的内部和各自跨段、11 项混合压力、有理常数和 Euler 界，PASS。n<=300 的 U 有直接上界。
What this does NOT show: 未证明 U，更没有用 U 单独覆盖 10^7 到巨大截断之间的区间。没有声称 GRH 蕴含 U。
Inputs still missing for the target: 单阶计数实际分布，以及足够好的中段总量。原精确 S_= 和较紧 S_160 仍可直接使用。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验标准假设能控制的阶范围，并探索适用于 10^7 起点的更强界。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-09
Lane / sub-task / target: A / 标准假设的计数分辨率 / N-COND
Headline (one sentence): 高指数联合整除计数即使逐个只放宽一单位，仍可能漏掉足以超支的形式阶集中。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): INPUTS.md (G1) 对所有 x,u,v,S 成立且 p<=10^15 阶全部真实的形式类，容许仅 1024 项费用 16777216/358722675>0.044。这些项真实费用 <10^(-15)。
Hypotheses / conditions (verbatim): 保留所有真实惰性素数，仅指派整除 (p-1)/2 的两奇阶。p<=10^15 不改。对任意预先指定的素数筛选集 S，所有 x 和正整数 u,v，两个全指数的联合整除计数只能增加 0 或 1，且 max(u,v)<=10^8 时必须不变。更大 p 上不要求指派的阶来自 9 和 25。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-05 的代数式，8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 fibrekit。没有采用外部 GRH 推论。
Proof location (section numbers of this report): INPUTS.md §§2–4。
Most fragile step: 不同 q 改动的 12 个参数对互不相交。形式阶不是 9 和 25 的真实阶，不能用作 T 的反例。
Numerical checks done (what, code location, result): python3 -I -B code/resolution.py 筛选 1024 个真实素数，对每个用模幂和 gcd 证素性与精确阶。12288 个参数对增量均为 1。费用按整数比值核验。
What this does NOT show: 没有证明 GRH 不能推出 T，没有否定不留该误差盒的联合方法，也未给出实际反例。
Inputs still missing for the target: 在全范围上有效使用原生整除的相关信息。GRH_{9,25} 单独是否充分仍开放。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 将跨层原生估计与局部梯度或有限前缀结合，直接检验更强的充分输入。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-10
Lane / sub-task / target: A / 三幂原生 gcd 前缀 / D-ARITH
Headline (one sentence): 对 k=1 至 19 完整求出 Q_k 和 g_k，窗口外两个惰性素数中有一个只在异阶部分出现。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): 1<=k<=19 的所有非平凡 Q_k 和 g_k 见 TOWER_DATA.md §1。p>10^7、top=3、H<=3^19 的不同惰性素数恰为 86093443 和 258280327，质量 4/129140163，含自配对和两个方向的费用 64/50031545098999707。
Hypotheses / conditions (verbatim): H=max(ord_p 9,ord_p 25)，G_k=gcd(9^(3^k)-1,25^(3^k)-1)，Q_k=G_k/G_(k-1)，g_k=gcd(Phi_(3^k)(9),Phi_(3^k)(25))，1<=k<=19。仅在计费时限制 p>10^7、p=3 mod 4，schedule C 和 (9) 统一取 1/H。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-02，P-NTAIL-05，8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 fibrekit。GMP C++ 和 Python 3.12。
Proof location (section numbers of this report): TOWER_DATA.md §§1–3。
Most fragile step: 赋值复核只能查入选项，完整性靠逐层大 gcd。两阶不同时不能只取两个同层 cyclotomic 多项式。
Numerical checks done (what, code location, result): code/tower.cpp 逐层精确计算，code/tower_check.py 直接重算 12 层、对列入素数全部试除和验阶。code/signed_tower.cpp 与完整结果另有 46 个 gcd 交叉复核，均吻合。
What this does NOT show: 没有把 19 层后的密度作任何外推。未算层及其交叉项仍缺足够小的上界。
Inputs still missing for the target: 从小 k 起已足够强的模数及混合 top 全部费用。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用 (D1) 检验能独立计算到的下一层原生因子，并研究改揭示对中段估计要求的影响。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-11
Lane / sub-task / target: A / 有限对数间隔证书 / D-ARITH
Headline (one sentence): 按首位 A=287 到最后块长 33554432 的递推，全部 32 个尺度都有满足 (A2) 的互素见证。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): 对 EFFECTIVE.md §4 递推的 32 个 D，均有互素 a>b>0 满足 3^(D+6)<a<3^(D+30) 且 |a log3-b log5|<3^(-D-10)。终点 A=101521867。
Hypotheses / conditions (verbatim): 从 A=287 开始，S=2^25，反复取 D=min(floor((A-50)/2),S)，令 A=A+D，第一次 D=S 后停止。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 无外部数学定理。GMP C++ 整数，Python 3.12。
Proof location (section numbers of this report): EFFECTIVE.md §§4、6。
Most fragile step: 近似 Euclid 矩阵只用于找到候选，须检验行列式、整数高度及真实对数误差。程序打印的模小素数指纹本身不能作为证明。
Numerical checks done (what, code location, result): code/gap_cert.cpp 在 106365162 位下用三组整数级数核验 32 条 (A2)，577 s 全通过。code/gap_sum.py 分别用有理数级数、小行列式及精确根式外包检查。
What this does NOT show: 不给任意 D 的强对数间隔，也不单独控制任何未截断素数集合。
Inputs still missing for the target: 从窗口起的完整费用，特别是其余 top。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把最后一个 D 重复使用到 P-NTAIL-02 的解析界足够小为止。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-12
Lane / sub-task / target: A / 三幂阶的有效低起点 / D-ARITH
Headline (one sentence): 所有原生三幂层从 k=288 起的质量小于 0.179191，且从 785824 起小于 0.009374。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 对每个与 3 互素的正奇整数 R，EFFECTIVE.md (A1) 两式成立，分母为 R*3^k。R=1 时，k>=288 的全部 round 3 内部费用 <0.042813。再计 k<=19 且 p>10^7 的层仍 <0.043。
Hypotheses / conditions (verbatim): C_k(R) 是所有 p>3、p=3 mod 4、D_p=lcm(ord_p 9,ord_p 25) 整除 R*3^k 且 3^k 精确整除 D_p 的不同素数的积。费用只在 R=1 取 schedule C 和 (9) 的 1/H。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-01、02、10、11。8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 W4-R01-S1 (9)。
Proof location (section numbers of this report): EFFECTIVE.md §§1–3、5–6。
Most fragile step: 不同 p=1+2*3^k*m 使对数合计能用 j!，不能对逐个素数误用双倍下界。必须覆盖 32 块与 (8) 的整个桥段。一般 R 不能将分母降为 H_p。
Numerical checks done (what, code location, result): python3 -I -B code/gap_sum.py .work/gap32.txt，三段上界与起点检查通过。k>=288 时质量、费用乘 10^12 向上为 179190049096、42812098260。
What this does NOT show: 未含 20<=k<=287 的所有层，也没有把其他轮挤入剩余余量。仍未证明 T。
Inputs still missing for the target: 进一步缩小中段和跨轮总量，或用实际零线约束改善判据。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 测试按 3 进赋值选择低位分布能否使四类统一的首轮质量更低，并核对以后各轮的边际代价。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-13
Lane / sub-task / target: A / 素数前缀与无素数上限的双阶前缀 / D-ARITH
Headline (one sentence): p 窗推至 4 亿，共同阶窗推至 200001，signed gcd 的整数高度上界在全部检验格精确。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): 10^7<p<=400000000 的 10336320 个惰性素数，(9) 费用在 [0.002790826715556,0.002790843004144]，(E3) 至多 0.005529109614219。D<=200001 的 148 个惰性 p>10^7 有两个超过此素数窗，二者的 (E3) 合计至多 0.000000004914983961。三个阈值的 (H3) 各格计数与试除相同。
Hypotheses / conditions (verbatim): 在全部 p>10^7、p=3 mod 4 中按 p<=400000000 或 lcm(ord_p 9,ord_p 25)<=200001 枚举两个前缀。只计所述面板内对角和全部同轮有序异素数对。schedule C，权重 1/H。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-05、06，8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 fibrekit 和 W4-R01-S1 (9)。
Proof location (section numbers of this report): HEIGHT.md §§1、2、4 及 PREFIX.md §§2–3。
Most fragile step: 共同阶窗没有素数上界，须饱和删除旧层素因子；p 窗的 10999099854 个有序异素数对不得包含投影近似。
Numerical checks done (what, code location, result): code/exterior.cpp、native.cpp 全部枚举，energy.py、native_check.py 复验费用，native_height.py 逐格对照。小收据可用 code/receipts 复读。
What this does NOT show: 不能从前缀断言其它格子的高度计数仍等于真值。
Inputs still missing for the target: 余下 p>400000000 且 D>200001 的算术输入。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查能否只使用 signed gcd 而完全去掉大整数分解。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-14
Lane / sub-task / target: A / signed cyclotomic 高度 / D-ARITH
Headline (one sentence): 以精确阶的有符号原生 gcd、乘积大小和模 4 奇偶性给出无需大数分解的统一整数计数上界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 对所有奇正 h,g、D=[h,g]>1，(H3) 不小于两个精确阶为 h,g 的惰性素数 p>Y 的个数。
Hypotheses / conditions (verbatim): Y>=5 为整数，J_D(Y) 是 G(D)=gcd(9^D-1,25^D-1) 去尽 p<=Y 和所有早层素因子后的整数。W 取 (H1) 的四个符号，按 (H2) 计数，D 含 3 时排除正 3 号，D 含 5 时排除负 5 号。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-05、06 的原生阶分组。无外部数学定理。
Proof location (section numbers of this report): HEIGHT.md §2。
Most fragile step: 模 4 决定带重数的奇偶性，不能直接解释成不同惰性素因子数量的奇偶性。
Numerical checks done (what, code location, result): P-NTAIL-13。另在 D<=381 逐项直接查 cyclotomic gcd，含重数的人工乘积逐项核查 j_Y 上界，code/native_height.py 全通过。
What this does NOT show: 未约束一般 (H1) 的大小，也未声称 (H2) 恒能还原准确计数。
Inputs still missing for the target: 足够小的整个 (H4)。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查 (H4) 所需阈值并保留精确 T 与只求 (N) 两个接口的区别。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-15
Lane / sub-task / target: A / 无大数分解的算术余项 / D-ARITH
Headline (one sentence): (H4) 不超过 1/50 即推出 T，不超过 49/2000 则通过真实二阶矩接口足以支付 (N) 的新集费用。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): 第一假设下 B_V<0.043852716746；第二假设下所有真实新集坏比例的归一化二阶矩之和 <0.043858116597。后者与旧集 K_O(0.78)<0.798137 配合时给 (N)。
Hypotheses / conditions (verbatim): 第一假设为「取 Y=400000000，以 (H1)–(H3) 的整数计数代入 (H4)，有 H<=1/50」。第二假设为「取 Y=400000000，以 (H1)–(H3) 的整数计数代入 (H4)，有 H<=49/2000」。此处 H 指 (H4) 的花体 H。两项是分别使用的假设。推到 (N) 另使用 P-NTAIL-04 的旧集输入与原始 R01 判据。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-04、05、13、14，8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 W4-R01-S1 §§2–5、10。
Proof location (section numbers of this report): HEIGHT.md §§3–4。
Most fragile step: 直接 (9) 未证明是正定核，第二假设的三角不等式只在同一历史的实际 L² 直和上使用。
Numerical checks done (what, code location, result): python3 -I -B code/bridge.py code/receipts/ex400.txt code/receipts/native200.csv 200001 20000。两种费用均用整数平方根向外舍入。
What this does NOT show: 未证明 (H4) 小于任何给定常数，第二假设也未推出 T。尚无 GRH 下证明。
Inputs still missing for the target: S_gcd 或等效的剩余算术上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 考察能否用针对零线的自适应 head 降低对混合原生重数的要求。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-16
Lane / sub-task / target: A / 首轮的四种 3 进赋值选择 / D-ARITH
Headline (one sentence): 六个旧首轮素数可以只筛第一轴来避开，第二轴在整个指定赋值层上保持自由。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): A=2a+c1，B=2b+c2。对每个 m=1,2,3,4，存在一个由模 3^9 余数构成的第一轴集合 U_m，落在单一非零模 3 余数内，密度分别至少 0.139,0.177,0.200,0.202。任意 A 属于 U_m 与任意 v3(B)=m 的 B 同时避开 p=7,19,163,487,1459,39367。
Hypotheses / conditions (verbatim): 固定四个 parity class 之一和六个素数各自任一固定 target，B 的赋值取精确值，环境深度不足时先作均匀 lift。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-10，8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 fibrekit。
Proof location (section numbers of this report): HEAD3.md §§2、7。
Most fragile step: 需要删除存在任一允许 B 的整幅原像，不能用单个 B 或任意一块的点数代替。
Numerical checks done (what, code location, result): python3 -I -B code/head3.py，对两种相对符号、全部可能保留的模 9 二元集、所有 targets 直接计频，最小下界为 2738/19683。
What this does NOT show: 这只筛掉六个旧素数，尚未支付任何无穷尾部。
Inputs still missing for the target: 全部顶层为 3 的余项和另外的轮。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用固定 target 的零线和非零交点分别计价，再以同一预算合计。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-17
Lane / sub-task / target: A / 所有原生三幂层的 head 概率 / D-ARITH
Headline (one sentence): 任意有限的全 top 3 面板有共同避点，Haar 幸存比例大于 0.00076，条件化首轮概率的密度比小于 1314。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): HEAD3.md (P1)–(P2) 对所有允许首轮成立，不限制最大指数。混合概率密度比至多 30375/202，坏并集质量 <0.885，首轮幸存概率条件化后符合 R01 §7 接口。
Hypotheses / conditions (verbatim): 固定 c 属于 {0,1}^2，首轮取任意有限组互异惰性素数 p>3，ord_p 9 和 ord_p 25 都是 3 的幂。每个 z_p 属于 F_p，事先固定，在所有行、低位、赋值选择 m 和所有 lift 中相同。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-01、02、10、11、12、16。8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 W4-R01-S1 §7 仅用于后续接口。交点引理在文中证明。
Proof location (section numbers of this report): HEAD3.md §§1–7。
Most fragile step: 单一零目标只能命中 m=j-i 的赋值层，非零交点估计不能用于此情形。远段 g<=3^(i+4) 的整除插值要付 9 倍，并重新验位长与块长。
Numerical checks done (what, code location, result): python3 -I -B code/head3.py。枚举两个交点分支各个标签，核对 32 个额外位长不等式、有理主项和补款，未作末次十进制放宽的总和向上为 0.884442303979。
What this does NOT show: 这不是 T 的数值证明；条件化后的大边际常数也不直接使后续轮达标。一般 (N) 仍未解决。
Inputs still missing for the target: 保留该首轮选择时其余所有 top 的统一费用，包括先前旧集的重核。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 固定某个可行首轮点后，按实际剩余周期重新检验有限部分，并查明最大损失在哪几轮。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-18
Lane / sub-task / target: A / 固定首轮后的有限重核 / D-CRIT
Headline (one sentence): 在四种首轮赋值下分别按完整陪集上界和两阶段付费重算旧面板，四个费用上界均小于 0.829。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): 对 O 中除去 6 个首轮素数和 E 四个素数后的 332387 行，按 PINNED.md §5 的参数，各轮 F_q<δ_q，(R5) 的上端点依次为 0.828474928387、0.649049096939、0.678437483129、0.680782969375。
Hypotheses / conditions (verbatim): p>3 为惰性素数，p<=10^7。首轮固定在 PINNED.md §2 的任一良好状态，m=1,2,3,4，从起点固定的同一个 parity class 所对应的全部固定 targets，任意新旧历史。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-16、17。8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 fibrekit 及 W4-R01-S1 §§2–5。大 δ 的核与陪集估计在文中另证。
Proof location (section numbers of this report): PINNED.md §§2–5。
Most fragile step: 截面需分别重算陪集大小和可行比值。Z 的限制只使零 target 不可能，非零部分仍须付费。
Numerical checks done (what, code location, result): pin_panel.py 独立生成 332397 行，前四列与 P-NTAIL-04 相同。pinned.cpp 每个 m 计 26671430 个无序 pair。pinned_check.py 以 Fraction 汇总，另用 p<=1100 的直接子群枚举每种 m 复核 127 个截面与 42 个桶，全部通过。
What this does NOT show: 未计 p>10^7 的一般混合周期。
Inputs still missing for the target: 在良好首轮上对新集的实际二阶矩上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把此表与首轮删除的概率合用，避免 K_H 的大损失。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-19
Lane / sub-task / target: A / 无限首轮和全部旧集的共同避点 / D-ARITH
Headline (one sentence): 所有 top 3 素数与全部旧集的任意有限子面板有共同避点，新混合素数还可使用逐赋值的明确余额。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 对 O 并 P_3 的任一有限子集，所有四类与任意固定 targets 均不覆盖。首轮 ν(G)>0.055。任意额外有限集 V 也可加入，只要存在 ν(D_V)<=0.055 且在每个 s 属于 G 去掉 D_V 的状态有 (R5) 的新费用不超过 (0.008,0.037,0.031,0.030) 中相应的 b_m。若 V 的 q=5 覆盖比例 <=0.026，可不付该轮。
Hypotheses / conditions (verbatim): O 是全部 3<p<=10^7 且 p≡3 mod 4 的素数。P_3 为所有 p>3 且 p≡3 mod 4、ord_p9 和 ord_p25 都是 3 的幂的素数。固定 c 属于 {0,1}^2，每个 z_p 属于 F_p，在所有行、低位和 lift 上不变。额外 V 中 p>10^7，p≡3 mod 4，top(p)>=5。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-17、18。8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 W4-R01-S1 §§2–5、§7 的思路，变更部分重新证明。
Proof location (section numbers of this report): PINNED.md §§1–6。
Most fragile step: 固定首轮后必须删掉真实受限投影并重算后续所有轮。额外排除质量与真实坏并集的界要在同一首轮概率下使用。
Numerical checks done (what, code location, result): pinned_check.py 核对 E 和 Z 全部周期，首轮附加质量向上为 0.059159598772。逐行用整数和有理数验证 sqrt(c_m)+sqrt(b_m)<1 及 δ5-F5>0.026。
What this does NOT show: 未证明所有 V 满足余额，不是 B 档全范围结果，也未证明原 T。
Inputs still missing for the target: p>10^7 的混合素数不能在所有首轮状态一律按非空截面付费，需筛除或按质量平均。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 将高 3 部、低残余周期的首轮投影用原生算术和非零交点一起控制。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-20
Lane / sub-task / target: A / 高 3 部混合周期的有效投影 / D-ARITH
Headline (one sentence): 三角形辅助多项式将非零 target 交点常数降至 2.05 和 4，一次排除整个 R^9<=3^(k−27) 区域的非零投影。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): TRIANGLE.md (T1)–(T5)。若 (a0 b0)^(1/3)>=300，任意乘法陪集的非零和概率 <=2.05/(a0 b0)^(2/3)+4/p。纯 3 首轮坏质量 <0.875，ν(G)>0.065。联合阶 3^k R，R>=5，R^9<=3^(k−27) 的全部新增非零目标在首轮的投影并集质量 <0.0065；零目标只有 j=i+m 时仍须处理。
Hypotheses / conditions (verbatim): (T1) 要求 p 为素数，a0,b0 均整除 p−1，两个陪集独立均匀。其余结论为 PINNED.md §1 的四类任一类、惰性素数和同一批固定 targets，首轮用 HEAD3.md 的 ν。R 与 3 互素且是奇数，i=v3(h)，j=v3(g)，k=max(i,j)。新增素数 p>10^7。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-02、17、18、19。基线 8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 fibrekit。
Proof location (section numbers of this report): TRIANGLE.md §§1–4。
Most fragile step: 三角形要把大轴放在 a 上，平方根阶数矩阵需指数不达 p。把后续比例转回首轮投影时须乘 ab，按 i,j 求和时两个底数的对数常数不同。
Numerical checks done (what, code location, result): triangle.py 逐个非零和检查两分支的三个素数、两种符号，另用有理数核对常数。首轮向上 0.874568662015，投影两项向上和 0.006167017758。
What this does NOT show: 不含该区域全部可能的零线。低 3 部和无 3 部的剩余周期未估。
Inputs still missing for the target: 在首轮剩余质量上控制零线和区域外的新费用。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用余下首轮质量和新第 5 轮的整数空位，接通等阶 5·3^k 全桥段。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-21
Lane / sub-task / target: A / 5·3^k signed 前缀和新 schedule / D-ARITH
Headline (one sentence): 17 层的 signed gcd 只有三个非平凡项，给第 5 轮预留一或两个额外格点后旧集四种费用均小于 0.883。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): (F1) 的 1<=k<=17 中只有 c4=811、c9=196831、c12=5314411 非平凡。PINNED.md 的 δ5 改成 (0.73,0.78,0.82,0.82) 后 (F5) 向上为 (0.882083723170,0.803955160421,0.879426092155,0.881507321582)。
Hypotheses / conditions (verbatim): 第一项取指定整数多项式。第二项用 P-NTAIL-18 的全旧面板和所有格点桶，除 δ5 外原 schedule 不变，直接项只在第 5 轮加 (1,2,2,2)/25。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-18。基线 8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 fibrekit。
Proof location (section numbers of this report): RAY5.md §§2、4、6。
Most fragile step: 5 必须先证为平方，δ5 只对每个低位支撑并集缩放一次。
Numerical checks done (what, code location, result): pentagon.cpp、ray5.py。另用 Python 多项式商核 1..10，逐个非平凡项验阶，四个 m 重算旧费用和有理新门槛。
What this does NOT show: 不能据无新因子的前缀猜测高层为空。
Inputs still missing for the target: 未算区间内高层事件的严格费用。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 先平均剩余格点数，再对超过整数容许数的状态用 Markov。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-22
Lane / sub-task / target: A / 消去等阶 5·3^k 的平方根输入 / D-ARITH
Headline (one sentence): 全部等阶 5·3^k、纯三幂、旧集和高 3 部下零线不相容的整个区域可同时避开。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): RAY5.md §1 所列并集的任意有限子集在每类任意固定 targets 下有共同避点。首轮余量 >0.028，后续二阶余量 e_m=(0.003,0.009,0.003,0.003)。
Hypotheses / conditions (verbatim): 所有 p>3 为惰性素数，h=3^i a、g=3^j b、3 不整除 ab，R=lcm(a,b)，k=max(i,j)。每个 p 属于下列至少一项。p<=10^7，R=1，h=g=5·3^k，或 R>=5 且 R^9<=3^(k−27) 且 (j−i 不在 1..4 或 z_p 非零)。固定 c，所有 z_p 在全部行和低位上固定不变。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-17 至 21。基线 8f548b4f0b8222cc48808a6609aefc6d57b082e7 中 W4-R01-S1 §§2–5 的构造及 PINNED.md 的变更证明。
Proof location (section numbers of this report): RAY5.md §§1–6。
Most fragile step: Eν(L/l_m) 在四层分别除以阈值后才平均。负底数的 Φ15 上界要在指数中保留 1。命中计数按同一个 25 点剩余块。
Numerical checks done (what, code location, result): ray5.py 以有理数验证 18 层起 (F4) 向上 0.030339993079，17 层起独立放大测试 0.046226135157，所有余量断言通过。
What this does NOT show: 没有推出 (E7) 的素因子上界，不包含所有联合阶 5·3^k，更未证明 T 或完整 (N)。
Inputs still missing for the target: 无 3 部、3 部低的混合周期，及 j=i+m 时的角相等事件。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在全部剩余周期上联合分配插值重数，判断能否把零线的主项也变成可算余量。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-23
Lane / sub-task / target: A / 逐轮原始坐标和零线的共同幂关系 / D-ARITH
Headline (one sentence): 任一大轮在原始低位上，按已选低位的角关系同时插值，零目标和非零目标各得可直接扣除的统一上限。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): q>5000000，D=r q^k，q 为 top，w=log_3 q，J=ceil(2^50 w)，s=max(1,floor(w/(4(38+log w))))。k<J 时 s_k=s，在 2^j J<=k<2^(j+1)J 时 s_k=s floor(2^(j/8))。全部 r<=2s_k−1 的零目标当轮命中比例之和 <0.364。所有 r^7<=q^k 的非零目标之和 <0.095。r=1 对任意 targets 单独 <0.344。
Hypotheses / conditions (verbatim): p>3 是互异惰性素数。固定任一 c 和每个素数的固定 target。D=lcm(ord_p9,ord_p25)，q 不整除 r。已完整揭示所有支撑中小于 q 的坐标，在每个这样的素数 ℓ 上，(A,B)=(2x+c1,2y+c2) 不同时为零模 ℓ。r=1 和非零目标两项无需此限制。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-01、02、11、12、20。基线 8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 fibrekit。
Proof location (section numbers of this report): ANGULAR.md §§1–6。
Most fragile step: 原始向量的角关系把类数从 r²Q² 降至 rQ²，Hasse 约束用原指数；提升到 p^m 后才可按类提出共同因子。纯幂 q 的对数区间边界须另付首项。
Numerical checks done (what, code location, result): angular.py 六组原生整除和九个小模数的全部原始向量测试。纯幂总上端点 0.343129763449，任意残余的远段 0.019719534963，非零项 0.094171292041。
What this does NOT show: 未包含所有大的 r，亦不直接控制原 T 的算术 pair 和。
Inputs still missing for the target: 在全部先前轮强制原始坐标并重新核对旧集，另控范围外的素数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把必须删除的模 q 原点限定在核的零质量区，核对新的直接项与余量。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-24
Lane / sub-task / target: A / 每个已揭示坐标强制原始的旧费用 / D-CRIT
Headline (one sentence): 在每轮强制删去模 q 原点并给无限新轮让出直接费用，旧集四种二阶费用均小于 0.913。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): PRIMITIVE.md §3 各轮 F°<δ，旧费用上端点依次为 0.912584908742、0.830615026366、0.908577188595、0.910721478272。5·3^k 等阶列的首轮删除质量上端点 0.047808999974。
Hypotheses / conditions (verbatim): P-NTAIL-18 的四组全旧桶，δ 和直接项取 PRIMITIVE.md (K3) 及其上方 schedule。RAY5.md 的 l_m 改为 (1,2,2,2)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-18、20、21、22、23。基线 8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 fibrekit。
Proof location (section numbers of this report): PRIMITIVE.md §§2–3。
Most fragile step: 第 5 轮一个点保留给强制原点，等阶列的 Markov 阈值必须相应降低。
Numerical checks done (what, code location, result): primitive.py 用 Fraction 重新合计各桶、重算 (F4)，另测 4 个空间大小、3 个强制子集大小和 5 个参数的所有可能包含关系，均通过。
What this does NOT show: 只计算已列旧项，不含任意新素数的二阶费用。
Inputs still missing for the target: 新直接项外的一般周期。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 以对强制原点恒为零的核接入逐轮角关系界。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-25
Lane / sub-task / target: A / 以原始坐标合并无限首轮、等阶列和无穷多个大轮 / D-ARITH
Headline (one sentence): 允许任意个满足大轮准入式的素数与已知无限首轮共同出现，并可在每个周期素因子上取得原始的共同避点。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): PRIMITIVE.md §§1、4。指定并集的任一有限面板有共同避点。首轮余量 >0.0105，在 (K3) 下后续各 m 的剩余二阶容许量依次为 0.0019、0.0075、0.0021、0.0020。
Hypotheses / conditions (verbatim): 固定 c，p 为互异惰性素数，每个 z_p 在全部行和低位不变。每个 p 满足 P-NTAIL-22 的条件或以下条件。D=lcm(h,g)=r q^k，q=top(p)>5000000，q 不整除 r，s_k 如 P-NTAIL-23，零 target 要求 r<=2s_k−1，非零 target 要求 r^7<=q^k。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-19 至 24，基线 8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 W4-R01-S1 §§2–5 以及本目录给出的改动。
Proof location (section numbers of this report): PRIMITIVE.md §§1–4。
Most fragile step: 每个正概率历史上各早先坐标须原始；普通概率核只控制总坏质量，不能保证原始，须用 §2 的强制核。
Numerical checks done (what, code location, result): primitive.py、angular.py 的有理数上界和实际小模数测试通过。所有 c° 与 e° 的根号和小于 1。
What this does NOT show: 任意多个同轮大残余 r 仍未覆盖，未证明 D-TAIL 或完整 (N)，不把逐轮直接界转成 T 的全可和费用。
Inputs still missing for the target: 所有未准入素数在原始低位状态上的剩余费用。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 以零线的全部 projective residues 计算实际新新 pair，和 (9) 的未对齐上界对比。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-26
Lane / sub-task / target: A / 零线角余数与非零交点的两组正平方和 / D-ARITH
Headline (one sentence): 零目标 pair 的实际 Haar trace 乘积由两向量行列式的 gcd 精确决定，可与非零交点合为无 targets 的两组正平方和。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): PROJECTIVE.md (L1)–(L5)。若两端零目标符号合格，则 Haar 下 τ_p τ_t 的积分恰为 gcd(r_p,r_t,a_p b_t−b_p a_t)/(D_p D_t)，含对角。任意 targets 下加权实际二阶范数 <=√Z+√C。
Hypotheses / conditions (verbatim): 任意有限互异惰性素数，固定 c 和所有 z_p。按 schedule C 递增揭示完整素数部，Z、C 如 (L3)–(L4)，每个角余数由 (L1) 前的核取任一生成元。实际前缀可含其它新旧 targets，共用同一套核。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-05、19、20，8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 W4-R01-S1 §§2–5。
Proof location (section numbers of this report): PROJECTIVE.md §§1–2、4。
Most fragile step: 除去共同低位后在 Haar 下独立；当未强制原始坐标时不平行的两线仍有共同原点。非零全环面的概率不能直接用于任一截面。
Numerical checks done (what, code location, result): projective.cpp 与 projective.py。对 p<=4000 的 279 个低位解集及 31 个桶重建。对 p<=500 的 49 个素数和 100 个含对角的无序 pair 直接枚举四类零目标，核对 (L2) 和 61 个方向分量，全部相等。
What this does NOT show: 未给方向平方和的无穷界。
Inputs still missing for the target: (L6) 或更弱的充分阈值。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用已证 4 亿前缀接入仅含两个平方和的算术条件。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-27
Lane / sub-task / target: A / 实际方向分布的算术归约 / N-COND
Headline (one sentence): 一个角余数和原生阶平方和假设足以代替原 T，等阶内部的非零计数要求可放宽到 2/3 次幂尺度。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): S_dir 推出全部新目标比例和的归一化实际二阶矩 <0.043987，进而推出 (N)。等阶 5·3^k 的两部分内部量满足 (L7)、(L8)。
Hypotheses / conditions (verbatim): 对每个整数 M>=1，取所有 p>400000000，p≡3 mod 4 的素数中满足 D_p<=M 的集合 V_M，有 sqrt(Z(V_M))+sqrt(C(V_M))<=1569/10000。Z、C 逐项按 PROJECTIVE.md (L3)、(L4)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-04、13、26。8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 W4-R01-S1 (14)。
Proof location (section numbers of this report): PROJECTIVE.md §3。
Most fragile step: 新前缀和后缀的三角不等式只在实际历史上的加权 L² 使用，未把原算术费用当作正定核。
Numerical checks done (what, code location, result): projective.py 复核平方根端点。两千万前缀 Z、C 上界分别为 0.000183156029945、0.000174928769727。
What this does NOT show: 未证明 S_dir，不把它当作已有标准假设。也未由它证明原始纯周期 T。
Inputs still missing for the target: 未给定方向的集中度和非零交点计数的全域有效界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 重算 4 亿窗口，考察直接算术假设是否能只保留高指数异常部分。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-28
Lane / sub-task / target: A / 低位 projective 方向与零目标费用 / D-ARITH
Headline (one sentence): 在四亿前缀中，共同低位方向把零目标的支撑放大后费用压至 0.000802683880468 以下。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): (10000000,400000000] 全部惰性素数的 (L2) 符号放宽费用 <=0.000802683880468，Z<=0.000828132978969，C<=0.001685139342218，均含对角及两个方向。
Hypotheses / conditions (verbatim): 按 schedule C，任意固定 parity class 和 targets，单独评估零目标与非零目标。Z、C 用 PROJECTIVE.md (L3)–(L4) 定义，计费时各放宽到全窗。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-13、26，8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 W4-R01-S1 §§2–5。
Proof location (section numbers of this report): PROJECTIVE.md §§4–5。
Most fragile step: I 的除数在三项中分别为共同周期、行列式 gcd 和同轴 gcd 的 lcm。不能把方向降到 1 的共同原点丢弃。
Numerical checks done (what, code location, result): projective.cpp、projective.py 重算 10336320 行和 5499549927 个无序异素数对；2019083636 对降至 1，190875296 对部分降低。279 个全低位解集与 49 个四类零目标的小例重测通过。
What this does NOT show: 没有证明全混合面板的费用等于两个分量中的任一个。
Inputs still missing for the target: 未证明 (L6)。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 评估按共同阶提取确定性第一份权重以后余项的必要规模。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-29
Lane / sub-task / target: A / 共同阶的剩余权重与正核 / D-ARITH
Headline (one sentence): 从每个 D 扣除一份可算参照以后，只要对剩余重数控制一个正的约数平方和即可。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): EXCESS.md (X1)–(X9)。在同一完整历史中，实际二阶范数至多 √B_c+√E(R')。R'_D=(Σ_{D_p=D} max(1,D√(W_p/H_p))−U_D)_+。E 的核为 I([r,s])/[r,s]，在奇数上半正定。
Hypotheses / conditions (verbatim): 任一有限互异惰性面板，四类之一和全部固定 targets，按 top 递增揭示完整 primary 部。δ=1/4 至 31，其后 1/5。分界 4 亿，U_D=1_{D>2亿，gcd(2D+1,15)=1}，W_p 按 PROJECTIVE.md §2。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-05、19、20、26；8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 W4-R01-S1 §§2–5。
Proof location (section numbers of this report): EXCESS.md §§1–5。
Most fragile step: 零目标用 d/D 的 lift 比例上界，非零用 d/H，共同低位只在 Haar 下分离。半正定性用于大核，旧面板和剩余面板之间用实际 L²。
Numerical checks done (what, code location, result): excess_test.py 三组真实、一组形式面板和四个窗口。ordinary_check.py 四组矩形几何矩与状态递推比较，最大上舍入差 <1.5e−12。
What this does NOT show: 没有证明 (X12)，没有把每个共同阶当作只有一个素数。
Inputs still missing for the target: 一般原生计数扣除 U 后的平方和。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对重数的数字上限作面板反例检验。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-30
Lane / sub-task / target: A / 新 schedule 的旧集、无限参照与残差实测 / D-CRIT
Headline (one sentence): 全体满奇阶的参照和旧集与四亿窗口合计小于 0.931579，行和放宽却不能通过剩余门槛。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): 按 (X1)，(X10) 四类 B_c 向上为 0.589959397810032、0.837113525091566、0.931578920450065、0.746682141807728。(4 亿,10 亿] 有 E(R'_*)<0.000112157039，X(R'_*)>0.017999。
Hypotheses / conditions (verbatim): 旧表来自 P-NTAIL-04；四亿窗口的整数桶来自 P-NTAIL-13。参照取 (X2)。所有完整相交项按 (X7) 计入，历史中允许任意其它固定 targets。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-04、13、29。8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 W4-R01-S1 §§2–5、§9 的重算程序。
Proof location (section numbers of this report): EXCESS.md §§2–4、6。
Most fragile step: 饱和尾从第一步才有周期，q=3,5 要保留非单位。桶的两个方向和 κ 不得按原 schedule 沿用。
Numerical checks done (what, code location, result): ordinary.cpp、ordinary_check.py 从 3 至 40000 做筛，至 10^7 全乘积，以上按 (X6)。excess.cpp、excess_test.py 核算 14755324 个惰性素数和 1379528 个非零上格点 D。
What this does NOT show: 0.017999 是放宽算术量的下界，非真实费用下界。
Inputs still missing for the target: 超过十亿部分的原生计数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 利用实测余量给出单一有效充分条件。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-31
Lane / sub-task / target: A / 无穷参照接入旧面板 / D-CRIT
Headline (one sentence): 十亿以内加任意多个满奇阶惰性素数的混合面板均不能覆盖。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 对每个有限面板，若每个 p<=10^9 或 H_p=(p−1)/2，四类和任意固定 targets 下的实际归一化二阶费用 <0.9522，故有共同避点。
Hypotheses / conditions (verbatim): p 为互异惰性素数，(X1) 的递增整块 schedule，全部此前 targets 固定。H_p=max(ord_p 9,ord_p 25)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-29、30；8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 W4-R01-S1 (2)–(4)。
Proof location (section numbers of this report): EXCESS.md §7。
Most fragile step: 满奇阶要求一个轴达满。只要求两阶 lcm 达满时不能直接抵扣一份。新增大素数的 D 不能与 (X11) 同 D。
Numerical checks done (what, code location, result): ordinary_check.py、excess_test.py 用有理根上界比较两个门槛，含对角、全部 mixed 和 ordered 交叉项。
What this does NOT show: 未覆盖十亿以外 H_p<(p−1)/2 的一般素数，不能称 B。
Inputs still missing for the target: 所有剩余面板的充分平方和。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查标准假设能否给出剩余计数控制。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-32
Lane / sub-task / target: A / 无穷参照外一个算术命题 / N-COND
Headline (one sentence): 对全部原生计数只扣一份确定性参照，剩余平方和不超过 0.001212 就推出 (N)。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): 假设 S_exc，则 (N) 成立。将 E 替换成 (X4) 的 X 而保持相同门槛会被 (X11) 排除。
Hypotheses / conditions (verbatim): 对每个整数 M>=1，把所有 p>400000000，p≡3 mod 4 的素数中满足 D_p<=M 的成员代入 EXCESS.md (X9)，有 E(R')<=0.001212，E 按 (X1)–(X3)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-29、30，8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 W4-R01-S1 §§2–5。
Proof location (section numbers of this report): EXCESS.md §7，(X12)。
Most fragile step: R' 先按 D 合并再取正部，分开窗口不能各减一次 U。按 D 截断可以容纳任意有限面板。
Numerical checks done (what, code location, result): excess_test.py 在 D<=200001 核验 E(R')<0.000000007679663，另按 p 截至十亿见 (X11)。ordinary_check.py 检查 √0.931578920450065+√0.001212<1。
What this does NOT show: S_exc 尚未证明，也不是所引任何标准假设。未证明原 schedule 的 T。
Inputs still missing for the target: 一般 S_exc 或替代。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 探查能否从余量中去掉全部非异常 p，并找出必须控制的异常分布。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-33
Lane / sub-task / target: A / 全共同阶重数增长的有效临界上界 / D-ARITH
Headline (one sentence): 原 schedule 下一个带三重对数修正的逐阶上限，在临界常数处仍保证全部二阶和有效收敛。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): GROWTH.md (G2)–(G4)。t=log D，F_c(D)=exp sqrt(t(log t+log log t+c)_+/2)。当 c<=−2−3log 2，E(F_c) 有效收敛。X>=2 exp(2^30) 后 D>exp(X^4) 内部 E 至多 exp(−X^3/8)+100/X^4。
Hypotheses / conditions (verbatim): 奇 D>1，按最大素因子递增整块揭示，δ=1/4 至 31 而后 1/2。非负逐阶总重数是 Σ_{D_p=D}D/H_p。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-05、29；8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 W4-R01-S1 §5。初等素数估计在 EXCESS.md §3 自证。
Proof location (section numbers of this report): GROWTH.md §§1–3。
Most fragile step: 端点的一阶指数损失与 Euler 乘积抵消，必须保留 (G8) 的 log a/a² 项。合并 top 幂后向量才有范数。
Numerical checks done (what, code location, result): growth.py 对 20 个局部因子和一个 729 项低位表验乘积。核对 4 个大 a 参数的全部常数比较。
What this does NOT show: 未证明真实 A_D<=F_c；收敛也没有给出 0.044。
Inputs still missing for the target: 显式有限到无限的接入和一般原生算术。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 构造相等阶面板检验常数是否可再加大。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-34
Lane / sub-task / target: A / 逐格上限的精确反向 / D-ARITH
Headline (one sentence): 每提高临界常数任意正量，都有只含无平方因子相等阶格的形式面板使原费用无界。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): 在 P-NTAIL-33 的 c>−2−3log 2 时，每个无平方因子奇 D>1 放 floor(F_c(D)) 个形式 h=g=D 的成员。对任意有限删项，其余的有限子面板费用无界。
Hypotheses / conditions (verbatim): 只要求每格非负整数重数和所指定阶，按原 schedule C、1/H 与 (9) 计算，允许重复阶。形式成员不要求来自真实素数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-05、33。
Proof location (section numbers of this report): GROWTH.md §4。
Most fragile step: 用 e^(x/2)<ℓ<q 的一整段，按 2ℓ^(−1+s) 倾斜，必须把法向密度 Z 和 1/r 的成本同时计入。
Numerical checks done (what, code location, result): growth.py 用四组 q 的有限乘积与全部子集核对归一化、均值和方差；另验四个形式面板的真实 (9) 公式与格内平方。
What this does NOT show: 不否定实际 T，也不是对所有揭示顺序的障碍。
Inputs still missing for the target: 原生同余可以排除形式最坏重数的有效证明。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在实际 (9) 中构造从第一项即可使用的容许量。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-35
Lane / sub-task / target: A / 从第一项可用的临界参照 / D-ARITH
Headline (one sentence): 显式 U(D) 在原 schedule 的总范数小于 1/64，且最终可容纳临界函数控制的所有小指数素数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): GROWTH.md (G12)–(G15)，E(U)<1/4096，log D>=(2exp(2^30))^4 时 U(D)>=(1+log D)F_{−2−3log2}(D)。逐阶可无条件扣除 (p−1)/(2H_p)<=U(D)/(1+log^+ U(D)/2) 的所有成员。
Hypotheses / conditions (verbatim): 同 P-NTAIL-33，U 由每个 q 的有限 Euler 乘积定义。p 互异、惰性，D_p 为两阶的 lcm。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-33；8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 W4-R01-S1 §5。
Proof location (section numbers of this report): GROWTH.md §5。
Most fragile step: 不同 p 的 (p−1)/(2D) 互异，只在固定 D 处使用。无穷参照计算须同时覆盖小 q 的深幂和大 q。
Numerical checks done (what, code location, result): growth.py 对 q=3 至 97 中九个值用 70 位根式整数包络和对数上下界计算系数。
What this does NOT show: 对一般大指数素数不作数量断言。
Inputs still missing for the target: 高指数剩余重数的实际算术上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 与旧前缀的交叉项合并。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-36
Lane / sub-task / target: A / 高指数剩余平方和接回原 T / D-ARITH
Headline (one sentence): 扣除随 D 无界增长的参照后一个算术平方和至多 0.097² 足以给 T。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): S_high 推出原 T 全目标的确定性费用低于 0.043622015441369，因而按 (14) 推出 (N)。
Hypotheses / conditions (verbatim): 对每个整数 M>=1，令 V_M 为所有 p>400000000，p≡3 mod 4，D_p<=M 的素数。R_D(M)=(A_D(V_M)−U(D))_+。按 GROWTH.md (G2)、(G12)，E(R(M))<=(97/1000)²。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-04、13、33、35；8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 W4-R01-S1 §§2–5、§10。
Proof location (section numbers of this report): GROWTH.md §§6–7。
Most fragile step: 前缀内部按 (9) 原价，所有交叉按另收取的大核，不能以 0.002791 代替前缀大核费用。
Numerical checks done (what, code location, result): growth.py 重算 10336320 素数的整数桶，前缀大核小于 0.015614493234376。D<=200001 即使不扣 U 也小于 0.000000004914983956。
What this does NOT show: S_high 未证，未给标准 GRH 的推论。
Inputs still missing for the target: 真实大指数重数的剩余平方和。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对全体非零目标给出每个 q 有效的深部截断，另评估一般零线。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-37
Lane / sub-task / target: A / 非零目标在任意 top 的统一深度截断 / D-ARITH
Headline (one sentence): 任意支撑的 p>10^7 深部可以一次性清掉全部非零目标并同时缩小深部零目标，最终坏质量为此最多增加 1/4096。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 按 DEEP.md (Y1) 定义 N_q<=6600 q^(2/3)。深部 h_p g_p>=2^{N_q}。这些成员的 I(r_p) w_p^* 之和 <1/8192。移去的实际坏质量 <1/4096，只留下符号合格零目标的 (1−D_p w_p^*)_+ 倍比例。
Hypotheses / conditions (verbatim): 任意有限面板，p>10^7 的深部按原 schedule C、各自固定 targets 和四类计算。w_p^*=41/(20(h_p g_p)^{2/3})+4/p。所有先前新旧 targets 仍在概率核内。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-20、26、29；8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 W4-R01-S1 (2)、(4)。
Proof location (section numbers of this report): DEEP.md §§1–2、4。
Most fragile step: 两轴光滑整数放宽用 Cauchy，不能假定两轴都有 top。逐项拿出只在正部上界内操作，核本身保持不变。
Numerical checks done (what, code location, result): deep.py 计算 13 个 q 的精确 cutoff，q=3,5,997 时分别 133、175、3890。p<=4000 的实际边际在 6 个 top 上测试通过。
What this does NOT show: 没有移走深部中满足 (Y5) 的完整零目标，也没有按原纯周期费用证明 T。
Inputs still missing for the target: 中段总计与深部剩余零线。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用方向平方和计清剩余。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-38
Lane / sub-task / target: A / 有限中段和剩余零线一个输入 / N-COND
Headline (one sentence): 原 schedule 的实际矩路线只需每轮有限中段与深部零线的一条联合界。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): S_deep 推出各类总坏质量 <0.999464，从而推出 (N)。
Hypotheses / conditions (verbatim): 对每个整数 M>=1 和 c 属于 {0,1}²，按 DEEP.md §3 取 p>400000000、D_p<=M 的所有惰性素数，有 Σ_q(√B_mid,q+√Z^*_{c,q})²<=(1575/10000)²。B_mid,q 对 h_p g_p<2^{N_q} 按原 (9) 计，Z^* 对其余满足 (Y5) 的成员在 (L3) 各权乘 (Y3)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-04、13、26、37；8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 W4-R01-S1 §§2–5、(13)–(14)。
Proof location (section numbers of this report): DEEP.md §§3–4。
Most fragile step: 拿出正部的质量单独加，不在 (14) 内再除以 0.22。两个部分互相的交叉仍按实际分布 L² 计。
Numerical checks done (what, code location, result): deep.py 用 Fraction 合计 0.798137、1/4096 和两段实际矩的交叉项。
What this does NOT show: S_deep 尚未证明，不是标准假设，未得 T。
Inputs still missing for the target: 仍有无界多个 q 与深部高重叠零线。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验对深部零线能否作同类型有效截断。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-39
Lane / sub-task / target: A / 第 20 层的完整原生 gcd / D-ARITH
Headline (one sentence): 第 20 层的两支 signed 及一支低阶 gcd 均等于 1。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): TOWER_DATA.md (D1) 的 C_−=C_+=C_0=1，所以 Q_20=g_20=1，G_20=G_19。到 20 层所有 p>10^7 惰性部分的 (9) 费用恰为 64/50031545098999707。
Hypotheses / conditions (verbatim): 原生层 k=20，H=3^20，阶为 ord_p 9 和 ord_p 25；g_20 取两底数 Φ_H 值的整数 gcd，Q_20 取完整首次分量，不设 p 上限。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-02、10；8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 fibrekit 定义。
Proof location (section numbers of this report): TOWER_DATA.md §§2、4。
Most fragile step: 即使两支等阶 gcd 都为 1，较小第一轴与满第二轴仍需独立查 C_0。
Numerical checks done (what, code location, result): signed_tower.cpp 三次 GMP 独立计算，各模数 3684281683 bits。tower_check.py 复核小层 47 个分量和全体两阶与计费。
What this does NOT show: 未覆盖 21 至 287 层。未宣布 T。
Inputs still missing for the target: 中间层的一般算术界，全部其它 top 的混合项。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 将有保证的层数用于原生斜率的后续估计。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-40
Lane / sub-task / target: A / 截断共同约数的正核 / D-ARITH
Headline (one sentence): 对每端保留 H/L 上限能得到逐个约数最小的非负截断。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (S1)–(S4) 对全部非负原子权成立，在 0≤w(e)≤b(e) 且每个 d 的约数和支配 min(d,c)/I(d) 的类中有 w(e)≥b_c(e)。对角放大至多 min(D/H,I(r)τ(r))。
Hypotheses / conditions (verbatim): 任意有限面板，原 schedule C、两端原价格 1/H，H/L 可为实数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-05、33；基线 8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 W4-R01-S1 (7)–(9)。
Proof location (section numbers of this report): STAIRCAP.md §§1、4。
Most fragile step: 给 Cauchy 用的是 b_c(e) 的指示积分。直接截断 gcd 不保证正定。
Numerical checks done (what, code location, result): staircap.py 核验 1323 个折点、四个面板。1930728203 的对角放大由 2899 降至 13874716/998997。
What this does NOT show: 最小性不超出 (S2) 的逐系数约束，未证 T。
Inputs still missing for the target: 还缺实际阶上的无穷界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在截断核中允许按共同约数扣参考量。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-41
Lane / sub-task / target: A / 截断核前缀 / D-ARITH
Headline (one sentence): 四亿窗截断核的平方和小于 0.006888016130113。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): 完整 10336320 个素数、63813399 个约数登记项，(S3) 在 (0.006888016128942,0.006888016130113) 内。
Hypotheses / conditions (verbatim): 10^7<p≤400000000 的全部惰性素数，原 schedule C，λ_p=1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-13、40；基线 8f548b4f0b8222cc48808a6609aefc6d57b082e7 fibrekit。
Proof location (section numbers of this report): STAIRCAP.md §§2、4，code/receipts/cap400.txt。
Most fragile step: 按 c_p 递减维护每个 e 上的累计权，较晚者的积分长度才是两项乘积的长度。
Numerical checks done (what, code location, result): staircap.cpp 和 staircap_check.py 用 56、78、72 位二进格双向取整，5 个小窗换序核对。未截断的一列与独立 pair 桶相容。
What this does NOT show: 未覆盖四亿外。此量仅为原始 B 的正核上界。
Inputs still missing for the target: 后段实际算术量。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用此量控制跨窗 pair。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-42
Lane / sub-task / target: A / 扣去整条参考行 / D-ARITH
Headline (one sentence): 每个约数行允许先扣全部参考量，再要求剩余平方和不超过 0.0144。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): S_cap 推出 B_V<0.043697125893，从而 T。其左端不超过 (G16) 的左端。
Hypotheses / conditions (verbatim): 对每个正整数 M，取 p>400000000 且 D_p≤M 的所有惰性素数 V_M，按 STAIRCAP.md (S1)、(S3)、(S6) 有 Σ_q κ_q Σ_{e∈R_q} ∫_0^{b(e)} (X_{q,e;M}(z)−T_{q,e})_+² dz ≤ (120/1000)²。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-04、13、35、40、41；基线 8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 W4-R01-S1 §§2–5、10。
Proof location (section numbers of this report): STAIRCAP.md §§3–4。
Most fragile step: 参考量在每行全长 b(e) 上计费。只有行向量满足三角不等式，未假设原始 (9) 正定。
Numerical checks done (what, code location, result): staircap_pool.py 检查局部级数、三个有理参照面板、D≤200001 的实际补充窗和 (S9)。
What this does NOT show: 未验证 S_cap，不是标准假设。
Inputs still missing for the target: 完整 (S8) 的实际阶与重数分布。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用真实的不等阶异常比较同一批原生格子的费用。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-43
Lane / sub-task / target: A / 对 G16 作真实阶反驳 / D-ARITH
Headline (one sentence): 真实惰性素数已使未截断 (G16) 超过 0.009409。
Claim type: FINITE COMPUTATION
Polarity: NEGATIVE (against a method)
Exact statement(s): M=50000000000 时 (G16) 左端至少为 173567079265623030/2^64>0.009409090220587。S_high 为假。
Hypotheses / conditions (verbatim): 原 (G2)、(G12) 及 (G16)，真实两阶，取 4 亿到 200 亿的半周期 10000-smooth 者及 high299.csv。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-33、35、36、40；基线 8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 fibrekit。
Proof location (section numbers of this report): COARSE.md §§1–4。
Most fragile step: 从每个原子扣不少于 U(D)，在平方前保证聚合不超真实正部。两部分互异，非对角只取第一部分的 d≤1023。
Numerical checks done (what, code location, result): stress_sum.cpp 和 stress_sum.py 筛出 59273776 个素数、1227 个非空 top。五小窗按平方减对角复核。stress_witness.py 独立证 299 个大素数的素性和阶、合计 (C1)。
What this does NOT show: 没有反驳原 T 或 (N)，亦未否定 (S8)、(H4)、(X12)。
Inputs still missing for the target: 实际 T 必须保留更多方向或共同阶截断信息。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 弃用 (G16)；比较锚定单阶的线性算术输入。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-44
Lane / sub-task / target: A / 真实对角已否定 G16 / D-ARITH
Headline (one sentence): 即使忽略全部异素数对，未截断的对角也超过 0.009409。
Claim type: FINITE COMPUTATION
Polarity: NEGATIVE (against a method)
Exact statement(s): M=200000000000 时，(C2) 的第一和在 COARSE.md §5 面板上 ≥173627668722659568/2^64>0.009412374781635。
Hypotheses / conditions (verbatim): 实际惰性素数，(G2) 和 (G12)。4 亿至 200 亿半周期 10000-smooth，200 亿至 1000 亿半周期 4000-smooth，另加 high24.csv。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-35、43；基线 8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 fibrekit。
Proof location (section numbers of this report): COARSE.md §§2–3、5。
Most fragile step: 第二完整区间取代 high299 以避免重计，每个保留的对角先扣足 U。
Numerical checks done (what, code location, result): stress_sum.cpp 复算第二段 81683948 个通过者，stress_witness.py 独立证明 high24 后只收各素数自配对。
What this does NOT show: 不能由此否定原 (9) 对角或声称原 T 失败。
Inputs still missing for the target: 还要避免共同阶核放大实际自配对。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用单轴统计或带 H/L 的约数系数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-45
Lane / sub-task / target: A / 同方向轴的 Schur 估计 / D-TAIL
Headline (one sentence): 把同一 top 两轴的每个 primitive order 分别合计后平方就能控制真实的全体混合二阶费用。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): AXIS.md (A6) 对每个有限面板、全部补充面板和历史成立，右端可再减到 (A9)。
Hypotheses / conditions (verbatim): (A1) 按奇素数递增揭示完整 primary 块。每个 p 的非负分配和为 1，只有 q|h_{p,i} 的轴可得正权。K_p 对四类各个完整两轴周期、每个固定 target 同时给出命中数上界。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 8f548b4f0b8222cc48808a6609aefc6d57b082e7 R01/S1 §§2–5，P-NTAIL-05、18。
Proof location (section numbers of this report): AXIS.md §§1–2。
Most fragile step: 只在 Haar 乘积上条件于两轴的共同低位，再乘 I([r,r′])。两轴用同一先前概率并计全部交叉项。
Numerical checks done (what, code location, result): code/anchor.py、anchor_dual.py 的实际和形式面板通过同轴和 Schur 比较，45886 个非空 fibres 检查 (A2)。
What this does NOT show: 不控制原 schedule C 的纯算术 (9)，也未给出重数分布。
Inputs still missing for the target: (A10) 或 (A9) 的全尾预算。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 估计按 n 计的加权原生素因子二次矩。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-46
Lane / sub-task / target: A / 单一算术输入 / N-COND
Headline (one sentence): 一个不含异阶交叉项、按单个阶可精确求值的原生素因子加权平方和假设足以推出 (N)。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): (A11) 推出 (A12) 及 (N)，分段常数如 AXIS.md §3 表。
Hypotheses / conditions (verbatim): 对 Y=400000000，用 AXIS.md §1 套 II 的分配与 (A2)，(A3) 中计 p>Y 的全部惰性素数，(A4)、(A10) 的数值满足 M≤29/125=0.232。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-45、47，8f548b4f0b8222cc48808a6609aefc6d57b082e7 R01/S1 §§2–5。
Proof location (section numbers of this report): AXIS.md §3。
Most fragile step: 四类前段用同一套分段上界，合并的是任意历史下的实际范数，尾部不能跨 p 窗简单减预算。
Numerical checks done (what, code location, result): code/anchor.py 重算前段系数 <0.767954886970683，P-NTAIL-47 的有限子和 <0.028901303844288。
What this does NOT show: 不判定此算术假设，也不宣称 GRH 足够。
Inputs still missing for the target: (A11) 未证。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 研究 (A9) 保留同一 ray 内的各阶层后能否处理极光滑阶。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-47
Lane / sub-task / target: A / 真实阶面板与前缀重算 / D-TAIL
Headline (one sentence): 改用 (A1) 后所有 p≤20 亿的面板二阶费用小于 0.767719400208465。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): AXIS.md §4 两个 (A10) 窗口分别 <0.084153278732059、<0.028901303844288，前段和套 II 直接合并得到所述结论。
Hypotheses / conditions (verbatim): 完整筛 400000000<p≤2000000000 的 38443908 个惰性素数，p≤400000000 用 §4 的两段输入；所有 targets、全部四类、任意先前 targets。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-04、13、29–30、45，8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 R01/S1。
Proof location (section numbers of this report): AXIS.md §§4–5，code/anchor.cpp、anchor.py、anchor_dual.py，code/receipts/{anchor2b,dual2b}.txt。
Most fragile step: K_p 是整块上限，q 幂不满时取本轴实际 q^a。相等的双轴只留一行但分别向两轴加半。
Numerical checks done (what, code location, result): 两套各 5 个小窗与 fibrekit 逐格点比对，第一套换编译版本后收据逐字相同，分段和及严格余量用有理数重算。
What this does NOT show: 不能由有限子和推断 (A11)。
Inputs still missing for the target: 无穷原生计数的估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 以本窗作定量基准测试无穷估计。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-48
Lane / sub-task / target: A / 奇阶扭点的非零插值 / D-ARITH
Headline (one sentence): 只替换在求值点消失的不可约因子，可同时保留奇阶扭点重数并用显式二次高度条件代替实对数分离。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): SQUARE.md §1 的 P_* 存在。§3 的 Hasse 矩形块 (S3) 常数 639/128 或 453/128，方向块 (S4) 常数 167/32。
Hypotheses / conditions (verbatim): |x|,|y|≥2 为乘法独立整数，B,L 正整数，L≥1200B²，P 非零整数多项式，deg P≤B，系数一范数≤2^(386B)。应用于 TOWER.md 引理 2 及 ANGULAR.md §2.1 时所有剩余周期为奇数，保留整除、互素、类数和重数假设，用此 L 条件取代对数条件。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-02、23 的 Hasse 矩阵与抽屉计数。
Proof location (section numbers of this report): SQUARE.md §§1–4。
Most fragile step: 直接同时平方整个多项式不够。单因子的 resultant 若非零，其整根不超过去除 X 因子后的常数项，扭点重数逐点由奇阶平方共轭保留。
Numerical checks done (what, code location, result): code/square_lift.py 的 6 个双零例、4 个方向例、2 个混合矩形例及高度常数核对均通过。
What this does NOT show: 不保留原支撑最大次数，已付两倍。未估一般无共同大因子的阶族。
Inputs still missing for the target: 控制相异周期及无共同大因子的部分。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按比例切幂层并检查双素数幂的临界指数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-49
Lane / sub-task / target: A / 比例长块 / D-ARITH
Headline (one sentence): 全 round 3 一阶余项有不需大计算的显式平方根衰减，接上 32 块后第 288 层起小于 0.173303。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): BOX.md (B1) 右侧 <5.671/√(A−19)，17、32 块后 k≥288 分别 <0.178884、<0.173303。
Hypotheses / conditions (verbatim): A≥287 为整数，R 为正奇整数且 3∤R，C_k(R) 取 EFFECTIVE.md §1 的全部惰性素因子。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-02、11–12、39、48。
Proof location (section numbers of this report): BOX.md §§1、4。
Most fragile step: 每次取 D=⌊(A−18)/2⌋，增长用 A−19。重算接合时只对一阶和分段。
Numerical checks done (what, code location, result): code/gap_cert.cpp 287 77607 独立以 246138 位核前 17 块，指纹相同；code/blocks.py 上取总数及前 20 层的混合费用。
What this does NOT show: 未处理 21–287 层的 T 数值，也未跨一般 R 合计。
Inputs still missing for the target: 尚需所有阶上的交叉费用。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验多素数幂的均方能否改成跨阶控制。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-50
Lane / sub-task / target: A / 多素数方向均方 / D-ARITH
Headline (one sentence): 同一插值块同时控制所有方向及不同的光滑联合阶，得到按阶求和的显式均方尾界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): BOX.md (B2)–(B5)，固定 S 有 ∑_{D≥3^K} V_m(D)≤4 C(m,s)/(3K²)。真实零线在均匀原始低位和均匀 lifts 上有 (B6)。
Hypotheses / conditions (verbatim): 任意 s≥1 个奇素数组成 S，D 只含 S 中素因子，m≥2、K≥(16ms)² 为整数，各 D 分别对 d|D 且 d≤D^((1−1/m)/3) 取最大值。(B5) 用 m=4、K≥2^20 和其中所列增长条件。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-23、26、48。
Proof location (section numbers of this report): BOX.md §§2–4。
Most fragile step: 每个 D 在一轮证明中固定一个 d，方向乘积才两两互素。实际 (B6) 使用原始低位而非全 Haar 或任意扭曲分布。
Numerical checks done (what, code location, result): code/blocks.py 检验 356 个真实 (D,d) 组、其中 62 个多方向组，99 个指数样本中 72 个标签，均通过。
What this does NOT show: 未支付异阶交叉项，不为原 T 或 (N) 选择共同的数字顺序。
Inputs still missing for the target: 控制异阶费用与更高投影精度。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验共同指数盒在跨阶求和时的临界损失。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-51
Lane / sub-task / target: A / 原始费用的正定性障碍 / D-TAIL
Headline (one sentence): 真实尾部 (9) 即使固定联合阶与所有支撑也不服从 Cauchy，形式阶类上甚至不存在统一常数等价的平方范数。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (against a method)
Exact statement(s): GRAM.md (M1)、(M2) 的平方比分别为 4/3、3/2。(M3) 没有与形式阶组无关的有限 C。
Hypotheses / conditions (verbatim): (M1)、(M2) 按原 (9) 的 1/H，真实 p>10^7。(M3) 允许形式两奇阶及重数，组内所有 D=H、q=L 和低位支撑分别相同，所有无权子集须同时服从 (M3)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 8f548b4f0b8222cc48808a6609aefc6d57b082e7 R01/S1 §5，P-NTAIL-05。
Proof location (section numbers of this report): GRAM.md §§1–2、4。
Most fragile step: 反例针对 (9) 确定性上界，R01/S1 §10 (12) 使用的实际比例仍可在同一概率下取范数。
Numerical checks done (what, code location, result): code/not_psd.py 试除 5 个真素数、核两阶，逐组有理比较并验证 7 个形式参数。
What this does NOT show: 不否定 T、(12) 或 (14)。形式无界结论不外推到真实素数。
Inputs still missing for the target: 须控制原交叉费用或使用带损失的正核。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 以该反例筛掉把 (9) 直接当正平方和的尝试。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-52
Lane / sub-task / target: A / 同阶正边界 / D-TAIL
Headline (one sentence): 固定 D，若 H=D 且两轴均含完整 top 幂，则 (9) 精确等于正平方和。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): GRAM.md (M4) 及其阶梯平方和对任意实权重成立。
Hypotheses / conditions (verbatim): 固定 D=rL>1，L 为 top 的完整幂，每个点阶对满足 H=D 且 L|h,L|g。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-05。
Proof location (section numbers of this report): GRAM.md §§3–4。
Most fragile step: 两方向相反时只保留公共项 1，u=1 方向任意。
Numerical checks done (what, code location, result): code/not_psd.py 在 4 个 D 的所有方向与除数共 1452 个有序系数上验等。
What this does NOT show: 不推广至缺 top 幂或不同 D。
Inputs still missing for the target: 跨阶和不平衡 top 部分。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 寻找只对付非正定部分的精确上界。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-53
Lane / sub-task / target: A / 任意支撑与重数的高度法障碍 / D-ARITH
Headline (one sentence): 所有有理二元多项式的原生扭点重数乘积上界同精确的投影方向、误差 1 的整除统计联合，仍容许两种 primary 次序都超支。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (against a method)
Exact statement(s): TORUS.md (T1) 对投影面板的每个 P 成立，甚至常数为 0.91；对改标的等阶 (D,D) 计 (9)，任一指定次序 (T7) 超过 1。真实两阶 (Dq,Dq) 的原费用 <10^−19。
Hypotheses / conditions (verbatim): 信息类为 TORUS.md §1。允许在这组面板的所有子集上用 (T2) 或右侧≥0.91 deg P 的界，不要求形式阶满足 9^D=25^D=1 mod p。3、5 的整个 primary 块各在相异的一轮，δ∈(0,1/2]，按最后支撑轮、1/H 和 (9) 计费。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-05、09、23、48、54。
Proof location (section numbers of this report): TORUS.md §§1–4。
Most fragile step: 任意有理不可约因子 F 按 F|F(X²,Y²) 分开。消元须给每个共点计 m²；复二项式因子只能在轨道上取平均。
Numerical checks done (what, code location, result): code/torus_algebra.py 验 967 个行列式项及 5856 个轨道二项式例子，P-NTAIL-54 验完整面板。
What this does NOT show: 没有否定真实 T 或 (N)，不涉及精确原生模幂和求值中的强抵消。
Inputs still missing for the target: 需要超越仅以支撑高度计价的原生输入，或使用方向相交等不同接口。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用小绝对值或精确 gcd 区分投影阶和真实阶。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-54
Lane / sub-task / target: A / 投影方向见证 / D-ARITH
Headline (one sentence): 在两个有精确素性和阶证明的面板上，110000 个不同的原生轨道满足 (T3) 及短关系排除。
Claim type: FINITE COMPUTATION
Polarity: NEUTRAL
Exact statement(s): TORUS.md §4 的 D1、D2 两组分别选 60000、50000 项；R1=37/81，R2=111/320，所有 p<3^37，s_p 确认满足 §1 的两组模幂关系。
Hypotheses / conditions (verbatim): 对第一组按 q 在 (10^8,1.6·10^8]、第二组在 (1.6·10^8,2.6·10^8] 的递增素数顺序取 p=2Dq+1，满足 §4 规定的两阶与投影筛，够数即止。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-09 的筛与完整阶核验，8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 fibrekit。
Proof location (section numbers of this report): TORUS.md §4，code/torus_barrier.py、code/receipts/barrier.txt。
Most fragile step: 必须记录投影坐标的实际方向，且不同 p 的 q 两组之间也要互异。
Numerical checks done (what, code location, result): 整除和删因子逐行校验，原始方向与两个 signed 投影直接验幂，短关系逐 b 和欧几里得双检，每 10000 项以 fibrekit 查一次。
What this does NOT show: 没有把投影方向解释为原始底数的实际共同阶。
Inputs still missing for the target: 实际模幂重新施加后需新的全阶估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查这两个 D 的真实 signed gcd。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-55
Lane / sub-task / target: A / 任意方向数据的 Hasse 能力界 / D-ARITH
Headline (one sentence): 奇阶扭点上所有多项式的加权重数与总次数之最佳比值，由平方和和有限二项式测试控制在最优的 √2 倍之内。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): DEGREE.md (D1)–(D2)。上端的 √2 在 m=3^j 的任意规模都有取等族，且其中 V=1/2。
Hypotheses / conditions (verbatim): 任意有限个互不相交的复奇阶原生轨道，权非负，P 遍历非常数有理系数二元多项式，费用按清除单项式后的总次数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-53 的消元、稳定子和扭点共轭证明。
Proof location (section numbers of this report): DEGREE.md §§1.1–1.4。
Most fragile step: 上界的 m² 重数来自消元前 2m 列；下界只按维数求有理解，未要求整数点非零或小系数。
Numerical checks done (what, code location, result): code/degree.py 对五个幂尺度检查平方根取等、所有可竞争的二项式和精度下界。
What this does NOT show: 不控制改用准确绝对值计费的方法，不把取等族当作真实 primes。
Inputs still missing for the target: 真实求值必要的抵消或方向信息。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 比较实际求值的最优量与 signed gcd。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-56
Lane / sub-task / target: A / primitive evaluation / D-ARITH
Headline (one sentence): 扭点重数约束下的最小正整数求值经饱和后恰为各原生 signed gcd 或各方向 gcd 的指定幂乘积。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 固定奇 D>1，Y≥5，在同一 D 的任意格子或各条原生方向指定任意非负整数重数。满足全部消失条件的 P∈Z[X,Y₁] 在 (3,5) 处的正值最小元满足 (D3)、(D4)。
Hypotheses / conditions (verbatim): 无另加假设，次数、系数和支撑均无限制。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-14, P-NTAIL-55，整除与变量换元见本证。
Proof location (section numbers of this report): DEGREE.md §§2–2.2
Most fragile step: Laurent 清分母只动 3,5。不同原生轨道在 p∤2D 的唯一性及整幂提升都不可省。
Numerical checks done (what, code location, result): code/value.py 逐格检查 D=3,5,…,67，748 格，5608 轨道，6 格在饱和时改变。
What this does NOT show: 没有给无界 D 的抵消强度。只关乎两阶，未对任何先前 targets 或 P-z0、P-proj 作限制。
Inputs still missing for the target: 在全部 D 上够强的有效原生 gcd 联合界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 从等阶方向的两关系表示寻求统一的求值抵消。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-57
Lane / sub-task / target: A / signed mixed powers / D-ARITH
Headline (one sentence): 两个次数障碍样本所在的整格都可显式取到 1，核验了两条混合幂上 29 组 Bézout 恒等式。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): D=15·t^(k−1)，t=3,k=1..17 或 t=5,k=1..12，gcd(Φ_D(−3),Φ_D(5)) 仅分别在 k=4,9,12 和 k=3 非平凡，值 811,196831,5314411 和 751。
Hypotheses / conditions (verbatim): 整数直接计算，未限制 p 的大小；惰性等阶取 15|D。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-14,21,53,56；fibrekit 8f548b4f0b8222cc48808a6609aefc6d57b082e7。
Proof location (section numbers of this report): DEGREE.md §3
Most fragile step: 只存 U,V 短指纹，不得以模等式替代原整数等式。
Numerical checks done (what, code location, result): code/bezout.cpp 求并核验所有 U,V。code/bezout_check.py 以八次式验 29 行和小 15 行完整整数，3 组与 P-NTAIL-21 对照。
What this does NOT show: 未得到未算层或异阶约束。与全部固定及先前 targets 无关，未利用投影。
Inputs still missing for the target: 跨层的非平凡公因子统一上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 研究缺少 Bézout 抵消时的两条短关系。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-58
Lane / sub-task / target: A / relations in a primitive cell / D-ARITH
Headline (one sentence): 两个基向量的二项式 gcd 经饱和后等于任意分辨率下整组原生方向的素幂乘积。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): D>1 奇，d|D，(u,v,d)=1，任取符号；(D5) 按模 d 单位倍方向无重叠地分解 J_D(Y)。可选其中一个关系值的 log₂ 严格小于 1+3.03D/√d，另一只须取余。
Hypotheses / conditions (verbatim): Y 为整数且 ≥5。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-14,56。
Proof location (section numbers of this report): DEGREE.md §4
Most fragile step: 先滤除低阶，再由同指数核与模 p 单位根唯一提升保留全部赋值，不能只数根。
Numerical checks done (what, code location, result): code/value.py 核验 D=3..67 奇数的全部 d|D、符号及方向，6900 个截面。
What this does NOT show: 没有把每条方向 O(√D) 相加后当成节省。纯阶算术，对所有固定及先前 targets 相同。
Inputs still missing for the target: 跨方向的统一算术节省。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在三幂层用低分辨率截面计算尚未覆盖的原生部分。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-59
Lane / sub-task / target: A / Aurifeuillian signed factors / D-ARITH
Headline (one sentence): 每一层的惰性完整原生商与等阶 gcd 由三个至多半长的 signed 因子给出。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): k≥1，n=3^(k−1)，A_j=3^n+1+j·3^((n+1)/2)。T_j 为 j=±1 时与 25^(3n)−1 的 gcd、j=0 时与 Φ_{3^k}(25) 的 gcd。Q_k^−=(T_{−1}T_1T_0)^−，g_k^−=gcd(T_{−1}T_1,Φ_{3^k}(25))^−。
Hypotheses / conditions (verbatim): 无新增假设，惰性部分保留赋值。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-02,10,14。
Proof location (section numbers of this report): TOWER_DATA.md §§5–5.2
Most fragile step: h<3^k 时要单独取 X+1 分量。两个内部分支仍可能含分裂素因子。
Numerical checks done (what, code location, result): code/split21.cpp 3630 个取余测试，k=1..15 全部 45 行直接与 F_j 比，连同 k=19,j=−1 共 46 行由 code/split_check.py 与 Q_k 对照。
What this does NOT show: 没有给出大于已算范围的无穷大小估计或所有分裂者。原生整除与 targets、P-z0、P-proj 无关。
Inputs still missing for the target: 需把所有有效中段和各 top 的费用一起约束。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用完整三个整数验证第 21 层的惰性部分。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-60
Lane / sub-task / target: A / adaptive union criterion / D-CRIT
Headline (one sentence): 条件在最终避开指定子族的路径上，可以由真实二阶费用和活动轮数反推其 Haar 未覆盖比例。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): 有限独立均匀乘积的可变次序决策树，用 R01/S1 正部核，每路径至多 R≥1 个活动轮。B 是全部真实并集的期望二阶价格，B* 按含子族的轮计。若 B*≤1−c，0<c≤1，则 μ(C)≥c(1−min(1/2,√(B/(cR))))^R，c 可直接取 s=P(C)>0。
Hypotheses / conditions (verbatim): 每个节点下一批坐标和 0<δ≤1/2 只由已见坐标、全部既定输入或独立种子决定，事件在最后所需坐标揭示时加入。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): W4-R01-S1 §§2–3 8f548b4f0b8222cc48808a6609aefc6d57b082e7 的概率核，证明自足。
Proof location (section numbers of this report): UNION.md §§1–1.1,3
Most fragile step: 求和在真实路径上，补零后对条件于 C 的终端法与位置共同用凹性。
Numerical checks done (what, code location, result): code/union_barrier.py 75 个达到 s 版等号的乘积例、64 棵逐点枚举的自适应树，精确有理通过。
What this does NOT show: 未假定低位无偏，未把投影认作截面。不给一般集合的充分避点结论。
Inputs still missing for the target: 要用来反证特定次序，需有极小 Haar 补集和活动轮数上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 将它用于 P-NTAIL-03 的真实支撑。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-61
Lane / sub-task / target: A / adaptive digit schedules / D-CRIT
Headline (one sentence): 先读全部第一位的整类决策树即便用真实并集和真实自适应概率，二阶价格也能被固定目标强制超过 1。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): 对每个整数 b₀≥0，限制每路径从第一轴第二三进位起的 q≥4097 第一位至多占 b₀ 轮，存在全 p>10^7、全非零固定 targets、c=00 的面板使所有这类树 B>0.044。再要求 p₀=10619071 的三位先读，则有同样全尾全非零构造使 B>1。含旧集时两轴第一三进位均先读也有 c=10 使 B>1。
Hypotheses / conditions (verbatim): UNION.md §1 真实正部核和精确并集。数字从低到高、末轮归属，各路径可自适应批次与 δ。三个范围与显式 y、V_y 如 §2。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-03,60；fibrekit 8f548b4f0b8222cc48808a6609aefc6d57b082e7。
Proof location (section numbers of this report): UNION.md §§2–3
Most fragile step: 同一个贪心 target 向量先固定，树后选。用早期事件的价格下界时禁止把混合轮重复扣除。
Numerical checks done (what, code location, result): code/union_barrier.py 检验 p₀ 素性、两阶、符号和完整小树。P-NTAIL-03 提供有效调和和，不是实际枚举超大端点。
What this does NOT show: 不反证任何真实的 (N)、原 T、正部费用或无该次序限制的策略。
Inputs still missing for the target: 按素数大小或更精细次序的全尾上界仍未证。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 若使用不同次序，检验每个实际低位历史上剩余的活动轮数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-62
Lane / sub-task / target: A / adaptive multi-scale lower bound / D-CRIT
Headline (one sentence): 按路径计算多个截断同时触及的坐标后，可用一个和式限制完整并集的二阶价格。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): 在 P-NTAIL-60 的树上，任意预定坐标投影 S 和 S-事件 E 满足 (M1)。嵌套投影 S_j，μ(E_j)≤exp(−2^(j−2))，C⊂∩E_j，P(C)≥s>2·2^(−2^(j₀−4)) 时，存在 C 中路径 ∑4^j/N_j≤192B/(s−2·2^(−2^(j₀−4)))。
Hypotheses / conditions (verbatim): 4≤j₀≤j≤J，N_j 按路径为触及 S_j 的活动轮数，详 SCALES.md §1。树的读取量及 δ 可随已读状态变化。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-60。
Proof location (section numbers of this report): SCALES.md §§1–1.2
Most fragile step: 比较法对新投影取均匀后仍用其余坐标的条件核，零边际须补定义；每路径用同时的嵌套加权，不把分开的费用直接相加。
Numerical checks done (what, code location, result): code/scales.py 枚举 16 棵树各 5 个投影，47952 个终点；另 225 组有理数多尺度核验。
What this does NOT show: 未把任何一次 lift 当投影估计，未推断给定树一定有足够好的路径。
Inputs still missing for the target: 对真实算术投影构造足够小的 Haar 余集。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 给出让 ∑4^j/N_j 在每条路径都大的真实面板。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-63
Lane / sub-task / target: A / batched primary schedules / D-CRIT
Headline (one sentence): 即便一次可以读完整 primary 块，按大小过度合并成批也会在多个尺度上必然超支。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): 取 X_j=3^((3^(2^j))^2)，只读取 q^a≤X_j 的投影所触及活动轮为 N_j。SCALES.md §2 表中四种真实面板若通过门槛，至少有一条避开指定子族的路径满足 ∑4^j/N_j 分别 <9、<1920、≤384·13791²、≤384·10619070²。任意固定 K≥1 的逐路径 N_j≤K·4^j·(j+1) 类可取 J=(j₀+1)3^(KA) 排除，A 为相应数字。
Hypotheses / conditions (verbatim): P-NTAIL-60 的核和可变次序。第 1 行无额外次序限制，另三行保留 SCALES.md §2 表中的一个早期事件。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-60,61,62。对数质量的证明自足。
Proof location (section numbers of this report): SCALES.md §§2–2.2
Most fragile step: 所有截断须用同一套非行依赖 targets，套 (M2) 时先留出清楚的 P(C) 下界。
Numerical checks done (what, code location, result): code/scales.py 核查 621 个小奇素数的有理乘积、W(Q) 和 M2 门槛，P-NTAIL-62 的真树检验。超大面板以算法指定。
What this does NOT show: 未排除逐素数原 schedule C，不否定 (N)，不声称正部核的实际坏质量超过 1。
Inputs still missing for the target: 未有全尾上界，仍缺原生阶的强算术。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把每个尺度必需的支撑密度比与其它方案的上界放在同一历史下比较。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-64
Lane / sub-task / target: A / valuation distribution / D-ARITH
Headline (one sentence): 随机选择一个坐标或两轴差的赋值，可同时移走任意给定光滑支撑上的全部零目标而保留显式 Haar 质量。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): S 有 s≥1 个奇素数，L=∏ℓ^K，K≥1，所有周期整除 L。四个分布均满足 (V1)–(V2)，取 (V3) 则 ν(E₀)<0.21，μ(E₀^c)>0.79/Λ，固定 s≥2 时 log Λ 至多为 (32sK^(1−1/s)+1) log rad L。
Hypotheses / conditions (verbatim): 全部 parity、任意有限惰性面板、任意固定 targets。ν 是该面板初始法，未断言对条件截面成立。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-26 和本文 signed argument；fibrekit 8f548b4f0b8222cc48808a6609aefc6d57b082e7。
Proof location (section numbers of this report): SHIFTS.md §§1–1.2
Most fragile step: (V4) 通过每个 ℓ 的准确赋值锁定，不能漏掉零目标整线；不同 g 同一个 r 时共用一个 cyclotomic 整数。
Numerical checks done (what, code location, result): code/shifts.py 对 D≤125、p≤10000 检查 544 组分布、全部四类，433 组在符号筛前为正。另验 128 个除数和、幂和与密度上界。
What this does NOT show: 未将初始测度的好性质搬给任意先前状态。ν 可能在低位高度偏向非零目标。
Inputs still missing for the target: 低阶非零目标仍要与该分布联立。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 以同一测度同时控制高阶非零目标的全部实数值。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-65
Lane / sub-task / target: A / nonzero compression on arbitrary smooth support / D-ARITH
Headline (one sentence): 同一初始分布可把全部零目标和所有高阶非零目标的合计压到一半以下。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): P-NTAIL-64 的 S,K 和任意 Z_s(K,M)<1/4。X=(40·6^sΛ)^12。每个分布均有 ν(全部事件并)<ν(非零目标且 hg<X 的事件并)+1/2。凡 D|L 且 D≥X 的任意惰性面板在所有类、任意固定 targets 下有共同避点，Haar 余量 >1/(2Λ)。
Hypotheses / conditions (verbatim): K,M≥1。补进低阶零目标也允许。所有先前 targets 若要纳入，必须在同一面板和同一 ν 中计入。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-20,37,63,64。
Proof location (section numbers of this report): SHIFTS.md §§2–2.2
Most fragile step: 全环面非零界经一次 Λ 转移，低位非零目标不可在另一个小 K 的分布下估算再拼合。
Numerical checks done (what, code location, result): code/shifts.py 对 234 个实际素数的全部陪集对查交点和计数，16 组 (s,K) 算 M、B，p=7,c=00,z=6 检验局限。
What this does NOT show: 跨宽窗口的正结果没有解决低阶非零目标，也没有证明 T。
Inputs still missing for the target: 需要不损失高位自由度的共同前缀分布，或新的全阶算术。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 精确刻画向一条轴或对角线集中时的必要算术输入。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-66
Lane / sub-task / target: A / exact gcd oracle / D-ARITH
Headline (one sentence): 对所有 3^k,k≥2，完整 g_k 中的 e₊ 可由九个较小方向 gcd 互素相乘得到。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): m=3^(k−2)，U=3^m，W=5^m，M₊=U^6+U³+1。e₊=gcd(M₊,W^12+W^6+1)=∏_a gcd(M₊,N_a)，N_a 是 TOWER_DATA.md §6 的九项。g_k=t₋₁t₁e₊。
Hypotheses / conditions (verbatim): k≥2，全部为整数 gcd，包含分裂者，保留重数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-10,58,59。
Proof location (section numbers of this report): TOWER_DATA.md §6
Most fragile step: 不能从模 p 的九类划分直接断言保存全部 p 幂。每个 p^b 上的九次与十八次根均需唯一提升。
Numerical checks done (what, code location, result): code/ninth.cpp、code/ninth_check.py 核 9960 组人工整数（含 19^7），117 个 k=2..14 的真实分支，另 k=18 标签 47。
What this does NOT show: 未计算任意 k 的数值，不从有限计算推出一般互素，e₊ 本身不计入惰性质量。
Inputs still missing for the target: 要获得 g₂₁ 还须新层的全部九个 gcd 和两个 t。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按单项资源约束计算第 21 层的等阶 gcd。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-67
Lane / sub-task / target: A / simultaneous low traces / D-ARITH
Headline (one sentence): 同一组 39 个真实旧素数的非零目标同时盖住横轴、纵轴、对角线的三个单位柱集。
Claim type: FINITE COMPUTATION
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): (W1) 三个柱集之并被同一并集覆盖，(0,0),(1,8) 同时在并集外。
Hypotheses / conditions (verbatim): c_par=00，中心化坐标 A=2a,B=2b，素数和 z 见 code/receipts/traces.csv。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 8f548b4f0b8222cc48808a6609aefc6d57b082e7 fibrekit；P-NTAIL-64 的分布说明用途。
Proof location (section numbers of this report): TRACES.md §§1–1.1
Most fragile step: p=19 的两项共用 z=17；自由坐标须在每个相应周期上消失。
Numerical checks done (what, code location, result): code/trace_cover.py，39 个素数、21600+18+2 个单位类全过，并核对两个避点。
What this does NOT show: 不覆盖完整平面，未反驳 (N)。
Inputs still missing for the target: 需要对不在三个柱集内的低位保留避点和足够大的概率。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 核查四种分布及其混合在真实并集二阶矩中的损失。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-68
Lane / sub-task / target: A / adaptive union bound / D-CRIT
Headline (one sentence): 任意参考分布下可用实际双轮命中补足二阶费用的下界。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): B≥1−2^R ν(C)+ν(E)^2/[4^R(1+R)]，C 避开全部，E 至少命中两轮。
Hypotheses / conditions (verbatim): 任意有限树，参考 ν 用真实条件核，R 界每条路径的活动轮数，失真参数 0<δ≤1/2，事件按读完所需坐标时归轮。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 8f548b4f0b8222cc48808a6609aefc6d57b082e7 R01/S1 §3 的核定义，P-NTAIL-60。
Proof location (section numbers of this report): TRACES.md §2
Most fragile step: P 删掉整个坏侧时仍要将误差计入，子节点递推沿 P 平均。
Numerical checks done (what, code location, result): code/trace_bound.py 的 27342 个精确核参数及 §3 的实际面板。
What this does NOT show: 不提供一般 T 的上界。
Inputs still missing for the target: 要构造另一个参考分布，须在低位保留足够的未命中质量。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 代入联合柱集。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-69
Lane / sub-task / target: A / deep shifts / D-CRIT
Headline (one sentence): 对四种随机赋值法的任意混合，存在真实 40 素数面板迫使分开 (W3) 的二阶判据超过 1。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): 在 (W4) 下含 P-NTAIL-67 的任意面板都有 B>1；用 V3 选 M 时也有 39 旧加 1 新以及全旧加 1 新的实例。
Hypotheses / conditions (verbatim): c_par=00；W1 固定 targets；真实条件参考分布取 P-NTAIL-64 四种或混合；允许自适应树，只有三对素数各自必须分在不同轮；其余条件同 P-NTAIL-68。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-64–65、67–68，真实阶由 Φ_{3^k}(−3) 的初等同余给出。
Proof location (section numbers of this report): TRACES.md §§3–3.3
Most fragile step: 双轮命中取并后与树无关；强制实际 K 大，不依赖虚设高位。
Numerical checks done (what, code location, result): code/trace_bound.py 核对三个互素支撑对、全部指定单位点、二进门槛与小层构造，未生成大层整数。
What this does NOT show: 不排除 Haar、直接用正部、不同斜率或保留小概率余集。
Inputs still missing for the target: 仍缺能处理任意低位的统一角度估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 考察低位不退化的斜率来源与算术代价。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-70
Lane / sub-task / target: A / trace obstruction and reciprocal sums / D-ARITH
Headline (one sentence): 固定有限周期支撑时，远尾上固定一轴法等价于对应单轴倒数和收敛，有限曲线版本有显式必要界。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): (I1) 的向上阈值强制覆盖，§2 两句等价；任意 b 条预定的曲线作为统一候选域须满足 (I3)。
Hypotheses / conditions (verbatim): S 是 s≥1 个奇素数的有限集；各 n>N≥1 仅含 S 的因子且有有限重数；每 p 在该曲线上仅依赖 u mod n_p。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 8f548b4f0b8222cc48808a6609aefc6d57b082e7 fibrekit 定义；P-NTAIL-50、67 为方法背景。
Proof location (section numbers of this report): TILING.md §§1–3
Most fragile step: 取整后同 q 的质量须在某个有限部分达到 1，不可只用无穷极限等号。
Numerical checks done (what, code location, result): code/trace_tiling.py 核对 250 组形式数据及 8 个不同的真素数同时覆盖两个参数族。
What this does NOT show: 没有证明 (I2) 发散，也没有声称这些曲线的覆盖推出 (N) 假。
Inputs still missing for the target: 需要排除大规模光滑共同阶集中，或用斜率数随面板增长的二维方案。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验全体原始方向上的赋值核和非零低位的价格。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-71
Lane / sub-task / target: A / multiplicative diagonal envelope / D-ARITH
Headline (one sentence): 按低位素数幂乘性分解的对角包络有有限维精确对偶。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): (Z2) 的最小价格不小于 (Z3)，所有局部指数均被正权使用时，对偶可取等；(Z4) 允许指数断档。
Hypotheses / conditions (verbatim): 固定 q，有限指数直积，C 的 L 矩阵，价格表在整个直积的非负向量上有效，代理表任意正，逐行下权如 §2。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-05 的 (E6)；8f548b4f0b8222cc48808a6609aefc6d57b082e7 R01/S1 (9)。
Proof location (section numbers of this report): SEPARABLE.md §§1–2.4
Most fragile step: 用局部最大向量的张量积证明必要性，按实际边际作几何平均而不假设独立。
Numerical checks done (what, code location, result): code/diagonal_check.py 核对 305 个矩阵元、20 组取等式、(10000,500000] 两次原生筛选及下权。
What this does NOT show: 未声称所有可用于 (9) 的对角界都可写成单个乘积，未声称数值选择已经最优。
Inputs still missing for the target: 需要实际等阶后段的有序对控制，保留整阶之间的稀疏性。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按不交窗口检验 (Z3) 能否越过原 T 的 0.044。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-72
Lane / sub-task / target: A / 真实等阶对角下界 / D-ARITH
Headline (one sentence): 四个不交窗口的 (Z3) 总下界超过 0.0452。
Claim type: FINITE COMPUTATION
Polarity: NEUTRAL
Exact statement(s): 10^7<p≤10^11 的惰性素数，P⁺((p−1)/2)≤4000 且 h=g，共 61940779 个，逐窗逐轮 (Z3) 取整和为 45203722545349957×10^(−18)，其中 q>31 为 44769162460821189×10^(−18)。
Hypotheses / conditions (verbatim): 原 schedule C，四窗边界 10^7、10^10、3·10^10、6·10^10、10^11，(Z6) 及 §3 下取整方案。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-71；8f548b4f0 的 wave4/tools/fibrekit.py。
Proof location (section numbers of this report): SEPARABLE.md §§3、4.1，code/diagonal.cpp、code/diagonal_check.py。
Most fragile step: 边际统一用同一组下权，负的平方根交叉项向下，分母乘积向上。
Numerical checks done (what, code location, result): 四窗 2058702134 个惰性素数，光滑筛留 119286758，实取 61940779。小样对照 fibrekit，摘要 code/receipts/diagonal.txt。
What this does NOT show: 大窗不是另一套独立枚举，数字也不是 B_V。
Inputs still missing for the target: 非分离的尾部上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把 q≤31 全部去掉再与门槛比较。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-73
Lane / sub-task / target: A / 原 schedule C 下的乘性对角法 / D-ARITH
Headline (one sentence): 即使 q≤31 免费，所有逐素因子分离的普适对角表都过不了 T。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): 原顺序、原 schedule C、1/H，(Z2) 在含 0 和实测局部指数的有限直积上对所有 z≥0 成立。对 P-NTAIL-72 的 q>31 子集用此价格求和，任意各窗各轮最优选择及其凸组合也至少为 0.044769162460821189。
Hypotheses / conditions (verbatim): 须按 (Z2) 的分离对角上界计费，允许免除四窗间交叉及其它全部素数，不允许把每一窗再分成更小块独立优化。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-05、71、72。
Proof location (section numbers of this report): SEPARABLE.md §4.2。
Most fragile step: (Z2) 要求对完整直积支配；实测价格下界和真实 (9) 下界不同。
Numerical checks done (what, code location, result): 四窗最后三段的精确整数和 44769162460821189 超过 44·10^15。
What this does NOT show: 没有反驳原 T、非乘性权重或按实际支撑优化。
Inputs still missing for the target: 保留低素因子间依赖关系的无穷估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用整除累加直接比较该组真等阶的实际有序费用。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-74
Lane / sub-task / target: A / 固定低位后的真实分布 / D-ARITH
Headline (one sentence): 给定旧避点后仍可逐个固定 U，精确计算整条零线的质量。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 在 EXTENSION.md (J1) 的任一中心，以 (J2) 的分布给出保持旧点的 CRT lift，Haar 密度比满足 (J3)。对任何允许单位 U，零目标在符号合格且 r|g 时取 (J4)，否则为 0。
Hypotheses / conditions (verbatim): 任意 parity、旧新两互异有限惰性面板 O,W（不交且 W 非空）、全部固定 targets；旧点避 O，a≥1、b≥0、u₀ 为模 L 单位，满足 (J1)，所有 M_q 正整数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-26、64；8f548b4f0 的 fibrekit.py。
Proof location (section numbers of this report): EXTENSION.md §1，code/extension.py。
Most fragile step: 条件化后 U 模 r 未必均匀，要用 T′ 的剩余单位在固定 U 时仍均匀。
Numerical checks done (what, code location, result): 650 组全部余数、2110 次固定 U 核对，通过含 12 个 r=1 样本。
What this does NOT show: r=1 尚不能免费略去，分布也不能重置低位。
Inputs still missing for the target: 控制所有阶且在层间保持余数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对高阶用真实比值的 cyclotomic 整数合计。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-75
Lane / sub-task / target: A / 任意旧避点上高阶延拓 / D-ARITH
Headline (one sentence): 满足 (J5) 的高阶面板能从指定低位点延拓，极小覆盖的任意切分必须违反这一间隔。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): §1 条件下，若各 p∈W 有 3^X≤D_p≤3^Y，(J5) 成立，则存在保持原点的 lift，(J2) 中幸存率>3/4。按 H_* 取默认中心可逐层迭代，极小覆盖任意非空子集满足 (J7)。
Hypotheses / conditions (verbatim): 1≤X≤Y，s=ω(R)，C=max(a,b)。X≥24(4+3s+log₃((a,R)φ(L)L₂))，且 s=1 时 X≥512C(1+log(Y/X))，s≥2 时 X^s≥512^s C Y^(s−1)。默认 C 换成 H_*=max(L₁,L₂) 时免第一条。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-74、65、20。
Proof location (section numbers of this report): EXTENSION.md §§2–3。
Most fragile step: 按 r 对全部 D 一次聚合，积分盒子在右上角取最小值，非零在全域用一次 (J3)。
Numerical checks done (what, code location, result): code/extension.py，108 组有理单纯形及 s=2..60 常数通过，s=2、H_*≤15、X=2^42、Y=2^60 代入。
What this does NOT show: 没有得到相邻阶间的递归，未排除无大空档的极小覆盖。
Inputs still missing for the target: 大中心高度 C 对零目标的代价。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在两素数支撑上考察共享模数多时能否降低间隔成本。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-76
Lane / sub-task / target: A / 等阶面板的实际费用 / D-ARITH
Headline (one sentence): 含跨窗双向项的真实 (9) 小于 0.001945，乘性对角价格至少是其 23.24 倍。
Claim type: FINITE COMPUTATION
Polarity: NEUTRAL
Exact statement(s): P-NTAIL-72 的 61940779 个素数共 7445439379919 个同轮有序项含自配对，B 在 [1944942352259824,1944942394429235]·10^(−18)，去掉 q≤31 仍有价格比大于 23.3。
Hypotheses / conditions (verbatim): 10^7<p≤10^11 惰性，P⁺((p−1)/2)≤4000，h=g，原 schedule C 与 1/H。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-05、40、72、73；8f548b4f0 的 fibrekit.py。
Proof location (section numbers of this report): EQPRICE.md §§1–3，code/diagonal.cpp、code/eqenergy.cpp、code/eqenergy.py。
Most fragile step: 不同窗口同一约数行必须保留同一累和，向上 w 的下界须补偿相对误差。
Numerical checks done (what, code location, result): 四窗分别复筛，549 轮的逐窗数目相合，1279024120 个完整登记项；3 个小窗由 fibrekit 核 250982 个有序项。
What this does NOT show: 不能对未筛选的面板沿用上界，未否定 T。
Inputs still missing for the target: 其它素数的实际原生阶分布。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 保留正定核内低位支撑的交叉结构。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-77
Lane / sub-task / target: A / 非负平方和与两轴支撑 / D-ARITH
Headline (one sentence): (K2) 逐项夹在原 (9) 与 (E3) 之间，只在低位 3 的异轴交叉修正 inflation。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 用 (K1) 的 J、M 及长轴方向，(K2) 给非负 Gram 核，(K3) 含自配对和异素数两方向。(K4) 未修正局部核半正定当且仅当 δℓ≤(1−1/√ℓ)²（所用 u₀>1 范围）；原 schedule C 只有 ℓ=3 需要修正，系数 5627/5000 足够。
Hypotheses / conditions (verbatim): 任意有限奇阶对，D>1，原 schedule C，按 1/H 计费。逐端最优性仅限 §1.1 的形式同方向放宽，局部下限仅限固定 (K5) 其它系数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-05、14、51；8f548b4f0 的 R01/S1 §§2–5。
Proof location (section numbers of this report): COMPRESS.md §§1–2，code/compress.py。
Most fragile step: 低位的交叉折扣不由两轴 gcd 自动决定；(K6) 四状态判别及 (K7) 高幂增量均必需。
Numerical checks done (what, code location, result): 9072 个局部项，13863 个真实有序项和 40000 个形式有序项，整数平方或四次方逐对核验。
What this does NOT show: 没有证明原 (9) 本身正定，也没有给无穷的实际阶重数估计。
Inputs still missing for the target: 用相同前缀及 (K9) 对剩余算术输入的有效上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 复核 4 亿窗并更新 signed gcd 门槛。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-78
Lane / sub-task / target: A / 同阶增量的单底数同余 / D-ARITH
Headline (one sentence): 用较小奇数候选的一次单底数模幂上界同一轴的整个均方增量。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 对 Y=400000000，所有整数 Y≤Z₀<Z，有 (F4)、(F5)，允许候选为合数。
Hypotheses / conditions (verbatim): 按 (A1)–(A4) 套 II 与六段 b 取 (A10)，(F2) 的截断始终从同一 Y 开始。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-45、46，8f548b4f0 的 R01/S1 §§2–5。
Proof location (section numbers of this report): EARLIER.md §1。
Most fragile step: 同阶前项的额外 inflation 可由 t 中不整除 n 的低位因子控制；两个方向都在新原子中计费。
Numerical checks done (what, code location, result): code/earlier.py 在六窗核实前项包含和输出格，P-NTAIL-80。
What this does NOT show: 不是从整数 t 的相异性单独推出均方界。
Inputs still missing for the target: 新整数同余和的全范围估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在极大 k 时控制 (F2) 中幸存 t 的个数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-79
Lane / sub-task / target: A / 单底数同余和 / N-COND
Headline (one sentence): 一个按素数值截断的正算术和上界足以推出 (N)。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): S₁ 推出 (N)；另有 §2 独立写出的较宽同余测试与二十亿以后增量假设。
Hypotheses / conditions (verbatim): 取 Y=400000000，按 (F1)–(F3) 的整数、权重和 a₁(t)=1，对每个整数 Z>Y 均有 ℒ₁(Z)≤29/125。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-45–47、78，8f548b4f0 的 R01/S1 §§2–5。
Proof location (section numbers of this report): EARLIER.md §§1–2。
Most fragile step: A12 用整份历史的真实概率，保留零线；平方差额的旧端不能被删去。
Numerical checks done (what, code location, result): P-NTAIL-80 给 Z=2·10^9 时 ℒ₁≤0.037459767794305。
What this does NOT show: 未证明 S₁，不作为现有标准猜想，也没有推出原 T。
Inputs still missing for the target: 从有效数论估计而非单个截断证明 S₁。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 同时估计大指数及短阶的同余。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-80
Lane / sub-task / target: A / 单底数算术筛的测试 / D-ARITH
Headline (one sentence): 二十亿窗中两种同余价都低于 0.232，纯奇数候选已超过 33.95。
Claim type: FINITE COMPUTATION
Polarity: NEUTRAL
Exact statement(s): (4·10^8,2·10^9] 共 38443908 个惰性素数，ℒ₁≤0.037459767794305，ℒ₂≤0.103241419648360，ℒodd≥33.954684949027379。
Hypotheses / conditions (verbatim): Y=400000000，Z=2000000000，各列定义见 (F1)–(F3) 和 EARLIER.md §3。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-47、78。
Proof location (section numbers of this report): EARLIER.md §3 与 code/earlier.cpp、code/earlier.py。
Most fragile step: Cq 大素数分段必须夹住整个段，(A5) 的外因子 2 不能遗漏。
Numerical checks done (what, code location, result): 六小窗逐格相同；正式 76872057 轴项，101892424 个模幂候选，两个条件各通过 836593、1242742 个。
What this does NOT show: 不能把窗口内的比例当作尾部的渐近。
Inputs still missing for the target: 所有更大 p 的总和。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用 (F5) 直接检验超过 2·10^9 的新增量。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-81
Lane / sub-task / target: A / 正核的真实前缀 / D-ARITH
Headline (one sentence): 四亿窗的 (K9) 不超过 0.003949149956599461，M=200001 的 (K11) 至多 0.00000012836274552325。
Claim type: FINITE COMPUTATION
Polarity: NEUTRAL
Exact statement(s): (10^7,400000000] 全部惰性素数的 (K9) 在 [0.003949149828786818,0.003949149956599461] 内，另核所有 p>400000000 且 D≤200001 与该窗的 8794 个同轮交叉输入。
Hypotheses / conditions (verbatim): 按原 schedule C 和 P-NTAIL-77 取价，(H1)–(H3) 中 Y=400000000。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-05、13、14、77。
Proof location (section numbers of this report): COMPRESS.md §§3、5 及 code/compress.cpp、code/compress_check.py、code/linear.cpp、code/linear.py。
Most fragile step: 有序与无序的 2 倍及异轴的 3 inflation 修正。
Numerical checks done (what, code location, result): 六个小窗逐桶核对正核，四窗核 203 个阶对的线性价，10336320 个素数和 5499549927 个无序异素数对的桶与先前逐项输出相符。
What this does NOT show: 没有给出未截断的 (K9) 上界。
Inputs still missing for the target: 所有更高 D 的原生计数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 扩大 (K11) 的完整 D 检验，核算后续交叉。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-82
Lane / sub-task / target: A / signed gcd 与正平方和 / D-ARITH
Headline (one sentence): 一条无需分解大 gcd 的显式算术不等式 (K12) 足以推出 T。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): (K12) 推 T；(K13) 也足够。用完整历史的真实并集范数时，(K13) 的 0.0223779 可以在只求 (N) 的结论中换成 0.0249。
Hypotheses / conditions (verbatim): 取 Y=400000000，用 (H1)–(H3)、(K1)、(K9)、(K11) 的定义，对每个正整数 M 都有 𝒫(M)≤0.04120915。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-04、05、13–15、77、81，8f548b4f0 的 R01/S1 §§2–5、10。
Proof location (section numbers of this report): COMPRESS.md §4。
Most fragile step: 只在 (K9) 或同一真实 L² 直和上取 Cauchy，(9) 本身不是正核；线性价两个方向都要。
Numerical checks done (what, code location, result): code/linear.py 证 (K13) 的上端 0.043999989779340，真实范数的 0.0249 版本上端 0.044392751832194；P-NTAIL-81 的非空输入。
What this does NOT show: 未证明 (K12)；未声称由 0.0249 版本推出 T。
Inputs still missing for the target: 对未截断的 signed gcd 平方和给有效估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验用真实原生方向能否再削减非等阶项。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-83
Lane / sub-task / target: A / Hasse 插值的非零求值 / D-ARITH
Headline (one sentence): 用整个 P[2]P 的 Sylvester 子式保持相异根数，低重数时共同幂的门槛可由平方降到 B log B。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (R4) 下存在保留所有奇阶扭点重数、加权次数至多翻倍、范数至多 2^(3B)H 的非零求值替换；实际 9、25 上 (R6) 推出 (R7)。
Hypotheses / conditions (verbatim): x,y 为绝对值至少 2 且绝对值乘法独立的整数，非零 P 总次数≤B、系数一范数 H，|x|^L>(18B²H²)^(6B)；应用中素数集互不相交并满足 §2 的两个模幂条件，max x_i≤E min x_i、L≥5000 B·65E log₂(2B)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-23、48。
Proof location (section numbers of this report): RANK_LIFT.md §§1–3。
Most fragile step: P 与 [2]P 可以有公因子，必须用最大非零秩子式和相异根数，不可断言满秩。
Numerical checks done (what, code location, result): code/rank_lift.py 30 个低点秩下降、10 个高点秩保持、3 个需选择性替换的乘积、32 组常数通过。
What this does NOT show: 不能忽略 m_* 或对所有不同 L 直接合成一个平方和。
Inputs still missing for the target: 允许高角精度的共同幂分组与全尾估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按 x_i 的指数区间分箱保留强平方和。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-84
Lane / sub-task / target: A / 多精度原生方向 / D-ARITH
Headline (one sentence): 在固定素数支撑上，全部方向均方的精度可取任意固定小于 1/2 的指数，并保留 K⁻² 余量。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (U4) 推 (U5)，允许每个 D 将不同素数分到不同精度 d；全方向可到 D^((1−1/m)/2)，单方向可到 D^(2(1−1/m)/3)。
Hypotheses / conditions (verbatim): S 为 s≥1 个奇素数组成的有限集，m≥2 为整数，K≥(32ms)² 为整数，组 i 内惰性素数的联合阶均为 D_i、支撑在 S，方向 θ_p(d_i) 相同，各组不交，对所有 D 有 Σ_{D_i=D}d_i³≤(4/3)^s D^(2−2/m)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-26、48、50、83。
Proof location (section numbers of this report): PRECISION.md §1。
Most fragile step: 必须在取 L 以后保留它再按 x_i 分组；不能对同一素数重复收取 Hasse 重数。
Numerical checks done (what, code location, result): code/rank_angles.py 核 144 组起点，真实门槛处 40 个下标、120 个深度、76 个分组的整数界。
What this does NOT show: 单方向的较高精度不同时适用于所有方向。
Inputs still missing for the target: 完整轮间配合及未受精度控制的部分。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用不交停止柱集把立方预算转成自适应投影。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-85
Lane / sub-task / target: A / 原始停止方向与真实零线 / D-ARITH
Headline (one sentence): (U5) 给出按方向自适应停下乃至事后选取较浅精度时的二阶上界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (U8) 保留常数，(U9) 允许事后最大值，(U10) 给另有边际密度比与每轮阶数节省时的全交叉估计。
Hypotheses / conditions (verbatim): P-NTAIL-84 的 S、s、m、K。仅计零目标，(U8) 用原始均匀分布与停止深度 d≤D^((1−1/m)/2)；(U9) 中 m≥3，d≤D^((1−2/m)/2)；(U10) 另需 §2.3 逐字的 G、A、η、B₀ 上界和固定深度。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-26、50、84。
Proof location (section numbers of this report): PRECISION.md §§2–3。
Most fragile step: 后见最大只能作函数上界；低位的真实概率若无密度比不得从 prim 律直接转移。
Numerical checks done (what, code location, result): 57 个真实 D、27746 个原始方向、18 个混合叶深树、87 个盒；另核 16 组同轮混合，code/rank_angles.py。
What this does NOT show: 未给出能符合全部要求的完整揭示次序，也未估全部非零 targets。
Inputs still missing for the target: 过深投影、K² 或更多异阶的交叉项。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 研究是否能利用精确方向分布削弱整轮阶数要求。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-86
Lane / sub-task / target: A / 共同幂投影 / D-ARITH
Headline (one sentence): 按允许次数的逆函数求和可判定投影重数界是否强迫两素数支撑的一阶可和。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 若 Σ_{j≥0}G(2^j)/4^j 有限，则 (Y1) 下有 (Y2) 的 40 max(C,C²) 尾界。F(L)=⌈√L·⌈log₂(2L)⌉⌉ 时为 5120 max(C,C²)/(J+2)。
Hypotheses / conditions (verbatim): D_i=3^a5^b>1，a,b≥0，扭点 Z_i 有准确共同阶 D_i，实权 λ_i≥log₃D_i。F 是正整数上的非降正整值函数，F(L)≥log₃ L，G(t)=min{L:F(L)≥t}。C>0。每个 L≥1、1≤deg P≤3^F(L) 的非零有理多项式、任意有限 V 均有 Σ_{i∈V} λ_i ν_{Z_i^L}(P)≤CL deg P。J≥5 为整数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-55,70
Proof location (section numbers of this report): PROFILE.md §§1–2,4
Most fragile step: 先用同一个 q 幂把 D 压缩，再在受次数限制的空间用有理维数下界。W 太大时单用 X−1。
Numerical checks done (what, code location, result): code/profile.py 的 243 组轮廓和实际 22 个 p 的 286 次投影，1968 个端点。code/degree.py 检查维数、舍入与轨道价格。
What this does NOT show: 没有证明 (Y1) 对真实算术在该次数成立。即使一阶可和也没有原 (9) 全部同轮价格。
Inputs still missing for the target: 有效的实际算术强度和有序项估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用精确求值或原生算术弥补低次数的限制。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-87
Lane / sub-task / target: A / 共同幂投影 / D-ARITH
Headline (one sentence): 允许次数的逆函数级数发散时，联立全部投影重数界仍容许同轮价格无界。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): Σ_{j≥0}G(2^j)/4^j=∞ 时，存在满足 (Y1) 且 C=1/100 的形式数据，Σ 1/D_i=∞，分开 3、5 的整块 (9) 费用无界。适用于 F(L)=⌈√(L⌈log₂(2L)⌉)⌉。
Hypotheses / conditions (verbatim): F 是正整数上的非降正整值函数，F(L)≥log₃ L，G(t)=min{L:F(L)≥t}。D=3^a5^b，a,b≥1，整数 P_s=1+2D(2s−1)，λ_s=log₃ P_s，Z=(ζ_D,ζ_D^s)，按 (Y3)–(Y4) 选 s。P_s 不要求素性和原生幂同余。每个 L≥1、1≤deg P≤3^F(L) 的非零有理多项式、任意有限 V 均检验 Σ_{i∈V} λ_i ν_{Z_i^L}(P)≤L deg P/100。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-05,53,55,70,86
Proof location (section numbers of this report): PROFILE.md §§1,3–4
Most fragile step: 所有 L 同时成立。非二项式须按 d=D/g 合并再取加权范数，二项式不能使用同一截断，改以 (Y4) 控制。
Numerical checks done (what, code location, result): code/profile.py 检验 3267 个整数标号端点、243 组缩小除外阈值的投影、两个常数及 3 种逆函数。
What this does NOT show: 整数均非真实原生数据的保证。没有否定 T 或完整求值方法。
Inputs still missing for the target: 比次数估计更强的真实 9、25 约束。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 找可用的消去证书，使高度明显低于次数界。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-88
Lane / sub-task / target: A / 第 21 层 / D-ARITH
Headline (one sentence): 第 21 层的惰性等阶 gcd 为 1，第一轴满阶而另一轴整除该阶的惰性素数也为空。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): k=21，T_{−1}=T_1=t_{−1}=t_1=1，g_21^−=1。无惰性素数 h_p=3^21 且 g_p|3^21。
Hypotheses / conditions (verbatim): n=3^20，A_j=3^n+1+j·3^((n+1)/2)，j=±1。T_j=gcd(A_j,25^(3n)−1)，t_j=gcd(T_j,25^(2n)+25^n+1)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-01,59
Proof location (section numbers of this report): TOWER_DATA.md §§5,7.1
Most fragile step: 每个约 55 亿位模数分块除法的截取和重建。短指纹无法独立证明 gcd=1。
Numerical checks done (what, code location, result): code/split21.cpp 的 −1、1 两个独立运行分别 5420.62 和 5993.19 s，均在 7860 MiB 地址空间内。code/split_check.py 核对 48 行。
What this does NOT show: 没有包含 h 较低的分量或全部分裂素数。没有外推 k。
Inputs still missing for the target: 完整 Q_21^−、g_21 以及有效无穷估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 核对零号分量和 (D3) 的九个方向。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-89
Lane / sub-task / target: A / 高指数误差的真实标号 / D-ARITH
Headline (one sentence): 五个固定整环的理想范数计数给出构造真实低位投影所需的显式局部解析界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 对 A=ℤ 或 ℤ[ζ_r,w^(1/r)] 的 Z_A(s,χ)，有 (N1)–(N5) 及 §1 的一次 Euler 项判别。C=exp(2^160000)。M≤6·10^7 时平凡类和实字符的去极点函数在 |s−1|≤C^−4 无零点。
Hypotheses / conditions (verbatim): r,w∈{3,5}，ζ_r 为原始 r 次根，w^(1/r) 为正实根，M 为 60 的任意倍数，χ 模 M，非单位取零。平凡类在 ℤ 上为主字符，另四环上指来自模 r 的字符。只在 p∤30 分解理想。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足。使用方向见 P-NTAIL-09,53。
Proof location (section numbers of this report): NORM.md §§1–5
Most fragile step: 从有限多个理想类代表转到完整剩余类平均，特别是 (N4) 在 r,w 处的像。二次扩环只用于小模数实字符。
Numerical checks done (what, code location, result): code/field_checks.py 检查 1000 个范数、52 个局部单位群、2576 个 Frobenius 矩阵、25 个二次字符 Gauss 和及显式常数。
What this does NOT show: 没有由这些低次域的计数推导全部原生阶或量化 T。
Inputs still missing for the target: 处理增长模数和可能的实零点，选出共同余因子互素的素数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用正 Euler 系数和 1 附近的高阶导数在同一尺度下估计同余与幂剩余。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-90
Lane / sub-task / target: A / 高指数误差的真实标号 / D-ARITH
Headline (one sentence): 同一次幂的正权可在全部所需同余类和低次根式域上给出共同的例外误差。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (L9) 在每环上同时对所有 t 成立，误差 e^(−7Q)，唯一例外项为 v_A·1_{f_A|t}，|v_A|≤1，∏_{ℓ|f_A}(ℓ−2)>1000。
Hypotheses / conditions (verbatim): {q,r}={3,5}，D=q r^k，k 为不小于 exp(8·2^160000) 的整数，Q=k^4。M=60Dt，t 与 30 互素且无平方因子，log M≤Q。a_t≡1+2D mod 60D 且 a_t≡1 mod t。环 A 与权重 W、X、S_A、r_A 如 HIGH.md §1，均按同一 Q。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-89
Proof location (section numbers of this report): HIGH.md §§1–2,4
Most fragile step: 对实字符在共同倍数中做唯一性判别，防止在每个 t 上分别放掉不同误差。Taylor 系数还需扣掉高次素理想幂。
Numerical checks done (what, code location, result): code/high.py 解析端点、6426 个小圆盘样本、180 个系数、36 组实商字符。
What this does NOT show: 未估计两个高指数同时指定的全部原生条件。没有假设 GRH。
Inputs still missing for the target: 通过筛保留足够多的互素大余因子，观察投影误差的真实影响。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用同一 v_A 对全部筛项合计。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-91
Lane / sub-task / target: A / 高指数误差的真实标号 / D-ARITH
Headline (one sentence): 在两种混合幂下存在任意多真实惰性素数，两个阶都有满的长素数幂投影且余因子两两互素。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (L11) 保证 D² 个真实素数 exp(k^36)<p≤exp(k^52)，p=1+2Dm，m≡1 mod 30 且质因子均>D^12，所有 m 两两互素。h_p,g_p>D^12，(h_p,D)=D，(g_p,D) 为 D 或 D/q。
Hypotheses / conditions (verbatim): {q,r}={3,5}，D=q r^k，k 为不小于 exp(8·2^160000) 的整数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-89,90
Proof location (section numbers of this report): HIGH.md §§3–4
Most fragile step: 删去三类幂剩余的总比例至多按 13/15 放大。筛的同一实例外须先合计再取绝对值。
Numerical checks done (what, code location, result): code/high.py 验证 512 个例外子乘积、101 组交错截断、10 个小窗的 2468 个真实 AP 素数，1004 个有指定投影，缩小筛贪心 479 个。
What this does NOT show: 小窗不作为大尺度下界。实际阶远大于投影，不可借此做真实 T 反例。
Inputs still missing for the target: 检验改变的高阶标号还可以保留哪些真实约束。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 同时保留原 3、5 部分和尽量深的投影方向，再检验全部次数与索引误差。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-92
Lane / sub-task / target: A / 任意远前缀后的误差 / D-ARITH
Headline (one sentence): 保留真实素数、长投影、浅角方向和全部次数上界，同时仅让任一高指数整除计数最多多一，仍容许 (9) 无界。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): (M5)–(M8) 同时成立。真实两阶每个 ℓ≤D^12 的赋值保留，模 d|D、d≤√D/k^56 的真实方向保留，任意多项式次数比、一阶和及真实选中部分的 (9) 均≤1/(K−1)。任两相邻层合并后，在分开 3、5 的整块次序中形式 (9) 至少为 k²/5。
Hypotheses / conditions (verbatim): K 为任意 ≥3^(8·2^160000) 的整数，k 从 K 起逐次取 54 次幂，(r,q) 轮换 (3,5)、(5,3)，D=q r^k。p=1+2Dm 为 (L11) 的真实惰性素数，投影后 h′=gcd(h,D)，g′=gcd(g,D)，扭点与部分真实投影相合。高角方向可改，形式标号不要求满足两原生幂同余。每轮 0<δ≤1/2，按分离的整块次序和 1/H′ 计。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-05,09,53,55,89–91
Proof location (section numbers of this report): MASK.md §§1–3
Most fragile step: 共同幂投影是 (9^m,25^m) 的真实值，不能与实际阶混用。真方向只保留到 W；(G1) 的 +1 需跨层余因子也互素。
Numerical checks done (what, code location, result): code/mask.py 以 4 个缩小窗口取 281 个实素数，1334 个方向、4224 个指数对、6488 个二项式检查和 23595 个层内有序项均通过。另有 8 组次数与精度端点。
What this does NOT show: 不否定真实 T、GRH 的逻辑可能性或直接计算高阶模幂的办法。
Inputs still missing for the target: 真实阶除去大余因子后究竟哪些仍为原生小阶的有效排除。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验是否能借用完整联合指数的原生同余，越过单计数误差及次数约束。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-93
Lane / sub-task / target: A / primitive counts and prefix / D-ARITH
Headline (one sentence): 对全部奇 D≤300001 无素数上限地重放原生计数，6 个惰性余项与前缀的交叉费用均已核算。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): D=[h,g]≤300001，p>10^7，345 个惰性者，286 个轮，原价≤0.000017562920147553。p>4·10^8 的 6 项由 (H1)–(H3) 精确识别，与 10^7<p≤4·10^8 合并后原价≤0.002791006379769，(K9) 范数≤0.062844014793021。
Hypotheses / conditions (verbatim): 全部奇 1<D≤300001，schedule C，原价取 1/H。A 为全部 10^7<p≤4·10^8 的惰性素数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-13,14,77,81,82；fibrekit at 8f548b4f0b8222cc48808a6609aefc6d57b082e7
Proof location (section numbers of this report): COMPRESS.md §6
Most fragile step: 非 1 行之外的完备性必须重跑两段 gcd。交叉价用六个不同 top，含 59²、109²。
Numerical checks done (what, code location, result): code/native_interval.cpp 新增 50000 个奇数，469 个非单位乘积。native_check.py 核准确幂和 858 个素因子，linear.py 与 selected.py 两种精度重放 16810 个同轮交叉项，互相包含。
What this does NOT show: 不截断 p 只指 D 窗。没有算任意更大 D 的总价。
Inputs still missing for the target: 全余集的有效算术估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用六个 top 各自的真实交叉价界定余项接口。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-94
Lane / sub-task / target: A / sufficient condition / D-ARITH
Headline (one sentence): 单个不含旧窗交叉项的 (K14) 假设足以证明原 T。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): S_300 ⇒ S_lin ⇒ T。
Hypotheses / conditions (verbatim): 取 Y=400000000。对每个正整数 M，用 (H1)–(H3) 在所有奇正阶对中取计数 b_Y(h,g)，只保留 300001<[h,g]≤M 的部分 c_M。用 (K1)–(K2) 或等价的 (K9) 定义 D。有 D(c_M)≤0.022398397。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-14,77,81,82,93
Proof location (section numbers of this report): COMPRESS.md §7
Most fragile step: 只对 Gram 上界的极化使用 Cauchy；已处理的交叉项仍按原 (9) 计。
Numerical checks done (what, code location, result): code/selected.py 逐项舍入和整数平方验证，最后上端点 0.041209149046309。
What this does NOT show: 未证 S_300，未把未审分布猜想称作标准假设。
Inputs still missing for the target: (K14) 自身或更弱的 (K12)。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 考察是否能控制被长轴和角度筛出的原生余项。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-95
Lane / sub-task / target: A / simultaneous high digits / D-ARITH
Headline (one sentence): 任给三进或五进深度，同时需要两轴该位且其它大素数无高位的惰性素数有显式的调和下界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (R8)–(R10)。r=3,5，k≥2，D=r^k，n≥0，W=2^160011+bitlen(D)+n，M=512W。两阶  r 部恰为 D 的 (R9) 素数满足 Σ1/p≥M，q≥7 处至多一次且 q|m 子和小于 2^14 M/q。
Hypotheses / conditions (verbatim): r∈{3,5}，k≥2、n≥0 均为整数，(R8) 给出 X，V 为全部满足 (R9) 的素数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-03,89,90
Proof location (section numbers of this report): DELAY.md §1
Most fragile step: (R11) 实字符代表的模数必须降至 60t；不能让 t² 的导子超出 (N3)。
Numerical checks done (what, code location, result): code/delay.py 八窗中复验同余、准确阶、双非幂与平方筛。例 r=3,k=2 保留 1759 个。
What this does NOT show: 不是上界，也没有枚举到 (R8) 的上端。
Inputs still missing for the target: T 需要小阶的上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用单数字平均同时处理所有后置选择。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-96
Lane / sub-task / target: A / adaptive union / D-CRIT
Headline (one sentence): 标记之前切回 Haar 可用单数字积分排除任意依已见状态而选的稀疏后置集合。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): (R13)。对每个 M,T>0，E_P β_*≥P(H≤M/(4T))−2^(n+2)(μ(Z<M/2)+(2/M)∫Δdμ)。
Hypotheses / conditions (verbatim): 有限独立均匀数字和 UNION.md §1 的非预见决策树，V 事件均需两标记，其他需读到的数字在标记前读完或来自预定 E；旁侧事件至多 n 个，定义如 DELAY.md §2。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-60
Proof location (section numbers of this report): DELAY.md §2
Most fragile step: (R14) 的乘积在后置值上常数。不能单独要求每个因子都在该位上常数。
Numerical checks done (what, code location, result): code/delay.py 四类、32 树、762048 次 (R14) 的逐位检查，精确重算平均替代和真实核。
What this does NOT show: 未规定能收口的正向次序。
Inputs still missing for the target: 需要标记后倒数质量足够大时的上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 代入 (R10) 并一次选全 targets。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-97
Lane / sub-task / target: A / delayed digits / D-CRIT
Headline (one sentence): 有局部有限的次序类连真实并集正部费用也收不住，且允许按状态选择其后任意多轮。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): (R15)。任给 r,k,n 如 (R8)，任一 parity class 均有一组 V 的固定 targets，对任加至多 n 个其它素数、任意 targets 和所有允许的树，E_P β_*≥P(H≤2^-19)−2^-100。每路径 H≤2^-19 时尾部超过 .044；按 §3.2 加旧集或一个指定的较早新素数，B>1，对所列的早期 δ 更有 B_+>1。
Hypotheses / conditions (verbatim): V 用 (R9)，标记是两轴第 k 个 r 进数字中较晚者，H 只计 V 的 q≥7 且在标记以后才读的各轴第一位的 1/q。两轴各自低位在先。旧集版 c=10,z7=0，第一三进位均严格早于标记，正部还取 7 轮 δ≤1/4；全新非零版 c=00 且 p0=10619071 三位均严格更早，正部还取 p0 轮 δ≤1/(2·10619070)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-60,61,95,96
Proof location (section numbers of this report): DELAY.md §§3–4
Most fragile step: 按整个 V 的 Haar 选定一次 targets。旁侧事件只影响标记前密度上限，绝不重选目标。
Numerical checks done (what, code location, result): code/delay.py 验八个实际窗口和 32 棵自适应树，code/union_barrier.py 核早期素数事实。
What this does NOT show: 不能排除按素数递增揭示的原 T；费用超支不等于覆盖。
Inputs still missing for the target: 正向有效的一般算术输入。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 研究后置集合质量增长时的实际并集或转向原生 gcd 界。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-98
Lane / sub-task / target: A / Kummer Euler factors / N-COND
Headline (one sentence): 两个底数的任意根式域的好素数 Euler 因子可直接用准确阶读出，奇次混合根式有显式域次数。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): (Z1) 在 p∤30M 处 f=ord_{lcm(M,u_j h_j)}p；(Z2) 在所有 u_j 为奇数时 d=φ(M)|H|。混合域以任意非零剩余类替代输入后 f′ 仍整除 d。
Hypotheses / conditions (verbatim): 正整数 u_j|M，A_j,B_j 为整数，K=Q(ζ_M,(9^{A_j}25^{B_j})^{1/u_j}:1≤j≤a)，根取正实数，p∤30M。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-03,53
Proof location (section numbers of this report): ZEROSETS.md §§1,3
Most fragile step: 在非极大整环上先证模 p 的迹行列式为单位；混合代入核实次数仍整除原域次数。
Numerical checks done (what, code location, result): code/zerosets.py 6933 组直接迭代根的 Frobenius 循环，248042 个起点；另有 19200 个混合基底检验。
What this does NOT show: 未由 GRH 得到高指数误差。
Inputs still missing for the target: 需要利用跨域的精细抵消或准确原生关系。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 比较更改阶对各域零极点的影响。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-99
Lane / sub-task / target: A / precision of zeta inputs / N-COND
Headline (one sentence): 同一套无穷形式阶改动可保留所有指定 Kummer Euler 乘积的右半平面零极点，仍使 (9) 无界。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): (Z3)–(Z5)。P-NTAIL-92 的每个 K_0 及所有原域和奇次混合域，改动比是有限 Euler 乘积，对 Re z≥1/2 归一化对数第 j 阶导数≤j!4^j exp(−K_0^35)。P-NTAIL-53 的有限版还保持全部真实方向，任意混合测试在 U|p−1 内只改至多一个标号。
Hypotheses / conditions (verbatim): 只保留 ZEROSETS.md §2 的信息，不要求改动后 Euler 乘积是数域 zeta 函数，不同时要求原来的函数方程或逐素数原生同余。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-53,92,98
Proof location (section numbers of this report): ZEROSETS.md §§2–4
Most fragile step: 每个混合域用同一对新剩余类，先界改变的标号有限，再说明非平凡零点保留；函数方程必破坏。
Numerical checks done (what, code location, result): code/zerosets.py 1108 组局部次数变化，混合检验中 4822 种完全分裂变化参数各只出现一次；有限全部方向检验另见 P-NTAIL-53。
What this does NOT show: 不能声称 GRH 不蕴含 T。模型故意没有在投影后要求 9^D=25^D=1 mod p。
Inputs still missing for the target: 在准确函数方程和局部同余均可用时仍缺正向有效估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验标准 GRH 能否使无穷版也保留全部方向。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-100
Lane / sub-task / target: A / Kummer estimates / N-COND
Headline (one sentence): 混合域随次数增长时，删去坏素数的 zeta 函数在 1 附近有显式统一上界。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): KUMMER.md (Z7)，G=(z−1)Z_K 在 |z−1|<1/30 全纯，G(1)>0，在半径 1/40 内 |G|≤exp(d^15)。
Hypotheses / conditions (verbatim): D=3^i5^j，i,j≥1，整数 0≤a<D，b|15，2D|M，K=Q(ζ_M,(5·3^{D−a})^{1/D},3^{1/b})，d=φ(M)Db，Z_K 删 p|M。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-89,98
Proof location (section numbers of this report): KUMMER.md §§1,5
Most fragile step: 单位基本域可能极长。沿每个对数方向伸缩后，格子最短向量仍至少长 1，对偶用核体积作下界。
Numerical checks done (what, code location, result): code/kummer.py 核体积不等式、换元行列式及 144 个 Frobenius 矩阵，20 个 Gaussian 数值诊断不用于证明。
What this does NOT show: 不单独给出零点区域或正向尾界。
Inputs still missing for the target: 从右半平面零点到高指标算术的精度。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在 GRH 下作显式正权估计。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-101
Lane / sub-task / target: A / explicit GRH splitting / N-COND
Headline (one sentence): 指定混合域的标准 GRH 给出有效的加权分裂估计和任意预定方向的真实投影素数。
Claim type: CONDITIONAL
Polarity: NEUTRAL
Exact statement(s): (Z10) 对 Q≥10000、log M≤Q 的绝对误差 <exp(−7Q)。(Z11) 对 D=q r^k，{q,r}={3,5}，k≥10^8，允许预指定至多 D² 个单位方向，可重复，p 介于 exp(k^36) 与 exp(k^52)，m=(p−1)/(2D) 两两互素且素因子均大于 D^12。
Hypotheses / conditions (verbatim): 对所有 D=3^i5^j，i,j≥1，所有 0≤a<D 的整数，所有正整数 b|15 及所有正整数 M 满足 2D|M，数域 Q(ζ_M,(5·3^{D−a})^{1/D},3^{1/b}) 的 Dedekind zeta 函数的每一个满足 0<Re z<1 的零点都满足 Re z=1/2。取 ζ_M=exp(2πi/M)，正实数的根取正实根。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-90,98,100
Proof location (section numbers of this report): KUMMER.md §§2–3,5
Most fragile step: 在所有模数共用同一权。先对 c,b 准确筛选，后按 t 的不同素数个数截断下筛。
Numerical checks done (what, code location, result): code/kummer.py 673 个关系组合、3103 次分裂项、75 个完整通过；预给 65 个小方向及 575 个约数投影复验。
What this does NOT show: 这不是相应方向在真实小阶素数上的计数上界。
Inputs still missing for the target: 原生投影后未删大因子的充分上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查各个误差联立后的分辨率。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-102
Lane / sub-task / target: A / simultaneous accuracy / N-COND
Headline (one sentence): 在该标准 GRH 下可把无穷误差障碍加强到真实全部方向和任意一次联合幂剩余检验。
Claim type: CONDITIONAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): 对每个 K_0≥10^8，有 (Z13)–(Z16) 的形式数据；(Z14) 各个 U|p−1 的完整联合表至多一处改变，保留 (Z10) 和右半平面零极点，真实价格 <1/(K_0−1)，指派价格在相邻两层之一至少 D/(20k^240)。
Hypotheses / conditions (verbatim): 对所有 D=3^i5^j，i,j≥1，所有 0≤a<D 的整数，所有正整数 b|15 及所有正整数 M 满足 2D|M，数域 Q(ζ_M,(5·3^{D−a})^{1/D},3^{1/b}) 的 Dedekind zeta 函数的每一个满足 0<Re z<1 的零点都满足 Re z=1/2。取 ζ_M=exp(2πi/M)，正实数的根取正实根。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-55,92,98–101
Proof location (section numbers of this report): KUMMER.md §§4–5
Most fragile step: 真实投影用同一 CRT 幂 E。给定单一 U，只有 p−1 含 U 的标签才测试；不能把许多 U 的联合差也算作一处。
Numerical checks done (what, code location, result): code/kummer.py 指定方向、筛主项、次数端点；code/zerosets.py 40 个真实素数、19200 个混合基底检验。
What this does NOT show: 不构成 GRH 逻辑独立性，不反驳真实 T。缺少的原生等式会排除这些标号。
Inputs still missing for the target: 真正的 p|G(D) 或函数方程提供的更细信息。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 考查从完整函数方程到原生计数的精确接口。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-103
Lane / sub-task / target: A / 投影方向 / N-COND
Headline (one sentence): 在给定域的 GRH 下，任意预定投影方向可以在阶的固定次幂以内同时实现。
Claim type: CONDITIONAL
Polarity: NEUTRAL
Exact statement(s): D=3^i5^j，i,j≥1，n=i+j≥10^8。每 D 至多 2D 个原始方向可重复，跨所有 D 同时有 (P1)，含 m>D^12、m 全部互素、p≤D^(2^164) 及 h,g>D^12。所有相应域有 (P3) 的误差。
Hypotheses / conditions (verbatim): 对每个 D=3^i5^j（i,j≥1），每对 0≤u,v<D 及每对 0≤r,s<15 的整数满足 gcd(us−vr,15)=1，每个正整数 b|15 和每个正整数 M 满足 2D|M，数域 Q(ζ_M,(3^u5^v)^{1/D},(3^r5^s)^{1/b}) 的 Dedekind zeta 函数的每一个满足 0<Re z<1 的零点都满足 Re z=1/2。取 ζ_M=exp(2πi/M)，正实数的根取正实根。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-98、100–101 的局部整环、解析界和导数展开方法；分组筛自证。
Proof location (section numbers of this report): POLYWINDOW.md §§1–4
Most fragile step: 每个筛组单独截断再只减一次误差，全部模数必须在 (P3) 范围；允许方向在不同素数处分属不同的单位坐标。
Numerical checks done (what, code location, result): §5 和 code/polywindow.py 核 972 个根式条件、62208 组筛，选 p>10^7 实现 216 个不同 (D,方向)。
What this does NOT show: 得到的是 9^m,25^m 的共同阶 D；p 不整除原生 G(D)。
Inputs still missing for the target: 从投影转回实际阶还缺对 m 中大素因子同时消失的精细估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验所有低次数约束和实际投影上的 union 是否仍可形成覆盖。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-104
Lane / sub-task / target: A / 全并集与次数约束 / D-ARITH
Headline (one sentence): 所有共同幂 L 上次数不超过 L 的重数价格可任意小，仍容许一次整线或单点操作构成两轴全覆盖。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): 任意 C≥1 整数、0<β≤1 有理、有限前缀后，存在 D=3^a5^b 的有限标号，各 D 内方向互异，按整线或单点覆盖全空间，满足 (W1) 对 0≤λ≤C log_3 D、所有 L≥1 和 deg P≤L，单项式与二项式的乘积不限次数。
Hypotheses / conditions (verbatim): 只要求 §1 线或点操作及上述次数测试，不要求原生素数整除。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-55、70，P-NTAIL-86–87 的信息类；证明不依赖 GRH。
Proof location (section numbers of this report): SWEEP.md §§1–5
Most fragile step: 短有理方向删除后，所有连续阶段的漏点须由同一条已支付的有理线解释；小投影的条件数必须含 ρ。
Numerical checks done (what, code location, result): code/sweep.py 核 3880 个扇区、9195 个条件计数、7707 次更新、3552 个方向计数；§7 另有小截面。
What this does NOT show: 不满足原生整数输入，未给出真实全环面覆盖或任意次数的 (W1)。
Inputs still missing for the target: 须利用超过这些信息的原生算术或更强的次数范围。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 分析高精度投影对延拓概率的必要影响。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-105
Lane / sub-task / target: A / 任意预设高位后的真实截面 / N-COND
Headline (one sentence): 在指定 GRH 下，上述整线与点覆盖可在真实素数一个截面上实现，同时维持 (W1) 和极小的真阶费用。
Claim type: CONDITIONAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): 任意有限前缀后及任意有理 0<β≤1，在 c=10 把所有所选 p 的 >5 primary 分量取 A=B=0 后，有固定 targets 覆盖全部 3、5 部分。投影满足 (W1) 于 λ=log_3 p，真阶费用 ≤2^(516−2n0)，每个 (Z14) 表至多改一项，保留 (P3) 误差。
Hypotheses / conditions (verbatim): 对每个 D=3^i5^j（i,j≥1），每对 0≤u,v<D 及每对 0≤r,s<15 的整数满足 gcd(us−vr,15)=1，每个正整数 b|15 和每个正整数 M 满足 2D|M，数域 Q(ζ_M,(3^u5^v)^{1/D},(3^r5^s)^{1/b}) 的 Dedekind zeta 函数的每一个满足 0<Re z<1 的零点都满足 Re z=1/2。取 ζ_M=exp(2πi/M)，正实数的根取正实根。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-26、92、98–99、103、104，8f548b4f0b8222cc48808a6609aefc6d57b082e7 R01/S1 §§2–5。
Proof location (section numbers of this report): SWEEP.md §§1、6
Most fragile step: 按 (W7) 在同一真实截面整体计算，不能用一个局部 lift 代替；3 的二次特征须为负。
Numerical checks done (what, code location, result): code/polywindow.py 及 code/sweep.py 在小窗检查根式、固定 targets、全截面和两种费用。
What this does NOT show: 仅否定必须在指定截面上成功的准则；任意自适应算法可以选别的截面。
Inputs still missing for the target: 投影到实际整除条件的逆向没有证明。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 判断原生性可否约束同时消失的高位。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-106
Lane / sub-task / target: A / 条件截面 / D-ARITH
Headline (one sentence): 247 个真实素数的小截面由 233 个零 targets 及 14 个非零 targets 覆盖。
Claim type: FINITE COMPUTATION
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): SWEEP.md §7 及 code/receipts/sweep.csv 的全部 p>10^7，c=10，先约束所有 A,B 为 m 的倍数。3、5 部的 225² 点全部被覆盖，零目标并集 48825。原 (9) 费用向上 42274·10^-15，投影费用向下 34302349519890260·10^-15。
Hypotheses / conditions (verbatim): 使用表中具体的高位约束与固定 targets。无 GRH。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-05、26；8f548b4f0b8222cc48808a6609aefc6d57b082e7 tools/fibrekit.py 和 R01/S1 (9)。
Proof location (section numbers of this report): SWEEP.md §7
Most fragile step: 投影点须来自同一全局 CRT 代表。
Numerical checks done (what, code location, result): python3 -I -B -S code/sweep.py .work/sweep.csv 后 cmp .work/sweep.csv code/receipts/sweep.csv，三次生成逐字相同，所选 p,m 试除。
What this does NOT show: 不是全环面覆盖，不验证任意小的 (W1)。
Inputs still missing for the target: 真阶余集仍未控。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 使用这个表检验依赖任意早期固定投影的方案。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-107
Lane / sub-task / target: A / 原生 3 幂完整惰性桶 / D-ARITH
Headline (one sentence): 第 21 层全部惰性等阶与异阶无新增。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): T_0(21)=gcd(3^n+1,25^(2n)+25^n+1)=1，n=3^20。因此 Q_21^−=1，p>10^7 惰性且 D_p|3^21 的一阶质量为 4/129140163。
Hypotheses / conditions (verbatim): 所有素数大小；只取给定共同阶分解和惰性。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-02、10、39、59、88；8f548b4f0b8222cc48808a6609aefc6d57b082e7 R02/S2 的原生桶。
Proof location (section numbers of this report): TOWER_DATA.md §§5、7.1–7.2
Most fragile step: g=3^21 时 h 可以更短，须单独算 A_0；重放须用完整余数。
Numerical checks done (what, code location, result): code/split21.cpp 标签 0 运行 4689.73 s、7089120 KiB，code/split_check.py 通过 49 行与模数指纹。
What this does NOT show: 未查 C_0/T_0 及 C_+，也没有控制从 22 到 287 的过渡。
Inputs still missing for the target: 其余轮与 3 幂的过渡费用。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按 (D3) 分开重放完整等阶 gcd。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-108
Lane / sub-task / target: A / 任意精度次数条件的正向 / D-ARITH
Headline (one sentence): 两素数支撑的收敛分界可用于包含所有非零固定 targets 的实际有限域面板。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): D=3^a5^b>1，λ≥log_3 D，满足 (H1)，J≥10 时 D≥3^(2^J) 的任意面板之全域并集≤(H2)。R_F 收敛时上界趋零，另给历史边际密度比 B 则乘 B。
Hypotheses / conditions (verbatim): (H1) 是所研究的明示信息类，不假定真素数具有任意 F 的该性质。数值应用需 R_F 的有效模数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-20、26、86；8f548b4f0b8222cc48808a6609aefc6d57b082e7 R01/S1 的完整环面定义。
Proof location (section numbers of this report): SHARP.md §§1–2
Most fragile step: 只有在完整环面上用非零 Stepanov 估计；另一轴小的时候先用 (H1) 的纯轴测试。
Numerical checks done (what, code location, result): code/sharp.py 检查 1024 端点和几何余项，交点式重放见 TRIANGLE.md。
What this does NOT show: 没有得到足够强的原生次数条件，未控其它轮。
Inputs still missing for the target: 要在允许的 L,deg 范围外输入真整除。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对比高位变换和全部次数检验。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-109
Lane / sub-task / target: A / 两素数支撑全部次数信息 / D-ARITH
Headline (one sentence): 相同级数的发散对任意不规则次数半径都容许精确的两轴覆盖。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): 任意非降整数 F(L)≥log_3 L，R_F=∞，任意 β>0 有理、C≥1 整数及有限起点后，有每阶方向不重复的有限标号模型满足 (H1) 的全部 λ∈[log_3D,C log_3D]，同时只用整线或单点就全盖。
Hypotheses / conditions (verbatim): 点线操作模型。无 GRH，不要求原生整除或真素数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-55、70、86–87、104。
Proof location (section numbers of this report): SHARP.md §§1、3–6
Most fragile step: 末尺度内部递减各组的平方成本；混合 e 与纯幂 e 分开补齐局部有理柱集，一个中心在每个 e 只能付一次额度。
Numerical checks done (what, code location, result): code/sharp.py 核 1568 个序列、371520 个前缀、1440 个区间平移、406 个类、3375 个双轴点、8784 个准确阶及 3364 个非匹配中心。
What this does NOT show: 没有让抽象标号整除原生 gcd；不是原 T 或 (N) 的反例。
Inputs still missing for the target: 比所有这些投影次数强的新原生算术。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 利用原生整除对点线模型增加有数值效果的约束。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-110
Lane / sub-task / target: A / 分界在真实截面上的条件版本 / N-COND
Headline (one sentence): 在指定 GRH 下，次数分界的发散侧可以对应同一个真实高位截面。
Claim type: CONDITIONAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): 如 P-NTAIL-109 的 F,β,起点，存在实际惰性素数，c=10 取 A,B 的所有 >5 primary 为零，剩下 3、5 部分被固定 targets 覆盖。投影满足 (H1) 于 λ=log_3 p，完整阶 (9) 费用可任意小。
Hypotheses / conditions (verbatim): 对每个 D=3^i5^j（i,j≥1），每对 0≤u,v<D 及每对 0≤r,s<15 的整数满足 gcd(us−vr,15)=1，每个正整数 b|15 和每个正整数 M 满足 2D|M，数域 Q(ζ_M,(3^u5^v)^{1/D},(3^r5^s)^{1/b}) 的 Dedekind zeta 函数的每一个满足 0<Re z<1 的零点都满足 Re z=1/2。取 ζ_M=exp(2πi/M)，正实数的根取正实根。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-103、105、109。
Proof location (section numbers of this report): SHARP.md §§1、7–8
Most fragile step: 同一组真实标号的全部投影方向、低位和固定 targets 必须同时可实现。
Numerical checks done (what, code location, result): code/polywindow.py 及 code/sweep.py 核全部方向的小例，code/sharp.py 核计数与端点。
What this does NOT show: 这不能据以推出整个真阶覆盖，或对标准假设作逻辑独立性判断。
Inputs still missing for the target: 从投影跨越到 9^D=25^D=1 mod p 的算术信息。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 研究不经次数放宽的新的原生不等式。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-111
Lane / sub-task / target: A / 分裂异阶的原生重放 / D-ARITH
Headline (one sentence): 给出补齐完整 Q_k 的五个独立整数 gcd。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): k≥2，按 TOWER_DATA.md §8 的 N_j 和 B_j，C_0=T_0 B_0，C_+=e_+ B_{−3}B_3B_{−6}B_6，五个 B_j 两两互素且只有异阶分裂素因子。
Hypotheses / conditions (verbatim): 取精确整数 gcd 及完全重数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-02、10、59、66。
Proof location (section numbers of this report): TOWER_DATA.md §8 (D4)
Most fragile step: V−1 与 F 的 3 部及 W^6−1 的 2 部都须用 A 去掉后再说互素。
Numerical checks done (what, code location, result): code/offdiag_check.py 核 22350 组恒等式、25 个强制 19 的幂次，另有 P-NTAIL-112。
What this does NOT show: 不对 T_j 反向要求惰性。
Inputs still missing for the target: 尚缺高层的原生分布估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在单次预算内逐项使用 (D3)–(D4)。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-112
Lane / sub-task / target: A / 分裂异阶的原生重放 / D-ARITH
Headline (one sentence): 五个新因子重放到 k=15，非单位只在第 15 层的 B_0。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): 2≤k≤15 的 70 项中，B_0(15)=57395629，余者全为 1。
Hypotheses / conditions (verbatim): 全部整数，无素数大小限制。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-10、111。
Proof location (section numbers of this report): TOWER_DATA.md §8
Most fragile step: B_0 不是惰性投影 T_0。
Numerical checks done (what, code location, result): code/offdiag.cpp check 15 全量对比，code/offdiag_check.py 70 行通过，直接 Python 算到 11。
What this does NOT show: 没有从通过小层断言其它层为 1。
Inputs still missing for the target: 过渡和其它轮的质量。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 优先补齐 k=21 的独立方向。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-113
Lane / sub-task / target: A / positive factorization by reduced order ratio / D-ARITH
Headline (one sentence): T 等价于按约分阶比分组的一元正系数整除和，同一阶比内是精确的平方和。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): T iff (Y3) 对所有整数 M≥1 成立，阈值 ≤11/250。相同阶比由 (Y4) 精确求值，单个标签对一个阶比的全费由 (Y5) 的非负分桶给出。
Hypotheses / conditions (verbatim): schedule C，p>10^7 惰性，两个权重均取 1/H。M 对 lcm(h,g) 截断，(Y1) 只计不整除 abn 的不同素数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 8f548b4f0b8222cc48808a6609aefc6d57b082e7 W4-R01-S1 §§2–5、10，P-NTAIL-05 (E1)、(E4)。
Proof location (section numbers of this report): SHAPES.md §§1–2。
Most fragile step: 三个 gcd 在两个阶比除 q 部之外的素数支撑外同时抽出同一因子，j=0 可出现，逐素数反演须递增。
Numerical checks done (what, code location, result): code/shape.py 在三个真实面板及含 567262 个带重数有序项的形式面板精确核对 (Y3)–(Y5)。
What this does NOT show: 未证明 (Y3)，异阶比交叉项仍须估计。
Inputs still missing for the target: (Y1) 在全部指标上的正加权整除和上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 以分组反演核对大前缀并分离各阶比的剩余贡献。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-114
Lane / sub-task / target: A / independent grouped accounting / D-ARITH
Headline (one sentence): 整除分桶与旧版逐对计算在四亿前缀六个 top 段均相容，原价上下差缩至 9.35×10^-14 以下。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): 10^7<p≤4×10^8 全部惰性素数的 B 在 [2790834859898407,2790834859991901]×10^-18，D 在 [3949149912423438,3949149912652899]×10^-18。
Hypotheses / conditions (verbatim): schedule C，权重 1/H，(9) 与 (K2) 分别计全部同轮有序项。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-05、13、77、81、113，8f548b4f0b8222cc48808a6609aefc6d57b082e7 W4-R01-S1 §§5、10，fibrekit。
Proof location (section numbers of this report): SHAPES.md §3.1–3.2。
Most fragile step: 为 (K2) 额外按 M² 的约分值拆组。下整上整须按各标签分开，分别作非负 gcd 分桶。
Numerical checks done (what, code location, result): code/raydata.cpp、rays.cpp、rays_check.py，五小窗五种门槛，四亿前缀 11009436174 项，收据 ry400.csv。
What this does NOT show: 新计算只替换有限前缀精度，不扩大无穷结论。
Inputs still missing for the target: 仍须全部剩余指标上的估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用相同的分桶及校验扩大全轮证书。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-115
Lane / sub-task / target: A / complete prime and order prefixes / D-ARITH
Headline (one sentence): 二十亿素数窗的全部 137318399654 个同轮有序项与三十万共同阶窗合并后，(9) 总价 ≤0.004451445479720493。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): 对 p>10^7 且 p≤2×10^9 或 D≤300001 的全部惰性素数（下端条件适用于两支），B≤0.004451445479720493，D 型 Gram 平方范数 ≤0.006216181956828448。
Hypotheses / conditions (verbatim): schedule C，(9) 用 1/H，(K2) 用 η=5627/5000。两段取并，不重复计费。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-13、14、77、93、113、114，8f548b4f0b8222cc48808a6609aefc6d57b082e7 W4-R01-S1 §10。
Proof location (section numbers of this report): SHAPES.md §3.3。
Most fragile step: 大素数窗外的两颗惰性素数各自要对整轮补上两个方向的费用，gcd 高度计数的五个非单位格须核对。
Numerical checks done (what, code location, result): code/rays.cpp、rays_check.py、rays_cross.py、receipts/rays2b.csv。48780228 个素数后补两颗，共新增 65832 个有序项。
What this does NOT show: 没有覆盖 p>2×10^9 且 D>300001 的全集。
Inputs still missing for the target: 仍须对剩余全集给出有效估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验是否能用相同的低维整除和处理大阶集中。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-116
Lane / sub-task / target: A / residual native sufficient input / D-ARITH
Headline (one sentence): 只用大整数 signed gcd 高度的一个正整除和上界足以推出 T。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): S_* 蕴含 T。S_{*,2} 独立地蕴含 S_*。若改用准确计数与准确余量，则 (Y7) 也是必要条件。
Hypotheses / conditions (verbatim): Y=2000000000，v_M=1_{300001<[h,g]≤M} b_Y(h,g)，b_Y 按 HEIGHT.md (H1)–(H3)。S_* 为对每个整数 M≥1，Y(v_M)+2∑_x L_{A_*}(x)v_M(x)≤0.039548554520279507，Y 为 (Y3) 左侧、A_* 为 (Y6) 面板。另一独立假设 S_{*,2} 为对每个整数 M≥1，按 (K1)、(K9) 有 D(v_M)≤0.018247734229。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-05、14、77、113、115。
Proof location (section numbers of this report): SHAPES.md §4。
Most fragile step: 仅对 Gram 上界作 Cauchy。有限严格性使用再添一颗素数，不从极限恢复严格界。
Numerical checks done (what, code location, result): code/rays_cross.py 对数字阈值和前缀的两个上端点作有理检验。
What this does NOT show: 两种算术假设均未证明，不是标准猜想。
Inputs still missing for the target: 对 (Y1) 或 signed gcd 的一般算术控制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 从非标量指数变换检验可得的原生精度。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-117
Lane / sub-task / target: A / anisotropic interpolation / D-ARITH
Headline (one sentence): 对任意指数 d 的斜格，按两基向量长度选矩形即可控制原生方向均方，不另损失长短比。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): Λ 指数 d，组 i 内每个惰性 p 的关系格 K_p 含 U_i⊆Λ，奇指数 n_i=[Λ:U_i]。N=∑n_i，x_i=(log_3 P_i)/n_i，max x_i≤E min x_i 时，d≥2^20 N E² ceil(log_2(16N))² 蕴含 ∑ log_3²(P_i)/n_i≤5000d。
Hypotheses / conditions (verbatim): P_i 为非空有限组中互异 p 的积，各组不交，E≥1。K_p 用 9、25 的真实有理幂关系。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-48、83，基线 8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 h,g。
Proof location (section numbers of this report): SKEW.md §§1、4。
Most fragile step: 只对短向量对应的次数消元，用长向量所得有理数的分母或分子保证特化秩，最后整体清分母。
Numerical checks done (what, code location, result): code/skew.py 在 p=720004399、720010987 的实际门槛内分别检查两个分支及 p^4 整除，另检验参数网格。
What this does NOT show: 不保证任意格或方向数下都符合指数起点。
Inputs still missing for the target: 无共同大指数格的方向间控制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在给定模 d 方向上保留完整 lift。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-118
Lane / sub-task / target: A / exact direction lifts in a cylinder / D-ARITH
Headline (one sentence): 指定低位方向后，可用同一估计同时支付全部更深方向及一段不限制素因子的剩余阶。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (L4) 在 d≥2^20 N_0 E² ell_0² 时给出 ∑ log_3² P(de,θ)/(de)≤5000(1+floor(log_E(10dR)))，遍历所有指定 e 与 θ|d=λ。d≥2^(128m²) 时可取一个 e≤d^((1−1/m)/2) 或全部奇 e≤d^((1−1/m)/3)，界 5000(8m+1)。
Hypotheses / conditions (verbatim): d,e 为奇正整数，E>1，R、N_0、ell_0 为 SKEW.md §2 所给，λ 是固定模 d 的原始方向，m≥2 为整数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-117、84。
Proof location (section numbers of this report): SKEW.md §§2、4。
Most fragile step: d 和 e 可不互素，完整方向的关系格在低位格中的指数恰为 e。
Numerical checks done (what, code location, result): code/skew.py 对 26223 个投影核对 lift 计数及变换的单射，37 个实际素数，53 个指数和检验。
What this does NOT show: 每个低位方向各自付费，不能无代价同时合并。
Inputs still missing for the target: 全局无相容性限制的交叉项。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按相容方向划分可共同处理的低位。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-119
Lane / sub-task / target: A / compatible angular paths / D-ARITH
Headline (one sentence): 任取一个相容方向，在其附近同时保留每个共同阶的完整方向，真实重数有显式 K^-2 尾界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): SKEW.md (L5) 对 K≥2048 给 ∑ c(D,θ)^2/D≤220000 binom(33s,s)/K²，D≥3^K，θ 在某个 S-支撑约数 t 上与同一 ω 相容且 (D/t)^16≤D。包括给定原始点各共同阶上实际命中的零目标计数平方。
Hypotheses / conditions (verbatim): S 有 s≥1 个奇素数。K 为整数，ω 是 S 上相容原始方向，按每个 (D,θ) 选择见证。对实际命中数的推论要求每个 l∈S 处两中心坐标不同为零模 l，且 D 支撑在 S。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-26、118。
Proof location (section numbers of this report): SKEW.md §§3、4。
Most fragile step: 取 min 赋值后的共同 d 必须足够大，按每个完整方向选一个见证，不能先拆散同方向的乘积。
Numerical checks done (what, code location, result): code/skew.py 以 K=6144 检查 48 个真实范围的见证参数，含 S 外素因子。
What this does NOT show: 权重 1/D 不能从该界直接拿掉，未控制真实并集比例。
Inputs still missing for the target: 一般方向上的覆盖及阶计数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查斜格变换后仍无法排除的模型。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-120
Lane / sub-task / target: A / degree under all torus isogenies / D-ARITH
Headline (one sentence): 一个由指数差格与面积决定的测试类包含标量次数测试，故原收敛侧界保持。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (M1) 等价于对共线支撑及满足 (M2) 的所有有理 Laurent 多项式按其平移总次数计费。对非平方稳定因子有 ∑φ(e)ν²≤4ab 的双次数界。R_F 收敛时仍有 (H2)。
Hypotheses / conditions (verbatim): F、G、D_i、λ_i、R_F 如 MATRIX_PROFILE.md §1。只对非零有理多项式及可逆于有理数上的整数矩阵测试，面积 J 由指数差的行列式定义。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-48、53、55、108、117。
Proof location (section numbers of this report): MATRIX_PROFILE.md §§1–2、7。
Most fragile step: 要按双次数计费，不能先混合两轴分开所有 X 坐标，同一竖线上的多个重根通过分开的 Taylor 列计。
Numerical checks done (what, code location, result): code/matrix_profile.py 的 1750 个支撑基变换和 240 个有重数的 Sylvester 行列式。
What this does NOT show: 没有证明原生标签满足任意加强的测试。
Inputs still missing for the target: 真实小系数解的非零性或更强算术。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 分析所有矩阵变换下的精确覆盖障碍。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-121
Lane / sub-task / target: A / sharpness for all exponent lattices / D-ARITH
Headline (one sentence): 任意斜格和不同双次数联用后，发散侧仍允许精确的点线覆盖，包含 (L1) 整个均方范围。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): R_F=∞ 时，对每个 β>0 有理、C≥1 整数和起点 N0，有 P109 那样在 D_i>N0 处的全覆盖，对所有 log_3 D_i≤λ_i≤C log_3 D_i 满足 (M1)，并满足 (M13) 且无权比限制。
Hypotheses / conditions (verbatim): D_i=3^a5^b，a,b≥1，按点或整线的标签模型，所有矩阵、扭点重数、次数及 (M13) 的格均按 MATRIX_PROFILE.md §§1、6 定义。未要求原生整除。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-55、109、117、120。
Proof location (section numbers of this report): MATRIX_PROFILE.md §§3–7。
Most fragile step: 跨阶合并时先归并到真实输出轨道，再用 (M9) 加权。单标签取整项要保留到 (M10)。
Numerical checks done (what, code location, result): code/matrix_profile.py 共 1783980 个轨道映射、11040 个跨阶重合组和 1620 个区间范数检验。
What this does NOT show: 模型覆盖并非真实 T 或 (N) 的反例。
Inputs still missing for the target: 需要使用原生整除在次数与重数之外的限制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 研究实际求值及高度相消。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-122
Lane / sub-task / target: A / projected primes with all matrix tests / N-COND
Headline (one sentence): 标准 GRH 假设下，真实投影仍能在通过全部矩阵测试的同时被同一组固定 targets 覆盖。
Claim type: CONDITIONAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): P121 的投影标号可由真实惰性素数以权 log_3 p 实现，c=10 的指定共同高位截面覆盖。对任意 n0≥10^8，可令真实全阶 (9) ≤2^(516−2n0)。
Hypotheses / conditions (verbatim): 对每个 D=3^i5^j（i,j≥1），每对 0≤u,v<D 及每对 0≤r,s<15 的整数满足 gcd(us−vr,15)=1，每个正整数 b|15 和每个正整数 M 满足 2D|M，数域 Q(ζ_M,(3^u5^v)^{1/D},(3^r5^s)^{1/b}) 的 Dedekind zeta 函数的每一个满足 0<Re z<1 的零点都满足 Re z=1/2。取 ζ_M=exp(2πi/M)，正实数的根取正实根。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-103、105、110、121。
Proof location (section numbers of this report): MATRIX_PROFILE.md §§6–7。
Most fragile step: P121 的选择先于素数实现，λ 要落在已经统一处理的范围，不能把截面结论升到完整阶。
Numerical checks done (what, code location, result): code/polywindow.py、sweep.py、sharp.py、matrix_profile.py 的分步小例检查。
What this does NOT show: 未推出原生覆盖，也未排除 GRH 的其它后果。
Inputs still missing for the target: 准确原生信息仍缺。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 将原生量和单纯有理次数量分开审计。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-123
Lane / sub-task / target: A / 原生整除的计数 / D-ARITH
Headline (one sentence): 二次与四次局部可解性之比给出单调的准确原生惰性计数，并能扣除分裂者的高度。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (C1)–(C4) 对任意奇 W 成立。以 (C1) 代入 (Y3)，对一切 M,B 取上界 11/250 等价于 T。
Hypotheses / conditions (verbatim): W 为奇正整数，B≥1。用 (C3) 时所有 p|W 均大于 Y，p≡1 mod 2D，D 奇。用 (C4) 时 Y=10^7。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-14,57–58,113；基线 8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 D-CRIT §§2–5。
Proof location (section numbers of this report): SYMBOLS.md §1
Most fragile step: 两个秩之差的单调性须用交空间，重幂须用唯一提升。
Numerical checks done (what, code location, result): code/symbols.py 直接同余 73270 子集，4752 组上界试验，均通过。
What this does NOT show: 不把有限符号判别外推为全尾界。
Inputs still missing for the target: 大阶符号秩的平均上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 给所有轨道选统一的小素数范围。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-124
Lane / sub-task / target: A / 原生整除的计数 / D-ARITH
Headline (one sentence): 仅三个平方根见证连同大小、模 4 和逐轴 gcd 就能恢复三十万阶窗中的全部惰性阶对。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): 奇 D≤300001，852 个非单位 J_D(10^7) 只需三次 −1 开根见证；345 格各重数 1。另用 (C1)–(C3) 时 B=13 逐格足够。
Hypotheses / conditions (verbatim): 两段原生乘积如 HEIGHT.md §4、COMPRESS.md §6，Y=10^7。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-13,14,93,123；fibrekit 8f548b4f0b8222cc48808a6609aefc6d57b082e7。
Proof location (section numbers of this report): SYMBOLS.md §2
Most fragile step: 只在确认 c=1 且 W≡3 mod 4 后用 signed 部分的奇偶恢复阶对。
Numerical checks done (what, code location, result): python3 -I -B -S code/symbols.py roots 后完整运行；与独立试除逐格一致，原价上整 17562920147553×10^-18。
What this does NOT show: 不替代 J_D 的完整性检查，不推全尾部。
Inputs still missing for the target: 无限阶数的同余控制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查标准 GRH 能提供的符号截断。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-125
Lane / sub-task / target: A / 辅助特征 / N-COND
Headline (one sentence): 实 Dirichlet 特征 GRH 使每个原生方向的惰性数可由不超过 2^35 D 的辅助素数的可解性比准确给出。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): (C5) 对任意奇 D、Y≥10^7 及每个完整轨道成立；式 (Y3) 使用 (C4) 和此范围的 (C1) 所定义 S_rank 在假设下等价 T。
Hypotheses / conditions (verbatim): 对每个奇整数 W>1 以及每个模 W 的非主实 Dirichlet 特征 χ，其 Dirichlet L 函数的每一个满足 0<Re s<1 的零点都满足 Re s=1/2。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-58,113,123；显式素数引理在本文证明。
Proof location (section numbers of this report): SYMBOLS.md §3
Most fragile step: 非本原实特征的 1 线无零；水平线避零，在 1/4 的对数导数与零点和均需有效常数。
Numerical checks done (what, code location, result): code/symbols.py 检查 (C6)–(C8) 有理常数及 852 个非平凡共同阶值的符号秩，最大生成素数 31。
What this does NOT show: 未证 GRH 或 GRH 蕴含 S_rank。
Inputs still missing for the target: 原生符号秩在各阶比上的二次和。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 比较解析与完全整数的判据所缺的共同平均。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-126
Lane / sub-task / target: A / 三幂原生整除 / D-ARITH
Headline (one sentence): 每个模 3 的九个提升只须作八个 Hasse 差，再用有界上筛权改善从对数乘积到计数的换算。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (F1) 给完整 C_k(R) 在一块的归一化平方根和 (F2) 小于 1.616001，k≥200 有 (F5)。
Hypotheses / conditions (verbatim): R 是与 3 互素的正奇数，A≥100、D≥1、t=5000·3^D、B=8080·3^D。对 (F2) 另须互素整数 a>b>0 满足 a>B，2B|a log3−b log5|<1，2b·1026B<3^A。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-02,03,12；基线 8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 fibrekit。
Proof location (section numbers of this report): SHELL.md §§1–2
Most fragile step: (F3) 公共值可以非零，因升幂后两轴最高部分至少一轴仍原生；上筛平方误差须 |λ|≤1。
Numerical checks done (what, code location, result): code/shell.py 有 16 个 Hasse 例和 168 个上筛测试，全部通过。
What this does NOT show: 不对不同 R 的同一 p 重复付费，不假设两个阶相等。
Inputs still missing for the target: (F1) 见证、有限间隙及其他 top。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 给出见证并与合并面板的原价比较。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-127
Lane / sub-task / target: A / 三幂原生整除 / D-ARITH
Headline (one sentence): 六个起点的间距及上筛证书通过。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): A0=206,207,228,229,240,287 的 (F1) 分块和有理上界如 SHELL.md §3.1，接 P-NTAIL-49 后 A0=229 的 U≤0.172083860954。
Hypotheses / conditions (verbatim): 对数展开与精度按 EFFECTIVE.md §4，前段到 785823，后段取 gap32 的最后十二个整数见证。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-11,49,126。
Proof location (section numbers of this report): SHELL.md §§3.1,4
Most fragile step: 头尾接合的 A 以及最后十二行的 a 下界，不能只读余数。
Numerical checks done (what, code location, result): code/shell_gap.cpp、code/shell.py，五组各 33 块、末组 32 块。
What this does NOT show: 没有枚举到任意大的 D，也没有验证空缺层。
Inputs still missing for the target: 与确切小层合并。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按 (11) 保留与前缀的所有同轮交叉。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-128
Lane / sub-task / target: A / 第三轮与全窗合并 / D-ARITH
Headline (one sentence): 原 T 的第三轮远端可下移至第 208 层，和二十亿双前缀合用可到第 230 层。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 所有有限 V 在 top=3、k≤21 或 k≥208 的限制下，B_V≤0.043810888162。若 V 包含于双前缀与 top=3、k≥230 的并，则 B_V≤0.043935266628。
Hypotheses / conditions (verbatim): 全体 p 为大于 10^7 的惰性素数，schedule C，按 1/H 与 (9) 全计，双前缀是 p≤2·10^9 或 [h,g]≤300001。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-02,49,107,115,126,127；D-CRIT 基线 8f548b4f0b8222cc48808a6609aefc6d57b082e7。
Proof location (section numbers of this report): SHELL.md §3.2
Most fragile step: 同轮不同层是质量先加后平方；不同 top 完全无项。
Numerical checks done (what, code location, result): code/shell.py，206、228 起的相同上界仍略高于对应门槛，207、229 已过。
What this does NOT show: 未证明 T，也未把前两种超门槛的上界当成反例。
Inputs still missing for the target: 并入前缀时尚缺 22–229 层及前缀外非第三轮，须共同分配余量。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查共同阶具有多个素因子时的原生支撑消元。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-129
Lane / sub-task / target: A / 原生方向小系数消失式 / D-ARITH
Headline (one sentence): 任意奇阶方向的最小正求值可由系数绝对值至多 1 的线性项数多项式取得。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (F1) 两 gcd 等于在 O 消失的整系数式于 (±3,±5) 的最小正值 M，可用总次数 ≤53S、至多 376D 项、系数 0,±1 的式子达到。
Hypotheses / conditions (verbatim): D>1 奇，(u,v,D)=1，r,w 为 FLAT.md §1 约化基，S 为两向量坐标绝对值的最大者。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-58。
Proof location (section numbers of this report): FLAT.md §§1,4
Most fragile step: p|D 时几何和可能只留一重 p。五重交叠使用与实际数字无关的支撑上包络。
Numerical checks done (what, code location, result): code/flat.py，5608 个全枚举及 48 个大样本，20 个 (M,D)>1。
What this does NOT show: 多项式存在不估计 M 的平均大小。
Inputs still missing for the target: 各轨道协同消去的求值界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把同一变换用于整阶对，消去方向指标。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-130
Lane / sub-task / target: A / 方向求值所需支撑 / D-ARITH
Headline (one sentence): 若最小正值达不到短向 cyclotomic 值，次数必须支付长边损失。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (F4) 给达到 ±M 所需次数与项数下界。D=3^i5^j>1 且 M<T_r 时次数至少 2S/15；D 为素数时项数至少 D。
Hypotheses / conditions (verbatim): (F1) 的轨道和符号，整数多项式在全轨道上消失，求值为 ±M。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-57,129。
Proof location (section numbers of this report): FLAT.md §§2,4
Most fragile step: 若每个分量恒为零，须在普通整系数环中整除，否则限制到一个分量计数。
Numerical checks done (what, code location, result): code/flat.py，5654 个 M<T_r，2 个 M=T_r，均核过。
What this does NOT show: 未限制较大倍数求值可用的次数。
Inputs still missing for the target: 消失多项式的实际求值抵消。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 区分单轨道与共同消失于整张网格的次数成本。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-131
Lane / sub-task / target: A / 受限多项式算术归约 / D-ARITH
Headline (one sentence): T 等价于每个有限阶窗存在一组系数绝对值至多 1 的非零求值证书。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): T 当且仅当 FLAT.md §3 的 S_±，只在准确方向上选择 (F2) 规模的非零求值，再取饱和和 (C2) 根数。
Hypotheses / conditions (verbatim): D>1 奇，全部原始方向按单位商去重，符号均取，阈值 10^7，schedule C。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-58,113,123,129。
Proof location (section numbers of this report): FLAT.md §§3–4
Most fragile step: 非最优式可能引入伪因子，使用 (C2) 模量整除和 (Y3) 正性。
Numerical checks done (what, code location, result): code/flat.py，Y=5 小窗 22 个非平凡方向与 (D5) 对齐。
What this does NOT show: 不主张 S_± 已证。
Inputs still missing for the target: 可求和的选取上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 优先消除逐方向的平方费用损失。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-132
Lane / sub-task / target: A / 第 21 层分裂因子 / D-ARITH
Headline (one sentence): 四个 2698687554-bit 模数与同一 cyclotomic 取值的 gcd 全为 1。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): k=21，(D3) 的 -1、1 两项和 (D4) 的 -3、3 两项全部精确等于 1。
Hypotheses / conditions (verbatim): m=3^19，U=3^m，W=5^m，M_+=U^6+U^3+1，分别对 W±U 及 W±1 求 gcd。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-59,66,111；TOWER_DATA.md §§5–8。
Proof location (section numbers of this report): TOWER_DATA.md §9.1
Most fragile step: 方向标签只在指定式号中解释，位数与指纹不能代替大 gcd。
Numerical checks done (what, code location, result): code/ninth.cpp、offdiag.cpp 与对应 check.py，120 行及 72 行检查通过。
What this does NOT show: 四个分裂支不等于完整 g_21 或 Q_21。
Inputs still missing for the target: 本层等阶还缺 7 个分支，异阶还缺 3 个。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按分支重放较长模数并重组总乘积。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-133
Lane / sub-task / target: A / 整阶对原生求值 / D-ARITH
Headline (one sentence): 同一阶对的全部方向可合用一个次数至多 20H 的小系数见证。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 式 (F5)，且将 §3 改为每个阶对每个符号仅选一式的命题仍与 T 等价。
Hypotheses / conditions (verbatim): 奇正整数 h,g，H=max(h,g)>1，x=±3，y=±5。消失要求整张原始根直积。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-14,56,113,123,129,131。
Proof location (section numbers of this report): FLAT.md §5
Most fragile step: 四个 Bézout 改正行需避开双轴几何和的每一项，第二轴基数为 5，端点可需 3 份。
Numerical checks done (what, code location, result): code/flat_grid.py，2912 个小阶格直接作两次首一除法，再测 37 格，全部通过。
What this does NOT show: 尚未在大 H 上选出全局费用低于 11/250 的式子。
Inputs still missing for the target: 须量化求值的消去。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查非零条件与小高度核向量的关系。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-134
Lane / sub-task / target: A / 后位障碍的统一算术筛 / D-ARITH
Headline (one sentence): 对两个固定根式域和有理数域，跨全部筛模数的平滑误差和有显式界。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): WINDOWS.md (A1)，对每个环和尺度仅留一个可能的实特征项，绝对误差和 ≤ y^(−50)。
Hypotheses / conditions (verbatim): WINDOWS.md §1 的 r=3,5，D=r^k，k≥2，4|J，J≥2^170000，D≤J，T=2^J，T≤t<2T，d≤2^floor(y/t^6)，(d,30)=1，按 W_t 权。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-89,90；NORM.md (N1)–(N5)，HIGH.md §2。
Proof location (section numbers of this report): WINDOWS.md §§1.1–1.4
Most fragile step: 截断前缀在大导子估计中须按本原字符求，只有进入权的区间才换回诱导。实例外按一整个类保留。
Numerical checks done (what, code location, result): code/windows.py 核 27000 个形式对数恒等式，264 个本原均方样本，5588 个 Fourier 前缀点和 720 个权的浮点检查。
What this does NOT show: 没有给未加权的阶计数以平均误差，未作任何精确阶上界的外推。
Inputs still missing for the target: 需在赋值和平方筛后仍有足量标号，再对所有后置集合统一。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用 (A1) 先排小素数集合，另用双线性多项式的上筛控制极大因子。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-135
Lane / sub-task / target: A / 任意后置素数的筛损失 / D-ARITH
Headline (one sentence): (A8) 的真实素数在任一倒数和不超过 J/64 的相对小素数禁制后仍有至少 T^(7/8) 的调和量。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): (A9) 同时对每个有限 B 成立，(A10) 控制高至 2J+1 个小因子或单个相对大因子的调和量。
Hypotheses / conditions (verbatim): WINDOWS.md §§1,2 定义的 4|J、J≥2^170000、D=r^k≤J、r=3 或 5、k≥2，T=2^J；V 取 (A8) 的全体。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-03,95,134。
Proof location (section numbers of this report): WINDOWS.md §§2.1–2.4
Most fragile step: 在所有 W_t 上共用 T，一次除去极大 q，不能把低 q 的 m 约束误作精确阶条件。
Numerical checks done (what, code location, result): code/window_sieve.py 核 48 盒、1024 个例外积、1020 个奇截断、四个真实面板各 32 个子集。
What this does NOT show: 未把收到的调和量称为目标命中量，未给原 T 的下界。
Inputs still missing for the target: 同一份 targets 在每条路径上处理后置组合。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用坐标的联合平均与两解碰撞数代替逐位最坏值。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-136
Lane / sub-task / target: A / 未读位的联合平均 / D-TAIL
Headline (one sentence): 允许不同素数使用不同轴的同一个未读位，所有低阶组合的超额可由同一组真实 targets 压低。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): POSTERIOR.md (A11)–(A13)，多个未读素数联合平均的重值总损失受 D_p 控制，可使 ∫Δ≤2^−floor(T^(1/5)/2)。
Hypotheses / conditions (verbatim): WINDOWS.md (A8) 的全部 V，4|J，J≥2^170000，D=r^k≤J，r=3 或 5，k≥2，固定任意一类，00 类可限非零 targets。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-135，fibrekit 周期定义 @8f548b4f0b。
Proof location (section numbers of this report): POSTERIOR.md §§1.1–1.4
Most fragile step: (A12) 用相对当前点的平移，跨两轴并不单射。平均未选坐标后才有比值均匀。
Numerical checks done (what, code location, result): code/posterior.py 全环面核 32 样本，10 例有重值，轴内无重值，另核 4 个小 J。
What this does NOT show: 不是对任意给定 V targets 的结论，未对先前观测条件化。
Inputs still missing for the target: 用条件平均的可替换性消除路径对后置集合的选择。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用实际需要的轴做奇阶包含排除。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-137
Lane / sub-task / target: A / 允许后位倒数和增长的自适应次序 / D-TAIL
Headline (one sentence): 同一组真实 targets 对所有容许树都有 Eβ_*≥P(H≤J/64)−2^−s，故这类动态推迟次序在原核下无法收尾。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): POSTERIOR.md (A14)。对 V 的实际支撑，无论先前观测及伴随 targets 如何，尾单测或加早轮均有 §2.3 的排除结论。
Hypotheses / conditions (verbatim): WINDOWS.md (A8) 的 V，D=r^k≤J，r=3,5，k≥2，4|J，J≥2^170000，T=2^J，s≥100，n≥0，n+s≤floor(T^(1/5)/2)，每路径标记轮以前活动轮数≤n，树、核、标记轮和按素数计的 H 如 POSTERIOR.md §2。固定任一类，00 可全非零。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-60,61,96,97,135,136。
Proof location (section numbers of this report): POSTERIOR.md §§2.1–2.4
Most fragile step: 只有乘上 (A15) 才能对单个 p 的不同选轴同时平均。奇截断先用于命中，再估均值损失。
Numerical checks done (what, code location, result): code/posterior.py 32 树，每类 16 种掩码，逐组分数差零，另核 β、f 及奇截断。
What this does NOT show: 不涵盖原 schedule C，并未证明覆盖或反驳 (N)。
Inputs still missing for the target: 原 T 的小阶计数及其它揭示顺序的统一上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验同一棵树多个标记轮的合计约束，尝试去除过严的早轮数上限。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-138
Lane / sub-task / target: A / 自适应树的面板边际 / D-TAIL
Headline (one sentence): 只记录每个早轮对指定面板新坐标的边际概率比，无关早轮不受数量限制。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): (A16)–(A18)，按同一原核的真实 β_* 计，路径边际比的倒数给带权坏质量界，早期信息 I_E≥N(P(H≤J/64)−Eβ_*)−1。
Hypotheses / conditions (verbatim): P-NTAIL-137 的参数和树，只删除 n,s 对旁侧事件和早轮的全部限制。V 有 (A11) 的固定 targets，外部 targets 任意。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-135,136,137。
Proof location (section numbers of this report): POSTERIOR.md §§3–3.2
Most fragile step: 先改每步在 E 上的边际，再用原条件核采其它数字。a_i=0 时补均匀而非除以零。不能用终端密度直接替代路径乘积。
Numerical checks done (what, code location, result): code/postmix.py 的 8 树有 567000 个末分支，所有 G 边际恰好均匀，含 4796 个零比值。
What this does NOT show: 不把 I_E 与正部或二阶费用当作同一量。
Inputs still missing for the target: 原顺序可能有大量后位。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把 (A17) 同时作用于多个标记，按路径去重。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-139
Lane / sub-task / target: A / 多个动态标记的原核排除 / D-TAIL
Headline (one sentence): 真实新层可以使每个合格的不同标记轮平均支付近 1，容许插入任意多无关活动轮。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): (A19) B≥B₊≥E R_*−m 2^−s。§4.2 两种递推下若每批至多 w 位且满足相应后置限制，则 B₊≥ceil(m/w)−m 2^−s，四类各自均可任意大。
Hypotheses / conditions (verbatim): POSTERIOR.md §4。m 个不交 (A8) 面板，后一递推按 §4.2 先筛掉前面板范围的 q，H_j≤J_j/128，其它用 J_j/64。s≥100，原核 0<δ≤1/2，标记和活动轮计数按 §4.1 或 §4.2。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-135–138。
Proof location (section numbers of this report): POSTERIOR.md §§4–4.2
Most fragile step: 按路径对不同轮去重。第二种递推的筛损必须在取 targets 之前由 (A9) 付清。
Numerical checks done (what, code location, result): code/postmix.py 逐树检查首、次标记允许合并的去重，四类各两树。
What this does NOT show: 未断言不带这些次序限制的树有大正部，未改变原 T 或 D-CRIT 的状态。
Inputs still missing for the target: 原尾部的联合阶重复及未推迟次序。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 转查 primitive gcd 所蕴含的额外整除约束。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-140
Lane / sub-task / target: A / 真实投影的平均二阶代价 / D-ARITH
Headline (one sentence): 按共同低位约数的行和分布平均后，两轴共同阶下的权可取 (L1)。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): MOMENT.md (L1)–(L4)，t_p 任意非负；A_p²≤max(1,DK/(uH))，零目标的实数统计量 z_p(d) 对所有 d 同为 0 或同为 1。
Hypotheses / conditions (verbatim): 任意有限惰性面板、四类之一、每个 target 在全域固定，按素数递增揭示完整 primary，δ 至 31 为 1/4、之后 1/5，包含任意先前 targets。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): R01/S1 §§2–5 @8f548b4f0b，P-NTAIL-19,20,29,45。
Proof location (section numbers of this report): MOMENT.md §§1.1–1.3
Most fragile step: 对固定的非零 target，所有子陪集对共享同一份解对数和方差；跨 d 求平均后才和完整零线取大。
Numerical checks done (what, code location, result): code/moment4.py 核 280 个零、53930 个非空非零投影、384 个共同低位 pair。
What this does NOT show: 未控制原 schedule C 的 (9) 纯阶费用；乘 t_p 并不改变原核。
Inputs still missing for the target: 将同一 D 的平方降成可求和的逐素数价格。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用互异奇数的层集计数给尖锐常数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-141
Lane / sub-task / target: A / 共同阶的逐项幂权 / D-ARITH
Headline (one sentence): 互异正奇系数的逐项费用有精确的积分判别，四次幂最佳常数为 9/8。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 对任意非降正函数 g₀，F 为它从零开始的积分，(L5) 的最优常数是 ∫dt/g₀(t)。若 g₀=t(1+log t)^α 在 t>1、低段恒为一，α≥0 时临界为严格 α>1。
Hypotheses / conditions (verbatim): g₀ 在 [0,∞) 处处有限、正、非降；任意非负 a_i 和两两不同的正奇 m_i。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 无外部输入。
Proof location (section numbers of this report): MOMENT.md §2
Most fragile step: 下界使用逐层单调整数 N 和严格递增奇数，按长度取 a_i 后除端点外层层取等。
Numerical checks done (what, code location, result): code/moment4.py 正反序 500 组，三次 30 万项的比值大于 1.332198−0.000001。
What this does NOT show: 形式价格的最佳性不等于真实素数 distribution 达到最坏值。
Inputs still missing for the target: 按实际 p 在同一 D 排序且不过付稀疏项。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 将 (L4) 和四次幂逐项权与单事件 L² 范数合并。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-142
Lane / sub-task / target: A / 每个素数独立计算的算术分布输入 / N-COND
Headline (one sentence): (L8) 或仅使用等差数列计数的更弱版本，均足以推出 (N)。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): S_loc ⇒ (N)，S_win 或 S_AP 各自也足够。可用 (L9) 的分数分配。
Hypotheses / conditions (verbatim): S_loc：按 MOMENT.md §1 及 (L7)，对每个整数 Z>400000000，∑_{400000000<p≤Z,p≡3 mod 4 素} f_p((p−1)/(2D_p))≤29/125。独立替代版把该自变量换为 §3 的 j_win 或 j_AP；(L9) 独立版仅把单项换为明列的 inf，F 及 C_F 按 §§2,3.2。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-04,45–47,140,141；R01/S1 §§2–5 @8f548b4f0b。
Proof location (section numbers of this report): MOMENT.md §§3–3.2
Most fragile step: 同一 D 上的奇数秩必须互异；第一部用平方，支付 Λ_p 的一部用单项范数。两部沿同一个历史。
Numerical checks done (what, code location, result): code/moment4.py 五个独立窗口核对整数价格，20 亿的正式结果见 §4。
What this does NOT show: 未给原 T，也没有声称 S_loc、S_win、S_AP 已由 GRH 推出。
Inputs still missing for the target: 任一明确写出的无穷素数分布界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 以整数区间检验三种逐项权及去掉 Λ_p 后的强版本。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-143
Lane / sub-task / target: A / 逐项条件的有限检验 / N-COND
Headline (one sentence): 二十亿内三种 (L7) 部分和上端点为 0.143767、0.096383、0.059317；去掉单项范数均已超支。
Claim type: FINITE COMPUTATION
Polarity: NEUTRAL
Exact statement(s): MOMENT.md §4 表及投影计数，A_p²>1 的有 5094 个，不用 Λ_p 的最小总和已大于 5.3689。
Hypotheses / conditions (verbatim): 400000000<p≤2000000000 的全部 38443908 个惰性素数，Y=400000000，(L1),(L7) 全权。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-115,140–142。
Proof location (section numbers of this report): MOMENT.md §4
Most fragile step: 权是从原始 Y 开始计，AP 价只问素性；投影 K 的取整必须对两个大小分别作。
Numerical checks done (what, code location, result): code/moment4.cpp、moment4.py、receipts/moment42b.txt，5 个独立完整小窗及 4 亿至 20 亿整数复验。
What this does NOT show: 三种有限和未裁定对应无穷输入，不能与原 T 的门槛直接比较。
Inputs still missing for the target: 更高范围内的相应分布。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用只取 A≥1、M≥u 的下界在大窗主动反驳。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-144
Lane / sub-task / target: A / S_loc / D-ARITH
Headline (one sentence): 四亿到两百亿的光滑筛后子集已经否定了 S_loc。
Claim type: FINITE COMPUTATION
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): P⁺((p−1)/2)≤10000 的 59273776 个真实惰性素数，(L10) 的 m 列和至少 0.262140451598761，乘 8/9 仍至少 0.233013734754454>0.232。
Hypotheses / conditions (verbatim): 无。下端 Y=400000000 固定，区间左开右闭。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-140 至 143，同一分支 98727fbfb。
Proof location (section numbers of this report): MOMENT.md §5，式 (L10)。
Most fragile step: 只在当前素数上加光滑筛，计前驱和排名时不加。
Numerical checks done (what, code location, result): code/moment_floor.cpp、.py，mf2.txt、mf20.txt，五窗独立有理核验及一窗与 P143 分段计数一致。
What this does NOT show: 没有否定 T、(N)、更弱排名或任意权重的 (L9)。
Inputs still missing for the target: 原生重数在筛后及一般余集的有效上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验对所有可变拆分和局部排名的适用性。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-145
Lane / sub-task / target: A / 同阶重数 / D-ARITH
Headline (one sentence): 在同阶序号互异的信息类中，最佳逐项非线性价格恰为同序重排后的平方积分。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 任意有限正权和非负幅度，满足 (R1) 的任意序号价格按原权加总，最小值等于 (R2)，单位幅度化为 (R3)。
Hypotheses / conditions (verbatim): 无。函数各自取有限非负实值，须满足每个子集及所有非负参数的 (R1)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足，应用位置参照 P-NTAIL-140、141。
Proof location (section numbers of this report): RANK_POOL.md §1。
Most fragile step: (R1) 对所有幅度同时有效，需延伸到样本范围外，且横坐标为零时仍须等号。
Numerical checks done (what, code location, result): code/rank_model.py，125 小模型，构造合价与逐对格点核验，另有 548 个真实素数的两种序号。
What this does NOT show: 不保证保留 D 分组的 (R4) 左边也取等。
Inputs still missing for the target: 相应无穷分布和的有效估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验可任意拆分的对应对偶值。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-146
Lane / sub-task / target: A / 单项范数拆分 / D-ARITH
Headline (one sentence): 允许各素数单独拆分后，所有合格序号价格的最佳范数仍有准确对偶公式。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 对正幅度上限及非负单项完整范数，(R5) 等于 (R6)，内部只需按 c_p 非增的前缀。
Hypotheses / conditions (verbatim): 无。有限同序号列，w_p,A_p>0，N_p≥0。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-145，有限凸交换及层集相容性在正文证明。
Proof location (section numbers of this report): RANK_POOL.md §2。
Most fragile step: 单个 x 要同时实现所有高度的最小值，靠最大最优集合的嵌套。
Numerical checks done (what, code location, result): code/rank_model.py，125 个模型逐层核对全部子集、完整整数盒最优值及离散拆分对偶下界。
What this does NOT show: (R6) 未给无穷全素数总和上界。
Inputs still missing for the target: 真实指标分布的有界性。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用下整单项和对偶可行函数尝试否定此类最宽条件。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-147
Lane / sub-task / target: A / S_rank / N-COND
Headline (one sentence): 按互异序号的全部最优价格分段合并即给出另一条只读单素数阶分布的充分命题。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): (R7) 任一版本或逐 top 的版本蕴含 (N)。同一序号下 (L9) 蕴含 (R7)。
Hypotheses / conditions (verbatim): 任选固定 j=m、win、AP 之一。对每个整数 Z>400000000，按 RANK_POOL.md §3 的数据有 ∑_B(β_B+Y_B(Z))²<1。可独立改为对每个这样的 Z 都有 ∑_B(β_B+√(∑_{q∈B}Y_q(Z)²))²<1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-140 至 142、145 至 146，AXIS.md §4，W4-R01-S1 §§3–4 于 8f548b4f0b8222cc48808a6609aefc6d57b082e7。
Proof location (section numbers of this report): RANK_POOL.md §3。
Most fragile step: 每个序号函数须在整段通用，原子范数和段前缀必须在同一历史上。
Numerical checks done (what, code location, result): code/rank_model.py 的 125 个小模型、548 个真实素数核验。前缀、零线及低位检查见前件。
What this does NOT show: 未证明 (R7) 成立，不蕴含原 T。
Inputs still missing for the target: 保留足够多算术信息的真实分布上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对折扣及拆分全部自由的 (R7) 作严格下界检验。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-148
Lane / sub-task / target: A / S_win / D-ARITH
Headline (one sentence): 四亿到千亿筛后素数的正项子和又否定了从窗首数奇数的版本。
Claim type: FINITE COMPUTATION
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): 207772095 个 P⁺((p−1)/2)≤10000 的惰性素数在 (L10) 的 win 列和至少 0.278323594274290，乘 8/9 后仍至少 0.247398750466036。
Hypotheses / conditions (verbatim): 无。Y=400000000，新增窗 (20000000000,100000000000]，旧窗不改。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-143、144，代码主体 42e16b1c9。
Proof location (section numbers of this report): MOMENT.md §6。
Most fragile step: 跨窗不重置前驱计数起点。
Numerical checks done (what, code location, result): code/moment_floor.cpp、.py，新增 mf100.txt 与原两窗，最大 m=23939，按段读取整网格。
What this does NOT show: 未否定 S_AP、(L9)、(R7) 或 T。
Inputs still missing for the target: 真实阶分布的全上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把同一窗独立压缩为任意拆分的下界。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-149
Lane / sub-task / target: A / 对偶取证 / D-ARITH
Headline (one sentence): 每个有理阶梯方向都能给任意同序号函数及任意拆分的同时下界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 任取满足 (R8) 的正权及非负比，(R9) 下界所有 (L9)，各列 (R10) 的最小值之和除以 2^60 下界 (R5)。
Hypotheses / conditions (verbatim): 无。应用 (R10) 时 d 的分母整除 2^60，阶梯分点为本列前缀，系数为非负整数且非全零。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-140 至 142、145 至 147。
Proof location (section numbers of this report): RANK_POOL.md §4.1。
Most fragile step: 降低 A_p 与区间长度需对每个固定拆分同步做，随后再允许重新优化。
Numerical checks done (what, code location, result): code/rank_model.py、rank_fit.py 对 125 组全部三分网格用 9 次所得最佳证书检验。
What this does NOT show: 下界未尝试估计实际 T。
Inputs still missing for the target: 保留真素数依赖的上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在通过平滑筛的大窗检验这些下界。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-150
Lane / sub-task / target: A / S_rank(m) / D-ARITH
Headline (one sentence): 两种逐项余因子序号的 (L9) 都失败，整段任意序号价格也无法救回 m 版。
Claim type: FINITE COMPUTATION
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): 四亿到千亿的筛后 207772095 项，m、win 版所有 (L9) 和分别至少 0.287209618077221、0.242733227663273，(R7) 的 m 版至少 1.013913586877057。
Hypotheses / conditions (verbatim): 无。使用 (R7) 定义的固定六段前缀数字和 (R1) 信息类。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-145 至 149，脚本主体 be510a08d。
Proof location (section numbers of this report): RANK_POOL §4.2
Most fragile step: β 是待否定条件内的数字，非实际前缀下界。每段共同使用函数，不能逐 D 另选。
Numerical checks done (what, code location, result): code/rank_pool.cpp、.py，rank_fit.py，三窗和十种小表逐单元验算，24 次有理下界。
What this does NOT show: 不否定更细 top 价格、AP、实际 (9) 或 (N)。
Inputs still missing for the target: 更少放宽的算术输入与有效界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 另检验 win 版允许任意函数及全部拆分的值。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-151
Lane / sub-task / target: A / g_21 / D-ARITH
Headline (one sentence): 第 21 层等阶余项中两个负号方向的合并 gcd 为 1。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): k=21、m=3^19、U=3^m、W=5^m，gcd(M_+,W²−UW+U²)=1。
Hypotheses / conditions (verbatim): 无。式 (D3) 的 −47 标签。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-107、132，TOWER_DATA.md §6 的 (D3)。
Proof location (section numbers of this report): TOWER_DATA.md §9.2。
Most fragile step: 模数与余数的方向符号，Python 大层未重新做 gcd。
Numerical checks done (what, code location, result): code/ninth.cpp、ninth_check.py，5397375108 bits，4884.12 s，6297704 KiB，模数指纹 185325121，校验 121 行。
What this does NOT show: 未完成整个 g_21 与 Q_21。
Inputs still missing for the target: 等阶余六支、异阶余三支及无穷有效界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 依次补齐其余独立模数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-152
Lane / sub-task / target: A / abc 计价 / N-COND
Headline (one sentence): 任意三项 Laurent 恒等式的几何 radical 节省都由一个普通多项式的重数控制，单点高度损失常数对两组底数最佳。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 以 (C1) 允许约分后素数完全消失。每个非零对数导数 G 满足 (C5)，且 h(R)−H≥min(α,β/2)s_z。两组权重在 (1,1) 均取等。
Hypotheses / conditions (verbatim): 无。三项非零有理 Laurent 多项式，A+B=C，约去公共因子，A/B 非常数，0<α≤β。标准 abc 假设只在 ABC.md §1 逐字说明计价来源。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足。重数到原生整除的复核参照 P-NTAIL-53。
Proof location (section numbers of this report): ABC.md §§1–2。
Most fragile step: 约分后 p 不再计入 radical 时要用最高重数，三阶相等时要同时查看两个 Euler 导数。
Numerical checks done (what, code location, result): code/abc_cost.py，81 组输入、2349 个原始根点测试，两真素数上验算额外扣减。
What this does NOT show: 没有否定 abc 猜想或它的一般推论。
Inputs still missing for the target: 避免只用几何重数及首项高度的算术信息。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把所有这些价格与形式扭点见证同时核对。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-153
Lane / sub-task / target: A / 三项 abc / N-COND
Headline (one sentence): 即使同时给所有乐观三项几何价格和真实素数投影，也排除不了费用远超 0.044 的截阶数据。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): TORUS.md 第一组前 30000 个投影满足全部 (C2)，按形式阶 (D,D) 的 (9) 大于 0.4955。9,25 的未开根价格可给全部 110000 个投影，分轮的整块次序任意皆超 1。真实阶同一面板费用小于 10^-19。
Hypotheses / conditions (verbatim): 只给 ABC.md §§1、3 所列信息，不给完整阶同余。无外部假设。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-53、54、152。
Proof location (section numbers of this report): ABC.md §3。
Most fragile step: 高度按代换后实际支撑计，(C2) 是信息测试，不是 abc 的一般逻辑推论。
Numerical checks done (what, code location, result): code/abc_cost.py 的有理常数、TORUS.md §4 原投影表与方向最大重数。
What this does NOT show: 不是原生 T 反例，不是 abc 的逻辑独立性。
Inputs still missing for the target: 真实原生阶上的算术输入。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 辨识重数之外可由真实整数代入获得的节省。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-154
Lane / sub-task / target: A / abc 与 Hasse 比较 / N-COND
Headline (one sentence): 非稳定不可约因子的全次数重数测试可由三项几何价格反向推出，至多相差常数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 若奇阶扭点满足每个 (C2) 的 ε=0 版本，则任一有理 Laurent 不可约非单位 P 且 P 不整除 P(X²,Y²)，均满足 (C8)。
Hypotheses / conditions (verbatim): 数学信息类之间的蕴含，无外部假设。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-152，P-NTAIL-53 的 Galois 轨道证明。
Proof location (section numbers of this report): ABC.md §4。
Most fragile step: 平方拉回不引入重因子，须先在 Laurent 环除去单位。
Numerical checks done (what, code location, result): code/abc_cost.py，40 个非稳定不可约小例，原式、平方代换、squarefree part 和局部重数。
What this does NOT show: 未以 abc 推出任何超出几何模型的界。
Inputs still missing for the target: 能控制非零求值的实质算术信息。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 试用按整数代入计价的三项分解。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-155
Lane / sub-task / target: A / S_rank(win) / D-ARITH
Headline (one sentence): 四亿到四千亿筛后子集排除了采用窗口序号的任意分段价格和任意拆分。
Claim type: FINITE COMPUTATION
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): 592652497 项按 (R8) 降价后，(R7) 的 win 与 m 版分别至少 1.013904949009566、1.049709893830867。
Hypotheses / conditions (verbatim): 无。固定 (R7) 六段的数值和整段共用序号函数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-145 至 150，afbc994e5。
Proof location (section numbers of this report): RANK_POOL.md §4.3。
Most fragile step: 须先合并四窗再取最小，不能把分窗结果直接相加。
Numerical checks done (what, code location, result): code/rank_pool.cpp、.py、rank_fit.py 及四张收据，新增窗 2084.18 s、12940 KiB。
What this does NOT show: 不涉及逐 top、AP、保留共同阶相等的条件或 T 的真假。
Inputs still missing for the target: 更精细但仍可求和的真实算术信息。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 改为只保留同一素数上两阶的对称参数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-156
Lane / sub-task / target: A / 对称阶参数 / D-ARITH
Headline (one sentence): 只要 gcd 至少为约分阶乘积的平方，共享目标下的加权投影费用至多为整线价。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (S1)：惰性 p>400000000，B(s)=1 或 D>300001 且 u≥s² 时，任意固定目标的 ∑_{d|r}ρ_r(d)z_p(d)≤1。
Hypotheses / conditions (verbatim): 无外部假设。D=[h,g]，u=(h,g)，s=D/u，用 (L3) 的真实投影。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-20、140 的交点与投影证明。
Proof location (section numbers of this report): SYMMETRIC.md §1。
Most fragile step: d≤s 时 T_d<300 强迫完整命中用大 p 分支，d>s 时须用奇数间至少差 2。
Numerical checks done (what, code location, result): code/symmetric_lemma.py，全部有理数界，400 组形式样本，四类 54040 个非空真实投影。
What this does NOT show: 未证明单个投影都 ≤1，未控制同阶重数。
Inputs still missing for the target: 真实原生共同阶的重数及 u<s² 的费用。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用 u,D 定义不需分辨轴向的总价。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-157
Lane / sub-task / target: A / 对称共同阶 / N-COND
Headline (one sentence): 同一 D 的 gcd 计数一次平方足以控制所有轮，无需识别两阶的方向或比较不同 D。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): (S7) 推出 (N)，其免分解版本也足够。
Hypotheses / conditions (verbatim): S_sym：每个整数 M≥1，∑_{1<D≤M,D 奇} b_q W_D (∑_{u|D}𝒜(D,u)c(D,u))²≤29/125，Y=400000000、δ 及六个 b_q、c 和 𝒜 逐字如 SYMMETRIC.md §§2.1–2.2。独立可替代假设 S_sym⁺ 为同一式中 c 全换为 (S5)、(H2) 定义的 c⁺。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-14、47、140、156，R01/S1 §§2–5 基点 8f548b4f0。
Proof location (section numbers of this report): SYMMETRIC.md §2。
Most fragile step: 分割 J_D 时乘积测试要取素数全幂，(L4) 只替换实际投影的最后上界。
Numerical checks done (what, code location, result): P-NTAIL-158 的五窗及共同阶前缀。
What this does NOT show: 尚不能由标准假设推出 (S7)，也不声称原价 T。
Inputs still missing for the target: 所有 D 的对称重数算术控制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 确定新增平方费来自哪一种共同阶集中。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-158
Lane / sub-task / target: A / S_sym 重放 / D-ARITH
Headline (one sentence): 真实二十亿窗口给对称投影条件留下余量，已否定 (S8) 的统一替代。
Claim type: FINITE COMPUTATION
Polarity: NEUTRAL
Exact statement(s): 400000000<p≤2000000000 的完整惰性面板，(S7) 子和在 [0.039031574063247451,0.039031574065329536]，(S8) 改价下界 0.491589692150218947。
Hypotheses / conditions (verbatim): 采用 (S6) 的明确整数舍入和六段权，原生前缀计数核对另用 D≤300001。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-93、115、156、157。
Proof location (section numbers of this report): SYMMETRIC.md §3。
Most fragile step: 每组必须先加振幅再平方。两个不同截断不可互当完整阶窗。
Numerical checks done (what, code location, result): code/symmetric.cpp、.py，五个小窗和 38443908 项，十亿以下不同共同阶 38357033 个。
What this does NOT show: 下界只否定统一采用 (S8) 的方案。
Inputs still missing for the target: (S7) 剩余部分，含同阶重复项。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验尽量少用阶分解的全局解析估计。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-159
Lane / sub-task / target: A / 差值的跨阶估计 / D-ARITH
Headline (one sentence): 任意指数集全体差值 gcd 的乘积恰为一个有限行列式族的饱和公因子。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (D1) 在每个 m≥2 的整数指数集上成立，任取列格有 (D2)–(D3)，矩形给 (D4) 的 5/⌊√m⌋ 统一节省。
Hypotheses / conditions (verbatim): 无。G(n)=gcd(9^n−1,25^n−1)，允许偶指数和公共质因子。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 初等独立证明，真实阶采用基点 8f548b4f0 的 fibrekit。
Proof location (section numbers of this report): DIFFERENCE.md §§1–2。
Most fragile step: 必须在每个素数幂下选同一生成元以保留所有差值对的重数，2 单列。
Numerical checks done (what, code location, result): code/difference.py，105 组满阶子式 gcd、323 个矩形、9900 次列格投影。
What this does NOT show: 不说明单个孤立阶的 log gcd 有平方根节省。
Inputs still missing for the target: 跨任意稀疏共同阶的更小费用。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验所有列格一起使用的分辨率。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-160
Lane / sub-task / target: A / 区间稀疏性 / D-ARITH
Headline (one sentence): 任意短等差数列都有长度的平方根节省，每个倍增区间的大 gcd 个数有显式四次界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (D5)：∑_{j<N}log₃ G(x+jd)<8√N(x+2(N−1)d)；(D6)：[X,2X) 中 log₃ G(n)≥εn 的指数少于 4096/ε⁴ 个。
Hypotheses / conditions (verbatim): x,d,N 是正整数；X≥1、ε>0 实数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-159。
Proof location (section numbers of this report): DIFFERENCE.md §3。
Most fragile step: 数列不必通过零，须同时计满所有差值重数；短区间终点可取等。
Numerical checks done (what, code location, result): code/difference.py，13440 组数列，270394 组坐标范围，2000 个阈值。
What this does NOT show: 仍允许单个共同阶超支，不含无效的最终例外起点。
Inputs still missing for the target: 对孤立格和稀疏聚集的强控制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把窗口计数改写成对全部阶分布的障碍测试。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-161
Lane / sub-task / target: A / 差值行列式的高位 / D-ARITH
Headline (one sentence): 真实底数在行列两端升到任意素数幂的价格可合并在一个一般行列式上。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (D7)–(D11)，任意互异 T、互异列 B，对 p>5 的行列付费可逐 p 取大，首层不超过同一 Laurent 多项式的重数。
Hypotheses / conditions (verbatim): 无，9 和 25 取真实值。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-159。
Proof location (section numbers of this report): DIFFERENCE.md §4。
Most fragile step: 行组按模 E 分开后仍要对每个子式共同归一到主单位群。
Numerical checks done (what, code location, result): code/difference_lift.py，1200 个真实及人工矩阵、1470 组尺度核对。
What this does NOT show: (D8) 只给重数的下界，不含每个子式的所有局部抵消。
Inputs still missing for the target: 可超越高度差额的统一算术条件。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验所有 p-adic 阶提升能否排除截阶障碍。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-162
Lane / sub-task / target: A / 相容局部 lift 的极限 / D-ARITH
Headline (one sentence): 允许全部列格、全部升幂的两端价格及其 Laplace 组合，仍可由独立的局部数据同时通过。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): DIFFERENCE.md §5 的两套标号同时符合 (D8) 左端乃至其中的递归加强 <0.456R，(9) 分别 >1.982 和无界。
Hypotheses / conditions (verbatim): 只要求每个 p 内相容的指定局部底数，允许各 p 不同。有限版保留真实模 p 的幂投影，无限版只保留 (M6) 的精度。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-53、54、92、159、161。
Proof location (section numbers of this report): DIFFERENCE.md §5。
Most fragile step: 在 Laplace 递归中两个额外和都只按不交的行列对合计，首层先按整项取小。
Numerical checks done (what, code location, result): code/difference_lift.py，新增赋值取大后有 129 个严格增加的矩阵。
What this does NOT show: 它们的局部 lift 不是共同整数 9、25 的真实 lift，不反驳 T。
Inputs still missing for the target: 利用不同 p 之间的同一整数代入。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 转向同一个整数点产生的同时余数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-163
Lane / sub-task / target: A / 整块次序与参数 / D-ARITH
Headline (one sentence): 无平方等阶的 (9) 可按支撑并分组，乘法格有精确的最优排序和固定次序的最小价。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): ENDPOINT.md (O1)–(O4)，含拆开同一素数两轴的价格下界。
Hypotheses / conditions (verbatim): 每个 D 为非空奇无平方因子积，h=g=D，整块或一轮一素数一轴，最后一位计费，0<δ≤1/2；(O2)–(O3) 用正乘法权。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 8f548b4f0 W4-R01-S1 §5 (9)；P-NTAIL-33。
Proof location (section numbers of this report): ENDPOINT.md §1。
Most fragile step: 按两端的并决定最后一位，不把单端缺席的分法错误计入。
Numerical checks done (what, code location, result): code/union_top.py 检 2400 种排列、13640 个有序对；code/endpoint.py 三种低位共 40695 次及 13565 个换位。
What this does NOT show: 不提供任意稀疏面板的联合最优算法，也不排除改用真实并集。
Inputs still missing for the target: 一般原生重数的控制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用 (O4) 证明任意参数的临界下界。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-164
Lane / sub-task / target: A / 逐格上限的集中 / D-ARITH
Headline (one sentence): 两类 Euler 权在临界点的窄窗概率都是 1/√a 量级，负号表固定一处后仍有双边界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 以 (O5) 参数有 (O10)–(O17)，包括负号表双端同时落窗的 1/(1000√a) 下界与 40/√a 上界。
Hypotheses / conditions (verbatim): x=log q≥2·2^2048；两种乘积概率按 ENDPOINT.md §3，正号表用 (O7)，预先固定一个局部的附加结论仅用于负号表。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-33 GROWTH.md §2 中初等阶乘和分部求和。
Proof location (section numbers of this report): ENDPOINT.md §§2.1–3。
Most fragile step: 一个端点的标准差比窗宽多 √a，必须双侧控制，另一端按差的方差控制。
Numerical checks done (what, code location, result): code/endpoint.py 核 5184 分法和 4 个 x 的曲率、积分、余项；未用离散实测代替正态替换的误差证明。
What this does NOT show: 没有给真实原生计数赋任何概率规律。
Inputs still missing for the target: 仍需将这一包络同 9 和 25 的共同阶相联系。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 以 Cauchy 同时控制自由选取的 κ 和先前 inflation。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-165
Lane / sub-task / target: A / 最佳包络上侧 / D-ARITH
Headline (one sentence): 低位用 (O7) 后，含双端与两种单端的临界逐阶包络在 γ>1 时有有效尾模数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): ENDPOINT.md (O6)–(O8)，所有奇 D，(G2) 使用 (O7) 重算；∀X≥2·2^2048。
Hypotheses / conditions (verbatim): 1<γ≤2，按素数递增揭示完整 primary 块。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-33、164；8f548b4f0 W4-R01-S1 §§2–5 仅在应用于固定目标时需要。
Proof location (section numbers of this report): ENDPOINT.md §§2–4。
Most fragile step: 在一端条件于 top 的幂次后使用窄窗上界，直接用切线会损失 √a。
Numerical checks done (what, code location, result): code/endpoint.py 的局部无界余量、5184 个分法和四处大实数曲率测试；(O8) 由解析不等式而非有限拟合。
What this does NOT show: 只给包络和改 schedule 的大核，未验证真实重数。
Inputs still missing for the target: 真实重数超出可扣份额的费用。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用同一函数与支撑并下界作比较。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-166
Lane / sub-task / target: A / 任意整块次序的必要包络 / D-ARITH
Headline (one sentence): 在 γ≤1 时同一个有限无平方等阶面板能迫使所有固定整块次序、轴拆分和参数的 (9) 价格越过任意界。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): ENDPOINT.md (O6)、§5.3，有效选择 D₀ 之后的同一有限面板；(O25) 是每种次序的共同下界。
Hypotheses / conditions (verbatim): 形式格 h=g=D，计费按 §1，0≤γ≤1，允许整板依赖，单轮只能读一个素因子，(9) 仅在最后一位计费。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-163 至 165，P-NTAIL-33 GROWTH.md §2 和 EXCESS.md §3 的初等素数和。
Proof location (section numbers of this report): ENDPOINT.md §5。
Most fragile step: 即使末轮任意，换位保持 U、原像数≤3；固定一处条件后进入 (O20) 的概率仍同阶；(O23) 只对同带累计衰减。
Numerical checks done (what, code location, result): code/endpoint.py 的换位与矩、code/edge_band.py 的 12440 个有序分法和五带六表测试。
What this does NOT show: 不是实际 T 的反例，不涵盖重数依赖、同轮并集相消、跨素数同时揭示或历史依赖的计费。
Inputs still missing for the target: 真实 9,25 及 p|Q_k 的额外约束。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 保留真实前缀，将最优尺度作为可完全扣除的参考量。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-167
Lane / sub-task / target: A / 第 21 层的等阶部分 / D-ARITH
Headline (one sentence): 第 21 层的正号 4、7 两方向合并 gcd 为 1。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): k=21，m=3^19，U=3^m，W=5^m，gcd(M_+,W²+UW+U²)=1。
Hypotheses / conditions (verbatim): 无。(D3) 的 47 标签。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-66、107、132、151；TOWER_DATA.md §6。
Proof location (section numbers of this report): TOWER_DATA.md §9.2。
Most fragile step: 大层余数和 gcd 仅有一份 GMP 计算，指纹不代替重算。
Numerical checks done (what, code location, result): code/ninth.cpp 和 ninth_check.py，5397375108 bits，4719.67 s，峰值 6297664 KiB，核 122 行，k=3 同支为 109。
What this does NOT show: 没有算完 g_21 和 Q_21。
Inputs still missing for the target: (D3) 剩五支、(D4) 剩三支及一般无穷界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 续算 ±2、±8、5 和异阶三支。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-168
Lane / sub-task / target: A / 次序与逐阶包络 / D-ARITH
Headline (one sentence): 在 (G3) 的同一族中，允许变更次序和 schedule 后最佳常数为 −2−log 2，等号收敛。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (O26)–(O27)，含下侧形式读法。原 schedule C 常数 −2−3log 2。
Hypotheses / conditions (verbatim): 正面取 (O7)，负面任意 §1 类次序，(G3) 只约束逐阶总权。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-33、34、163 至 166。
Proof location (section numbers of this report): ENDPOINT.md §6.1。
Most fragile step: 从积分保留 log a/(2a) 的符号，γ=0,1,2 同一误差。
Numerical checks done (what, code location, result): code/endpoint.py 四组大 x 的 12 个值均通过。
What this does NOT show: 没有为真实 A_D 证明 (G3)。
Inputs still missing for the target: 实际算术剩余。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 与二十亿计数窗的真实 prefix 合并。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-169
Lane / sub-task / target: A / 候选改 schedule 的算术输入 / N-COND
Headline (one sentence): 扣除至最佳临界尺度的显式参照后，余项及真实前缀的 (O29) 足以推出 (N)。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): ENDPOINT.md §6.2，适用于任意四类及全部固定 targets，总坏质量小于 0.798137+0.044/0.22。
Hypotheses / conditions (verbatim): 取 (O7)–(O28)，对每个整数 M≥1，𝒴°(a_*+ρ v_M)≤471/12500。另一独立假设将 v_M 改为同范围的准确原生计数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 8f548b4f0 W4-R01-S1 §§2–5,10；P-NTAIL-04、14、33、35、113、115、116、165、168。
Proof location (section numbers of this report): ENDPOINT.md §6.2。
Most fragile step: 在实际历史的 L² 上拆分，再逐对乘端点实权。(9) 本身不必为 Gram 核。
Numerical checks done (what, code location, result): P115 的 (Y6) ≤0.004451445479720493 在 (O7) 下不变，code/edge_band.py 核 (0.19412+1/64)²=0.043992965025。
What this does NOT show: 未证 (O29)，未推原 T，未把这一输入称为 GRH 的推论。
Inputs still missing for the target: 一般真实阶重数余项。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 找不要求逐格同时达到界的算术约束。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-170
Lane / sub-task / target: A / 有理整数点的高阶消失 / D-ARITH
Headline (one sentence): 强制在整数点也取零以后，各阶 Taylor 系数格的全部好素数局部初等因子仍由原生整除完全确定。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (J1)–(J4)；对 p∤xyN 的格指数有准确乘积，对 p|N 但 p∤D_i 的命中仍有整除。
Hypotheses / conditions (verbatim): Q=(9^L,25^L)，L≥1；有限奇阶扭点轨道、任意指定各轨道非负零重数，要求 Q 处至少 n 重。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 只用初等矩阵消元、首一除法和二项式升幂。与 P-NTAIL-56 的求值公式相容。
Proof location (section numbers of this report): TANGENT.md §1。
Most fragile step: 先限有限次数再把整数等式的核换到 p 进，反向乘子在 Q 为单位只对 p∤N 成立。
Numerical checks done (what, code location, result): code/tangent.py，220 个实素数幂矩形测试的行列式准确取到指数；2158 个变换列满足 (J2)。
What this does NOT show: 未证明所有整系数格的短向量都能取得各个局部最小值。
Inputs still missing for the target: 低高度、低次数向量的共同切向。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用两个不同阶的首个齐次项做 resultant。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-171
Lane / sub-task / target: A / 首项 resultant / D-ARITH
Headline (one sentence): 两条在整数点均有正重零的插值曲线，只要首个齐次部分互素，就有计入全部原生幂次的乘积上界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (J5)–(J8)，好素数上 (J6) 是所有 resultant 的准确 gcd；(J8) 用无公共切向取代预先选两条曲线。
Hypotheses / conditions (verbatim): (J1) 同组奇轨道，两套重数 m,t，n,r≥1；(J7) 要求 resultant 非零；(J8) 要求所有 n 次项无公共射影根。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-170。
Proof location (section numbers of this report): TANGENT.md §2。
Most fragile step: Sylvester 各行提完公共因子后，另有两边最小重数的乘积；不能丢无穷点。
Numerical checks done (what, code location, result): code/tangent.py 验 2025 个最小匹配，308 个实际 p 参数组合取等，含 55 个 e>1。
What this does NOT show: 没有从插值的自由度直接推出无公共切向。
Inputs still missing for the target: 短插值空间的低阶切向分布。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查质量超预算时能否强迫整族有共同的有理切线。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-172
Lane / sub-task / target: A / 真实面板的插值障碍 / D-ARITH
Headline (one sentence): 二十亿前缀上有大量短插值解，所有早期首项却被迫有公共根。
Claim type: PROVED
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): TANGENT.md (J9) 与 §§3.2–3.3 的三条结论，含 (J10) 中 575 重零及 N₀=760,1000,1100,1173 四行共同切向。
Hypotheses / conditions (verbatim): 真实 A=(10^7,2·10^9] 惰性素数，所有循环扭点取 1000 重，支撑和 H 按 (J10)。数值输入 (J11)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-115、170、171，P-NTAIL-48 的 Hasse 折叠。
Proof location (section numbers of this report): TANGENT.md §3。
Most fragile step: 把不同初阶解的所有 d 阶导数补齐至同一首项阶，再用共同根论证；可能没有这么早的首项。
Numerical checks done (what, code location, result): code/tangent_mass.cpp 计算 48780228 个标签的 S_A,L_A；code/tangent_system.py 五窗核各列，维数比下界>0.04585。
What this does NOT show: 不排除分组取不同空间，未构造巨型矩阵，也不是 (9) 的反例。
Inputs still missing for the target: 在真实原生阶的恰当分组内保证低高度非消失。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把 (J4) 的实际位移在所有 p 同时做 CRT，测定更高阶消失范围。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-173
Lane / sub-task / target: A / 费马商同步变换 / D-ARITH
Headline (one sentence): 同步满足实际费马商同余的两个独立整数向量，可在单个插值首项上保留所有指定的素数幂。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): TANGENT.md (J12)–(J15)，含 n>m 的单解消失条件；n≤m 时对指定局部条件有精确格基。
Hypotheses / conditions (verbatim): 有限个 p∈i，原始方向 (J4)，可降幂；C 的两列满足方向同余且行列式不为零。反向只在所列好素数及全部幂时。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-170。
Proof location (section numbers of this report): TANGENT.md §4。
Most fragile step: 必须先有 ν_Q P≥n，变化后第二行才能给 U^j 补 j 份赋值。
Numerical checks done (what, code location, result): code/tangent_system.py 五窗逐行准确比值、逐个 CRT 和 720 个齐次变换，含 r=0。
What this does NOT show: 不保证真实同余对任意无限族都有平衡短基。
Inputs still missing for the target: 真实窗口基的高度与这些方向在未知尾部的分布。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在整个 A 上寻找并验算一份整数短基。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-174
Lane / sub-task / target: A / 首个齐次项的共同高重因子 / D-ARITH
Headline (one sentence): 即使次数高于扭点处重数，低高度首项仍可能全部被同一个不可约因子的高次幂整除。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (J16)–(J17) 保证同一个 A^(E+1) 整除整个非空族。真实 (J10) 的首项截至 1173 阶时有同一因子的 167 次幂，截至 1200 阶有 37 次幂。
Hypotheses / conditions (verbatim): m≤N≤2m，各 p>N，P_*≥P0>0，m−N/2≤h=H/P0，整数 0≤E≤N−m 满足 (J17)。实际例允许各族为空。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-115、170–172，SHAPES.md §3（本地本分支，基点 8f548b4f0b8222cc48808a6609aefc6d57b082e7）。
Proof location (section numbers of this report): TANGENT.md §§5.1–5.4
Most fragile step: 判别式的 w(w−1) 项、剥离全部 A 幂后仍按 w_p(B)≥m−e w_p(A) 计，与挑选 A 时 x>2y 的符号。
Numerical checks done (what, code location, result): fermat_logs.cpp 和 tangent_factors.py，独立位长下整 1435482333，1239 组对数、798 个判别式、960 个 resultant，11 个严格阈值。
What this does NOT show: 不能推出首项存在，更没有单一公共因子的全次数高度界。与 parity、targets、P-z0 和 P-proj 无关。
Inputs still missing for the target: 尚缺能保证在需要的阶窗有短解非零且足够独立的算术。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 直接用同步格排除早期首项，不假定不可约因子独立。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-175
Lane / sub-task / target: A / 第 21 层的等阶部分 / D-ARITH
Headline (one sentence): 第 21 层的负号 2 方向 gcd 为 1。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): m=3^19，U=3^m，W=5^m，gcd(M_+,U²+W)=1。
Hypotheses / conditions (verbatim): 无。(D3) 的 −2 标签，注意是加号。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-66、107、132、151、167。
Proof location (section numbers of this report): TOWER_DATA.md §9.2。
Most fragile step: 指纹只核转录，大层余数、gcd 要重做 GMP。
Numerical checks done (what, code location, result): ninth.cpp、ninth_check.py，3684281683 bits，峰值 4248584 KiB，3169.59 s。Python 核 123 行。
What this does NOT show: 尚未算完不分解符号的 g_21、Q_21。
Inputs still missing for the target: (D3) 余四支，(D4) 余三支，更一般的余项仍未封闭。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 续算 2、±8、5，然后补异阶。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-176
Lane / sub-task / target: A / 轮内预扣全部低值候选 / D-ARITH
Headline (one sentence): 每个 top 的所有幂都有一个仅由 q、ν 确定的逐点预扣截点。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 按 (C1)–(C2)，大轮全部 p≤C(q,ν) 的条件覆盖比例至多 391/1000，小轮 Y<p≤C 的至多 δ_q/500。C≥max(2·10^9,⌊9q²/2⌋)，并满足 (C5)。
Hypotheses / conditions (verbatim): 升序整块，schedule C，所有固定 targets 和全部先前低位。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-115、135 的 WINDOWS.md §2.1 单式筛；基线 8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 R01/S1 §2。
Proof location (section numbers of this report): DIRECT.md §1、§3。
Most fragile step: 八项普通容斥的 256 误差过大，先合并 3、5 的周期；大轮的首个截点须计入高幂。
Numerical checks done (what, code location, result): direct.py 225 个周期片段、222 个 Selberg 窗、9 个实际同余和阶窗、六组大幂，均通过。
What this does NOT show: 不等于这些素数的 (9) 费用很小。保留零线，每个给定低位单独用 1/L。
Inputs still missing for the target: 剩余 p>C 的重数与配对。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把预扣放进同一历史的正部不等式。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-177
Lane / sub-task / target: A / 全轮剩余输入 / D-ARITH
Headline (one sentence): 签名 gcd 的下限可以提高到 (C1)，保留原价 0.044 预算仍可推出 (N)。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): (C6) 推出 (N)，常数的最终比较为 (C8)。
Hypotheses / conditions (verbatim): 每个整数 M≥1，v′_M=1_{300001<D≤M} b_{C(q,ν)}(h,g)，𝒴(v′_M)+2∑_x L_{A_*}(x)v′_M(x)≤0.039548554520279507。另可独立将 b 换成该下限真计数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-04、14、113、115、176；8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 R01/S1 §§2–5、§10(13)–(14)。
Proof location (section numbers of this report): DIRECT.md §§2–3。
Most fragile step: 大轮旧标签已合并，小轮才用 λ；所有二阶项保留同一 P、原始 inflation 和全部交叉项。
Numerical checks done (what, code location, result): direct.py 15704 项正部不等式及最终分数核验。旧集和双前缀重放见 RESERVE §2、SHAPES §3。
What this does NOT show: 尚未证明 (C6)，也不推出 T。
Inputs still missing for the target: 实际 p>C 的全轮算术上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 核查在允许单独预扣及一阶预算时形式包络的临界点是否改变。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-178
Lane / sub-task / target: A / 真实双底数的费马商 / D-ARITH
Headline (one sentence): 二十亿窗的同步格有行和小于 2^717741170 的基，(J10) 全部解在 (9,25) 至少为 1172 重零。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): 对全部 48780228 行，按 (J15) 第一分量非零，恰有一个第二分量为零，(J19) 及 B(C) 的全长检查成立，得 (J20)。
Hypotheses / conditions (verbatim): (J10) 同一支撑、重数、系数界，A 为 10^7<p≤2·10^9 的实际惰性素数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-115、170、172–174。
Proof location (section numbers of this report): TANGENT.md §§4、6。
Most fragile step: 数值只约束给定空间。两个基向量及 CRT 均须作全长检查，不能凭两个指纹断定。
Numerical checks done (what, code location, result): fermat_rows.cpp、fermat_crt.cpp、fermat_basis.cpp、fermat_witness.py。合并整数位长 1435482334，独立下传余数 581.436 s，四个整数重读验证 142.58 s，28 组短窗与 Python 相符。
What this does NOT show: 未证明实际最小非零阶，未预测真实剩余重数。与固定 targets、低位、P-z0 和 P-proj 无关。
Inputs still missing for the target: 一般混合阶上的算术节省。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用变重数与 (9,25) 的几个幂检验这一障碍是否只来自低 top。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-179
Lane / sub-task / target: A / 多点求值与实际正部 / D-ARITH
Headline (one sentence): 逐素数取不同扭点重数后，连所有可直接计费的高 top 素数也能迫使解在三个幂次求值点同时消失。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (J21) 四行解的张成维数都超过 1%。对 free 行，在 Q、Q²、Q³ 的零重数至少分别为 1935、1106、278，all 行到 Q⁴ 仍至少是 46 重。
Hypotheses / conditions (verbatim): Q=(9,25)，(J21) 的支撑、系数界、重数与各行实际面板。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-115、170、172、173、178。
Proof location (section numbers of this report): TANGENT.md §7。
Most fragile step: 为覆盖幂次提升须使用完整循环子群，左乘对角矩阵时 k 为模 p 单位，子面板不要求行列式为其自身的素数积。
Numerical checks done (what, code location, result): wide_prime.cpp、wide_check.py，全表 24.98 s，有理数核四行及五组 fibrekit 小窗。
What this does NOT show: 只排除这类整组插值。free 在全历史下单独正部为零，合并时仍需扣费。
Inputs still missing for the target: 无穷剩余上的有效估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 转向一阶与三阶分组，在同一先前测度上检验所有混合阶。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-180
Lane / sub-task / target: A / D-TAIL / higher moments
Headline (one sentence): 每个同轮有序元组按排列取小，支撑的并只付一次 inflation，粗上界有独立随机约数表示。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): BATCH (B1)–(B2)，W=1/H 的二阶恢复 (9)，一切阶含重复。
Hypotheses / conditions (verbatim): 有限面板，固定任一 parity 和全部 targets，递增整块，各低位条件核对 Haar 密度 ≤1/(1−δ)，0<δ≤1/2，μ(F_i)≤W_i≤1/H_i。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): W4-R01-S1 §§2–5 @8f548b4f0；P-NTAIL-113。
Proof location (section numbers of this report): BATCH.md §§1、1.1
Most fragile step: 先在 Haar 条件于所有前导低位，逐个积分 τ，不处理共同新块交集。
Numerical checks done (what, code location, result): BATCH §3，code/batch.py 检验 6784 个重集元组及 224 个矩表示。
What this does NOT show: 未证明任意递增凸函数可用同一随机约数。
Inputs still missing for the target: 真重数聚集界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把一阶、三阶分开用于重数包络。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-181
Lane / sub-task / target: A / D-TAIL / zero targets
Headline (one sentence): 仅零目标时随机约数可直接控制任意递增凸损失，包括正部。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (B3)；只限制核密度和方向的形式模型能达到等号。
Hypotheses / conditions (verbatim): 同 P180，选中标签的本轮目标全为零，删去空 fibre，权非负。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-180；W4-R01-S1 §4 @8f548b4f0。
Proof location (section numbers of this report): BATCH.md §1.2
Most fragile step: 倒序替换独立低轮，给定较早坐标，不使用条件于原未来的核界。
Numerical checks done (what, code location, result): code/batch.py 全零目标 112 个正部测试。
What this does NOT show: 非零 fibre 未分解成陪集，实际核不保证等号。
Inputs still missing for the target: 混合目标的余量。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验能否避开几乎全部零方向。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-182
Lane / sub-task / target: A / D-TAIL / mixed criterion
Headline (one sentence): 旧集余量兼容任意高次矩分配，保留原有限证书。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): S_cut ⇒ S_mix ⇒ (N)，用 schedule C。
Hypotheses / conditions (verbatim): 逐字假设 S_mix 为 BATCH §2 (B4) 全段，对每个 M≥1，逐轮可选有限 j、w_ij≥0 和 θ_qj，Σ_j w_ij=1，θ_q1=0，其余选用 θ_qj>0 且 Σθ≤109/500，Σ_q,j c_j M_j(A_M w_j)/((1−δ_q)(θ_qj δ_q)^(j−1))≤0.20186。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-04、116、176–177、180；W4-R01-S1 §§2–5 @8f548b4f0。
Proof location (section numbers of this report): BATCH.md §2
Most fragile step: 剩余覆盖按逐标签权分，不假设两族条件历史相互独立。
Numerical checks done (what, code location, result): code/batch.py 核 c_j 及常数，前缀按 P116 B≤.004451445479720493。
What this does NOT show: 没有给出原 T 或 B 档无条件证明。
Inputs still missing for the target: (B4) 的全高度算术界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查混合后相对于 P166 的增益。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-183
Lane / sub-task / target: A / D-TAIL / fractional moment
Headline (one sentence): 同一个正对称 pair 权配合三端积的负次幂给所有 2<d<3 的矩上界，并使局部缺一端指数匹配。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): REAL.md (R1)–(R4)，代入 P182 允许对应实阶项。
Hypotheses / conditions (verbatim): P180 条件下，θ∈(0,1)，d=2+θ，β=1−θ，任意正对称 h；(R3) 另需 0<dz≤1/4、(R2)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-180、182。
Proof location (section numbers of this report): REAL.md §§1、1.1
Most fragile step: 三个 pair 在同一个抽样三元组内相关，先在固定低位做 Hölder，再用同一历史。
Numerical checks done (what, code location, result): code/fractional.py 检验 56 套分布、33000 个局部数组和 9280 个直积项。
What this does NOT show: 不是原 T 的上界。
Inputs still missing for the target: 逐格余项的真实计数界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按最优局部指数建立有效临界曲线。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-184
Lane / sub-task / target: A / D-TAIL / profile of real moments
Headline (one sentence): 有效的实次矩包络严格越过所有原二阶顺序的障碍，临界增量的首项为 x/(8 log²x)。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): REAL (R5)–(R8)，x=G(log D)，K 的主项 2e^(1/4)√x/log x；加权重数≤F_− 且 log D>X⁴ 时费用≤exp(−X^.2/4)。
Hypotheses / conditions (verbatim): X≥2^2049，P180 的任一面板、parity、全部 targets 及合格历史，用 (O7)，权非负，逐 D 的 Σw_i D/H_i≤(R6) 的 F_−，仅计 D>exp(X⁴)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-163–166、180、183。
Proof location (section numbers of this report): REAL.md §§2、2.1–2.3
Most fragile step: 让 d=1+e^b/x 随轮移动，保留单端项，三端独占指数仅为 a/6+O(1)。
Numerical checks done (what, code location, result): code/curve.py 85 位诊断三个大尺度及每点六个倍数，code/fractional.py 核对 Euler 乘积。
What this does NOT show: 不蕴含全体真实逐格重数服从该上限。
Inputs still missing for the target: 小阶和重数超过包络的真实余项。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 给对应的任意顺序下侧和显式算术输入。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-185
Lane / sub-task / target: A / D-TAIL / lower envelope
Headline (one sentence): 对数长度 x 的停时窗里有足够多的平方自由积，同时精确保留删除任意素因子所得的主修正 K。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): REAL.md (R17)–(R20)，Σ1/r≥x^90/q，指定任意一个额外必保留素因子的约数重数和仍≥q x^1000。
Hypotheses / conditions (verbatim): X≥4·2^2048，X<log q≤X+32，低素数 x⁶<ℓ≤exp X，(R5)(R17)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-184。
Proof location (section numbers of this report): REAL.md §§3.1–3.2
Most fragile step: 独立有放回抽样在随机长度结束，每个无重复积由其素因子数恢复长度；余项来自切线曲率。
Numerical checks done (what, code location, result): code/crossing.py 停时求和 9124 条路径，三个尺度的系数检查。
What this does NOT show: 格子不附真实素数。
Inputs still missing for the target: 真重数界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查真并集费用。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-186
Lane / sub-task / target: A / D-TAIL / arbitrary order and exact positive parts
Headline (one sentence): 同一近临界重数表阻断任意次序下未截断和的正部，也阻断自然顺序原核下真实形式并集的正部。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): (R22)、(R23) 费用均超过 X^85，两种斜率指定分别给出。
Hypotheses / conditions (verbatim): P185 形式面板。前者任意固定整块或逐轴次序下 Haar，斜率 1；后者递增整块，低轮 Haar、前缀边际保留，低斜率 1，顶部斜率预先固定。参数 0<δ≤1/2。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-185、163、180、183；W4-R01-S1 §3 @8f548b4f0。
Proof location (section numbers of this report): REAL.md §3.3
Most fragile step: 在末轮使用全部已读位相等集合恰为所给低集合来防重；真并集版本需要所有低轮为空。
Numerical checks done (what, code location, result): code/crossing.py 3720 个末位情形与 13034 个随机斜率数组等。
What this does NOT show: 非真素数，不是反驳 (N)，不将 (R23) 扩展到任意次序或空轮预删。
Inputs still missing for the target: 把实际算术关联用于超限格。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验零目标能否将上侧推进到相差对数因子的范围。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-187
Lane / sub-task / target: A / D-TAIL / separate zero and nonzero
Headline (one sentence): 每轮的零目标计实际标签个数，非零目标可在实次幂中按完整 fibre 质量的 1/d 次方折扣。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): TWO_CAPS (D1)–(D5)，满足各自上限则阈值 ηδ 的单轮费用≤10^−6/(q log²q)；可添加单轮比例≤10^−6 δ 的赋值限制。
Hypotheses / conditions (verbatim): 递增整块 (O7)，P180 合格历史，权非负，2<d<3，0<dz≤1/4，非零 W 上界全域概率且 0<W≤1/H。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-20、180–181、183。
Proof location (section numbers of this report): TWO_CAPS.md §§1、1.1
Most fragile step: 改变 pair 权时三元中每端出现两次；删零线须加回两轴高赋值限制。
Numerical checks done (what, code location, result): code/two_caps.py 核对 7200 元组、6600 个零线点和 27 个约数分布。
What this does NOT show: 不是对任意非零投影直接代入 W。
Inputs still missing for the target: 按 (D3) 扣除后的阶计数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 衡量两类上限大小。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-188
Lane / sub-task / target: A / D-TAIL / analytic envelope
Headline (one sentence): 零目标的统一可负担重数与近临界真并集形式障碍只差 y 的固定幂。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): TWO_CAPS (D6) 对 y≥64·2^2048，零目标 log U0≥y−K(y)−10^5 log y。非零组还扣 10^5 y^(1/6)/log²y。
Hypotheses / conditions (verbatim): 参数取 TWO_CAPS §2，(R5) 的 T(y)=log D，q=P⁺D。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-184–187。
Proof location (section numbers of this report): TWO_CAPS.md §2
Most fragile step: (D7) 的局部低阶和，小 q 的切线需单独处理。
Numerical checks done (what, code location, result): code/curve.py 大尺度诊断，code/two_caps.py 局部和、7 个小 q。
What this does NOT show: 下侧是形式直线，不假定其来自 (Y1)。
Inputs still missing for the target: 对非零目标使用真实素数分布。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对非零组再用一阶计费。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-189
Lane / sub-task / target: A / D-TAIL / arithmetic input
Headline (one sentence): 双上限可接入原前缀，保留 0.044 的算术余项。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): S_two ⇒ (N)，总坏质量<0.999999。
Hypotheses / conditions (verbatim): 逐字假设 S_two 见 TWO_CAPS.md §3 条件 1–3 及该节标签、参数定义。每个 M 需 l+w+v=1 的非负分摊，w 满足 (D3)（零只取 B），v 全轮一阶≤10^−6 且在 B 上为 0，l 与 a_* 的 (D8)≤0.044。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-04、116、169、176–177、187。
Proof location (section numbers of this report): TWO_CAPS.md §3
Most fragile step: 所有非零和零目标的分摊使用同一套历史，q>Y 的 (C1) 按 bitlen 改。
Numerical checks done (what, code location, result): code/two_caps.py 核 (D9) 上界约 .99999801124；P116 前缀≤.004451445479720493。
What this does NOT show: 未核实 S_two 真值，没有给出 T。
Inputs still missing for the target: 所有高度的 (D8)。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 证明非零目标超出 (R17) 的显式可求和包络。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-190
Lane / sub-task / target: A / D-TAIL / inflation tilt
Headline (one sentence): 把高 inflation 逐格付进 Euler 表，非零目标仍可使用二阶上限。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): SHORT_AXIS (N1)–(N4)，阈值 10^−5 δ 下每轮至多 B_q。
Hypotheses / conditions (verbatim): O7，非负权，(D4)，0<s≤1/4 且 γ≥0，(N2)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-180、187、189。
Proof location (section numbers of this report): SHORT_AXIS.md §1
Most fragile step: 高 inflation 不在所有 D 上逐点取最大，先在各个低位求和。
Numerical checks done (what, code location, result): code/short_axis.py 39112 个双端约数项精确核乘积。
What this does NOT show: 不是原 (9) 的上界。
Inputs still missing for the target: 真实加权计数的分布。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把低 inflation 的小短阶交给第一矩。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-191
Lane / sub-task / target: A / D-TAIL / short-axis theorem
Headline (one sentence): 利用两底数的短阶乘积把非零目标的可容许主项系数提升至 √5/2，含显式次项。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 任意 P180 面板的真实 p 和 0≤b_p≤1，满足 (N5)–(N6) 则分为满足 (N2) 的二阶份额和满足 (N7) 的一阶份额。
Hypotheses / conditions (verbatim): O7；n=⌊log D⌋≥N，log N≥10^6，L=log n，U=√(n(L+log L−10000)/2)，每 D 的 Σb_p D/H_p≤exp(√5 U/2)。仅非零目标。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-20、187、189–190。
Proof location (section numbers of this report): SHORT_AXIS.md §§2–2.4
Most fragile step: (N13) 统一按 log q 的区间使用短阶 g 的乘积界，不对所有可能的 top 再求和。
Numerical checks done (what, code location, result): code/short_axis.py p≤400000 共 16790 个 D，15503 个短阶，1128 组主项数值诊断。
What this does NOT show: 未证全体真实重数满足 (N6)，零目标需另按 (D3)。
Inputs still missing for the target: 实际 (D8) 的余项。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验同时利用 h,g 方向是否可降低高重数要求。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-192
Lane / sub-task / target: A / 第 21 层的等阶部分 / D-ARITH
Headline (one sentence): 第 21 层正 2 方向的 gcd 为 1。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): m=3^19，U=3^m，W=5^m，gcd(U^6+U^3+1,U²−W)=1。
Hypotheses / conditions (verbatim): 无。(D3) 的 2 标签。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-66、107、132、151、167、175。
Proof location (section numbers of this report): TOWER_DATA.md §9.2
Most fragile step: 大整数指纹只查转录，重放余数和 gcd 仍需 GMP。
Numerical checks done (what, code location, result): ninth.cpp、ninth_check.py，3684281683 bits，4248700 KiB，3322.69 s；Python 124 行通过。
What this does NOT show: 尚不能断言 g_21=1。
Inputs still missing for the target: (D3) 尚余三支，(D4) 尚余三支，混合任意阶尚开放。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 继续 (D3) 的 −8 分支。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-193
Lane / sub-task / target: A / D-ARITH / small progressions
Headline (one sentence): 在单个二倍区间、指数大小的模数集合中，除一个共同奇实导子外有薄误差的显式素数计数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): SMOOTH (P1) 对所有 X,d 统一，d=1 不受例外影响。
Hypotheses / conditions (verbatim): 整数 Q≥10^8，Q^8≤log X≤Q^12，d 奇且≤exp(Q/100)，模 4d 任意单位类，排除 f|d 的模数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-90、125 的圆盘及平滑核推理，本文重证使用的范围。
Proof location (section numbers of this report): SMOOTH.md §§1.1–1.3
Most fragile step: 同一例外跨模数；离实轴超过 10h 后要单独计主字符的极点。
Numerical checks done (what, code location, result): code/smooth_bounds.py，9 组端点和 1281 组小 AP 比较。
What this does NOT show: 没有消除实零点；不是对任意单一指数大模数都给相对误差。
Inputs still missing for the target: 抽取全部素数幂均小的 p−1，再用 T 的必要下界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对一个素数大因子的模数用均方。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-194
Lane / sub-task / target: A / D-ARITH / one prime modulus
Headline (one sentence): 小同余类内平均一个大素因子的误差显式节省 X 的固定幂。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (P4)，ξ=10^−6，X^ξ<ℓ≤X^(.5−ξ)，误差绝对值和≤X^(1−ξ/10)。
Hypotheses / conditions (verbatim): P193 的 Q,X,B 及单位类 a。此步不需排除例外 f。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): WINDOWS.md (A4)–(A5)；P-NTAIL-193 记号。
Proof location (section numbers of this report): SMOOTH.md §2
Most fragile step: 固定 χ 的扭曲在两端先分开，均方只对素数导子；短变量用完整周期。
Numerical checks done (what, code location, result): code/smooth_bounds.py 12756 项卷积，1281 个单模数比较，WINDOWS §1.4。
What this does NOT show: 单项的误差可很大。
Inputs still missing for the target: 需要把临近和超过 1/2 的因子一同控制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 取两组指标和的线性组合计光滑及非光滑面板。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-195
Lane / sub-task / target: A / D-ARITH / actual residual
Headline (one sentence): 同一非例外同余类中有正比例 p 留在截点外，另有正比例 p 的两个真实阶共含大素数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (P7) 的 S 至少 0.001 X/(φ(B) log X)，F 至少 0.48 X/(φ(B) log X)；S 全在 (C1)、(D8) 截点以外。
Hypotheses / conditions (verbatim): P193 非例外 d，a=1 mod d 且 a=3 mod 4；β=.453，ξ=10^−6，S 要求 p−1 的每个素数幂因子 ≤ X^β；F 要求两个阶共含 ℓ>X^(.5+ξ)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-193、194、176 与 GROWTH §2、WINDOWS §2.1。
Proof location (section numbers of this report): SMOOTH.md §§3.1–3.3
Most fragile step: (P8) 的区间长度和常数，(P11) 补项，强制 d 与高次幂不可漏计。
Numerical checks done (what, code location, result): code/smooth_bounds.py 用分数验证净余量 >.00156，39909 个惰性素数查 (P11)。
What this does NOT show: 未证明 S 上真实的 H 通常足够大；没有任何上界可由 F 的充分数量直接搬给 S。
Inputs still missing for the target: 所余素数的两阶分布。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用 (9) 的正项下界反推所需的真实阶。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-196
Lane / sub-task / target: A / D-ARITH / necessary actual orders
Headline (one sentence): T 在每个非例外小进程中都迫使截点外的正比例光滑素数有 H>p^.7734。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): T ⇒ (P13)–(P14)；(C6) ⇒ 同样限制。不同窗的归一化逆阶和平方可和。
Hypotheses / conditions (verbatim): P195 的参数与面板。对重排版本要求支撑末轮原样有序计价，下界逐项 ≥1/(HH′)，总预算 ≤.044。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-195、177；8f548b4f R01/S1 §5 (9)，EXCESS §3。
Proof location (section numbers of this report): SMOOTH.md §4
Most fragile step: 对每个子面板数支撑位，不按总面板数；(C6) 包含整个真实光滑面板。
Numerical checks done (what, code location, result): code/order_need.py 六窗 46523 项、端点与 Cauchy。
What this does NOT show: 没有无条件证明大阶结论，也没把逐项下界误用到 (D8) 的新权。
Inputs still missing for the target: 实际阶的大偏差及同轮相关的上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 验证真实残余中阶的比例，再测试从小高度多项式能否排除大质量。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-197
Lane / sub-task / target: A / D-ARITH / smooth panel
Headline (one sentence): 在二十亿到四十亿全窗精确计阶，光滑面板 9185292 项全在 (C1) 外。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): SMOOTH §5.1 全表，45870088 个惰性素数，R=10927673；其中 H>(4·10^9)^.7734 的 10921422 项。
Hypotheses / conditions (verbatim): X=2·10^9，y=X^.453；另三窗和 8 个 d 以收据为准；R 要求 D>300001，p>C(q,ν)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-176、195–196 定义，8f548b4f fibrekit。
Proof location (section numbers of this report): SMOOTH.md §5.1
Most fragile step: 截点整数比较和幂根下整，p 超过带符号 32 位。
Numerical checks done (what, code location, result): code/smooth_panel.cpp、.py，全表 code/receipts/smooth4.csv；六窗独立对照。
What this does NOT show: 在当前窗 H 大不代表远端足够大。
Inputs still missing for the target: 同轮 pair 及跨窗项。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对真实 R 使用 (Y5) 计算。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-198
Lane / sub-task / target: A / D-CRIT / true (C6) labels
Headline (one sentence): 四十亿末窗真实 R 的 (9) 外向上界 0.000091410891081696。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): SMOOTH §5.2 的 62529881841 个有序项，(K9) 上界 0.000152387968490856。
Hypotheses / conditions (verbatim): P197 的 R，原 schedule C，含对角与异素数两方向。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-197、113–115、COMPRESS (K9)。
Proof location (section numbers of this report): SMOOTH.md §5.2
Most fragile step: 开方位宽，反演按第二端权的整数下上界分别算。
Numerical checks done (what, code location, result): code/res_check.py，654 真+1 形式，845 逐项比较，旧五窗回归；收据 rays4.csv。
What this does NOT show: 不是完整 (20,40] 亿的费用，也没含双前缀交叉项。
Inputs still missing for the target: 剩余无限面板。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 补交叉项并比较真实低高度多项式可行性。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-199
Lane / sub-task / target: A / D-ARITH / reciprocal interpolation
Headline (one sentence): 有符号原生轨道和六边形支撑使小高度解同时受正负幂位置的消失限制。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (R1) 的面积最优性，(R2)–(R5) 对完整子群或原生轨道两型。
Hypotheses / conditions (verbatim): p>5 真实惰性，L≥1，a 正奇且在采用原生轨道时与 D′ 互素；W=48k，系数、重数及位界按 §1.2。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-179 的计数思想；本节给独立证明。
Proof location (section numbers of this report): RECIPROCAL.md §1
Most fragile step: 符号不随求值点任意改；原生 Ramanujan 和保留独立行数；倒数由互反处理。
Numerical checks done (what, code location, result): code/reciprocal_check.py 面积、格点、2353 个原生和、模幂根提升。
What this does NOT show: 没有对未知尾部给上界，几何最优仅就所给支撑开销。
Inputs still missing for the target: 检验真实剩余上的消失及非空性。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 应用于大阶的真实剩余集。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-200
Lane / sub-task / target: A / D-ARITH / simultaneous zero values
Headline (one sentence): 截点外且 H 大的真实光滑面板上有很多短解，但两种互反求值同时至少消失 112 阶。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): RECIPROCAL §2 四行同时消失阶下界为 66、123、121、112，各维数比例 >.032、.104、.063、.082。
Hypotheses / conditions (verbatim): P197 末窗 R 及 S、S+，W=3·10^11，U=10^9，L=1；轨道、重数按表。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-197–199；有限输入 reciprocal.txt。
Proof location (section numbers of this report): RECIPROCAL.md §2
Most fragile step: 同一面板同时具有非零短解与两处高重数；不能用非空代替有非零求值。
Numerical checks done (what, code location, result): code/reciprocal.cpp、reciprocal_check.py，整数全窗重算，654 小样本逐行比较。
What this does NOT show: 不是对所有插值的否定，不是 H 很大会导致 (9) 超支。
Inputs still missing for the target: 无限多真实剩余的同类检验。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对所有小投影同时做有序平方和与插值的反向比较。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-201
Lane / sub-task / target: A / D-ARITH / simultaneous projections
Headline (one sentence): 每组任意远的对数二倍窗上，截点外同一真实面板对所有小奇次投影有定量质量下界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (R7) 无条件；T 或 (C6) 下还可统一施加 H>(2X_j)^.7734 且 B≤.044。
Hypotheses / conditions (verbatim): Q0≥10^8 整数，Y=Q0^11，Z=2^Y，每个奇 1≤L≤exp(Q0/100)。取所有 j∈[Y,2Y) 的真实光滑且 H>X_j^.49 者。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-193、195、196。
Proof location (section numbers of this report): RECIPROCAL.md §3
Most fragile step: 例外 f 在所有窗必须一致；可按 d|L 分开计数但面板不能依赖 d。
Numerical checks done (what, code location, result): code/remote.py，108240 项投影关系，奇 L<300 的约数核对，端点。
What this does NOT show: 未无条件证明整个光滑面板二阶价格小。
Inputs still missing for the target: 检验是否低价也可令插值失效。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用大 top 的真实阶抽样，再与光滑面板同步计价。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-202
Lane / sub-task / target: A / D-ARITH / low actual cost
Headline (one sentence): 无须 T 就可在任意远处同时实现原 (9) 任意小和所有小投影的质量很大。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 同一实际高 top 子面板满足 (R10)，B≤Z^(−.0000005)，T_L≥Y² τ_f(L)/10。
Hypotheses / conditions (verbatim): P201 的 Q0,Y,Z,K,L，P195 第二个面板 F，按 min(1,KD/M) 独立保留各个 p。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-195、201；8f548b4f R01/S1 §5 (9)。
Proof location (section numbers of this report): RECIPROCAL.md §4
Most fragile step: 同一抽样同时适用所有 L；跨窗要用两窗较大者的 q 下限；对角概率不是 π²。
Numerical checks done (what, code location, result): code/remote.py，14291 个标签、47038 对、64 个约数矩形。
What this does NOT show: 这组 p 在点态截点内，没有给出截点外真实面板无条件低价。
Inputs still missing for the target: 判断小高度解在远端同时消失的强度。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按总投影质量定尺度并量化非空性。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-203
Lane / sub-task / target: A / D-ARITH / remote signed auxiliary polynomials
Headline (one sentence): 对任意远的真实剩余或极低价集，给定小奇次投影的非零短解仍会在许多正负幂处同时高重消失。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (R14) 和维数 >N/6；T 或 (C6) 还推出两种要求同时成立的 §5.1 版本。
Hypotheses / conditions (verbatim): P201 或 P202 面板，s=Z^8，W、U、m_p 按 §5；原生版只要求与所有 D′ 互素的奇 a。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-199、201–202、196。
Proof location (section numbers of this report): RECIPROCAL.md §§5、5.1
Most fragile step: 不同 L 用同一组 p 但约束和解空间各自独立。更大的 L 可为空。
Numerical checks done (what, code location, result): code/remote.py 九组位宽和取整检查，P200 的实际原生面板。
What this does NOT show: 不能否定其它次数、高度、插值或切向独立性；不能证明尾部收敛。
Inputs still missing for the target: 对真正 (Y3) 的原生算术上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 改看有效标准假设是否能单独核实实际大阶前提，或别的全局输入。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-204
Lane / sub-task / target: A / D-CRIT / conditional residual prefix
Headline (one sentence): 双前缀并四十亿末窗中全部截点外素数，含交叉上界为 0.005178761399875227。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): (P15) 两个区间含 378364595177 个有序同轮项；A,R 两方向 178516211314 项。
Hypotheses / conditions (verbatim): P115 的 A_* 与 P197 的 R，原 schedule C、1/H。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-115、177、197–198。
Proof location (section numbers of this report): SMOOTH.md §5.3
Most fragile step: 原生 D 窗的两颗素数都需对新 R 计两方向；区间相减用对立端点。
Numerical checks done (what, code location, result): code/merge4.cpp、price4.py、收据 mres4.csv；102368 个补充项直接用分数核算。
What this does NOT show: 仍有 p>4·10^9 且在截点外的真实无限剩余未计。
Inputs still missing for the target: (C6) 的剩余算术上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 独立对原 T 所需的完整四十亿前缀重放。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-205
Lane / sub-task / target: A / N-COND / Kummer family
Headline (one sentence): 两个可变根指数的域有归一化后仅随次数对数增长的显式纵带估计。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (F1)–(F4)；特别 |(s−1)ζ_K(s)|≤(1000d)^(3d)|s+3|^(2d+2) 在 −1≤Re s≤2。
Hypotheses / conditions (verbatim): m≥3 奇，a,b|m，K=Q(ζ_m,9^(1/a),25^(1/b))，取正实根。无 GRH 假设。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-98 (Z1)–(Z2)、100 (Z9)，本篇给出所需理想及全带延拓证明。
Proof location (section numbers of this report): SPLITTING.md §§1.1–1.4
Most fragile step: 迹对偶体积中 2 的幂、对数基本域和归一化常数；单位高度不进入最终界。
Numerical checks done (what, code location, result): code/splitting.py，38 个迹行列式、28970 组局部次数、1778 组直接数根、Gaussian 与 Jacobian。
What this does NOT show: 尚未估计零点的水平距离。
Inputs still missing for the target: 精确 GRH 下的有效分裂质数计数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在半径 3/2 的无零开圆盘上估对数导数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-206
Lane / sub-task / target: A / N-COND / splitting upper bound
Headline (one sentence): 只用明确的 Dedekind GRH 可同时约束两个半指数的因子和 M 的任意附加奇倍数。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): (F6) 的对数素数计数 ≤4X/(abφ(m))+10^6√X(log X)^3。
Hypotheses / conditions (verbatim): log X≥10^5，3≤m≤X 奇，a,b|m。对每个正整数三元组 (m,u,v) 满足 u|m、v|m，取 ζ_m=exp(2πi/m) 和正实根。数域 Q(ζ_m,9^(1/u),25^(1/v)) 及 Q(i,ζ_m,9^(1/u),25^(1/v)) 的 Dedekind zeta 函数所有 0<Re s<1 的零点均有 Re s=1/2。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-205、193 §1.3；假设同 INPUTS §2。
Proof location (section numbers of this report): SPLITTING.md §2
Most fragile step: 开盘半径差 1/V，移线的留数除域次数，素数幂按正项保留。
Numerical checks done (what, code location, result): code/splitting.py 100 个高度与次数端点，P205 局部测试。
What this does NOT show: 绝对误差可以远大于主项，未从 GRH 推出 T。
Inputs still missing for the target: 将联合计数用于完整 (9)，包括同轮稀疏例外。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 分离大阶区间，给出剩余输入的计数范围。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-207
Lane / sub-task / target: A / N-COND / necessary orders
Headline (one sentence): 明示标准 GRH 推出 (P13) 的加强版，还使同一真实截点外光滑面板有极小的原价。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): (F8) 对每个 d0，(F9) 对非例外 d0；(F11) 对合并面板，投影和极小 B 同时成立。
Hypotheses / conditions (verbatim): P193 的 Q,X,d0；K0=exp(Q/100)，ρ=10^−8。对每个正整数三元组 (m,u,v) 满足 u|m、v|m，取 ζ_m=exp(2πi/m) 和正实根。数域 Q(ζ_m,9^(1/u),25^(1/v)) 及 Q(i,ζ_m,9^(1/u),25^(1/v)) 的 Dedekind zeta 函数所有 0<Re s<1 的零点均有 Re s=1/2。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-193–196、201–203、206。
Proof location (section numbers of this report): SPLITTING.md §§3.1–3.2
Most fragile step: 多个 m,a,b 的分裂误差相加；漏出中段的素因子在窄窗内须恢复同余条件，跨窗按最大 q 下限。
Numerical checks done (what, code location, result): code/coindex.py 26400 个门槛和 20847 组实际整除；code/remote.py 约数和。
What this does NOT show: 只给出必要条件，不排除剩余低阶对预算的破坏。
Inputs still missing for the target: 原 T 的群体算术输入及稀薄例外控制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 保留交叉价格，量化能从原 T 中消去的大阶区间。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-208
Lane / sub-task / target: A / D-CRIT / exact first four billion
Headline (one sentence): 原 T 在四十亿素数窗加 D≤300001 的完整双前缀上费用至多 0.005181480011749123。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): SMOOTH §5.4 全表，94650316+2 个标签，400820689020 个有序项；(K9) 上界 .007222594158758441。
Hypotheses / conditions (verbatim): 10^7<p≤4·10^9 或 p>4·10^9 且 D≤300001，全部惰性，schedule C、1/H，不用 (C1)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-113–115、198、204；8f548b4f fibrekit。
Proof location (section numbers of this report): SMOOTH.md §5.4
Most fragile step: 额外两个素数及区间外取整；原生表的完备性沿用 HEIGHT、COMPRESS。
Numerical checks done (what, code location, result): 完整位图与 542500144 个删因子检验，6058 个小素数逐项比对，full4.csv、audit4.csv；费用算法本身未获独立全量重算。
What this does NOT show: 未控制任意大的 p 与 D。
Inputs still missing for the target: 完整无穷输入。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 更新精确输入并按阶的半指数作解析消元。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-209
Lane / sub-task / target: A / D-ARITH / top and index
Headline (one sentence): 完整二阶和可由保留 1/q 的单行权控制，而较大半指数的一个因子必落入 [A,Aq]。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (W3)、(W4)；A=min(M/h,M/g)，B 为较大者，C=gcd(A,B)。
Hypotheses / conditions (verbatim): X≥4，U 为 (X,2X] 的任意有限惰性 p>5，原 schedule C 及 1/H。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-113、GROWTH (G2)、8f548b4f R01/S1 (9)。
Proof location (section numbers of this report): WEIGHTED.md §1
Most fragile step: 用 C 起步而非把较大半指数的全部因子误当作 ≤q；对称化不能丢项。
Numerical checks done (what, code location, result): code/weighted.py 6127 个标签，145 个严格较大因子，33437 个有序项。
What this does NOT show: 本身没有给 (W3) 单行权的分布。
Inputs still missing for the target: 含约数权和额外同余的 (F6) 求和。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 以 (W4) 控误差，以 (W3) 处理所有同轮对。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-210
Lane / sub-task / target: A / D-CRIT / Gram bound prefix
Headline (one sentence): 按半指数三组计算 E，原始双前缀 E≤.027436163224336。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): WEIGHTED §2 六块及合计；组 2 的 17731 项自身已超过该正定上包络的 43%。
Hypotheses / conditions (verbatim): P208 的 A4,*，分组按各自 X=2^floorlog2 p 的 A=M/H 分界 X^(1/8)、X^(1/5)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-208–209，SHAPES (Y3) 的 j(d)。
Proof location (section numbers of this report): WEIGHTED.md §2
Most fragile step: 正定价格按有序项计，异组两方向必须补齐且额外两颗不在 32 位记录内。
Numerical checks done (what, code location, result): code/psd4.cpp、psd4.py 全量 649446098 个约数项，六窗逐项分数对照。
What this does NOT show: 比例仅指上包络，不能据此断言原价超限。
Inputs still missing for the target: 远端的 E 或原价上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对接显式高度型剩余输入。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-211
Lane / sub-task / target: A / D-ARITH / four billion interface
Headline (one sentence): 更新 Y7 后，原价、K2 或 E 的三种实际算术假设分别足以推出 T。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): (W5) ⇒ T，另两条件各自蕴涵 (W5)；真计数及精确前缀余量的 (W5) 等价于 T。
Hypotheses / conditions (verbatim): 任一：对所有 N≥1，v_N=1_{300001<[h,g]≤N} b_4000000000(h,g) 取 (H1)–(H3) 或真实计数，要求 Y(v_N)+2ΣL_A4,*(x)v_N(x)≤.038818519988250877，或 D(v_N)≤.016792553561，或 E(v_N)≤.008420117508。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-113、116、208–210。
Proof location (section numbers of this report): WEIGHTED.md §2.1
Most fragile step: 不能用原 (9) 直接作两段 Cauchy，须逐项有正定上包络。
Numerical checks done (what, code location, result): code/psd4.py 以分数检验三个门槛和两个正定余项。
What this does NOT show: 没有闭合穷尽高度的实际全和。
Inputs still missing for the target: 无穷输入 S4 或其替代。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在 (W1) 左边直接使用实际半指数信息。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-212
Lane / sub-task / target: A / 双指数和 / N-COND
Headline (one sentence): 在逐字 GRH 下，单个长轴足够大的全部真实标签在 (9) 的正定上包络中有统一有效的无穷预算。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): 整数 k≥100，λ=1/8−1/k，L=2^(6k+26)，j₀=2L^16。各 j≥j₀ 的 X=2^j 窗内取 M/H≤X^λ 的全部惰性素数，单窗 E≤(log X)^−80，全并 E≤j₀^−60。
Hypotheses / conditions (verbatim): 对每个正整数三元组 (m,u,v) 满足 u|m、v|m，取 ζ_m=exp(2πi/m) 和正实根。数域 Q(ζ_m,9^(1/u),25^(1/v)) 及 Q(i,ζ_m,9^(1/u),25^(1/v)) 的 Dedekind zeta 函数所有 0<Re s<1 的零点均有 Re s=1/2。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-206,209；8f548b4f0b8222cc48808a6609aefc6d57b082e7 R01/S1 (9)。
Proof location (section numbers of this report): WEIGHTED.md §§3.1–3.4 (W6)–(W10)。
Most fragile step: 对同一组 a,b,c,d 先取 min，主项与误差分用两端。d 必须整除 M/(lc)。
Numerical checks done (what, code location, result): code/weighted.py 的 27018 组分块，25580 组整数阶型和 5 组大参数。
What this does NOT show: 不含全体短轴区或 4·10^9 到 j₀ 的桥段。
Inputs still missing for the target: GRH 及剩余原价和交叉项。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 合并已知双前缀，隔离全余集。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-213
Lane / sub-task / target: A / 第 21 层等阶 / D-ARITH
Headline (one sentence): g₂₁ 的第七个已算方向 −8 无公因子。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): (D3) k=21, j=−8 的 N 为 4540828396 bits，gcd(N,M_+)=1。
Hypotheses / conditions (verbatim): 按 §9.2 的模数和符号。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-132,151,167,175,192；TOWER_DATA.md §6。
Proof location (section numbers of this report): TOWER_DATA.md §9.2。
Most fragile step: 区分负标签和 M_+ 的正号。
Numerical checks done (what, code location, result): code/ninth.cpp 单支精确 GMP，code/ninth_check.py 对照 9960 组小例与大层指纹，总 125 行通过。
What this does NOT show: 尚有 8、5 两支，且不在相邻 k 间外推。
Inputs still missing for the target: 全层及一般阶预算。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 算 8 支。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-214
Lane / sub-task / target: A / 加权二阶项 / N-COND
Headline (one sentence): 在相同 GRH 与起点下，全部已划去项的正定费用可再乘 top 的平方根。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): W6 的范围和常数不动，将 E 换为 E_{1/2}，单窗和全并仍成立。
Hypotheses / conditions (verbatim): 对每个正整数三元组 (m,u,v) 满足 u|m、v|m，取 ζ_m=exp(2πi/m) 和正实根。数域 Q(ζ_m,9^(1/u),25^(1/v)) 及 Q(i,ζ_m,9^(1/u),25^(1/v)) 的 Dedekind zeta 函数所有 0<Re s<1 的零点均有 Re s=1/2。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-206,209,212。
Proof location (section numbers of this report): WEIGHTED.md §4 (W11)–(W12)。
Most fragile step: 停止点低于 A 时，主项必须用 ab 而不是继续假设 a≤b。
Numerical checks done (what, code location, result): code/weighted.py 平衡区间和主项 102061 组。
What this does NOT show: 未证明跨余集的原价小。
Inputs still missing for the target: 余集同轮加权能量。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把两侧权重分开。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-215
Lane / sub-task / target: A / 剩余 gcd 输入 / N-COND
Headline (one sentence): 原价只空出 10^−18，可让剩余集合以 q^−1/2 付一个很宽的附加能量条件。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): 在下列假设下 T 成立。
Hypotheses / conditions (verbatim): 对每个正整数三元组 (m,u,v) 满足 u|m、v|m，取 ζ_m=exp(2πi/m) 和正实根。数域 Q(ζ_m,9^(1/u),25^(1/v)) 及 Q(i,ζ_m,9^(1/u),25^(1/v)) 的 Dedekind zeta 函数所有 0<Re s<1 的零点均有 Re s=1/2。 固定 k≥100 整数，按 W13 取剔除 U_j 的真重数 b*_N。对每个 N≥1，Y(b*_N)+2∑L_{A4,*}(x)b*_N(x)≤0.038818519988250876，且 E_{−1/2}(b*_N)≤j₀^40。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-208–212,214。
Proof location (section numbers of this report): WEIGHTED.md §4.1 (W13)。
Most fragile step: 对完整有限面板取足够大 N，不把 U_j 测试作用到因子高度。
Numerical checks done (what, code location, result): code/weighted.py 以精确有理数核对 10^−18、两条能量门槛。
What this does NOT show: 不证明 W13；GRH 没有在此替代余集命题。
Inputs still missing for the target: 显式桥段和大指数区 (W13)。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 将非零目标的第一矩信息用入余集计费。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-216
Lane / sub-task / target: A / 临界比例 / D-ARITH
Headline (one sentence): 在 1/5−ε 以下，临界比例强制两个半指数中有可用于联合分裂的因子。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): k≥100 整数，X=2^j，j≥2 整数。X^(1/8−1/k)<A≤X^(1/5−1/k)，t=1/(3k)，q<AX^t，C<X^t，(AX)^.5 X^−t<B<(AX)^.5 X^t，则有 u|A,v|B，AX^t≤uv≤X^(.5−t)/A。
Hypotheses / conditions (verbatim): A≤B 为两轴排序的半指数，C=gcd(A,B)，q=P⁺(M/C)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-209 的记号。
Proof location (section numbers of this report): BANDS.md §1 (B1)–(B2)。
Most fragile step: 大因子至多三个时加上 C 与全部小因子，最多多出两个 t。
Numerical checks done (what, code location, result): code/bands.py 数值网格 62137 组及 k=100 等号放宽的整数反例，code/bands4.py 查 94650316 个真实标签，418994 个落在诊断范围。
What this does NOT show: 不能把形式阶当作实际阶；小窗未触发临界比例。
Inputs still missing for the target: 把整除信息变成实际费用。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 分别处理非零交点、零整线与短阶。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-217
Lane / sub-task / target: A / 1/5 段与原算术余集 / N-COND
Headline (one sentence): 在标准 GRH 下，以全环面第一矩补充原价，可有效处理从长轴到 1/5−ε 的全部远段。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): BANDS §2：对每个 k≥100 整数，j≥j₀，A≤X^(1/5−1/k) 的真实素数按 U_j,G_j,F_j 分组。每个有限截取按原 schedule C 有 sqrt(E(G))≤2j₀^−30，M(F)≤j₀^−30。一切先前 targets 均可。改到 1/4−1/k 仅需另删 (B6)。
Hypotheses / conditions (verbatim): 对每个正整数三元组 (m,u,v) 满足 u|m、v|m，取 ζ_m=exp(2πi/m) 和正实根。数域 Q(ζ_m,9^(1/u),25^(1/v)) 及 Q(i,ζ_m,9^(1/u),25^(1/v)) 的 Dedekind zeta 函数所有 0<Re s<1 的零点均有 Re s=1/2。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-20,206,209,212,216；8f548b4f0b8222cc48808a6609aefc6d57b082e7 R01/S1 §§3–5。
Proof location (section numbers of this report): BANDS.md §§2.1–2.3。
Most fragile step: F6 的两个分母分别用 A 的 min 上界；非零目标第一矩只在完整环面上使用。
Numerical checks done (what, code location, result): code/bands.py 放宽窗 286 标签、420 组整除，156 个四类零目标以及 6 组幂次。
What this does NOT show: 未给出这一段的 T，非零第一矩不等于原 (9)。
Inputs still missing for the target: 显式桥段与剩余高半指数费用。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 处理双大素数交叉支撑及余集的基数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-218
Lane / sub-task / target: A / 剩余陪集与高阶矩 / D-ARITH
Headline (one sentence): 对每次条件积分使用新的两陪集，允许以三半指数之积的立方根替换每一项的长轴价格。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 按 PEEL §1，任意同轮 m 元组的实际条件概率乘积的历史平均≤I(R)/R ×∏r_i Z_i/M_i，Z_i 为零目标 C_i，非零目标 min(A_i,22(A_i B_i C_i)^{1/3})。单窗有 (J3)–(J4)。
Hypotheses / conditions (verbatim): 原递增 schedule C；四类各自统一，指定 targets 固定，真实 h,g。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-20,180；8f548b4f0b8222cc48808a6609aefc6d57b082e7 R01/S1 §4。
Proof location (section numbers of this report): PEEL.md §1。
Most fragile step: 只在历史换回 Haar 后按 L 条件化；每个重复标签都保留自己的完整新块。
Numerical checks done (what, code location, result): code/peel.py 核 16984 个 d、142 对小陪集全部 targets、39382 个低位并。
What this does NOT show: 不能据此篡改原 T 的 1/H。
Inputs still missing for the target: 统一处理所有大 q，证明余集足够稀疏。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 给 48 阶矩显式模数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-219
Lane / sub-task / target: A / 大 top 的 48 阶矩 / D-ARITH
Headline (one sentence): 对比 min(A,(ABC)^(1/3)) 再多出一段实幂的 top 可无条件在全部窗合并后付正部。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 整数 k≥100，j₀=2(2^(6k+26))^16。每个 j≥j₀ 的 X=2^j 窗中取 q≥X^(1/16)min(A,(ABC)^(1/3))，全并按 δ_q/1000 付正部之和≤j₀^−30。
Hypotheses / conditions (verbatim): 原 schedule C 任意有限面板和固定 targets，允许有其它历史。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-218,217 中无条件的 (B4)。
Proof location (section numbers of this report): PEEL.md §2 (J5)–(J6)。
Most fragile step: 各窗在同一个完整历史的分布上用三角不等式。
Numerical checks done (what, code location, result): code/peel.py 小窗满足门槛 4797 个，交叉幂次检查 1030301 组。
What this does NOT show: 不等同于 T 的原始价格。
Inputs still missing for the target: 全部高半指数且 top 不够大的素数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用 AB 的因子筛和短关系计数压缩未知集合。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-220
Lane / sub-task / target: A / 双指数整除与稀疏余集 / N-COND
Headline (one sentence): GRH 下大半指数中未过 (J5) 的全部素数有每窗 X^0.9 乘对数幂的有效基数界。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): V=log X≥10^5，X<p≤2X 的惰性素数中 A>X^.1 且 q<X^(1/16)Z* 的个数不超过 10^7 X^.9(1+V)^8。
Hypotheses / conditions (verbatim): 对每个正整数三元组 (m,u,v) 满足 u|m、v|m，取 ζ_m=exp(2πi/m) 和正实根。数域 Q(ζ_m,9^(1/u),25^(1/v)) 及 Q(i,ζ_m,9^(1/u),25^(1/v)) 的 Dedekind zeta 函数所有 0<Re s<1 的零点均有 Re s=1/2。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-206,217,219。
Proof location (section numbers of this report): PEEL.md §3 (J7)。
Most fragile step: 选的是 AB 的因子。没有中间因子时其小因子总积≤X^.1，且 M 至多容纳两个大素因子。
Numerical checks done (what, code location, result): code/sparse.py 35743 组形式三分支，741 颗实素数，3 个短关系。
What this does NOT show: 稀疏不推出费用小。
Inputs still missing for the target: 有限桥段、余集的原价。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 与旧集正部证书和 BANDS 合并。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-221
Lane / sub-task / target: A / 有效余集命题 / N-COND
Headline (one sentence): 在给定 GRH 下只须为显式桥段和每窗 X^.9 对数幂大小的余集证明 (J9)。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): (J8) 的放宽版 R′ 真实重数按 (J9) 加双前缀足以推出 (N)，联合正部上界 0.9991。
Hypotheses / conditions (verbatim): 对每个正整数三元组 (m,u,v) 满足 u|m、v|m，取 ζ_m=exp(2πi/m) 和正实根。数域 Q(ζ_m,9^(1/u),25^(1/v)) 及 Q(i,ζ_m,9^(1/u),25^(1/v)) 的 Dedekind zeta 函数所有 0<Re s<1 的零点均有 Re s=1/2。 对某个整数 k≥100，按 PEEL §4 的 R′ 和真实阶对重数 v_N，对每个整数 N≥1 有 Y(v_N)+2∑L_{A4,*}(x)v_N(x)≤0.038818519988250877。若 R′ 远端条件改成仅 q<X^(1/16)Z* 的 S_large(k)，则可去掉 GRH。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-04,208,211,217–220；8f548b4f0b8222cc48808a6609aefc6d57b082e7 R01/S1 §§3–5,10。
Proof location (section numbers of this report): PEEL.md §4 (J8)–(J10)。
Most fragile step: 按同一完整历史合并，0.219 付原价与 G，另 0.001 付高阶 W。
Numerical checks done (what, code location, result): code/sparse.py 用有理数核 (J10) 及双前缀和式。
What this does NOT show: 不证明所列算术不等式，不能把 (J7) 当 (J9)。
Inputs still missing for the target: 桥段与罕见高半指数的原价。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 探索可代替 (J9) 的更弱算术条件，检验 GRH 的余量。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-222
Lane / sub-task / target: A / 第 21 层等阶 / D-ARITH
Headline (one sentence): g₂₁ 的第八个等阶标签 8 的 gcd 为 1。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): (D3) k=21，j=8，4540828396 bits 的 N，gcd(N,M_+)=1。
Hypotheses / conditions (verbatim): 按 TOWER_DATA.md §9.2 的定义。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-132,151,167,175,192,213。
Proof location (section numbers of this report): TOWER_DATA.md §9.2。
Most fragile step: 对应 15^m−1，区别于负标签。
Numerical checks done (what, code location, result): code/ninth.cpp 用时 3857.46 秒，code/ninth_check.py 9960 个小例及 126 行检查通过。
What this does NOT show: 未算 5 支，未完成整体。
Inputs still missing for the target: 全层及尾部计费。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 算 5 支并合并九支。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-223
Lane / sub-task / target: A / D-ARITH / T
Headline (one sentence): 截断 H 的所有惰性素数恰由四个极大元乘积的 gcd 给出。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 任意 Y≥5,N≥1，四个 (A1) 互素，其不同惰性因子恰为 p>Y,H≤N，赋值按 (A2)。
Hypotheses / conditions (verbatim): Y,N 为整数，阶与符号如 ANTICHAIN §1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 8f548b4f0 原 fibrekit；P-NTAIL-14 符号论证。
Proof location (section numbers of this report): ANTICHAIN.md §§1–1.1
Most fragile step: 允许两个不同极大倍数，分裂因子和重数必须单独处理。
Numerical checks done (what, code location, result): code/antichain.cpp、code/antichain.py 在 9 组参数核对，见 P-NTAIL-224。
What this does NOT show: 阶窗外的上界。
Inputs still missing for the target: 全尾交叉及余量。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 核对 H 窗能否补齐 D 与 p 截断之外的标签。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-224
Lane / sub-task / target: A / D-ARITH / T
Headline (one sentence): H≤19999 有三个惰性标签，两个的共同阶大于 300001。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): p>10^7 无上限。H≤2401 无标签；H≤19999 的 3 个标签合计 10^18 B∈[1005378488010,1005378488011]。
Hypotheses / conditions (verbatim): GMP/gmpxx 精确整数运算，Python 整数核查。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-223；8f548b4f0 R01/S1 §5 和 fibrekit。
Proof location (section numbers of this report): ANTICHAIN.md §§2–2.1
Most fragile step: 用一次 gcd 的精确运算保证完整，模校验只作诊断。
Numerical checks done (what, code location, result): code/receipts/anti_small.csv 九个 (A1)，包括小窗 Python 直接比整数和各窗重数重建。
What this does NOT show: 这些素数均已由 A4* 收费，未额外获得余量。
Inputs still missing for the target: 一般余集。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 估算更大的有限 H 窗，检查与 A4* 的差集。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-225
Lane / sub-task / target: A / D-ARITH / 非零交点
Headline (one sentence): 同一目标下可用一组多项式条件控制任意多对陪集的交点总数与平方和。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 大小 x,y 的乘法子群，互异 s 对陪集，同一非零和。解数均值≤1+4max((xy/s)^(1/3),xy/p)；平方和≤2(1+4xy/p)E+20√(xy E)，E 为这些对的解数之和。
Hypotheses / conditions (verbatim): p 素，正 x,y 整除 p−1；所有对固定同一个非零目标。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 本篇自足；沿用 P-NTAIL-20 三角支撑。
Proof location (section numbers of this report): COSETS.md §1
Most fragile step: 每对陪集同时施加导数条件，未知数仍足且任一非平凡组合不恒零。
Numerical checks done (what, code location, result): code/cosets.py 6916 组 1330863 个前缀、6 组较大素数及常数网格。
What this does NOT show: 零目标、不同陪集任意改目标的估计。
Inputs still missing for the target: 多轮求和。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把投影集中的上界代入实际二阶矩。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-226
Lane / sub-task / target: A / D-ARITH / (N)
Headline (one sentence): 低位 d 的二阶集中可从 d 省到含 √(dv) 的行和。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): H² 倍的真实条件概率平方积分对非零目标≤min(d,2dv/f+8H/p+20√(Hdv)/f)，零目标为 0 或 d(H/D)²；同轮合计满足 (C4)。
Hypotheses / conditions (verbatim): f=min(h,g)，d|r，v=gcd(h,g,d)。原 schedule C，四类各自适用，全部先前固定 targets 允许。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-225；8f548b4f0 R01/S1 §§2–4。
Proof location (section numbers of this report): COSETS.md §2
Most fragile step: 每个 d 的陪集个数是 dv；只在 CRT 转 Haar 之后独立，放宽成同时整除时保留 d 对应的投影。
Numerical checks done (what, code location, result): code/cosets.py 覆盖 53930 组非零投影、110 组整线以及 84 个历史面板。
What this does NOT show: 未减小原 T 定义的形式价格。
Inputs still missing for the target: 控制投影行和及无穷余集。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把 d/gcd(h,g,d) 当成指数中的已知因子，与 GRH 下的分裂计数合用。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-227
Lane / sub-task / target: A / 分裂计数 / N-COND
Headline (one sentence): 临界比例下推到 q≥√A Q^12 的投影行和。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): X=2^j, V=log X≥10^5, Q^(1/12)≥10^12(1+V)^12。对 (C5) 内任意非零固定目标的子集，(C6) 行界 Q^(−3/2)，实际加权二阶矩≤Q^(−1)。
Hypotheses / conditions (verbatim): 对每个正整数三元组 (m,u,v) 满足 u|m、v|m，取 ζ_m=exp(2πi/m) 和正实根。数域 Q(ζ_m,9^(1/u),25^(1/v)) 及 Q(i,ζ_m,9^(1/u),25^(1/v)) 的 Dedekind zeta 函数所有 0<Re s<1 的零点均有 Re s=1/2。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-206、226；8f548b4f0 R01/S1 §§2–4。
Proof location (section numbers of this report): COSETS.md §3
Most fragile step: 按 d 的固定部分 e 延长到 b，对每对 u,w 只付一次主项，误差另用 1/z 计数。
Numerical checks done (what, code location, result): code/rows.py 两组参数、15666 组形式面板和真实全窗 18 个素数共 434 个 d。
What this does NOT show: 未对零目标应用非零交点，未由此推出 T 或无条件的 (N)。
Inputs still missing for the target: 小 top、很短长轴、显式桥段。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 分析 q≤√A 附近无中间因子时所有指数的组成。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-228
Lane / sub-task / target: A / D-ARITH / 低位 inflation
Headline (one sentence): 用短模数的权保留 2^ω 的单对数调和代价。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): X≥2，有显式非负权 a(d) 支持在 d≤X^.096，所有 n≤X 满足 2^ω(n)≤∑_{d|n}a(d)，且 ∑a(d)/φ(d)≤exp(2^24)(1+log X)。
Hypotheses / conditions (verbatim): n 为正整数，ω 计不同素因子。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足的二项式与 Euler 乘积估计，无文献输入。
Proof location (section numbers of this report): FIFTH.md §1
Most fragile step: 用极大前缀的互补约数对收取 m 项；γ>1 时仅取平方自由 Euler 积。
Numerical checks done (what, code location, result): code/weighted_divisors.py，12000 个小整数、大乘积四组，常数与边界均通过。
What this does NOT show: 不直接限制阶的重数或 T 费用。
Inputs still missing for the target: 需将短模数与分裂误差接合。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在 AB 没有中间因子时估计 A 的大素因子倒数和。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-229
Lane / sub-task / target: A / D-ARITH / 余集形状
Headline (one sentence): 无中间因子且 top 低于临界线时，大素因子必有二加六个。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 1<Q≤X^.0001，(D3) 推出 (D4)；Δ=log Q≥1 时 (D5) 的 A 调和代价≤10^17 Δ^4/V²。
Hypotheses / conditions (verbatim): A,B,C,D,q 按 FIFTH，允许重因子，AB/C²|D。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-228 的 (D2)，余下自足。
Proof location (section numbers of this report): FIFTH.md §§2–2.1
Most fragile step: 固定 B 中两个大因子后必须仍能选择 A 的任意因子。
Numerical checks done (what, code location, result): code/fifth.py 的 1000 个宽度、1386 组形式整数及 18 个素数区间。
What this does NOT show: 没有以整数样本声称真素数阶。
Inputs still missing for the target: 按 A 和短模数联合付费。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 保留 F6 的 log p 权并把 (D5) 合到可求和的幂。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-230
Lane / sub-task / target: A / N-COND / 第五次幂端点
Headline (one sentence): GRH 下整窗通过 A=X^(1/5)，并可再乘 2^ceil(j^(1/4−1/k))。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): 整数 k≥100,j≥2^(2^26 k²)。X=2^j,Q=2^ceil(j^(1/4−1/k))。对 X^(1/5−1/k)<A≤X^(1/5)Q 全体，存在按 §3 分组使 (D8) 成立，两种费用跨窗和各<10^(-12)。
Hypotheses / conditions (verbatim): 对每个正整数三元组 (m,u,v) 满足 u|m、v|m，取 ζ_m=exp(2πi/m) 和正实根。数域 Q(ζ_m,9^(1/u),25^(1/v)) 及 Q(i,ζ_m,9^(1/u),25^(1/v)) 的 Dedekind zeta 函数所有 0<Re s<1 的零点均有 Re s=1/2。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-206、209、216–217、225–229；8f548b4f0 R01/S1 §§2–4。
Proof location (section numbers of this report): FIFTH.md §3
Most fragile step: C6 中 τ 的上界只对用过的模数要求，最后 (D10) 保留 log p，必须有 −1/2+0.4+0.096+0.0002<0。
Numerical checks done (what, code location, result): code/through.py 1892 个真实标签、13791 个附加模数、20 组装组检查；前件的独立数值见各自证书。
What this does NOT show: 不以交点节省推原 T；没有从 GRH 单独推 (N)。
Inputs still missing for the target: 剩余短阶和显式起点前的桥段。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 将新行界和跨端点区域接回统一的算术剩余条件。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-231
Lane / sub-task / target: A / N-COND / (N)
Headline (one sentence): 在保留所有未核桥段时，进一步缩小 (J9) 所需的标签集。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): 某 k≥100 的 GRH_9,25 + S_fifth(k) ⇒ (N)，合并后的实际正部上界 <0.9991。
Hypotheses / conditions (verbatim): 对每个正整数三元组 (m,u,v) 满足 u|m、v|m，取 ζ_m=exp(2πi/m) 和正实根。数域 Q(ζ_m,9^(1/u),25^(1/v)) 及 Q(i,ζ_m,9^(1/u),25^(1/v)) 的 Dedekind zeta 函数所有 0<Re s<1 的零点均有 Re s=1/2。 S_fifth(k)：在 FIFTH §4 明定筛选后的 v_N 上，对每个正整数 N 有 𝒴(v_N)+2∑ L_A4*(x)v_N(x)≤0.038818519988250877。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-04、204、217、221、227、230；8f548b4f0 R01/S1 §10。
Proof location (section numbers of this report): FIFTH.md §4
Most fragile step: 原面板的历史固定，先取 (J5)，只把未支付的 (B6) 放在新组；零线不代入 (C6)。
Numerical checks done (what, code location, result): code/through.py 用有理数核预算，数值前缀用 P-NTAIL-204。
What this does NOT show: 不证明 S_fifth 或 GRH 单独充分。
Inputs still missing for the target: 更短阶、剩余 top 及全部桥段。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验低于 √A 的 q 是否还可利用其它固定因子消元。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-232
Lane / sub-task / target: A / 低位事件 / (N)
Headline (one sentence): 用同一组低位事件截断所有条件上峰，保留向下覆盖和各层的高阶矩上界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 任意有限 U，S≥3，1≤k(D_p)≤R，τ(D_p)≤T。若 (M1) 及各 b_i∈(0,1]，则 (M2)–(M3) 新并集包含原并，所有 t≥2 整数有 (M4)。
Hypotheses / conditions (verbatim): 固定 parity 与一套固定 targets，原 schedule C，所有先前历史可有其它事件。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 8f548b4f0 R01/S1 §§2–4，P-NTAIL-226 的逐行与补轴论证。
Proof location (section numbers of this report): MARKERS.md §1
Most fragile step: 截去的原事件由严格较低层的未截事件覆盖。投影阈值必须覆盖全部 p:qe|D，不能只取 top=q。
Numerical checks done (what, code location, result): code/markers.py 72 面板 247482 个原命中点次，32 次二次截去，1200 个条件组和 720 个矩。
What this does NOT show: 没有从低位整合得到原 T，未先验控制 (M1)。
Inputs still missing for the target: 可付费用的阈值、分裂计数与短阶余量。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按层数调高矩阶，给 b_0 明确充分值。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-233
Lane / sub-task / target: A / D-ARITH / (N) 的低位输入
Headline (one sentence): 层数 R 的提前截断只需 Z^(−18R²) 的小素数支撑行界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (M6) 且每个 D 有 1 至 R 个 ≥S 的不同素因子时，(M7) 成立，原事件并包含在新事件的合并上界中。
Hypotheses / conditions (verbatim): S≥3，R 正整数，Z≥2。原 schedule C，全部先前固定 targets、四类分别适用。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-232。
Proof location (section numbers of this report): MARKERS.md §2
Most fragile step: 按层选 t=R+1 而在同一 t 下合并；在 (M6) 必须允许任意大因子 q。
Numerical checks done (what, code location, result): code/marker_levels.py 500500 个层差及真惰性 p=10·3^619+1 的整线，194 个非空标记。
What this does NOT show: 不推原算术价 T。
Inputs still missing for the target: (M6) 的无穷窗输入及补集。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): GRH 下处理 A 接近 X^(1/4) 的整窗。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-234
Lane / sub-task / target: A / 分裂计数与标记 / N-COND
Headline (one sentence): 原 schedule C 下，GRH 处理 A≤X^(1/4−1/k_j) 的整个无穷段，k_j 随窗增长。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): j≥2^8192，X=2^j，k_j=floor(log₂ j/32)。在 (M8) 内 (M9) 的两项分别至多 exp(−V^(3/20)/2) 与 exp(−V^(3/20))，含所有固定目标与全部历史。
Hypotheses / conditions (verbatim): 对每个正整数三元组 (m,u,v) 满足 u|m、v|m，取 ζ_m=exp(2πi/m) 和正实根。数域 Q(ζ_m,9^(1/u),25^(1/v)) 及 Q(i,ζ_m,9^(1/u),25^(1/v)) 的 Dedekind zeta 函数所有 0<Re s<1 的零点均有 Re s=1/2。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-206、228、230 的装组证明、232–233；8f548b4f0 R01/S1 §3–4。
Proof location (section numbers of this report): MARKERS.md §3
Most fragile step: 先付小素数部分过大的 M 和过大 τ，再对剩下的 q,d 用 m=[A,qd]；k(D) 必须至少为 1。
Numerical checks done (what, code location, result): code/marker_grh.py 的 7744 组边界、真实 120756 个模数及 3230 个首过因子标签。
What this does NOT show: 不证明原价 T，也不证明 GRH 足以推出 (N)。
Inputs still missing for the target: A 的上方及显式桥段。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 将标记事件接到旧集和原价余量。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-235
Lane / sub-task / target: A / N-COND / (N)
Headline (one sentence): 剩余量只需一段显式桥和超过近 1/4 指数的短阶素数。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): GRH_9,25 + S_diamond ⇒ (N)，原 schedule C，改用 (M2)–(M3) 后实际正部<0.9991。
Hypotheses / conditions (verbatim): 对每个正整数三元组 (m,u,v) 满足 u|m、v|m，取 ζ_m=exp(2πi/m) 和正实根。数域 Q(ζ_m,9^(1/u),25^(1/v)) 及 Q(i,ζ_m,9^(1/u),25^(1/v)) 的 Dedekind zeta 函数所有 0<Re s<1 的零点均有 Re s=1/2。 S_diamond：在 MARKERS (M14) 筛选的 v_N 上，每个正整数 N 都有 𝒴(v_N)+2∑ L_A4*(x)v_N(x)≤0.038818519988250877。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-04、204、219、232–234，8f548b4f0 R01/S1 §§2–5、10。
Proof location (section numbers of this report): MARKERS.md §4
Most fragile step: 先替换标记再建立同一历史，门槛总和按轮分别付，保持原价组含两个方向交叉。
Numerical checks done (what, code location, result): code/marker_grh.py 检查有理分配，旧表与 A4* 见前件。
What this does NOT show: 未声称 GRH 单独推出 (N)、T 或 S_diamond。
Inputs still missing for the target: (M15) 的未支付范围。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查是否能降低稀疏剩余集的算术要求或直接消元。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-236
Lane / sub-task / target: A / simultaneous divisor witnesses / D-ARITH
Headline (one sentence): 给定分裂模数时最好的两指数乘积为 m(m,C)，小投影另有随 d 缩小的立方根界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): MODULUS (R1)–(R3)，W 等于对 u|A,v|B 的 max min(uv,L/[u,v])，d|D,d≤Y 时 η≤30dZ_i/M。零线用 Z_0=C。
Hypotheses / conditions (verbatim): X=2^j, j≥7, k≥12 整数，X<p≤2X 惰性素数，任意固定 parity、全体固定 targets。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 8f548b4f0 R01 §2，P-NTAIL-20,218,232。
Proof location (section numbers of this report): MODULUS.md §1。
Most fragile step: 取满 u=(m,A),v=(m,B) 后要保留 lcm，非零估计只在小 d 上用。
Numerical checks done (what, code location, result): code/modulus.py 3268 个小标签，7443 条低位约束，1624 组同模数，未将小窗作为远端界。
What this does NOT show: 没有假定逐个模数上的分裂数量小。
Inputs still missing for the target: 带 τ 权的大模数合计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在标记证明中按 m 而非 uv 求和。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-237
Lane / sub-task / target: A / combined Kummer weights / N-COND
Headline (one sentence): 两指数给出的所有合格 (R4) 标签满足标记正部估计。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): j≥2^8192, k=floor(log₂ j/32)。任一 Z_i≤W 的有限组在相应窗内有 (M9)，i 逐颗按固定目标选。
Hypotheses / conditions (verbatim): 对每个正整数三元组 (m,u,v) 满足 u|m、v|m，取 ζ_m=exp(2πi/m) 和正实根。数域 Q(ζ_m,9^(1/u),25^(1/v)) 及 Q(i,ζ_m,9^(1/u),25^(1/v)) 的 Dedekind zeta 函数所有 0<Re s<1 的零点均有 Re s=1/2。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-205–207,212,218,232–234,236。
Proof location (section numbers of this report): MODULUS.md §2。
Most fragile step: 共同模数 m 的每个轴序和 r|M/m，主项用 W≤uv，误差用 W≤L/m，低位只用真正的 qd|D。
Numerical checks done (what, code location, result): code/modulus.py 7744 组常数、17786 个附加模数和小窗低位计算。
What this does NOT show: 没有给不满足 (R4) 的标签赋同样的费用，也没有证明 GRH。
Inputs still missing for the target: 稀疏的实际余集及桥段。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 接回一次真实扭曲。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-238
Lane / sub-task / target: A / combined Kummer weights / N-COND
Headline (one sentence): 剩余标签只需按两种可能失败的目标类型作并集。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): GRH_9,25 加 S_mod 给 (N)，采用原 δ，合并上界小于 .9991。
Hypotheses / conditions (verbatim): 对每个正整数三元组 (m,u,v) 满足 u|m、v|m，取 ζ_m=exp(2πi/m) 和正实根。数域 Q(ζ_m,9^(1/u),25^(1/v)) 及 Q(i,ζ_m,9^(1/u),25^(1/v)) 的 Dedekind zeta 函数所有 0<Re s<1 的零点均有 Re s=1/2。对每个正整数 N，用 MODULUS (R9) 和 j<2^8192 的桥段选出 p>4·10^9、300001<D≤N 的惰性素数，以其真实阶对重数 v_N 要求 Y(v_N)+2∑_x L_{A4*}(x)v_N(x)≤0.038818519988250877。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 8f548b4f0 R01 §§2–5,10，P-NTAIL-04,209–211,219,235–237。
Proof location (section numbers of this report): MODULUS.md §3。
Most fragile step: 先按两个失败条件取并，余下允许按给定目标分层，保持全部历史及新旧交叉项。
Numerical checks done (what, code location, result): code/modulus.py .work/full4.bin 对全部 94650316 个前缀标签的分类，760 个诊断候选中 635 个两种目标都满足 (R4)。
What this does NOT show: 没有在小窗外推。T、S_mod 仍 OPEN。
Inputs still missing for the target: 共同指数大素数与未验证的显式桥段。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验不要求对每个单独分裂模数分别达到 Hölder 界的思路。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-239
Lane / sub-task / target: A / exact primitive order tower / D-ARITH
Headline (one sentence): 第 21 层完整等阶 gcd 为 1，已计全部分裂素数。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): k=21 的 (D3) 标签 5 得 gcd=1，九标签的乘积与正负指派合并得 gcd(Φ_{3^21}(9),Φ_{3^21}(25))=1。
Hypotheses / conditions (verbatim): 精确整数运算，按 (D2) 与 (D3) 保留重数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-59,66,107,132,151,167,175,192,213,222。
Proof location (section numbers of this report): TOWER_DATA.md §§6–7,9.1–9.2。
Most fragile step: 要将两支 t 与全部九支相乘，5 标签已经含两个符号。
Numerical checks done (what, code location, result): timeout 6950 .work/ninth 5 21，5397375108 bits，4787.85 秒，6334844 KiB。ninth_check.py 对 127 行核验，k=21 返回 complete True。
What this does NOT show: 未从等阶推断共同阶原生商，也不覆盖 k≥22。
Inputs still missing for the target: (D4) 的 0, ±6 和无穷余量。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 依次运行剩下的异阶 gcd。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-240
Lane / sub-task / target: A / two simultaneous moduli / N-COND
Headline (one sentence): 固定比例窗口中两个指定大小的大素数因子在 p−1 中同时出现的三元组有显式下界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): QUARTER (Q1) 对两段 C,D 的 p=7 mod 12 真素数有 Σ|P_{c,d}|≥ρ²X/(100 log X)。
Hypotheses / conditions (verbatim): 0<ε≤.01 有理，ρ=ε/10，a=1/4+ε 或 1/3+ε，b=1/2−a−3ρ，X=2^j、log X≥ρ^(−100)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 8f548b4f0，P-NTAIL-193,194，WINDOWS (A4)，GROWTH §2。
Proof location (section numbers of this report): QUARTER.md §1。
Most fragile step: f_c f_d 准确选出本原字符，模 12 的可能实零点须另查。
Numerical checks done (what, code location, result): code/quarter.py 测 491 个真实三元组模数和居中等式，19802 组尺度参数。
What this does NOT show: 尚未对原 9,25 的两个阶作任何修改或下界。
Inputs still missing for the target: 将三元组对每个 c 截断，再在 d 上取一整行。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验一行中全部 q-primary 次序的价格。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-241
Lane / sub-task / target: A / split count resolution / N-COND
Headline (one sentence): 保留大素数 c 以外的全部投影时，每个整除计数都只变动 X^(1/2−ρ/3) 以内，仍容许大的一阶和。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): QUARTER (Q4)–(Q7)，选同一个 d，在每颗标签只做 c 次幂投影。价格比较使用 h',g' 的真实投影，零目标取 (1,0)。
Hypotheses / conditions (verbatim): (Q1) 的 ρ=ε/10≤.001，a=1/4+ε 或 1/3+ε，b=.5−a−3ρ，V≥ρ^(−100)，任意禁止集在窗内至多 ρ²X/(10^5 V) 个。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-26,240。
Proof location (section numbers of this report): QUARTER.md §2。
Most fragile step: 先选固定 d 和类型，按 c 截取后同一 [u,v] 至多有 3 个大素因子。
Numerical checks done (what, code location, result): code/quarter.py 87 组共 5557 个真实投影，39264 个新增条件。
What this does NOT show: 不对原生 9,25 的探针作任何虚假指派，没给出原阶反例。
Inputs still missing for the target: 原价与标记方法分别在何种误差尺度下失效。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用公共的 d 放大任何最后一轮选择的同组代价。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-242
Lane / sub-task / target: A / common projected section / D-ARITH
Headline (one sentence): 同一高位截面的投影可保留全部小测试却使任意整块次序及分轴 (9) 发散。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): QUARTER (Q8)–(Q9)。a=1/4+ε 时投影零目标第一矩至少 X^(1.8ε)，a=1/3+ε 时分开各素数的整块或单轴整块次序均有投影 B'≥X^ε。全部 (Q5) 留出平方根以下误差。
Hypotheses / conditions (verbatim): §1 (Q1)，§2 (Q4)–(Q5) 信息类；允许改成同一幂 J 所给的真实投影，不要求被删素因子处的原生整除；δ 逐轮任取 (0,1/2]。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 8f548b4f0 R01 §§2–5，P-NTAIL-240–241。
Proof location (section numbers of this report): QUARTER.md §3。
Most fragile step: 同一 J 必须在每个 M 上只删指定 c；d 缺席的轴阶自动小一因子 d。
Numerical checks done (what, code location, result): code/quarter.py 条件期望保留 5132 个标签，20528 个截面点，450 种整块次序与 26315 个有序项。
What this does NOT show: 未反证 T 或 (N)，也不能对原始两个阶断言所有次序都失败。
Inputs still missing for the target: 单独的分裂误差上界不含 c 处的原生模幂。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 加上实际半指数分布约束，核同一批点上的完整阶价格。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-243
Lane / sub-task / target: A / simultaneous probes on the same real primes / N-COND
Headline (one sentence): GRH 下投影的全部 (F6) 可通过而原阶价格极小，同一低位行仍有超过四分之一次幂的分界。
Claim type: CONDITIONAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): (Q1)–(Q10) 可加实际 A,B≤X^ρ、实际 B_V≤X^(-.1)、投影两半指数在 (X^a,X^(a+2ρ)] 及整张投影表满足 (F6) 的同一上界。
Hypotheses / conditions (verbatim): 对每个正整数三元组 (m,u,v) 满足 u|m、v|m，取 ζ_m=exp(2πi/m) 和正实根。数域 Q(ζ_m,9^(1/u),25^(1/v)) 及 Q(i,ζ_m,9^(1/u),25^(1/v)) 的 Dedekind zeta 函数所有 0<Re s<1 的零点均有 Re s=1/2。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-205–207,209,232–234,240–242。
Proof location (section numbers of this report): QUARTER.md §4。
Most fragile step: 保留 (F6) 必须用原证明的积分常数核查余量，不能仅从相对于真表的差推出。
Numerical checks done (what, code location, result): code/quarter.py 验积分 11000 和 (W3) 的常数，核验窗口投影，未以数值推断 GRH。
What this does NOT show: 不否定 GRH 的其它后果，不改动真实原生阶，不推出真实 (N) 有反例。
Inputs still missing for the target: 额外使用实际 c 次幂投影与原底数的差。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 给出改动支出在四分之一次幂另一侧的上界。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-244
Lane / sub-task / target: A / converse resolution / N-COND
Headline (one sentence): 同幂投影在四分之一次幂以下的新一阶和有幂次节省。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (Q11) 在 C'>C 的标签上分别按 C',A'≤X^(1/4−γ) 算 1/D',1/H'，均至多 2X^(−2γ)。同幂投影的任何阶改动都使 C'>C。
Hypotheses / conditions (verbatim): 投影阶为原阶的约数，整个窗内每个半指数联合整除测试新增至多 √X，0<γ<1/4。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-241，整数整除。
Proof location (section numbers of this report): QUARTER.md §5。
Most fragile step: 长短轴可能交换，必须数共同指数 C'，不能仅以较短投影轴为新增条件。
Numerical checks done (what, code location, result): code/quarter.py 13576 组，9646 次改动、620 次两轴交换。
What this does NOT show: 未给临界等号或 T 的最优分界。
Inputs still missing for the target: 原生整除信息仍需进入算术上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 研究投影条件之外的原生资源。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-245
Lane / sub-task / target: A / grouped rows / D-ARITH
Headline (one sentence): 原价格的上包络可按 M 中的完整 top 幂和重复素因子重新计行。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): FACTOR_PRICE (P2) 对任意正权成立，(P1) 以 G=Q c/rad(c) 代替单次 q，Q=q^v_q(M), c=C/q^v_q(C)。
Hypotheses / conditions (verbatim): X=2^j，j≥7，任一单窗惰性面板，原 schedule C，任意实数 s。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-209、228，基线 8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 R01/S1 (9)。
Proof location (section numbers of this report): FACTOR_PRICE.md §1。
Most fragile step: 在同一组里 M=Qcr 使 r 唯一确定 p，跨组只能在上包络作 Cauchy。
Numerical checks done (what, code location, result): code/factor_price.py 核 6140 标签、3510 组、33452 项。
What this does NOT show: 未把任意一组的上界当成全窗上界。
Inputs still missing for the target: 要把 A²/G 的加权和在窗间求和。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 合用最优分裂模数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-246
Lane / sub-task / target: A / index and primes / N-COND
Headline (one sentence): 在原 schedule C 下用最优分裂模数覆盖 A⁴/C≤X^(1/2−2/k) exp(−2V^(7/16))，可保留半次 top。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): (P3)–(P4) 对 0≤s≤1/2 成立，(P10) 包含于 U_j(1/2)。余集另满足 (P11) 两行时推出原 T。
Hypotheses / conditions (verbatim): 对每个正整数三元组 (m,u,v) 满足 u|m、v|m，取 ζ_m=exp(2πi/m) 和正实根。数域 Q(ζ_m,9^(1/u),25^(1/v)) 及 Q(i,ζ_m,9^(1/u),25^(1/v)) 的 Dedekind zeta 函数所有 0<Re s<1 的零点均有 Re s=1/2。 最后推 T 另需对某一 s、每个正整数 N 有 (P11) 中的 Y(b_N)+2∑ L_A b_N≤0.038818519988250876 且 E_{−s}(b_N)≤j_⋄^40。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-205、206、209–211、214、228、236、245。
Proof location (section numbers of this report): FACTOR_PRICE.md §§2–3。
Most fragile step: (P6) 误差不能在小因子与约数两次展开同时使用 Y，须对 (P7)–(P8) 插值。
Numerical checks done (what, code location, result): code/factor_aux.py 检验 490 个局部幂，34937 个分裂模数，268384 次选因子。
What this does NOT show: 未证明 (P11) 或把指标低于 j_⋄ 的桥段删去。
Inputs still missing for the target: 需要真实的剩余阶对质量。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 寻找更少使用 E_{−s} 的跨窗开销。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-247
Lane / sub-task / target: A / exact classification / D-ARITH
Headline (one sentence): 去掉渐近余量的分类在原有限窗留下 652 个标签。
Claim type: FINITE COMPUTATION
Polarity: NEUTRAL
Exact statement(s): FACTOR_PRICE §4 在 L=√X、F=1 的诊断中，0–5 格共 94643259 个，6 格 6405 个，7 格 652 个。
Hypotheses / conditions (verbatim): 取 10^7<p≤4·10^9 全部真实惰性素数与整阶，无额外素数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-204、245–246，使用 (P3) 的表达式而无须 GRH。
Proof location (section numbers of this report): FACTOR_PRICE.md §4。
Most fragile step: 不得以 F=1 替换远端所用的 F 与 F^−1。
Numerical checks done (what, code location, result): code/factor_price.py .work/full4.bin 核 94650316 个，读数见表。
What this does NOT show: 没有对新成员给出价格或无穷统计推断。
Inputs still missing for the target: 未处理的无穷窗和过渡区仍缺。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 分析通过与不通过分类的交叉核。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-248
Lane / sub-task / target: A / cross terms / D-ARITH
Headline (one sentence): 阈值积分将跨组原价控制在一边的加权上包络和另一边只付阶型失配的原价之间。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (C3) 给 Y(U,Z)^2≤(4/3)E_s^+(U)R_{−s}(Z)。余集乘子 Δ(g,a)≤min(a,2√a)，a=g/f，任意固定 k≥2 还可用 D_k a^(1/k)。
Hypotheses / conditions (verbatim): 任意原始或形式奇阶对，lcm 大于 1，任意实 s，任意有限非负权，原 schedule C。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-51、113、209，R01/S1 (9) 基线 8f548b4f0b8222cc48808a6609aefc6d57b082e7。
Proof location (section numbers of this report): CROSS_PROJECTION.md §1。
Most fragile step: 两边阈值权分别含 z^(−1/2)、z^(1/2)。固定 L 的约数对数目与 L|g 的第二次计数都要付。
Numerical checks done (what, code location, result): code/cross_projection.py，210 真实和 45 形式面板，含普通 Cauchy 的 4/3、3/2 两个反例。
What this does NOT show: 没有把原价认作 Gram 矩阵。
Inputs still missing for the target: 需要证明已划走部分付得起额外权 K(r)。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对 P246 检验六次方以上的约数和。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-249
Lane / sub-task / target: A / GRH cross terms / N-COND
Headline (one sentence): P246 的入选条件不变，额外约数权可付，交叉所需的余集条件降为 (C12)。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): (C8) 给出单窗和跨窗 E_s^+，附加 (C12) 时推出 T。若 s=1/2，(C12) 第二行只需对 a>q 的有序项检查并将常数减 2。
Hypotheses / conditions (verbatim): 对每个正整数三元组 (m,u,v) 满足 u|m、v|m，取 ζ_m=exp(2πi/m) 和正实根。数域 Q(ζ_m,9^(1/u),25^(1/v)) 及 Q(i,ζ_m,9^(1/u),25^(1/v)) 的 Dedekind zeta 函数所有 0<Re s<1 的零点均有 Re s=1/2。 推 T 另用对某一 0≤s≤1/2、每个整数 N≥1 都有 Y(b_N)+2∑L_A b_N≤0.038818519988250876、R_{−s}(b_N)≤j_⋄^40，b_N 取 (P11) 的真实余集重数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-204–206、209–211、245、246、248。
Proof location (section numbers of this report): CROSS_PROJECTION.md §2。
Most fragile step: 高次幂局部和必须在 m 上用 N(ℓ^i)^(11/10)≤32(i+1)^7，直接用 τ^11 不可和。
Numerical checks done (what, code location, result): code/cross_weight.py 399 个本地幂，7744 组尺度，27318 个组内项。
What this does NOT show: 没有用 (C12) 检验代替证明。
Inputs still missing for the target: 桥段及一般失配的剩余阶对。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查坏端的单侧失配能否继续压缩。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-250
Lane / sub-task / target: A / cross fee diagnostic / D-ARITH
Headline (one sentence): 7057 个有限标签上的 R_{−1/2} 约为原 E_{−1/2} 的十分之一。
Claim type: FINITE COMPUTATION
Polarity: NEUTRAL
Exact statement(s): 267277 项中 176430 项严格降价。R_{−1/2}<0.000123133，E_{−1/2}>0.00119145。
Hypotheses / conditions (verbatim): 取 P247 第 6、7 格之间及各自内部，s=1/2。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-247、248。
Proof location (section numbers of this report): CROSS_PROJECTION.md §3。
Most fragile step: 使用原价分子 f，不能将 Δ 算成 Δ²。
Numerical checks done (what, code location, result): code/cross_projection.py .work/full4.bin，逐颗用 fibrekit，计价网格 10^−28。
What this does NOT show: 未涵盖余集与已知前缀的异组项，也没有外推。
Inputs still missing for the target: 真实无穷范围的 (C12)。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 分析大失配是否真的需要余集重加权。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-251
Lane / sub-task / target: A / conditional price shape / D-ARITH
Headline (one sentence): 原价跨组额外乘子随 a=g/f 至多为 2^((1+ε)log a/loglog a)，带显式起点。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (U1)–(U4) 成立，对 0<ε≤1 取 loglog a≥10^4/ε²。
Hypotheses / conditions (verbatim): 任意形式奇阶对、有限非负权、任意实 s，schedule C。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-248。
Proof location (section numbers of this report): UNMATCHED.md §1。
Most fragile step: 素幂卷积在 v_l(L)>0 后必须同时给足 τ(L)^2。
Numerical checks done (what, code location, result): code/unmatched.py，3432 次局部和，11188 次 L 检查。
What this does NOT show: 未保证对 P249 原来的 k 可直接插入任意增长的 b。
Inputs still missing for the target: 匹配下界及所有余项的算术估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用新的 k 支付 K_q。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-252
Lane / sub-task / target: A / asymptotic coindex / N-COND
Headline (one sentence): 改变有效起点和 k 后可按原价使用 P251 的跨组乘子。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): (U6) 对 0≤s≤1/2 成立，使用 (U5)。按该处新余集的 (C12) 改用 R^♯_{−s} 和 j_♯^40 时推出 T。
Hypotheses / conditions (verbatim): 对每个正整数三元组 (m,u,v) 满足 u|m、v|m，取 ζ_m=exp(2πi/m) 和正实根。数域 Q(ζ_m,9^(1/u),25^(1/v)) 及 Q(i,ζ_m,9^(1/u),25^(1/v)) 的 Dedekind zeta 函数所有 0<Re s<1 的零点均有 Re s=1/2。 仅推出 T 另要求对某一 0≤s≤1/2 每个正整数 N 的新余集均满足 Y(b_N)+2∑L_A b_N≤0.038818519988250876、R^♯_{−s}(b_N)≤j_♯^40。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-246、248、249、251。
Proof location (section numbers of this report): UNMATCHED.md §2。
Most fragile step: J(m) 的局部级数只余 1.3 的幂，不能把 7.7 上整后再求和。
Numerical checks done (what, code location, result): code/unmatched.py 668928 组起点取整和单素数幂上界。
What this does NOT show: 未证余集条件。
Inputs still missing for the target: 剩余阶对仍需新的原生算术信息。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验额外乘子的首项常数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-253
Lane / sub-task / target: A / cost of unmatched factors / D-ARITH
Headline (one sentence): 在真单标签加形式余组的跨组不等式中，自然对数首项常数 log 2 不能降低。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): (U7) 给出原生单标签的 E^♯ 和乘 B_ε 的余组原价均趋零但跨组原价无界的显式构造，B_ε(a)=2^((1−ε)log(a+e^e)/loglog(a+e^e))。
Hypotheses / conditions (verbatim): 0<ε≤1 有理，η=ε/100，X=2^j，loglog X≥10^8/η²，另一组可为任意正奇阶，原升序、schedule C 和 (9)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-193、228、248、251。
Proof location (section numbers of this report): UNMATCHED.md §3。
Most fragile step: 共同 q 幂调整到 2^((1−4η)k) 附近，才同时有小对角与大交叉。
Numerical checks done (what, code location, result): code/unmatched.py 92 面板、77556 项，code/unmatched_test.py 核 20000 组 ε。
What this does NOT show: 没有令余组奇阶满足原生两模幂。
Inputs still missing for the target: 如何限制真实阶中这种支撑与失配的同时出现。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 将同一阶型实现为真实共同投影。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-254
Lane / sub-task / target: A / simultaneous projections / N-COND
Headline (one sentence): GRH 下匹配首项常数的阶对可取两轴各用一个共同奇幂的真实素数截面。
Claim type: CONDITIONAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): (U7)、(U12) 可同时成立，未投影原价≤X^(−3/10)+H^(−16)。p0 在 (U6) 内，其它标号投影后均在外，所有 (F6) 上界以及 ≤k 的素数处阶赋值均保持。
Hypotheses / conditions (verbatim): 对每个正整数三元组 (m,u,v) 满足 u|m、v|m，取 ζ_m=exp(2πi/m) 和正实根。数域 Q(ζ_m,9^(1/u),25^(1/v)) 及 Q(i,ζ_m,9^(1/u),25^(1/v)) 的 Dedekind zeta 函数所有 0<Re s<1 的零点均有 Re s=1/2。 使用 P253 的参数与原价，允许在选中的标号对两轴各作一个共同幂投影。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-98、205–207、243、252、253。
Proof location (section numbers of this report): UNMATCHED.md §4。
Most fragile step: 用两个 Mellin 主项之差取惰性，在 (U14) 中排除首端因子，确保 CRT 同时保留 p0。
Numerical checks done (what, code location, result): code/unmatched_test.py 核 14823 组包含排除，P255 核真实投影。
What this does NOT show: 不能把投影价格视为原始价格，也没有否证 GRH 推 T。
Inputs still missing for the target: 需要用逐颗原生同余排除这一失配。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 考察实际原生阶的共同因子饱和。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-255
Lane / sub-task / target: A / projected sample / D-ARITH
Headline (one sentence): 21 颗真实素数可用同一对 202 bits 的奇数实现指定低位阶，同时保持第 22 颗素数的两阶。
Claim type: FINITE COMPUTATION
Polarity: NEUTRAL
Exact statement(s): q=83，Q=q²，P=1001，UNMATCHED §4.4 的全部 21 个 R_i，所有 441 个有序项满足 (U11)，与首端交叉除以对角为 83。
Hypotheses / conditions (verbatim): 取 §4.4 逐一列出的池、前缀、奇数筛选规则和幂的 CRT 代表。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-248、253 及基线 8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 fibrekit。
Proof location (section numbers of this report): UNMATCHED.md §4.4。
Most fragile step: 对每颗利用 D>√p 及所有删素因子检验，不只测可能的阶。
Numerical checks done (what, code location, result): code/unmatched.py，21 顶点，2167 个改动探针。
What this does NOT show: 没有以小实例代替 (U7) 的不等式。
Inputs still missing for the target: 还需真实的原生阶质量。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验保持阶与丢掉投影间的区别。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-256
Lane / sub-task / target: A / nonzero conditional moments / D-ARITH
Headline (one sentence): 同一轮未揭示的共同 top 幂在非零目标的每个条件因子上都给出立方根的节省。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): SHARED_POWER (P1)–(P4)。u=(h,g)，s=D/u，U=q^v_q(u)。非零时每个端点以 D 归一后最多 min(D/H,5(s/U)^(1/3)+2/C)，任一首端另有 5(s²/D)^(1/3)+2/C。零时用 1。
Hypotheses / conditions (verbatim): 任意有限真实面板，递增整块，I≤2，四类中任一个，全部固定 targets 及先前 targets，0≤w_p≤1，任意正整数矩。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 8f548b4f0 的 R01/S1 §4，P-NTAIL-180、218、225。
Proof location (section numbers of this report): SHARED_POWER.md §1
Most fragile step: 保留 4/p 项，每次用完整独立新块，不能向上投影解集或逐点减均值。
Numerical checks done (what, code location, result): code/shared_power.py，16984 个 d 及 93312 个实际目标实例，无违反。
What this does NOT show: 原 T 仍规定 1/H，零目标同阶没有此节省。
Inputs still missing for the target: 低位整格的权重总和上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 让阶数随 top 增长，给全体格明确的高阶正部界。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-257
Lane / sub-task / target: A / arbitrary real moments / D-ARITH
Headline (one sentence): 每个实阶只需取整数前缀再用一次凹性，可以把重数要求改成低位的约数平均。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): SHARED_POWER (P5)–(P9)。任意 d=m+θ≥1 使用 e^(1/d)σ^(1−1/d)。B(v)≤KF(v) 时真实条件和的 d 次矩至多 K^d E F(V)^d (E F(V))^θ。
Hypotheses / conditions (verbatim): m 为正整数，0≤θ<1，F 正且随整除非降、次乘。P256 的整块历史、非负权和全部 targets。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-180、256。
Proof location (section numbers of this report): SHARED_POWER.md §2
Most fragile step: 前缀指数 (1−θ/d)/m=1/d。扩展项仍在和内，绝不把 θ 次幂分配给每一项。
Numerical checks done (what, code location, result): code/real_prefix.py 的 336 个实阶矩，含 48 个准确退化比较，240 个双严格。
What this does NOT show: 不声称任意目标的凸序受人工 V 控制。
Inputs still missing for the target: 取 F=τ 后需匹配大 q 的允许规模，真实算术仍缺。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用 V 的显式矩母函数求上界及形式反例。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-258
Lane / sub-task / target: A / optimal moment / D-ARITH
Headline (one sentence): 大 top 的约数平均门槛可用 τ(V) 的唯一实数鞍点给出，含首三个对数修正的有效区间。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): TOP_SADDLE (Q1)–(Q5)。x=log q，a=log x，Z=log E exp(t log₂ τ(V))，tZ'−Z=x，z=Z'。x/z 在 a−2 log a−1−log 2+(3 log a+1+log 2)/a 的 100(log a)²/a² 邻域内。
Hypotheses / conditions (verbatim): 原 schedule C，q 素，a≥1000，V 取全部奇素数 ℓ<q 的独立指数尾 I(ℓ)/ℓ^j。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-180、257，ENDPOINT §3.1、EXCESS §3 的初等素数和。
Proof location (section numbers of this report): TOP_SADDLE.md §1
Most fragile step: 小素数被占满，不能把 ℓ≤exp(t) 的一阶和照抄到均值中。
Numerical checks done (what, code location, result): code/saddle_power.py 五个小鞍点、4115 个局部参数、五个 a 各 9 个端点组合。
What this does NOT show: 没有假设真实阶一定在准许的规模内。
Inputs still missing for the target: 真实的低位累计重数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 核定可用正部价格和实际历史下的反例。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-259
Lane / sub-task / target: A / summable high moments / D-ARITH
Headline (one sentence): 一个同时包含每个低位全部 q 幂的约数平均上界足以把大 top 的正部总价压到 exp(−6000)。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): TOP_SADDLE (Q6)⇒(Q7)，阈值 2^-20，约数平均上限 2^-32 W_q。真实阶 (Q8) 及等阶按零和非零的 (Q9) 扩展可同时纳入。
Hypotheses / conditions (verbatim): 原 schedule C，递增整块，a≥1000，任一有限面板，固定四类之一和所有 targets。w 在 [0,1]，每轮每个低位 lcm 约数 v 满足 (Q6)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-256–258。
Proof location (section numbers of this report): TOP_SADDLE.md §2
Most fragile step: 实阶价格须保留 Eτ(V) 的分数次幂，零目标单独提取。
Numerical checks done (what, code location, result): code/saddle_power.py 与 code/top_cut.py，33738 组小模型合并与约数检查。
What this does NOT show: 不覆盖任意大的剩余指标，也不能由此断言 T。
Inputs still missing for the target: 一般余集的同一套历史价格。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 建立同尺度的原始核形式下界。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-260
Lane / sub-task / target: A / common finite prefix / D-ARITH
Headline (one sentence): 大 top 允许取任意满足约数平均的部分，其余只需原有的一个二次不等式。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): S_top⇒(N)，含 4·10^9 以内完整有限接合。
Hypotheses / conditions (verbatim): 对每个正整数 N，在 p>4·10^9 且 300001<D≤N 的真实惰性素数上可取 0≤w_p≤1，当 log log q<1000 时取 0，其余轮满足 TOP_SADDLE (Q6)，系数取非零公式同 1 的最大值。以 v_N(h,g)=Σ_{p:(h_p,g_p)=(h,g)}(1−w_p)，要求 Y(v_N)+2Σ_x L_{A_{4,*}}(x)v_N(x)≤0.038818519988250877。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 8f548b4f0 的 R01/S1 §§3–5，P-NTAIL-04、113–116、209–211、259。
Proof location (section numbers of this report): TOP_SADDLE.md §2.1
Most fragile step: 任意实数部分在对角用平方，跨前缀有序项不能少收一次。
Numerical checks done (what, code location, result): code/top_cut.py 核总价 <0.9991，同一 schedule，原有限重放沿 RESERVE、SMOOTH、WEIGHTED。
What this does NOT show: 不证明 S_top 或 T。
Inputs still missing for the target: 余集 (Q10)。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验只靠统一约数上限的实际扭曲历史能否承受更大规模。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-261
Lane / sub-task / target: A / tilted prefix law / D-ARITH
Headline (one sentence): 在约数矩的稀有状态中，所有中间轮同时有足够多的低位约数以改变核。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): TOP_SADDLE (Q11)–(Q13)，原独立指数律中一组路径概率至少 exp(−x+32t−3a)，每个中间组 ℓ 有 Y_<ℓ≥z_ℓ+2a，终点在 [z_q−33,z_q−32]。
Hypotheses / conditions (verbatim): A≥exp(exp(1000))，X=exp A，exp X<q≤exp(X+32) 为素数，种子、中间及末组按 TOP_SADDLE §3。指数采用原 schedule C 上限。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-258，ENDPOINT §3.1。
Proof location (section numbers of this report): TOP_SADDLE.md §3
Most fragile step: 留出的 Bernoulli 段不能干预最小前缀和最后缀约束，各自控制后才对总量作局部命中。
Numerical checks done (what, code location, result): code/top_lower.py 精确 39 组赔率及重复抽样，4495 个缩放后缀点。
What this does NOT show: 这还是独立变量，未构造真实惰性素数。
Inputs still missing for the target: 将同一组路径转移给实际 R01 核的形式面板。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用足够多而总和未超半数的早轮斜率实现接近两倍的提升。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-262
Lane / sub-task / target: A / actual round kernel in an abstract line model / D-ARITH
Headline (one sentence): 同一重数尺度在实际递增扭曲核下也容许形式零线的并集正部总费任意大。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): TOP_SADDLE (Q14)。给任何下限和预算 M，存在有限形式面板，top 都大于下限，每轮每个 r 的重数除以 top 至多 2^36 W_q，而 R01 实际并集的正部总费 >M。结合 P259，按低位约数平均的统一尺度被定到常数因子。
Hypotheses / conditions (verbatim): 奇周期 D 的 h=g=D 形式线，方向为单位且同格互异，top 只用一次幂，递增整块、schedule C、R01 §3 核。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 8f548b4f0 的 R01/S1 §3，P-NTAIL-257–259、261。
Proof location (section numbers of this report): TOP_SADDLE.md §4
Most fragile step: 早轮斜率表只在本轮读取，核下要扣掉原点，不能让末轮重读其它末轮。
Numerical checks done (what, code location, result): code/top_lower.py 核 176 个有限并集、1308 步占位分布、97771 个低位截面，含平方以上幂。
What this does NOT show: 未构造原生阶，形式面板自身有避点，不是对 (N) 或 T 的反例。
Inputs still missing for the target: 真实 p 必须同时给出指定的 D 和方向。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 利用共同相对离散对数限制早轮激活，或引入不同的历史。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-263
Lane / sub-task / target: A / adaptive exclusion of common projections / D-ARITH
Headline (one sentence): 通过提前删除快到阈值的新块，可以把一整族模板的最大匹配周期压到显式常数 1/4 的尺度。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): PROFILE_GUARD (F1)–(F5)。每组 e^{M_J(u)}u^-16 个模板同时有 log R_i<T_J(u)，额外删除每轮至多 δU0^-2，所有异常合计小于 U0^-6。
Hypotheses / conditions (verbatim): J=2 取原 schedule C，J=1 在 4·10^9 以后取 δ=1/log ℓ。自然整块，任意有限面板和任意固定 targets。整数 u≥U0=2^120，每个模板给定前史后在完整块上的嵌套事件 Haar 比例 ≤ℓ^-j。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 8f548b4f0 的 R01/S1 §§3–4，P-NTAIL-25，ENDPOINT §3.1。
Proof location (section numbers of this report): PROFILE_GUARD.md §1
Most fragile step: 用同一最终轨道支配一整段素数的条件价格，决策本身只看前史，异常概率只能在最终测度上记一次。
Numerical checks done (what, code location, result): code/profile_guard.py 的 2515 次转移、917 个末态、72 个连续鞍点比较。
What this does NOT show: 模板个数是跨格合计，不能当成每个 D 各自可用的份数。
Inputs still missing for the target: 提取真实原生标签可以共用的方向模板。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 证明反向全覆盖的同尺度下界，再接原生短关系。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-264
Lane / sub-task / target: A / sharp barrier for direction counts / D-ARITH
Headline (one sentence): 与自适应排除同一个隐函数给出相差多项式因子的全覆盖，任何顺序均无法只靠模板数越过。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): PROFILE_GUARD (F6)–(F9)。至多 ceil(u^16 exp M_1(u)) 个固定模板可令每个状态都有一个 log R≥T_1(u)。无平方因子 CRT 直线的各格均满足 (F7)。
Hypotheses / conditions (verbatim): u≥2^120 为整数，使用 exp(√u)<ℓ≤exp(u) 的第一位，允许全部射影方向。若只需覆盖两轴单位，则只需单位斜率。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-263，EXCESS §3 和 ENDPOINT §3.1 的显式初等素数和。
Proof location (section numbers of this report): PROFILE_GUARD.md §2
Most fragile step: 在长度 2u 的窗口用逐项协方差给下界，先对一个固定点变回原分布，再联合全部状态。
Numerical checks done (what, code location, result): code/profile_guard.py 直接计算 832 个不同窗口的协方差夹逼。
What this does NOT show: 不是来自真实底数的覆盖，且计数是模板总数而非各 D 的可独立上限。
Inputs still missing for the target: 从真实底数产生可共用的模板。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对所有有理方向及可指定的 p 进方向库应用同一限制。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-265
Lane / sub-task / target: A / native simultaneous directions / D-ARITH
Headline (one sentence): 真正的 9、25 零线在每个阶的全部约数上同时承受短关系和各素幂方向排除。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): NATIVE_GUARD (G1)–(G7)。d_p(w)=D/ord_p(9^i25^(−j)) 的已读部必须整除 R(w)。模板给 d_p(c w0)<c exp T_J(u)，局部守卫给所有 ℓ^k|d_p(w0) 的 ℓ^k≤Γ k² H(w0)² 和整盒 log R 总量上界。
Hypotheses / conditions (verbatim): 任一有限真实面板、任一 parity 和固定 targets。模板部分按 F1、F2，含总异常 U0^-6。静态部分原 schedule C，每块再强制删除至多 8/Γ，Γ=2^20。只用作零目标必要条件。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-26、263，ENDPOINT §3.1，EXCESS §3。
Proof location (section numbers of this report): NATIVE_GUARD.md §1
Most fragile step: 不得假设历史方向原始，角计数之前先减共同赋值，非原始 w 另付 c。
Numerical checks done (what, code location, result): code/native_guard.py 检验 111360 个实际命中向量实例，840 个角计数和 65 个删除事件。
What this does NOT show: 未给出任何共同避开非零目标的无条件结论。
Inputs still missing for the target: 剩余长关系以及非零目标的条件费。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按同一前史确定的 R(w) 同时付清整条 top 幂塔。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-266
Lane / sub-task / target: A / native tower at a given direction / D-ARITH
Headline (one sentence): 同一向量在一个轮的全部 top 幂上只需一次按公共可见周期计算的对数费用。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): NATIVE_GUARD (G8)–(G11)。固定前史及 w，满足 9^(iL)=25^(jL) 的本轮全部零目标比例之和 ≤H(w)(50+12 log R(w))/log q。通过局部限制的历史对整盒 H(w)≤W 总费 ≤W³(253Γ+384 log W)/log q。
Hypotheses / conditions (verbatim): 真实惰性素数任意有限部分，全部固定零 targets，任一 parity，递增整块，R(w) 只取严格早于当前的部分。盒子版用 Γ=2^20 的 (G4)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-26、265，SQUARE (S3)、TOWER 引理 2 的矩形整除。
Proof location (section numbers of this report): NATIVE_GUARD.md §2
Most fragile step: 全部低余周期整除同一个 R，前段标量对数和与后段矩形 RMS 不能重复遍历该 R 的约数。
Numerical checks done (what, code location, result): code/native_guard.py 核 24720 个等价、150 个高幂块参数。
What this does NOT show: 不处理一般方向或非零目标。
Inputs still missing for the target: 其它标签合并时的有效价格。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把退化方向和短关系并入统一的旧集残余不等式。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-267
Lane / sub-task / target: A / target-free merged criterion / D-ARITH
Headline (one sentence): 短关系、方向模板、真实非零端点和实数阶可在旧集原参数上合并为一个算术不等式。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): NATIVE_GUARD (G13)⇒(N)，容纳 S_top 的无目标版本及 (W5) 真实计数版。
Hypotheses / conditions (verbatim): S_guard。对每个正整数 N，按 NATIVE_GUARD §3.1 取有限 E_N、保留符号、F1 容量内的方向模板、实份额和各轮实阶 d≥1。用 h0=2^-20，要求 [Σ_{E_N,E_N}V+2Σ_{E_N,A4*}V]/0.219+Σ_q h0^(1−d)C_q/(1−δ_q)≤0.038818519988250877/0.219+10^-6，V、C 用 §3.1 的 (G12)、(P6)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 8f548b4f0 R01/S1 §§3–5，P-NTAIL-04、180、209–211、256–260、263、265–266。
Proof location (section numbers of this report): NATIVE_GUARD.md §3
Most fragile step: 模板例外在末态扣一次。按短关系逐轮计费的标签在实际并集中仍要列入。
Numerical checks done (what, code location, result): code/guard_price.py 有序阶对 156、符号对 2496、面板 848，两种聚合一致。
What this does NOT show: 不证明 G13，无权把替代核结果当原 T。
Inputs still missing for the target: 一般余集的合并价。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 考察模板能否从单个投影推广到任意给定坏 fibre 的全部条件概率。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-268
Lane / sub-task / target: A / conditional loads at a cutoff / D-ARITH
Headline (one sentence): 只排除本轮转给所有后续素数的总条件量过大的状态，就能用起始各素数负载的 m 次幂和支付全部原事件。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): FLOW (J1)–(J5)。对每个高素数 j 令 Z_j=Σ_{i:j∈T_i} K^|T_i| f_i，V=Σ Z_j^m。每轮强制删至多 η，最终坏概率 ≤4 E V0/(3(m C)^m)。
Hypotheses / conditions (verbatim): 每组固定 S≥3，每件事件有 1 至 R 个高素数块，m≥2 整数，C≥(4R)^(1/(m−1))，0<η≤1/6，K=mC/η。合并的强制项比例低于每轮 δ，完整逐步核密度 ≤2。固定事件，所有 parity、targets。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 8f548b4f0 R01/S1 §§3–4，P-NTAIL-263 §1.3 的强制核。
Proof location (section numbers of this report): FLOW.md §1
Most fragile step: 用同一个 W_q 限制所有 Y_j。瞬时条件期望是 Haar 下的 f_i 与实际核的密度上界合用，不能把后续项视作独立。
Numerical checks done (what, code location, result): code/flow.py 检查 144 套真实面板参数、123624 个最坏核及 38115 个增长不等式，无违反。
What this does NOT show: V0 尚须有效控制。单独的一步下降不代表原 T 成立。
Inputs still missing for the target: 需要跨低支撑的初始矩。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 根据高素数贡献的累计函数自选截点，检验一般逐阶主系数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-269
Lane / sub-task / target: A / 完整周期的重数 / D-TAIL
Headline (one sentence): 按各周期选择截点后，完整周期重数允许量的根号内主系数达 1。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): j=floor((log log D)^2)≥10^6，b=√j，V=√(b exp b)。每 D 的 σ 之和≤exp((1−50 log b/b)V) 时，这批事件每轮额外删除≤2^-25，可令最后坏概率<2^-100。
Hypotheses / conditions (verbatim): 每个事件模某奇数 D，两轴给定任意 d|D/top(D)^v_top(D)(D) 的余数后 Haar 条件概率≤σ d/D。schedule C，含本批的各轮强制总费<δ。任意固定 targets 及任意有限面板。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-180, 256, 268，ENDPOINT §3.1，PROFILE_GUARD §1.3，基线 8f548b4f R01 §§2–5
Proof location (section numbers of this report): FLOW.md §2 (J6)–(J12)
Most fragile step: 有很高素因子时，在截点处需对所有待揭示素数的一次幂和求上界。低位元组只收一次历史膨胀，某个已知高素数整除余部能省 Y/ℓ。
Numerical checks done (what, code location, result): code/period_flow.py，1160 个局部界、60000 个分布、真实标签四类 288 个矩比较通过。
What this does NOT show: 尚无 (J7) 对真实余集的证明，也没有降低 T 原公式。
Inputs still missing for the target: 分布较集中的真实周期须另控。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 构造各 D 上重数与此同主项的完整覆盖。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-270
Lane / sub-task / target: A / 完整周期保证的反面 / D-TAIL
Headline (one sentence): 只用 (J6) 和按 D 的重数时，主系数 1 已许全覆盖。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): 任给起点，存在全体 D 越过起点、每 D 至多 (J13) 条 σ=1 的有限全覆盖。可用差值同余类，或另用过原点的投影线乘积。
Hypotheses / conditions (verbatim): 形式事件只要求 (J6)，模数奇且无平方因子，不要求来自素数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-269 的模型，ENDPOINT §3.1 的初等素数和
Proof location (section numbers of this report): FLOW.md §3
Most fragile step: 每个旧周期独立分配到新区间，(d,q)→dq 注入，否则重数界会合并失效。
Numerical checks done (what, code location, result): code/flow_cover.py。三步枚举全部方向或差值，四步核容量和无重复，另验 2000 个取整及 8 个大尺度。
What this does NOT show: 不能推真实素数覆盖，不能否定 T。
Inputs still missing for the target: 需用真实算术或更细目标约束控制超过此界的周期。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 与 P267 合并并试用真实指数条件。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-271
Lane / sub-task / target: A / 合并所有截点 / D-CRIT
Headline (one sentence): 不同截点启动的同组标签可共用同一份强制容量，并与真实旧集和余集同核结算。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): S_flow ⇒ (N)，最终并集概率<0.9991。混合组可用任意实阶 m≥2，以 (J14) 结算。
Hypotheses / conditions (verbatim): 沿用 [NATIVE_GUARD §3.1](NATIVE_GUARD.md) 中 $E_N,\ A_{4,*}$、额外模板、符号和所有允许的预先排除。**假设对每个正整数 $N$**，可作该节允许的选择，并将 $E_N$ 中每个未排除的**符号**各自分配到以下三个位置之一，使本节 (J15)、(J16) 成立。

1. 一批直接使用 §2。只计算分配至此的符号，每个 $D$ 满足该节起点及 (J7)，其中每颗的 $\sigma_p$ 是这些符号的 $\sigma_{p,\xi}$ 的最大值，取 [SHARED_POWER (P1)](SHARED_POWER.md)。
2. 有限个 §4.1 的组 $G$。每个组满足 (J1)，含实数 $m_G\ge2$ 的放宽。对每个分配的符号选 $S\ge3$，$\ell\mid D_p,\ \ell\ge S$ 的个数 $k_p$ 在 $[1,R_G]$。$d_p$ 为 $D_p$ 中素因子小于 $S$ 的整幂乘积，$L'_p=D_p/d_p$。每个素数轮 $q$ 均满足
$$
   \sum_{G:\text{有一成员在该轮使用高素数 }q}\eta_G\le2^{-16}.      \tag{J15}
$$
3. 余下符号在 [NATIVE_GUARD §3](NATIVE_GUARD.md) 的 (G12)、(G13) 中处理，可选任意原文允许的二阶份额及实数矩阶。对符号的最大值只在此处的余下符号中取。所有空最大值及空组的费用记 0。

对 $G,S,j$，在此处令 $m=m_G,\ K=K_G$，只用该截点开始且 $j\ge S,\ j\mid D_p$ 的成员，置
$$
 b_{Sj}(d)=\sum_{p:d_p=d}\frac{K^{k_p}}{L'_p}
         \max_\xi e_{p,\xi}^{1/m}\sigma_{p,\xi}^{1-1/m}.
$$
最大值只用分到 $(G,S)$ 的符号，$d_p,k_p$ 也按该截点取。记 $A_{Sj}$ 为 [SHARED_POWER (P6)](SHARED_POWER.md) 的右侧，参数换为实阶 $m$、$b=b_{Sj}$、$t(r)=I(r)/r$ 和 schedule C。定义
$$
  J_G=\frac4{3(m_G C_G)^{m_G}}
         \left[\sum_S\left(\sum_j A_{Sj}\right)^{1/m_G}\right]^{m_G}.
$$
所需的唯一总额上限为
$$
 \boxed{\qquad
     \text{按位置 3 计算的 (G13) 左侧}+\sum_G J_G
           \le \frac{0.038818519988250877}{0.219}+10^{-6} .
        \qquad}                                                    \tag{J16}
$$
这结束假设。它只量化原生算术和有限表，不含真实 targets 或 CRT 选择的存在性。若不用前两个位置，就恢复 $S_{\rm guard}$。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-04, 209–215, 256–257, 263, 265–269，基线 8f548b4f R01 §§2–5,10
Proof location (section numbers of this report): FLOW.md §4
Most fragile step: 在旧分量中保留已经消失的 q 的期望，所有插入用同一历史核的 L^m 范数。位置 1、2 按整条符号分流。
Numerical checks done (what, code location, result): code/flow_merge.py，2316 个含多截点的真实矩比较，阈值与余量精确通过。
What this does NOT show: 不代表 S_flow 已证或 T 原价≤0.044。
Inputs still missing for the target: 真实指数在一般平滑周期处的集中。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 探查按完整周期集中时跨底数的算术排斥，及能否削减连续揭示的附加损失。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-272
Lane / sub-task / target: A / 原生 gcd 插值的高度步骤 / D-ARITH
Headline (one sentence): 即使余类方程全部列入，可非零求值的最小相关支撑也会迫使对数高度与边长平方同阶。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): 奇 l≥10^6，取模数 29l,31l,37l,95l−2，边长 B=10^7 l。在列方块内存在 (C1) 的 circuit，使每个非零整解的系数最大值和所有 |P(9^L,25^L)| 都≥2^floor(l/8)^2。
Hypotheses / conditions (verbatim): L 为任意正整数。重数 1 的两轴同模矩形 Hasse 方程，全部余类，限制到指定的最小支撑。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-02, 48 的插值定义，反例自含。
Proof location (section numbers of this report): PERIOD_CIRCUIT.md §§1–5
Most fragile step: 补列在未配对行相消，不能碰到任何已选行。符号相容分解要保留主列且归一范数仍小。
Numerical checks done (what, code location, result): code/period_matrix.py, code/period_circuit.py。7 奇圈，299 次位移检验，6 个大小，含 68681 个非空余类的完全核验。
What this does NOT show: 不排除选取较好支撑，不涉及假想的原生素数下界，也未否定 T。
Inputs still missing for the target: 仍需低高度非零求值或其它跨阶节省。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 考察沿多幂点统一积累 p 进整除，避免必须对任意 circuit 控高。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-273
Lane / sub-task / target: A / 多幂点共同整除 / D-ARITH
Headline (one sentence): 不同幂点上的平移扭点插值在同一素数也收取精确的赋值和。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): POWER_CHORD (C4)。要求 P 在每个 Q^k H_k 上零重数≥m_k，所有 P 在 Q^t 处的非零求值除尽 3,5 后的 gcd 等于各基二项式评价 gcd 的 m_k 次幂的乘积。矩形时因子即 G(L r_k |t−k|)。
Hypotheses / conditions (verbatim): L≥1，Q=(9^L,25^L)，t 及有限个不同 k 为整数，t 不在其中，每个 H_k 是满秩格的扭点群，m_k 正整数，P 为任意整数 Laurent 多项式。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-02, 159, 170 的定义，本证明自含。
Proof location (section numbers of this report): POWER_CHORD.md §1
Most fragile step: 模 p 时不同 F_k 可能重合，须取与精度无关的特征零 Bézout 常数再加精度。允许 p 整除群阶。
Numerical checks done (what, code location, result): code/power_chord.py。76 个系统，1372 个整核基向量，5844 个幂代入，样例 gcd 81536。
What this does NOT show: 不包含预先给定次数和高度内的非零性。
Inputs still missing for the target: 需在有限代价下放大多个中心的共同整除。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 提升到正阶 Taylor 格，并用不同平移寻找可攫取的增益。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-274
Lane / sub-task / target: A / 多幂点的 Taylor 格 / D-ARITH
Headline (one sentence): 主值为零时，首个齐次式沿统一切向仍同时含有多个中心的完整整除因子。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 在 P273 的设定另要求 ν_{Q^t}P≥n。取相对坐标中的齐次项，局部格满足 (C9)，第 j 个横向系数至少有 Σ_k(m_k−j)_+v_p(g_k(t)) 的赋值。所有命中格的指数都与 p 互素时为等号。
Hypotheses / conditions (verbatim): P273 全部条件，n≥0，p∤15，轴序及 α 依 POWER_CHORD §§1.2,2。整个格不限制次数与支撑。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-170, 273
Proof location (section numbers of this report): POWER_CHORD.md §2
Most fragile step: 同时插值所有重合点的切线坐标必须整，不能任意除以很小的差值。
Numerical checks done (what, code location, result): code/chord_jet.py。48 套，10237 个局部坐标，117 组非退化处行列式恰好达到预测值，6 次轴交换。
What this does NOT show: 没有强求特征整除格指数时同样等号，也没有证明低高度非退化。
Inputs still missing for the target: 多中心贡献能否给出新的跨阶节省。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 试用不同的有理中心和交叠扭点推广。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-275
Lane / sub-task / target: A / D-ARITH / D-TAIL
Headline (one sentence): 对继续读的条件概率向量共用分位删除，扣掉终轮二阶费用。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (R1) 的累计终轮平方和有多截点二范数上界，每个初始标签用 λ^(k−1)√((k−1)!)，(R2) 与旧集及 A4* 兼容。
Hypotheses / conditions (verbatim): 有限独立素数块，事件固定，启动时有未读块，核的逐轮密度 ≤I，λ≥max(I,√(I/(4η)))，阈值满足 §1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P268、P271 中的 (J14) 证明，P04、P215，PROFILE_GUARD §1.3。
Proof location (section numbers of this report): RMS_FLOW.md §§1–1.3。
Most fragile step: 对全部后续分量用同一分位点，读完项的概率由另留的 c 支付。
Numerical checks done (what, code location, result): code/rms_flow.py，11520 个真实前史转移，含 300 次正值格子部分删除。
What this does NOT show: 没有证明原始 T，未支付所有标签启动时的二阶矩。
Inputs still missing for the target: 真实周期的启动与剩余费用。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在共同约数处用全陪集二阶估计。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-276
Lane / sub-task / target: A / D-ARITH / D-TAIL
Headline (one sentence): 在任意已读共同余数上，以两个阶的乘积得到真实条件二阶矩。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 若 z≠0 则 Z=min(p,max(H,(hg)^(2/3)))，零目标 Z=D。全域概率≤5/Z，v≤hg/Z 时有 ∫η²≤95d/Z²，超出后保留 (R3) 中的单点项。
Hypotheses / conditions (verbatim): 奇惰性素数 p>3，任意固定目标和 parity，任意 d>0。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P225–226，P275。
Proof location (section numbers of this report): RMS_FLOW.md §2。
Most fragile step: 子陪集对须互异，给共有低位后仅对 Haar 用独立性。
Numerical checks done (what, code location, result): code/low_rms.py，132608 个模数和目标组合。
What this does NOT show: 不能删去大 v 时的单点费用。
Inputs still missing for the target: 取有效截点，估全部启动矩。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按 M 分解低位与高位并在截点求和。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-277
Lane / sub-task / target: A / D-ARITH / D-TAIL
Headline (one sentence): 真实阶达到以 p 衡量的显式强度时可统一付清无限多段，含所有充分大的 hg≥p^(3/2) 的非零目标。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 在 (R2) 同核，(R5)–(R6) 的全部标签费用 <0.000015，可从 P271 的剩余条件中取出。
Hypotheses / conditions (verbatim): log p≥2400，各标签使用给定 parity 与固定目标的 Z，p≤Z exp W，实际核留足 (R2) 容量。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P215、P268、P271、P275–276，EXCESS §3。
Proof location (section numbers of this report): RMS_FLOW.md §§3–3.3。
Most fragile step: 同段两端必须都满足 d≤√Z，跨段只按 (R1) 三角合并，不能把实际核当均匀。
Numerical checks done (what, code location, result): code/rms_window.py，14911 个奇素数，171 段的两种阈值最小间隔 >0.6806、0.4935。
What this does NOT show: 未覆盖 log p<2400 的一般素数和大尺度上违反 (R6) 的阶，未证明 T。
Inputs still missing for the target: 余集的统一算术界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把启动位置改为随低部大小而变，并寻找越过 p/Z 差距的办法。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-278
Lane / sub-task / target: A / D-TAIL / D-ARITH
Headline (one sentence): 同一坐标的耗尽只需星形见证，允许两轴交替作长轴并忽略短轴入度。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (S1) 下，重抽失败概率至多 (S2) 对 x,G 的和，可用 (S3) 放宽，合计其它事件后小于 1 即有共同避点。
Hypotheses / conditions (verbatim): 有限面板，固定目标，给短轴完整余数后长轴至多一解。每组长轴和截点固定，主动部分非空，表的逐块条件密度有界。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): fibrekit 定义，P275 起始分组的思路，证明独立。
Proof location (section numbers of this report): STAR.md §§1–1.2。
Most fragile step: 组间允许推进读表指针，所选同组同主动坐标每次读不同格。先恢复全表 Haar 再条件于全部短轴。
Numerical checks done (what, code location, result): code/star.py，两套分组四类目标，2430000 张表，所有选择顺序，112 个有序列价。
What this does NOT show: 没有凭空控制长轴各周期的实际标签数。
Inputs still missing for the target: 给出长轴重数足够范围及真实算术。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按尺度和截点配表，去掉 D/H。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-279
Lane / sub-task / target: A / D-ARITH / D-TAIL
Headline (one sentence): 任意指定一轴的阶重数上限即可，不再付 D/H，另一轴和 p 均无上界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 对每个 (轴,T) 的指派数≤(S4) 且 log log T≥1000 时，所有指派标签按 (S5) 表重抽的总失败费小于 2^−100。(S10) 等价于可作这种指派。
Hypotheses / conditions (verbatim): 真实惰性素数 p>3，各处固定目标。表生成核逐素数条件密度≤2。激活的标签满足所述指派条件。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P225、P268–269 的 J8、J9、J12，P277–278。
Proof location (section numbers of this report): STAR.md §§2–2.4。
Most fragile step: 短轴大量不同素因子的表宽必须先由 T、F、M 及 C1 分别吸收。零线用 lcm。
Numerical checks done (what, code location, result): code/oriented.py 70734 个有序列，1022 个指派例，数值端点。
What this does NOT show: 没有证明全体真实标签的 (S10)，没有跨过未达起点的中段。
Inputs still missing for the target: 对难点余集证明指派或另行支付。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 让星形见证只需两次同一坐标命中，降低有限段起点。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-280
Lane / sub-task / target: A / D-ARITH / D-TAIL
Headline (one sentence): 混合周期非零目标的纯阶指派起点可降到 log T≥10^5。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 每轴每 T 最多 exp(.01V) 项时，p³≥(hg)² 的非零目标用 (R2) 每轴总费 <10^−6，跨批次按根号合并。
Hypotheses / conditions (verbatim): 任意一轴为 T，n=10^5·1.1^i≤log T<1.1n，V=√(n log n)，实际核满足 (R2)，其余见 RMS_FLOW §4。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P225、P275–277。
Proof location (section numbers of this report): RMS_FLOW.md §§4–4.4。
Most fragile step: 固定 j,d 时分别按阶的两个整除和使用 Cauchy，先限制另一阶的大小。
Numerical checks done (what, code location, result): code/rms_long.py 整数区间证书和 22048 个低位式，三项和 <4.53·10^−7 另加 <10^−8。
What this does NOT show: 尚未给出一般指派，未覆盖所有中小周期。
Inputs still missing for the target: 真实素数同时阶分布。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把零目标放宽为 D 的约数指派，整理新归约。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-281
Lane / sub-task / target: A / D-ARITH / D-TAIL
Headline (one sentence): 零目标只需在 D 的约数中选一个有容量的周期，可从 log T≥1300 开始。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): RMS_FLOW §5 的各 T 上计数≤exp W 时，(R2) 下总费 <2.7·10^−7。
Hypotheses / conditions (verbatim): 真实零目标，固定 parity，T|D，窗口如 §5，合并核用 (R2)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P26、P275、P277。
Proof location (section numbers of this report): RMS_FLOW.md §5。
Most fragile step: 仅用平方后的必要条件，给定模 d 余数后仍在剩余完整群上计数。
Numerical checks done (what, code location, result): code/rms_zero.py，177 起始区间，940 个 d|T|D 投影。
What this does NOT show: 未证明实际标签可按全区间作此指派。
Inputs still missing for the target: 零方向集中和算术。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 与非零和完整旧集余量合成统一余集条件。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-282
Lane / sub-task / target: A / D-ARITH / D-TAIL
Headline (one sentence): 保留大共同约数的单点项后，纯阶指派的非零下端降至 log T≥11000。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 按 n=11000·1.1^i 重新分段，P280 的计数条件可令两轴本批总费用 <10^−8，仅使用实际 top 结算。
Hypotheses / conditions (verbatim): 如 RMS_FLOW §6，非零固定目标，p³≥(Tf)²，每轴 T 在本段最多 exp(.01V) 项，使用 (R2) 普通阈值 c。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P225、P277、P280。
Proof location (section numbers of this report): RMS_FLOW.md §§6–6.3。
Most fragile step: 当 q 不在指派轴，单点项须用另一轴 z I(v)/f≤1/q。合并 d 后固定 p 只有一个 q。
Numerical checks done (what, code location, result): code/rms_top.py，七个 Euler 常数，7 档端点及 90352 组低位式的前提。
What this does NOT show: 未给一般实际标签的阶指派。
Inputs still missing for the target: 小 top 的算术控制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在大素因子处把重数适应到真实形状。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-283
Lane / sub-task / target: A / D-ARITH / D-TAIL
Headline (one sentence): 按指派阶全部素因子和幂次确定许可重数，允许大素数阶与极光滑阶达到 T 的 1−o(1) 次方。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (S11) 的容量取代 P279 的统一容量，表宽 (S12)，总失败费仍 <2^−100。
Hypotheses / conditions (verbatim): 指派同 P279，j≥b₀²，b₀≥1000，表宽及截点如 STAR §3。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P278、P279。
Proof location (section numbers of this report): STAR.md §§3–3.2。
Most fragile step: 大幂回收须保留 2 log α 项。格点舍入向下，支撑更多且主动必非空。
Numerical checks done (what, code location, result): code/shape_order.py，12480 个局部式和 30000 个离散分布。
What this does NOT show: 未证明真实指派。亦未恢复 T/log T 的普遍上限。
Inputs still missing for the target: 真实原生计数和稀有方向。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对非零稀疏命中区测试真实短轴图形。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-284
Lane / sub-task / target: A / D-ARITH / D-TAIL
Headline (one sentence): 两轴分别取真实交，可将纯阶指派有效下端降至 log T≥7000。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 用 n=7000·1.1^i 重设窗口，RMS_FLOW §6 指派条件下两轴总费 <3.13·10^−9。
Hypotheses / conditions (verbatim): P282 的阶计数与非零限制，按 §7 取新窗口。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P225、P282。
Proof location (section numbers of this report): RMS_FLOW.md §7。
Most fragile step: 按轴取交只能在 Haar 下使用，整块 inflation 按 [x,z] 只扣一次。
Numerical checks done (what, code location, result): code/rms_pair.py，124808 个子陪集对分割，8 档端点过检。
What this does NOT show: 未证明真实原生重数分布。
Inputs still missing for the target: 远端和有限中段的算术总量。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 暂停微调，集中检验压缩原生计数的新算术。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-285
Lane / sub-task / target: A / D-ARITH / D-TAIL
Headline (one sentence): 21 层异阶长支的两个非零剩余标签均得 gcd 为 1。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): (D4) 在 k=21 的 −6 和 6 分别返回 1，连 P132 已得四支。
Hypotheses / conditions (verbatim): 精确 GMP 运算及 §9 分解，重放按标签分别执行。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): TOWER_DATA §§9–9.2，P132、P239。
Proof location (section numbers of this report): TOWER_DATA.md §9.3。
Most fragile step: 完整 gcd 与模指纹的角色不同，仅前者直接取值。
Numerical checks done (what, code location, result): code/offdiag.cpp 与 offdiag_check.py，两个 5397375108 bit 分支，74 行含小层检查通过。
What this does NOT show: 不含 0 支。
Inputs still missing for the target: 最后一个长支及一般原生算术。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 核 0 支。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-286
Lane / sub-task / target: A / D-ARITH / D-TAIL
Headline (one sentence): 两阶素因子总数不超过 2.07 log log H 时，同一截点可让每侧高素数均超过对轴低部的 1.00025 次方。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (F1) 以完整的共同素数层为单位，至少一轴有高素数。
Hypotheses / conditions (verbatim): b=floor(log log H)≥2^20，Ω₀(h)+Ω₀(g)≤2.07 b。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 无外部输入。
Proof location (section numbers of this report): PAIRED_CUT.md §1。
Most fragile step: 跳过多个未违反项时用的是旧的对轴总重；重复重量整层归入。
Numerical checks done (what, code location, result): code/paired_cut.py，59049 组合和至两万的真实素数，检验全过程范数。
What this does NOT show: 单独不证明命中概率界。
Inputs still missing for the target: 异常阶 Euler 费用及截点二阶费用。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对真实原生小命中集作全部求和。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-287
Lane / sub-task / target: A / alternative criterion / D-TAIL
Headline (one sentence): 逐轴点数的两条线性界足以给余量，允许每颗大素数贡献增长的任意点集
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 逐 b=floor(log log H)≥2^23，对每个 t，h=t 和 g=t 两族分别 E_p 总和≤6t exp(−.9995b) 时总费<2^−100。特别地 E_p≤exp(−.9995b)log p 自动，任意重数。
Hypotheses / conditions (verbatim): 任一有限面板和固定子集，四类各自。schedule C 至 4·10^9，1/3 至 exp(exp128)，其后 δ=2^−21 并留 η=c=2^−23。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-275,277 §3.1,286
Proof location (section numbers of this report): PAIRED_CUT.md §2
Most fragile step: 按第一轴整除消掉 x 后才可用对轴低部节省，两个截点须相同。
Numerical checks done (what, code location, result): code/sparse_mass.py 端点、真实阶和 1200 个 CRT 乘积，908 正、83 严格。
What this does NOT show: 不覆盖任意零整线或一般密集非零集合，不把 T 的权替换。
Inputs still missing for the target: 大点集与全部中间尺度。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 寻求大点集的两轴算术。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-288
Lane / sub-task / target: A / simultaneous integrality / D-ARITH
Headline (one sentence): 同一短列经逐素数组合后共同模根给外向高度
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (U1) 固定 r 个 Y 短幂跨度 l，k 子集按全部长轴和着色，颜色数 M<binom(floor(r/2),k)，则 ∑ log p≤8k²(l+1)。全列仿射且长短阶相同，E·∑log p≤100f(log H)^3（log H≥6）。
Hypotheses / conditions (verbatim): 多素数目标均非零且不随列变化，(U1) 的 C_p,D'_p 均非零。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 整数子式直接证明
Proof location (section numbers of this report): MULTIPOINT.md §1
Most fragile step: 先用大比值分开小侧与大侧，消去共同项后再比余积。
Numerical checks done (what, code location, result): code/points.py 真实及双素数 984 套，793 套有满秩子式，含六组双素数。
What this does NOT show: 不同目标上的不同点无需有公共列。
Inputs still missing for the target: 低秩着色的天然来源。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 同列不全时双计数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-289
Lane / sub-task / target: A / mixed powers / D-TAIL
Headline (one sentence): 混合短幂网格使完整非零命中数出现 (log p)^−2
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): k=ceil(4log(2H))，真实非零命中数 E≤640000 k^6 D/(log p)^2，D=[h,g]。(U5) 全部可用 P287。
Hypotheses / conditions (verbatim): 任一 p>3 惰性、四类及固定非零目标。(U5) 接口用 P287 相同面板、schedule、起点、阈值。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-287,288
Proof location (section numbers of this report): MULTIPOINT.md §§2–3
Most fragile step: 共同因子的最小权两端均保留。常数抵消需两坐标总和着色。
Numerical checks done (what, code location, result): code/points.py 422 个短群平移和，42 套合成颜色含 12 套两轴，全部强制例得到非零子式。
What this does NOT show: 不把结果套入零目标或条件投影。不声称大 p 的每一部分均由此改进。
Inputs still missing for the target: 中等 log p 和原生零线。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 组合差值的全体总量。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-290
Lane / sub-task / target: A / Möbius images / D-TAIL
Headline (one sentence): 非单项式 Möbius 变换对同阶子群的交点显式至多 16f^(2/3)
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): F_p 上 f 阶乘法子群 B，|T(B)∩B|≤16f^(2/3)。
Hypotheses / conditions (verbatim): f≥64，p>2f^(4/3)，T 可逆且非 uX、u/X。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足辅助多项式
Proof location (section numbers of this report): MOBIUS.md §1
Most fragile step: 最小 j 层换元后每段独立，且总项数不超过 f。
Numerical checks done (what, code location, result): code/mobius.py 维数检查至 l=1999，人工与真实的不同端点交数合计逾六百万例。
What this does NOT show: 不用于相同无序端点。
Inputs still missing for the target: 转到多点约束。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 二次有理函数的交点。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-291
Lane / sub-task / target: A / ordered triples / D-ARITH
Headline (one sentence): 交比三点法将 H=f² 的完整非零交点主项降到 f^(26/27) 的对数倍
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): J=1+2log f，E≤2+2 f^(2/3)(1+H²/p)^(1/3)+15 H^(2/9) f^(14/27) J^(1/9)。
Hypotheses / conditions (verbatim): p≥f²，H≥f≥64，t,a 非零，E 为 w∈B 且 t−w∈aA 的个数，其中 |A|=H,|B|=f。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-225,290
Proof location (section numbers of this report): MOBIUS.md §2
Most fragile step: 同端点只能计真实 V，第二次长轴类 Cauchy 前要用短轴类反解。
Numerical checks done (what, code location, result): code/mobius.py 118 组真实试验、870 组子群参数，所有恒等式通过。
What this does NOT show: 不提供全部 p 上的幂节省，不用于零目标。
Inputs still missing for the target: p≈Hf 时第二项。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 试六点约束。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-292
Lane / sub-task / target: A / asymmetric periods / D-TAIL
Headline (one sentence): 任意历史下无条件付清一段跨越 H=f² 的完整非零尾部
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): Λ=log log f≥256。H≥f^(2+6/Λ) 任意目标，或 H≥f^(41/21+8/Λ) 且 pH≥f^(5+18/Λ) 的非零目标，合计费用<2^−100。
Hypotheses / conditions (verbatim): 有限面板，任一固定 parity 与 targets，按完整素数块、条件密度≤2 的任意历史。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-291
Proof location (section numbers of this report): MOBIUS.md §3
Most fragile step: 先边际回退再用完整环面，不能在偏置历史直接用交点界。
Numerical checks done (what, code location, result): code/mobius.py 端点、转接幂与群测试通过。
What this does NOT show: 小 f 和其余 p 未被覆盖，不改变原 (9)。
Inputs still missing for the target: 一般余集。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 降低 pH 的幂。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-293
Lane / sub-task / target: A / six points / D-ARITH
Headline (one sentence): 六点交比所需点面关联可不用外部定理
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): F_p^3 上总计 n 个互异点与互异平面，至多 k 点共线，则 I≤n(1024√n+k)。
Hypotheses / conditions (verbatim): p>√n。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 初等射影、结果式与形式级数，正文自证
Proof location (section numbers of this report): INCIDENCE.md §1
Most fragile step: G|W 后的泛点直线需由两条蓝线降回底域，使用乘法映射行列式。
Numerical checks done (what, code location, result): code/affine_grid.py 核抽样端点、实际 176 组点面恒等式。
What this does NOT show: 不宣称新 incidence 指数或小常数。
Inputs still missing for the target: 交比重数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 处理方格。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-294
Lane / sub-task / target: A / six points / D-ARITH
Headline (one sentence): 方格共线三元组给交比重数平方和的显式节省
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): V 大小 m，V×V 上两坐标各自互异的有序共线三元组≤35000 m^(9/2)。
Hypotheses / conditions (verbatim): V⊂F_p，p>2m²。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-293
Proof location (section numbers of this report): INCIDENCE.md §§2–3
Most fragile step: 共线参数与共点束对应，所有线需同一富度阈值。
Numerical checks done (what, code location, result): code/affine_grid.py 共 73 个格、321630 个三元组，两种计数相等。
What this does NOT show: 尚须处理两个有理函数的交数及重合。
Inputs still missing for the target: 真正六点界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 接六点交比。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-295
Lane / sub-task / target: A / six points / D-ARITH
Headline (one sentence): 二次交比函数不同像的原像对数有显式 Stepanov 界
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (S1) 中每个 i 至多 16 个 j 可作 (S2) 的变元代换，其余每对相同值的 B² 点数≤64 f^(2/3)。
Hypotheses / conditions (verbatim): B 阶 f≥64，p>2 f²，t 非零。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自证交点与曲线消元，P-NTAIL-290
Proof location (section numbers of this report): SIX.md §1
Most fragile step: R 相同且不可约时需在环面上代换，首层非零要计 v0 分支的次数损失。
Numerical checks done (what, code location, result): code/six.py 10 至 10000 的维数比较、所有 (S2) 例外重数，小群最高 8。
What this does NOT show: 不是任意二次函数皆有相同例外数。
Inputs still missing for the target: 多点同值矩。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 代入同类计数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-296
Lane / sub-task / target: A / six points / D-ARITH
Headline (one sentence): 六点乘积约束在 H=f² 时把非零幂节省的 p 门槛降到 8/3
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): E≤7f^(8/9) H^(1/12) max(f^(−1/16),(H/p)^(1/12))。
Hypotheses / conditions (verbatim): H≥f≥64，H≤f^(5/2)，p>2 f²，MOBIUS §2 的非零系数和目标。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-225,294,295
Proof location (section numbers of this report): SIX.md §2
Most fragile step: 重数平方按交比值计，退化和二重原像独立处理。
Numerical checks done (what, code location, result): code/six.py 40 组真实与 36 组人工，72192 个非退化命中，双重换元核对。
What this does NOT show: 较小 p 时主项不足。
Inputs still missing for the target: 更少偏差的多点控制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 同一乘积加一对点。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-297
Lane / sub-task / target: A / six points / D-TAIL
Headline (one sentence): 替代判据再接入 p H^10≥f^(68/3+72/Λ) 的一段
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): P292 两项连同 (S7) 的真实面板总费<2^−100。
Hypotheses / conditions (verbatim): 任意完整素数块、各轮密度≤2，Λ=log log f≥256，新增组 z_p 非零、H≥f^(263/132+7/Λ)、p H^10≥f^(68/3+72/Λ)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-292,296
Proof location (section numbers of this report): SIX.md §3
Most fragile step: 只合并同一个 f 的素数数目预算一次。
Numerical checks done (what, code location, result): code/six.py 端点分数、辅助式整数比较及两类群样本通过。
What this does NOT show: 非零假设不可对整线使用。
Inputs still missing for the target: p 偏小和两阶接近。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 试八点及十点双重计数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-298
Lane / sub-task / target: A / multiple shifts / D-ARITH
Headline (one sentence): 多移位 Wronskian 给任意阶子群三个陪集的显式上界
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): k 个相异平移交数 L 满足 SHIFT_MOMENTS §1 三条整数约束下的通式，k=3 时 ≤max(16H^(.6),96H³/p²)。
Hypotheses / conditions (verbatim): A⊂F_p^* 阶 H，移位互异，陪集系数非零。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 正文 Wronskian 与多项式计重
Proof location (section numbers of this report): SHIFT_MOMENTS.md §1
Most fragile step: 最小层维数与零阶同时比较，不能把最高项非零推到次数≥p。
Numerical checks done (what, code location, result): code/dual_shifts.py 非平凡参数 91744 组，全部实际三交类通过。
What this does NOT show: 不假设绝对均匀的交数。
Inputs still missing for the target: 高交数总重。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 与矩对偶合用。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-299
Lane / sub-task / target: A / shift duality / D-ARITH
Headline (one sentence): 规范化移位的有序阶乘矩可转置
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 2≤j<p，N_j(r)=N_{r−1}(j+1) 对 3≤r≤p；N_j(2)=(H−1)_j，方差如 W2。
Hypotheses / conditions (verbatim): A 为 F_p^* 中 H 阶子群，∑ 按全部规范化有序相异移位与陪集，含空类。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 反演双射，直接证明
Proof location (section numbers of this report): SHIFT_MOMENTS.md §2
Most fragile step: 第一点移到无穷远，必须把原无穷远变成新点列的 0 再归一化。
Numerical checks done (what, code location, result): code/dual_shifts.py 40 个组合，两侧各531360个有序配置，731400次往返核验。
What this does NOT show: 没有按有利的移位作总体均值替代。
Inputs still missing for the target: 四交高值条件。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对偶给主项精确抵消。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-300
Lane / sub-task / target: A / four shifts / D-ARITH
Headline (one sentence): 四个平移类的高值可由三交五次幂扣除主项
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): F≥8max(μ4,3) 时四交 L≥F 的总 L ≤ (4/F³)(1000D3³p²+21p⁵/Q¹²+12p⁵/Q⁸)，D3 见 W1。
Hypotheses / conditions (verbatim): p≥11，P299 的全部类及 Q=(p−1)/H。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-298,299
Proof location (section numbers of this report): SHIFT_MOMENTS.md §3
Most fragile step: 乘上 F^−3 前扣精确 μ4^4，并保留从阶乘转普通幂的损失。
Numerical checks done (what, code location, result): code/dual_shifts.py 完整三阶和四阶移位表核不等式相关项。
What this does NOT show: 不保证每个剩余类都有小交数。
Inputs still missing for the target: 用第四对和第五对同时计数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在 β≈1/2 接合。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-301
Lane / sub-task / target: A / paired shifts / D-ARITH
Headline (one sentence): 任意多对的同乘积能用统一的平移陪集类估计
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 任意 2≤j<p、F>0 有 (M1) 上界，参数多重数和≤f^(j+1)。
Hypotheses / conditions (verbatim): MOBIUS §2 的群、目标、系数，f≥64，p>2 f²。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-295,299
Proof location (section numbers of this report): MORE_PAIRS.md §1
Most fragile step: 同一类例外数多乘 2^(j−2)，逐点还有二重原像。
Numerical checks done (what, code location, result): code/more_pairs.py 八点与十点分别 16 组，配对各矩一致。
What this does NOT show: 单有上界不排除高类聚集。
Inputs still missing for the target: 高类的总 L。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按 β 切换 j。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-302
Lane / sub-task / target: A / eight and ten points / D-ARITH
Headline (one sentence): 在 H=f^(2+o(1)) 处非零目标的 p/H 门槛推进到 f^(1/3+σ)
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): E≤f^(1−σ/30)，不限制 (H,f)。
Hypotheses / conditions (verbatim): 0<σ≤.01，log f≥256/σ，f^(2−σ/100)≤H≤f^(2+σ/100)，p≥H f^(1/3+σ)。A,B 阶 H,f，a,t 非零，E=|B∩(t−aA)|。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-296,298–301
Proof location (section numbers of this report): MORE_PAIRS.md §2
Most fragile step: β=1/2 必须另用四交，方差不足。
Numerical checks done (what, code location, result): code/more_pairs.py 有理指数及常数通过。非退化八点 46368，十点 84480。
What this does NOT show: 小 p、平衡阶未证。
Inputs still missing for the target: 扩到 β 更小。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 研究高阶阶乘矩。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-303
Lane / sub-task / target: A / eight and ten points / D-TAIL
Headline (one sentence): 把连续的非零范围接入全先前历史账
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): P292、P297 加 (M4) 仍总费<2^−100。
Hypotheses / conditions (verbatim): 有限惰性面板、每类各自、全部固定 targets，任意整块条件密度≤2。新增 z_p 非零，Λ=log log f≥90000，H≥f^(2−9/Λ)，p≥Hf^(1/3+900/Λ)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-292,297,302
Proof location (section numbers of this report): MORE_PAIRS.md §3
Most fragile step: 先去 H 过大分支才可给 (M2) 上端。
Numerical checks done (what, code location, result): code/more_pairs.py 端点和目标配对测试通过。
What this does NOT show: 未对整线作任何额外假定。
Inputs still missing for the target: 小阶和一般周期未封。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把指数门槛继续压低或转攻共同阶。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-304
Lane / sub-task / target: A / shift deviations / D-ARITH
Headline (one sentence): 高阶移位的双侧平方根误差可在本篇内完全自证
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): r 个相异移位，至少一特征非平凡，乘法特征和的绝对值≤(r−1)√p，指数 Q 的全部平移陪集类偏离 (p−r)/Q^r 至多 (r−1)√p。
Hypotheses / conditions (verbatim): p 素数，Q|p−1，特征阶整除 Q，在 0 处一律取零；陪集系数均非零。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 正文范数与形式 Euler 乘积，无外部输入
Proof location (section numbers of this report): CHARACTER.md §§1–4
Most fragile step: 特殊化前范数必须非零，跨特征的高重数必须用 Taylor 系数。
Numerical checks done (what, code location, result): code/character.py 2430 组参数、19 组满秩、3116 个 Hasse 系数，855 个扩域等式与 294 个基域类通过。
What this does NOT show: 仍需把中心误差和高次阶乘项结合。
Inputs still missing for the target: 五移位类的高值尾。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 经 (W2) 转置。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-305
Lane / sub-task / target: A / factorial moments / D-ARITH
Headline (one sentence): 精确转置使五移位带权四阶偏差降至 M5³
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (F1) 下对全体规范化类均值 E L5(L5−M5)^4≤10^150 M5³，Ms=p(H/p)^s。
Hypotheses / conditions (verbatim): 0<σ≤.001，log f≥4096/σ，H=f^a，|a−2|≤σ/100，p=H f^β，1/4+σ≤β≤1/3+σ，A 阶 H。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-298,299,304
Proof location (section numbers of this report): FIVE_SHIFTS.md §1
Most fragile step: 先保留二次抵消和三次有符号矩，四移位的高次项另用 Wronskian 而非统一根号。
Numerical checks done (what, code location, result): code/five.py 560 个中心矩、320 个归一化转置及各分段端点通过。
What this does NOT show: 五移位的均值在 β<1/4 时可能超过 f。
Inputs still missing for the target: 小 β 的更高阶输入。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 试更高阶联合递推。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-306
Lane / sub-task / target: A / twelve points / D-ARITH
Headline (one sentence): 十二点法把非零幂节省的指数推进到 1/4
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): E≤f^(1−σ/48)，其中 E=# {w∈B:t−w∈cA}。
Hypotheses / conditions (verbatim): |A|=H,|B|=f,t c 非零，0<σ≤.001，log f≥4096/σ，f^(2−σ/100)≤H≤f^(2+σ/100)，p≥H f^(1/4+σ)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-301,302,304,305
Proof location (section numbers of this report): FIVE_SHIFTS.md §2
Most fragile step: 五移位上尾是加权矩，按 F^4 而非 F^5 归一化。
Numerical checks done (what, code location, result): code/five.py 20 组五移位带权矩与端点，693931 个非空类。
What this does NOT show: 未控制零目标和全部阶比。
Inputs still missing for the target: 一般余集。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 考察小 β。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-307
Lane / sub-task / target: A / twelve points / D-TAIL
Headline (one sentence): 全先前历史判据再接 p/H 至少 f^(1/4+900/Λ) 的临界段
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): P303 加 (F6) 合并费用<2^−100。
Hypotheses / conditions (verbatim): 相同有限面板、四类各自、条件密度≤2 的完整素数块过程。新增非零目标 Λ=log log f≥900000，H≥f^(2−9/Λ)，p/H≥f^(1/4+900/Λ)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-292,303,306
Proof location (section numbers of this report): FIVE_SHIFTS.md §3
Most fragile step: 合并按 f 的实际素数只算一次。
Numerical checks done (what, code location, result): code/five.py 端点和小参数验证通过。
What this does NOT show: 未完成整个一般余集。
Inputs still missing for the target: 较小 p/H 与 H/f。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 寻找能延至全临界区的统一方法。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-308
Lane / sub-task / target: A / cross-ratio / D-TAIL
Headline (one sentence): 重计活跃类把三点远端主幂改到 17/18
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (V7) 成立，(V6)(b) 中 41/21 可换成 29/15，合并至 (F6) 后总费仍<2^−100。
Hypotheses / conditions (verbatim): V7 用 P291 相同的非零目标子群。尾部用 P292 同条件，只改 H 下限，另计 P297、303、307。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-291,292,296,307
Proof location (section numbers of this report): MOBIUS.md §5
Most fragile step: 小类不能只用 mL，改把所有实际类的 L 合计。
Numerical checks done (what, code location, result): code/mobius.py 重放真实及子群试验，核 1250、立方与端点有理幂。
What this does NOT show: p 较小不能用远端界替代五移位。
Inputs still missing for the target: 平衡阶。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 寻找对许多素数同时生效的算术。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-309
Lane / sub-task / target: A / shifted roots / D-ARITH
Headline (one sentence): 不同短阶的一组陪集共用同一小高度多项式时可合计密集根
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 对整系数 Q 满足 1≤n=deg Q≤B、ln‖Q‖₁≤B，有 (O1)。
Hypotheses / conditions (verbatim): Y=9 或 25，p 不整除 Y 或 Q 的内容，A_p 在 ⟨Y⟩ 的一个非零陪集中选不同根，0<θ<1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 本篇自足，因子上界见 P-NTAIL-48 证明
Proof location (section numbers of this report): ORBIT_HEIGHT.md §§1–1.3
Most fragile step: 复根重复用本原积整除，模 p 重数另用导数行列式。
Numerical checks done (what, code location, result): code/shift_roots.py 核 16586 次平移及每个秩亏收费。
What this does NOT show: 未给出覆盖一般 H 的多项式。
Inputs still missing for the target: 低次数低高度的同时关系。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 构造整数多项式关系。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-310
Lane / sub-task / target: A / common index / D-ARITH
Headline (one sentence): 把 H=(p−1)/m 的 Frobenius 项保留成第二变量，构造同一 m 下的共同关系
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 存在 Q≠0，deg Q、ln‖Q‖₁≤X^(2/3+8·10^−5)，对整个长阶段成立 (O5)。
Hypotheses / conditions (verbatim): ln X≥10^10，2≤m≤X^.14 整数，X≤H≤2X，p=mH+1 素，Y∈{9,25}，b,k,M 与相异位置按 §2。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足
Proof location (section numbers of this report): ORBIT_HEIGHT.md §§2–2.2、3.1
Most fragile step: ≥p 次不能按负分数幂直接降模。另须以倒数 Wronskian 保证非零。
Numerical checks done (what, code location, result): code/syzygy.py 3852 个系数，984 个达特征以上，8 个整数核，四个必须取一阶。
What this does NOT show: 不保每个特征下 Q 非零。
Inputs still missing for the target: 平均命中与内容预算。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 将关系代入 P309。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-311
Lane / sub-task / target: A / common index / D-ARITH
Headline (one sentence): 固定长轴指数时全高度段的密集标签满足短阶加权总价
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (O10) 中 Σ f_p ln p≤X^1.357，允许 H 与 f_p 同时变化。
Hypotheses / conditions (verbatim): P310 的 X、m、Y，W_p=⟨Y⟩ 的阶 f_p≤X^(2/3)，t_p,c_p 非零，A_p 阶 H，E_p/f_p≥b^−.01。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-309,310
Proof location (section numbers of this report): ORBIT_HEIGHT.md §§3–3.1
Most fragile step: 阈值经 k 次不放回平均后还须能吸收 θ 的损失。
Numerical checks done (what, code location, result): code/syzygy.py 1839 次平均，1243 次含成功位置，另核 29 个共同根。
What this does NOT show: 不适用于零目标，也未估高度段外。
Inputs still missing for the target: m 的合计预算。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 合并 RMS_FLOW、五移位和全阶的除数预算。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-312
Lane / sub-task / target: A / common index / D-TAIL
Headline (one sentence): 非零目标在整个 f≤√H 一侧的远端不再需要 p/H 下限
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (O11) 与 (R6) 在 (R2) 下总失败费用<0.000015+2^−100。
Hypotheses / conditions (verbatim): 任意有限面板、四类各自、固定 targets、(R2) 合并核。新增 z_p≠0，ln ln H≥10^8，f≤√H min(m^.003,H^.000002)，m=(p−1)/H。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-277,306,309–311
Proof location (section numbers of this report): ORBIT_HEIGHT.md §§4–4.4
Most fragile step: 小于 X^.0006 的指数不能用逐标签 inflation，改用 p−1 上的 400 次矩。
Numerical checks done (what, code location, result): code/index_sum.py 核全部端点和 2582 个实际素数的 41 组矩预算。
What this does NOT show: 未降低 T 原费用，未接上旧集和巨大起点间的范围。
Inputs still missing for the target: 更平衡阶、零目标及中段。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 尝试同时处理部分命中的位置模式，或改用关系格计数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-313
Lane / sub-task / target: A / modular syzygy / D-ARITH
Headline (one sentence): 只按实有素数的对数总重决定整数盒大小
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 同一 m 的任意有限非空高命中集合成立 (O14)，不再限制 f≤X^(2/3)。
Hypotheses / conditions (verbatim): p=mH+1，X≤H≤2X，X≥2，m≥2，E/f≥ρ>0，Y=9 或 25，非零参数。b,k,M,N 等满足 ORBIT_HEIGHT §5 所列条件。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-309–311
Proof location (section numbers of this report): ORBIT_HEIGHT.md §5、§6 自检
Most fragile step: 整数向量只在给定的全部素数上有关系，在特征零仍须排除 (O9) 全零。
Numerical checks done (what, code location, result): code/index_mod.py 实测 1040 个同余恒等式及 8160 个根。
What this does NOT show: 不能将得到的 Q 延用到给定集合外。
Inputs still missing for the target: 适应参数后的总费用。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 以 U 的假想下界反证过大的集合。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-314
Lane / sub-task / target: A / modular syzygy / D-TAIL
Headline (one sentence): 将小指数的短阶容许倍率增加到 m^.035
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (O11) 将 m^.003 换成 m^.035，其余条件及总价不变。
Hypotheses / conditions (verbatim): P312 相同面板与核，非零目标且 ln ln H≥10^8，f≤√H min(m^.035,H^.000002)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-312,313
Proof location (section numbers of this report): ORBIT_HEIGHT.md §6
Most fragile step: 只在 m≤X^.0007 替换原计数，不重复收取小指数段。
Numerical checks done (what, code location, result): code/index_mod.py 核 v 端点及整体幂次。
What this does NOT show: 仍有近平方根的指数范围未解，零线未变。
Inputs still missing for the target: 更大 f 及任意指数的零线。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 转到两个独立关系的整数格。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-315
Lane / sub-task / target: A / weighted jets / D-ARITH
Headline (one sentence): 按各个不可约因子的失效阶分摊 Wronskian 后无需密度损失 θ
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 在 (O14) 条件下成立 (O15)。固定元组的计根上界只用非零分母。
Hypotheses / conditions (verbatim): ORBIT_HEIGHT §5 的 X,m,Y、同指数有限面板、E_p/f_p≥ρ 及 b,k,M,N 约束。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-310,313，P-NTAIL-48 证明中的因子乘积界
Proof location (section numbers of this report): ORBIT_HEIGHT.md §§7–7.3
Most fragile step: 在 ξ 处局部分支归一，j≥X 的因子只按次数收，不将 H 模 p 的等价推广到任意高阶。
Numerical checks done (what, code location, result): code/jet_cost.py 核 16 个 W，28 组因子及额外 32 次导数整除。
What this does NOT show: 未免去命中指定 k 元组的损失。
Inputs still missing for the target: 联合命中模式。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 先合并同指数低命中端。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-316
Lane / sub-task / target: A / weighted jets / D-TAIL
Headline (one sentence): 用新导数定价将短阶容许倍率提至 m^.11
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (O11) 的 m^.003 换成 m^.11，费用不变。
Hypotheses / conditions (verbatim): 与 P312 相同核和面板，新增项 z_p≠0，ln ln H≥10^8，f≤√H min(m^.11,H^.000002)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-312,314,315
Proof location (section numbers of this report): ORBIT_HEIGHT.md §8
Most fragile step: 重新给低占用一侧的 400 次矩保留余量。
Numerical checks done (what, code location, result): code/index_mod.py 同时检查 0.225 阈值与 v 全范围仿射端点。
What this does NOT show: 未接上有界中段，未触及零线。
Inputs still missing for the target: 低位零线的一致处理。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 切换到实际关系格。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-317
Lane / sub-task / target: A / rational determinant / D-ARITH
Headline (one sentence): 两条独立幂关系有大共同因子时，指数小盒内有同一个低双次数方程
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (U1) 下至多 8·10^24 K^4 组，每组有同一非零 F，双次数至多 r,s，且 F(a,b)=0。
Hypotheses / conditions (verbatim): X≥10^6，T≥100 ln(100X)，U,V≥T/6，UV=4X，‖w‖∞≤U、‖w′‖∞≤V，w,w′ 为独立整数向量，ln gcd(n(w),n(w′))≥T。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足，无外引
Proof location (section numbers of this report): UNIT_BOX.md §§1,3
Most fragile step: 无穷处 c 抵消 b−1，两个有限处按单位幂的确切赋值，三处各用该组统一行操作。
Numerical checks done (what, code location, result): code/unit_determinant.py 核 1144 组行操作和整除。
What this does NOT show: 不直接计同盒的指数点数。
Inputs still missing for the target: 对有理零点的有效切片。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按 3、5 的最小赋值约束。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-318
Lane / sub-task / target: A / valuation slices / D-ARITH
Headline (one sentence): 赋值最低边的格长控制例外整数向量和数值端点两部分
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 全部 G 的不同素因子满足 (U4)，可取消 ln G≥T。
Hypotheses / conditions (verbatim): P317 的参数和指数范围，w,w′ 独立，F 为任意双次数至多 r,s 的非零有理多项式，F(a,b)=0。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-317 中的单位幂赋值计算
Proof location (section numbers of this report): UNIT_BOX.md §§2,3
Most fragile step: 同直线先整体求值，模 5 需要两个不同剩余类，例外者只固定一个整数向量。
Numerical checks done (what, code location, result): code/valuation_edge.py 验 173 条最低边、52 次实际例外及 121 次普通端点。
What this does NOT show: 小指数的代数组可能有许多点，未断言每个盒内点数有界。
Inputs still missing for the target: 关系格约化和全局合计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 合并所有 D≤X 的指数对。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-319
Lane / sub-task / target: A / lattice orders / D-ARITH
Headline (one sentence): 对上限内全部两轴共同阶，按大素数对数门槛得到有效总数
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (U6) 对数总重≤10^39 √X (X/T²)^6 ln² X，人数≤10^39 (X/T²)^(13/2) ln² X。
Hypotheses / conditions (verbatim): X≥10^6，T≥100 ln(100X)，p∤15 素，D_p≤X，ln p≥T。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-317,318，DIFFERENCE §1.1
Proof location (section numbers of this report): UNIT_BOX.md §§4,5.3
Most fragile step: 约化基沿短向投影后，用两条不同方向的长度尺度累加。
Numerical checks done (what, code location, result): code/order_grid.py 核 618 个真实关系格与常数。
What this does NOT show: 普通大小的 p 没有达到 T 起点。
Inputs still missing for the target: 还需处理其余 p。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 大素数段分别按实际和原判据收费。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-320
Lane / sub-task / target: A / lattice orders / D-TAIL
Headline (one sentence): 有效合计一般零线、大素数非零目标及原 T 的一个无穷域
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (U7) 实际失败费用与 (U8) 原 (E3) 的范数各<2^−380。
Hypotheses / conditions (verbatim): ln D≥10000，惰性素数，(U7) 按 target 所列 ln p 门槛，任意逐个完整块读取且条件密度≤2。原判据另取 (U8) 门槛及 schedule C。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-319,289,26,05
Proof location (section numbers of this report): UNIT_BOX.md §§5–5.3
Most fragile step: u 因子的指数由多点整除和人数两侧合计。原价只给正核范数上界。
Numerical checks done (what, code location, result): code/order_grid.py 核主项抵消、数值端点和 24 条零线、3414 个非零目标 fibre。
What this does NOT show: 未控制其余共同阶对应的中小素数，也没有跨未证集合的无条件交叉上界。
Inputs still missing for the target: 对数低于 U7 的周期重数与平衡目标。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把关系格计数用于同一低方向的整包素数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-321
Lane / sub-task / target: A / angular moments / D-TAIL
Headline (one sentence): 归一化两坐标后在所有共同低位方向上给出可变高阶矩
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (A1) 的整体现实概率上界及 (A2) 的方向表矩上界。
Hypotheses / conditions (verbatim): 任意有限奇素数块，实际核条件密度≤2，补位后坐标如 §1，M,R≥1，m≥1 整数，非负方向表。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足
Proof location (section numbers of this report): ANGLE_MOMENT.md §§1–1.3
Most fragile step: 只在模 L/g 的联合射影空间上取 Cauchy，不能漏掉不同模数向较低方向的投影宽度。
Numerical checks done (what, code location, result): code/angle_moment.py 核 3776 个三元组、36 个偶次矩，另给全 1 低阶反例。
What this does NOT show: 没有对任意表断言 F 很小。
Inputs still missing for the target: 全部真实方向系数的平方和。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用 Hasse 的共同扭点把各阶和各低方向同时加权。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-322
Lane / sub-task / target: A / all low directions / D-ARITH
Headline (one sentence): 联立窗口内所有模数及方向得到归一化方向系数的 144/A 上界
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 按 (A3) 定义逐方向计数，∑ a²/r≤144/A。
Hypotheses / conditions (verbatim): 同一奇素数 top q，同一 s=floor(log₂ν)，A=2^s，X=A floor(ln q)，ln X≥100，1≤R≤X²，D=q^νr 的任意有限惰性素数面板，r≤R。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-23、26、48
Proof location (section numbers of this report): ANGLE_MOMENT.md §2
Most fragile step: 重复的 (ν,r) 使用数条不同的模 r 方向时，全部类数一起决定同一个 Z。
Numerical checks done (what, code location, result): code/angle_moment.py 核 35 个真实方向核和常数，code/square_lift.py 另验多重整除。
What this does NOT show: 没有对较大的 r 保证相同界。
Inputs still missing for the target: 可同时控制的轮数及例外概率。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 以严重超支必须出现大幂差 gcd 限制轮数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-323
Lane / sub-task / target: A / angular exceptions / D-TAIL
Headline (one sentence): 对跨所有轮的部分幂层给出唯一的低位异常概率界
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (A4) 所列幂层且 r≤R 的新块并比例，任一轮超过 1/25000 的联合概率 <2^-130。
Hypotheses / conditions (verbatim): 任意有限惰性素数面板、每个固定 parity、各 p 的目标在所有状态固定。按奇素数升序读完整块，实际条件密度≤2。X=A floor(ln q)，A=2^floor(log₂ν)，d=ln ln X≥1024，R=A floor(ln q)^2 X^(-256/d)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-26、160、225、321、322
Proof location (section numbers of this report): ANGLE_MOMENT.md §3
Most fragile step: 不按素数总数直接累积矩误差，先用实有幂差 D6 控制超支可能性，G 只作一次全局截断。
Numerical checks done (what, code location, result): code/angle_moment.py 核 124 个非空零目标投影，含 34 个不等低阶，7172 个非零投影及 (A6) 常数。
What this does NOT show: 没有证明所有标签均可删去，亦不声称 T 的二阶价格因此下降。
Inputs still missing for the target: 与其余真实面板共同使用的过程。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 保留全部旧集余量与 V 中的交叉。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-324
Lane / sub-task / target: A / all target joint kernel / D-TAIL
Headline (one sentence): 原价余集剔除同时落在两个显式集合的素数仍足以得到 (N)
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): S_rem ⇒ (N)，旧集、全部原价前缀和余集间 (9) 费用按 §4，最终并概率 <0.9991。
Hypotheses / conditions (verbatim): 令 W_0,W_1 为 ANGLE_MOMENT.md §4 按零、非零目标分别由 (R6)、(O11) 加 §8、(U7)、(A4) 的显式测试所覆盖的素数集。对每个整数 N≥1，取所有 p>4·10^9、p≡3 mod 4、300001<D_p≤N、p∉W_0∩W_1 的素数的真实阶对重数 v_N，要求 𝒴(v_N)+2∑_x L_{A4,*}(x)v_N(x)≤0.038818519988250877，核和一端和精确定义按 SHAPES.md (Y3)、WEIGHTED.md (W5)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): W4-R01-S1 §§2–5、10 @ 8f548b4f0b8222cc48808a6609aefc6d57b082e7，P-NTAIL-04、113、208、211、263、275–277、316、320、323
Proof location (section numbers of this report): ANGLE_MOMENT.md §4
Most fragile step: 分阈值时区分原 top 与扩大到 (p−1)/2 的 RMS 末轮，保留全部实际前史，用 W₀ 与 W₁ 的交集。
Numerical checks done (what, code location, result): code/angle_moment.py 有理数核阈值和总账，旧集和 A4,* 重放见 RESERVE §2、SMOOTH §5.4。
What this does NOT show: 未证 (A7)；未证明 T。
Inputs still missing for the target: (A7) 的原生余集重数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 将每个真实关系格上的不同素数合包，利用共同的大对数质量。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-325
Lane / sub-task / target: A / kernel packets / D-ARITH
Headline (one sentence): 同一整数关系格的素数先整包再按真实对数和分档，人数指数从 13/2 降至 6
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 对数和 P_Λ≥T 的包合计 ≤10^38 T (X/T²)^6 ln³ X。亦适用所有 D≤X、ln p≥T 的素数。
Hypotheses / conditions (verbatim): X≥10^6，T≥100 ln(100X)，不同满秩整数格指数≤X，各包为两两不交有限非空素数集，p∤15，格中每个 (u,v) 有 9^u25^v=1 mod p。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-317–319
Proof location (section numbers of this report): UNIT_BOX.md §§6–6.1
Most fragile step: 同一对基只收费一个实际包。赋值例外向量仍须按全部可能素因子收费。
Numerical checks done (what, code location, result): code/kernel_packet.py 检查 1135 个实际核和 32 个多标签交格及外向常数。
What this does NOT show: 没有把共同指数当成共同关系格。
Inputs still missing for the target: 更小 T 处的合计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按实际共线的事件合包。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-326
Lane / sub-task / target: A / joint packet prices / D-TAIL
Headline (one sentence): 在有偏过程中按关系格对零目标合包并使三个高度阈值下降
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (U11) 两行全部实际事件的合计概率 <2^-380，另有 (U8) 用 L₁D^(1/2)H^(-1/24) 时 (E3) 范数 <2^-380。
Hypotheses / conditions (verbatim): ln D≥10000，L₁=exp(.18 ln D/ln ln D)，任意有限惰性素数面板与全部固定 targets 及 parity，每步密度≤2 读取完整素数块。零目标要求 P_Λ≥L₁D^(5/12)，非零要求 ln p≥L₁D^(3/7)u^(-1/14)。范数用原 schedule C、1/H。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-26、289、320、325
Proof location (section numbers of this report): UNIT_BOX.md §§6.2–6.3
Most fragile step: 零目标共用核上的柱集，非零及原 T 各自按素数计，不能错换。
Numerical checks done (what, code location, result): code/kernel_packet.py 核 3 个主指数消去和全部新起点。
What this does NOT show: 不处理小对数的全部素数。
Inputs still missing for the target: 大群指数、远小于高度门槛的素数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 合并零线强制项，分离仍需控制的非零部分。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-327
Lane / sub-task / target: A / stopped path projection / D-TAIL
Headline (one sentence): 路径上按实际过载停止普通删除，保持最坏密度上限并把投影的指数损失换成平方根
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 按 (P1) 收停止及实际普通损失。对确定 J 的非负函数，实际期望至多 Haar 期望乘 I₀(J) exp(5(dr+√(Br))/4)，r 为 J 的大轮数。
Hypotheses / conditions (verbatim): 有限均匀参考块、任意读前指定的强制及普通集，强制 c_q<δ′_q，大轮 c_q≤d，δ′_q≤1/3，B>0，以含本轮普通上界平方的累计决定停止。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-263
Proof location (section numbers of this report): PATH_CAP.md §1
Most fragile step: 逐路径先取出整个 J 的乘积上界，再把补集密度倒序积分，不能先条件于未停止。
Numerical checks done (what, code location, result): code/path_cap.py 以 6 颗真实素数在 192 个投影试验中核 238519 个边际点。
What this does NOT show: 未给任意普通集的累计上界。
Inputs still missing for the target: 停止概率的实际价格及适用的低占用标号。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对任意固定点集的 μ≤(ln p)^.01/p 情形恢复小膨胀。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-328
Lane / sub-task / target: A / sparse fixed point sets / D-TAIL
Headline (one sentence): 对任意形状、任意阶重数的 μ≤(ln p)^.07/p 事件给出直接和启动上界
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (P5) 的全部直接扣除 <2^-300，启动向量范数和 (P6) <2^-300，和其它批次先按范数相加。
Hypotheses / conditions (verbatim): 有限惰性素数面板，b=floor(ln ln p)≥10^8−2。各 p 一个固定集合，模 M=(p−1)/2，两轴补齐。P1–P3 用 B=256，q>exp(exp128) 为大轮，强制比例≤.000241，分位 η=2^-22，λ=2048，其余密度按 (R2)，大轮 δ′=1/3。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-275、277、327
Proof location (section numbers of this report): PATH_CAP.md §2
Most fragile step: 高 ω 的筛上界必须用 p 是素数，低部用真实共同余数的两轴 a² 损失；停止后仍执行分位强制。
Numerical checks done (what, code location, result): code/thin_mass.py 核 1135 个实际 M，598 个截点，540 个筛式和所有指数区间。
What this does NOT show: 不保证所有非零 targets 均满足 (P5)，也没有独立支付停损。
Inputs still missing for the target: 将其与 (R6)、(A7) 放在同一核。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 利用强制删去零线的轴向不平衡。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-329
Lane / sub-task / target: A / axial imbalance / D-TAIL
Headline (one sentence): 所有仍能命中的零目标可同时限制两阶之比和失配的大素因子
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): P⁺(D/u)>4350 或 H/u>e^64 的所有零目标最终并概率 <.00019。
Hypotheses / conditions (verbatim): 完整奇素数块按序读，所用小轮不超过 schedule C 的条件密度。每个 q>4350 强制删除 x 或 y 为零模 q 的状态。任意有限面板和固定 targets、每一个 parity。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-26、265
Proof location (section numbers of this report): PATH_CAP.md §3
Most fragile step: 用尾概率差分估计 1/4 次矩，不把不同轮或两轴视为实际独立。
Numerical checks done (what, code location, result): code/axis_stop.py 逐项核 593 个奇素数的乘积及 5038 个真实零线点。
What this does NOT show: 未处理全部两阶接近的情况。
Inputs still missing for the target: 大重数且两个阶都难以筛掉。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 恢复同一核全部条件。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-330
Lane / sub-task / target: A / common stopped kernel / D-TAIL
Headline (one sentence): 保留旧集及全部原价交叉可去掉失衡零轴、低占用和大高度标签
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): S_stop ⇒ (N)，与 P324 相同的原价门槛，最终总并概率 <.99961。
Hypotheses / conditions (verbatim): 对每个整数 N≥1，取 p>4·10^9、p≡3 mod 4、300001<D_p≤N、p∉W′₀∩W′₁ 的全部素数的真实阶对重数 v_N。W′₀、W′₁ 逐条按 PATH_CAP.md §4，含 ANGLE_MOMENT.md §4 的全部测试。要求 𝒴(v_N)+2∑_x L_{A4,*}(x)v_N(x)≤0.038818519988250877，原价核及一端和按 SHAPES.md (Y3)、WEIGHTED.md (W5)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): W4-R01-S1 §§2–5、10 @ 8f548b4f0b8222cc48808a6609aefc6d57b082e7，P-NTAIL-04、208、275–277、324、326–329
Proof location (section numbers of this report): PATH_CAP.md §4
Most fragile step: 所有启动批次的分位删除须共用，读完该批的实际 α² 在停止后仍计。
Numerical checks done (what, code location, result): code/axis_stop.py 核 512 个混合权转移例及总账 <.99961。
What this does NOT show: 未证 (P12) 或 T。
Inputs still missing for the target: 新的剩余显式算术不等式。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 利用无截点者的约数分布及二元筛增强低占用条件。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-331
Lane / sub-task / target: A / dense prefix / D-ARITH
Headline (one sentence): 带权稠密整数在每个对数倍增段的调和和只损失稠密度参数的一次对数
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (D1) 总和 ≤1200b(w+5)，另有小素因子全取 2 时的 (D4) 上界。
Hypotheses / conditions (verbatim): b≥10^8−2，Y=exp(exp(b+1))，w≥1000，ℓ 为各素数，t_ℓ≥0 且 ∑t_ℓ/ℓ≤10^-4，v(a)=∏_{ℓ|a}(1+t_ℓ)。D4 另要求 t_ℓ=0 对 ℓ≤Q，Q=exp(max(e^128,b²))，w=3 ln Q。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-277，Euler 分解与实变量估计在文中证明
Proof location (section numbers of this report): DENSE_PATH.md §1
Most fragile step: 不能把权变化的整个 10^-4 当作各段加性损失，要把前缀尾概率再代入权的改变量。
Numerical checks done (what, code location, result): code/dense_path.py 核 9600 个前缀、41633 个移除、1632 个有理权恒等式。
What this does NOT show: 尚未使用 p=2M+1 为素数。
Inputs still missing for the target: 真实素数下的对数节省。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 同时筛最大因子及 p。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-332
Lane / sub-task / target: A / two prime sieve / D-TAIL
Headline (one sentence): 没有大间隙时，筛最大素因子和 p 同时为素数取得 e^(-b) 节省
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (D5) 计 2^ω_small v(M)/M 的和不超过 3·10^13 b^19 e^(-b)。
Hypotheses / conditions (verbatim): P-NTAIL-331 (D4) 条件，t_ℓ≤1，b=floor ln ln p≥10^8−2，真实惰性素数，M=(p−1)/2，T(M)≤e^(20b)，ω(M)≤8b，M 为 exp(3K)-dense。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-328、331
Proof location (section numbers of this report): DENSE_PATH.md §2
Most fragile step: 大素因子指数必须为一，筛 2an+1 时整除 2a 的素数只排一类。
Numerical checks done (what, code location, result): code/dense_path.py 核 189 个双筛，101 个严格上界。
What this does NOT show: 尚未把这些权转为实际核上的投影密度。
Inputs still missing for the target: 控制 V 的普通项对低事件的影响。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 将 V 的每轮影响分出一次实际交叉。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-333
Lane / sub-task / target: A / residual projection cost / D-TAIL
Headline (one sentence): 用原 (9) 的正下界控制另一组任意点集所受的高轮偏置
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (D6) 的加权主项外总误差至多 exp(100b−K/2)。
Hypotheses / conditions (verbatim): DENSE_PATH §2 所列任意子集，m_p≤exp(b+1)/p。B_V≤1，按完整素数块升序读取，至 4·10^9 每步密度≤2，此后按 P1 停止 B=256，强制比例≤.167，δ′=1/3。q>Q 轮核内除 V 外的实际坏比例≤t_q/2。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-327、331、332，W4-R01-S1 (9) @ 8f548b4f0b8222cc48808a6609aefc6d57b082e7
Proof location (section numbers of this report): DENSE_PATH.md §3
Most fragile step: 先拿掉 M 的全部密度，单个投影再拿掉其余支持，真实共同低位为 (M,r_i)，高 q 的块已在 τ_i 内平均。
Numerical checks done (what, code location, result): code/density_pair.py 核 360 个真实交叉、1427 个条件比例及 11110 个乘积。
What this does NOT show: 未给 V 本身的上界。
Inputs still missing for the target: 核内除 V 外的剩余强制和普通比例。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对极大 q 用可求和的权作分位和终轮截断。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-334
Lane / sub-task / target: A / dense residual / D-TAIL
Headline (one sentence): 低占用比例从 ln^.07 p/p 提高到 ln p/(p b^34)，同时保留前缀与余集的原价门槛
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): S_dense ⇒ (N)，b=floor ln ln p≥10^8−2，D8 允许每颗任意固定点集，全部费用按 DENSE_PATH §4，合计 <.99961。
Hypotheses / conditions (verbatim): 对每个整数 N≥1，取 p>4·10^9、p≡3 mod 4、300001<D_p≤N、p∉W″₀∩W″₁ 的全部素数的真实阶对重数 v_N。W″₀、W″₁ 逐条按 DENSE_PATH.md §4，含 PATH_CAP.md §4 及 ANGLE_MOMENT.md §4 的测试，最后一项用 (D8)。要求 𝒴(v_N)+2∑_x L_{A4,*}(x)v_N(x)≤0.038818519988250877，原价和一端和按 SHAPES.md (Y3)、WEIGHTED.md (W5)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-323、324、327–333，W4-R01-S1 §§2–5、10 @ 8f548b4f0b8222cc48808a6609aefc6d57b082e7
Proof location (section numbers of this report): DENSE_PATH.md §4
Most fragile step: 额外跳过的高轮只能用共同分位下加权终量的合计二阶矩估计，不可无证拆成子组。
Numerical checks done (what, code location, result): code/dense_guard.py 核 11705 个间隙、7523 个稠密周期及所有改动后的权和常数，另重跑 dense_path.py、density_pair.py。
What this does NOT show: 未证明 (D9) 的无限余集或 T。
Inputs still missing for the target: 完整中小素数段，以及占用远超对数的异常集合。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 利用真实完整 M 支撑的行上界与共同低位的乘积，重新比较高占用情形。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-335
Lane / sub-task / target: A / D-TAIL / 改判据
Headline (one sentence): 互异奇周期下，均值与任意共低位上限可分别进入一个二参数面积不等式。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 每个 M 至多一事件，按 j 与至多 10^12 种参数分组，(I1) 成立的事件额外最终并费 <2^-300，各 q>exp(exp128) 上强制比例 ≤10^-8/β_q²。
Hypotheses / conditions (verbatim): 有限面板按升序整块揭示，每轮密度 ≤I(q)，使用 (J4) 并留足容量。b=√floor((lnln M)^2)≥10^8−4。0≤γ≤α≤2，2αγ−γ²≤.998，Mμ≤exp(γV)，对每个低 d 及两轴剩余类 Mμ_cond≤d exp(αV)，V=√(b exp b)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-268,269 (J1)–(J12)。
Proof location (section numbers of this report): INDEX_FLOW.md §§1.1–1.3。
Most fragile step: 高素数计重而实际势用不同素数个数；条件矩要求任意低位约数。
Numerical checks done (what, code location, result): code/index_flow.py 的 36000 个截点、236708 个实际投影与 224 个自适应历史矩通过。
What this does NOT show: 未证明所有 M 都符合 (I1)，未改 T 原价。
Inputs still missing for the target: 中间阶与低支撑的算术。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在 M=(p−1)/2 平衡高占用例外与 γ 的下降。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-336
Lane / sub-task / target: A / D-ARITH / 低位子群
Headline (one sentence): 短轴生成元随低位变化时，除了有效稀疏的素数外，小投影同时有 index 的 0.249 次幂节省。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 每 X 至多 X^.99991 颗例外，其余非零目标在 d|M,d≤X^10^−7 上任意低格 η≤a/H·(ma)^−.249，a=(H,d)。所有窗例外直接扣 <2^-500。
Hypotheses / conditions (verbatim): X=2^i，lnln X≥10^8−5，X≤H<2X，m=(p−1)/H≤X^(10^−7)，X^.499999≤f≤X^.500001，M=(p−1)/2。实际整块条件密度≤2。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-312,313,315 (O12),(O15)。
Proof location (section numbers of this report): INDEX_FLOW.md §§2.1–2.3。
Most fragile step: 按 c=(d,f) 换底数时，整数盒高度扩大 c，短群平均仍按 M_s 计，例外按 m,a,c 一次计数。
Numerical checks done (what, code location, result): code/low_orbit.py 核1285344格、1080个同余与10987个根，通过。
What this does NOT show: 未给大低位的同样逐点界，不处理零目标。
Inputs still missing for the target: 高格集中和高素数截点。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对重合对固定短比，转成 Möbius 交点。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-337
Lane / sub-task / target: A / D-TAIL / 大格投影
Headline (one sentence): 格内有序重合对可按短轴比值逐一交给两种阶的 Möbius 估计。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (I7) 上界为 64 max((xy)^(1/3),xy/p)，得 (I8)，(I9) 下去掉总费 <2^-500 的点后每个 d≥e^100V 且 f/(d,f)≥e^20V 同时有 (I10)。
Hypotheses / conditions (verbatim): 可逆非单项式 Möbius 变换。用于实际非零目标时记 M=(p−1)/2，b≥10^8−4，m≤e^2V，√H e^−3V≤f≤√H e^3V，d|M。整块密度≤I(q)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-290,335,336。
Proof location (section numbers of this report): INDEX_FLOW.md §§3.1–3.4。
Most fragile step: 短比的选数为 F−1，固定后完整短群参与；格内单点保留其原价。
Numerical checks done (what, code location, result): code/ratio_jets.py 四个矩形，两对不等阶，6988 个真实短比和 704 个投影通过。
What this does NOT show: 短轴读完没有大格节省，零线不在 Möbius 证明内。
Inputs still missing for the target: 如何选择短轴未读的截点。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在截点处给 W 的尾概率按已共同读取的因子倾斜。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-338
Lane / sub-task / target: A / D-TAIL / 双截点
Headline (one sentence): 非零目标可无条件纳入全部 m≤exp(1.55√(ln p lnln p)) 的超大素数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (I11) 已符合 (R6) 的先指派，余下新增最终并费 <2^-300，只在 q>Q* 强制比例 ≤10^-8/β_q²。
Hypotheses / conditions (verbatim): p≡3 mod4，lnln p≥10^8，m=(p−1)/H≤exp(1.55√(ln p lnln p))，z_p≠0，任意固定 parity 与所有先前 targets。使用 DENSE_PATH §4 的核及 (J4)，保留 (R6) 所用参数与容量。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-268,269,277,334–337。
Proof location (section numbers of this report): INDEX_FLOW.md §§4.1–4.4。
Most fragile step: 真实前史只回退一次，(I13) 对所有 s|d 同时使用。短轴截点要求未读部分至少 e^20V。
Numerical checks done (what, code location, result): code/tilted_cut.py 两个面积余量、24000 个截点和 288 个真实投影矩通过。
What this does NOT show: 未计零目标，未改原 (9)，更高 index 不在 (I11)。
Inputs still missing for the target: 近等阶零线及中间阶余集。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 结合 (I1) 的零线方向，精确写出新剩余测试。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-339
Lane / sub-task / target: A / D-TAIL / 合并
Headline (one sentence): 四类分别去掉空目标及两个新判据已处理的全部标签，(I15) 足以推出 (N)。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): S_index ⇒ (N)，保留 A4,* 原价与余集有序交叉，总费 <.99961。
Hypotheses / conditions (verbatim): 对每个 c∈{0,1}² 和每个整数 N≥1，取 p>4·10^9，p≡3 mod4，300001<D_p≤N，且有至少一个 z_p∈F_p 不通过 INDEX_FLOW.md §5 三项测试中任何一项的全部素数的真实阶对重数 v_{c,N}。要求 𝒴(v_{c,N})+2∑_x L_{A4,*}(x)v_{c,N}(x)≤0.038818519988250877，核与一端和为 SHAPES.md (Y3)、WEIGHTED.md (W5)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-04,19,210–215,327–338。
Proof location (section numbers of this report): INDEX_FLOW.md §5。
Most fragile step: 只排除每个实际目标均可分配的素数；两批 (J4) 仍需在停止后强制保留。
Numerical checks done (what, code location, result): code/parity_caps.py，32 个惰性素数、554 个非空实例，总有理上界约 .99960489826。
What this does NOT show: 未证 (I15)，未断言 (N) 成立。
Inputs still missing for the target: 高 index 混合周期与有效中间区间。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 将高 index 的两轴关系放进同一整数盒。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-340
Lane / sub-task / target: A / D-ARITH / Kummer 整数盒
Headline (one sentence): 固定两个 index 后，全体高占用素数的数量可按 ρ 的负五次幂计。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): p=mH+1=rf+1，E=|{w∈B:t_p−w∈s_pA}| 的批次满足 (B1) #p<10^30 X²/(F³ρ⁵)。
Hypotheses / conditions (verbatim): X≥2,F≥1，固定整数 2≤m≤r，X≤H<2X，F≤f<2F，A,B 阶 H,f，任意各自非零 s_p,t_p，10^8/m≤ρ≤1 且 ρ≤E/f≤2ρ。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-225,310,315,336。
Proof location (section numbers of this report): TWO_INDEX.md §§1.1–1.5。
Most fragile step: 不同目标先在各模数中归一，所有列同为 1。(B3) 再做整数导数，保留对内容素数与高导数的单列费用。
Numerical checks done (what, code location, result): code/two_index.py 核 216 例 2648 点，12 个 Wronskian，30 个同余与 74 个 resultant 根。
What this does NOT show: 不对零目标推断；未对 index 求和。
Inputs still missing for the target: 按两个 index 重算阈值、实际素数的分布。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按 d=f/(f,H) 枚举 r 的倍数，并用实际 E 的层数求和。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-341
Lane / sub-task / target: A / D-ARITH / 全部 index
Headline (one sentence): 用两阶对应 index 的 lcm 吸收计数和大部分膨胀，可对 (B6) 无条件直接支付。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 任意有限面板、任一类，所有通过 (B6) 的非零事件最终并费 <2^-300。
Hypotheses / conditions (verbatim): 整块升序，条件密度≤I(ℓ)。b≥10^8−4，W=M E/(Hf)≥10^8，J=M/(H,f)，Λ=((p−1)/D)E⁴/(p−1)²，lnΛ+ω(J)≥.0001V+min(ln(I(M)/I(J)),4 ln W/b)，其余参数见 TWO_INDEX §2.1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-269,335,340。
Proof location (section numbers of this report): TWO_INDEX.md §§2.1–2.3。
Most fragile step: 用 J 的有序三因子分解枚举 index 对，Λ 的 J 分母与 Euler 级数对应，B1 后幂次正好抵消。
Numerical checks done (what, code location, result): code/both_cost.py 核 12246 个真实目标和 1024 个 lcm 计数。
What this does NOT show: 未对低于门槛的事件或零线付费。
Inputs still missing for the target: 余下事件的条件投影集中。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 分离 (C1) 中单点与超过两倍主项的行。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-342
Lane / sub-task / target: A / D-TAIL / 命中点分层
Headline (one sentence): 把多解格的集中分层计入均值，稀疏格单独用双 index 约束。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (B9) 下，去掉最终费 <2^-299 的部分后，可按 (B10) 分层。每层的所有投影满足 (B11)，含低模数与任意模数两个系数。
Hypotheses / conditions (verbatim): b≥10^8−4，0<ln(p/K^(2/3))≤.777V，K=Hf，W=M E/K≥10^8，任意固定非零目标，任意整块升序历史，条件密度≤I(ℓ)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-225,269,335,341。
Proof location (section numbers of this report): TWO_INDEX.md §§3.1–3.3。
Most fragile step: (B10) 不适用于单点格。以整个事件的 W 扣除 (B6)，允许该层 W 很小。
Numerical checks done (what, code location, result): code/occupancy_levels.py 核 1176 个真实投影，另以两素域子群得 608 个重格目标，4 个重格前缀。
What this does NOT show: 未证明所有层有足够强的截点。
Inputs still missing for the target: 有效面积矛盾。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 将 J=M/u 自身的对数长度也放进面积下界。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-343
Lane / sub-task / target: A / D-TAIL / 阶乘积
Headline (one sentence): 双 index 约束与低位格集中给两次面积下界，覆盖 (B9) 的全部标签。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (B9) 的新增最终并费 <2^-298，强制比例每 q>Q* 至多 10^-8/β_q²。
Hypotheses / conditions (verbatim): b≥10^8−4，0<ln(p/K^(2/3))≤.777V，K=Hf，W=M E/K≥10^8，实际目标非零，使用 (J4) 留足容量，整块升序历史条件密度≤I(ℓ)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-268,269,335,342。
Proof location (section numbers of this report): TWO_INDEX.md §§4.1–4.3。
Most fragile step: 对 J 因子向左拼接后仍有 (B13)，同一 M 的不同命中层分别分组。
Numerical checks done (what, code location, result): code/occupancy_levels.py 独立核 7772 个离散上界，最大 .24849825，并用有理数核两个配方和端点。
What this does NOT show: 未结算更小的 hg 与零线。
Inputs still missing for the target: 相互有重叠的大 index 支撑。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 保留每个固定目标的独立分配。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-344
Lane / sub-task / target: A / D-TAIL / 同核
Headline (one sentence): 新增 (B17) 后的残余假设 (B18) 足以推出 (N)。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): S_both ⇒ (N)，在原前缀与 (B18) 下总费用 <.99961。
Hypotheses / conditions (verbatim): 对每个 c∈{0,1}² 和每个整数 N≥1，取 p>4·10^9，p≡3 mod4，300001<D_p≤N，且在该类有至少一个 z_p∈F_p 不通过 INDEX_FLOW.md §5 三项中任何一项且不通过 TWO_INDEX.md §5 (B17) 的全部素数的真实阶对重数 v_{c,N}。要求 𝒴(v_{c,N})+2∑_x L_{A4,*}(x)v_{c,N}(x)≤0.038818519988250877，核与一端和为 SHAPES.md (Y3)、WEIGHTED.md (W5)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-04,210–215,334,339–343。
Proof location (section numbers of this report): TWO_INDEX.md §5。
Most fragile step: W<10^8 者并入原 (D8) 共用分位过程，(B12) 各强制项在停止后保留。
Numerical checks done (what, code location, result): code/occupancy_levels.py 复查阈值和总账；旧集和前缀重放位置见 §5。
What this does NOT show: (B18) 未证，原价 T 未证。
Inputs still missing for the target: 中间窗、近等阶零线和余下 index 分布。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 回到原生关系格，用 Newton 多边形约束零线重数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-345
Lane / sub-task / target: A / S-unit 曲线 / D-ARITH
Headline (one sentence): 二维支撑上一条不可约曲线在四个赋值坐标盒内的点数至多 10^18 Δ ln X。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): NEWTON_BOX (N1)，Δ=max_{d,e∈P−P}|det(d,e)|，P 是 Newton 多边形。
Hypotheses / conditions (verbatim): X≥10^6，C 有理 Laurent 不可约，P 二维，d,e 为实现 Δ 的两对顶点差。x∈⟨3,5⟩² 正有理，C(x)=0，max_{q=3,5;t=d,e}|ln|x^t|_q|≤4X。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足，用整数抽屉和 resultant 秩。
Proof location (section numbers of this report): NEWTON_BOX.md §§1,4
Most fragile step: 同一横坐标的不同根贡献相应重数，且只估本原整数因子的顶点。
Numerical checks done (what, code location, result): code/newton_box.py，883 个小支撑，39 个共线。x+y=2 有五个正 S-unit 样本，超过 4hk。
What this does NOT show: 不覆盖共线支撑。
Inputs still missing for the target: 用于格基采样前须另付二项式。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 合并同核素数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-346
Lane / sub-task / target: A / 同核高度 / D-ARITH
Headline (one sentence): 所有包的高度尾按五次方衰减。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): Σ_{PΛ≥T} PΛ≤10^49 T (X/T²)^5 (ln X)^2，PΛ 为一包素数的对数和。
Hypotheses / conditions (verbatim): X≥10^6，T≥100ln(100X)，有限多个不同 Z² 满秩子格，指数≤X，各配有限非空两两不交的 p∤15 素数包，包内每个 p 和格内每个 (i,j) 有 9^i25^j≡1 mod p。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-317,319,325,345
Proof location (section numbers of this report): NEWTON_BOX.md §§2,4
Most fragile step: 点确定格要用基，共线因子以非零固定向量一次收完。
Numerical checks done (what, code location, result): code/newton_box.py 常数验算。code/kernel_packet.py 1135 个核和 32 个交格。
What this does NOT show: 不把同指数当成同核。
Inputs still missing for the target: T 小的区域。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 代入两种真实事件及原 T 的范数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-347
Lane / sub-task / target: A / 三种有效门槛 / D-TAIL
Headline (one sentence): 真实零目标合并同核的门槛可取 D^(2/5) 乘显式次幂因子。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): L₂=exp(.22 lnD/lnlnD)。z=0 且 PΛ≥L₂D^(2/5)，或 z≠0 且 ln p≥L₂D^(5/12)u^(−1/12)，两行并概率<2^(−380)。原 T 的 ln p≥L₂D^(1/2)H^(−1/20) 子集 (E3) 平方根<2^(−380)。
Hypotheses / conditions (verbatim): 惰性素数，lnD≥10000，任意有限面板、parity 和固定 targets。PΛ 为实际核的全部惰性素数对数和。前两行读完整块，每步相对新块 Haar 条件密度≤2。第三项用 schedule C、1/H。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-320,326,346 及其列明的完整周期和范数引理。
Proof location (section numbers of this report): NEWTON_BOX.md §§3–4
Most fragile step: 只合并零目标的同核柱集，非零全周期不替代低位。
Numerical checks done (what, code location, result): code/newton_box.py 核全部新门槛的消项与常数。小格未达起点。
What this does NOT show: 三种上界的适用对象不同，不能相互替代。
Inputs still missing for the target: 低于门槛的混合阶。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 降低 (U1) 的分盒损失。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-348
Lane / sub-task / target: A / 3 进位和整数插值 / D-ARITH
Headline (one sentence): 完整的一行不能在非零频率上都指数级接近零。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 任意整数 h，若 j=0,…,J 都有 dist(h·25^(Lj),9^L ℤ)≤9^L exp(−L/m)，则 9^L|h。
Hypotheses / conditions (verbatim): m≥1 整数，w=1+⌈ln m⌉，J=10^22 m³w²，L≥10^25 m⁵w² 为整数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-01,48,317,345 的初等论证，在文中给出变式。
Proof location (section numbers of this report): HANKEL.md §1
Most fragile step: Hankel 的最短递推允许首末零系数。不可约因子分开选，再对同一 resultant 核 3 进下界和实上界。
Numerical checks done (what, code location, result): code/hankel_box.py，69 个递推、567 个互补子式、211 个展开系数和 16 个二次消元。
What this does NOT show: 不排除接近三角支撑边缘的短行。
Inputs still missing for the target: 短行的总体频率数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 求矩形和三角形可实现的不同整数值。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-349
Lane / sub-task / target: A / 非零求值 / D-ARITH
Headline (one sentence): 小数字行可填满任意多位，三角形的例外频率则单射到固定宽度。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): HANKEL §2 第 1、2 点，特别是 B_{I+1}≤B_I（I≥2J）与至少 a^I/(B_I+1) 个不同值。
Hypotheses / conditions (verbatim): P-NTAIL-348 全部参数，a=9^L,b=25^L，任意整数 I≥1，ρ=e^(−L/m)/2，U=⌈e^(2L/m)⌉，系数分别在 0,…,4m(U−1) 或 0,…,4mI(U−1)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-348
Proof location (section numbers of this report): HANKEL.md §2
Most fragile step: 截短单射须同时使用两频率之差，容许模 a 的部分因子。
Numerical checks done (what, code location, result): code/hankel_box.py，24 个缩小行盒中 16 个填满两位，8 个第一位已有缺。
What this does NOT show: 矩形的外侧高度不能忽略。
Inputs still missing for the target: 有限深度 B_I 的接近临界估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把 B_I 与 Hasse 行的目标阈值对照。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-350
Lane / sub-task / target: A / sublattice / D-ARITH
Headline (one sentence): 共用指数 t 格的任意混合周期有一个随 t 线性缩小的对数总价。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): ∑ ln p≤1000 Q R^(3/2)/t。实际零目标在模 d 的相容点上可取 t=d/(x,y,d)。
Hypotheses / conditions (verbatim): Q 为正整数，R≥1。有限个不同惰性素数 p>5 的格 {(i,j)∈Z²:9^(Qi)=25^(Qj) mod p} 各自指数≤R，且全在同一指数 t 整子格中。第二句 Q 是 top 素数幂且 d|D_p/Q。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-26；其余为整数格和唯一分解。
Proof location (section numbers of this report): SHORT_DIRECTIONS.md §1 (L5)
Most fragile step: 很短的向量在原格上未必成立，须乘各自商群阶。
Numerical checks done (what, code location, result): code/low_direction.py 对 97 颗真素数的 1112 次整除及 5 个人造格，含两种格形。
What this does NOT show: 未给每个 r 单独根号节省。
Inputs still missing for the target: 合计小 ln p 大重数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 接逐项条件积分。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-351
Lane / sub-task / target: A / conditional low digits / D-TAIL
Headline (one sentence): 逐项暴露高矩只对新素因子膨胀，非零目标可用三个整除计数同时消去短 top 阶。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 低位高矩满足 (L6)。零线的 Z 可用 (L7) 或 (L8)。给定较短 top 阶和排列，非零目标可取 Z=160 U(1+ln R)^(4/3)R/(Q^(1/3)T)。
Hypotheses / conditions (verbatim): 完整奇素数块升序，逐步条件密度≤2。r_i≤R，f_i≥0 只读模 r_i。U=max_{l≤R^k}#{d|l:d≤R}。在 (x,y,L)≤M 的前缀给定模 L 的 Haar 条件积分加 2^ω(r_i/(r_i,L)) 后和≤Z。(L7) 固定 Q，R/e<r≤R，ln p≥T>0。(L8) 零线任意非负权。(L9) 固定 Q、排列、较短 top 阶，非零 z_p 固定，p>(hg)^(2/3)，ln p≥T>0。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-26,225,321,350。
Proof location (section numbers of this report): SHORT_DIRECTIONS.md §2 (L6)–(L10)
Most fragile step: 密度因子在全部元组的低位支撑上只付一次，子陪集须分别投影。
Numerical checks done (what, code location, result): code/low_direction.py 核对 2897 组条件积分、48 组矩、87356 个真实非零投影、134 组整除预算。
What this does NOT show: 不把实际低位过程当成 Haar。
Inputs still missing for the target: 把阈值和例外率同时对 q 求和。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 区分 top 的对数与余周期的对数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-352
Lane / sub-task / target: A / mixed powers / D-TAIL
Headline (one sentence): 在同一过程上对所有 top 的超支概率求和，覆盖三类新的混合周期范围。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 表 (L11) 的真实并比例满足 P(∃q:α_q>10^−8/β_q²)<2^−139。β_q=1+ceil lnln q。
Hypotheses / conditions (verbatim): 任意有限惰性面板，固定任一 parity 和 targets，逐块增序条件密度≤2。D=Qr，Q=q^ν 为最大素因子的整幂。a=ceil ln r，R=e^a，A=2^floor(log₂ν)，X=A·2^floor(log₂floor ln q)，n=max(a,ceil ln(2X))，b=ln n≥40，W₀=n/(b−3ln b)。X<10a 时零和非零分别要求 ln p≥√R exp((ln b+7)W₀) 和 ln p≥RQ^(−1/3)exp((ln b+6)W₀)。X≥10a 时仅零目标要求 ln p≥√(AR)exp((0.5ln b+3)W₀)。全部非零还要求 p>(hg)^(2/3)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-160,225,321,322,350,351。
Proof location (section numbers of this report): SHORT_DIRECTIONS.md §3 (L11)–(L13)
Most fragile step: 大 X 的 q 总数不能直接使用，须由危险状态推出同一 D 的双底 gcd 足够大。
Numerical checks done (what, code location, result): code/low_direction.py 核 (L13) 六个有理区间样本与 (L6)–(L10) 小例，未达大起点。
What this does NOT show: 未覆盖所有阶均偏小的素数。
Inputs still missing for the target: 余下混合阶双底算术。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 并入 B18 的同一个过程。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-353
Lane / sub-task / target: A / actual targets / D-TAIL
Headline (one sentence): 新增两种逐目标测试并入原余集价后仍低于一。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): S_dir ⇒ (N)，总价<0.99960489825914。
Hypotheses / conditions (verbatim): 对每个 c∈{0,1}² 和整数 N≥1，取 p>4·10^9，p≡3 mod4，300001<D_p≤N，在该类存在一个 z_p∈F_p 同时不通过 INDEX_FLOW §5 三项、TWO_INDEX (B17)、NEWTON_BOX (U13) 和 SHORT_DIRECTIONS (L11) 的全部素数，其真实阶对重数记 v_{c,N}。要求 𝒴(v_{c,N})+2∑_x L_{A4,*}(x)v_{c,N}(x)≤0.038818519988250877。核与一端和为 SHAPES (Y3)、WEIGHTED (W5)，(U13) 的 P_Λ 用完整同核素数集。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-04,113–116,209–215,344,347,352，W4-R01-S1 @ 8f548b4f0b8222cc48808a6609aefc6d57b082e7 §§2–6。
Proof location (section numbers of this report): SHORT_DIRECTIONS.md §4 (L14)
Most fragile step: 超支按整轮例外，停止以后保留新增强制删除。
Numerical checks done (what, code location, result): code/low_direction.py budget 核四项阈值和总和，有限输入同 RESERVE §2、SMOOTH §5.4。
What this does NOT show: 未无条件推出 (N) 或 T。
Inputs still missing for the target: (L14) 的全尺度算术。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 寻找不依赖上界取满的混合阶节省。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-354
Lane / sub-task / target: A / common tangent / D-ARITH
Headline (one sentence): 共同模数上的同一切向多项式关系有显式的提升精度上限。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): √s≤2^20 d/θ·(1+(H+d ln(2s))/g)，g=ln q，θ=g/L，H=ln∥P∥₁。
Hypotheses / conditions (verbatim): L,s≥1 整数，a=9^L,b=25^L，1<q|gcd(a−1,b−1)。每个 p^e∥q 选 c_p∈{a,b}，非负 α_p,β_p 至少一个为 1，使 (a,b)≡(c_p^α_p,c_p^β_p) mod p^(se)。存在同一个 d≥1 次非零齐次整数二元式 P，全部 p^e∥q 有 p^(se)|P(α_p,β_p)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-273,348。
Proof location (section numbers of this report): TANGENT_FORM.md §1 (H12)–(H13)
Most fragile step: 不能把每列 mod p^(se) 的式子直接当作整个 determinant 在更高次上的恒等式。须为每个误差列支付 se 并逐项求下界。
Numerical checks done (what, code location, result): code/tangent_form.py 21 个满阶子式，408 个 Taylor 系数，204 个 resultant、1394 个线性因子和 27 组参数。
What this does NOT show: 未由大 gcd 推出存在这样的深关系。
Inputs still missing for the target: 在同一组频率上迫出小高度共同关系。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用幂点平移的齐次分量做秩检验。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-355
Lane / sub-task / target: A / integral jets / D-ARITH
Headline (one sentence): 同一评估点的任意阶 Hasse 条件按一阶指数成倍整除，缩小支撑后仍保留倍数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): D_t=[R:J^t]，D₁=gcd_{P∈I}|P(A)|，相邻比逐次整除，D₁^t|D_t。任何整列子集在所生子模整基下加全部 <t 阶 jets 后的满行阶子式被 D_t 整除，升满时有 (J3)–(J4)。
Hypotheses / conditions (verbatim): R=Z[X,Y]/I 为有限正秩自由整数模，A=(a,b)∈Z²，J=(X−a,Y−b)R，X−a 在有理化的 R 中可逆。(J3) 取次数≤N 全单项式且满行秩，(J4) 取有理行空间内 r_E 个独立行，坐标≤ρ 且模整行同属阶≤M 的循环群。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足；相关 P-NTAIL-273,274。
Proof location (section numbers of this report): JET_INDEX.md §1 (J1)–(J4)
Most fragile step: 所选列未必生成饱和子模。应以原所生子模的基写出首批行。
Numerical checks done (what, code location, result): code/jet_index.py 核 140 个 D_t、360 组满秩投影、160 组未满秩负例，其中 15 组投影子模指数大于 1。
What this does NOT show: 未在任意小次数保证联合满秩。
Inputs still missing for the target: 小支撑中存在不消失的关系及所需高度。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把低高度小初阶的真实整关系转成局部代数估计。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-356
Lane / sub-task / target: A / principal local quotient / D-ARITH
Headline (one sentence): 局部主理想去扭后的整除损失与最高子式的总次数都可由初阶控制。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (J5) 给 q^s/gcd(q^s,c^(s−m))|D₁ 及 h_E≤n_{s−m}(h+D/w)+r(s−1)ln w+r((s−1)ln2+½ln n_s)。若所有 ≤2n 的理想成员过 A，(J6) 给过 A 的公共因子的次数、高度。
Hypotheses / conditions (verbatim): A=(9^L,25^L)，1<q|G(L)。F 为次数≤D 的整式，h=ln∥F∥₁，在 (1,1) 初阶 1≤m<s，首齐次部内容 c，q^s|F(A)。取 (F,(X−1,Y−1)^s) 的整数饱和，n_j=j(j+1)/2，r=n_s−n_{s−m}。w≥1，E 为次数<s 的任意单项式子集。(J6) 要求 n≥1,(n+1)(n+2)/2>r。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-48,348,355。
Proof location (section numbers of this report): JET_INDEX.md §2 (J5)–(J6)
Most fragile step: 饱和时要乘 c^(s−m) 清掉分母。投影降秩时先固定一组外列再取互补子式。
Numerical checks done (what, code location, result): code/jet_height.py 的 96 例中 44 例整除量确有损失，352 组投影核对。
What this does NOT show: 未保证低初阶式存在。
Inputs still missing for the target: 选出真实关系的低齐次部。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 反向检验公共大模数的必要条件。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-357
Lane / sub-task / target: A / simultaneous vanishing / D-ARITH
Headline (one sentence): 大的双底 gcd 会迫使同一高次同余下所有小系数式在单位点有高重数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 条件 (J7) 迫使 ord_(1,1) F>k/(1000v)。对每个 v 可有效排除 ln G(L)≥L/v 与 §3.1 的有效低初阶存在性等价。
Hypotheses / conditions (verbatim): v≥1,k≥1000v 整数，min_{1≤i<k} dist(i ln9/ln25,Z)≥1/(2k)。D=10^8v²k,L≥D²,s=10^5vk，q|G(L)，ln q≥L/v。非零整式次数≤D，ln∥F∥₁≤12L/D，q^s|F(9^L,25^L)。等价性用每个 v 的首个合格 k 及全部 q=G(L)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-355,356。
Proof location (section numbers of this report): JET_INDEX.md §3 (J7)
Most fragile step: 通过公共因子的高度和真实对数间距保证在小次数投影时能加一行，不能仅由维数推断。
Numerical checks done (what, code location, result): code/jet_height.py 核至 200000 的 12 个间距纪录、10 套参数及 96 个有限例。
What this does NOT show: 未证明有效的 o(L)，即使有该界也不保证所有混合阶可求和。
Inputs still missing for the target: 有效产生受控低初阶同余或其它联合阶节省。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验短关系的多个初阶是否能同时高度集中。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-358
Lane / sub-task / target: A / native cross-orders / D-ARITH
Headline (one sentence): 第 21 层的异阶 0 支第一个模数给 gcd 1。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): m=3^19，N=3^m−1，F=25^(6m)+25^(3m)+1，gcd(N,F)=1。
Hypotheses / conditions (verbatim): 只取 k=21 第一个模数，GMP 精确运算。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-111,112；TOWER_DATA §9.4 第一段的初等因式分解。
Proof location (section numbers of this report): TOWER_DATA.md §9.4
Most fragile step: 最后的简短指纹不能替代大层的完整重放。
Numerical checks done (what, code location, result): code/cross21.cpp check 15 全整数检验 28 行，0 21 用时 2268.63 s，峰值 2418996 KiB；code/cross_check.py 核 29 行。
What this does NOT show: 不判定第二个模数，也不把这一层当成无穷证明。
Inputs still missing for the target: 同一支的另一个模数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 重放第二个模数并合并乘积。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-359
Lane / sub-task / target: A / rank two total mass / D-ARITH
Headline (one sentence): 非零目标的双轴取样配合整个原生阶窗的对数和，在等阶时主幂降到 1/6。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (M1) 标签的实际命中并概率小于 2^−380。
Hypotheses / conditions (verbatim): 任意固定 targets 和 parity，整块增序，逐步条件密度≤2。仅取惰性 p 的 z_p≠0，ln D≥10000，ln p≥D^(1/6)κ^(1/3)exp(0.55 lnD/lnlnD)，κ=D/gcd(h,g)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-289,350；UNIT_BOX §5.1 的阶乘估计。
Proof location (section numbers of this report): NATIVE_CLIP.md §1 (M1)
Most fragile step: 先把质量按每单位 ln p 改写再求和，不能把完整解数照搬到投影。
Numerical checks done (what, code location, result): code/native_clip.py 验 j=10000 指数和矩常数，低位数值另见 P289,350。
What this does NOT show: 未处理相同周期上的零目标线。
Inputs still missing for the target: 较小 ln p 的真实命中。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用实际阶比给少数大投影单独收费。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-360
Lane / sub-task / target: A / variable generators / D-ARITH
Headline (one sentence): 改变两底数后按实际阶比控制异常频数和截断三次矩。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 每比值有 #α≥ε ≤44^4/(ε^4κ²)，∑α≤1000√X/κ，∑_{α≥1/Y}α³≤10^10 min(Y/κ²,X^(1/6)/κ^(5/3))。
Hypotheses / conditions (verbatim): ξ,ζ 为固定互素正整数，h=ξw,g=ζw，κ=ξζ，X≤D=κw<2X，X≥1。α 为该阶对全部或部分不同惰性素数的 ln p 和除 D，ε,Y>0。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-159,160，8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 fibrekit 定义。
Proof location (section numbers of this report): NATIVE_CLIP.md §2 (M2)–(M3)
Most fragile step: 矩形须按 ξ,ζ 重新调边长，不足宽时要返回单轴的平凡界。
Numerical checks done (what, code location, result): code/native_clip.py 核 73105 个端差、6462 个长宽取整、103 颗真素数的 88 组离散样本。
What this does NOT show: 不能免去固定 κ 时的有序因子分解数。
Inputs still missing for the target: 高占用格对应的 α 下截断。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 以 α 和两个投影长度决定剪裁阈值。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-361
Lane / sub-task / target: A / heavy cosets / D-ARITH
Headline (one sentence): 对每颗非零素数标记少数高占用格后，所有低位上的剩余均值和完整标记费都可按真实阶对控制。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (M4) 的标记费≤512/(λ²Qt)，有标记必有 (M7) 的 α 下界；给定模 L 后对应固定 d 的条件均值和满足 (M8)，不标记时另有 (M9)。
Hypotheses / conditions (verbatim): 任取 parity 和固定非零 z_p。Q=q^ν 是 D 的 top 部，t 是两阶较短的 q 部，D=Qr，d|r。求和时固定 Q,t、轴次、d=(r,L)，q∤L，e^(n−1)<r≤R=e^n，n≥1，Q≤e^(40n)，ln p≥T₀>0。(M8) 取 λ=(ln p)e^−σ max(1,1/(αZ))，σ>0，T₀≥e^σ R/Q，(M9) 要求 p>(hg)^(2/3)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-360，COSETS (C1)，SHORT_DIRECTIONS (L6) 的平均定义。
Proof location (section numbers of this report): NATIVE_CLIP.md §3 (M4)–(M9)
Most fragile step: 陪集数是 AB，不能把模 d 的重复状态作互异格。对多种 d 同时取标记并仍要按真实事件计算条件概率。
Numerical checks done (what, code location, result): code/native_clip.py 对 46550 个非空投影及参数组合逐次验证，80 次有高占用，28056 个 d 分解验 (M7)。
What this does NOT show: 仍需跨素数、跨轮汇总。
Inputs still missing for the target: 高占用格的加权三次矩。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把同一阶对合并后按 κ 求和。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-362
Lane / sub-task / target: A / clipped union / D-ARITH
Headline (one sentence): 按阶比的三次矩给真实面板一条分四路的投影测试 (M10)。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 每个命中集可分成标记与其余两部，标记部分实际并费<2^−300，其余部分存在一轮新块条件并比例超 10^−8/β_q² 的实际概率<2^−300。
Hypotheses / conditions (verbatim): 固定任意 parity、非零 targets，所有历史新块密度≤2，p>(hg)^(2/3)。取 SHORT_DIRECTIONS §3 的 X<10a，n=a，b=ln n≥40，E=exp((ln b+12)n/(b−3ln b))，β_q=1+ceil lnlnq。ln p≥E min{R Q^−1/2 t^1/6,max(R/Q,min(C1,C2,C3,C4))}，各 C_i 如 NATIVE_CLIP (M10)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-350–352,360–361。
Proof location (section numbers of this report): NATIVE_CLIP.md §4 (M10)–(M14)
Most fragile step: 每阶对先把所有 d 的标记点按 (M5) 收费，(M3) 按每个有序阶比用一次，不能在不同 d 或不同 κ 的分解间漏项。
Numerical checks done (what, code location, result): code/native_clip.py 验 35739 个倍增幂组合及 ν=1 至 200，另见 P361。
What this does NOT show: 没有用这些实际概率替代 T 的 (9) 计费。
Inputs still missing for the target: 零目标和非零低高度余集。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 合并同一个历史过程。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-363
Lane / sub-task / target: A / residual / D-TAIL
Headline (one sentence): (M1) 与 (M10) 可同时从 (L14) 的普通组移出。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): S_clip ⇒ (N)，总费<0.99960489825914。
Hypotheses / conditions (verbatim): 对每个 c∈{0,1}² 和整数 N≥1，取 p>4·10^9，p≡3 mod4，300001<D_p≤N，在该类存在一个 z_p∈F_p 同时不通过 INDEX_FLOW §5 三项、TWO_INDEX (B17)、NEWTON_BOX (U13)、SHORT_DIRECTIONS (L11)、NATIVE_CLIP (M1) 和 (M10) 的全部素数，其真实阶对重数记 v_{c,N}。要求 𝒴(v_{c,N})+2∑_x L_{A4,*}(x)v_{c,N}(x)≤0.038818519988250877。核与一端和为 SHAPES (Y3)、WEIGHTED (W5)，(U13) 的 P_Λ 用完整同核素数集。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-353,359,362 及其所列有限证书。
Proof location (section numbers of this report): NATIVE_CLIP.md §5
Most fragile step: 普通组按存在坏目标收全颗，其余按实际固定目标分，只对未超支的新块部分强制。
Numerical checks done (what, code location, result): code/native_clip.py 的 merge 有理复核四项阈值和总价；有限部分重放见 RESERVE §2、SMOOTH §5.4。
What this does NOT show: 未证明假设或 T。
Inputs still missing for the target: S_clip。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 进一步控制混合阶及小 index 的非零纤维。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-364
Lane / sub-task / target: A / triangular frequencies / D-ARITH
Headline (one sentence): 所有足够长三角形上的例外行及其平移，落在一个维数只依赖精度的有理空间内，平移特征值只能是零或单位根。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): X2 的小矩阵秩总小于 R，d=d₀B^j,j≤R 可取到 d、Bd 同秩，U,V 交换且特征值如题。
Hypotheses / conditions (verbatim): X1，m≥1，J=10^22(2m)^3(1+ceil ln(2m))²，R=100mJ，L≥40mR，B=10^6 R^8 L，d₀=10(R+ceil exp(230m))，I≥3d₀ B^(R+1)。仅取 H11 的所有例外。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-348–349，HANKEL §1.1 的 Mahler 初等界。
Proof location (section numbers of this report): SHIFT_SPACE.md §1 (X1)–(X3)
Most fragile step: 平移后必须连同前缀秩一起稳定，方可对同一个有理算子作大次幂。
Numerical checks done (what, code location, result): code/shift_space.py 验 7 套参数、7 个 Mahler 常数和 288 次平移复合。
What this does NOT show: 尚未排除零特征值、未估实际基数。
Inputs still missing for the target: 整三角形上的精确表示。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 从零根取小系数特征向量，分别使用实近似和交换的 H6。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-365
Lane / sub-task / target: A / arithmetic shifts / D-ARITH
Headline (one sentence): 把整行排除的对数精度降到 10^5 ln L，并给出两实对数间距和短系数单位根重消式。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (X4) 两个轴序共用 J*=L^8；正整数 u,v 的 |u ln9−v ln25|≥exp(−10^20 ln²(2 max(2,u,v)))；有次数≤R^9、首尾±1、系数模≤1、同时被每个 (T^d−1)^R (1≤d≤2R²) 整除的整式。
Hypotheses / conditions (verbatim): (X4) L≥10^10，10^5 ln L≤H≤L，max_{0≤j≤J*}|⟨hB₁^j/A⟩|≤exp(−H/2)，(A,B₁)=(9^L,25^L) 或 (25^L,81^L)，h∈Z。(X6) 整数 R≥100。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-348,364。
Proof location (section numbers of this report): SHIFT_SPACE.md §2 (X4)–(X6)
Most fragile step: 实处的整子式需对误差列数分段，留下的解析列必须选择不同次数。Hankel 只需 (H7)，不可在本参数下使用旧的 H10。
Numerical checks done (what, code location, result): code/small_filter.py 验 249 实格非零子式、17400 处赋值、882 项消去和 152 个角位置等。
What this does NOT show: 没有据此排除单位根本身。
Inputs still missing for the target: 有限支撑上全部例外与整频率的精确认定。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把行标加长，令列秩先稳定，以 (X6) 的整系数排零特征值。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-366
Lane / sub-task / target: A / full triangular spectrum / D-ARITH
Headline (one sentence): H11 的全部例外频率在整个三角形上等于有理扭性行减一条实几何行。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 存在同一 n<L^10 维空间和交换可逆 U,V，谱全为单位根；z_h(r,j)=c(U^r(U^−2V)^j w_h)−b^j c(w_h)/a^r，对所有 h 和全部 C_I 成立，|c(w_h)|≤4(L^90+1)ρ。h≡−c(w_h) mod a^I，c 的分母均整除 G(ΩL)^n，Ω=lcm(1,…,2L^20)。
Hypotheses / conditions (verbatim): L≥10^10，10^5 ln L≤H≤L，ρ=exp(−H)/2，I≥L^120 ceil exp(10^23 ln² L)，L,I 整数，a=9^L,b=25^L，h 属 (H11)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-364–365。
Proof location (section numbers of this report): SHIFT_SPACE.md §3 (X7)–(X10)
Most fragile step: 先保留长行标使列秩稳定，另一方向取早期闭空间。用低系数乘式消掉非零谱后排零根。右上角须沿 j 作单独的无进位递推。
Numerical checks done (what, code location, result): code/shift_space.py 全查 I=14 的四套 (L,ρ)，16 个频率含 4 个周期二者。与 32 个模型合计 6784 格。另有 178 个零根小测试。
What this does NOT show: 有限维界并非有效 BCZ；未把 torsion 当成只有 1。
Inputs still missing for the target: 控制许多共同扭点与小系数关系的相互作用。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 将精确关系格短向量的正交补与表示空间相连。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-367
Lane / sub-task / target: A / dual exact relations / D-ARITH
Headline (one sentence): 短精确关系的有限高度整数消失条件可精确转入 (X8) 的扭点空间加一条求值行。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 记号见 DUAL_SPECTRUM §1。B₀≥32 N^1.5 e^H 的短格余维≤n+1；v 整、正交且 B₀≥1024 N^1.5 e^{2H}(1+‖v‖₂) 则 v∈𝓦+ℚy。反向 𝓑_{I−4R} 上 ≤e^H/2 的精确关系均在 𝓙，模 D_c 的关系改取 e^H/(16(M+1))。
Hypotheses / conditions (verbatim): (X7) L≥10^10，10^5 ln L≤H≤L，ρ=exp(−H)/2，I≥L^120 ceil exp(10^23 ln² L)。N=|𝓑_I|，短格一范数≤B₀。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-366，KUMMER (Z9) 后的一般格 Fourier 证明。
Proof location (section numbers of this report): DUAL_SPECTRUM.md §1 (X11)–(X13)
Most fragile step: 仅从维数不能推出实际包含。将整数行除以 k 近似，再把 k 倍余项单独识别为另一条小对偶行。
Numerical checks done (what, code location, result): code/dual_spectrum.py 核 7336 个一维距离、90 个三角行、81 套 Gaussian 诊断，修正诊断中初写的转置。
What this does NOT show: 还不能把单位根坐标当成新的素数幂成本。
Inputs still missing for the target: 投影前后的整数指数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用混合子式计特征式的 Mahler 量，核不同局部模拼合价格。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-368
Lane / sub-task / target: A / simultaneous annihilators / D-ARITH
Headline (one sentence): 连续分段的对偶逼近取消约束行本身的高度限制。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): B₀≥32N^(3/2)e^H 时所有正交于短精确关系的行同时属于扭性空间加真实求值行，适用于实、有理及复系数。
Hypotheses / conditions (verbatim): L≥10^10，10^5 ln L≤H≤L，ρ=exp(−H)/2，I≥L^120 ceil exp(10^23 ln² L)，L,I 为整数；取 (X7) 的同一三角频率空间。N=|𝓑_I|，关系的一范数≤B₀。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-367。
Proof location (section numbers of this report): DUAL_SPECTRUM.md §2.1 (X14)
Most fragile step: 各段两端取不同的近点后用同一对偶格的短差，不能只把张满解读成包含。
Numerical checks done (what, code location, result): code/dual_spectrum.py 核 n≤100 的步长端点及 P367 的任意倍数逼近样本。
What this does NOT show: 没有分离相邻谱的有限指数。
Inputs still missing for the target: 相邻谱之间的 gluing。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 核高度和同一原点的重复费用。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-369
Lane / sub-task / target: A / Mahler / D-ARITH
Headline (one sentence): 取乘法平移前后的混合整数子式可使 Mahler 上界除以平移长度。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): k ln𝔐(Q)≤h_E+r ln2，Q 为乘 X 的特征式清分母后的本原式。
Hypotheses / conditions (verbatim): 有理数域上 r>0 维交换含幺代数，E₀⊂E 为单项式有限表，E₀ 张满，k≥1 整数且 X^k E₀⊂E。以 E 张成的整格为基。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-364，JET_INDEX §1.2。
Proof location (section numbers of this report): DUAL_SPECTRUM.md §2.2 (X15)
Most fragile step: 从同一组列中混合提取各项，C 的指数未被重复使用。
Numerical checks done (what, code location, result): code/dual_spectrum.py 核 140 个混合展开式。
What this does NOT show: 没有由小 Mahler 直接认定任一有理矩阵只有单位根。
Inputs still missing for the target: 大重数空间的分离。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 结合有界行的多项式增长。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-370
Lane / sub-task / target: A / spectral heights / D-ARITH
Headline (one sentence): 同一扭性谱的重数给出超出单纯行数的对数费用。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): Hn/2+(ln I)/6 ∑θ(nθ^1.5−nθ)≤ln D₁，D₁=gcd_{F∈𝓙} |F(A)|，任意次数≤n 的子表 h_E≤ln D₁。
Hypotheses / conditions (verbatim): L≥10^10，10^5 ln L≤H≤L，ρ=exp(−H)/2，I≥L^120 ceil exp(10^23 ln² L)，L,I 为整数；取 (X7) 的同一三角频率空间。n=dim W>0，nθ 是联合广义特征空间维数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-355,366–367。
Proof location (section numbers of this report): DUAL_SPECTRUM.md §2.3 (X16)–(X17)
Most fragile step: 不按共同周期抽稀，只在不同谱的一条轴上用几何和。所有行共模一方向，非零子式只付一次分母。
Numerical checks done (what, code location, result): code/jet_gram.py 验 20298 个次数下界、9 个秩、36 个伸缩及 180 个子式整除。
What this does NOT show: 未证明 λ=o(L/H)。
Inputs still missing for the target: 不同单位根支撑总量。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用 J6 和近顶项分离给总量上界。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-371
Lane / sub-task / target: A / spectral index / D-ARITH
Headline (one sentence): 存在合格对数比纪录时，全部谱的指数与秩满足 λ<10^9 k、n<2·10^9 m k。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (X18)，λ=ln D₁/L，m=L/H。
Hypotheses / conditions (verbatim): L≥10^10，10^5 ln L≤H≤L，ρ=exp(−H)/2，I≥L^120 ceil exp(10^23 ln² L)，L,I 为整数；取 (X7) 的同一三角频率空间。要求整数 k 满足 10^4m≤k≤L/(1000 ln L) 且 ‖kα‖<‖iα‖ (1≤i<k)，α=ln9/ln25。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-355–356,370。
Proof location (section numbers of this report): DUAL_SPECTRUM.md §2.4 (X18)
Most fragile step: J6 只给 P 的好高度，保留未分解的 P，通过选定圆周相位的单变量代入控 C 距顶 s 级的系数。
Numerical checks done (what, code location, result): code/jet_gram.py 验 3564 个近顶层权差，四套参数的代数式。
What this does NOT show: 未宣称每个参数窗口都有纪录。
Inputs still missing for the target: 有效的次主项或真实指数限制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 核原点与相邻扭点共享的指数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-372
Lane / sub-task / target: A / primitive torsion projection / D-ARITH
Headline (one sentence): 原点消失强迫的相邻素数阶扭点已带相同尺度的整数拼合代价，不能直接当作新的求值整除。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): 整数谱投影的像指数恰为 p^B，B=∑_{0≤j<min(m,t)}(m−j)(t−j)。t=1 时每方向对数指数即 m ln p/(p−1)，另有全部 i 上模 1 相等的周期与多项式行。
Hypotheses / conditions (verbatim): 任一素数 p，m,t≥1，J₁=(X−1,Y−1)，J_p=(Φ_p(X),Y−1)，原始 Z[X,Y] 投影到 J₁^m 和 J_p^t 的两个商。序列取 m=(p−1)k，k≥1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-365 的素数阶不可约性论证。
Proof location (section numbers of this report): DUAL_SPECTRUM.md §3 (X19)–(X21)
Most fragile step: 同一格在两个局部上的投影均满，联合像却不是直积。按 Y−1 各层准确核算。
Numerical checks done (what, code location, result): code/dual_spectrum.py 验 200 个 Sylvester 块、5 对互素阶及 651 个迹。
What this does NOT show: 不排除额外算术方向、真实整除或 T。
Inputs still missing for the target: 须利用求值处特有信息。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在真实幂的同时平移中保留赋值方向。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-373
Lane / sub-task / target: A / D-TAIL / N-COND
Headline (one sentence): 给定任意固定活动表，真实条件核只需控制各处的首次活动费用及可求和的似然损失。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 任意有限独立参考块，全部前史依赖的基核密度≤2，M≥4，0<c≤1/4。乘积倾斜 (K2) 在中断前逐个删除终轮命中，原坏事件的并概率满足 (K3)。
Hypotheses / conditions (verbatim): 活动表在采样前指定，F 只依赖首次活动前及活动表内块。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 本卡自足。
Proof location (section numbers of this report): PRODUCT_KERNEL.md §1 (K1)–(K4)。
Most fragile step: 比较路径仍按完整表判断中断，删除相关因子只改乘积，不改参考核。
Numerical checks done (what, code location, result): code/product_kernel.py check，4982 个前史、19204 个归一化、181 次中断，含 1 次启动合格的后轮中断。
What this does NOT show: 未证真实全部素数在 (K3) 的启动费用可控。
Inputs still missing for the target: 真实周期的全局算术估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对不同开始轮的项按公共条件模数一次积分。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-374
Lane / sub-task / target: A / D-TAIL / N-COND
Headline (one sentence): 每颗素数可以任意指定一个完整素数幂并按实际低位收费，无须把它放到最后一轮。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 对任意有限惰性面板的任意一批事件，给定 (K5) 的直接或活动表参数，若各自满足 (K6)，则 (K2) 下全组并概率小于 2^-139。
Hypotheses / conditions (verbatim): 完整 CRT 升序，b=ln ceil(ln D)≥40，每个事件依赖两轴模 D。基核每步密度≤2(1−2c_q)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-321,350–352,373。
Proof location (section numbers of this report): PRODUCT_KERNEL.md §2 (K5)–(K9)。
Most fragile step: ℓ=q 且 Q>q² 仍按单参数，ℓ<q 且 Q>q² 才用两参数。不同低位表只按 d=(d₀,L) 共同条件化。
Numerical checks done (what, code location, result): code/product_kernel.py，29563 个活动组合，2060 个实际零格，10 组区间下端。
What this does NOT show: 不能假设每颗都达到 K6，未改变原 T。
Inputs still missing for the target: 尚需剩余混合阶的联合预算。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把完整非零目标和重格单列成可检查的阶门槛。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-375
Lane / sub-task / target: A / D-TAIL / D-ARITH
Headline (one sentence): 任意选择的整幂给出零线及三条非零全局测试，包含集中格单列。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (K5) 下通过 (K10) 的整批命中在同一 (K2) 过程中的并概率小于 2^-138，允许逐素数任取起点和模式。
Hypotheses / conditions (verbatim): P374 的面板、核与参数，四类各自任意固定 targets。非零 (i) 另需 p>(hg)^(2/3)，(ii)(iii) 无此要求。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-26,225,289,350,374。
Proof location (section numbers of this report): PRODUCT_KERNEL.md §3 (K10)–(K11)。
Most fragile step: 低位公因子只可按实际 d 约掉。所有标记都在完整解集上收费，剩余事件再过 (K6)。
Numerical checks done (what, code location, result): code/product_kernel.py arithmetic,linemass。49012 个约数，96860 个标记检查（2 个非空），2060 个零格。
What this does NOT show: 例子 h=g 且 Q 大只说明一个充分范围。
Inputs still missing for the target: 未过测试的无界余集。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 给出兼容强制删除和正部的判据。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-376
Lane / sub-task / target: A / D-TAIL / N-COND
Headline (one sentence): S_prod 足以推出 (N)，允许每颗另用任意整幂的启动测试且保留有限价格。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): 若 S_prod 成立，则每个有限面板每类每组固定 targets 有共同避点。费用严格小于 0.99960489825914。
Hypotheses / conditions (verbatim): 对每个 c∈{0,1}² 和整数 N≥1，取 p>4·10^9，p≡3 mod4，300001<D_p≤N，在该类存在一个 z_p∈F_p 同时不通过 INDEX_FLOW §5 三项、TWO_INDEX (B17)、NEWTON_BOX (U13)、SHORT_DIRECTIONS (L11)、NATIVE_CLIP (M1)、(M10) 和 PRODUCT_KERNEL (K10)（后者可任取 (K5) 的起点及模式） 的全部素数，其真实阶对重数记 v_{c,N}。要求 𝒴(v_{c,N})+2∑_x L_{A4,*}(x)v_{c,N}(x)≤0.038818519988250877。核与一端和为 SHAPES (Y3)、WEIGHTED (W5)，(U13) 的 P_Λ 用完整同核素数集。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 8f548b4f W4-R01-S1 §§2–6,10，P-NTAIL-04,209–215,263,327,330,363,373–375 及 P363 链。
Proof location (section numbers of this report): PRODUCT_KERNEL.md §4。
Most fragile step: 4350<q≤4·10^9 的轴向 2/q 和新增 3c 必须都扣掉。极大轮密度逐路径保留 (D6)。
Numerical checks done (what, code location, result): code/product_kernel.py merge，1212 个密度比较，第二段余量 182339/870000000000。有限表重放同 P04、P209–215。
What this does NOT show: S_prod 未证，也没有从它反推 T。
Inputs still missing for the target: 全部未通过阶对的真实二次费。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 研究预览独立槽位的多整幂并用，避免后续整幂小于起始幂的损失。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-377
Lane / sub-task / target: A / D-ARITH / D-TAIL
Headline (one sentence): 包括全部重数和异阶项的第 21 层原生商 Q₂₁ 精确为 1。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): k=21 的第二个交叉模数 gcd=1。由 (D4) 全 18 支得 Q₂₁=g₂₁=1、G₂₁=674858196724448440463426920083255515361992。
Hypotheses / conditions (verbatim): G_k=gcd(9^(3^k)−1,25^(3^k)−1)，Q_k=G_k/G_{k−1}，无素数截断。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-10,39,107,111–112,132,239,285,358；GMP。
Proof location (section numbers of this report): TOWER_DATA.md §§1–9，特别 §9.4。
Most fragile step: B₀ 与 T₀ 不同。模数和余数指纹不能替代大 gcd 重放。
Numerical checks done (what, code location, result): code/cross21.cpp 第 1 号 3863.75 秒，峰值 4755692 KiB。code/join21.py 四组 49、127、74、30 行均过，21 层 18 支齐全。
What this does NOT show: 未计算 22 及以后。惰性价格已由 P107 收完。
Inputs still missing for the target: 无界混合阶和三幂余层。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 以 antichain 整数分解核对两阶同时小而 lcm 未截断者。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-378
Lane / sub-task / target: A / D-TAIL / N-COND
Headline (one sentence): 先预览所有候选表再选定各块，也能用不同槽位的 U-statistic 保持旧余量。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (T1) 在每轮任意强制删除至多 10^-5 的槽位时成立。若 B_V≤.044，总费用加 2^-80 后仍小于 .99905124105948。
Hypotheses / conditions (verbatim): 任意有限面板补齐 O，任意类和预先固定 targets，各 q 独立抽 m_q≥10^9 个独立 Haar 双轴槽，q≤10^7 时 m_q≥10^60。条件密度相对均匀槽位。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 8f548b4f W4-R01-S1 §§4–5,9–10，P-NTAIL-04,263。
Proof location (section numbers of this report): TABLE_MATCH.md §1。
Most fragile step: 必须先移除所用低位支撑上的槽号密度，再对表平均。同标签对角也用两个不同槽位。
Numerical checks done (what, code location, result): code/table_match.py preview,budget，607500 张表，10 组有预览偏置，9 组拿掉密度会失败，1836 个阈值组合。
What this does NOT show: 不声称选中实值给定前史有同一逐步密度。不生成理论大表。
Inputs still missing for the target: 如何为实际事件同时给出小比例的删除集合。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用极大匹配并允许每个素数指定多个主动槽。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-379
Lane / sub-task / target: A / D-TAIL / N-COND
Headline (one sentence): 匹配中允许同槽主动与被动角色交错，重合预算对任意前缀和递减权均成立。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (T3) 两轴及 lcm 的乘积界、(T4) 递减权、(T5) 全表 gcd 例外均有效。删掉一个极大匹配的顶点就阻断所有命中。
Hypotheses / conditions (verbatim): 任意有限真实阶，非空主动集，超边用主动槽作顶点，完整组合定命中，表长 (T2)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-378 的全表模型，余为自足。
Proof location (section numbers of this report): TABLE_MATCH.md §2。
Most fragile step: 同槽至多一个主动使用者，但允许其它所有被动使用者，故必须按前缀总精度结算。
Numerical checks done (what, code location, result): code/table_match.py match，1158 条边、514 入匹配、600 排列元组，每个前缀均过，54 次单项反例。
What this does NOT show: 未控制匹配在一个素数上删掉的比例。
Inputs still missing for the target: 还需对真实高阶统计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 只看通过同一个中心的边，在标签排序后逆序积分。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-380
Lane / sub-task / target: A / D-TAIL / N-COND
Headline (one sentence): 同一真实面板中各素数可同时指定任意非空主动集，所有极大匹配的每轮删除比例有统一上界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 在 (T7) 的一组零线或 (T8) 的一组一般事件中，任一匹配在某个 q 使用超过 10^-6 m_q 个槽位的存在概率小于 2^-299。
Hypotheses / conditions (verbatim): 任意有限惰性面板，独立 Haar 表 (T2)(T9)，参数 (T6) 含 b≥40，每组一般事件共享非负轴权指数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-350,374,378,379。
Proof location (section numbers of this report): TABLE_MATCH.md §3。
Most fragile step: 元组按 n 排后调权不能逐标签声明放大，前缀及递减 η 缺一不可。重复槽只在确有此前重合时付款，q 始终不重合。
Numerical checks done (what, code location, result): code/table_match.py match,bounds 核 600 排列元组、九组尺度。
What this does NOT show: (T7)(T8) 仍是对真实阶和条件浓度的要求。
Inputs still missing for the target: 余集价格及全域的算术覆盖。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 代入零线、非零多陪集、完整命中和双轴重格。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-381
Lane / sub-task / target: A / D-TAIL / D-ARITH
Headline (one sentence): 匹配法可以全表同时使用各颗的多整幂起点和不同轴权，并可将高浓度格单列。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 零线 (T7)、非零 (T13)–(T15) 的实际并费小于 2^-290，合计强制删除每轮至多 9·10^-6 的槽位。
Hypotheses / conditions (verbatim): P380 同一有限面板，P378 的实际核，满足 (T2)(T6)(T9)，四类分别用全部固定 targets，各颗主动集非空，(T13) 需 p>(hg)^(2/3)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-26,225,289,350,375,378–380。
Proof location (section numbers of this report): TABLE_MATCH.md §4。
Most fragile step: 每个非零条件格的模数 a,b′ 可不同，标记须先取整组并，再对余下同一事件求条件上界。
Numerical checks done (what, code location, result): code/table_match.py prices，1722 个分解、17385 个异轴及 13776 个重格权，4938 个真实格组。
What this does NOT show: 没有穷尽所有周期。
Inputs still missing for the target: 未通过集合的费用。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 只保留预览法的单一充分输入。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-382
Lane / sub-task / target: A / D-TAIL / N-COND
Headline (one sentence): S_tab 保留旧原价并允许每颗分别指定多个主动素数幂。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): 若 S_tab 成立，则 (N) 成立，所有实际坏事件总并概率严格小于 .99905124105948。
Hypotheses / conditions (verbatim): 对每个 c∈{0,1}² 和整数 N≥1，取 p>4·10^9，p≡3 mod4，300001<D_p≤N，在该类存在一个 z_p∈F_p 不通过 TABLE_MATCH §4 的零线及非零测试（可任取非空主动集）的全部素数，其真实阶对重数记 v_{c,N}。要求 𝒴(v_{c,N})+2∑_x L_{A4,*}(x)v_{c,N}(x)≤0.038818519988250877。核与一端和为 SHAPES (Y3)、WEIGHTED (W5)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 8f548b4f W4-R01-S1 §§2–5,9–10，P-NTAIL-04,209–215,378–381。
Proof location (section numbers of this report): TABLE_MATCH.md §5。
Most fragile step: 先验表预览不能和其它真实 Haar 逐步核的删除直接叠加。
Numerical checks done (what, code location, result): code/table_match.py budget，另见 RESERVE §2、SMOOTH §5.4 的完整数值重放。
What this does NOT show: S_tab、(N)、T 均未因此证成。
Inputs still missing for the target: 剩余二次算术及与其它测试的共同核。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 尝试只对高段抽表，恢复真 Haar 与表的混合条件积分。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-383
Lane / sub-task / target: A / D-ARITH / D-TAIL
Headline (one sentence): 带重扭点集与真实双幂点可在至多 15⌈2Z⌉ 次上分离。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): Z²=∑s_P²。存在 F∈Z[X,Y]，在各扭点 P 的消失阶≥s_P，F(9^L,25^L)≠0，deg F≤15⌈2Z⌉。过该点的不可约 C 在扭点的平方重数和≤11(deg C)²。
Hypotheses / conditions (verbatim): L 正整数，扭点集合有限、非空、连同正重数在有理共轭下封闭。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-171,356,365 的 Sylvester 列和、低次代表及单位根共轭证明。
Proof location (section numbers of this report): TORSION_RANK.md §1 (Z1)–(Z2)。
Most fragile step: 用支撑差整格的映射后才做符号与平方变换，拉回用有限纤维和局部可逆。
Numerical checks done (what, code location, result): code/jordan_bound.py torsion，9999 个共轭幂、1999 个维数比较、96 组实际点秩检验。
What this does NOT show: 没有给该 F 的小高度。
Inputs still missing for the target: 对扭点重数的上限及有效整数高度。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用真实平移算子的两组 Krylov 子式控制 Z²。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-384
Lane / sub-task / target: A / D-ARITH / D-TAIL
Headline (one sentence): 两套整数 Krylov 基的伸缩控制全部联合谱点的最高消失阶平方和。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (Z3) 给 0.9nH+(ln I)/3 max(D_U,D_V)≤λL。若 Z² 是联合局部幂零指数平方和，则 Z²≤(24/ln I+2/H)λL。
Hypotheses / conditions (verbatim): SHIFT_SPACE (X7) 的实际平移数据，L≥10^10、10^5 ln L≤H≤L、I≥L^120 ceil(exp(10^23 ln² L))；λ=ln D₁/L。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-365–367,370。
Proof location (section numbers of this report): TORSION_RANK.md §2 (Z3)–(Z4)。
Most fragile step: 每一有理循环商取去每个特征值处一个最长块，伸缩须与全部根阶互素，不能假定局部齐次。
Numerical checks done (what, code location, result): code/jordan_bound.py dilation，630 个合格的行列式比，297 个不互素反例，6400 对长度。
What this does NOT show: 没有由波谱位置直接推出新的公因子。
Inputs still missing for the target: 需要把整数约束作用到更多真实幂点。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 合并 (Z1) 而不使用分离式的高度。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-385
Lane / sub-task / target: A / D-ARITH / D-TAIL
Headline (one sentence): (X7) 的总指数与谱秩现在不需任何指定区间中的对数比纪录分母。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (Z5) 给 λ≤552Z、λ<8·10⁶ L/min(H,ln I) 和 n<10⁷ L²/(H min(H,ln I))。
Hypotheses / conditions (verbatim): 与 P384 相同。零空间时取 Z=λ=0。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-355,366–368,370,383–384。
Proof location (section numbers of this report): TORSION_RANK.md §3。
Most fragile step: $E$ 只需 46n 次，先升满 (J2) 的 t=2 再用同模行上界。若使用 (X14) 仍须付支撑大小。
Numerical checks done (what, code location, result): code/jordan_bound.py 合计核带重分离、Krylov 伸缩及 552²·26=7922304。
What this does NOT show: 未给出 ln G(L)=o(L) 的有效证明。
Inputs still missing for the target: 需要避免仅由原点阶强迫且已支付 gluing 的重复谱。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查能否用不同根阶的投影导出额外的实高度或线性无关条件。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-386
Lane / sub-task / target: A / 任意模数的主动匹配 / N-COND
Headline (one sentence): 在同一匹配中可按每个模数和中心的总价计入任意额外幂次及重复标签。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 在 (O1)–(O4) 下，任意顶点不交匹配在某中心 q 用去超过 ξ_q m_q 个槽的概率小于 2^-300。每个确定面板可在该容量内删除槽位阻断全部命中，异常表及无表块另计。
Hypotheses / conditions (verbatim): 有限标签模奇数 M，b≥10^8−4，事件和参数预先固定，W 的每层非负且随 b 不减。无表块全被动，给定表后每个确定子集 J 的密度至多 2^|J|。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P378–380 的逐槽思想，P277 的奇素数倒数和。
Proof location (section numbers of this report): SLOT_OMEGA §§1–1.5
Most fragile step: (O5) 只在整串上成立，逆序积分后须保留全部重合层才可在 (O6) 中只付每槽的最高精度。
Numerical checks done (what, code location, result): code/slot_omega.py 检 70768 个元组，5316 个真实投影（636 个中心不在 D），(O7) 下端有向区间。
What this does NOT show: 没有对一般真实阶的 (O3) 给出上界，未证 T。
Inputs still missing for the target: 需证剩余标签能分配到可支付的模数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 求 W=Ω 时对各阶分布的显式推论。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-387
Lane / sub-task / target: A / 重复幂及选取主动集 / N-COND
Headline (one sentence): 小素数的附加幂可使用全部对数，大素数的重复幂只损失对数项，单个标签的最优主动集可排序求出。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): P386 全文可以 (O8) 代 Ω，单标签的最大最小负对数费用满足 (O10)，(O11) 下实际直接并概率 <2^-300。
Hypotheses / conditions (verbatim): (O1)–(O4) 的模数、抽样及参数条件，直接费另要求每个确定支撑边际上限为 2 的支撑大小次幂。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P378、P386。
Proof location (section numbers of this report): SLOT_OMEGA §§2–2.3
Most fragile step: 小素数处不得把实际幂次上限放至无穷。
Numerical checks done (what, code location, result): code/omega_profile.py 检 1275 个增量边界、2964 个真实投影实例及 7980 个选集，12 个严格内点。
What this does NOT show: (O10) 只优化单个标签。
Inputs still missing for the target: 需要尾部满足总价。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 由两种投影限制积分出临界区域。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-388
Lane / sub-task / target: A / 双投影费用 / N-COND
Headline (one sentence): 两项实数上界可在同一次匹配中按各自分布选截点，零目标允许以额外素因子为中心。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (O12)–(O13) 保证直接或某个上截主动集通过，特别包括 0≤γ≤α≤2 且 2αγ−γ²≤.99972。M=(p−1)/2 时可同 T7–T15 并用。
Hypotheses / conditions (verbatim): (O1) 的 b≥10^8−4，(O8)，W=ω，(O12) 对全部 d|M。容量结论用 (T2)、(T9) 和 (T1) 的原数值输入。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P378–382、P386–387、P336。
Proof location (section numbers of this report): SLOT_OMEGA §§3–3.2
Most fragile step: (O13) 的面积需扣掉低 t 和所有小幂，实际附加幂上的条件率也须检查。
Numerical checks done (what, code location, result): code/slot_omega.py 的 24000 个分布、5316 个真实投影及有向区间下端。
What this does NOT show: 未说明所有实际素数均能通过判别。
Inputs still missing for the target: 需要不满足者的算术控制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查 (O12) 在形式事件类的最佳主常数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-389
Lane / sub-task / target: A / 双投影参数的严格下侧 / N-COND
Headline (one sentence): 按各自截点排序后只需查缺完整最大素因子的约数，对 2αγ−γ²<1 给出有效的统一避点起点。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 末段主动集满足 (C2)。任意有限奇模数面板，每模数至多一个事件且满足 (C1)、(C3)，必有共同避点。
Hypotheses / conditions (verbatim): α≥γ≥0，Δ=1−2αγ+γ²>0，K=ceil(100/Δ)，每个 b≥(10^4 K(2+α))^4。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P386–388 及其初等 Euler 和估计。
Proof location (section numbers of this report): DUAL_COVER §§1–1.2
Most fragile step: 重合只落在被动素数，按截点重排后必须把余积的层权换成最大 b 才与原次序无关。
Numerical checks done (what, code location, result): code/dual_cover.py 验 24924 个元组，18520 个逆序出错，9 组参数下端。
What this does NOT show: 不假定真实素数满足给定双投影率，未证明 (N)。
Inputs still missing for the target: 需对超临界的真实事件加入算术。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 构造边界全覆盖。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-390
Lane / sub-task / target: A / 双投影参数的准确上侧 / N-COND
Headline (one sentence): 给定两个投影上限，临界曲线上已有任意远的形式全覆盖。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): α≥γ≥0，2αγ−γ²≥1 时，对每个 X≥3 有有限全分割，模数互异、无平方因子、所有素因子>X 且满足 (C1)，第二项甚至查全部 d|M。
Hypotheses / conditions (verbatim): 形式事件，两个投影率是仅有的概率约束。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P270、P389、P164 前的 ENDPOINT §3.1。
Proof location (section numbers of this report): DUAL_COVER §§2–2.4
Most fragile step: 准备段用 q² 个点，每层容量必须覆盖上一层，且实际模数与条数的对数在 k 误差内。
Numerical checks done (what, code location, result): code/dual_cover.py 三个小树 72 个投影、5113249 对互斥，code/sidon_cover.py 的 48 个端点。
What this does NOT show: 不是实际素数和固定目标的覆盖，不否定 T 或 (N)。
Inputs still missing for the target: 还需真正的算术限制排除临界配置。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 要求每条标签还满足双轴单射与全有序差不同。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-391
Lane / sub-task / target: A / 双投影形式反例加入格限制 / N-COND
Headline (one sentence): 临界覆盖仍可逐标签两轴单射且为 Sidon 集，并同时通过多格、双向重合及固定 index 数值限制。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): 在 P390 的全部结论下可另有 D=[h,g]|M、事件为模 h,g 的 P 点集的原像，满足 DUAL_COVER §3 的单射、Sidon、(C8)、(C9)、固定差界及同 m,r 计数。
Hypotheses / conditions (verbatim): 形式事件，允许 M 有未使用的素数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P390，比较 P225、P337、P340 的数值不等式，不依赖真实参数存在。
Proof location (section numbers of this report): DUAL_COVER §§3–3.4
Most fragile step: 奇偶差消除模 P 的歧义，随后用另一个素数模的平方差唯一确定有序点对。
Numerical checks done (what, code location, result): code/sidon_cover.py 核 90554 个差、2320 组投影、288181 个多格和、232 个公共条件、8932 个分割状态。
What this does NOT show: 未使 p°=2M+1 为素数或实现真实阶及相同目标的全部解。
Inputs still missing for the target: 需要超出上述限制的 9、25 算术。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 找大 gcd 强迫的额外代数结构。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-392
Lane / sub-task / target: A / 真双幂点的低高度关系 / D-ARITH
Headline (one sentence): 若非零整数式 F 在 (9^L,25^L) 消失，必有 L≤10^30 d³(h+d)ln²(2L)。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): L,d 为正整数，deg F≤d，h=ln‖F‖₁，满足 (F21)。
Hypotheses / conditions (verbatim): F 是非零整系数二元多项式。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P348 的一元 Mahler 上界及 TANGENT_FORM §1.1 的半格论证，本文重验矩形。
Proof location (section numbers of this report): POWER_RELATION §§1–1.5
Most fragile step: 当最高权有多个单项式时，用同一非零子式与不可约式取 resultant，再独立算 Taylor 误差列。
Numerical checks done (what, code location, result): code/power_relation.py 核 300 个逼近、90600 个权差、36 个子式、108 个共轭范数、144 组常数。
What this does NOT show: 不排除更高次的小高度关系，未控制任意 G(L)。
Inputs still missing for the target: 需把一般大 gcd 转化为上述度高区间内的关系。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 将短截断中的低秩关系直接带入 (F21)。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-393
Lane / sub-task / target: A / 有理截断弧 / D-ARITH
Headline (one sentence): 沿任意有理弧截到 l 项的饱和格高度至多 12(l/s)²h_s+7l²。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 支撑为总次数≤t，取前 t 个系数行，1≤l≤s/2 时有 (F25)。
Hypotheses / conditions (verbatim): s≥2，S=1+x，T=1+f(x)，f∈xQ[x]，坐标可交换。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P356 的饱和格与最大子式关系。
Proof location (section numbers of this report): POWER_RELATION §§2–2.3
Most fragile step: 各处消去旧主元后才能用系数的乘法放大，实处取一范数须补 j ln2。
Numerical checks done (what, code location, result): code/arc_power.py 核 186 个高度、156 个截断，含 78 个非平凡有限处因子。
What this does NOT show: 未推广到一般二维局部代数。
Inputs still missing for the target: 需将幂零部分组织成可截断分量。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 结合 P392 估计单一有理弧的指数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-394
Lane / sub-task / target: A / 单弧指数 / D-ARITH
Headline (one sentence): 在 (X7) 下若整个有理代数是一条有理弧，则 λ≤10^6 L^(3/5)。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 更一般 h_s≤ℋ，λL≤ℋ，s² ln I≤12ℋ 时 λ²≤10^6 ℋ/L^(2/5)，其中 D₁=gcd{|F(A)|: F(S,T)=0 mod x^s}，λ=ln D₁/L。
Hypotheses / conditions (verbatim): L≥10^10，ln I≥10^23 ln² L，s≥2，S=1+x,T=1+f(x), f∈xQ[x]，准交换两轴。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P392–393、P356、P370、P384。
Proof location (section numbers of this report): POWER_RELATION §3
Most fragile step: 将短关系取 ceil(s/l) 次幂才有原整除。反向证明 F(A)=0 后还须用 P392。
Numerical checks done (what, code location, result): code/arc_power.py 核 29700 个取幂整除及 18 组取整。
What this does NOT show: 一般谱未必为单弧，未给一般 gcd 的有效次线性界。
Inputs still missing for the target: 要对混合分量和较宽局部代数控制指数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 先算有理轨道拆分的格指数损失。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-395
Lane / sub-task / target: A / 双幂点对数逼近的清分母 / D-ARITH
Headline (one sentence): 对整数积分所用的最小公倍数给出自足上界 ψ(n)≤1.02n+4，n≥1000 可去掉 4。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (F28) 对所有正整数成立，ψ(n)=ln lcm(1,…,n)。
Hypotheses / conditions (verbatim): 仅用本篇列明的有向区间与有限整数验证。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P277 的区间运算实现，素数幂与阶乘恒等式自证。
Proof location (section numbers of this report): FIXED_LOGS §§1–1.2
Most fragile step: f 的下界需在已验范围外也有效，使用正系数之和，误差按单调上包络分部。
Numerical checks done (what, code location, result): code/power_psi.py，5023 项、1004600 处权、20000000 内素数和高次幂 4562 段，远端比值小于 1.019024，近端最大正差 <3.166。
What this does NOT show: 不单独控制真实阶的 gcd。
Inputs still missing for the target: 需要同时积分逼近及接回幂点的系数估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用四个 2、3、5 光滑端点做线性型。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-396
Lane / sub-task / target: A / 真实双底的显式间距 / D-ARITH
Headline (one sentence): 给出自足的 |h₂ ln2+h₃ ln3+h₅ ln5|>e^-1010 K^-16。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 非零整数三元组，K=max |h_i|，满足 (F30)。
Hypotheses / conditions (verbatim): h_i 可带符号，可有零系数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P395。
Proof location (section numbers of this report): FIXED_LOGS §§2–2.4
Most fragile step: 负幂端点由 P(720x) 的 content 控制，偶幂保证三个积分行的所有三阶子式同号。
Numerical checks done (what, code location, result): code/fixed_logs.py，119 个系数、6 个极值、n=2,4,6 的精确清分母及满秩。
What this does NOT show: 没有从实处间距直接推出 gcd 次线性。
Inputs still missing for the target: 需利用谱与实际 p-adic 整除。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 缩短 X7 的起始窗，改进 (F21)。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-397
Lane / sub-task / target: A / 双幂点 / D-ARITH
Headline (one sentence): 分母 k 大时从最高权面省 k，小时用三个固定底数间距，得到 48/17 次数指数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 整数 L,d≥1，非零整数式 F 总次数≤d，h=ln||F||₁，若 F(9^L,25^L)=0 则 L≤10^55 d^(48/17)(h+1)ln^(32/17)(2L)。
Hypotheses / conditions (verbatim): 无额外条件。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-392、395–396。
Proof location (section numbers of this report): FIXED_LOGS.md §3 (F34)–(F35)。
Most fragile step: 保留各因子的 e_i³，反设只须 N_i<L/10^12，r=0 先排除。
Numerical checks done (what, code location, result): code/polynomial_window.py 核 19607 组分拆、500 个真幂关系及常数。
What this does NOT show: 不直接界定每个共同素因子。
Inputs still missing for the target: 多条谱分支上的高度转移和无限尾预算。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用幂次窗降低短关系搜索所需系数上界。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-398
Lane / sub-task / target: A / 多幂点与有理弧 / D-ARITH
Headline (one sentence): 固定底数允许 L^215 的谱窗并在单一有理弧上给出 24/41 指数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (F36) 下 (X8)–(X14)、(X16)–(X17)、(Z3)–(Z5) 原式成立。I=L^215 时 (X14) 可取 B₀=e^(1.007H)。有理弧满足 (F37)，占全谱时 λ≤10^32 L^(24/41)ln^(8/41)(2L)。
Hypotheses / conditions (verbatim): L,I 整数，L≥10^10，10^5 ln L≤H≤L，I≥L^215，d*=L^95。对单独弧的 (F37) 假设 h_s≤ℋ，λL≤ℋ，s²ln I≤12ℋ。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-365–368、370、383–385、393–397。
Proof location (section numbers of this report): FIXED_LOGS.md §4 (F36)–(F37)。
Most fragile step: 利用 (F30) 给离散步长下限，再核移位及满秩长度。
Numerical checks done (what, code location, result): code/polynomial_window.py 六窗、36 组舍入，常数全过。
What this does NOT show: 不能视任意谱为有理弧直和。
Inputs still missing for the target: 混合谱高度与真实整除的独立处理。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 研究分离谱分量所付的整数指数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-399
Lane / sub-task / target: A / 非零目标和线性投影 / D-TAIL
Headline (one sentence): 把同目标多陪集常数 4 推广到任意两轴联合线性条件，排除 P391 的形式叶子。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): Γ≤(F_p^×)² 阶 N，m 个互异陪集中同一非零和的点数 E_i 总和 E≤m+4max((m²N)^(1/3),mN/p)，∑ E_i²≤2(1+4N/p)E+20√(NE)。P391 的叶子违反第一式。
Hypotheses / conditions (verbatim): p 素，m≥1，所有解的两坐标及同一目标均非零。实际应用用两阶完整乘积与任意子群，不替换为未经证明的截短环面。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-225、391。
Proof location (section numbers of this report): COUPLED_COSETS.md §1 (C10)–(C12)。
Most fragile step: 同一格内近竖直方向的各链初阶不重叠，a(B−lt) 还须计入行列式。
Numerical checks done (what, code location, result): code/coupled_cosets.py 10505 个小群、32 个大参数组和 24 项辅助式满秩。
What this does NOT show: 不处理零目标，不能由此排除一切形式覆盖。
Inputs still missing for the target: 把耦合条件带到逐轮费用并控制剩余算术。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 分离混合谱的整数位置损失以处理两阶同小。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-400
Lane / sub-task / target: A / 多幂点的整数格 / D-ARITH
Headline (one sentence): 有理 Galois 轨道全部拆开时，整数拼合总费只用两个 Jordan 量乘单次对数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): Galois 轨道分解两种指数的对数均≤(4w+4)(D_U+D_V)+4nw，w=ln(2n²)，D_A=∑ binom(块长,2)。
Hypotheses / conditions (verbatim): n≥1 维有理空间，U,V 为交换有理算子，全部根为单位根，任一在两算子下稳定的满格。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-365、383–384、395 的初等部分。
Proof location (section numbers of this report): SPECTRUM_GLUE.md §1 (G1)–(G3)。
Most fragile step: 两侧以共同有限商逐段计费，先分阶再分根。不能在有理块之间假定整直和。
Numerical checks done (what, code location, result): code/spectrum_glue.py 核 516 次 resultant、360 对重根、27600 组步数及 64 个双轴商的整格。
What this does NOT show: 尚不控制饱和高度变形后的全部短关系。
Inputs still missing for the target: 轨道分块的实处高度、与原真幂指数的连接。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把格取为整序列及模一线性相位序列。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-401
Lane / sub-task / target: A / 多幂点的轨道求值 / D-ARITH
Headline (one sentence): 全部有理轨道的真幂整除指数和、饱和行高和都可按整体 λL 结算。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (G4) 的 D|∏D_j*，0≤∑ln D_j*−ln D≤C<2.25λL，∑(h_j+.99H n_j−ln D_j*)₊≤2C，∑(h_j+.99H n_j)<5.5λL。
Hypotheses / conditions (verbatim): (F36) 的实际谱，n>0。每轨道可选不同的 0≤i,k≤L^200 的单项式子表，按各自饱和高度。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-355、356、366–367、370、384、398、400。
Proof location (section numbers of this report): SPECTRUM_GLUE.md §2 (G4)–(G5)。
Most fragile step: 模一相位格分量上取交与投影是两个不同的格。以大方格整性辨识并为每个轨道单独界行长。
Numerical checks done (what, code location, result): code/spectrum_glue.py 核 5400+384 个整除比较及所有数字常数。
What this does NOT show: 不能把乘积当等式，未证明 T 所需的 gcd 预算。
Inputs still missing for the target: 把非约化谱与真实幂的低次关系联系。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用一条共同低高度关系的高次幂压低谱秩。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-402
Lane / sub-task / target: A / 双幂点上的共同因子 / D-ARITH
Headline (one sentence): 从真幂关系提取因子时，只需付因子 Mahler 量，无须付原式次数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 整数 L,d≥1，0≠F∈Z[X,Y]，deg F≤d，F(9^L,25^L)=0 则 L≤10^55 d^(48/17)(h₀(F)+1)ln^(32/17)(2L)，h₀ 是双圆 ln|F| 的归一化平均。
Hypotheses / conditions (verbatim): 无额外假设。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-392、396–397。
Proof location (section numbers of this report): FIXED_LOGS.md §5 (F38)。
Most fragile step: 同权面 Mahler 的单项式代换，极端 x 用逐根乘积，不把 ∥F∥₁ 全部带到最后。
Numerical checks done (what, code location, result): code/mahler_reduction.py 核 120 个因子乘积和 240 个端点。
What this does NOT show: 不能在次数趋向无穷时忽略次数因子。
Inputs still missing for the target: 由大求值指数产生低次低 Mahler 的非零关系。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在收缩后的理想上使用 J6。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-403
Lane / sub-task / target: A / 消失式的高次幂 / D-ARITH
Headline (one sentence): 把整谱乘以一条低高度消失式的高次幂，秩和整数求值指数可同时控制。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): G(A)≠0，W′=G(S,T)^r W，则 D′|D|D′G(A)^r，h′_N≤h_{N+r deg G}+n′r ln∥G∥₁；若 G 过所有联合点，n′≤2(D_U+D_V)/r≤12λL/(r ln I)。
Hypotheses / conditions (verbatim): (F36) 的谱，G 非零二元整式，r≥1 整数，N≥0 整数。空谱取 D′=1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-355–356、367、384、398。
Proof location (section numbers of this report): SPECTRUM_POWER.md §1 (P20)–(P21)。
Most fragile step: 收缩环以乘 G^r 的像模计算，外幂只按像秩付费。
Numerical checks done (what, code location, result): code/spectrum_power.py 核 324 个像秩、972 次整除和 188 项高度。
What this does NOT show: G(A)=0 时不能从这条整除推出任何下界。
Inputs still missing for the target: 同时通过各点且高度小的 G 及其零求值分支。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把 J3 和 J6 用在收缩商上。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-404
Lane / sub-task / target: A / 混合扭点的整谱指数 / D-ARITH
Headline (one sentence): 不论广义特征空间的形状如何，真点指数可按不同扭点数和 L 的幂次控制。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (P22) λ≤10^21(bL)^(48/65)/(ln L)^(16/65)，b=ceil√m，m 是全部不同联合特征对的个数；亦适用于任意满足 (P23) 的 b。
Hypotheses / conditions (verbatim): (F36) 的实际谱。一般 b≥1 时需有非零整式 G 过所有联合点，deg G≤4b，ln∥G∥₁≤20 ln L。空谱直接取 λ=0。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-355–356、367、370、384–385、398、402–403。
Proof location (section numbers of this report): SPECTRUM_POWER.md §2 (P22)–(P25)。
Most fragile step: G(A)=0 与非零分开，J3 在像环取四阶，J6 恢复小 Mahler 因子。
Numerical checks done (what, code location, result): code/spectrum_power.py 的 constants 检查 199 个 m、600 个块和所有上界，商试验见 P403。
What this does NOT show: 不排除大 G(L) 的原点厚化，也未约束任意多的不同扭点。
Inputs still missing for the target: 大 gcd 向更高秩、更多点或独立真幂点的传递。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 考察同一批真点关系在不同幂、低位支撑上的兼容性。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-405
Lane / sub-task / target: A / 曲线奇点的分配 / D-ARITH
Headline (one sentence): 用各扭点上曲线重数和两算子的 Jordan 块长共同约束低次公因子。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (P26) d²≤max(4 M_C,46 Z_C²/k²)，Z_C=∑√(m_θ D_θ)，M_C=∑m_θ>0。在 P404 §2.3 分支得 λ≤10^30(M_C L)^(24/41)(ln L)^(8/41)。
Hypotheses / conditions (verbatim): E 为有限维有理空间，U,V 可逆、交换且根均为单位根。S=U^−1,T=U^−2 V。C 为 d 次有理不可约式，k≥16d；湮灭 (S,T) 的次数≤k 的式全被 C 整除，另有非零湮灭式次数≤k/16。推论取 (F36)、(P23)、λ²>10^10 bL、G(A)≠0 和 §2.3 的 W′、C。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-384、398、402–404。
Proof location (section numbers of this report): SPECTRUM_POWER.md §3 (P26)–(P28)。
Most fragile step: 秩下界不能直接假定两个算子有循环向量，改用第二算子的一参数变形。
Numerical checks done (what, code location, result): code/contact_degree.py 核 1076 个参数曲线商与 324 组不同深度，244 次两点被赋予不同消失阶。
What this does NOT show: 大重数分支和 λ 的平方根尺度仍在。结论只用真实底数和谱，无 targets 或历史分布的变换。
Inputs still missing for the target: 需要把过真点的高重奇点约束与实际素数相连。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把原生扭点的局部 jet 搬到真幂点。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-406
Lane / sub-task / target: A / 扭点局部方程的真幂提升 / D-ARITH
Headline (one sentence): 在每个原生扭点只给同一个局部整式的模幂关系，也可推出大素因子乘积的必要高重零。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (I22) 的严格式给 s ln q≤H+(k−1)L ln25。特别 ln q≥L/v、(I21)、(I25) 时 m>k/(16v)，对 F₀ 在相应扭点消失可取 m=ord_(9,25) F₀。
Hypotheses / conditions (verbatim): L≥1，取不同 p>5，D_p|L，1≤e_p≤min(v_p(9^{D_p}−1),v_p(25^{D_p}−1))，q=∏p^{e_p}。F 非零二元整式，F(u_p,v′_p)≡0 mod p^{se_p}。I22 取 k≥2、m=ord₀ F<s、R=n_k+n_{s−m}−n_s>0 和 H<LΔ_k。I26 取 v≥1 整数、k≥16v 且 min_{1≤i<k}∥i ln9/ln25∥≥1/(2k)，s=4vk，ln(4n_k)+s ln(Lk+s)+ln max(1,∥F_{<s}∥₁)≤L/(40kv²)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-357（纪录选择）；阶按 8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 fibrekit。
Proof location (section numbers of this report): INVERSE_JETS.md §§1–1.3 (I21)–(I26)。
Most fragile step: 整数截断中同时解 P,B，初阶阻止 P=0，允许各 p 在不同分支以及 p|L。
Numerical checks done (what, code location, result): code/inverse_jets.py 的 132 个截断系统，492 组模幂、1353 个整数核向量和 15 组大参数全过。
What this does NOT show: 尚未得到对每个 L 都有低重数短 F；没有改变零目标的整线或作条件投影。
Inputs still missing for the target: 排除所有短式在 (9,25) 同时高阶消失。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 从局部关系格的商高度或高阶传递去掉低重要求。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-407
Lane / sub-task / target: A / 完整长轴阶前缀 / D-TAIL
Headline (one sentence): 对素数不限上端，H≤100001 的整批惰性尾标签已全部包含于原有四十亿面板。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): 10^7<p，H≤100001 共 86 颗惰性素数，其中 43 颗 D>300001，最大 p=2094938071。原 (9) 共 122 项，10^18 B∈[33857650981270,33857650981271]。A_{4,*} 余集可加 H>100001。
Hypotheses / conditions (verbatim): p≡3 mod 4，H=max(ord_p 9,ord_p 25)，Y=10^7；schedule C，w̄=1/H，含对角和有序异素数两方向。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-223、208，fibrekit @8f548b4f0b8222cc48808a6609aefc6d57b082e7。
Proof location (section numbers of this report): ANTICHAIN.md §§1、3。
Most fragile step: 分裂因子单独剔除，符号组不同步取两阶的倍数，素因子重数不得当成事件重数。
Numerical checks done (what, code location, result): code/antichain.cpp 四支 GMP，code/antichain.py 对 code/receipts/anti*.csv 重做独立核对和费率。四支共 160 个不同大素因子，惰性 22+43+12+9。
What this does NOT show: 没有改变 A_{4,*} 原来的总价或门槛，全部截断独立于 targets 和前史。
Inputs still missing for the target: H>100001 的无限面板。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 集中处理高阶上的双底 gcd 及低次曲线。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-408
Lane / sub-task / target: A / 真幂点上的 gcd 与曲线重数 / D-ARITH
Headline (one sentence): 一条过整数点的低高度曲线在原点的相对重数，从两面逼近该点两坐标的归一化对数 gcd。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (C25) (m−dg)² ln V≤100 d³(h+ln(2d)+1)。特别对 C(9^L,25^L)=0，(C26) 用 (1,1) 的相对重数估计 ln gcd(9^L−1,25^L−1)/ln(25^L−1)。
Hypotheses / conditions (verbatim): 1≤U≤V 为整数，V>1，g=ln gcd(U,V)/ln V，f 是过 (U,V) 的有理不可约整数多项式，总次数 d，初阶 m=ord₀ f，h=ln∥f∥₁。C26 的 C 是本原有理不可约整式，L≥1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 一般式自足，C26 用 P-NTAIL-402 的因子高度。
Proof location (section numbers of this report): CURVE_MASS.md §§1–1.3 (C25)–(C28)。
Most fragile step: 上侧去原点因子再消元，下侧截断保持线性单射，抽屉排除 f 的倍数。
Numerical checks done (what, code location, result): code/curve_mass.py 各侧 15949 组参数、1425 个实例、105 个 Sylvester 行列式，3507 个截断。
What this does NOT show: 没有预设每个 L 存在足够低的 C，完整 gcd 含分裂和低阶部分。全程独立于 targets 和先前历史。
Inputs still missing for the target: 真实性和重数受控的短关系，或对缺这种关系的 L 另作处理。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把同一曲线及其开方分量用于真实阶的符号分解。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-409
Lane / sub-task / target: A / Kummer pullback / D-ARITH
Headline (one sentence): 小高度真幂点曲线的分量数同时受支撑行列式约束，拉回到各离散对数方向可读出子 gcd。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 在 (C29) 下，对整数矩阵 B 的单项式拉回若真点有有理原像，则绝对分量数 r 整除 gcd(|det B|,Δ)，唯一过真原像的整分量有总次数 D/r、对数 Mahler 量 h₀/r，核上重数和 |det B|m/r。得 (C31)–(C34)。
Hypotheses / conditions (verbatim): L 为正整数，C 为过 A=(9^L,25^L) 的本原整系数有理不可约式，d=deg C，2d(ln‖C‖₁+ln(2d))<ln(9^L)。B 非奇异，π_B(P)=A 有有理环面解 P。Δ 是任三不共线 Newton 顶点的绝对仿射行列式。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-408、383、402。
Proof location (section numbers of this report): CURVE_MASS.md §§2–2.2、3.1。
Most fragile step: 因子扭转的常数通过每一素数模约化确定，单方向时要先清全部单项式公因子。
Numerical checks done (what, code location, result): code/kummer_mass.py，101 个 L，2842 直线、215 线束，含 n=p 的准确式，三类分量乘积均通过。
What this does NOT show: 不能假设所有小 n 都不分裂，也未得到符合 (C29) 的曲线。
Inputs still missing for the target: 一般共同阶有大 gcd 时的低高度关系或无条件替代。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 从真点高阶整除推出一条满足约束的不可约式。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-410
Lane / sub-task / target: A / inert signs / D-ARITH
Headline (one sentence): 若真幂点曲线低且二次拉回不分裂，15 整除共同阶的惰性部分只能占约四分之一。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 令 L 奇，Q 为 gcd(9^L−1,25^L−1) 中 D_p 被 15 整除的惰性素数幂之积，g=ln gcd/ln(25^L−1)。则 ln Q/ln(25^L−1)≤r(g+E₀)/4+E(2d/r,h₀/r,5^L−1)/2，E 见 (C32) 前，r=1,2,4。
Hypotheses / conditions (verbatim): L 正奇，C 满足 (C29) 且为通过 (9^L,25^L) 的本原有理不可约整式，r 为 C(X²,Y²) 的绝对分量数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-408、409。
Proof location (section numbers of this report): CURVE_MASS.md §§3–3.1 (C35)–(C36)。
Most fragile step: p≡1 mod 4 的素数可以补任何一个符号，不得用平方性排掉它们。
Numerical checks done (what, code location, result): code/kummer_mass.py，至 200000 的 1001 个相应惰性素数全部通过，分裂四类皆有例。84 项代数曲线数值自检。
What this does NOT show: r=4 时不节省，不等同于无条件压低 T。
Inputs still missing for the target: 同时限制其余符号的来源或控制对应曲线的存在。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 研究相邻周期的共用真实分量。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-411
Lane / sub-task / target: A / saturated inverse jet / D-ARITH
Headline (one sentence): 双底高阶同余与初阶代价共同够小时，直接逼出唯一有界的真幂点曲线。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 在 (I26)–(I27) 下，截断理想 J 的 ≤128vm 次部分全过 A，≤64vm 次部分有过 A 的本原整不可约公因子 C，deg C≤16vm，h₀(C)≤200v²H。此两界内过 A 的本原有理不可约整式唯一到符号，绝对不可约，在 A 光滑，过 (1,1)。
Hypotheses / conditions (verbatim): L,v,m 正整数，s=512v²m，整数 q>1 满足 ln q≥L/v，κ≠0 整数。F∈Z[U,V] 原点初阶 m，w≥1，H=ln max(1,∑_{i+j<s}|Fij|w^(−i−j))+m(ln w+2+ln|κ|)，L≥10^5 v³mH。存在 u,z≡0 mod q 使 F(u,z)≡0 及 ((1+u)^κ,(1+z)^κ)≡(9^L,25^L) mod q^s。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-356、402、403、406、409。
Proof location (section numbers of this report): INVERSE_JETS.md §§2–2.3 (I26)–(I31)。
Most fragile step: 截断列可能降秩，需使用其自身的饱和整数行格。最低齐次部内容的整除损失已计入。
Numerical checks done (what, code location, result): code/jet_curve.py。756 个矩阵，490 次降秩，84 次升秩的非平凡整除，126 组参数。
What this does NOT show: 没有保证小高度插值得到低初阶，亦未排除异常曲线。
Inputs still missing for the target: 对所有相关周期强制 (I27) 或量化不能成立时的总预算。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把异常曲线的存在与邻近周期的共同零点和乘幂分量相比较。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-412
Lane / sub-task / target: A / neighbouring periods / D-ARITH
Headline (one sentence): 同一关系的多个真幂点同时限制每个邻近周期，非零轨按不同共轭计，真零轨共用一次求值。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 轨道 O 满足 m_O=0 时 c_O ln P_O≤|O|h，m_O>0 时 ∑m_O ln P_O≤ln|F(A^j)|。若 F 过 A 且不可约，3dh<L ln9，则 ∑_r(ln P_r−J₂(r)h)_+≤h+2dL ln25，其中 r=D_p/(D_p,L)，按完整 p^e 计。
Hypotheses / conditions (verbatim): L 正整数，A=(9^L,25^L)，F 非零整式，总次 d，h=ln‖F‖₁。有限不同惰性 p>5，1≤e_p≤min v_p(9^{D_p}−1),v_p(25^{D_p}−1)，K 为有限正整数集，所有 k∈K 满足 F(A^k)≡0 mod p^{e_p}。c_O 为 K 中模 r 不同单位数。正整数 j 与每个 r 互素且 F(A^j)≠0。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-48、83、399、411。
Proof location (section numbers of this report): NEIGHBOUR_MASS.md §§1、1.1、2.1 (N30)–(N33)。
Most fragile step: 相同轨道可对应多个 p，不同 k 落在同一共轭时只能收一次。
Numerical checks done (what, code location, result): code/neighbour_mass.py。1308 非零轨道、174 零轨道、66 次联合整除。
What this does NOT show: 普通高度与次数乘积约 L 时未超出插值平方和尺度。
Inputs still missing for the target: 得到低曲线或逼出相邻周期的共同异常。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在有许多相邻重周期时反向排除一条低曲线。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-413
Lane / sub-task / target: A / Mahler grid / D-ARITH
Headline (one sentence): 按两个扭点网格的准确公共点数控制所有重数修正，非零部分按 Mahler 量付费。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): ∑w_r ln P_r≤max w_r(h+2dL ln25)+∑w_r(r²(h₀+2d ln(1+ρ_r))+2dr ln2)+√2 d (∑z_r z_s gcd(r,s)²)^{1/2}，z_r=w_r ln(1/ρ_r)。
Hypotheses / conditions (verbatim): 沿 P412 定义 r,P_r,d,h，F 有理不可约且 F(A)=0、3dh<L ln9，h₀ 为对数 Mahler 量。有限奇 r 集，w_r≥0，0<ρ_r≤1/2。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-383、402、412。
Proof location (section numbers of this report): NEIGHBOUR_MASS.md §§2–2.1 (N34)。
Most fragile step: 必须从最低非零齐次部分离真零轨道，不能给含零项的乘积直接取对数作上界。
Numerical checks done (what, code location, result): code/neighbour_mass.py，42 网格、522 轨道、762 套权。
What this does NOT show: 未消除权内 d 项的所有损失。
Inputs still missing for the target: 与取初阶或共同斜率的约束配合，控制哪些高费邻域可能出现。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 尝试用低高度倍式降低同时多轨成本。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-414
Lane / sub-task / target: A / integer Taylor data / D-ARITH
Headline (one sentence): 带界的任意整数 Taylor 表能编码进一个低高度绝对不可约整式。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 总次 <s 且原点初阶 m 的 P 每系数绝对值 ≤B^m 时，存在绝对不可约整数式 C₀，sB<deg C₀≤2sB，‖C₀‖₁<2^{12s}，C₀(1+U,1+V)≡2P mod (U,V)^s。
Hypotheses / conditions (verbatim): B≥2、1≤m<s 均为整数，P∈Z[U,V]。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 本篇自足。
Proof location (section numbers of this report): JET_ENCODING.md §§1–1.2、2.2 (I32)。
Most fragile step: 在新坐标约束所有大商，强制模 2 单根后首一因子在有限域约化时不能掉次。
Numerical checks done (what, code location, result): code/jet_encoding.py，100 个系数表、36 个真点例。
What this does NOT show: 没有把指定局部表强制成小高度的真点精确关系。
Inputs still missing for the target: 真实双底关系对局部表的额外约束。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 查看低次商格高度中的对数容量。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-415
Lane / sub-task / target: A / local covolume obstruction / D-ARITH
Headline (one sentence): 即使有绝对不可约、真点高阶同余和多项式次数，也不能统一去掉 I29 在饱和体积中的对数。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): 对 (I33) 的 C₀，S=512v²m,N=64vm 的截断格秩 l≥3N²/8，饱和对数体积 ≥l M ln B。取 L=M²⌈ln M⌉ 时每秩至少 (m/5)ln(D/m)，但 ln‖C₀‖₁/m 有界，D≤L^{O_v(1)}。量词为存在这种 C₀。
Hypotheses / conditions (verbatim): 任意正整数 v,L，M≥8 整数，任意 q>1 整除 gcd(9^L−1,25^L−1)，s=1024v²M，B=2^{⌈10^5v²L/M²⌉}。不设 ln q≥L/v 或 C₀(A)=0。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-411、414。
Proof location (section numbers of this report): JET_ENCODING.md §§2–2.2 (I33)–(I34)。
Most fragile step: 共同齐次因子仍在低次截断中，饱和后必须证明整数商而不能仅数一个子格。
Numerical checks done (what, code location, result): code/jet_encoding.py，72 个体积检验，64 组参数均通过。
What this does NOT show: 不否定强 gcd 假设下的改进，未否定局部选因子，也没有反驳 T。
Inputs still missing for the target: 分离真正贡献于大素数乘积的局部分支。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 从初阶齐次部实际约束的素数幂着手。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-416
Lane / sub-task / target: A / D-ARITH / 加权重数
Headline (one sentence): 在同一射影高度下，全部加权 gcd 同时逼近 Newton 支撑函数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 任意排列及 0≤t≤1，−22√(dB/H)≤Λij(t)−ρij(t)≤12√(dB/H)，B=ln‖F‖₁+ln(2d)+1，Λ、ρ 如 (P1) 上式。
Hypotheses / conditions (verbatim): A 本原整三元，坐标非零，H=ln‖A‖∞>0，F 为有理不可约 d≥1 次齐次整式且 F(A)=0。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-408 (C27)–(C28) 的系数盒，已推广到射影输出。
Proof location (section numbers of this report): PROJECTIVE_CURVE.md §§1.1–1.4
Most fragile step: 两变量共同衰减处必须由第三坐标归一。消元要保留全部 k 个不同的根。
Numerical checks done (what, code location, result): code/projective_curve.py 核格点 2496、参数 2868 和射影式 12096 次，通过。
What this does NOT show: 只看全部素数的高度，不控制惰性或准确阶。不用 targets 或投影。
Inputs still missing for the target: 混合周期中形状受限的低曲线计数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 联立各个乘幂像上的支撑和重数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-417
Lane / sub-task / target: A / D-ARITH / 低曲线次数
Headline (one sentence): 以整数值插值行去掉次数高度不等式中 ln L 的损失。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (F39) 的两式，特别 L≤10^61 d^(32/11)(h₀(F)+1)。
Hypotheses / conditions (verbatim): L,d 为正整数，非零二元整式 F 次数≤d，F(9^L,25^L)=0，h₀ 为对数 Mahler 量。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-392,396,397,402，局部行变换已在文中证明。
Proof location (section numbers of this report): FIXED_LOGS.md §§6.1–6.2
Most fragile step: 有理乘子清分母后整系数，解析侧仍用原行。不能遗漏其它共轭的 eN ln N。
Numerical checks done (what, code location, result): code/factorial_rows.py 的 144 个行列式、192 组高度及 21 个阶乘积全过。
What this does NOT show: 不排除曲线存在。纯算术，不使用 targets 或投影。
Inputs still missing for the target: 多周期联立时小重数点的总误差。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用 r/d≤10^31 r√(d(h₀+1)/L) 统一吸收简单点。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-418
Lane / sub-task / target: A / D-ARITH / 原生幂像
Headline (one sentence): 同一斜率上的有理倍数用 Möbius 反演分组，所有斜率联合只有一份重数平方和。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (W2) 的上界 1−1/d，含权 1/βj，允许 r 偶及未约分 t/r。
Hypotheses / conditions (verbatim): L≥1 为整数，0≤T≤L/2，|(t/r)|≤T，r≥1,t 整数。F 是过 Q^L 的有理不可约整数式，次数 d，Mahler 对数 h₀。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-408,383,402,417。
Proof location (section numbers of this report): NATIVE_WINDOW.md §§1、3
Most fragile step: 准确筛选 D_{p^v}/(D_{p^v},bL−a)=j。曲线幂像需要计所有原像的重数。
Numerical checks done (what, code location, result): code/native_window.py 核 5678 组原生分解、45 个直线像和 198 组网格层。
What this does NOT show: 未给每个 D 的幂次节省，不假定低位或 targets 的分布。
Inputs still missing for the target: 无低曲线时的输入构造。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 强制作一个过幂点的因子。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-419
Lane / sub-task / target: A / D-ARITH / 非整倍数窗口
Headline (one sentence): 多斜率原生质量同时满足带显式截断线的 1+λ 平方和上界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): B≤10^-16(λL/(1+T))^(1/4)，∑_{r≥1, |t|≤rT, A_{rL−t}≥1000r/(λB)} A_{rL−t}²/β_(r,t)≤1+λ，A_M=ln P(M)/(M ln25)。
Hypotheses / conditions (verbatim): 0<λ≤1，T≥0，B,L 正整数。P(M) 计 D_p=M 的素数在 G(M) 中全部重数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-418，群环原生投影在文中证明。
Proof location (section numbers of this report): NATIVE_WINDOW.md §§2–3
Most fragile step: 不同 M 的互素性与 p^v 到 p^{vs} 的两次提升，截断边界的余量。
Numerical checks done (what, code location, result): code/native_window.py 核幂等 25、素数幂提升 5934、参数 180 组，未声称小例达到起点。
What this does NOT show: 同一格仍可能超支。无关于 targets、历史和投影的假设。
Inputs still missing for the target: 混合阶格内的线性质量或可替代判据。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 研究短轴谱与单位点初阶。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-420
Lane / sub-task / target: A / D-ARITH / 原生截断线
Headline (one sentence): 一般多斜率用 11/43 指数，零偏移奇倍数可按质量分层到对数除以 L。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (W8) 条件下 (W4) 成立。t=0 的奇 r 在 2000/(λB)≤A_{rL}/r≤1/X 时原生加权平方和≤4+λ，条件见 (W9)。
Hypotheses / conditions (verbatim): L,B 为正整数，0<λ≤1。一般层 T≥0，L≥10^63 λ^−1(1+T)B^(43/11)。零偏移层 X≥1 且 L≥10^4 λ^−1 B(1+B/X)ln(2B)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-83,417,419。
Proof location (section numbers of this report): NATIVE_WINDOW.md §4
Most fragile step: (R4) 只用于奇阶扭点。末步必须由非空性给 B 下界。
Numerical checks done (what, code location, result): code/window_bands.py 9489 个系数界、700 组取整、84 组高度、20 个迭代窗。
What this does NOT show: 只得平方和，不能控制同格重数。没有使用 targets 或投影。
Inputs still missing for the target: 非零目标的真实陪集高密度总计或单格稀疏性。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验同 H,f 多素数归一导数的秩。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-421
Lane / sub-task / target: A / D-ARITH / 非零目标单移位
Headline (one sentence): 在相同 f 次方的复点簇上，单移位归一导数具有线性秩下界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (J1) 限至 n 个点后复秩至少 nR/100。
Hypotheses / conditions (verbatim): H,f,A,B,R 正整数，AB≥R。n≤R/100 个互异复数 t 不等于 0,1，按 t^f 相同分簇，每簇至少 4A 个点。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足的多项式模首项消元、导数闭包和互补子式计数。
Proof location (section numbers of this report): CLUSTER_JETS.md §§1.1–1.3
Most fragile step: 先形成导数不变空间，再同时消首尾主元。只按一个方向消元不足以取两个端点。
Numerical checks done (what, code location, result): code/cluster_jets.py 小矩阵八个秩和 794，60 组参数。小矩阵未用 n≤R/100。
What this does NOT show: 特征零秩还没有给出有限域根数。只用于非零目标。
Inputs still missing for the target: 跨素数总质量。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用归一化的整数同余盒强制真实高密度命中。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-422
Lane / sub-task / target: A / D-ARITH / 非零目标总计
Headline (one sentence): 在同 H,f 的不同素数上，只用一组整数多项式来限制高密度陪集交点。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 在 (J4) 下，ρfU≤fB₀+3ℓ(10^12Hf/d+10RB₀)+τU+√(27fRB₀U)。
Hypotheses / conditions (verbatim): H,f,d,R 为正整数，H≥3，0<ρ≤1，τ≥32(d+1)，10^4 f≤R≤H，Hd²≤fR≤4Hd²，R³≥10^13H²d。不同素数均有 f,H|p−1，U=∑ln p≤4H，各自某 t_p,C_p 非零且 |T_p|≥ρf。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-421,402。
Proof location (section numbers of this report): CLUSTER_JETS.md §§2、3.2
Most fragile step: 长簇每步仅删共轭封闭的根。短簇升简根后只取最低非零系数。
Numerical checks done (what, code location, result): code/cluster_jets.py 30 个真实 syzygy、10544 个导数、63 个互素及 21 个同幂检查。
What this does NOT show: 没有合计不同阶，零目标不在此内。
Inputs still missing for the target: 同阶常数的幂节省与不同阶消耗。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 选择 R,d 并接上大 f 的一般交点估计。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-423
Lane / sub-task / target: A / D-ARITH / 非零目标幂节省
Headline (one sentence): 固定两群阶，非零目标高密度素数对数总和有显式幂节省，无需指定短群生成元。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (J8)，f≥H^(1/3+ε)，命中比例≥H^(−ε/100) 的素数总对数小于 H^(1−ε/100)。
Hypotheses / conditions (verbatim): 0<ε≤1/6，ln H≥10^5/ε²，f,H|p−1，素数互异且总对数≤4H。各自允许任一对陪集和任一非零目标。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-422,225。
Proof location (section numbers of this report): CLUSTER_JETS.md §3
Most fragile step: 在 f=H^(2/3) 附近核对 R/f 和预算，按 ρfU 作分母。只对剩余完整陪集使用。
Numerical checks done (what, code location, result): code/cluster_jets.py 12 组指数和 12 组起点常数，另见 P422。
What this does NOT show: 未控制小短群、零线或跨所有 H 的总和。任一历史上必须重取实际剩余阶。
Inputs still missing for the target: 短群或阶改变时的统一估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 寻找同一幂族能统一使用的交点上界。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-424
Lane / sub-task / target: A / D-ARITH / 奇阶除法点归约
Headline (one sentence): 同一角度的有理幂交数可由特征二形式弧初阶支付，除二项式外费用至多 70000 d²(1+ln d)²。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (O1) 全式，角度沿互素幂补齐，r≤72(1+ln d)² d⁴。
Hypotheses / conditions (verbatim): F 本原二元整式，总次 d≥1，全部绝对不可约分量的支撑差秩 2。s 既约分母奇，ξ,η 奇阶。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-383、SHIFT_SPACE §2.1 圆分域自足证明。
Proof location (section numbers of this report): ODD_CONTACT.md §§1.1–1.4
Most fragile step: 有理幂主根与扭转嵌入同时指定。正特征转移须先去公共因子，单条路径逐层最多取一项。
Numerical checks done (what, code location, result): code/odd_contact.py 核 21 条链、21525 个点、31224 次二项式初阶及 100 个实际幂点例。
What this does NOT show: 尚未处理模 2 的二项式分量。与 targets 无关。
Inputs still missing for the target: 二项式方向的高重数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按有理中心树和整数值算子分两段。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-425
Lane / sub-task / target: A / D-ARITH / 二项式方向
Headline (one sentence): 中心可随分支移动的两分球计数，费用与最长单支的深度无关。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): ∑ min(s,J)≤6Ds(1+log₂s)，初始 s=0 时取零。对每个 U−ω 方向得 (O4)。
Hypotheses / conditions (verbatim): P(x,Z) 对 x 在有理 2 进闭球上收敛，Z 次数≤D，球内每个有理 c 有 P(c,Z) 非零。参数单位模 2 互异。s 为原球 Gauss 最大末下标。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-424 的环及角度。
Proof location (section numbers of this report): ODD_CONTACT.md §§2.1–2.2
Most fragile step: 所有实半径的跳长先合计，破坏两个端点之一的特化另付，只有有理侧球递归。
Numerical checks done (what, code location, result): code/odd_contact.py 的 tree 核 12458 个球，6217 个正末下标，97 次两支同正。
What this does NOT show: 未处理 J 远大于 m 的角度。与 targets 和投影无关。
Inputs still missing for the target: 二项式沿弧初阶可大。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用整数值滤子和归一化对数微分算子消化高重数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-426
Lane / sub-task / target: A / D-ARITH / 高接触角
Headline (one sentence): 归一化对数微分算子把高接触角数降为与接触阶成反比。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (O5)，每线 J(P)≥J 的角数≤32 Dm/J。
Hypotheses / conditions (verbatim): 同 ODD_CONTACT §§1–2，U−ω 在模 2 重 m，V 次 D，128m≤J≤m·2^v₂(u)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-424,425。
Proof location (section numbers of this report): ODD_CONTACT.md §§3.1–3.3
Most fragile step: 用二项式滤子分指数类，首一化前后须保留常项与半径 1/2 范数的严格差。
Numerical checks done (what, code location, result): code/odd_contact.py 的 saturation 含 12 张指定多根曲线、96 组滤子和 3847 个根。
What this does NOT show: 局部实测的整数 β 不取代实际 α。纯算术，与 targets 无关。
Inputs still missing for the target: 与其余方向合计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按 m 及 J 分箱。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-427
Lane / sub-task / target: A / D-ARITH / 奇阶除法闭包
Headline (one sentence): 所有奇分母幂点及奇阶角的总交数有 80000 d²(1+ln d)² 的有效上界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (O7) 对 (s,ξ,η) 计数，s 的分母为奇数，ξ,η 的阶为奇数。
Hypotheses / conditions (verbatim): F 本原整数多项式，次数 d≥1，所有绝对不可约因子的支撑差均为秩 2。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-424,425,426。
Proof location (section numbers of this report): ODD_CONTACT.md §4
Most fragile step: 分开特征零和模 2 二项式分量，后者允许且须收费，前者不能直接计。
Numerical checks done (what, code location, result): code/odd_contact.py 各项均通过，含 100 个真实幂点例和两个方向的人工压力测试。
What this does NOT show: 尚未将交数换成准确阶素数的质量。无 targets 或投影假设。
Inputs still missing for the target: 从真实模素数幂整除迫使曲线经过轨道。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用低高度关系的共轭范数逼出全部大轨道。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-428
Lane / sub-task / target: A / D-ARITH / 子球损失
Headline (one sentence): 二叉球树的全部节点损失恰等于初始次数，根数估计可去对数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (O8) 同 (O3) 的左侧≤4Ds。
Hypotheses / conditions (verbatim): P-NTAIL-425 的全部球树条件不变。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-425。
Proof location (section numbers of this report): ODD_CONTACT.md §5
Most fragile step: 只在原树上计算特化次数，叶子的特化末下标允许正值。
Numerical checks done (what, code location, result): code/odd_contact.py 12458 个球，24 例根球次数及损失均合计 143。
What this does NOT show: 未改变高重数滤子的对数。与 targets 无关。
Inputs still missing for the target: 继续合并不可约分量。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把重复转移的费用分到真正不同的分量之间。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-429
Lane / sub-task / target: A / D-ARITH / 同时计所有分量
Headline (one sentence): 奇阶有理幂闭包总交数只需一次对数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (O9) 总交数≤60000d²(1+ln d)，(O1) 的右端可取 56000d²(1+ln d)。
Hypotheses / conditions (verbatim): F 本原整数多项式，总次 d≥1，全部绝对不可约分量的支撑差秩 2，s 为奇分母有理数，两角都为奇阶。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-424–427。
Proof location (section numbers of this report): ODD_CONTACT.md §6
Most fragile step: 按最近未衔接入口拆分质量，逐边比例相乘。不同素数的旋转类必须在同一有限商群的不同主分量上看。
Numerical checks done (what, code location, result): code/odd_charge.py 核 12 个熵不等式、28 组转移及至 16384 的素数积。
What this does NOT show: 仍未把个数转为每个 p 价格。无关于 targets 的假设。
Inputs still missing for the target: 给真点与角度准确模素数幂的接合。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 建立有限面板全部大轨道的计数上界。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-430
Lane / sub-task / target: A / D-ARITH / 角轨道质量
Headline (one sentence): 真幂点的短关系在全部高质量奇阶轨道上同时消失，给出统一的弱平方估计。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (R2)，∑ eΩ≤11000000(1+ln(13/u))/u²，s=0 时≤360/u²。
Hypotheses / conditions (verbatim): H=L ln25，L 正整数，64ln(2H)/H≤u≤1。互不交的 (R1) 轨道，|s|≤u²H/256，qΩ 互素并与15互素，ln qΩ≥u eΩ H，逐素数幂有 §1 的模提升。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-429,402,383。
Proof location (section numbers of this report): ORBIT_POOL.md §§1.1–1.3
Most fragile step: 零范数按整个有理共轭轨道处理。二项式不可算交数，单独用 B_*(A) 非零整除。
Numerical checks done (what, code location, result): code/orbit_pool.py 核 4244 个真实模素数、684 个提升、140 个行列式和 26 组盒参数。
What this does NOT show: 没有小轨道统一一阶界。无 targets 或投影假定。
Inputs still missing for the target: 不同阶的精确接合。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按模下的联合方向分配素数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-431
Lane / sub-task / target: A / D-ARITH / 混合窗口
Headline (one sentence): 同一整数基准 L 上允许各个不同偏移按各自尺度截断原生质量。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (R3) 及逐轨道加强，偏移项用 16√(|t|/(rH))，底线 64ln(2H)/H。
Hypotheses / conditions (verbatim): L 正整数，H=L ln25，底线≤1，r 正奇数，t 整数且 |t|≤rH/256，M=rL−t 两两不同或先互素分拆。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-430,418。
Proof location (section numbers of this report): ORBIT_POOL.md §§2.1–2.2
Most fragile step: 角度按 b 次幂后准确 j 阶筛选，同一素数幂不可重复。
Numerical checks done (what, code location, result): code/orbit_pool.py 核 200 个总大小，12212 个角轨道及 P430 的真值。
What this does NOT show: 尚不满足 T 的同格权。对所有 targets 与历史均为算术结论。
Inputs still missing for the target: 将平方和提升到覆盖所需的量级。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 回到每个幂点单独的大 gcd 情形。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-432
Lane / sub-task / target: A / D-ARITH / Gram 体积
Headline (one sentence): 每个不可约整式都有次数至多三倍、对数一范数受 Mahler 对数加次数对数控制的整数倍式。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (G1)，h≤110K，m³≤6·10^5 u² K，K=h₀(C)+ln(2u)，m 是所得倍式在 (1,1) 的初阶。
Hypotheses / conditions (verbatim): C 有理不可约二元整数多项式，次数 u≥1，不是坐标因子。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-402 单位圆积分。
Proof location (section numbers of this report): GRAM_MULTIPLE.md §§1.1–1.4
Most fragile step: 先以补列的满秩子式比较体积，后在圆上积分平均判别式；不能任取一个特化值。
Numerical checks done (what, code location, result): code/gram_multiple.py 29 个方盒、116 次特化、1510 个互补子式及 35 个真点例。
What this does NOT show: 没有直接控制原多项式的一范数。与 targets 无关。
Inputs still missing for the target: 过真点时的幂指数约束。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用 I27 及 resultant 压缩次数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-433
Lane / sub-task / target: A / D-ARITH / 大 gcd 的低曲线排除
Headline (one sentence): 当 ln gcd≥L^0.9995 时，次数 L^0.54、Mahler 对数 L^0.2545 的盒内没有过真点的非零关系。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (G3) 全式，排除任意方向的二元整数关系。
Hypotheses / conditions (verbatim): L,v 为正整数，ln L≥10^6，v≤L^(1/2000)，ln gcd(9^L−1,25^L−1)≥L/v。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-432,411,408,417,402。
Proof location (section numbers of this report): GRAM_MULTIPLE.md §§2.1–2.3
Most fragile step: 用倍式初阶上界触发 I27，先排除 C 与 C′ 不同再使用 C26。
Numerical checks done (what, code location, result): code/gram_multiple.py 核端点在内 12 组幂指数，另见 P432。
What this does NOT show: 未构造这样的低关系，未证 gcd 的幂节省。与 targets 及历史无关。
Inputs still missing for the target: 无低曲线时的实质算术输入。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查长短两轴不同窗的全部短关系。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-434
Lane / sub-task / target: A / 短轴矩阵 / D-ARITH
Headline (one sentence): 长方形内的精确格有一个满秩的短行矩阵，行列式只含真幂的一次因子。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): RECT_SPECTRUM (S4)，精确行系数一范数≤exp(h/8)，矩阵 Y 次<W′，ln W′≤6000(d/h)ℓ²，行列式非零且一范数<b²。
Hypotheses / conditions (verbatim): A=(9^L,25^L)，整数 L，ℓ=ln L≥10^6，h=L^.499，d=ceil(L^.746)，无过 A 的本原有理不可约 C 同时满足 deg C≤1001L/h 和 h₀(C)≤60L/d。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-433 给假设的一项充分条件，主体自证。
Proof location (section numbers of this report): RECT_SPECTRUM.md §1
Most fragile step: 大窗的最优子格须同时含小窗平移且有合格基，才能用单通道体积下界。
Numerical checks done (what, code location, result): code/short_axis_spectrum.py 48 个小矩阵、84 个窗口通过。
What this does NOT show: 不假设 targets 或先前历史，未证大 gcd 不存在。
Inputs still missing for the target: 单位根方向的维数与高度。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把小对偶向量分解成真幂和扭点。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-435
Lane / sub-task / target: A / 矩形延拓 / D-ARITH
Headline (one sentence): 短关系共同消失的所有低阶矩在小维单位根谱中。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 在 (S1)–(S2) 下存在有理双向谱 V，维数≤32dL/h，具有 (S8) 的小基。任一与全部短行正交的逐通道次数<D/8 的有理时间多项式都属于 V。
Hypotheses / conditions (verbatim): P-NTAIL-434 的假设，另 D 为正整数，10^12(d/h)ℓ^6≤ln D≤h/100。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-434，DUAL_SPECTRUM.md (X12)，SHIFT_SPACE.md §1.2 的整式间隔与本原 resultant。
Proof location (section numbers of this report): RECT_SPECTRUM.md §2
Most fragile step: 沿整条实线分段用小对偶步长，消掉真幂后要保留单个循环分母。
Numerical checks done (what, code location, result): code/short_axis_spectrum.py 120 个递推式、51 个小窗指数检验通过。
What this does NOT show: 未分离极高重数的单个特征根，未用 targets 及投影。
Inputs still missing for the target: 逐块谱的上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 考察 S−ξ 的余核格。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-436
Lane / sub-task / target: A / 短轴谱的初阶 / D-ARITH
Headline (one sentence): 长方形中存在初阶≤5√(L/t) 的短精确关系。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): RECT_SPECTRUM (S3)、(S11)、(S14)，F 遍历 X 次<d、Y 次<D、ln‖F‖₁≤h、F(A)=0 的整式，F(X,1) 秩≥d−20L/h，非零 F 最小初阶≤5√(L/t)。
Hypotheses / conditions (verbatim): A=(9^L,25^L)，整数 L,D，ℓ=ln L≥10^6，h=L^.499，d=ceil(L^.746)，10^12(d/h)ℓ^6≤t=ln D≤h/100，无过 A 的本原有理不可约 C 同时满足 deg C≤1001L/h 和 h₀(C)≤60L/d。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-434、435，SHIFT_SPACE.md §2.1。P-NTAIL-433 给大 gcd 时应用。
Proof location (section numbers of this report): RECT_SPECTRUM.md §3
Most fragile step: 商格上模整小基的像只付单个 Norm(b−ξ)，长时间域的不同单位根块须作近正交估计。
Numerical checks done (what, code location, result): code/short_axis_spectrum.py 25 个单块、10 组参数边界通过。
What this does NOT show: 不满足 (I27) 所需常数和 v 损失，无 P-z0、P-proj 或历史限制。
Inputs still missing for the target: 使 m²t 比 L 有足够的幂节省或新转化。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 利用真 3,5 幂和非整有理轨道。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-437
Lane / sub-task / target: A / 对数齐次商 / D-ARITH
Headline (one sentence): 对数坐标齐次的有限商有次数≤2ceil(4√n) 的低次非消失见证。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): LOG_DILATION (D1)–(D3)，n 是有限商维数，适用于任意截断阶和任意重数。
Hypotheses / conditions (verbatim): R=ℚ[X,Y]，I 为含 (X−1,Y−1)^s 的真理想，s≥1，模截断在 X=exp U,Y=exp V 下齐次。A 为均大于 1、乘法独立的正整数对。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): JET_INDEX.md §2.1 (J6) 的低次代表，其余自证。
Proof location (section numbers of this report): LOG_DILATION.md §1
Most fragile step: 泛参数交的余维损失，用前面所有因子乘积给上界。
Numerical checks done (what, code location, result): code/log_dilation.py 720 对、288 个交余维、64 个增长量、20000 个 n 的整数界。
What this does NOT show: 普通非齐次理想可能仍含低曲线，未得 T。不涉及 targets 或任何先前历史。
Inputs still missing for the target: 对数坐标下低高度的共同同余。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 将 (D1) 用于所有共同切向关系。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-438
Lane / sub-task / target: A / 共同切向精度 / D-ARITH
Headline (one sentence): 低高度区间共同切向同余的最大精度上界从次数二次降为一次。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (D4) 给 G_s(P)/s≤sH/2+2ds ln(12s)+33L√(d/s)。若各 p^e∥q 处 p^{se}∣P(α_p,β_p) 且 g≥2s(H+4d ln(12s))，则 s≤1936d/(g/L)²。
Hypotheses / conditions (verbatim): L,s 正整数，a=9^L,b=25^L，q>1 整除 gcd(a−1,b−1)，g=ln q。每个 p^e∥q 有非负整数 α_p,β_p,c_p，c_p≡1 mod p^e，a≡c_p^α_p,b≡c_p^β_p mod p^{se}。P 是非零整系数齐次式，1≤d=deg P<s，H=ln‖P‖₁。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-437，JET_INDEX.md (J5)，P-NTAIL-354 给比较基准。
Proof location (section numbers of this report): LOG_DILATION.md §2
Most fragile step: 整数矩的阶乘损失须在每个 p 的二项式展开中分别补回。
Numerical checks done (what, code location, result): code/log_dilation.py 45 个式子、135 个窗口、705 个整数核向量，35 次降秩均通过。
What this does NOT show: 每素数各一条关系不足，无 targets 或投影条件。
Inputs still missing for the target: 原生高精度共同切向关系的来源。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 推广到多中心齐次理想并检查获得额外共同精度的可能。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-439
Lane / sub-task / target: A / 多中心非消失 / D-ARITH
Headline (one sentence): 在奇扭点和有理幂轨道的任意对数齐次理想上可用总长度给低次非消失见证。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): LOG_DILATION §3 取 K=3+2J，次数≤2ceil(2√(Kn))，含奇阶扭点和纯实幂 J=2，有理奇分母幂及奇扭转 J=60002(1+ln(2n))。
Hypotheses / conditions (verbatim): (D7) 为非空有限中心集上的有理商，局部对数齐次，总长 n≥1。A 为中心以外乘法独立且均>1 的整数对，过 A 次数 u≤√n 的有理不可约式若过任一中心则支撑差秩 2，所有中心初阶和≤Ju²，J≥1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-437，第三例用 P-NTAIL-429。
Proof location (section numbers of this report): LOG_DILATION.md §3
Most fragile step: (D11) 只取泛参数。曲率与 Euler 式进局部范数，奇点处仍然成立。
Numerical checks done (what, code location, result): code/dilation_centres.py 12 个局部模型含 6 个奇点、60 个伸缩、72 个范数，已记录 −1 比值的两个例外。
What this does NOT show: 没有预先固定任意比值的交数结论，不涉及 targets 或历史。
Inputs still missing for the target: 不同方向、不同原生阶的共同精度。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用有理投影把 (D4) 汇总到多中心。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-440
Lane / sub-task / target: A / 真实角轨道的切向 / D-ARITH
Headline (one sentence): 有理幂轨道的整阶射影方向可按实际同余精度合计。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): LOG_DILATION (D13)；每轨道可选本原齐次式 P_Ω，实际精度按各 p 处的 min(vs,v_p P_Ω)ln p 求和，秩成本 e_Ω(sD_Ω−D_Ω(D_Ω−1)/2)。
Hypotheses / conditions (verbatim): A=(9^L,25^L)，正整数 L。轨道为 (R1)，非空有限不交，a/b≠L。q_Ω 两两互素且各自与 30bj 互素，A 在各 p^v∥q_Ω 满足 (R1)，Z 模 p 阶 j。s≥1 为整数，P_Ω 本原且齐次次数 1≤D_Ω<s，或不选而令 D_Ω=s。α_p、β_p 按 §4 的主单位提升取。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-438、439，P-NTAIL-430。
Proof location (section numbers of this report): LOG_DILATION.md §4
Most fragile step: 投影选定的有理行模 p 不一定单射，整除必须返回整块。
Numerical checks done (what, code location, result): code/dilation_centres.py 12 个提升系统、25 个整数核向量，另见 ORBIT_POOL §1.3。
What this does NOT show: 未允许 p∣b 的额外提升，未提供所有轨道上的公共关系。纯算术、不依赖 targets。
Inputs still missing for the target: 来自原生阶的额外切向精度或普通 jet 的范围提升。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 利用低次部分的余维差和第二张短表压低高度项。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-441
Lane / sub-task / target: A / 短区间完整 gcd / D-ARITH
Headline (one sentence): 任意 k 个指数在长度 T 的短窗内满足全 gcd 平方和界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): SHORT_GCD (A1)，∥(ln G(r)/(L ln25))_{r∈E}∥₂≤13(1+15kT/L)，T≤√L/10 时 <15。
Hypotheses / conditions (verbatim): 1≤T≤L 为整数，E 为 {L−T+1,…,L} 大小 k≥1 的任意子集，G(r)=gcd(9^r−1,25^r−1)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-273 的乘积整除，P-NTAIL-439 的纯实中心版。
Proof location (section numbers of this report): SHORT_GCD.md §1
Most fragile step: 同一素数的重复贡献按共同根曲线相加，不能仅用 CRT 取乘积。
Numerical checks done (what, code location, result): code/short_gcd_windows.py 144 个表、640 个整数核向量、25757 个子集和及 10025 个常数检验。
What this does NOT show: 未给单个异常格上的人数幂节省，无额外 targets 及历史条件。
Inputs still missing for the target: 同阶集中和跨约数预算。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 取一次重数时进一步降低常数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-442
Lane / sub-task / target: A / 短窗大值 / D-ARITH
Headline (one sentence): 每个倍增区间内 ln G(r)/(r ln25)≥δ 的 r 不到 61/δ⁴ 个。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): SHORT_GCD (A4)，亦可用原生质量 A_r 或 N_r ln(2r+1)/(r ln25) 代入。
Hypotheses / conditions (verbatim): X 为正整数，r∈[X,2X) 取整数，δ>0，G(r)=gcd(9^r−1,25^r−1)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-273，P-NTAIL-441 中的 (A2)。
Proof location (section numbers of this report): SHORT_GCD.md §§2–3
Most fragile step: 分块长度按 k 调整，行列式同时保留所有 G(r) 的完整重数。
Numerical checks done (what, code location, result): code/short_gcd_windows.py 121 个计数及 1997 个分块常数。
What this does NOT show: 不排除稀疏倍增区间各一大值，无 targets 和投影假设。
Inputs still missing for the target: 单格强界或兼容的射影失效率。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 多重利用不同偏移表示和乘法结构。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-443
Lane / sub-task / target: A / 多个幂点 / D-ARITH
Headline (one sentence): 足够分离的双坐标次数对上，归一化 index 至少一强制一对有低次数低 Mahler 量关系。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): m=2k、Δ=1/(m+1)、a=2m³/Δ、B=a^m。各对 d 相同而相邻比>a⁴。若 F≠0 各次数≤d_j 在整数点所有权 Σα_j/d_j<1 的 Hasse 导数消失，则某一对有消失关系 C≠0，deg C≤2B，h₀(C)≤B(ln‖F‖₁+10m²Σd_j)/d_该对。
Hypotheses / conditions (verbatim): k≥1，d_j 正整数，F 整系数，系数范数为绝对值和。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-402 §5.1，其他局部环、扰动和秩论证内证。
Proof location (section numbers of this report): BLOCK_INDEX.md §§1.1–1.5
Most fragile step: 保持同一局部长度 M，扰动后利用一次 Koszul 正合证明无 s 挠，首个非零系数保留 M 次幂。
Numerical checks done (what, code location, result): code/block_index.py 17 矩阵、18 根重数、13 列集合、15147 常数组、16 长度、2894 行空间均通过。
What this does NOT show: 不控制可能的一组相近尺度内的单个指数。
Inputs still missing for the target: 把跨尺度稀疏性接到所有 round 的费用。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对多个完整 gcd 施加分对消失，按坐标总权分箱。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-444
Lane / sub-task / target: A / 跨尺度平方和 / D-ARITH
Headline (one sentence): 完整幂 gcd 在任意数量的充分分离指数上有绝对平方和界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): m=2k，a=2m³(m+1)，B=a^m，L₁≥10^66 m³B⁴ 且 L_{i+1}/L_i>a⁴ 时 Σ_{i≤k} f(L_i)²<100，其中 f(L)=ln gcd(9^L−1,25^L−1)/(L ln25)。
Hypotheses / conditions (verbatim): k≥1，所有 L_i 为正整数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-443、P-NTAIL-417 (F39)。
Proof location (section numbers of this report): BLOCK_INDEX.md §§2、3.1
Most fragile step: 同一箱每对均强制重数，取完整 Taylor 展开后共享素数需乘积整除。
Numerical checks done (what, code location, result): code/scale_boxes.py 160 箱、804 条件、1920 个导数，其中保留至少两块非零者 192 个，另有 24 组取整。
What this does NOT show: 不控制任意单个大指数是否异常。
Inputs still missing for the target: 真实 D_p 分布接 (9)。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对每阈值用贪心覆盖和短窗界。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-445
Lane / sub-task / target: A / 全局大值分布 / D-ARITH
Headline (one sentence): 全部完整 gcd 的大值个数有无起点遗漏的显式多项式上界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 0<δ≤1 时 #{n≥1:f(n)≥δ}≤6000000 δ^−6 ln(2/δ)。s>6 时 Σ f(n)^s≤6000000s[ln2/(s−6)+1/(s−6)²]。
Hypotheses / conditions (verbatim): f(n)=ln gcd(9^n−1,25^n−1)/(n ln25)，n 为任意正整数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-444、P-NTAIL-442。
Proof location (section numbers of this report): BLOCK_INDEX.md §§3、3.1
Most fragile step: 覆盖初始区间同样只以倍增段数收费，余部按相邻分离比选择。
Numerical checks done (what, code location, result): code/scale_boxes.py 核 9904 组倍增覆盖，n≤4000 的 2000 阈值与七次和外向比较。
What this does NOT show: 大值个数不限制其最大位置，不能单独推出 T。
Inputs still missing for the target: 含大量不同 D 的同轮价格。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 先对单条增长序列和全体固定 top 的质量推明确尾模。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-446
Lane / sub-task / target: A / 真 S-unit 点的短关系 / D-ARITH
Headline (one sentence): 幂在单一小素数处对任意整数式的逼近有相对于多项式高度的对数界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (p,V)=(3,25) 或 (5,81)，v_p(P(V^n))<2·10^16 e³ H max(20,ln(n/H))²，H=1+ln‖P‖₁。
Hypotheses / conditions (verbatim): n≥1 整数，P∈ℤ[Z]，e=deg P≥1，P(0)P(V^n)≠0。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-354 的多列 Taylor 技巧，P-NTAIL-392 的平移论证，本卡重证所有变化。
Proof location (section numbers of this report): UNIT_RELATION.md §§1.1–1.4
Most fragile step: 水平直线因子需单独取 j=0，保留 N/4 个 Taylor 系数才能在 resultant 中回收 N 倍赋值。
Numerical checks done (what, code location, result): code/unit_relation.py 20 个行列式，56 个系数、200 个 resultant、48 个特化、120 组参数全过。
What this does NOT show: 不直接限制 p>10⁷ 处的 gcd。
Inputs still missing for the target: 远隔尺度间真实混合阶的联合估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 取最大整数赋值方向逼近同权面。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-447
Lane / sub-task / target: A / 任意混合幂点 / D-ARITH
Headline (one sentence): 在 3、5 生成的正有理群上，任何大于显式高度界的解都给出真正过点的二项式因子。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): A=3^{u₁}5^{u₂}、D=3^{v₁}5^{v₂}、M=max(‖u‖∞,‖v‖∞)、h=1+ln‖F‖₁。若 M>10^25 d⁵ h 且 F(A,D)=0，则可能交换后有 Laurent 因子 X^qY^−w−A^q D^−w，1≤q≤d、|w|≤q、(q,w)=1、‖qu−wv‖∞≤h。
Hypotheses / conditions (verbatim): u,v∈ℤ²，F 非零整式，deg F≤d，d≥1 整数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-446。
Proof location (section numbers of this report): UNIT_RELATION.md §§2.1–2.4
Most fragile step: 不是只消去最低权一组，要对首个非零组用同一 q,w。负指数清分母时不失去 p 赋值。
Numerical checks done (what, code location, result): code/unit_relation.py 6528 组有符号方向、78336 个有理数等式、380 个二项式退化。
What this does NOT show: 允许低高度短向量，未逐点界真实共同阶质量。
Inputs still missing for the target: 全部关系格上的大值计数向完整预算转移。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在重格中心重新规范化，移除 Newton 多边形点数上的环境范围。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-448
Lane / sub-task / target: A / 大的关系格素数包 / D-ARITH
Headline (one sentence): 以最小重格为中心重算高度，消去 S-unit 曲线点数和同核大值数中的环境上限对数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 二维支撑的 Laurent 不可约式，Newton 顶点差最大行列式 Δ，正有理〈3,5〉² 中点数≤10²¹ Δ(1+⌊log₂Δ⌋)。原 (U12) 互不相交包满足 Σ_{PΛ≥T}PΛ≤10^54 T K⁵(1+⌊log₂max(1,K)⌋)，K=X/T²。
Hypotheses / conditions (verbatim): 系数有理。格指数≤X、X≥10^6、T≥100 ln(100X)，各素数 p∤15 在对应格上给 9^u25^v=1，PΛ 为包对数和。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-447、P-NTAIL-345–346、P-NTAIL-402 §5.1。
Proof location (section numbers of this report): UNIT_RELATION.md §§3.1–3.4
Most fragile step: 最小闭格给所有解相对于重格代表的高度上界，末尺度用极小性或离散性分情况。
Numerical checks done (what, code location, result): code/global_units.py 验 1505 半径、155 层数、380 支撑、237 组常数、1135 个核和 6810 个关系。
What this does NOT show: 对给定 D 单个方向的素数数目仍可能很大。
Inputs still missing for the target: 全尺度起点和不同格之间的合计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把 (B1) 和 (R13) 同时用于远隔尺度任意关系格。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-449
Lane / sub-task / target: A / 不等长的混合幂点 / D-ARITH
Headline (one sentence): 多对 index 在矩形分箱中仍然够用，给出任意形状的关系格跨尺度平方和。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): m=2k,a=2m³(m+1),B=a^m。若 W₁≥10^40 m^12 B⁶、Vᵢ≤kWᵢ、Wᵢ₊₁>a⁴Vᵢ，则 ΣPᵢ²/(WᵢVᵢ)<14400，ΣPᵢ²/Dᵢ<28800。
Hypotheses / conditions (verbatim): Wᵢ≤Vᵢ 是指数 Dᵢ 格的一组基的无穷范数，Dᵢ/2≤WᵢVᵢ≤2Dᵢ。Pᵢ 为在该格上 9^u25^v=1 的一包 p∤15 的 ln p 之和，各包内部互异。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-443、P-NTAIL-447、P-NTAIL-117 (L2)、P-NTAIL-402。
Proof location (section numbers of this report): GLOBAL_LATTICE.md §§1、2、4
Most fragile step: 同对不等长的秩差要在全序前缀求和。每对最多涉及九箱，负指数按分母可逆处理。
Numerical checks done (what, code location, result): code/global_lattice.py 8 组双格、156 条件、92 箱、509 个导数，含 341 个负箱。
What this does NOT show: 支持形状比有限且给定间距的合计，未逐个界方向。
Inputs still missing for the target: 从稀疏跨尺度样本转为全体。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 以阈值强制形状比，接 (R18)。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-450
Lane / sub-task / target: A / 全局格大值计数 / D-ARITH
Headline (one sentence): 同时对所有实际核或所有矩形阶对，归一化大值格数量有统一无截止计数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 0<δ≤1 时 #{Λ:PΛ/√DΛ≥δ}≤10^65 δ^−12 log₂²(2/δ)。
Hypotheses / conditions (verbatim): 不同满秩整数格的素数包互不相交，每个 p∤15 在相应格上使 9^u25^v=1。PΛ 为包对数和，DΛ 为格指数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-449、P-NTAIL-448。
Proof location (section numbers of this report): GLOBAL_LATTICE.md §§3、4
Most fragile step: 一格只用一次，按 D 分段时不能假定该段位置有界，须用不含位置的包数。
Numerical checks done (what, code location, result): code/global_lattice.py 2558 组参数、499 小界、80 取整；code/global_units.py 核实 1135 格。
What this does NOT show: 若 ln p 仅为 ln D 量级则单颗素数的阈值很小，尚不保证 T。
Inputs still missing for the target: 低质量方向的全局计数及其相交。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用二轴的额外结构改善所有矩形格的大值指数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-451
Lane / sub-task / target: A / 两个独立指数的求值阵 / D-ARITH
Headline (one sentence): 带权次数在两轴上分离全部点，短矩形内每个完整 gcd 都可乘入同一个非零行列式。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): K=10^32 v² b(v)，b(v)=1+floor(log₂ v)。[X,2X)×[Y,2Y) 等分为 K×K 格，每格至多 K−1 对 ln gcd(9^h−1,25^g−1)≥√(XY)/v。
Hypotheses / conditions (verbatim): X,Y,v 正整数，h,g 正整数，所有重数保留。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-356、437、448。
Proof location (section numbers of this report): AXIS_GRID.md §1
Most fragile step: 拉回后 gcd 受两组旋转而仅有一个余类，有理点曲线界在原平面使用。
Numerical checks done (what, code location, result): code/axis_gcd_grid.py 355 个系统、528 次秩、504 次轴整除、14997 次 Hilbert 检查。
What this does NOT show: 不要求各格的素数互异，未估小阈值时的有效区间。
Inputs still missing for the target: 峰值集中与实际 p 的大小。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用 G1 跨越全部尺度。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-452
Lane / sub-task / target: A / 完整双阶 / D-ARITH
Headline (one sentence): 横纵指数任意时，大 gcd 的全局数量代价由十二次降为八次。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 全体正整数 h,g 中满足 ln gcd(9^h−1,25^g−1)≥√(hg)/v 的总数至多 10^110 v^8 b(v)^5。
Hypotheses / conditions (verbatim): v 正整数，b(v)=1+floor(log₂ v)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-05、449–451。
Proof location (section numbers of this report): AXIS_GRID.md §2
Most fragile step: Taylor 整除按素数幂在不同格重复计入，尺度覆盖仅引用 G1，未引用需要不交的格数估计。
Numerical checks done (what, code location, result): code/axis_gcd_grid.py 2530 组取整及常数，含大整数；code/global_lattice.py 真实关系。
What this does NOT show: 无末个异常的位置界。
Inputs still missing for the target: 固定大格素因子总费。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查单次谱的不同长度能否共同受一个分母控制。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-453
Lane / sub-task / target: A / 逐角整数值滤子 / D-ARITH
Headline (one sentence): 二项式线上所有大重数一起估计可完全去掉尺度对数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 在 ODD_CONTACT §2.2 设定下 Σζ min(J(P),mw)≤70640mD，J*≥128m 的部分≤70000mD。
Hypotheses / conditions (verbatim): F 本原，无特征零绝对二项式分量，角阶与幂分母均奇。m 是模 2 直线重数，w=2^{v₂(u)}，D 是另一坐标次数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-424–429；只读研究的 Mahler 倒序滤子。
Proof location (section numbers of this report): ODD_CONTACT.md §7
Most fragile step: 低阶普通导数的极点按不同 2 幂消去，末个最大项和跨段总跳长分别保证严格约化和计数。
Numerical checks done (what, code location, result): code/mahler_contact.py 15 组合成谱 69 项严格比较，3847 个指定根及 120 个约化低次导数。
What this does NOT show: 秩二分量仍有对数，未给一般混合周期的尾部费用。
Inputs still missing for the target: 多原生幂点的薄集计数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 核秩二谱的共同旋转及其对 gcd 的限制。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-454
Lane / sub-task / target: A / 长窗积分 / D-ARITH
Headline (one sentence): 保留第一轴、第二轴的巨大 5 幂以及低高度曲线排除时，多窗合计仍可长到 L ln L。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): (M1) 的同一对互素整数满足 (S2)，L^.248≤lnD≤L^.498 时 10^−6 v^−3√(L/ln D)≤m(D)≤5√(L/ln D)，因而 (M3) 成立。
Hypotheses / conditions (verbatim): ln L≥10^6，2≤v≤L^.0005，v|L 且 L/v 为奇整数；第二轴允许 (M1) 的余因子。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-406、432、434–436；只读复核提供模型构思。
Proof location (section numbers of this report): MULTIWINDOW.md §§1–2
Most fragile step: 同一个 θ 在全部带宽下的非零实间隔和 q^s 对同像差的整除同时成立。
Numerical checks done (what, code location, result): code/multiwindow_limit.py 14400 次间隔，48 个最小解，108 个截断系统及 972 行。
What this does NOT show: 没有把 (M1) 当作 25^L，也不排除真实 T。
Inputs still missing for the target: 同时用完两个幂的算术。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在 3,5 两处尝试联合传播。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-455
Lane / sub-task / target: A / 奇阶带重分离 / D-ARITH
Headline (one sentence): 只给末行支付真幂点的高度，即可对所有奇阶轨道同时提取整数模数的指定重数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (U2)，Σm ln q≤BH+(1+3T)ln(B+2)，Z²=Σe m²，T=Σe m³，B=4⌈√2 Z⌉≤10Z。
Hypotheses / conditions (verbatim): L≥1，H=L ln25，有限非空组互异奇阶轨道，正整数 m，正整数 q 两两互素且满足 (U1)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-383、356。
Proof location (section numbers of this report): ANGULAR_RANK.md §§1–1.2、2.1
Most fragile step: 取整数行的独立子集后仍须让全部重数约束成立，在 p^v 处先提升到 p^(vm)。
Numerical checks done (what, code location, result): code/angular_rank.py，1755 个子式，舍去 3156 条相关行。
What this does NOT show: 无任意高重数下的小系数保证。
Inputs still missing for the target: 优化不同方向的权重。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用宽门槛分段抵消立方项。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-456
Lane / sub-task / target: A / 轨道质量平方和 / D-ARITH
Headline (one sentence): 同一真幂点上的权重超过 τ^(1−2^(−J)) 时，全部轨道平方和至多 676J。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (U4)–(U5)，λ=ln q/(eH)，τ=64ln(2H)/H，Σ_{λ≥τ^(1−2^(−J))} eλ²≤676J。
Hypotheses / conditions (verbatim): P455 的数据，H≥10^6，整数 J≥1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-430、455。
Proof location (section numbers of this report): ANGULAR_RANK.md §§2–2.1
Most fragile step: 先以弱估计封住 B 的对数，每个区间单独按权重取整数重数。
Numerical checks done (what, code location, result): code/angular_rank.py 的子式和立方上界，code/orbit_pool.py 见 P430。
What this does NOT show: 没有给无截断的绝对常数。
Inputs still missing for the target: 将截断留给精度与共同幂之比。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 合并共同大因子的完整周期。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-457
Lane / sub-task / target: A / 混合阶深方向 / D-ARITH
Headline (one sentence): 在任何固定奇素数支撑上，同时投影到每个阶任选的小于平方根固定次幂的模数，方向平方和有显式模数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (U6) 所列两式，d≤D^((1−1/m)/2)，C⁺=9(676J+1) binom((32m+1)s,s)，J=ceil(log₂(4m))。
Hypotheses / conditions (verbatim): 整数 m≥2、s≥1、K≥(64ms)²，D 的素因子属于固定的 s 个奇素数，采用准确 D_p，素数可任意删。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-50、455、456。
Proof location (section numbers of this report): ANGULAR_RANK.md §§3–3.3
Most fragile step: 每个 D 可以分别选 d，而同组在真点上必须一次收费，投影对非互素因子也要算对。
Numerical checks done (what, code location, result): code/angular_rank.py，155 投影、按重 10919 方向、912 组参数。
What this does NOT show: 未转成实际历史的新新交叉项，对数倍增窗的总一阶质量也仍缺。
Inputs still missing for the target: 需继续把方向精度推到足以判别原生支撑的尺度。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 研究饱和扭点条件的实际高度。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-458
Lane / sub-task / target: A / 多幂变量 / D-ARITH
Headline (one sentence): 在整除链的同一物理指数层上，偶数等比链的最高 index 恰为 k/(2q)。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (I1) 两侧，等比偶数 k 时取等。上界是 1/2 乘所有顶点相邻逆比值最大值的和。
Hypotheses / conditions (verbatim): k≥2，w₁=1，w_{j+1}=q_jw_j，整数 q_j≥2，w_k|N，d_j=N/w_j，P_j=T₀^{w_j}，T₀≠0，特征零，F 非零，所有项同权。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足。
Proof location (section numbers of this report): DIGIT_INDEX.md §§1–1.2、3
Most fragile step: 进位 Laurent 指数固定其余位置后，首非零 Taylor 系数使两段合并时至少减去两倍的跨度。
Numerical checks done (what, code location, result): code/digit_index.py，1328 个层，16 条偶等比链取等，6 条链超过不相邻构造。
What this does NOT show: 未说奇数链也取等。
Inputs still missing for the target: 实际系数跨层抵消。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 量化多物理指数层的高度误差。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-459
Lane / sub-task / target: A / 多幂变量 / D-ARITH
Headline (one sentence): 不同物理指数层同时出现时，额外 index 可由单个一元式的真根重数控制。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (I3) i_P(F)≤C(w)+(h+3kΣd_i)/(d_k ln|T₀|)。|T₀|>exp(h)2^{Σd_i} 时余项去掉。
Hypotheses / conditions (verbatim): P458 的链和次数盒，T₀ 为绝对值≥2 的整数，允许任意非零整式，h=ln‖F‖₁。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-458。
Proof location (section numbers of this report): DIGIT_INDEX.md §1.3、§3
Most fragile step: 先取全体层共同的最小权，再换成最后一个变量作为补充坐标，防止泰勒系数再抵消。
Numerical checks done (what, code location, result): code/digit_index.py，120 个跨层例，整数幂代入与进位参数双算。
What this does NOT show: 指数相距大时误差可很大。
Inputs still missing for the target: 需要不依赖最大指数与最小指数比值的改进。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 比较在每一层保留的独立导数数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-460
Lane / sub-task / target: A / 多幂变量 / D-ARITH
Headline (one sentence): 任意非负整数幂的二元代入都不能用不到一半的层内秩排除短多项式恒消失。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): 每个 C_e 满列秩恰等价于物理导数恒零可推出 F=0。若有一层秩至多 |S_e|/2，(I4) 的短整系数反例存在。
Hypotheses / conditions (verbatim): 给定支撑、次数盒、两组非负整数幂 a,b 和有限 Hasse 导数组，限制仅通过代入后的加权导数施加。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足，对照 P-NTAIL-444 (B7)。
Proof location (section numbers of this report): DIGIT_INDEX.md §§2–3
Most fragile step: 乘回单项式后只能在同一物理指数内比较秩，不能从独立坐标上的约束直接推同一障碍。
Numerical checks done (what, code location, result): code/digit_index.py，189 盒、16 个抽屉检验。
What this does NOT show: 不否定真正逐坐标守住独立条件的多变量方法。
Inputs still missing for the target: 需要兼容额外整数行的真点分离。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 尝试对多轮分别给独立条件的代价。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-461
Lane / sub-task / target: A / Möbius 变换 / D-ARITH
Headline (one sentence): 由两个独立的一元族得到任意偶数个迹坐标同动的矩形 Hasse 矩阵秩。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (P2)、(P4)，原点泛参数矩形系数矩阵余秩至多 16g² M³/f。
Hypotheses / conditions (verbatim): 奇素数 p，正整数 g,f,b，M=b^g<p，2^g f g b<p。两方向取 (z+1/z+v)/(1+u(z+1/z)) 的原支，2g 个 z 代数独立。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足。
Proof location (section numbers of this report): TWO_MOTIONS.md §§1–2、4
Most fragile step: 同时平均所有无穷远的极点阶，再通过平移和退化把函数独立性带到原点。
Numerical checks done (what, code location, result): code/two_motions.py，120 个一元、60 个两参数例均满秩。
What this does NOT show: 不保证任意专门化满足此秩。
Inputs still missing for the target: 秩到网格重零点的转换。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 利用两方向的半线性。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-462
Lane / sub-task / target: A / 任意重数的网格 / D-ARITH
Headline (one sentence): 两参数变换在乘法网格上排除任意重数的稠密公共零点。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (P6) 所述点数严格小于 δ f^N，h 可超过 p。
Hypotheses / conditions (verbatim): P461 数值条件，N=2g，f|(p−1)，每轴 a_i μ_f，a_i≠0。h≥1 整数、L≥1、0<δ≤1，b≥32N(N+1)L/(δ f)，M/f≤δ/(2^14 g²)。P 非零，每轴次数≤hL，计各坐标不为 ±1 且沿所给形式变换处处 h 重消失的点。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-461。
Proof location (section numbers of this report): TWO_MOTIONS.md §§3–4
Most fragile step: 抽取两下标均为 q 倍数后只对 K^q 系数用乘法，保持矩形截断。
Numerical checks done (what, code location, result): code/two_motions.py，5489 组维数，80 次半线性与 24 次逆变换检验。
What this does NOT show: 未给任何低位截面上相同相对比例。
Inputs still missing for the target: 须从非零目标构造满足此次数与重数比值的非零式。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 处理归一化交比的 Kummer jets。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-463
Lane / sub-task / target: A / 交比 Kummer 覆盖 / D-ARITH
Headline (one sentence): 所有开根单项式在一个泛点的线性独立性可由 (n+1)⌈4J m^{J/n}⌉ 层检出。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (J2) 满列秩 m^J。另给任意特征的局部重数计数 (J1)。
Hypotheses / conditions (verbatim): j≥1、m≥2 整数，n=2j−1、J=j²，u₁=1，其余 u 及全部 v 代数独立，g_il=1+u_i v_l。矩阵先在特征零，指数为各 γ_e/m，0≤γ_e<m。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足。
Proof location (section numbers of this report): STAR_JETS.md §§1、2、4
Most fragile step: (J3) 的导子延拓和 (J4) 的分量唯一性；星上赋值只在整数格取像，未假定 m 素。
Numerical checks done (what, code location, result): code/star_jets.py，2870 星、192 个子群、400 组长度，五张小例矩阵达满列秩，最大 512 列。
What this does NOT show: 没有给出每个有限特征下的满列秩。
Inputs still missing for the target: 须定量控制降特征的损失。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 利用整子式和下闭性。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-464
Lane / sub-task / target: A / 模素数转移 / D-ARITH
Headline (one sentence): 交比 jet 矩阵低阶行全独立，仅需剔除总对数受控的素数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (J7) 例外的 Σln p≤40 JT ln(2m)，其外有 (J8)。
Hypotheses / conditions (verbatim): P463 参数，T=(n+1)⌈4J m^{J/n}⌉，p=mH+1>T 素数，1≤R≤T、R T^{n−1}≤m^J/2。行在 F_p(x) 上取，γ 对应指数 −Hγ。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-463。
Proof location (section numbers of this report): STAR_JETS.md §§3–4
Most fragile step: 损失超过半秩才收费，用每个坏素数在同一子式系数的高重数抵消列数。
Numerical checks done (what, code location, result): code/star_jets.py，27900 个分母、2294 列指数化简、4990 个向下封闭计数，专门化例均通过。
What this does NOT show: 未控制任意点上求值后秩。
Inputs still missing for the target: 须将函数域秩转为解点计数并处理全部例外。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 构造辅助多项式组和正维分量的判别式。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-465
Lane / sub-task / target: A / 交比方程 / D-ARITH
Headline (one sentence): 在低阶行全独立下，全部交比解分成定量可数的孤立点与同一判别式的高重零点。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 第一类至多 (3Cp/h)^n，第二类满足 (M2)，判别式非零。
Hypotheses / conditions (verbatim): j≥2，n=2j−1、J=j²、L=2J，p=mH+1 素数，Γ 有限非负指标、|γ|≤Cm，C≥1。h≥16、R=(n+10)h<p，I=2^18 n L R，I+Lnh≤Cp，(M1) 满行秩。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-463 的 (J1)，(M1) 可用 P-NTAIL-464。
Proof location (section numbers of this report): GRID_MINOR.md §§1–2
Most fragile step: 反代保持消失阶，正维分量奇点利用局部环的非零幂，分点选择横向坐标。
Numerical checks done (what, code location, result): code/grid_minor.py，574 个常数比较、105 个维数、780 个横向单项式、256 列反代。
What this does NOT show: 未保证全部点在第一类。
Inputs still missing for the target: 还须控制第二类的网格命中，独立性所需 m 的范围待加强。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 寻找多项式损失的满行秩转移。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-466
Lane / sub-task / target: A / 开根轨道的孤立性 / D-ARITH
Headline (one sentence): 两次使用分量扩张后，低阶消失空间的公共零集中泛中心点孤立。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): STAR_LIFT §1，尤其 (L1) 使用联合轨道，(L2) 无需 m 与 j 互素。
Hypotheses / conditions (verbatim): P463 的 Y,V、特征零泛点 a，j≥2，m^{1/3}>64j²(2j)，S=⌊m^{J/n}/8⌋，使用 K_S(a)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-463。
Proof location (section numbers of this report): STAR_LIFT.md §§1、3
Most fragile step: 第二次选列后只能用两群交的大小，不能假定稳定群互含。投影恢复逐素数幂进行。
Numerical checks done (what, code location, result): code/star_lift.py，302 个 primitive 关系，65 个非平凡核，120 个子群测试。
What this does NOT show: 不称共零集处处零维。
Inputs still missing for the target: 由局部商转成全行独立。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用差商在有限次数内表示任意局部元。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-467
Lane / sub-task / target: A / 低阶行全独立 / D-ARITH
Headline (one sentence): 把允许指数的总次扩大至 (n+2)Jm 即可在开根尺度的多项式损失内取得低阶行全秩。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 特征零下总阶 <S 满行秩，例外 (L3) 外 p=mH+1>S 时 4nR≤S 即得 (M1)。
Hypotheses / conditions (verbatim): P466 参数，Γ⁺ 为全部非负指数向量 |γ|≤C_*m，C_*=(n+2)J。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-463、464、466。
Proof location (section numbers of this report): STAR_LIFT.md §§2–3
Most fragile step: 在根变量中先用首行首列消去 u,v；形式差商的行列式按替换一行证明，避免假定商代数无零因子。
Numerical checks done (what, code location, result): code/star_lift.py，128 套截断共 2592 项，897 组行数核对。
What this does NOT show: 未在坏素数上给出低阶独立。
Inputs still missing for the target: 须统一处理非零目标真实网格，包括高重判别式和例外。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 扩大图样，再同时检查所有子网格。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-468
Lane / sub-task / target: A / 多个交比 / D-ARITH
Headline (one sentence): 用较大的完全二分图同时检验全部子图，使判别式造成的排除量得到 d 次幂。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (G2) 处理任意非零平移和陪集。
Hypotheses / conditions (verbatim): 奇素数 p=mH+1>2f²，短群阶 f≥64 奇，长群阶 H，a,t≠0。j≥5，g₀=j+1，g≥g₀，GRID_MINOR §1 的 (M1) 及参数条件全部成立。b≥1、0<δ≤1 满足 (G1)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-295、461–462、465。
Proof location (section numbers of this report): TRACE_GRID.md §§1、3
Most fragile step: 每个子图的判别式在所有同动中心保持重数。大的单项式盒在两端都留出次数，未假定各子图独立。
Numerical checks done (what, code location, result): code/trace_grid.py，26939 个首项、35611 个元素、1130 次归一化、89280 次 Möbius 变换。
What this does NOT show: 没有将交比界用于零目标。
Inputs still missing for the target: 须验证参数及剔除例外。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在连续 index 段给出有效起点。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-469
Lane / sub-task / target: A / 含小 index 的非零目标 / D-ARITH
Headline (one sentence): 对任意子群给出跨过 β=1/4 的有效交点界，坏素数可用全部历史下的完整事件付清。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (G7) E/f≤f^{-1/(5000j²)}，p>2f² 且在 (L3) 例外集者除外。真实例外总并概率 <2^{-80000}。
Hypotheses / conditions (verbatim): p=mH+1 素数，f 奇，β=ln(p/H)/ln f∈(0,.251]，j=ceil(2.03/β)，ln f≥10^5 j ln(2j)，H≤f^{2+.005/j}，a,t 非零。例外总价只取真实阶对，逐支撑块密度≤2，允许任意固定 targets。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-337、378、465、467–468。
Proof location (section numbers of this report): TRACE_GRID.md §§2–3
Most fragile step: 取 j 的上下端重叠，坏素数在每个短阶 dyadic 段只按 j,m 求和。
Numerical checks done (what, code location, result): code/trace_grid.py，19984 个有理端点，100 个费用界，交比核对见 P468。
What this does NOT show: 没有证明非例外全段的实际总费用。P336 对极小 index 的真实生成元有更强指数。
Inputs still missing for the target: f 超过 √H 时需要额外节省，零线须另管。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把任意平移界用于剩余阶或移位关系，优化直接计费。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-470
Lane / sub-task / target: A / 移位重根 / D-ARITH
Headline (one sentence): 共同移位的逆比值行可准确计秩，并给所有低次导数同一重数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (R1) l_r≤r+(k−2)binom(r,2)，含平移单纯形取等。(R2) 使每个成功根都为 (R3) 重根。(R4) 保证低高度解含固定尾部的 r 列。
Hypotheses / conditions (verbatim): m,k≥2，移位互异非零，列在 [0,m)^k 内、总重相等，r<p。抽屉另用 X≥2、X≤H_p≤2X、r≤N≤X、N≥4 及 (R4)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-310、313，ORBIT_HEIGHT §§2、5
Proof location (section numbers of this report): REPEATED_ROOTS.md §1
Most fragile step: 清分母后按原行降模。最高齐次部分在平移单纯形上须先核全部次数的单射。
Numerical checks done (what, code location, result): code/shifted_jets.py，32 个秩、6 个系统、21 个成功根上 273 组重数检验。
What this does NOT show: 不能只对 Q0 断言非零。
Inputs still missing for the target: 还需从所有 Q_j 保留模 p 的重数总价。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按不可约幂的首次失去整除计费。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-471
Lane / sub-task / target: A / 重复因子 / D-ARITH
Headline (one sentence): 按不可约幂逐层提取 Wronskian 使 resultant 价保留重根的 r 倍收益。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 在 (R3) 及 §2 的列条件下有 (R5)，各层的首次失去整除满足同时的 (R6)。
Hypotheses / conditions (verbatim): m,k≥2，N≥4，1≤r≤N≤X，实际 p=mH_p+1，X≤H_p≤2X。列总重相同，|s_i|≤25^M 互异非零。各 c 次数≤N，系数模≤2^N，固定后 k−2 坐标至少 r 列非零。每个 E_p 内 Ω 非零且 0≤j<X 满足 (R3)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-315、470，SQUARE §2
Proof location (section numbers of this report): REPEATED_ROOTS.md §2
Most fragile step: 不同 i 的列变换必须一起可逆。不能把单个 P 的 resultant 重复使用而不扣除已付层。
Numerical checks done (what, code location, result): code/repeated_cost.py，6 个非零行列式，额外 22 阶，46 个根共付 114 重。
What this does NOT show: 单纯形的二次约束开销尚未降下，无 T 或 (N) 断言。
Inputs still missing for the target: 降低在所有素数同时保持重数所需的秩。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 试带分母的 Frobenius 提升。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-472
Lane / sub-task / target: A / 约束方向 / D-ARITH
Headline (one sentence): 按几何间隔及提前一块检查，可在混合模数上同时排除接近平方根尺度的短方向。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 任意有限深度，存在满足 (S1)–(S3) 的单位斜率分布，条件密度适用于块内前缀。
Hypotheses / conditions (verbatim): d=3^a5^b，t=max(a,b)>n₁，n₀=10^6，w_i=8ceil(log₂ n_i)。额外联合禁集须在 n_{i−1} 时条件 Haar 概率≤1/2000。允许任意模 15^20 的单位起点。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-265 的方向记号，独立计数。
Proof location (section numbers of this report): SLOPE_TREE.md §1、§4
Most fragile step: 区分提前一块与当前前缀，块内由后向修剪控制。
Numerical checks done (what, code location, result): code/slope_blocks.py，972 个间距表、22422 个条件计数、317 次裁剪。
What this does NOT show: 不能从整块低均值推出逐前缀禁集概率。
Inputs still missing for the target: 真实长方向的算术计数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在同一测度保留稀疏支撑。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-473
Lane / sub-task / target: A / 稀疏支撑 / D-ARITH
Headline (one sentence): 每层斜率支持按 15^{j/3} 乘明确的对数因子增长，仍能合付远处混合阶的所有非零目标。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (S5) 的同一稀疏树满足 (S6)，各类别按每颗先取非零最大，合计小于 2^−300。
Hypotheses / conditions (verbatim): 任意有限面板，D=3^a5^b≥3^{10^6}，u,v|15^20，s,B′ 各自模 15^20 的单位前缀任意；禁集预定如 §1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-399、457、472。
Proof location (section numbers of this report): SLOPE_TREE.md §2、§4
Most fragile step: 只在未附加其它条件的实际线性同余核上用群估计。按真实 J 的方向估计时须对同一个 D 取一个 W。
Numerical checks done (what, code location, result): code/slope_blocks.py，120 步条件期望、1913270 个真实非零陪集及端点比较。
What this does NOT show: 没有保证每一个被稀疏化后的方向都可支付任何指定目标序列。
Inputs still missing for the target: 同一空间中的长方向零线。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查可与 (S2) 合用的真实方向信息。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-474
Lane / sub-task / target: A / 头尾接合 / D-CRIT
Headline (one sentence): 保留指定的旧面板避点时，远处混合阶的非零目标及投影含短关系的零目标能同时避开。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): SLOPE_TREE §3 的两类可同时接于 O∪A_{4,*} 或任何给定可避的 3、5 深度≤20 的头部。
Hypotheses / conditions (verbatim): 全体类别逐类，所有 targets 固定；第 1 类非零要求 D=3^a5^b≥3^{10^6}；第 2 类零按所选头部的 u,v 检查符号、缩阶、(S10) 或 (S2) 至少一项。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 8f548b4f0b8222cc48808a6609aefc6d57b082e7 的 R01/S1 §§2–5、10，P-NTAIL-04、26、208、472–473。
Proof location (section numbers of this report): SLOPE_TREE.md §3、§4
Most fragile step: 头坐标可非单位，须先分解成 uα,vβ 后再缩短周期，保留其余 CRT 部。
Numerical checks done (what, code location, result): code/slope_blocks.py，60 套周期、3044 个核行列式及 894 个 fibrekit 检验。头部同 RESERVE §2、SMOOTH §5.4。
What this does NOT show: 不覆盖全部混合阶，未证明 T 或 (N)。
Inputs still missing for the target: 不满足 (S10) 的零目标、中间区间和其余支撑。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用前缀上稠密长零线反推整除。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-475
Lane / sub-task / target: A / D-ARITH / nonzero intersections
Headline (one sentence): 固定双 index 时可以把所有素数和全部重格一起计根。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): P≤p<2P，a,b|p−1，按 S^((p−1)/a),(1−S)^((p−1)/b) 分格。所有素数中点数≥L 的格合计至多 10^30(P²/(abL²))² 点。
Hypotheses / conditions (verbatim): P≥3，a,b 正整数，L≥10^10 max(1,P/(ab))，S≠0,1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-225,340 及其内部引理。
Proof location (section numbers of this report): MULTICELL.md §1
Most fragile step: 全部格的归一化根须互异，输出长度乘格数，content 与长导数尾分别支付。
Numerical checks done (what, code location, result): §3 code/multicell.py，三格共用 24 恒等式、84 根，另验重格前缀。
What this does NOT show: 未计 z=0。
Inputs still missing for the target: 低阈值集中的格和零线。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在低位投影中按点选见证。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-476
Lane / sub-task / target: A / D-TAIL / projected points
Headline (one sentence): 一次结清任意低位模数下超出 (MC3) 的非零目标命中点。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 对 j=b²=floor((ln ln M)²)，b≥10^8−4，所有 s|M，格点数 N 及 T_s=MNd₁d₂/(sK) 均≥10^12，ln(QT_s^4 K^4 θ²/((p−1)^6 v))+ω(J)+ω(v)≥.0001V+min(ln(I(M)/I(J)),4ln W/b) 的命中点最终并概率<2^−300。
Hypotheses / conditions (verbatim): 符号见 §2，p 惰性，任一有限面板及 parity，每 p 一个固定非零目标，整块按素数递增揭示，任一前史的块密度≤schedule C 的 I(ℓ)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-269,341,475。
Proof location (section numbers of this report): MULTICELL.md §§2–3
Most fragile step: w₁w₂ 和 t 枚举并入 J，而 v 须另付。Hölder 用每颗内取并后的整张原质量。
Numerical checks done (what, code location, result): code/multicell.py，840 例 7375 格，618 同箱多格，含 144 非等模例。
What this does NOT show: 未给 T 的形式费用折扣，零不在归一化内。
Inputs still missing for the target: 大 v 时的集中与原始长方向零。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 尝试固定剩余阶的三阶矩。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-477
Lane / sub-task / target: A / D-ARITH / mixed jets
Headline (one sentence): 一个分数幂分歧点就能对任意复点给出线性于点数的秩下界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): n=de，g_ij=S^(xi)(1−S)^(−j/β)，0≤i<d,0≤j<e，列系数次数<n。HY1 的 0 至 n−1 阶导数评价在任意 r≤n/100 个点有秩≥rn/100。
Hypotheses / conditions (verbatim): x,β,d,e 正整数，e≤β，点互异且避开 0、1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-421。
Proof location (section numbers of this report): HYBRID_GROUPS.md §1
Most fragile step: 微分稳定的常空间在开根自同构下分解，全部 j 投影可用，允许整数幂段重叠。
Numerical checks done (what, code location, result): code/hybrid_groups.py，24 个小秩测试，21 次重叠，15 次没有重复同幂值。
What this does NOT show: 未证明两种整数幂时同样的分解。
Inputs still missing for the target: 两阶近等且公因数大时的更强算术。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 逐批清除任意复根。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-478
Lane / sub-task / target: A / D-ARITH / hybrid heavy cells
Headline (one sentence): 固定短阶和另一轴 index，同一组内所有重格可以同时结算。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): λ=ln(4P)，P≤p<2P，x,β|p−1，y=(p−1)/β。按 S^x 和 (1−S)^y 分格，点数≥L 的格在所有这些 p 上共不超过 10^55 λ^9 (xP/(βL²))² 点。
Hypotheses / conditions (verbatim): P≥3，x,β 正整数，L≥10^16 λ² max(1,x/β)，S≠0,1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-225,422,475,477。
Proof location (section numbers of this report): HYBRID_GROUPS.md §2
Most fragile step: 根数变化时按倒数调整系数盒，resultant 付所有轮，吸收 U 的系数。
Numerical checks done (what, code location, result): code/hybrid_groups.py，34830 个局部 jet 等式，秩与常数，见 §3.2。
What this does NOT show: 不含零目标。
Inputs still missing for the target: 低占用及混合零线。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 求全部 s 的一阶价。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-479
Lane / sub-task / target: A / D-TAIL / changing the indexing
Headline (one sentence): 把按点的重格删除换成以 Z 为分组代价的充分条件。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 在 HY5 下，全体 s|M 选取的格内命中点最终并费<2^−300。与 MC3 的门槛主因子比 2H v/(u² w₁)。
Hypotheses / conditions (verbatim): P476 的全部范围，允许任一固定轴序。N,T_s≥10^18 ln²(4p)，Z=Q f w₁/2，ln(T_s^4 θ² K³/((p−1)^4 Z))+ω(Z)≥.0001 V+min(ln(I(M)/I(Z)),4ln W/b)，每颗一个固定非零目标。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-476,478。
Proof location (section numbers of this report): HYBRID_GROUPS.md §3
Most fragile step: Z|M，另计 u,v,w₂,t 后 Euler 代价仍能吸收。按单点 1/K 结算。
Numerical checks done (what, code location, result): code/hybrid_groups.py，176 组参数，19516 格。
What this does NOT show: 未涵盖所有公因数，也未直接给出 T。
Inputs still missing for the target: 公因数大和零线。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 考察固定两阶时能否在小格继续使用秩。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-480
Lane / sub-task / target: A / D-ARITH / shifted subgroups
Headline (one sentence): 在本原根的高密度同值问题上按全部嵌入平衡乘积再一次取范数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 若各 p 的本原 q 次根中至少 φ(q)/a 个 x 在 (1−x)^H 处给同一非零值，则 ∑ln p≤H/a²。
Hypotheses / conditions (verbatim): a,H,q 正整数，a≥10^4，ln H≥a^24，ln q≥a^22，q/φ(q)≤a，满足 QT6 的指标条件，p 互异且 q|p−1，每颗允许不同同值。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-365 的圆分共轭证明。
Proof location (section numbers of this report): QUIET_TORSION.md §1
Most fragile step: 同时平衡须先于各嵌入内取最大，选定小素数后由一个嵌入保证非零。
Numerical checks done (what, code location, result): code/quiet_torsion.py，6 个 norm、2020 个本原位置、710 个局部整除价。
What this does NOT show: 未给未归一的任意平移。
Inputs still missing for the target: 多阶合计和高阶平移。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 依 t^f 的阶重新分组。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-481
Lane / sub-task / target: A / D-ARITH / short cosets
Headline (one sentence): 当短陪集除以目标后的平移阶够小时，固定两阶可在 f<H^(1/3) 给出显式节省。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 若各 p 有非零 t,b，ord_p(t^f)≤√a，且至少 4f/√a 个 w∈μ_f 满足 t−w∈bμ_H，则 ∑ln p≤H/a。
Hypotheses / conditions (verbatim): a≥10^4 为整数，ln H≥a^24，f 是 5 正幂且 ln f≥2a^22，p 互异，f,H|p−1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-480,336。
Proof location (section numbers of this report): QUIET_TORSION.md §§2–3
Most fragile step: 归一化每个 x=w/t 按完整阶分派，控制 d·5^j 的总数。
Numerical checks done (what, code location, result): code/quiet_torsion.py，7550 个实际项及 1197 个阶层。
What this does NOT show: 任意非零目标不能保证 d 小，点态节省还不足以跨阶求和。
Inputs still missing for the target: 更强的联合角度或平移估计及零目标。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 改进非零见证以提高指标个数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-482
Lane / sub-task / target: A / D-ARITH / affine lists
Headline (one sentence): 对多项式数量的命中表，小系数消失解至少张成 1−2^(−s/4) 的全部多仿射空间。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): N=2^H，Q=[H,f]，m=⌊s/64⌋。≤H^7 张 (AL1) 表共同的整数 ±1,0 解秩≥N(1−2^(−s/4))。
Hypotheses / conditions (verbatim): H≥2^128，4096⌈log₂ H⌉≤s≤f≤H。每表的两组下标各自互异、公共符号，按 Z^Q=1 作总阶<m 的消失。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 有限抽屉原理。
Proof location (section numbers of this report): AFFINE_LISTS.md §§1,4
Most fragile step: 从大纤维内的独立坐标投影反推解秩。
Numerical checks done (what, code location, result): code/affine_lists.py，低阶行数和 2238 个群环 jet 检查。
What this does NOT show: 不能从维数推出在 P 的指定导数非零。
Inputs still missing for the target: (AL2) 及全头兼容。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在真点保留一个短系数方向。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-483
Lane / sub-task / target: A / D-ARITH / affine lists
Headline (one sentence): 在给定配对表的低阶非零检验下，素数乘积对数至多 4H/m。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (AL2)⇒(AL3)。每颗以同一非零目标的 s 个命中制作转动表，只需一张通过检验的合并表集。
Hypotheses / conditions (verbatim): P482 范围，至多 H 颗不同惰性素数 p>5，Q|p−1，B_p≥s。每表加入所有本原转动，(AL2) 为整数多仿射解系数绝对值≤exp H 且存在总阶≤m/2 的非零混合导数于 P。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-482,480（圆分行列式）。
Proof location (section numbers of this report): AFFINE_LISTS.md §§2,4
Most fragile step: 取模 p 的第 k 个嵌入时，两组下标都要乘 k 逆。
Numerical checks done (what, code location, result): code/affine_lists.py，1308864 次转动、234 个人工行列式。
What this does NOT show: 未证明测试一定通过。
Inputs still missing for the target: 指定点短非零向量。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在扩大系数环下攻非零性。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-484
Lane / sub-task / target: A / D-ARITH / conditional axis
Headline (one sentence): 长短阶均足够大时的非零检验足以结清指定截面上一大类远期混合周期。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): A 的 3 部为 0，B 的 3 部为均匀单位，5 部各自独立均匀。对任意 parity 和任意上述范围满足 (AL4) 的有限面板，最坏命中概率和<2^(−200)，含零目标。
Hypotheses / conditions (verbatim): 对每个 j≥1024，K=2^j。在 3^K≤D=[h,g]<3^(2K)、D 仅含 3,5 的惰性素数 p>5 中，按 (g,f=5^v5(h)) 分批。对 min(g,f)≥K^8 的每批，H=max(g,f)，短群阶为 min(g,f)，s=1024K^4。批中 B_p≥s 的全部素数可以各取一个 §2 见证，使合并所有转动后的表通过 (AL2)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-457,482,483。
Proof location (section numbers of this report): AFFINE_LISTS.md §§3–4
Most fragile step: 当 3∤g 时零不因第一轴固定而排除，要单算 D 的 3 部小的范围。
Numerical checks done (what, code location, result): code/affine_lists.py，44 组真实轴、216564 点、322 个零目标排除和常数检查。
What this does NOT show: 不含与头部的连接、不满足 (AL4) 的其余阶和非 3,5 支撑，未证明 T。
Inputs still missing for the target: 非零检验以及可保留旧头部的两轴构造。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 继续检验群环消失条件在真点的秩。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-485
Lane / sub-task / target: A / D-ARITH / shifted roots
Headline (one sentence): 非零平移后的单位根个数有乘法秩的线性界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): n 个互异 η_i∈μ_q，α−η_i 生成的乘法群秩 d，A=q/φ(q)，则 n≤1152 A(4+32√A)(d+1)。若 A≤2，则 n≤120000(d+1)。
Hypotheses / conditions (verbatim): q≥1，α 为任意不在 {0,η_1,…,η_n} 的复数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-365（SHIFT_SPACE §2.1 圆分共轭的初等证明）。
Proof location (section numbers of this report): ARCH_PACK.md §§1.1–1.4
Most fragile step: 每行可有一项无界。不能逐行任意换列，须用行空间的投影对角元在所有嵌入统一选列。
Numerical checks done (what, code location, result): code/arch_pack.py，190 组 9340 行浮点反查、161 个整数投影检查。
What this does NOT show: 未将特征零的乘法秩结论套给有限域。
Inputs still missing for the target: 有限域的许多关系到不消失 resultant 的传递及总价。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用随机乘积排除非平凡复公共根。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-486
Lane / sub-task / target: A / D-ARITH / simultaneous product tests
Headline (one sentence): 两个随机乘积相撞且复数上无公共根的概率，给出跨素数和跨目标的统一上界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (AP4) 本原根平均的共同非零根对数权≤2l(l+1)ln 2，(AP5) 以 w^4(π−(l+1)Δ_J)_+² 给同一上界。
Hypotheses / conditions (verbatim): q≥1，n 个互异 q 次根，l≥1。D 为总次≤l 的非负整数向量分布。p 素，ord_p z=q，每个 (p,z,t) 只取一次，t≠0，所用 J 内 t≠z^{b_i}，w>0，Δ_J 是 §2.1 的上界。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-485 的圆分定义，Sylvester 整行列式证明见正文。
Proof location (section numbers of this report): ARCH_PACK.md §§2,3.1
Most fragile step: 先剥去 T 的因子。复根等于某个 η_i 时要给该指数加独立坐标。
Numerical checks done (what, code location, result): code/pattern_norm.py，219 个强制碰撞，148 个非零行列式，179 次公共根试除。
What this does NOT show: 没有说明 π 一定大。
Inputs still missing for the target: 低碰撞的高增长情形及零目标。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在指定群上选择低次数分布。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-487
Lane / sub-task / target: A / D-ARITH / repeated products
Headline (one sentence): 共同平移后的短根允许有放回抽样，任意非零复平移下的碰撞概率至多 (3000000 k/s)^k。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (AP6) 与 (AP7)，短根的任意 s 元子集中均成立，包括一个元素恰等于平移的情况（使用独立坐标）。
Hypotheses / conditions (verbatim): q/φ(q)≤2，复平移 α≠0，s≥1，k≥1 或 B≥1 均为整数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-485,486。
Proof location (section numbers of this report): ARCH_PACK.md §§3,3.1
Most fragile step: 对单位根、扭性及某坐标为零使用同一个交换群的形式矩。
Numerical checks done (what, code location, result): code/pattern_norm.py，45 个独立重集矩、92 个递减检查。
What this does NOT show: 不是模 p 的碰撞上界。
Inputs still missing for the target: 将高增长的有限域例压到低群余量。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 合并同一目标的短群旋转。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-488
Lane / sub-task / target: A / D-ARITH / long coset growth
Headline (one sentence): 任意非零目标下若长轴 k 重积碰撞概率过高，则全部见证素数的乘积对数不超过 H/K^17。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (AP8) ∑(ln p) fρ_p^(4k)π_p(k)^2≤12 k²。§4.1 门槛下得 (AP10)，余下每个大命中集的 k 重积多于 H^0.45√f 个值。
Hypotheses / conditions (verbatim): H≥f≥2，f/φ(f)≤2，H,f|p−1。各颗任选非零 a_p,b_p,z_p，S_p 非空且每个 y∈S_p⊂μ_f 满足 z_p−a_p y∈b_p μ_H。k≥1，(k+1)(3000000 k/s_p)^k≤1/(2H)。(AP10) 用 K=⌈ln H⌉≥2^32，K^1024≤f，k=⌈2 ln H/ln f⌉及 (AP9)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-486,487。
Proof location (section numbers of this report): ARCH_PACK.md §§4,5.1
Most fragile step: 每个本原嵌入下按短根重新选同一原始目标的 f 个不同 t。
Numerical checks done (what, code location, result): code/arch_products.py，204 个 targets，816 个乘积集，5872 次旋转。
What this does NOT show: 高增长不一定意味着原命中集小，z=0 不能旋转。
Inputs still missing for the target: 高增长时的另一个上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 利用长群离散对数的谱或小幂像。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-489
Lane / sub-task / target: A / D-ARITH / mixed-axis budget
Headline (one sentence): 可将极不均衡截面上的一个无条件非零余集限制到低碰撞长群。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 对 §5 的集合，给定截面上的非零命中概率总和<2^-240。未付大命中集必满足 (AP11) 和 (AP9) 第二式的严格反向。
Hypotheses / conditions (verbatim): 实际长短阶 H≥f 只含 3,5，至少一个为原始 h_p 或 g_p。K=⌈ln H⌉≥2^64，f≥K^1024。采用独立均匀陪集或 AFFINE_LISTS §3 的固定截面，完整陪集上密度 ρ_p<K^-8 或 p 属 (AP10) 的例外集合。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-488，AFFINE_LISTS §3.1 的截面计算本身无条件。
Proof location (section numbers of this report): ARCH_PACK.md §§5,5.1
Most fragile step: 只用 3/2 吸收同一次单位限制，不向其它低位转移。
Numerical checks done (what, code location, result): code/arch_products.py，四个 parity 共 204 组，门槛常数检查。
What this does NOT show: 没有接回旧头，不能作为 (9) 的 pair 上界。
Inputs still missing for the target: 大命中低碰撞、零线及全体支撑。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 攻击大集合的卷积扩张。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-490
Lane / sub-task / target: A / 同一目标换锚 / D-ARITH
Headline (one sentence): 齐次关系在每颗素数只需一张比值表，非齐次用次数跨度加一张，norm 只按小群计。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (AN1) 至少 |S_p|−sf/q 个锚，(AN2) 和 R≠0 在 §1 两种情形均给 ∑ln p≤φ(q)(ln‖F‖₁+d ln2)。
Hypotheses / conditions (verbatim): 2≤q|f，H,f|p−1，t_p,a_p,b_p 非零，S_p⊂{y∈μ_f:t_p−a_p y∈b_p μ_H}。1≤s<q，F 为共同整式、总次≤d，每颗用同一 u_p 和不同锚，表数大于出现的总次数之差。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P364 的圆分共轭证明，P485–489 的问题设置。
Proof location (section numbers of this report): ANCHOR_NORM.md §§1,4
Most fragile step: t_p≠0 保证不同锚的 Z_y 不同，模 p 只用一个嵌入。
Numerical checks done (what, code location, result): code/anchor_norm.py 核 4594 个比值、330 个 Vandermonde 测试、900 个非零 norm。
What this does NOT show: 不保证 R 非零，零目标不适用多锚。
Inputs still missing for the target: 多表共同的低高度分离。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把真实表联立为齐次式。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-491
Lane / sub-task / target: A / 比值表整数核 / D-ARITH
Headline (one sentence): 只用短群变量就有相对秩接近一的多仿射齐次整数解。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): r=q−1,m=⌊r/2⌋，M=binom(r,m)，可取至少 M−PH·2^(r−s)(2r+2) 个独立解，系数在 {0,±1}。§2.1 条件下至少 M(1−2^(−s/2))。
Hypotheses / conditions (verbatim): 任意 P 张 (AN2) 的表，每张选 s 个不同指标。§2.1 取 K=ceil ln H≥2^16，K^48≤f≤H，f 只含 3、5，K^12≤q≤5K^12 且 q|f，s=K^3，P≤H²。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P490，P482 的同像差计数。
Proof location (section numbers of this report): ANCHOR_NORM.md §§2,4
Most fragile step: 投影到未代部分后还要对模 H 的每个幂次逐项收费。
Numerical checks done (what, code location, result): code/anchor_norm.py 查小投影和五组起点。
What this does NOT show: 未证明短解不全落在一个额外线性条件中。
Inputs still missing for the target: R 的非消失。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 考察扭点运动和按斜率拆项。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-492
Lane / sub-task / target: A / 混合截面的高密度非零目标 / D-ARITH
Headline (one sentence): 剩余检验可只要求在一个小阶根的仿射线上不恒零。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): 在 P489 的指定截面上放宽至 f≥K^48，K≥2^64，其余阶条件不变，全部非零目标总价 <2^−240。
Hypotheses / conditions (verbatim): 对所有 H,f 只含 3、5，K=ceil(ln H)≥2^64，K^48≤f≤H，令 q 为先用完 3 再用 5、逐个乘 f 的素因子至首次达到 K^12 的积，s=K^3，D=floor(H/K^32)，l=floor(f/K^32)。对任意至多 H 颗不同惰性素数，H,f 均整除 p−1，至少一个等于该 p 的 ord 9 或 ord 25。每颗任给 t_p,a_p,b_p 非零和 S_p⊂{y∈μ_f 使 t_p−a_p y∈b_p μ_H}，|S_p|≥f/K^8。可选择 (AN1) 的本原根和各颗 l+1 张不同锚的表，使存在同一个整数多项式 F，总次数≤D，出现的总次数之差至多 l，ln‖F‖₁≤D，满足全部 (AN2)，且 F(((1−exp(2πij/q))Z)_{1≤j<q}) 不是零式。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P484、489、490、491。
Proof location (section numbers of this report): ANCHOR_NORM.md §§3–4
Most fragile step: φ(q) 只收一次，但应让 D 同时控制次数和对数高度。
Numerical checks done (what, code location, result): code/anchor_norm.py 验大小和常数，含 q<f 的 192 个非零 norm。
What this does NOT show: 不解决零目标、其余支撑、头部及条件本身。
Inputs still missing for the target: (AN2) 的短解在指定线上至少有一个非零。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 先试用辅助变量对扭点表编码。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-493
Lane / sub-task / target: A / 对称锚 / D-ARITH
Headline (one sentence): 按几何中点配对把短群转为全实方向，在每个本原嵌入选表可消去 norm 的次数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (RA1) 每个 u 至少 ⌈ρ_p(ρ_p q−1)/2⌉ 个指标，任三项排除复共点。若共同整数式满足 (RA2) 且 F(c)≠0，∑ln p≤ln‖F‖₁+deg F·ln4。
Hypotheses / conditions (verbatim): P490 的 H,f,S_p,t_p,a_p,b_p 及奇 q|f，q≥3，必须覆盖每个本原 u。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P490。
Proof location (section numbers of this report): REAL_ANCHOR.md §§1,4
Most fragile step: 中点不是命中的条件；每个嵌入重新选表而不换原目标。
Numerical checks done (what, code location, result): code/real_anchor.py 查 464 个中点、4206 个本原转动。
What this does NOT show: 不控制所有表的共同分离成本。
Inputs still missing for the target: 全部真实表的共同低次分离式。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 先排除单表上所有复公共根。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-494
Lane / sub-task / target: A / 全实几何中点的乘法秩 / D-ARITH
Headline (one sentence): 实方向 2−ζ^j−ζ^(−j) 的每个复平移都具有线性乘法秩。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 任意 N 个指标，α+c_j 的乘法秩 d 满足 N≤2·10^8(d+1)。
Hypotheses / conditions (verbatim): 奇 q≥3，q/φ(q)≤2，ζ=exp(2πi/q)，1≤j≤(q−1)/2 不重复，α∈ℂ，α+c_j≠0。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P485 的圆分嵌入和投影估计。
Proof location (section numbers of this report): REAL_ANCHOR.md §§2,4
Most fragile step: 绝对值的对数与一个二次而非一次的 Fourier 表达相关，极端项要同时检查和、差两个根。
Numerical checks done (what, code location, result): code/real_anchor.py 查 324 个矩阵、45540 行和 2268 个尾不等式。
What this does NOT show: 不把特征零乘法秩移到有限域。
Inputs still missing for the target: 在长群标签重合时保持低代价。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 构造两个同时满足的差并消元。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-495
Lane / sub-task / target: A / 实方向上的共同分离式 / D-ARITH
Headline (one sentence): 满足 (RA6) 时若干张表有共同齐次低次分离式，单表次数至多 ⌈2K/ln K⌉²−1。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): L 张 (RA2) 表有 N≥100 个共同指标，k≥2 整数，(k+1)(5·10^10 k/N)^k<H^(−L)，则有 F 满足全部表、在 c 非零，次数≤k²−1、ln‖F‖₁≤2k(k+1)ln2。单表取 N=K³，K=ceil ln H≥2^64。
Hypotheses / conditions (verbatim): H≥2，q 奇，q/φ(q)≤2，每表标签在模 H 互异，指标来自 1 至 (q−1)/2。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P486–487、493–494。
Proof location (section numbers of this report): REAL_ANCHOR.md §§3–4
Most fragile step: 两式最高次也要非零，先找在有理数上线性无关的 c_j，去掉公共指标后再选第二个差。
Numerical checks done (what, code location, result): code/real_anchor.py 核 53502 次仿射消失，另查 5994 个非零与 7971 个零的未筛行列式。
What this does NOT show: 对 P≈H/ln H 张表直接乘积仍太大。
Inputs still missing for the target: 同时利用不同表，不付逐张的高度。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验共同乘积的高度能否通过平衡抵消下降。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-496
Lane / sub-task / target: A / 多移位 / D-ARITH
Headline (one sentence): 幂积盒以逐轴 Wronskian 保留至少九成秩。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 互异 r+1 个移位，正或负 H 次比值的 r 维边长 B 盒秩≥9B^r/10。
Hypotheses / conditions (verbatim): r,B≥2，H≥10r²B^(r−1)，特征零或>Hr(B−1)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 独立。
Proof location (section numbers of this report): MANY_SHIFTS.md §1
Most fragile step: 引入新轴前，旧 Wronskian 的归一分母必须在新点非零。
Numerical checks done (what, code location, result): code/many_shifts.py 的 growth，24 组合计秩 448。
What this does NOT show: 未断言每个单项都独立。
Inputs still missing for the target: 从此秩到算术高度的转换。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查任意点的截断秩。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-497
Lane / sub-task / target: A / 任意点 jet / D-ARITH
Headline (one sentence): 前缀密度的加法使增重后的幂积在所有普通点满 jet 秩。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (MS2) 总重≥8(r+1)r(B−1)，前 m 项在每一普通点满秩，m≤1+(r+1)floor(9B^r/10)。
Hypotheses / conditions (verbatim): P496 条件，t 不等于任何 c_i。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P496。
Proof location (section numbers of this report): MANY_SHIFTS.md §2
Most fragile step: 每一前缀需正密度，初阶 1 依靠非零导数。
Numerical checks done (what, code location, result): code/many_shifts.py 逐项核 1748 个前缀与和集。
What this does NOT show: 未付大矩阵消元的高度。
Inputs still missing for the target: 短的整数消元。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 以一行差的单位性查共同零。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-498
Lane / sub-task / target: A / 多点消失 / D-ARITH
Headline (one sentence): 增添物理行后，子式的普通共同零恰为所有移位 H 次幂相等的点。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (MS3) 子式非全零，共同根重数≥m，次数≤Hw+r binom(m,2)，并有 (MS5) 和 (MS6)。
Hypotheses / conditions (verbatim): P497 参数，总重再加 1。平均要求非零目标、q|f、ρq≥4r、p>Hr(B−1)，在实际剩余陪集取值。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P490，P497。
Proof location (section numbers of this report): MANY_SHIFTS.md §3
Most fragile step: 模 p 的重数只保证 m 项同余，不能按 m² 个 p 计。
Numerical checks done (what, code location, result): code/many_shifts.py 检查 280 组全平均，403800 个 Taylor 系数与 12114 次秩。
What this does NOT show: 直接次数仍有平方根障碍。
Inputs still missing for the target: 控制短解消去物理行的退化与内容。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 改用多行共同消元或格的分次饱和。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-499
Lane / sub-task / target: A / secant / D-ARITH
Headline (one sentence): 成对增加零点和极点使二元幂积保持大秩并给出对角初阶总量。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 可取 D≥3B^r/4 列有非零混合 Wronskian，沿 X=Y 的消失过滤满足 (SW1)。
Hypotheses / conditions (verbatim): r=2s≥2，B≥2，C=8s(r+1)+1，H≥C(CB)^(s−1)，特征零或>HB，c_i 互异。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P496 的导数次数递推。
Proof location (section numbers of this report): SECANT_WIDTH.md §1
Most fragile step: 新点是普通点，成对增轴用 Laurent 初阶，横纵跨度均小于特征。
Numerical checks done (what, code location, result): code/secant_width.py 检查 12 个混合偏导和对角系数组，秩和均为 432。
What this does NOT show: 专门化到指定物理方向后仍可能全零。
Inputs still missing for the target: 控制特殊方向。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用微分增长检查特殊投影的退化。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-500
Lane / sub-task / target: A / 带低次因子的幂积 / D-ARITH
Headline (one sentence): 轴阈值的基权差限制低度扭转后能留下的总列数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (SW2) 非零项数≤t(1+2B(e+rt)/H)^r，t 为导数常数域上的秩。
Hypotheses / conditions (verbatim): r≥1，B≥2，c_i 互异，指数向量在边长 B 盒，单一符号，因子次数≤e，特征零或 p>min(r(B−1)H+e,t(B−1)H+te+r binom(t,2))。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P496 的 Wronskian 递推。
Proof location (section numbers of this report): SECANT_WIDTH.md §2
Most fragile step: 正特征的常域包含 p 次幂，须有足够小的赋值窗才可比较。
Numerical checks done (what, code location, result): code/secant_width.py 检查 203 个基、96 个轴宽和 240 个阈值，14 个非平凡轴窗。
What this does NOT show: 不排长轨道中的不变分量。
Inputs still missing for the target: 从辅助行中分离出不变分量。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 查至少一个真非零项如何扩展到众多子盒。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-501
Lane / sub-task / target: A / 延拓对偶 / D-ARITH
Headline (one sentence): 短多项式延拓的单一失败方向等价于有限 Laurent 系数条件。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (MJ1) 成立给根数上界 (MJ2)，失败当且仅当 (MJ3)，满 jet 子盒各留一个非零 h_n。
Hypotheses / conditions (verbatim): MOVING_JETS §1 的非零互异移位，特征零或>m，应用只在真实非零目标与实际陪集。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P498。
Proof location (section numbers of this report): MOVING_JETS.md §1
Most fragile step: 清除 Ω 后是在 S=0 比较下一个系数，不能用普通点却改末行。
Numerical checks done (what, code location, result): code/jet_extension.py，30 组中 25 组通过，另 5 组对偶总计 33 项非零，3888 个求逆。
What this does NOT show: 延拓未自动得到。
Inputs still missing for the target: 控制对偶分量。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在对偶矩阵里同时放入原始 jet 的行。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-502
Lane / sub-task / target: A / 微分过滤 / D-ARITH
Headline (one sentence): 高精度的对偶短行必分解为移动导数和低秩不变分量。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 在 (MJ4) 下满足 (MJ3) 的行 w 具有 (MJ5)，可取 U 为 W_{2m} 内最大微分不变空间。
Hypotheses / conditions (verbatim): r≥3，B≥2，H≥10r²B^(r−1)，r floor(.9B^(r−1))≥20m，D≥16(r+1)r(B−1)，E≥10^4rm，特征零或>rDH+E。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P497，P501。
Proof location (section numbers of this report): MOVING_JETS.md §2
Most fragile step: 过滤向下延长时不可直接把低一级余项视为不变量，(MJ7) 先在微分扩域消去。
Numerical checks done (what, code location, result): code/jet_extension.py 核对 135 个空间维数、5 个平移矩阵和 100 个秩常数。
What this does NOT show: 没有控制不变分量上的极点。
Inputs still missing for the target: 多点重合下的秩或高度节省。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 判别纯分量能否发生。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-503
Lane / sub-task / target: A / 排纯分量 / D-ARITH
Headline (one sentence): 延拓失败强迫一个非零不变分量，附加条件下也要求移动分量非零。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (MJ4) 及延拓失败推出 (MJ8)，若又 D=10B(d+1) 且 20r²(D+1)m≤H，则 w 不在 U。
Hypotheses / conditions (verbatim): P502 假设和 (MJ3)，d=8(r+1)r(B−1)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P497，P500–502。
Proof location (section numbers of this report): MOVING_JETS.md §3
Most fragile step: 在有限极点删轴，在无穷远限定总重，两者都需完整 jet。
Numerical checks done (what, code location, result): code/jet_extension.py 核对 100 个秩参数和移动行测试，P497、500 的矩阵另测。
What this does NOT show: (MJ8) 单用仍需二次精度。
Inputs still missing for the target: 混合分量特别是同一水平行对应许多点时的约束。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验一段共同多项式倍数在移位幂空间中的嵌入。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-504
Lane / sub-task / target: A / 延拓对偶 / D-ARITH
Headline (one sentence): 超过根数门槛时一条常向量就能给出对偶证据。
Claim type: PROVED
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): 若 (HR1) 成立，则 (MJ3) 有显式解 (HR2)，移动项只到 m−1，常项方向 v(0)。
Hypotheses / conditions (verbatim): MOVING_JETS §1 参数，N 个非零普通成功点，每轴 (1−s_i t)^H=1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P501，P502 的不变空间定义。
Proof location (section numbers of this report): HORIZONTAL_ROW.md §1
Most fragile step: 先取全部有限主部，再从无穷远截取中段，低项次数按 (HR1) 检查。
Numerical checks done (what, code location, result): code/horizontal_row.py，89 组 372 列及 1478 个普通点通过。
What this does NOT show: 没有在大起点构造实际过量根的素数，也未限制最大不变空间的维数。
Inputs still missing for the target: 排除或合计真实根数过量的算术。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 反推只有给定常向量时强制的点数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-505
Lane / sub-task / target: A / 延拓对偶 / D-ARITH
Headline (one sentence): 指定常行的低阶表示会强迫足够多的真成功点。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (MJ3)、(MJ4)、(HR3) 推出 mN_*≥L+H(rD−d)−(r+2)m+1，点计于代数闭包。
Hypotheses / conditions (verbatim): (MJ4)，表示低于 m 阶且只取 v(0) 方向。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P497，P501–502。
Proof location (section numbers of this report): HORIZONTAL_ROW.md §2
Most fragile step: 无穷远取接近最大总重的一层，在此层改用正幂积和低一阶的单位测试。
Numerical checks done (what, code location, result): code/horizontal_row.py 核 264 个局部投影前的初项及 P504 公式。
What this does NOT show: 没有把所有不变分量化为该形式，亦未强迫同一短陪集。
Inputs still missing for the target: 同一短陪集内的附加条件。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 改用 T^f 同值和移位导数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-506
Lane / sub-task / target: A / all shifted power fibres / D-ARITH
Headline (one sentence): 多幂映射在所有普通点上的碰撞平方和由一次初阶满秩控制。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (FG1) codim≤W=H(d−1)+1 对每个 n≥d；(FG2) ∑(N_λ−1)^2≤2(s−1)W。存在非零 G 使 T^iG 对 0≤i≤m 均在 V_{(1+⌊log₂m⌋)(2d+⌈m/H⌉)} 中。
Hypotheses / conditions (verbatim): 任意域，s≥3 互异非零 c_i，H,d 正整数，前 s−1 个因子的 d 次齐次 H 幂在 1/c_{s−1} 的前 H 项 Taylor 系数满秩。取任意有限个不同普通点。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-497 只用于明示满秩充分条件。
Proof location (section numbers of this report): FIBRE_GENUS.md §1
Most fragile step: n 无上限才能同时给出各组全部亏损，复数几何只限复数。
Numerical checks done (what, code location, result): code/fibre_genus.py 16 套，397 组，48 次 CRT，45 次构造。
What this does NOT show: 没有把复域二点约束约化到所有 p。
Inputs still missing for the target: 高重碰撞素数的总质量。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 比较特征零和模素数同时插值的高度。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-507
Lane / sub-task / target: A / short axis / D-ARITH
Headline (one sentence): 任意短轴函数仍有集中的低阶 Taylor 行秩上界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (FG3) 中 G,TG,…,T^mG 同属该空间时 min(m+1,∑(J+1−ord_tG)_+)≤J+1+s·binom(J+1,2)。
Hypotheses / conditions (verbatim): s≥2 项 c_i 互异非零，H,f 正整数，同组不同非零普通点 t，t^f=γ，R_b 在 γ 正则，G 非零。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 无外部输入。
Proof location (section numbers of this report): FIBRE_GENUS.md §2
Most fragile step: (1−c_i t)^H 归一后须保留 t^f 不变，原目标非零。
Numerical checks done (what, code location, result): code/fibre_genus.py 核 219 组行秩及 146 个强制根。
What this does NOT show: 低秩不等于全区间没有命中。
Inputs still missing for the target: 对任意稠密命中的质量估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 找能跨越整个 J 阶限制的函数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-508
Lane / sub-task / target: A / short extension test / D-ARITH
Headline (one sentence): 稀疏短轴幂或原点函数可由短 jet 表示时，对角高接触会迫使原点值为零。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): (FG6) 下 (FG7) 全成立。若 (R_b(0)) 在 j≤J 的 jet 行张成空间内，则 F(X,0)=0。
Hypotheses / conditions (verbatim): P507 各点的 λ=[1:…:1]，各 R_b 在 0 亦正则，deg a≤L，域特征为零或 >L，F 通分后有 (T−X)^m 因子且分母在各点为单位，N>sJ，m>(s+1)J，(N−sJ)(m−(s+1)J)>(sJ+1)L。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-507 的局部展开。
Proof location (section numbers of this report): FIBRE_GENUS.md §3
Most fragile step: B_j(X,t) 可在部分 t 恒为零。先删至多 sj 个点才可估 Wronskian。
Numerical checks done (what, code location, result): code/fibre_genus.py 66 次对角约束满秩，33 次稀疏幂行列式。
What this does NOT show: 不排除任意多短轴幂且缺少指定行表示的延拓。
Inputs still missing for the target: 需一个不同于原点 jet 的求值分离。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 尝试使用实际底数替代原点。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-509
Lane / sub-task / target: A / affine spectrum / D-ARITH
Headline (one sentence): 用带重根的整数行列式给出非扭代数单位的显式对数 Mahler 间隔。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): K≥256 整数，d≤exp K 的非扭代数单位满足 ∑ln⁺|α_i|>1/(32K³)，只数各共轭一次。
Hypotheses / conditions (verbatim): α 为代数单位且非单位根，d 是最小式次数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-365 的圆分次数论证，内部重证所需的行列式方法。
Proof location (section numbers of this report): AFFINE_SPECTRUM.md §1
Most fragile step: 去掉 q 次幂合并的坏素数时，扩张次数非 q 的情形须处理原域内隐藏的 q 次根。
Numerical checks done (what, code location, result): code/affine_spectrum.py 30 个带重数子式与 9 组常数代入。
What this does NOT show: 没有给出真实整除的总价。
Inputs still missing for the target: 用在真实的同群递推。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 排除幂指标分布任意的仿射非扭根。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-510
Lane / sub-task / target: A / common recurrences / D-ARITH
Headline (one sentence): 足够多的指数对上，所有仿射三点行的公共根只有明确的小阶单位根。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (AS2) 给出首一 gcd 及每个 Φ_l 的准确重数，正重数只可能 l≤2R/(s−2)。单位根部分在 s≥3 即成立。
Hypotheses / conditions (verbatim): 整数对的 u、v、v−u 各自互异，前两列表各极差≤R，2R≤exp K，K≥256 整数，s>10^7 K^6。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-509。
Proof location (section numbers of this report): AFFINE_SPECTRUM.md §2
Most fragile step: 两端各三项都要计。若合并的最高两项指数相同，它们的符号必须相同。
Numerical checks done (what, code location, result): code/affine_spectrum.py 42080 组间隔、526 人工表和 176 真实表。小表有 25 个正次剩余因子。
What this does NOT show: 不把有理谱结论自动传到模 p。
Inputs still missing for the target: 共同表在不同素数间的指数乘积。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 跟踪实际标签的整数降秩。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-511
Lane / sub-task / target: A / affine integer index / D-ARITH
Headline (one sentence): 真实非零截面的三点行在每个相关素数上都额外降秩。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 循环宽 H 的有理秩 H−deg C_H，局部宽 W≥4R+1 的有理秩 W−deg C。对于符合相同表的素数集，其积≤6^(相应有理秩)。
Hypotheses / conditions (verbatim): p>5 素，b 模 p 阶 H，f|H，a,c,t 非零固定，点 (x,y)∈μ_f×μ_H 满足 ax+cy=t，用同一 b 标两轴。循环 s≥3，局部用 P510 全部假设。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-510。
Proof location (section numbers of this report): AFFINE_SPECTRUM.md §3
Most fragile step: 降模前先除首一 gcd。不同 p 的表必须相同才可相加。
Numerical checks done (what, code location, result): code/affine_spectrum.py 176 次循环检测，39 次局部有理秩和模秩核对。
What this does NOT show: 没有汇总不同表，不用于零目标或未经重查的低位。
Inputs still missing for the target: 跨表共同的低高度非零式。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用相邻窗口上行格的体积比较。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-512
Lane / sub-task / target: A / simultaneous lifted rows / D-ARITH
Headline (one sentence): 兼容投影和模素数约束的整格体积具有跨长度的极小空间比较。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (SM1) F_L(T∩π⁻¹S)+F_M(S+πT)≤F_L(T)+F_M(S)，且最大极小空间满足 (SM2) 和 πT_L⊂T_M。
Hypotheses / conditions (verbatim): 有限不同素数，0≤w_p≤ln p，c≥0，坐标投影 π 在各 L_p 上为到 M_p 的同构。F 如 §1，使用饱和格。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 无外部输入。
Proof location (section numbers of this report): SHIFT_MINIMUM.md §1
Most fragile step: 模 p 的核可能比整数核多，必须用像指数支付。
Numerical checks done (what, code location, result): code/shift_minimum.py 212 次比较，含 12 次垂直亏损。
What this does NOT show: 没有从降模交集非空推有理交集非空。
Inputs still missing for the target: 找到包含真实幂向量并有效压低体积的约束。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查最大极小空间在长窗口下的递推。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-513
Lane / sub-task / target: A / limitations of lifting costs / D-ARITH
Headline (one sentence): 长窗口里用低秩整数行逐素数承载幂向量，饱和体积也无法低于所需素数总价。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): (SM3) h(T)+c r(T)≥∑_{命中} ln p。c=1/8、全部命中、n≥(2r(T)+2)N 时 h(T)>U。
Hypotheses / conditions (verbatim): 任意 a≥1 维方盒边长 n≥N，素数集有限非空，模各 p 的向量由 a 个非零元的单项式给出，联合阶 D_p 满足 φ(D_p)>R。c>0，U=∑ln p，R=U/c，K=max(256,⌈ln(2+R)⌉)，N=⌈256 K³(1+1/c)(1+U)⌉。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-509、512，P-NTAIL-348 的 Mahler 初等界。
Proof location (section numbers of this report): SHIFT_MINIMUM.md §§2、3.1
Most fragile step: 同时移动若干外边坐标时要由第二个稳定步骤证明算子等式。约化时只降首一整数关系。
Numerical checks done (what, code location, result): code/shift_minimum.py 24 次周期转移，5 组范围检查，另核 P512。
What this does NOT show: 不排除非线性关系或合并后未达长度下限的短表。
Inputs still missing for the target: 能在短窗口压低不同表的联合整数指数的算术输入。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 研究差分两端的非恒秩区间。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-514
Lane / sub-task / target: A / exact powers / D-ARITH
Headline (one sentence): 原底数 9、25 上任意连通窗口的最优代价只有两个候选。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): (SM6) min F_L=min(U,ln‖y‖₂+c)，极小空间仅可为零或原幂向量的有理直线。
Hypotheses / conditions (verbatim): 整数非零底数 b_i，非负整数轴邻接连通窗口含原点，y(e)=∏ b_i^e_i，L_p 是 y 模 p 的直线，w_p=ln p，c>ln√∑(1+|b_i|)²。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-512 的记号。
Proof location (section numbers of this report): SHIFT_MINIMUM.md §3
Most fragile step: 差分有核和无核要分开，饱和整格内 y 本原。
Numerical checks done (what, code location, result): code/shift_minimum.py 360 矩形，218 有理分离中 105 仍有模命中。
What this does NOT show: 没有对不同表的共同高阶零给出排除。
Inputs still missing for the target: 要利用幂次以外的模素数约束。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 考察弱化同态行要求时的真实费用。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-515
Lane / sub-task / target: A / 非零目标的短轴计费 / D-ARITH
Headline (one sentence): 整组反向 jet 给加权恒等式所能检测的秩上限。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (JW1) 使 (JW2) 下每个共同普通点成为 s 重零；未施加 (JW2) 时全部输出系数秩 ≤(B+1) dim W max(1,m/s)，B=A+(b−1)(m−1)。
Hypotheses / conditions (verbatim): 互异线性因子及非零常数任意，允许负指数。A≥0，m,s≥1，Y,W 为常行空间并满足 (JW1)。秩上界要求特征零或大于 max(m,s)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 本篇独立。对接 P421–422。
Proof location (section numbers of this report): JET_WEIGHTS.md §1
Most fragile step: 固定一个点的正向展开还含有 c 的导数，须先交换两形式变量再取值。
Numerical checks done (what, code location, result): code/jet_weights.py，36 次反向核一致，144 个秩界与 36 个增长序列通过。
What this does NOT show: 没有证明小系数解的输出不为零。
Inputs still missing for the target: 新的非零目标估计或跨权行格压缩。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 算双因子是否允许很大的 s。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-516
Lane / sub-task / target: A / 非零目标的短轴计费 / D-ARITH
Headline (one sentence): 两极点的权条件可准确分解，出现无须长轴方程的额外重根。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 对 (1−X)^{Ha}X^{fb}，(JW1) 等价 (JW4)。0≤a≤d，s>d 时每个 t^f=γ、t≠1 的点已给全部输出 s−d 重零，不要求 (1−t)^H=C。
Hypotheses / conditions (verbatim): 特征零或 p>max(d,s) 且 p∤Hf，Cγ≠0；采用 (JW2) 与 λ_ab=C^(−a)γ^(−b)，Y,W 满足 (JW1)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P515。
Proof location (section numbers of this report): JET_WEIGHTS.md §2
Most fragile step: 选择 a 的插值损失 d 个权次数。导数仍要作用到 (1−X)^{Ha}。
Numerical checks done (what, code location, result): code/jet_weights.py，48 个核、1764 个基向量，51816 个真点项、10384 个额外项全零。
What this does NOT show: 没有把额外根计成真实命中。
Inputs still missing for the target: 利用长阶的剩余约束。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 与行数和高度条件一起检查。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-517
Lane / sub-task / target: A / 非零目标的短轴计费 / D-ARITH
Headline (one sentence): 保持原行数及次数乘高度的核算，在 H≥32 f³ 时至少一半重数必须由短轴独立产生。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): H≥32 f³ 且 C₀ℛ>HdwU、(B+1)(C₀+m)<sfU 时必须 s>2d，所以在全部 t^f=γ、t≠1 上已有 s−d>s/2 份重数。
Hypotheses / conditions (verbatim): §2 双因子方案，d≥1 是实际最大长指数，Y≠0，C₀>0，0<U≤4H，B=A+m−1。仅针对 §3 的两项费用判别。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P515–516。
Proof location (section numbers of this report): JET_WEIGHTS.md §3
Most fragile step: 区分预定的行数价格和实际同像容量，后者未证明有相同下限。
Numerical checks done (what, code location, result): code/jet_weights.py，360 组整数比较与 §§1–2 试算。
What this does NOT show: 不排除精确秩收费、多移位或更强提升。
Inputs still missing for the target: 跨过 f=H^(1/3) 的不同机制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 试共享乘积表的局部特征零提升。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-518
Lane / sub-task / target: A / 短乘积共轭 / D-ARITH
Headline (one sentence): 在全部圆分共轭上平均，行高可用指数的二范数控制。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (PT1) 的平均至多 k₀/q+C_q U ln q，(PT2) 至多 ln 2+2k/q+2C_q Z ln q，3,5 支撑时 C_q<7。
Hypotheses / conditions (verbatim): q≥3，指数非负或取正负部，各部质量≤k、二范数≤Z，c 任意模 q。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足，记号同 P486。
Proof location (section numbers of this report): PACKET_TRANSFER.md §1
Most fragile step: 先平滑单位圆，再从全部频率缩到单位，需按 gcd 分组。
Numerical checks done (what, code location, result): code/packet_transfer.py 的 455 个平方和与 45 个均值。
What this does NOT show: 不给任一指定共轭同样上界。
Inputs still missing for the target: 跨表共用的整数证书。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把共轭均值用于整个行列式。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-519
Lane / sub-task / target: A / 同时转移 / D-ARITH
Headline (one sentence): 所有短碰撞关系可在一个阈值下同时转往同一非零复根。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 无复公共根时有 (PT3)，故 ln p>2k φ(q) B 时同一 t 的整批关系在同一 γ(α) 成立。
Hypotheses / conditions (verbatim): P518 条件，q|p−1，z 本原，t 非零且避开所用 z^i，去除差式全部 T 因子。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P486、P518，SHIFT_SPACE §2.1。
Proof location (section numbers of this report): PACKET_TRANSFER.md §2
Most fragile step: 所选行的倍式须张成次数小于 2D 的整个空间，降模仍在原空间测亏秩。
Numerical checks done (what, code location, result): code/packet_transfer.py 的 1829 碰撞，77 满秩组整除通过，36 组选行不定。
What this does NOT show: 不许不同素数用不同关系共付一次。
Inputs still missing for the target: 足够多表的共同约束。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 取同一小陪集内的全部乘积。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-520
Lane / sub-task / target: A / 非零目标短群 / D-ARITH
Headline (one sentence): 给出大特征中按短群密度反推特征的显式上界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): N=10^6 K，K=ceil ln(2H)，ρ f<N 或 ρ ln p≤200 N^(5/2) ln(5N/ρ)。
Hypotheses / conditions (verbatim): K≥8，素数 p，H,f|p−1，f 仅含因子 3 和 5，a,b,t 非零，S⊆{y∈μ_f:t−ay∈bμ_H}，ρ=|S|/f。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P485、P518、P519。
Proof location (section numbers of this report): PACKET_TRANSFER.md §§3–4
Most fragile step: 取真实陪集，碰撞只从有限域向特征零单向转移，剔除可能等于平移量的一个根。
Numerical checks done (what, code location, result): code/packet_transfer.py 的 216 个陪集与 61 个参数诊断。
What this does NOT show: 不含零目标、任意提升分布，也未证明 T。
Inputs still missing for the target: ln p 和 K 同阶的素数质量。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 尝试多表低高度约束。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-521
Lane / sub-task / target: A / 原生乘积截断 / D-ARITH
Headline (one sentence): 独立配置的中心截断可由重合处的全部 Hermite 行描述。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (CP1) 的投影必达到 m_P 重，B 上各重数行独立时反向可实现任意合格整数式的非零整数倍，升秩子式给 (CP3)。
Hypotheses / conditions (verbatim): 有限个奇阶本原方向，每组取全群或本原轨道。配置和在非负整数有限集 B 中。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P455 行的整数化，反序 Newton 插值自证。
Proof location (section numbers of this report): CENTERED_PRODUCTS.md §1
Most fragile step: 第二变量排反序，比较 h+w_i 的系数后才可将配置投影合并。
Numerical checks done (what, code location, result): code/centered_products.py 5 套位移矩阵 489 个配置，线和与求值全过。
What this does NOT show: 不保证取得整数倍 1 或小高度。
Inputs still missing for the target: 跨许多方向的低高度分离。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 给出全部行满秩的有效范围。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-522
Lane / sub-task / target: A / 扭点多重插值 / D-ARITH
Headline (one sentence): 有适当幂自同构时，次数由点重数平方和及二项式检测控制。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (CP4) 的 R 下，T₀=2R+ceil((1+√s)R) 以内全部重数行独立，任意点集外求值在 T₀+1 内升秩。
Hypotheses / conditions (verbatim): P521 点集，代数闭域特征 0 或不除 D，整数 s≥2 在域非零，有自同构在 μ_D 上为 s 次幂。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P55、P355 后 JET_INDEX §2.1、P383、P521。
Proof location (section numbers of this report): CENTERED_PRODUCTS.md §2
Most fragile step: 几何不可约曲线与自同构变换的相交和重复因子的逐次插值。
Numerical checks done (what, code location, result): code/centered_products.py 的 42 套、1299 行、1680 个方向测试，初始 14 套须扩宽。
What this does NOT show: 不对任意正特征统一取 s=2。
Inputs still missing for the target: 整数核的短基。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在特征 2 强制真幂点的奇值。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-523
Lane / sub-task / target: A / 奇值分离 / D-ARITH
Headline (one sentence): 本原 3、5 支撑上，可使截断投影在所有真幂点有奇值。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (CP8) 同一配置在总次 8R+1 内，F(9^L,25^L) 对所有整数 L≥1 为奇数且收取任意匹配原生素数的相应重数。
Hypotheses / conditions (verbatim): 各 d_i>1 只含 3,5，全部标号取本原轨道。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P455、P521、P522。
Proof location (section numbers of this report): CENTERED_PRODUCTS.md §3
Most fragile step: 17 同时是 2 的幂模 3、5 部，奇阶的本原 Vandermonde 在模 2 仍可逆。
Numerical checks done (what, code location, result): code/centered_products.py 21 套模 2 矩阵，9 套整数余子式，5 次真实整除，63 组幂。
What this does NOT show: (CP3) 的对数仍可能有 N ln N，未得 T。
Inputs still missing for the target: 保奇性的低高度提升。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用平移考察模 1 的小误差。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-524
Lane / sub-task / target: A / 整群截断 / D-ARITH
Headline (one sentence): 把每轴的选项限制在短格向量时，所有配置的总和无法同时缩到平方根尺度。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): 整群非零 (CP1) 权表必有 (CP9)，同阶 d 且 λ_i≥√d/c、D_i≤c√d 时 M≥πn√d/(8c(1+2π))。
Hypotheses / conditions (verbatim): 每轴各同余类内的直径≤D_i，所有非零权的总位移落在边长 M 的方块。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P521。
Proof location (section numbers of this report): CENTERED_PRODUCTS.md §4
Most fragile step: 非零权表一定有非零二元门槛聚合，否则上尾函数张成迫全零。
Numerical checks done (what, code location, result): code/centered_products.py 的 262 格、180 个数组。
What this does NOT show: 不约束允许长选项、本原消失或只看投影相消后的宽度。
Inputs still missing for the target: 原生轨道的整体低高度。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 保留本原位移。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-525
Lane / sub-task / target: A / 方向与扭点插值 / D-ARITH
Headline (one sentence): 同一非零 Fourier 子式在增宽后同时控制行奇异值与所有素数处的 Smith 最大因子。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (TI1)–(TI3)。‖c B_W‖∞≥(4DN)^(-4t)(2N)^(-2N/t)‖c‖∞，ln a_W≤N ln N/t+2(t−1)ln D。
Hypotheses / conditions (verbatim): Θ⊂μ_D² 为共轭稳定的 N≥1 个互异点，T 次以下含等号的全部单项式在点上满行秩。1≤t≤min(N,T+1)，W=T+t−1。a_W 是各轨道整幂基直积除以次数≤W 的整求值像的 exponent。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-521–523（应用的度数选择），SHIFT_SPACE.md §2.1。
Proof location (section numbers of this report): TORUS_INTERPOLANT.md §§1、3
Most fragile step: 各处的坏行经逆 Vandermonde 中和后仍模指定幂消失。小支撑分支需单独处理，且各处使用同一子式。
Numerical checks done (what, code location, result): code/torus_interpolant.py，132 次 Fourier，33 个精确 Smith，22 个非饱和，最大因子至多 29。
What this does NOT show: 没有从实解与整解除式同时短推出共同小整解。
Inputs still missing for the target: 真值非零所需的整系数高度。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用稳定窗口控制实解与整解的距离。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-526
Lane / sub-task / target: A / 原生方向 / D-ARITH
Headline (one sentence): 给定任一方向集，低次核的真值 gcd 至多额外损失 (TI3)。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (TI4) g∞=G，G|g_(W+1)|a_W G，G 为 M 中按 Θ 匹配的全部素数幂乘积。
Hypotheses / conditions (verbatim): P525 的全部点集与参数条件。L≥1，A=(a,b)=(9^L,25^L)，M=gcd(a^D−1,b^D−1)，gcd(M,D)=1。g_j 在 Θ 消失的所有次数≤j 整式于 A 的值取 gcd。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-525。
Proof location (section numbers of this report): TORUS_INTERPOLANT.md §§2–3
Most fragile step: 准确阶可能小于 D，匹配时必须升到 p^e，不匹配时须排除所有核式偶然同余。
Numerical checks done (what, code location, result): 同脚本 46 次 exact gcd 夹逼，32 次 G>1，含 p=2。
What this does NOT show: 没有给 G 的非平凡上界。
Inputs still missing for the target: 把低次整式的最小非零真值压到原生预算。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 分析短系数核与切掉 A 的体积变化。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-527
Lane / sub-task / target: A / 原生方向与小整数式 / D-ARITH
Headline (one sentence): 同一个低次小整式在所有整点检测大求值 gcd，允许的例外点总高显式有界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (SS1)–(SS2)。给 c≥16M₀，有 8R≤j≤16R 和分轴次数<2j 的共同 P，ln‖P‖₁≤2c+10ln(16R)，在 Θ 至少二重消失。P(A)=0 迫 lnG≥c+(j−3R)H−66M₀，非零迫 lnG≤c+(j−1)H+ln j，零点数≤R/16，总 H≤2M₀。
Hypotheses / conditions (verbatim): Θ 非空互异且在有理共轭下稳定的扭点集，整数 R≥2，总次≤R−1 在点上满行秩，M₀=R ln(16R)。A=(a,b) 为任意整数点，|a|,|b|≥2，H=ln|ab|。G 为 Θ 的所有整核式在 A 的值的 gcd。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-512、513 的平移构造，P367 的 (X12)，P525–526。
Proof location (section numbers of this report): SHORT_SEPARATOR.md §§1–3、5
Most fragile step: 连续同构后的商可能包含扭点的重数以及 A 处的高阶分量。用商特征式和最后非零幂取得像中的幂行，不能要求乘因子在 A 非零。
Numerical checks done (what, code location, result): code/short_separator.py，15 组低次核，26 次核对原生 gcd，48 个含 A 的联合商检验，12 个不含 A。
What this does NOT show: 没有排除 A=(9^L,25^L) 是例外点。
Inputs still missing for the target: 真实幂点的谱排除或稀疏性。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用不同 L 和相邻窗口检查共用例外点的自相容性。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-528
Lane / sub-task / target: A / 原生方向与小整数式 / D-ARITH
Headline (one sentence): 指定点可将非零真值限制在 gcd 的小倍数，同时压低整数系数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (SS3)。存在两轴次数<32R 的整核式 F，有 0<|F(A)|≤G exp(20M₀+RH/16)，ln‖F‖₁≤90M₀+H+max(0,ln G−5RH)。
Hypotheses / conditions (verbatim): P527 的全部 Θ、R、A、M₀、H、G 条件，A 单独指定。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-525–527。
Proof location (section numbers of this report): SHORT_SEPARATOR.md §§1、4–5
Most fragile step: 只得到有理短基时，直接就近取整不能保持求值。先用两轴的差分写出 (SS12)，以保值整数式取整。
Numerical checks done (what, code location, result): code/short_separator.py，12 个保值取整测试，166 个非零取整系数，8 次一范数确有下降。
What this does NOT show: 不保证任意输入的范数严格变小，也未无条件压低 ln G。
Inputs still missing for the target: 在所需的方向密度上限下控制这些整数值。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查小高度商的联合约束。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-529
Lane / sub-task / target: A / native mixed torsion / D-ARITH
Headline (one sentence): 逐轨道独立平移强制真点上的高阶消失，并给出全部读数的权重与独立性。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (OD1) 的整解满足 (OD2) 及 (OD3)。T≥R+s 时输入条件和全部截断读数独立，未触及组的 ln q 在所有读数中总计 MΓ，亦为 (OD5) 的上限。
Hypotheses / conditions (verbatim): m 条互异奇阶轨道、A=(9^L,25^L)、L≥1、每个 q_i 的每个素数幂满足 (U1) 并两两互素。每轴次数≤T，Z 总次≤s，R 为 Θ 满秩盒边长。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 本分支 P455、P522、P527，fibrekit 基线 8f548b4
Proof location (section numbers of this report): ORBIT_DEFORM.md §§1–2、4
Most fragile step: 令 W_i=0 后截断仍可施用原生模数，回代时每个遗漏的组至少付一次 U。
Numerical checks done (what, code location, result): code/deform_orbits.py 的 34724 次整除、8 次整套升秩及 5076 次权重归属均符合公式。
What this does NOT show: 没有给出在附加读数中必有一项非零的短解。
Inputs still missing for the target: 抵消分摊损失的真点耦合。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 同时利用多个根式真点。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-530
Lane / sub-task / target: A / native mixed torsion / D-ARITH
Headline (one sentence): 即使知道精确最大原像，变形矩阵的单真点独立读数检验仍不能产生矛盾。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): Γ≤N ln(4/3)、T≥2R−1 时，(OD1) 的每个系数整盒原像大小≤(H+1)^(n-r-J)，故 (OD6) 永远失败。d_i=3^x 5^y≥2025 L² 自动满足 Γ 的条件。
Hypotheses / conditions (verbatim): 仅 §3 给定的整盒同像差方法，H≥1，r=MN。所用读数在核上独立、按 (OD5) 有理分摊、每个读数要 ln(H+1) 的模数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P529
Proof location (section numbers of this report): ORBIT_DEFORM.md §§3–4
Most fragile step: 四套不交列基对所有变形层仍可用，四次矩界作用于任意一套基。
Numerical checks done (what, code location, result): code/deform_orbits.py 的 32 套基、28 组四次矩与 54 个卷积系统直接核验。
What this does NOT show: 不涉及任意加权格方法、多个幂点或 p 处的高阶整除。
Inputs still missing for the target: 需要额外利用 (OD1) 的代数结构。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 改查整基插值与真实幂点相互作用。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-531
Lane / sub-task / target: A / coalescing grids / D-ARITH
Headline (one sentence): 多张移动网格可对同一实际素数精确叠加，允许分母彼此 p 进接近。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (MR1) 下 v_p F(A)≥(MR2) 的 w_p。它在标量 jet 约束下最优，满足 (MR3)，每处最多少一阶时有 (MR4)。可在 (D13) 以 (MR5) 为左端。
Hypotheses / conditions (verbatim): L,D 正整数，r_i 互异正整数，c_i=Lr_i−D，s_i>0，P_i 本原齐次次数 1≤m_i<s_i 或未选而 m_i=s_i。p>5 除 G(D) 且不除所用分母。(D13) 版另假设全部 r_i 奇且 (r_i,D)=1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P439–440（仅高度推论），局部赋值自足
Proof location (section numbers of this report): MOVING_ROOTS.md §§1–1.5
Most fragile step: Jet 的精确零要从高精度修正。除去首一因式的常数项使答案还须封顶。
Numerical checks done (what, code location, result): code/moving_roots.py 核 494 个矩阵、32 个小例穷举、324 个真整数向量，含 p|k!。
What this does NOT show: 对原始二元整式不主张最优。对任意 targets 与前史只用周期，未用 P-z0 或 P-proj 的额外简化。
Inputs still missing for the target: 足够低高度且不消失的整核
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验两轴折叠余数强制的非局域支撑。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-532
Lane / sub-task / target: A / binomial interpolation / D-ARITH
Headline (one sentence): 任意交换环上 sh 个连续幂余数能恢复 s 个宽度小于 hd 的多项式。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (GS1)，允许末尾移位并用二项式基，无互素和特征限制。
Hypotheses / conditions (verbatim): R 有单位，ρ 为单位，d,h,s>0 整数，全部支撑在同一宽度 <hd 的区间中。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足
Proof location (section numbers of this report): GRID_SLOPES.md §1
Most fragile step: 余项也要在 z=0 取出与左端次数成本同量的幂。
Numerical checks done (what, code location, result): code/grid_slopes.py 240 组有限域，含小特征，21 组在次边界失秩。
What this does NOT show: 不表示在一般两个变量下可直接同样解码，与 targets、P-z0、P-proj 无关。
Inputs still missing for the target: 二元非零分离或用截面缩小误差
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 沿短方向保留模数的高幂。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-533
Lane / sub-task / target: A / moving grids / D-ARITH
Headline (one sentence): 每个足够短的方向都迫使限制式的所有系数被一个高次幂整除，阶乘损失显式。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (GS2)，Q^s 整除 ((s−1)!)²F(az^v,bz^−u)，按每一 Laurent 系数。
Hypotheses / conditions (verbatim): P531 的 m 张完整网格，r_j=d+j，0≤j<m，普通值为零。u,v 互素正整数，s,h≥1，sh≤m，w<h(d+m−sh)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P532
Proof location (section numbers of this report): GRID_SLOPES.md §2
Most fragile step: (GS3) 在 n 非单位时仍为整线性变换，最高二项式系数再乘一次阶乘。
Numerical checks done (what, code location, result): code/grid_slopes.py 9975 个截断，335 个限制式核验，其中 217 个 s>1 非零。
What this does NOT show: 不表示任意稀疏原生轨道也有此因子。不依赖 targets 或 P-z0、P-proj。
Inputs still missing for the target: 扣除这些因子的有效余量
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 计全部方向的 lcm。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-534
Lane / sub-task / target: A / moving grid absolute value / D-ARITH
Headline (one sentence): 全网格以绝对值直接估计时，许多短方向的 lcm 使临界次数至少达到 d m^(2/3) 量级。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): (GS4) ln P_q>D q³ ln225 及 (GS5)。D=Ld，W≤C d m^(2/3) 时按 §3 的直接大数取界不能给 ln G(D)=o(D)。
Hypotheses / conditions (verbatim): P533 的网格，F(A)≠0，q≥512，9qW<h(d+m−sh)，sh≤m，s,h≥1。次数后果取 s=1,h=m，固定 C>0，m→∞。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P533
Proof location (section numbers of this report): GRID_SLOPES.md §3
Most fragile step: 一个模数的各种素数幂需分层选字典序最小指标，避免重复损失估错。
Numerical checks done (what, code location, result): code/grid_slopes.py 27 组去重整除与起点外向检查。
What this does NOT show: 不是对 T 或 (N) 的反例，也未排除除去已知因子。对所有 targets 历史与 P-z0、P-proj 无条件。
Inputs still missing for the target: 有算术内容的余量上界
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 改查参数化或稀疏网格。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-535
Lane / sub-task / target: A / varying polynomials / D-ARITH
Headline (one sentence): 不同网格各有一个整式时，总和的 t−1 个消失矩仍迫使下一矩有 t 次的真实共同整除。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (MG1) 蕴涵 G(D)^t | (t−1)!N，保留 p≥t 的每层。
Hypotheses / conditions (verbatim): D,d,t 正整数，有限多个 j≥0，F_j 整系数，在全部 x^(d+j)=9^(−D), y^(d+j)=25^(−D) 点为零。前 t−1 个二项式矩恒为零。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P531 的指数提升，文内给形式差分证明
Proof location (section numbers of this report): MOMENT_GRID.md §1
Most fragile step: 取双变量首齐次项后才置 u=1。有限差分首项的 p 进阶在 p=2 使用 e≥3。
Numerical checks done (what, code location, result): code/moment_grid.py 207 个核向量，533 组差分，核含非零聚合。
What this does NOT show: 不同网格同余不足以代替矩恒等式。与固定 targets、历史、P-z0、P-proj 无关。
Inputs still missing for the target: 小系数且 N 非零的独立构造
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查反向成本。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-536
Lane / sub-task / target: A / inverse moving moments / D-ARITH
Headline (one sentence): 用 2t 张网格和 2d+7t 次整式可准确取到 G(D)^t，给出含 t ln G 的显式高度。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (MG4)–(MG5)，§3 对最小一范数给出双向估计；不需共享网格短方向的额外整除。
Hypotheses / conditions (verbatim): 任意 D,d,t≥1，归一化变量，j=0,...,2t−1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P535（下界），P534（比较）
Proof location (section numbers of this report): MOMENT_GRID.md §§2–3
Most fragile step: 盒内按次数消去大系数时保留同时可解性。补偿式需在乘外因子前截断。
Numerical checks done (what, code location, result): code/moment_grid.py 35 个真实构造，最大支撑项数 15309，检验逐阶残差及高度。
What this does NOT show: G(D) 还在构造成本中，不能代作上界。未用 targets 或历史，不改 P-z0 和 P-proj。
Inputs still missing for the target: 不输入 G 的独立小高度方法
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 探查不用整张网格的秩条件以及多共同阶同一聚合。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-537
Lane / sub-task / target: A / joint support / D-ARITH
Headline (one sentence): 叠加多个幂点时任意相关的指数宽度与各点独立重数的最优比值由平方和及单对上确界控制。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (DW2)，统一常数 1 和 √2 最优，另有逐不可约式 (DW3) 和有限充分计数 (DW4)。
Hypotheses / conditions (verbatim): 正整数 L_i，实数 r,t>0，有限多个坐标非零的代数点及有理共轭不变的非负权，非零有理 Laurent 式。每个重数要求其余所有变量恒等。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足，问题源于 P444 和 P55
Proof location (section numbers of this report): DIAGONAL_WIDTH.md §§1–1.3
Most fragile step: 对参数求导只损失一组重数，其余组必须保持局部的多项式恒等。跨点互素由泛平移及 Laurent 自同构保证。
Numerical checks done (what, code location, result): code/diagonal_width.py 10396 个箱秩检验，10 个达界。
What this does NOT show: 不保证实际值非零，未指定 targets、历史或改变零目标与投影计数。
Inputs still missing for the target: 突破平方和需额外算术信息
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 改用模层联合矩。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-538
Lane / sub-task / target: A / multiscale boxes / D-ARITH
Headline (one sentence): 当 (DW5) 成立时，独立真重数与单项支撑宽度的比较连零阶也不能严格过界。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): ∑(ln G(L_i)/L_i)²≤ln9 ln25/2 时，∑s_i ln G(L_i)≤W(F)。
Hypotheses / conditions (verbatim): 沿 P444 除去最低公共单项式，只用各对在 (1,1) 的重数，费用按 (DW1) 取 r=ln9,t=ln25 再加系数 l1 对数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P537，P444 的除幂方案
Proof location (section numbers of this report): DIAGONAL_WIDTH.md §2
Most fragile step: 宽度在真正相消前取，单对损失已被 √2 覆盖。
Numerical checks done (what, code location, result): 同 P537 的有限数据，另 25<9²。
What this does NOT show: 不禁止共同约束、同余或估算实际求值，不改变 P-z0、P-proj 或任何历史。
Inputs still missing for the target: 有效的更强阶或方向信息
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查高阶共同模信息。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-539
Lane / sub-task / target: A / local image of moving moments / D-ARITH
Headline (one sentence): 在 p>t 时全部 t 层矩的余模精确分成指数 e,2e,...,te 的循环群，含两变量的作用。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (MM1)。多项式版用连续 2t 个 n，真点局部版仅需 t+1 个模 p 互异的 n。
Hypotheses / conditions (verbatim): D,d,t≥1，p|G(D)，e=v_pG(D)，p>t。取 V_n=(1,n,...,n^{t−1}) 与理想 (x^n−9^(−D),y^n−25^(−D))。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P536 的补误差构造
Proof location (section numbers of this report): MOMENT_MODULE.md §1
Most fragile step: 移位须带赋值。比较长度的上界在 J² 层只用 t+1 个不同余数。
Numerical checks done (what, code location, result): code/moment_module.py 40 个局部矩阵、100 个精度比较，p=t=2 时有失效例。
What this does NOT show: 不保证全局小系数，未限制 targets 及先前历史。
Inputs still missing for the target: 可有效应用的全局高度上界
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 读出多点切向约束。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-540
Lane / sub-task / target: A / pure log moments / D-ARITH
Headline (one sentence): 纯 log 矩传递到同一 p 进方向的各阶 Taylor 系数，每一阶保留完整的 k+1 次整除。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (MM2) 一般像条件及 (MM3) 纯矩局部充要式。不同原生阶可给同一 H(1,1) 的乘积整除。
Hypotheses / conditions (verbatim): P539 条件，0≤k<t，纯矩目标 E_k H，指数用 n=d+j，乘积只取两两互素 q_D|G(D)，其素因子大于相应 t。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P539
Proof location (section numbers of this report): MOMENT_MODULE.md §2
Most fragile step: 指数原点对齐，放开高矩时切向条件须换回逐层卷积。
Numerical checks done (what, code location, result): code/moment_module.py 2520 个作用测试，与 P539 局部全长核验。
What this does NOT show: 无统一的公共低高度提升，也未用 P-z0、P-proj 的任何额外假设或固定历史。
Inputs still missing for the target: 优化允许的矩型及方向信息
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 查更多共同模数的重数耦合。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-541
Lane / sub-task / target: A / determinant / D-ARITH
Headline (one sentence): 归一化排列宽度后约束所有原生行成比例的重数和。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 对每个 d=3^a5^b>1、(RC1) 的 S、特征零不退化的单项式阵，∑ℓ_s≤2^48 max(1,2W/d) W ∑_{gD=d} N_D/(gD^(1/50))。对 (RC4) 还要真点非零。
Hypotheses / conditions (verbatim): 指数为任意整数，W 为两个坐标分别取全体排列和极差再相加，ℓ_s 是总行数减成比例类数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足，原生接口参照 P525–528。
Proof location (section numbers of this report): ROW_COLLISIONS.md §§1–4
Most fragile step: 删高列后只在同一 g 类里缩放指数。中间顶点取不同颜色的交格唯一分解。
Numerical checks done (what, code location, result): code/row_collisions.py，431 个方阵中 107 个 W≤d，10746 次重合，检验了两步路和低行邻居的分组。
What this does NOT show: 未上界普通秩亏和消掉排列极端项后的宽度。
Inputs still missing for the target: 原生方向和真幂点整除的联合增益。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 考察多行支持的线性相关。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-542
Lane / sub-task / target: A / determinant / D-ARITH
Headline (one sentence): 有稀疏长方向集合要求行成比例法付线性宽度。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): ln d=K≥2000 时存在 (RC9) 的至少 d/(20K²) 条方向，若每条有成比例对则 W≥d/(20·2^62)，且有 W=d 的真点非零例。
Hypotheses / conditions (verbatim): d 和矩阵如 P541，方向是形式单位类。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P541。
Proof location (section numbers of this report): ROW_COLLISIONS.md §5
Most fragile step: 短向量除去公共因子后仍比对应下层阈值短，坏单位按全体方向计。
Numerical checks done (what, code location, result): code/row_collisions.py，431 个方阵中 107 个 W≤d，10746 次重合，检验了两步路和低行邻居的分组。 远端几何级数与端点由 §5 解析核对。
What this does NOT show: 不证明这些方向能全部实现为真素数。
Inputs still missing for the target: 特殊算术，或别种行列式低秩机制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 比较允许两列以上线性组合的情况。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-543
Lane / sub-task / target: A / determinant / D-ARITH
Headline (one sentence): 行成比例的整数势函数、缩放、低行与两步路小例重放。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): §6 的 431 个真值满秩矩阵通过分组和 940 次直接排列核验。
Hypotheses / conditions (verbatim): 按脚本的固定种子输入，须保留可逆的模运算。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P541。
Proof location (section numbers of this report): ROW_COLLISIONS.md §6
Most fragile step: 很短矩阵的统一常数界几乎为空，因此另查实际格距下的分组。
Numerical checks done (what, code location, result): code/row_collisions.py，431 个方阵中 107 个 W≤d，10746 次重合，检验了两步路和低行邻居的分组。
What this does NOT show: 未穷举任意行列式或所有支撑。
Inputs still missing for the target: 多行独立条件。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在新见证中检查高低列不均匀时的秩。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-544
Lane / sub-task / target: A / formal increments / D-ARITH
Headline (one sentence): 各格纤维内有足够选项时，直和所在的形式总宽度乘二维像直径有下界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (FS1) 下 24 diam(UB) ∑h_e ≥ (∑√(m_i λ_i))²，且对任意不交投影坐标对有 (FS3)。
Hypotheses / conditions (verbatim): 各秩二整格的有理张成空间成直和，U 在每个上单射，λ_i 为像格的非零最短长。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足，相邻情形 P524。
Proof location (section numbers of this report): FORMAL_STEPS.md §1
Most fragile step: 同一纤维的差界不能直接用于不同纤维，以投影极大切片的最小值逐步增加替代。
Numerical checks done (what, code location, result): code/formal_steps.py，41 个相关支撑，102 格，3550 个方向逐步检查。
What this does NOT show: 未处理有理线性相关的格组。
Inputs still missing for the target: 同一批真实幂关系在低维的相关构造。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用不满秩的形式列或仅原生分量上的消失。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-545
Lane / sub-task / target: A / formal increments / D-ARITH
Headline (one sentence): 用独立位移表示两条关系的树和稠密编码有共同次数下界。
Claim type: PROVED
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): 特征零非零 Laurent 式满足 (FS5) 则有 (FS1)，在 P544 条件下必 W_*≥(1/5)∑√(m_iλ_i)。P541 长方向上的独立编码至少付 M d^(6/25)/40。
Hypotheses / conditions (verbatim): W_* 对第 e 变量的指数极差付 max(1,|w_e|) 倍。两关系须给真格，2M 列有理独立。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P544、541、542。
Proof location (section numbers of this report): FORMAL_STEPS.md §§2–3
Most fragile step: 整格未必饱和，必须按所有陪集分块。只有真正的形式消失才能使用。
Numerical checks done (what, code location, result): code/formal_steps.py，41 个相关支撑，102 格，3550 个方向逐步检查。
What this does NOT show: 未对投影后消去公共项的成本给出同样下界。
Inputs still missing for the target: 相关低次表示的非零性、系数高度。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 利用实际模数中的并行对称。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-546
Lane / sub-task / target: A / determinant / D-ARITH
Headline (one sentence): 分块平衡投影的异标签能量可直接由互补非零子式的真实展开宽度控制。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 在 §1 的复行空间中，存在按相同标签块可逆变换后正交投影之极限 P，P_qq=I/2，∑_{q,r}‖q−r‖₁‖P_qr‖_F²≤W。
Hypotheses / conditions (verbatim): R 为 n×2n，标签在 Z²，det[R;R D(X)] 不恒零，W 仅计互补的两个非零子式（合并同次项之前）。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足。
Proof location (section numbers of this report): FRAME_ENERGY.md §§1–3
Most fragile step: 在同一真实标签内让两个对偶权用同一次右酉旋转，防止取到不同的投影能量。
Numerical checks done (what, code location, result): code/frame_energy.py，49 张真值非零表，含 29 张重复标签，1134 对互补基，77 维共同见证。
What this does NOT show: 未控制合并各同次项以后的宽度。
Inputs still missing for the target: 需处理一般秩亏的有效支撑。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 利用周期作用的各嵌入。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-547
Lane / sub-task / target: A / determinant / D-ARITH
Headline (one sentence): 所有周期和所有共同见证可同时由一个二项式最大比值控制。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 在 P546 条件下，对非负权及任意 f_s|d_s 满足 b_s>1/2，(FE2) 成立。只取见证空间 K_s 在所有本原嵌入通用的维数。
Hypotheses / conditions (verbatim): D_s、K_s、b_s 与 Λ_s 逐一定义在 §1。无周期互素要求。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P546。
Proof location (section numbers of this report): FRAME_ENERGY.md §§1、4
Most fragile step: 在同一组见证上对指标循环平移取维数平均。先在每次变换后取维数，再取平衡极限。
Numerical checks done (what, code location, result): code/frame_energy.py，49 张真值非零表，含 29 张重复标签，1134 对互补基，77 维共同见证。 另有 22 个真约数检验。
What this does NOT show: 没有把随嵌入变化的见证当共同见证。
Inputs still missing for the target: 估算一般参数相关的秩亏。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 试含若干个相位的见证。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-548
Lane / sub-task / target: A / determinant / D-ARITH
Headline (one sentence): 在 3、5 支撑上，共同见证对任意多周期只能比最优二项式好至多常数倍。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): 以 W 为价格按 k_s 收费时，正宽度的最优比值介于最佳二项式与其 900 倍。P542 族至少需 d/(20·900·128) 总宽度。
Hypotheses / conditions (verbatim): P546–547 的矩阵和共同见证，f_s=d_s，周期的素因子在 {3,5} 内。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P542、546–547、455。
Proof location (section numbers of this report): FRAME_ENERGY.md §§1、5–6
Most fragile step: 非零真值的整数表按 Hasse 先在特征零取重数后提升，子层方向不能直接收费。
Numerical checks done (what, code location, result): code/frame_energy.py，49 张真值非零表，含 29 张重复标签，1134 对互补基，77 维共同见证。
What this does NOT show: 未声称原生素数能实现 P542 族或一般行列式也有该限制。
Inputs still missing for the target: 须有变化见证或真实算术之外的新节省。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 研究二相位和负曲线。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-549
Lane / sub-task / target: A / 二项见证 / D-ARITH
Headline (one sentence): 同一行空间与扭转行空间能按支撑数加两次直径准确实现任意零和 Laurent 式及其倒式。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): VARYING_FRAME (VF1)–(VF2)，互补基宽度等于消项后宽度。
Hypotheses / conditions (verbatim): n≥2，有理非零 c_i 总和为零，q_i∈Z² 互异，b∈Z² 非零。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-546 的记法，独立代数证明。
Proof location (section numbers of this report): VARYING_FRAME.md §1
Most fragile step: 双取和漏取同时出现在一个基内时对位移 b 的系数仍在 1 至 n−1。
Numerical checks done (what, code location, result): code/vary_witness.py，24 张表、5360 项。
What this does NOT show: 未计高度与真值非零。
Inputs still missing for the target: 低宽度稀疏 H 的构造或更紧的下界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用本原根的 Gram 矩阵约束支撑数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-550
Lane / sub-task / target: A / 共用核 / D-ARITH
Headline (one sentence): 允许一个相位系数后，两个本原扭转各有二维核却可以没有任何共同见证。
Claim type: PROVED
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): §2 的单扭转核维公式，奇阶且至少三种相位时 1、2 两次扭转无共同核。
Hypotheses / conditions (verbatim): §1 同上，X^b≠1，联立时 X 为奇阶扭点、至少三种 X^{q_i}。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-549。
Proof location (section numbers of this report): VARYING_FRAME.md §§2–3
Most fragile step: 两个扭转须使用同一参数 t 和同一 y，常数 s 可各异。
Numerical checks done (what, code location, result): code/vary_witness.py，3,9,15,45 的本原根精确消元。
What this does NOT show: 并未否定对单次秩亏可能成立的同量级上界。
Inputs still missing for the target: 允许见证随相位变化时的合计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 研究在短盒上本原斜率的稀疏核。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-551
Lane / sub-task / target: A / Teichmüller 直线 / D-ARITH
Headline (one sentence): 限制到 p 进格点的直线再横向求导，可从多层扭点零和真点重数读出整数系数上的高次整除。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): TEICH_LINES (TL2)–(TL3) 的逐组、逐项赋值下界，含所有两次指数相撞的 D_p 损失。
Hypotheses / conditions (verbatim): (TL1) 支撑和重数，s 模 d 互异，同组 i 模 d 互异，p^e|G(d)，p∤d，e≥1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 本篇直接证明。
Proof location (section numbers of this report): TEICH_LINES.md §§1–2
Most fragile step: 除去 (Z^d−1) 的层要用加法权最低项无零因子，角向再分离时仍需扣除可能的 Vandermonde 损失。
Numerical checks done (what, code location, result): P-NTAIL-554 两张真点表，一张含模 p 相撞。
What this does NOT show: 非零和高度尚未合在一起。
Inputs still missing for the target: 保证小系数解至少有一个可读非零项。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 联合各角向层及真实接触阶。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-552
Lane / sub-task / target: A / 系数退化 / D-ARITH
Headline (one sentence): 真点阶过大时整除可读的系数已在特征零消失。
Claim type: PROVED
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): (TL4) 强制同组全零，非零且正读数须满足 (TL5)，S=1 无这样的单项。
Hypotheses / conditions (verbatim): (TL1) 和 §1 条件，t=|T_{s,k}|−1，λ≥t+S(R+1)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-551 的记号。
Proof location (section numbers of this report): TEICH_LINES.md §3
Most fragile step: 此时在有理斜率上必须付全部 R+1 个径向层。
Numerical checks done (what, code location, result): P-NTAIL-554 第三组秩差为 0，同时验证七个参数是否达门槛。
What this does NOT show: 不排除分组和有用。
Inputs still missing for the target: 非退化区的定量选择。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 只在 TL5 内考虑普通系数读数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-553
Lane / sub-task / target: A / 系数秩 / D-ARITH
Headline (one sentence): 最外可读系数虽然独立，真点的实际 jet 秩也不小于它们的个数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 0≤k≤K 的独立读数共 SL(K+1)(K+2)/2，真点秩下界同值。给出无非零读数保证的 (TL6) 小解。
Hypotheses / conditions (verbatim): a=9,b=25，每个 s 恰 L 项，0≤K≤w，对 k=K 有 t<r、λ≥r+S(w+t+1)。TL6 另需 N₀>M₀。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-551、552。
Proof location (section numbers of this report): TEICH_LINES.md §4
Most fragile step: 去掉真点单位因子后先按所有 Z 指数再按各角向指数分离。
Numerical checks done (what, code location, result): P-NTAIL-554 七个小参数，另有两例准确的有理秩及真点零。
What this does NOT show: 不能直接把小解高度赋给带非零系数的式子。
Inputs still missing for the target: 控制带指定系数的解。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 查能否用特殊稀疏表限制高度。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-554
Lane / sub-task / target: A / Teichmüller 反查 / D-ARITH
Headline (one sentence): 两张整系数表确认可读位置确有非零真值及多重整除，含指数碰撞。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): §5 七个 65537 域上秩测试，(11,67),(15,31) 两个整数例子准确阶 18，六项最小赋值分别 6、7。
Hypotheses / conditions (verbatim): §5 明列 I、参数与质数，e=1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-551–553。
Proof location (section numbers of this report): TEICH_LINES.md §5
Most fragile step: 65537 域只作探查及重建，最后用精确整数全部真点 jet 复算。
Numerical checks done (what, code location, result): code/teich_probe.py、code/teich_exact.py，通过，展开式一范数位长 6727、9121。
What this does NOT show: 没有一般的高度节省，例子均不计入尾部。
Inputs still missing for the target: 统一的非消失和高度控制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查可读面同时受限的情形。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-555
Lane / sub-task / target: A / 短盒本原斜率 / D-ARITH
Headline (one sentence): 能选择接近混合周期临界数目的方向，使所有至多 d^(7/6) 项的短盒多项式在其上保持定量下界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): SPARSE_UNIT (SU1)–(SU2)，含任意删去 d^(1/112)/2 条及全模数最短关系至少 d^(1/256)。
Hypotheses / conditions (verbatim): d=3^a5^b，a,b 非负整数，K=ln d≥10^6，两轴跨度均≤d/100。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 独立证明，使用同篇 P-NTAIL-557。
Proof location (section numbers of this report): SPARSE_UNIT.md §§1–4
Most fragile step: 大的公因子掩码须按整块的算子范数估计。斜率选取只在不同余类间独立。
Numerical checks done (what, code location, result): code/unit_sparseness.py，2418 个配额，七张满秩小表及 168 个块等。
What this does NOT show: 不是实际素数分布。
Inputs still missing for the target: 混合 gcd 的真实有理特化。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 研究有非零真值的稠密式。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-556
Lane / sub-task / target: A / 稀疏见证 / D-ARITH
Headline (one sentence): 允许二项变化见证的一类扭转表仍有线性宽度门槛。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): (SU1) 的族以 (VF1) 取 b=(1,0) 单表覆盖 S 除去所列例外仍须 W>d/50，2d 总可行。
Hypotheses / conditions (verbatim): P-NTAIL-555 参数，H 为非零有理系数式且 H(1,1)=0，付 (VF2) 宽度。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-549、555。
Proof location (section numbers of this report): SPARSE_UNIT.md §1
Most fragile step: 要用有理系数保证对称倒式的零也是原式的零。
Numerical checks done (what, code location, result): code/vary_witness.py 的 24 张表和 code/unit_sparseness.py 七个小盒。
What this does NOT show: 未排除表的任意乘积或一般单扭转秩降。
Inputs still missing for the target: 稠密 H 的有效高度控制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 继续检查直接有理插值。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-557
Lane / sub-task / target: A / 方向能量 / D-ARITH
Headline (one sentence): 一个稀疏短盒向量在任意 d^(3/8) 条单位斜率上至多支出 .096 的平均能量。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (SU4)，对任意单位范数系数列，取所列稀疏度和盒宽。
Hypotheses / conditions (verbatim): d=3^a5^b，K=ln d≥10^6，每轴跨度≤d/100，非零项≤d^(7/6)，|T|≤d^(3/8)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 独立 Fourier 正交证明。
Proof location (section numbers of this report): SPARSE_UNIT.md §§2–2.1
Most fragile step: 按两种素数的簇同时覆盖，双计部分可减因其为平方和。
Numerical checks done (what, code location, result): code/unit_sparseness.py，183 个簇及 28 次交叉项测试。
What this does NOT show: 不能直接套到稠密向量。
Inputs still missing for the target: 逼近真点的整数条件。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 核对是否可转给带权实际斜率。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-558
Lane / sub-task / target: A / 整数插值 / D-ARITH
Headline (one sentence): 逐素数可变重数的一元模条件有精确指数及指定点 gcd。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): §1 指数 exp U，双端截断核为整数轴，(JR1) 在次数≤m 达到。
Hypotheses / conditions (verbatim): 有限表，模 p 非零且同 p 不同节点，u 为正整数，n≥max(1,m)，截断 n>max(1,m)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 初等 CRT。
Proof location (section numbers of this report): JET_RECURRENCE.md §§1、4
Most fragile step: 次数 m−1 够取全商却可能不够取指定 gcd。
Numerical checks done (what, code location, result): code/jet_recurrence.py 检查 20 表长组合、105 gcd、30 截断，另有 19 个临界落差。
What this does NOT show: 未控制 gcd 所需高度。
Inputs still missing for the target: 低高度指定点非消失。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 极小子空间。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-559
Lane / sub-task / target: A / 极小子空间 / D-ARITH
Headline (one sentence): 双端稳定使短整式的正交补可由一个本原一元因子刻画。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (JR2) 最大极小者在某 2W≤n≤3W 如 (JR3)，有短向量两侧界，(JR4) 在 deg C≤n−m 本原式上取最大且其余极大者整除 Q。
Hypotheses / conditions (verbatim): P558 数据，整数 W≥max(2,m,√U)，实 c≥8W。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-558、367 (X12)、512 及 HANKEL §1.1。
Proof location (section numbers of this report): JET_RECURRENCE.md §§2、4
Most fragile step: 投影对偶格的体积与核均须在原实空间度量，不能把格中的小二范数当作一范数。
Numerical checks done (what, code location, result): code/jet_recurrence.py 双侧 615 次指数，432 次极小空间比较，有 2 次切换。
What this does NOT show: 未保证 Q(9)≠0。
Inputs still missing for the target: 首选极小式的整数根限制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 比较整因子。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-560
Lane / sub-task / target: A / 整数根 / D-ARITH
Headline (one sentence): 稳定极小式的每个整因子都必须获得相应的有限环指数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (JR6)–(JR8) 修订版和两侧短向量结论，不整除时 (JR6) 第二行限 k+r≤n 且只与 gcd(C,Q) 比较。
Hypotheses / conditions (verbatim): P559 的任一稳定长度，C 非零本原、次数≤n−m，(JR7) 取非零整数 a。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-558、559，HANKEL §1.1。
Proof location (section numbers of this report): JET_RECURRENCE.md §§3–4
Most fragile step: V_C 非极小只能推出其严格劣于与 V_Q 的交。初稿 b8140ce8e 的对一般 C 和重根的推论错误，反例见 §3.2。
Numerical checks done (what, code location, result): code/jet_recurrence.py，315 幂式、100 乘积、79 根、353 非根，另查 49 个空间交及 §3.2 重根反例。
What this does NOT show: 未排除指定点例外。
Inputs still missing for the target: 对真实阶全表限制例外。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 将平方质量写成一致非消失条件。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-561
Lane / sub-task / target: A / 周期标签 / D-ARITH
Headline (one sentence): 只从 25 枚举候选中心即可读取 9 的完整方向和指定值指数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (AX1)–(AX5)，每个真实 p 恰落一标，费用 U≤W²，最大节点重数和 m≤W。
Hypotheses / conditions (verbatim): p>10^7 惰性，任意预筛，g>1、k≥1 奇数，0≤r<g，权非负整数有限支撑。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-558。
Proof location (section numbers of this report): AXIS_MASS.md §1
Most fragile step: 用最早进入子群的幂，不能只检查某一次进入。
Numerical checks done (what, code location, result): code/axis_mass.py，5759 个小中心、345 个实际标签。
What this does NOT show: 尚未限制指定点指数。
Inputs still missing for the target: 跨周期非消失。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 比较高度与总平方。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-562
Lane / sub-task / target: A / 混合周期 / D-ARITH
Headline (one sentence): 方向平方和与任意表上存在指定点非零短整式有双向界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (AX6)–(AX8) 含具体常数与取整阈值，标签族可无限。
Hypotheses / conditions (verbatim): P561 之表，W≥16 如 §1，B 用次数<3W，Q 按 c=σW、σ≥8。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-561、559、560 修订 a5c060179。
Proof location (section numbers of this report): AXIS_MASS.md §2
Most fragile step: 反向控制 m 用同一 g 所有标签命中乘积，不能逐 k 付 g。
Numerical checks done (what, code location, result): code/axis_mass.py 核 9 次取整，code/jet_recurrence.py 核强制与无根。
What this does NOT show: 未证混合 3、5 标签的 B 有限，(AX8) 不支配原价。
Inputs still missing for the target: 混合标签高度常数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 尝试在同时多表中排除指定根。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-563
Lane / sub-task / target: A / 方向样本 / D-ARITH
Headline (one sentence): 共同阶至 300001 的实际 345 颗惰性素数给 X 约 0.64000457。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): 精确标签数及 X、等阶 X、质量外向区间见 §3 表。
Hypotheses / conditions (verbatim): p>10^7 惰性，D≤300001，沿用原生 gcd 完整窗。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-561、93，HEIGHT.md §4，COMPRESS.md §6。
Proof location (section numbers of this report): AXIS_MASS.md §3
Most fragile step: 先分解原生乘积并去非惰性，再求每个标签。
Numerical checks done (what, code location, result): python3 -I -B -S code/axis_mass.py；全部 345 个，含 224 个等阶、66 个 k>1。
What this does NOT show: 未外推。
Inputs still missing for the target: 无穷窗界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对照复杂方向的候选筛。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-564
Lane / sub-task / target: A / 全标签的限制 / D-ARITH
Headline (one sentence): 若不按周期或素数筛选，真实标签不能有一致次数和高度常数。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): (AX9) 与显式 y、T 产生反例表，任意固定正 a,b 均失败。
Hypotheses / conditions (verbatim): 取全部惰性 p>10^7 和所有 g,k,r，不使用 top 因子。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-562，初等 Euler 展开。
Proof location (section numbers of this report): AXIS_MASS.md §4
Most fragile step: 是同一张表要求指定点非零，且全部标签而非混合小 top。
Numerical checks done (what, code location, result): code/axis_mass.py 22 个有限 Euler 截断，另查 3≤j≤1000 的单因子。
What this does NOT show: 未反驳 T 或只含 3、5 的共阶族。
Inputs still missing for the target: 利用低 top 算术。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按真实阶区分表。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-565
Lane / sub-task / target: A / 多幂点 / D-ARITH
Headline (one sentence): 每张表有 m 个分裂根时用指定 Taylor 阶可取得 mt 重整除。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (SP1)–(SP3)、(SP6)–(SP7)，局部在 p>mt 且 p∤∏n 时无损，不需不同根模 p 仍不同。
Hypotheses / conditions (verbatim): L≥0，D,t,m≥1 整数，P 首一有理 m 次，每份 P−v 互异非零有理根分裂，F_v 为整式，(SP1)、(SP2)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-535 的推广，独立证明。
Proof location (section numbers of this report): SPLIT_MOMENT.md §§1、5
Most fragile step: 局部根间差的分母必须在负幂求和后消，而整体式另有 Δ。
Numerical checks done (what, code location, result): code/split_moment.py 6180 权读数、32 组整式，code/split_jet.py 747 个较弱条件非零样本。
What this does NOT show: 未给足够小的非零 N。
Inputs still missing for the target: 真底低高度。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 利用分裂表构形选系数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-566
Lane / sub-task / target: A / 分裂表 / D-ARITH
Headline (one sentence): 任意多组三、四次分裂表可在同一中心附近显式产生。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): §2 整数四次表 |w−d|≤5^(2J)，§2.1 有理数组分母≤1+(8J+20)^2+8J+20、位移<4。
Hypotheses / conditions (verbatim): J≥1，整数圆 d>5^(2J)，有理数组 d≥5。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-565 的输入，初等二次曲线。
Proof location (section numbers of this report): SPLIT_MOMENT.md §§2、5
Most fragile step: 排除重复根，按一个 v 的全部排列计算重数。
Numerical checks done (what, code location, result): code/split_jet.py 的 780 组整数圆和 200 组有理组数。
What this does NOT show: 未保证系数或网格次数省于幂次增益。
Inputs still missing for the target: 低高度的整式。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 估算最小解。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-567
Lane / sub-task / target: A / 局部准确程度 / D-ARITH
Headline (one sentence): 分裂表在主单位曲线上的矩商是一个双生成元关系模。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (SP8)–(SP9)，总长 e m² t(t+1)/2，第 k 分量零理想 (C^(k+1),u^(m(t-k)))，顶常数最小赋值 emt。
Hypotheses / conditions (verbatim): P565 的表，e=v_p G(D)>0，p>m(t+1)，P∈Z_p[W]，w 均 p 单位，至少 t+1 个 v 模 p 互异。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-565，和 P539 的局部方法相关。
Proof location (section numbers of this report): SPLIT_MOMENT.md §§3、5
Most fragile step: 只在模 J^(m(t+1)) 里作有限指数换元，再由极大理想中的行列式论证。
Numerical checks done (what, code location, result): code/split_moment.py，49 张局部矩阵和 111 次分量指数及常数。
What this does NOT show: 没有给曲线外全部理想的同构或全局整系数构造。
Inputs still missing for the target: 非局部高度约束。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 比较不要求全矩时的像。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-568
Lane / sub-task / target: A / 高度 / D-ARITH
Headline (one sentence): 只有 Taylor 条件的单表已能取得完整 gcd 幂和显式有界系数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): §4 参数下次数≤T，常数值集合 G(D)^T Z，(SP10) 一范数。
Hypotheses / conditions (verbatim): D,T≥1，L=0,m=1,t=T，v=w=n_w=r_w=1，P(W)=W。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-565、536。
Proof location (section numbers of this report): SPLIT_MOMENT.md §§4、5
Most fragile step: 截断后的调整只改当前和更高次，同时模商已倒转 15。
Numerical checks done (what, code location, result): code/split_jet.py 105 个构造，正负 N 均查。
What this does NOT show: 高度界含 |N|。
Inputs still missing for the target: 与 gcd 独立的高度。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查保持底数形式时的必付代价。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-569
Lane / sub-task / target: A / 形式消去 / D-ARITH
Headline (one sentence): 全部分裂表在底数独立的恒等式模型中必须付 DT 的总宽度。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): (SP11)，等号可取。
Hypotheses / conditions (verbatim): P565 中用独立的 s,h 替换 9、25，允许有理 Laurent 系数，(SP1)、(SP2) 为形式关系，N(s,h) 非零。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-565 的截断法。
Proof location (section numbers of this report): SPLIT_MOMENT.md §§4.1、5
Most fragile step: 两底按指数模 D 分块，块内的高重数是形式约束。
Numerical checks done (what, code location, result): code/split_jet.py 同步核 105 次等号宽度。
What this does NOT show: 未给 9、25 专门取值的高度下界。
Inputs still missing for the target: 两整数自身的抵消。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 研究同一变量中的数字展开。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-570
Lane / sub-task / target: A / D-ARITH / short quotient
Headline (one sentence): 有限商还未取满时，公共因子之后新增的截断指数有显式双向控制。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (SQ1)，增量 Δ_n≤U/n，g_n(BC)−g_n(B) 在全商同一差和该差加 kU/(n−b−k+1) 之间，线性式是指定点 gcd。
Hypotheses / conditions (verbatim): I⊂Z[X] 有限指数，B,C 非零本原，次数 b,k，b+k≤n。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足。
Proof location (section numbers of this report): SHORT_QUOTIENT.md §1
Most fragile step: 相减须先转到除掉 B 湮灭子的商，不能把两个下界相减。
Numerical checks done (what, code location, result): code/truncated_ideal.py，21 表 2034 个绝对比较和 657 个相对比较，371 个严格缺口。
What this does NOT show: 未说短截断无损。
Inputs still missing for the target: 指定整数的算术。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 将误差带进极小化。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-571
Lane / sub-task / target: A / D-ARITH / short recurrence
Headline (one sentence): 去掉 P559 的生成长度假设，控制任意远窗口里的强制因子。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (SQ2) 及 §2 第 1、2 点，区间 [N,N+W) 中有 n，r≤U/c，截断极大式 Q 的倍式空间由一范数≤16n^(3/2)e^c 的合格式张成或包含于其张成。
Hypotheses / conditions (verbatim): P570 的 I 且 X 在商中可逆，W≥2、N≥2W 整数，c>0，cW≥8U，|a|≥2 整数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P570，P559–560（a5c060179 修订，含 P367）。
Proof location (section numbers of this report): SHORT_QUOTIENT.md §2
Most fragile step: 投影核体积现在为 exp(−Δ_n)，须从维数价格扣除。
Numerical checks done (what, code location, result): code/truncated_ideal.py 的 240 次两端像与 240 个 gcd，另见 P559–560 对照。
What this does NOT show: 未排除真点强制根。
Inputs still missing for the target: 找到在真点非零的低次小整式。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 转为随着幂次变化的极限。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-572
Lane / sub-task / target: A / D-ARITH / separation degree
Headline (one sentence): 对数指数线性增长时，多项式系数一范数限 t² 已能恢复指定点 gcd 的对数主项。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): d(t) 为非零读数的合格式最小次数，z_t=g_t(X−a)/ln|a|，满足 (SQ3) 的两个显式误差，故 (d(t)−z_t)/t→0。
Hypotheses / conditions (verbatim): t≥1 整数，I_t 有限指数，X 在商中可逆，U(t)≤tV，V≥0 固定，|a|≥2 整数。误差用任意 ε>0 及 §3 逐字起点。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P571。
Proof location (section numbers of this report): SHORT_QUOTIENT.md §3
Most fragile step: W 可比 sqrt(U) 大，c 仅需 8U/W，充分大的 t 吸收 n^(3/2) 而不是 n²。
Numerical checks done (what, code location, result): 同 P571 的短截断核检验，§3 的临界区间由不等式证明，未枚举巨大 t。
What this does NOT show: 没有由系数小推出次数小。
Inputs still missing for the target: 实际双底算术给出的系数与次数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按整数高幂重新做数字展开。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-573
Lane / sub-task / target: A / D-ARITH / digit powers
Headline (one sentence): 取幂后重新编码，指定点收进 t 份整除而商的对数指数仅线性。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (DP1) 理想在 25 的读数 gcd=gcd(A^t,B^t,M_t)，U≤td ln(74d)，固定双生成元理想取幂则 U 按三角数增长。
Hypotheses / conditions (verbatim): A,t≥1 整数，Q 首一整数式，d≥1，根的模全为 1，B=Q(25)>0，M_t≥0 整数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足。
Proof location (section numbers of this report): DIGIT_POWER.md §1
Most fragile step: P_t 模 Q 只保留一次带余除法的余数数字，调整项要避开全部根。
Numerical checks done (what, code location, result): P576 288 个矩阵，另 P570 的 21 个固定理想对照。
What this does NOT show: 小指数不能保证小次数的非零读数。
Inputs still missing for the target: 9 的完整算术。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用 P572 转化为次数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-574
Lane / sub-task / target: A / D-ARITH / digit powers
Headline (one sentence): G(D) 的对数和双原生圆分 gcd 的对数都由最低分离次数率给出。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (DP3) 及其 Φ_h(9)、Φ_g(X) 版，误差 (SQ3)，多表整点 gcd 互素时 (DP4) 可同时计。
Hypotheses / conditions (verbatim): D,h,g 为任意正整数，t≥1 取整数；(DP4) 只对有限表并要求 X 在各商中为单位。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P572–573。
Proof location (section numbers of this report): DIGIT_POWER.md §2
Most fragile step: 读数互素给交理想的乘积读数，不要求所有理想互素。
Numerical checks done (what, code location, result): P576 的 89 个普通读数及小次数枚举。
What this does NOT show: 包含 imprimitive 赋值，未给次线性界。
Inputs still missing for the target: 非零性。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按候选素数给有限次数的模数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-575
Lane / sub-task / target: A / D-ARITH / T
Headline (one sentence): 用整数深度消掉素数对数的权重，原 T 等价于最低分离次数的二次式检验。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (DP5)–(DP7)，任意有限非负整数权得到相应真实准确阶素数个数之和，极限前误差 (DP6)。
Hypotheses / conditions (verbatim): Y≥25 整数，h,g 奇正，候选满足 Y<p≤26^φ(g)、惰性、2[h,g]|p−1。DP7 取 Y=4000000000 且无额外筛选。先固定 L 再令 t 趋于无穷。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P113，P210–211，P407，P574。
Proof location (section numbers of this report): DIGIT_POWER.md §3
Most fragile step: 第三生成元按 floor(s log_p 25) 给截断，即使素数幂重数不止一次也同价。
Numerical checks done (what, code location, result): P576 筛选式 533 次，P210 精确旧交叉计费。
What this does NOT show: 未证 (DP7) 右侧，枚举全部候选素数的代价很高。
Inputs still missing for the target: 统一的有非零读数的整式构造。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 核查固定数字进位的刚性。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-576
Lane / sub-task / target: A / D-ARITH / digit powers
Headline (one sentence): 数字理想的整点像和截断次数已用小型整数矩阵交叉检验。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): 普通式 89、筛选式 533、288 个矩阵。两种指定表 t=1,…,5 按次数≤3 一范数≤t² 扫描 405964 个叶子，次数结果见 §4。
Hypotheses / conditions (verbatim): DIGIT_POWER §4 的底数、幂次、55 与 100 上端及池 25<p≤2003。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P573–575，SymPy 1.14。
Proof location (section numbers of this report): DIGIT_POWER.md §4，code/digit_power.py
Most fragile step: 加入整数列前后是不同指数。
Numerical checks done (what, code location, result): 完整命令及结果见 §4。
What this does NOT show: 未声称进入极限的充分区间。
Inputs still missing for the target: 全范围非零。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 分析大 t 递推。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-577
Lane / sub-task / target: A / D-ARITH / digital obstructions
Headline (one sentence): 纯读数退化、多幂精确编码和循环进位有三条独立限制。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): (DP8) 可退化为单个求值同余，精确 Adams 读数需系数≥25^floor(r²/4)，真实循环进位加两种底的线性长低位仍容许 ln gcd>2D ln25/3−ln3。
Hypotheses / conditions (verbatim): (DP8) 放宽数字规则且加 A^t；多点 D 奇且精确读出 i=1,…,r；近似起点 D=3^k，k≥5，允许将 9^D 改为 x′。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足，P573 给出对比数据。
Proof location (section numbers of this report): DIGIT_POWER.md §5
Most fragile step: 近似起点的 CRT 必须从 Φ_D(25) 先除掉 3，且数位进位的极值还要排除最小值 −1。
Numerical checks done (what, code location, result): code/digit_limits.py，150 个单位、165 组多幂、5 次扰动、2970 个进位。
What this does NOT show: 未否定对真实标准数字使用每步乘 9 的可能。
Inputs still missing for the target: 真实 9^D 与 25^D 的跨幂条件。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 考虑跨 t 的不动子空间与保值条件。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-578
Lane / sub-task / target: A / D-ARITH / mixed carries
Headline (one sentence): 在标准双底数字的混合幂之间除 X−25 可保留一列 t 份和各侧列 j 份整除。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (CR1)–(CR3) 及 §3.1 的增强因子 (A/G)^(h−max J)。
Hypotheses / conditions (verbatim): D 正奇，A=9^D−1，B=25^D−1，G=(A,B)，t≥1 整数，I,J 互异行、正列号，|I|=1+|J|≥2，max I+max J≤t。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足，P573 数字记号。
Proof location (section numbers of this report): CARRY_RANK.md §§1,3.1
Most fragile step: 按导数读值后每列可减同一个第一列的有理倍，余下仍是整列。
Numerical checks done (what, code location, result): code/carry_rank.py，4530 个商、368 个整除。
What this does NOT show: 未保证任取行列读数非零。
Inputs still missing for the target: 有非零小子式。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在相位跨度中保住秩。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-579
Lane / sub-task / target: A / D-ARITH / mixed carries
Headline (one sentence): 双底真实进位在任意合格窗口有线性数量的独立列与定量非零子式。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (CR4) 对任意 q≥512 的既约二次精度分母、任一给定 q 长行窗和 1≤r≤floor(q/400) 成立；指定 r 有 §2 的有效起点。
Hypotheses / conditions (verbatim): P578 设定，δ=log_25(B/A)，p/q 既约、|δ−p/q|≤q^(−2)，t≥2q−2，0≤u≤t−2q+2。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P578。
Proof location (section numbers of this report): CARRY_RANK.md §2
Most fragile step: 循环行差的 Frobenius 上界需用无限尾项的二范数和，行列差损失一维。
Numerical checks done (what, code location, result): code/carry_rank.py，q=753,718,573 三个直接分母都通过 (CR4)。
What this does NOT show: 未保证连续列或所有子式都达到该下界。
Inputs still missing for the target: 能省去高位的选择。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验净高度。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-580
Lane / sub-task / target: A / D-ARITH / mixed carries
Headline (one sentence): 用已保住的大子式作绝对值估计无法改进 G≤A。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): (CR6)，即使用强整除去掉 A、B 的确定因子，给 G 的上界仍严格大于 A。
Hypotheses / conditions (verbatim): P579 范围内满足 (CR4) 的子式，只用 §§1,3.1 两项整除和绝对值。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P578–579。
Proof location (section numbers of this report): CARRY_RANK.md §3
Most fragile step: 第一列先除去两端必有的 A、B 份额，不能重复收费。
Numerical checks done (what, code location, result): code/carry_rank.py 三个大窗口额外检查 (CR6)。
What this does NOT show: 未排除更小的非零子式或别的精确消元。
Inputs still missing for the target: 真实值相消机制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 改查正系数 Fourier 分离与整数化。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-581
Lane / sub-task / target: A / 正系数实消失权 / D-ARITH
Headline (one sentence): 任意远离零且局部多重度至多 M 的频率表有宽度 400MB 的全正实消失权。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (PK2) 同时给出全部系数的明确上下界。
Hypotheses / conditions (verbatim): 非空有限 Θ⊂T² 关于取负对称，整数 B≥2、M≥1，点到零的最大范数距离至少 1/B，每个闭的轴平行边长 1/B 方格含至多 M 点。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 本卡直接证明。
Proof location (section numbers of this report): POSITIVE_KERNEL.md §§1–2
Most fragile step: 同色点与其负点也需分离，先处理半格点再对整对着色。
Numerical checks done (what, code location, result): code/positive_kernel.py，33 表 322 组，检查几何和及插值解。
What this does NOT show: 没有整数消失权高度界。
Inputs still missing for the target: 真实频率低局部计数和有效的整数化。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把原算术在取整对偶中定位。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-582
Lane / sub-task / target: A / 正系数实消失权 / D-ARITH
Headline (one sentence): 两个轴都取准确全阶且全部共轭同时出现时，线性局部多重度损失仍可能必要。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): §3 的 Θ 满足离原点≥rS/(3d)，边长 1/B 闭盒上界 26m，任意非零非负实消失式宽度>mB/1000。
Hypotheses / conditions (verbatim): 整数 m≥1，r 为 3 的非负整次幂，c 为≤r 的最大 5 幂，整数 S≥100m，d=3^α5^β，α,β≥1，rm|d，c|d，d≥10^4 m(rS)^2，B=d/(rm)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P581 的约定，证明独立。
Proof location (section numbers of this report): POSITIVE_KERNEL.md §3
Most fragile step: 三条同余线在小方格内的整数残差迫使精确共交，交点本身必须排除。
Numerical checks done (what, code location, result): code/positive_kernel.py，42 组参数的距离、局部提升与圆盘不等式抽检。
What this does NOT show: 不保证有任意真实素数具有这些标签，未给 T 反例。
Inputs still missing for the target: 大批标签与 9、25 的同时匹配限制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查同一短方向的共用商总价。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-583
Lane / sub-task / target: A / 正系数整数化 / D-ARITH
Headline (one sentence): 正权逐项相对取整由一个带权对偶比值控制，命中素数乘积直接给出测试向量。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (PK4) s≤ρ≤3ls 及 (PK5)–(PK6)，满足 6ls<H 时正整数范数<3H/2。
Hypotheses / conditions (verbatim): 共轭稳定的有限扭点集，非负整数盒上全正且和为 1 的实消失权 w，H>0。关于 G 和素数的断言要求各 p>5 的 §1 命中。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P581，P367，KUMMER (Z9)。
Proof location (section numbers of this report): POSITIVE_KERNEL.md §§1、4–5
Most fragile step: 变换到 D_w 的逆格后对偶向量要作正交投影，最近整数不能省。
Numerical checks done (what, code location, result): code/positive_kernel.py，p=7 的 90 个权与倍数，有限截断诊断。
What this does NOT show: 不证明真实频率有小 s。
Inputs still missing for the target: 统一的带权对偶估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 研究额外正实谱或整系数定量分离。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-584
Lane / sub-task / target: A / 扭点插值高度 / D-ARITH
Headline (one sentence): 每轴相同的坐标值只消一次可把稠密区的复插值损失降到 R ln(4d/R)+N ln(16R)/R 的常数倍。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (AL3) 的整数像 log exponent≤5E，复右逆的二范数放大≤exp(10E)。
Hypotheses / conditions (verbatim): d>1 只含 3、5，Θ 非空且共轭稳定，全部点共同准确阶 d，N 为点数，2≤R≤d，B_(R−1) 满行秩，E 如 §1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P525 (TI2)–(TI3)。
Proof location (section numbers of this report): ADELIC_PROFILE.md §§1–2
Most fragile step: 每轴第 j 短距离下界仅对相异坐标成立，原先可能逐个重复计费。
Numerical checks done (what, code location, result): code/adelic_profile.py，1040 个轴积，34 个谱检查及小表 Smith。
What this does NOT show: 未将复右逆当整数右逆。
Inputs still missing for the target: 低次整系数非零读数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用短格对偶同时处理全部代数点。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-585
Lane / sub-task / target: A / 代数点和整数高度 / D-ARITH
Headline (one sentence): 带权近度大于门槛的代数点至多 R/16 个，反过来若无稍低门槛的近点则整个消失空间有短整数张成。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (AL1)–(AL2)、(AL4)，两轴次数<j，8R≤j≤16R，c≥16E，例外附加维数 r≤R/16。
Hypotheses / conditions (verbatim): 同 P584。A 是坐标非零且不在 Θ 的任意代数点。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P367、P512–513、P525–527、P584。
Proof location (section numbers of this report): ADELIC_PROFILE.md §§1、3
Most fragile step: 对偶格只在 M 的实张成中取，所选短对偶向量在整核上可换成整数泛函。各处探针可选不同。
Numerical checks done (what, code location, result): code/adelic_profile.py，200 个有限整点例、75 次命中、183 次分歧处诊断，平移用 P527 自检。
What this does NOT show: 不排除 (9,25) 恰为例外点。
Inputs still missing for the target: 实际两阶方向不集中在该点的近度上。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 利用第二份标签样本排除所有例外。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-586
Lane / sub-task / target: A / 代数近度反例 / D-ARITH
Headline (one sentence): 只有少量全阶方向时，仍可能有有界高度代数点获得线性近度。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): (AL9) 的 |S|=φ(q)，λ≥ln Φ_d(2)>φ(d)ln2−2，满行秩要求 R>d/4。
Hypotheses / conditions (verbatim): d=3^α5^β，α,β≥1，15|r|d，q=d/r>1，A=(2ξ_q,2)，S 为 §4 的方向。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P585 的定义及直接积公式。
Proof location (section numbers of this report): ADELIC_PROFILE.md §§4–5
Most fragile step: 每个嵌入选择相应本原根和对应斜率，不能固定 j。
Numerical checks done (what, code location, result): code/adelic_profile.py，19 组 d,r。
What this does NOT show: 无真底数反例，无非负整式宽度障碍。
Inputs still missing for the target: 适用于方向分布均匀的近度上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 分乘法相关和独立两类讨论。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-587
Lane / sub-task / target: A / 个体方向近度 / D-ARITH
Headline (one sentence): 长最短关系的单个方向近度不超过 20√d(h+1)，乘法相关点还受局部角占用控制。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (RS1) 及 (RS2)，后者 λ≤4MB h(A)+2MB ln2+ln(100L)。
Hypotheses / conditions (verbatim): d>1 只含 3、5，S 为单位斜率表，A 坐标非零且不在 Θ_S。单方向界要求 d≥10^4 和 s∈G_d。后者另需每边长 1/B 闭盒占用≤M 及本原 m 给 A^m 扭、L=||m||₁，A 不两轴皆扭。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P585 的近度定义与积公式。
Proof location (section numbers of this report): RANDOM_SLOPES.md §1
Most fragile step: α^r 与 η 的幂比较时需要用同一个斜率给全部嵌入统一选 c_s。
Numerical checks done (what, code location, result): code/random_slopes.py，51 个窗口表和 306 个有限处幂关系检验。
What this does NOT show: 真实 9、25 乘法独立，不满足 (RS2) 的假设。
Inputs still missing for the target: 对独立点的多方向近度。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把 λ 上界与移位谱的有限见证联用。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-588
Lane / sub-task / target: A / 抽样方向的整数化 / D-ARITH
Headline (one sentence): 独立抽样至 d/(ln d)^2 方向量级时，能同时排除所有谱例外并给出小于线性价格的正整数核。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (RS3)–(RS6)，成功概率≥1−d^(−1/5)，共享二项式向量总长≥d/50，而 (PK1) 的正整数总价≤3·10^9 d ln K/√K。
Hypotheses / conditions (verbatim): d=3^a5^b，K=ln d≥10^60，在 G_d 中以概率 π₀ 逐个独立选择，10^4 K/√d≤π₀≤1/K²。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P581、P585、P587。
Proof location (section numbers of this report): RANDOM_SLOPES.md §§2–3
Most fragile step: 给定并集后的候选点与分配无关，一次只固定并集。移位谱第二次使用更大 R。
Numerical checks done (what, code location, result): code/random_slopes.py，199742 个点，9840 个三态指派的条件均值与大参数端点，非全规模仿真。
What this does NOT show: 不保证真实素数方向等于抽样表，不给 T 的全周期估计。
Inputs still missing for the target: 去除抽样假设并在多个阶上联立。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 分析由真实底数决定的谱例外。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-589
Lane / sub-task / target: A / 短基附加谱 / D-ARITH
Headline (one sentence): 足够高门槛的短基例外只可能是乘法独立的一对代数数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 在 (AL4) 取 c≥64E，凡不在 Θ 且幂行在 V 内的代数点的两坐标均乘法独立。
Hypotheses / conditions (verbatim): P585 全部设定，c≥64E，不要求单位方向。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P585、P587。
Proof location (section numbers of this report): INDEPENDENT_POINTS.md §1
Most fragile step: 按合格子表上总次求值秩计点，迹的平方同余使乘法关系长度的对数也可控。
Numerical checks done (what, code location, result): code/independent_points.py，24216 个特征式、5696 个相位恒等式、8640 个维数检查。
What this does NOT show: 不排除乘法独立的 9 和 25。
Inputs still missing for the target: 独立点高重分离的方法。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 转向高重低系数关系。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-590
Lane / sub-task / target: A / 高重关系和扭点 / D-ARITH
Headline (one sentence): 每个扭点用一条在 A 高重消失的整式，就能按近度估计所有共轭的命中。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (IP1) 只付每个扭点各自的一范数对数除重数再除 t，另有共轭相撞与复处项。
Hypotheses / conditions (verbatim): 沿用 (AL1)，t 为 A 的联合共轭数，整式 Pθ 在 A 至少 kθ≥1 重消失、在 θ 非零、次数 Dθ，B 如 §2。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P585 的定义。
Proof location (section numbers of this report): INDEPENDENT_POINTS.md §2
Most fragile step: 同处同扭点只留最近共轭，其余由非零坐标差积公式支付。
Numerical checks done (what, code location, result): code/independent_points.py，8712 个有限局部簇。
What this does NOT show: 不保证有可用的非零分离式。
Inputs still missing for the target: 每个扭点可达到的系数与重数之比。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 研究固定扭点上的最低渐近高度。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-591
Lane / sub-task / target: A / 高重关系 / D-ARITH
Headline (one sentence): 真点处不可约曲线的对数 Mahler 量有分轴次数的多项式下界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (HJ1) m(C)≥ln2/(2(M²+1))，M=max(16,n²+4n)。
Hypotheses / conditions (verbatim): C∈Z[X,Y] 本原且在 Q 上不可约，C(9,25)=0，选正的轴次数 n。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P402 的单位圆计算，P455 的真点迭代排除。
Proof location (section numbers of this report): HIGH_JET_PAIR.md §§1、4
Most fragile step: D 的根升 p 次幂后须仍可分，再用判别式乘法。
Numerical checks done (what, code location, result): code/high_jet_pair.py，24 个 resultant，96 次判别式。
What this does NOT show: 不估所有原生因子的总量。
Inputs still missing for the target: 互素的短整数式。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对过真点的共同因子控制 Hasse 阶数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-592
Lane / sub-task / target: A / 高重关系 / D-ARITH
Headline (one sentence): 能同时避开过真点的全部公共曲线。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (HJ2) m=H^26，I^m 内有两个非零分轴次数≤H^53、ln‖F_i‖₁≤m/(100H) 的整式，gcd 在 (9,25) 非零。
Hypotheses / conditions (verbatim): H≥10^6 为整数，I=(X−9,Y−25)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P591，P402。
Proof location (section numbers of this report): HIGH_JET_PAIR.md §§2、4
Most fragile step: 对每个因子可选不同微分轴，最后用整数网格同时避开所有因子。
Numerical checks done (what, code location, result): code/high_jet_pair.py，1024 次微分，三个 H 的抽屉参数。
What this does NOT show: 没有控制不经过真点的公共分量。
Inputs still missing for the target: 短基截断的统一估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用极小空间对真点分量取像。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-593
Lane / sub-task / target: A / 高重关系 / D-ARITH
Headline (one sentence): 每个足够高的阶数都有费率任意小且全局互素的一对关系。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (HJ3) k≥H^500，j=k³，真点到 k 阶的极小空间额外秩≤40H^131 k(k+1)/2。I^k 内有两个互素非零整式，分轴次数<j，ln‖Q_i‖₁≤k/H。
Hypotheses / conditions (verbatim): H≥10^6 与 k 为整数，I=(X−9,Y−25)，极小化 h(V)+(k/(2H))(dim V−k(k+1)/2)，V 含真点阶<k 的全部 Hasse 行。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P592，P527 (SS5)–(SS6)，P402。
Proof location (section numbers of this report): HIGH_JET_PAIR.md §§3–4
Most fragile step: 高度损失只乘像的秩。反向二项式基避免对任意 k 误用 ln k≤H^130。
Numerical checks done (what, code location, result): code/high_jet_pair.py，3 个矩形模型，10 次反向二项式，9 组参数。
What this does NOT show: 没有排除有限个共同扭点或其各自的重数。
Inputs still missing for the target: 把真实匹配乘积转成精确的单轨道短式门槛。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用两条递推检验对偶格短向量。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-594
Lane / sub-task / target: A / 高重取值 / D-ARITH
Headline (one sentence): 任意奇阶扭轨道的整数像指数精确等于真匹配乘积乘以可列出的周期素因子。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (HL1)–(HL2)。R/a=Z/q_O，[R:a^s]=q_O^s。q_O 在 p∤d 取精确匹配的全部重数，在 p|d 按去 p 部匹配恰取一次。ln‖F‖₁≥s ln q_O/φ(d) 若 F∈I^s 在该轨道非零。
Hypotheses / conditions (verbatim): d≥1 奇，(a,b,d)=1，O 为 (ζ_d^a,ζ_d^b) 轨道，A=(9,25)，I=(X−9,Y−25)，s≥1 整数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P526 的匹配，SHIFT_SPACE §2.1 圆分幂基。
Proof location (section numbers of this report): HIGH_JET_LIFT.md §§1、6
Most fragile step: p|d 时导数不再是单位，改用 Φ_d(c₀) 恰含一次 p 的局部生成元。
Numerical checks done (what, code location, result): code/high_jet_ideal.py，311 组，1244 次指数，另计 18 次周期素因子。
What this does NOT show: 没有按主轴阶或惰性拆开复合的 q_O。
Inputs still missing for the target: 上界的整数实现。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在周期高阶商环中做投影。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-595
Lane / sub-task / target: A / 高重取值 / D-ARITH
Headline (one sentence): 真点高重条件的极小空间在内窗上服从扭点低阶差分递推。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (HL6) 对两个坐标同时成立，r=ceil(12k/ln n)。若扭点幂行在 V 中，每轴阶≤2B²。
Hypotheses / conditions (verbatim): (HL3) 与 β≥0，m=H^500，B=H^3010，T=H(2B²)!，V 含阶<k 真点行，极小化 h(V)+k(β+4/H)(dim V−dim E)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P593，P527，P585，P367，P513 (SM5)，P591。
Proof location (section numbers of this report): HIGH_JET_LIFT.md §§2–3、6
Most fragile step: w 本身无需整数。先施加真点消失算子得到整数，再用长步 Hankel 消非扭。
Numerical checks done (what, code location, result): code/high_jet_ideal.py，24 组 Hankel、88 次差分、9 组大小。
What this does NOT show: 不估整个谱的总量。
Inputs still missing for the target: 要在短向量的投影上保留整值。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 清分母后以真点高重的短代表测投影。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-596
Lane / sub-task / target: A / 高重取值 / D-ARITH
Headline (one sentence): 扭点截断商中有小代表，同时保留真点的整数消失理想。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (HL9) 存在 F₀∈I^k 与 L 整式，模 J 同余、在 θ 非零、分轴次数分别 <Tr+k,<Tr，ln‖L‖₁≤(k+2r)g_O+20r ln T。
Hypotheses / conditions (verbatim): P594 的轨道，T≥2 是 d 的倍数，k,r≥1 整数，J=((X^T−1)^r,(Y^T−1)^r)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P594。
Proof location (section numbers of this report): HIGH_JET_LIFT.md §§4、6
Most fragile step: 替换为扭坐标时全体分母按幂零变量的总次数付，整式平移后保留 k 个原因子再做首一除法。
Numerical checks done (what, code location, result): code/high_jet_crt.py，1062 条导数、765 个值、63 次整商像直接检验。
What this does NOT show: 没有界住未取余的 F₀ 高度。
Inputs still missing for the target: 极小空间上的非零投影。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 将有理小代表乘上真点滤子。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-597
Lane / sub-task / target: A / 高重取值 / D-ARITH
Headline (one sentence): 所有奇阶扭轨道可用一条短整式分离，任意轨道族的高重最小费率一致趋于单轨道费率上确界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (HL4)–(HL5)。每 β≥0 有 F∈I^k，分轴次数<n，ln‖F‖₁≤k(β+5/H)，在全部 g_O≤β 处非零，在全部 g_O>β+5/H 处为零。
Hypotheses / conditions (verbatim): 全部奇阶轨道同时，H≥10^6，B=H^3010，T=H(2B²)!，k≥H^40000，n≥k⁴，10^5 H ln T≤ln n≤k/(1000H)，H,k,n 整数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P594–596，P527，P383，P591。
Proof location (section numbers of this report): HIGH_JET_LIFT.md §§2、5–6
Most fragile step: 极短投影必须精确为零。高阶漏检需用平方迭代另造有限窗内的零点。
Numerical checks done (what, code location, result): 上述两个脚本，63 次有理滤子、624 个平方及前件检验。
What this does NOT show: 上确界不控制轨道的加权和。未证明 T。
Inputs still missing for the target: 混合阶的全局算术总量。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 利用逐频率导数的不等式分析邻近轨道传播。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-598
Lane / sub-task / target: A / 轨道传递 / D-ARITH
Headline (one sentence): 一条短高重关系在父轨道非零，迫使所有素数倍子轨道的最大费率满足加权和界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (JP2) (γ−g_O) ln(20n)≥Γ_γ(O)/2，Γ 由 (JP1) 定义。
Hypotheses / conditions (verbatim): d≥1 奇数，k≥1，n≥2，F∈I^k 分轴次数<n，ln‖F‖₁≤kγ，F(θ)≠0，I=(X−9,Y−25)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P594。
Proof location (section numbers of this report): JET_PROPAGATION.md §§1、5
Most fragile step: 父理想的 p 部与子轨道在 p 的强迫整除会重叠一份，须在指数中扣回。
Numerical checks done (what, code location, result): code/jet_propagation.py，42 次子轨道约化，2420 个重叠计费例。
What this does NOT show: 未控制同一新素数处所有子轨道的费用和。
Inputs still missing for the target: 无须共同周期的反向。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对极小空间分别使用各处不同的探针。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-599
Lane / sub-task / target: A / 轨道传递 / D-ARITH
Headline (one sentence): 周期附加谱的费率可按局部距离计算，其它频率的代价由带权算子控制。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (JP3)–(JP5)，‖Kt‖_*≤12L‖t‖_*，局部滤子消掉全部其它频率到指定阶。
Hypotheses / conditions (verbatim): 任意扭点含偶阶。J≥2，L=2+ln J。t 为非负表，构造滤子时取整数重数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P594，P525，P584。
Proof location (section numbers of this report): JET_PROPAGATION.md §§2、5
Most fragile step: 低层只取 p 部满阶坐标以节省 1/φ(p^a)，p=2 的等值情形要单查。
Numerical checks done (what, code location, result): code/jet_propagation.py，282 个方向，62580 个同去 p 部比较，7132 个权重行。
What this does NOT show: 有限位的滤子不能无代价同时实现为一个整数式。
Inputs still missing for the target: 对同一最高系数应用积公式。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 先对真点施差分取整数，再读频率系数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-600
Lane / sub-task / target: A / 轨道传递 / D-ARITH
Headline (one sentence): 内窗的每个额外扭点都对应一个满足竞争性重数不等式的频率表。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (JP7) k(β+3/H)+t_η l/2≤k g_η+(Kt)_η，对表中全部非零项成立，指定点的重数正。
Hypotheses / conditions (verbatim): H≥10^6，B=H^3010，J=4B⁴，L=2+ln J，k≥H^500，n≥B^24 k⁴，48L≤l=ln n≤k/(1000H)，β≥0，指定扭点幂行在 P595 的 V 中。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P595 §§3.1–3.2 的非扭排除，P599。
Proof location (section numbers of this report): JET_PROPAGATION.md §§3、5
Most fragile step: 同一个最高系数在所有嵌入上施加不同的短差分，长步只用于复处。
Numerical checks done (what, code location, result): code/jet_propagation.py，306 个滤子验证，另用 P595 的 Hankel 对。
What this does NOT show: 没有控制所有特征分量的总秩。
Inputs still missing for the target: 将单点预算与最大子轨道相联。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对 K 走两步再截断。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-601
Lane / sub-task / target: A / 轨道传递 / D-ARITH
Headline (one sentence): 分离给定族只需父阶加权或素数和 Γ 两个条件中逐个满足一个。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (JP12) 充分，给一条分轴次数<n 的整数 F∈I^k，ln‖F‖₁≤k(β+5/H) 在给定族全部非零。全阶统一 l≥10^4H²L³ 已足。
Hypotheses / conditions (verbatim): P600 参数，奇阶轨道族中每个 g_O≤β，每个 d≤J 的轨道有 l≥10^4H²L³/d 或 l≥10^6H(L²+Γ_(β+3/H)(O))。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P598–600，P597 §5.2。
Proof location (section numbers of this report): JET_PROPAGATION.md §§4–5
Most fragile step: 只在第一步留下素数倍轨道，进一步的合数层费用按 d 乘权后的算子范数支付。
Numerical checks done (what, code location, result): code/jet_propagation.py，权重行及常数代入，P597 的有限窗检验。
What this does NOT show: 不等价于 T，必要与充分的门槛差仍在。
Inputs still missing for the target: 真实子轨道的全阶估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 将同核素数包的总高度用于 Γ。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-602
Lane / sub-task / target: A / 邻阶整除 / D-ARITH
Headline (one sentence): 同一新素数的所有方向共同逼迫的父点赋值有精确公式。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (JK1) 最小赋值 B=max(max t_λ,ceil(Σt_λ/p))，可同时取 C(θ)=p^B；相应加强 (JP2)。
Hypotheses / conditions (verbatim): 奇数阶 d 的 θ，p>2 素数且 p∤d，p+1 条线各有非负整数重数。C∈Z[θ₁,θ₂][X,Y]，C(θ)≠0，各条线的 p−1 个子点均有相应重数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P598，P525。
Proof location (section numbers of this report): JET_PACKETS.md §§1、3
Most fragile step: 降到剩余域后仍要算原指定重数，约化前须除以全部系数的最小赋值。
Numerical checks done (what, code location, result): code/jet_packets.py，400 组、3000 个方向、12 次须超过单线最大值。
What this does NOT show: 给出的局部最优值不能当成 (9) 的各方向费用和。
Inputs still missing for the target: 真实子方向个数相对最大值的节省。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 研究多层累计及其他不相邻轨道。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-603
Lane / sub-task / target: A / 邻阶整除 / D-ARITH
Headline (one sentence): 用实际同核素数幂包给出所有素数倍子轨道最大费率和的一致幂次节省。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (JK2) Γ_γ≤10^63 L^14 H^(2/3) d^(−5/6)，并有 (JK3) 的带重数包估计。
Hypotheses / conditions (verbatim): H≥10^6 整数，J=4H^12040，L=2+ln J，γ≥3/H，O 任意奇阶 d 的轨道。Γ 按 (JP1)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P317，P325，P346，P594，P599，P601。
Proof location (section numbers of this report): JET_PACKETS.md §§2–3
Most fragile step: 先从 q 中分开 p|dp 的周期部分，互素性只用在普通部分；同一格须保留素数幂的全部整除。
Numerical checks done (what, code location, result): code/jet_packets.py，36 包、864 个向量、138 个高幂、1026 个截断和及 60 次分窗。
What this does NOT show: 只取每个新素数的最大子轨道，没有给各个子方向的总费用。
Inputs still missing for the target: 真实轨道平方和相对于高重秩的节省。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对精确频率重数求和。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-604
Lane / sub-task / target: A / 混合阶秩 / D-ARITH
Headline (one sentence): 真点全部短关系在给定对数窗的额外扭点秩直接支配零线一阶质量。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (RP2) Σ1/D_p≤Σ_{S°}φ(d)g_O²/K²≤800R/k²，D=3^{2K}, k=D², n=k², β=1/D，R 只用系数盒内整数关系与所选扭点确定。
Hypotheses / conditions (verbatim): 整数 K≥3，奇阶轨道族 S 的 3^K≤d<D，S° 有普通匹配，所计不同惰性素数 p>5 的准确方向在 S。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P594，P598，P600。
Proof location (section numbers of this report): RANK_PROFILE.md §§1、3
Most fragile step: 一般奇阶须区分只有周期因子的非空轨道，不能由 q>1 一律推 g≥K/d。
Numerical checks done (what, code location, result): code/rank_profile.py，18 组截片秩，45 个标签和 69741 次归一化。
What this does NOT show: 没有小秩上界，也不控制一般非零目标或 (9) 的同轮 pair。
Inputs still missing for the target: 按 dyadic K 求和的小秩界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 从有理真点的数字像估秩。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-605
Lane / sub-task / target: A / 混合阶秩 / D-ARITH
Headline (one sentence): 在显式大盒中，任意选定轨道族的额外秩精确读出代价的截断平方和。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (RP3) B_{β+1/H}≤2(ln(n/k)/k)^2 R≤B_{β−5/H}，B_λ=Σφ(d)(g_O−λ)_+²。固定 β>0、n=k⁴ 时一致取极限为 B_β。
Hypotheses / conditions (verbatim): P600 的 (JP6)，另 ln n≥10^4 H² L³，β≥5/H，S 中 d≤J 的奇阶轨道，R 用 (RP1) 后的内方阵交维。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P600–601，P527，P604 的限制。
Proof location (section numbers of this report): RANK_PROFILE.md §§2–3
Most fragile step: 由 z_k 恢复所有频率后，还要证明余下项只有真点阶<k 的行才能按轨道取交集。
Numerical checks done (what, code location, result): code/rank_profile.py，72 次差分，111 个导数估计，3 组大参数。
What this does NOT show: β 随 k 变小时须遵守起点，特别不能直接在 (RP2) 的 n 上套反向。
Inputs still missing for the target: 不使用 g 的内窗秩独立上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 比较相邻门槛的整数像和局部谱。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-606
Lane / sub-task / target: A / D-ARITH / skew lattice
Headline (one sentence): 允许任意相对总规模，有理幂特化和双标签筛给出 (FP1)。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 记 N=Σ n_i m_i², m=max m_i, ℓ=⌈log₂(16N)⌉, W=Σ m_i ln q_i, 𝓑=max_{i,j}∏_{p|2d n_i n_j}(1+1/p)。M≥256 且 M² ln M>2·10^5 𝓑mℓ√(N/d) 时 W≤600M√(dN)，另有 (FP2)。
Hypotheses / conditions (verbatim): 指数 d 格 Λ 的子格 U_i 相对指数 n_i 为奇数。q_i>1 两两互素且与15互素，在 U_i 各格矢处 9^a25^b≡1 mod q_i。非空有限表，m_i 正整数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P83, P117, P273, P402, P424；SQUARE.md (S1)，RANK_LIFT.md (R5)。
Proof location (section numbers of this report): FRACTIONAL_PACKETS.md §§1.1–1.5
Most fragile step: 同纵坐标上的不同碰撞都须进入同一子式重数，且 p|t 仍需全额计入。
Numerical checks done (what, code location, result): code/skew_powers.py 2040 次幂点检查，code/fractional_packets.py 465 次范数、39+39 个多重降秩、25 组筛。
What this does NOT show: N≫d 时仍有约 (N/d)^(1/4) 损失。只作算术估计，任意 targets、历史、四 parity 均未使用。未截零线或从低位外推。
Inputs still missing for the target: 混合周期全部方向的平方质量。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按每个素数仅选最重子方向，估计 Γ。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-607
Lane / sub-task / target: A / D-ARITH / prime extensions
Headline (one sentence): 大父周期处用斜格把 Γ 降为 L^5(1/√d+H/d^(3/2)) 量级。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): Γγ(O)≤10^15 L^5(1/√d+H/d^(3/2))，b=(g−γ)₊ 时 Kb 在阶 d 上至多同一右侧的 10 倍。
Hypotheses / conditions (verbatim): JP6 的 H,B,J,L，γ≥3/H。父周期可偶，Γ 只取 p>2 且 p∤d。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P594, P598–601, P603, P606。
Proof location (section numbers of this report): FRACTIONAL_PACKETS.md §2
Most fragile step: 普通包装入同一方向母格，周期素因子不能进入互素分摊。
Numerical checks done (what, code location, result): code/fractional_transfer.py 658 个父格向量，2893 个门槛含 857 个偶父周期。
What this does NOT show: 没有收齐同一素数的不同方向。不改变 targets、历史、parity、零线和投影。
Inputs still missing for the target: 同深度全部方向的独立总量。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把上界用于短关系读秩。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-608
Lane / sub-task / target: A / D-ARITH / high jet rank
Headline (one sentence): 在阶至少 H 上，l 取显式 √H 乘对数幂即可分离和读秩。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (FP10) 下同一短整式分开所有 d≥D 且 g≤β₀ 的奇阶轨道，度每轴 <n，ln 范数≤k(β₀+5/H)。并有 B_{β+1/H}/4≤2(s/k)²R≤4 B_{β−5/H}。
Hypotheses / conditions (verbatim): JP6，D≥1，l≥max(10^5 L,10^19 L^5 H D^(−1/2)(1+H/D))，β₀≥0，秩取 β≥5/H，族的奇阶 D≤d≤J。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P600–601, P604–605, P607。
Proof location (section numbers of this report): FRACTIONAL_PACKETS.md §3
Most fragile step: 所有频率都参与第二步估计，内窗独立后才舍去小阶。
Numerical checks done (what, code location, result): code/fractional_transfer.py 96 组窗口核对，764 次截断。
What this does NOT show: 尚未压到 RP2 的小窗口。没有就任意 targets 或历史作额外假设，P-z0、P-proj 不改。
Inputs still missing for the target: 独立的小秩上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 估计混合阶谱在短关系空间中的高度。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-609
Lane / sub-task / target: A / 实权方向 / D-ARITH
Headline (one sentence): 用所有既约分数的最小剩余重数平方计同一批真实同余。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): WEIGHTED_CONTACTS (WC1) 的 z 对任意正实权满足 Σ jt z(j,t)^2≤600m ln(64N₀)√(N/d)。
Hypotheses / conditions (verbatim): Λ≤Z² 指数 d，U_i≤Λ 的相对指数 n_i 奇，有限非空，q_i>1 两两互素且与 15 互素；9^a25^b≡1 mod q_i 对全部 (a,b)∈U_i 成立。j≥t≥1,(j,t)=(t,2d)=1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-48,117,273,402,424,606
Proof location (section numbers of this report): WEIGHTED_CONTACTS.md §§1–1.3,2.1
Most fragile step: 不同因子交叉时需截断每个 C 的分配量，不能要求 P 与 [2]P 互素。
Numerical checks done (what, code location, result): code/weighted_contacts.py 核 363 个合流行列式、72 个局部交、208 组重合因子、2208 个导数范数。
What this does NOT show: 不保证下降到 √(dN) 而无损。
Inputs still missing for the target: 整批方向的大尺度增强。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把门槛按实际权重分层。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-610
Lane / sub-task / target: A / 方向权 / D-ARITH
Headline (one sentence): 取四次加权筛后，允许有任意大公分母的平均权。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (WC6) 下 W≤1000M√(dN)。
Hypotheses / conditions (verbatim): P609 的整表及实权，W₀=Σ ln q_i，μ=W/W₀，B₄ 见 §2，M≥256 且 M²ln M>4·10⁵ B₄ ln(64N₀)m√(N/d)/μ²。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-606,609
Proof location (section numbers of this report): WEIGHTED_CONTACTS.md §§2–2.1
Most fragile step: 须保留有效质量平方及活跃分子长度平方，故四个标签。
Numerical checks done (what, code location, result): code/weighted_contacts.py 的 25 组筛和 22 段枚举通过。
What this does NOT show: 未证明原 (9) 的有效尾。
Inputs still missing for the target: 仍有大相对指数的四分之一次损失。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 试控制导致高重的真实分支。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-611
Lane / sub-task / target: A / 多幂点 / D-ARITH
Headline (one sentence): 高重分支上整段有理展开的共同高度只需初始高度除以重数及步数的多项式。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): h_b≤32(s+1)²(r/g)³(h/r+s ln 2)+2 ln(2¹⁵s²)，h 可用总次 sr 截断后的一范数对数。
Hypotheses / conditions (verbatim): F∈Z[X,Y] 非零，原点阶 r>0。s≥2 整数，b=Σ_{1≤i<s} c_i X^i 为有理系数。F(X,b+Z) 的 (1,s) 初形 Z 次数 l 满足 g=2l−r>0。h_b 为 (1,c_1,…,c_{s−1}) 的对数最大范数射影高度。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 本条自证，应用动机来自 P-NTAIL-173。
Proof location (section numbers of this report): BRANCH_HEIGHT.md §§1–1.5
Most fragile step: J 自身不一定含指定的单项式，须由整依赖推出 (BH2) 再估截断子空间的 Plücker 高度。
Numerical checks done (what, code location, result): code/branch_height.py 标准库。2880 权次、104 包含、50 个 Gram 子式、390 个模检验及 9 个不能取零补偿的实例。
What this does NOT show: 并未构造出这样的分支，也未排掉真点远高于扭点重数的情况。
Inputs still missing for the target: 需要将局部精度和有理分支联系并消除次数过高的情形。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 证明公共有理方向反复吹起后的精度。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-612
Lane / sub-task / target: A / 公共切向 / D-ARITH
Headline (one sentence): 用格基系数确定唯一重线及偏离该线的全部模数损失。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (CB1) 强迫重数 k>(1−δ/8)m 的唯一有理线，斜率高至多 h/k，例外对数和至多 2h/(δm)。
Hypotheses / conditions (verbatim): 有限非空素数表，0≠γ_p∈p Z_p²，G 有理且在每 p 整，在各 γ_p 至少 m 重，原点阶 r≤(2−δ)m，0<δ≤1，首项按 §1 取整后 h=ln‖H‖₁，(δm/8)Σlnp>h+r ln8。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-117,170,173,174
Proof location (section numbers of this report): COMMON_BRANCH.md §§1,2.4
Most fragile step: 必须先用两列格得到高重，才能让坏方向的内容各付约 m 位。
Numerical checks done (what, code location, result): code/common_branch.py 1008 个二列式与 84 个内容例。
What this does NOT show: 未控制 r 超过两倍的情形。
Inputs still missing for the target: 共同连续精度。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 反复吹起，排除中途竖直。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-613
Lane / sub-task / target: A / 共用位数 / D-ARITH
Headline (one sentence): 真点初阶低于两倍扭点重数时，足够多匹配素数迫使不同幂点共用给定长度的有理展开。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (CB3) 下有 (CB4)，共同高度≤A，删去对数质量≤4JT/δ，同 γ_p 数据下各合格 F 一致。
Hypotheses / conditions (verbatim): P612 的位移，F 非零整数式，在各 γ_p 至少 m 重，原点阶 r≤(2−δ)m，s≥1 整数，J=s+4，h=ln‖F_{≤(s+2)r}‖₁，A=10⁴J³δ⁻³(1+h/m)，T=32J²A，W=Σlnp>1000 JT/δ。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-406,611,612
Proof location (section numbers of this report): COMMON_BRANCH.md §§2–2.4
Most fragile step: 中途竖直需再吹一次以获阶数矛盾；最后多检验一次首线，不能把非零坐标误当赋值恒定。
Numerical checks done (what, code location, result): code/common_branch.py 180 个坐标、108 次真提升、25 次边界尖点与 90 个端点。
What this does NOT show: 未证每个面板可得这些非零 F，也不能凭小例推出同一有理线。
Inputs still missing for the target: 高阶情形的独立界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 试直接算截断理想余模的局部长度。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-614
Lane / sub-task / target: A / 截断相交 / D-ARITH
Headline (one sentence): 任意初阶下，多个局部真位移同时对截断理想的饱和指数有显式要求。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 对截断次数 K、余秩 I_K，(NC1) 给出 v_p(d_J) 的下界，单点项为 e_j(E(K,m_j)−m_j I_K)，相互损失一般不能删。
Hypotheses / conditions (verbatim): K≥1 整数，有限族二元整式及全部单项式倍截断至总次<K。γ_j∈(pℤ_p)² 互异非零，诸原式在 γ_j 有总阶≥m_j≥1，e_j 为坐标最小赋值。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足。
Proof location (section numbers of this report): NILPOTENT_CONTACTS.md §§1–1.2,2.1
Most fragile step: 饱和模的逆像必须是理想，幂零算子给的是余核上界。
Numerical checks done (what, code location, result): code/nilpotent_contacts.py 144 个精确长度与 480 个饱和指数，24 个需扣损失。
What this does NOT show: 无公共分支可延长的结论。
Inputs still missing for the target: 各幂点的长度合计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 沿高度先后合并诸式。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-615
Lane / sub-task / target: A / 行次序 / D-ARITH
Headline (one sentence): 低高度组只需按新增秩支付，单点的截断交数至少线性随质量高度比增长。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (NC2) 及 (NC3)。R=mW/h≥16 时 K=⌊Rm/4⌋，得 I_K≥Rm²/32。
Hypotheses / conditions (verbatim): (NC2) 为 P614 模型，分 t 组，0≤h_1≤…≤h_t 为各组截断后一范数对数上界。(NC3) 每个选定素数一个非零位移、所有式至少 m 重，W=Σe_p ln p>0，共用高度上界 h。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-611,614
Proof location (section numbers of this report): NILPOTENT_CONTACTS.md §§2–2.1
Most fragile step: 只对满所取空间秩的独立行计行格指数，秩不足时须保留饱和余模。
Numerical checks done (what, code location, result): code/nilpotent_contacts.py 72 组真周期位移，24 组剩余秩正。
What this does NOT show: 不能把交数当单式消失阶。
Inputs still missing for the target: 共用 K 时的幂分布。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对 j 递增的诸式用同一截断。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-616
Lane / sub-task / target: A / 全幂点消元 / D-ARITH
Headline (one sentence): 在互有平方拉回因子的情况下，可取同一对保重式给全部奇阶扭转幂点的局部长度定价。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 存在 §1 的 F,G，满足 (PF1) ∑φ(l)jt I≤600 mℓ₀√(N/d)，含竖直分量。
Hypotheses / conditions (verbatim): Λ⊂ℤ² 指数 d，有限非空表 U_i⊂Λ 奇相对指数 n_i，q_i>1 两两互素，(q_i,15)=1，Q(U_i)≡1 mod q_i，p|q_i⇒n_i|p−1。m_i 正整数，s/r<N₀，t 与 2dl 互素，j≥t，(j,t)=1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-48,117,424,609
Proof location (section numbers of this report): POWER_FILTRATION.md §§1–1.3,4.1
Most fragile step: 用平方有向图二染色后再消共同因子，竖直分量需另计内容。
Numerical checks done (what, code location, result): code/power_filtration.py 32 个长度测试含 24 个正例，2 组公共因子。
What this does NOT show: 无幂点剩余秩必大的结论。
Inputs still missing for the target: 在同一分母下强迫非零支付。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 引入各分子的余秩。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-617
Lane / sub-task / target: A / 行次序 / D-ARITH
Headline (one sentence): 固定分母后按分子逐步加行，全部前缀的余秩提供一个新的调和因子。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (PF4) 对每个旋转轨道与合格分母成立，M_t 为 §2 的保留平方权质量。
Hypotheses / conditions (verbatim): Λ⊂ℤ² 指数 d，有限非空表 U_i⊂Λ 奇相对指数 n_i，q_i>1 两两互素，(q_i,15)=1，Q(U_i)≡1 mod q_i，p|q_i⇒n_i|p−1。m_i 正整数，s/r<N₀，t 与 2dl 互素，η∈∪H_i，l=ord η。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-614,615,616
Proof location (section numbers of this report): POWER_FILTRATION.md §§2–2.3,4.1
Most fragile step: 各分子用同一 p 进位移，未既约的中间步用秩单调性补齐。
Numerical checks done (what, code location, result): code/power_filtration.py 648 组真阶行列式，每组初次余秩均正，另有 448 组整部比较。
What this does NOT show: 不保证个别幂的高阶消失。
Inputs still missing for the target: 对全部分母和扭转合计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 平方展开两个标签再筛互素分母。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-618
Lane / sub-task / target: A / 多幂点 / D-ARITH
Headline (one sentence): 对数平方收益和奇阶扭转可同时保留且允许任意正实权。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (PF7)、(PF8)。单取平凡扭转得 M≥10³² 时 M²ln²M≤2·10¹³ B_* ℓ₀√(N/d)/m，M=W₂/(m√(dN))。
Hypotheses / conditions (verbatim): Λ⊂ℤ² 指数 d，有限非空表 U_i⊂Λ 奇相对指数 n_i，q_i>1 两两互素，(q_i,15)=1，Q(U_i)≡1 mod q_i，p|q_i⇒n_i|p−1。m_i 任意正实数，其余记号见 §§1,2,3。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-606,616,617
Proof location (section numbers of this report): POWER_FILTRATION.md §§3,4.1
Most fragile step: 先连续延拓无截止式。互素禁集加入两个 prime power 的底数。
Numerical checks done (what, code location, result): code/power_filtration.py 9 组定向互素和，28856 个保留分母。
What this does NOT show: M 小时无强制信息。
Inputs still missing for the target: 改变 N 的指数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 测试扭转重合。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-619
Lane / sub-task / target: A / 混合阶 / D-ARITH
Headline (one sentence): 共同含有的小 3、5 幂因子数可再乘入左边。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 以 R 计 ≤√M 的 3,5 光滑共同因子，有 (PF9)。
Hypotheses / conditions (verbatim): Λ⊂ℤ² 指数 d，有限非空表 U_i⊂Λ 奇相对指数 n_i，q_i>1 两两互素，(q_i,15)=1，Q(U_i)≡1 mod q_i，p|q_i⇒n_i|p−1。m_i 任意正实数，全部 H_i 循环，M=W₂/(m√(dN))≥10⁶⁶。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-618
Proof location (section numbers of this report): POWER_FILTRATION.md §§4–4.1
Most fragile step: 同一阶的角度只取互素幂轨道一次。
Numerical checks done (what, code location, result): code/power_filtration.py 225 个方向样本。
What this does NOT show: 不能据此排除 n/ln²n 个均布方向。
Inputs still missing for the target: 处理近满的稀疏方向。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对大量角度共享高度再做整数分析。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-620
Lane / sub-task / target: A / 低次扭点消元 / D-ARITH
Headline (one sentence): 低秩相关集在任意特征下被一组含许多点的低次曲线覆盖。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (VP3)–(VP5)。若 T≥1000、T≥1000Dρ、T≥100√N 则复数求值满行秩。真实完整方向满足 ρ≤6/ln D。
Hypotheses / conditions (verbatim): (VP4) T≥10⁴L，L≥1，有限互异平面点有系数全非零的关系至 3T 次，h_S(T)<LT。应用时 Θ 为准确 D=3^a5^b>1 的完整互素幂轨道并，ρ 见文首。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-117,424,437,525
Proof location (section numbers of this report): FINITE_PLACES.md 文首、§§1–1.4
Most fragile step: 对绝对分量使用平方时要同时共轭系数，不能假设子集在平方下稳定。
Numerical checks done (what, code location, result): code/witt_probes.py 70 组极小相关投影。code/local_denominators.py 660 组二项式占用检验。
What this does NOT show: 不控制特征改变后的全部秩。
Inputs still missing for the target: 非分歧素数上的大缺额。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用局部群的幂映射检验。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-621
Lane / sub-task / target: A / 扭点公共分母 / D-ARITH
Headline (one sentence): 小素数处的最大 Smith 因子要么很小，要么有许多同方向的子式损失。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (VP6) 对全部 ℓ≤D^(1/8) 成立。ℓ∤D 时另有 (VP8)，只要求 (VP6) 的首项失效。
Hypotheses / conditions (verbatim): (VP0) D=3^α5^β≥2^10000000，H=D^(1/100000)，L=H²，D/H²≤T≤3D，T≥1000Dρ，T 正整数，B_T 满行秩。轨道要求完整，辅助素数不限惰性。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-117,525,620
Proof location (section numbers of this report): FINITE_PLACES.md §§2–2.3
Most fragile step: 分歧处不能将点强行分开，必须先按系数赋值的空隙截轨道，再处理最短向量重合。
Numerical checks done (what, code location, result): code/local_denominators.py 1296 个带权子式、318 个放大、19 次使用第二向量、108 个基本域、71 个全群与 380 个小幂。
What this does NOT show: 尚未合并 ℓ>D^(1/8)。
Inputs still missing for the target: 大特征和高次提升。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用先变换指数、再检查非零性的方法。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-622
Lane / sub-task / target: A / 大特征低次曲线 / D-ARITH
Headline (one sentence): 幂指数取余后先证各块的 Wronskian 非零，得到非例外特征上的曲线点数幂次节省。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (WC1) #V(C)∩μ_D²≤D/H⁴。
Hypotheses / conditions (verbatim): D=3^α5^β≥2^10000000，H=D^(1/100000)，辅助素数 p>H^12500，C 在特征 p 的代数闭域上不可约、支撑差张满二维、次数 c≤H³。不存在 1≤u≤H³⁰、|v|≤H¹²⁰ 的整数对使 p|uD−v。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-437,620
Proof location (section numbers of this report): WITT_CURVES.md §§3–3.3,4.5
Most fragile step: 普通线性无关不一定随单项式乘 p 次幂保留，须在次数积小于特征时先固定导数阵。
Numerical checks done (what, code location, result): code/witt_probes.py 576 次移指数、108 组普通块、12 组参数。
What this does NOT show: 不包括 p 与 D 的短线性同余。
Inputs still missing for the target: 验谐振特征。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用 Teichmüller 提升第二位。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-623
Lane / sub-task / target: A / 第二位 / D-ARITH
Headline (one sentence): 大特征下即使有短同余，满足一次额外低次关系的 Teich 提升点也远少于 D。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (WC4) 对任意一份固定的整提升、非常数线性投影及任意非零 F(S,Z) 次数≤H²³¹，命中点数<D/H²²³。
Hypotheses / conditions (verbatim): D=3^α5^β≥2^10000000，H=D^(1/100000)，辅助素数 p>H^12500，C 在特征 p 的代数闭域上不可约、支撑差张满二维、次数 c≤H³。存在 1≤u≤H³⁰、|v|≤H¹²⁰ 的整数对使 p|uD−v。Ĉ 同次，z(P)=Ĉ(P̂)/p mod p，F(x_*(P),z(P))=0，x_*=X+aY 在 C 非常数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-437,463 (§1 前置初等代数),620,621,622
Proof location (section numbers of this report): WITT_CURVES.md §§4–4.5
Most fragile step: 第二套泛点代入 X^p,Y^p 时必须用低次空间在 p 次幂域上的独立性，导子先作用再按片替换。
Numerical checks done (what, code location, result): code/witt_probes.py 2416 个提升、24 次导数恒等式、72 个 Witt 块、980 次像次数比较。
What this does NOT show: 不预设每一点都服从这样的 F。
Inputs still missing for the target: 须从极小坏行构造 F。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 通过掩去其它分量并除 p，以新的坐标取秩。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-624
Lane / sub-task / target: A / 大素数同时放大 / D-ARITH
Headline (one sentence): 先固定低精度关系的所有可能支撑，再除以素数读出一层受控的额外坐标。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (VP9) 任意非零 N 阶子式 Δ、ℓ>D^(1/8)，m=v_ℓ(a_{5T})≤4v_ℓ(Δ)/(LT)，或 ℓ 满足 (WC0) 且 m≤D/H²⁰⁰。
Hypotheses / conditions (verbatim): D=3^α5^β≥2^10000000，H=D^(1/100000)，K=ln D，L=H²，Θ 为互异本原 D 轨道的非空并，N=|Θ|，ρ=max_{w≠0} #{O:w∈Λ_O}/‖w‖∞，D/H²≤T≤3D，T≥1000Dρ 为整数，总次 B_T 满行秩。 a_j 取整数求值商的 exponent。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-525,620–623
Proof location (section numbers of this report): FINITE_PLACES.md §§5–5.2,5.4
Most fragile step: 逐次整除会引入新支撑。还需给被遮住的点在除完后留一位精度。
Numerical checks done (what, code location, result): code/witt_probes.py 70 个极小相关集、60 个除法层、48 组掩坐标，含 12 组最后一位的反查。
What this does NOT show: 没有直接估计真正的匹配乘积。
Inputs still missing for the target: 合并所有局部指数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用同一子式求和。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-625
Lane / sub-task / target: A / 低次指数 / D-ARITH
Headline (one sentence): 真实双底数轨道的低次求值中，全部额外素数幂的对数在明确起点后有幂次节省。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (VP1) ln a_{5T}≤T/H。(VP12) 每个正整数 s，对 A=(9^s,25^s) 和匹配 Θ 的全部 gcd 因子之积 G_A，0≤ln g_{5T+1}(A)−ln G_A≤T/H。每轨匹配至少一个 (9,25) 完整阶的素数时 ρ≤6/K。
Hypotheses / conditions (verbatim): D=3^α5^β≥2^10000000，H=D^(1/100000)，K=ln D，L=H²，Θ 为互异本原 D 轨道的非空并，N=|Θ|，ρ=max_{w≠0} #{O:w∈Λ_O}/‖w‖∞，D/H²≤T≤3D，T≥1000Dρ 为整数，总次 B_T 满行秩。 g_j 取次数≤j 在 Θ 消失的全部整式在 A 的 gcd。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-525,526,620–624
Proof location (section numbers of this report): FINITE_PLACES.md 导言、§§5.3–5.4
Most fragile step: 同一子式只许用一次，例外素数求和须计对数，压缩造成的额外指数与匹配本身分开。
Numerical checks done (what, code location, result): code/local_denominators.py、code/witt_probes.py 详见 §5.4，含真实 14 个核 660 个二项式检验，另核 H≥2^100 的参数不等式。
What this does NOT show: 未压缩 G_A 本身，未连接起点至有限证书，未解决 T。
Inputs still missing for the target: 同时在复数处控制近关系，并处理真值高度。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把复数处小关系疏化后在局部格窗上计数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-626
Lane / sub-task / target: A / 稀疏化和陪集 / D-ARITH
Headline (one sentence): 一条极小矩近关系可压到 DH⁸ 个非零行，线上插值按碰到的不同陪集而非不同点付费。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (AW2) 若中心 ±8T 的最大行矩≤e^(−M) 且权重最大模为 1，则 ±4T 有支撑≤DH⁸、最大模为 1、精度 e^(−M/20) 的行。(AW3) 本原方向长度 r≤H⁸⁶，线上分离任一点的频率≤T，对数一范数≤A(R)。
Hypotheses / conditions (verbatim): D=3^α5^β≥2^10000000，H=D^(1/100000)，K=ln D，L=H²，Θ 为互异本原 D 轨道的非空并，N=|Θ|，ρ=max_{w≠0} #{O:w∈Λ_O}/‖w‖∞，D/H²≤T≤3D，T≥1000Dρ 为整数，总次 B_T 满行秩。 R=N/φ(D)，A(R)=R ln(eD/R)，M=10^6 A(R)+D/H⁴。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-525,620
Proof location (section numbers of this report): ARCH_WINDOW.md §§1.1–1.2
Most fragile step: 最初放大须用未裁剪的行。陪集内准确 Fourier 分离，幂次可逐个换掉法向频率。
Numerical checks done (what, code location, result): code/arch_window.py 108 组稀疏行及 93 组对偶奇异空间诊断、5323 个陪集插值、13265 次频率提升。
What this does NOT show: 未直接控制任意不成线的簇。
Inputs still missing for the target: 需把整线插值转换成局部窗内的界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在法向的形式级数中取行列式。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-627
Lane / sub-task / target: A / 线上矩 / D-ARITH
Headline (one sentence): 带共同法向的显著点过多会迫使一个低次多项式在 1 同时小且有下界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (AW4) 在 (AW2) 下任一 (AW3) 直线上 |w_P|≥e^(−m/4) 的点数都小于 ⌈H^200⌉。
Hypotheses / conditions (verbatim): D=3^α5^β≥2^10000000，H=D^(1/100000)，K=ln D，L=H²，Θ 为互异本原 D 轨道的非空并，N=|Θ|，ρ=max_{w≠0} #{O:w∈Λ_O}/‖w‖∞，D/H²≤T≤3D，T≥1000Dρ 为整数，总次 B_T 满行秩。 R=N/φ(D)，M=10^6 R ln(eD/R)+D/H⁴，m=⌊D/H²⁰⌋，w 满足 (AW2)，直线 X^uY^v=ω，ω^D=1，(u,v)=1，max(|u|,|v|)≤H⁸⁶。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-626
Proof location (section numbers of this report): ARCH_WINDOW.md §2
Most fragile step: 行列式次数只按整线外的点计，t=1 的下界须先截到实际次数再与级数比较。
Numerical checks done (what, code location, result): code/arch_window.py 252 次整行列式与截断系数逐值一致，187 组小因子计数，28926 个线上取值。
What this does NOT show: 不单独排除非线性簇。
Inputs still missing for the target: 局部窗中用精确整数格和位移交数控制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 抽出低次相关分量。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-628
Lane / sub-task / target: A / 复数处 / D-ARITH
Headline (one sentence): 从大窗中的整数坐标读低次矩，整数秩和局部放大排除近关系，给出复插值损失上界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (AW1) 对任意非零复行 c，中心频率 ±8T 每轴的最大矩模 > exp(−M)‖c‖∞。
Hypotheses / conditions (verbatim): D=3^α5^β≥2^10000000，H=D^(1/100000)，K=ln D，L=H²，Θ 为互异本原 D 轨道的非空并，N=|Θ|，ρ=max_{w≠0} #{O:w∈Λ_O}/‖w‖∞，D/H²≤T≤3D，T≥1000Dρ 为整数，总次 B_T 满行秩。 R=N/φ(D)，M=10^6 R ln(eD/R)+D/H⁴。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-437,620,626–627
Proof location (section numbers of this report): ARCH_WINDOW.md §§3–3.4,5
Most fragile step: 整数矩从整幂对数级数取得。只用完整共轭表和整数格上两个不同的非零子式，不可在删行扭点表假定整数下界。
Numerical checks done (what, code location, result): code/arch_window.py 2064 次远端、726 个对数坐标、60 个整曲线窗、30 个整子式替换及 4 组常数。
What this does NOT show: 没有自动给短的整数分离式，非支撑 3、5 的一般周期也未应用。
Inputs still missing for the target: 还缺匹配积与次数的关系。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 区分任意复数据和指定外点。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-629
Lane / sub-task / target: A / 复代价下界 / D-ARITH
Headline (one sentence): 一般短方向统计允许连续斜率使复数处损失达到上界的量级。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): (AW9) 存在满足 (VP0) 的 R 个轨道和最大模 1 的行，中心频率 ±8T 最大矩模≤exp(−R ln K/20)。
Hypotheses / conditions (verbatim): D=3^α≥2^10000000，K=ln D，R=⌊D/(100K²)⌋，T=⌈10⁴D/K⌉。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-620,628
Proof location (section numbers of this report): ARCH_WINDOW.md §§4.1,5
Most fragile step: 须同时排除区间落在短方向的情形，且全表应满足原秩前提。
Numerical checks done (what, code location, result): code/arch_window.py 540 个连续斜率矩诊断。
What this does NOT show: 没有构造真实素数或覆盖，不限制指定真点测试。
Inputs still missing for the target: 算术需要排除真实坏方向，或绕过任意数据插值。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 改测一个点。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-630
Lane / sub-task / target: A / 外轴测试 / D-ARITH
Headline (one sentence): 只在一个坐标远离单位圆时，可以把复探针的一范数压到 1 以下。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (AW10) 对 |a|≥2，A=(a,b)，j≥1，存在 I(A)=1 且在 Θ 全消，deg≤max(j,32T+1)，ln‖I‖₁≤M+6K−j ln|a|。K≥10^10，T≥D/K，R≤D/K² 时取 j=T 可使上界为负。
Hypotheses / conditions (verbatim): D=3^α5^β≥2^10000000，H=D^(1/100000)，K=ln D，L=H²，Θ 为互异本原 D 轨道的非空并，N=|Θ|，ρ=max_{w≠0} #{O:w∈Λ_O}/‖w‖∞，D/H²≤T≤3D，T≥1000Dρ 为整数，总次 B_T 满行秩。 R=N/φ(D)，M=10^6 R ln(eD/R)+D/H⁴。 j 为整数。代数输入可取代数系数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-585,628
Proof location (section numbers of this report): ARCH_WINDOW.md §§4.2,5
Most fragile step: 规范化在复处进行，无法假定同一小范数探针在其它处整。
Numerical checks done (what, code location, result): code/arch_window.py 128 组插值与 3 个外轴门槛。
What this does NOT show: 不控制所有处同时的真实匹配积。
Inputs still missing for the target: 积分离式的主项代价。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 从低高度整式的共同零点用局部代数提取障碍。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-631
Lane / sub-task / target: A / 混合阶 / D-ARITH
Headline (one sentence): 同一倍增区间的完整核可联合付方向上界，所有足够光滑的阶都有显式局部幂群。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (MP1) 真实方向共用 ρ≤6/ln(D/2)，T≥100√N 时在方向与大小要求下满秩。§1.1 两类支撑满足 H、阶数及 (MP2) 条件。
Hypotheses / conditions (verbatim): D≥2^10000000，D/2<d≤D 为奇阶，真实情形每轨至少一个完整匹配。第一类 d=3^a5^b，H=D^(1/100000)。第二类 K=ln D≥10^60，P⁺(d)≤K^(1/3)/10^5，H=exp(K^(1/3))。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-395,620,621
Proof location (section numbers of this report): MIXED_PLACES.md §§1–1.1,2.4
Most fragile step: 对小素数需在全部阶的 lcm 上找同一个幂。
Numerical checks done (what, code location, result): code/mixed_places.py 63 组幂、57 个指数、1572 项真实乘积、4 组支撑参数。
What this does NOT show: 一般粗糙阶不自动有该幂群。
Inputs still missing for the target: 合并公共分母及复数处。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验一个辅助素数只在部分阶上例外时的收益。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-632
Lane / sub-task / target: A / 混合分母 / D-ARITH
Headline (one sentence): 允许不同周期只在部分阶上例外，所有有限处的低次求值额外指数界仍只需一次平方根。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (MP3) ln a_{5T}≤T/H。(MP4) 对全部整数 s≥1 有 0≤ln g_{5T+1}(9^s,25^s)−ln G_A≤T/H+Σ_{p|Q}v_p(M_A) ln p。3、5 族中此和为 0。
Hypotheses / conditions (verbatim): D≥2^10000000 为整数，Θ 是准确奇阶 D/2<d≤D 的不同轨道的非空共轭并。K=ln D，2^100≤H≤D^(1/100000)，K 和阶的种数≤√H，ρ=max_{w≠0} #{O:w∈Λ_O}/‖w‖∞，D/H²≤T≤3D，T≥1000Dρ 为整数，B_T 满行秩。 Q 为这些 d 的 lcm，P⁺(Q)≤H^12500。每素数 ℓ≤H^12500，令 Q_ℓ=Q/ℓ^{v_ℓ(Q)}，存在 rad Q_ℓ|b_ℓ|Q_ℓ 使 1 mod b_ℓ 的类均在 ⟨ℓ mod Q_ℓ⟩ 内，b_ℓ≤D^(1/2)，ℓ|Q 时≤D^(1/20)。 G_A 取 M_A=gcd(9^(sQ)−1,25^(sQ)−1) 中 p∤Q 且模 p 落在 Θ 的全部素数幂。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-525,526,620–625,631
Proof location (section numbers of this report): MIXED_PLACES.md §§2–2.4
Most fragile step: 按局部轨道截权后要回到完整轨道。普通阶点先在提升环精确清掉，不能当作第二位计数的误差。
Numerical checks done (what, code location, result): code/mixed_places.py 304 个异核、48 个矩阵、24 个压缩、6 个分歧增加、12 次直接比较。
What this does NOT show: 没有单独界 G_A，不覆盖任意支撑。
Inputs still missing for the target: 还需复处和整体高度。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 先解决不同分母根的线插值。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-633
Lane / sub-task / target: A / 混合复数处 / D-ARITH
Headline (one sentence): 复数近关系可同时在不同奇阶上局部化，混合临界表只须一次平方根次数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (MP5) 全表中心 ±8T 最大矩模>exp(−M)‖c‖∞（c≠0）。(MP6) 对 |a|≥2，j≥1 整数，(a,b) 的复分离式总次≤max(j,32T+1)、ln‖I‖₁≤M+6K−j ln|a|，在指定点取 1。
Hypotheses / conditions (verbatim): D≥2^10000000 为整数，Θ 是准确奇阶 D/2<d≤D 的不同轨道的非空共轭并。K=ln D，2^100≤H≤D^(1/100000)，K 和阶的种数≤√H，ρ=max_{w≠0} #{O:w∈Λ_O}/‖w‖∞，D/H²≤T≤3D，T≥1000Dρ 为整数，B_T 满行秩。 R_d 为每阶轨道个数，M=10^6 Σ R_d ln(eD/R_d)+D/H⁴。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-626–628,630,631
Proof location (section numbers of this report): MIXED_PLACES.md §§3–3.3
Most fragile step: 不同阶的陪集可能不含目标，不能一律乘几何和。格窗按行清分母，不能使用整数格的统一步长。
Numerical checks done (what, code location, result): code/mixed_places.py 238 条跨阶直线、2766 次取值、1440 个角差、95 个有理子式。
What this does NOT show: 没有把复探针直接整数化。
Inputs still missing for the target: 在共同次数内控制非零真值。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用联合秩和附加特征点检验。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-634
Lane / sub-task / target: A / 短整数式的公因子 / D-ARITH
Headline (one sentence): 在联合插值宽度的九倍处，低高度整式没有公共曲线。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): codim span S(8T,c)≤N+r。S(9T,2c) 无非常数公因子，给定非零 P∈S(8T,c) 可在 S(9T,2c) 的整线性组合中选与之互素且一范数≤exp(3c) 的式子。
Hypotheses / conditions (verbatim): D≥2^10000000 为整数，Θ 是准确奇阶 D/2<d≤D 的不同轨道的非空共轭并。K=ln D，2^100≤H≤D^(1/100000)，K 和阶的种数≤√H，ρ=max_{w≠0} #{O:w∈Λ_O}/‖w‖∞，D/H²≤T≤3D，T≥1000Dρ 为整数，B_T 满行秩。 c≥D^(3/4)，r=4NK/c，l=9T，S(b,z) 是在 Θ 消失、系数一范数≤exp z 的全体 b 次三元齐次整式。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P455、P527、P620、P631
Proof location (section numbers of this report): PUNCTUAL.md §1 (PU1)–(PU3)
Most fragile step: 公因子先由满秩压到 H 允许的低次数，w=mu 的 m 必须是准确阶，才能作为格基的一员。
Numerical checks done (what, code location, result): code/punctual.py 共 6900 个第二向量，225 个整除例和 19 个商相消例通过。
What this does NOT show: 无公因子不排除孤立公共零点。
Inputs still missing for the target: 真点分离。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查高重的共点阻碍。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-635
Lane / sub-task / target: A / 射影局部长度 / D-ARITH
Headline (one sentence): 所有短式的共同条件在 27T−2 次层可由有限局部代数精确读出。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): S(l,2c) 的射影零点的局部总长度 L 满足 N≤L≤N+5r。自 3l−2 次层起齐次商与全部局部商之和同构。Θ 上逐轨道的附加局部长度（按单点计）之和≤5rH/D。
Hypotheses / conditions (verbatim): D≥2^10000000 为整数，Θ 是准确奇阶 D/2<d≤D 的不同轨道的非空共轭并。K=ln D，2^100≤H≤D^(1/100000)，K 和阶的种数≤√H，ρ=max_{w≠0} #{O:w∈Λ_O}/‖w‖∞，D/H²≤T≤3D，T≥1000Dρ 为整数，B_T 满行秩。 c≥D^(3/4)，r=4NK/c，l=9T，S(b,z) 是在 Θ 消失、系数一范数≤exp z 的全体 b 次三元齐次整式。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P634、P620、P356
Proof location (section numbers of this report): PUNCTUAL.md §§2–3 (PU4)–(PU5)
Most fragile step: 先选避开一对互素式全部交点的仿射图，额外生成元另付 l 次。
Numerical checks done (what, code location, result): code/punctual.py 126 个齐次长度，14 个在 3l−3 仍未稳定，462 次差分通过。
What this does NOT show: 上界允许 Θ 外有许多附加长度。
Inputs still missing for the target: 排除对匹配积重要的真点。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在有限商中分析双线性除差。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-636
Lane / sub-task / target: A / 直线的局部核 / D-ARITH
Headline (one sentence): 在稍宽的窗口中同时去除所有一般直线截出的局部重数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): m 为初始最小消失阶。除至多 m 个 u∈C 外，I(26d,h+2ln(26d+2)) 含 I(d,h):(X−a−u(Y−b))，局部长度至少少 m。
Hypotheses / conditions (verbatim): Θ 为非空有限扭点集，d≥1 为整数，S(d,h) 为在其上全消、总次≤d、一范数≤e^h 的所有二元整数式，A=(a,b)∈Z²。I(d,h) 是在 A 的复局部环生成的理想，L(d,h) 为局部余长度，0<L(d,h)<∞。0≤h≤d，|b|≥max(2,|a|)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P634–635 提供适用的有限商，证明自足
Proof location (section numbers of this report): LINE_SLICE.md §1 (LS1)–(LS4)
Most fragile step: 先取不定元每一系数，保留 y^m C 的精确表示并整舍入，才在复数上取斜率。
Numerical checks done (what, code location, result): code/line_slice.py 297 个恒等式、159 个长度和 69 个整舍入例。
What this does NOT show: 一般方向的损失只保证 m。
Inputs still missing for the target: 面积增长慢于重数损失的迭代。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查多层局部核。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-637
Lane / sub-task / target: A / 坐标线核 / D-ARITH
Headline (one sentence): 真整数点的坐标线只需次数翻倍即可除去完整截面。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): I(2d,h₂)⊇I(d,h):(Y−b)，h₂=2h+ln(12(d+2)²) 加上 |a|=|b| 时的 d ln2。余长度至少少 k，即非零 F(X,b) 在 a 的最小阶。
Hypotheses / conditions (verbatim): Θ 为非空有限扭点集，d≥1 为整数，S(d,h) 为在其上全消、总次≤d、一范数≤e^h 的所有二元整数式，A=(a,b)∈Z²。I(d,h) 是在 A 的复局部环生成的理想，L(d,h) 为局部余长度，0<L(d,h)<∞。 h≥0，B=|b|≥2。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P634–635 提供适用范围，整进位法自足
Proof location (section numbers of this report): LINE_SLICE.md §2 (LS5)
Most fragile step: 最高位不能丢，用 |X|=B 圆逐项计位宽，除以 Y−b 后回收 B−1。
Numerical checks done (what, code location, result): code/line_slice.py 24 个进位余秩，含两轴等模。
What this does NOT show: 翻倍次数仍太快。
Inputs still missing for the target: 连续去掉许多层。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 将底 b 展开同时用于多步。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-638
Lane / sub-task / target: A / 混合周期上的必要长度 / D-ARITH
Headline (one sentence): 超过多个窗口的匹配积迫使真点有累计的截面长度。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 每个满足 ln G_s>h_n+d_n s ln25 的 s≥1 有 L_{A_s}(d₀,h₀)≥1+Σ_{i<n} max(k_iX,k_iY)≥1+n，全部这样的 s 合计初级长度≤5r。
Hypotheses / conditions (verbatim): D≥2^10000000 为整数，Θ 是准确奇阶 D/2<d≤D 的不同轨道的非空共轭并。K=ln D，2^100≤H≤D^(1/100000)，K 和阶的种数≤√H，ρ=max_{w≠0} #{O:w∈Λ_O}/‖w‖∞，D/H²≤T≤3D，T≥1000Dρ 为整数，B_T 满行秩。 c=D^(3/4)，r=4NK/c，d₀=9T，h₀=2c，d_{i+1}=2d_i，h_{i+1}=2h_i+ln(12(d_i+2)²)。G_s 见 MP4。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P632（真值整除部分）、P635、P637
Proof location (section numbers of this report): LINE_SLICE.md §3.1 (LS6)
Most fragile step: 非单位 s 不能套 G₁ 的命中。
Numerical checks done (what, code location, result): P632 的实际整除与 code/line_slice.py 双轴长度核验。
What this does NOT show: 仅小截面时还无法排除 W≫T。
Inputs still missing for the target: 强制足够多的高层或高度改善。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 比较不同幂的模素数公切线。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-639
Lane / sub-task / target: A / 双线性核的宽度和重数 / D-ARITH
Headline (one sentence): 仅靠两式的对角支撑和局部配对消失不能保证原次数或余秩减半。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): 全 d×d 单位根网格非零对角、异点为零的双块多项式每块总次≥2d−2。I=(x,y)^d 的所有两式双块除差配对容许维数 d(d−1)/2 的共同全零空间。
Hypotheses / conditions (verbatim): d≥2，核和双对偶按 §3.2 精确定义。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 直接几何和与齐次次数
Proof location (section numbers of this report): LINE_SLICE.md §3.2–3.3
Most fragile step: 全零空间只保留到 d−2 阶的泛函。
Numerical checks done (what, code location, result): code/line_slice.py 网格及反对角 14 组。
What this does NOT show: 未给出真实匹配的例子。
Inputs still missing for the target: 能利用真实扭点的多生成元降阶。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 尝试沿截断整数理想卷积。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-640
Lane / sub-task / target: A / 高阶截面消元 / D-ARITH
Headline (one sentence): 任一有理接触弧只须用到接触阶以下的乘法表，取整后保留整个局部核。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (AC1)–(AC2) 给 I(2d+w,h+2ln(2d+w+2))⊇I:(X−a−t(Y−b))，局部余长至少少 k。若 k=L，ln G_A≤h+ln B₁+(2d−2)ln B。
Hypotheses / conditions (verbatim): Θ 为非空有限扭点集，d≥1 为整数，S(d,h) 为在其上全消、总次≤d、一范数≤e^h 的所有二元整数式，A=(a,b)∈Z²。I(d,h) 是在 A 的复局部环生成的理想，L(d,h) 为局部余长度，0<L(d,h)<∞。 h≥0，B=|b|≥max(2,|a|)，y=Y−b，t∈yQ[y]，k 是沿 X=a+t 的最小阶，D₀ 为次数<k 的整数乘子，D₀(0)≠0，M_{ij}=[y^j]D₀ t^i 为整数 (0≤i<d,0≤j<k)。B_R=2d exp(h)(3B)^d Σ|M_ij|(B−R)^(j−k)，1<R<B，整数 w≥0，R^w≥B_R。G_A 整除全部消失式真值。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P636、P632（实际匹配）
Proof location (section numbers of this report): ARC_COLON.md §§1、3
Most fragile step: 高幂项必须除 y^k 后仍属原理想。先在 Y=0 对有理系数展开，最终在原坐标取整。
Numerical checks done (what, code location, result): code/arc_colon.py 36 组截面，24 组完整取整，36 组高幂截尾。
What this does NOT show: k=L 与低费用分母均有条件。
Inputs still missing for the target: 证明真实局部结构足够简单或接触弧代价小。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 联用扭转与局部高阶分支。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-641
Lane / sub-task / target: A / 放宽表点的障碍 / D-ARITH
Headline (one sentence): 仅凭局部长度和两式的次数高度，不能在完整接触时去掉弧的代价。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): q=2^k，显式一对式子 d=k+1、h=O(k)，局部长度和线接触均 k。单整数点表的消失式真值 gcd=2^(k²)−1。
Hypotheses / conditions (verbatim): k≥2，允许任意非空有限整数点表，仅用给定两式生成局部理想。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P640 的放宽模型，直接代入
Proof location (section numbers of this report): ARC_COLON.md §§2–3
Most fragile step: 该表不是扭点；不能外推至原生阶。
Numerical checks done (what, code location, result): code/arc_colon.py 96 组整数例通过。
What this does NOT show: 不构成 T 的反例。
Inputs still missing for the target: 从整表幂作用获得额外约束。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 使用 μ_q² 作用估计附加长度。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-642
Lane / sub-task / target: A / D-ARITH / 局部整数接合
Headline (one sentence): 扭点表加入一个局部理想的全部开根分支时，每个匹配素数处的主费用至多为幂零指数乘准确匹配的赋值。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 按 LOCAL_QUOTIENT §1 取 Ξ=∏p^m_p。联合相对于分别饱和的指数满足 Ξ|C_j|Ξ a_w^l，e≤m_p≤se，主项与 q 无关。
Hypotheses / conditions (verbatim): Θ⊂μ_Q² 非空有限互异共轭稳定，A=(a,b)∈Z²，B=|b|≥max(2,|a|)，(Q,gcd(a^Q−1,b^Q−1))=1。E_w 满行秩。𝔟⊃(x,y)^s 是 Q[x,y] 的真理想，s≥1 最小、商长 L。q≥1，(q,Q)=1，l=q²L，j₀=q(s−1)+2(q−1)。 j≥max(j₀,w+qs)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P512、P525–526、P632。
Proof location (section numbers of this report): LOCAL_QUOTIENT.md §§1–2，(LQ1)。
Most fragile step: Θ^q 置换使匹配分量唯一，额外指数只按至多 l 个生成元收，不能把所有根都当成本地匹配。
Numerical checks done (what, code location, result): code/local_quotient.py，72 次主检，其中 30 次 q>1。另三次有两次需要额外因子 5。
What this does NOT show: 没有估 W 本身。
Inputs still missing for the target: 需要知道短式强迫的局部商。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 投影后从复处给下界。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-643
Lane / sub-task / target: A / D-ARITH / 局部格相对高度
Headline (one sentence): 扣掉扭点格高度后，主复费用由商长、点高和局部 Plücker 高度确定。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): h(E_j+J_j)−h(E_j)+ln C_j 满足 (LQ3) 的双向界，低端是 q²h₀+l(v ln B−M−(s−1)ln(1+B)−ln n_s/2)。
Hypotheses / conditions (verbatim): Θ⊂μ_Q² 非空有限互异共轭稳定，A=(a,b)∈Z²，B=|b|≥max(2,|a|)，(Q,gcd(a^Q−1,b^Q−1))=1。E_w 满行秩。𝔟⊃(x,y)^s 是 Q[x,y] 的真理想，s≥1 最小、商长 L。q≥1，(q,Q)=1，l=q²L，j₀=q(s−1)+2(q−1)。 v≥0 整数，qv≥w+q，j≥j₀+qv。I 在 Θ 消失，次数≤j−j₀，模 (X^q−a,Y^q−b) 等于 b^v，ln‖I‖₁≤M。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P512、P632–633、P642。
Proof location (section numbers of this report): LOCAL_QUOTIENT.md §§1、3。
Most fragile step: 乘 I 后各根分支的商矩阵与标量之差幂零，列范数按正交余类分块。
Numerical checks done (what, code location, result): code/local_quotient.py，72 次精确 Gram 与有理插值通过。
What this does NOT show: 未将任意极小空间分离成相对高度的和。
Inputs still missing for the target: 需控制其余分量损失。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 核定能取低相对高度的局部方向。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-644
Lane / sub-task / target: A / D-ARITH / 共同方向
Headline (one sentence): 局部相对高度低时，损失的幂零长度、切线高度和不匹配的第二位可一并计费。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 取 §4 的 R，则 (LQ4) 成立。若连续一维尾层始于 t≤s−2，则本原方向 (u,r) 满足 (LQ5)，第二位损失系数为 s−t。
Hypotheses / conditions (verbatim): Θ⊂μ_Q² 非空有限互异共轭稳定，A=(a,b)∈Z²，B=|b|≥max(2,|a|)，(Q,gcd(a^Q−1,b^Q−1))=1。E_w 满行秩。𝔟⊃(x,y)^s 是 Q[x,y] 的真理想，s≥1 最小、商长 L。q≥1，(q,Q)=1，l=q²L，j₀=q(s−1)+2(q−1)。 v≥0 整数，qv≥w+q，j≥j₀+qv。I 在 Θ 消失，次数≤j−j₀，模 (X^q−a,Y^q−b) 等于 b^v，ln‖I‖₁≤M。 h(U_j)−h(E_j)+cl≤ε。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P635、P642–643。
Proof location (section numbers of this report): LOCAL_QUOTIENT.md §4。
Most fragile step: 各层首项整格未必饱和，先以本原体积付全部 c_i，再按层加截断的赋值损失。
Numerical checks done (what, code location, result): code/local_quotient.py，46 层首项不饱和，69 次方向费用通过。
What this does NOT show: 只在极小空间包含一个局部商时不能擅取 ε=0，未排除短商。
Inputs still missing for the target: 缺全部附加点的分离。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按幂次平均，限制高点的总高度。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-645
Lane / sub-task / target: A / D-ARITH / 稳定极小空间
Headline (one sentence): 在固定有限方案的子模中取极小者，全体单项式的投影能把它与任意子空间的极小者两向相接。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (SF2) 的量单调有界。i≥2d，d≤j≤i−d，次数 i−j 的全体单项式满足 (SF4) 的两向包含，第二向要求 (SF5)。§1.2 给短式的包含和张成。
Hypotheses / conditions (verbatim): 𝒲 是非空有理有限射影方案，d≥0 次齐次式已满射至图上代数，Θ 为其中共轭稳定非空无重扭点表。c>0，V(i,c) 是 (SF1) 在全部含 E 的有理子模中的最大极小者。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P512、P527、P635。
Proof location (section numbers of this report): STABLE_FILTER.md §1。
Most fragile step: 单次切割不必是子模。必须把全部切割作完才能用稳定极小性。
Numerical checks done (what, code location, result): code/stable_filtration.py，196 个稳定极小者，65 个含新增长度，63 次退化投影或一般三角块。
What this does NOT show: 未保证两种极小者同次数就相等。
Inputs still missing for the target: 额外长度及其相对代价。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 比较变幂后的局部长度。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-646
Lane / sub-task / target: A / D-ARITH / 压缩后的长度
Headline (one sentence): 三坐标同取幂会把较大次数上的稳定极小空间送入像表的稳定极小空间。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (SF6) 成立。原点和像点均按局部长度，环面内源点长不大于像点长，相同像只用各自上界。
Hypotheses / conditions (verbatim): 𝒲 是非空有理有限射影方案，d≥0 次齐次式已满射至图上代数，Θ 为其中共轭稳定非空无重扭点表。c>0，V(i,c) 是 (SF1) 在全部含 E 的有理子模中的最大极小者。 u≥1，Θ′=[u]Θ，𝒲′ 起始次数 d′，j≥d′，i≥u(j+d′)+d，源 V 的方案在 [u] 下落于 𝒲′。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P645。
Proof location (section numbers of this report): STABLE_FILTER.md §2。
Most fragile step: 在目标全行空间内部先允许所有子空间，只在第二次投影再回到子模。
Numerical checks done (what, code location, result): code/stable_filtration.py，72 次比较和 928 个单项式投影通过。
What this does NOT show: 不允许把同像的全部源长度相加。
Inputs still missing for the target: 需逐层控制幂映射重合。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用像表的余秩和高度同时付费。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-647
Lane / sub-task / target: A / D-ARITH / 极小者的高度
Headline (one sentence): 同一射影有限方案中，超过满秩所需的宽度给出两坐标高度和。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 按各局部长度计的绝对对数高度受 (SF7) 控制，分母为 i−d。
Hypotheses / conditions (verbatim): 𝒲 是非空有理有限射影方案，d≥0 次齐次式已满射至图上代数，Θ 为其中共轭稳定非空无重扭点表。c>0，V(i,c) 是 (SF1) 在全部含 E 的有理子模中的最大极小者。 i>d，V(i,c) 无无穷远点。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P513、P645。
Proof location (section numbers of this report): STABLE_FILTER.md §3。
Most fragile step: 非首一特征式须保留本原化后的首项和全部重数。
Numerical checks done (what, code location, result): code/stable_filtration.py，24 次坐标界。
What this does NOT show: 尚未分离真实点。
Inputs still missing for the target: 需处理坐标轴和高重长链。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 以每处独立的乘子排除轴分量。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-648
Lane / sub-task / target: A / D-ARITH / 射影幂比较
Headline (one sentence): 幂转移不需要目标表额外的起始次数，所有无穷远点也能一起估高度。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (SF6) 可取 i≥uj+d。对任意子模及 i>d，有 (i−d)∑ℓ_P h(P)≤h(V_i)+(dim V)ln 3。
Hypotheses / conditions (verbatim): 𝒲 是非空有理有限射影方案，d≥0 次齐次式已满射至图上代数，Θ 为其中共轭稳定非空无重扭点表。c>0，V(i,c) 是 (SF1) 在全部含 E 的有理子模中的最大极小者。 转移时 u≥1，j≥d′，源方案 V 在 [u] 下落入目标有限方案，指定表为 [u]Θ。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P645–647、P585 前的 ADELIC_PROFILE §1.1。
Proof location (section numbers of this report): PROJECTIVE_PRESSURE.md §1。
Most fragile step: 每一步取逆像交时仍为目标代数上的子模，三轴行列式用三个独立参数。
Numerical checks done (what, code location, result): code/projective_pressure.py，24 项高度界和 27 次重叠通过。
What this does NOT show: 没有单独排除角点。
Inputs still missing for the target: 还需按局部商分离。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把所有分支在同一处一起估。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-649
Lane / sub-task / target: A / D-ARITH / 完整分量的相对高度
Headline (one sentence): 各主分量可分别选不同系数的探针，每一处对全部行列式一次计费。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (PP2) 对每处每点各用一件 F_{P,v}，按各局部长乘自身的对数比，另扣 l ln|D|。
Hypotheses / conditions (verbatim): 有理有限射影方案 d 次已满，V=V₀⊕D 是按完整主分量的有理直和，D 非空。i≥b+d，每个 F_{P,v} 为在 V₀ 上消失且在 P 非零的 b 次齐次式，§2 所列和有意义。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P645、P648。
Proof location (section numbers of this report): PROJECTIVE_PRESSURE.md §2。
Most fragile step: 不同处的乘法矩阵都用相同的有理基，行列式常数随积公式消去；无需假定饱和格整分裂。
Numerical checks done (what, code location, result): code/projective_pressure.py，24 次直接饱和高度，240 个局部幂行列式。
What this does NOT show: 未许可只删一个点的部分高重行。
Inputs still missing for the target: 需选择实际分离探针。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 给每个 P 用一个修正前的余点消失式。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-650
Lane / sub-task / target: A / D-ARITH / 整组分离费用
Headline (one sentence): 若一整组额外点出现在稳定极小空间中，其匹配费用与局部消失式的高度加权均值有下界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (PP6) 给 c≤B_*+ln|D|+∑ℓ_P(h₁(J_P)+λ(P,Θ))/l，B_*=ln(a_wQ²)+M+ln(8(w+2)√N)。
Hypotheses / conditions (verbatim): 𝒲 是非空有理有限射影方案，d≥0 次齐次式已满射至图上代数，Θ 为其中共轭稳定非空无重扭点表。c>0，V(i,c) 是 (SF1) 在全部含 E 的有理子模中的最大极小者。 V=V(i,c)=V₀⊕D 是按完整主分量的有理直和，E⊂V₀，D 非空。Θ⊂μ_Q²，w 次对 Θ 满行秩，复处插值有二范数≤e^M 的右逆，M≥0。 i≥b+w+1+d。每点有代数 b 次齐次式 J_P，在 P 非零且 J_P V₀⊂E。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P525、P585、P645、P649。
Proof location (section numbers of this report): PROJECTIVE_PRESSURE.md §§3–4。
Most fragile step: 在最大坐标图作归一，局部探针与该点自己的 J_P 相乘，在所有未删除的局部商中为零。
Numerical checks done (what, code location, result): code/projective_pressure.py 的 24 组中有 28 项在坐标轴、24 项有非平凡有限费用。插值常数另见 P585。
What this does NOT show: 没有断言存在足够低高度的消失式。
Inputs still missing for the target: 需解决稠密团、低斜率和边界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 先用幂像长度为每层求分离多项式。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-651
Lane / sub-task / target: A / D-ARITH / Laurent 窗口
Headline (one sentence): 把全部短方向纳入同一格多边形，得到可用的整顶点图。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (FW1) 的内外半径与顶点的短方向性质成立。相邻本原边构成整基，图上容纳 0..2i 的方块。
Hypotheses / conditions (verbatim): 整数 B≥1，P=Σ_{±u}[−u,u]，u 为 ‖u‖∞≤B 的本原整向量，每对取一名代表。S_i 按 iP∩Z² 取单项式。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 仅整向量和线段和的定义。
Proof location (section numbers of this report): FAN_WINDOW.md §1。
Most fragile step: 相邻向量张成的三角形须无别的本原方向，且图交只保留共同边条件。
Numerical checks done (what, code location, result): code/fan_window.py，8696 行列式、86640 边坐标和 3780 局部化下标通过。
What this does NOT show: 不排除任何真实谱点。
Inputs still missing for the target: 需要各图同步次数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在这一窗口计算高次商。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-652
Lane / sub-task / target: A / D-ARITH / 稳定的有限局部商
Headline (one sentence): 各顶点图只有有限个共零点时，3l 次已恢复全部局部条件。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (FW2) 对 i≥3l 成立，两式可取 i≥2l。P634 的局部方案在每图满足条件时适用。
Hypotheses / conditions (verbatim): 整数 B≥1，P=Σ_{±u}[−u,u]，u 为 ‖u‖∞≤B 的本原整向量，每对取一名代表。S_i 按 iP∩Z² 取单项式。 l≥1，有限多个 S_l 中的有理式在每个顶点图只有有限个公共零点。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P634–635、P651。
Proof location (section numbers of this report): FAN_WINDOW.md §2。
Most fragile step: 只对非负次数消去一次、二次交叠差分，坏边是路径，边界局部化不可遗漏。
Numerical checks done (what, code location, result): code/fan_window.py，1260 条路径、21 条正合条件和 20 个分次商秩。
What this does NOT show: 未判定有限商是否含额外成分。
Inputs still missing for the target: 仍需分组取极小。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在新区域比较按点高度。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-653
Lane / sub-task / target: A / D-ARITH / 多边形上的稳定极小值
Headline (one sentence): 多边形次数允许同时估计边界的核、幂作用和分离费用。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): P645–648 的转移按 §3 修订次数坐标后适用。(FW3)–(FW6) 在各自所列条件下成立。
Hypotheses / conditions (verbatim): 整数 B≥1，P=Σ_{±u}[−u,u]，u 为 ‖u‖∞≤B 的本原整向量，每对取一名代表。S_i 按 iP∩Z² 取单项式。 𝒲 为 (FW2) 那样的有限方案，含非空共轭稳定扭点表，d 为起始次数。取 (SF1) 的 c>0。分离时 i≥b+w+1+d，参数及各 J_A 按 §3 第 3 项。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P645–652。
Proof location (section numbers of this report): FAN_WINDOW.md §§3–4。
Most fragile step: 边界探针用在该点非零的顶点坐标，扭点处仍可用普通总次插值。核仅给不同几何点数。
Numerical checks done (what, code location, result): code/fan_window.py，1260 个内向选择、20 个分次商。行列式比较另见 P648–650。
What this does NOT show: 尚无填满所有分离要求的式子。
Inputs still missing for the target: 需要稀疏族与密集族的分别估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对同幂像逐层作低次数分离。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-654
Lane / sub-task / target: A / D-ARITH / 同幂像分离
Headline (one sentence): 同一奇次幂像中的点能在边界或环面逐批分离，费用不乘目标的高度。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 无待补项的一批 k 个点满足 (FF1)。不同的单点不论待补与否费用至多 1 次和 h(Z)+ln2。
Hypotheses / conditions (verbatim): 整数 B≥1，P=Σ_{±u}[−u,u]，u 为 ‖u‖∞≤B 的本原整向量，每对取一名代表。S_i 按 iP∩Z² 取单项式。 u 为奇正整数，k≥1 个互异代数环面点 Z 满足 [u]Z=Y。目标 A 在环面、开边或顶点。批处理排除 §1 所列短方向等式。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P620、P648、P651。
Proof location (section numbers of this report): FAN_FIBRES.md §§1、3。
Most fragile step: 先移走短方向上的多点线，余子式只用归一后的扭点，平移费按列并集的跨度。
Numerical checks done (what, code location, result): code/fan_fibres.py，180 批，115 条线和 139 次秩。
What this does NOT show: 不含待补项总费用。
Inputs still missing for the target: 尚需局部长度及短方向计数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在同像上一层层叠加。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-655
Lane / sub-task / target: A / D-ARITH / 重数分层
Headline (one sentence): 同幂像压缩时用最大长度即足够控制开方费用，已知扭点轨道可另用二项式。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 重表满足 (FF2)。奇阶 d 轨道在边界或非扭目标下有 (FF3)。
Hypotheses / conditions (verbatim): 整数 B≥1，P=Σ_{±u}[−u,u]，u 为 ‖u‖∞≤B 的本原整向量，每对取一名代表。S_i 按 iP∩Z² 取单项式。 (FF2) 为 P654 条件下的非待补子表，m_Z 为正整数，M_Y≥max_{[u]Z=Y}m_Z 为整数。(FF3) 取方向格的最短长度 λ。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P651、P654。
Proof location (section numbers of this report): FAN_FIBRES.md §§2–3。
Most fragile step: 边界时需把整轨关系从顶点移到内部。像在指定表上时不能直接按新增长度付费。
Numerical checks done (what, code location, result): code/fan_fibres.py，300 次有重分层和 180 次轨道角点。
What this does NOT show: 尚未证明全表同时能分开。
Inputs still missing for the target: 需限制待补项和同像点高度。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 统一选取混合周期的次数与幂次。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-656
Lane / sub-task / target: A / D-ARITH / 混合阶两种幂
Headline (one sentence): 共同素幂与素于 15 的小幂可同时从同一主次数送到两张低次表。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): P653 的稳定空间满足 (FS2)–(FS4)，J 至 2J 内所有主次数可用。
Hypotheses / conditions (verbatim): D 为整数，K=ln D，U=K^(1/100000)≥10^100。Θ 为互异共轭轨道的非空并，每轨匹配 9、25 的至少一个模素数特化，轨道数≤D/K，阶 D/2<d=3^a5^b≤D 均满足同一个 ℓ∈{3,5} 的 ℓ^vℓ(d)≥√(D/2)。q、u 为首个≥U^8000、U^43000 的 ℓ 幂，B=⌊U^100⌋，J=⌊D/(q B³ U^20)⌋，c≥D/U^10，方案、起始次数按 (FS1) 及紧后定义。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P631–634、P645、P648、P650–653。
Proof location (section numbers of this report): FAN_SCALES.md §§1、4。
Most fragile step: 取幂后的表可合并轨道，直接用乘 w 的方向测试，重新检查每一图的满秩和次数。
Numerical checks done (what, code location, result): code/fan_scales.py，181 次取幂、1098 项方向和 48 组表。
What this does NOT show: 未在小于巨大起点的范围给出高度结论。
Inputs still missing for the target: 缺待补项费用和真点匹配的收益。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按极小值差选一个新次数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-657
Lane / sub-task / target: A / D-ARITH / 短角色的核
Headline (one sentence): 同一个主次数同时限制所有边界点和所有指定低阶角色线的点数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 存在 i∈[J,2J] 使 (FS5) 成立，所有这样的 i 有边界点数≤U^334，开边扭参数阶≤U^670 且 (FS6) 成立。
Hypotheses / conditions (verbatim): D 为整数，K=ln D，U=K^(1/100000)≥10^100。Θ 为互异共轭轨道的非空并，每轨匹配 9、25 的至少一个模素数特化，轨道数≤D/K，阶 D/2<d=3^a5^b≤D 均满足同一个 ℓ∈{3,5} 的 ℓ^vℓ(d)≥√(D/2)。q、u 为首个≥U^8000、U^43000 的 ℓ 幂，B=⌊U^100⌋，J=⌊D/(q B³ U^20)⌋，c≥D/U^10，方案、起始次数按 (FS1) 及紧后定义。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P525、P650、P653、P656、SHIFT_SPACE §2.1。
Proof location (section numbers of this report): FAN_SCALES.md §§2、4。
Most fragile step: 差分只按二幂计，角色在原表上必须非零，近单位的反幂用三坐标估计。
Numerical checks done (what, code location, result): code/fan_scales.py，90 次单调差分和 48 次核参数。
What this does NOT show: 计的是不同点，未限制每个局部长。
Inputs still missing for the target: 需和幂像的长度一起用。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 压低同像费用。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-658
Lane / sub-task / target: A / D-ARITH / 汇总同幂像费用
Headline (one sentence): 除了短方向例外和边界源点，可以低次低高度消去所有额外长度。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (FS7) 同时满足 §3 两类重数要求，非扭源点有 (FS8)。
Hypotheses / conditions (verbatim): D 为整数，K=ln D，U=K^(1/100000)≥10^100。Θ 为互异共轭轨道的非空并，每轨匹配 9、25 的至少一个模素数特化，轨道数≤D/K，阶 D/2<d=3^a5^b≤D 均满足同一个 ℓ∈{3,5} 的 ℓ^vℓ(d)≥√(D/2)。q、u 为首个≥U^8000、U^43000 的 ℓ 幂，B=⌊U^100⌋，J=⌊D/(q B³ U^20)⌋，c≥D/U^10，方案、起始次数按 (FS1) 及紧后定义。 i∈[J,2J]。目标位于边界或为非扭环面点。第二类不含 P654 待补项。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P654–656。
Proof location (section numbers of this report): FAN_SCALES.md §§3–4。
Most fragile step: 第一类另按完整轨道付费，不能把映进指定表的点当成新增长度。
Numerical checks done (what, code location, result): code/fan_scales.py，24 组总费用。
What this does NOT show: 未消去第二类待补项。
Inputs still missing for the target: 还须处理低高两类边坐标与短线密集团。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在短线上用多素数幂像和分层熵。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-659
Lane / sub-task / target: A / D-ARITH / 短线稀疏层
Headline (one sentence): 按不同素数幂的纤维 entropy 约束同线上全部稀疏层的总长度与高度。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 每条线任一子表按 [L] 分组，在大小≤⌈K^100⌉ 的正整数层上有 (FL1)。
Hypotheses / conditions (verbatim): D 为整数，K=ln D，U=K^(1/100000)≥10^100。Θ 为互异共轭轨道的非空并，每轨匹配 9、25 的至少一个模素数特化，轨道数≤D/K，阶 D/2<d=3^a5^b≤D 均满足同一个 ℓ∈{3,5} 的 ℓ^vℓ(d)≥√(D/2)。q、u 为首个≥U^8000、U^43000 的 ℓ 幂，B=⌊U^100⌋，J=⌊D/(q B³ U^20)⌋，c≥D/U^10，方案、起始次数按 (FS1) 及紧后定义。 J≤i≤2J，有限共轭稳定的线集合按 (FL0)，m_Z=ℓ_Z(V)−1_{Θ_q}(Z)>0。 L=∏_{P₀/20<p≤P₀}p，P₀=⌊U^44000⌋。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P395 §1 的 ψ(x)≤2x、P656。
Proof location (section numbers of this report): FAN_LINES.md §§1、4。
Most fragile step: 同层同像按最大长度记，不同素数幂的像用非扭参数的不同幂区分。
Numerical checks done (what, code location, result): code/fan_lines.py，10217 个熵界，30513 个分素数层。
What this does NOT show: 不直接控制稠密层。
Inputs still missing for the target: 尚要从层选择转成整点选择。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 截掉极端高重数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-660
Lane / sub-task / target: A / D-ARITH / 短线的整点分组
Headline (one sentence): 在有理共轭下同时保留整点，使每组最大长度小且各点的交叉代价小。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 存在 T、F 使 (FL3)–(FL5) 同时成立。
Hypotheses / conditions (verbatim): D 为整数，K=ln D，U=K^(1/100000)≥10^100。Θ 为互异共轭轨道的非空并，每轨匹配 9、25 的至少一个模素数特化，轨道数≤D/K，阶 D/2<d=3^a5^b≤D 均满足同一个 ℓ∈{3,5} 的 ℓ^vℓ(d)≥√(D/2)。q、u 为首个≥U^8000、U^43000 的 ℓ 幂，B=⌊U^100⌋，J=⌊D/(q B³ U^20)⌋，c≥D/U^10，方案、起始次数按 (FS1) 及紧后定义。 J≤i≤2J，有限共轭稳定的线集合按 (FL0)，m_Z=ℓ_Z(V)−1_{Θ_q}(Z)>0。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P658–659。
Proof location (section numbers of this report): FAN_LINES.md §§2、4。
Most fragile step: 推迟剔除交叉费用过高的点，以整组的最大占比限制被剔总量。
Numerical checks done (what, code location, result): code/fan_lines.py，372 张表、294 次方向交。
What this does NOT show: 尚未从极小者中去掉 F。
Inputs still missing for the target: 需估每一处对整组的匹配。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用互素的两个扭点分母。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-661
Lane / sub-task / target: A / D-ARITH / 互素扭比
Headline (one sentence): 一个短线组在每个处至多一项超过局部阈值，其加权匹配均值随之降低。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 每个保留组满足 (FL6)，在同一嵌入下先合用各点再平均。
Hypotheses / conditions (verbatim): D 为整数，K=ln D，U=K^(1/100000)≥10^100。Θ 为互异共轭轨道的非空并，每轨匹配 9、25 的至少一个模素数特化，轨道数≤D/K，阶 D/2<d=3^a5^b≤D 均满足同一个 ℓ∈{3,5} 的 ℓ^vℓ(d)≥√(D/2)。q、u 为首个≥U^8000、U^43000 的 ℓ 幂，B=⌊U^100⌋，J=⌊D/(q B³ U^20)⌋，c≥D/U^10，方案、起始次数按 (FS1) 及紧后定义。 J≤i≤2J，有限共轭稳定的线集合按 (FL0)，m_Z=ℓ_Z(V)−1_{Θ_q}(Z)>0。 取 P660 的保留组。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P525、P648、P650、P657、P660。
Proof location (section numbers of this report): FAN_LINES.md §§3–4。
Most fragile step: 归一子式小才推出逐坐标近，复处需先恢复坐标大小，有限处须保留 p|L 项。
Numerical checks done (what, code location, result): code/fan_lines.py，5244 个比值阶和 6 组尺度。
What this does NOT show: 尚未从其余主分量中分离出这些组。
Inputs still missing for the target: 需要在同一删除中兼顾边界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对 F 和全部边界点使用 (FW4)。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-662
Lane / sub-task / target: A / D-ARITH / 整组删除
Headline (one sentence): 混合阶的稳定极小者没有边界点，通过真点的所有短线只剩能逐点消去的总量。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 按 §1 的线集和 P660 取 F、T，(FD1) 成立。所有经过 A 的短方向合计满足 (FL3)。
Hypotheses / conditions (verbatim): D 为整数，K=ln D，U=K^(1/100000)≥10^100。Θ 为互异共轭轨道的非空并，每轨匹配 9、25 的至少一个模素数特化，轨道数≤D/K，阶 D/2<d=3^a5^b≤D 均满足同一个 ℓ∈{3,5} 的 ℓ^vℓ(d)≥√(D/2)。q、u 为首个≥U^8000、U^43000 的 ℓ 幂，B=⌊U^100⌋，J=⌊D/(q B³ U^20)⌋，c≥D/U^10，方案、起始次数按 (FS1) 及紧后定义。 i∈[J,2J] 满足 (FS5)，V=V_q(i,c)，A=(9^q,25^q)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P650、P653–661。
Proof location (section numbers of this report): FAN_DELETION.md §§1、4。
Most fragile step: 合用边界和稠密组，高边参数费用由自身正高度支付，短线扭参数还要核幂像未落表。
Numerical checks done (what, code location, result): code/fan_deletion.py，24 组全费用。其余见 P650、P654–661。
What this does NOT show: 不排除真点 A 的分量。
Inputs still missing for the target: 需将该分量和扭点表相对比较。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 消去其它全部额外长度。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-663
Lane / sub-task / target: A / D-ARITH / 真点的相对投影
Headline (one sentence): 可单独分离真点，在减少其任一局部子模时误差只按删去的维数计算。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (FD2)–(FD3) 对 A 处分量及其任意有理子模成立。
Hypotheses / conditions (verbatim): D 为整数，K=ln D，U=K^(1/100000)≥10^100。Θ 为互异共轭轨道的非空并，每轨匹配 9、25 的至少一个模素数特化，轨道数≤D/K，阶 D/2<d=3^a5^b≤D 均满足同一个 ℓ∈{3,5} 的 ℓ^vℓ(d)≥√(D/2)。q、u 为首个≥U^8000、U^43000 的 ℓ 幂，B=⌊U^100⌋，J=⌊D/(q B³ U^20)⌋，c≥D/U^10，方案、起始次数按 (FS1) 及紧后定义。 i∈[J,2J] 满足 (FS5)，V=V_q(i,c)，A=(9^q,25^q)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P642、P645、P653、P658、P662。
Proof location (section numbers of this report): FAN_DELETION.md §§2、4。
Most fragile step: 使用饱和格的商基行列式。总次 J 只需嵌入多边形中心块。
Numerical checks done (what, code location, result): code/relative_jet.py，216 次相对比较。code/fan_deletion.py，24 组尺度。
What this does NOT show: 并非整个辅助商都只在 A。
Inputs still missing for the target: 需反向加入任意指定局部条件。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 构造并方案的同次数满射。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-664
Lane / sub-task / target: A / D-ARITH / 扩展真点的局部条件
Headline (one sentence): 即使新方案含旧方案外的局部行，也能用原来的极小值估计扩展代价。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 对任一含真点分量的有理行模且截断 s′≤J/10，有 (FD4)。另有 (FD5) 的局部理想包含与短整数式。
Hypotheses / conditions (verbatim): D 为整数，K=ln D，U=K^(1/100000)≥10^100。Θ 为互异共轭轨道的非空并，每轨匹配 9、25 的至少一个模素数特化，轨道数≤D/K，阶 D/2<d=3^a5^b≤D 均满足同一个 ℓ∈{3,5} 的 ℓ^vℓ(d)≥√(D/2)。q、u 为首个≥U^8000、U^43000 的 ℓ 幂，B=⌊U^100⌋，J=⌊D/(q B³ U^20)⌋，c≥D/U^10，方案、起始次数按 (FS1) 及紧后定义。 i∈[J,2J] 满足 (FS5)，V=V_q(i,c)，A=(9^q,25^q)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P645、P652–653、P656、P663。
Proof location (section numbers of this report): FAN_DELETION.md §§3–4。
Most fragile step: 新行和旧行可相交，逐件切割后须证明恰切回旧方案，生成元只给局部理想包含。
Numerical checks done (what, code location, result): code/relative_jet.py，216 次和交。code/fan_deletion.py，24 组尺度。
What this does NOT show: 没有得到低局部长度矛盾。
Inputs still missing for the target: 需把两侧比较写成每个素数的局部条件。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 推导任意嵌套局部商的有限指数比和高度比。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-665
Lane / sub-task / target: A / D-ARITH / 真点的相对接合指数
Headline (one sentence): 两个局部商的额外接合指数只需按维数差支付公共分母。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (RJ1) 中 C₁/C₀ 是 Ξ₁/Ξ₀ 的整数倍且整除 a_w^ℓ Ξ₁/Ξ₀。
Hypotheses / conditions (verbatim): 有限非空共轭稳定表 Θ⊂μ_Q²，A=(a,b) 为整数点，|b|≥max(2,|a|)，(Q,gcd(a^Q−1,b^Q−1))=1。s≥1，D₀⊂D₁ 为 Q[x,y]/(x,y)^s 对偶中的有理子模，ℓ=dim(D₁/D₀)。w 次对 Θ 满行秩，j≥w+s。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P525–526、P642。
Proof location (section numbers of this report): RELATIVE_JET.md §§1、4。
Most fragile step: 局部商映射的核在匹配循环群映满相应的约化核，对每个 p 分别取能达到的最小赋值。
Numerical checks done (what, code location, result): code/relative_jet.py，216 次，9 次确有额外指数。
What this does NOT show: 不能删除 a_w。
Inputs still missing for the target: 需要同样的实处相对行列式。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在局部子模之商上估乘法。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-666
Lane / sub-task / target: A / D-ARITH / 实处相对投影
Headline (one sentence): 实处也可只按局部新增维数支付插值与平移费用。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (RJ2) 双边不等式。
Hypotheses / conditions (verbatim): 有限非空共轭稳定表 Θ⊂μ_Q²，A=(a,b) 为整数点，|b|≥max(2,|a|)，(Q,gcd(a^Q−1,b^Q−1))=1。s≥1，D₀⊂D₁ 为 Q[x,y]/(x,y)^s 对偶中的有理子模，ℓ=dim(D₁/D₀)。w 次对 Θ 满行秩，j≥w+s。 下界另取复系数 I，deg I≤j−s+1，I|Θ=0，I(A)≠0。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P643、P665。
Proof location (section numbers of this report): RELATIVE_JET.md §§2、4。
Most fragile step: 先投到旧联合行的正交补，再在局部商上乘 I，幂零项不改行列式。
Numerical checks done (what, code location, result): code/relative_jet.py，216 次，其中 122 次旧模非空。
What this does NOT show: 还未使用极小性。
Inputs still missing for the target: 须给两个方向相适应的次数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 合并 (FD3) 和 (FD4)。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-667
Lane / sub-task / target: A / D-ARITH / 极小者的局部判据
Headline (one sentence): 真点局部商对任意删减与受限增加都满足只含 p 进匹配和局部高度的双向比较。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): g=lnΞ−h，η=D/U^18，(RJ3) 对任意截断≤J/10 的嵌套局部子模成立。W≥D/U，c=W−D/U^10 时有 (RJ4)。
Hypotheses / conditions (verbatim): D 为整数，K=ln D，U=K^(1/100000)≥10^100。Θ 为互异共轭轨道的非空并，每轨匹配 9、25 的至少一个模素数特化，轨道数≤D/K，阶 D/2<d=3^a5^b≤D 均满足同一个 ℓ∈{3,5} 的 ℓ^vℓ(d)≥√(D/2)。q、u 为首个≥U^8000、U^43000 的 ℓ 幂，B=⌊U^100⌋，J=⌊D/(q B³ U^20)⌋，c≥D/U^10，方案、起始次数按 (FS1) 及紧后定义。 i∈[J,2J] 满足 (FS5)，V=V_q(i,c)，A=(9^q,25^q)。 W 为 Θ_q 和 A 的准确对数匹配积。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P643–644、P656、P663–666。
Proof location (section numbers of this report): RELATIVE_JET.md §§3–4。
Most fragile step: 两侧分别用普通 J 与 40B³i 次，取幂后的准确匹配积只能向上比较原积。
Numerical checks done (what, code location, result): code/fan_deletion.py 24 组尺度，code/relative_jet.py 216 次比较。
What this does NOT show: 一个普通点使 (RJ4) 左侧为零。
Inputs still missing for the target: 须用门槛随 c 变化及真实整数式排除短商。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按局部生成元和截断高度比较多个 c。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-668
Lane / sub-task / target: A / D-ARITH / 等宽层
Headline (one sentence): 任意局部商的连续等宽 x 层可在不增高下换成首一伴随方程。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (PL1) 成立，§1 的矩阵 M 有单位阵列且行高度≤H。
Hypotheses / conditions (verbatim): R=ℚ[x,y]/𝔟，(x,y)^s⊂𝔟，L=dim R>0，H 是总次<s 的商行饱和高度。t≥0、k≥2 为整数，dim x^iR/x^{i+1}R 在 t≤i<t+k 均为 w≥1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P644、P645，坐标和交比较。
Proof location (section numbers of this report): PLATEAU.md §1。
Most fragile step: 用的是模 x^(t+k) 后的 x^t 部分，列投影须同时处理截掉的单项式。
Numerical checks done (what, code location, result): code/plateau.py，25 张宽 1 至 4 的截断表，含分歧和重根。
What this does NOT show: 未给层连续长度。
Inputs still missing for the target: 需控制方程短系数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在每个坐标同时控制各幂的取余。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-669
Lane / sub-task / target: A / D-ARITH / 截断的同时卷积
Headline (one sentence): 每个 y 坐标的所有幂在半段内共用一个小整数卷积式。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (PL2)，1≤|Q_j(0)|≤√k exp(2H/k)。
Hypotheses / conditions (verbatim): R=ℚ[x,y]/𝔟，(x,y)^s⊂𝔟，L=dim R>0，H 是总次<s 的商行饱和高度。t≥0、k≥2 为整数，dim x^iR/x^{i+1}R 在 t≤i<t+k 均为 w≥1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P668。
Proof location (section numbers of this report): PLATEAU.md §2。
Most fragile step: 按最后一半的移位行取短向量，去掉首个非零下标之前的 x 幂。
Numerical checks done (what, code location, result): code/plateau.py，60 次非零移位和 760 次卷积。
What this does NOT show: 未估计无卷积时的单个高系数。
Inputs still missing for the target: 需消去高阶未知项。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 交替式提取最低未控制系数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-670
Lane / sub-task / target: A / D-ARITH / 伴随方程
Headline (one sentence): 用 Vandermonde 的交替展开可在存在分歧和重根时保留平方高度因子。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 1≤n≤⌊k/2⌋，全部短系数的联合高度满足 (PL3)。
Hypotheses / conditions (verbatim): R=ℚ[x,y]/𝔟，(x,y)^s⊂𝔟，L=dim R>0，H 是总次<s 的商行饱和高度。t≥0、k≥2 为整数，dim x^iR/x^{i+1}R 在 t≤i<t+k 均为 w≥1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P668–669。
Proof location (section numbers of this report): PLATEAU.md §3。
Most fragile step: 不除以判别式，各首项的高次幂共用同一个 Q(0)。
Numerical checks done (what, code location, result): code/plateau.py，100 个交替恒等式，110 个公分母检查。
What this does NOT show: 不直接给整个短行空间的高度。
Inputs still missing for the target: 还要避免反复按幂付费。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 直接提取每层的首项行列式。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-671
Lane / sub-task / target: A / D-ARITH / 多支平方截断
Headline (one sentence): 任意局部商等宽段的联合短行高度，原始高度的系数可取 8w²(n/k)²。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (PL5)，1≤n≤k/(2w)，短表取 0≤u<n 和 0≤v<wn 的全部单项式。
Hypotheses / conditions (verbatim): R=ℚ[x,y]/𝔟，(x,y)^s⊂𝔟，L=dim R>0，H 是总次<s 的商行饱和高度。t≥0、k≥2 为整数，dim x^iR/x^{i+1}R 在 t≤i<t+k 均为 w≥1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P668–670，P393 的单支比较仅作背景。
Proof location (section numbers of this report): PLATEAU.md §§4–5。
Most fragile step: 实处二范数、有限处最大模分别取到分层体积。每一处改变取值式而保持同一个 Q。
Numerical checks done (what, code location, result): code/plateau.py，45 张短行空间高度、70 次幂首项。
What this does NOT show: 不保证每个局部商都有长等宽段。
Inputs still missing for the target: 须选取受真实匹配控制的等宽段。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把逆幂代回扭点，应用真幂点非零界。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-672
Lane / sub-task / target: A / D-ARITH / 多支逆幂
Headline (one sentence): 在一条合适的等宽层区间作逆幂截断，可按全部真实匹配重数和每个准确阶的整数值交叉估计。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (PO1)、(PO2)，且若所有 P_d 真值非零则 (PO3)。
Hypotheses / conditions (verbatim): P656 的 (FS0)–(FS1) 参数，A=(9^q,25^q)，Θ_q 的准确对数匹配积 W。ℬ 为 A 处长度 1≤L≤D 的有理局部行模，Z=lnΞ(ℬ)≥h(ℬ)+CL，C≥D/(2U^10)，v=W/C，A₀=M max(1,D/C)，M 为不同阶数，S=Z/W。 S≥10^5v，1≤n≤k/(2w)，r=⌈3√(wn)⌉。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P645、P667–671。
Proof location (section numbers of this report): POWER_PLATEAU.md §§1–2、5。
Most fragile step: 选定坐标需支付至少 Z/2 的实际匹配，取零后按理想包含提升，不能清分母减少真重数。
Numerical checks done (what, code location, result): code/power_plateau.py，48 个矩阵及 576 次真实逆幂整除。
What this does NOT show: 单靠抽屉不能保证整数值非零。
Inputs still missing for the target: 需真幂点低度高界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 配次数以用 (F39)。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-673
Lane / sub-task / target: A / D-ARITH / 全部分支的局部长
Headline (one sentence): 高接触且相对高度足够低的任意局部商都有全长 <(ln D)^14。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (PO4) L<10^100(W/D)v^(87/11)A₀^(54/11)。若 W≤2D 还得 L<K^5。
Hypotheses / conditions (verbatim): P656 的 (FS0)–(FS1) 参数，A=(9^q,25^q)，Θ_q 的准确对数匹配积 W。ℬ 为 A 处长度 1≤L≤D 的有理局部行模，Z=lnΞ(ℬ)≥h(ℬ)+CL，C≥D/(2U^10)，v=W/C，A₀=M max(1,D/C)，M 为不同阶数，S=Z/W。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P417、P672。
Proof location (section numbers of this report): POWER_PLATEAU.md §§3、5。
Most fragile step: (F39) 先排除每个真值为零，逆幂代入的高度和真实底数要随阶配套。
Numerical checks done (what, code location, result): code/power_plateau.py，96 组 (PO4) 尺度，576 次整除。
What this does NOT show: 没有排除普通短商。
Inputs still missing for the target: 须把短商和原始消表空间联合。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 应用至稳定极小者。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-674
Lane / sub-task / target: A / D-ARITH / 极小者的多项式长度
Headline (one sentence): 混合阶极小者在真点的整个局部长度至多是 ln D 的固定次幂。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 任意所给 c 均有真点长度<K^14，W≤2D 时<K^5。检测 W≥D/U 时可重选表满足 (PO5)。
Hypotheses / conditions (verbatim): D 为整数，K=ln D，U=K^(1/100000)≥10^100。Θ 为互异共轭轨道的非空并，每轨匹配 9、25 的至少一个模素数特化，轨道数≤D/K，阶 D/2<d=3^a5^b≤D 均满足同一个 ℓ∈{3,5} 的 ℓ^vℓ(d)≥√(D/2)。q、u 为首个≥U^8000、U^43000 的 ℓ 幂，B=⌊U^100⌋，J=⌊D/(q B³ U^20)⌋，c≥D/U^10，方案、起始次数按 (FS1) 及紧后定义。 i∈[J,2J] 满足 (FS5)，V=V_q(i,c)，A=(9^q,25^q)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P655–656、P663、P667、P673。
Proof location (section numbers of this report): POWER_PLATEAU.md §§4–5。
Most fragile step: 同一个幂像上所有匹配素数幂均由单个短方向控制。选后不保证原极小者不变。
Numerical checks done (what, code location, result): code/power_plateau.py 96 组，code/fan_fibres.py 180 个轨道，code/fan_scales.py 181 次幂映射。
What this does NOT show: 未证明 W<D/U，更未估 T 的全体素数。
Inputs still missing for the target: 尚缺短商时只能在实际扭点表识别的约束。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查整数提升、极化和整条精度。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-675
Lane / sub-task / target: A / D-ARITH / 交替式超截断
Headline (one sentence): 已知每个余式到 mi 阶即可精确读出总阶 wmi 的首项行列式。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (SP1) 和 (SP2)。
Hypotheses / conditions (verbatim): 特征零域，P 首一 w 次，w 个 F_a 关于 Y 为多项式，系数在 𝔽[[x]] 中，取余在 x^i 内。m≥1，Q(0)=I，Z_v≡Q C_v mod x^(mi+1)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P670–671。
Proof location (section numbers of this report): SHARP_PLATEAU.md §§1、4。
Most fragile step: 部分取余后先消未选变量的首一差，Δ_S 仅在自由交替式中整除。
Numerical checks done (what, code location, result): code/sharp_plateau.py，18 次部分取余、48 次高尾替换。
What this does NOT show: 只读特定首项，无一般高精度提升。
Inputs still missing for the target: 需逐层控制矩阵。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 合并各处的层体积。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-676
Lane / sub-task / target: A / D-ARITH / 无宽度损失的平方截断
Headline (one sentence): 一段等长层的短行空间高度主项只需除以长度比下整的平方。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 1≤n≤k，(SP3) 成立，M(k) 的 y 指数上界为 kw−1。
Hypotheses / conditions (verbatim): R=ℚ[x,y]/𝔟，(x,y)^s⊂𝔟，L=dim R>0，H 是总次<s 的商行饱和高度。t≥0、k≥2 为整数，dim x^iR/x^{i+1}R 在 t≤i<t+k 均为 w≥1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P668、P671、P675。
Proof location (section numbers of this report): SHARP_PLATEAU.md §§2、4。
Most fragile step: 各处矩阵常数项为单位矩阵，比较每层时用 m 个不重合的高表层。
Numerical checks done (what, code location, result): code/sharp_plateau.py，48 组高度，42 组超出旧范围。
What this does NOT show: 加项仍含宽度且须有等长段。
Inputs still missing for the target: 需反算对幂点的收益。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 改真值的宽度幂。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-677
Lane / sub-task / target: A / D-ARITH / 未重选的真点界
Headline (one sentence): 未缩小匹配积时也能把真点局部长度上界降到 K^12。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (SP4) L<10^100(W/D)v^(65/11)A₀^(54/11)，故 P674 一般长度<K^12。
Hypotheses / conditions (verbatim): P656 的 (FS0)–(FS1) 参数，A=(9^q,25^q)，Θ_q 的准确对数匹配积 W。ℬ 为 A 处长度 1≤L≤D 的有理局部行模，Z=lnΞ(ℬ)≥h(ℬ)+CL，C≥D/(2U^10)，v=W/C，A₀=M max(1,D/C)，M 为不同阶数，S=Z/W。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P672–674、P676。
Proof location (section numbers of this report): SHARP_PLATEAU.md §§3–4。
Most fragile step: 只有高度主项除去 w²，另项单独与 D 比较。
Numerical checks done (what, code location, result): code/power_plateau.py，96 组新常数。
What this does NOT show: 未排除短的模型局部商。
Inputs still missing for the target: 仍需来自扭点整式的算术约束。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对局部截面的升回和全局短式作双向核验。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-678
Lane / sub-task / target: A / 混合周期真点的整数延拓 / D-ARITH
Headline (one sentence): 给满足实际接合条件的局部乘积商取整数与实数两种消表代表。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (IL2)–(IL4) 成立。近 R 的整数行乘 D_l 降至 i 次后已经在 V 中。
Hypotheses / conditions (verbatim): D 为整数，K=ln D，U=K^(1/100000)≥10^100。Θ 为互异共轭轨道的非空并，每轨匹配 9、25 的至少一个模素数特化，轨道数≤D/K，阶 D/2<d=3^a5^b≤D 均满足同一个 ℓ∈{3,5} 的 ℓ^vℓ(d)≥√(D/2)。q、u 为首个≥U^8000、U^43000 的 ℓ 幂，B=⌊U^100⌋，J=⌊D/(q B³ U^20)⌋，c≥D/U^10，方案、起始次数按 (FS1) 及紧后定义。 i∈[J,2J] 满足 (FS5)，V=V_q(i,c)，A=(9^q,25^q)。 𝔟 为 V 在 A 的局部理想（允许 (1)），s 最小使 𝔪^s⊂𝔟，1≤r≤U^30，𝔞=𝔪^r𝔟，n=s+r，j=i+d_q+r。ν∈𝔟∩ℤ[x,y]、degν<n、(IL0) 成立。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P652–653，P656，P665，P667，P677
Proof location (section numbers of this report): PRODUCT_LIFT.md §§1–2
Most fragile step: 全部降次投影之和才保证仍是子模，给两种代表作差时逐个调整乘子以消去扭点。
Numerical checks done (what, code location, result): code/product_lift.py，41 次核空间比较、316 次整数像、48 次共轭配对、12 组尺度端点。 8 例乘积不饱和，6 例确实降低了所需指定精度。
What this does NOT show: 没有给整数代表高度。
Inputs still missing for the target: 短商情形的一致算术节省和全部其它周期。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 分离非真点分量，同时处理共轭。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-679
Lane / sub-task / target: A / 混合周期真点的整数延拓 / D-ARITH
Headline (one sentence): 用有理配对消去分离式各嵌入的分母。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 对 (IL4) 中的每个 z，(IL5)–(IL6) 成立，d_* 与 z、ν 无关。
Hypotheses / conditions (verbatim): D 为整数，K=ln D，U=K^(1/100000)≥10^100。Θ 为互异共轭轨道的非空并，每轨匹配 9、25 的至少一个模素数特化，轨道数≤D/K，阶 D/2<d=3^a5^b≤D 均满足同一个 ℓ∈{3,5} 的 ℓ^vℓ(d)≥√(D/2)。q、u 为首个≥U^8000、U^43000 的 ℓ 幂，B=⌊U^100⌋，J=⌊D/(q B³ U^20)⌋，c≥D/U^10，方案、起始次数按 (FS1) 及紧后定义。 i∈[J,2J] 满足 (FS5)，V=V_q(i,c)，A=(9^q,25^q)。 𝔟 为 V 在 A 的局部理想（允许 (1)），s 最小使 𝔪^s⊂𝔟，1≤r≤U^30，𝔞=𝔪^r𝔟，n=s+r，j=i+d_q+r。ν∈𝔟∩ℤ[x,y]、degν<n、(IL0) 成立。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P648，P658，P660，P662–663，P678
Proof location (section numbers of this report): PRODUCT_LIFT.md §3
Most fragile step: 先用交叉乘积和整行降次证明所有共轭配对相等，才可在每个素数取最小损失。
Numerical checks done (what, code location, result): code/product_lift.py，41 次核空间比较、316 次整数像、48 次共轭配对、12 组尺度端点。
What this does NOT show: 未证明代数分离式自身有相同的有理高度。
Inputs still missing for the target: 短商情形的一致算术节省和全部其它周期。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对短对偶格的相位取整。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-680
Lane / sub-task / target: A / 混合周期真点的整数延拓 / D-ARITH
Headline (one sentence): 任意合格的局部数据可带同一小倍数在整张表上整数延拓。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 存在 1≤D₁≤exp(D/U^43) 对所有这样的 ν 同时给 (IL1)，高度至多 max(c,hν)+D/U^38。
Hypotheses / conditions (verbatim): D 为整数，K=ln D，U=K^(1/100000)≥10^100。Θ 为互异共轭轨道的非空并，每轨匹配 9、25 的至少一个模素数特化，轨道数≤D/K，阶 D/2<d=3^a5^b≤D 均满足同一个 ℓ∈{3,5} 的 ℓ^vℓ(d)≥√(D/2)。q、u 为首个≥U^8000、U^43000 的 ℓ 幂，B=⌊U^100⌋，J=⌊D/(q B³ U^20)⌋，c≥D/U^10，方案、起始次数按 (FS1) 及紧后定义。 i∈[J,2J] 满足 (FS5)，V=V_q(i,c)，A=(9^q,25^q)。 𝔟 为 V 在 A 的局部理想（允许 (1)），s 最小使 𝔪^s⊂𝔟，1≤r≤U^30，𝔞=𝔪^r𝔟，n=s+r，j=i+d_q+r。ν∈𝔟∩ℤ[x,y]、degν<n、(IL0) 成立。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P367，P678–679
Proof location (section numbers of this report): PRODUCT_LIFT.md §§1、4–5
Most fragile step: 正交投影外的剩余相位只需模一近零，投影到 R 的部分要用 Q₀ 控制。
Numerical checks done (what, code location, result): code/product_lift.py，41 次核空间比较、316 次整数像、48 次共轭配对、12 组尺度端点。 Gaussian 小例见 P367。
What this does NOT show: 得到的是 Laurent 式，不保证任意低高度 ν 凭空满足 (IL0)。
Inputs still missing for the target: 短商情形的一致算术节省和全部其它周期。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 考察给定局部层的全表消失是否给新的迹或斜线约束。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-681
Lane / sub-task / target: A / 代数系数降到整数 / D-ARITH
Headline (one sentence): 有理空间内全部低绝对高度向量落入同一小整数向量张成。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): v∈L_Qbar 非零，h₁(v)≤H，则 v 属于 L=L_Q∩ℤⁿ 内 Euclidean 长度≤16l exp(H) 的向量的代数数张成。
Hypotheses / conditions (verbatim): L_Q⊂ℚⁿ 有理维数 l>0，h₁ 用 P648 的规范。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P367、P648。
Proof location (section numbers of this report): FULL_LIFT.md §1 (FLI1)。
Most fragile step: 短对偶行的正交空间要整个落入短整行张成，仅维数够大不保证。逐步移最近点使差向量都短。
Numerical checks done (what, code location, result): code/full_lift.py，2880 个二次域对偶配对、14 件有非零短行的实例。
What this does NOT show: 不控制表示用的代数数系数。
Inputs still missing for the target: 用于保住 A 处的非零值。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把分离式从逐处高度转成公共整数乘子。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-682
Lane / sub-task / target: A / 扭点表与局部商 / D-ARITH
Headline (one sentence): 同一整数乘子可把任意相容的完整表值和局部数据一起短延拓。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 存在 (FLI2) 的 H，匹配处损失 (FLI3)。任意逐轨整数 v、局部整式 ν 满足 (FLI4) 时，可同时取整数 Laurent P∈S_j，拟合 a_w H(v,ν)，对数一范数≤max(c,h)+D/U^73。
Hypotheses / conditions (verbatim): D 为整数，K=ln D，U=K^(1/100000)≥10^100。Θ 为互异共轭轨道的非空并，每轨匹配 9、25 的至少一个模素数特化，轨道数≤D/K，阶 D/2<d=3^a5^b≤D 均满足同一个 ℓ∈{3,5} 的 ℓ^vℓ(d)≥√(D/2)。q、u 为首个≥U^8000、U^43000 的 ℓ 幂，B=⌊U^100⌋，J=⌊D/(q B³ U^20)⌋，c≥D/U^10，方案、起始次数按 (FS1) 及紧后定义。 i∈[J,2J] 满足 (FS5)，V=V_q(i,c)，A=(9^q,25^q)。 V=V₋⊕𝒜，𝔟=I(𝒜)，s 最小使 𝔪^s⊂𝔟，w=32T_q，j=i+d_q。 ν 总次<s 或为零，h=ln max(1,‖v‖∞,‖ν‖₁)，条件逐 p|G 为 v_p(v(θ_p)−ν(Δ_p))≥m_p[𝔟]。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P367、525、633、642、651–653、656、662–663、665、667、677–679、681。
Proof location (section numbers of this report): FULL_LIFT.md §§2–3 (FLI2)–(FLI7)。
Most fragile step: 实插值和整数代表乘 H 后的差在 V_i 的正交补，按所有短对偶行降次，只在保全局部数据的核中取整。
Numerical checks done (what, code location, result): code/full_lift.py，30 个系统 326 列核验，15 个需公倍数，另核 48 次取整、16 个参数端点。
What this does NOT show: H 不保证在表上无零，也不保证未乘前能短拟合。
Inputs still missing for the target: 缺去掉真点接合条件的手段。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在一个分式的整除截面上应用。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-683
Lane / sub-task / target: A / 曲线截面 / D-ARITH
Headline (one sentence): 保留模任意整式的整个截面，同时令延拓在扭点表上消失。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (FLI8) 在整数 Laurent 环和局部商中同时成立。特别 (FLI9) 给出统一乘子 a_w H(X,b)(X−a)^(s+1)，额外零的次数恰为 s+1。
Hypotheses / conditions (verbatim): D 为整数，K=ln D，U=K^(1/100000)≥10^100。Θ 为互异共轭轨道的非空并，每轨匹配 9、25 的至少一个模素数特化，轨道数≤D/K，阶 D/2<d=3^a5^b≤D 均满足同一个 ℓ∈{3,5} 的 ℓ^vℓ(d)≥√(D/2)。q、u 为首个≥U^8000、U^43000 的 ℓ 幂，B=⌊U^100⌋，J=⌊D/(q B³ U^20)⌋，c≥D/U^10，方案、起始次数按 (FS1) 及紧后定义。 i∈[J,2J] 满足 (FS5)，V=V_q(i,c)，A=(9^q,25^q)。 V=V₋⊕𝒜，𝔟=I(𝒜)，s 最小使 𝔪^s⊂𝔟，w=32T_q，j=i+d_q。 普通整数 R,F，R 在表上非零，v=F/R 在 R_* 内且有 ν 如 (FLI4)，h 按 P682。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P682。
Proof location (section numbers of this report): FULL_LIFT.md §4 (FLI8)–(FLI10)。
Most fragile step: 只知分式在匹配处整不足，还须在每个分量整且在局部达到 m_p[𝔟]。
Numerical checks done (what, code location, result): code/full_lift.py 的 60 次整截面检查，其中 45 次先乘 X−a 能降分母。
What this does NOT show: 未移除额外的 s+1 个零。
Inputs still missing for the target: 尾积大小仍无矛盾。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查有理斜率的整条 Newton 边和相邻边。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-684
Lane / sub-task / target: A / 斜率算术 / D-ARITH
Headline (one sentence): 任意连续 Newton 边的整性检验只丢一次分子因子，反向只需表的整数指数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): §1 的每个 t<κ 有 ZF_t/y^(t+1) 在全表整，t=κ 可去掉 Z。给定满足相应条件的 E₀,…,E_t 及 κ≥t，可将前缀乘 a_w 后升起。
Hypotheses / conditions (verbatim): a=9^q，b=25^q，q≥1。Θ⊂μ_Q² 是非空无重共轭稳定扭点表，Q 只含 3、5 为素因子，Z=a−X，y=Y−b。非零整数 P(S,Y) 在 S=Z/y 的扭点表上消失，κ=max{j−l:[S^j y^l]P(S,b+y)≠0}≥0。 反向要求 E₀ 非零，t=κ 时给无 Z 的整性。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P525、642。
Proof location (section numbers of this report): ANGULAR_EDGE.md §1 (AE1)–(AE2)。
Most fragile step: 各项有不同的 Z 因子，需分 u<v 和 u≥v，分歧处直接在整环检查。
Numerical checks done (what, code location, result): code/angular_edge.py，151 件式子的 996 次检验及 96 次反向，150 次不能省去 Z。
What this does NOT show: 不控制反向系数高度。
Inputs still missing for the target: 新整性条件尚未带来匹配积的节省。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 控制所有前缀的高度。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-685
Lane / sub-task / target: A / 斜率算术 / D-ARITH
Headline (one sentence): 低次数相容前缀可同时延拓到同一个乘子和真点重数位移。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (AE3) 在 κ=t+1 时成立，首边 E₀ 多乘 C(Z,0)Z^s，C(0,0)≠0，所得次数≤D/(qU^19) 且对数范数≤max(c,h_E)+D/U^19。
Hypotheses / conditions (verbatim): D 为整数，K=ln D，U=K^(1/100000)≥10^100。Θ 为互异共轭轨道的非空并，每轨匹配 9、25 的至少一个模素数特化，轨道数≤D/K，阶 D/2<d=3^a5^b≤D 均满足同一个 ℓ∈{3,5} 的 ℓ^vℓ(d)≥√(D/2)。q、u 为首个≥U^8000、U^43000 的 ℓ 幂，B=⌊U^100⌋，J=⌊D/(q B³ U^20)⌋，c≥D/U^10，方案、起始次数按 (FS1) 及紧后定义。 i∈[J,2J] 满足 (FS5)，V=V_q(i,c)，A=(9^q,25^q)。 V=V₋⊕𝒜，𝔟=I(𝒜)，s 最小使 𝔪^s⊂𝔟，w=32T_q，j=i+d_q。 Θ=Θ_q，Z=a−X，y=Y−b，E₀≠0，ZF_t/y^(t+1) 在全表整，t+max deg E_h≤D/(qU^30)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P651、682–684。
Proof location (section numbers of this report): ANGULAR_EDGE.md §2 (AE3)。
Most fragile step: Laurent 清幂只乘局部单位，除 y^(t+1) 须先代入 Z=Sy。
Numerical checks done (what, code location, result): code/angular_edge.py 的 96 份前缀，code/full_lift.py 的 60 个截面和 16 组端点。
What this does NOT show: 没有去掉 Z^s。
Inputs still missing for the target: 尚须在无重数损失下逼迫一件非零读数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用统一乘子联合多个方向。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-686
Lane / sub-task / target: A / 第二坐标纤维 / D-ARITH
Headline (one sentence): 同一第二坐标的全部根可逐列强制整除，在整数读数和 norm 处有不同精度。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (AE4)–(AE6) 成立。a_f≥2 时 C_j(b) 有整个 M_f，若 Φ_f 不整除 P_j 则 norm 有 M_f^a_f/G_f。
Hypotheses / conditions (verbatim): a=9^q，b=25^q，q≥1。Θ⊂μ_Q² 是非空无重共轭稳定扭点表，Q 只含 3、5 为素因子，Z=a−X，y=Y−b。非零整数 P(S,Y) 在 S=Z/y 的扭点表上消失，κ=max{j−l:[S^j y^l]P(S,b+y)≠0}≥0。 对所有 P_j≠0，deg P_j<T，ln‖P_j‖₁≤h_j，m=deg_S P。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P525、648。
Proof location (section numbers of this report): ANGULAR_EDGE.md §3 (AE4)–(AE6)。
Most fragile step: C_j(b) 与 C_j(η) 只能直接传递第一层。
Numerical checks done (what, code location, result): code/angular_edge.py 核验 679 个系数和 30 次高幂，有 24 件否定过强版本。
What this does NOT show: 未得全尾费用。
Inputs still missing for the target: 首项的范数门槛仍与出现高度相抵。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用多张邻表的共同低余度测试。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-687
Lane / sub-task / target: A / 混合阶 / D-ARITH
Headline (one sentence): 任意多条给定幂的曲线可同用一个在真点非零的消极点式
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (DL1)，λ 按分组相等，全部切向避开 E，匹配赋值在除 R 后至多损失 re，包含重合或高重坏方向。
Hypotheses / conditions (verbatim): D 为整数，K=ln D，U=K^(1/100000)≥10^100。Θ 为互异共轭轨道的非空并，每轨匹配 9、25 的至少一个模素数特化，轨道数≤D/K，阶 D/2<d=3^a5^b≤D 均满足同一个 ℓ∈{3,5} 的 ℓ^vℓ(d)≥√(D/2)。q、u 为首个≥U^8000、U^43000 的 ℓ 幂，B=⌊U^100⌋，J=⌊D/(q B³ U^20)⌋，c≥D/U^10，方案、起始次数按 (FS1) 及紧后定义。 i∈[J,2J] 满足 (FS5)，V=V_q(i,c)，A=(9^q,25^q)。 V=V₋⊕𝒜，𝔟=I(𝒜)，s 最小使 𝔪^s⊂𝔟，w=32T_q，j=i+d_q。 1≤r≤U^90000 为整数，任意 r 个非负整数幂对、任意下标分组和次数≤r 的非零有理齐次式 E，R_t=λ_t(X−a)+(Y−b)X^{i_t}Y^{j_t}。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P642 P656 P667 P681
Proof location (section numbers of this report): DIVIDED_LINES.md §1
Most fragile step: 坏权重只控制 g₀，额外赋值可能大于 e，要单独用每轨范数和单位进位。
Numerical checks done (what, code location, result): code/divided_lines.py 60 系统，坏素数 22 处，其中 12 处多个因子同坏。
What this does NOT show: B 在全表可逆。
Inputs still missing for the target: 高重截面的非平凡求值。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 查压缩后不同幂表的共同限制。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-688
Lane / sub-task / target: A / 混合阶 / D-ARITH
Headline (one sentence): 带权局部相容时可延拓全部幂截面
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 给任意满足 (DL2) 的 μ 有 (DL3)，任意高频幂不改变 P 的支撑，C 对所有 μ 共用。
Hypotheses / conditions (verbatim): D 为整数，K=ln D，U=K^(1/100000)≥10^100。Θ 为互异共轭轨道的非空并，每轨匹配 9、25 的至少一个模素数特化，轨道数≤D/K，阶 D/2<d=3^a5^b≤D 均满足同一个 ℓ∈{3,5} 的 ℓ^vℓ(d)≥√(D/2)。q、u 为首个≥U^8000、U^43000 的 ℓ 幂，B=⌊U^100⌋，J=⌊D/(q B³ U^20)⌋，c≥D/U^10，方案、起始次数按 (FS1) 及紧后定义。 i∈[J,2J] 满足 (FS5)，V=V_q(i,c)，A=(9^q,25^q)。 V=V₋⊕𝒜，𝔟=I(𝒜)，s 最小使 𝔪^s⊂𝔟，w=32T_q，j=i+d_q。 1≤r≤U^90000 为整数，任意 r 个非负整数幂对、任意下标分组和次数≤r 的非零有理齐次式 E，R_t=λ_t(X−a)+(Y−b)X^{i_t}Y^{j_t}。 方向和 B 满足 P687，μ 为普通整数式，v_pμ(θ_p)≥re+m_p[𝔟]。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P682 P687
Proof location (section numbers of this report): DIVIDED_LINES.md §2
Most fragile step: B 的扭点值只用原始匹配权重限制整轨失效，不能当作处处非零。
Numerical checks done (what, code location, result): code/divided_lines.py 120 列均为非零且可提升。
What this does NOT show: P 在 A 某一低次项非零。
Inputs still missing for the target: 延拓后额外整除。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用 T 变量作同时升降。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-689
Lane / sub-task / target: A / 混合阶 / D-ARITH
Headline (one sentence): 可精确保留分母同阶齐次项并使其在各条曲线上同时非零
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (DL4) 的 E 可选，W>c+D/U^18 时 L 及全部曲线上的最低阶均为 r、P 非零。W≤2D/U 且普通幂局部商时 r=⌈U^100⌉ 已给 h(μ)≤D/U^89。
Hypotheses / conditions (verbatim): D 为整数，K=ln D，U=K^(1/100000)≥10^100。Θ 为互异共轭轨道的非空并，每轨匹配 9、25 的至少一个模素数特化，轨道数≤D/K，阶 D/2<d=3^a5^b≤D 均满足同一个 ℓ∈{3,5} 的 ℓ^vℓ(d)≥√(D/2)。q、u 为首个≥U^8000、U^43000 的 ℓ 幂，B=⌊U^100⌋，J=⌊D/(q B³ U^20)⌋，c≥D/U^10，方案、起始次数按 (FS1) 及紧后定义。 i∈[J,2J] 满足 (FS5)，V=V_q(i,c)，A=(9^q,25^q)。 V=V₋⊕𝒜，𝔟=I(𝒜)，s 最小使 𝔪^s⊂𝔟，w=32T_q，j=i+d_q。 1≤r≤U^90000 为整数，任意 r 个非负整数幂对、任意下标分组，R_t=λ_t(X−a)+(Y−b)X^{i_t}Y^{j_t}。 先选 E 再选 λ，用 (DL1)、(DL3) 构造。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P667 P687 P688
Proof location (section numbers of this report): DIVIDED_LINES.md §3
Most fragile step: 每条复直线最多交两个表点，故高阶共轭轨不能使 E 消失。一般长度不能用普通幂估计。
Numerical checks done (what, code location, result): code/divided_lines.py 60 次低阶、18 次高阶、8 组尺度端点。
What this does NOT show: 任意局部商在 r=⌈U^100⌉ 的同样上界。
Inputs still missing for the target: 高度与消失阶的联动。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 考察等比平移上的系数插值。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-690
Lane / sub-task / target: A / 带时间参数的幂点 / D-ARITH
Headline (one sentence): 按每颗素数自己的频率折叠后，连续时间上的全部高次整除不付阶乘
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (TF1)–(TF2)，任意整数 n，v_p S_C(n)≥me_p，G^m 整除总和分子，且适用同一剩余圆盘的任意 p 整 Taylor 函数。
Hypotheses / conditions (verbatim): 正整数 z_i 互异，G=∏p^{e_p} 与其互素，各 p 给出模 p^{e_p} 同值类的任一细分。M>L≥0，m=M−L，整数二项坐标 b_il，S_C(t)=∑_{i∈C}z_i^t∑_{l=0}^L b_il binom(t,l)，在 [0,M) 的每个整数 t、每个 p、每个块 C 为零。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足，压缩表参数 P656 P665
Proof location (section numbers of this report): TIME_FOLD.md §1
Most fragile step: 须在每个块分别有全部时间条件。实际表取各轨道生成的全循环群。
Numerical checks done (what, code location, result): code/time_fold.py 2940 块值、748 真值、2 个恰取下界。
What this does NOT show: 原始仅本原轨道消失自动给全类。
Inputs still missing for the target: 确保足够高度内读到非零。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验对数支及微分逼近。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-691
Lane / sub-task / target: A / 带时间参数的幂点 / D-ARITH
Headline (one sentence): 使用独立整数时间后强制消失的连续区间可长于取样长度
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (TF3)–(TF4)，P656 设置且 W≥D/U 时有非零系数解，h_b≤MD/U^90000，在 |n|≤MU^98 上 S(n)=0。
Hypotheses / conditions (verbatim): 正整数 z_i 互异，G=∏p^{e_p} 与其互素，各 p 给出模 p^{e_p} 同值类的任一细分。M>L≥0，m=M−L，整数二项坐标 b_il，S_C(t)=∑_{i∈C}z_i^t∑_{l=0}^L b_il binom(t,l)，在 [0,M) 的每个整数 t、每个 p、每个块 C 为零。 对实际基数 (9^q,25^q)，块同轨去重，使用 §2 指标盒与参数，M≥4，L=⌊M/2⌋，满足 (FS0)–(FS1)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P656 P690
Proof location (section numbers of this report): TIME_FOLD.md §2
Most fragile step: 负时间的真实共同分母和支撑两轴的共同上界。
Numerical checks done (what, code location, result): code/time_fold.py 13 系统、4 个尺度端点。
What this does NOT show: S 恒为零或 W 小。
Inputs still missing for the target: 越过总列数造成的非零障碍。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对一组解同时约束微分关系。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-692
Lane / sub-task / target: A / 带时间参数的幂点 / D-ARITH
Headline (one sentence): 端点积分精确对应负时间，直接平方会失去整除
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (TF5)–(TF6)，在同余类上和为零且各自端点有 m−1 重的整数多项式可给 m 层整除，平方版本在 7 上失败。
Hypotheses / conditions (verbatim): 正整数 z_i 互异，G=∏p^{e_p} 与其互素，各 p 给出模 p^{e_p} 同值类的任一细分。M>L≥0，m=M−L，整数二项坐标 b_il，S_C(t)=∑_{i∈C}z_i^t∑_{l=0}^L b_il binom(t,l)，在 [0,M) 的每个整数 t、每个 p、每个块 C 为零。 端点 1/z_i，或 (TF6) 的逐类同余正整数端点。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P690
Proof location (section numbers of this report): TIME_FOLD.md §§3–4
Most fragile step: 反向变换只能先在有理数上做，反例另给与 7 互素的清分母。
Numerical checks done (what, code location, result): code/time_fold.py 260 次积分、52 次正平方、1 个双类反例。
What this does NOT show: 所有正定测试都无效。
Inputs still missing for the target: 能保证非零的高次整除。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查 Stieltjes transform 的短微分算子。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-693
Lane / sub-task / target: A / 带时间参数的幂点 / D-ARITH
Headline (one sentence): 消去对数后得到整数公分母与算子系数次数无关的多项式
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (LO2) 及 §1.2。A_M 乘 ∑D_a g_a 的每个系数被 G^{d+1−r} 整除。只看初始 J 个矩即可判断系数次数≤J 的算子余式。
Hypotheses / conditions (verbatim): 沿用 P690 的 z_i、G>1、分块，x_i=1/z_i，0≤d<M。(LO0) 的各列 f_ia 为次数<M 的整数多项式，(1−z_i t)^d|f_ia，z_i^j|[t^j]f_ia，每块的列和恒为零。g_a=∑_i∫₀^{x_i} f_ia(t)/(X−t) dt。 D_a 为 0≤r≤d 阶以内的整数多项式系数 Hasse 算子，逐 i 有 ∑D_a f_ia=0。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P690 P692
Proof location (section numbers of this report): LOG_OPERATOR.md §1
Most fragile step: 分部积分的下端点项必须求和，(X−t) 除法不能把 c 的高次转入 t。
Numerical checks done (what, code location, result): code/log_operator.py 40 例整除及无穷处读数，20 个非零。
What this does NOT show: 算子余式非零。
Inputs still missing for the target: 小高度非零算子。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 考虑不同阶的公共对偶。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-694
Lane / sub-task / target: A / 带时间参数的幂点 / D-ARITH
Headline (one sentence): 真实端点对数允许共同二阶算子的最高系数只有单根
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): §2 给两个端点的显式无限族，Df_i=Dg=0，g≠0，最高系数在每个活动端点只有单根。
Hypotheses / conditions (verbatim): 沿用 P690 的 z_i、G>1、分块，x_i=1/z_i，0≤d<M。(LO0) 的各列 f_ia 为次数<M 的整数多项式，(1−z_i t)^d|f_ia，z_i^j|[t^j]f_ia，每块的列和恒为零。g_a=∑_i∫₀^{x_i} f_ia(t)/(X−t) dt。 z₁=a,z₂=b 正且不同，a≡b mod G，单块，d≥2，n≥0，M=2d+n+1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P693
Proof location (section numbers of this report): LOG_OPERATOR.md §2
Most fragile step: 局部解析余项可以抵消对数解的非对数导数。
Numerical checks done (what, code location, result): code/log_operator.py 20 个二阶算子。
What this does NOT show: 大匹配情形的小系数分离不可能。
Inputs still missing for the target: 排除共同算子以外的读法。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验接近全重数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-695
Lane / sub-task / target: A / 带时间参数的幂点 / D-ARITH
Headline (one sentence): 接近全重数和算子低次数也容许同时消去全部对数
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): 存在非零列、h 个活动端点，及非零 D 满足 (LO4)，g≠0。
Hypotheses / conditions (verbatim): 沿用 P690 的 z_i、G>1、分块，x_i=1/z_i，0≤d<M。(LO0) 的各列 f_ia 为次数<M 的整数多项式，(1−z_i t)^d|f_ia，z_i^j|[t^j]f_ia，每块的列和恒为零。g_a=∑_i∫₀^{x_i} f_ia(t)/(X−t) dt。 一列，n≥12，M≥100n 是 10 的倍数，d=9M/10−1，z_i=9^{3i},0≤i<n，G=7，单块。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P692 P693
Proof location (section numbers of this report): LOG_OPERATOR.md §3
Most fragile step: 先加零矩条件再按实际 h 计未知数。
Numerical checks done (what, code location, result): code/log_operator.py 18 组维数。
What this does NOT show: W 大时也一定有同样数据。
Inputs still missing for the target: 使用全部匹配的实际算术。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 考察高次算子与时间振幅联动。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-696
Lane / sub-task / target: A / 时间折叠 / D-ARITH
Headline (one sentence): 由真实匹配积给扭点核的斜带宽度下界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 令 B₀=R ln(2ab)，Z=min_{∑_{O∈E} ln q_O≤B₀}∑_{O∉E}|O|。在全部 O 上消失的非零有理式，其实际支撑的 λ 宽度至少 Z ln b/(4R)。
Hypotheses / conditions (verbatim): A=(9^q,25^q)=(a,b)，q,R 为正整数。非空互异的奇阶扭点共轭轨道 O，各有互素整数 q_O≥1，W=∑ ln q_O>0。对每个 p^e∥q_O，O={(ξ^u,ξ^v):ord ξ=d}、gcd(u,v,d)=1 且存在 z 模 p^e 满足 z^d=1、ord_p z=d、A≡(z^u,z^v)。指数 (i,j) 互异且在 [0,R]² 内，λ=i ln a+j ln b。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P383 §1.1、P455 §1.2，轨道有理性见 SHIFT_SPACE §2.1。
Proof location (section numbers of this report): STRIP_WIDTH.md §1 (SW1)–(SW3)
Most fragile step: 不动成分要一并扣，单轴因子数可能超过 R。斜带相交需除代换的覆盖度。
Numerical checks done (what, code location, result): code/strip_width.py，836 条切片及主要核，345 条实际有未扣的匹配。
What this does NOT show: 不估计 W，不给目标纤维的额外稀疏性。
Inputs still missing for the target: 需要足够多时刻的全折叠。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 转到多项式振幅。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-697
Lane / sub-task / target: A / 时间折叠 / D-ARITH
Headline (one sentence): 多项式振幅不能使主项在过多时刻横跨同一斜率。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 取 E=ln(2Irν^{r/2})，r=min(I,N)、I 指标数、N 块数、ν 轨道数。每个非零时刻距峰值对数≤E 的主项宽度的最小值 Δ*≥Z ln b/(4R)，且每 δ>0 满足 (M−L)(Δ*−2δ)≤H(2L+1+2⌊(3M+E)/δ⌋)，H 是全体 λ 跨度。
Hypotheses / conditions (verbatim): A=(9^q,25^q)=(a,b)，q,R 为正整数。非空互异的奇阶扭点共轭轨道 O，各有互素整数 q_O≥1，W=∑ ln q_O>0。对每个 p^e∥q_O，O={(ξ^u,ξ^v):ord ξ=d}、gcd(u,v,d)=1 且存在 z 模 p^e 满足 z^d=1、ord_p z=d、A≡(z^u,z^v)。指数 (i,j) 互异且在 [0,R]² 内，λ=i ln a+j ln b。z_i=exp(λ_i)。有理多项式 P_i 次数≤L<M 且不全为零，0≤t<M 各 z_i^t P_i(t) 对每条完整循环群的指标同值类分块求和为零。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P696，P690 §1.1。
Proof location (section numbers of this report): STRIP_WIDTH.md §2 (SW4)–(SW6)
Most fragile step: 同一主项允许 L 个坏整数。只能在跨越给定斜率的集合内取最大值。
Numerical checks done (what, code location, result): code/strip_width.py，2816 条小值上界、489 个区间核验。
What this does NOT show: 单由 P691 的可解范围不矛盾，不借用 P-z0 或 P-proj。
Inputs still missing for the target: 临界比率 L/M 与 Z/R² 同尺度。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查能否利用原始折叠区间内的系数导数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-698
Lane / sub-task / target: A / 端点积分 / D-ARITH
Headline (one sentence): 未左乘算子时的余式系数是降一次的截断差分。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): V_h=Q_h(T)/(T−h)，0≤k≤d 时 [X^{h−k}]R_k=∑_{j≤h}(−1)^j binom(D,j)binom(j,k)V_h(j)，也等于右段和的负数。L=0 的所有余式必零。
Hypotheses / conditions (verbatim): D=M−1，0≤L≤D，z_i 是 I 个互异正整数，P_i 是次数≤L 的有理多项式，Q_h(T)=∑_i z_i^h P_i(T)，Q_h(h)=0 (0≤h≤D)，d=D−L。f_i,R_k 如 ENDPOINT_RANK §1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P692、P693。
Proof location (section numbers of this report): ENDPOINT_RANK.md §1 (ER1)
Most fragile step: 只在 (LO1) 后使用 (LO2)，h 点必须读导数。
Numerical checks done (what, code location, result): code/endpoint_rank.py，1942 个系数对合，两件 L=0 全零。
What this does NOT show: R_k 本身不一定有整除。
Inputs still missing for the target: 消对数的有效组合。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 估计截断差分的核。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-699
Lane / sub-task / target: A / 端点积分 / D-ARITH
Headline (one sentence): 截断矩阵的精确秩给出了长时间下必有非零余式的范围。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 0≤r≤D−L，取 0≤k≤r 的 (ER1) 作为作用在任意次数<L 的 V 上的映射，秩 min(L,r+1,h+1,D−h)。若 r+1≥L≥1 且 D−2L+2≥I，P_i 不全为零则有 R_k 非零。
Hypotheses / conditions (verbatim): D=M−1，0≤L≤D，z_i 是 I 个互异正整数，P_i 是次数≤L 的有理多项式，Q_h(T)=∑_i z_i^h P_i(T)，Q_h(h)=0 (0≤h≤D)，d=D−L。f_i,R_k 如 ENDPOINT_RANK §1。0≤h≤D。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P698。
Proof location (section numbers of this report): ENDPOINT_RANK.md §§2–2.1 (ER2)–(ER3)
Most fragile step: Rolle 只在两个不相交段内用，短段另按求值秩。
Numerical checks done (what, code location, result): code/endpoint_rank.py，5005 个秩、2744 个核、47 个足长检测通过。51 个非零例均有单独读数不具备所需整除。
What this does NOT show: 不保证受 (LO1) 约束的非零，没有用 targets 或投影。
Inputs still missing for the target: 低高度的消对数关系。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验多读数分摊高度的可能性。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-700
Lane / sub-task / target: A / 多列折叠 / D-ARITH
Headline (one sentence): 同时扣除两个投影的对角可估独立折叠关系数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): t=dim{(u_i)∈⊕E_i:B(u_i)=0} 满足 t≤(D−t)(κ−1)ρ²，从而 t/s≤κ(κ−1)ρ²/(1+(κ−1)ρ²)。
Hypotheses / conditions (verbatim): U 为 s>0 维复空间，E_i≤U (1≤i≤n)，D=∑dim E_i>0。每个 V≤U 满足 ∑dim(E_i∩V)≤κ dim V，κ≥1。B 有 n 列，存在 C=LB 满足 C_ii=1 且 |C_ij|≤ρ (i≠j)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P546 §2 的 Gram 导数，本文给出独立下界。
Proof location (section numbers of this report): FOLD_BALANCE.md §1 (FB0)–(FB2)
Most fragile step: 逼近下确界限制收缩，旗子式取极限的行基。核维数在每一步保持。
Numerical checks done (what, code location, result): code/fold_balance.py，592 次检查，56 次正维数取等。
What this does NOT show: 不自动下估 t。
Inputs still missing for the target: 构造独立低复杂度读数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 应用于向量多项式的高重零。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-701
Lane / sub-task / target: A / 多列折叠 / D-ARITH
Headline (one sentence): 共用低阶 jets 的多列积分不能单靠独立读数分摊指定的整份高度。
Claim type: PROVED
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): E_i 为在 x_i 上至少 d 重的向量，κ=(M−1)/(d−r)，B 为块指示，ρ=H/W，H=max ln z_i，W=ln G。若 0<β=κρ<1，则 t/s≤β²<β。
Hypotheses / conditions (verbatim): P690 的 z_i 互异，G>1。U≤ℂ[X]_{<M}^a，s=dim U>0，0≤r<d<M，常数基的 0..r 阶 Hasse jet 矩阵在 ℂ(X) 上秩 s。x_i=1/z_i，t 如 P700。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P700、P690。
Proof location (section numbers of this report): FOLD_BALANCE.md §2 (FB3)–(FB4)
Most fragile step: 一般点 jet 秩不是任意多列微分算子自动满足。中心化用全 1 行。
Numerical checks done (what, code location, result): code/fold_balance.py，96 组标量、60 组向量，48 次正 t 且 ρ<1。
What this does NOT show: 不限制降低导数子式高度、迭代等其他方法。无 targets 或投影假定。
Inputs still missing for the target: 能低成本保留非零整除的变换。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 转向不同侧同时取导的双线性核。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-702
Lane / sub-task / target: A / 时间差分 / D-ARITH
Headline (one sentence): 任意次数整系数平移算子的精度只扣原取样长度的阶乘费用。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 任取块内 z_*，∑_{i∈C}(z_i/z_*)^T Q_i(T) 的每个普通幂系数均有 v_p≥γ_p，且系数随次数 p 进趋零。最大系数界为 (FG2)。
Hypotheses / conditions (verbatim): 正整数 z_i 互异，G=∏p^{e_p} 与其互素，各 p 给出模 p^{e_p} 同值类的任一细分。M>L≥0，m=M−L，整数二项坐标 b_il，S_C(t)=∑_{i∈C}z_i^t∑_{l=0}^L b_il binom(t,l)，在 [0,M) 的每个整数 t、每个 p、每个块 C 为零。只取奇素数，允许列 a 共用参数和分块。整数多项式 c_ja(T) 次数不限，0≤j≤r，Q_i=L!∑_{j,a}c_ja(T)z_i^j P_ia(T+j)。G_p(b)=min_{b≤k≤2b}(e_p k−v_p(k!))，γ_p=G_p(M)−e_pL+v_p(L!)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P690 (TF2)。
Proof location (section numbers of this report): FOLD_GAP.md §1 (FG1)–(FG2)
Most fragile step: 先转普通幂再乘任意次数系数。只在收敛的整幂级数上作整数平移。
Numerical checks done (what, code location, result): code/fold_gap.py，4002 项及 215 次单块隔离通过。
What this does NOT show: 未给出可用高度内的非零隔离算子。
Inputs still missing for the target: 投影到指定频率的有效短向量。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 改成只留一个次数层。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-703
Lane / sub-task / target: A / 时间差分 / D-ARITH
Headline (one sentence): 指定的孤立层可以逐个频率读出并扣除同余块真实差的赋值。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): K 层每个 i∈C 的系数赋值至少 min(γ_p,G_p(b+s−1))−∑_{j∈C,j≠i}v_p(z_i−z_j)，总权有 (FG4)。
Hypotheses / conditions (verbatim): 正整数 z_i 互异，G=∏p^{e_p} 与其互素，各 p 给出模 p^{e_p} 同值类的任一细分。M>L≥0，m=M−L，整数二项坐标 b_il，S_C(t)=∑_{i∈C}z_i^t∑_{l=0}^L b_il binom(t,l)，在 [0,M) 的每个整数 t、每个 p、每个块 C 为零。只取奇素数，允许列 a 共用参数和分块。整数多项式 c_ja(T) 次数不限，0≤j≤r，Q_i=L!∑_{j,a}c_ja(T)z_i^j P_ia(T+j)。G_p(b)=min_{b≤k≤2b}(e_p k−v_p(k!))，γ_p=G_p(M)−e_pL+v_p(L!)。K≥0、b≥1，s=|C|。全块各 Q_i 在 K−b<v<K 及 K<v<K+s 的系数均为零。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P702。
Proof location (section numbers of this report): FOLD_GAP.md §2 (FG3)–(FG4)
Most fragile step: 按逆 Vandermonde 的分子次数补回 (s−1−h)e，分母取完整差，含额外重数。
Numerical checks done (what, code location, result): code/fold_gap.py，215 个非零指定层，70 个有额外重数，4 个正下界取等。
What this does NOT show: 没有在一般混合阶构造出小高度的非零层。无任何 targets 假定。
Inputs still missing for the target: 避免消掉欲读层。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 查交叉差分的代数饱和及双线性核。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-704
Lane / sub-task / target: A / 双线性读数 / D-ARITH
Headline (one sentence): 奇次加法对数核的有理余式仅留一次分母，实对角严格正。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (CR1)–(CR4)。按比值消对数后 T₀ bᵗR b′ 被 ∏p^{max(0,2(M−L)e_p−⌊log_p(2M)⌋)} 整除，T₀=lcm(1,…,2L) lcm_{i,j}(z_i+z_j)。对角读数等于 D!∫(ℒ_X exp(−sX))²s^{−D−1}ds，对非零实数据为正。
Hypotheses / conditions (verbatim): P690 共两列整数解，L≥1，M≥2L，D=2L−1。G 为奇数，所有 z_i+z_j 与 G 互素。整除要求 (CR2)，实积分对角式只要 ℒ 消次数≤D。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P690。
Proof location (section numbers of this report): CAUCHY_RANK.md §1 (CR1)–(CR4)
Most fragile step: 分块两侧先消矩，再合并放在本原单位圆盘内的对数；实正性只在对角或正半定时。
Numerical checks done (what, code location, result): code/cauchy_pair.py、code/cauchy_rank.py，462 个配对、74 个消对数、4 个实积分。
What this does NOT show: 未给出低高度正半定矩阵。
Inputs still missing for the target: 低高度非零组合。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 先排除任意常数下的低秩。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-705
Lane / sub-task / target: A / 双线性读数 / D-ARITH
Headline (one sentence): 对数系数可按有序对任意改变，有理余式仍接近满秩。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): rank K≥d−2n²−(2L−2n+1)，允许 λ 非对称。
Hypotheses / conditions (verbatim): n 个互异正数 z_i，整数 L≥2n，d=n(L+1)，D=2L−1，A、R 是 (CR1) 的有理式矩阵，任意 λ_ij∈ℂ，K 的第 (i,u),(j,v) 项为 R_iu,jv+λ_ij A_iu,jv。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P704 的 (CR1)，只用形式级数。
Proof location (section numbers of this report): CAUCHY_RANK.md §2 (CR5)–(CR6)
Most fragile step: 平台只需一侧，另一侧用非零生成元排除垂直分量。两边配对使用转置。
Numerical checks done (what, code location, result): code/cauchy_rank.py，38 张模素数满秩，19 个非对称，19392 个方程项、3664 个变换。
What this does NOT show: 无非零小子式的高度或大小估计。
Inputs still missing for the target: 投到真实短解核后作整数配对。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在该核上检查仍有多少秩。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-706
Lane / sub-task / target: A / 双线性读数 / D-ARITH
Headline (one sentence): 在全部短时间解的张成上仍可保留显式比例的秩。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): U 为整数坐标绝对值<A₀ 的 (TF0) 解的复张成，rank K|U×U 满足 (CR7)。n≥2,L≥n²,M=4L, ln A₀≥ln(3d)+(M−1)ln(2Z) 时至少 d(1−4/n−16N/n)。
Hypotheses / conditions (verbatim): n 个互异正数 z_i，整数 L≥2n，d=n(L+1)，D=2L−1，A、R 是 (CR1) 的有理式矩阵，任意 λ_ij∈ℂ，K 的第 (i,u),(j,v) 项为 R_iu,jv+λ_ij A_iu,jv。z_i 是 P690 的正整数，Z=max z_i，M≥2L，B 为 N 行折叠矩阵，A₀≥2 整数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P690、P705。
Proof location (section numbers of this report): CAUCHY_RANK.md §3 (CR7)
Most fragile step: 最大同像类是仿射空间内的点集，双侧投影各扣一次余维。
Numerical checks done (what, code location, result): code/cauchy_pair.py，42 组秩常数，14 个小表实测可分离。
What this does NOT show: 有理解清分母未控制大小，未使用 targets。
Inputs still missing for the target: 消对数矩阵的小高度解。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查仅凭秩可否足够。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-707
Lane / sub-task / target: A / 双线性读数 / D-ARITH
Headline (one sentence): 任意非零线性组合都接近满秩也不能保证小系数消元。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): R、C_j 条目≤n^{3k}，每个非平凡组合秩≥n−k，但任何整矩阵若与全部 C_j 逐项内积为零而与 R 非零，则最大条目≥n^{2k²−1}。
Hypotheses / conditions (verbatim): n>k≥3，D_j=diag(i^j)_{i=1}^n，B=n^{2k}，R=D₀，C_j=B D_{j+1}−D_j (0≤j<k)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 初等整除。
Proof location (section numbers of this report): CAUCHY_RANK.md §4
Most fragile step: R 正定，反例只涉及一般整数矩阵。
Numerical checks done (what, code location, result): code/cauchy_pair.py，15 组逐坐标检查。
What this does NOT show: 没有给 (CR1) 的障碍，更未反证 T。
Inputs still missing for the target: 真正折叠矩阵的额外性质。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 考虑沿次数递推比较图像格。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-708
Lane / sub-task / target: A / 位移与折叠 / D-ARITH
Headline (one sentence): 局部算子低位移秩给全部 Smith 因子逐层整除。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): v_p(b_j)≥e_p⌊j/(r_p f_p)⌋，∑_{p|G,2r_p f_p≤k}e_p ln p/(r_p f_p)≤4(h+½ln k)/k。
Hypotheses / conditions (verbatim): X=diag(x_i) 为整数矩阵，Q 为 m×n 整矩阵，秩 k>0，最大绝对条目 exp(h)。G=∏p^{e_p}，每 p 有 f_p 个或更少的模 p^{e_p} 的不同频率和 S_p∈M_n(ℤ_p)，每 x_i I−S_p 行列式为单位，rank(XQ−QS_p)≤r_p，r_p≥1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 初等矩阵消元。
Proof location (section numbers of this report): DISPLACEMENT.md §1
Most fragile step: 每 p 选择的算子可以不同，取子式时保留完整的展开。
Numerical checks done (what, code location, result): code/displacement.py，148 张表、138 次正下界、59 次逐层取等。
What this does NOT show: 不提供低位移秩表。
Inputs still missing for the target: 低高度高秩构造。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 代入共同阶因子。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-709
Lane / sub-task / target: A / 位移与折叠 / D-ARITH
Headline (one sentence): 一张表可支付整个对数倍增区间的阶倒数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): ∑e_p/d_p≤4r(h+½ln k)/(q k ln D)，混合阶按较大素幂分两表，满足 §2 的幂节省则总和有显式界。
Hypotheses / conditions (verbatim): X=diag(x_i) 为整数矩阵，Q 为 m×n 整矩阵，秩 k>0，最大绝对条目 exp(h)。G=∏p^{e_p}，每 p 有 f_p 个或更少的模 p^{e_p} 的不同频率和 S_p∈M_n(ℤ_p)，每 x_i I−S_p 行列式为单位，rank(XQ−QS_p)≤r_p，r_p≥1。 惰性 p>5，d_p=[ord_p 9,ord_p 25]∈[D,D²]，D>1，p^{e_p}|(9^{d_p}−1,25^{d_p}−1)，x_i=9^{qu_i}25^{qv_i}，幂对非负，q|d_p，r_p≤r，k≥2rD²/q。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P708。
Proof location (section numbers of this report): DISPLACEMENT.md §2
Most fragile step: 同一表同时覆盖准确阶不同的素数。
Numerical checks done (what, code location, result): code/displacement.py，七组备选 p,q 对符合整除条件者查 fibrekit 阶，112 次 (DS2)。
What this does NOT show: 一般 H_p≤d_p，尚不能替换其倒数。
Inputs still missing for the target: 对数段上的小高矩阵和 pair 权。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 核对双侧 Cauchy 代价。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-710
Lane / sub-task / target: A / 位移与折叠 / D-ARITH
Headline (one sentence): 频谱分离的整数矩阵必须付出秩比乘间隔的对数高度。
Claim type: PROVED
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): 实情形 h+½ln(mn)≥½(k/r−1)ln B，l 进情形 h+½ln k≥½(k/r−1)b ln l。
Hypotheses / conditions (verbatim): X 为整数对角阵，Q 为秩 k 的 m×n 整矩阵，最大绝对值 exp(h)，rank(XQ−QS)≤r。实情形 |x_i|≥BA，‖S‖≤A，A>0，B>1；或 l 进 S 可逆、l^{-a-b}X、l^a S^{-1} 均整，a∈ℤ，b 正整数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P708 的子式论证和奇异分解。
Proof location (section numbers of this report): DISPLACEMENT.md §3
Most fragile step: l 进展开只要求和矩阵整。
Numerical checks done (what, code location, result): code/displacement.py，74 次高度、24 次奇异值、316 次分离子块。
What this does NOT show: 不能排除同尺度双侧算子。
Inputs still missing for the target: 局部秩能否递归分摊。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 使用 Cauchy 位移的有理子空间。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-711
Lane / sub-task / target: A / 位移与折叠 / D-ARITH
Headline (one sentence): 形式双侧位移强迫超线性次数。
Claim type: PROVED
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): H≥b^{3/2}/2048。
Hypotheses / conditions (verbatim): x_i、y_j 为系数 1 的二元 Laurent 单项式，Q 的元素为总次数≤H 的二元有理系数多项式。在函数域上 Q 秩 k，((x_i+y_j)Q_ij) 秩≤r，b=⌊k/(2r)⌋≥1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 初等扭点计数和整除。
Proof location (section numbers of this report): DISPLACEMENT.md §4
Most fragile step: 每条曲线只剥自己的因子，所有参数选准确奇阶。
Numerical checks done (what, code location, result): code/displacement.py，18 个上限检验两项初等计数。
What this does NOT show: 次数不下界特殊值的高度。
Inputs still missing for the target: 低高数值特化。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 改为逐素数选取局部格。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-712
Lane / sub-task / target: A / 数值位移 / D-ARITH
Headline (one sentence): 上方主元可同时消去且逆阵保留严格间隔。
Claim type: PROVED
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): 按 §3 消元，W⁻¹ 非零项对应 v_ℓ(y_j)−v_ℓ(x_i)≥w。主元总数 m≤tr+2A*/(wt)。
Hypotheses / conditions (verbatim): 正整数 q，非负整数幂对互异，x_i=9^{q u_i}25^{q v_i}，y_j 为非零有理数且 x_i≠y_j。Q 是非零整矩阵，k=rank Q，r=rank(XQ−QY)，X=diag(x_i)，Y=diag(y_j)，h=ln max|Q_ij|，H=h+½ln k。 ℓ∈{3,5}，s,t 为正整数，w=2qs。方阵族满足 (BR3)–(BR4)，按 §2 留同一个模 3 类，按行列标签排序，A*=kH/ln ℓ。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 幂差、初等整环消元和互补子式。
Proof location (section numbers of this report): BOX_RANK.md §3
Most fragile step: 逆阵的标签顺序和两个子式乘积的公共分母。
Numerical checks done (what, code location, result): code/box_rank.py，41 个主元阵，22 个多主元，123 个幂位移检验。
What this does NOT show: 未约束任意右乘算子。
Inputs still missing for the target: 保留第二轴所需的行列。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 考察 Schur 补全部对角子式。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-713
Lane / sub-task / target: A / 数值位移 / D-ARITH
Headline (one sentence): Schur 补的对角部分保留可计量的秩。
Claim type: PROVED
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): 同标签方子阵保留 (BR3)–(BR4)，若父族 n 行、子族 d 行，n/3≤2tr+3d+4A*/(wt)。
Hypotheses / conditions (verbatim): 正整数 q，非负整数幂对互异，x_i=9^{q u_i}25^{q v_i}，y_j 为非零有理数且 x_i≠y_j。Q 是非零整矩阵，k=rank Q，r=rank(XQ−QY)，X=diag(x_i)，Y=diag(y_j)，h=ln max|Q_ij|，H=h+½ln k。 ℓ∈{3,5}，s,t 为正整数，w=2qs。方阵族满足 (BR3)–(BR4)，按 §2 留同一个模 3 类，按行列标签排序，A*=kH/ln ℓ。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P712。
Proof location (section numbers of this report): BOX_RANK.md §4
Most fragile step: 所有子式的权差来自同一行列乘数，非零排列项须另证。
Numerical checks done (what, code location, result): code/box_rank.py，2549 个子式，915 组参数，16 个揭示失效捷径的例子。
What this does NOT show: 只估同标签内秩，未估一般算子。
Inputs still missing for the target: 两轴后的局部格宽。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 合并两个素数的切分。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-714
Lane / sub-task / target: A / 数值位移 / D-ARITH
Headline (one sentence): 对角位移的数值高度下界达到最优指数。
Claim type: PROVED
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): k≤282r max(1,⌈(120H/q)^{1/3}⌉)²；反向有 r=1,k=R²,H≤8qR³ 的表，任意 R≥2。
Hypotheses / conditions (verbatim): 正整数 q，非负整数幂对互异，x_i=9^{q u_i}25^{q v_i}，y_j 为非零有理数且 x_i≠y_j。Q 是非零整矩阵，k=rank Q，r=rank(XQ−QY)，X=diag(x_i)，Y=diag(y_j)，h=ln max|Q_ij|，H=h+½ln k。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P712–713。
Proof location (section numbers of this report): BOX_RANK.md §§1、5
Most fragile step: 第二轴各阵共用一个分母，末端依赖行幂对互异。
Numerical checks done (what, code location, result): code/box_rank.py，36 张表、8 个最优指数例。
What this does NOT show: 不要求 y 同底数，但尚需 Y 对角。
Inputs still missing for the target: 非对角算子或不同整除。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查 (DS3) 的直接应用。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-715
Lane / sub-task / target: A / 数值位移 / D-ARITH
Headline (one sentence): 双侧对角表无法由 (DS3) 的高度上界支付对数区间。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): (DS3) 右端≥4√2 D^{3/4}/(960·282^{3/2} ln D)。
Hypotheses / conditions (verbatim): 正整数 q，非负整数幂对互异，x_i=9^{q u_i}25^{q v_i}，y_j 为非零有理数且 x_i≠y_j。Q 是非零整矩阵，k=rank Q，r=rank(XQ−QY)，X=diag(x_i)，Y=diag(y_j)，h=ln max|Q_ij|，H=h+½ln k。 D≥100，q≤√D，k/r≥2D²/q，P709 的局部条件用同一个 Y。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P709、P714。
Proof location (section numbers of this report): BOX_RANK.md §6
Most fragile step: 这是特定上界的下界。
Numerical checks done (what, code location, result): code/box_rank.py，36 张表、8 个高度例，D≥100 时秩比下限已大于 282。
What this does NOT show: 没有否定尾部质量的充分小性。
Inputs still missing for the target: 局部可变的右算子。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 以不变格作构造。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-716
Lane / sub-task / target: A / 局部位移 / D-ARITH
Headline (one sentence): 固定整数表的局部最小位移秩就是图的最大坏交维数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (LG1)，在 ℤ_p 上避开所有 x_i 约化特征值的 S 中，min rank(XQ−QS) 等于 A 的整图约化与垂直及 x_i 斜率各空间的最大交维数。
Hypotheses / conditions (verbatim): p 为素数，k×n 整矩阵 Q 满行秩，X=diag(x_i) 的 k 个整数均为 p 单位。B 为 Q 列的 ℤ_p 张成的基矩阵，A=B⁻¹XB。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 整环消元及有限空间计数。
Proof location (section numbers of this report): LOCAL_GRAPH.md §1
Most fragile step: 矩形表用转置图，补映射要严格少于 p 个坏斜率。
Numerical checks done (what, code location, result): code/local_graph.py，219 个图、16 个非整情形、43 组穷举。
What this does NOT show: 不直接产生高度小的 Q。
Inputs still missing for the target: 知道小高表在大阶分块上的图交。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 同时选择多个素数的算子。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-717
Lane / sub-task / target: A / 局部位移 / D-ARITH
Headline (one sentence): 在允许任意高度时可将所有局部算子合并为一个有理算子。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 每个指定处都有 (DS0) 的秩≤r 解当且仅当有一有理解同时在各指定处满足条件。
Hypotheses / conditions (verbatim): 固定满行秩整矩阵 Q 和整数对角 X，有限非空素数集，每处 x_i 均为单位，r 为统一秩上限。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 有理消元和 CRT。
Proof location (section numbers of this report): LOCAL_GRAPH.md §2
Most fragile step: 逼近的是秩分解两因子与自由行，不独立逼近算子条目。
Numerical checks done (what, code location, result): code/local_graph.py，30 次在 2、3、5 同时选取。
What this does NOT show: 共同算子无高度担保。
Inputs still missing for the target: 小高的 Q。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 定允许秩，反过来极小化整数表。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-718
Lane / sub-task / target: A / 局部位移 / D-ARITH
Headline (one sentence): 多处同时达到逐层均衡涂色的最低行列式。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 任意 I 行方子式被 ∏p^{E_p(I)} 整除，E_p 由 (LG2) 给。k 阶可逆整表 |det| 的最小值为 (LG3)。
Hypotheses / conditions (verbatim): 互异整数 x_i，有限非空素数集 𝒫，所有 x_i 在各处均为单位，逐 p 取正整数 r_p，要求 Q 满足 (DS0)。统一 r_p 时共同有理算子亦可。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P717，整环幂展开、差积、CRT。
Proof location (section numbers of this report): LOCAL_GRAPH.md §3
Most fragile step: 全部层上同一个颜色顺序可达均衡，各处顺序可不同。
Numerical checks done (what, code location, result): code/local_graph.py，3696 个非零子式、48 组穷举分色、18 组格交。
What this does NOT show: 极小值含真素数权，不能循环用作上界。
Inputs still missing for the target: 在不知素数上界时取得短基。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 试多阶高次插值恢复 Vandermonde 格。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-719
Lane / sub-task / target: A / 一处高精度 / D-ARITH
Headline (one sentence): 单个指定素数可以同时保留幂积的阶和精确重数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): λ∈{0,…,4} 可使 z=a b^λ 满足 (AS1)，幂表 V=(z^{ij}) 的 p₀ 进 Smith 赋值为 (AS2)，均≤(2L−1)e₀。
Hypotheses / conditions (verbatim): 𝒫 为有限非空惰性素数集，p>5，d_p=[ord_p 9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，D≥2 整数。e_p=v_p(gcd(9^{d_p}−1,25^{d_p}−1))，W=∑e_p ln p，正整数 q|d_p 对全体，a=9^q,b=25^q,f_p=d_p/q,N=⌈D/q⌉。整数 L≥4，p₀∈𝒫，p₀>2L，k=LN。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 二项展开、三角幂基。
Proof location (section numbers of this report): ANCHOR_SMITH.md §1
Most fragile step: 另需排除 λ 导致一阶抵消的一类。
Numerical checks done (what, code location, result): code/anchor_smith.py，87 组真实阶、47 张表，5 张达到最后允许层。
What this does NOT show: 不保证有低高度替代表。
Inputs still missing for the target: 允许的秩误差。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 放宽其他素数的条件。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-720
Lane / sub-task / target: A / 一处高精度 / D-ARITH
Headline (one sentence): 只在一个素数上认证大秩即可跨素数读出总质量。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (AS4)，L=4 且 M_p=1 时 W≤2(h+½ln k)，全 M_p=L 时 W≤16(h+½ln k)/(3L)。
Hypotheses / conditions (verbatim): 𝒫 为有限非空惰性素数集，p>5，d_p=[ord_p 9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，D≥2 整数。e_p=v_p(gcd(9^{d_p}−1,25^{d_p}−1))，W=∑e_p ln p，正整数 q|d_p 对全体，a=9^q,b=25^q,f_p=d_p/q,N=⌈D/q⌉。整数 L≥4，p₀∈𝒫，p₀>2L，k=LN。 0≤b*≤k/8 整数，Q 为 k 阶整矩阵，h 为最大绝对条目的对数，满足 (AS3)，ρ_{p₀,2Le₀}(Q−cV)≤b*，v_{p₀}(c)=0，V 如 P719。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P708、P719。
Proof location (section numbers of this report): ANCHOR_SMITH.md §2
Most fragile step: 先取一个全局非零子式，后选各处误差。
Numerical checks done (what, code location, result): code/anchor_smith.py，94 次误差、47 次删列取等、6200 组常数。
What this does NOT show: 仅给原生对数和。
Inputs still missing for the target: 矩阵存在性。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 将锚点的精度放到扭点多项式上。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-721
Lane / sub-task / target: A / 一处高精度 / D-ARITH
Headline (one sentence): 锚轨需八重插值，其余各轨只需函数值降秩。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): W≤2(H+qT ln25+½ln k)。
Hypotheses / conditions (verbatim): 𝒫 为有限非空惰性素数集，p>5，d_p=[ord_p 9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，D≥2 整数。e_p=v_p(gcd(9^{d_p}−1,25^{d_p}−1))，W=∑e_p ln p，正整数 q|d_p 对全体，a=9^q,b=25^q,f_p=d_p/q,N=⌈D/q⌉。整数 L≥4，p₀∈𝒫，p₀>2L，k=LN。 L=4，0≤b*≤k/8 整数。k 阶整多项式矩阵 F 元素总次≤T、一范数≤exp H。在每个 θ_p 处 rank F≤b*+f_p，在 θ_{p₀} 满足 (AS6)，包括 c、B、C 的条件。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P719、P720。
Proof location (section numbers of this report): ANCHOR_SMITH.md §3
Most fragile step: 复秩转到 ℤ_p 上用实际提升，非只用模子式。
Numerical checks done (what, code location, result): code/anchor_smith.py，1044 次 Teichmüller 展开，94 次秩误差。
What this does NOT show: 尚未构造达标的矩阵。
Inputs still missing for the target: 一处高精度下有真实系数控制的实现。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 尝试用公用矩阵多项式实现。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-722
Lane / sub-task / target: A / Cartier 传播 / D-ARITH
Headline (one sentence): 奇数逆幂的同轨真零直接给一条梯度约束。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (CT1) 全分支赋值和≤B_n(F)；P∈I 且 B_n(P)<W 时 P(A^{1/n})=0 并有 (CT3)。
Hypotheses / conditions (verbatim): 𝒫 为有限非空惰性素数集，p>5，d_p=[ord_p 9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，D≥2 整数。e_p=v_p(gcd(9^{d_p}−1,25^{d_p}−1))，W=∑e_p ln p，正整数 q|d_p 对全体，a=9^q,b=25^q,f_p=d_p/q,N=⌈D/q⌉。 A=(a,b)，θ_p 为 f_p 次根对在 p 处对 A 的提升，Θ 为共轭并集，I 为普通整数全表消失理想。n 奇正整数，(n,q)=1，各 p 有 (n,p f_p)=1。B_n(F)=n²ln‖F‖₁+nq ln25 deg F。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P98 §1.1 的代数部分，P721 的根提升。
Proof location (section numbers of this report): CARTIER.md §1
Most fragile step: 单位根逆幂的选定分支与有理共轭的全部根须区分。
Numerical checks done (what, code location, result): code/cartier_cover.py，88 个奇次范数检验。
What this does NOT show: 未越过直接强迫的层数。
Inputs still missing for the target: 传到更深层的控制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查 Cartier 投影。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-723
Lane / sub-task / target: A / Cartier 传播 / D-ARITH
Headline (one sentence): 双重消去非本支后可严格传递对数梯度。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): P∈I 时 Q=𝒞_t(JP)∈I，u≥2 时 D_i Q(θ^t)=t^{-3}J(θ)D_i P(θ)。
Hypotheses / conditions (verbatim): 𝒫 为有限非空惰性素数集，p>5，d_p=[ord_p 9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，D≥2 整数。e_p=v_p(gcd(9^{d_p}−1,25^{d_p}−1))，W=∑e_p ln p，正整数 q|d_p 对全体，a=9^q,b=25^q,f_p=d_p/q,N=⌈D/q⌉。 A=(a,b)，θ_p 为 f_p 次根对在 p 处对 A 的提升，Θ 为共轭并集，I 为普通整数全表消失理想。n 奇正整数，(n,q)=1，各 p 有 (n,p f_p)=1。B_n(F)=n²ln‖F‖₁+nq ln25 deg F。 n=rt，t>1。非零整式 J 在各 εθ (θ∈Θ, ε∈μ_t² 非平凡) 至少 u≥1 重。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P722 和有限字符和。
Proof location (section numbers of this report): CARTIER.md §2
Most fragile step: u=1 时有额外导数项。
Numerical checks done (what, code location, result): code/cartier_cover.py，81 个模素数梯度检验。
What this does NOT show: 不保证 J 是单位。
Inputs still missing for the target: 选择低价格 J。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 计全部共轭的代价。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-724
Lane / sub-task / target: A / Cartier 传播 / D-ARITH
Headline (one sentence): 完整分支投影若按次数及一范数分别定价则不能扩大直接范围。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): 若 J 在一个本支的扭点上为模 p 单位，则 B_n(J)≥u(t²−1)W。若 (CT7) 右侧<W，必有 B_n(P)<W。
Hypotheses / conditions (verbatim): 𝒫 为有限非空惰性素数集，p>5，d_p=[ord_p 9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，D≥2 整数。e_p=v_p(gcd(9^{d_p}−1,25^{d_p}−1))，W=∑e_p ln p，正整数 q|d_p 对全体，a=9^q,b=25^q,f_p=d_p/q,N=⌈D/q⌉。 A=(a,b)，θ_p 为 f_p 次根对在 p 处对 A 的提升，Θ 为共轭并集，I 为普通整数全表消失理想。n 奇正整数，(n,q)=1，各 p 有 (n,p f_p)=1。B_n(F)=n²ln‖F‖₁+nq ln25 deg F。 n=rt，t>1。非零整式 J 在各 εθ (θ∈Θ, ε∈μ_t² 非平凡) 至少 u≥1 重。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P722–723。
Proof location (section numbers of this report): CARTIER.md §3
Most fragile step: 一处单位保证同一个非零整数范数。
Numerical checks done (what, code location, result): code/cartier_cover.py，88 个范数和 108 个边界例。
What this does NOT show: 未排除支撑限制与投影消项。
Inputs still missing for the target: 低余类支撑。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 计算部分余类代价。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-725
Lane / sub-task / target: A / Cartier 传播 / D-ARITH
Headline (one sentence): 部分余类投影的代价由小 Fourier 表的最大零数控制。
Claim type: PROVED
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): (CT10)，r²h+rqT ln25≥u τ(S)W/t²−r²ln(s!)−2rq ln25；若沿原始方向有 l 项等差列，则 τ≥t(l−1)。
Hypotheses / conditions (verbatim): 𝒫 为有限非空惰性素数集，p>5，d_p=[ord_p 9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，D≥2 整数。e_p=v_p(gcd(9^{d_p}−1,25^{d_p}−1))，W=∑e_p ln p，正整数 q|d_p 对全体，a=9^q,b=25^q,f_p=d_p/q,N=⌈D/q⌉。 A=(a,b)，θ_p 为 f_p 次根对在 p 处对 A 的提升，Θ 为共轭并集，I 为普通整数全表消失理想。n 奇正整数，(n,q)=1，各 p 有 (n,p f_p)=1。B_n(F)=n²ln‖F‖₁+nq ln25 deg F。 n=rt，t>1，余类 S 非空，s=|S|，J_α∈ℤ[X,Y] 一范数≤exp h、次数≤T。在所有 θ∈Θ 满足 (CT9)，u≥1，J_β(A^{1/r})≠0。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P722，有界子式和字符正交。
Proof location (section numbers of this report): CARTIER.md §4
Most fragile step: 若核向量支撑上有一项真值为零，用该项与 β 的匹配直接取范数。
Numerical checks done (what, code location, result): code/cartier_cover.py，168 组线性字符，84 个长列，44 个二余类示例。
What this does NOT show: s=2 时还有余量。
Inputs still missing for the target: 稀疏余类的比值兼容。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 试共同最低阶和切口拼接。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-726
Lane / sub-task / target: A / 幂次截断 / D-ARITH
Headline (one sentence): 单位幂进位矩阵的核仅含首两列。
Claim type: PROVED
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): 若所有单位 w 有 ∑_{i=0}^T([wi]_d−wi)c_i=0，则 c_i=0 对 i≥2。
Hypotheses / conditions (verbatim): 奇数 d>1，整数 T≥1，2T<d/rad(d)，c_i∈ℂ。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): §1.1 自证所需字符和非零。
Proof location (section numbers of this report): CARRY_UNITS.md §1
Most fragile step: 不同导子必须分别投影，奇部支撑与对称像不相交。
Numerical checks done (what, code location, result): code/carry_units.py，38 个阶的后 563 列。
What this does NOT show: 未处理选择随单位变化的式子。
Inputs still missing for the target: 较少共同传播条件。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 放回完整斜率。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-727
Lane / sub-task / target: A / 幂次截断 / D-ARITH
Headline (one sentence): 允许只在一轴消进位时，同一多项式仍只留下一个短斜率。
Claim type: PROVED
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): (CU3) 和消失等价于 (CU4)，真实匹配组满足 ∑e_p ln p≤ln9+T ln25。
Hypotheses / conditions (verbatim): P 为非零有理系数二元式，分轴次数≤T，η 准确奇阶 d>1，ξ=η^s，2T<d/rad(d)，T≥1。(CU5) 要求 p>5，d_p=ord_p 25，ord_p 9|d_p，同一 P 逐处满足上述条件。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P726、SHIFT_SPACE.md §2.1。
Proof location (section numbers of this report): CARRY_UNITS.md §2
Most fragile step: 按 d/rad(d) 分组后每组最多两项。
Numerical checks done (what, code location, result): code/carry_units.py，16758 个斜率。
What this does NOT show: 不声称所有真实斜率有这种见证。
Inputs still missing for the target: 改变短式的有效代价。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 采用多项式矩阵并核联合变化。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-728
Lane / sub-task / target: A / 末层模型 / D-ARITH
Headline (one sentence): 仅用一层余数乘法存在临界进位模型。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): c=ln B，sc≤ln G≤(s+1)c，每个余数由系数在 [0,B) 的至多 s 次多项式表示，所有代表的循环矩阵交换。
Hypotheses / conditions (verbatim): B≥2 偶整数，s≥1，G=B^{s+1}−1，λ_p=B mod p^e。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 普通进位。
Proof location (section numbers of this report): CARRY_UNITS.md §3
Most fragile step: 乘法只在余数层，不是矩阵的精确乘法。
Numerical checks done (what, code location, result): code/carry_units.py，1680 组。
What this does NOT show: 不表示真实 λ_p。
Inputs still missing for the target: 真位移的约束。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 跨多个 s 核兼容性。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-729
Lane / sub-task / target: A / 末层模型 / D-ARITH
Headline (one sentence): 抽象斜率同时在多层具有临界量级的覆盖半径。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): 同一组 λ_p 对 1≤s≤S 的系数核最短非零长度≥b_s，每个余数可用至多 (s+1)T_s/2 高度的代表，参数见 §4。
Hypotheses / conditions (verbatim): G>1 平方自由，S 正整数，各 λ_p 允许在 𝔽_p 中任取。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 并合界及欧氏球体积比较。
Proof location (section numbers of this report): CARRY_UNITS.md §4
Most fragile step: 带公因子的多项式按全体公因子计，覆盖用独立同类差。
Numerical checks done (what, code location, result): code/carry_units.py，117 次根数，15 次小模数覆盖。
What this does NOT show: 不能用来替代真实素数上的 λ_p。
Inputs still missing for the target: 几何位移跨点的信息。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 回到同一真实扭点的不同投影。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-730
Lane / sub-task / target: A / phase extraction / D-ARITH
Headline (one sentence): 沿固定相位用多组径向点可以分出最高层，系数对数高度可放宽到 d²/(r+1) 的小常数倍。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): F≠0，原点重数 T 满足 T ln2≤h+ℓ+ln2+dm ln(1+4δ)，T≤6dmδ。
Hypotheses / conditions (verbatim): d,m 为正整数，r 为非负整数，F=∑ c_ij(X)(1−X)^{di}(1+X)^{dj}，整多项式 c_ij 次数≤r，i,j≥0，非零表的最高 i+j 为 m，h=ln∑‖c_ij‖₁。实数 0<δ≤1/4，1≤b≤m 整数，ℓ=r ln(2d/r)（r=0 取 0）。300 b(r+1)≤dδ²，h+ℓ+ln4≤bdδ²/4。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足
Proof location (section numbers of this report): PHASE_LAYERS.md §1
Most fragile step: 同组 Vandermonde 逆的外推损失与相邻组比的乘积必须可求和。
Numerical checks done (what, code location, result): code/phase_layers.py 检查 4160 个交叉项界及 259 个高阶实例。
What this does NOT show: 不排除 X=4 是根。
Inputs still missing for the target: 控制特殊真值。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查实际加权范数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-731
Lane / sub-task / target: A / 4-adic extraction / D-ARITH
Headline (one sentence): 多层的高度尺度存在恒等式，短表中仅用 4^T 和逐项大小也无法得到次线性预算。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): m≥⌈8d/(r+1)⌉ 时可在 h≤50d²/(r+1) 得 F≡0 的非零表。另在 P730 下，(ln∑|c_ij(4)|3^{di}5^{dj}−T ln4)/u≥d/2。
Hypotheses / conditions (verbatim): d,m 为正整数，r 为非负整数，F=∑ c_ij(X)(1−X)^{di}(1+X)^{dj}，整多项式 c_ij 次数≤r，i,j≥0，非零表的最高 i+j 为 m，h=ln∑‖c_ij‖₁。第一句 0≤r<d。第二句取 P730 全部条件及 δ≤1/16，F(4)≠0，最高层有 c_ij(4)≠0，∑ c_ij(4)U^i V^j∈(U−1,V−1)^u，u≥1 整数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-730
Proof location (section numbers of this report): PHASE_LAYERS.md §2
Most fragile step: 必须保留最高层实值和非零实际读数。
Numerical checks done (what, code location, result): code/phase_layers.py 检查 210 组箱计数、36 个零式、248 次真实整除。
What this does NOT show: 不是 gcd 下界，未排除三角界以外的节省。
Inputs still missing for the target: 须有额外消去或不同系数范围。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 查全表消失与特化消失差异。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-732
Lane / sub-task / target: A / saturation and norms / D-ARITH
Headline (one sentence): 不限制次数和系数高，若在整数环中先保留联合消失，以半径 4 的圆上范数控制单点就有线性代价。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): M(c,r)=max_{|X−c|=r}|F(X)|，ln M(0,4)−T ln4≥u(d ln2−50−ln d)，ln M(1,3)−T ln4≥u(d ln2−50−ln d)−T(ln(4/3)+4/d)。
Hypotheses / conditions (verbatim): d=2^ε3^a5^b≥30，ε∈{0,1}、a,b≥0 整数，I=((1−X)^d−1,(1+X)^d−1)⊂ℤ[X]，整数 u≥1、T≥0，非零 F∈I^u 且 X^T 整除 F。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): SHIFT_SPACE.md §2.1 的分圆次数，余自足
Proof location (section numbers of this report): PHASE_NORM.md §1
Most fragile step: 只在最小重数的原生轨道取范数，素幂阶需完整扣去 x^T 的素因子。
Numerical checks done (what, code location, result): code/phase_norm.py 19 张表、53 条轨道、31 个准确范数含 11 个素幂阶、198 个重数样本。
What this does NOT show: 未限制只在 X=4 消失的方法，亦未限制直接估实际值。
Inputs still missing for the target: 避开全圆的价格。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 求逐项真值范数下的最优界。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-733
Lane / sub-task / target: A / exact saturation / D-ARITH
Headline (one sentence): 剥去原点重数后，在 4 的全部整数读数正好是 gcd 奇部相应幂的倍数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): I=(A^d−1,B^d−1)⊂ℤ[X]，{R(4):R∈ℤ[X],∃T≥0使 X^T R∈I^u}=G^uℤ，见 (PM2) 有效代表。
Hypotheses / conditions (verbatim): 正整数 d,u；A=1−X,B=1+X，a=(−3)^d,b=5^d，g=gcd(a−1,b−1)，G=g 的奇部。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足
Proof location (section numbers of this report): PHASE_MIN.md §1
Most fragile step: d 偶时仅除 4 尚有多余 2 部，必须把 f0 的幂完整提出。
Numerical checks done (what, code location, result): code/phase_min.py 16 个整数证书全过，8 个 d 需去其余 2 部。
What this does NOT show: 未给 G 新上界。
Inputs still missing for the target: 须控制读数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 使用不同余数约束。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-734
Lane / sub-task / target: A / exact pointwise cost / D-ARITH
Headline (one sentence): 逐项代入 4 的预算在系数次数 d−1 已能逼近算术下界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): m_{T,r}≥G^u，固定 d,u 有 lim_{T→∞} m_{T,d−1}=G^u，(PM5) 给每个 T≥tu 的有效上界。
Hypotheses / conditions (verbatim): 正整数 d,u；A=1−X,B=1+X，a=(−3)^d,b=5^d，g=gcd(a−1,b−1)，G=g 的奇部。 J=(U−1,V−1)，C=∑c_ij(X)U^iV^j∈J^u 为整多项式，deg c_ij≤r，T≥0 整数，F(X)=C(X;A^d,B^d)，X^T|F 且 F(4)≠0。m_{T,r} 为此类 S(C)/4^T 的下确界，S=∑|c_ij(4)|3^{di}5^{dj}。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-733
Proof location (section numbers of this report): PHASE_MIN.md §2
Most fragile step: 截断的是核关系的乘子而不是核关系本身，化简后仍需在 J^u 内。
Numerical checks done (what, code location, result): code/phase_min.py 72 张表有 63 张需非零修正，45 张 u≥2，15 张在 1% 内。
What this does NOT show: 不能靠用到 G 的构造去估真实 G。
Inputs still missing for the target: 小高度时能否显式构造合格的表。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 查一次式能否达到相同的极限。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-735
Lane / sub-task / target: A / normalization / D-ARITH
Headline (one sentence): 一条整迹把所有单变量系数送进两幂生成的子环。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): D_d(A)=∏_{ζ,ξ∈μ_d∖{1}}(ξ(2−A)−(2−ζA))，D_d f=P(A^d,(2−A)^d)，整系数，deg_U P≤L/d+d，deg_V P≤d−1。
Hypotheses / conditions (verbatim): 正奇数 d，f∈ℤ[A] 次数≤L。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足
Proof location (section numbers of this report): PHASE_CONDUCTOR.md §1
Most fragile step: 迹的分母与指数最低端 1−d 必须同时消掉。
Numerical checks done (what, code location, result): code/phase_conductor.py 102 个迹式逐系数通过。
What this does NOT show: 不估实际算术高度。
Inputs still missing for the target: 分开导子的正赋值根。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按非可逆的底素数展开。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-736
Lane / sub-task / target: A / local conductor / D-ARITH
Headline (one sentence): 混合阶导子的正赋值根只来自本素数幂，截断 T 阶增加的两处模数乘积至多每阶乘 √3·5^(1/4) 的平均尺度。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): D_d(1−X)=p^{b_p}H_p Z_p，b_p=(p+1)(P−1)/(p−1)−2α，Z_p(0) 单位。H_p 首一，v=1/φ(p^j) 的根计 p^{j−1}φ(p^j) 个，1≤j≤α。p^{b_p+(P−1)/(p−1)+⌊(T−1)/(p−1)⌋}ℤ_p[[X]]⊂ℤ_p[A^d,B^d]+(X^T)。
Hypotheses / conditions (verbatim): d=3^a5^b>1，a,b 为非负整数，p|d，α=v_p(d)，P=p^α，A=1−X，B=1+X。 T≥1 整数，代数闭包 v(p)=1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-735，PHASE_NORM.md §1.1
Proof location (section numbers of this report): PHASE_CONDUCTOR.md §2
Most fragile step: 须借 Frobenius 的逆元幂排除非平凡剩余根，所有原生 p^j 层的赋值不能混用。
Numerical checks done (what, code location, result): code/phase_conductor.py 11 个首一因子、1100 个逆系数、5 个导子精确分解。
What this does NOT show: 没有同时对高次数的全部系数付这笔费用。
Inputs still missing for the target: 低次统一调整模数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 组合本地消失和真正算术输入。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-737
Lane / sub-task / target: A / local high order / D-ARITH
Headline (one sentence): 固定精度下可以把模 X^T 的高次要求压到单项式权 exp(5T/4+常数)。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): s=d/P，R=64Ps²，有 Q_p(1,1)=0、Q_p((−3)^d,5^d) 为 p 单位，度数≤(65s,s−1)，其在 A^d,B^d 的 N=⌈T/R⌉+b_p−1 次幂落入 (p^{b_p},X^T)，d(65s ln3+s ln5)N≤5T/4+b_p d(65s ln3+s ln5)。
Hypotheses / conditions (verbatim): d=3^a5^b>1，a,b 为非负整数，p|d，α=v_p(d)，P=p^α，A=1−X，B=1+X。 T≥1 整数，b_p=(p+1)(P−1)/(p−1)−2α。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-735–736
Proof location (section numbers of this report): PHASE_CONDUCTOR.md §3
Most fragile step: 在 X=4 的模 p 真值必须为单位。
Numerical checks done (what, code location, result): code/phase_conductor.py 10 个高阶式的单位与恒等式检查。
What this does NOT show: 未控制高次式的系数。
Inputs still missing for the target: 保值取整的固定精度条件。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把精度增长集中到低次。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-738
Lane / sub-task / target: A / degree-one pointwise cost / D-ARITH
Headline (one sentence): 混合阶在系数次数为一时即可达到 gcd 奇部幂的极限预算。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): lim_{T→∞}m_{T,1}=G^u，每个 T≥u 有 C=C₀(U,V)+(X−4)L(U,V) 合格且 C₀(a,b)=4^TG^u，预算上界 (PLN6)。
Hypotheses / conditions (verbatim): 正整数 d,u；A=1−X,B=1+X，a=(−3)^d,b=5^d，g=gcd(a−1,b−1)，G=g 的奇部。 J=(U−1,V−1)，C=∑c_ij(X)U^iV^j∈J^u 为整多项式，deg c_ij≤r，T≥0 整数，F(X)=C(X;A^d,B^d)，X^T|F 且 F(4)≠0。m_{T,r} 为此类 S(C)/4^T 的下确界，S=∑|c_ij(4)|3^{di}5^{dj}。 另 d=3^i5^j>1，i,j 非负整数，r=1，d 和 u 固定。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-733–737
Proof location (section numbers of this report): PHASE_LINEAR.md §§1–5
Most fragile step: 高次项只能付固定精度，校正各 J_ℓ 的乘子后才可除以 4−X。还须分 p=2。
Numerical checks done (what, code location, result): code/phase_linear.py 14 个完整整数格检验，6 个先失败后通过，4 个混合表，7 个 G>1。
What this does NOT show: 未限制 L 高度，未给 gcd 自身的任何新上界。
Inputs still missing for the target: 需独立于真 gcd 找到低代价证书。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 查多点共同命中和扭点梯度扩张。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-739
Lane / sub-task / target: A / triple rank / D-ARITH
Headline (one sentence): 三点的乘法表可在单个素数处认证特征零满秩。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 若 |Γ_R|>2L² 且所有本原 v、1≤l=‖v‖∞≤L 有 |χ_v(Γ_R)|>L/l，则 Γ_{2R} 上总次≤L 的幂矩阵满列秩。小盒单射带来 Rr²/8 放大，(TH2) 在 S² 上失败比例≤16dτ(f)r³/(f|S|)。
Hypotheses / conditions (verbatim): A=(9,25)，B,C 为代数环面点，Γ_R={A^i B^j C^k:0≤i,j,k<R}；R,L 正整数，放大时 1≤r≤R；(TH2) 中 S⊂ℤ/d 非空，f|d，r<f。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): TORSION_RANK.md §1.1
Proof location (section numbers of this report): TRIPLE_HITS.md §1
Most fragile step: 平移稳定群的阶控制及一维角色的独立检验。
Numerical checks done (what, code location, result): code/triple_hits.py 28 张满秩表、192 个放大样本、112 组计数和 9 个小概率例。
What this does NOT show: 不保证任意指定三点合格。
Inputs still missing for the target: 须在被匹配的点中取得合格对。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 给出密度门槛。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-740
Lane / sub-task / target: A / dense labels / D-ARITH
Headline (one sentence): 删去小阶短角色后，任意稠密标签集的半数有序对均能认证真秩。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 长度≤D^{3/20} 有本原角色模 p 阶<D^{2/5} 的素数总权≤216K²D^{17/20}。其余每个 p 任意 ≥D^{49/50} 个幂标签的至少半数有序对足以认证 (TH1)。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。 R=⌈1024D^{7/20}⌉，L=⌈2√D⌉，匹配按同一 p 进嵌入。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-739
Proof location (section numbers of this report): TRIPLE_HITS.md §2
Most fragile step: 字符上的小盒宽需按长度减半次幂，不能统一后付全部方向。
Numerical checks done (what, code location, result): code/triple_hits.py 382 组角色真整除及 (TH3) 检验。
What this does NOT show: 大起点未接有限证书。
Inputs still missing for the target: 给变化点的高度收费。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 以共同嵌入和积公式合并。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-741
Lane / sub-task / target: A / simultaneous powers / D-ARITH
Headline (one sentence): 每颗素数可用不同匹配点，在全部稠密幂次上仍有统一的幂次节省。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 非 P740 删项的 ∑ ln p ∫_0^{e_p} s_p(t)^2 1_{s_p(t)≥D^{49/50}} dt ≤2^{18}D^{17/20}(n²+nH)。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。 有限 Galois 稳定代数环面点集 𝒵 大小 n，H=∑h([Z₁:Z₂:1])，s_p(t) 是 θ_p 的所有 d_p 个幂中两轴均贴 𝒵 至赋值≥t 的标签数，v_p(p)=1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-739–740，ADELIC_PROFILE.md §1.1
Proof location (section numbers of this report): TRIPLE_HITS.md §3
Most fragile step: 每个有序点对须用固定真子式并平均所有嵌入，允许小数精度。
Numerical checks done (what, code location, result): code/triple_hits.py 68 个局部秩检查含提升表，12 个完整整数子式检验。
What this does NOT show: 没有从单幂匹配产生许多幂匹配。
Inputs still missing for the target: 需要短式的局部梯度缺秩与附加真点的定量联系。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 以局部交的差商消掉非匹配点。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-742
Lane / sub-task / target: A / local intersection / D-ARITH
Headline (one sentence): 模 p 的孤立交点可在二倍次数内分离全部其它特征零局部方案。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 存在整齐次式 H，次数≤2M−2，H(0,0,1) 是单位，在约化异于该点的每个两式共有局部方案上消失。
Hypotheses / conditions (verbatim): 𝒪 为有限非分歧 p 进扩张整数环，F,G 为 M≥1 次齐次三元式，模 p 在 [0:0:1] 处有孤立公共零。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足
Proof location (section numbers of this report): LOCAL_BEZOUT.md §1
Most fragile step: 局部差商行列式在商中非零且可取整线性读数，含特征 p 整除重数的情形。
Numerical checks done (what, code location, result): code/local_bezout.py 315 个单位与 3276 个 Hasse 消失检验，208 个非约化样本。
What this does NOT show: 若过点有公共曲线则需另查。
Inputs still missing for the target: 控制附加点表的局部公共因子。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对整个饱和格使用差商。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-743
Lane / sub-task / target: A / specialization / D-ARITH
Headline (one sentence): 饱和格逐处的分离代价最多是约化到该点的局部长度加权距离。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 模 p 公因子次数 b≤2r/(M+1)。在其外，次数≤2M+m_ψ 可达 v_pH(ψ)=∑_{Z→ψ}l_Z min_i v_p(Z_i−ψ_i)。
Hypotheses / conditions (verbatim): ℚ 定义有限射影点方案总长度 r<binom(M+2,2)，m_ψ=∑_{Z→ψ}l_Z，ψ 两坐标为当地单位且不是原方案点，允许有限扩张；模 p 公因子从全部消失整 M 次式取得。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-742
Proof location (section numbers of this report): LOCAL_BEZOUT.md §2
Most fragile step: 只在特征零饱和以后约化，用乘幂同时消去同点局部商。
Numerical checks done (what, code location, result): code/local_bezout.py 测 315 个同点簇、3252 位累积损失和换图后的无穷远情形。
What this does NOT show: 未得统一整小高分离式。
Inputs still missing for the target: 还需连接到低高度短式检测。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 合并稳定极小空间。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-744
Lane / sub-task / target: A / residual curve / D-ARITH
Headline (one sentence): 短角色均有大阶就能控制一条局部曲线在整个循环陪集上的交。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 命中数≤2b²+2b√d+bd/f。
Hypotheses / conditions (verbatim): 代数闭域中 d 阶环面循环群 Γ 的任意陪集，非零 b 次射影曲线，1≤‖v‖∞≤b 本原 v 都有 |χ_vΓ|≥f>0。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-739 的支撑差论证
Proof location (section numbers of this report): LOCAL_BEZOUT.md §3
Most fragile step: 重合平移与互素平移的计数分开，保留二项式分量。
Numerical checks done (what, code location, result): code/local_bezout.py 560 个非二项式与 385 组角色纤维。
What this does NOT show: 不保证给定的一个共轭不在曲线上。
Inputs still missing for the target: 取全部幂的平均。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 联立三点估计。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-745
Lane / sub-task / target: A / 附加方案 / D-ARITH
Headline (one sentence): 一个有界长度和高度的附加方案足以使消失条件推出所有当地整系数读数可由短式得到。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 存在有理射影零维方案 Z，长≤2D^1.001，加权绝对高度和≤DK^(1/3)。任意有限当地扩张上消去 Θ 与 Z 的 j 次齐次整式去齐次后在 S 的当地整张成内。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^60，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。𝒫 非空，Θ 是 θ_p 的完整共轭轨道并集，互异轨道数 R≤D/K。T=⌈D/K^(1/3)⌉，c=D^.999，i=128T，j=100T，S 为表上全消、总次≤i、ln‖·‖₁≤c+10K 的所有整式（含零）。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P631、P635、P645、P648
Proof location (section numbers of this report): GRADIENT_AVERAGE.md §1
Most fragile step: 取表内多重处的整个局部商，且把有理短基补为饱和整生成系。
Numerical checks done (what, code location, result): code/gradient_average.py，8 个实际小素数，356 个一阶和 3676 个零阶当地探针、32 个 Taylor 方向、5366 个重复位置及数值起点通过。极小子模及投影另见 P645、P648。
What this does NOT show: 不保证 S 每件都消去 Z。
Inputs still missing for the target: 表外的额外近点。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用局部差商把消表问题变成距离。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-746
Lane / sub-task / target: A / 当地读数 / D-ARITH
Headline (one sentence): 除低次曲线和长度密集处外，最坏方向的梯度损失由近点的总距离与整数插值指数控制。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 给定 p 和 P745 的 Z，存在次数≤D^.002 的公共曲线 C（可为空），对素于 p 阶的扭点 ψ，若约化避开 C 且同处长度≤D^.018，则 (GA4) 成立，μ_p 之和按 ln p 加权≤D^.99999。表内取最坏单位方向，表外取函数值。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^60，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。𝒫 非空，Θ 是 θ_p 的完整共轭轨道并集，互异轨道数 R≤D/K。T=⌈D/K^(1/3)⌉，c=D^.999，i=128T，j=100T，S 为表上全消、总次≤i、ln‖·‖₁≤c+10K 的所有整式（含零）。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P525、P632、P743、P745
Proof location (section numbers of this report): GRADIENT_AVERAGE.md §2
Most fragile step: 表外差为单位的轴随表点选，乘探针时仍需完整消去 Z。
Numerical checks done (what, code location, result): code/gradient_average.py，8 个实际小素数，356 个一阶和 3676 个零阶当地探针、32 个 Taylor 方向、5366 个重复位置及数值起点通过。
What this does NOT show: 未保证在每一点都是单位。
Inputs still missing for the target: 按同一 θ_p 的幂平均。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 允许任意小阶扭转再作合并。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-747
Lane / sub-task / target: A / 幂上梯度均值 / D-ARITH
Headline (one sentence): 同一素数上任意小阶扭转的最坏梯度或零阶读数的幂平均有显式幂次节省。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): τ_{p,n} 为 t≤D^.003 的任意 μ_t² 扭转的 θ_p^n 上最坏 ι_p，表内取全部单位方向的最坏最小对数导数赋值，表外取最小函数赋值，都按 e_p 截断。Σ ln(p)/d_p Σ_{n mod d_p}τ_{p,n}≤2D^.99999。若 W≥D/K^(1/20)，所有 1≤n≤K^(1/5)、(n,15)=1 均有 τ=e_p。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^60，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。𝒫 非空，Θ 是 θ_p 的完整共轭轨道并集，互异轨道数 R≤D/K。T=⌈D/K^(1/3)⌉，c=D^.999，i=128T，j=100T，S 为表上全消、总次≤i、ln‖·‖₁≤c+10K 的所有整式（含零）。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P722、P740–741、P744–746
Proof location (section numbers of this report): GRADIENT_AVERAGE.md 开头、§§3–4
Most fragile step: 取最大扭转时先排掉并集例外，再把变化的近点全部放进同一 Galois 稳定表。
Numerical checks done (what, code location, result): code/gradient_average.py，8 个实际小素数，356 个一阶和 3676 个零阶当地探针、32 个 Taylor 方向、5366 个重复位置及数值起点通过。
What this does NOT show: 没有给足够多的下界标签，也没有得到 W 节省或 T。
Inputs still missing for the target: 把已知真匹配传播给远处幂。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 考察不限元数的张量式消表后能否传播。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-748
Lane / sub-task / target: A / 格的张量积 / D-ARITH
Headline (one sentence): 极小空间给出的附加投影格在任意张量积下有无损的最短长度下界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 任意 B⊂K 子格有 vol B≥exp(c rank B)。任意非零 Euclidean 格 U 有 λ₁(K⊗U)≥e^c λ₁(U)。
Hypotheses / conditions (verbatim): 有限维实标准坐标，有理子空间 E，c>0，G 在含 E 的有理空间中使饱和格对数体积加 c 倍额外维数极小，K=proj_G(ℤ^M)∩E^⊥。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P512、P645，本文直接证明
Proof location (section numbers of this report): TENSOR_FILTER.md §1
Most fragile step: 把两套张量因子都取为格内独立向量，然后仅对一侧付 √r，抵消迹界。
Numerical checks done (what, code location, result): code/tensor_filter.py，359 个 Gram 检验，42 个 Fibonacci 等号例，210 处真点整除与 1080 个相位均过。
What this does NOT show: 不是说任意张量积的所有子格体积都满足相同的乘法命题。
Inputs still missing for the target: 消表输入。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在相同张量积中包含系数环。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-749
Lane / sub-task / target: A / 任意多扭点 / D-ARITH
Headline (one sentence): 逐组扩大到投影空间时，首次出现非零所需的对数高度至少是各次替换参数之和。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 多线性式 F 消去各行表直积，最小非零替换集 J 将其中各表换到 G_a。则固定其它行后各共轭系数二范数的对数平均至少 Σ_{a∈J}c_a。特别整个式子的最大共轭 ln 一范数<min c_a 时能对任意组数同时替换。
Hypotheses / conditions (verbatim): 有限维实标准坐标，有理子空间 E，c>0，G 在含 E 的有理空间中使饱和格对数体积加 c 倍额外维数极小，K=proj_G(ℤ^M)∩E^⊥。每组各有一套。给定有限共轭稳定代数整数行，其共轭模≤1，张成各 E 的复化。F 系数为代数整数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P748
Proof location (section numbers of this report): TENSOR_FILTER.md §2
Most fragile step: 每一处都在投影格的饱和子格内；全部嵌入用乘积为 1 的权重。
Numerical checks done (what, code location, result): code/tensor_filter.py，359 个 Gram 检验，42 个 Fibonacci 等号例，210 处真点整除与 1080 个相位均过。
What this does NOT show: 普通有理系数不自动适用。
Inputs still missing for the target: 实际 F 的构造。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 优先研究固定其它行后提前相消的矩阵。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-750
Lane / sub-task / target: A / 张量的真匹配 / D-ARITH
Headline (one sentence): 最少替换若干处才非零时，每一处都可提出整个匹配积。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 整数多项式 F 在 Θ^b 全消，第 a 组总次≤i_a。替换为 A^{n_a} 时使某个取值 z 非零的按包含极小的组集 J 满足 z 被 (∏p^{e_p})^{|J|} 在代数整数中整除且 ln‖F‖₁≥Σ_{a∈J}(W−i_a n_a ln25)。
Hypotheses / conditions (verbatim): 有限非空惰性素数集 p>5，A=(9,25)，d_p=[ord_p9,ord_p25]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，W=Σe_p ln p，Θ 为所有匹配扭点 θ_p 的共轭轨道并集。n_a 正且与每个 d_p 互素。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P722 的局部根约定，独立差分证明
Proof location (section numbers of this report): TENSOR_FILTER.md §3
Most fragile step: 在每个嵌入里用同一素数不同幂的扭点作差，所有真子集项先消。
Numerical checks done (what, code location, result): code/tensor_filter.py，359 个 Gram 检验，42 个 Fibonacci 等号例，210 处真点整除与 1080 个相位均过。
What this does NOT show: 不能把替换数无条件换成组数。
Inputs still missing for the target: 高阶整除兼有真值非零。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 试独立代表行列式和共享变量的区别。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-751
Lane / sub-task / target: A / 二项式乘积 / D-ARITH
Headline (one sentence): 低次数的跨组二项式即使有任意多组也不能覆盖真实扭点直积。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): 各行至少一个 v_{ja}≠0，若每组 a 有 12Σ_j‖v_{ja}‖∞<W，则 ∏_j(∏_a X_a^{v_{ja}}−ξ_j) 在 Θ^b 不恒零，ξ_j 任意复数。
Hypotheses / conditions (verbatim): 有限非空惰性素数集 p>5，A=(9,25)，d_p=[ord_p9,ord_p25]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，W=Σe_p ln p，Θ 为所有匹配扭点 θ_p 的共轭轨道并集。d_p 只含 3、5，允许负指数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P740 的逐角色分子整除，逐组证明
Proof location (section numbers of this report): TENSOR_FILTER.md §4
Most fragile step: 只在二项式最后一个非零位置检查，先前各相位确定。
Numerical checks done (what, code location, result): code/tensor_filter.py，359 个 Gram 检验，42 个 Fibonacci 等号例，210 处真点整除与 1080 个相位均过。
What this does NOT show: 不排除行列式求和、非二项式或高宽度。
Inputs still missing for the target: 含真实底数的相消。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 研究非分离的张量。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-752
Lane / sub-task / target: A / 有理幂分量 / D-ARITH
Headline (one sentence): 有理幂乘单位根的整个共轭轨道可以一个短方向同时支付所有命中。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 对有命中的轨道 O，f₀ 为 Z^b A^{-a} 的阶的 3、5 部分。有 |O|≥b² f₀/32，h(Z)≥|a| ln25/b，s_{p,O}≤f₀，Σ e_p ln p s_{p,O}≤6KD√f₀。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。𝒵 为有理共轭稳定的有限环面点集，均有 Z=A^{a/b}ε，ε 任意扭点，(a,b)=1、b≥1，取正实根。n=|𝒵|，H=∑ h(Z)，s_p 是有 Z 约化到 θ_p^j 的不同 j mod d_p 个数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P98、P525、P740，本文另证偶次 Kummer 损失
Proof location (section numbers of this report): RATIONAL_HITS.md §1
Most fragile step: 只由去 p 部的提升得到真方向，取同一短关系对所有命中 p 算 e_p。
Numerical checks done (what, code location, result): code/rational_hits.py 核 160 种分母，12 个小素数，65 组方向，9295 个同余和 60 组并集均过。
What this does NOT show: 不含没有任何扭转幂关系的一般点。
Inputs still missing for the target: 取并集时免去小参数重复。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按 (b+|a|)√f₀ 切割。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-753
Lane / sub-task / target: A / 有理幂标签并集 / D-ARITH
Headline (one sentence): 同一处的有理幂含扭转部分，在高度与点数之和不超过 D 时的加权幂平均至多常数乘 K³ D^(2/3)。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 每个 L≥1，Σ e_p ln p s_p ≤8K²L² W+192KD(n+H)/L。n+H≤D 时 Σ(e_p ln p/d_p)s_p≤(48K³+384K)D^(2/3)。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。𝒵 为有理共轭稳定的有限环面点集，均有 Z=A^{a/b}ε，ε 任意扭点，(a,b)=1、b≥1，取正实根。n=|𝒵|，H=∑ h(Z)，s_p 是有 Z 约化到 θ_p^j 的不同 j mod d_p 个数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P752
Proof location (section numbers of this report): RATIONAL_HITS.md §2
Most fragile step: 同余 bj=a mod d/f₀ 对所有轨道共同，gcd(b,d/f₀)=1。
Numerical checks done (what, code location, result): code/rational_hits.py 核 160 种分母，12 个小素数，65 组方向，9295 个同余和 60 组并集均过。
What this does NOT show: 不阻止极少数给定幂全部命中。
Inputs still missing for the target: 非有理幂点与传播。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对其余点构造 A^u Z^v 全部平移行。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-754
Lane / sub-task / target: A / 全表行列式 / D-ARITH
Headline (one sentence): 同一条不可约曲线可多次取满批，剩余行也能在统一次数内满秩。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 依次在 b 次不可约曲线上取 bM 个未用行，直到不能再取。所记的总次数 B≤N/M，每批和剩余批均在总次≤4M 的单项式上满行秩。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。另取 Galois 稳定的 N≥8D 个互异代数环面点，按 [Z₁:Z₂:1] 取绝对对数高度，各≤h，h≥1。Y≥1，M=⌈256NY/√D⌉，r_p(t) 为单位根子群 ⟨θ_p⟩ 在精度 t 上命中的不同真行数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P356 §2.1、P383
Proof location (section numbers of this report): CURVE_BATCHES.md §1
Most fragile step: 余批的最低次多项式须逐个不可约分量取补充式再合并。
Numerical checks done (what, code location, result): code/curve_batches.py 检验 238 个顶点子式，1008 组约化曲线，316 个重陪集，96 个整数子式，另核 4 个顶点损失例，均过。
What this does NOT show: 未在模 p 要求相同的满秩。
Inputs still missing for the target: 每批保留多少标签。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对约化分裂用 Newton 边。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-755
Lane / sub-task / target: A / 约化的新方向 / D-ARITH
Headline (one sentence): 超过顶点损失时，重陪集沿原多边形的边，所有处的顶点损失总权有界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): P754 每个标记 Q，在同一嵌入下 t>a_p(Q) 时实际不同命中标签数至多 (CB2)。Σ ln p avg a_p(Q)≤256 h b^(5/3)，b=deg Q，a_p 为顶点系数最大赋值减去全系数最小赋值。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。另取 Galois 稳定的 N≥8D 个互异代数环面点，按 [Z₁:Z₂:1] 取绝对对数高度，各≤h，h≥1。Y≥1，M=⌈256NY/√D⌉，r_p(t) 为单位根子群 ⟨θ_p⟩ 在精度 t 上命中的不同真行数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P383、P584 的积公式约定、P744、P754
Proof location (section numbers of this report): CURVE_BATCHES.md §2
Most fragile step: 约化新增的方向不能直接按原系数计算，重陪集用两次 Vandermonde，顶点用倍次乘法矩阵。
Numerical checks done (what, code location, result): code/curve_batches.py 检验 238 个顶点子式，1008 组约化曲线，316 个重陪集，96 个整数子式，另核 4 个顶点损失例，均过。
What this does NOT show: 没有控制每个素数的每个精度。
Inputs still missing for the target: 重方向全局费用。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 保留真值行数和模标签数之间的差。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-756
Lane / sub-task / target: A / 稠密真行命中 / D-ARITH
Headline (one sentence): 按曲线分批的行列式给任意多真行同处接近一个小循环群的总权界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): Σ ln p∫₀^{e_p} 1_{r_p(t)≥8D} dt ≤512 N²hY/D^{3/2}+hD^{5/6}/Y^{5/3}+K²√D/Y。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。另取 Galois 稳定的 N≥8D 个互异代数环面点，按 [Z₁:Z₂:1] 取绝对对数高度，各≤h，h≥1。Y≥1，M=⌈256NY/√D⌉，r_p(t) 为单位根子群 ⟨θ_p⟩ 在精度 t 上命中的不同真行数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P740、P754–755
Proof location (section numbers of this report): CURVE_BATCHES.md §§3–4
Most fragile step: 不同批各取代表，子式按同一嵌入合计，非命中行分母也付费。
Numerical checks done (what, code location, result): code/curve_batches.py 检验 238 个顶点子式，1008 组约化曲线，316 个重陪集，96 个整数子式，另核 4 个顶点损失例，均过。
What this does NOT show: 不能直接用于远少于 D 个真行。
Inputs still missing for the target: 确保指定子集经幂移位后有足够多不同真行。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在除去有理幂的群上以素数为方向压缩。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-757
Lane / sub-task / target: A / 逐列插值 / D-ARITH
Headline (one sentence): 全部单点的分离指数可在一个子式上一次相加。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): Σ m_θ≤2v_p(Δ)。
Hypotheses / conditions (verbatim): 有限非分歧 p 进扩张，N 个整点 Θ 约化两两互异，T≥1，N<binom(T+2,2)，总次 T 求值矩阵有非零 N 阶子式 Δ，s=3T−1，m_θ 为在 s 次整像取得 p^{m_θ}1_θ 的最小非负指数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P525、P621 的对偶与对角矩阵方法，直接证明
Proof location (section numbers of this report): LOCAL_LEVELS.md §1
Most fragile step: 通过非分歧扩域取一般行使所有坐标同时最坏。
Numerical checks done (what, code location, result): code/local_levels.py，12 表，216 处表内和 144 处表外有损失，28 层公因子和 540 个真实短角色验证通过。
What this does NOT show: 不能据此推出每个 m_θ 都小。
Inputs still missing for the target: 在指定的真实周期上收窄损失。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对每个精度生成一条曲线。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-758
Lane / sub-task / target: A / 同层曲线 / D-ARITH
Headline (one sentence): 表外的消表取值与表内的单点费用由同层同一条约化曲线控制。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): S_t={θ:m_θ≥t}。表外 m_ψ 是≤3T 次消表整式在 ψ 的最小赋值。每个整数 t>0 有度≤2|S_t|/(T+1) 的非零约化多项式，消去所有 m_ψ≥t 的位置。
Hypotheses / conditions (verbatim): 有限非分歧 p 进扩张，N 个整点 Θ 约化两两互异，T≥1，N<binom(T+2,2)，总次 T 求值矩阵有非零 N 阶子式 Δ，s=3T−1，m_θ 为在 s 次整像取得 p^{m_θ}1_θ 的最小非负指数。表外 ψ 的约化异于所有表点，可取任意有限非分歧扩张。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P742–743、P757
Proof location (section numbers of this report): LOCAL_LEVELS.md §2
Most fragile step: 表外整泛函延到全格后乘两个坐标差，分别约束旧表各点的系数。
Numerical checks done (what, code location, result): code/local_levels.py，12 表，216 处表内和 144 处表外有损失，28 层公因子和 540 个真实短角色验证通过。
What this does NOT show: 同层曲线可以出现额外方向。
Inputs still missing for the target: 按真实阶的角色计数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用短向量长乘准确阶选择例外。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-759
Lane / sub-task / target: A / 最坏扭转 / D-ARITH
Headline (one sentence): 不取整表最坏标量可对全部幂的单点插值费用给出 .759 次幂界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): Σ ln p/d_p Σ_n max_ε min(e_p,m_{εθ_p^n}) ≤216 K²D^.75+40 K^(1/3)D^.759，表内外均可在 (GA4) 使用该点的 m。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^60，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。𝒫 非空，Θ 是 θ_p 的完整共轭轨道并集，互异轨道数 R≤D/K。T=⌈D/K^(1/3)⌉，c=D^.999，i=128T，j=100T，S 为表上全消、总次≤i、ln‖·‖₁≤c+10K 的所有整式（含零）。费用及所有扭转 ε∈𝒰=⋃_{t≤D^.003}μ_t² 如 LOCAL_LEVELS §§1–3。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P631、P740、P744–747、P757–758
Proof location (section numbers of this report): LOCAL_LEVELS.md §§3–4
Most fragile step: 短角色取 l·ord≤D^.25，二项式每条按 l 付费。
Numerical checks done (what, code location, result): code/local_levels.py，12 表，216 处表内和 144 处表外有损失，28 层公因子和 540 个真实短角色验证通过。
What this does NOT show: 未处理额外近点及外推。
Inputs still missing for the target: 排除分量的新方向。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 从当前最坏的那一层取真实关系。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-760
Lane / sub-task / target: A / 插值全部精度 / D-ARITH
Headline (one sentence): 反复消去当前最负层可把不截断插值费用降到平方根乘扭转数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): Σ ln p/d_p Σ_n max_ε m_{εθ_p^n} ≤960 K^(1/3) D^.509。每处任意至多 J 个素于 p 阶的扭转则右侧可换 960 J K^(1/3)√D。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^60，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。𝒫 非空，Θ 是 θ_p 的完整共轭轨道并集，互异轨道数 R≤D/K。T=⌈D/K^(1/3)⌉，c=D^.999，i=128T，j=100T，S 为表上全消、总次≤i、ln‖·‖₁≤c+10K 的所有整式（含零）。费用及所有扭转 ε∈𝒰=⋃_{t≤D^.003}μ_t² 如 LOCAL_LEVELS §§1–3。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P620、P631、P744、P757、P758 §2.2
Proof location (section numbers of this report): LOCAL_LEVELS.md §5
Most fragile step: 累计乘式次数反馈，整提升在所有命中位置皆恰为一次，饱和格的公因子不能替代当前最大层。
Numerical checks done (what, code location, result): code/local_levels.py，12 表，216 处表内和 144 处表外有损失，28 层公因子和 540 个真实短角色验证通过。 code/local_layers.py 的 105 个提升、11199 个对偶整性及 1512 个外点通过。
What this does NOT show: 对 n=1 无单独保证。
Inputs still missing for the target: 附加方案损失。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 加入整表分批行列式再算梯度总额。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-761
Lane / sub-task / target: A / 曲线丢失的方向 / D-ARITH
Headline (one sentence): 按精度保留可见的系数后新增方向只支付被删去的原周长。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): P754 的 b 次标记 Q，用赋值<t 的指数凸包代替原凸包，(CB2) 对所有 t>0 生效。新边的 ℓ₁ 长度按每处 0<t≤e_p 积分、嵌入平均及 ln p 求和至多 128 h b²。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。另取 Galois 稳定的 N≥8D 个互异代数环面点，按 [Z₁:Z₂:1] 取绝对对数高度，各≤h，h≥1。Y≥1，M=⌈256NY/√D⌉，r_p(t) 为单位根子群 ⟨θ_p⟩ 在精度 t 上命中的不同真行数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P754–755
Proof location (section numbers of this report): MOVING_EDGES.md §1
Most fragile step: 凸包退化时线段要按两个方向计，原边的保留按端点判定。
Numerical checks done (what, code location, result): code/moving_edges.py 的 5802 个阈值和 702 组角色通过。
What this does NOT show: 不能一律忽略顶点损失。
Inputs still missing for the target: 新方向在 p 处可能很短。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用 l·ord 限制每个新方向的损失。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-762
Lane / sub-task / target: A / 稠密真行 / D-ARITH
Headline (one sentence): 对新边使用短角色条件，全表行列式误差可改成 (hD/Y²) 的 3/4 次幂。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): Σ ln p∫₀^{e_p}1_{r_p(t)≥8D}dt ≤512N²hY/D^{3/2}+512K²(hD/Y²)^{3/4}+K²√D/Y。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。另取 Galois 稳定的 N≥8D 个互异代数环面点，按 [Z₁:Z₂:1] 取绝对对数高度，各≤h，h≥1。Y≥1，M=⌈256NY/√D⌉，r_p(t) 为单位根子群 ⟨θ_p⟩ 在精度 t 上命中的不同真行数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P754–756、P759、P761
Proof location (section numbers of this report): MOVING_EDGES.md §2
Most fragile step: 额外允许 D 个标签，差分行从 5D 减到 4D，复核第一项常数。
Numerical checks done (what, code location, result): code/moving_edges.py 核 3861 次长出新边和 568 次退化，结合 P756 子式检验。
What this does NOT show: 尚不适用少数命中。
Inputs still missing for the target: 放大表的行数、行高。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按幂与平移放大。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-763
Lane / sub-task / target: A / 相异真行 / D-ARITH
Headline (one sentence): 按素数倍率的指数坐标压缩可在平移及幂后保留足够多非有理幂行。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 对 x≤s=|S|≤D，U=⌈K⁴√(D/x)⌉，Z∈S，0≤u<⌊U/20⌋，U/20<v≤U 素，A^uZ^v 至少有 sU²/(4000K²)≥8D 个不同值。
Hypotheses / conditions (verbatim): K=ln D≥10^8，1≤x≤D，S 为代数环面点集，不含 A^rε，A=(9,25)，r 有理，ε 扭点。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P659 的素数个数与条件 entropy 论证，其余直接证明
Proof location (section numbers of this report): SHIFTED_HITS.md §1
Most fragile step: 同素数用模 A^ℤ 的扭类熵，跨素数用无扭商上各有理比值的指数集压缩，需先加入零再去掉零平移。
Numerical checks done (what, code location, result): code/shifted_hits.py 核 585 步压缩、144 个有扭模型、2412 行残数及起点参数。
What this does NOT show: 未要求模 p 后的值仍相异。
Inputs still missing for the target: 按点高分组的代价。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用所有真行同时取子式。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-764
Lane / sub-task / target: A / 稀疏幂匹配 / D-ARITH
Headline (one sentence): 非有理幂行的稠密处权界达到 x 的负 5/2 次方主项。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 1≤x≤D，r_p(t) 是精度 t 匹配 ⟨θ_p⟩ 的真行数，Y(x)=Σ ln p∫₀^{e_p}1_{r_p(t)≥x} dt ≤ 2^26 K^20(D/x)^{5/2}N_*²/D^{3/2}+2^18 K^5(D/x)^{3/8}D^{3/4}+3K²√D。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。𝒵 是 Galois 稳定的有限环面点表，不含 A^rε（r 有理，ε 扭点）。N_* 是点数加射影对数高度和。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P762–763
Proof location (section numbers of this report): SHIFTED_HITS.md §§2–3
Most fragile step: 可从很多重复标签中任选少量真行。高度按 dyadic 层权相加。
Numerical checks done (what, code location, result): code/shifted_hits.py 核 585 步压缩、144 个有扭模型、2412 行残数及起点参数。
What this does NOT show: 未控制少数特定标签。
Inputs still missing for the target: 接回局部最坏读数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按阈值与匹配深度双重积分。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-765
Lane / sub-task / target: A / 所有代数点 / D-ARITH
Headline (one sentence): 真实循环群全部幂同一张点表的平均接触有 4/5 次幂主项。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): Σ ln p/d_p Σ_{j,Z}λ_{p,j}(Z) ≤2^30 K^20 (X^{4/5}+D^{1/8} X^{5/8})。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。𝒵 为任意有理共轭稳定的有限环面点集，X=∑(1+h(Z))≤D^1.02（射影平面绝对对数高度），λ_{p,j}(Z) 是到 θ_p^j 的两轴赋值最小值截至 [0,e_p]。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P525、P752–753、P764
Proof location (section numbers of this report): MEAN_HITS.md §1
Most fragile step: 同一有理幂的共轭若在 p 处重合，必须另付 p 部分；超过 D 个命中行用 Y(D)。
Numerical checks done (what, code location, result): code/mean_hits.py 核 192 个 Gauss 范数、315 个真同余、9 个分歧比较、780 个长度分层与 18 个起点指数。见 P753、P764 的行数核查。
What this does NOT show: 没有强制达到任何给定深度。
Inputs still missing for the target: 端点整数与有重数的合计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用同一标签的全部共轭的 Gauss 范数读出正损失。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-766
Lane / sub-task / target: A / 命中及重数 / D-ARITH
Headline (one sentence): 表上同一个标签的接触和必为整数；重数先截后分层只损失到 5/6。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): Σ_Z λ_{p,j}(Z) 为非负整数。赋长 l_Z、相同共轭等长且 X=Σl_Z(1+h(Z))≤D^1.02 时，Σ ln p/d_p Σ_j min(e_p,Σ_Z l_Z λ_{p,j}(Z))≤2^34K^20(X^{5/6}+D^{1/8} X^{11/16})。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。𝒵 为任意有理共轭稳定的有限环面点集，X=∑(1+h(Z))≤D^1.02（射影平面绝对对数高度），λ_{p,j}(Z) 是到 θ_p^j 的两轴赋值最小值截至 [0,e_p]。长度均为正整数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P765
Proof location (section numbers of this report): MEAN_HITS.md §2
Most fragile step: θ_p∈ℚ_p²，代回的多项式用两个不同的 Gauss 范数，不能截断后直接交换积分。
Numerical checks done (what, code location, result): code/mean_hits.py 核 192 个 Gauss 范数、315 个真同余、9 个分歧比较、780 个长度分层与 18 个起点指数。
What this does NOT show: 单个点不一定有整数精度。
Inputs still missing for the target: 梯度的局部读数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 分开是否为正及达到的总精度。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-767
Lane / sub-task / target: A / 短式最坏方向 / D-ARITH
Headline (one sentence): 所有扭转与方向同时计算，正损失位置的加权均值≤D^.809，完整赋值均值≤D^.843。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 对 GA0 的 τ_{p,j} 有 Σ ln p/d_p Σ_j 1_{τ>0}≤D^.809，Σ ln p/d_p Σ_j τ≤D^.843。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^60，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。𝒫 非空，Θ 是 θ_p 的完整共轭轨道并集，互异轨道数 R≤D/K。T=⌈D/K^(1/3)⌉，c=D^.999，i=128T，j=100T，S 为表上全消、总次≤i、ln‖·‖₁≤c+10K 的所有整式（含零）。τ 按 GRADIENT_AVERAGE.md 开头，在所有 t≤D^.003 的 μ_t² 扭转取最大。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P745–747、P759–760、P765–766
Proof location (section numbers of this report): MEAN_HITS.md §§3–4
Most fragile step: 取并时重叠点长度相加，先剔除同处总长超过 T 的标签。正损失只计是否存在而不按局部长度支付。
Numerical checks done (what, code location, result): code/mean_hits.py 核 192 个 Gauss 范数、315 个真同余、9 个分歧比较、780 个长度分层与 18 个起点指数。局部 γ 的测试见 P747、P760。
What this does NOT show: 不能由一个已知匹配得到大量幂，也没有证明 W 节省或 T。
Inputs still missing for the target: D^.82 个正损失标签或直接算术突破。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 优先寻找大幂的移位低次式。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-768
Lane / sub-task / target: A / 统一方向 / D-ARITH
Headline (one sentence): 短整数矩阵在两个单位槽比值上的误差小于 10⁶K²2^ω(d)D^−.01。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): Σ_{s∈U_d} |Pr(x,y∈U_d,y=sx)−φ(d)/d²|≤10⁶K²2^ω(d)D^−.01。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，D/2<d≤D，gcd(a,b,d)=1，模 d 关系格最短无穷范数≥D^.32，L=⌊D^.46⌋。M 四个元素独立均匀于 [0,L)∩ℤ，(x,y)^t=M(a,b)^t mod d。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足，参考 P587 的关系格。
Proof location (section numbers of this report): SMALL_MATRICES.md §1
Most fragile step: 非本原字符的单位指示及两轴都非单位时的加性和。
Numerical checks done (what, code location, result): code/small_matrices.py。140 个真实表，46 个人工表，874 个约数和，1655 个真实幂，696880 个方向，531441 的整窗频率。
What this does NOT show: 对一般 d 右边可能超过 1，也不要求矩阵行列式模 d 是单位。
Inputs still missing for the target: 将好形用在真实折叠。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 取一个所有保留阶通用的指数窗。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-769
Lane / sub-task / target: A / 混合阶的完整折叠 / D-ARITH
Headline (one sentence): 同一个变换和同一个方盒，可使一部分混合阶既有全频率又有中央单项频率。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 保留子集权≥10^−10(W−54D^.96)，有同一个元素在 [0,⌊D^.46⌋) 的非奇异整数矩阵，两底数按行变换后两轴阶都为 d_p，且满足 (SM3)–(SM4)。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。 W=Σ e_p ln p>54D^.96。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P768
Proof location (section numbers of this report): SMALL_MATRICES.md §§2–3
Most fragile step: 删短关系时需要按整数差和完整 p^e，斜率必须同时有足够覆盖半径和最短长。
Numerical checks done (what, code location, result): code/small_matrices.py。140 个真实表，46 个人工表，874 个约数和，1655 个真实幂，696880 个方向，531441 的整窗频率。
What this does NOT show: 没有压低 W，也不能保证留下的单位点能被小高度式看见。
Inputs still missing for the target: 混合阶上真实非零与高度。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在完整窗口上处理四变量的专门化与折叠。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-770
Lane / sub-task / target: A / 同余格留点 / D-ARITH
Headline (one sentence): 模消失格的小高度方程没有公曲线且在 3l 次起给一个固定有限商。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): Λ_l 中 ln‖P‖₁<t/2 的全部式子生成有限射影方案，d₀ 起生成元乘单项式张满向全商限制的核。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。 仅保留关系格最短无穷范数≥D^.32 的 p，G_p 是 θ_p 生成群中阶>D^.05 的所有点，Λ_i 是在每个 G_p 模 p^{e_p} 为零的 i 次齐次整式。t=D^.99，b=⌈100D^.68⌉，l=⌊D^.71⌋，d₀=3l，j=⌊D^.72⌋，L=⌊D^.88⌋，U=⌊D^.15⌋。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P117、P527、P634–635、P645、P769
Proof location (section numbers of this report): PUNCTURE.md §§1–2
Most fragile step: 除公因子会破坏模 p^e 条件，需在模 p 已消失的全部位置补回完整指数。
Numerical checks done (what, code location, result): code/puncture.py，209 张满秩表、347 个局部比较、4132 个真重合整除、615 个曲线计数、7 个留点例、36 个指数余量。有限方案及饱和格另见 P635、P527。
What this does NOT show: 不保证保留下来的式子在恒等元非零。
Inputs still missing for the target: 比较附加行成本。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 压缩非扭点总长与点高。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-771
Lane / sub-task / target: A / 同余格留点 / D-ARITH
Headline (one sentence): 在 𝓦 上极小化对偶格体积，非扭点的总长度和总高度都小于 D 的固定次幂。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 取 (PN5) 前的最大极小者 V(L)，(PN7) 成立，环面非扭部分长度≤D^.87，按长度计的点高和≤D^.985。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。 仅保留关系格最短无穷范数≥D^.32 的 p，G_p 是 θ_p 生成群中阶>D^.05 的所有点，Λ_i 是在每个 G_p 模 p^{e_p} 为零的 i 次齐次整式。t=D^.99，b=⌈100D^.68⌉，l=⌊D^.71⌋，d₀=3l，j=⌊D^.72⌋，L=⌊D^.88⌋，U=⌊D^.15⌋。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P770、P645–646、P648、P659、P763
Proof location (section numbers of this report): PUNCTURE.md §3
Most fragile step: 乘子和取幂都要真把 Λ 的条件送入相应次数。只能使用相异像。
Numerical checks done (what, code location, result): code/puncture.py，209 张满秩表、347 个局部比较、4132 个真重合整除、615 个曲线计数、7 个留点例、36 个指数余量。同素数与跨素数碰撞测试另见 P763。
What this does NOT show: 没有排掉所有扭点。
Inputs still missing for the target: 控制非重合产生的额外指数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在多个次数上重复同一损失。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-772
Lane / sub-task / target: A / 同余格留点 / D-ARITH
Headline (one sentence): 剪去非扭点的费用可直接按短乘法算，局部额外指数可按次数区间平摊。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): T 为 V(L) 的边界及扭点全部厚度，r=dim T>0 时，s=L−dim V₀ 有 h_s^*(T_s)≤−.9tr，且 h(T_s)−h_s^*(T_s)≤Σ r_p e_p ln p+3b(W+3LK)r/L，r_p 只计 G_p 中与 T 真重合的不同点。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。 仅保留关系格最短无穷范数≥D^.32 的 p，G_p 是 θ_p 生成群中阶>D^.05 的所有点，Λ_i 是在每个 G_p 模 p^{e_p} 为零的 i 次齐次整式。t=D^.99，b=⌈100D^.68⌉，l=⌊D^.71⌋，d₀=3l，j=⌊D^.72⌋，L=⌊D^.88⌋，U=⌊D^.15⌋。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P770–771、P648
Proof location (section numbers of this report): PUNCTURE.md §4
Most fragile step: (PN12) 需先去真重合，固定 s 次的分式行，对更低次数证明整性可逆。局部图与有理整线的行列式比较方向。
Numerical checks done (what, code location, result): code/puncture.py，209 张满秩表、347 个局部比较、4132 个真重合整除、615 个曲线计数、7 个留点例、36 个指数余量。直接扣款 169，额外损失 139。
What this does NOT show: 未直接排除真重合。
Inputs still missing for the target: 用真底数约束单个扭点的全部重合。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按准确阶聚合整数差。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-773
Lane / sub-task / target: A / 同余格留点 / D-ARITH
Headline (one sentence): 精确扭点重合按每点支付，排除极小者中的全部边界和扭部分。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (PN14) 成立，V(L) 只有环面非扭点，允许空。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。 仅保留关系格最短无穷范数≥D^.32 的 p，G_p 是 θ_p 生成群中阶>D^.05 的所有点，Λ_i 是在每个 G_p 模 p^{e_p} 为零的 i 次齐次整式。t=D^.99，b=⌈100D^.68⌉，l=⌊D^.71⌋，d₀=3l，j=⌊D^.72⌋，L=⌊D^.88⌋，U=⌊D^.15⌋。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P772
Proof location (section numbers of this report): PUNCTURE.md §5
Most fragile step: 关系必须乘 d/n，跨嵌入保留同一 v。
Numerical checks done (what, code location, result): code/puncture.py，209 张满秩表、347 个局部比较、4132 个真重合整除、615 个曲线计数、7 个留点例、36 个指数余量。
What this does NOT show: 未排除真点 A 本身。
Inputs still missing for the target: 从行极小者取真正的整数短式。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 补回短关系和小阶点。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-774
Lane / sub-task / target: A / 同余格留点 / D-ARITH
Headline (one sentence): 可用一件短整数式在每个混合阶真实循环群里同时留出恒等元。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 存在 F∈ℤ[X,Y]，总次≤2D^.88，ln‖F‖₁≤2D^.99，F(1,1)≠0，对全部 p 和 d_p∤n 的正整数 n 有 p^{e_p}|F(9^n,25^n)。W≥D/K^.05 时 1≤n≤D^.11 处皆为真零。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。 W=Σe_p ln p。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P769–773
Proof location (section numbers of this report): PUNCTURE.md §§1、6–7
Most fragile step: 通过 (PN7) 转入有限商，补回未保留 p 只须恒等元读数非零，可允许部分真整除。
Numerical checks done (what, code location, result): code/puncture.py，209 张满秩表、347 个局部比较、4132 个真重合整除、615 个曲线计数、7 个留点例、36 个指数余量。
What this does NOT show: 不是所有复轨道消失，有限段真零尚不迫恒零。未得 W 节省或 T。
Inputs still missing for the target: 跨阶利用恒等元处非零读数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 考察轴逆幂处的分母或用频率类再作一次折叠。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-775
Lane / sub-task / target: A / 平移 / D-ARITH
Headline (one sentence): 连续平移的有限并上高密度曲线次数受平移段长限制。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): T=⋃_{0≤u<H} A^u S，N=|T|，M≥4√N，b 次不可约曲线上的点数 m≥bM 时 Hm≤4N。
Hypotheses / conditions (verbatim): A=(9,25)，S 非空有限代数环面点集，H 为正整数，取代数闭域上的不可约性。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P383 §1.1。
Proof location (section numbers of this report): TRANSLATE_CURVES.md §1 (TC1)
Most fragile step: 移后的点集大小至多 2N，曲线须全异。
Numerical checks done (what, code location, result): code/translate_curves.py，140 组含 18 组高密度、195 对次相交。
What this does NOT show: 无模 p 曲线结论，不用固定或先前 targets、P-z0、P-proj。
Inputs still missing for the target: 如何控制约化后的新边。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 限制各批次数平方和。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-776
Lane / sub-task / target: A / 精度 / D-ARITH
Headline (one sentence): 对非有理幂部的命中上尾去掉第二项中的 (D/x)^(3/8)。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): Y(x)=Σln p∫₀^{e_p}1_{r_p(t)≥x}dt≤2^18 K^20 D n²h/x^(5/2)+256 K²(hD)^(3/4)，r_p(t) 数至少达到 t 的真点。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。有限代数环面点表 𝒵 含不同点且对有理共轭稳定，h(Z) 为射影高度，Γ_p=⟨θ_p⟩，λ_{p,j}(Z)=max(0,min(e_p,v_p(Z₁−θ_{p,1}^j),v_p(Z₂−θ_{p,2}^j)))。 n=|𝒵|≥1，h≥1 是各高度上界，无一点形如 A^rε（r 有理，ε 扭点），1≤x≤D。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P754–756,761–763,775。
Proof location (section numbers of this report): TRANSLATE_CURVES.md §2 (TC2)–(TC3)
Most fragile step: 每次分批都用原来的全表，额外次数界抵掉了新边处的平移高度。
Numerical checks done (what, code location, result): code/translate_curves.py，11846 次模平移、2000 组次数验证。
What this does NOT show: 无逐素数的真点禁制，固定及先前 targets 均不参与，未动 P-z0、P-proj。
Inputs still missing for the target: 对小表取无额外 D 幂的均值。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对高度和精度分层。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-777
Lane / sub-task / target: A / 真点总权 / D-ARITH
Headline (one sentence): 任意小表的总命中精度只需 X 的 4/5 次幂乘对数因子。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 无重数时 Σ(ln p/d_p)Σ_jΣ_Z λ_{p,j}(Z)≤2^28 K^20 X^(4/5)；带长度时内层和换为 min(e_p,Σ_Z l_Z λ_{p,j}(Z))，上界 2^31 K^20 X^(5/6)。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。有限代数环面点表 𝒵 含不同点且对有理共轭稳定，h(Z) 为射影高度，Γ_p=⟨θ_p⟩，λ_{p,j}(Z)=max(0,min(e_p,v_p(Z₁−θ_{p,1}^j),v_p(Z₂−θ_{p,2}^j)))。 X=Σl_Z(1+h(Z))≤D^1.02，l_Z 为随共轭不变的正整数，无重数取全 1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P765–766,776。
Proof location (section numbers of this report): TRANSLATE_CURVES.md §3 (TC4)–(TC5)
Most fragile step: n>D 时尾部仍须用 Y(D)，并按高度分组付费。
Numerical checks done (what, code location, result): code/translate_curves.py，8987 个高度幂次检查。
What this does NOT show: 不推出 W 小于 D/K^.05。所有 targets 及先前历史均不参与，未改 P-z0、P-proj。
Inputs still missing for the target: 还需将高压迫的有限方案控制到短表。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在全循环群对偶格上计真点的准确局部指数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-778
Lane / sub-task / target: A / 局部插值 / D-ARITH
Headline (one sentence): 有限方案余下的局部价格在长度次之后逐点稳定并准确相加。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): β_{p,η} 是 M_r 在 η 的最小赋值截到 e_p，满足 (FV2)。i≥r+b 时 M_i 的模值像是各 p^β 理想的积，h(V_i)−h_i^*(V_i)=Σβ ln p。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。 每个关系格最短无穷范数≥D^.32，Γ_p 为 θ_p 生成的完整群。 有限有理射影方案长度 r，M_i 是消掉全方案的 i 次齐次整式，V_i 是其有理正交补，b=⌈100D^.68⌉。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P770，P645 的有限商记号。
Proof location (section numbers of this report): FREE_VALUES.md §2 (FV4)
Most fragile step: 在一个处先选不经过所有约化的图，整代数像自由，不能只看不同几何点的数目。
Numerical checks done (what, code location, result): code/free_values.py，879 个价格，390 次联合指数与稳定性检验。
What this does NOT show: 无指定输入就不保证所有值可自由填，不涉及 targets、历史、P-z0、P-proj。
Inputs still missing for the target: 方案需足够小。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 先跨过价格公式的次数门槛。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-779
Lane / sub-task / target: A / 整系数表 / D-ARITH
Headline (one sentence): 完整混合阶循环群的极小子模总长度加总高度至多 R。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 按 P770 的 l 次短生成元定义 𝒲。对任意整数 L≤i≤2L，在 𝒲 行子模上 h_i^*+t dim 的最大极小者所给方案满足 X=Σℓ_Z(1+h(Z))≤R。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。 每个关系格最短无穷范数≥D^.32，Γ_p 为 θ_p 生成的完整群。 D^.99≤L,t≤D，L 整数，R=(2^33 K^20 D/min(L,t))^6。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P648,770–774,777–778。
Proof location (section numbers of this report): FREE_VALUES.md §3 (FV5)
Most fragile step: 大长度时先投影到约化相同的标签，并使用相邻次数的指数；只有 r+b≤i 后才用 P778。
Numerical checks done (what, code location, result): code/free_values.py，20 个参数余量，局部核 195 表。平移见 P775–777。
What this does NOT show: 并未限定方案全为真有理幂，无 targets 或历史假设，未放宽 P-z0、P-proj。
Inputs still missing for the target: 小子模与全空间极小者对齐。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用相邻次数的两个方向夹逼。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-780
Lane / sub-task / target: A / 整系数表 / D-ARITH
Headline (one sentence): 在全循环群上同时插值，每处只留至多 R 个有精度限制的点。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 存在 I∈[L,2L] 和 X≤R 的有理方案，使对 Γ_p 逐点任意给定的模 p^{e_p} 值，若各被对应 p^β 整除，则由消全方案、ln 一范数≤t+20K 的 I 次齐次整式同时实现。正 β 位置每处≤R；对数一范数<t 的模全零式全消此方案。也有预加 J 的版本。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。 每个关系格最短无穷范数≥D^.32，Γ_p 为 θ_p 生成的完整群。 D^.99≤L,t≤D，L 整数，R=(2^33 K^20 D/min(L,t))^6。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P645,770,778–779。
Proof location (section numbers of this report): FREE_VALUES.md §§1、4 (FV1)–(FV3)、(FV7)
Most fragile step: 在公共有限商中找跨 2d₀ 步的恒定子模，取中间次数；取整用实基，无须饱和基。
Numerical checks done (what, code location, result): code/free_values.py，1000 组递减序列、159 个真实周期位置、609 个零价格。
What this does NOT show: 大权时低幂可全是例外。固定或先前 targets 均未使用，无 P-z0 或 P-proj 简化。
Inputs still missing for the target: 须把模插值转为算术上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 利用例外位置的真实短乘法关系。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-781
Lane / sub-task / target: A / 离散对数 / D-ARITH
Headline (one sentence): 用有理共轭平均的 3 进赋值给所有小例外点及其厚度预先填数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): φ(Z) 为第一坐标 3 进赋值的共轭平均除 2。存在 C₀ 及整式 J₀ 满足 deg≤4R², ln(C₀+‖J₀‖₁)≤R⁸+2U² 且在每个例外点和 1 处 J₀−C₀φ 至少 r+1 重。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。 每个关系格最短无穷范数≥D^.32，Γ_p 为 θ_p 生成的完整群。 L=⌈D/K⌉，t=D/K，R=2^198 K^126，K=ln D。正整数 Q,H,U 满足 Q H² U⁶≤D/R^16，每个 q_p|d_p，q_p≤Q，m_p=d_p/q_p。 r 为 P780 的方案总长度，只取环面点并添恒等元。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P780，P584 的积公式。
Proof location (section numbers of this report): LOG_SEGMENTS.md §2 (LG4)–(LG5)
Most fragile step: 用同一个射影向量清系数分母，不能任意指定共轭间不同的有理值。
Numerical checks done (what, code location, result): code/log_segments.py，168 个 Hermite 精度。
What this does NOT show: 未在所有模点上满足要求，不受四 parity、先前历史影响，未改 P-z0、P-proj。
Inputs still missing for the target: 合并标签冲突。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按误合精度计费。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-782
Lane / sub-task / target: A / 离散对数 / D-ARITH
Headline (one sentence): 降周期后不同短分数段的误合按精度付费，不按 p 的全部重数付费。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 对 (LG6) 不成立的全部重合，取两点 λ 较小者的最大值 α_p，Σα_p ln p≤10^5 K² R^5 Q H² U⁶。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。 每个关系格最短无穷范数≥D^.32，Γ_p 为 θ_p 生成的完整群。 L=⌈D/K⌉，t=D/K，R=2^198 K^126，K=ln D。正整数 Q,H,U 满足 Q H² U⁶≤D/R^16，每个 q_p|d_p，q_p≤Q，m_p=d_p/q_p。 标签由 P780 环面支撑及恒等元给出，分数 0≤a<b≤U，(b,m_p)=1，段中心相差 k 模 m_p，|k|≤2H。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P778,780–781。
Proof location (section numbers of this report): LOG_SEGMENTS.md §3 (LG6)–(LG7)
Most fragile step: 先固定代数点和两个分数，模标签的选择数量没有乘入范数。
Numerical checks done (what, code location, result): code/log_segments.py，464 真关系和 16486 误合，其中 3408 处二阶误合。
What this does NOT show: 不保证没有坏素数。不取 targets 或先前历史，不改变 P-z0 或 P-proj。
Inputs still missing for the target: 给每个剩余类赋相容值。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 保留 α 以上全部价格。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-783
Lane / sub-task / target: A / 离散对数 / D-ARITH
Headline (one sentence): 一个整数多项式同时对所有实际循环群给出分段等差、且可降周期的标号。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 存在 C≥1, ln C≤D/R，P(1,1)=0，次数≤3D/K，对数一范数≤2D/K，P(A^n)≡C f_p(n mod m_p) mod p^e 对全部整数 n 成立，C f_p 为整数值。模 m_p 上 f_p(k+a/b)=k+a/b 对 |k|≤H、0≤a<b≤U、(b,m_p)=1；差分偏离 1 至多 (R+1)U² 处。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。 每个关系格最短无穷范数≥D^.32，Γ_p 为 θ_p 生成的完整群。 L=⌈D/K⌉，t=D/K，R=2^198 K^126，K=ln D。正整数 Q,H,U 满足 Q H² U⁶≤D/R^16，每个 q_p|d_p，q_p≤Q，m_p=d_p/q_p。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P780–782。
Proof location (section numbers of this report): LOG_SEGMENTS.md §§1、4 (LG1)–(LG3)
Most fragile step: 用两件乘坐标差的修补式才能无条件保住在 1 的真零，不能假定 1 出现在例外表。
Numerical checks done (what, code location, result): code/log_segments.py，80 个循环的 45584 个指定值及 592 个跳变。
What this does NOT show: 不能将长模段当真等式，未证明 T。所有固定 targets、此前历史均未使用，未改 P-z0、P-proj。
Inputs still missing for the target: 排除总权大时的分段读数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用各个移位的共同 Fourier 约束检查稀疏跳变。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-784
Lane / sub-task / target: A / 高接触 / D-ARITH
Headline (one sentence): 真点出现于插值例外方案有双向有效门槛。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): M(Z)>t+Ih(Z)+20K 蕴涵 Z 属 𝒱 支撑，后者蕴涵 M(Z)≥t+Ih(Z)−R_*³。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。 每个关系格最短无穷范数≥D^.32，Γ_p 为 θ_p 生成的完整群。 1≤E_p≤e_p 为指定整数精度，W=ΣE_p ln p，λ 按 P780 截至 E_p，M(Z)=Σln p·avg_σ max_j λ_{p,j}(σ Z)。D/K≤L,t≤D，L 为整数，R_*=2^198 K^126，I,𝒱 为 P780 证明所得，B(I)=V_I。特殊指 A^a 乘扭点，a 有理。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P648,770,778–780。
Proof location (section numbers of this report): HEAVY_POINTS.md §1 (HP1)
Most fragile step: 删除整轨须计价格差，不能把方案高度当作独立点高之和。
Numerical checks done (what, code location, result): code/heavy_points.py，480 个局部删除检验，体积依据 P648。
What this does NOT show: 未封闭门槛之间的窄区间，未限定 targets、先前历史或改动 P-z0、P-proj。
Inputs still missing for the target: 分类被迫出现的真点。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 查能否付第二层厚度。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-785
Lane / sub-task / target: A / 单点 / D-ARITH
Headline (one sentence): 特殊点只出现一重，精度全取 1 时例外方案每个点都只一重。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 任何全轨道只出现零或完整精度的点在 𝒱 中必为单点，所有特殊点满足此条件。E_p 全 1 时同样结论适用于所有点。这些点上短模消失式的一阶读数在特征零张满。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。 每个关系格最短无穷范数≥D^.32，Γ_p 为 θ_p 生成的完整群。 1≤E_p≤e_p 为指定整数精度，W=ΣE_p ln p，λ 按 P780 截至 E_p，M(Z)=Σln p·avg_σ max_j λ_{p,j}(σ Z)。D/K≤L,t≤D，L 为整数，R_*=2^198 K^126，I,𝒱 为 P780 证明所得，B(I)=V_I。特殊指 A^a 乘扭点，a 有理。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P752,770,778–780,784。
Proof location (section numbers of this report): HEAVY_POINTS.md §2
Most fragile step: 切割式无须模消失，必须确认切割前后整格相对价格完全相同。
Numerical checks done (what, code location, result): code/heavy_points.py，40 张精度 1 表同价，更深层有 24 个增费位置。
What this does NOT show: 不是在复扭点表全消的梯度，也不是模 p 一律独立。全部历史与 targets 无关，不改 P-z0、P-proj。
Inputs still missing for the target: 区分真正的第二个生成元。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 判断仅含 3、5 有理幂的点。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-786
Lane / sub-task / target: A / 标量秩 / D-ARITH
Headline (one sentence): 例外表中两个坐标都是 3、5 有理次幂积乘扭元时，必须是同一个 A 的幂乘扭点。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 对 Z∈supp 𝒱，若两坐标都存在正整数次幂属 ⟨3,5⟩ 则 Z 特殊。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。 每个关系格最短无穷范数≥D^.32，Γ_p 为 θ_p 生成的完整群。 1≤E_p≤e_p 为指定整数精度，W=ΣE_p ln p，λ 按 P780 截至 E_p，M(Z)=Σln p·avg_σ max_j λ_{p,j}(σ Z)。D/K≤L,t≤D，L 为整数，R_*=2^198 K^126，I,𝒱 为 P780 证明所得，B(I)=V_I。特殊指 A^a 乘扭点，a 有理。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P773,784。
Proof location (section numbers of this report): HEAVY_POINTS.md §3
Most fragile step: 判别式为零时不按本原根数付费，改限制字符阶。
Numerical checks done (what, code location, result): code/heavy_points.py，1344 个非零判别式、144 个零判别式同余。
What this does NOT show: 尚有涉及其它数的两轴。无固定或先前 targets 条件，未改 P-z0、P-proj。
Inputs still missing for the target: 同时命中时的秩。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 比较三点乘幂行列式。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-787
Lane / sub-task / target: A / 同处秩 / D-ARITH
Headline (one sentence): 除总精度权 D^.86 外，例外表同处命中点连同 A 的乘法秩至多二。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 存在 0≤α_p≤E_p, Σα_p ln p≤D^.86，使每个 p 任一共同嵌入下 λ_p>α_p 的点和 A 模扭的有理秩≤2。非特殊点按与 A 张成的有理平面分类，类数 s 满足 s(t−R_*³−D^.86)≤W。一个点在同类内模扭的共轭至多两个。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。 每个关系格最短无穷范数≥D^.32，Γ_p 为 θ_p 生成的完整群。 1≤E_p≤e_p 为指定整数精度，W=ΣE_p ln p，λ 按 P780 截至 E_p，M(Z)=Σln p·avg_σ max_j λ_{p,j}(σ Z)。D/K≤L,t≤D，L 为整数，R_*=2^198 K^126，I,𝒱 为 P780 证明所得，B(I)=V_I。特殊指 A^a 乘扭点，a 有理。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P739–741,784。
Proof location (section numbers of this report): HEAVY_POINTS.md §4 (HP3)–(HP4)
Most fragile step: 高接触先排短字符秩一退化；求最大深度必须用整张共轭稳定的点对表。
Numerical checks done (what, code location, result): code/heavy_points.py，538 组三点与 5778 次投影，独立组中 529 组有局部重复。
What this does NOT show: 未排除第二个方向，未主张各处都同一平面。未用 targets、历史或 P-z0、P-proj 的放宽。
Inputs still missing for the target: 低高平面内的小整数关系。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 压缩扭元商中的关系系数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-788
Lane / sub-task / target: A / 标号约束 / D-ARITH
Headline (one sentence): 同平面的标号间有显式小系数同余。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 同类非特殊点 Z,Z′ 满足 Z′^c=A^a Z^b，bc≠0 且系数模≤R_*^20，故正接触标号满足 c n′≡a+b n mod d_p。非零非扭代数数高度≥10^−8/次数³。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。 每个关系格最短无穷范数≥D^.32，Γ_p 为 θ_p 生成的完整群。 1≤E_p≤e_p 为指定整数精度，W=ΣE_p ln p，λ 按 P780 截至 E_p，M(Z)=Σln p·avg_σ max_j λ_{p,j}(σ Z)。D/K≤L,t≤D，L 为整数，R_*=2^198 K^126，I,𝒱 为 P780 证明所得，B(I)=V_I。特殊指 A^a 乘扭点，a 有理。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P659,787，分圆域次数见 P752。
Proof location (section numbers of this report): HEAVY_POINTS.md §5 (HP5)–(HP6)
Most fragile step: 取公共域的次数而非整个分裂域，最后须乘扭元的阶。
Numerical checks done (what, code location, result): code/heavy_points.py，11 个相关组同余、156 个判别式范数界。
What this does NOT show: 不能直接在模 d_p 除以 c。全部固定和先前 targets 无关，不改 P-z0、P-proj。
Inputs still missing for the target: 非特殊四标量的秩一锥。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在低阶商上查四变量多项式分离。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-789
Lane / sub-task / target: A / D-ARITH / 开根与筛除
Headline (one sentence): 坏素数乘积可控，故同一小素数足够各次开根。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 存在 ⌊K⌋/20<k≤⌊K⌋ 素数，k∤15T，对全部 u=3^i5^j 成立 (KF2)。
Hypotheses / conditions (verbatim): K≥10^8，R_*=2^198 K^126，数域 F 次数≤R_*，1≤r≤4 个独立标量 z_i∈F^× 各 h≤R_*，1≤T≤2R_*²。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P659 §1.1，P788 (HP6)。
Proof location (section numbers of this report): ROOT_FILTER.md §2。
Most fragile step: 取不同分母生成的全部短分数，其相应的根同在 F 内。
Numerical checks done (what, code location, result): code/root_filter.py 的 8 组区间及指数余量检验。
What this does NOT show: 没有假设低次多项式一定在真开根处非零。
Inputs still missing for the target: 实际同阶族和其它 top 的 (9) 仍缺显式总界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 反复降次。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-790
Lane / sub-task / target: A / D-ARITH / 开根与筛除
Headline (one sentence): 用共轭轨道范数支付降次后失去的逆幂标签。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): Σ ln p·avg_σ λ≤(1+⌊log_k L⌋)NH+k^r H+k^{r−1}LΣh(w_i)。
Hypotheses / conditions (verbatim): F 为数域，w∈(F^×)^r，素数 k 的全根群为 μ_k^r 如 (KF2)，(k,f)=1，Θ⊂μ_f^r 对有理共轭封闭，N=|Θ|。有限 p∤kf，每个 p 和 F 的当地嵌入 σ 有 λ≥0，正时 σw 逐轴至少以此深度接触同一表点。 非零整式 P 在 Θ 消失，次数≤L，L≥1，ln‖P‖₁≤H。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 乘积公式，Fourier 反演。
Proof location (section numbers of this report): ROOT_FILTER.md §3。
Most fragile step: 对每个 p 取各嵌入的最大值，付一份轨道范数，再在剩余整轨重选分支。
Numerical checks done (what, code location, result): code/root_filter.py 37 组降次中 26 组失去逆幂零，45 组深度测试。
What this does NOT show: 模 p 消失本身不允许反复取逆幂。
Inputs still missing for the target: 实际同阶族和其它 top 的 (9) 仍缺显式总界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 以秩一表降维。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-791
Lane / sub-task / target: A / D-ARITH / 开根与筛除
Headline (one sentence): 指数秩一表若带一条本原线性关系，三标量表长至多 (s+1)f²。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (KF5) 全表≤f³ 点，受限投影≤(s+1)f² 点。任意共轭稳定正长表有 (KF4) 的消失整式。
Hypotheses / conditions (verbatim): f=ℓ^s，ℓ=3 或 5。线性关系在四指标上本原，投影任取三坐标。一般插值部分只需 f≥1，1≤r≤4。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 迹配对，整数计数。
Proof location (section numbers of this report): ROOT_FILTER.md §4。
Most fragile step: 原始关系模 ℓ 每层只约束至多一个剩余 j 类。
Numerical checks done (what, code location, result): code/root_filter.py 560 次线性计数，21 次扭转稳定性，20774 个迹大小。
What this does NOT show: 未对 9、25 自身获得二标量表的稀疏性。
Inputs still missing for the target: 实际同阶族和其它 top 的 (9) 仍缺显式总界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 取 f 约 D^.3075。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-792
Lane / sub-task / target: A / D-ARITH / 开根与筛除
Headline (one sentence): 所有小次数低高度非特殊点的接触质量均≤D^.924。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): M(Z)≤D^.924。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。 取整数 1≤E_p≤e_p，M(Z) 为 ROOT_FILTER §1 对 Γ_p 的截断接触深度之共轭平均乘 ln p 后求和，R_*=2^198 K^126。 Z 为代数环面点，次数与射影高度均≤R_*，不等于 A 的有理次幂乘扭点。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P786，P789–791。
Proof location (section numbers of this report): ROOT_FILTER.md §§1、5。
Most fragile step: 三秩先乘掉扭元再投影，关系系数可任意大。
Numerical checks done (what, code location, result): code/root_filter.py 328 组真实模开根和秩一检验，8 组指数余量。
What this does NOT show: 特殊点 A 的质量可能是全重。
Inputs still missing for the target: 实际同阶族和其它 top 的 (9) 仍缺显式总界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用于方案支撑。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-793
Lane / sub-task / target: A / D-ARITH / 开根与筛除
Headline (one sentence): 例外方案只余约化特殊点。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): P780 证明给的 𝒱 全为单点且均特殊，β_{p,η} 只有 0 和 E_p。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。 每个关系格最短无穷范数≥D^.32，Γ_p 为 θ_p 生成的完整群。 1≤E_p≤e_p 为指定整数精度，W=ΣE_p ln p，λ 按 P780 截至 E_p，M(Z)=Σln p·avg_σ max_j λ_{p,j}(σ Z)。D/K≤L,t≤D，L 为整数，R_*=2^198 K^126，I,𝒱 为 P780 证明所得，B(I)=V_I。特殊指 A^a 乘扭点，a 有理。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P780、784、785、792。
Proof location (section numbers of this report): ROOT_FILTER.md §1。
Most fragile step: 须用极小者实例并保持精度截断。
Numerical checks done (what, code location, result): P785 的 480 组局部测试，P792 的开根和余量测试。
What this does NOT show: 一般代数扭点表的真消失式未必有该性质。
Inputs still missing for the target: 实际同阶族和其它 top 的 (9) 仍缺显式总界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 求出每条特殊轨道在模约束下的实价，尝试跨回真消失。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-794
Lane / sub-task / target: A / D-ARITH / 单位置与单跳
Headline (one sentence): 显式小点表覆盖所有例外且逐处约化互异。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (LA2) 和 (LA3)，𝒯 的不同点在每个所给素数上约化互异。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。 取整数 1≤E_p≤e_p，M(Z) 为 ROOT_FILTER §1 对 Γ_p 的截断接触深度之共轭平均乘 ln p 后求和，R_*=2^198 K^126。 每个关系格最短无穷范数≥D^.32，L=⌈D/K⌉，t=D/K，R=R_*。𝒯 为全部满足 Z^b=A^a ξ、(a,b)=1、|a|≤2R²、1≤b≤2R、ord ξ≤2R² 的环面点。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P793。
Proof location (section numbers of this report): LABEL_BASIS.md §1。
Most fragile step: 先把两个有理幂和扭因子的分母同时清除。
Numerical checks done (what, code location, result): code/label_basis.py 14081 个标签关系，含 12498 个非平凡扭转。
What this does NOT show: 表内还有大量点并非极小者所需。
Inputs still missing for the target: 从逐素数幂的短插值到原生总权的限制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 取多个低次数投影。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-795
Lane / sub-task / target: A / D-ARITH / 单位置与单跳
Headline (one sentence): 整轨道指示的公共倍数在面板每处均为单位。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 存在仅依赖 D 的 C≥1 及各轨道整式满足 (LA4)，C 的大于 2R³⁰ 的素因子联合阶≤32R⁷。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。 取整数 1≤E_p≤e_p，M(Z) 为 ROOT_FILTER §1 对 Γ_p 的截断接触深度之共轭平均乘 ln p 后求和，R_*=2^198 K^126。 每个关系格最短无穷范数≥D^.32，L=⌈D/K⌉，t=D/K，R=R_*。𝒯 为全部满足 Z^b=A^a ξ、(a,b)=1、|a|≤2R²、1≤b≤2R、ord ξ≤2R² 的环面点。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P794。
Proof location (section numbers of this report): LABEL_BASIS.md §2。
Most fragile step: 多个投影的全部分母取 gcd，单投影会失去一些素数。
Numerical checks done (what, code location, result): code/label_basis.py 63 个投影，122 颗素数全部通过，其中 100 颗有坏投影。
What this does NOT show: 不保证 C=1。
Inputs still missing for the target: 从逐素数幂的短插值到原生总权的限制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 清一个共同单位。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-796
Lane / sub-task / target: A / D-ARITH / 单位置与单跳
Headline (one sentence): 相容的模数据和真轨道整数按同一个可逆倍数升起，给出充要条件。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (LA5) 当且仅当存在 (LA6) 的 F。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。 取整数 1≤E_p≤e_p，M(Z) 为 ROOT_FILTER §1 对 Γ_p 的截断接触深度之共轭平均乘 ln p 后求和，R_*=2^198 K^126。 每个关系格最短无穷范数≥D^.32，L=⌈D/K⌉，t=D/K，R=R_*。𝒯 为全部满足 Z^b=A^a ξ、(a,b)=1、|a|≤2R²、1≤b≤2R、ord ξ≤2R² 的环面点。 每轨整数 |b_O|≤exp(D/(2K))，各 u_p(n) 任取模 p^{E_p} 剩余，n mod d_p，C 如 P795。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P780、784、794–795。
Proof location (section numbers of this report): LABEL_BASIS.md §3。
Most fragile step: 逐位置选单位乘子，分 N+1 列修补，再取真核的乘积。
Numerical checks done (what, code location, result): code/label_basis.py 的 366 个避点及 4 组指数界，P780 的整格检验。
What this does NOT show: 只约束轨道上的整数常值。
Inputs still missing for the target: 从逐素数幂的短插值到原生总权的限制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 实现单位置和任意周期函数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-797
Lane / sub-task / target: A / D-ARITH / 单位置与单跳
Headline (one sentence): 真实循环群上可同时截取单个短标签，并可在一个大公共商上给出全部指示和精确单跳。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): |j|≤D/R⁶ 的单位置满足 (LA6)。在 (LA7) 下有 (LA8)–(LA9)。按较大主部分成至多两组后各可用 m>√(D/2)/(20R²)，单 d 可用 m≥d/(100R⁴)。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^{a_p}5^{b_p}∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，θ_p 为匹配 A 的 d_p 次单位根对。 取整数 1≤E_p≤e_p，M(Z) 为 ROOT_FILTER §1 对 Γ_p 的截断接触深度之共轭平均乘 ln p 后求和，R_*=2^198 K^126。 每个关系格最短无穷范数≥D^.32，L=⌈D/K⌉，t=D/K，R=R_*。𝒯 为全部满足 Z^b=A^a ξ、(a,b)=1、|a|≤2R²、1≤b≤2R、ord ξ≤2R² 的环面点。 单跳时面板非空，m≥2，m|d_p 且每个 ℓ|m 满足 ℓ^{vℓ(d_p/m)}>2R²。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P794–796。
Proof location (section numbers of this report): LABEL_BASIS.md §4。
Most fragile step: 先消掉扭因子的 ℓ 部分，才能规定同轨的整数真值。
Numerical checks done (what, code location, result): code/label_basis.py 13997 个单位置条件、10578 个跳变及指数差分同余。
What this does NOT show: 没有给出复扭点上的相同指示。
Inputs still missing for the target: 从逐素数幂的短插值到原生总权的限制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 以这些单位插值分析真消失与模消失的差额。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-798
Lane / sub-task / target: A / D-ARITH / 惰性素数上的同向精度
Headline (one sentence): 每条有理幂曲线同时给出首齐次式的各阶横向费用。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (GC4) 的 h 阶各项赋值≥Σ(m−h)_+(e_p+v_p(L)+v_p(a))，不另减 n−h。
Hypotheses / conditions (verbatim): 有限惰性 p>5，A=(9,25)，d_p=[ord_p9,ord_p25]，e_p=min(v_p(9^{d_p}−1),v_p(25^{d_p}−1))，θ_p 为匹配 A 的 d_p 次单位根对。正整数 L、g，p∤g，各处每个 w=(r,s)≠0 给若干不同非零既约 a/b、p∤b 及正重数 m；B_w(X,Y)=(X^rY^(−s),X^sY^r)。非零整式 F 在 (GC1) 的各锚 ε∈μ_g² 的中心 ε B_w((A/θ_p)^L)^(a/b) 达到重数 m，在各锚至少 n 重。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P273–274 的一元主单位思路，本文重证所需各步。
Proof location (section numbers of this report): GAUSSIAN_CHORDS.md §§1、2。
Most fragile step: 先去锚点本身的零，再从常数项取全积。
Numerical checks done (what, code location, result): code/gaussian_chords.py 含 52 个有重数的系统，17 个第一轴更深的系统。
What this does NOT show: 不是普通复重数自动对每条方向相加。
Inputs still missing for the target: 一种在全部待控周期下具有足够小首项的整式构造。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 以互异角消去未知对数方向。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-799
Lane / sub-task / target: A / D-ARITH / 惰性素数上的同向精度
Headline (one sentence): 高斯整数旋转在每处同时分开多条切线，直接读出无未知方向的价格。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (GC5)，若 n 是所有锚点处最小重数则还有 (GC6)。
Hypotheses / conditions (verbatim): 有限惰性 p>5，A=(9,25)，d_p=[ord_p9,ord_p25]，e_p=min(v_p(9^{d_p}−1),v_p(25^{d_p}−1))，θ_p 为匹配 A 的 d_p 次单位根对。正整数 L、g，p∤g，各处每个 w=(r,s)≠0 给若干不同非零既约 a/b、p∤b 及正重数 m；B_w(X,Y)=(X^rY^(−s),X^sY^r)。非零整式 F 在 (GC1) 的各锚 ε∈μ_g² 的中心 ε B_w((A/θ_p)^L)^(a/b) 达到重数 m，在各锚至少 n 重。 各 p 选 w 在 P¹(F_p) 有定义且两两不同。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P798。
Proof location (section numbers of this report): GAUSSIAN_CHORDS.md §3。
Most fragile step: α²+β² 为单位确须用惰性；Hasse 插值不除阶乘。
Numerical checks done (what, code location, result): code/gaussian_chords.py 的 20688 个角、288 个 Hermite 阵、4 个分裂失败例，94 个局部系统的 88 个达到下界。
What this does NOT show: 增添方向时不能免去相应的线性约束。
Inputs still missing for the target: 一种在全部待控周期下具有足够小首项的整式构造。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在转角够少时计不同根的距离。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-800
Lane / sub-task / target: A / D-ARITH / 惰性素数上的同向精度
Headline (one sentence): 各阶 Gauss 读数的有序尾和直接由判别式及跨因子 resultant 支付。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (GC7) 及 §4.3 按任意正 m₀ 先删至多 ⌊n/(m₀+1)⌋ 个最贵方向再取 m₀ 的版本。
Hypotheses / conditions (verbatim): 有限惰性 p>5，A=(9,25)，d_p=[ord_p9,ord_p25]，e_p=min(v_p(9^{d_p}−1),v_p(25^{d_p}−1))，θ_p 为匹配 A 的 d_p 次单位根对。正整数 L、g，p∤g，各处每个 w=(r,s)≠0 给若干不同非零既约 a/b、p∤b 及正重数 m；B_w(X,Y)=(X^rY^(−s),X^sY^r)。非零整式 F 在 (GC1) 的各锚 ε∈μ_g² 的中心 ε B_w((A/θ_p)^L)^(a/b) 达到重数 m，在各锚至少 n 重。 n≥1，H 为非零整数 Fourier 分量，m 为最大几何根重数，c 为内容，h=ln‖H/c‖₁。每 p 选一组 w 射影互异。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P798–799、P48、P174 的判别式方法。
Proof location (section numbers of this report): GAUSSIAN_CHORDS.md §4。
Most fragile step: 相同真根不得作为不同根收费；各本原因子先合并再用其 Mahler 量非负。
Numerical checks done (what, code location, result): code/gaussian_chords.py 的 729 个根对系统、26244 个 Newton 截口、270 个分段值。
What this does NOT show: 未消除所有真重根的扣除。
Inputs still missing for the target: 一种在全部待控周期下具有足够小首项的整式构造。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 联合高阶矩。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-801
Lane / sub-task / target: A / D-ARITH / 惰性素数上的同向精度
Headline (one sentence): 同一组系数的每个更高 Euler 矩也服从剪短后的精度。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (GC10) 对所有 j≥n 及 0≤h≤j，按 j−max(n,h) 去掉最大项。
Hypotheses / conditions (verbatim): 有限惰性 p>5，A=(9,25)，d_p=[ord_p9,ord_p25]，e_p=min(v_p(9^{d_p}−1),v_p(25^{d_p}−1))，θ_p 为匹配 A 的 d_p 次单位根对。正整数 L、g，p∤g，各处每个 w=(r,s)≠0 给若干不同非零既约 a/b、p∤b 及正重数 m；B_w(X,Y)=(X^rY^(−s),X^sY^r)。非零整式 F 在 (GC1) 的各锚 ε∈μ_g² 的中心 ε B_w((A/θ_p)^L)^(a/b) 达到重数 m，在各锚至少 n 重。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P798–799。
Proof location (section numbers of this report): GAUSSIAN_CHORDS.md §§5–6。
Most fragile step: Euler 导数的代入要用 ((1+x)∂x)^k，不能直接把高阶当首阶。
Numerical checks done (what, code location, result): code/gaussian_chords.py 的 688 个 Euler 正费用读数，含 178 个高阶，另有 110 个尺寸界。
What this does NOT show: 未从各阶共用一列推出足够低的首阶。
Inputs still missing for the target: 一种在全部待控周期下具有足够小首项的整式构造。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把多角度相对位置和首阶门槛同时计入。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-802
Lane / sub-task / target: A / multiple contact / D-ARITH
Headline (one sentence): 对整数格上的一加两乘插值排除很短的有理碰撞后满行秩。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 在复射影点 [U:V] 满足 (GD1) 时，(GD2) 的 N×M² 阵秩为 N，满阶子式满足 (GD3)。
Hypotheses / conditions (verbatim): 正整数 L,A,T，x=9^L，y=25^L，N=AT²，M=⌈32√N⌉。不存在非零整数对 i,j 使 Ui+Vj=0 且 max(|i|,|j|)≤√A/T。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 无外部输入，§1.1 自证三元加权交数。
Proof location (section numbers of this report): GAUSSIAN_DET.md §1
Most fragile step: 排除孤立点及中间分量的平移稳定子。
Numerical checks done (what, code location, result): code/gaussian_det.py 117 满秩阵、48400 格尺寸、36 级数。
What this does NOT show: 未断言例外点一定降秩。
Inputs still missing for the target: 局部模幂秩。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在各方向沿格线截断二项展开。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-803
Lane / sub-task / target: A / multiple contact / D-ARITH
Headline (one sentence): 每条高斯方向都有逐层的行列式赋值下界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): Δ=v_p det(ξ,z_w)，ξ 规范化最大模为 1。任一 (GD2) 满阶子式的整组合 D 有 v_pD(ξ)≥E_w(Δ) 如 (GD5)，在 ‖w‖∞≤R、T≥8R 时 ≥(N/2)min(Δ,e′_p⌊AT/(8R)⌋)。
Hypotheses / conditions (verbatim): 正整数 L,A,T，x=9^L，y=25^L，N=AT²，M=⌈32√N⌉。有限个惰性 p>5，d_p=[ord_p9,ord_p25]|L，e′_p=min(v_p(x−1),v_p(y−1))，W=Σ e′_p ln p；c 为 x,y 中离 1 赋值较低者，x=c^α，y=c^β，z_w=(rα−sβ,sα+rβ)，w=(r,s) 本原。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P354、P802 阵定义。
Proof location (section numbers of this report): GAUSSIAN_DET.md §2
Most fragile step: 近似阵的低秩要在所有截口同时约束同一个完整阵的对角元。
Numerical checks done (what, code location, result): code/gaussian_det.py 72 组、576 层、519 个正下界。
What this does NOT show: 未给出方向同时命中的频率。
Inputs still missing for the target: 各根一起作高度上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 取同一个满阶子式组合。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-804
Lane / sub-task / target: A / multiple contact / D-ARITH
Headline (one sentence): 同时约束所有旋转方向时，切向式的高度仅需支付一次并另计内容。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): Σ_p ln p Σ_{w∈Ω_p} min(σe′_p,v_pH(z_w)) 满足 (GD8)。
Hypotheses / conditions (verbatim): 正整数 L,A,T，x=9^L，y=25^L，N=AT²，M=⌈32√N⌉。有限个惰性 p>5，d_p=[ord_p9,ord_p25]|L，e′_p=min(v_p(x−1),v_p(y−1))，W=Σ e′_p ln p；c 为 x,y 中离 1 赋值较低者，x=c^α，y=c^β，z_w=(rα−sβ,sα+rβ)，w=(r,s) 本原。A≥2，R≥1，T≥8R，σ=⌊AT/(8R)⌋，Ω 为 ‖w‖∞≤R 的 J 个本原向量，Ω_p⊂Ω 模 p 射影方向互异；H 非零二元齐次整式，次 ℓ≥1，对数一范数 h，内容 c_H。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P354、P800、P802–803。
Proof location (section numbers of this report): GAUSSIAN_DET.md §3
Most fragile step: (GD1) 的例外有理线性因子要按整除另付，每根在每个 p 至多收费一个方向。
Numerical checks done (what, code location, result): code/gaussian_det.py 18 组 (GD7)，方向分离另见 code/gaussian_chords.py。
What this does NOT show: 不适用于擅换每个 p 的 L。
Inputs still missing for the target: 低次数首项和低内容。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 优化插值参数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-805
Lane / sub-task / target: A / multiple contact / D-ARITH
Headline (one sentence): 若方向数与盒面积同阶，可同时排除许多高精度命中。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (GD9) 时 𝓑(H)<j₀σW，故各 p 不可能都至少 j₀ 条命中至 σe′_p。
Hypotheses / conditions (verbatim): 正整数 L,A,T，x=9^L，y=25^L，N=AT²，M=⌈32√N⌉。有限个惰性 p>5，d_p=[ord_p9,ord_p25]|L，e′_p=min(v_p(x−1),v_p(y−1))，W=Σ e′_p ln p；c 为 x,y 中离 1 赋值较低者，x=c^α，y=c^β，z_w=(rα−sβ,sα+rβ)，w=(r,s) 本原。A≥2，R≥1，T≥8R，σ=⌊AT/(8R)⌋，Ω 为 ‖w‖∞≤R 的 J 个本原向量，Ω_p⊂Ω 模 p 射影方向互异；H 非零二元齐次整式，次 ℓ≥1，对数一范数 h，内容 c_H。c_H=1、1≤j₀≤J、0<θ₀≤W/L、k≥8 整数，a=⌈2^16ℓkR²/(j₀θ₀)⌉，A=a²，T=kR，h+ℓ(8ln(2M)+ln(ℓ+1))≤j₀kW/32。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P804。
Proof location (section numbers of this report): GAUSSIAN_DET.md §4–5
Most fragile step: 高度项中 log(ℓ+1) 和方向数系数均需保留。
Numerical checks done (what, code location, result): code/gaussian_det.py 243 个参数组。
What this does NOT show: 未给出要求的 H，未证 T。
Inputs still missing for the target: 重数、深度与次数的同时改进。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验真实 Kummer 轨道下的多分母收益。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-806
Lane / sub-task / target: A / exact Kummer orbits / D-ARITH
Headline (one sentence): 先取锚点阶次幂可把当地实际要求的共轭数和周期压缩同时精确定位。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): D=k/ord(M[θ_p])，t=b/(b,g)，δ=(t,D) 由 O 决定；q_O=|O|/g²，c_O=T|a||O|/(gb) 有 (CP2)。
Hypotheses / conditions (verbatim): B=(3,5)，有限惰性 p>5，d_p=[ord_p9,ord_p25]|L=3^i5^j，k=2L，θ_p 为与 B 同约化的 k 次根对，e_p=min v_p(B^k−1)。g 正整数，p∤g。M 有向本原非奇异整数二阶矩阵，T=max|M_ij|，N=|det M|=N₀R，N₀ 只含 2,3,5，(R,30)=1。每个 p,M 取不同的既约非零 a/b，b>0、p∤b，正重数 m。O 为 M[(B^k)^(a/b)] 主单位点的全部有理共轭与 μ_g² 平移，按 O 取最大重数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足根式论证。
Proof location (section numbers of this report): CURVE_PRICE.md §§1–2
Most fragile step: 共轭点可能只有 φ(d)，需在取整群像前先固定 v 次幂。
Numerical checks done (what, code location, result): code/curve_price.py 23520 个投影阶、320 个像。
What this does NOT show: 不能按 b² 条件直接作下界。
Inputs still missing for the target: 按各 D 计费。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 统一同轨道贡献。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-807
Lane / sub-task / target: A / exact Kummer orbits / D-ARITH
Headline (one sentence): 每个矩阵共同核只需一个消去字符。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 固定 M 和 D=k/ord(M[θ_p]) 后 W_D=Σ e_p ln p≤6L√(N,D)/D。
Hypotheses / conditions (verbatim): B=(3,5)，有限惰性 p>5，d_p=[ord_p9,ord_p25]|L=3^i5^j，k=2L，θ_p 为与 B 同约化的 k 次根对，e_p=min v_p(B^k−1)。g 正整数，p∤g。M 有向本原非奇异整数二阶矩阵，T=max|M_ij|，N=|det M|=N₀R，N₀ 只含 2,3,5，(R,30)=1。每个 p,M 取不同的既约非零 a/b，b>0、p∤b，正重数 m。O 为 M[(B^k)^(a/b)] 主单位点的全部有理共轭与 μ_g² 平移，按 O 取最大重数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P806。
Proof location (section numbers of this report): CURVE_PRICE.md §3
Most fragile step: 字符对整批核统一且在模 p^e 同样有效。
Numerical checks done (what, code location, result): code/curve_price.py 126 组整数整除。
What this does NOT show: 不是对原生 gcd 的整体次线性估计。
Inputs still missing for the target: 重数、分母求和。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 引入随 D 与 δ 变化的权。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-808
Lane / sub-task / target: A / exact Kummer orbits / D-ARITH
Headline (one sentence): 用一项不对称权同时处理分母的压缩与其连续多个投影层。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): λ=δ(D/δ)^(1/4)/√N₀ 时 (CP4) 两式成立，γ_a=1+ln|a|/ln7。
Hypotheses / conditions (verbatim): B=(3,5)，有限惰性 p>5，d_p=[ord_p9,ord_p25]|L=3^i5^j，k=2L，θ_p 为与 B 同约化的 k 次根对，e_p=min v_p(B^k−1)。g 正整数，p∤g。M 有向本原非奇异整数二阶矩阵，T=max|M_ij|，N=|det M|=N₀R，N₀ 只含 2,3,5，(R,30)=1。每个 p,M 取不同的既约非零 a/b，b>0、p∤b，正重数 m。O 为 M[(B^k)^(a/b)] 主单位点的全部有理共轭与 μ_g² 平移，按 O 取最大重数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P806–807。
Proof location (section numbers of this report): CURVE_PRICE.md §4
Most fragile step: 非光滑部分 P 的三次衰减不可去掉，λ 因子由按 O 的共同 δ 回收。
Numerical checks done (what, code location, result): code/curve_price.py 144480 组因子及终值常数核算。
What this does NOT show: 不估计实际线性条件的秩。
Inputs still missing for the target: 对所有导阶累计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按 2,4,4 用 Hölder。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-809
Lane / sub-task / target: A / exact Kummer orbits / D-ARITH
Headline (one sentence): 固定锚点群的全层规定读数相对普通条件与高度合计一致有界。
Claim type: PROVED
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): U=Σq_O m_O²、V=Σc_O m_O² 时任意 n≥0 的 GC3、GC10 规定读数之和按 ln p 加权分别 ≤2^12 LV、2^23 LV√U，精确计数见 (CP5)。
Hypotheses / conditions (verbatim): B=(3,5)，有限惰性 p>5，d_p=[ord_p9,ord_p25]|L=3^i5^j，k=2L，θ_p 为与 B 同约化的 k 次根对，e_p=min v_p(B^k−1)。g 正整数，p∤g。M 有向本原非奇异整数二阶矩阵，T=max|M_ij|，N=|det M|=N₀R，N₀ 只含 2,3,5，(R,30)=1。每个 p,M 取不同的既约非零 a/b，b>0、p∤b，正重数 m。O 为 M[(B^k)^(a/b)] 主单位点的全部有理共轭与 μ_g² 平移，按 O 取最大重数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P798–801、806–808。
Proof location (section numbers of this report): CURVE_PRICE.md §§5–6
Most fragile step: 读数只指公式中的下界，实际赋值可能更高；不以列出的条件数充当秩。
Numerical checks done (what, code location, result): code/curve_price.py 80 张表、46380 个读数。
What this does NOT show: 不排除低首阶或随分母变化的锚点。
Inputs still missing for the target: 需要一种充分利用跨锚点关系的方法。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 研究不同锚点截面的共同限制。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-810
Lane / sub-task / target: A / common translation / D-ARITH
Headline (one sentence): 总次三角形中的独立组沿某一轴必有大的总指数极差。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): max(wd U,wd V)≥(9/80)D min(s,r)，U,V 为所选 s 列独立组的坐标指数和。
Hypotheses / conditions (verbatim): D≥1，有限非空代数数环面点各给正重数，取 i+j≤D 的完整低阶 Hasse 阵，s 为秩、r 为列数减秩。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 无外部输入。
Proof location (section numbers of this report): TRANSLATION_COST.md §1
Most fragile step: 总次 Hilbert 函数首次关系后的增量非增，取使 Z 最大的一组同时比较 U,V。
Numerical checks done (what, code location, result): code/translation_cost.py 250500 端点、17 张表的全部独立组。
What this does NOT show: 不保证单个零式高度下界。
Inputs still missing for the target: 实际共同幂点的代价。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 应用于三处 Plücker 坐标。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-811
Lane / sub-task / target: A / common translation / D-ARITH
Headline (one sentence): 共同乘以非退化的 9、25 幂会在两份行空间高度中强制一次秩代价。
Claim type: PROVED
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): 有理二阶非零 J，逐点乘 Q=J[(9,25)]，前后 Plücker 高度满足 (TC3)–(TC4)。
Hypotheses / conditions (verbatim): D≥1，有限非空代数数环面点各给正重数，取 i+j≤D 的完整低阶 Hasse 阵，s 为秩、r 为列数减秩。允许再逐轴乘单位根。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P810。
Proof location (section numbers of this report): TRANSLATION_COST.md §2
Most fragile step: 反向用三个坐标的倒数需乘 2，两端极差可只取两个坐标而无损失。
Numerical checks done (what, code location, result): code/translation_cost.py 85 次高度变化，4 例不可直接对三坐标反用。
What this does NOT show: 相对阵高度大时可能抵消，不是单向量成本。
Inputs still missing for the target: 其余方向或余秩方法。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 折算非方形锚点。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-812
Lane / sub-task / target: A / common translation / D-ARITH
Headline (one sentence): 共同锚点可取任意扭点子群，且全层上界能按矩阵面积计。
Claim type: PROVED
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): G=|H|，q_O=|O|/G，c_O=√N |a||O|/(√G b) 时 (CP5) 原常数保留。
Hypotheses / conditions (verbatim): B=(3,5)，有限惰性 p>5，d_p=[ord_p9,ord_p25]|L=3^i5^j，k=2L，θ_p 为与 B 同约化的 k 次根对，e_p=min v_p(B^k−1)。g 正整数，p∤g。M 有向本原非奇异整数二阶矩阵，T=max|M_ij|，N=|det M|=N₀R，N₀ 只含 2,3,5，(R,30)=1。每个 p,M 取不同的既约非零 a/b，b>0、p∤b，正重数 m。O 为 M[(B^k)^(a/b)] 主单位点的全部有理共轭与 μ_g² 平移，按 O 取最大重数。将锚群 μ_g² 一律替换成固定的有限扭点子群 H，p∤|H|。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P806–809。
Proof location (section numbers of this report): TRANSLATION_COST.md §§3–4
Most fragile step: KM 各项 gcd 可含 p，取正幂处不需要除以此因子的 p 部。
Numerical checks done (what, code location, result): code/translation_cost.py 360 组群像直接枚举。
What this does NOT show: 未限制因分母而异的不同锚群。
Inputs still missing for the target: 需要利用列秩或真实进位。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 改看扭点同余的整数延拓。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-813
Lane / sub-task / target: A / sign pairings / D-ARITH
Headline (one sentence): 素数幂上可交换配对的总宽度至少为最优共同平移价格的一半。
Claim type: PROVED
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): (CM2) 的 C/2≤W₀≤W₁≤C，C 可在余类树上精确递推。
Hypotheses / conditions (verbatim): d=ℓ^a 为奇素数幂，S 是不同斜率的非空集合。标号有正负号及整数坐标，所有 s 都有换号对合保持 u+sv mod d，且对合两两交换。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足。应用的斜率取 P561。
Proof location (section numbers of this report): COMMUTING.md §1
Most fragile step: 按轨道保留重数，异组混合差的最小长度等于整组价格。
Numerical checks done (what, code location, result): code/commuting.py 在 40693 张立方体上核查，其中非零 16052 张。
What this does NOT show: 未把下界推到一般混合模数。
Inputs still missing for the target: 需利用不交换的配对。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查取代交换条件的局部整数化。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-814
Lane / sub-task / target: A / sign pairings / D-ARITH
Headline (one sentence): 有大小为 d 的一个对数分数的均匀方向集，迫所有可交换配对付线性宽度。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): R|d，24≤R≤d^(1/5)，取 [1,d/R] 中 λ≥R 的单位，W₀≥d/4。普通换号可用宽 ≤2d√(3/R)、系数 ≤d 的非零式。
Hypotheses / conditions (verbatim): d=ℓ^a 为奇素数幂，S 是不同斜率的非空集合。标号有正负号及整数坐标，所有 s 都有换号对合保持 u+sv mod d，且对合两两交换。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P813。
Proof location (section numbers of this report): COMMUTING.md §2
Most fragile step: λ 短的非本原关系可标记多个斜率。
Numerical checks done (what, code location, result): code/commuting.py 四个小树、三组计数端点。
What this does NOT show: 普通短式未保证在 (9,25) 非零，方向集未指定真实素数。
Inputs still missing for the target: 普通式的真值限制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 试单轴的正系数同余。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-815
Lane / sub-task / target: A / sign pairings / D-ARITH
Headline (one sentence): 两倍界中不能将常数直接改为一。
Claim type: FINITE COMPUTATION
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): §3 所列六个参数组全部标号立方体，8 张有 W<C，首例 d=7,W=6,C=7，真值 −35687184。
Hypotheses / conditions (verbatim): d=ℓ^a 为奇素数幂，S 是不同斜率的非空集合。标号有正负号及整数坐标，所有 s 都有换号对合保持 u+sv mod d，且对合两两交换。 立方体各轴最小值 0，边长范围按 §3。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P813。
Proof location (section numbers of this report): COMMUTING.md §3
Most fragile step: 允许斜率 0。
Numerical checks done (what, code location, result): code/commuting.py 在 40693 张立方体上核查，其中非零 16052 张。直接代入首例。
What this does NOT show: 未找到常数的最优值。
Inputs still missing for the target: 一般整式高度和真值。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 转检查循环矩阵的分母。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-816
Lane / sub-task / target: A / integral convolution / D-ARITH
Headline (one sentence): 每个剩余轨道有一个短二项式积，乘 c 后倒数的全部整迹仍为整数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 每个 ξ∈Ω∖Θ 有 (LF2) 二项式积 P，任意 A∈ℤ[Z] 满足 (LF4)。
Hypotheses / conditions (verbatim): d=3^a5^b>1，n=d²，m≥1 条不同原始方向，Θ 为其本原轨道并，λ_s 为欧氏最短关系长，L≥max_s 32d/λ_s。一般 Ω 为全部原始点，c=rad d。各方向两坐标均为单位时也可取 Ω 为两坐标均为单位的点、c=1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): SHIFT_SPACE.md §2.1 的圆分不可约性证明。
Proof location (section numbers of this report): LOCAL_FACTORS.md §§1,2,6
Most fragile step: 最高素数幂在一般模式可有整整 ℓ^α 个方向。
Numerical checks done (what, code location, result): code/local_factors.py 128220 个迹，乘 c 全过，去掉 c 有 37221 个非整数。
What this does NOT show: 未给同一积的所有共轭的实下界。
Inputs still missing for the target: 实解与整解的转换。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用局部换因子关系。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-817
Lane / sub-task / target: A / integral convolution / D-ARITH
Headline (one sentence): 允许单步位移 L 时最佳积的实逆对数只需 18(d/L)²。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 对每个 ξ∈Ω∖Θ 可选一条 (LF2) 积达到 (LF7)，且 ±ξ 可共用。
Hypotheses / conditions (verbatim): d=3^a5^b>1，n=d²，m≥1 条不同原始方向，Θ 为其本原轨道并，λ_s 为欧氏最短关系长，L≥max_s 32d/λ_s。一般 Ω 为全部原始点，c=rad d。各方向两坐标均为单位时也可取 Ω 为两坐标均为单位的点、c=1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P816 的格基。
Proof location (section numbers of this report): LOCAL_FACTORS.md §§3,6
Most fragile step: 最近整线点可非原始，必须另换 Φ 因子。
Numerical checks done (what, code location, result): code/local_factors.py 4183 个整数相位及距离检验，2223 次最近点非原始。
What this does NOT show: 未给所有频率用同一积。
Inputs still missing for the target: 分支间整值控制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 将各路径联立。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-818
Lane / sub-task / target: A / integral convolution / D-ARITH
Headline (one sentence): 频率逐点可连接时取整误差只随结点数和单步高度增长。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 同一方程的整数解和实解若满足路径条件，则可达 (LF8) 的 b n N/2。
Hypotheses / conditions (verbatim): 在 (ℤ/d)² 上取 N 个 m 元组，单因子一范数至多 b。各频率两解若不同，各仅支撑一个结点，二者能经每次只换一个因子、积全非零的路径连接。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足的 Fourier 反演。
Proof location (section numbers of this report): LOCAL_FACTORS.md §§4,6
Most fragile step: 只需实张成，取整时只能在整向量原基上取整。
Numerical checks done (what, code location, result): code/local_factors.py 592 个局部换因子零式。
What this does NOT show: 未使新解各项支撑变小。
Inputs still missing for the target: 恢复短窗口。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 合并整数迹。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-819
Lane / sub-task / target: A / integral convolution / D-ARITH
Headline (one sentence): 只付 d²c 即可把任一整关系拆成逐线短因子积之和及至多四个非原始投影。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (LF3) 双向，至多 (m+1)n 个积，各系数元无穷范数 ≤ nc exp(18(d/L)²)‖H‖∞+3(m+1)n²。
Hypotheses / conditions (verbatim): d=3^a5^b>1，n=d²，m≥1 条不同原始方向，Θ 为其本原轨道并，λ_s 为欧氏最短关系长，L≥max_s 32d/λ_s。一般 Ω 为全部原始点，c=rad d。各方向两坐标均为单位时也可取 Ω 为两坐标均为单位的点、c=1。 H 属二元 d 周期整数群环，因子按 (LF2)，额外 J_i 按本模式。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P816–818，真阶解释用 P561。
Proof location (section numbers of this report): LOCAL_FACTORS.md §§1,5,6
Most fragile step: 实结点每对 ±ξ 分配两份，按同一个整数起点接通。
Numerical checks done (what, code location, result): code/local_factors.py 530 个轨道整逆卷积、7438 个额外投影，加 P816–818。
What this does NOT show: 中间系数可占满周期，未给非零真值或 gcd 界。
Inputs still missing for the target: 支撑控制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查单方向差分的间隙常值。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-820
Lane / sub-task / target: A / high rows in one colour / D-ARITH
Headline (one sentence): 固定一个高位余数时可用根集转移指定最高 k 行，分母统一为 n²d。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (CR1)–(CR2) 对任意 h=0,…,k−1 成立，k=1 有 B≤2m，陪集内时可用包含该组的子群大小。
Hypotheses / conditions (verbatim): d=nq 奇，rad d|q，β 阶 q，A 为 Y^n=β 的根集，S 为 m 个模 d 单位，1≤k≤n−m，D⊂A、备用集依 §1 取，B 为 (CR1) 并集宽度。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): SHIFT_SPACE.md §2.1。斜率定义见 P561。
Proof location (section numbers of this report): COLOUR_ROWS.md §1
Most fragile step: 备用列不许含所转移的根；共轭平均在本原根上才精确清掉 n。
Numerical checks done (what, code location, result): code/colour_rows.py 76 组、514 次校正、2265 个高行系数、1246 个点。
What this does NOT show: 未保证连续处理所有余数。
Inputs still missing for the target: 控制多余数下的双向次数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 比较两轴首一递推。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-821
Lane / sub-task / target: A / high rows in one colour / D-ARITH
Headline (one sentence): 首一商的高度及接近满根集时的真值检验可按缺根数计算。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (CR4) 给整个商。两轴反向设计时 (CR5) 可保指定值非零。
Hypotheses / conditions (verbatim): d=nq 奇，rad d|q，β 阶 q，A 为 Y^n=β 的根集，S 为 m 个模 d 单位，1≤k≤n−m，D⊂A、备用集依 §1 取，B 为 (CR1) 并集宽度。 真值检验取 h=0，在逆转 X 前将 S 换 −S。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P820。
Proof location (section numbers of this report): COLOUR_ROWS.md §§2,4
Most fragile step: 连续多行间隔要与一范数比较，且不同 β 的值应按嵌入一起算。
Numerical checks done (what, code location, result): code/colour_rows.py 276 次首一除法，13 个充分条件直接验真值。
What this does NOT show: 未给全斜率有效的 (CR5)。
Inputs still missing for the target: 同时处理各余数的转移。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 利用两端空档消除递推增长。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-822
Lane / sub-task / target: A / high rows in one colour / D-ARITH
Headline (one sentence): 单位群内分散的斜率可迫备用组并集付整个周期量级的价格。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): N=φ(d)，K=⌈log₂N⌉≥30。有 N/(2K)≤m≤2N/K 的 S 对一切 |T|≥512K² 的单位子集均有 |TS|≥N/2。
Hypotheses / conditions (verbatim): d 奇，使用 (CR1) 时另须 d=nq 奇，rad d|q，β 阶 q，A 为 Y^n=β 的根集，S 为 m 个模 d 单位，1≤k≤n−m，D⊂A、备用集依 §1 取，B 为 (CR1) 并集宽度。 k≥512K²。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P820。CARRY_UNITS.md §1.1。
Proof location (section numbers of this report): COLOUR_ROWS.md §§3–4
Most fragile step: 至多 N 个乘法字符同时控制，变回并集只在单位群中。
Numerical checks done (what, code location, result): code/colour_rows.py 14531 个乘积集的能量及 7 个大端点。
What this does NOT show: 仅否定 (CR1) 统一小价格，未说这些都是实际阶。
Inputs still missing for the target: 处理实际分散斜率。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 改用联立双轴的正定方程。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-823
Lane / sub-task / target: A / integral row interpolation / D-ARITH
Headline (one sentence): 带重根余式的 Hankel 递推迫一个低次方程承载相应长度。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 非零 (RH4) 蕴涵存在 1≤r≤R₀、非零 C 的 X,Y 次≤r,=D，u=L−2r+1 下 uD≤r(k−1)，dim K[X,Y]/(A,P,C)≥r(n−k+1)+uD。
Hypotheses / conditions (verbatim): 任意代数闭域 K，A∈K[Y] 首一 n 次，P∈K[Y][X] 对 X 首一 m 次，1≤k≤n−m，L≥2R₀，R₀=⌊nm/(n−k+1)⌋。b 的长度 L、Y 次<k。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足。
Proof location (section numbers of this report): ROW_HANKEL.md §2
Most fragile step: 无限延拓由 P 首一做，C 首项未必在模 A 商上可逆。
Numerical checks done (what, code location, result): code/row_lift.py 的 117 个 H 像维数，78 个确有损失。
What this does NOT show: 非满射只给商长度，未断言出现很多相异根。
Inputs still missing for the target: 高度上的同类压缩。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 推到商长的按轴上界。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-824
Lane / sub-task / target: A / integral row interpolation / D-ARITH
Headline (one sentence): 竖线贡献每条至多 m，其余分量可直接用一个纯 X 整式计交。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 任意约化、非零 C 两轴次数≤r,D，有 dim K[X,Y]/(A,P,C)≤mr+eD。
Hypotheses / conditions (verbatim): d=nq，rad d|q，β 为 q 次本原根，S 是 m≥1 个不同模 d 单位，1≤k≤n−m。A=Y^n−β，P=∏(X−Y^t)，ν=|S mod q|，e=nν，R₀=⌊nm/(n−k+1)⌋。K 代数闭且有 Z[β] 到 K 的含幺映射。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P820 定义。首一除法直接证明 (RH3)。
Proof location (section numbers of this report): ROW_HANKEL.md §§1、3
Most fragile step: E 在约化之前已在 (A,P) 中，重根也须保留。
Numerical checks done (what, code location, result): code/row_hankel.py 的 5838 个竖线长度。
What this does NOT show: 未从真素数匹配推整体消失。
Inputs still missing for the target: 短整数表示。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 合并 (RH5)。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-825
Lane / sub-task / target: A / integral row interpolation / D-ARITH
Headline (one sentence): 只用约 2m+νk 的横向宽度即可在一组本原根上无分母指定 k 行。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): L≥2R₀+⌊e(k−1)/(n−m)⌋ 时 (RH2)、(RH7) 两个整映射均满射。具体为乘 P 再取最高 k 行，或 Y 次<n−k 时到首一余式环。
Hypotheses / conditions (verbatim): d=nq，rad d|q，β 为 q 次本原根，S 是 m≥1 个不同模 d 单位，1≤k≤n−m。A=Y^n−β，P=∏(X−Y^t)，ν=|S mod q|，e=nν，R₀=⌊nm/(n−k+1)⌋。L 整数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P823、824。SHIFT_SPACE.md §2.1 圆分不可约性。
Proof location (section numbers of this report): ROW_HANKEL.md §§1、4
Most fragile step: 模 p 要从每个根的约化提升到 Φ_q 的每个重分量。
Numerical checks done (what, code location, result): code/row_hankel.py 的 1170 组、5620 个秩，302 组特征整除 d。code/row_lift.py 的 633 个右端精确回代。
What this does NOT show: 未证有足够小的整数右逆，不是各根上任意整值插值。
Inputs still missing for the target: 整逆的高度和另一轴压缩。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 比较中间窗口的饱和格高度。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-826
Lane / sub-task / target: A / integral row interpolation / D-ARITH
Headline (one sentence): 对分母为 1 的行，直接的整数回代仍付大高度。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): M=(L−m)nφ(q)，N=kLφ(q)，B=q2^m。每个单位置为 1 的右端，有各嵌入一范数≤M(M+1)B^N 的 Q。
Hypotheses / conditions (verbatim): d=nq，rad d|q，β 为 q 次本原根，S 是 m≥1 个不同模 d 单位，1≤k≤n−m。A=Y^n−β，P=∏(X−Y^t)，ν=|S mod q|，e=nν，R₀=⌊nm/(n−k+1)⌋。L 如 (RH1)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P825。
Proof location (section numbers of this report): ROW_HANKEL.md §5
Most fragile step: 先有一个整数解，再把非基坐标约化，不能只解一份非零子式。
Numerical checks done (what, code location, result): code/row_lift.py 的 51 个系统、633 个单位置解，坐标绝对和最大 454。
What this does NOT show: 未控制最优高度，未获 T。
Inputs still missing for the target: 对数代价至少要去掉 kL 的乘积。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 考察实逆到整解的舍入。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-827
Lane / sub-task / target: A / integral row interpolation / D-ARITH
Headline (one sentence): 分歧处按低阶 jet 统一递推，有时比各处通用宽度更窄。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 模 p^j 的 (RH2) 在 (RH9) 下满射，q=15 时可按 (RH10) 分两批。
Hypotheses / conditions (verbatim): d=nq，rad d|q，β 为 q 次本原根，S 是 m≥1 个不同模 d 单位，1≤k≤n−m。A=Y^n−β，P=∏(X−Y^t)，ν=|S mod q|，e=nν，R₀=⌊nm/(n−k+1)⌋。p|d，j≥1，ℓ=h/r，h,r 为 d,q 的去 p 部分，J=⌈k/ℓ⌉，B_c 如 §6。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P824 竖线论证。P825 的模提升步骤。
Proof location (section numbers of this report): ROW_HANKEL.md §6
Most fragile step: 低阶 jets 只维持原长度，延拓以后要再证 P 递推。
Numerical checks done (what, code location, result): code/row_jets.py 的 654 组全过，191 个恰好，480 次两批检验。
What this does NOT show: 未把两批结论合成一个整满射。
Inputs still missing for the target: 辅助式的真实高度。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 试实处大缺口的矩形满秩。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-828
Lane / sub-task / target: A / rectangular Hankel / D-ARITH
Headline (one sentence): 删去固定比例的行后，矩形失秩迫使一条带两轴权的扭直线。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 0≤i<L、0≤j<b 的复求值在 Γ 非满行秩，必有 u>0,v≠0 互素及 γ^d=1，使 X^uY^v=γ 含 ≥(b+1)u+c|v| 点。含点数 >Lb−(L−u)₊(b−|v|)₊ 则确实失秩。
Hypotheses / conditions (verbatim): d>1 奇，S 为 m≥1 个不同模 d 单位。单色 A=Y^n−β，β 阶 q，d=nq，rad d|q，或全表 A=Φ_d，n=φ(d)。Γ={(α^t,α): A(α)=0,t∈S}。m≤b<n，R₀=⌊nm/(b+1)⌋，L≥6R₀，c=L−2R₀+1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P823、825、620（FINITE_PLACES §1.4）。
Proof location (section numbers of this report): ROW_RECT.md §1
Most fragile step: 共轭须作用到分量系数。全表配对按反三角而非纯反序。
Numerical checks done (what, code location, result): code/row_rect.py 的 330 张表、1130145 个非空交、225 次余表模秩。69 个输入由 (RR2) 判失秩，5 个已满仍符合 (RR1)。
What this does NOT show: 不以命中线作为充要条件。
Inputs still missing for the target: 实高度与整数化。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 提取所有高密度线。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-829
Lane / sub-task / target: A / rectangular Hankel / D-ARITH
Headline (one sentence): 可把所有导致大段删行失秩的方向成批交给一个真值非零的式子。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 依 (RR1) 剔除直到余表满，整数 F 消去全部所删完整方向，F(9,25)≠0，(b+1)deg_X F+c deg_Y F≤d·删去数，ln‖F‖₁≤m ln2。
Hypotheses / conditions (verbatim): d>1 奇，S 为 m≥1 个不同模 d 单位。单色 A=Y^n−β，β 阶 q，d=nq，rad d|q，或全表 A=Φ_d，n=φ(d)。Γ={(α^t,α): A(α)=0,t∈S}。m≤b<n，R₀=⌊nm/(b+1)⌋，L≥6R₀，c=L−2R₀+1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P828。
Proof location (section numbers of this report): ROW_RECT.md §2 (RR3)
Most fragile step: 一条命中线未必覆盖整轨，须再取 γ 的阶。
Numerical checks done (what, code location, result): code/row_rect.py 的 330 张表、1130145 个非空交、225 次余表模秩。136 个块，41 例多块。
What this does NOT show: 未覆盖全体余表。
Inputs still missing for the target: 余表整数低高度。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用真底数上界每条命中线。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-830
Lane / sub-task / target: A / rectangular Hankel / D-ARITH
Headline (one sentence): 实际方向在两轴均付过关系价格后，大段删行的矩形求值满秩。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 各 t 有一素数 p 满足 h_p=g_p=d，9=25^t mod p，若 b+1≥d ln9/ln d、c≥d ln25/ln d，则 Γ 求值满。b≥n/2 且第一式成立时，L=⌈27d/ln d⌉ 已够（已修正便捷常数）。
Hypotheses / conditions (verbatim): d>1 奇，S 为 m≥1 个不同模 d 单位。单色 A=Y^n−β，β 阶 q，d=nq，rad d|q，或全表 A=Φ_d，n=φ(d)。Γ={(α^t,α): A(α)=0,t∈S}。m≤b<n，R₀=⌊nm/(b+1)⌋，L≥6R₀，c=L−2R₀+1。每条方向均有上述实际匹配。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P828、829。
Proof location (section numbers of this report): ROW_RECT.md §2 (RR4)
Most fragile step: 不同斜率的匹配素数互异，阶为 d 不可只取整除 d。
Numerical checks done (what, code location, result): code/row_rect.py 的 330 张表、1130145 个非空交、225 次余表模秩。检查每个块的整方向及按轴费用，未假定测试标签均有真实素数。
What this does NOT show: 没给该长矩形格的最高逐次极小值。
Inputs still missing for the target: 高度与真点分离。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用平移投影消去稳定的额外空间。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-831
Lane / sub-task / target: A / low height rectangular lifting / D-ARITH
Headline (one sentence): 两轴均取 Φ_d，本原单项式在接近互补宽度的矩形中可不清分母地表示。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): B≥n 且 L≥m，或 m≤B<n 且 L 满足 (RL6)，则矩形整式到 Z[X,Y]/(Φ_d(Y),∏(X−Y^t)) 满射。
Hypotheses / conditions (verbatim): 任意 d>1，n=φ(d)，S 为 m≥1 个不同模 d 单位。矩形次数分别 <L,<B。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P823–825、828 的全表配对。
Proof location (section numbers of this report): RECTANGULAR_LIFT.md §2
Most fragile step: 必须在 Φ_d 的重根商而非约化后的不同点上处理。
Numerical checks done (what, code location, result): code/rectangular_lift.py 117 组整数像 Hermite 形。
What this does NOT show: 没有规定整解大小。
Inputs still missing for the target: 整数核的短生成。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 比较缩小矩形时所有商的高度。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-832
Lane / sub-task / target: A / low height rectangular lifting / D-ARITH
Headline (one sentence): 矩形内的格极小者可一次缩成有限方案的全部行，保留任意商的高度差。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 极小者 V 的全部矩形投影像之和 W 是有限代数对偶子模，和 E′ 满足 (RL7)、(RL8)，W=E′ 则 V=E。
Hypotheses / conditions (verbatim): d=3^a5^b，K=ln d≥10^60，n=φ(d)，T=⌈1000d/√K⌉。S 含 m≥1 个不同模 d 单位 t，每个 t 有真实素数 p 满足 ord_p 9=ord_p 25=d、9=25^t mod p。Θ={(α^t,α):ord α=d,t∈S}。C=d/√K，若所有关系格最短 Euclid 长度≥d^(1/4) 也可取 C=10^10 d ln K/K。L,B 为整数，200T≤L,B≤d，L+B≥n+400T。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P527、620、634、645、652。
Proof location (section numbers of this report): RECTANGULAR_LIFT.md §§1.1、3
Most fragile step: 四个坐标图均须排除公共曲线。所有投影比较的底空间相同。
Numerical checks done (what, code location, result): code/rectangular_lift.py 6 次 Gram 饱和高度像界及 18 次两档参数检验。
What this does NOT show: 未先假定所有局部商约化。
Inputs still missing for the target: 排除表外点和表内厚度。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 从活轨基构造消失式。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-833
Lane / sub-task / target: A / low height rectangular lifting / D-ARITH
Headline (one sentence): 所有有额外长度的本原轨道可同时用一批短式处理，含射影边界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 每活轨 O_t 有 S_{D_t,D_t} 的一范数至多 5 的整式族恰刻出该轨，局部以两式生成极大理想。Σ(1+s_t)D_t≤T。每个表外点有 (RL10) 的 J_P。
Hypotheses / conditions (verbatim): d=3^a5^b，K=ln d≥10^60，n=φ(d)，T=⌈1000d/√K⌉。S 含 m≥1 个不同模 d 单位 t，每个 t 有真实素数 p 满足 ord_p 9=ord_p 25=d、9=25^t mod p。Θ={(α^t,α):ord α=d,t∈S}。C=d/√K，若所有关系格最短 Euclid 长度≥d^(1/4) 也可取 C=10^10 d ln K/K。L,B 为整数，200T≤L,B≤d，L+B≥n+400T。W 和 s_t 取 P832。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P832，关系格初等基。
Proof location (section numbers of this report): RECTANGULAR_LIFT.md §4
Most fragile step: 需用 Φ₃、Φ₅ 排除低阶点并使各角至少一端项非零。
Numerical checks done (what, code location, result): code/rect_orbits.py 630 个基、2520 个角、98226 个循环点。
What this does NOT show: 并非以短式直积覆盖全部 m 个轨道。
Inputs still missing for the target: 控制所有额外点的高度。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 利用两轴合计宽度及 J_P。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-834
Lane / sub-task / target: A / low height rectangular lifting / D-ARITH
Headline (one sentence): 保留每一轴的高度，可以同时删掉表外所有带重局部条件。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (RL11) 在 a,b≥m 且 a+b≥n 时成立。P832 所取 W 只支撑于 Θ。
Hypotheses / conditions (verbatim): d=3^a5^b，K=ln d≥10^60，n=φ(d)，T=⌈1000d/√K⌉。S 含 m≥1 个不同模 d 单位 t，每个 t 有真实素数 p 满足 ord_p 9=ord_p 25=d、9=25^t mod p。Θ={(α^t,α):ord α=d,t∈S}。C=d/√K，若所有关系格最短 Euclid 长度≥d^(1/4) 也可取 C=10^10 d ln K/K。L,B 为整数，200T≤L,B≤d，L+B≥n+400T。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P625、626–628、649–650、832–833。
Proof location (section numbers of this report): RECTANGULAR_LIFT.md §§1.1、5
Most fragile step: 若一轴是准确 d 阶根则 Φ_d 真值为零，须分开根距和固定轴的 m 个候选。
Numerical checks done (what, code location, result): code/rectangular_lift.py 54 个带非约化项的矩形行列式比较，含 30 个边界和 18 个扭轴分量。
What this does NOT show: (RL11) 未将支付接触所需的宽度和降到 o(d)。
Inputs still missing for the target: 表内多余的 jets。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 将一个最高非零乘积送回普通值。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-835
Lane / sub-task / target: A / low height rectangular lifting / D-ARITH
Headline (one sentence): 在一个活轨取最高非零的格基差乘积，可排除全部表内厚度。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): P832 的 W=E′，因任一活轨 O 将给一映射 (W,E′)→(E″+E_O,E″)，(RL14) 与单点局部插值矛盾。
Hypotheses / conditions (verbatim): d=3^a5^b，K=ln d≥10^60，n=φ(d)，T=⌈1000d/√K⌉。S 含 m≥1 个不同模 d 单位 t，每个 t 有真实素数 p 满足 ord_p 9=ord_p 25=d、9=25^t mod p。Θ={(α^t,α):ord α=d,t∈S}。C=d/√K，若所有关系格最短 Euclid 长度≥d^(1/4) 也可取 C=10^10 d ln K/K。L,B 为整数，200T≤L,B≤d，L+B≥n+400T。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P832–834、625、628、649。
Proof location (section numbers of this report): RECTANGULAR_LIFT.md §6
Most fragile step: 同一主分量的导数不能直接删，需要转置乘法先送到简单点。
Numerical checks done (what, code location, result): code/rectangular_lift.py 36 次重数像比较，6 个高度回算。code/rect_orbits.py 61134 次方向分离。
What this does NOT show: 未直接限制真点的 gcd。
Inputs still missing for the target: 由全理想短张成回到整表示。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用实解和任一整解的差作核舍入。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-836
Lane / sub-task / target: A / low height rectangular lifting / D-ARITH
Headline (one sentence): 两边长之和超过 φ(d) 一个显式余量时，真实本原表有低高度的整单项式代表。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 矩形 0≤i<L,0≤j<B 的消表有理空间由 ln‖F‖₁≤C+10K 的整式张满。任意 Laurent 单项式有同表值的矩形整代表，ln‖F‖₁≤C+20K。
Hypotheses / conditions (verbatim): d=3^a5^b，K=ln d≥10^60，n=φ(d)，T=⌈1000d/√K⌉。S 含 m≥1 个不同模 d 单位 t，每个 t 有真实素数 p 满足 ord_p 9=ord_p 25=d、9=25^t mod p。Θ={(α^t,α):ord α=d,t∈S}。C=d/√K，若所有关系格最短 Euclid 长度≥d^(1/4) 也可取 C=10^10 d ln K/K。L,B 为整数，200T≤L,B≤d，L+B≥n+400T。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P527、625、628、831–835。
Proof location (section numbers of this report): RECTANGULAR_LIFT.md §§1、7–8
Most fragile step: 实插值、整数满射和实核的短整数张成都不可少，后者不必是整基。
Numerical checks done (what, code location, result): code/rectangular_lift.py 117 组整数像，255 次精确正交代表及回代，74 次确实改变，另见 §8。
What this does NOT show: 矩形两边之和仍大，未给低宽且非零真值的消表式，未证明 T。
Inputs still missing for the target: 跨过 L+B≈φ(d) 的障碍。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在不同方向的矩形之间比较同一个真值和整数误差。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-837
Lane / sub-task / target: A / 大幂点重数 / D-ARITH
Headline (one sentence): 同一大幂点的次数和 Mahler 对数可同时除以任意消失重数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (PM1) L≤10^64(k/m)^(32/11)(1+h₀(P)/m)，单个不可约因子阶 t≥2 时还可用 t²L≤2e(h_C+3e)。
Hypotheses / conditions (verbatim): L,k,m 正整数，非零二元整式 P 总次≤k，在 (9^L,25^L) 阶≥m，h₀ 为对数 Mahler 量，e 为该因子次数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P402、417。
Proof location (section numbers of this report): POWER_MULTIPLICITY.md §§1、5
Most fragile step: 同一因子需同时控制两个比值，特化降次时仍要收满 t(t−1) 份。
Numerical checks done (what, code location, result): code/power_multiplicity.py 192 个 resultant，其中 96 个降次。
What this does NOT show: 未排除真幂点存在高度约 m²L/k 的关系。
Inputs still missing for the target: 把真实的扭点高重数转入。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用逆幂截断保存全部低阶行。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-838
Lane / sub-task / target: A / 有利分母 / D-ARITH
Headline (one sentence): 在对数比有合适近似的尺度上真幂点损失只按一个分母计。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 3L/(4u)≤ln‖P‖₁/m+ln(3e uρ)/2+1/4，其中 e 为自然对数底。
Hypotheses / conditions (verbatim): P837 的 L,k,m,P，ρ=k/m，互素正整数 a,u 满足 u≥4ρ、|u ln9/ln25−a|≤1/(4ρ)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P396 只用于给无条件的分母上限。
Proof location (section numbers of this report): POWER_MULTIPLICITY.md §§2、5
Most fragile step: 对同顶层间距的每一级付阶乘，避免 m ln m。
Numerical checks done (what, code location, result): code/power_multiplicity.py 211 组、15057 个间隔、344 个同权项检验。
What this does NOT show: 没有保证在每个短窗有 u≈ρ。
Inputs still missing for the target: 把原零重数与真点新增的重数分开。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 保留实测的 u。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-839
Lane / sub-task / target: A / 逆幂微分 / D-ARITH
Headline (one sentence): 逆幂整截断可在所有低阶 Hasse 导数上保留相应整除，容许 p|L。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 存在 deg P<k，P≠0，ln‖P‖₁≤H 的整式满足 (PM4)，H 见 §3。
Hypotheses / conditions (verbatim): p>5 为有限组互异素数，d_p=[ord_p 9,ord_p 25]|L，1≤e_p≤min_{z=9,25}v_p(z^{d_p}−1)，q=∏p^{e_p}。θ_p 为与 A=(9,25) 同约化的 d_p 次单位根对，γ_p=θ_p/A−1。 L,s,k,m 正整数，非零整式 F 的原点阶 r 满足 r,m−1<s，n_k+n_{s−r}>n_s，n_i=i(i+1)/2。对 |α|=j<m，v_p F^[α](γ_p)≥(s−j)e_p。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P406。
Proof location (section numbers of this report): POWER_MULTIPLICITY.md §§3、5
Most fragile step: p|L 时准确阶赋值和高次读数的逆替换分母都需保留。
Numerical checks done (what, code location, result): code/power_multiplicity.py 99 系统、1638 读数含正阶 1251 次，p|L 正阶 278 次。
What this does NOT show: 未保证 P 在某个指定点的任一低阶读数非零。
Inputs still missing for the target: 高重非零的有效费用。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用 P837、838。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-840
Lane / sub-task / target: A / 扭点到真点的重数 / D-ARITH
Headline (one sentence): 在显式高度门槛下，真点强制消失阶至少为输入重数的指定倍数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 若 L>10^72 v^(54/11) M^(32/11) E，则 ord₀F≥Mm，E=ln max(1,‖F_{<s}‖₁)/m+144v²M ln(10L)，也可用 (PM6) 失效。
Hypotheses / conditions (verbatim): p>5 为有限组互异素数，d_p=[ord_p 9,ord_p 25]|L，1≤e_p≤min_{z=9,25}v_p(z^{d_p}−1)，q=∏p^{e_p}。θ_p 为与 A=(9,25) 同约化的 d_p 次单位根对，γ_p=θ_p/A−1。 L,v,M,m 为正整数，ln q≥L/v，k=24vMm，s=6vk。 非零整式 F 对 |α|=j<m 满足 v_p F^[α](γ_p)≥(s−j)e_p。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P837–839。
Proof location (section numbers of this report): POWER_MULTIPLICITY.md §§4–5
Most fragile step: n_s/R 和负幂系数需剔除重数随意增长时的对数。
Numerical checks done (what, code location, result): code/power_multiplicity.py P837–839 的检查及 64 组参数，含 m=10^600。
What this does NOT show: 没有给出违反该阶条件的短式。
Inputs still missing for the target: 实际高度与真点必要重数之间的间隙。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在有理次幂上共同使用。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-841
Lane / sub-task / target: A / 有理次幂重数 / D-ARITH
Headline (one sentence): 用同一个大幂点读取整幂和有理次幂的全部共轭。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 若 (PM7) 或在 E=E_{j,b} 时 (PM6) 失效的条件成立，则对每个 ε∈μ_b² 有 ord_{ε A^{j/b}}P₀≥⌈Mm/b²⌉。
Hypotheses / conditions (verbatim): p>5 为有限组互异素数，d_p=[ord_p 9,ord_p 25]|L，1≤e_p≤min_{z=9,25}v_p(z^{d_p}−1)，q=∏p^{e_p}。θ_p 为与 A=(9,25) 同约化的 d_p 次单位根对，γ_p=θ_p/A−1。 L,v,M,m 为正整数，ln q≥L/v，k=24vMm，s=6vk。 P₀ 非零整数式，总次≤B，ln‖P₀‖₁=h，在每颗 θ_p 的完整有理共轭上至少 m 重。j,b 正整数，b 奇，(b,j)=(bj,d_p)=1。E_{j,b}=(b²h+jbB ln50)/m+144v² M ln(10L)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P722、840。
Proof location (section numbers of this report): POWER_MULTIPLICITY.md §§4.1、5
Most fragile step: 开根只需一个轨道分支，平分真点阶则要 b² 个共轭全到。
Numerical checks done (what, code location, result): code/power_multiplicity.py 16 个次幂范数、321 个扭点分支，其中 55 个 p|b。
What this does NOT show: 没有证明在某个真幂点存在违反此界的短式。
Inputs still missing for the target: 用 θ 表结构改进真点上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 先研究大幂点共因子，争取线性界。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-842
Lane / sub-task / target: A / 大幂点共因子 / D-ARITH
Headline (one sentence): 在次数高度积足够低时，全体高重解带同一个至少 m/2 次的光滑因子。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 有唯一到符号的 (DD2) 本原有理不可约式 C，绝对不可约、支撑不共线，在 A^D 光滑且 C^{⌈m/2⌉}|P。
Hypotheses / conditions (verbatim): A=(9,25)，D,m 正整数，ρ≥1，非零整式 P 总次≤mρ，ord_{A^D}P≥m，H≥1+h₀(P)/m，D>1000ρ(H+ρ)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P402、409、837。
Proof location (section numbers of this report): DEGREE_DESCENT.md §§1、7
Most fragile step: 保留的因子须按点上阶加权，奇点先用判别式排除。
Numerical checks done (what, code location, result): code/degree_descent.py 7139 组筛选，84 个交叉 resultant。
What this does NOT show: 未排除这条曲线。
Inputs still missing for the target: 有效的跨周期限制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用单位点重数限制扭转。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-843
Lane / sub-task / target: A / 稳定子 / D-ARITH
Headline (one sentence): 低曲线在单位点的重数同时限制其全部奇阶稳定子和高度。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (DD4) w≥e z_D/2，|S_t(C)|≤8/z_D² 且 h+ln(2e)≥e/K¹⁰。
Hypotheses / conditions (verbatim): K≥3^16 整数，b=log₃K，D∈[3^K,3^{2K})，z_D=ln P_D/(D ln25)，P_D 为 D_p=D 的 p>5 惰性第一层至 v_p gcd(9^D−1,25^D−1) 之积。 C 本原有理不可约，C(9^D,25^D)=0，e=deg C，h=h₀(C)，z_D≥K⁻³ 且 e(h+e)≤D K⁻¹⁰⁰，t 正奇。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P408、432、455。
Proof location (section numbers of this report): DEGREE_DESCENT.md §§2、7
Most fragile step: 总 gcd 只为单位点给下界，不能由它识别准确阶。
Numerical checks done (what, code location, result): code/degree_descent.py 210 组含单位点阶及扭转，19 个原生标号。
What this does NOT show: 不排除稳定子为 1。
Inputs still missing for the target: 把稳定子上界转到其它周期。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用两个互素的倍率。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-844
Lane / sub-task / target: A / 幂次下降 / D-ARITH
Headline (one sentence): 通过两个真幂点的低曲线能下降到同一个 gcd 周期，并受对方的稳定子限制。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (DD6) 共同分量 C_* 的 e_*=s_i e_i/t_i，h_*=s_i h_i/t_i²，其中 s_i≤8/z_{D_{3-i}}²。
Hypotheses / conditions (verbatim): K≥3^16 整数，b=log₃K，D∈[3^K,3^{2K})，z_D=ln P_D/(D ln25)，P_D 为 D_p=D 的 p>5 惰性第一层至 v_p gcd(9^D−1,25^D−1) 之积。 两个奇 D_i，各取满足 (DD3) 的本原有理不可约 C_i 过 A^{D_i}，e_i=deg C_i,h_i=h₀(C_i)。L=(D₁,D₂)，t_i=D_i/L，a_i=t_i e_i,B_i=h_i+2a_i，a₁ B₂+a₂ B₁<L。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P409、843。
Proof location (section numbers of this report): DEGREE_DESCENT.md §§3、7
Most fragile step: 映射 S_{t_i}(C_*)→S_{t_i}(C_j) 取 t_j 次幂，在 t_i 与 t_j 互素时单射。
Numerical checks done (what, code location, result): code/degree_descent.py 84 像、33 个非平凡核、252 范数、105 公因子、210 单射。
What this does NOT show: 未证明带小高度的曲线普遍存在。
Inputs still missing for the target: 按相近次数使交叉项够小。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在指数平面计数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-845
Lane / sub-task / target: A / 全次数上界 / D-ARITH
Headline (one sentence): 用互素倍率把能贴近大幂点逐点界的混合周期限制在很小的格子中。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (DD8a) #{D∈𝓑_K:z_D≥K⁻³}≤4·10^8 K² b λ⁻³(η+b/U)²。
Hypotheses / conditions (verbatim): K≥3^16 整数，b=log₃K，D∈[3^K,3^{2K})，z_D=ln P_D/(D ln25)，P_D 为 D_p=D 的 p>5 惰性第一层至 v_p gcd(9^D−1,25^D−1) 之积。 D=3^a5^c，0<λ≤1，η≥0，U≥1000b/λ。F_K 在整数 1 至 3^{2K} 非降为正，对每个此区间的 L,e 及 e 次本原有理不可约 C，C(A^L)=0 蕴含 L≤F_K(e)(1+h₀(C))，A=(9,25)。𝓑_K 要求 (DD8) 的任意一个见证。 见证为 m 正整数、非零整式 P、ρ≥3^U，deg P≤mρ，ord_{A^D}P≥m，H≥1+h₀(P)/m，ρ^{1+λ}(H+ρ)<D，F_K(⌈4ρ⌉)H<Dρ^η。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P402、432、842–844。
Proof location (section numbers of this report): DEGREE_DESCENT.md §§4、7
Most fragile step: 要分次数区间，下降后的高度必须覆盖加法常数。
Numerical checks done (what, code location, result): code/degree_descent.py 17725 档尺度、70900 个端点。
What this does NOT show: 只数有见证且 z_D 不小的周期。
Inputs still missing for the target: Σ z_D 的有效价格。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 合并 P457。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-846
Lane / sub-task / target: A / 例外集质量 / D-ARITH
Headline (one sentence): 损失大幂点改进的周期所对应的全部惰性素数有可求和的 1/D_p 费用。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (DD9) 及 (DD10)，K=2^j，U=1000b³/λ，η=b^{-2} 时从 J≥26 起总价≤36·4^{-J}+10^10 λ^{-3/2}/√(J−1)。
Hypotheses / conditions (verbatim): K≥3^16 整数，b=log₃K，D∈[3^K,3^{2K})，z_D=ln P_D/(D ln25)，P_D 为 D_p=D 的 p>5 惰性第一层至 v_p gcd(9^D−1,25^D−1) 之积。 D=3^a5^c，0<λ≤1，η≥0，U≥1000b/λ。F_K 在整数 1 至 3^{2K} 非降为正，对每个此区间的 L,e 及 e 次本原有理不可约 C，C(A^L)=0 蕴含 L≤F_K(e)(1+h₀(C))，A=(9,25)。𝓑_K 要求 (DD8) 的任意一个见证。 见证逐字同 P845。(DD10) 用 §4 的两项 min。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P457、845。
Proof location (section numbers of this report): DEGREE_DESCENT.md §§5、7
Most fragile step: 用准确共同阶且按同一周期只计一次，投影约数 1。
Numerical checks done (what, code location, result): code/degree_descent.py 四个实际小窗、尾常数及 P845 的端点。
What this does NOT show: 没有把 1/D_p 当作所有素数的端到端二阶费用。
Inputs still missing for the target: 其余周期的有效输入。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 将非例外周期的界代回 PM5。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-847
Lane / sub-task / target: A / 加强大幂点指数 / D-ARITH
Headline (one sentence): 在可求和的例外集之外，真幂点的统一次数指数从 48/17 改进到 48/17−1/b²。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (DD11) 例外 1/D_p 尾价及 (DD12) D≤10^60 K³ρ^{48/17−1/b²}H，全 ρ≥1；(DD13) 给扭点强制重数。
Hypotheses / conditions (verbatim): K≥3^16 整数，b=log₃K，D∈[3^K,3^{2K})，z_D=ln P_D/(D ln25)，P_D 为 D_p=D 的 p>5 惰性第一层至 v_p gcd(9^D−1,25^D−1) 之积。 K=2^j，j≥72，λ=1/2，U=b³，η=1/b²，F_K(e)=10^57 K² e^{48/17}，D=3^a5^c 在 (DD8) 的 𝓑_K 外。m 正整数，P 非零整式，deg P≤mρ，ord_{A^D}P≥m，H≥1+h₀(P)/m。(DD13) 另用 P840 的全部前提及 L=D。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P839–840、842、845–846。
Proof location (section numbers of this report): DEGREE_DESCENT.md §§6–7
Most fragile step: 同时覆盖小 ρ 和任意 m，取幂中分母 b' 与 log₃K 分开。
Numerical checks done (what, code location, result): code/degree_descent.py 54 组逆幂端点和 P845–846 的数值。
What this does NOT show: 小 ρ 可比 PM6 更弱，未得 T。
Inputs still missing for the target: 构造原点重数足够低的解或更强的真点高度界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 查 Mahler 判别式能否去掉 ρ²。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-848
Lane / sub-task / target: A / Mahler 判别式 / D-ARITH
Headline (one sentence): 真幂点的奇性和两条不同曲线的共同消失均可直接按 Mahler 对数计价。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (MB1)–(MB3)，t(t−1)D ln9≤e ln e+(2e−1)h；双曲线 2D ln9≤E ln E+2E(h₁+h₂)。
Hypotheses / conditions (verbatim): (MB1) 对关于 Y 次数 n≥1 的整式，在 Q(X) 上无重根。D 正整数，(MB2) C 有理不可约、总次 e、过 A^D 阶 t≥2，h=h₀(C)。(MB3) 互不相伴的两个有理不可约整式都过 A^D，E 是总次之和，A=(9,25)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P402、837。
Proof location (section numbers of this report): MAHLER_BRANCH.md §§1、4
Most fragile step: 特化后首项消失时要保留首项所含的幂。
Numerical checks done (what, code location, result): code/mahler_branch.py 837 个一元式，48 个奇点含 24 个降次，60 个双曲线例。
What this does NOT show: 不同次数悬殊时右端可能很大。
Inputs still missing for the target: 高重的统一界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 结合带重数筛选。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-849
Lane / sub-task / target: A / 降低光滑门槛 / D-ARITH
Headline (one sentence): 统一过点因子所需的次数平方可换成次数乘对数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): D>1000ρT 时 P842 的唯一性、绝对不可约、支撑及 C^{⌈m/2⌉}|P 都成立。
Hypotheses / conditions (verbatim): A=(9,25)，D,m 正整数，ρ≥1，P 是非零整数多项式，deg P≤mρ，ord_{A^D}P≥m，H≥1+h₀(P)/m，T=H+ln(8ρ)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P409、842、848。
Proof location (section numbers of this report): MAHLER_BRANCH.md §§2、4
Most fragile step: 任意 t 下 ln(e)/t 仍可用 ln(8ρ)。
Numerical checks done (what, code location, result): code/mahler_branch.py 448 组常数。
What this does NOT show: 未把 P408 的平移代价换成对数。
Inputs still missing for the target: 利用低高度整倍式。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 与逆幂截断交叉消元。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-850
Lane / sub-task / target: A / 大 gcd 与低关系 / D-ARITH
Headline (one sentence): 在任意真点重数上排除一段过大的次数高度比。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (MB6) e≤10^11 v³ T，D≤10^88 v^{144/17} T^{48/17}H ln^{32/17}(2D)。
Hypotheses / conditions (verbatim): A=(9,25)，D,m 正整数，ρ≥1，P 是非零整数多项式，deg P≤mρ，ord_{A^D}P≥m，H≥1+h₀(P)/m，T=H+ln(8ρ)。 v 正整数，ln gcd(9^D−1,25^D−1)≥D/v，D>10^17 v³ρT max(1,ρ/T)^{2/3}(1+ln⁺(ρ/T))。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P402、411、432、848–849。
Proof location (section numbers of this report): MAHLER_BRANCH.md §§3–4
Most fragile step: 从小 Mahler 量因子取的是它的整倍式，阶上界不能改成该因子本身的下界。
Numerical checks done (what, code location, result): code/mahler_branch.py 92 组第二曲线检查及 P848–849 程序。
What this does NOT show: 尚未在所需范围内构造出这种关系。
Inputs still missing for the target: 一般低曲线或大 gcd 的独立输入。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 利用支撑格改善 P402。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-851
Lane / sub-task / target: A / 支撑间隙 / D-ARITH
Headline (one sentence): 用各权层的阶和细格内步长，把最高权面法的有效起点降到一次乘高度和对数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): s/r|g，(SG2) 有 1≤deg R≤e/(rk)，h₀(R)≤H−1，|R((9^k/25^u)^{rD})|≤exp(−Dg/k)，D≤exp(a₀)k^μH/r。
Hypotheses / conditions (verbatim): a₀≥0，μ≥1，对 k≥u≥1 整数有 |k ln9−u ln25|>exp(−a₀)k^{-μ}。无条件可取 a₀=1010，μ=34350/2191。 C 为次数 e 的二元整式，支撑差生成秩二格 Γ，s=[ℤ²:Γ]，D 正整数，C(9^D,25^D)=0，H=1+h₀(C)。1≤u≤k≤2e 互素，|k ln9/ln25−u|≤1/(2e)，r=ord_Γ(k,−u)，g 是 ui+kj 的顶部正间隔。 D>100e(H+ln(2e))。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P395–396、402。
Proof location (section numbers of this report): SUPPORT_GAP.md §§1、6
Most fragile step: 每层先按 W 的次数取 Mahler 界，再用 rk 的步长取系数和。
Numerical checks done (what, code location, result): code/support_gap.py 1605 支撑、5829 权层、1347 个全旋转、1308 个低层项、264 个真零。
What this does NOT show: 没有假定真实支撑格一定稀疏。
Inputs still missing for the target: 把间隙转成有效高度界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 去除插值行列式大小限制。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-852
Lane / sub-task / target: A / 支撑指数 / D-ARITH
Headline (one sentence): 大幂点上消失的代价随支撑格指数增大而降低。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (SG4) 以 δ=μ/(1+μ)，J_e=1+ln e，C₀=10^22 exp(a₀/(1+μ))，D≤max(10^20 e H J_e,C₀ e^{3δ}H J_e^{2δ}/(g^δ r^{1+2δ}))。
Hypotheses / conditions (verbatim): a₀≥0，μ≥1，对 k≥u≥1 整数有 |k ln9−u ln25|>exp(−a₀)k^{-μ}。无条件可取 a₀=1010，μ=34350/2191。 C 为次数 e 的二元整式，支撑差生成秩二格 Γ，s=[ℤ²:Γ]，D 正整数，C(9^D,25^D)=0，H=1+h₀(C)。1≤u≤k≤2e 互素，|k ln9/ln25−u|≤1/(2e)，r=ord_Γ(k,−u)，g 是 ui+kj 的顶部正间隔。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P392、417、851。
Proof location (section numbers of this report): SUPPORT_GAP.md §§2、6
Most fragile step: 即使 N_i≥rD 也只用 4I_i<rD，清分母留 T_i≤5rDJ_i。
Numerical checks done (what, code location, result): code/support_gap.py 180 组参数中 132 组超出旧的 rD 限制。
What this does NOT show: 格指数为一时第二项没有 s 节省。
Inputs still missing for the target: 比较多个周期。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把旋转约束转给下降分量。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-853
Lane / sub-task / target: A / 无素数输入的下降 / D-ARITH
Headline (one sentence): 两个接近逐点界的周期即便没有大 gcd 假设也只能相差小倍率。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 两个见证若 R≤log₃ρ_i<5R/4 且 t_i=D_i/(D₁,D₂)≤3^{3R/100}，则 t_i≤3^{10ηR}。
Hypotheses / conditions (verbatim): a₀≥0，μ≥1，对 k≥u≥1 整数有 |k ln9−u ln25|>exp(−a₀)k^{-μ}。无条件可取 a₀=1010，μ=34350/2191。 δ=μ/(1+μ)，β=3δ，C₀=10^22 exp(a₀/(1+μ))，0<η≤1/100。D 正整数，有见证指存在 m 正整数，ρ,H≥1，非零整式 P 满足 deg P≤mρ、ord_{(9^D,25^D)}P≥m、1+h₀(P)/m≤H，D>10^8 C₀ρ^{β−η}H(1+lnρ)²。 两个 D_i 都有见证，R>0。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P409、844、848–849、852。
Proof location (section numbers of this report): SUPPORT_GAP.md §§3、6
Most fragile step: 初始因子只在 DD2 的界内唯一，共同分量的旋转受另一周期控制。
Numerical checks done (what, code location, result): code/support_gap.py 五种 μ 的指数和分格检查，code/degree_descent.py 的互素倍率测试。
What this does NOT show: 不说明这些周期都在例外集内。
Inputs still missing for the target: 按 D 的指数对计数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 直接细分平面。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-854
Lane / sub-task / target: A / 全部双素数周期 / D-ARITH
Headline (one sentence): 在全部仅含 3、5 的周期上，可先不计素数而限制违反改进界的周期数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (SG9) 有 (SG6) 见证的周期数≤10^8 K² b η²。
Hypotheses / conditions (verbatim): a₀≥0，μ≥1，对 k≥u≥1 整数有 |k ln9−u ln25|>exp(−a₀)k^{-μ}。无条件可取 a₀=1010，μ=34350/2191。 δ=μ/(1+μ)，β=3δ，C₀=10^22 exp(a₀/(1+μ))，0<η≤1/100。D 正整数，有见证指存在 m 正整数，ρ,H≥1，非零整式 P 满足 deg P≤mρ、ord_{(9^D,25^D)}P≥m、1+h₀(P)/m≤H，D>10^8 C₀ρ^{β−η}H(1+lnρ)²。 K≥3^16 整数，b=log₃K，D=3^a5^c∈[3^K,3^{2K})，a,c 非负整数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P853。
Proof location (section numbers of this report): SUPPORT_GAP.md §§4、6
Most fragile step: 不用小质量门槛，先由估计自身强制 ηR>1。
Numerical checks done (what, code location, result): code/support_gap.py 11775 个分格端点。
What this does NOT show: 未限制没有见证的周期数。
Inputs still missing for the target: 例外集的权重。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 合并 P457。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-855
Lane / sub-task / target: A / 改善真实权 / D-ARITH
Headline (one sentence): 双素数支撑上任一固定对数输入的真点次数指数可在可求和的例外集外继续减小。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (SG10) 例外 z_D 之和≤1.3·10^8 K√b η，(SG11) η=b^{-2} 在 K=2^j,j≥J≥26 时例外 1/D_p 尾价≤3·10^9/√(J−1)。其余全部次数、重数满足 (SG12)。
Hypotheses / conditions (verbatim): a₀≥0，μ≥1，对 k≥u≥1 整数有 |k ln9−u ln25|>exp(−a₀)k^{-μ}。无条件可取 a₀=1010，μ=34350/2191。 δ=μ/(1+μ)，β=3δ，C₀=10^22 exp(a₀/(1+μ))，0<η≤1/100。D 正整数，有见证指存在 m 正整数，ρ,H≥1，非零整式 P 满足 deg P≤mρ、ord_{(9^D,25^D)}P≥m、1+h₀(P)/m≤H，D>10^8 C₀ρ^{β−η}H(1+lnρ)²。 K≥3^16 整数，b=log₃K，D=3^a5^c∈[3^K,3^{2K})，a,c 非负整数，z_D 如 P843 取全积。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P457、854。
Proof location (section numbers of this report): SUPPORT_GAP.md §§5–6
Most fragile step: 扣除以逐字写出的 μ 为准，旧 μ 取整带来的变化不算作额外改进。
Numerical checks done (what, code location, result): code/support_gap.py 尾常数、分格端点和原生平方和的 P457 检查。
What this does NOT show: 没有得到全部周期的尾价或有序 pair 的费用。
Inputs still missing for the target: 真点近零的其它来源，尤其是 k 居中的最高权面。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 试用两加一乘的三变量插值。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-856
Lane / sub-task / target: A / 两加一乘 / D-ARITH
Headline (one sentence): 有限集上线性投影足够分散时，三重和集上两加一乘的插值行满秩。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 在 E+E+E 上 X^iY^jZ^s，i,j<T,s<U 的 T²U 行线性独立。
Hypotheses / conditions (verbatim): T≥U≥1 整数，E⊂ℂ²×ℂ* 有限，|E|>27T²U，前两坐标对互异、末坐标模互异，前两坐标的每个非零复线性形式取值数>2T。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P802。
Proof location (section numbers of this report): THREE_LOG_ROWS.md §§1、4
Most fragile step: 先平移使单位元属于 E，重复分量时必须排除整条加法直线。
Numerical checks done (what, code location, result): code/three_log_rows.py 64 满秩、64 平移、23808 投影、81 组权。
What this does NOT show: 没有把足够多点当成满秩的唯一条件。
Inputs still missing for the target: 把真幂点嵌入。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对近根构造低秩 Taylor 截断。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-857
Lane / sub-task / target: A / 近根距离 / D-ARITH
Headline (one sentence): 分开两个固定底数后，近根距离界只在对数内付分母 k。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (TL3) c=9^k/25^u，每根 α 都有 |α−c^L|>exp(−M)，ln|P(c^L)|≥−2M，M≤2·10^41 n⁴ H B²。
Hypotheses / conditions (verbatim): k,u 互素正整数，1≤u≤k，L 正整数，P 本原有理不可约一元整式，n=deg P≥1，P(0)≠0，H=1+h₀(P)，B=max(60,ln(2Lk/H))，k≥10^8n，L>10^49 k n^4 H B²。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P392、396、417、856。
Proof location (section numbers of this report): THREE_LOG_ROWS.md §§2、4
Most fragile step: 复根的乘子模、X,Y 归一化行的清分母，以及误差展开的列数。
Numerical checks done (what, code location, result): code/three_log_rows.py 32 截断秩，30 整数基改写含 276 负 Y，108 参数。
What this does NOT show: 没有在 k 小于 10^8 n 时保证同一个距离。
Inputs still missing for the target: 对每个权层可用的交叉范围。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用 SG2 及旧的小分母方法。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-858
Lane / sub-task / target: A / 双底近根 / D-ARITH
Headline (one sentence): 在大逼近分母区间，真点的次数代价可从 e³/k 改为 e⁴/k³。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (TL7) D≤H J_e² min(10^22 e³/(g r³ k),10^54 e⁴/(r⁴k³))，J_e=1+ln e，并有 (TL8)。
Hypotheses / conditions (verbatim): a₀≥0，μ≥1，对 k≥u≥1 整数有 |k ln9−u ln25|>exp(−a₀)k^{-μ}。无条件可取 a₀=1010，μ=34350/2191。 C 为次数 e 的二元整式，支撑差生成秩二格 Γ，s=[ℤ²:Γ]，D 正整数，C(9^D,25^D)=0，H=1+h₀(C)。1≤u≤k≤2e 互素，|k ln9/ln25−u|≤1/(2e)，r=ord_Γ(k,−u)，g 是 ui+kj 的顶部正间隔。 D>10^20 e H J_e。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P851–852、857。
Proof location (section numbers of this report): THREE_LOG_ROWS.md §§3–4
Most fragile step: 某个因子没有通过 TL2 的 L 条件时分母只有 r⁵ 而无 g。
Numerical checks done (what, code location, result): code/three_log_rows.py 上述参数和六组指数，code/support_gap.py 同权面检验。
What this does NOT show: 实际 μ 仍超过 5，未改善最坏的统一次数指数。
Inputs still missing for the target: 使小分母段也有效。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 研究更多共同阶上的交叉逼近。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-859
Lane / sub-task / target: A / 最高权面 / D-ARITH
Headline (one sentence): 相邻层投影可相交，双底近根界能完整保留首权距。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): P857 的 L 条件可改为 I≤3L。P858 的第二项分母可再乘 g，(TL8) 分母可再乘 g^{μ/(μ+3)}。
Hypotheses / conditions (verbatim): a₀≥0，μ≥1，对 k≥u≥1 整数有 |k ln9−u ln25|>exp(−a₀)k^{-μ}。无条件可取 a₀=1010，μ=34350/2191。 C 为次数 e 的二元整式，支撑差生成秩二格 Γ，s=[ℤ²:Γ]，D 正整数，C(9^D,25^D)=0，H=1+h₀(C)。1≤u≤k≤2e 互素，|k ln9/ln25−u|≤1/(2e)，r=ord_Γ(k,−u)，g 是 ui+kj 的顶部正间隔。 D>10^20 e H (1+ln e)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P851–858。
Proof location (section numbers of this report): THREE_LOG_ROWS.md §5
Most fragile step: 重叠投影仍需保证每一方向上有大于 2T 个值，且归一化后 V>T。
Numerical checks done (what, code location, result): code/three_log_rows.py 432 个方向含 14 次超过单层上界，72 个参数检查通过。
What this does NOT show: g=r=1 时不改善全局指数。
Inputs still missing for the target: 由共同阶质量强迫低次曲线。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 改查多斜率与真点的插值。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-860
Lane / sub-task / target: A / 稳定子弧并 / D-ARITH
Headline (one sentence): 切取单个非零的支撑陪集使整倍式的单位点重数受全部平移控制。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (GA1) 有非零整倍式 G 仅占一个 Γ 陪集，次数≤3e，对数一范数≤110T，初阶 r 满足 r³ min(s,e/r)≤1.1·10^6 e² T（r=0 取零）。
Hypotheses / conditions (verbatim): C∈ℤ[X,Y] 本原有理不可约，次数 e，支撑差生成秩二子格 Γ，指数 s，T=1+h₀(C)+ln(2e)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P432，P851。
Proof location (section numbers of this report): GROUP_ARCS.md §1
Most fragile step: 各纤维可能互不对齐，截到一整圈时不可重复付面积。
Numerical checks done (what, code location, result): code/support_arcs.py 416 项切分、4138 个平移 jet、371 个弧并均过。
What this does NOT show: 不能断言每个倍式有此界。
Inputs still missing for the target: 与大 gcd 的初阶下界配合。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用逆幂理想比较。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-861
Lane / sub-task / target: A / 稳定子限制 / D-ARITH
Headline (one sentence): 大 gcd 与低高度曲线共存时能反压稳定子大小。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (GA2) e≤20000vM 或 D³S≤10^57 v^6 e^5 T B³，S=min(s,√(e/T))，M=(e²T/S)^(1/3)，B=1+ln(e/T)。
Hypotheses / conditions (verbatim): C∈ℤ[X,Y] 本原有理不可约，次数 e，支撑差生成秩二子格 Γ，指数 s，T=1+h₀(C)+ln(2e)。 e≥T，D,v 正整数，C(9^D,25^D)=0，ln gcd(9^D−1,25^D−1)≥D/v。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P411、848、860。
Proof location (section numbers of this report): GROUP_ARCS.md §2
Most fragile step: 先反设 e>20000vM 以吸收逆幂的 v³rH₁，使用的是完整 gcd。
Numerical checks done (what, code location, result): code/support_arcs.py 128 个重数代价和 72 个常数检查。
What this does NOT show: 无曲线时没有算术质量上界。
Inputs still missing for the target: 多个周期的共同曲线。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 比较 e^5 T/D³ 在同格内的变化。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-862
Lane / sub-task / target: A / 真点例外 / D-ARITH
Headline (one sentence): 小高度且次数接近五次方门槛的见证强制稳定子很小。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (MS2) 唯一曲线 C 有 e≥D^.257、e≤D^.601、h≤4H 和 1≤s≤K^30 Q，Q=e^5(1+h+ln(2e))/D³≤K³D^η。
Hypotheses / conditions (verbatim): K≥3^16 整数，b=log₃ K，0≤η≤.001，3^K≤D<3^{2K}，z_D=ln P_D/(D ln25)≥K^-3，P_D 按 P843。m≥1 整数，ρ,H≥1，0≠P∈ℤ[X,Y]，deg P≤mρ，ord_{A^D}P≥m，1+h₀(P)/m≤H≤D^(.25)，ρ^5 H≤D^{3+η}。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P417、843、849、861。
Proof location (section numbers of this report): MIXED_STRIP.md §1
Most fragile step: 先用 F39 排除 e 接近 T，才能用完整稳定子。
Numerical checks done (what, code location, result): code/mixed_strip.py 五组大参数和 code/support_arcs.py 价格测试。
What this does NOT show: 不保证见证存在。
Inputs still missing for the target: 跨周期限制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 比较两次拉回。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-863
Lane / sub-task / target: A / 相近混合周期 / D-ARITH
Headline (one sentence): 比较两个见证的次数和高度，周期只能位于窄区间。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (MS3) D₁/D₂≤K^90 √(Q₁Q₂^5)≤R³，R=K^35·3^{2ηK}。
Hypotheses / conditions (verbatim): 各 D_i 均满足 K≥3^16 整数，b=log₃ K，0≤η≤.001，3^K≤D<3^{2K}，z_D=ln P_D/(D ln25)≥K^-3，P_D 按 P843。m≥1 整数，ρ,H≥1，0≠P∈ℤ[X,Y]，deg P≤mρ，ord_{A^D}P≥m，1+h₀(P)/m≤H≤D^(.25)，ρ^5 H≤D^{3+η}。 D₁≥D₂，t_i=D_i/gcd(D₁,D₂)≤3^{K/100}。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P409、844、848、849、862。
Proof location (section numbers of this report): MIXED_STRIP.md §2
Most fragile step: 支撑稳定子注入另一曲线；次数次序可能反向，T 比值需保留 u₁。
Numerical checks done (what, code location, result): code/mixed_strip.py 168 个互素幂对、18 则反向、672 个归一比值。
What this does NOT show: 不排除窄区间中大量见证。
Inputs still missing for the target: 与平方和合并。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按一轴固定取格点上界。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-864
Lane / sub-task / target: A / 混合周期一次质量 / D-ARITH
Headline (one sentence): 可求和费用以外，小高度消失式的次数超过 D^(3/5)H^(−1/5) 一个增长因子。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (MS4) 有见证的 3,5 周期数≤10^9K(b+ηK)，所含倒阶和≤2·10^9√(b/K+η)。(MS5) K=2^j、η=b^-4，j≥J≥26 的倒阶和≤2·10^10/(J−1)。
Hypotheses / conditions (verbatim): 每周期存在以下参数 K≥3^16 整数，b=log₃ K，0≤η≤.001，3^K≤D<3^{2K}，z_D=ln P_D/(D ln25)≥K^-3，P_D 按 P843。m≥1 整数，ρ,H≥1，0≠P∈ℤ[X,Y]，deg P≤mρ，ord_{A^D}P≥m，1+h₀(P)/m≤H≤D^(.25)，ρ^5 H≤D^{3+η}。 D=3^a5^c，a,c≥0。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P457、846、862–863。
Proof location (section numbers of this report): MIXED_STRIP.md §3
Most fragile step: 除去的只是有见证且 z_D 大的周期，倒阶和不代替 (9)。
Numerical checks done (what, code location, result): code/mixed_strip.py 4652 格、675 个倍增段检查，P457 的原生幂平方和。
What this does NOT show: 缺少低高度曲线时未控一次质量，更没有给 T。
Inputs still missing for the target: 让一条曲线作用到其它周期上。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用全部 μ_t² 的整数截断把倍数周期联立。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-865
Lane / sub-task / target: A / 多周期共同精度 / D-ARITH
Headline (one sentence): 轨道的消失初阶 r 把精度 s 所需维数降到每点最多 rs，且整数解可同时控制高度。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (OD2) 有非零整式 P，deg P<e，ln‖P‖₁≤3J+500∑d s²β/e²，∏ q_O^s | P(A^L)。
Hypotheses / conditions (verbatim): L≥1、e≥2 整数，A=(9,25)，J=1+ln(2e)。任意有限个不同本原轨道 (ξ^a,ξ^b)，ord ξ=t≥1，gcd(a,b,t)=1，d=φ(t)。整数 q_O>1 两两互素，各 p^ν∥q_O 处有 z^t=1、A^L=(z^a,z^b) mod p^ν，ord_p z=t。W=ln q_O/(dL)。各 O 有非零整式 G(A^L)=0，deg G≤B，ln‖G‖₁≤110T，B≥e，T≥J。r=轨道初阶，β=T+r(1+ln(B/r))，r=0 作 β=T。d≤e²，各 s=s_O≥1 整数，n_j=j(j+1)/2，∑d(n_s−n_{max(s−r,0)})≤e²/4。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): SHIFT_SPACE.md §2.1、P455。
Proof location (section numbers of this report): ORBIT_DRAWER.md §1.1–1.3
Most fragile step: 每个 H_O 只保留独立整数列。全部列的权积抵消行权积，避免清分母。
Numerical checks done (what, code location, result): code/orbit_drawer.py 254 表、4050 行、2080 核值，含 177 个素数幂算例，PASS。
What this does NOT show: P(A^L) 可能为零。
Inputs still missing for the target: 抽屉与低次消失式排除的兼容区间。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 非零时优化每个精度。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-866
Lane / sub-task / target: A / 多周期共同精度 / D-ARITH
Headline (one sentence): 没有低次短关系时可以一次控制过线的全部轨道。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (OD4) r=0 则 W≤110T/L。对 t≤e²、r≥1、W>max(10^4r/e,3·10^6β/(eH)) 的轨道，∑d W²/β<10^7/H。
Hypotheses / conditions (verbatim): L≥1、e≥2 整数，A=(9,25)，J=1+ln(2e)。任意有限个不同本原轨道 (ξ^a,ξ^b)，ord ξ=t≥1，gcd(a,b,t)=1，d=φ(t)。整数 q_O>1 两两互素，各 p^ν∥q_O 处有 z^t=1、A^L=(z^a,z^b) mod p^ν，ord_p z=t。W=ln q_O/(dL)。各 O 有非零整式 G(A^L)=0，deg G≤B，ln‖G‖₁≤110T，B≥e，T≥J。r=轨道初阶，β=T+r(1+ln(B/r))，r=0 作 β=T。1000J≤H≤L，没有 deg<e、ln‖·‖₁≤H 的非零整式在 A^L 消失。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P865。
Proof location (section numbers of this report): ORBIT_DRAWER.md §2
Most fragile step: 单项过大不能用前缀总量上界，改用 dW≤6√t。
Numerical checks done (what, code location, result): code/orbit_drawer.py 11655 短差、75 前缀（18 个越双线的单项），PASS。
What this does NOT show: 未控线下方向。
Inputs still missing for the target: 独立给 H 的下界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 取过真点的不可约因子。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-867
Lane / sub-task / target: A / 多周期共同精度 / D-ARITH
Headline (one sentence): 一条小曲线可约束全部倍数周期的高质量方向，门槛只用初阶和次数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (OD5) 存在非零整数倍式 G，deg G≤3e，ln‖G‖₁≤110T。各轨道以 G 的初阶 r 计。r=0 则 W≤110T/L。对 t≤e²、r≥1、W>10^4r/e 的轨道，∑ dW²/(T+r(1+ln(3e/r)))<10^8e/L。
Hypotheses / conditions (verbatim): L≥1、e≥2 整数，A=(9,25)，J=1+ln(2e)。任意有限个不同本原轨道 (ξ^a,ξ^b)，ord ξ=t≥1，gcd(a,b,t)=1，d=φ(t)。整数 q_O>1 两两互素，各 p^ν∥q_O 处有 z^t=1、A^L=(z^a,z^b) mod p^ν，ord_p z=t。W=ln q_O/(dL)。C 是经过 A^L 的本原有理不可约整式，次数 e，T=J+h₀(C)，L≥10^4 eT。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P432、848、866。
Proof location (section numbers of this report): ORBIT_DRAWER.md §3
Most fragile step: 先保证割线 H=L/(10e) 上无更低次消失式，再吸收第二门槛。
Numerical checks done (what, code location, result): code/orbit_drawer.py 75 组以 H=L/(10e) 检查取整和高度代价。
What this does NOT show: 没有保证曲线一定存在。
Inputs still missing for the target: 初阶在 μ_t² 的平均。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把扭点弧积分与整除合并。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-868
Lane / sub-task / target: A / 混合周期相对阶 / D-ARITH
Headline (one sentence): 在整个 t 次扭点网格只需一个含截断的三次均值。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (GM1) m_t=∑_{θ∈μ_t²}ord_θ G，x=tT/e，m_t/(te)≤104x^(1/3)+110x。
Hypotheses / conditions (verbatim): G 非零整式，deg G≤3e，e≥2，ln‖G‖₁≤110T，T≥1，t≥1 整数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P402、432、860。
Proof location (section numbers of this report): GRID_MULTIPLES.md §1
Most fragile step: 各小弧需截断至 1/t，超过截断精度的只付一次均值。
Numerical checks done (what, code location, result): code/grid_multiples.py 80 网格、408070 点，12 个触发截断。
What this does NOT show: tT>e 没有次线性改进。
Inputs still missing for the target: 同一高质量方向平方和。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用轨道联合界。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-869
Lane / sub-task / target: A / 混合周期相对阶 / D-ARITH
Headline (one sentence): 所有准确相对阶的质量共享一个按 t^(2/3) 收费的平方和。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (GM2) ∑_{1≤t≤e/T} t^(2/3)(Z_t−3·10^6(tT/e)^(1/3))_+²≤5·10^10J e^(5/3)T^(1/3)/L。任一单项可改用 Z′_t。Z′_t≥1/v ⇒ t≤10^17 v³ J^(3/2)√Q 或 t>e/((6·10^6v)^3 T)。
Hypotheses / conditions (verbatim): L≥1、e≥2 整数，A=(9,25)，J=1+ln(2e)，v≥1。C 是经过 A^L 的本原有理不可约整式，次数 e，T=J+h₀(C)，L≥10^4 eT。g(n)=gcd(9^n−1,25^n−1)，R_t 为 g(tL) 中 ord_p(A^L)=t 的全部素数幂之积，Z_t=ln R_t/(tL)，Z′_t=ln(∏_{f|t}R_f)/(tL)，Q=e^5 T/L³。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P867–868。
Proof location (section numbers of this report): GRID_MULTIPLES.md §2.1–2.2
Most fragile step: 不同 t 的全部约数面板会重复使用同一素数，求和只认准确相对阶。
Numerical checks done (what, code location, result): code/grid_multiples.py 300 次提升，40 处有额外赋值，62 次 Cauchy。
What this does NOT show: 没有控制 t 大于第二界后的全部费用。
Inputs still missing for the target: 连接中心周期的见证。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 以 t/u 表示任意相邻周期。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-870
Lane / sub-task / target: A / 混合周期相对阶 / D-ARITH
Headline (one sentence): 一个见证就能排除相邻整段周期同时有大原生质量，无须第二个见证。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (GM5) 任意 M≥1 整数，u=D/(D,M)，t=M/(D,M)。若 K^16 u³ 3^(ηK)≤t 且 tu³≤3^(.29K)，则 z_M<K^-3。
Hypotheses / conditions (verbatim): K≥3^16 整数，b=log₃ K，0≤η≤.001，3^K≤D<3^{2K}，z_D=ln P_D/(D ln25)≥K^-3，P_D 按 P843。m≥1 整数，ρ,H≥1，0≠P∈ℤ[X,Y]，deg P≤mρ，ord_{A^D}P≥m，1+h₀(P)/m≤H≤D^(.25)，ρ^5 H≤D^{3+η}。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P843、862、869。
Proof location (section numbers of this report): GRID_MULTIPLES.md §3
Most fragile step: ord_p(A^D)=t，把 P_M 送到 R_t 后的归一化损失是 u。
Numerical checks done (what, code location, result): code/grid_multiples.py 285 组归位、550 个分解、4 个起点。
What this does NOT show: 中心没有见证时未给排除区间。
Inputs still missing for the target: 一般有大 gcd 周期的曲线来源。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 研究多高度抽屉的初阶损失。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-871
Lane / sub-task / target: A / 真点高度与支撑 / D-ARITH
Headline (one sentence): 指定低位投影时，完整整数倍式的高度可用方盒总体积和剩余秩控制。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (PG1) 存在 G=fQ 整式，在 J 为零且在 S 非零，ln‖G‖₁≤2ln(2r+1)+100r²T/D。
Hypotheses / conditions (verbatim): f 有理不可约整式，次数 d≥1，非坐标因子。T=1+ln(2d)+h₀(f)，整数 r≥d。Q 双次数≤r。J,S 为输出坐标集，J 处为零的倍式向 S 的有理投影秩≥D>0。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P432。
Proof location (section numbers of this report): PROJECTIVE_GRAM.md §1.1–1.2
Most fragile step: 先在完整格置坐标为零，再选足够多的核上坐标使投影单射。
Numerical checks done (what, code location, result): code/projective_gram.py 90 个嵌入、60 个截断、1212 维去核，PASS。
What this does NOT show: 没有给普通变量平移时体积不增。
Inputs still missing for the target: 同时约束所有支撑方向。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把低端和高端放入乘积公式。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-872
Lane / sub-task / target: A / 真点高度与支撑 / D-ARITH
Headline (one sentence): P416 的射影误差改为由 Mahler 量决定，对实权全区间一致。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (PG2) 对全部排列和 t∈[0,1]，P416 的 Λij−ρij 在 [−138E,128E]。
Hypotheses / conditions (verbatim): A 为三坐标非零的本原整数向量，H=ln‖A‖∞>0。F 为 d≥1 次有理不可约齐次整式，F(A)=0。T=1+ln(2d)+h₀(F)，E=√(dT/H)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P402、416、871。
Proof location (section numbers of this report): PROJECTIVE_GRAM.md §2.1–2.3
Most fragile step: 当第三坐标归一且两轴确有衰减时，实处也需要被删项的高度。消元按根界付一个 Mahler 量。
Numerical checks done (what, code location, result): code/projective_gram.py 30 个起点常数，code/projective_curve.py 2496 个格点计数、2868 个秩差、12096 个恒等和宽度样本。
What this does NOT show: 平移后的 Mahler 量不自动小。
Inputs still missing for the target: 处理真点的额外整除。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 先限制未平移的 Newton 多边形。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-873
Lane / sub-task / target: A / 真点高度与支撑 / D-ARITH
Headline (one sentence): 真点小曲线的 Newton 多边形在明示距离内双侧逼近一个固定斜率三角形。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (PG4) 在第三坐标去齐次，Newton 多边形与顶点 (0,0),(d,0),(0,d ln9/ln25) 的三角形的无穷范数 Hausdorff 距离≤500dE。
Hypotheses / conditions (verbatim): A 为三坐标非零的本原整数向量，H=ln‖A‖∞>0。F 为 d≥1 次有理不可约齐次整式，F(A)=0。T=1+ln(2d)+h₀(F)，E=√(dT/H)。A=(9^L,25^L,1)，整数 L≥1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P872。
Proof location (section numbers of this report): PROJECTIVE_GRAM.md §3
Most fragile step: 分别检查上下边和靠近三个顶点的项，不能只证明单向包含。
Numerical checks done (what, code location, result): code/projective_curve.py 的支撑恒等式及 code/projective_gram.py 的常数测试。
What this does NOT show: 没有推出单位点的重数比 (G1) 低。
Inputs still missing for the target: 高初阶形状的实际限制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 测试三角形支撑的高度反例。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-874
Lane / sub-task / target: A / 小曲线初阶的极限 / D-ARITH
Headline (one sentence): 不可约、原点支撑三角形和光滑真点同时成立时，若不要求大 L/dT 则初阶指数 1/3 仍不可降。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): (FT1) 有绝对不可约 C，三角形截距 d,f 互素，100nM≤d<200nM，|f−d ln9/ln25|<1。T=1+h₀(C)+ln(2d)≤20U，单位点阶 M，C(A^L)=0，C_X(A^L)≠0。
Hypotheses / conditions (verbatim): 任意奇整数 n≥3，M=(n+1)^4，U=(n+1)²ln(n+1)，整数 1≤L≤U。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P402 的 Mahler 积分，比较 P432、873。
Proof location (section numbers of this report): FEJER_TRIANGLE.md §1
Most fragile step: 三个 Laurent 簇须在外移后落入同一三角形。共同乘积 B 把每个 Fourier 实和向下的偏差限制到 (n+1)²。
Numerical checks done (what, code location, result): code/fejer_triangle.py 24 个支撑、12 个卷积、20 个初式，PASS。
What this does NOT show: 没有大指数或大 gcd 的反例。
Inputs still missing for the target: 真点与次数的相对高度。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 反查饱和乘法列的高度。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-875
Lane / sub-task / target: A / 小曲线初阶的极限 / D-ARITH
Headline (one sentence): 同一组三角形中存在一件使每个倍式的截断乘法列即使饱和也昂贵。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): (FT2) 可选 (FT1) 的 C，使任一非零整数倍式 G，r=ord₁ G、s≥2r 时，乘 G(1+U,1+V) mod (U,V)^s 的像饱和后对数体积≥s² M ln n/16。
Hypotheses / conditions (verbatim): 任意奇整数 n≥3，M=(n+1)^4，U=(n+1)²ln(n+1)，整数 1≤L≤U。ln n≥100，s 整数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P874、P402。
Proof location (section numbers of this report): FEJER_TRIANGLE.md §2
Most fragile step: 层上的初式内容可很大，先用十个系数选择压低共同内容。对每个 p 可换不同子式，跨层无需内容整除。
Numerical checks done (what, code location, result): code/fejer_triangle.py 90 个内容配对、24 个体积和 96 个子式，PASS。
What this does NOT show: 未排除利用实际精度模数的相对行列式。
Inputs still missing for the target: 真点导数和相对投影价格。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 从不饱和的绝对体积转向真点导数与方向。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-876
Lane / sub-task / target: A / 真点割线与三处 / D-ARITH
Headline (one sentence): 即使各处分别用全部线性方程取单列最优盒，也须保留一个满阶子式的各处总价。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (SPV2) 若用 §1 操作 1–2 排除全部非零整数核向量，初值 Ψ≥R_S。其它超额收紧总量 D 可加在左边。
Hypotheses / conditions (verbatim): M 为 m×n 满行秩有理矩阵，S 为含实处的有限处集，有限处 |p|_p=p^−1，h_{v,i} 实数、在有限处为 ln p 的整倍数。P_v 为各基 ln|Δ_B|_v+∑_{i∈B}h_{v,i} 的最大值。Ψ=∑_v(P_v−∑_i h_{v,i})，R_S=min_B∑_v ln|Δ_B|_v。仅在各完备域对 |x_i|_v≤exp(h_{v,i}), Mx=0 逐列收紧，删去必选列和各处对数上界和为负的坐标。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 乘积公式与换基，本文自证。
Proof location (section numbers of this report): SECANT_PIVOTS.md §1.1–1.2
Most fragile step: 一个可达的当地解约束最大收紧量。必选列保留为必选，直到其余皆删完。
Numerical checks done (what, code location, result): code/secant_pivots.py 270 处真实行界，210 个整数模型，1410 次收紧、760 次删除。
What this does NOT show: 不包括整数同余类的细分。
Inputs still missing for the target: 该保留项在真实底数上多大。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把势能代入格高度。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-877
Lane / sub-task / target: A / 真点割线与三处 / D-ARITH
Headline (one sentence): 缩放的整核体积与多处势能只差已知的子式内容和组合误差。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (SPV3) Ψ−ln g_*≤ln covol(diag(exp(−h_i))Λ)≤Ψ−ln g_*+ln binom(n,m)/2，Λ=ker M∩ℤ^n，g_* 为满阶子式 gcd 去掉 S 中素因子。
Hypotheses / conditions (verbatim): M 为 m×n 满行秩有理矩阵，S 为含实处的有限处集，有限处 |p|_p=p^−1，h_{v,i} 实数、在有限处为 ln p 的整倍数。P_v 为各基 ln|Δ_B|_v+∑_{i∈B}h_{v,i} 的最大值。Ψ=∑_v(P_v−∑_i h_{v,i})，R_S=min_B∑_v ln|Δ_B|_v。M 整数，h_∞,i=h_i，各有限处 h_{v,i}=0。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P876、互补子式的整格证明。
Proof location (section numbers of this report): SECANT_PIVOTS.md §2
Most fragile step: 分母取全体满阶子式的 gcd。
Numerical checks done (what, code location, result): code/secant_pivots.py 真实矩阵逐子式核实有限处赋值和内容下限，§2 的通用 Gram 恒等式用证明。
What this does NOT show: 体积≥1 仍可能有短向量。
Inputs still missing for the target: 要有独立于 q 的真实下界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用齐次行列式读三个端点。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-878
Lane / sub-task / target: A / 真点割线与三处 / D-ARITH
Headline (one sentence): 割线能省下 q 的三角数次方，但逐处逐列的反证至少留下约同次数的 9^L。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): (SPV6) q^r|g_* 且 R_S≥r ln a−(2r+1)ln2−2ln N−r ln(5L)。奇 L≥3 可删末项。故仅用 q^r 和 (SPV3) 衔接 (SPV2) 时要有相应价格。
Hypotheses / conditions (verbatim): 正整数 L，a=9^L，b=25^L，q=gcd(a−1,b−1)，S={∞,3,5}。M 的列指标为任意不同的非负 (i,j)，i+j≤D，整数 D≥1。行 0≤t<m 取 [Z^t](a+(a−1)Z)^i(b+(b−1)Z)^j，m≥2，满行秩。r=binom(m,2)，N=m!D^r。a≥4^(r+2)N²。方法限 P876。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P876–877。
Proof location (section numbers of this report): SECANT_PIVOTS.md §3
Most fragile step: 3 处还要保留 V=(b−1)/b 的赋值，5 处同样有 U 的损失。
Numerical checks done (what, code location, result): code/secant_pivots.py 1414 件非零形式子式，852 件达到高度条件，404 件 L 偶数。
What this does NOT show: 没有否定用跨处整向量信息或其它选基求 T。
Inputs still missing for the target: 放宽 m 和支撑，或使用额外局部信息。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用端点相邻系数比替代总高度。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-879
Lane / sub-task / target: A / 割线端点 / D-ARITH
Headline (one sentence): 三个端点的首项都由列按序贪心选出的一个基单独给出，后项可按改动距离定价。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (SE1)–(SE3)。每端首阶 u₀，距离 ℓ≥1 的每个非零子式项相对首项在任一处至多 R^(u₀+3mℓ)，a≥R^(2u₀+10m) 且 0<|z|≤1/a 时有限处首项占优，实处保留 1/4。
Hypotheses / conditions (verbatim): 正整数 L，a=9^L，b=25^L，q=gcd(a−1,b−1)，S={∞,3,5}。M 的列指标为任意不同的非负 (i,j)，i+j≤D，整数 D≥1。行 0≤t<m 取 [Z^t](a+(a−1)Z)^i(b+(b−1)Z)^j，m≥2，满行秩。r=binom(m,2)，N=m!D^r。 F 为形式子式，R=4(D+m)，u,v,w 为 X,Y,X−Y 在 F 中的重数。 取任意形式非零的子式。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P878。
Proof location (section numbers of this report): SECANT_EDGES.md §1
Most fragile step: 第三个端点换元有符号，K₀ 最小是对全部秩前缀的判断。
Numerical checks done (what, code location, result): code/secant_edges.py 核 546 个展开、5038 项、4492 个相对系数。
What this does NOT show: 没有把初阶化成单看起点重复的量。
Inputs still missing for the target: 三处的保留项。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按因子分拆并补首阶很大的情形。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-880
Lane / sub-task / target: A / 三处保留项 / D-ARITH
Headline (one sentence): 用首项或用整个线性因子的价格二选一，保留项有效范围可放至 ln a≥20m ln R。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE (toward a covering, or against a method)
Exact statement(s): (SE4)–(SE6)。R_S≥min(r,ln a/(4ln R))·(ln a−ln(10L)−12ln R)。若三个轴上指数分别各异，每个此种子式至少付 r(ln a+ln b−12ln R)。
Hypotheses / conditions (verbatim): 正整数 L，a=9^L，b=25^L，q=gcd(a−1,b−1)，S={∞,3,5}。M 的列指标为任意不同的非负 (i,j)，i+j≤D，整数 D≥1。行 0≤t<m 取 [Z^t](a+(a−1)Z)^i(b+(b−1)Z)^j，m≥2，满行秩。r=binom(m,2)，N=m!D^r。 F 为形式子式，R=4(D+m)，u,v,w 为 X,Y,X−Y 在 F 中的重数。 ln a≥20m ln R。方法限 P876。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P876–879。
Proof location (section numbers of this report): SECANT_EDGES.md §2
Most fragile step: 未满足首项条件时只能保留 min 项，每处先去掉坐标幂。
Numerical checks done (what, code location, result): code/secant_edges.py 核 182 件真值、6 个大 m 样本，补核 P877 的 91 对子式及 9 个体积。
What this does NOT show: 不排除使用同余类、变换基或整性恢复。
Inputs still missing for the target: 越过仅靠逐列界的限制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 改用曲线和割线的局部交数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-881
Lane / sub-task / target: A / 单位点预置初项 / D-ARITH
Headline (one sentence): 在不可约曲线的单位点局部商中，低次代表可在约 2d+sr/d 次找到。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (JL1) l≥2d−2+floor(sr/d) 时 B_l 满行秩。
Hypotheses / conditions (verbatim): C∈ℤ[x,y] 总次 d≥1，原点阶 r≥1，整数 s>r。R_s=ℤ[x,y]/(x,y)^s，I_l=C R_s+ℤ[x,y]_{≤l} 作加法群，B_l 列为 C 乘次数 <s−r 的单项式再截断和次数 ≤l 的单项式，0≤l≤s−1。 C 在有理数上不可约。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 自足，场上齐次维数。
Proof location (section numbers of this report): JET_LIFTING.md §1
Most fragile step: 仿射图内有无穷远交点时，需换一条直线作乘法同构。
Numerical checks done (what, code location, result): code/jet_lifting.py 核 32 条件，13 组早于全截断。
What this does NOT show: 不是整数商的满性。
Inputs still missing for the target: 分母和高度。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用最早可见的单项式处理每个素数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-882
Lane / sub-task / target: A / 幂零局部商提升 / D-ARITH
Headline (one sentence): 用同一整子式同时压低指数与实数解的代价，幂零和整数扭子均可保留。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (JL2) E^(t+1)|[R_s:I_m]，ln E≤Γ−12s，E/σ≤exp Γ。
Hypotheses / conditions (verbatim): C∈ℤ[x,y] 总次 d≥1，原点阶 r≥1，整数 s>r。R_s=ℤ[x,y]/(x,y)^s，I_l=C R_s+ℤ[x,y]_{≤l} 作加法群，B_l 列为 C 乘次数 <s−r 的单项式再截断和次数 ≤l 的单项式，0≤l≤s−1。0≤m≤l，B_m 满行秩，t=l−m，E 为 R_s/I_l 的 exponent，σ 为 B_l 最小行奇异值，Γ=12s+binom(s−r+1,2)ln‖C‖₁/(t+1)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P402 的一元 Mahler 量不等式。对照 P525，另证。
Proof location (section numbers of this report): JET_LIFTING.md §2
Most fragile step: 不同处共用一张子式，复处单位长度与最大模归一化需再付 √N。
Numerical checks done (what, code location, result): code/jet_lifting.py 69 次宽度传递，66 次 E>1，39 个实数提升、15 张完整逆 Gram。
What this does NOT show: 实解和整解不保证同一个。
Inputs still missing for the target: 选择低高度整数陪集代表。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 将初项移到纯轴并按完整素数幂分配。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-883
Lane / sub-task / target: A / 真点有理近似与整数解 / D-ARITH
Headline (one sentence): 预置一段连续零系数可被实际共同因子检测，给整数陪集强制高度下界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (JL5)–(JL6) B_l w=EZ^k 的整数解中低次 F 满足 ln‖F‖₁≥k ln q−lH，实仿射包有一范数 ≤s exp Γ 的点。若整核低次投影的实张成由投影内一范数 ≤R 的元素生成，则 q^k exp(−lH)≤s exp Γ+n_{l+1} R/2。
Hypotheses / conditions (verbatim): C∈ℤ[x,y] 总次 d≥1，原点阶 r≥1，整数 s>r。R_s=ℤ[x,y]/(x,y)^s，I_l=C R_s+ℤ[x,y]_{≤l} 作加法群，B_l 列为 C 乘次数 <s−r 的单项式再截断和次数 ≤l 的单项式，0≤l≤s−1。0≤m≤l，B_m 满行秩，t=l−m，E 为 R_s/I_l 的 exponent，σ 为 B_l 最小行奇异值，Γ=12s+binom(s−r+1,2)ln‖C‖₁/(t+1)。 u=9^L−1,v=25^L−1，L 正整数，C(u,v)=0，H=ln v，q=(u,v)。Z 取 §3 两轴中所分素数幂乘积较大的轴，q_Z 为该乘积，0≤k<s，(s−k)ln q_Z>ln E。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P882。
Proof location (section numbers of this report): JET_LIFTING.md §3
Most fragile step: 按每个 p 赋值最小的轴计费，不能将模 1 的投影当实数小。
Numerical checks done (what, code location, result): code/jet_lifting.py 54 组真值，204 个分轴整除及 55 个指定乘数例。
What this does NOT show: 没有给出所需的整格半径上界。
Inputs still missing for the target: 整性与实数条件的合并或通过其它点排除长基向量。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在邻近指数上反查同一极小空间是否可能保留真点。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-884
Lane / sub-task / target: A / 曲线切片 / D-ARITH
Headline (one sentence): 把外根折回单位圆得到一个用判别式支付的逐点上界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): m=ln|a|+∑ln max(1,|α_i|)，Δ=a^{2n−2}∏_{i<j}(α_i−α_j)²，E=n(1+ln(2n))+(2n−2)m−ln|Δ|≥0，ln|f(z)|≤m+1/2+√(E ln(2n))。
Hypotheses / conditions (verbatim): f=a∏_{i=1}^n(Z−α_i)∈ℂ[Z]，n≥1，a≠0，根互异，|z|=1，零值取负无穷。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-402 §5.1，一元对数级数。
Proof location (section numbers of this report): SLICE_DISCRIMINANT.md §§1,3
Most fragile step: 折回两根在同侧和异侧的比较方向，对角必须单独付费。
Numerical checks done (what, code location, result): code/slice_discriminant.py 核 121+147 对、214 组能量和前 20 项。
What this does NOT show: 没有对重根直接用判别式。
Inputs still missing for the target: 把特殊点与一般切片对应。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在两个轴上积分。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-885
Lane / sub-task / target: A / 保留原曲线 / D-ARITH
Headline (one sentence): 原曲线的对数一范数由 d²TJ 的立方根控制，全部一参数限制的 Mahler 对数也有统一界。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): h=h₀(C)，J=ln(2d)，T=1+h+J，则 h₀(C(ξZ^a,ηZ^b))≤h+2√(dTJ)，ln‖C‖₁≤h+9(d²TJ)^{1/3}，恒零切片取负无穷。
Hypotheses / conditions (verbatim): 二元整式 C 总次 d，两轴次数均正，在 ℚ(X)[Y] 和 ℚ(Y)[X] 中均无重根。整数 a,b 不全零，|ξ|=|η|=1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-402、848、884。
Proof location (section numbers of this report): SLICE_DISCRIMINANT.md §§2–3
Most fragile step: (SD3) 对几乎所有 x 同时对全部 y 成立，允许在切片中相关，不要求每次特化保次数。
Numerical checks done (what, code location, result): code/slice_discriminant.py 45 个整表、90 个轴特化、66 组常数核对通过。
What this does NOT show: 没有给一般曲线与指定小式子的接触上界。
Inputs still missing for the target: 在真幂点加一个消失条件后的局部商结构。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用原式自身得到截断相交的必要条件。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-886
Lane / sub-task / target: A / 截断接触 / D-ARITH
Headline (one sentence): 有理低次空间的固定因子必须消耗由相对 Hilbert 函数给出的长度。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 写 N_j=binom(j+2,2)，W_j=𝒥∩V_j，V_j 是总次≤j 的空间。dim R/(𝒥,S)≥(N_n−N_{n−a})dim W_n/N_{n−a}。若 A∈ℚ²，𝒥 中有式在 A 非零，1≤j≤n 且 N_j>l、W_{n+j} 全在 A 消失，则 gcd W_n 过 A。
Hypotheses / conditions (verbatim): R=ℚ[X,Y]，理想 𝒥 余维 l 有限，n≥1，W_n 非零，S 是 W_n 的 a≥1 次公因子。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-356 §2.1。
Proof location (section numbers of this report): CONTACT_LENGTH.md §§1,4
Most fragile step: 须用 𝒥:S 的低次比例，不能从低次直接推全商满秩。
Numerical checks done (what, code location, result): code/contact_length.py 592 个公因子，2388 个 Hilbert 比例，262 例 gcd 过点。
What this does NOT show: 未把大总交数等同于大初阶。
Inputs still missing for the target: 可保证的共同截断长度。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在接近实际 gcd 比例的次数上工作。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-887
Lane / sub-task / target: A / 双曲线局部必要条件 / D-ARITH
Headline (one sentence): 大 gcd 强迫同一条低次曲线在一整段精度上几乎填满它与原曲线的局部交商。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 对每个 10⁴r/(g²ε²)≤s≤εgD/(10H) 整数，同一条本原有理不可约 S 满足 S(A)=0，σ=deg S≤4r/g，h₀(S)≤8H/g²，|ord_B S /σ−g|≤εg，S 整除 (C,𝔪_B^s) 中所有总次≤⌊(1−2ε)gs⌋ 的式子，且 (1−4ε)gsσ≤dim ℚ[X,Y]/(C,S,𝔪_B^s)≤(1+ε)gsσ。
Hypotheses / conditions (verbatim): L≥1 整数，A=(9^L,25^L)，B=(1,1)，D=ln(25^L−1)，g=ln gcd(9^L−1,25^L−1)/D，C 本原有理不可约整式，d=deg C，C(A)=0，r=ord_B C≥1，H≥ln‖C‖₁+r(3+ln(d/r))，0<ε≤1/8，d>4r/g，10⁶rH≤ε³g⁵D。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-356、402、408、411、432、437、849、885–886。
Proof location (section numbers of this report): CONTACT_LENGTH.md §§2–4
Most fragile step: 从移心空间回原空间时须在取短向量之前换基，且要保留 s 内全部高位。
Numerical checks done (what, code location, result): code/contact_length.py 1035 条真值整除、108 组参数和 P886 的商维核验。
What this does NOT show: 只用总交数仍不能自行突破 dH 门槛，未证明 T。
Inputs still missing for the target: 限制两条光滑分支间的长接触，或利用真点给出的其它位置。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 比较两条曲线的最高权面及接触代价。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-888
Lane / sub-task / target: A / 低次伴随曲线 / D-ARITH
Headline (one sentence): 把第二条曲线的次数、高度和接触区间放在可共同下降的范围内。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): D^.257≤d≤D^{2/3}，d/T≥D^.007，M≤D^{17/36}。另有过该点的本原有理不可约整式 S，e=deg S≤K⁴M<d，D/d<U=1+h₀(S)≤K⁸M，e,U≤D^.473，且 (CL5) 对 ε=D^−.01、H=1000 KM 成立。
Hypotheses / conditions (verbatim): K≥3^16 整数，3^K≤D<3^{2K} 整数，P_D 按 P843，z_D=ln P_D/(D ln25)≥K^-3。有本原有理不可约整式 C 满足 C(9^D,25^D)=0，d=deg C，T=1+h₀(C)+ln(2d)≤D^{1/4}，d³T≤D²/K^100。M=(d²T)^{1/3}。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-409、417、432、848、885、887。
Proof location (section numbers of this report): COMMON_DENOMINATOR.md §§1,5
Most fragile step: 区分幂指数 D 与前一篇的对数高度 D′，并在 MB3 中保留两式高度。
Numerical checks done (what, code location, result): code/common_denominator.py 五处大参数检验及 code/contact_length.py 的代数核查。
What this does NOT show: 没有从大 gcd 单独产生 C。
Inputs still missing for the target: 无小曲线时的费用控制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 比较两个最高权面。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-889
Lane / sub-task / target: A / 共同分母 / D-ARITH
Headline (one sentence): 两个最高权面只能选同一既约分数，每个指数段至多要处理两个分数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 对 θ=ln3/ln5，𝒜(b)={(k,u):1≤u≤k≤2b,(k,u)=1,|kθ−u|≤1/(2b)}，𝒜(d)=𝒜(e)={(k,u)}，|kθ−u|≤T/(D ln25)，Q=M⁵/(k³ D)≥K^-34，k≤K^12 D^{11/27} T^{5/27}<D^.455。固定 K，(CD4) 两区间各至多一个分数。
Hypotheses / conditions (verbatim): K≥3^16 整数，3^K≤D<3^{2K} 整数，P_D 按 P843，z_D=ln P_D/(D ln25)≥K^-3。有本原有理不可约整式 C 满足 C(9^D,25^D)=0，d=deg C，T=1+h₀(C)+ln(2d)≤D^{1/4}，d³T≤D²/K^100。M=(d²T)^{1/3}。e 是 P888 给出的次数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-851、859、888。
Proof location (section numbers of this report): COMMON_DENOMINATOR.md §§2,5
Most fragile step: 不同分数时要对大次数 C 用 TL9，同一分数时才用小次数 S。
Numerical checks done (what, code location, result): code/common_denominator.py 114 个次数，9011 对不同、3982 对相同分数，端点幂比较。
What this does NOT show: 未排除对数比的长逼近。
Inputs still missing for the target: 若干极近分母的处理及小关系的产生。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用精确分母验证排除区间。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-890
Lane / sub-task / target: A / 共同拉回 / D-ARITH
Headline (one sentence): 对低次曲线用共同原像，可同时限制两个约分倍率的五次幂。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 各自的 P889 分母相同，t_i⁵≤K^70 Q_i，其中 Q_i=M_i⁵/(k_i³D_i)。
Hypotheses / conditions (verbatim): K≥3^16 整数，3^K≤D<3^{2K} 整数，P_D 按 P843，z_D=ln P_D/(D ln25)≥K^-3。有本原有理不可约整式 C 满足 C(9^D,25^D)=0，d=deg C，T=1+h₀(C)+ln(2d)≤D^{1/4}，d³T≤D²/K^100。M=(d²T)^{1/3}。两个这样的奇周期 D_i 取同一 K，L=(D₁,D₂)，t_i=D_i/L≤3^{K/100}。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-843–844、851、859、888–889。
Proof location (section numbers of this report): COMMON_DENOMINATOR.md §§3,5
Most fragile step: 把 U_i−1 降回共同分量时常数 1 须用 U_i>t_i² 吸收。
Numerical checks done (what, code location, result): code/common_denominator.py 90 对真曲线拉回及 450 组有理比较。
What this does NOT show: 未无条件给每个周期指定一件 C。
Inputs still missing for the target: 相同分母下 Q_i 大时的限制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把两个方向的宽度相乘。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-891
Lane / sub-task / target: A / 混合周期费用 / D-ARITH
Headline (one sentence): 近分母上界的例外周期在两个指数上都只能占短区间，其一阶费用可有效求和。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 集合大小≤10⁸(b+ηK)²，所有 p>5 惰性且周期在内的 ∑1/D_p≤5·10⁸(b/K+η)。K=2^j，η=b^−2，j≥J₀≥26 合计≤4·10⁹/(J₀−1)。
Hypotheses / conditions (verbatim): K≥3^16 整数，3^K≤D<3^{2K} 整数，P_D 按 P843，z_D=ln P_D/(D ln25)≥K^-3。有本原有理不可约整式 C 满足 C(9^D,25^D)=0，d=deg C，T=1+h₀(C)+ln(2d)≤D^{1/4}，d³T≤D²/K^100。M=(d²T)^{1/3}。b=log₃ K，0≤η≤1/200，只计 D=3^a5^c，a,c 为非负整数，存在一件这样的 C 使 Q=M⁵/(k³D)≤D^η，k 按 P889。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-457、846、864、888–890。
Proof location (section numbers of this report): COMMON_DENOMINATOR.md §§4–5
Most fragile step: 只按每个周期选择一件合格关系，控制两个素数幂的指数差。
Numerical checks done (what, code location, result): code/common_denominator.py 核五个起点和 395 个二进尺度。
What this does NOT show: 未将一阶费用换成 T。
Inputs still missing for the target: 同段 Q 很大或根本没有关系时的有效界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验逼近分母的例外情形。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-892
Lane / sub-task / target: A / 两对共同分量 / D-ARITH
Headline (one sentence): 对高低两条曲线的共同分量交叉消元，可各自限制两个周期约分后的倍率。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 用 P862 的 e_i,T_i，Q_i=e_i⁵ T_i/D_i³，L=(D₁,D₂)，则 i≠j 有 t_i²≤32K^44 Q_j Q_i^{1/3}，t_i≤K^25·3^{4ηK/3}。
Hypotheses / conditions (verbatim): K≥3^16 整数，b=log₃ K，0≤η≤.001，3^K≤D<3^{2K}，z_D=ln P_D/(D ln25)≥K^-3，P_D 按 P843。m≥1 整数，ρ,H≥1，0≠P∈ℤ[X,Y]，deg P≤mρ，ord_{A^D}P≥m，1+h₀(P)/m≤H≤D^(.25)，ρ^5 H≤D^{3+η}。取两个这样的奇周期，同一 K、η，各自 t_i=D_i/(D₁,D₂)≤3^{K/100}。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-843–844、848、862–863、885、887–888。
Proof location (section numbers of this report): DOUBLE_PULLBACK.md §§1,3
Most fragile step: 需以两套不同的稳定子大小分别计算次数和高度，再用原像无限点排除共同分量相同。
Numerical checks done (what, code location, result): code/double_pullback.py 180 组有序真幂点像，24 组稳定子不同，720 个高度比较。
What this does NOT show: 无需对数逼近假设，未获得一般周期的质量界。
Inputs still missing for the target: 高低曲线不存在时的替代估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对原有见证逐格计量。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-893
Lane / sub-task / target: A / 扩大可求和例外 / D-ARITH
Headline (one sentence): 在 P862 原条件下把同段例外的一阶价格压到 b/K+η 的量级。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 满足假设的周期至多 3·10⁸(b+η K)² 个，所有 p>5 惰性且 D_p 在内的 ∑1/D_p≤10⁹(b/K+η)。K=2^j，η=1/(5b²)，对 j≥J≥26 合计≤1.6·10⁹/(J−1)。
Hypotheses / conditions (verbatim): K≥3^16 整数，b=log₃ K，0≤η≤.001，3^K≤D<3^{2K}，z_D=ln P_D/(D ln25)≥K^-3，P_D 按 P843。m≥1 整数，ρ,H≥1，0≠P∈ℤ[X,Y]，deg P≤mρ，ord_{A^D}P≥m，1+h₀(P)/m≤H≤D^(.25)，ρ^5 H≤D^{3+η}。D=3^a5^c，a,c 非负整数。按存在这样的关系计入。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P-NTAIL-457、846、862–864、891–892。
Proof location (section numbers of this report): DOUBLE_PULLBACK.md §§2–3
Most fragile step: 两轴指数差各自控制才可按面积计数，区间在格内无需连续。
Numerical checks done (what, code location, result): code/double_pullback.py 15 个小格常数及 475 个尺度。
What this does NOT show: 不含无见证的周期，未把一阶价格代入二阶判据。
Inputs still missing for the target: 同时处理没有关系的周期和更一般支撑。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检查不同最高层的根分离及共同近根的约束。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-894
Lane / sub-task / target: A / fixed logs / D-ARITH
Headline (one sentence): 给出 ln3/ln5 的一亿位分母矩阵和误差证书。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE (toward (N))
Exact statement(s): N=10^8，存在正矩阵步给出 (q,u)，2^{N-2}≤q<2^{N-1}，|θ−u/q|<16·2^(−2N)，最大正商 52136340。
Hypotheses / conditions (verbatim): θ=ln3/ln5，矩阵与余数按 CF1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 无外部数学输入，GMP 整数运算。
Proof location (section numbers of this report): LOG_RATIO_CERTIFICATE.md §§1,4
Most fragile step: 截断搜索只作候选，累计两次下整、矩阵符号和真实残差另核。
Numerical checks done (what, code location, result): code/common_cf.cpp 的 58417792 步全部核正商，qmod 742335236，umod 523845469。code/check_common_cf.py 核 11 组短例。
What this does NOT show: 任意分母的部分商有界。
Inputs still missing for the target: 越过最后一列的替代及无关系时的估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用终列和相邻整基。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-895
Lane / sub-task / target: A / fixed logs / D-ARITH
Headline (one sentence): 有限分母内的线性高度界适用于任意真幂点重数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): (CF2) m≤2^{N−17} 时 |mθ−v|>2^-26/m。(CF3) 2d≤2^{N−17} 时 D≤2^26 d(1+h₀(C)+ln(2d))。(CF4) 8ρ≤2^{N−17} 时 D≤2^30ρ(H+ln(8ρ))。
Hypotheses / conditions (verbatim): N=10^8，θ=ln3/ln5。m≥1、v 整数。D,s 正整数，C 非零整式总次 d 过 (9^D,25^D)。P 非零整式总次≤sρ，在该点阶≥s，H≥1+h₀(P)/s，ρ≥1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P894, P409, P849, P851。
Proof location (section numbers of this report): LOG_RATIO_CERTIFICATE.md §§2,4
Most fragile step: 相邻整基第一系数不能为零，P849 的共同因子占权至少一半。
Numerical checks done (what, code location, result): code/check_common_cf.py 逐一核前 20000 分母和误差常数。
What this does NOT show: 任意大 ρ 的线性界。
Inputs still missing for the target: 大分母、无曲线情形。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 与共同分母和两层 pullback 比较。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-896
Lane / sub-task / target: A / mixed periods / D-ARITH
Headline (one sentence): 同时排除大质量和两类小关系的组合至 3^(2^27)。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 3^(3^16)≤D<3^(2^27) 时 (CD1) 含 z 下界与 (DP1) 各自均无解。
Hypotheses / conditions (verbatim): K≥3^16 整数，3^K≤D<3^{2K} 整数，P_D 按 P843，z_D=ln P_D/(D ln25)≥K^-3。有本原有理不可约整式 C 满足 C(9^D,25^D)=0，d=deg C，T=1+h₀(C)+ln(2d)≤D^{1/4}，d³T≤D²/K^100。M=(d²T)^{1/3}。 或 K≥3^16 整数，b=log₃ K，0≤η≤.001，3^K≤D<3^{2K}，z_D=ln P_D/(D ln25)≥K^-3，P_D 按 P843。m≥1 整数，ρ,H≥1，0≠P∈ℤ[X,Y]，deg P≤mρ，ord_{A^D}P≥m，1+h₀(P)/m≤H≤D^(.25)，ρ^5 H≤D^{3+η}。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P888–889, P892, P895。
Proof location (section numbers of this report): LOG_RATIO_CERTIFICATE.md §§3–4
Most fragile step: 仅 CD3 的 k 和 DP3 的较小次数须落在证书范围。
Numerical checks done (what, code location, result): code/check_common_cf.py 精确核分母范围、比例和起点。
What this does NOT show: 未排除单有 z_D≥K^-3。
Inputs still missing for the target: 大质量产生短关系或独立付费。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 考察无曲线区的多幂点整除。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-897
Lane / sub-task / target: A / local powers / D-ARITH
Headline (one sentence): 有理截断商中的成幂因子同时限制整串切向导数和每一条局部弧。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 按 (TF1) 的 b_p，aj<p−1 时 v_p(δ^jS(A))≥(w+j(r−2))ν+b_p。全部 j 有带阶乘版；弧有 (TF2)。
Hypotheses / conditions (verbatim): A,B∈ℤ²，p 素，ν≥1，A≡B mod p^ν。非零整式 C,S,G，C(A)=0，G(A)≠0，r=ord_B C≥1，w=ord_B S，s>r，a≥1，S^aG∈(C,m_B^s) 在 ℚ 上成立。δ=C_Y∂_X−C_X∂_Y。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P887 的逐阶清分母，另附证明。
Proof location (section numbers of this report): TANGENT_FLOW.md §§1,3
Most fragile step: 除以 j! 后最小首次指标保证乘法，aj<p−1 才能向上取整无损。
Numerical checks done (what, code location, result): code/tangent_flow.py 查 624 份局部弧和 10608 个导数，208 份正增益。
What this does NOT show: 导数非零或不同读数获得不同素数。
Inputs still missing for the target: 真点的 Archimedean 或其他处节省。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用精确周期选择截断长度。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-898
Lane / sub-task / target: A / local powers / D-ARITH
Headline (one sentence): 只用原生素数提供一份共同的 Jacobian 和高阶导数额外因子。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): γ=ln P_D/D′，D′=ln(25^D−1)，H=1000 KM，s=⌊γD′/(10^6 H)⌋。P888 的 S 有 (TF3) 的公共 R，ln R≥γ⁴(D′)²U/(4·10^9 H²)，适用 0≤j≤s/a，a≤800H/(γ²U)。
Hypotheses / conditions (verbatim): K≥3^16 整数，3^K≤D<3^{2K} 整数，P_D 按 P843，z_D=ln P_D/(D ln25)≥K^-3。有本原有理不可约整式 C 满足 C(9^D,25^D)=0，d=deg C，T=1+h₀(C)+ln(2d)≤D^{1/4}，d³T≤D²/K^100。M=(d²T)^{1/3}。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P402, P848, P887–888, P897。
Proof location (section numbers of this report): TANGENT_FLOW.md §§2–3
Most fragile step: P_D 与完整 gcd 分开。取完 S 最高幂要排除 G(A)=0；n 的上界保住 MB3 余量。
Numerical checks done (what, code location, result): code/tangent_flow.py 12 组放宽参数和 264 份乘积。
What this does NOT show: 在没有 CD1 见证时的整除，或 R 大于 Jacobian。
Inputs still missing for the target: 混合周期非例外部分。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 试从高阶导数读出低高度障碍，另转无曲线情形。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-899
Lane / sub-task / target: A / directional heights / D-ARITH
Headline (one sentence): 对全部本原方向同时控制任意单位平移的 Mahler 上增。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): r_D=1−1/(2D)，R=max(|u|,|v|)，Δ 为特化对数 Mahler 量对单位平移上确界超过 h+1/2 的正部。模整体变号的本原方向上 ΣRΔ²/(−ln(1−r_{d₀}^R))≤4d₀T。双轴加权能量见 SE1。
Hypotheses / conditions (verbatim): 非零整式 F 在两轴有理函数域上均无重根，a=deg_X F≥1，b=deg_Y F≥1，d₀=max(a,b)，h=h₀(F)，J=ln(2d₀)，T=1+h+J。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P402, P884–885。
Proof location (section numbers of this report): SHAPE_ENERGY.md §§1,5
Most fragile step: 沿曲线用逐根径向上界，不能直接限制几乎处处的 Fourier 展开。
Numerical checks done (what, code location, result): code/shape_energy.py 核 27216 项及 7602 条频率射线，另六组有正增益。
What this does NOT show: 负向损失或非单位平移的界。
Inputs still missing for the target: 对局部商的实际增益。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用两轴 Poisson 核平滑。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-900
Lane / sub-task / target: A / directional heights / D-ARITH
Headline (one sentence): 矩形支撑的宽度直接给原式系数和任意单位点的初阶。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): M₀=max((abT)^(1/3),√(d₀TJ))，ln‖F‖₁≤h+8M₀，单位点消失阶≤256M₀。
Hypotheses / conditions (verbatim): 非零整式 F 在两轴有理函数域上均无重根，a=deg_X F≥1，b=deg_Y F≥1，d₀=max(a,b)，h=h₀(F)，J=ln(2d₀)，T=1+h+J。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P899, P885。
Proof location (section numbers of this report): SHAPE_ENERGY.md §§2,5
Most fragile step: 象限按积分估计，坐标轴各自单列；反查初阶要控制窗口外 Poisson 质量。
Numerical checks done (what, code location, result): code/shape_energy.py 核 48 组积分比较和六组多因子积。
What this does NOT show: 去掉长轴平方根项。
Inputs still missing for the target: 方向选择与真 gcd。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在支撑差格中归一。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-901
Lane / sub-task / target: A / directional heights / D-ARITH
Headline (one sentence): 归一化的支撑差行列式可以替换方盒面积。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): s 为格指数，B_C=max|det(v,w)|/s，M=max((B_CT)^(1/3),√(dT ln(6d)))。ln‖C‖₁≤h₀(C)+24M，单位点初阶≤768M。
Hypotheses / conditions (verbatim): 本原有理不可约整数二元式 C，总次 d，支撑差生成秩二格，v,w 取遍支撑差，T=1+h₀(C)+ln(2d)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P900。
Proof location (section numbers of this report): SHAPE_ENERGY.md §§3,5
Most fragile step: 格基到原平面的指数代换须保不可约、Mahler 量和初阶，且单独控制长轴。
Numerical checks done (what, code location, result): code/shape_energy.py 660 个支撑，516 个非平凡格指数，448 个薄支撑。
What this does NOT show: 以支撑点数替换面积。
Inputs still missing for the target: 把这一参数转入真点截断。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 比较新的两条低次因子。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-902
Lane / sub-task / target: A / shape and true point / D-ARITH
Headline (one sentence): 在 CD1 的大质量条件下，支撑的归一化面积必须超过 D K^76。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): d³B_C T>D³/K^24，B_C>D K^76，P888 的 S 和 P889 的分母满足 SE7。
Hypotheses / conditions (verbatim): K≥3^16 整数，3^K≤D<3^{2K} 整数，P_D 按 P843，z_D=ln P_D/(D ln25)≥K^-3。有本原有理不可约整式 C 满足 C(9^D,25^D)=0，d=deg C，T=1+h₀(C)+ln(2d)≤D^{1/4}，d³T≤D²/K^100。M=(d²T)^{1/3}。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P848, P887–889, P901。
Proof location (section numbers of this report): SHAPE_ENERGY.md §§4–5
Most fragile step: 低次因子由 MB3 认同，才能在新尺度排除平方根项。
Numerical checks done (what, code location, result): code/shape_energy.py 四个起点和 660 个格宽检查。
What this does NOT show: 大质量必有相应关系。
Inputs still missing for the target: 无曲线区域的费用。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对多个相近周期保留实际面积变换。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-903
Lane / sub-task / target: A / p-adic directions / D-ARITH
Headline (one sentence): 用一次泛型投影把局部整除下界转交给单个公共切向根。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): E,I,μ,α_p 如 EP1，各图 Σ_p (b_p−I_{α_p}μ_{p,α_p})_+ ln p≤wB₁+4de(H_S+2e)。允许重根、分母和高赋值。
Hypotheses / conditions (verbatim): P897 的 A,B,C,S,G,s,r,w,a，C,S 互素，d,e 是次数，w≥1。移心后一范数对数≤H_C,H_S，A−B=(u,v)，u≠0，取有限多个 1≤ν=v_p(u)≤v_p(v) 的素数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P897, P584。
Proof location (section numbers of this report): EXCEPTIONAL_PROJECTION.md §§1,3
Most fragile step: Ω 保留为变量到最后；模 p 约去 T₀ 用整除性。非整根的负赋值由首项抵去。
Numerical checks done (what, code location, result): code/exceptional_projection.py 核 56 个投影、120 份局部估计、4 个非全部共有及 90 个含分母测试。
What this does NOT show: 不同 p 必有不同根或根无重。
Inputs still missing for the target: 原生素数的共同精度。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 按 K 缩短截断和次数。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-904
Lane / sub-task / target: A / p-adic directions / D-ARITH
Headline (one sentence): 只去掉 K^-5 的原生权重便能逐个素数选取一条高重切向。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): EP4 的 a≤K^25 H/(γ²U)，s/a≥γ³D′U/(K^39H²)。除去总和至多 K^-5 ln P_D 的 ν ln p 外，I_{α_p}μ_{p,α_p}≥(1−K^-5)sν/a。
Hypotheses / conditions (verbatim): K≥3^16 整数，3^K≤D<3^{2K} 整数，P_D 按 P843，z_D=ln P_D/(D ln25)≥K^-3。有本原有理不可约整式 C 满足 C(9^D,25^D)=0，d=deg C，T=1+h₀(C)+ln(2d)≤D^{1/4}，d³T≤D²/K^100。M=(d²T)^{1/3}。 H=1000KM，γ=ln P_D/D′，D′=ln(25^D−1)，s=⌊γD′/(K^13 H)⌋。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P432, P848, P887–888, P897–898, P903。
Proof location (section numbers of this report): EXCEPTIONAL_PROJECTION.md §§2–3
Most fragile step: 缩短 n 同时要缩短 s 保住 nB₂ 的上界。总损失用 e≤K^10 U 后按 d³T 吸收。
Numerical checks done (what, code location, result): code/exceptional_projection.py 120 例含 90 例多根，另查常数及四个 K。
What this does NOT show: 根分配能无重合计费，或 CD1 的存在。
Inputs still missing for the target: 无曲线情形和任意支撑尾部。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 试用两图损失约束多次吹起。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-905
Lane / sub-task / target: A / 整数插值 / D-ARITH
Headline (one sentence): 低到 D^.998 的窗口仍只有真幂乘扭点例外。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): P780 指定的方案支撑包含于 𝒯。全表满足 FT1，每个未匹配标签有 FT2 单位指示式，总次≤5t/2、对数一范数≤5t/4。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^a5^b∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，关系格最短无穷范数≥D^.32。θ_p 为与 A 同约化的 d_p 次单位根对，Γ_p=〈θ_p〉，t=D^.998，R=(2^33 K^20 D/t)^6，𝒯 按 P794 (LA1) 用此 R。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P659, P769, P780, P784, P786, P788–796。
Proof location (section numbers of this report): FILTERED_TAYLOR.md §1
Most fragile step: 改到 3K 的开根素数范围，坏素数积不能用旧常数。
Numerical checks done (what, code location, result): code/filtered_taylor.py 中 5 组余量，局部有限表沿用 P795。
What this does NOT show: 未对完整复扭点表作真插值。
Inputs still missing for the target: 全周期总费用界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 比较不同精度下的 Taylor 数据。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-906
Lane / sub-task / target: A / 整数插值 / D-ARITH
Headline (one sentence): 全部循环群上任意倍数的分层读数只须核对例外表。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): FT3 有解当且仅当 J 在匹配 𝒯 的标签已给出指定读数。可取 deg F≤max(deg J,3st)，‖F‖₁≤‖J‖₁+exp(2st)。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^a5^b∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，关系格最短无穷范数≥D^.32。θ_p 为与 A 同约化的 d_p 次单位根对，Γ_p=〈θ_p〉，t=D^.998，R=(2^33 K^20 D/t)^6，𝒯 按 P794 (LA1) 用此 R。 s≥1 整数，各标签中心与该标签模 p^{e_p} 相同，给定 J∈ℤ[X,Y]，i+j<s 的 Hasse 系数精度为 (s−i−j)e_p。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P905。
Proof location (section numbers of this report): FILTERED_TAYLOR.md §2
Most fragile step: 换回普通系数才取整，低一阶导数少 e_p 位。
Numerical checks done (what, code location, result): code/filtered_taylor.py 294 次修正，10584 项分层检验。
What this does NOT show: 任意 p^{se_p} 位普通导数不在范围内。
Inputs still missing for the target: 联合阶计数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 单独抽取 A 的局部条件。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-NTAIL-907
Lane / sub-task / target: A / 真点上的方向格 / D-ARITH
Headline (one sentence): 其它标签的模消失可以在给定真点 Taylor 截断后再补齐。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): FT5 等价于在每个 Γ_p 上对所有阶<m 实现同精度的消失且保留 C^{2s−1}B 为 A 处截断，次数≤3st、范数满足 FT6。s=2,m=1 时可实现的梯度格夹在 C³𝓛 与 𝓛 之间，[ℤ²:𝓛]=exp W。
Hypotheses / conditions (verbatim): 整数 D，K=ln D≥10^8，A=(9,25)，𝒫 为有限惰性素数集，p>5，d_p=[ord_p9,ord_p25]=3^a5^b∈(D/2,D]，e_p=v_p gcd(9^{d_p}−1,25^{d_p}−1)，关系格最短无穷范数≥D^.32。θ_p 为与 A 同约化的 d_p 次单位根对，Γ_p=〈θ_p〉，t=D^.998，R=(2^33 K^20 D/t)^6，𝒯 按 P794 (LA1) 用此 R。 s,m 为整数，1≤m≤s，B∈ℤ[U,V] 总次<s，C 按 FT1，双精度梯度处 B 常数为零。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): P905–906。
Proof location (section numbers of this report): FILTERED_TAYLOR.md §3
Most fragile step: C 在全部 p 都必须为单位。
Numerical checks done (what, code location, result): code/filtered_taylor.py 128 个截断及 20 个真实素数的 300 次方向检查。
What this does NOT show: 未强迫短式有非平行梯度。
Inputs still missing for the target: W 及所有轮剩余费用。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 应用到原生扭点上真消失的读数。
=== END CARD ===
```
