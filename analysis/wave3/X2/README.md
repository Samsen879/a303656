# X2 — 固定版本的 finite checks 重放

在 7 个独立的 detached worktree 中执行 C1–C7。完整命令、退出码、wall time 和结果见 [results.csv](results.csv)，原始输出见 [logs/](logs/)，再生成的证据见 [evidence/](evidence/)。本次核对的范围为所列 finite checks。A303656 仍为 `UNRESOLVED`。

| Component | 固定输入 | 执行范围与观测 |
| --- | --- | --- |
| C1 | `21ca85cc4eb2058ea165ceedabeb60425532a54d` | `verify_public_repository.py` exit 0，`verdict=PASS`。验证 frozen authority、public receipts、递归 validator 和生成文档。冻结包 SHA-256 为 `3033149749b1dbfb70ac73190d5323ee1817a219ce07c1e1913d1008c8629d35`。 |
| C2 | `21ca85cc4eb2058ea165ceedabeb60425532a54d` | Triage `REPRODUCE.md` 的两条 Python 命令和 package SHA-256 全部通过。另独立调用 frozen C21 verifier 及 `checks/` 下全部三条 Python 脚本。C21 的 29 个 budgets 最小余量为 `2465867/878169600`。C22 得到 `80/60/46`、33 个 budgets、base `155932663/190512000`、最大值 `(11,11)` 的 `4238011529/4390848000`、余量 `152836471/4390848000`，以及 7/11 联合上界 `31/75`。 |
| C3 | `4548059e32dbbec29cc6bf597bea3591698a380c`（#50） | 独立脚本返回 `ACP_INDEPENDENT_CHECKS_PASS`。producer quick mode 通过 steps 1、3、4，在 step 5 被 `Killed`。随后用独立整数 verifier 重放全部四份 Theorem A certificates，用原命令重放 Theorem R、horizon、frontier 和 CP-SAT controls。 |
| C4 | `9fdecea0dffc32192dba31318407beedea1d32eb`（#197） | 两个 native families 的 window endpoints、重复 label、whole-modulus 非乘性对照通过。`q≤512` 中奇数与 4 的倍数的部分和输出 `11.043862848444503`、`12.850736604971297`。额外使用 `Fraction` 验证两项与源码标称值 `11.043862848`、`12.850736605` 的误差都严格小于 `1/100000000`。 |
| C5 | `44bbb5b97bad5ff75649cb48895be9ed92d0f390`（#208） | 两组 native families 的直接卷积与 primitive energy 恒等式在 `q∈{1,4,7,8,12,21,24,56,120}` 逐项相等。24 到 120 的 Gaussian 能量增量为 `11/288`、`319/57600`。这是原文方差增量除以 `π²` 的值。 |
| C6 | `6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60`（#212） | 216 个低模数 cell、36 个实际用到的 phases、4 组 norm kernels、split prime-power pushforward 和 `2/27` 通过。在 72 个 cells 有 2 个匹配 phases，在另外 144 个 cells 有 9 个。独立的有理数上取整检验给出 `<664964/10^9`。 |
| C7 | `e758a42be8f61cc3ee5091f3ee6e2b04a195aefe`（#166） | `replay_665.py` exit 0。重放到 35803 的 3,802 行 finite certificate、36 phases、1 个正例和 2 个负 residual controls，以及 `35801 < p ≤ 10^7` 两种尾部算法各 660,776 行。每种算法有 330,484 inert 行和 330,292 split 行。inverse majorant 为 `10769/9040`。 |

## 精确比较与适用范围

- C2 再生成的 `verification.json`、`root_c22_results.json` 和 `c22_independent_budget.json` 与 frozen 数据完全一致。`root_c21_results.json` 除 runtime `seconds` 外一致，所打印的文件 SHA-256 随 `seconds` 变化。两套重放 C22 budgets 与 `a2_agent__c22_independent_budgets.json` 的 33 项 `(M,t,budget)` 全部逐项相等。`c21_agent__c2_g6_replay_verified.json` 是独立历史附件，其哈希通过，指定命令范围只含此附件的哈希核验。Wieferich 重放仅检验 5 个指定素数的模幂与 `p mod 4=3`，另用 trial division 核验这 5 个素数。
- C3 的 24 项 Phase 1 核验含 46 个 frozen C21 primes 和 29 项 frozen inequalities。catalogue 校验核验 5,709 个已列素数，扫描 `p<110000000` 得 4,160 个 `H<32768` 的 inert primes，`B=2048` 的 modular check 通过。fibre stats 重算 90 个 `h3·h5≤60000` 的行及固定种子的 40 行样本，12 个超大行保留上界。Theorem A 的 4 组上界依次为 `0.6830 / 0.7733 / 0.7454 / 0.7874`，独立整数直方图和有理数计算与 frozen JSON 的 257 项贡献逐组一致。Theorem R 的 `K=29` 和 `K=146` 最坏值为 `0.995116`（class `10`，`(13,13)`）及 `0.998929`（class `11`，`(83,83)`），对应 69 和 2301 个 budgets/class。Horizon 为第 19,789 个 inert prime `473899`。Frontier 重放的 L4 及 census 与 frozen JSON 一致，`M=23` 的 `23×23` local tiling 和全部三个 CP-SAT covering witnesses 另行逐点核验。
- C5 的 verifier 覆盖 Gaussian finite profile。#208 关于 indicator 的解析陈述和它引用的 #198 论证在本次 replay 命令范围之外。
- C6 kernel 测试覆盖 dyadic `e=3..8`、ternary `e=3..5`、inert `p=7,11,19` 的 `e=1,2` 及 split `p=5,13,17` 的 `e=1..3`。split residues 检查 minimum `1−1/p` 和相邻深度 pushforward。C6 直接使用有理数 `c=11597226/10^12`、`r=339970117/10^9`。C7 证据确认两数高于重算得到的对应 upper enclosures。
- C7 的 `∑(35801 < p ≤ 10^7) c_p` 重算上界低于原文的 `0.000011597225645782030`，split 产品上界低于原文的 `0.339970116111670661`。两套 finite cost 相差 `<1/10^45`。原 verifier 的最终 exact upper 约为 `0.0006649638527589817800557346110`，单独用有理比较证实其严格低于 `664964/10^9` 和 `665/10^6`。约数仅用于展示，精确分数见 [C7 log](logs/C7.log)。

