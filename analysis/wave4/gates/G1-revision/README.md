# Wave 4 · G1 修订提案与 X06 有界归档

**结论：在 owner 指定的有限 registered-panel 读法下，提议 G1-a（限共同已核 D-CRIT scope）。** Phase 2 提案为 A 两个 Pro 席及 flex 优先权。任何对 W4-R01-S1 全卡或无限 tail 的读法仍有证据缺口。当前只归档提案；无调度、执行 gate 或目标变更。

## 固定依据与 custody

以 integration `49bd54fa24f87fd240853345caaca65a3cd9b0d0` 为基线。保留 [原 G1](../G1.md)，按冻结 [04 §7、§12](../../_seed/04_ROUND_PROTOCOL.md)、[05 G1/K1–K5](../../_seed/05_GATES_AND_KILL.md) 及 [SYNTHESIS_GATE](../../_seed/prompts/SYNTHESIS_GATE.txt) 核对。逐项对读原 G1 的 20-ID 表与 [registry](../../_seed/targets.json)：N-FULL、N-COND、Y-STRONG、Y-WEAK、D-CRIT、D-INC、D-CORR、D-ARITH、D-TAIL、D-HEAD、R-FAMILY、DESCENT、LIT、EQBASE、SIM、INC-CENSUS、UNK3、HEAD-DATA、PTW-SCOUT、HUMAN-REVIEW。仅 D-CRIT 共同审阅范围、SIM 有限记录和 K1 计数口径产生本修订；其余审查状态沿用原卷宗。Registry 不改。

| Owner 授权归档 | Bytes | SHA-256 | ZIP 检查 |
|---|---:|---|---|
| [W4-R01-S1-REF2.zip](evidence/W4-R01-S1-REF2.zip) | 16887 | `8a880615709356bfc2266089dab413ee278a321f3a256812278b6d5c8ab585d5` | 8 regular files、3 directory entries；7 个 manifest hash 通过 |
| [W4-newonly-probe.zip](evidence/W4-newonly-probe.zip) | 10481 | `ade3879ae87b5d924816ec9db60c085b79e5c8ad946a782e269844ded4f6ab0a` | 7 regular files、1 directory entry；6 个 manifest hash 通过 |

逐个核对名称、唯一性、类型、上层路径和非加密成员。只归档两份原 ZIP，不解包入库，无截图。对两个 ZIP 和内部 15 个文件运行 privacy scan，0 findings、0 archive errors。附件文字仅作为待判证据。作者程序未执行。

## D-CRIT · 共同 scope 与分别核验

Claude Opus 5.5 的 W4-R01-S1-REF2 明载盲审，完成结论后才读 W4-R02-S3 卡。其 report/card 短 SHA 与本固定树完全一致：`030e4bbef4f2c807ecd804a430257bba011fc530db751596edb86bae165eac57`（report）及 `ccc160daf2e3cac2ef961ced4d26b4678d57dabde492e244262978ed86a189c3`（card）。与 [OpenAI W4-R02-S3](../../rounds/R02/S3-R-D-CRIT/original/W4-R02-S3-referee-card.txt) 对照，有独立 model-family 回件且确指同一 W4-R01-S1。两票按各自原陈述的交集计，未将任一审阅外推。

| Scope | 第 1 票及第 2 票 | 公开 X06 / 未重放部分 |
|---|---|---|
| §§2–5 的显式 Φ_k：固定 targets、全 prime-primary reveal、先 inflation 转 Haar 再在 gcd 商条件化 | 两份 ACCEPT，**共同 2/2**。 | R01 X06 已核保守分项与有限构造，未把实际 distorted measure 当 Haar。 |
| §6 固定 p≤10⁷、四 parity 任意逐素数固定 targets 的 finite no-cover | 两份 ACCEPT，**共同 2/2**。Claude 报告 Float64 的 C 粗成本 0.892034。 | [R01 X06](../../rounds/R01/X06/VERIFICATION.md) 已有独立 exact outward 上界 **0.892035**，共 332397 inert primes、77648 rounds、53393428 ordered pairs。该值为保守 census 上界，满足严格小于 1，且非 sharp。对任意子族可先延拓 targets 再投影。 |
| 更紧的 C envelopes、orbit/mixed/exterior 与 §9.9 | OpenAI 自建整数证书最紧类 0.626787；Claude 未重复。 | R01 X06 只对原 sharp 表做 receipt arithmetic（最紧类 0.626804），未独立重建这些表。新 miniature 仅核 §9.1 小范围。 |
| §7 简单接口与 §10 逻辑 | Claude 对 §7 给 ACCEPT、对 §10 逻辑给 VERIFIED。OpenAI 卡未打开 §10，故无共同第二票。 | Claude 基于 (9) 级输入给出约 0.027（class 10 binding）的 Float64 计划数；本提案未将其登记为 exact threshold。 |
| §9.1 完整包络及 §10 的 0.043 | 不在共同已核结论中。 | 未独立完成；不计 0.043。0.803313 和新旧拆分后的 sharp reserve 仍待规范重放，§10 的 tail 假设仍未证明。 |

