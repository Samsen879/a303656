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
