# Wave 3 R3: C21 and R(146) referee report

**TARGET REACHED — W3-R3，冻结范围审稿完成。**  
**裁决 —** (H1)、(H2)、typed restoration 与原始 \(K=146\) 的全部 9,204 个 budget rows 通过。PR §3.3 有一处 `exact Haar weight` 措辞须改，上界和结论均成立。  
**实测时间 —** R1–R3 的墙钟区间合计 **26 分 48 秒**。R4 从 20:26:30 至 20:32:31 UTC，报告整理、保存和交付核验共 **6 分 01 秒**。四段合计 **32 分 49 秒**。平台没有可审计的净研究计时，无法认定达到 90 分钟。

完整中文审稿报告（原审稿对话附件，未随本 PR 存档） · Haar-only 独立 verifier（原审稿对话附件，未随本 PR 存档） · 完整 gcd、factorization 与重建程序（原审稿对话附件，未随本 PR 存档） · 9,204 行、maximizing witnesses 与复算程序（原审稿对话附件，未随本 PR 存档）

## 可引用的三个门槛

这里的 **genuine root** 指一个不同的 \(p>3\)，满足 \(p\equiv3\bmod4\)、\(p^2\mid m\)，且对 \(b=3,5\) 都有 \(b^{\operatorname{ord}_p b}\equiv1\bmod p^2\)。有限模型始终使用同一个 Haar exponent pair \(e=(\alpha,\beta)\)，在 base 自身的 prime 取 eventual coordinate 零。

| 门槛 | 可引用的准确陈述 | 裁决与依据 |
|---|---|---|
| **Genuine \(\ge23\)** | 若 \(f_m(a)=0\)，则至少有 23 个 genuine roots。 | **ACCEPT。** Frozen C22 的 \(K=22\) 给出 23；C21 原始 \(K=21\) 给出 22。 |
| **Genuine \(\ge30\)，Haar-only** | 同一有限模型下，若 \(f_m(a)=0\)，则至少有 30 个 genuine roots。 | **ACCEPT。** \(K=29\) 有独立 Haar-only 证书，完全绕开 tilted weights。需要一条依赖较少的引用时，宜用这一条。 |
| **Pure \(\ge147\)** | 在**每一个**固定 parity class 内，至多 146 个不同 inert primes \(p>3\)，每 prime 给一个固定 mod-\(p\) target，其 fibres 的并仍漏掉正 Haar 质量。 | **ACCEPT — PROVED + FINITE COMPUTATION。** 这是未合并 PR #50 固定 head 的 Theorem R(146)。 |
| **Genuine \(\ge147\)** | 在指定 eventual-power 模型中，若 \(f_m(a)=0\)，则至少有 147 个 genuine roots。 | **ACCEPT。** PR 将此推论标作 **CONDITIONAL on (H1)/(H2) + FINITE COMPUTATION**。本次复核验证了该模型中实际用到的两个局部前提、restoration 和有限证书。 |

