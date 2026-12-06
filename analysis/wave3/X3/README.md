# X3 · Same-coset census

三个规定范围均已完成。在 579,174 个不同的 admissible `(M,p)` 中，未发现 (SC) 或 L4 超界。Index 2 的 1,170 行全部满足 `Nmax = (M+1)/2`。这组有限 census 为 (SC) 提供计算证据。一般指标下的 (SC) 仍待证明。

| 文件 | 完成范围 | 数据行 | 最后一个 `(M,p)` |
| --- | --- | ---: | --- |
| `census_small.csv` | 奇素数 `M ≤ 211`，admissible `p ≤ 10^7` | 573,730 | (211, 9,998,447) |
| `census_wide.csv` | 奇素数 `M ≤ 2000`，admissible `k ≤ 400` | 5,397 | (1999, 763,619) |
| `index2.csv` | 奇素数 `M ≤ 10^5`，`p = 2M+1` 为素数 | 1,170 | (99,839, 199,679) |

Admissible 指 `p = kM + 1` 为素数，且 `k ≡ 2 (mod 4)`。这个同余式等价于 `p ≡ 3 (mod 4)`，因为奇数 `M` 在模 4 下可逆，且其与 2 的乘积恒为 2。Index-2 段落的 “every prime M” 应用总定义的奇数条件。`(M,p)=(2,5)` 因两个条件均不满足而排除。任务采用 inclusive limits。

`summary.md` 给出各 `M` 的最大值、见证和 `k ≥ 6` 的结果。`by_index.csv.gz` 给出全部 331,123 个实测 `k` 的最坏比率及见证。所有 `M > 3, k ≥ 6` 的实测行中，最坏 (SC) 比率为 `3/4`，唯一达到点为 `(M,p)=(7,43)`，`N(8)=3`。

`violations.json` 为空数组。若有超界，程序为每个非零目标 `z` 和对应第二 coset 输出实际计数、阈值和全部 ordered pairs，并以最小 residue `v` 标识 `vμ_M`。重叠范围内的记录去重。

## Exact computation

C++ sieve 标记全部 `p ≤ 10^7`。每个 `M` 按递增的 `k=2,6,10,…` 扫描，保留相应范围内的素数 `p`。取 `a^k mod p ≠ 1` 生成 `H=μ_M`。其阶整除素数 `M`，故恰为 `M`。

- 当 `p ≤ M²` 时，按原始根的 coset 编号，遍历 `x ∈ F_p \ {0,1}`，对 `(xH,(1−x)H)` 计数。这等价于把每个目标缩放为 1。归一化后原第一 coset 为 `z⁻¹H`，原第二 coset 为 `z⁻¹vH`。每个有序 coset 对都可由一个原目标和一个原第二 coset 实现。对角表项的最大值为 `Nmax`，非对角表项的最大值为 `Ndiff`。
- 当 `p > M²` 时，任何有表示的目标都可除以某个第一坐标 `x ∈ H`，得到一组表示 `(1,w)`。同一个缩放保持两个 coset。其他表示唯一写成 `(x',rw)`，其中 `x',r ∈ H \ {1}`，给出 `w=(x'−1)/(1−r)`。反过来每对 `(x',r)` 恰给出一组额外表示。排除 `w=−1` 后按 `w` 计数，以 `w∈H` 判定同 coset。只出现一次的表示直接落入基线。同 coset 至少有 2 组表示，因为任意两个不同的 `H` 元素可交换且和非零。异 coset 至少有 1 组表示，因为可选 `w∉H` 且 `w≠−1`。所有超界目标通过计算 `H` 的缩放 orbit 恢复。
- 每行记录一个达到同 coset 最大值的 `argmax_z`。程序使用确定性次序，`argmax_z` 不要求是所有最大值点中的最小 residue。缩放还把 `H×H` 与 `uH×uH` 的计数逐一对应。

Index 2 时 `H` 是非零二次剩余，设 `χ` 为 quadratic character，`χ(0)=0`。对任意 `z≠0`，有 `Σₓ χ(x)χ(z−x)=1`。将 `x` 除以 `z`，再利用 `χ(−1)=−1`，归结为 `Σᵤ χ(u²−1)=−1`。后式由 `(u−w)(u+w)=1` 的 `p−1` 个解计数得出。对 `x≠0,z` 展开两个 coset 的 indicator，得到 `4N(z)=p−1−2χ(z)`。因此 `Nmax=(p+1)/4=(M+1)/2`，在非剩余目标取等。异 coset 的线性项相消、二次项变号，得到 `4Ndiff=p−3`，故 L4 在 index 2 取等。第三范围以这个 exact 公式生成。第一、二范围内的 index-2 行由 C++ coset table 独立计算，并与第三范围对照。

## Verification and provenance

独立的纯 Python verifier 检查三组 CSV 的完整 admissible 域、行序和 CSV 重叠值。以固定 seed `20261204` 每组抽取 50 行，按定义重算目标点及两个最大值。Index-2 抽样在剩余与非剩余两个目标类直接计数。大 `p`、小 `M` 的异 coset 检查独立枚举归一化后同一 coset 桶内的 ordered collisions，并由 `n(n−1)` 恢复桶大小。验证器还检查 JSON 中的每份证书以及所有超界行是否获得证书。具体抽样和结果见 [verification.log](verification.log)。

冻结 `wave3/integration` 的 GitHub 只读解析值为 `21ca85cc4eb2058ea165ceedabeb60425532a54d`，与交接 pin 一致。[GitHub commit](https://github.com/Samsen879/a303656/commit/21ca85cc4eb2058ea165ceedabeb60425532a54d)

来源归档、X3 段落、公共规则的 SHA-256 与工具版本见 [input_manifest.json](input_manifest.json)。数值枚举仅使用上述定义和范围，归档 pilot 未用作证据。产物哈希见 [SHA256SUMS](SHA256SUMS)。复跑见 [REPLAY.md](REPLAY.md)。

```text
=== TASK CARD ===
Task: X3 · same-coset census
Result (one sentence): 三个范围全部完成，579,174 个不同的 (M,p) 无 SC 或 L4 超界，全部 1,170 个 index-2 行达到 SC 上界。
Exact scope of what was computed or checked: 573,730 个 M≤211、p≤10^7 行，5,397 个 M≤2000、k≤400 行，1,170 个 M≤10^5、k=2 行，均限全局 admissible 条件。全部资格及重叠行通过独立核对，每组抽查 50 行。
Mismatches / failures / UNKNOWN items: Index-2 文字 “every prime” 按全局奇素数定义解释，(2,5) 排除。无未完成范围或 UNKNOWN。
How to verify (one command): bash replay.sh
Out-of-scope leads (at most 3 lines): 无。
=== END CARD ===
```

## GitHub 交付形式

原始 CSV 和完整统计表由 `bash replay.sh /绝对路径或相对路径` 重建，不随草稿 PR 存放。
该命令逐字节验证生成的 CSV、完整 summary.md、JSON 和抽查日志，并校验解压后的按指标统计表。
本目录的 SHA256SUMS 只覆盖源文件；OUTPUTS.sha256 锁定生成结果。
