# X4 · 有限指数模型的 covering 判定

共判定 **58 个实例**，30 个有 covering，28 个由 exact fibre bound 证明无 covering。两项一维 positive control 的原始 witness 均复核通过，CaDiCaL 使用同一批 primes 重新搜索，各自找到了另一组 targets。16 个二维 negative control 均无 covering。40 个 calibration 实例中，28 个有一个常值 fibre 覆盖整个 torus，其余 12 个无 covering。

## 输入与范围

- Integration base 固定为 `wave3/integration` 的 `21ca85cc4eb2058ea165ceedabeb60425532a54d`。PR #50 的 control 来源固定为 `4548059e32dbbec29cc6bf597bea3591698a380c`。`inputs.json` 记录 Git blobs、SHA-256、附件及 X4 brief 的 SHA-256。三个 upstream 文件的内容也与该 commit 下的 upstream `SHA256SUMS` 一致。[PR #50 的固定 revision](https://github.com/Samsen879/a303656/tree/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16)
- β-line 固定 α 指数为 0，取偶偶 class，所以值为 `1 + 25^j (mod p)`。`REPORT.md` §3.5 的 18 个 triples 与 `independent_checks.py` 的 `BETA_LINE` 完全一致。只用这 18 个给定的 primes 搜索，遍历其全部 attainable targets，未把原始 targets 用作 solver 输入。给定 pool 中有 8 个 primes 不在 `N=315` 的二维 `(3,5)` census 中，分别为 379、1171、5167、7603、19531、23311、34651、169831。固定 α 的模型只要求 `ord_p(25) | 315`，并排除除数 `p | 9·25`。β-line 的完整 prime catalogue 超出本次搜索范围。
- Erdős control 使用 `N=24` 和全部 `p | 2^24−1`。完整 factorization 给出的六个 primes 恰是 `toy_1d.json` 中 `a0` 的 pool。源 witness 对每行 `(p,h,r)` 的验证先核对 order，再换算为 `z=2^r mod p`。β-line 同样核对 order 并换算为 `z=(1+25^r) mod p`。`certificates/*-pinned.json` 是这两组已核对的源 witness。
- 二维范围包括 `(g1,g2)=(9,25)`、`(f1,f2)=(3^c1,5^c2)` 的四个 parity classes，以及题目列出的五个 calibration base pairs。在 calibration 中，任务只给了 bases，故取 `(f1,f2)=(1,1)`。两组的 period 均为 315、945、3465、15015。Negative control 只用 inert primes，calibration 分别用 `inert` 和 `all`。启动时没有收到 N3 的额外具体实例。

## 判定与验证

对于完整 prime pool，计算所有可变项的 `gcd(g^N−1)` 并用 trial division 完全分解，再按 base、coefficient 和 filter 筛选。`instances.json` 保存 gcd、完整 factorization 和每个 allowed prime 的 multiplicative orders。固定项的 order 也记录在表中，只对可变项测试 period。独立 verifier 重算 gcd、用 trial primality 验证每个因子、相乘验证完整性，再沿 modular cycle 求每一个 order。对 `(3,5)` 的四个 classes，四个 period 分别有 10、12、18、20 个 allowed primes，实际最大 `H_p=max(h1,h2)` 分别是 315、315、1155、3003，均低于源 brief 的 16384。复核此处的数值前提即可与 Theorem A 的预测比较，各实例的判定由下面的独立有限证明给出。

两个一维实例使用每个 attainable `(p,z)` 一个 Boolean variable、sequential at-most-one clauses 和每个 exponent cell 的覆盖 clause。CaDiCaL 1.9.5 的 seed 为 0，β-line 的 CNF 有 1,938 个变量和 3,177 个 clauses，Erdős control 有 99 个变量和 158 个 clauses。

二维实例均在 exact presolve 阶段决定。若某个 `p` 的两个 orders 都为 1，则 `z=(f1+f2) mod p` 覆盖全 torus。其他实例对每个 `p` 枚举 `Z/h1 × Z/h2` 的所有 cells，求最大的 fibre 大小 `M_p`。每个局部 cell 在完整 torus 上有相同的 multiplicity，故任何一组 targets 的覆盖比例至多是 `Σ_p M_p/(h1·h2)`。28 个负例的这个有理数和均严格小于 1，最大为 `1652/1815`，出现在 `(3,5)`、class `(1,0)`、`N=3465`。`bounds.json` 保存逐 prime 的 maxima 和有理数和。独立 verifier 从 modular powers 复算并逐项比较。此次没有 SAT UNSAT claim，28 个负例均有可独立检查的 exact proof。

| Calibration 的 `(a,b)` | `inert` 的四个 N | `all` 的四个 N |
|---|---|---|
| `(2,3)` | 全部 UNSAT | 全部 UNSAT |
| `(2,5)` | 全部 COVER，`p=3` | 全部 COVER，`p=3` |
| `(3,7)` | 全部 UNSAT | 全部 COVER，`p=2` |
| `(5,7)` | 全部 COVER，`p=3` | 全部 COVER，`p=2` |
| `(7,13)` | 全部 COVER，`p=3` | 全部 COVER，`p=2` |

X4 的 `all` 按题面允许所有满足条件的 primes，包括 `p=2`。附件的 N3 prompt 将其候选版本写作 *all odd primes*，因此上表的 12 个 `p=2` witnesses 只属于 X4 定义。一般的 allowed-prime 筛选还需从 gcd 因子中排除整除 `f1·f2` 的 primes，题面只用 gcd 与 filter 的简写对本次二维参数有效。28 个二维 COVER 均由 `p=2` 或 `p=3` 的常值 fibre 给出。所有结论的 period 和系数范围见 `instances.json`。

`verify_cover.py` 是纯 Python 的独立 verifier。它核对 primes、targets、orders 和代表元覆盖，并利用已验证的周期将覆盖提升到所声明的 torus。两个 pinned witnesses 和 30 个本次找到的 witnesses 共 32 个文件全部通过。`REPLAY.md` 给出源输入验证、完整重算及输出比较命令。

=== TASK CARD ===
Task: X4 · Decide coverings in toy models
Result (one sentence): 58 个实例中 30 个 COVER、28 个有 exact UNSAT proof，两项一维源 witness 与重新搜索的 witness 均通过验证。
Exact scope of what was computed or checked: 2 个一维 control，16 个 `(3,5)` inert negative control，40 个固定 `(f1,f2)=(1,1)` 的 calibration。已核对完整二维 prime census、32 个 COVER certificates、28 个逐 prime fibre bounds。
Mismatches / failures / UNKNOWN items: X4 的 `all` 包含 2，N3 的候选版本仅含 odd primes。β-line 只用给定的 18 个 primes。没有额外 N3 实例或 UNKNOWN。
How to verify (one command): `python3 verify_results.py`
Out-of-scope leads (at most 3 lines): N3 的 odd-only variant 或排除 order-one primes 的 calibration 可分别测试。
=== END CARD ===
