# REFEREE CARD · W3-R4-R5 · TARGET REACHED

**审稿对象与版本**　2026-12-04，R1–R3 完成审计，R4 提交报告，R5 封卡。冻结 `main` 为 `21ca85cc4eb2058ea165ceedabeb60425532a54d`。审稿文本取自未合并 PR #50 的固定 head `4548059e32dbbec29cc6bf597bea3591698a380c`，包括 producer §1 的 L1/L2/P1、§2 的 L3/L4、README 的两条 observations，以及 handoff §1 的结果表和 §2 的 ACP 陈述。[冻结 main](https://github.com/Samsen879/a303656/tree/21ca85cc4eb2058ea165ceedabeb60425532a54d) · [REPORT.md](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L24-L102) · [README.md](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/README.md#L34-L77) · [ALMOST_ALL_ROUTE_HANDOFF.md](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/docs/ALMOST_ALL_ROUTE_HANDOFF.md#L14-L58)

**总裁决**　接受 L1–L4 的下列局部结论、P1 正向及 producer 明写的双 class 充分条件。**原底数 \(3,5\) 的普通单 class converse 为 UNJUSTIFIED；现有证据不足以判为 FALSE。**

| 命题 | 冻结范围内的精确裁决 |
|---|---|
| **L1 · ACCEPT，修正精度措辞** | 对每个 inert \(p>3\)、每个 \(k\ge1\) 及任意目标 \(A\)，点态失败恰为 \(v_p(A-s(e)_p)\) 为奇数且严格小于 \(k\)，故坏集包含于 \(F_p^c(A\bmod p)\)。只固定该 prime 的 tame class \((a_0,b_0)\) 时，令 \(w=\min_{i=3,5}v_p(i^{p-1}-1)\)、\(\tau=\omega(3)^{a_0}+\omega(5)^{b_0}\)。整个 class 失败恰为 \(v_p(A-\tau)\) 奇且 \(<\min(k,w)\)。达到 \(k\) 或达到 \(w<k\) 时均有正支撑。genuine joint-nonregular \(p\) 的每个 \(z\bmod p\) 至多占用 \(p-1\) 个模 \(p^2\) lifts，所以存在**同一个**剩余 lift，使四个 parities 上该 fibre 内的 valuation 全为 1。 |
| **L1 · 共同 cell 的恢复** | 若固定 \(\alpha=c_1+2(a+N_3U),\ \beta=c_2+2(b+N_5V)\)，其中 \(N_i\) 含所有相关 tame 周期，则在 inert \(p>3\) 的球心是实际幂和 \(s_{p,0}=3^{c_1+2a}+5^{c_2+2b}\)。有效精度为 \(d_p=\min\{k,v_p(9^{N_3}-1),v_p(25^{N_5}-1)\}\)。该 cell 的条件 norm mass 恰为 \(\beta_{p^{d_p}}(A-s_{p,0})\)，其中 \(\beta_{p^d}\) 为两平方解数除以 \(p^d\)。提高精度时必须同步更新球心。 |
| **L2 · ACCEPT** | 写 \(r_{00},r_{01},r_{10},r_{11}=2,6,4,0\)。固定 parity \(c\)，在 \(2^k,\ k\ge3\) 处有正支撑恰为 \(d=(A-r_c)\bmod8\notin\{3,6,7\}\)；按 \(d=0,\ldots,7\) 排列的条件 norm mass 为 \((1,2,2,0,1,2,0,0)\)。\(k=2\) 仅排除 \(A-r_c\equiv3\bmod4\)，\(k\le1\) 全部存活。在 \(3^k,\ k\ge1\) 处，\(3\mid A\) 或 \(\beta\)-parity 不匹配时全存活、mass 为 \(4/3\)。匹配时取 \(5^{\beta_0}\equiv A\bmod3^k\)，坏点恰为 \(v_3(\beta-\beta_0)\) 偶且 \(\le k-2\)。该 parity 内的坏比例为 \(\tfrac34(1-9^{-\lfloor k/2\rfloor})\)，条件 norm mass 为 \(1/3\)。 |
| **L2 · 固定输出截断** | 对 \(q=2^\lambda3^\kappa m\)，其中 \(m\) 只含 inert \(p>3\) 的幂，令 \(h=v_3(\operatorname{ord}_m25)\)，空积取 \(h=0\)。投影**同一目标 \(A\)**，精确 profile 数值保留到深度 \((\min(\lambda,3),\min(\kappa,h+1))\)；仅判 positivity 时可取 \((\min(\lambda,3),\min(\kappa,2\lceil h/2\rceil))\)。 |
| **P1 · ACCEPT 正向及有条件逆向** | 真实 \(f_q(A)=0\) 强制至少一个完整 parity class 被普通 fibres 覆盖。取 \(T=\{p>3:p\equiv3\bmod4,\ p^2\mid q\}\)，每个 target 固定为 \(A\bmod p\)。选择在 3 处整条安全的 \(\beta\)-parity，再选在 2 处有正支撑的 class。若有共同 ACP avoider，其奇数周期数据可与 \(2\)-primary 好相位经 CRT 拼成**同一对指数**，从而 \(f_q(A)>0\)。故 \((N)\Rightarrow\mathrm{LP}\) 无需 H1/H2。反向已证条件要求**同一组 targets 覆盖同一 \(\alpha\)-parity 的两个 classes**；模 4 选行并逐 prime 选坏 lift，得到 pretend zero。 |
| **L3 · ACCEPT 两个范围** | 对固定 targets 的 inclusion-minimal covering，令 \(h_3(p)=\operatorname{ord}_p9,\ h_5(p)=\operatorname{ord}_p25,\ j_i(p)=v_\ell(h_i(p))\)。对**每个出现的奇素数 \(\ell\)**，同一整条 \(\ell\)-primary fibre 上，各 active prime 的 trace 比例至多为 \(\ell^{-\max(j_3(p),j_5(p))}\)，故至少有 \(\ell\) 个 active primes。进一步，对**每个**满足 \(J_i=\max_p j_i(p)>0\) 的坐标 \(i\)，至少有 \(\ell\) 个 primes 满足 \(j_i(p)=J_i\)。取最高层 prime 的 private point，只沿该坐标移动 \(N_i/\ell\)，其中 \(N_i=\operatorname{lcm}_p h_i(p)\)。较低层看不见这一步，最高层每条 fibre 至多命中一点。 |
| **L4 · ACCEPT，仅限单个有限域** | \(M\) 为奇素数，\(p\) 为素数，\(M\mid p-1\)，\(C,D\) 为 \(\mathbb F_p^\times\) 中两个 \(\mu_M\)-陪集。令 \(n(z)=\#\{(x,y)\in C\times D:x+y=z\}\)。\(z=0\) 时仅 \(C=-D\) 给出 \(M\) 个解，否则为零。\(z\ne0\) 时 \(n(z)\le M-1\)；若 \(C\ne D\)，则 \(n(z)\le(M-1)/2\)；若 \(C=D,\ M\ge5\)，则 \(n(z)\le M-2\)。\(M=3,p=7,C=D=\{1,2,4\},z=3\) 达到 \(M-1=2\)。此界控制一个 prime 的一个目标。 |
| **整数 CRT 推论 · ACCEPT** | 有限个不同的 genuine joint-nonregular inert primes \(p>5\) 各带一个固定 \(A_p\bmod p^2\)。若对**每个**非负指数对，都有列表中某个 \(p\) 使 \(v_p(A_p-3^\alpha-5^\beta)=1\)，则 CRT 合并所得类模 \(\prod p^2\) 的每个 \(n>1\) 都是整数反例。负残差不能为两平方和，零残差与 valuation 1 冲突，正残差含奇次 inert 因子。 |

**必须修订的文字与剩余缺口**

- **L1 第 45 行、L4 第 98 行。** \(s\equiv A\bmod p^2\) 保证该点在 \(k=2,3\) 有支撑；从 \(k=4\) 起，valuation 3 可以失败。L4 同陪集证明须比较到 \(T^{M-3}\)：若唯一漏点为 \(t_0\)，则 \(t_0=-(M-1)z/2\) 与 \(t_0^2=(M-1)(M-2)z^2/6\) 同时成立会迫使 \(M(M-1)(M+1)z^3/12=0\)，与 \(p\ge2M+1\) 矛盾。[L1 原文](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L34-L45) · [L4 原文](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L91-L100)
- **最危险的步骤是 README 第 38 行与 handoff 第 23 行的单 class `iff`。** 固定完整奇数目标 \(y\)，令 \(W_{ij}(y)\) 为 parity \((i,j)\) 中有共同真实 odd-prime survivor 的第二 half-exponent 标签模 \(3^h\)。自由选小素数目标时，精确条件是存在同一行 \(i\)、匹配 parity \(b\) 和中心 \(L\)，使 \(W_{i,1-b}(y)=\varnothing\)，且 \(W_{ib}(y)\subseteq\{t\ne L:v_3(t-L)\text{ 为偶数}\}\)。原生普通单 class covering 能否推出这组兼容条件，仍待独立证明或 native 反例。全局 (N)、LP、A303656 均保持开放。[#50 实际 P1](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L47-L57) · [后续条件替代，#3729 固定 head](https://github.com/Samsen879/a303656/blob/4812922ceaaca845b59d21f87cdb61acac6e1da2/analysis/wave3/R2/card.md#L11-L24)

**最短 adverse replay**　以下四项依次检出 L1 的非严格端点、L3 的对角线误用、L4 漏写 \(M\ge5\)，以及 P1 中丢失共享 \(3\)-primary 相位。最后一项固定 \(\alpha=19\)：在所列切片上，3 处有支撑的唯一一行恰好命中 \(271\) 的 target 195。

```python
assert sorted((344-pow(19,6*t,2401))%2401 for t in range(7)) == list(range(0,2401,343))
assert all((3*pow(9,(40+135*t)%405,163)+pow(25,(-9*t)%27,163))%163 == 0 for t in range(3))
assert sum((3-x)%7 in {1,2,4} for x in (1,2,4)) == 2
assert [((5-pow(5,b,81))%81, (pow(3,19,271)+pow(5,b,271))%271)
        for b in (1,19,37)] == [(0,195),(54,45),(27,59)]
```

**复核与计时**　指定的 #50 原文均已核读。L4 冻结证书的 **2,837 行**独立重建、逐行一致，耗时 **18.063 秒**。R1–R4 已记录墙钟依次为 **7:08、8:33、8:38、2:21**，合计 **26 分 40 秒**，其中已包含 L4 计算。R5 仅封卡。90 分钟目标未达到；轮间间隔和未计时写作均未计入，平台无法独立认证净数学研究时长。[冻结 L4 证书](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/certs/frontier.json)
