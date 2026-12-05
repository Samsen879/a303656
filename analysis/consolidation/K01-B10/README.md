# K01-B10 · Ledger pass 1

在 `consolidation-seed`（`0edeb6280e93a646435948b27e6ac60c786fc49a`）上按 B10 的 PR 顺序整理了 59 条 ledger。保留 seed 字段，按实际内容填写路线、主结论、依据与依赖。59 个 PR head 都与 seed SHA 一致。另从固定 head 逐字核对了 111 条文件引文，从冻结 PR body 核对了 20 条引文。冻结 validator 在 `--strict` 下返回 0 errors、0 warnings。

| 字段 | 计数 |
| --- | --- |
| `status` | `SUPPORTING` 52、`SPINE_CANDIDATE` 6、`SUPERSEDED` 1。其余为 0。 |
| `claim_type` | `PROVED` 57、`FINITE` 2。其余为 0。 |
| `polarity` | `POSITIVE` 51、`NEGATIVE` 8、`NEUTRAL` 0。 |
| `route` | `TRANSFER_DENSITY` 48、`CLASS8_Q4` 4、`GAP24` 3、`RANK7` 2、`BOOLEAN_SIEVE` 1、`H91` 1。 |
| `verification` | `SELF_CHECK` 56、`INDEPENDENT_REPLAY` 3。其余为 0。 |

## SPINE_CANDIDATE

- #2276 给出固定 `θ>2/3` 时两个原生模 216 相位的逐窗 Boolean 下界，并附独立解析 audit。
- #2284 的有限群 `3/2` 卷积界为 #2288、#2336 和 #2342 的整窗估计提供实际前缀误差界。
- #2401 独立核验 Q1 的 signed、diagonal 和 Fourier 两端点改进，并提供后续整窗反复使用的物理 `K42` 输入。
- #2487 将 marked deep-power tail 推到所有 `Z≥1`，并给出按实际保留深度计费的形式，供更早起点使用。
- #2529 给出适用于任意有限加法群两值周期前缀的 sharp coefficient 1，后续固定起点证书直接使用它。
- #2556 利用实际最大轴阶限制联合阶区间，给出 B10 在 `X≥2^(2^30)` 的最紧物理上界 `9.8421962104715835%`。

## 跨批次替换线索

- #2401 may supersede #2219。仅指数值整窗上界。#2401 的 s=64 证书更早、上界更紧，采用独立的 Q1 实现。K03 可核对 #2219 是否还有单独使用的 signed allocation。
- #2342 在本批内以不同 tail 给出更早起点，并收紧 #2336 的 s=67 数值结果，已记录双向 supersession。#2342 继续使用 #2219 的 signed allocation。#2556 继续使用 #2550 的 three-capacity 证书。

## Route proposals

无。`OTHER` 为 0。

## 分类疑点与证据边界

- #2267、#2274、#2281、#2288、#2291 支持各自的残差分解或局部上界。这几条各自留下 s=67 gate，#2336 才组装全窗。#2336 的固定 head 给出证明、selector 及精确算术，并记录全输入 audit 待完成。#2401 提到更新的核验状态，只把 #2336 用作数值比较。
- #2270 的原生 determinant、半开端点和有限 control 可以复验，解析消去仍待独立 audit。#2276 在临界长度给出较弱结论。#2289 排除 absolute packet budget。#2386 的共享活跃模数项、#2409 的 signed cross-q 项、#2435 和 #2439 的长滞后，以及 #2528 的指定移动标签仍开放。#2439 的证明范围是逐 divisor 求和。
- #2340 的六个素因子属于辅助整数 M，并排除 normalized `h=1`。#2354 给出五个保留 M 与测试局部类的有限 controls，涉及原稀疏指数公式和实际高度的结论仍开放。literal C 的两平方结论为 UNKNOWN。#2507 证明小平方自由分母排除与 uniform 71 gate，其余正有理分母仍开放。
- #2368 修正为 frozen upper envelope 至多翻倍，actual base-3 order 可达四倍。#2372 以同一包络处理 signed parity，保留零列及物理端点。#2394、#2396、#2399 各有不同的起点和上界。#2410 起按各自阈值记录 safe 与 certified physical moment 两列，physical 列依赖已核验的 Q1 输入。
- #2425 给出一般的 collision-weighted transport 不等式，并在固定 phase/anchor 子面板应用。#2429 用单个真实两标签 fibre 证实小 anchor 的有限前缀估计无法统一搬用，故记 `FINITE`。#2436 的 Parseval 分解限于 positive posterior comparison。#2451 在 4089 起点复验了新上界并重放原 s=62 项。#2454、#2458、#2464 分别给出 3550/3650、真正 s=61、及更紧的 s=61 上界。#2465、#2471、#2478 的 safe 与 physical 比较也使用各自的起点。
- #2481 的 L=603 门槛只针对 `log Z>40`、完整 `q_Z` 和 lattice 条件。#2485 的 L=1 障碍针对其旧 raw 方案，#2487 扩展了适用域。#2486 是独立的 L=93 中间点。#2498 只给固定参数的必要大联合阶对数质量，L=1/512 gate 仍开放。#2502 用非对称的 axis reservoirs 取得更早起点及更宽上界。
- #2509 的撤回疑点涉及另一种 `mh/H3²` 分桶，原固定 head 的 `h/H3` 分桶与上界保留。#2514 提到一条较松的同起点 mh-bucket 计算，但未给出可确认的 PR 编号。#2516、#2519 和 #2522 的数学证明及完整 scaler replay 均有源文档支持。#2519 的进一步 root audit 在正文仍标为待完成。
- #2526 的 head 修正了 `r=n/m` 处的证明，并且本窗仅计统一的 `9/8`。#2529 的 16-cell Bernstein checker 是一般定理的一环。#2535 的 projection refund 要求实际周期已完成。#2540、#2545 用共享指数、等量相位与取整条件限制可退款范围，并计入重叠。
- #2284、#2289、#2435、#2498 有 checker 或明确 replay 记录，固定 head 未给出可逐字抄录的调用命令，因此 `verify_cmd` 为 null。B10 的 validator 校验 ledger 结构和引文。原 PR 报告的证明审计和重放范围见各行 `verification`、`verification_refs`、`notes` 和 `defects`。

=== TASK CARD ===
Task: K01-B10，ledger pass 1
Result (one sentence): 按 B10 的 PR 顺序完成 59 条 ledger，记录 6 条 SPINE_CANDIDATE，并通过冻结 validator。
Exact scope (which PRs or files, how many): seed 中 B10 的 59 个 PR，#2267 至 #2556 之间的指定成员，全部写入 analysis/consolidation/K01-B10/。
Validator result (errors / warnings): 0 errors / 0 warnings（--strict）。
Mismatches / failures / UNKNOWN items: 59 个 head SHA 全部匹配，缺失 0。claim_type UNKNOWN 为 0。开放的上层目标和适用边界见上节。
How to verify (one command): python3 analysis/consolidation/_seed/tools/validate_ledger.py --seed analysis/consolidation/_seed/seed/ledger_seed.jsonl.xz --digests analysis/consolidation/_seed/seed/digests.jsonl.xz --batches analysis/consolidation/_seed/seed/batches.json --batch B10 --repo . --strict analysis/consolidation/K01-B10/rows.jsonl
Out-of-scope leads (at most 3 lines): K03 可核对 #2401 与 #2219 的数值替换范围，见跨批次线索。
=== END CARD ===
