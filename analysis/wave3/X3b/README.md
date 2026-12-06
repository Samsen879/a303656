# X3b · 小素数阶的 (SC) 有限认证

**结论。** 对全部 45 个素数 $5≤M≤211$，(SC) 对每个 admissible prime $p$ 成立。共复核 79,560 个 norm orbit 和 60,703 个 exceptional $(M,p)$。发现 0 个违反 (SC) 的字段。该区间内的 UNKNOWN、REFUTED 均为空。

**全部 admissible p 的认证。** 完整状态见 [certified.md](certified.md)。

**仅检查到某个 p 上界的结果。** 有限的素数阶范围为 $5≤M≤211$，本交付没有另外声明任何仅检查至某个 $p$ 上界的范围。

验证器以 exact ring product 复核 225 个 norm 样本，检查 285,184 项素数证明，并对 137 个字段完整枚举有序对。GNU factor 初次分解的快照到 $M=197$，累计留下 1,727 个按 $M$ 计的 unfinished norms 和 8 个未完成素性证明的 factors。重试改用 FLINT 和固定 seed 的 PARI/GP。

## 命题和 reduction

设 `M≥5` 为素数，`p≡1 (mod M)`、`p≡3 (mod 4)` 为素数，`μ_M` 是 `F_p^×` 中阶为 `M` 的子群。对非零 `z`，`N(z)` 计数满足 `x+y=z` 的有序对 `(x,y)∈μ_M²`。(SC) 的界为 `(M+1)/2`，允许取等。乘以 `u∈F_p^×` 后，coset `uμ_M` 对应同一个最大值。由于 `M` 为奇数，`−1∉μ_M`，所以这些和均非零。

同一个无序 multiset 至多给出两个有序对。若 `N(z)≥3`，选取两个不同的无序 multisets，用第一对的某个元素作除数，就得到 `1+w^b−w^c−w^d=0`，其中 `w` 是 `F_p` 中的 primitive M-th root，且 `{0,b}≠{c,d}`。令 `f(X)=1+X^b−X^c−X^d`，指数取在 `[0,M−1]`。在特征零中，`Φ_M=1+X+…+X^(M−1)` 是 primitive root 的 minimal polynomial。若 `f(ζ)=0`，则 `f=tΦ_M`，而 `f(1)=0` 迫使 `t=0`，这与两 multisets 不同矛盾。故整数 `R=Res(Φ_M,f)=∏_{j=1}^{M−1}f(ζ^j)` 非零。Conjugate pairing 给出 `R>0`，triangle inequality 给出 `R≤4^(M−1)`。由于 `Φ_M(w)=f(w)=0`，resultant 模 `p` 为零，因此 `p|R`。反过来，在 admissible `p` 下 `Φ_M` 在 `F_p` 中分裂成不同的线性因子，所以 `p|R` 会产生实际碰撞。两个不同的 multisets 至少有一个包含不同元素，因此该碰撞给出至少三个有序对。

令 `E_M` 为所有 resultant 的 prime divisors 中满足两条同余的并集。`p∉E_M` 时 `N(z)≤2`，已经足以推出 (SC)。对 `p∈E_M` 则逐个检查 `Nmax(M,p)≤(M+1)/2`。没有对 `p` 施加数值上界。

## Orbit、resultant、factorization 与复核