Pure 陈述逐一量化 parity class 和可选 targets。Genuine 陈述从既定的 \(m,a\) 以及整个 exponent space 上的 finite zero 出发。只在某一个 parity class 构造 covering，不能推出这个 genuine 前提。上述门槛均为有界必要条件；global (N)、LP、POS、无条件 almost-all 以及 A303656 的逐整数断言仍未由此解决。[Frozen C21](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/triage_packet/c21_frozen/PROOF.md) · [C22 independent referee](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/triage_packet/proofs/c21_agent__c22_independent_referee.md) · [PR #50 Theorem R](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L156-L181)

## (H1)、(H2) 与 typed restoration

**(H1) — VERIFIED。** 设 \(p>3\) inert，\(d_b=\operatorname{ord}_p b\)。若两个 bases 都满足 \(v_p(b^{d_b}-1)\ge2\)，则 \(\operatorname{ord}_{p^2}b=d_b\)。一方向由 \(b^{d_b}\equiv1\bmod p^2\) 得出，另一方向由 reduction mod \(p\) 得出。因此 \(s(e)_p\bmod p^2\) 只读 \((\alpha\bmod d_3,\beta\bmod d_5)\)。应区分它的两种用途。

- 对**已指定**的 \(a\bmod p^k\)，只要 \(s(e)_p\ne a\bmod p\)，residual 就是 unit，局部因子在任意 \(k\ge1\) 均等于 \(1+1/p\)。这是 genuine lower bound 需要的方向。
- 对**可选择**的 lift，每个 \(z\bmod p\) 上至多有 \(p-1\) 个 tame pairs。固定 \(3^\alpha\bmod p\) 后至多有一个 \(5^\beta\bmod p\) 与之相配。由 rigidity，每个 pair 只占据一个 mod-\(p^2\) lift，而 \(z\) 有 \(p\) 个 lifts。选择未被占据的 \(a\)，整条 fibre 就有 \(v_p(a-s(e)_p)=1\)。量词为“存在一个 lift”；换成“任意预定 lift”是 **FALSE**。[PR Lemma L1](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L32-L45)

**(H2) — VERIFIED，包括 residual 被 \(p\) 整除及任意高精度。** 设 \(p>3\) inert，至少一个 base \(b\) 满足 \(v_p(b^{d_b}-1)=1\)。任取 \(k\ge1\)、\(x\bmod p^k\)。固定除所选 base exponent 的 \(p\)-primary coordinate 以外的全部坐标，记所得信息为 \(\mathcal G\)。对每个非负可积且 \(\mathcal G\)-measurable 的权重 \(W\)，精确条件平均为

\[
\mathbb E\!\left[\beta_{p^k}(x-s(e)_p)\mid\mathcal G\right]
=\beta_p(r)
=\begin{cases}
1/p,&r=0,\\
1+1/p,&r\ne0,
\end{cases}
\qquad r=(x-s(e)_p)\bmod p .
\]

Regularity 使 principal order 每升一级乘 \(p\)，所以 residual 均匀遍历 \(r\) 的 \(p^{k-1}\) 个 lifts。对这些 lifts 的表示数求和，每个 mod-\(p\) ordered representation 贡献 \(p^{2(k-1)}\) 个 lifts。连同 \(\beta_{p^k}\) 的 \(p^{-k}\) 归一化，平均恰好回到 \(\beta_p(r)\)。因此 \(\int W\beta_{p^k}\) 介于 \(\int W/p\) 和 \((1+1/p)\int W\) 之间。端点由 **residual** 决定。Fresh-coordinate 条件不可删除，\(p=7,k=2,x=0\) 就有正质量的 coordinate 子事件使局部因子恒零。[C21 §2](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/triage_packet/c21_frozen/PROOF.md#L21-L54)

**Typed restoration — VERIFIED。** 精确的 mixed 陈述允许任意两个不交有限 inert prime 集 \(Q,T\subset\{p>3\}\)。每个 \(q\in Q\) 至少对一个 base regular，带任意 \(k_q\ge1\) 和 \(x_q\bmod q^{k_q}\)。每个 \(p\in T\) 带一个固定 \(z_p\bmod p\)，仅限制 \(|T|\le K\)，并允许给定 \(2,3\) 处的有限 norm 条件。结论是存在正 Haar 质量的 clopen set，同时满足全部 norm conditions 和 unit avoidances。

先选纯 \(2\)-primary cylinder 满足小素数条件。3 处可选 \(\beta\)-parity 使 residual 为 unit。固定该 parity 后，两个 \(\alpha\)-parities 给出的 mod-8 shifts 相差 2；不可表示的 residues \(\{3,6,7\}\) 中没有这样的一对。允许的 shift class 内可以选取满足所需有限精度的子 cylinder，全部 odd coordinates 保持自由。

写 \(F(p)=P^+(\operatorname{lcm}(\operatorname{ord}_p3,\operatorname{ord}_p5))\)，\(M=\max_{p\in T}F(p)\)，令 \(t\) 为 \(F(p)=M\) 的 active targets 数。大于 \(M\) 的 regular norm factors 按降序暂时删除，按升序用 (H2) 恢复。当 \(t<M\) 且 \(M\in Q\) 时，把 \(M\)-norm 转成一个 artificial target \(U_M=\{s(e)_M\ne x_M\bmod M\}\)。对任何非负权重，逐点估计给出

\[
\int W\beta_{M^{k_M}}(x_M-s(e)_M)\,d\lambda
\ \ge\ (1+1/M)\int W\mathbf1_{U_M}\,d\lambda .
\]

新 target 数为 \(|T|-t+\mathbf1_{M\in Q}\le K\)，而 \(U_M\) 只读整除 \(M-1\) 的 orders。归纳后取**全部 lower constraints 所定义的 success event**，它仍与 \(M\)-primary coordinates 无关。在这条 fresh fibre 上，每个被移除的 active target 至多占 \(1/M\)，故至少留下 \(1-t/M>0\)。任取一个依赖 \(M\)-coordinate 的正质量子集再作同样扣除，会使论证失效。Artificial target 也解释了为何不能从 catalogue 中删掉“本身 regular”的 prime。[Typed target invariant](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__c21_typed_target_invariant.md)

当 \(t\ge M\)，剩下的 direct cases 恰为 prime \(7<M\le K\)、\(M\le t\le K\)，外加 \(M\le7\) 的 base。一般行检查 \(C_M+A_M(t)+I_M(K-t)<1\)；base 单独检查 \(C_7+\operatorname{Top}_K\{p>7:F(p)\le7\}<1\)。两端 \(t=M,K\) 都已计入。Tilted measure 只在固定 \(2\)-primary 条件、尚未对其他 odd success events 作 conditioning 时用于 direct budget；其绝对连续性把正质量传回 Haar。最后在真实 \(f_m(a)\) 中令 \(T\) 恰为 joint-nonregular squared primes，统一取既定 target \(a\bmod p\)。若 \(|T|\le K\)，上述 clopen set 上原 integrand 全正，与 finite zero 矛盾。这一步给出 genuine 的 \(K+1\)。

## 完整 gcd 与 factorization

**FINITE COMPUTATION — 通过逐整数、逐因子比较。** 原始端点是 \(B=32768\)。对 \(b=3,5\) 分别构造

\[
P_b=\prod_{h=1,3,\ldots,32767}(b^{2h}-1),\qquad G=\gcd(P_3,P_5).
\]

每个乘积 16,384 项，最后一个指数是 65,534。对 eligible inert \(p>3\)，写 \(h_b=\operatorname{oddpart}(\operatorname{ord}_p b)\)。因 \(v_2(p-1)=1\)，有 \(p\mid P_b\iff h_b<B\)，故 \(p\mid G\iff h_3,h_5<B\)。两个 bases 可以由不同的乘积项见证。

独立程序实际构造了两个全尺寸乘积。它以 \(A_h=3^{2h}-1\) 建 remainder tree，计算 \(d_h=\gcd(A_h,P_5\bmod A_h)\)，再取 \(D=\prod_h d_h\) 和最终的 \(\gcd(D,P_5\bmod D)\)。最后一步必需，仅取 \(D\) 会高估 **1,230** 个素因子的重数，其中 \(v_{11}(D)=6881\)，实际 \(v_{11}(G)=3604\)。独立分解、认证 primality、提取 valuations 并得到 cofactor 1 后，才与固定 catalogue 比较。

结果为 **445,503 bits，134,110 位十进制，5,709 个不同素因子，重数和 96,337，最大素因子 2,094,938,071，其中 4,161 个 eligible inert primes**。完整整数在包内 `literal_gcd.dec`，完整分解在 `factorization.txt`。两者都与固定 catalogue 一致。[固定 catalogue](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/certs/catalogue_B32768.json) · 独立重建包（原审稿对话附件，未随本 PR 存档）

| 对象及编码 | SHA-256 |
|---|---|
| \(P_3\)，最短 unsigned big-endian，850,920,264 bits | `6ca385fc0f06191904db76a0e8cb65f0963ec85364aacc31fdf04f52f67aae7c` |
| \(P_5\)，同编码，1,246,575,654 bits | `bd06b0595759c695fc5be36147ea43cecff479d130d013e848ef4e3ed4a233b7` |
| \(G\)，同编码 | `09b660c7071ee7ed0f6eb4bc91d7ebdf7690e4e0ad436e7dc0c4ea1025a8ce6a` |
| \(G\)，ASCII 十进制，无末尾换行 | `48629e6e74b32ff518c4de9f75409a1ca88c54228aa09f7804f9d706542841af` |
| Factorization，按 \(p\) 升序，每行 `p e` 加 LF | `e1408bf400962faeb89f21a66bf4d712394f2596cd604fc1962697d46ef8a0e8` |

## 原始 \(K=146\) 的 9,204 行与最紧 witness

每个 parity class 有 2,301 行。独立 verifier 比较了 **16,644 个 typed weights、1,432 个 exact tilted 项的全部并列 maximizing residues，以及 9,204 个 budgets 的原始有理数、逐项 ceiling、必选 primes、截断处并列 primes 和 placeholder 数量**。固定 JSON 只保存每个 class 的最大值；其余各行的 producer 对照值由固定源码重放得到。四个 class 的最坏 \((M,t)\) 各自唯一。[固定摘要](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/certs/theoremR_K146.json) · 逐行结果和完整 witnesses（原审稿对话附件，未随本 PR 存档）

| Class | 最坏 \((M,t)\) | 向上取整后的预算 | 距 1 的余量 |
|---|---:|---:|---:|
| 00 | (83,83) | 0.808939538897722 | 0.191060461102278 |
| 01 | (83,83) | 0.986415753956080 | 0.013584246043920 |
| 10 | (61,61) | 0.922261216015464 | 0.077738783984536 |
| **11** | **(83,83)** | **0.998929394815141** | **0.001070605184859** |

**归一化与表外端点。** 令 \(x=h_3,y=h_5,\ g=\gcd(45,x), h=\gcd(45,y)\)。若 \(S\) 为 \(45\times45\) 整数表 \(\nu\) 的总和，\(Q_{uv}\) 为按模 \((g,h)\) 归并的 cell sum，则每个 compatible exponent pair 的概率为 \(gh\,Q_{i\bmod g,j\bmod h}/(Sxy)\)。每 class 的 catalogue 含 1,655 个 `haar`、358 个 `exact`、2,148 个 `rho` 项。表外 \(H=\max(x,y)\ge B\)，每条 fibre 的 Haar mass 至多 \(1/H\)；乘上最大密度比 \(\rho_{\max}=45^2\max\nu/S\)，即得合法价格 \(\tau=\rho_{\max}/B\)。任一 top-\(k\) pool 加入 \(k\) 个这样的 placeholders 足以支配所有表外选法。Placeholder 本身不声称某个真实 prime 达到此值。[权重实现](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/src/masses_under_nu.py)

**Class 11 的最紧行可直接核对。** Core 是从 7 到 83 的全部 12 个 inert primes。Active 部分的四枚真实 primes 为 \(167,499,1163,17431\)，价格依次为
\[
1/83,\quad 2660406/829999585,\quad 1/581,\quad 1911/2338027 .
\]
其余 79 项均为 \(\tau=8852895/16383991808\)。Inactive top-63 全是真实 catalogue 项，包括 38 个 exact tilted、14 个 Haar、11 个 `rho` bounds；最后入选的是 \(p=1223\)，价格 \(1/611\)。以 \(10^{-15}\) 为单位，三部分相加为
\[
\underbrace{676366792725627}_{\text{core}}
+\underbrace{60478738914671}_{\text{active}}
+\underbrace{262083863174843}_{\text{inactive}}
=998929394815141.
\]
全表 `rows.tsv` 的 SHA-256 为 `efa97c8c79624a0588570e0b56c836d511c07487627eb76a517f6c8d27117d3b`。这 \(0.001070605184859\) 是 direct-budget 余量；它没有给出 \(f_m(a)\) 的统一正下界。

**首个实质措辞缺陷 — FIXABLE。** PR §3.3 把 `haar` 价格统称为 exact。对 \(p=38,900,867\)，表中使用的 numerator 是上界 17,993，四类真实 maxima 依次仅为 30、29、30、29。正确表述是“有完整 count 的行取精确最大值，`upper_bound_only` 行取认证上界”。该 prime 的 pivot 为 947，且上界方向正确，原始 \(K=146\) 的裁决不受影响。另须保留 class 11 中 \(p=17431\) 的权重类型：\(1911/2338027\) 是预算实际采用的 `rho` 上界，其真实 tilted maximum 为 \(79377/1161999419\)，只在 \(z=0\) 达到。[Upper-bound flag](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/src/compute_weights.py#L17-L31) · [Producer-flagged risks](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/README.md#L41-L55)

**Haar-only 的独立余量。** C22 用 \(E_7,E_{11}\) 在只固定 \(2\)-primary cylinder 后的独立性，将两者 union bound 降到 \(31/75\)；33 行全部通过。对 \(\ge30\)，R1 另用 \(B=1024\) 的完整 gcd 和 \(1/1024\) tail 重建 276 行，最坏在 class `10`、\(M=t=13\)，仍余 \(353000059073/129859329600000>0\)。因此即使引用者只接受 Haar 计算，仍可引用 genuine \(\ge30\)。[C22 第二份 referee](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__c22_second_referee.md) · 独立 Haar verifier（原审稿对话附件，未随本 PR 存档）

## 最短回放与实测成本

`TRIAGE` 指向 frozen main 的 `analysis/triage_wave_2026_11_14/source/triage_packet`，`PACKET` 指向固定 PR head 的 `analysis/acp_wave2_2026_11_16/source/acp_packet`。两个 zip 分别解压。以下命令使用普通 Python 模式以保留 assertions。

| 所要复核的结论 | 最短回放 |
|---|---|
| 主线 \(\ge23\) | 依次运行 `python3 "$TRIAGE/c21_frozen/verify.py"`、`python3 "$TRIAGE/checks/c22_independent_budget.py"` |
| Haar-only \(\ge30\) | `python3 w3_r3_r1_verifier.py` |
| 完整 gcd 与 factorization | 在 R2 包运行 `python3 verify.py "$PACKET/certs/catalogue_B32768.json"`；若从两个定义乘积开始，先运行 `g++ -std=c++17 -O2 reconstruct.cpp -lgmpxx -lgmp -lcrypto -o reconstruct` 和 `./reconstruct > reconstruct.log` |
| 全部 9,204 行及 witnesses | 在 R3 包先运行 `python3 prepare.py "$PACKET/certs"`，再运行 `python3 audit.py`。该短路径使用包内 counts 与 reference receipts；完整报告另列从整数 measure 重算 counts、重放 producer、比较原始有理数的命令。 |

Full gcd 单线程实测 **335.493 秒**，峰值 RSS **1,995,540 KiB**；独立分解和比对 **6.611 秒**。R3 全表 counter **8.823 秒**、逐行 witness 比较 **4.392 秒**、未取整有理数对照 **17.086 秒**。这些程序时间已包含在 R1–R3 各自 **8:33、7:51、10:24** 的墙钟区间内。

## Archive custody

This repository archive records the text report and final card. The referee's original large reconstructed integer, independent emitted rows and scripts are available in the original research conversation but are not vendored here. The frozen producer source and JSON are pinned above. The parent independently checked that there are (4(1+\sum_{7<M\le146,\,M\text{ prime}} (147-M))=9204) rows, including the base and both endpoints, and checked the exact worst-row subtraction. The parent did not rerun the full product reconstruction in this reconciliation. This audit does not extend (K=146).
