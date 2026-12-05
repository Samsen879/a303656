# RESULT CARD｜W3-N2a｜STOP

**结论　PROVED（lane candidate，待独立复核）。** 在完整 native 指数商上，若 \(t=M\) 且 lower family 留有 survivor，则 top primes 要实现覆盖，只可能全为 V 型或全为 H 型。在这两种情形中，每条真实行至多有一个模 \(m\) 类能被 top primes 盖满，且 \(m\ge3\)。**N2a 不晋级 W。**

**冻结输入。** [main `21ca85c`](https://github.com/Samsen879/a303656/tree/21ca85cc4eb2058ea165ceedabeb60425532a54d) · [未合并 #50 的 ACP packet `4548059`](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md) · [N1a (SC) `75a9f60`](https://github.com/Samsen879/a303656/blob/75a9f606000b77cfa6592e15880e9d2fdc8e21af/analysis/wave3/N1a/REPORT.md) · [独立 ACCEPT card `2e06e5c`](https://github.com/Samsen879/a303656/blob/2e06e5c57bebe50bf911c9de83e01bdb0294f0bb/analysis/wave3/REF-N1a/card.md)

**完整域与固定 targets。** 固定任意 parity \(c=(c_1,c_2)\)、有限个互异 inert primes \(p>3\)，以及每个 \(p\) 的一个 \(z_p\)。取 \(h_3(p)=\operatorname{ord}_p9,\ h_5(p)=\operatorname{ord}_p25\)。在完整的 \(\mathbb Z/\operatorname{lcm}h_3\times\mathbb Z/\operatorname{lcm}h_5\) 上，所有 primes 使用同一对 \((a,b)\)，检验 \(3^{c_1}9^a+5^{c_2}25^b=z_p\bmod p\)。令 \(M\) 为 orders 的最大素因子，\(t\) 为 \(M\)-active primes 数。令 \(D\) 为 top fibres 盖满整个 \(M\)-primary 层的 base states，\(\pi\) 为到 lower 可见坐标的投影，\(S_L\) 为避开全部已选 lower fibres 的 states。精确等价式为

\[
K=\{u:\pi^{-1}(u)\subseteq D\},\qquad
\mathrm{ACP}\iff S_L\subseteq K.
\]

因此一个 \(u\in S_L\) 只需有一个真实 lift 落在 \(D\) 外，即可得到共同逃逸指数。这个检验在全部行与 lifts 上保留原来的 \(z_p\)。

**\(t=M\) 分类与 CRT 逃逸。** L3 与 Theorem F 的等号迫使 \(M\) 条 traces 都是两两不交的平行满线。非空 native S-lines 都经过 \((-c_1/2,-c_2/2)\)，故排除全 S。对剩下的全 V/H，记 active 轴为 \(x\)，另一轴为 \(y\)，令 \(h_x(p)=Mm_p,\ m=\operatorname{lcm}_{p\ {\rm active}}m_p\)，\(A_0,B_0\) 为两轴的 lower periods。固定真实 \(y\)，满覆盖要求每个 active log 都存在、模 \(m_p\) 的 residues 按 generalized CRT 相容、模 \(M\) 的截距恰成一个 permutation。通过时仅有一个 \(x=R(y)\bmod m\) 类。不同 inert prime 的乘积界及 \(M=3\) 的直接分解排除了 \(m=1\)。

- 若 \(m\nmid A_0\)，相差 \(A_0\) 的两个 \(x\)-lifts 保留全部 lower fibres，却不可能都属于 \(R(y)\)，故 \(K=\varnothing\)。
- 若 \(m\mid A_0\)，同一真实行上两个 \(x\bmod m\) 不同的 lower survivors 足以逃逸。对单个 lower state，沿 \(y=y_0+B_0j\) 检查时，某个 active 在某个 \(j\) 缺线，或两个 active 对同一截距的命中条件在同一个 \(j\) 上 CRT 相容，也足以逃逸。若所有 \(d_p=h_y(p)/\gcd(h_y(p),B_0)=1\)，单个 state 上确可实现完整截距排列；一般性缺口在于比较不同的实际 survivors。

**指定 finite panels 的边界。**

| Lower panel | 候选证明的量词 | 固定实例的回放 |
|---|---|---|
| 九素数，全 H 方向，\(b\)-period \(135\) | 对任意 parity、任意固定 targets，**每条** \(a\)-行至少有 24 个 survivors，且至少占两个 \(b\bmod3\) 类。 | 下界 24 可达。另一组 targets 留下 28 点，只有 \(b=79\) 在主类之外。 |
| 九素数再加 \(487\) | 令 \(J=23181795\)。对任意 parity、固定 targets 及每个 \(a_*\bmod J\)，在 \(a=a_*+Jj,\ j\bmod123\) 中，**至少 122 行**各有两个不同模 3 类的 survivors。坏行要求 5167、487 分别击中唯一指定的 \(b\)-residue，对同一 \(j\) 至多给出一个模 41 类和一个模 3 类。 | 对指定 \(c=00\)、targets、\(a_*=0\) 回放全部 123 行。恰有 \(j=0\) 失败，该行 27 个 survivors 全为 \(b=2\bmod3\)。 |
| packet 指定的 18 素数 | 对任意 parity 和固定 targets，完整二维商上的 survivor 比例至少为 \(26090215879394/76044560066475>1/3\)。 | 同一组 targets 可使两条相邻行分别只剩 1 点和剩 280 点。 |

**CONDITIONAL。** 九／十素数结果用于指定 top 端点时，假设实际存在 \(t=M\) 个互异全 H actives，所有 \(d_p=1\)，且 \(3\mid m\mid135\)，lower family 恰为所列 panel。其 lower orders 要求 \(M>41\)。回放未构造这样的 top family；加入其他 lower primes 后需重新证明 survivor pair 仍存在。上述 N2a 证明、算术界和有限回放均待单独 referee。

**GAP。** 对预先固定的 \(M\)，即使 \(t=M\)、全 V/H、\(m\mid A_0\) 且所有 \(d_p=1\)，任意 lower family 的 \(S_L\setminus K\ne\varnothing\) 仍未证明。对 \(t=M+s>M\)，在满足 (SC) 前提的同一张真实 first-level 平面上，若每条非满线 trace 至多有 \((M+1)/2\) 点，则满线数至少为 \(M-s-\lfloor2s/(M-1)\rfloor\)。这一局部界不能强制所有线平行，也不能移用于低位投影。全局 **(N)**、eventual 表示及 genuine finite norm extinction 均未由本 lane 判定。

**最短既有回放。** `python3 n2a_replay.py all`，仅需 Python 标准库。[n2a_replay.py](n2a_replay.py) · [完整冻结报告](report.zh.md)

**计时。** R1–R6 已记录墙钟区间合计 **37 分 56 秒**。R7 报告整理与交付校验单列 **9 分 50 秒**。平台没有可核验的净研究时长记录，不能认证 90 分钟。