- 同一对中交换元素不改变 `f`。交换两对只改变符号，norm 乘以 `(−1)^(M−1)=1`。所有指数平移乘以 `ζ^a`，其 norm 为 1。所有指数乘以非零 residue 是 Galois automorphism，保持 norm。若至少一对有不同元素，可以用其中任一有向对归一化为 `(0,1)`。对另一对排序，取可得的 2 或 4 个候选中 lexicographic 最小的一对。两对都重复时整个 orbit 由 `(b,c,d)=(0,1,1)` 代表。保留可以发生 cancellation 的 orbit。
- [normgen.cpp](normgen.cpp) 用可分裂的 31-bit 素数 `q≡1 (mod M)` 计算 resultant 的模 `q` 值。每个 `q` 通过 trial division 判素，乘积是 `f` 在模 `q` 的全部 primitive roots 上的取值积。用 GMP integer CRT 合并，模数乘积严格超过 `4^(M−1)` 后，区间内的正 resultant 唯一。
- [generate.py](generate.py) 对 distinct norm 调用 GNU `factor`，重试时可调用 FLINT 和 PARI/GP。每个候选 prime factor 都有可独立检查的递归 Lucas proof。对 `p>2` 完全分解 `p−1`，并给出一个元素 `a`，使得 `a^(p−1)=1 (mod p)` 且对每个 prime `q|p−1`，`gcd(a^((p−1)/q)−1,p)=1`。所以 `a` 的阶是 `p−1`，从而 `p` 必为素数。递归止于 2。
- 令 `t=y/x∈μ_M`。固定 `t` 后，恰在 `z∈(1+t)μ_M` 时有唯一有序对。因此以 `(1+t)^M mod p` 标记 coset，对 `t` 的 tags 计数即可得到 `Nmax`。验证器以 `t,t^−1` 的相等 tags 独立重算全部已证明的 admissible primes，并在每个 `M` 对若干 `p` 逐一枚举所有有序对作交叉检查。
- [verify_cert.py](verify_cert.py) 与搜索代码隔离，使用 Python standard library。它检查所有 orbit，重算每个 norm 的独立模方程，并用 Parseval 与 AM-GM 导出的整数上界确认 CRT 唯一性。对每个 `M` 的固定样本，它另在 `Z[X]/(X^M−1)` 中乘所有共轭式，再按 `Φ_M` 取出确切整数。它会乘回每组 factors、验证 Lucas proofs、再生成 exceptional primes CSV 和每个 `M` 的 verdict。

## 文件和输入差异

[norms](norms/) 中每个 `M` 单独一份 JSON，列是 `b,c,d,norm,factorization`。大整数使用十进制字符串，factorization 是按素数升序排列的 `[p,e]` 列表，空表表示 norm 1，`null` 表示限时内缺少完整 factorization。[results.json](results.json) 记录每个 `M` 的覆盖范围、未分解的 norm、未证明素性的 factors 和最坏的已检查点。[exceptional_primes.csv](exceptional_primes.csv) 列出已验证的 admissible factors 及其 `Nmax`。[prime_proofs.json](prime_proofs.json) 存放 Lucas proofs。[violations.json](violations.json) 收录任何已找到的反例及其全部有序表示。[certified.md](certified.md) 列出最终结果。[REPLAY.md](REPLAY.md) 给出复核及再生成方式。[inputs.json](inputs.json) 固定文档输入的 SHA-256 和 Git blobs。分解或素性证明缺失会令该 `M` 的完整认证标记为 UNKNOWN。

- 附件称 `M=23` 的最大 norm 约为 `10^7`。独立枚举的确切值为 `96,468,992`。附件 pilot 的格式打印十进制位数减一，因此会显示 `~1e7`。计算无需执行附件 pilot，也未依赖其中的耗时。
- 附件 manifest 把目标分支简记为 `wave3/X3b`，任务原文使用 `wave3/X3b-small-M-complete`。交付为本地候选文件。冻结的 `wave3/integration` 在读取时解析至 `21ca85cc4eb2058ea165ceedabeb60425532a54d`。
- X3 定义适用于奇素数 `M`。本 X3b 的明确 scope 从 `M=5` 起，按 `Nmax≤(M+1)/2` 检查。同一上界出现在附件 X3 和 X3b 中。

=== TASK CARD ===
Task: X3b · 小素数阶的 (SC) 有限认证。
Result (one sentence): 对全部 45 个素数 $5≤M≤211$，(SC) 对每个 admissible prime $p$ 成立。
Exact scope of what was computed or checked: 所有素数 $5≤M≤211$ 下的 79,560 个 norm orbit，及 60,703 个已验证的 exceptional $(M,p)$。
Mismatches / failures / UNKNOWN items: $M=23$ 的最大 norm 为 96,468,992，附件 pilot 用十进制数量级显示为约 $10^7$。附件 manifest 与任务原文的目标分支名不同。该区间内的 UNKNOWN、REFUTED 均为空。
How to verify (one command): sha256sum -c SHA256SUMS && python3 verify_cert.py
Out-of-scope leads (at most 3 lines): 无。
=== END CARD ===
