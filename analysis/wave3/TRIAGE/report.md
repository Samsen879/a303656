**Wave 3 决策：STOP。T1 的条件密度一定理可以写成英文审阅稿，T2 的全局 ACP 裁决为 `UNDECIDED`，T3 的四页审阅稿已完成。A303656 仍为 `UNRESOLVED`。** 本轮没有得到每个 \(n>1\) 的表示证明、经认证的整数反例，或无条件密度一。Sun 原猜想的量词是每个整数 \(n>1\)，且 \(a,b,c,d\) 均可取零。

STATUS.md (original web attachment, not vendored here) · A303656_review_note.tex (original web attachment, not vendored here)

The preliminary PDF is in the triage conversation. The separately assigned W manuscript is the final archive candidate.

冻结依据为 [main `21ca85cc4eb2058ea165ceedabeb60425532a54d`](https://github.com/Samsen879/a303656/tree/21ca85cc4eb2058ea165ceedabeb60425532a54d) 和[未合并 PR #50 `4548059e32dbbec29cc6bf597bea3591698a380c`](https://github.com/Samsen879/a303656/tree/4548059e32dbbec29cc6bf597bea3591698a380c)。下表的 `ACCEPT` 表示项目内部数学复核。每个 Wave 3 附件按自己的 commit 引用。X3、X3b 的合并目标是 `wave3/integration`，两者均未因此计入冻结 main。

## 一、合并裁决表

| Lane / variant | Headline | Tag | Referee status | 依赖 | 对 T1 / T2 / T3 的影响 |
|---|---|---|---|---|---|
| [R1 · V](https://github.com/Samsen879/a303656/blob/fa27c5442f05935568fc614fd261ce3909920646/analysis/wave3/R1/card.md) | 普通整数的 dyadic 例外上极限受 \(H(f_\infty=0)\) 控制 | `PROVED` | ACCEPT 冻结重建版 | weighted integer \(L^2\) transfer、共同指数分布 | T1 最后一步；T2 无逆向；T3 主证明 |
| [R1 · #166、#197→#208→#212](https://github.com/Samsen879/a303656/blob/6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60/analysis/r10_actual_sun_exception_density/README.md) | 每个固定模 216 类及总体均有无条件 \(664.964\) ppm 例外比例上极限 | `PROVED + FINITE COMPUTATION` | ACCEPT，补 real prefix 和 logarithm premise | 实际整数相关、growing profile、36-phase inverse moment、解析余项 | T1 独立定量结果；T2 无分类作用；T3 单列已有结果 |
| [R2 · A2](https://github.com/Samsen879/a303656/blob/4812922ceaaca845b59d21f87cdb61acac6e1da2/analysis/wave3/R2/card.md) | 零集恒等式 Haar-a.e. 成立，\(\mathrm{POS}\iff\mathrm{LP}\) | `PROVED` | ACCEPT，须采用修正后的文献范围 | uniform conditional second moment、Proposition 13 的 local constancy | T1 核心桥梁；T2 保留 LP 开放；T3 主证明 |
| [R3 · C21/C22、R(146)](https://github.com/Samsen879/a303656/blob/d7100501ad1a6bce88999055966fcb2d01354c4d/analysis/wave3/R3/card.md) | genuine finite zero 至少需要 147 个不同的 joint-nonregular inert squared primes | `PROVED + FINITE COMPUTATION`，限指定模型 | ACCEPT H1、H2、typed restoration 和预算；修正 price 措辞 | complete catalogue、fresh-coordinate induction、9,204 个严格预算 | T1 给出 146 假设；T2 排除有限规模及以下的 cover；T3 主证明 |
| [R4 · #50 的 L1–L4、P1](https://github.com/Samsen879/a303656/blob/4641caa8b62bd9abf8da5a14e8c7c31fcf3c8520/analysis/wave3/R4/card.md) | genuine zero 强制某个完整 parity class 被 ordinary fibres 覆盖 | `PROVED`，限正向及明示充分条件 | ACCEPT 局部结论；普通单 class 的 native converse 为 `UNJUSTIFIED` | 真实共享指数、2/3-adic support、固定 lifts、最高层 fibre | T1 有 \((N)\Rightarrow\mathrm{LP}\) 的另一条充分路线；T2 纠正 `iff`；T3 只采用已证箭头 |
| [N1a](https://github.com/Samsen879/a303656/blob/75a9f606000b77cfa6592e15880e9d2fdc8e21af/analysis/wave3/N1a/REPORT.md) / [REF-N1a](https://github.com/Samsen879/a303656/blob/2e06e5c57bebe50bf911c9de83e01bdb0294f0bb/analysis/wave3/REF-N1a/card.md) | 非零目标的 same-coset bound 为 \((M+1)/2\)，一般可取等 | `KNOWN / PROVED` | 独立项目 referee 已 ACCEPT，覆盖奇合数 \(M>1\) | cyclotomic number \((0,j)\)、gcd-and-derivative proof、真实 product-coset block | T1 无依赖；T2 的 SC 局部问题关闭；T3 按已有定理归属 |
| [L1 · Wronskian variant](https://github.com/Samsen879/a303656/blob/019498643646eb6b444a358b44be344a050aafc4/analysis/wave3/L1/REPORT.md) | 指数 \(e=(p-1)/M\ge4\) 时有更强局部界，并分类半界等号 | `KNOWN / LOCAL PROOF` | 有自足证明；REF-N1a 的签认范围未覆盖整个五列 Wronskian | 奇素数 \(M\)、\(4M<p\)、正确的 coset indicator | T1 无依赖；T2 加强单块估计；T3 无须以此承担主结论 |
| N2a · 当前 bounded cleanup | 完整 lifts 的 gate \(K\)、共同中心、same-type \(m=1\)、CRT collision / row escape 和 18-prime lower-family witness | `CANDIDATE` | 依据本次交接，尚无独立 referee 或给定的冻结终卡 | prescribed \(M\)、原生底数、固定 targets、全部 lower constraints | T1 不采用；T2 保留局部候选；T3 不列作定理 |
| [X1 · #3721](https://github.com/Samsen879/a303656/blob/8835dc0185a89bf8a785bf35e87a4b73c2b27ce7/analysis/wave3/X1/README.md) | 3,715 个 PR、209,403 条文本引用边；A/B/C 闭包大小为 6/3,713/3,713 | `FINITE COMPUTATION` | 引用图及闭包已核；最小数学证明图 `UNKNOWN` | 冻结文本匹配与 commit ancestry 规则 | T1 提供出处索引；T2 无结论；T3 不能据此宣称审过旧 swarm |
| [X2 · #3723](https://github.com/Samsen879/a303656/blob/ac33b20b8eec2ab8220ac62a9302a57cb6abe32a/analysis/wave3/X2/README.md) | C1/C2/C4–C7 重放；C3 的四份 Theorem A 证书经独立整数 histogram 恢复 | `FINITE COMPUTATION` | C3 原 quick command 为 `Killed`；三项 CP-SAT 仍为 `UNKNOWN` | 指定 heads、固定 measures、逐项整数比较 | T1 支持有限算术；T2 保留精确有限排除；T3 如实说明 fallback |
| [X3 · #3719](https://github.com/Samsen879/a303656/blob/2ac64dc2b1b939b3da19805a8491ef6cc2cba0d5/analysis/wave3/X3/README.md) | 三个指定范围去重后 579,174 个 \((M,p)\)，零违规；1,170 个 index-two cases 均取等 | `FINITE COMPUTATION` | 本次全量重放匹配输出 hashes | admissible \(p=kM+1,\ k\equiv2\bmod4\) 及各段边界 | T1 无依赖；T2 提供局部对照；T3 不由枚举推出普遍 SC |
| [X3b · #3724](https://github.com/Samsen879/a303656/blob/76809c6124ce76df5aeb2e4321203299b9267979/analysis/wave3/X3b/certified.md) | 对 \(5\le M\le211\) 的全部 45 个素数阶，覆盖每一个 admissible \(p\) | `FINITE CERTIFICATE`，对这些 \(M\) 为 all-\(p\) | 本次 verifier 通过 79,560 个 norm orbits、60,703 个 exceptional \((M,p)\) 和 285,184 项素性证明 | resultants、完整分解、例外域计数 | T1 无依赖；T2 明确有限的是 \(M\) 范围；T3 只作旁证 |
| [X4 · #3720](https://github.com/Samsen879/a303656/blob/0fe8040a8a56b8b5bbd995a981aa40ebc1c9d6cf/analysis/wave3/X4/README.md) | 58 个给定实例中 30 个 cover、28 个 exact exclusions；16 个 native 二维 controls 全部无 cover | `FINITE COMPUTATION` | 本次 verifier 通过，与一维 witnesses、calibration filters 相符 | 四个指定 periods；calibration 的 `all` 包含 2 | T1 无依赖；T2 两侧均未定；T3 仅可作为模型对照 |
| [X5 · #3725](https://github.com/Samsen879/a303656/blob/9d78cf8cc177790d847ec9266b3ff837cdcc1cef/analysis/wave3/X5/premises.md) | #166/#238/#1529/#2056 的指定算术重现，到 \(224.201827084073\) ppm | `FINITE ARITHMETIC REPLAY` | 数字已复现；后续链的解析前提沿用原文 | 各自固定输入、phase aggregation 和 inherited analytic premises | T1 不以较小数字替换 R1 已审定理；T2 无影响；T3 保留出处区别 |
| [X6 · #3722](https://github.com/Samsen879/a303656/blob/91708a29f7d3e3b53ec41498aa796ce13b238758/analysis/wave3/X6/LemmaL4.lean) | Lean 证明非零目标的一般 \(M-1\) 界和不同 coset 的 \((M-1)/2\) 界 | `FORMALIZED`，限两个 theorem statements | 固定 Lean/Mathlib 的 clean build 已记录，两个声明均无 `sorry` | 奇素数 \(M\mid p-1\)、\(z\ne0\)，第二项另需两 cosets 不同 | T1 无依赖；T2 只认证 L4 的这两项；T3 不标记 SC 或全局 ACP 已形式化 |

## 二、T1 可以承担结论的证明链

令 \(\mathcal E\) 为无表示的整数 \(n>1\) 的集合，并定义
\[
\mathcal W=\{p>3:\ p\text{ 为素数},\ p\equiv3\pmod4,\ 
3^{p-1}\equiv5^{p-1}\equiv1\pmod{p^2}\}.
\]
英文稿的主定理是
\[
\boxed{\quad \#\mathcal W\le146
\quad\Longrightarrow\quad
\#(\mathcal E\cap[2,x])=o(x).\quad}
\]
**这条推导不需要 SC、N2a、全局 \((N)\)，也不需要 #50 有争议的单 class 逆向。** 三个输入可在同一个 eventual-power model 中逐步衔接。

1. **R3 排除有限零点。** 若某个固定 \(q,r\bmod q\) 满足 \(f_q(r)=0\)，则至少有 147 个不同的 \(p\in\mathcal W\) 满足 \(p^2\mid q\)。因此全球假设 \(\#\mathcal W\le146\) 给出 \(\mathrm{LP}\)，即对每个 \(q\ge1\)、每个 \(r\bmod q\) 都有 \(f_q(r)>0\)。这里有两项不同的 147 结论。Pure 版本对任意固定 parity class、任意至多 146 个 inert primes、每 prime 一个固定目标，给出正 Haar 质量的共同 avoiders。Genuine 版本还允许不受统一数量限制的有限 regular norm 条件，需用 H1、H2 和 typed restoration。23 是 C22 的 genuine 门槛，30 是 Haar-only 的 genuine 门槛，147 是 tilted-budget 的门槛。这些数字均为必要条件，没有提供 147 个实际素数或一个零点。[C21](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/triage_packet/c21_frozen/PROOF.md) · [R3](https://github.com/Samsen879/a303656/blob/d7100501ad1a6bce88999055966fcb2d01354c4d/analysis/wave3/R3/card.md)

2. **R2 把有限正性接到极限。** 取 \(G=\widehat{\mathbb Z}\) 上的 Haar 概率 \(H\)。所有素数共用同一对 Haar 指数 \((\alpha,\beta)\)，\(T_b\) 在自身 base prime 处取零。设 eventual output law 为 \(\rho=F\,dH\)，\(K=\operatorname{supp}\rho\)，则 \(F_q(r)=q\rho(r+qG)\)、\(f_q=\pi F_q\)、\(f_\infty=\pi F\)。有限零 cylinders 的并**逐点**等于 \(G\setminus K\)，而 \(\{F=0\}=G\setminus K\) **只按 Haar-a.e. 断言**。关键有两步：对有限个**完整素数坐标**条件化的相对二阶矩界，其常数须与截断无关；随后 Proposition 13 才把该边际降到**有限精度**。由此 \(\mathrm{LP}\iff\mathrm{POS}\)。Pomerance–Shparlinski Theorem 3 的原下端点是 \(\exp\sqrt{\log x\,\log\log x}\)，印刷页 344 陈述 base 2，页 346 给 fixed-base 扩展；冻结修订另处理 shell 端点和有界参数。[A2 原报告](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf) · [冻结修订](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md)

3. **R1 的 V 回到普通整数。** 对整数 \(X\to\infty\)，
   \[
   \limsup \frac{\#(\mathcal E\cap[X,2X])}{X}\le H(f_\infty=0).
   \]
   这是闭窗口，含 \(X+1\) 个整数，归一化分母是 \(X\)。POS 使右侧为零；对 \([2^j,2^{j+1}]\) 求和即得自然密度结论。V 的 (Q.15) 控制的是 **squared** \(L^2\) error；取 \(u=\log\log X\)，其界为 \(O_\epsilon(\log\log u/\log u)\)，其中 \(0<\epsilon<25/96\) 固定。这个估计没有给出数值 onset。对于 native bases，从正 Haar 零集质量反推正比例整数例外也仍开放。[V 原报告](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf) · [R1](https://github.com/Samsen879/a303656/blob/fa27c5442f05935568fc614fd261ce3909920646/analysis/wave3/R1/card.md)

**无条件定量结果另有精确窗口。** 令 \(I_X=(X,2X]\cap\mathbb Z\)，\(I_{X,b}=\{n\in I_X:n\equiv b\bmod216\}\)。#212 对实数 \(X\to\infty\) 证明
\[
\forall b\bmod216,\quad
\limsup\frac{\#(\mathcal E\cap I_{X,b})}{\#I_{X,b}}\le\frac{664964}{10^9},
\qquad
\limsup\frac{\#(\mathcal E\cap I_X)}{\#I_X}\le\frac{664964}{10^9}.
\]
分母分别是 \(\lfloor(2X-b)/216\rfloor-\lfloor(X-b)/216\rfloor\) 和 \(\lfloor2X\rfloor-\lfloor X\rfloor\)。每个 cell 仅由 \(b\) 选择 phase，各 prime 继续共用指数对。先固定正阈值令 \(X\to\infty\)，再令阈值降到零。R1 的两处文字修订都应保留：#197 在 \(0<Y<1\) 时正前缀为空，平移窗口仍单独计 \(r_2(0)=1\) 的端点；#166 用 \(e<31967/11760<2719/1000\) 补足 \(\log(10^7)>16\)。本次重跑也确认 #166 虽在摘要字段打印 \(665/10^6\)，其 `exact_upper` 严格小于 #212 使用的 \(664964/10^9\)。[三段传递及修订](https://github.com/Samsen879/a303656/blob/fa27c5442f05935568fc614fd261ce3909920646/analysis/wave3/R1/card.md) · [#166 driver](https://github.com/Samsen879/a303656/blob/e758a42be8f61cc3ee5091f3ee6e2b04a195aefe/analysis/squarefree_zero_665/replay_665.py)

## 三、T2 的量词、冲突和下游处置

令 \(h_3(p)=\operatorname{ord}_p9\)、\(h_5(p)=\operatorname{ord}_p25\)。对有限个不同的 inert primes \(T\subset\{p>3:p\equiv3\bmod4\}\)，令 \(N_3,N_5\) 为各自周期的最小公倍数。全局 \((N)\) 要求
\[
\forall(i,j)\in\{0,1\}^2,\quad
\forall T,\quad \forall(z_p)_{p\in T},\quad
\exists(u,v)\in\mathbb Z/N_3\times\mathbb Z/N_5,\quad
\forall p\in T,\quad
3^i9^u+5^j25^v\not\equiv z_p\pmod p .
\]
每个 \(z_p\) 跨所有 lower fibres 固定，最后的一对 \((u,v)\) 对所有 primes 共同有效。现在既无这个全称命题的证明，也无一个完整的 native 二维 integral covering。[#50 的 ACP 定义与 P1](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L47-L59)

| 分支 | 本轮裁决 | 决定性缺项 |
|---|---|---|
| **N** | `OPEN` | 需要对每组固定 targets 构造一个共同 avoider；SC 和 147 下界均未给出它 |
| **Y-finite** | `OPEN` | 需要一个 native covering，以及把所有本质 covering 限制在显式有限 prime list 的论证 |
| **Y-infinite** | `OPEN` | 需要证明存在无限多本质不同的 covering supports；没有一个已认证的二维起例 |
| **全局** | **`UNDECIDED`** | 有限排除、fractional cover、一维 cover 和 solver timeout 均不决定分支 |

这里对 `Y-finite / Y-infinite` 有一个必要的量词修订。若 \(T\) 已覆盖，加入任意无关 prime 后仍覆盖。因此只数不同超集，一个例子就平凡地产生无限多个集合。表中用 **inclusion-minimal covering supports** 区分两支，或等价地先删去冗余 primes 再讨论是否受一个显式有限清单控制。即使将来找到 ordinary Y，仍须另验 genuine lift 和 parity compatibility。[#50 对三分支的原说明](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/README.md)

### 1. 单 class `iff` 撤出所有下游推导，native converse 保持 OPEN

#50 handoff 写得比 producer P1 强。已接受的正向是
\[
f_q(A)=0\ \Longrightarrow\ \text{至少一个完整 parity class 被 ordinary fibres 覆盖}.
\]
故 \((N)\Rightarrow\mathrm{LP}\)，这一步不依赖 H1/H2。已证的反向充分条件要求**同一 \(\alpha\)-parity 的两个 \(\beta\)-classes 被同一组 targets 覆盖**，并在 pretend model 中选取相容的小素数输出及坏 lifts。真正 inert norm 在深度 \(k\) 失败，要求 residual valuation 为奇数且严格小于 \(k\)。模 \(p\) 命中只给出候选坏点。[producer P1](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L32-L59) · [handoff 的单 class 表述](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/docs/ALMOST_ALL_ROUTE_HANDOFF.md#L19-L25)

缺的条件可以精确写出。固定完整的 odd-prime outputs \(y\)，令 \(W_{ij}(y)\) 记录该 parity 中有**共同真实 odd-prime survivor** 的 \(\beta\bmod3^h\) 标签，其中 \(h=v_3(\operatorname{ord}_m25)\)，\(m\) 是这些固定 inert prime powers 的乘积。小素数目标可自由选择时，需要某个 \(i,b\in\{0,1\}\) 和同一中心 \(L\bmod3^h\) 满足
\[
W_{i,1-b}(y)=\varnothing,\qquad
W_{ib}(y)\subseteq\{t\ne L:v_3(t-L)\text{ 为偶数}\}.
\]
\(h=0\) 时右边为空。若小素数目标已指定，每个 dyadically retained class 都要按同一规定精度和 ternary center 检验。R2 的 \(p=7,43\) 对照说明这一区别确实会发生：固定相同 outputs 和 tame cell，\(t=15\) 时两个 mates 分别失败；改取同一 cell 的 \(t=267\)，odd mate 的 residuals 成为 \(23\bmod49\) 和 \(0\bmod1849\)，因而存活。这排除了由一个 matched pair 断言整类灭绝。不同底数、一个 matched cell 或一个指定 lift 的失败，均未否定 native **存在性** converse。其裁决是 **UNJUSTIFIED，不判 FALSE**。[R2 的精确 sibling criterion](https://github.com/Samsen879/a303656/blob/4812922ceaaca845b59d21f87cdb61acac6e1da2/analysis/wave3/R2/card.md#L15-L24) · [R4](https://github.com/Samsen879/a303656/blob/4641caa8b62bd9abf8da5a14e8c7c31fcf3c8520/analysis/wave3/R4/card.md)

相应地，**整数 CRT 只保留为条件推论**。若已有有限个真实 joint-nonregular inert \(p>5\) 和固定 lifts \(A_p\bmod p^2\)，且对每一对普通非负指数 \((c,d)\) 都有某个 \(p\) 使 \(v_p(A_p-3^c-5^d)=1\)，则 CRT 合并类中的每个 \(n>1\) 都是反例。本轮没有满足该前提的清单。一般的 eventual finite zero 还可能留下 ordinary transient exponent rows。[R4 的整数推论](https://github.com/Samsen879/a303656/blob/4641caa8b62bd9abf8da5a14e8c7c31fcf3c8520/analysis/wave3/R4/card.md)

### 2. 深度、共同相位和价格的修订均有实际后果

- **Support cutoff 与 exact-mass cutoff 要分别引用。** 将**同一目标** \(A\bmod 2^\lambda3^\kappa m\) 投影时，保留精确 profile 值的深度是 \((\min(\lambda,3),\min(\kappa,h+1))\)；仅保留 positivity 可取 \((\min(\lambda,3),\min(\kappa,2\lceil h/2\rceil))\)。例如 \(h=0\) 时 3 可从 support 判定中消去，却仍可改变 mass。在 inert prime，固定单个 tame class 的整类失败条件为 \(v_p(A-\tau)\) 奇且 \(<\min(k,w)\)。只知道模 \(p^2\) 匹配，在 \(k=4\) 已可能因 valuation 3 而失败。细化共同 cell 时须同时更新实际幂和中心。[R2](https://github.com/Samsen879/a303656/blob/4812922ceaaca845b59d21f87cdb61acac6e1da2/analysis/wave3/R2/card.md) · [R4 的 L1/L2](https://github.com/Samsen879/a303656/blob/4641caa8b62bd9abf8da5a14e8c7c31fcf3c8520/analysis/wave3/R4/card.md)
- **L3 有两个有效计数。** 固定 targets 的 inclusion-minimal cover 中，每个出现的奇 order prime \(\ell\) 至少有 \(\ell\) 个 active primes。再对每个达到正最高层 \(J_i=\max_p v_\ell(h_i(p))\) 的坐标 \(i\)，至少有 \(\ell\) 个 primes 在该坐标达到 \(J_i\)。两坐标可由不同 prime 集达到最高层。证明分别沿完整 \(\ell\)-primary fibre 和单一坐标的最高 digit 移动；改成任意对角截面会失去该计数。[R4 的两个 L3 范围](https://github.com/Samsen879/a303656/blob/4641caa8b62bd9abf8da5a14e8c7c31fcf3c8520/analysis/wave3/R4/card.md)
- **R(146) 使用认证上界。** 本次从定义乘积重建的 gcd 有 445,503 bits、134,110 位十进制数，逐位匹配冻结 catalogue。5,709 个不同素因子的重数和为 96,337，余因子为 1。我另用整数计数核对了 4,149 个未标记 prime 的四类 fibre 统计，保留 12 个 `upper_bound_only` 行，并重算全部 9,204 个预算。最紧处仍是 `11`、\(M=t=83\)，严格余量为 \(1070605184859/10^{15}\)。例如 \(p=38{,}900{,}867\) 的表中 numerator 为 17,993，四类真实 maxima 是 \(30,29,30,29\)。因此撤回“每个 price 都等于精确最大值”的措辞，预算不等式和 147 的下游推论保留。该余量属于 direct-budget inequality，不能解释为普遍 survivor density。[R3](https://github.com/Samsen879/a303656/blob/d7100501ad1a6bce88999055966fcb2d01354c4d/analysis/wave3/R3/card.md) · [预算证书](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/certs/theoremR_K146.json)

### 3. SC 已关闭；两种越界搬运均为 REJECT

对每个奇数 \(M>1\)，若 \(p\) 为素数、\(M\mid p-1\)、\(H\le\mathbb F_p^\times\) 阶为 \(M\)，且 \(u,z\ne0\)，则
\[
\#\{(x,y)\in (uH)^2:x+y=z\}\le (M+1)/2 .
\]
计数对象是有序对。令 \(r=x/y\)，即得 \(r\in H,\ 1+r\in(z/u)H\)，所以这是 Betsumiya–Hirasaka–Komatsu–Munemasa Theorem 1.1(i) 的 cyclotomic number。其特征条件由 \(p\ge2M+1\) 满足。\(p=11,M=5,u=1,z=10\) 恰有三个解，堵住了把不同 coset 的 \((M-1)/2\) 界套到同 coset 的写法。X3 早期“普遍 SC 待证”和 N1a 早期“独立审稿待办”的状态，均已由后来固定的 REF-N1a 更新。[N1a 证明](https://github.com/Samsen879/a303656/blob/75a9f606000b77cfa6592e15880e9d2fdc8e21af/analysis/wave3/N1a/REPORT.md) · [独立复核](https://github.com/Samsen879/a303656/blob/2e06e5c57bebe50bf911c9de83e01bdb0294f0bb/analysis/wave3/REF-N1a/card.md)

| 被否决的延伸 | 同一模型内的检验 | 下游处置 |
|---|---|---|
| 非零目标界可统一用于 \(z=0\) | \(B=-A\) 时有整整 \(M\) 解。原生 \(p=7,M=3,c=(0,1)\) 给出直线 \(u\equiv1+2v\bmod3\) | §5.3 须把非空零目标计作完整直线。任何丢掉该直线的 global counting 或 descent 均失去依据 |
| 一个 \(M\times M\) coset block 的界可搬到高层、低位投影或任意 lift 截面 | 原生 \(p=19,M=3,c=(0,0),z=2\)。同一目标在整个 \(9\times9\) quotient 有 5 解，模 3 投影有 4 点，指定 lift 截面有 3 解，合法 terminal block 恰有 2 解。本次逐点复现 | 必须核对两个坐标联合双射到真正的 coset 乘积。基于投影点数得出的 N2a 或全局结论均不获提升 |
| Wronskian 强界可越过 index-two 端点，或可忽略缩放后的 coset | 对奇素数 \(M\)，\(I=\mathbf1_{z/u\in H}\)。强界 \(5N\le2M+4-4I\) 需 \(e\ge4\)。\(M\ge5\) 时半界等号仅见于 \(e=2\)、\(z/u\) 为非平方；\(M=3\) 的 \(z/u\in-H\) 可在更高指数取等 | 只引用精确范围。较强公式的文献归属保留报告区分的适用区间，无新颖性主张 |

因此，§5.3 能给出的正面结论很具体。在**同一张** first-level 平面上，若 \(M+s\) 条 traces 覆盖 \(M^2\) 点，其中 \(L\) 条是整直线，其余各至多 \((M+1)/2\) 点，则
\[
L\ge M-s-\left\lfloor\frac{2s}{M-1}\right\rfloor.
\]
当 \(s=0\) 时所有线必须平行。该计数没有选择出一个能跨 lower fibres、跨 primes 避开固定 targets 的共享指数对。[REF-N1a 的 §5.3 裁决及两个原生对照](https://github.com/Samsen879/a303656/blob/2e06e5c57bebe50bf911c9de83e01bdb0294f0bb/analysis/wave3/REF-N1a/card.md) · [L1 的界、等号与文献范围](https://github.com/Samsen879/a303656/blob/019498643646eb6b444a358b44be344a050aafc4/analysis/wave3/L1/REPORT.md)

### 4. 有限排除、fractional cover 和 N2a 各停在哪里

Theorem A 排除完全由 \(H_p=\max(h_3(p),h_5(p))<16384\) 的 primes 构成的 cover。本次重跑 X2 fallback，四类各 257 项贡献均匹配。\(H_p<32768\) 的 catalogue 完备性，未把 Theorem A 的排除范围升级到 32768。X2 原 quick run 停止和 fallback 成功可以同时成立。三个未知实例仍是 base-2 的 \(N=630,6930\)，以及 \(\alpha\)-line 的 \(N=3465\)。X4 在另一组指定实例取得完整判定，没有改变这三个 `UNKNOWN`。[X2 运行记录](https://github.com/Samsen879/a303656/blob/ac33b20b8eec2ab8220ac62a9302a57cb6abe32a/analysis/wave3/X2/README.md) · [X4 范围](https://github.com/Samsen879/a303656/blob/0fe8040a8a56b8b5bbd995a981aa40ebc1c9d6cf/analysis/wave3/X4/README.md)

Proposition H 排除的是一种具体证书。因为每个 \(p\) 的 fibres 分割空间，对任意固定概率测度 \(\mu\)，有 \(\sum_p\max_z\mu(F_p^c(z))\ge\sum_p1/p\)。从 7 到 473899 的 19,789 个 inert primes 已使右侧超过 1。这个 pool 上不能靠该和严格小于 1 证明 \((N)\)。它没有排除利用固定 targets 之间相容性的逐行论证，也没有提供 integral cover。[Proposition H](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L183-L199)

**N2a 的待决点仍是固定 \(M\) 下的 survivor。** 按本次交接，gate \(K\) 要检查每一个 lift；共同中心排除某些 equal-count S tilings、原生 same-type \(m=1\) 排除和指定的 18-prime lower-family witness 都保留为候选。仍缺对一般 prescribed lower family 找出 \(K\) 外 survivor 的证明，\(t>M\) 也开放。改变 lower family 得到的低密度例子，不能充当给定 \(M\)、给定 targets 的反证。已运行的 N2a 可以在现有授权内收尾；它不会推迟短稿，也不会自动开启下一波。

## 四、T3 的稿件边界与外审优先级

英文稿四页依次给出条件定理及 dyadic-to-natural-density 证明、A2 与 typed obstruction 的精确输入、独立的 #212 定量结果及开放 ACP、冻结来源。稿件把长解析证明与大型计算作为可追溯的引用输入。**当前可交真人审阅；发表层面的外部数学背书仍待取得。**

我建议把真正的 outside-GPT / human review 集中在以下**两项**。本轮没有开展这两项外审，也没有联系外部人员。

| 优先级 | 请真人判断的命题 | 最值得逐行检查之处 |
|---|---|---|
| **1** | **A2 的 a.e. support theorem，以及 \(\mathrm{LP}\Rightarrow\mathrm{POS}\)** | smooth-order 输入的有效区间；固定过去后常数是否真的与 \(P\) 无关；conditional Paley–Zygmund 与向上收敛；Proposition 13 从完整 prime coordinates 到有限模数的独立步骤。[A2 独立审稿](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__a2_independent_audit.md) |
| **2** | **C21/H1/H2 与 R(146) 的 typed theorem 确实推出 genuine 147 门槛** | 恢复 regular prime 时权重的可测性；pivot 变为 artificial target 后是否保持归纳；\(t<M\) 时是否使用完整 lower success event；catalogue 外 placeholder 是否覆盖所有候选；最后把 typed success 转成 \(f_q(r)>0\) 的量词。[typed invariant](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__c21_typed_target_invariant.md) · [R3](https://github.com/Samsen879/a303656/blob/d7100501ad1a6bce88999055966fcb2d01354c4d/analysis/wave3/R3/card.md) |

项目内部仍需第二位独立 referee 的首项是 **N2a 的最终固定陈述**，前提是 owner 将来考虑提升其状态。若要把五列 Wronskian 推导作为稿件自己的证明，也应单独复核它；REF-N1a 已经完成的是 SC 及其限定 transport。若要用 X5 的较小数字替换正文中的 #212，则需要核读额外解析依赖。上述事项均未被设为本短稿的启动条件。

**最终执行决定为 STOP，候选额外轮数为 0。** 本次只读核对冻结证据，交付了 `STATUS.md` 和英文审阅稿；没有 GitHub 写入、外联或委派。可核验的本轮墙钟区间为 **22:27:56–22:46:01 UTC，共 18 分 05 秒**，其中直接 gcd 复算为 **5 分 30 秒**，已包含在该区间内。**未达到 90 分钟**。平台提供墙钟检查点和运行结果，没有净研究工时计量；未把历史 lanes 或并行计算的时长累加。