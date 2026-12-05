# X6 · Lemma L4 的 Lean 4 证明

设 `p` 是 prime，`M` 是 odd prime 且 `M ∣ p − 1`。取 `(ZMod p)ˣ` 中
`M` 次单位根 subgroup 的两个 cosets `A = u·μ_M`、`B = v·μ_M`，
并把它们视为 `ZMod p` 的子集。对每个 `z ≠ 0`，令 `N(z)` 为
`A × B` 中满足 `x + y = z` 的有序对个数。

| Lean theorem | 结论 |
| --- | --- |
| `Wave3.L4.solution_count_le` | `N(z) ≤ M − 1` |
| `Wave3.L4.solution_count_le_half_of_ne` | 若 `A ≠ B`，则 `N(z) ≤ (M − 1) / 2` |

`card_mu` 用 Cauchy's theorem 核对 `μ_M` 的阶。coset 的成员条件等价于
`x^M = u^M`，所以不同 cosets 不交。`solutions` 对
`ZMod p × ZMod p` 的所有有序对按两个成员条件和原方程做过滤。

令 `D(T) = (z−T)^M + T^M − (u^M+v^M)`。Lean 逐项核对次数
`≥ M` 的系数为零，并核对 `T^(M−1)` 的系数为 `M·z ≠ 0`。
这里 `M ∣ p−1` 推出 `M < p`。两个坐标投影都在解集上为单射，
而 `D(z−T) = D(T)` 保证两个像集的元素都是 `D` 的根。
用 Mathlib 的 root count bound 得到两个像集之并至多有 `M−1` 个元素。
不同 cosets 时这个并的 cardinality 是 `2N(z)`。

## 输入与范围

- `wave3/integration` 在核对时与冻结 commit
  `21ca85cc4eb2058ea165ceedabeb60425532a54d` 一致。
- PR #50 的 head 是 `4548059e32dbbec29cc6bf597bea3591698a380c`。
  已核对该 head 的 Lemma L4，两个目标不等式都在 §2 的第 2 项。
  该报告路径在冻结 base 上返回 404，因此引用 PR head。
  报告 Git blob 是 `24fb710345467be98ab80130fc46262f68e21bdf`，SHA-256 是
  `b3e988d76118dadead3f097254e292aadbf197e2e6b5e489b009dc5f595062af`，
  与 PR packet 的 SHA-256 清单一致。
  [PR #50 的报告](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L91-L98)
- 任务附件 ZIP 的 SHA-256 是
  `c84fde096a7814c0f38ef69d351b219bef5a74b42176490151cef646563d3cc7`。
  其中 `codex/X6_lean_L4.md` 的 SHA-256 是
  `2dff209eca9b258aa56a62de7f53e17a3528f7eceb366b8b092f34ba241759dc`，
  `codex/codex_common.md` 的 SHA-256 是
  `3fb04849fa136380c7460f1b714fc017a10dc343539eb360c8901450e28f7f8b`。
- Mathlib 固定到 `c44e0c8ee63ca166450922a373c7409c5d26b00b`。使用
  Lean 4.19.0 kernel 检查任意满足假设的输入，证明中的运算均为 exact。
  本任务只覆盖两个 `z ≠ 0` 的不等式。同 coset 的 `M−2` 界与
  `z = 0` 的结论都超出范围。

## 验证结果

用锁定的依赖在独立的干净目录运行了 `lake build`。`clean-build.log`
记录了构建结果，`axioms.txt` 记录了两个 theorem 的 `#print axioms` 输出。
两者均只依赖 `propext`、`Classical.choice` 和 `Quot.sound` 三项标准 axioms。
源文件没有 `sorry`。两个独立构建的 axiom 输出逐字节一致。

=== TASK CARD ===
Task: X6 · Lemma L4 在 `z ≠ 0` 时的两个界。  
Result (one sentence): Lean kernel 已验证两个不等式，干净目录的 `lake build` 和 axiom 核对均通过。  
Exact scope of what was computed or checked: 任意 prime `p`、odd prime `M ∣ p−1`、两个 coset representatives 和任意非零 `z` 的两个 cardinality bounds。  
Mismatches / failures / UNKNOWN items: 冻结 base 不含 PR #50 的报告路径，已在独立的 PR head 上核对报告和 hash。本任务的两个 theorem 无未解决项。  
How to verify (one command): `bash verify.sh`（在 X6 项目目录运行）。  
Out-of-scope leads (at most 3 lines): 无。  
=== END CARD ===