按 04 §7，**仅**共同 §§2–5 判据及使用已公开保守复核的 §6 固定有限结论作为 G1-a 的接受证据。原整卡具有超出共同范围的数值义务，不能给整卡独立 replay、Tier-S、N-COND 或 N-FULL 自动升级。如果 gate 需要整卡所有数值齐备，严格整卡 G1-a 仍待 owner 核定与重放。无 referee 研究时长认证。

## SIM · frozen registered panels

从 [X02 原 schema](../../codex/X02/MODEL.md) 的七个 saved CSV 读取精确有理数。逐行重算 (E_alpha2 − diag)/M²，对照 inflation 栏；只选 k>3 且 M>0。不模拟，不变换既有 targets。41712 行中 17424 行符合（greedy 792、max 792、rand 15840）。两个 order 和全部六条 schedules 均有覆盖；每一列的最大值是该 saved order/schedule 所有选中行之最大。

| Schedule | prime · 176 行/组 | pp · 2728 行/组 |
|---|---:|---:|
| 0.05 | 57455046173186157475/94985245440335146248 | 1082342800/893871739 |
| 0.1 | 230635666718415432250/377315004626681953689 | 26847800/21316689 |
| 0.25 | 38995245706204765190597405/61582230949038185336711904 | 9498013/10709376 |
| 0.5 | 687312851945504071082504625/1075556967589803797362282304 | 40607/43320 |
| c1 | 48223231954431515625/75691535755146790336 | 2681/2888 |
| c2 | 687312851945504071082504625/1075556967589803797362282304 | 40607/43320 |

全局最大是 **26847800/21316689**，F4-2205、class 10、pp / cap 0.1 / k=10。saved max 策略达到与原 greedy summary 相同的峰值。cap 0.5 全 order 最大 **40607/43320**，同 panel/class/order/k 的 rand seed 19。各组严格低于 3。未采样的目标、空轮的 inflation、延伸 order 的尾项及无限 tail 不由此判定。

## §9.1 · 独立推导、测试、成本与阻断

固定 p 的两轴长度为 h、k，最大素数块 ℓ 的阶为 s、t。对 target z，完整 native fibre 记 F(z)。按有效 lower residues 计数 n(u)，于是 trace 为 n(u)/(st)，Haar 平均为 |F(z)|/(hk)。对角上界的固定 z 部分为两者的 max × mean。令 g=gcd(h,k)，γ=9^(h/g)；在 25 生成的子群找 b 使 25^b=γ。把 target 乘 γ，将整 fibre 平移 (h/g,b)。因此对角只需每个 target orbit 一代表，零 target 自成一轨。

同轮 p、q 在两个完整共享 lower gcd 商分别计数 A、B。记商大小 D，则给定商的 conditional density 是 D·A/(h_pk_p) 与 D·B/(h_qk_q)。先使用 (4) 将函数放回 Haar，再在商上平均，得到式 (7) 的 D·dot(A,B)/(h_pk_ph_qk_q)。两个原 orbit 的平移投影给相对平移子群，遍历其元素与代表对即可取最大。distinct pair 从无序转有序时乘 2。这个逐项包络允许不同 pair 的最大值在不同 targets 处达到；只构成统一上界。schedule C 在 p=43,127 的 ℓ=7 miniature 只有 prior ℓ=3，inflation 为 4/3；[checker](code/envelope.py) 给出加 inflation 的归一化前二阶矩包络。若计入 G1 report 的坏质量分母，另除以 4δ(1−δ)=3/4。

先运行 miniature。p=43,127，四 parity，完整 period (21,21)、(63,21)，共享商 (3,3)。直接枚举各目标与 orbit 法一致，合计 21506 个非空 target pairs。00/11 的 pair 上界 20/64827、加 inflation 包络 668/194481；01/10 为 1/1323 和 8/567。向上端点分别为 3434783/10⁹ 和 3527337/250000000，逐类检查舍入方向。零 target 与空 fibre 的贡献按零/稳定平移处理。此为一个 pair 的 control。

成本评估：miniature 约 0.036 CPU s。即使用同样小的 pair 线性乘 8160，四 parity 约 293 CPU s，但这低估了较大 native tori、target 差分和共享商；不能作任务上界。冻结 report §9.1 明列 1632 primes、8160 pairs；其已记录的小面板逐项相关约 1318 s wall、固定-target orbit 上界约 1436 s wall。这些是算法成本参照，阶段会交叠，未加总成研究时长。还须验证完整旧面板拼接与正部余量。当前没有验证过能把相关子问题分片并同时满足每片 5 CPU s / 128 MiB / 20 wall s 和合计 30 min 的计划。因此未启动 full replay，未采用 0.043。10⁸ 与 K′_O 的重算只列条件性计划项。

