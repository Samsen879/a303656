## REFEREE CARD

**Report refereed**　W3-R3-R1–R5，2026-12-04。Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`；未合并 PR #50 head `4548059e32dbbec29cc6bf597bea3591698a380c`。下列结论均使用同一个 product-Haar exponent pair \(e=(\alpha,\beta)\in\widehat{\mathbb Z}^{\,2}\)，且 \(T_b\) 在自身 base prime 处取零。[Frozen C21](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/triage_packet/c21_frozen/PROOF.md) · [PR #50 Theorem R](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L156-L181)

**Claims and verdicts**

| Claim | 精确假设与裁决 |
|---|---|
| **(H1) rigidity — ACCEPT，PROVED** | 设 \(p>3,\ p\equiv3\bmod4\)，\(d_b=\operatorname{ord}_p b\)。若 \(v_p(b^{d_b}-1)\ge2\) 对 \(b=3,5\) 均成立，则 \(s(e)_p\bmod p^2\) 只依赖 \((\alpha\bmod d_3,\beta\bmod d_5)\)。对每个 \(z\bmod p\)，**存在**一个 lift \(a\bmod p^2\) 使整条 \(z\)-fibre 的 residual valuation 为 1。对预先指定的 \(a\)，\(s(e)_p\ne a\bmod p\) 足以保证任意有限精度上的 norm factor 为正。[Lemma L1](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L32-L45) |
| **(H2) regular averaging — ACCEPT，PROVED** | 同类 \(p\)，至少一个 base 满足 \(v_p(b^{d_b}-1)=1\)。任取 \(k\ge1\)、\(x\bmod p^k\)，固定除该 base 的 \(p\)-primary exponent coordinate 外的全部坐标，保留此 coordinate 的 Haar law。令 \(r=(x-s(e)_p)\bmod p\)。条件平均恰为 \(\beta_p(r)\)，即 \(r=0\) 时为 \(1/p\)，\(r\ne0\) 时为 \(1+1/p\)。可乘任意对已固定坐标可测的非负可积权重 \(W\)。[C21 §2](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/triage_packet/c21_frozen/PROOF.md#L21-L54) |
| **Typed restoration — ACCEPT，PROVED** | 对不交有限 inert prime 集 \(Q,T\subset\{p>3\}\)，每个 \(q\in Q\) 至少对一个 base regular，赋予任意有限 norm precision 和 target；每个 \(p\in T\) 赋予一个固定 mod-\(p\) target。允许给定 \(2,3\) 处的有限 norm 条件。若 \(|T|\le146\)，这些条件及全部 unit avoidances 同时在正 Haar 质量的 clopen set 上成立，\(|Q|\) 无统一上限。当 pivot \(M\in Q\) 时，逐点有 \(\beta_{M^k}(x-s)\ge(1+1/M)\mathbf1_{\{s\ne x\bmod M\}}\)，故转为 artificial unit target 保留下界。[Typed invariant](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__c21_typed_target_invariant.md) |
| **Genuine \(\ge23\)、Haar-only genuine \(\ge30\) — ACCEPT** | 若有限 profile \(f_m(a)=0\)，则至少有相应数目的**不同** \(p>3,\ p\equiv3\bmod4\)，满足 \(p^2\mid m\) 且两个 bases 均 joint-nonregular，即各自 \(v_p(b^{d_b}-1)\ge2\)。23 来自 frozen C22 的 \(K=22\)；30 来自 \(K=29\)，有独立 Haar-only 证书，可单独引用。[C22 referee](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/triage_packet/proofs/c21_agent__c22_independent_referee.md) · Haar-only verifier（原审稿对话附件，未随本 PR 存档） |
| **Pure \(\ge147\) — ACCEPT，PROVED + FINITE COMPUTATION** | 对**每一个**固定 parity class，任取至多 146 个不同 inert primes \(p>3\)，每 prime 一个固定 mod-\(p\) target，其 fibres 的并漏掉正 Haar 质量。此处所选 primes 可以是 regular。[Theorem R(146)](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L156-L181) |
| **Genuine \(\ge147\) — ACCEPT，在指定模型内** | 若既定 \(m,a\) 满足 \(f_m(a)=0\)，则至少有 147 个上述 joint-nonregular inert squared primes。PR 原标 **CONDITIONAL on (H1)/(H2) + FINITE COMPUTATION**；本审稿已核验这两个前提、typed restoration 和证书。单一 parity class 上的 pure covering 不足以推出 genuine finite zero。 |

**Finite computation — full gcd。** 取 \(B=32768\)，从两个完整乘积 \(P_b=\prod_{h=1,3,\ldots,32767}(b^{2h}-1)\) 独立重建 \(G=\gcd(P_3,P_5)\)。对 eligible inert \(p\)，精确端点为 \(p\mid G\iff\max(\operatorname{ord}_p9,\operatorname{ord}_p25)<B\)。重建的 \(G\) 为 **445,503 bits，134,110 位十进制，5,709 个不同素因子，重数和 96,337，cofactor 1**。完整整数与全部 \((p,v_p(G))\) 逐项匹配。十进制无换行的 SHA-256 为 `48629e6e74b32ff518c4de9f75409a1ca88c54228aa09f7804f9d706542841af`；按 \(p\) 升序编码为 `p e` 加 LF 的 factorization SHA-256 为 `e1408bf400962faeb89f21a66bf4d712394f2596cd604fc1962697d46ef8a0e8`。[固定 catalogue](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/certs/catalogue_B32768.json) · 完整整数、分解与重建程序（原审稿对话附件，未随本 PR 存档）

**Finite computation — tilted budgets。** 原始 \(K=146\) 的 **\(4\times2301=9204\) 行全部通过**，覆盖 \(M\le7\) 的 base 以及所有 prime \(7<M\le146,\ M\le t\le146\)，包含两个等号端点。逐行比对了原始有理预算、逐项向上取整后的预算及全部 maximizing witnesses，含并列 primes 和 placeholders。四类 `00,01,10,11` 的唯一最坏位置依次为 \((83,83),(83,83),(61,61),(83,83)\)。全局最紧是 **class `11`，\(M=t=83\)**，证书的精确余量为
\[
1-\frac{676366792725627+60478738914671+262083863174843}{10^{15}}
=\boxed{\frac{1070605184859}{10^{15}}}.
\]
三项依次为 core、active、inactive。Active 使用 \(167,499,1163,17431\) 及 79 个表外 placeholders；inactive 的 63 项全为 catalogue primes。表外 \(H=\max(\operatorname{ord}_p9,\operatorname{ord}_p25)\ge B\)，Haar fibre mass 至多 \(1/H\)，故 tilted price \(\tau=\rho_{\max}/B\) 合法。上述余量属于 direct-budget inequality。[固定证书](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/certs/theoremR_K146.json) · 全部 9,204 行与 witnesses（原审稿对话附件，未随本 PR 存档）

**Most dangerous step**　恢复 active targets 前必须取**全部 lower constraints 定义的 success event**，使 \(M\)-primary coordinate 仍为 fresh Haar。此时每个 active target 的条件坏质量至多 \(1/M\)，\(t<M\) 才给出 \(1-t/M>0\)。若改取已经读取该 coordinate 的正质量子集，恢复下界可以失效。

**Corrected statements**　PR §3.3 的 `exact Haar weight` 应改为“完整计数行取精确最大值，`upper_bound_only` 行取认证上界”。\(p=38{,}900{,}867\) 的表中 numerator 为 17,993，四类真实 maxima 为 \(30,29,30,29\)；其 pivot 为 947，对 \(K=146\) 的预算无影响。最紧行中 \(p=17431\) 实际使用的 `rho` price 为 \(1911/2338027\)，真实 tilted maximum 为 \(79377/1161999419\)。[Flag 生成规则](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/src/compute_weights.py#L17-L31)

**Shortest source-linked replay**　主线 23 依次运行 [C21 verify.py](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/triage_packet/c21_frozen/verify.py) 和 [C22 independent budget](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/triage_packet/checks/c22_independent_budget.py)。30 运行 `python3 w3_r3_r1_verifier.py`。令 `PACKET` 指向固定 PR head 的 `analysis/acp_wave2_2026_11_16/source/acp_packet`。在 R2 包内运行 `python3 verify.py "$PACKET/certs/catalogue_B32768.json"` 可从随包整数及 leaf gcds 复核完整分解。在 R3 包内依次运行 `python3 prepare.py "$PACKET/certs"`、`python3 audit.py` 可从随包 counts 复核全部 rows 与 witnesses。从两个定义乘积及整数 measure 起步的命令见完整报告 §8（原审稿对话附件，未随本 PR 存档）。

**Timing and platform limits**　R1–R3 实测墙钟 **26:48**，R4 整理与交付核验 **6:01**，已记录合计 **32:49**。其中 full gcd 用时 **335.493 秒**，峰值 RSS **1,995,540 KiB**。平台没有可审计的净研究计时；90 分钟未获验证。

**Citations not verified**　无。六份指定原文均已在固定 commit 打开。  
**What still needs a second referee**　冻结范围内未遗留证明或计算缺口。Global (N)、无条件 LP/POS、无条件 almost-all 与 A303656 原猜想仍未解决。  
**END CARD**
