# 结论卡

```text
=== RESULT CARD ===
Claim ID: P-WALL-01
Lane / sub-task / target: A / 范围和量词 / P196
Headline (one sentence): 固定比例与密度一分记，P196 对保留原价的判据给出开端点 .7735。
Claim type: MEMO
Polarity: NEUTRAL
Exact statement(s): 在 (W0) 的范围内每个固定 a<.7735 均有 E₁(a)，不声称端点或最优性。
Hypotheses / conditions (verbatim): P193–195 的非例外参数及 T 或 (C6)，或每个标签在支撑末轮付费、含自项同轮每个有序项至少 1/(H_p H_q)、总预算至多 0.044。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P193–196、R01/S1 §§2–5、10。
Proof location (section numbers of this report): WALL.md §§1–4，引用 SMOOTH.md §4。
Most fragile step: 对单个子窗数支撑位，在并面板内仅保留子窗自己的项。
Numerical checks done (what, code location, result): 复跑 wave4/tools/test_fibrekit.py 全通过。原 P196 数值检验归原卡，未重做。
What this does NOT show: 没有把 .7735 当作实际 req 的上界，没有把 (W0) 强加给五类变体。
Inputs still missing for the target: 非守恒报价及 (N) 本身的独立测试。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验按目标的价格和无条件阶分布基线。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-02
Lane / sub-task / target: A / Z 的必要质量 / P196 与 (N)
Headline (one sentence): 最大 target 同时可取，且 d=3 的正比例光滑子窗在 c=10 全零时强制联合阶开端点 .7735。
Claim type: PROVED
Polarity: NEGATIVE
Exact statement(s): (Z1)–(Z3)，各类最大 fibre 质量的同窗和受限，d=3 上每个 a<.7735 均有 D>p^a 除去密度零例外。
Hypotheses / conditions (verbatim): 每个有限尾部输入及每个 c,z 允许重选不依低位的读序，每标签在支撑末轮全额计入，非负总价 ≤b 逐轮支配 (Σω_p)² 或以 ω_p≤w̄_p≤1/H_p 计算的 (9) 全部项。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P193–196、PINNED §1、R01/S1 §5、R01/S3 §5，P-WALL-01。
Proof location (section numbers of this report): TARGETS.md §§1–2。
Most fragile step: f=3 的实字符必须排除，实际到达分布不能换成 Haar。
Numerical checks done (what, code location, result): P-WALL-05，四窗 62324 个有序项，d=3 符号全通过。
What this does NOT show: D 大一般不推出 H 同指数大，解析结论不包括真实并集核。
Inputs still missing for the target: 真实 w 的算术控制，或用重叠避免守恒。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对并集找出准确替代下界。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-03
Lane / sub-task / target: A / Z 的替代价格 / P196 与 (N)
Headline (one sentence): 行界、第三幂界、平方根界若用作实际收费，各自强迫 .7735、.580125、.63675 的 H 开端点。
Claim type: PROVED
Polarity: NEGATIVE
Exact statement(s): 非零行界与两种公式取小的门槛见 (Z4)，不等阶用 u+v，零目标另取 (Z2)。
Hypotheses / conditions (verbatim): P-WALL-02 的平方预算覆盖所用标量价格的轮和平方。非零价格分别为 1/H、min(1/H,41/(20(hg)^(2/3))+4/p)、min(1/H,1/p+√p/(hg))，第三幂公式限 hg≥300³。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-02、P20 TRIANGLE §1、PINNED §3。
Proof location (section numbers of this report): TARGETS.md §3。
Most fragile step: 把上界作为付款公式须显式假定，不能从上界未过反推真实交点超线。
Numerical checks done (what, code location, result): P-WALL-05，适用 (T1) 的 2936 份表均通过，脚本用有理数检验端点。
What this does NOT show: 没有证明真实 H 在 (N) 下满足这些指数，也没有断言文献最优。
Inputs still missing for the target: 更小的单目标或平均上界及低位相关控制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 停止仅替换这三种价格的路线。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-04
Lane / sub-task / target: A / 无条件比例基线 / P196 与 (N)
Headline (one sentence): 对任意预定的固定比例小于一，两个阶及联合阶同时超过各自临界幂一个固定正量。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): (E) 对所有大小 ≥κX/log X 的惰性子集同时成立，γ 可依赖 κ,η，未有效化。
Hypotheses / conditions (verbatim): κ,η>0 固定，U 为 (X,2X] 内任意至少 κX/log X 个惰性素数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P195、P-WALL-02。Erdős–Murty (1999) Theorem 5(1) pp.88–89，固定互素生成元的有理乘法群 rank r，任意 ε(x)→0，除 o(x/log x) 个 p≤x 外约化阶 ≥p^{r/(r+1)+ε(p)}，原页已核。
Proof location (section numbers of this report): SOURCES.md §§1–2。
Most fragile step: 先固定例外比例，用不交坏窗构造单个趋零函数。
Numerical checks done (what, code location, result): P-WALL-05，四窗精确比较 γ=0,1/60,1/20,1/10，未检验未知的 γ。
What this does NOT show: 没有固定 γ 的密度一定理，未得到 .7734。
Inputs still missing for the target: 更强的密度一、有效加权或稀疏例外估计。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 以是否要求新输入为分界，不把任意固定比例与密度一混淆。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-05
Lane / sub-task / target: A / 精确数值 / P196 与 (N)
Headline (one sentence): 轨道法与 420 份完整 fibrekit 表一致，四窗所检非零最大值均未超 p^(-.7735)。
Claim type: FINITE COMPUTATION
Polarity: NEUTRAL
Exact statement(s): TARGETS §4 和 SOURCES §4 两张表。
Hypotheses / conditions (verbatim): targets.py 取 X=10³,10⁴,10⁵ 的完整 S 和 X=10⁶ 的前 16 颗，四类。baseline.py 取 X=10⁴,10⁵,10⁶,10⁷ 全部 S 及其 d=3 子集。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。wave4/tools/fibrekit.py，P-WALL-02–04 的公式定义。
Proof location (section numbers of this report): TARGETS.md §4、SOURCES.md §4。
Most fragile step: 非零乘法轨道每个和各得一点，零目标整轨道须乘回 gcd。
Numerical checks done (what, code location, result): python3 -I -B -S code/targets.py 及同选项 code/baseline.py 全 PASS。最大完整 incidence 窗有 724 颗，其中零目标引起 18 份超线。
What this does NOT show: 没有给出对更大窗的解析保证。
Inputs still missing for the target: 真实尾部输入。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 用小轮穷举比较并集和 trace 乘积。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-06
Lane / sub-task / target: A / D8 两个 Euler 乘积 / P196 与 (N)
Headline (one sentence): 每个 top 的 (D3) 额度按 D 的倒数求和后都至多 q^(−1/d)(log q)^(−2/d)。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): (C2)–(C5)，l+w 的加权 min 及 B 上的零线总质量各有统一常数 33。
Hypotheses / conditions (verbatim): P189 (D1)–(D3) 及 (O7)，每组每轮 2<d<3、0<dz≤1/4。单窗式另需 (C0)、log X≥10⁷、M≥2X。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P183 REAL §1、P187/189 TWO_CAPS、EXCESS §3。
Proof location (section numbers of this report): CAPS.md §§1–3、5。
Most fragile step: 在同一 d 上消掉几何级数再对 yHW 取幂下界，不能先固定 d=3。
Numerical checks done (what, code location, result): code/caps.py 枚举 1440 组有理截断，全 PASS。
What this does NOT show: 只控制明列的容量体系，不对任意高矩或正部核断言。
Inputs still missing for the target: 检验 v 是否允许只在稀疏窗口内接管。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 结合不同 v 的下限判定强度。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-07
Lane / sub-task / target: A / D8 混合必要条件 / P196 与 (N)
Headline (one sentence): 原 D4 仍要求光滑面板 H>p^.6282 达密度一，任意非零上界版本至少要求 H≤p^.547 的光滑例外倒数和收敛。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE
Exact statement(s): CAPS §1 三条结论，含端点、(C1) 及 B 上 .698 的结论。
Hypotheses / conditions (verbatim): 对每个 M 存在 P189 所容许的参数及非负拆分 l+w+v=1 满足 CAPS (C0)，非零上界 W_p 对所有非零目标有效。D4 版固定 (D4)，行价版固定 1/H。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-06、P195、P189 (D5)–(D8)、P-WALL-02。
Proof location (section numbers of this report): CAPS.md §§1、4–5。
Most fragile step: 一次取 M 包住所有有限窗，v 的第一矩只能用一次。收敛倒数和没有逐窗密度一的逆推。
Numerical checks done (what, code location, result): code/caps.py 的 3200 个权重端点、四个素数段及 D4 下界通过。
What this does NOT show: 不证明 P189 前件，不声称 D8 最后一行单独产生这些条件。
Inputs still missing for the target: 突破 (D3) 容量或补充更强算术。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 停止三份费用内调参，转测保总价与并集。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-08
Lane / sub-task / target: A / 全环面有限检验 / P196 与 (N)
Headline (one sentence): 两组局部可变底数的完整模型在删冗后分别由 68、606 颗覆盖。
Claim type: FINITE COMPUTATION
Polarity: NEUTRAL
Exact statement(s): 按给定表在 77²、2187² 的整个 CRT 环面实查覆盖，逐项复核固定目标、末位 trace、两轴 L3 与每标签独占点。后者同阶方向互异。
Hypotheses / conditions (verbatim): 只在这两组取值，X 分别 10^7、10^9，c 分别 01、10。改后底数按表，保留符号和真实 S 素数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。wave4/tools/fibrekit.py，dossier §3。
Proof location (section numbers of this report): MODEL.md §7，code/cover.py，code/receipts/cover.csv。
Most fragile step: 用原周期拉回全部点，不能只测方向或投影。
Numerical checks done (what, code location, result): python3 -I -B -S code/cover.py。2160 项对照，5929 与 4782969 点全覆盖，772 条记录，SHA-256 4394aab67aff6d64ffabfe2acf8fded40d21d592b97c3a18dfb9ef2b07e47539。
What this does NOT show: 不声称小参数通过大参数高度，不是原底数的覆盖。
Inputs still missing for the target: 真实标号须检查原生模幂身份。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 对一般参数用两张表验证方向、阶和高度。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-09
Lane / sub-task / target: A / (N) 的全空间相对障碍 / P196 与 (N)
Headline (one sentence): 同一真实光滑窗内改动 X^{o(1)} 颗的局部底数，即可盖完全环面并同时满足全方向准确阶高度界。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE
Exact statement(s): 任给 P₀、B₀≥5 和充分大整数 r，取 X=2^(2r^16)。只改 S(X,1) 内 ≤exp(r²/100) 颗且保留前缀、二次特征及所有 ℓ≤B₀ primary 分量。同阶方向互异，所有本原 W 和 e≥1 的新增准确阶对数和 ≤2^(−r)‖W‖∞φ(e)。c=01 每个非零 fibre 至多一点，存在固定 targets 覆盖全共同环面。可在无穷多窗同时实现，所有逐素数判定计数改动 Z^{o(1)}。
Hypotheses / conditions (verbatim): 素数全真，未改处用 3,5，改处用同一对局部非零剩余的两轴幂，周期取其平方阶。仅要求所列局部、分布及高度输入，不要求改处底数为 3,5 的原生剩余。依赖 B₀ 的起点未有效化。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P193–195（仅 P7 第一式的单位类推广），GROWTH §2，SYMBOLS §3.1 无条件非零段，dossier §3，P-WALL-08。点线思路见 P104、P109。
Proof location (section numbers of this report): MODEL.md §§1–6 和 §7 数值核查。
Most fragile step: 按两位选深度后删短方向的同时，补表要有足够多互异、避开短关系的方向，还须在非单位输入上有固定目标。
Numerical checks done (what, code location, result): code/cover.py 两个全环面；code/model_bounds.py 查 1037858 个方向及 7447360 次二项式比较，原参数只查代数常数。
What this does NOT show: 不是原生覆盖，不证明 (N) 迫使或不迫使真实大阶。没有保留原生整除等式或全部精确高度余额。
Inputs still missing for the target: 越过相对障碍需使用与固定整数底数相关的额外信息。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 确定一个在稀疏例外上真正利用共同小整数的输入。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-10
Lane / sub-task / target: A / 公共幂的次数压力测试 / P196 与 (N)
Headline (one sentence): 同一个覆盖对所有公共幂 n 同时通过次数 r^r n^(log₂log₂(4n)) 以内的全部扭点重数检验。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE
Exact statement(s): 模型新增扭点对任意 n≥1、非零有理 F 且 deg F≤r^r n^(log₂log₂(4n)) 有 Σ log(p)ν_{Z_p^n}(F)≤r^(−32)n deg F。二项式乘积不限次数。n=1 时若完全取消次数上限，则最优次数比至少 log X。
Hypotheses / conditions (verbatim): P-WALL-09 构造的单窗两张表，轨道按公共幂后实际合并计权，r≥2^128 且满足该构造的起点。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-09，P55 §1.2 与 TORUS (T4)。
Proof location (section numbers of this report): POWER.md §§1–5。
Most fragile step: 不同原阶在幂代入后能落入同一轨道。主表合并到深度零处须先加后平方，补表跨 gcd 须用三角不等式。
Numerical checks done (what, code location, result): code/model_bounds.py，q=3,5,7 全部投影及 450 个复合模数区间测试。小 q 不替代原参数折扣。
What this does NOT show: 没有把这个次数假设当成真素数定理。没有允许原生多项式求值或任意次数。
Inputs still missing for the target: 若靠次数方法排除此模型，需越过明确范围或用求值信息。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 回到真实并集、分数与自适应核。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-11
Lane / sub-task / target: A / (i)(iv)(v) 自适应与分数 / P196 与 (N)
Headline (one sentence): 树的分岔不增加保总价的轮数，逐点最优拆分恰为并集，原相加 Cauchy 对真实并集失败。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): (A1) 对任意路径律及平均守恒费用成立，原价与实际最大价分别继承 (W0)、(Z1)。逐点命中内拆分的最优平方为 α²。Haar 并集满足 (A3)–(A5)，真实 23、67 对所有 targets 取最大后仍有 (21/121)²<(22/121)²。
Hypotheses / conditions (verbatim): 每批未读位在取值前选定。保价份额非负、同一节点合计后平方，每条路径用至多 R 个节点，平均总量至少指定质量。逐点分数仅给命中者，命中点合计至少 1。Haar 与实际核分记。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P196 的位数，P-WALL-02–03，R01/S1 §§2–4，dossier §3。
Proof location (section numbers of this report): ORDERS.md §§1–3。
Most fragile step: Haar 的停时平均 (A2) 不能换成实际核平均。
Numerical checks done (what, code location, result): code/overlap.py 和 code/trees.py 验算，详见 P-WALL-12。
What this does NOT show: 单个小例子没有否定任何大窗渐近指数。
Inputs still missing for the target: 需要真实到达律或重叠的算术信息。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 用熵把统一避点保证转为不依赖读序的约束。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-12
Lane / sub-task / target: A / 真实重叠和读序有限检查 / P196 与 (N)
Headline (one sentence): 小素数全目标枚举出现并集平方低于原式，六个光滑窗所选最大目标的单对中未见，实际自适应亦可严格改进。
Claim type: FINITE COMPUTATION
Polarity: NEUTRAL
Exact statement(s): p<s≤500 全同 top 对四类共 7676428 组，191470 组 RU<N²，20/204 个对与类在两边各自最大化后仍严格。指定六窗最小的最大化目标 848 组中 824 组有交，较大单颗二阶矩均超过合计均值平方。105² 真面板八例有三例自适应最小实际二阶严格改进。
Hypotheses / conditions (verbatim): 按 ORDERS §§4–5 的素数、固定 targets、两轴完整块，顺序优化只允许三个单独的块。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-11，wave4/tools/fibrekit.py。
Proof location (section numbers of this report): ORDERS.md §§4–5，code/overlap.py、code/trees.py、code/receipts/。
Most fragile step: 共同低位的 trace 乘积与完整点的相交必须分别计算。
Numerical checks done (what, code location, result): 直接逐低位和 CRT 聚合比对 overlap.csv 的 SHA-256 为 9429252acd833496c3d33eef462ce0df73286fd1758196ca80de99e501829ed6，六窗表亦复核，树用有理数。
What this does NOT show: 不推广为整轮重叠或任意参数下的最优顺序。
Inputs still missing for the target: 真大窗的跨支撑算术。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 据 (A5) 检查高位集中量。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-13
Lane / sub-task / target: A / P196 测试的光滑指数 / P196 与 (N)
Headline (one sentence): 在 P193 的同一参数范围，每个非例外单位类已有正比例的 .399 光滑素数窗。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): 若 p−1 的所有素数幂都要求 ≤X^.399，则 (X,2X] 单位类 a₀ mod 4d 内至少有 10^(−4)X/(φ(4d) log X) 个这样的素数。常数有效。
Hypotheses / conditions (verbatim): Q≥10^8 整数，X 正整数，Q^8≤log X≤Q^12，d≤exp(Q/100) 奇正整数，P193 的同一个 f(Q) 不整除 d，gcd(a₀,4d)=1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P193 (P1)，P194 §2 的分段本原字符估计，WINDOWS (A4)，P195 (P9) 及高次幂上界，GROWTH §2。
Proof location (section numbers of this report): NARROW.md §§1–6。
Most fragile step: 平均两个不同素数的积须按导子收集。内层素数也要限在 .399 内，负的小因子修正须按 w+v≤α 截断。
Numerical checks done (what, code location, result): code/shifted.py 两个外向积分上界，差 >.00024；175500 个 CRT 组合、258 个临界模式、六窗真光滑计数和逐因子诊断。
What this does NOT show: 不是文献最小指数声明，未给光滑窗上的任何无条件大阶密度一幂提升。
Inputs still missing for the target: 须将更小窗代回具体账目。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 逐项重算必要指数及高阶矩阈值。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-14
Lane / sub-task / target: A / 新窗 req 与分数混合矩 / P196 与 (N)
Headline (one sentence): 较小光滑窗把原 T 的正比例必要指数提高到 .8005，实际最大权的联合阶测试到第六阶仍超过 2/3。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): 按 (J2) 守恒的 j 次矩需 A_j=1−β+β/j，开端点。β=.399，j=2 时原价、第三幂、平方根各需 H 幂 .8005、.600375、.65025。真 w 需最大 incidence 及 d=3 的 D 幂 .8005，j=6 仍需 D 幂 .6675。P182 无界混合行价需 .601。D4 迫使 .6606 含端点，Dopt 的 H≤p^.601 例外倒数和收敛。
Hypotheses / conditions (verbatim): P-WALL-13 的 S₁ 窗及相应公理。J2 需平均守恒及有界 j 次矩费用。混合用 P182 全部前件，D 用 P-WALL-06–07 的 (C0)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-02–03、06–07、11、13，P180、P182，P196 位数。
Proof location (section numbers of this report): MOMENTS.md §§1–2。
Most fragile step: 对子窗的密度一只推出原窗正比例。价格等级必须和实际 w 分开。
Numerical checks done (what, code location, result): code/moments.py 的两个指数网格、224 次真权分组不等式和 P-WALL-16。
What this does NOT show: 不证明原 S 的密度一指数 .8005，更不证明真实并集会支配相加矩。
Inputs still missing for the target: 混合以外需要独立处理并集或实际到达概率。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 检查通过粗门槛和支付全部高阶项的区别。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-15
Lane / sub-task / target: A / 真实最大价的无条件上界 / P196 与 (N)
Headline (one sentence): 在 .399 子窗，第七阶起的单纯轮数总量测试已有无条件输入。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): X≥exp(20000)，任意该窗惰性素数子集的 Σ max_c w_p^c≤185X^(1/3)/log X。因此 (J5) 的放宽金额在固定 j≥7 时二进可和，原 .453 窗固定 j≥4 即可。
Hypotheses / conditions (verbatim): 使用实际最大 fibre 或 1/D 加非零第三幂上界。只测试将 R 放宽到 (J1) 后的 (J2) 右端。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。TRIANGLE (T1)，EXCESS §3，P-WALL-14。
Proof location (section numbers of this report): MOMENTS.md §3。
Most fragile step: 累计小阶人数的部分和必须保留零目标，不能仅用几乎处处结果。
Numerical checks done (what, code location, result): code/moments.py 对 j=2 至 8 核阈值、四类计数及实际非零第三幂适用项。数值窗不在 e^20000 的起点内。
What this does NOT show: 没有控制实际轮数、同轮高阶相关、历史扭曲或给出 C′。
Inputs still missing for the target: 真实的集中与交叠。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 在真实核与 (N) 的必要测试中对照此总量。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-16
Lane / sub-task / target: A / 两套光滑窗全量枚举 / P196 与 (N)
Headline (one sentence): 全窗截至 X=10^6 的四个量级上，两个阈值的越线均来自零目标。
Claim type: FINITE COMPUTATION
Polarity: NEUTRAL
Exact statement(s): X=10^3、10^4、10^5、10^6，β=.453 或 .399。枚举 S_β 上四类全部最大 fibre。末两窗分别有 6366 和 3469 颗，非零超过 p^(−1+β/2) 均为 0，含零有 30 和 48 个 (p,c)。
Hypotheses / conditions (verbatim): 只限所列四个 X 和两个 β，素数幂条件逐项。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。fibrekit，P-WALL-05 轨道计数，P-WALL-14。
Proof location (section numbers of this report): MOMENTS.md §4，code/moments.py、code/orbits.cpp、code/receipts/orbits.txt。
Most fragile step: 符号为负时要在对应输出上整体变号，零的轨道长度与非零不同。
Numerical checks done (what, code location, result): 7264 颗，420 份小直方图并额外 26 颗较大素数交叉核查，SHA-256 2c49aabaf2a3786f3c15d84437aa6616adad01d08d0ee1b7ae4de6fc718b5cef。
What this does NOT show: 没有外推非零界。
Inputs still missing for the target: 无限窗口的投影与叠加。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 核对实际核能否翻译为共同的最大概率界。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-17
Lane / sub-task / target: A / 实际核、分数和共同测度 / P196 与 (N)
Headline (one sentence): 任意整批自适应树的避点保证能同时压低一份共同测度的全部最大概率，并显式限制其熵。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): 实际核在 E 上每路至多 R 个触及节点，E 相关避开质量≥c*>0，触及节点 α^j 之和的 P 期望为 B 时，负对数 Haar 避开率≤−log c*+min(R log2,2 log2 R^(1−1/j)(B/c*)^(1/j))。若所有 z 都有上界 M，则存在一个 ν 使 KL(ν||μ)+Σ max_z ν(F_p(z))≤M。
Hypotheses / conditions (verbatim): 有限独立坐标，WALL §3 实核，先选批后读值，触及节点按全坏集收费。共同测度只在给定面板和 parity 上，对全部固定目标的保证必须统一。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P60 (U1)–(U3)，P138 §3，R01/S1 §3，P-WALL-15。
Proof location (section numbers of this report): INFORMATION.md §§1–2、4。
Most fragile step: 投影密度要逐步换核，Gibbs 测度在所有目标上共用但与 Haar 不同。
Numerical checks done (what, code location, result): code/information.py 核 144 个投影，23、67 的 θ=log(4/3) 精确 Gibbs 最优值，Z=1849/1936。
What this does NOT show: 该 ν 不能免费换回 Haar，不排除 Proposition H。纯正部与 (N) 只给较弱的轮数界。
Inputs still missing for the target: 把低位压低或高位集中连接到真实算术。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 在条件高位上定量检验相交的必要程度。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-18
Lane / sub-task / target: A / 任意合批与高位支撑 / P196 与 (N)
Headline (one sentence): 真实二阶核若允许正比例小联合阶，必须在同一低位测度下强烈压低命中或出现高位相交对集中。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): 在 (I3) 下，σ=ν低×Haar高，每颗读至多 k 个高块，T 为 σ 期望命中，J 为高位相交的有序异标签对共命中和。T²≤kM(T+J)/(1−exp(−k)) 对所有固定 targets 同时成立。在 .399 窗 d=3 的正比例 D≤p^(.8005−η) 子集上，真实二阶统一余量蕴涵 (I6) 的压低或 (I7) 的 X^.0505/√log X 比值增益。
Hypotheses / conditions (verbatim): I3 的全部前提。用于子窗时 c=10、全零目标、实际二阶预算≤b<1，ρ、η>0 固定，高块为 q>(2X)^.25 的完整两轴块。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-02、13、17。自界熵计算在本报告内证明。
Proof location (section numbers of this report): INFORMATION.md §§3–4。
Most fragile step: 同一投影测度下对命中集合取最大不交子集。支撑相交是按素数高块，不按树的批次。
Numerical checks done (what, code location, result): code/information.py 以 7900 个固定低位条件检验最大不交数、组合式和两个熵不等式，含空支撑。
What this does NOT show: 未证 (I6)(a) 不可能。J 是 σ 下的量，不能把结论写作真实 Haar 单对普遍的大相关。
Inputs still missing for the target: 需要排除稀疏真实面板上的低成本压低或高度集中。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 确认能否在保留更多原生信息时仍有同窗相对覆盖。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-19
Lane / sub-task / target: A / 共用整数的相容性 / P196 与 (N)
Headline (one sentence): 共同整数、有限精度同余和任意预定有限族幂剩余商仍容许全空间覆盖。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE
Exact statement(s): 任意固定 m≥1、30|C，在充分远 S 的 P-WALL-09 表 I 上存在共同 A=3u^m、B=5v^m 实现同一覆盖，A,B 互素非完全幂，模 C 为 3,5。每个惰性 p>3 上任意 k|m 的全部积幂商类与原值相同。log max(A,B)≤log5+m(log8+6log(C∏_{p∈I}p))。
Hypotheses / conditions (verbatim): 底数对可随窗口变化。I 上要求 P-WALL-09 的局部性质及准确阶高度，I 外只对 C 与各 k 施加上述保留要求。非有效起点。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-09–10。
Proof location (section numbers of this report): GLOBAL.md §§1–2。
Most fragile step: 两次平方和必须互素表示以免给另一惰性素数引入零底数。
Numerical checks done (what, code location, result): code/global_pair.py 以 m=30 检查有限实现，P-WALL-20。
What this does NOT show: 不允许把共同底数结论与 P-WALL-09 的无限稀疏版叠加。不说明 3,5 的原生覆盖。
Inputs still missing for the target: 指明底数大小和固定跨窗整除的何种输入足够。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 考察还能否保留原生短整除在薄例外上的一致性。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-20
Lane / sub-task / target: A / 共同底数有限证书 / P196 与 (N)
Headline (one sentence): 一对保留全部 332397 个旧标签的整数在 68 个新标签上实现 77² 覆盖。
Claim type: FINITE COMPUTATION
Polarity: NEGATIVE
Exact statement(s): m=30，C 为 30 乘旧集素数之积，采用 GLOBAL (G1) 的整数对，在 c=01、固定 targets 下命中全部 5929 点，每项有独占点。
Hypotheses / conditions (verbatim): 旧集为 7≤p≤10^7 惰性素数，新标签为 cover.csv 的 77 表 kept=1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。fibrekit，P-WALL-08、19。
Proof location (section numbers of this report): GLOBAL.md §3。
Most fragile step: 先用未约化 C 定义整数，只有在表内求值时可把 C 模 P 化简。
Numerical checks done (what, code location, result): python3 -I -B -S code/global_pair.py，P 为 1602 bits，摘要 1b2ab99f4e09cee8d5e1fd96b18e707f9f2f0501600e45742f701c87b306cfea。
What this does NOT show: 不是原生证书，不检验巨型参数高度。
Inputs still missing for the target: 无，有限核查已完成。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 将该检查与相对模型的量词说明并列。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-21
Lane / sub-task / target: A / 固定正幂阶的素数供给 / P196 与 (N)
Headline (one sentence): 一个大小约 X^.121 的无平方因子模数有足够多的光滑惰性素数供覆盖表选取。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): 64|r，r≥2^128 充分大，X=2^(100r^16)，Y=2^(6r^15)。有 M 为 (Y,2^32 Y] 中 129r/64 个不同素数的积，使至少 X^.877 颗 S(X,1) 内 p 同时为 1 mod M、满足固定符号和小素数限制、原两阶均 >p^.49 并满足 μ_M 非零差无碰撞。
Hypotheses / conditions (verbatim): 固定 B₀≥5，模 B 的单位类为 MODEL §2 去掉大素数池。非有效起点仅依赖 B₀。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P193–195 的 (P1)、(P8)、(P12) 及 P194 的本原和证明，WINDOWS (A4)，GROWTH §2，P-WALL-09、13。
Proof location (section numbers of this report): SUPPLY.md §§1–3。
Most fragile step: 平均所有候选 M 及 Mℓ 时的重复导子、重复 M 与大模数上筛的区间常数。
Numerical checks done (what, code location, result): code/supply.py 严格积分上界 .04641，22848 个导子组合、11747 个小 (M,p) 组合。
What this does NOT show: 并未声称每一个 M 都满足，尚无关于原生方向的结论。
Inputs still missing for the target: 从真实 p 上的不同支撑装配全环面表。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 构造在全部改变处仍有固定正幂阶的覆盖。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-22
Lane / sub-task / target: A / (N) 的逐颗保阶反模型 / P196 与 (N)
Headline (one sentence): 真实光滑窗内存在两阶逐颗超过 p^.037、准确阶高度极小且覆盖全环面的局部底数表。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE
Exact statement(s): 固定前缀与 B₀≥5，充分大 64|r，X=2^(100r^16)。只改 I⊂S(X,1) 的 ≤X^.1201 颗，保留二次特征及 ℓ≤B₀ 的 primary 分量。每个改处及每个本原 ‖W‖∞≤2^(r/512) 的积幂平方阶 >p^.037。任一本原 W、e≥1 的新增准确阶对数和 ≤2^(−r/1024)‖W‖∞φ(e)。四类非零 fibre 至多两点，c=01 至多一点。存在固定 targets 覆盖整个共同环面，并有 (L5) 的全公共幂次数限制。
Hypotheses / conditions (verbatim): 全部素数真实，未改处用 3,5，改处由一对局部非零剩余同时定义四类全部 fibres，允许局部底数不同于原生 3,5。不要求在改处以外有逐颗正幂下界。起点对 B₀ 未有效化。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P55、TORUS §2、dossier §3，P-WALL-09、10、21。
Proof location (section numbers of this report): SUPPLY.md §§1–3，SELECT.md §§1–5。
Most fragile step: 两组分别删除短方向，所删的标量线还须用同一组的更少素因子补回，并防止准确阶与公共幂投影集中。
Numerical checks done (what, code location, result): code/supply.py 有理积分和组合检查。code/select_cover.py 以 128 个互异惰性素数覆盖 1001² 全部点，另核方向和投影计数，巨型参数仅查常数。
What this does NOT show: 不证明原生 (N) 为假，不推出原生 (N) 蕴涵某个大阶命题。没有把可变局部底数当成真正的小整数 3,5。
Inputs still missing for the target: 若要排除此相对模型，须加入能识别薄例外的额外信息。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 检验哪些稀疏的原生整除或投影条件能排除构造。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-23
Lane / sub-task / target: A / 逐颗保阶反模型的缩尺证书 / P196 与 (N)
Headline (one sentence): 真实窗口内的 128 个局部标签以逐颗正幂阶覆盖 1001² 个点。
Claim type: FINITE COMPUTATION
Polarity: NEGATIVE
Exact statement(s): X=10^9，M=1001，c=01，128 颗 p 的原阶均 >p^.49，替换后 h=g=D>p^.037，全部 1002001 点命中，顺序删至 98 颗每颗都有独占点。
Hypotheses / conditions (verbatim): 真实惰性 p，p≡47 mod 60，p≡1 mod 1001，S 内，底数及 targets 按 select.csv 固定。缩尺补表放宽方向互异。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。fibrekit，P-WALL-08、22。
Proof location (section numbers of this report): SELECT.md §6。
Most fragile step: 检测共同 M 上无非零差碰撞，核查每个末位块和删冗后独占点。
Numerical checks done (what, code location, result): code/select_cover.py，13010 个 terminal blocks、2880 个方向准确阶、16 个幂聚合、1939 个补表分组。摘要 ac2a49551ad516371171103cdc1cfaf648eef33f7b1d97b08dfb8ca1b0b6a2ee。
What this does NOT show: 非原生覆盖，不替代 (L2)、(L5) 的大参数证明。
Inputs still missing for the target: 无，有限证书完成。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 将此表与 P-WALL-08 的两种模型并列。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-24
Lane / sub-task / target: A / 接近满阶的对照背景 / P196 与 (N)
Headline (one sentence): 逐颗的大阶、每个固定精度最终完全相同的幂剩余商和全方向稀薄准确阶可以同时实现。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): X=2^j，X<p≤2X 且 p>10^9。任给正整数 m。可同时用与 3,5 相差 2m 次幂的局部底数，使两轴指数商等于原商与 m 的 gcd，所有本原方向有 (B2) 的逐颗下界。每个 ‖W‖∞≤2^(1+log(2X))² 的本原方向和每个准确阶在此窗的颗数 <ceil(128m(1+log(2X))²)。log m=o(log X) 时全背景的准确阶高度 ≤(‖W‖∞φ(e))^o(1)。
Hypotheses / conditions (verbatim): 素数均为惰性。一窗同一 m。只在上述条件下另造局部剩余，不宣称它们属于同一对小整数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。本次 WALL §1 的定义，初等 CRT、有限循环群与有限概率计数。
Proof location (section numbers of this report): BACKGROUND.md §§1–3。
Most fragile step: 先条件化两轴指数商，再同时排除短关系，最后统计同一方向同阶的跨素数重数。
Numerical checks done (what, code location, result): code/background.py 检查 2208 个分布及 99 颗较大素数上三套截断。
What this does NOT show: 不保证任意少量的改动，和 P-WALL-09 单窗的全体原生密度保留不同。
Inputs still missing for the target: 接入能判定避点的对照证书。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 把同一背景与 P-WALL-09 组合为两份不可由密度分开的数据。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-25
Lane / sub-task / target: A / 同阶同点数的有限正反对照 / P196 与 (N)
Headline (one sentence): 同一批素数、同阶同全部单颗点数，同一输入的并集可以是 66049 点或仅 641 点。
Claim type: FINITE COMPUTATION
Polarity: NEGATIVE
Exact statement(s): 在 S(10^9,1) 的 768 个 p 上取 TWIN_SAMPLE §1 的底数对，两组逐颗 h=g=257，全部 c,z 的 fibre 由第一轴仿射置换相连。c=01 固定同一 z 的并集为 66049 对 641。各自对 c,z 取最大后为 66049 对 1536。
Hypotheses / conditions (verbatim): 仅局部底数模型。四类和 targets 均按 fibrekit 定义转用相应底数。缩尺构造允许同阶重复方向。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。fibrekit，P-WALL-08、22 的无碰撞及点数论证。
Proof location (section numbers of this report): TWIN_SAMPLE.md §§1–2。
Most fragile step: 要同时给出正例全部目标的上界，以及达到上界的同一份固定 targets。
Numerical checks done (what, code location, result): python3 -I -B -S code/twin_panel.py，768 组底数、共同环面及两个达到上界的配置，摘要 8a02dc591a7673dad1fa8bae582a297b52490c997a92e5820e5960a7f1da33a9。
What this does NOT show: 未在此小表强加渐近高度条件，两组都不是原生素数上的固定底数。
Inputs still missing for the target: 兼容无限窗口、同阶方向互异和全方向高度的版本。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 将局部转向与主、补表结合。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-26
Lane / sub-task / target: A / 同阶面板的转向 / P196 与 (N)
Headline (one sentence): 单颗全部点数和增长范围内的准确阶保持不变，只改第一轴就能把全覆盖变为一致极小的并集。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE
Exact statement(s): 在 P-WALL-09 的同一批 ≤exp(r²/100) 个 S 素数上，存在两份共用所有 h,g、第二底数和全部单颗目标价的局部表。每个本原方向宽度 ≤r^(1/4) 及其所有倍数的阶逐颗相同。两份都满足 (M1)、(C1) 和同阶方向互异。负表有 c=01 的固定 targets 全盖。正表在任意 c,z 和 (T1) 的任一概率下并集 ≤r^−3，任意可预测合批顺序末步结算的实核二阶满足 (T3)。
Hypotheses / conditions (verbatim): r≥2^128 充分大，64|r，X=2^(2r^16)，按 MODEL §2 的非例外单位类。(T1) 为指定 s 位上概率密度 ≤2^s。只声明相对数据。起点对 B₀ 未有效化。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-08–11，P-WALL-17 的边际方法。
Proof location (section numbers of this report): TWIN.md §§1–3、5。
Most fragile step: 共用补表仍能避短方向。少数主表位置重排后，需重新验证任意公共幂的重数及准确阶的同时上界。
Numerical checks done (what, code location, result): P-WALL-25，code/twin_directions.py 在 q=5,7 用两种深度选择重排 232070 条，五种保留精度另查准确阶。
What this does NOT show: 不说明哪份代表原生底数，不据此断言真实数据可旋转或不需要大阶。
Inputs still missing for the target: 接入同一份背景，比较全素数的 (N)。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 检验两种集合是否都能有相同的大阶密度一信息。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-27
Lane / sub-task / target: A / 逐颗固定幂下界与同阶区分 / P196 与 (N)
Headline (one sentence): 即使逐颗有正幂阶下界，保留全部单颗点数和所有短方向阶仍允许相反的覆盖结果。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE
Exact statement(s): P-WALL-22 的负表可配同一批素数、逐颗同两阶及相同第二底数的正表。所有短至 Y^(1/4) 的本原方向及其倍数的准确阶逐颗相同。两边都有 (L1)、(L2)、(L5)。正表任意 c,z 在 (T1) 的任一概率下并集 ≤2^(−r/128)，并有 (T3)。
Hypotheses / conditions (verbatim): 64|r，X=2^(100r^16)，Y=2^(6r^15)，其它同 P-WALL-22 和 TWIN (T1)。依 B₀ 的起点未有效化。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-21–23、26。
Proof location (section numbers of this report): TWIN.md §§1–2、4–5。
Most fragile step: 必须保留在任一处已有短方向的整条记录，剩下每个 D 已有足够多的互异可用方向。
Numerical checks done (what, code location, result): P-WALL-23、25，code/twin_directions.py 检查保留短方向的准确阶和常数。
What this does NOT show: 不在任意给定 h,g 表上成立，不是原生反例。
Inputs still missing for the target: 要进一步处理真底数需跨素数的额外方向约束。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 检查正反两份在完整旧面板下仍能区分。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-28
Lane / sub-task / target: A / 两种相对数据的有限重放 / P196 与 (N)
Headline (one sentence): 保护短方向以后，实算仍存在同阶、同单颗点数、并集不同的模型。
Claim type: FINITE COMPUTATION
Polarity: NEGATIVE
Exact statement(s): P-WALL-25 的 768 颗素数，对本原宽度 1,2,3,5,8 五个阈值各转向一次。准确阶在相应范围内全部相同。c=01 的最大并集为 1534、2554、4594、10714、22954，负表均为 66049。另检查 q=5,7 的局部单射。
Hypotheses / conditions (verbatim): 只在标明面板，c=01 最大值分母均为 66049，允许重复方向。局部缩尺 K=4,L=1，保护半径 1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-25–27。
Proof location (section numbers of this report): TWIN.md §6。
Most fragile step: 为使每个重新选取的 target 固定，选择在全部零线之外且互异的补点。
Numerical checks done (what, code location, result): code/twin_directions.py，第二组短方向的一致性核过 928280 次。
What this does NOT show: 与四类最大值区分，B=1 的同号界是 1536。没有用缩尺代替高度论证。
Inputs still missing for the target: 无，有限检查完毕。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 将最简的 257² 例放入摘要。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-29
Lane / sub-task / target: A / (N) 在完整相对数据中的区分 / P196 与 (N)
Headline (one sentence): 所有标签逐颗同阶、同全部目标点数且几乎处处接近满阶，模型版 (N) 的真值仍可相反。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE
Exact statement(s): 在全部真实惰性素数上有两份表，至 10^9 用原生 3,5，改变处在 p≤Z 内仅有 Z^o(1) 颗（两表彼此比较）。逐颗同 h,g、同第二底数、同每个 c,z 的点数及各完整块的 trace 多重集。每个固定方向的阶两表最终相同，每个固定 k 的幂剩余商最终与原生相同。两表均有 (O1)，对所有固定 a<1 都仅 Z^o(1) 个 min(h,g)≤p^a 的例外，按光滑位数放宽的 (W0) 晚窗尾和趋零。正表对每个有限面板、任意 c,z 的真实并集归一化二阶 <.955，负表在任意晚尾部都有同一 S 窗 c=01 的固定目标全覆盖。
Hypotheses / conditions (verbatim): 按 MODEL §1 允许每颗有各自的一对非零底数。正表用 EXCESS (X1)，两表共用 BACKGROUND 和 TWIN 的稀疏版插入。相同的近满阶背景未指定为原生 3,5。插入窗依保护精度的起点未有效化。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-NTAIL-29–31、33 及 GROWTH (G15)，R01/S1 §§2–5，P-WALL-09、10、24、26。
Proof location (section numbers of this report): OPPOSITE.md §§1–5，TWIN.md §§1–3、5。
Most fragile step: 整份真实并集核中的背景子面板及特殊子面板都要在同一历史下估价，不能拼接独立优化的测度。
Numerical checks done (what, code location, result): P-WALL-25、28 的同阶有限正反检验，P-WALL-30 的原始四份整数收据复算，code/background.py。巨大窗口仅核参数与缩尺情形。
What this does NOT show: 两表同阶并不表示与真实 3,5 同阶。未证明原生 (N) 或其否定，也未证明其对原生大阶的必要性。
Inputs still missing for the target: 需要对固定小整数底数真正敏感、能控制稀疏簇相对方向的额外输入。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 检验一种沿共同支撑比较不同素数零线方向的原生约束。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-30
Lane / sub-task / target: A / 正侧前缀、参照与残差核对 / P196 与 (N)
Headline (one sentence): 复算四份整数收据及有理数合计，通过正面对照所需的费用接口。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE
Exact statement(s): P30 的 whole10、ex400、ordinary15、res1000 在原参数上全部逐字节重现。四类 (X10) 最大值 ≤.931578920450065，(X11) E 上界 16163532758915/144115188075855872，与 (O3) 合并给背景二阶 <.953。
Hypotheses / conditions (verbatim): R01 的 refined_cap.json 小面板包络作为固定输入。EXCESS (X1)，同原整数程序。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-NTAIL-04、13、29–31、33。
Proof location (section numbers of this report): OPPOSITE.md §§2、5。
Most fragile step: 原表 psi 采用未归一化价格，整数桶重建历史上界时要乘新的 κ 和 inflation。
Numerical checks done (what, code location, result): code/twin_replay.py 的 exterior、ordinary、excess、check 四条全部通过，逐份摘要见 §5。
What this does NOT show: 仅为同代码重放和合计，未独立重写全部旧计算或给出后续原生算术。
Inputs still missing for the target: 无，重放完成。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 作为 P-WALL-29 的有限接口。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-31
Lane / sub-task / target: A / 反向检验所需的真实素数 / P196 与 (N)
Headline (one sentence): 每个 b>e^(−1/4)/2 的光滑窗中都有正比例的真实素数容许贴近平方根的两阶分拆。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): 每个固定 j≥1，(S6)–(S7) 的每个半窗中至少 εL_j X/(100 log X) 个不同 p，p≡7 mod 12 且最大素因子唯一，规定的二素数积 M 略低于平方根，余因子另带 X^(3δ)<d≤X^(ε/2)，小素数幂部分 F≤X^(δ/10)。
Hypotheses / conditions (verbatim): 每个固定 j 分别取充分大的整数 X。ε=10^(−4)/j，δ=ε2^(−100/ε)，其余参数为 SWITCH §1。起点未有效化。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-NTAIL-134–135 的 (A4),(A11)、P193–195、GROWTH §2、SYMBOLS §3.1 的无条件非零部分，P-WALL-09、13、24 中列明的引理。
Proof location (section numbers of this report): SWITCH.md §§1–6。
Most fragile step: 非主字符按导子把额外互素条件放回两列系数。主字符在展开有符号的 c_k 以前不能作单边替换，须保留统一主系数。
Numerical checks done (what, code location, result): code/switch.py，分数夹界、6300 个平方权样本、49560 个字符核对、6 个 X 的全部真实缩尺半窗。
What this does NOT show: 没有 b 等于端点的正比例结论。没有把分拆当作真实阶。
Inputs still missing for the target: 要在这些标签上选底数并核对正表的充分性及全部方向高度。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 估计近根号两阶标签在同一实际历史下的高阶矩。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-32
Lane / sub-task / target: A / 实核七次交叉项 / P196 与 (N)
Headline (one sentence): 两阶近根号但低周期公因子小时，第七次矩能在任意合规历史下同时付清所有交叉项。
Claim type: PROVED
Polarity: POSITIVE
Exact statement(s): (H1) 标签对每个固定 c,z 有 ∑_q E_P t_{q,X}^7 ≤ 10^7 X^(−1/500)，容许多窗同轮。若其余标签在同一历史下的归一化二阶 <.955，则全体正部费用 <.965。
Hypotheses / conditions (verbatim): X=2^k，log X≥exp(10^7)，h,g | n=(p−1)/2，hg≥X，gcd(h,g)≤X^.0001，P⁺([h,g])≥X^.3894。互异真实 p 的局部有限域模型，或原生底数。(X1) 且逐步密度≤(1−δ_q)^(−1)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-NTAIL-20 (T1)、180 (B1)、EXCESS (X1)，P-WALL-24 的初等因子数估计。
Proof location (section numbers of this report): LIGHT.md §§1–2。
Most fragile step: 将 s_p=n_p/q 与实际低位 lcm 区别，后者只须整除前者。逐步求和按互异 s_p，所有重复元组保留。
Numerical checks done (what, code location, result): code/light.py 的精确常数、20402 组正部网格和 69984 个有序七元组通过。
What this does NOT show: 没有证明原生 S 都具有 (H1)，没有把此结论当成原生 T 或 (N)。
Inputs still missing for the target: 真实小指数与小 top 同时出现的频率没有给定。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 对正比例的光滑近根号模型使用此界，检查所有密度量词。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-33
Lane / sub-task / target: A / (N) 与实际正部的模型指数 / P196 与 (N)
Headline (one sentence): 在保留已知密度基线的相对模型中，实际正部与 (N) 对 H 的密度一必要指数恰为 1/2。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE
Exact statement(s): 两表全体惰性素数逐颗同 h,g、同 c,z 点数与同 trace 多重集，彼此只差 Z^o(1) 颗。都有 (O1)、所有固定幂商最终原生、任意趋零增量的超半阶密度一及除稀疏处外的 D=p^(1−o(1))。每个固定 c>1/2、b>e^(−1/4)/2 及任意固定奇模数上的惰性单位类在每个充分晚的窗均有 (L6) 的正比例 H<p^c。正面 (X1) 的真实并集正部对任一有限面板、任意固定 targets 总费用 <.965。负面任意晚可用 c=01 全盖。故有限域模型中有 (L7)。
Hypotheses / conditions (verbatim): MODEL §1 和 NOEXPONENT §1 的秩与密度输入。两表保留真实 3,5 至 10^9，在外允许逐颗局部底数。正面使用 EXCESS (X1)，全体同一历史。(L6) 起点未有效化，正部常数有效。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-09、24、26、29–32，P-NTAIL-134–135、193–195，P-NTAIL-29–31、33 及 P-WALL-29 的有限前缀输入。
Proof location (section numbers of this report): NOEXPONENT.md §§1–6，LIGHT.md §§1–2，OPPOSITE.md §§2–5，SWITCH.md §§2–5。
Most fragile step: 每个固定精度占有正比例而随精度变细总量趋零。用两轴独占部分控制所有混合方向的准确阶，在全表实际历史而非独立核拼接第七次矩。
Numerical checks done (what, code location, result): code/no_exponent.py，87496 次 CRT、4695 颗、150240 次方向、5004300 个轨道代表。code/light.py 和 P-WALL-30 的重放。
What this does NOT show: 没有把模型 req₁ 的上界赋给原生 3,5，也未否定固定例外比例下超半指数或其它 D、incidence 门槛。
Inputs still missing for the target: 对原生底数须有能分辨稀疏标签间相对方向的算术输入。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 寻找作用于多个标签的、对原生共同小整数底数敏感的约束。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-34
Lane / sub-task / target: A / 小光滑窗所需的近根号除数平均 / P196 与 (N)
Headline (one sentence): 把子集数倾斜到外层后，半点两侧的除数质量在绝对差的倒数平均下趋同。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): Δ=2^(−K)，α=Δ^6，三角核 g± 如 REFLECTION §1，对全部由 (X^α,X] 中不同素数组成的 T（含 1）有 lim_K lim_X α²∑_T |∑_{M|T}2x_M(g_−(x_M)−g_+(x_M))|/T=0。
Hypotheses / conditions (verbatim): K≥100 为整数，先令 X→∞，x_M=log M/log X。绝对值在同一个 T 内作差后取。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。GROWTH §2 的初等素数调和估计。Poisson 极限、有限标记恒等式与所需 Fourier 积分均在文内推导。
Proof location (section numbers of this report): REFLECTION.md §§1–6。
Most fragile step: 2^ω(T) 的倾斜给强度 2。须先固定足够多的分段人数再积分位置，未声称平均平方在不条件化时同样可求和。
Numerical checks done (what, code location, result): code/reflection.py，924 个多重集、6468 个数值乘子、256 个真素数子集上精确转权及常数检查。
What this does NOT show: 不保证逐个 T 接近，尚须给出到素数的换测度。
Inputs still missing for the target: 由坏大素因子作独立变量对不光滑标签上筛。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 计数 b<1/3 的惰性光滑素数并回测共享阈值。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-35
Lane / sub-task / target: A / 含全部小素数幂的极光滑窗 / P196 与 (N)
Headline (one sentence): 每个固定 b>e^(−1/2)/2 在 P193 的非例外进程都有正比例的惰性光滑素数，尤其可取 b=.304。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): 存在 c_b>0,Q_b 使 |S_b(X,d)|≥c_b X/(φ(4d) log X)，要求 p−1 的所有素数幂因子均≤X^b。
Hypotheses / conditions (verbatim): 固定 b>e^(−1/2)/2，Q≥max(10^8,Q_b) 为整数，Q^8≤log X≤Q^12，奇 1≤d≤exp(Q/100)，P193 的 f(Q) 不整除 d。起点未给数值，作障碍用。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-13、21、34，P-NTAIL-134–135 (A4),(A11) 证明、193–195、GROWTH §2。
Proof location (section numbers of this report): HALVES.md §§1–7。
Most fragile step: 不光滑时取唯一大素因子作双式变量，先按其余部分把补数价格移到右侧，按 (R12) 的绝对差付款。筛中保留整除模数的素数处的单根，确保全部 d 的一致性。
Numerical checks done (what, code location, result): code/halves.py，常数、60 组混合平方权、900 个根数及 25 个真实窗。(R1) 另有 code/reflection.py。
What this does NOT show: 端点和文献最优性未断言。本身不是原生大阶定理。
Inputs still missing for the target: 须代回现有各计价类，尤其 j 无界的临界价。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 用小于 1/3 的窗口检查联合阶及第三幂 incidence 的算术要求。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-36
Lane / sub-task / target: A / 所有矩和真实正部的最终门槛 / P196 与 (N)
Headline (one sentence): 任意高次的共享阈值相加报价仍遇到联合阶超 2/3 的正比例要求，实际 (N) 也有共同测度的同幂 incidence 必要条件。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): 固定 b∈(e^(−1/2)/2,1/3)。S_b 上 A_j=1−b+b/j，无界混合极限 A∞=1−b。原价二次 req≥1−e^(−1/2)/4。第三幂、平方根相加价格对 H 的必要指数分别 3A_j/4、(A_j+1/2)/2，最大 w 对 D 在 d=3 上是 A_j。D4、行价门槛 3(3−2b)/10、1−2b/3 含端点。实际核与直接 (N) 有 (J7)。
Hypotheses / conditions (verbatim): 各类逐一采用 WALL §3、TARGETS §§1–3、MOMENTS §2 (J2)–(J3)、CAPS (C0)、INFORMATION (I1)–(I3) 的相应前件。对所有固定 targets，S_b 子窗密度一只给原 S 正比例。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-02–03、06–07、11、14–15、17–18、35，P-NTAIL-189 的前件。
Proof location (section numbers of this report): LIMITS.md §§1–5。
Most fragile step: D 是联合阶；一般 W 的倒数和与逐窗比例不同。(J7) 只给共同测度，不可偷换到 Haar。
Numerical checks done (what, code location, result): code/thresholds.py，八条极限十位夹界、七种 b 的矩比较、5 个真实窗口逐素数清幂检查。
What this does NOT show: 不能把所有实际正部或 (N) 纳入相加阈值，尤其没有得到原生 (N) 的固定 H 超半密度一结论。
Inputs still missing for the target: 需分辨多标签共同测度与单颗点数。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 比较共同测度的各个投影与稀疏全覆盖。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-37
Lane / sub-task / target: A / (N) 本身的同时 incidence / P196 与 (N)
Headline (one sentence): 若每份 targets 都可避，则一份共同测度在所有子面板上的最大命中对数和均不超过该投影的实际熵。
Claim type: PROVED
Polarity: POSITIVE
Exact statement(s): 任给避点分布族 Q_z，存在一份混合 π 使 (U1) 对所有标签子集及支撑超集同时成立。直接 (N) 给 (U2)，有相容的全体有限维版本。实际树允许按目标变序，经 (U5) 必有一笔分给接触节点的混合测度份额和公用位置，若二阶预算 B<1 则满足 (U6)。
Hypotheses / conditions (verbatim): 任意有限面板、一个固定 parity、每份固定目标向量均有避点，支持于避集的任意 Q_z。实核版本另要求 WALL §3 的真实核且 c_z>0。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-17 的投影核，P-WALL-35–36 只用于光滑窗推论。其余有限熵与权更新均有证明。
Proof location (section numbers of this report): COMMON.md §§1–5。
Most fragile step: 独立先验只在每一步使用，最终混合无需独立。子面板熵和所有标签最大目标必须在同一 ν 下计算。
Numerical checks done (what, code location, result): code/common.py 原生四类共 9548 个目标向量，七个投影的最小余量 >.287。23 颗模型的 237 种子集人数，Haar 失败，共同测度最小余量 >.697。
What this does NOT show: 不迫使 Haar 最大权变小，不给出由共同测度直接反推原生 (N) 的充分性。
Inputs still missing for the target: 检验这种必要的多标签结论是否超出了单颗信息。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 在同阶正反表上作局部投影熵反证。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-38
Lane / sub-task / target: A / 共同测度的相对障碍 / P196 与 (N)
Headline (one sentence): 即使每颗的全部目标点数与两阶相同，正比例子窗的最小共同测度负荷与投影容量之比仍可一面有界、另一面趋于无穷。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE
Exact statement(s): 对固定 c=01，V=S_.304(X,1)，有两对完整数据分别满足 P29、P33 的结论且沿一串 X 有 (U8)。负表不同组固定目标拼合为每点至少 J 次命中，正表任意固定 targets 满足 (U10)。另有只在稀疏集外取原生数据的负例。
Hypotheses / conditions (verbatim): 非有效起点。每次先定 B₀，再取 r 为 64 的倍数且为完全平方，r≥2^512，X=2^(2r^16)，J=r^(3/2)，(U7) 允许对非空子集取最大。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P193，P-WALL-09–10、26、29、33、35、37。
Proof location (section numbers of this report): MULTIPLE.md §§1–3。
Most fragile step: 供给中的 B 不整除 p−1，只在基础级数加入并让双式上界损失固定 φ(B)。先定 B 再选核精度。所有组共用至多 64Kr 个数字。
Numerical checks done (what, code location, result): code/multiple.py 的组交叠 10626、1221、35 和大参数尺度检查，P-WALL-39 的有限例。
What this does NOT show: 不否定去掉子面板最大后的整窗上界，不能用作原生 3,5 的反例。
Inputs still missing for the target: 如要判定原生 (N) 须有跨标签的兼容性信息。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 检验有限面板的共同测度界。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-39
Lane / sub-task / target: A / 极光滑窗有限检验 / P196 与 (N)
Headline (one sentence): 同一批 1248 颗真实光滑素数上，改第一轴的方向足以从每点八重覆盖变到四类目标均可避。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE
Exact statement(s): S_.304(10^9,1) 的所选标号，模型 h=g=53，负表 c=01 固定 targets 命中全体 2809 点至少 8 次，正表异号和同号目标的并集最大分别为 1300、2496。负表不满足 (U2)，正表满足。
Hypotheses / conditions (verbatim): 每颗用 53 阶元 w，底数 w^t,−w。方向可重复。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。fibrekit.py，P-WALL-25、37 的定义。
Proof location (section numbers of this report): MULTIPLE.md §4、code/multiple.py 和 code/receipts/multiple.csv。
Most fragile step: 真实标号和局部模型输出要区分。面板上界对所有固定目标，达界只需一份。
Numerical checks done (what, code location, result): 按整数幂、阶、光滑性与全部实际命中核对，1248 颗全过，CSV SHA-256 2468500d253f050f6cf77cf7cae5af3291b25a9b17722fbb0e92f5941db395b5。
What this does NOT show: 不验无限高度条件，不表示原生负面板。
Inputs still missing for the target: 无，有限检验。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 审计相对障碍中真实局部信息的边界。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-40
Lane / sub-task / target: A / 大阶反例的无条件供给 / P196 与 (N)
Headline (one sentence): 在 p−1 的小素因子池内任意指定一部分，可以从其外取整个超平方根阶或从其内取这个阶中至少 X^.488 的部分。
Claim type: PROVED
Polarity: POSITIVE
Exact statement(s): RESERVE §1 引理。可预限标记素数倒数和 <ξ，S_.4(X,1) 给 ≥cX/log X 个互异真实标号，D=qLt 介于 p^(.5+7δ) 与 X^.501 之间，q 为最大素因子。对临时子集 E 一致。
Hypotheses / conditions (verbatim): 固定 ξ>0、整数 B₀≥5，I=(u,v]，I'=(u,v/10]，v=10^−4，u=2^−256v，δ=u/10。取 (K1) 的单位类、粗糙无平方因子条件。起点未有效化。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P193–194、P135；P-WALL-09、31、35 的平均估计证明。
Proof location (section numbers of this report): RESERVE.md §§1–4。
Most fragile step: 非主项只用一颗遍历区间的 q，固定模 2B 的三类相容后再展开。1/L 有固定正和，不可把标记稀薄度和 X 同时取极限。
Numerical checks done (what, code location, result): code/reserve.py 7313 个准许 R、1096 个带权和、883 颗候选标号。三素数积的缩尺二择一穷举 2048 个 E，最小数 37。
What this does NOT show: 只供给整除条件，不声称原生 h 或 g 具有选取的方向。
Inputs still missing for the target: 由预先固定的抽样同时处理所有指数输入。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 在两阶相同且超过根号的真实素域内做全覆盖和实际核正反检验。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-41
Lane / sub-task / target: A / 每颗都大于平方根的覆盖 / P196 与 (N)
Headline (one sentence): 即使每一颗修改后的两阶都超过一个固定的超平方根幂，仍有任意晚的同一光滑窗能多重全覆盖，也有逐颗同阶同点数的正表，真实二阶可任意小。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE
Exact statement(s): HIGHORDER §1。固定 δ=10^−5·2^−256。改 ≤X^.651 颗 U⊂S_.4，h=g=D>p^(.5+7δ)，短本原方向均有全阶，所有准确阶与公共幂满足 (K7)、(K15)。负表一份 c=01 targets 处处至少 X^.03 重，C(S_.4)≥X^.016。正表全部固定 targets 的真实并集 X1 二阶 ≤3ξ。
Hypotheses / conditions (verbatim): 固定 B₀≥5、B₁≥1、ξ>0，X 充分大，起点未有效化。真实有限域内允许分素数改局部底数，按 RESERVE 的预置记录池取样。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-NTAIL-20、P55，P-WALL-09–10、26、29、38、40。
Proof location (section numbers of this report): HIGHORDER.md §§1–7。
Most fragile step: E 和有利记录仅用于估计命中概率。先抽点后定底数和一个 target，按同 D 删重零线最多损失一半。稀薄标记只在正表预定。
Numerical checks done (what, code location, result): code/high_order.py 核对幂，p=358667，D=1309，12960 个准确阶频率，1713481 个输入穷举与 44 组两表完整 fibre。另见 P40 的任意子集测试。
What this does NOT show: 不规定原生 3,5 的跨标签小整数关系。有限几何检验不证明存在可实际列出的这类整窗。
Inputs still missing for the target: 原生结论仍需超出已列信息的跨标签约束。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 放回近满阶背景，检查逐颗超半的完整正反模型和加法账。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-42
Lane / sub-task / target: A / 逐颗超半的完整同阶两表 / P196 与 (N)
Headline (one sentence): 每个固定方向最终逐颗超半、每个小于 1 的阶指数都密度一、所有已得光滑窗放宽总量测试都通过，(N) 仍可有相反真值。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE
Exact statement(s): 第一对 H± 满足 (K16)、(O1)、所有 β>.302 的 (W0)、(Z1) 放宽尾任意小，一面实核二阶 <.955，一面任意晚覆盖且 (U7) ≥X^.016。第二对 H′± 以 (K17) 逐颗保护替代 (K16)，保留 (L6) 和 (L7) 的相对 req₁ 等式，一面正部 <.965、一面覆盖。两对各自逐颗同 h,g、点数和 trace，差异 ≤2Z^.651。
Hypotheses / conditions (verbatim): HIGHORDER §8 的全部真实惰性素数上的局部底数模型，二进选窗、B₀,B₁ 逐窗增长。每种正表对全部有限面板、所有固定目标。起点未有效化。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-24、29–30、32–33、37、40–41；EXCESS、GROWTH 见 P-WALL-29。
Proof location (section numbers of this report): HIGHORDER.md §8。
Most fragile step: 先固定每窗的稀薄度再选起点。第二对用正部并保留同一历史，一般不声称全体二阶界或 (W0)。
Numerical checks done (what, code location, result): code/high_order.py 重放单窗并用分数核两项预算；背景前缀收据 P30，近根号插入 P32–33。
What this does NOT show: 不证明原生阶逐颗越过平方根，也不以改变过的两表决定原生 (N)。
Inputs still missing for the target: 要判定原生结论仍需真实跨标签兼容性。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 区分子面板障碍和正比例整窗本身的约束。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-43
Lane / sub-task / target: A / 整窗共同测度的原生上界 / P196 与 (N)
Headline (one sentence): 在原生面板上共用一个素数方向和一个单位倍数，零线总价可由高度控制，非零目标可由 Haar 最大值和一个投影余项控制。
Claim type: PROVED
Polarity: POSITIVE
Exact statement(s): DIRECTIONS (U11) 全部子面板同时成立，(U12) 下所有 L_A≥L/√V 的子集都通过 (U2)。两类条件可删去非零总价假设，特别含双轴等阶情形。
Hypotheses / conditions (verbatim): 真实惰性素数的任意非空面板 ⊂(X,2X]，V=log X≥20000，8max(L,e^16)≤Y≤exp(2V)；(U12) 另用 V≥10^8、L≥X^.30、最大 gcd≤X^.89、非零最大值和≤L/V^5。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-NTAIL-20、472 §1.1，PINNED (R1)；P-WALL-15、37。
Proof location (section numbers of this report): DIRECTIONS.md §§1–4、6。
Most fragile step: 一次取 i,j,σ,t 全窗共用。固定点确定 t 的周期，行列式间距给可用方向数，取对数前另证单颗最大值。
Numerical checks done (what, code location, result): code/directions.py 四个单位版原生窗，逐投影和所有有质量的 targets，末窗检查 538688 个点。
What this does NOT show: 没有通过所有小支撑，单一共同测度测试不充分，不替代真实 avoidance 核。
Inputs still missing for the target: 若要得到更强障碍，需保留实际小支撑或使用非零目标。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 去除 Y 与全部支撑量的耦合。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-44
Lane / sub-task / target: A / 方向在本地非单位时的整窗估计 / P196 与 (N)
Headline (one sentence): 整窗上可使用短于全部支撑对数的方向，等阶 D≤X^(7/9) 的对数总量降到 X^(7/27) 乘对数因子。
Claim type: PROVED
Polarity: POSITIVE
Exact statement(s): (U16)、(U17) 对原生素数的共同测度。取 Y=X^.30，若 gcd≤X^.90 且 W_+≤X^.30，则 L_A≥X^.301 的子集同时通过 (U2)。等阶 h=g 时可对 (U11) 去掉 Y≥8L，特别有 (U17)。
Hypotheses / conditions (verbatim): 原生素数面板与 P43 相同，V≥10^8，X^(1/4)≤Y≤X。等阶 (U17) 还用 D≤X^(7/9)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-43 与其依赖。
Proof location (section numbers of this report): DIRECTIONS.md §§5–6。
Most fragile step: 双轴同时降阶至多 Y 倍时要按非零有序差而非均匀点数估计。等阶时两坐标共同恢复 t。
Numerical checks done (what, code location, result): code/directions.py 四个全部版原生窗。末窗 7980 个方向三种情形为 5148、2612、220，点次 6541920，各类别方向上界全过。
What this does NOT show: 没有证明真实核二阶所需的平方根总量，也不证明全部非零 Haar 最大值和已经达标。
Inputs still missing for the target: 近满两阶的 gcd 主项和小支撑分别待判。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 检查哪些原生窗有足够多的实际数字。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-45
Lane / sub-task / target: A / 实核整窗求和 / P196 与 (N)
Headline (one sentence): 联合阶接近满阶时，用 n/q 的互异性和多陪集标记可直接支付一批两阶各自欠缺不同因子的标签。
Claim type: PROVED
Polarity: POSITIVE
Exact statement(s): 在 (Y1) 下，q≥V^40 且 s≤.5，或 .5<s≤.5+.75Q−ε 可按 §1 付二阶。Q≥ε 且 s≤max(.5+Q,(3+λ)Q)−ε，λ 指 q 在两阶中共有，则按 (Y3) 付标记部分一阶、余下部分任意固定高次，含自项。
Hypotheses / conditions (verbatim): SHARED §1，X=2^k，V=log X≥2，0<ε≤.001。原生或局部非零底数，全部固定 targets，同一 (X1) 逐步密度上界下任意历史。常数有效。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P180、225、276、361；P-WALL-32 的约数界。
Proof location (section numbers of this report): SHARED.md §§1–3。
Most fragile step: 高占用格按完整环面命中取并，前项补到两轴共同周期后才用 (Y6)，m_p=n/q 的互异性来自真实标号。
Numerical checks done (what, code location, result): code/shared.py 5236 组 targets，9468 个投影，27 个真正标记，5528 个有序对和 521 个前缀组。
What this does NOT show: 不把 (Y1)–(Y2) 当作原生 S 的无条件输入，(Y3) 不直接给二阶。
Inputs still missing for the target: 整窗分配与绝对费用拼接。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 寻找两个不交的阶缺因子，覆盖几乎所有实际 p−1 的因子形状。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-46
Lane / sub-task / target: A / 真实因子形状的分配 / P196 与 (N)
Headline (one sentence): 几乎所有 S_.46 标号可把两个互素且各自不小于 X^(2/9−ε) 的完整素数幂乘积配在 (Y2) 以内或小 q 二阶范围。
Claim type: PROVED
Polarity: POSITIVE
Exact statement(s): 固定 0<ε≤.001 和整数 B≥3。除 (20000ε+o(1))X/log X 颗外，n=F A B′ C′ 满足 (Y7)、F≤log X、q=P⁺(n)≥(log X)^40 和 ω(n)≤3 log log X。四因子两两互素，F 为 ≤B 的完整 primary 部。Q<ε 时可有 s<1/2。
Hypotheses / conditions (verbatim): X=2^k，S_.46(X,1)，按 PACKING §§1–2 的权与分组，起点未有效化。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P195 (P8)、GROWTH §2 初等素数和；对接 P-WALL-45。
Proof location (section numbers of this report): PACKING.md §§1–2。
Most fragile step: 区间 [4,5] 无子集时，同一项数的中项子集只能整体落在一侧。只在差一完整单位的交换论证中用严格不等号。
Numerical checks done (what, code location, result): code/packing.py 在 652074 个分拆上按间隔筛选后分配，20 个临界样本，30852 个惰性标号按 n 缩尺回代。
What this does NOT show: 未对原生 9,25 的阶指定这些缺因子。
Inputs still missing for the target: 局部赋值、同时的高度和完整窗口。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 从 (Y7) 建立正比例 req 的相对上界。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-47
Lane / sub-task / target: A / 对原 S 的正比例 req 上界 / P196 与 (N)
Headline (one sentence): 在同阶正反模型中，正表实核正部可付且原 S 上 H 的每个高于 7/9 的指数只有密度零，两表仍有相反的 (N)。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE
Exact statement(s): 在 P42 第二对保留的约束下另有两表 W± 满足 (Y9)。W+ 真实 (X1) 正部 <.965，W− 任意晚固定覆盖。相对模型中 (N) 和该正部预算的 req≤7/9，req₁=1/2。两表各自保留 (K17) 及 (L6)，D=p^(1−o(1)) 除 O(Z^.651) 颗，所有方向准确阶满足 (O1)。
Hypotheses / conditions (verbatim): WHOLE §§1–2 的完整局部底数表，真实前缀至 10^9。正表任意固定 parity 和 targets。上界要求模型类含正表，req₁ 下界还用分布基线。起点未有效化，费用常数有效。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P195；P-WALL-24、29–33、41–42、45–46。
Proof location (section numbers of this report): WHOLE.md §§1–4。
Most fragile step: C′ 与 e 的 gcd 在分组内固定；正部划分须按二进窗共同分摊，在同一历史上调用费用。
Numerical checks done (what, code location, result): code/whole.py 验 5528 颗标号的方向与分组，18522 个分摊，P46 另验缩尺 (Y7)。
What this does NOT show: 未给出固定 3,5 的 H 上界、(N) 或 T。未断言该正表的实际二阶必小。
Inputs still missing for the target: 欲进一步分离正比例要求，需要减少共用因子在次大素数处造成的条件损失。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 检验提前启动与 1/4 的两组缺额。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-48
Lane / sub-task / target: A / 各缺四分之一的共同截点 / P196 与 (N)
Headline (one sentence): 两轴可各缺 1/4−ε，同时在最大的数颗共同因子上预留足够提前分担的余量。
Claim type: PROVED
Polarity: POSITIVE
Exact statement(s): 0<ε≤.001，ξ=ε^4。在 (ZQ1) 的三个选择下，总量∈[1−ε,1]、最大项≤.46 的正权列可给两个不交组，各重介于 θ=.25−ε 与 2θ。S_.46 的实际完整幂对应失格数至多 (160ε²+o(1)) X/log X。
Hypotheses / conditions (verbatim): QUARTER §1，最大项<θ 时所有 ≥ε 的项两两差至少 2ξ；原生部分仅用 p−1，固定小素数截点，起点未有效化。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-46 §2 用到的 P195 和 GROWTH §2。
Proof location (section numbers of this report): QUARTER.md §§1–2。
Most fragile step: 低部不能对分才会出现奇数个中项；末步用高部所有子集与补集，跳过的区间严格长于最大项。
Numerical checks done (what, code location, result): code/quarter.py 对 652074 个分拆扰动后全检，其中 790 份输出使用提前截点。另查 12 种近等份。
What this does NOT show: 尚需支付提前分担费用，不能对原生 h,g 指定分解。
Inputs still missing for the target: 在同一核下做提前截点的高矩收费。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用 P268 与 P45 在共同历史下拼接。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-49
Lane / sub-task / target: A / 提前报坏的可预测树 / P196 与 (N)
Headline (one sentence): 在同一正部核中可以靠多个共同高素数控制初值，只为首次报坏付费。
Claim type: PROVED
Polarity: POSITIVE
Exact statement(s): 在 (Y1)、(ZQ7) 下，S=X^z，按批使用提前启动的 (J4) 与全部真实终轮并集，首次报坏后不再收费。初值满足 (ZQ8)，各批和普通标签的合计满足 (ZQ6)。
Hypotheses / conditions (verbatim): EARLY §§1–2，依 (X1) 逐块，m≥2 整数、C≥(4R)^(1/(m−1))、0<η≤1/6、同轮 η 合计≤δ。各批至少一高素数；0<γ≤z；可用任意局部底数与固定 targets。常数有效。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P180、225、268；P-WALL-45。
Proof location (section numbers of this report): EARLY.md §§1–2。
Most fragile step: 只在启动后按未归一化的存活子概率用下降式。初值每个高部素数 l 都使用 n/l 的互异性。
Numerical checks done (what, code location, result): code/early.py 96 棵树，16872 个父节点，1284256 个存活叶子，744 个投影。
What this does NOT show: 没有证明取消提前预警之后的 (X1) 真实并集也达到同一上界。
Inputs still missing for the target: 接入全部窗口，核验阶的分布。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 以 (ZQ1) 选择实际截点，给出相对 3/4 的要求。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-50
Lane / sub-task / target: A / 对原 S 正比例要求的进一步分离 / P196 与 (N)
Headline (one sentence): 提前报坏的树和 (N) 的模型 req 至多 3/4，低于 P196 原密度一要求，同阶同单颗点数仍容许任意晚全覆盖。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE
Exact statement(s): 两完整表 Q± 保留 WHOLE §1 的共同约束，各有 (ZQ9)。Q+ 在 (X1) 参数下按 EARLY 首报停止的正部 <.965，对任意有限面板和所有固定 targets 有 (N)。Q− 在任意晚尾部全覆盖。相对模型中 (ZQ10) 成立，有趋零增量输入时 req₁=1/2。
Hypotheses / conditions (verbatim): THREEQUARTERS §§1–3 的局部底数与精度选择。模型类须含正表。真实惰性素数与前缀至 10^9，起点未有效化，费用常数有效。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P195、268；P-WALL-32–33、41–42、45–49。
Proof location (section numbers of this report): THREEQUARTERS.md §§1–3。
Most fragile step: 用完整低位 gcd 后共有的高部从分子扣走；每个高素数都能按 n/l 计数。精度趋零的阶分布另需两颗近四分之一次幂的计数。
Numerical checks done (what, code location, result): code/three_quarters.py 在 48 颗九项标号上证明只用 top 的 (Y2) 不过，提前主幂有严格余量；48 颗四项另查。code/early.py 核联合预算。
What this does NOT show: 不将提前报坏归给未经改动的真实 (X1) 正部，也没有给出原生 3,5 的 req 上界或 A 档。
Inputs still missing for the target: 对原生问题仍需底数特有的跨标签信息。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 区分允许提前报坏与只收真实并集的可达范围。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-51
Lane / sub-task / target: A / 原生 S 的宏观素因子权 / P196 与 (N)
Headline (one sentence): 固定一颗约 X^.453 的素因子后，对余因子所有固定幂以上的素因子集合的非负函数可用 4.001 倍整数平均。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): 按 MACRO §1 的两种归一化，任意有界非负大素因子集合函数满足 (MZ1)，由 ≤X^.04698 的无平方因子除数线性组合给出的有界系数权满足 (MZ2)。
Hypotheses / conditions (verbatim): X→∞，v=.45299，w=.453，b=10^−8，q 是 (X^v,X^w] 素数，R 奇，X<1+2qR≤2X。函数可依赖 X，固定绝对上界，不额外依赖 q。未有效化起点。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P135、193–194；P-WALL-31 §§2–3、35 §2 用到的平均与原始证明。
Proof location (section numbers of this report): MACRO.md §§1–4。
Most fragile step: 短商上不能把带符号 Selberg 系数逐个粗估。用两份 Bernoulli 实验给主项 (MZ5) 后才舍去。
Numerical checks done (what, code location, result): code/macro_sieve.py 检 16384 个概率比、2091 个平方权、1258 个 CRT 计数和四套整数与真素数窗。
What this does NOT show: 不对依赖 q 的任意权和小素因子的任意函数给同一比较。
Inputs still missing for the target: 同时限制光滑性和平方根附近的除数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把平方权减去保留示性后使用 (MZ1)。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-52
Lane / sub-task / target: A / 原生正比例指数的数值下界 / P196 与 (N)
Headline (one sentence): 无需任何判据，原 S 每个充分晚的窗都有至少 5·10^−14 X/log X 颗标号的两轴阶均大于 p^.5002。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): 原生 3,5 的 (GQ1) 成立，还可同时要求 (p−1)/2 在 [X^.499799,X^.500201] 没有除数。所有 req(C)≥.5002，恒真前提亦可。
Hypotheses / conditions (verbatim): S=S_.453(X,1)。所有充分大的整数 X，起点未有效化。无 targets 限制。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P135、193–195；P-WALL-35 §3、51。
Proof location (section numbers of this report): DIVISOR_INTERVAL.md §§1–5。
Most fragile step: 预筛平方权只在减去保留示性后才付换元上筛常数。大素因子留下的短商用 (GQ4)，不把 (GQ5) 套到 0。
Numerical checks done (what, code location, result): code/band.py 向下取整 1718 步，极限预筛比例 >.99442，余量 >.015。code/native_gap.py 六个窄段 q 的整窗实测，最大一组 10270 颗 S 中 10123 颗过加宽空档与两阶。
What this does NOT show: 比例很小，没给 .5002 的密度一或多数，也没达到 P196 需要的幂。
Inputs still missing for the target: 若要覆盖任意多数，需要控制更大范围的除数，或用 P-WALL-04 的非数值增量。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 区分多数的显式超半增量与每颗共同投影预算。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-53
Lane / sub-task / target: A / 增长进程上的显式多数 / P196 与 (N)
Headline (one sentence): 原生 S 对每个合格 d 均有有效的超半多数界，加入这一项仍不能区分同阶正反表。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): (Q1) 下 (Q2) 成立。P196 进程中 V=log X≥10^240 时，每个 S(X,d) 至少 99.99% 的标号同时有 min(h,g)>p^(1/2+10^−200)、D>p^(2/3+10^−200)。相对表在各自充分晚的 (Q1) 上也通过。
Hypotheses / conditions (verbatim): 原生全体惰性素数。计数上界只需 d 奇且 (Q1)。换算 S 比例另用 P193、P195 的 X,Q,d 和非例外条件。起点对原生有效，对相对表可未有效化。无 targets 限制。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。GROWTH §2、P195；P-WALL-15、35 (R13)、42、47、50、52。
Proof location (section numbers of this report): MAJORITY.md §§1–5、7。
Most fragile step: 取不含最大素因子的除数或补除数。以最大素因子作上筛变量，以子集中的另一因子作区间标记；在固定 k 下取小，再以 2^s 倾斜。
Numerical checks done (what, code location, result): code/majority.py 有理数夹 γ、核全部常数。5115 个子集，50 个固定项数。另 16 颗经阶 p−1 证素的 601 位二进制素数逐除数核 (Q3)，两个区间均用到补除数。
What this does NOT show: 任意多数不等于固定幂密度一。没有给出 P196 所需的 .7734。
Inputs still missing for the target: 在大阶必要性上，超出本基线的是指定幂或要求同一幂的例外趋零。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 把此计数的幂节省折算为临界处的纯总量测试。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-54
Lane / sub-task / target: A / 原行价与目标价的幂端点 / P196 与 (N)
Headline (one sentence): 若 (W0) 成立，H>p^.7735 在原 S 中密度一且可加任意趋零增量，固定窗上的其他单阶幂也能取端点。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): (E1) 对任一 p−1 的除数有效。密度一端点可取并可加任意趋零量，正比例在单张表上则可再提高一点。(E2) 对原 (W0) 的任一合格进程成立。
Hypotheses / conditions (verbatim): (Q1)，0<κ≤1/3，κ≤a≤1−κ，Δ≤κ/32。换算比例需样本≥ρ W；(E2) 另须 P196 进程、(W0)、Δ≤1/160、ΔV≥log(4d)+2log V。任意目标按相应判据的守恒条件，不能移给真实并集。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P195–196；P-WALL-02–03、07、14、36、53。
Proof location (section numbers of this report): ENDPOINTS.md §§1–3。
Most fragile step: 正比例极限中细窗下限可退化。真正 incidence 和两阶产品均不能直接作为 (E1) 的除数。
Numerical checks done (what, code location, result): code/endpoints.py 的 222208 个除数标尺组合及 8 行真实窄带计数。X=10^6 的 S 中 882 颗有近门槛除数，6 颗 H 在窄带内。
What this does NOT show: 不改变原 (P13) 数值，不推出 .7735 对原生无条件成立，也不封闭正比例极限 .848367… 的端点。
Inputs still missing for the target: 一般非零价 (D8) 的倒数和仍不足以给逐窗结论。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 看反向的无条件总量是否也在临界可和。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-55
Lane / sub-task / target: A / 放宽轮数时的反向端点 / P196 与 (N)
Headline (one sentence): 原生的 ∑p^(−1/3) max w_p^c 有有效可和尾，因此纯 j 次总量检验在 b=j/(3(j−1)) 的等号处也通过。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): (E3)–(E5) 成立。log X₀≥10^8 时 (E4) 右边 2^27(log X₀)^(−1/70)。对固定 j≥4、j/(3(j−1))≤b≤.453，所有两两不交子面板的 (E5) 和有效趋零。
Hypotheses / conditions (verbatim): 底数 3,5，惰性素数，(E5) 仅指以 23 X^b/log X 放宽支撑数的必要下界。先取每颗四类全部 targets 最大值。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P20；P-WALL-15、16、36、53。
Proof location (section numbers of this report): CRITICAL.md §§1–2。
Most fragile step: 例外集优化时以两条不同累计高度统一变成 ρ^(1/3)；总量检验的下界是按放宽后的轮数计算。
Numerical checks done (what, code location, result): code/critical.py 考察 4 个 X、3 个临界 b 的所有光滑素数，使用精确轨道收据，重核阶与符号。997 个临界幂及尾式常数检查通过。
What this does NOT show: 没有压低真实计价，在 b<1/3 的正比例窗仍有更强的必要幂。
Inputs still missing for the target: 还需实际支撑、同低位交叠及全部尾部控制。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 在 B(2) 中核对覆盖是否过度依赖改动处的联合阶或标号稀疏性。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-56
Lane / sub-task / target: A / 真实标号与增长的方向方框 / P196 与 (N)
Headline (one sentence): 原 S 可为任意固定小宽度的因子池供给近半模数，标号的原生阶可同时保护增长的方向方框。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): SCALED §1 的两种备选计数对所有 E 一致，D 满足 (B10)–(B11)，实际标号原先满足该节第 3 条。另有 (Q1) 下的 (B12) 及在 (GQ1) 同时保护所有非零模长≤p^.0001 的方向。
Hypotheses / conditions (verbatim): 固定 0<v≤.001 和 B₀≥5，u=v/12、δ=v/120。选位和 (GQ1) 的起点未有效化。(B12) 使用 (Q1)，常数有效。无 targets。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P193–195；P-WALL-15、31、35、40、52–53。
Proof location (section numbers of this report): SCALED.md §§1–4。
Most fragile step: 对每个 E 的不同 L 只使用全区间 q 的字符抵消。十二次权必须在每个 R 非负；对所有方向只付一次存在除数的例外。
Numerical checks done (what, code location, result): code/scaled_pool.py 的 16 素数精确展开、501 个二项式和、500 个截点。2^22 原生样本 1811 颗通过方向过滤，2048 个 E 在两种缩尺上限分别最少 0、10 个候选。
What this does NOT show: 没有保证任一原生 D 恰好为候选 D，也未给固定 K√X 上限的供给。
Inputs still missing for the target: 需解决同阶两表的 top 位保留和所有点的固定指派。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 将可识别的斜率原值保留，只有其它斜率转向。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-57
Lane / sub-task / target: A / terminal traces and changing only the final coordinate / P196 与 (N)
Headline (one sentence): 每个给定低位的全部单颗 trace 和增长方框的阶相同，实际并集仍可从全盖降到正部可忽略。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE
Exact statement(s): 每个 0<v≤.001、B₀≥5 和一切充分大 X 有 U⊂S(X,1)，|U|≤X^(.5+24v)，h=g=D>p^(.5+7v/120)。负表每点至少 X^(2.5v) 个固定命中，(U7)≥X^(.2v)。任给 T_q 后，正表只转第一轴 q 部，满足 (B14)–(B15)，连 Φ_k 逐项相同。P 版 |T_q|≤q/1000，另护半径 √q/200，(B18)–(B19)；Q 版 |T_q|≤q^.48，另护 q^.24，真实二阶总额 ≤X^(−.03v)。
Hypotheses / conditions (verbatim): 局部底数，真实标号与素域，负表 c=01、每标号一份 target。正面对全部 parity、所有固定 targets、(X1) 增序完整素数块任一合法历史。起点未有效化。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-26、38、41、56，R01/S1 §4 (5)，P-NTAIL TRIANGLE (T1)，其余见 LAST 正文。
Proof location (section numbers of this report): LAST.md §§1–6。
Most fragile step: 先固定负表与补点，去掉同 D 零线的完全重复，按 D/q 至多二重，正表任给清单后用至多两个额外单位。(B14) 中对所有 q 合算阶的变化。
Numerical checks done (what, code location, result): code/last_axis.py。D=1309 核四类 6853924 格并集 15631/14399。q=257 半径 15 仅改一行，异号最大 66049/65794；半径 16 识别全部。缩尺例另标放宽。
What this does NOT show: 不覆盖先开第一轴标记位的全部变序；低位单颗条件律不决定同轮联合律。未给原生 3,5 反例。
Inputs still missing for the target: 控制同一末轮子点上的跨标号事件。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 插入整表，确定阶和标签规模的量词。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-58
Lane / sub-task / target: A / 相反数据的最少改动 / P196 与 (N)
Headline (one sentence): 从有固定余量的实核翻成晚窗全盖，逐颗超半时最少改动的主幂是 1/2，逐状态 trace 也可以完全相同。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE
Exact statement(s): (B22) 给改动行的新增质量下界。改动处 H>√p 时至少改 X^(.5−o(1)) 行。对任意 f(p)=p^o(1), η(p)→0，存在两完整表对半径 f 的全部方向逐颗同阶、最终同时超 p^(.5+η(p))，单颗 τ_p(y;z) 及 (5) 逐项相同，任意晚 S(X,1) 中仅改 X^(.5+o(1)) 行，从二阶 <.955 翻成全盖。另一背景保留 (B15)、(K17) 与模型 req≤3/4、req₁=1/2。
Hypotheses / conditions (verbatim): 完整真实惰性素数，局部底数，前缀到 10^9。下界要正表有固定成功余量及逐块有界密度。正表对所有面板、parity 和固定目标；负表 c=01 一份固定 targets。存在起点未有效化。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。R01/S1 §§3–4；P-WALL-24、29–30、32–33、42、47、50、56–57。
Proof location (section numbers of this report): DISTANCE.md §§1–4。
Most fragile step: 差集须用两表支撑并集的 inflation。对不同窗用互不相交的标记素数范围及同一历史中的二阶费用。
Numerical checks done (what, code location, result): code/last_axis.py 对半径 15 的改一行例在 (B22) 前两步恰取等值 320/66049，另核非平凡低位的新增质量和全部指数、费用常数。
What this does NOT show: 不能把下界前提换成仅有 (N)，不声称原生 3,5 的真值或 req 上界。两种背景的分布要求须区别。
Inputs still missing for the target: 排除同一批数字上分布极不均匀的重合方向，须用底数特有的算术。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 检验哪些跨标签关系能区别同一低位的两种联合律。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-59
Lane / sub-task / target: A / 低位逐格各取最大 target / P196 与 (N)
Headline (one sentence): 同一对乘法子群的投影格按比值分组后，逐格取最大再平均仍有三次根界。
Claim type: PROVED
Polarity: POSITIVE
Exact statement(s): (V1) 平均非零最大点数 ≤1+4(Lλ)^(1/3)+4L/p，其中 λ 是商群中比值的最大原子。对 (Y11) 随机方向，任一给定 d,低位，(V2) 含零；(V3) 及 e₀≤X^(3γ) 给 (V4)。
Hypotheses / conditions (verbatim): p 奇素数，L 为两个乘法子群阶之积。模型应用为 RATIO §2 惰性素数，F,A,B′,C′ 两两互素，各公共完整素数幂上独立抽取两个单位，比例允许按至少半数单位筛选。常数有效。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-NTAIL-225 §1 (C1)；P-WALL-47 (Y11) 的参数化。
Proof location (section numbers of this report): RATIO.md §§1–3。
Most fragile step: 选到最大值的 target 可各自不同，归一到 1 后只有不同比值给出的有序陪集对必互异。余位全子群的积的阶为 D/d。
Numerical checks done (what, code location, result): code/ratio_classes.py。153710 格，18762 前缀，另做 4104 个带权分布，其中 488 个有 e₀>1，全部通过。
What this does NOT show: 不能去掉比值最大原子因子，局部底数的条件平均不是原生 3,5 的逐颗上界。
Inputs still missing for the target: 给定同轮一组前缀时需要控制实际比值的联合分布。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用同一份方向实现全部前缀的条件上界，转为原核首次命中概率。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-60
Lane / sub-task / target: A / 按前缀计费的真正首次命中 / P196 与 (N)
Headline (one sentence): 真实并集核只在首次命中收费，低位共零可在全路径仅扣一次，随机方向可同时通过所有前缀矩。
Claim type: PROVED
Polarity: POSITIVE
Exact statement(s): (V5)–(V8) 在每颗 ω(n_p)≤3 log V 时成立。RATIO §2、(V3)、(V9) 下，局部方向按至少 3/4 概率实现 (V10)，即所有 ρ_q≤X^(−γ/2)，截断后的实核 m 次矩总额 ≤X^−3。
Hypotheses / conditions (verbatim): X<p≤2X，(X1) 递增完整素数块、任一更大面板；每颗固定 target。存在性部分 0<γ≤.01，m=⌈12/γ⌉，Y=X^(3γ)，方向独立。常数有效。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-NTAIL-180 §1 (B1)，R01/S1 §4 (4)，P-WALL-32、45、59。
Proof location (section numbers of this report): PREFIX.md §§1–3。
Most fragile step: 元组末项先对未共享的低位取平均，所有选项在同一个前缀上合算，保留重复标号。截断例外在首次实际命中时互斥。
Numerical checks done (what, code location, result): code/prefix_load.py。411928 份输入组合穷举，另模 273 做 298116 个低位计算，32 棵树中 2 棵首次命中概率严格低，最大差 1/6615。
What this does NOT show: 不控制已经命中后的重复费用；T=1 已说明不能把 (V10) 直接当成整个原生尾可得的界。
Inputs still missing for the target: 原生非零比值分布没有独立选择。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 将 (ZQ1) 分配及完整低位同 trace 表接入真实首次命中。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-61
Lane / sub-task / target: A / 只在首次实际命中时收费 / P196 与 (N)
Headline (one sentence): 不提前加报坏位，原 (X1) 核的首次真实命中和 (N) 的模型 req 也至多 3/4。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE
Exact statement(s): 两张完整表 T± 同具 (ZQ9)、(L6)、(K17)、(B15)、(O1)，改动行数沿全盖窗 X^(.5+o(1))。正表按 (V11) 对所有固定输入的整路径命中概率 <.965，负表任意晚 S(X,1) 有全盖。故 (V12)，有趋零增量输入时模型 req₁=1/2。
Hypotheses / conditions (verbatim): DISTANCE §4 第二种背景，在 (Y11) 另加 (V10)。原生惰性标号、局部底数、前缀到 10^9。阈值有效，存在起点未有效化。模型类须含正表。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-32、45、47–50、57–60，P-NTAIL-225 (C1)。
Proof location (section numbers of this report): FIRST.md §§1–4。
Most fragile step: 首个真正命中在某轮有行被截时，把那一轮所有来源的首次命中一起给例外。其余状态放宽到同一完整核，不能把截断事件当作独立。
Numerical checks done (what, code location, result): code/quarter.py 对 652074 个扰动分拆检查新增 V13 条件；code/three_quarters.py 中 48 颗九项标签均给 3γ=.0005 余量。code/ratio_classes.py、code/prefix_load.py 核量词及 (V15)。
What this does NOT show: 没有给原生 3,5 的 req 上界。未经停止的逐轮正部总和并未在此得到相同界。
Inputs still missing for the target: 需要能控制原生低位商类聚集的算术，或同时避开 (V5) 的前缀总价要求。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 直接检验同一小支撑上很多方向是否符合原生底数的跨标签约束。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-62
Lane / sub-task / target: A / 原生准确阶与前缀对数用量 / P196 与 (N)
Headline (one sentence): 真实前缀中已耗去至少 T/8 的本原方向按准确阶 e 计数，一致至多 P^(8/9+o(1))/e。
Claim type: PROVED
Polarity: POSITIVE
Exact statement(s): (LQ1) 是以 3,5 代入的分符号大小检验，对本原 W 验过即由 (LQ2) 给任意整数倍。T≥2^40 有 (LQ3)。原生 p≤P，T=‖W‖φ(e)；使 R_P(W,e)≥T/8 的本原 W 个数满足 (LQ4)。
Hypotheses / conditions (verbatim): p>3 惰性；W=(i,j)≠0；(LQ4) 针对平方底数原生准确阶，奇 e≥1，起点未有效化。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-NTAIL-01 TOWER §1、P-NTAIL-472 §1；P-WALL-15、24。
Proof location (section numbers of this report): HEADROOM.md §§1–3。
Most fragile step: 双计用 [D,D′]/e 而非 DD′/e；短于 P^(5/9) 的部分需一次矩。两个符号分别检验时预算的下界。
Numerical checks done (what, code location, result): code/signed_height.py 对 2304 个齐次值、9216 次非本原分解及至 4096 的三个前缀核查。末窗 311875 个行列式。
What this does NOT show: (LQ1) 的数值大小不代表真实整除；未由前缀估计推出原生 (N)。
Inputs still missing for the target: 同时保护无误差大小与全覆盖。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 安排补位表，按每一笔所需数额从最大的真实贡献者开始替换。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-63
Lane / sub-task / target: A / 高度余额 / 候补表 / P196 与 (N)
Headline (one sentence): 能对所有本原方向的全部准确阶同时把新增高度压到次幂，并禁止命中前缀重方向。
Claim type: PROVED
Polarity: POSITIVE
Exact statement(s): 给 f=p^o(1)≥1，η→0，充分大二进截点 P 后两份候补表合计满足 (LQ6)，每颗都有 (B21)，保持 (B15)。必用集合 U 到 Z 至多 Z^(.5+o(1)) 颗，负表在每个 U_j 全盖。正表仅用真前缀至 10^9 与 p>P 候补表时真实二阶 <.955。
Hypotheses / conditions (verbatim): P 的起点及选窗未有效化。n=(p−1)/2，惰性 p>3，本原 W，T=‖W‖φ(e)，奇数 e。局部底数。正面每份固定 targets、所有 parity。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-24、29、56–58、62。
Proof location (section numbers of this report): THIN.md §§1–4。
Most fragile step: 零线小概率与补点大概率分开，后者的高度下限 1/8 独立于 a。所有检验参数多至 O(X^(2/a+1))，先固定 a 再增大 X。
Numerical checks done (what, code location, result): code/repair.py 核对五组精确幂余量，code/signed_height.py 核对前缀两矩，code/last_axis.py 核对低位 trace。
What this does NOT show: 没要求把候补底数全部用上，没有给 10^9<p≤P 的原生行算正面费用。
Inputs still missing for the target: 把候补表嵌回原生分布并严格满足 (LQ1)。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 从最大的原生贡献者起逐个释放。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-64
Lane / sub-task / target: A / (N) / 包括原生标号的带符号高度 / P196 与 (N)
Headline (one sentence): 保留全部逐颗统计至固定幂误差，且通过每个原生齐次分圆整数的精确大小检验，仍能在任意晚的光滑窗内全盖。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE
Exact statement(s): 任给真实前缀、f=p^o(1)≥1、η→0，两张表在 Z 以下至多 Z^(8/9+o(1)) 颗与真数据不同，彼此只差 ≤Z^(.5+o(1)) 颗。全表满足 (LQ1) 所有 W,r。替换处两表都满足 (B21)。负表任意晚有 X^(.5+o(1)) 颗的全盖。正表在替换集和真前缀至 10^9 上对所有固定 targets 真实二阶 <.955。
Hypotheses / conditions (verbatim): 局部非零剩余模型，惰性 p>3，r≥1，W≠0。负面 c=01，每颗一个固定 target。起点未有效化。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-57–58、62–63。
Proof location (section numbers of this report): REPAIR.md §§1–4。
Most fragile step: 先计全部候补量，再按符号从最大原生贡献者起释放。若动到 Z 以下则更大的贡献不够，必落在 (LQ4) 中。
Numerical checks done (what, code location, result): code/repair.py，404 颗、336 向量、每阶段 6720 式。6079 加入，3631 释放不够，再释放 1879 后全部恢复。
What this does NOT show: 没有保留整除或多方向 gcd。对含未知原生部分的整个正表未断言 (N)。
Inputs still missing for the target: 需要能识别原生同一性或跨标号共同交叠的输入。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 检验是否能把分方向的高度前推到真正共同的整数约束。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-65
Lane / sub-task / target: A / (N) / 双方向见证与分配 / P196 与 (N)
Headline (one sentence): 足够多的原生双关系见证会将零线加补点的模型盖转成真盖，高重时允许同一素数有竞争的目标。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE
Exact statement(s): 设 G=(Z/M)^2，r 为给定请求表的最小重数。对整数 k≥1，L_k=max_I(|I|−k|W(I)|)，W(I) 是 G₀ 或 G₁ 允许的不同真实标号并。原生 (N) 蕴涵 L_k≥r−a_k log|G|，a₁=0，a_k=−1/log(1−1/k)。P57、P63 负表有 (JZ2)。
Hypotheses / conditions (verbatim): c=01；任意有限个奇 D>1 的单位斜率零线或单点；一颗只选一个固定 target，允许限真标签下截点。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-NTAIL-56、58 的原生方向记号。P-WALL-37、57、63。
Proof location (section numbers of this report): PAIRED.md §§1–4。
Most fragile step: 保留第一轴两种符号。分给同一颗的多个请求若有公共点，在该点的目标必须相同。期望未覆盖点数严格小于 1 才用随机法。
Numerical checks done (what, code location, result): code/paired.py 检验 1850 个斜率、274 个见证，D=33 时 54 个分配各核 1089 点。
What this does NOT show: 没有证明原生支持稀疏或足够丰富，单点未涵盖任意非零纤维。
Inputs still missing for the target: 判定足以造成覆盖的方向与点能否同时出现。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 查仅凭最短关系可否限制这类覆盖。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-66
Lane / sub-task / target: A / 零线与补点 / 覆盖半径 / P196 与 (N)
Headline (one sentence): 两阶近根号且相等时，零线加单点要全盖，最短乘法关系不能全比 X^(1/8+o(1)) 长。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): 任意 parity 和固定 targets，所有 2R²<D_p，有 r b_R≤#{p∈Z:λ_p≤R}+Σ_{p∈U} m_p D_p/(d_p φ(D_p))。若同阶 D_p=X^(.5+o(1))、(LQ1)、m_p=1、零线 λ>R，r≥1 则 R≤X^(.125+o(1)) 且单点数 ≥r R² X^(.5−o(1))。
Hypotheses / conditions (verbatim): λ 是非零关系最短无穷范数，Z 用整个零目标，U 只用指定 m_p 点。幂估计只取 X<p≤2X，r 为最小命中数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-15、24、43、62。
Proof location (section numbers of this report): RADIUS.md §§1–3。
Most fragile step: 短方向及单位倍数在模 D 的二轴上单射，下降到模 h,g 要付 D²/(hg)，不能删掉。
Numerical checks done (what, code location, result): code/radius.py 原生 85488 个 fibres。257² 整环面用合格 242 条线与 4096 个单点达到 (SR4) 等号。
What this does NOT show: 整颗非零纤维一般不止一点。有限例未要求超半与原生总高度。
Inputs still missing for the target: 能否在高度限制下达到 1/8，且达到所需补点数。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 放宽 P57 补点用量并把最短关系下界移到固定幂。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-67
Lane / sub-task / target: A / 最短关系 / 单窗实现 / P196 与 (N)
Headline (one sentence): 把每颗最短关系的下限提至任意固定 ρ<1/8，零线加单点的全盖人数逼近 P66 下界。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE
Exact statement(s): 取 0≤ρ<1/8，0<v≤(1/8−ρ)/100。充分大的 S(X,1) 内有两表满足 (B15)、(SR5)、(SR7)。第一表 c=01、固定 targets、最少 X^(2.5v) 重覆盖，行数 ≤X^(.5+2ρ+25v)，零线 λ≥X^(ρ+6.8v)，补点 λ≥X^(.25−2v)。ρ<1/12 且 v≤(1/12−ρ)/100 时第二表所有固定 targets 实核二阶 ≤X^(−.03v)。
Hypotheses / conditions (verbatim): 真素域，局部替代底数；整数 B₀≥5。第一表每补点只用一个点。费用对所有有限子面板和所有 parity；起点未有效化。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-41、56–57、65–66。
Proof location (section numbers of this report): RADIAL_COVER.md §§1–3。
Most fragile step: 三条零线重合只用 N⁰_D，不得用全部候补人数。选补点时见证下限与事后新底数的最短关系下限不同。
Numerical checks done (what, code location, result): code/radius.py 两组共 12 种分数精度核对幂余量；D=257 小表核对单点实现；code/last_axis.py 低位和原核核验。
What this does NOT show: 临界 1/8 处一般不保证第二表通过。单窗尚非含原生标号的全表高度检验。
Inputs still missing for the target: 合成达到 1/8 极限的整表并保护原生分布。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 按 T 的次幂相对余量回收原生高度。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-68
Lane / sub-task / target: A / (N) / 短关系与高度的同时实现 / P196 与 (N)
Headline (one sentence): 1/8 的半径与 3/4 的行数在主幂上同时能达，精确单方向高度和原生逐颗密度都可保留。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE
Exact statement(s): 给 t∈[0,1/8] 及趋零的非增 b(Z)=Z^(−o(1))。可在原生前缀后改动到 Z ≤Z b(Z) 颗，保留全表 (LQ1)。任意晚有原 S 内面板，每颗 h=g=D=X^(.5+o(1))>√p，最短关系 ≥X^(t−o(1))，用 X^(.5+2t+o(1)) 个单点及零线以 c=01 全盖。t≤1/12 时第二表在指定部分实核二阶 <.955。
Hypotheses / conditions (verbatim): 局部底数，起点未有效化，b 先给，负面每颗一个固定 target。正面只用替换集合与 p≤10^9 真前缀，对每份固定 targets 和四类。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-62–67，P195。
Proof location (section numbers of this report): TRADEOFF.md §§1–4。
Most fragile step: 小标号一次共同选取，通过概率与全部关系求和。大标号每项分开，按 T⁴<p 反求关系数；先计所有候补的加入预算。
Numerical checks done (what, code location, result): code/thin_sample.py 在 1888 条关系上验证两类贡献者与 3192 种小标号选取。code/radius.py 验 12 档幂和 4338 颗整表。
What this does NOT show: 1/8 是零线加单点、两阶相同近根号的主幂，不是一般多点纤维的极限。不保留整除。
Inputs still missing for the target: 需要多方向的原生支持或约束指定目标在各投影上的共同作用。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 把单点计算同多点原生 incidence 的差距列入报告。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-69
Lane / sub-task / target: A / (N) / 原生前缀的重方向 / P196 与 (N)
Headline (one sentence): 真实前缀中已占至少四分之三权重的方向，在每个候选奇周期上排除率不超过 .645295836。
Claim type: FINITE COMPUTATION
Polarity: POSITIVE
Exact statement(s): P₀=10⁹，Tₑ 是 SCREEN §1 的六边形半径乘 φ(e)。对 Tₑ≥2000 且原生两符号合计 ≥3Tₑ/4 的本原 W 模正负号组成 Bₑ。全部奇 n≥5·10⁸ 均有 Σ_{e|n}e|Bₑ|/n ≤322647918/500000000。
Hypotheses / conditions (verbatim): 原生 3,5，惰性素数 3<p≤10⁹，使用平方阶 e。候选 n 不要求 2n+1 为素数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-62，P30 的 code/exterior.cpp 取阶函数。
Proof location (section numbers of this report): SCREEN.md §§1–4。
Most fragile step: 原生轴的模长转六边形后边界参数，第二矩含全对角，不同 n 的约数须一一压缩。
Numerical checks done (what, code location, result): code/bridge.py 调用 prefix_ranks.cpp、prefix_screen.cpp，25424041 个原生标号、125000 个奇 e、59189 个压缩周期，直接与 fibrekit 对照 618 颗和 513623 个有序对。
What this does NOT show: 数值是可去掉的候选占比上界，未给真实覆盖判定，也未声称有同样大的方向必须删除。
Inputs still missing for the target: 接入全表必须再控新增部分的共同用量。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 选向时另外排除太短的关系，计同时命中高尾。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-70
Lane / sub-task / target: A / (N) / 守住准确阶高度的完整正反表 / P196 与 (N)
Headline (one sentence): 同阶、同指定低位 trace、准确分圆大小和完整面板上的相反 (N) 可以同时保持。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE
Exact statement(s): 高阶对和低指数对都可在 p≤10⁹ 的原生前缀后接成完整表，分别通过所有 W,r 的 (FQ4)。每对在至多 Z^(.5+o(1)) 处不同。高阶正表满足 (X1) 二阶 <.955，负表任意晚固定目标全盖。另一对正表 C_first<.965，模型 req≤3/4 且 req₁=1/2，负表同样全盖。
Hypotheses / conditions (verbatim): 局部底数，全表任意有限面板，正面每种 parity 每份固定 targets，负面 c=01 的固定覆盖。两对单列。比例上界按 WALL §4，密度一等号要有趋零增量基线。起点未有效化。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-58、61、62、69，P01 引理 1，P29–31 及列明的正表费用界。
Proof location (section numbers of this report): BRIDGE.md §§1–6。
Most fragile step: 两符号前缀的用量，须给每个本原方向和准确奇阶同时留出四分之一，且中段 H=D=n 只吸收一份参照。
Numerical checks done (what, code location, result): code/bridge.py 整数验 (FQ5) 分离分数、(FQ7) 和 (FQ8) 并界，P69 全前缀，OPPOSITE §5 的二阶旧账重放。
What this does NOT show: 未给真整除或双方向支持，不兼称与原生整表只有稀疏差异。
Inputs still missing for the target: 原生见证能否按支持同时指派仍开。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 只在原生 3,5 上查 (WD3) 的最坏方向对齐能否出现。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-71
Lane / sub-task / target: A / (i)(v) / 低位资料的可识别性 / P196 与 (N)
Headline (one sentence): 所有带坐标的单颗条件直方图能恢复输出，恰需查询模数在两轴各自取到完整 lcm。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): 给定非空的模 d|h、e|g 的查询族，每格给全体 z 的点数。局部底数下对固定 parity 唯一确定逐点函数当且仅当 [d]=h 且 [e]=g。两轴都非平凡时两条相反轴序足够，一条固定读序的末轮之前计数一般不够。
Hypotheses / conditions (verbatim): 真实惰性标号，局部底数非零，h,g 为已知平方阶。只用完整状态的全部直方图，不仅是一次采样。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-57 的置换，本文 (RQ2) 直接几何和。
Proof location (section numbers of this report): RECOVERY.md §§1–3。
Most fragile step: 以 h/d 次矩恰消去混合项，要用同一个第二轴格的三条第一轴条件，且在素域中计算。
Numerical checks done (what, code location, result): code/trace_recover.py 在 612 份原生直方图恢复 85800 格，另在 631 的两份不完整查询恢复 45360 格，隐藏一位的 140 例均有歧义。
What this does NOT show: 可恢复不代表判据有小费用。计数若只给一个 target 则没有使用 (RQ2) 所需的信息。
Inputs still missing for the target: 单颗歧义能否同时造成全表覆盖与避点须另证。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 构造每颗任意缺一位时都能响应的全表。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-72
Lane / sub-task / target: A / (i)(v)(N) / 任意一份读序与按需答询 / P196 与 (N)
Headline (one sentence): 先给同一张覆盖表，每颗事后任意保留一个未读位置，仍可用同一份查询记录得到能避开的整表。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE
Exact statement(s): 存在 S 内 X^(.5+o(1)) 颗的全盖面板。完整查明不超过 X^(.5+4δ) 颗（δ 逐窗取 v/120）时，任给其余各颗缺任一位的查询，另有 (N) 真表保持全部回答、短方向同阶与整表 (FQ4)。总是正确的逐颗答询判定在这些面板需完整查明 X^(.5+o(1)) 量级的标签。
Hypotheses / conditions (verbatim): 局部底数。查询给各模数格内所有 targets 的单颗计数，完整查明按 (RQ1)。正面全部有限输入和固定 targets，负面 c=01。整表可提前报零；指定单序的 U 本身按真实并集。存在性起点未有效化。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-56–58、63、69–71。
Proof location (section numbers of this report): ORDER_BLIND.md §§1–6。
Most fragile step: 每颗变动的素数和轴都可不同。所有回答共用预先选定的中段，(RQ7) 必须对它们一致。完整查明的行按实际单颗上界另算。
Numerical checks done (what, code location, result): code/order_blind.py 试 6 种改变位置、2640 次积幂与 560 次条件检查。另验 768 颗全盖 66049 格；有限负表存在覆盖的确定性断定恰需完整查明 256 颗。
What this does NOT show: 未给有误差随机算法或运算时间下界。不将整棵自适应树的资料当作一份固定序。
Inputs still missing for the target: 原生算术能否以共同支持排除模型的交叠安排仍开。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 归入读序分类，并区分整表早报与局部原并集。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-73
Lane / sub-task / target: A / (iv)(N) / 同时投影的有限输入 / P196 与 (N)
Headline (one sentence): 十亿原生前缀按 top 合计最大目标的对数行价，3 桶平分后范数小于 .626。
Claim type: FINITE COMPUTATION
Polarity: NEUTRAL
Exact statement(s): 7≤p≤10^9 的 25424041 颗真实惰性素数，按 P⁺(D) 分成 4777856 个非空桶。对 b(H) 逐颗向上取整后得到 (HU2)。另核奇素数 q≤100002 的五种 Euler 乘积 (HU3)。
Hypotheses / conditions (verbatim): 原生阶，b(x)=(2x−1)/(2x(x−1))；格点分别 2^−44、2^−60，末个平方和 2^−120。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。fibrekit 及 n-tail code/exterior.cpp 阶与筛例程。
Proof location (section numbers of this report): HAAR_LOAD.md §§1–2。
Most fragile step: 3 桶能平分依赖每颗两轴均含 3。八次根和几何分母的取整必须都在上界方向。
Numerical checks done (what, code location, result): code/haar_load.py、code/haar_load.cpp，两遍正式筛一致。到 10000 用 fibrekit 逐桶核 618 颗，239 桶；(HU3) 平方和 <.0043。
What this does NOT show: 未计算真实超过十亿的全体阶。
Inputs still missing for the target: 投影余量是否足以排除覆盖。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 连同 (O3) 给完整模型背景的显式余量。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-74
Lane / sub-task / target: A / (iv)(N) / 无穷同时投影 / P196 与 (N)
Headline (one sentence): 任意长满一轴中段在内的模型背景可把全体最坏目标的 Haar 对数费用同时分到支撑数字。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): (HU4) 范数 <.713125，另加范数 <.0001 仍满足每个有限子集的 (HU1)，θ=.255。两层最大化遍及全部 parity 和各自 targets。
Hypotheses / conditions (verbatim): OPPOSITE §2 的背景加 BRIDGE 的同一中段，允许删子集。每笔仅分给自己有的 top 最低位，q=3 两轴平分。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-29–30、70、73，P-NTAIL-33 (G2)–(G4)。
Proof location (section numbers of this report): HAAR_LOAD.md §§1、3。
Most fragile step: 无穷中段参照中同一 D 必须至多重数一；(O3) 针对 1/H 大核，仅用它给其他晚背景。
Numerical checks done (what, code location, result): code/haar_load.py 有理核根号、对数及大 q 积分余量，满阶参照范数 <.087。
What this does NOT show: 分数分配没有给真实历史的二阶上界。
Inputs still missing for the target: 需检验是否还容许精确全盖。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 在这份背景后插入相加 Haar 二阶任意小的覆盖。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-75
Lane / sub-task / target: A / (i)(iii) / 固定 C 下的历史系数 / P196 与 (N)
Headline (one sentence): 式 (9) 把 I 换成平方根并取四类最大真实价时，1061 颗局部底数可使上界小于 .978 却全盖。
Claim type: FINITE COMPUTATION
Polarity: NEGATIVE
Exact statement(s): 同一 S(10^11,1) 的 1061 颗真实标号，负表以 c=01 一份固定 targets 全盖。正表的每颗低位条件计数不变，对所有输入实核二阶 <.764。两表共同 B_{1}<.901，B_{sqrt}<.978，B_{id}>1。
Hypotheses / conditions (verbatim): schedule C，(HT1) 取四类最大真实价。模型保留原生二次特征，局部修改两底数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。R01/S1 §§2–5，P-WALL-09、22、57。
Proof location (section numbers of this report): HAAR_TREE.md §1。
Most fragile step: 第一轮补点对角不能用质量平方。末轮两颗单轴标签按真实 lift 数处理。
Numerical checks done (what, code location, result): code/haar_tree.py 两遍，31 块核 511/961，15 个末轮各枚举全部 q+1 个方向并核低位与新位，给定负表正部和 496486/491071。
What this does NOT show: 没有说原生 3,5 会产生这组相关性。小样本未附加 (M1)。
Inputs still missing for the target: 检验所有历史系数的相对极限。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 把不同低位分到不同 top，控制准确阶。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-76
Lane / sub-task / target: A / (i)(iii)(N) / Haar 与实核分离 / P196 与 (N)
Headline (one sentence): 固定 C 或 (X1)，去除历史 inflation 后，式 (9) 全价格趋零仍能全盖。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE
Exact statement(s): (HT2)–(HT7)。同一 S 的两份局部表保留全部指定低位 trace 和准确阶高度。四类最大价格下 B₁≤κ*(4/(T+1)+o(1/T))。负表固定目标全盖且几乎处处只命中一次；正表 (X1) 真实并集二阶 <2^(−r/5)，可含任意附加历史。
Hypotheses / conditions (verbatim): B₁ 指 (HT1) 中 F 恒为 1，保留所有同轮项，使用真实最大 fibre 价。任意给定前缀、B₀≥5，充分大的 1024 倍数 r，T=r/1024 只计路径深度，起点未有效化。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-09、22、57、75，P193–195 的单位类应用，R01 (1)–(9)。
Proof location (section numbers of this report): HAAR_TREE.md §§2–5。
Most fragile step: 指定准确阶在新增 q 上不含 q 时只沿一条路径走；正面终点合并只多付一次 2^r。补点改同号以消去其它 targets 的零线。
Numerical checks done (what, code location, result): code/haar_tree.py，1061 颗有限域对照，四层 126805 个终点核 370 次分枝计数，剩余深度至 1024 核 (HT3) 理想层和。
What this does NOT show: 不能代入全体 1/H，也未说负表 (9) 原价小。未证明真实素数有这种方向。
Inputs still missing for the target: 纯函数降价规则的边界与整表拼接。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 检查任意单点 inflation 折扣及全部子集投影。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-77
Lane / sub-task / target: A / (i)(iii) / 历史因子的点值分界 / P196 与 (N)
Headline (one sentence): 若式 (9) 的通用降价只依赖 I 的值，要求对全部允许的参数有效就必须处处不降。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE
Exact statement(s): 在 (HT8) 范围内，任意 0≤F(u)≤u，B_F<1 对所有面板和允许参数充分，当且仅当 F(u)=u 处处。若规则还看本轮 δ，则在 u>1 的每个 (u,δ) 都不能单独省。反例可任意晚，保留 (HT2)。
Hypotheses / conditions (verbatim): 局部底数，递增完整块，逐轮 0<δ≤1/2 可预设，(HT1) 用四类最大真实价。反例起点未有效化。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-76，R01/S1 §§2–5。
Proof location (section numbers of this report): INFLATION.md §§1–4。
Most fragile step: 任意 u>1 用精确乘积到达。u=1 需一小束线，使原点重复费用比折扣小；不能只放一颗。
Numerical checks done (what, code location, result): code/inflation.py 32 个内点组合和 20 个空低位估计，折扣 10^−12 均通过，code/haar_tree.py 另验方向纤维和层递推。
What this does NOT show: 不禁止同一规则在别处加价、看真实交叠或只对一个固定 schedule 有效。不是对原生小整数的降价不可能性。
Inputs still missing for the target: 原生额外算术约束。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 合并全表 Haar 子集余量并区分 1/H 行价。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-78
Lane / sub-task / target: A / (iii)(N) / 整表未放大 (9) 的数值上界 / P196 与 (N)
Headline (one sentence): 按 gcd 变换完整核至十亿，再从参照中扣回旧面板损失，得到三套未放大上界。
Claim type: FINITE COMPUTATION
Polarity: NEUTRAL
Exact statement(s): 25424041 颗原生惰性标号，4777856 个 top，50931238 个非空 (q,d) 桶，(HT13) 在 δ≡1/2、C、(X1) 上分别 <.700、.877、.971。
Hypotheses / conditions (verbatim): 前缀及背景收 1/H。系数 2^56 向上，旧收据 whole10.txt、ordinary15.txt 按 P30 的字节重放，增量范数与误差按 (HT13)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-30、73，P-NTAIL-04、29–31。
Proof location (section numbers of this report): HAAR_WHOLE.md §§2–3。
Most fragile step: 先对大核用范数，再仅在旧块扣回下界。r=s=1 的项不能扣成 4/5。
Numerical checks done (what, code location, result): code/haar_energy.py、code/haar_energy.cpp 三次正式筛，六段平方和整数相同。fibrekit 在一万内逐轮比对 4540 个有序对。
What this does NOT show: (HT13) 没有给带上 inflation 后的 (9) 免费提供折扣。
Inputs still missing for the target: 需整表同一高度、同一核和全部投影。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 拼接不同负荷。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-79
Lane / sub-task / target: A / (i)(iii)(iv)(N) / 全部 Haar 子集筛仍误判 / P196 与 (N)
Headline (one sentence): 同一对模型整表都过每个子集的 Haar 投影和未放大 (9)，但 (N) 真值相反。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE
Exact statement(s): (HT10) 对全表所有有限子集成立。每个 parity 可共用 Haar 满足全部 (U2)，费用 ≤.255 倍投影熵。两表指定低位 trace 相同、相互只差 Z^o(1) 颗、整表满足 (FQ4)。负表任意晚有全盖，正表 (X1) 真实并集二阶 <.955。
Hypotheses / conditions (verbatim): 局部底数，至十亿原生。四类全 targets 最大真实价，未放大版 (HT1) 中 F≡1，非插入标签甚至可收 1/H。起点未有效化。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-29–30、70、73–78。
Proof location (section numbers of this report): HAAR_WHOLE.md §§1–4。
Most fragile step: 补表自身用 (HT7) 另付；混合项分子必须取插入端的价；所有投影与实核按不同的正确测度分别检验。
Numerical checks done (what, code location, result): code/haar_load.py、code/haar_tree.py、code/haar_energy.py，(HT13) 三列 .69913732、.87657790、.97035153 以内。
What this does NOT show: 没有构造原生覆盖，未检验原生 3,5 在晚窗的实际方向；全标签取行价时也未作此断言。
Inputs still missing for the target: 跨标签的原生共同支持仍未知。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 核清为何这组反例需要按真实最大价收费。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-80
Lane / sub-task / target: A / (iii)(N) / 同轮短方向上的单位投影 / P196 与 (N)
Headline (one sentence): 短方向的全部单位标量迫使单窗内同阶补点的裸行价发散，解释真实最大价的作用。
Claim type: PROVED
Polarity: POSITIVE
Exact statement(s): 全盖要求 (RE1)，从而 (RE2)。在 (X,2X]，原生或满足 (LQ1) 时，行价和下界为 (RE3)。h=g 的补点若每颗至多用常数个点，其未乘 I、κ 的行价和至少为常数乘 log X/log log X。P76 在同一批标签上由此区分真实最大价和行价。
Hypotheses / conditions (verbatim): 一份固定目标，零线加指定点。2R²<D，零线 λ>R，RE3 用 log(2X)≥48。只给一窗，不假定任意跨窗盖能切成一窗。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-62、66、76，P-NTAIL-33，R01/S1 §§3–5。
Proof location (section numbers of this report): RAY_ENERGY.md §§1–4。
Most fragile step: 单位标量计数需在两坐标恢复真实 parity。共同低位 gcd 必须分两轴控制，异长损失 A 可能取等。
Numerical checks done (what, code location, result): code/ray_energy.py，共 67373 个周期对、8582 个原生投影格、507604 个同轮格。RADIUS 的 257² 测试在 (RE1) 取等。
What this does NOT show: 未断言所有 1/H 无放大判据都充分。非零目标点数大或两轴不平衡时有损失。
Inputs still missing for the target: 逐方向相加的测试仍要求 D 跨过 P196 型门槛。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 与真实最大价的反例分开，归入误判边界。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-81
Lane / sub-task / target: A / (i)(iii) / 路径平方和与似然比 / P196 与 (N)
Headline (one sentence): 在累计平方和 b<1 处停止，s 个低位的有效历史系数可降至 exp(√(bs)+O_b(1))。
Claim type: PROVED
Polarity: POSITIVE
Exact statement(s): (SS1) 使用显式 A_s(b)，若费用 <b 必能共避；任意支撑子集均满足 (SS2)，(SS3) 给精确最大乘积。
Hypotheses / conditions (verbatim): 固定完整块次序，b∈(0,1)，一个 parity 和所有固定 targets。b≤1/4 时未停转移是 δ=1/2 的 BBMST 核，较大的 b 允许只抽好点。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。R01/S1 (1)、(7)–(9)，P-WALL-11、75。
Proof location (section numbers of this report): STOP_SQUARE.md §§1–2、4。
Most fragile step: 只有未停止的旧前缀付似然比，触发停止的当轮仍计入平方和。不对存活条件归一化。
Numerical checks done (what, code location, result): code/stop_square.py，110689 个乘积，192 棵原生树，116519 个边际格，3328 个有序项。
What this does NOT show: 预算已换为 b，未把原价的门槛 1 照搬到所有折扣。仍有 P196 型的必要条件。
Inputs still missing for the target: 除去相加界后的真实并集仍待解。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 对照相同预算下所有只依赖支撑数的价格。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-82
Lane / sub-task / target: A / (i)(iii) / 固定支撑价格的最优对数主项 / P196 与 (N)
Headline (one sentence): 在无统一高度限制的局部面板中，固定 b<1 的历史价格对数主项恰为 √(bs)，固定 C 的门槛 1 则不容许孤立降价。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE
Exact statement(s): (SS5) 迫使 (SS6)–(SS7)，配 (SS4) 得同一对数主项。b=1、f_s≤2^s 时每项都必等于 2^s。
Hypotheses / conditions (verbatim): 支撑全 >31，f₀=1，0≤f_s<∞，四类真实最大价，局部底数。保留任意前缀与小素数分量、原生符号和密度信息，不要求 (HT2)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-09、75–76、81；P-NTAIL-193–195。
Proof location (section numbers of this report): STOP_SQUARE.md §§3–5。
Most fragile step: 每种未取的方向串使用不同新素数，完整未膨胀项和仍有低位公因子。单点折扣逆推损失要反复平方。
Numerical checks done (what, code location, result): code/square_cover.py，4059 颗标号上两个独立门与 40 个完整末轮，低位余 2400 点全盖，裸价 <.845466；另有 7 次点值递推。code/stop_square.py 16 组有限下界。
What this does NOT show: 未证明 (SS3) 的逐点最优性。没有给出同等强度的原生反例。
Inputs still missing for the target: 加上准确阶高度后，空低位的高负荷可能被禁止。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 用一个已读块先分方向，恢复全方向高度。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-83
Lane / sub-task / target: A / (i)(iii)(N) / 非空低位和全部准确阶高度 / P196 与 (N)
Headline (one sentence): 保留准确阶高度后，任何对数低于平方根尺度的历史价格仍能让全覆盖的同轮相加费用趋零。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE
Exact statement(s): (SS9) 同时给 (SS10) 与 (SS11)。全表有 (FQ4) 的模型内，无空低位的一窗面板若只按支撑数收取 f_s，则 (SS5) 强制 liminf log(f_s)/√s ≥ √(b/f₁)。b=1 时 A^s 对 1≤A<4/3 不充分。
Hypotheses / conditions (verbatim): 支撑均 >31，0≤f_s≤C^(s+1)，C≥2 固定，给有限面板按四类真正最大价收 (SS1)。先定批数和比例，再选 r 充分大。只对插入面板有误价，起点未有效化。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-09、70、76、79、81–82。
Proof location (section numbers of this report): ONE_GATE.md §§1–5。
Most fragile step: 在每批之内各终点标签只用自己的新块，每颗批素数指明它所属的初始方向。准确阶为 1 的分枝不能重复按所有节点付费。
Numerical checks done (what, code location, result): code/one_gate.py，2738 组输入，23822 个阶桶，30416 条普通末端线，240 条交补救的请求。6 个几何底数、3 个独立批规模。
What this does NOT show: 没有给出高约束模型的最佳首项常数。不能从插入面板自己的费用推出全表合并费用。
Inputs still missing for the target: 在允许一次空低位收费的原始门槛上还须区别其真实大小。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 用同一停止路径核查门槛为 1 时的正面折扣。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-84
Lane / sub-task / target: A / (i)(iii) / 单窗的原预算与有效历史折扣 / P196 与 (N)
Headline (one sentence): 单窗支撑全大于 31 时，保留 C 的预算 1 仍有充分的 (7/4)^s 或平方根指数历史价格。
Claim type: PROVED
Polarity: POSITIVE
Exact statement(s): (PC1) 在 log X≥1000 时自动控制空低位。表 1 和 (PC5) 各自可用，价格 f₀=1，按 (SS1) 算完整有序项。没有空低位时给出 f₁=2、log f_s/√s 极限任意接近 √(2/(1+√5)) 的上界。
Hypotheses / conditions (verbatim): 有限完整块，固定 parity 和 targets。一般情形每轮 a_q 需满足对应上限。自动版只用于 (X,2X]、所有支撑素数 >31、原生或 (LQ1)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-09、11、62、81–83；R01/S1 §§2–5。
Proof location (section numbers of this report): PATH_CREDIT.md §§1–3。
Most fragile step: 真实抽样坏概率与停止用余量分开，空空项只收一次，其余价格依同一组 d,k；单窗计数不能累加为整尾的小常数。
Numerical checks done (what, code location, result): code/path_credit.py，7212 格、18434 个阈值停点、192 棵原生树和 1616 个原生阶桶。
What this does NOT show: 没有在原 C 的核下逐轮证明该上界，没有通过 P196 的相加测试或全尾。
Inputs still missing for the target: 剩下仍需跨标签真实几何或算术支持。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 将有效条件、原门槛的反例和定预算最优主项合并说明。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-85
Lane / sub-task / target: A / (N)(v) / 原生整行见证的典型稀疏性 / P196 与 (N)
Headline (one sentence): LAST 与 THIN 的典型高重覆盖即使统一任意重排每个素数块，也只有 O_v(1/log X) 比例的零线能被一颗原生素数整行见证。
Claim type: PROVED
Polarity: POSITIVE
Exact statement(s): 高概率同时有 (WD1)，不假设原生 (N)。每行可换成任一 parity 与 target。另有 (WD3)，任何故意安排斜率且违反 (JZ2) 的指定参数请求表都要找到该范围的真实共同因子。
Hypotheses / conditions (verbatim): 按 P57 或 P63 的抽表分布，v 先固定，起点未有效化。每颗支撑素数允许一个全局独立的二维块双射。整行包含所有整数 lifts。WD3 只对原始 PAIRED 零线见证。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-14–15、56–57、63、65。
Proof location (section numbers of this report): WITNESS_DENSITY.md §§1–5。
Most fragile step: 整行强制真实的联合阶 d|D，但不必相等。先固定方式和模数，方向独立时求上尾，再与全盖及去重事件取交。
Numerical checks done (what, code location, result): code/witness_sparsity.py，1610 个斜率、33720 次整行判定、1451520 次块排列，另验 12 组二项尾。
What this does NOT show: 没有对刻意选择的每张表证明 (JZ2)。不需要真覆盖逐行对应模型覆盖。
Inputs still missing for the target: 刻意与真实支持对齐的斜率仍需区分。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 允许一行由多颗本来不足以整行见证的真实素数组合接收。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-86
Lane / sub-task / target: A / (N)(iv) / 分数接手模型线 / P196 与 (N)
Headline (one sentence): 即使分数接手、任意共同块置换，典型表回收正比例的零线质量仍需每行平均对数级零目标份额或幂级非零份额。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE
Exact statement(s): 典型表以 1−o(1) 概率同时满足 (FW1)–(FW2)，真素数当中容许周期不整除模型周期者，允许不同指派选不同 parity、target。纯非零版不要求随机斜率。
Hypotheses / conditions (verbatim): P85 的抽样和模数，v 先固定，起点未有效化。每颗真素数总份额至多 k=⌊X^(.2v)/2⌋。每次指派在全部 lifts 上固定，按点截断为 1 后对零线平均。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-15、57、63、65、85。P-NTAIL-20 (T1)，陪集大小 a,b 满足 (ab)^(1/3)≥300，非零和。
Proof location (section numbers of this report): FRACTIONAL_WITNESS.md §§1–5。
Most fragile step: 共同活跃块上的 l 个点相关，只能用完整笛卡尔积交点数充当分子。没有此块时先按小阶高度删除有限批真素数。
Numerical checks done (what, code location, result): code/fractional_witness.py，3360 组零投影、635040 个共同环面点、448 条非零测试线全部通过。
What this does NOT show: 不限制原生覆盖的构造，也不排除刻意选择的对齐表。
Inputs still missing for the target: 若企图转回原生，仍缺足够多具有共同真素因子的指定方向。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 把典型表和最坏表区分开，汇总检验。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-87
Lane / sub-task / target: A / (i)(iii) / 低位仍有解的重数 / P196 与 (N)
Headline (one sentence): 用低位有解事件的二阶矩，可由一份全零输入给出整轮 Haar 并集的相加下界。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): 在同一轮，同一 parity 的非空零目标子面板 U，任意 A_p≥0，有 (∑_U A_p/D_p)²≤G_q(U;A) E_μ α_q²，G_q=∑_{p,t}A_p A_t/[r_p,r_t]。若在 S(X,3) 对每轮强求 G_q≤X^o(1)，则 A=1 已要求 D>p^a 对每个 a<1 达密度一，A=D/H 时同理为 H。
Hypotheses / conditions (verbatim): primary 整块按素数升序揭示，r_p 为 D_p 去尽 top q 后的低部。旧块 Haar，所有目标固定。有限不等式有效，渐近要求未给有效起点。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-02、11、86 的零线分解，P-NTAIL-195 的 d=3 正比例子窗。
Proof location (section numbers of this report): LIVE_ZERO.md §1。
Most fragile step: E_p 是旧块仍有解的事件，新块比例在 E_p 上为 1/L_p。不可把受先前事件影响的历史分布换成 Haar。
Numerical checks done (what, code location, result): code/live_zero.py，X=1072 的 4 个真实零目标按 fibrekit 与 CRT 得 (12244/765765)²<11722423/11286610335<13688/13018005。
What this does NOT show: 不说明全部目标和任意读序均有相加下界，也不把 G 的渐近代价归给 (N)。
Inputs still missing for the target: 从局部重叠转到整棵实核树仍无同等下界。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 有限核验原生光滑窗，止于 (LZ2)。
=== END CARD ===
```