两次 sandbox 调用都 exit 0，caps 为 128 MiB、5 CPU s、20 wall s，no network / credentials / host mounts。两次均为自写 checker，均在 30 min X06 phase 内。源 pin、表 pin、镜像、开始时间、真实输出见 [REPLAY.jsonl](REPLAY.jsonl)。

```sh
d=analysis/wave4/gates/G1-revision
python3 -I "$d/replay.py" envelope.py
python3 -I "$d/replay.py" panels.py data/F1-315/rounds.csv.gz data/F1-3465/rounds.csv.gz data/F1-945/rounds.csv.gz data/F2-105x35/rounds.csv.gz data/F2-1155x165/rounds.csv.gz data/F3-2431/rounds.csv.gz data/F4-2205/rounds.csv.gz
```

## Probe · 计划价值与边界

附件将 (10⁷,X] 的 new-only (9) 级 Float64 费用在 X=2·10⁷、4·10⁷、8·10⁷、1.6·10⁸ 分别报为约 0.000326、0.000766、0.001300、0.001910。最高截点中 31<ℓ≤1000 约占 85%。附 Dickman 拟合与尾端外推为 heuristic，未控制增量继续增长或 gcd 与 inflation 的尾部耦合。该 ZIP 独立于 referee verdict。本任务未执行其中任何程序，不把 probe 输出、任何未核阈值或模型用作证明。

## 冻结规则与 Phase 2 提案

- **G1-a**：owner 指定有限 registered-panel 读法。共同核定 D-CRIT scope 与有限 SIM 条件成立，提议 Phase 2；整卡接受和无限 tail 的结论仍留空。**G1-b** 每种试过 order 随 k 增长仍 UNKNOWN。**G1-c** LIT 无 (N) 定论且来源待 spot-check。**G1-d** 无经核 native cover；X03 仅 N=3465。**G1-e** 为 FALSE，Φ_k 已存在。
- **K1**：依 owner 指示只计实际派发且无 accepted/under-review 输出的 round。原卷宗中 B、C、L、E、S 的未排班空轮不触发。A/R/X 有归档输出；E 一次有独立 paper memo，compute 仍隔离。B 的 DESCENT HOLD 来自 G1/B0（一般 B1 未被判 within reach），不靠空轮计数。**K2–K4** 无新增双拒、连续 DRIFT 或同一 subtask 三次已派发无候选证据。**K5** 两个既有越界任务 R05-S4 和 R05-S5 保留 quarantine / archival-only 边界，不复跑；缺估计者仍 UNKNOWN，未加授权。
- **保护决策**：冻结 G1-a 的 A3→A4→A5 路径不能释放 A5；当前只提议 A4 聚焦 31<ℓ≤1000。A 两个 Pro 席加 flex 优先权的提案不排 R07、不指定其余 seats。Referee queue 优先 D-INC、D-CORR、D-ARITH 的独立 referee。X lane 为 §9.1 保留预算位，只在已核分片与预算内执行；10⁸/K′_O 均需单独资源与批准。

## For the owner

请核验 §7 共同 scope 与 G1-a 有限读法的边界，尤其整卡、sharp 包络和无限 tail 三处。保留 LIT 来源核验、既有 A5、条件拼装等 HOLD 和两项隔离。修订的 12 小时窗口仅在 coordinator 将**经核验的修订提案发布给 owner** 后开始。本 PR、commit 和 CI 均不启动该窗口。STOP/PUSH、G3/G4 仍需明示审批，本提案无此权限。

=== GATE CARD ===
Gate: G1（R06 后，修订提案）
Case chosen: G1-a（owner 指定有限 registered-panel 读法，限共同已核 D-CRIT scope）；未执行。
Target status changes: 无；20 个注册目标保持现状。
Next-phase slot allocation: 提议 A 两个 Pro 席及 flex 优先权，下一 focus 为 D-ARITH 31<ℓ≤1000。Referee queue 为 D-INC、D-CORR、D-ARITH。其余席位未定；无 R07 dispatch。
Lanes on HOLD / killed: DESCENT 维持 HOLD。A5 和既有 holds 保留；R05-S4/S5 隔离边界不变。K1 仅计已派发无合格输出轮次。
Codex priorities: X lane 为 §9.1 留预算位；完整 replay 未通过，0.043 不计。10⁸ 和 K′_O 仅在资源和授权齐备时考虑。
Owner approval required: no（普通 G1 适用发布后 12h veto/edit）；保护性例外与 escalation 待 owner，STOP/PUSH 和 G3/G4 一律 yes。
Escalations: 共同 scope 与整卡的边界、§9.1 完整重放及 0.043 未核、有限 SIM 和 Float64 probe 不能外推、引用 spot-check 与两个隔离任务继续。仅 coordinator 向 owner 发布经核修订提案启动 12h。
=== END CARD ===