## 出处差异与 UNKNOWN

- C3 的预期 producer 末行是 `ALL CERTIFICATES REPLAYED`。实际 quick run 为 exit `1`，最后两行是 `== 5. Theorem A (no covering with all H_p < 16384): exact check of the four measure certificates` 和 `Killed`。原命令在 684.492 秒停止，未生成 Theorem A JSON。独立 verifier 使用同一批 pinned weights 与 measures，以有界内存逐 prime 枚举整数直方图，四份证书精确通过。其余步骤由未改动的原脚本分别执行。详情见 [C3 log](logs/C3.log)。
- C7 的任务表将 `664964/10^9` 归入 #166。#166 的 README 标明 `P(S∞=0)<665/10^6`，重放输出的 `terminal_zero_bound` 为 `665/1000000`。`664964/10^9` 是 #212 README 和 `verify.py` 中明确使用的阈值，亦由 C7 重算的 `exact_upper` 严格推出。
- C4 源码对最终部分和运行 `assert abs(float(partial)-expected)<1e-8`。原样执行此断言，并用 [exact_c4.py](exact_c4.py) 独立执行同一容差的精确比较。
- C3 producer report 写 `α`-line `h3 | 3465` “在 1200 s 内 UNKNOWN”。指定的 quick mode 将该实例限时设为 `120` 秒。本次 `α=3465` 在 120 秒返回 `UNKNOWN(time limit)`，base-2 `N=630,6930` 分别在 60、62 秒返回相同状态。`α=315` 的原 solver 返回 `INFEASIBLE`，`N=24` 和 `β=315,3465` 给出分别含 6、18、25 行的 covering，与 frozen witnesses 相同。
- C2 的历史 `9.7e14` 搜索界未重跑。C3 的 `full`、`full lp`、临界失败试验 `K=30`/`147` 和 C7 解析尾部所引用的定理推导均在指定执行范围之外。

## 输入保全

Integration ref 与五个 PR head 在读取时均与要求的完整 SHA 一致。各 worktree 的 `git status --porcelain=v1 --untracked-files=all --ignored=matching` 在前后均为空，日志含各自 HEAD 与 tree。C2、C3、C7 的 JSON 和 logs 写入各自 worktree 外的 disposable packet 副本。`inputs/` 保存用于核对的 tracked input SHA-256，C1 的 11,537 条全树记录以 gzip 保存。C3 的 88 条记录包含它自己 pin 下的 frozen triage packet，用于 `AUDIT`。GitHub 使用只读 fetch。本地封装以 [SHA256SUMS](SHA256SUMS) 验证，重跑命令见 [REPLAY.md](REPLAY.md)。

```text
=== TASK CARD ===
Task: X2 — Clean replay of the load-bearing finite checks
Result (one sentence): 六个组件的指定命令全部通过，C3 quick mode 在 step 5 停止，其 finite 证书由独立整数 verifier 和原脚本逐项补齐。
Exact scope of what was computed or checked: C1–C7 的固定 Git 输入与指定 finite replays，另做 C2 锁定表比较、C3 证书复核、C4 有理重算、C7 阈值和系数比较。
Mismatches / failures / UNKNOWN items: C3 缺少 `ALL CERTIFICATES REPLAYED`，实际为 `Killed`、exit 1；三个预期 CP-SAT 限时例仍为 UNKNOWN。`α=3465` 指定 quick 限时为 120 秒，producer report 长跑为 1200 秒。#166 文字阈值为 665/10^6，重算 exact upper 亦严格低于 #212 的 664964/10^9。
How to verify (one command): sha256sum -c SHA256SUMS
Out-of-scope leads (at most 3 lines): 无。
=== END CARD ===
```