```text
=== RESULT CARD ===
Claim ID: P-WALL-88
Lane / sub-task / target: A / (i)(iii) / 原生整轮光滑窗 / P196 与 (N)
Headline (one sentence): 在五亿以内每个整数光滑窗，用统一零目标可保住最大纤维价的 Haar 相加下界，行价则连单颗也可失败。
Claim type: FINITE COMPUTATION
Polarity: NEUTRAL
Exact statement(s): 每轮每个 parity 的非空零目标子面板均有 (LZ3)，两系数分别为 .870 和 .379。S(X,3) 统一 c=10 时为 .779 和 .311，另限 X≥10⁷ 则为 .499 和 .055。S(10⁸,3) 中单颗 103859419 对所有 targets 与 parity 均满足 (LZ4)。
Hypotheses / conditions (verbatim): 整数 1≤X≤500000000，S(X,1) 取 β=.453，原生 3,5。按素数升序揭示两轴完整 primary 块，先前各块取 Haar，子面板固定零目标。明确例外 (LZ4) 在全部单颗输入上取最大。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。P-WALL-02、70、87，P-NTAIL 的 PINNED §3 (R2) 对两个完整乘法陪集与非零和的界。
Proof location (section numbers of this report): LIVE_ZERO.md §§2–3。
Most fragile step: 上界用所有候选标签，包括零目标为空者，但应用只对相应子集。同一位置的所有事件更新后才取峰值，逐项向上舍入并防止溢出。
Numerical checks done (what, code location, result): code/live_zero.py 调用 live_zero.cpp 和 rare_fibres.cpp。25424041 颗中 5227239 颗入某窗，15 颗双符号轨道数 975482109，小窗独立复算 5724 项。全范围 6 组峰值断言全部通过。
What this does NOT show: 没有从有限窗推出尾部结论。没有把前面有真实事件的到达分布当成 Haar。
Inputs still missing for the target: (N) 仍缺原生跨素数兼容性约束。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 原生转用的后续检验聚焦 (WD3) 的最坏对齐情形。
=== END CARD ===
```
