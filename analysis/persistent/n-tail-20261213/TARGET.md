# (N) 的无穷尾部

## 1. 唯一目标和状态

基线 `8f548b4f0b8222cc48808a6609aefc6d57b082e7`，下列相对路径均从 [analysis/wave4](../../wave4/) 起算。规则见 [_seed/prompts/P00_common_rules.txt](../../wave4/_seed/prompts/P00_common_rules.txt)，定义见 [_seed/01_PROBLEM_DOSSIER.md](../../wave4/_seed/01_PROBLEM_DOSSIER.md) §§1–3、5.3 与 [tools/fibrekit.py](../../wave4/tools/fibrekit.py)。A303656 仍 UNRESOLVED。研究限于 D-CRIT 的尾部，目标 T 或同样充分的替代。P1 正向、A2、V 仅为前序 AI 审阅输入（W3 `b8c83cdd85da440eb3ee5064b83f94a16f4ab3fa`）。(N) 推 LP，A2 使 LP 推 POS，V 再推例外集密度为零。没有单类逆向推论。

## 2. T 的完整定义

来源为 [W4-R01-S1 report](../../wave4/rounds/R01/S1-A-D-CRIT/report.md) §§2–6、10，下引文与公式沿用原文。以下 $k$ 是有限乘积的轮序号。谈论 $3^k$ 时 $k$ 改指幂指数。

> 固定 $c\in\{0,1\}^2$，$T$ 为有限个互异的素数 $p>3,\ p\equiv3\bmod4$，每个 $z_p\in\mathbb F_p$ 在所有行和低位状态中固定，按素数递增揭示完整 prime-primary 坐标，$0<\delta_k\le1/2$。

引文的 $T$ 是素数集，下文用 $O\cup V$ 或任意有限面板代替，命题名 **T** 专指文末的尾部条件。§2 原式为
$$
 h_p=\operatorname{ord}_p9,\quad g_p=\operatorname{ord}_p25,\quad H_p=\max(h_p,g_p),\quad
 N_3=\operatorname{lcm}_p h_p,\quad N_5=\operatorname{lcm}_p g_p,
$$
$$
 G=\mathbb Z/N_3\times\mathbb Z/N_5=\prod_{k=1}^{n}G_k,\qquad
 G_k=\mathbb Z/\ell_k^{v_{\ell_k}(N_3)}\times\mathbb Z/\ell_k^{v_{\ell_k}(N_5)},\qquad
 Q_k=\prod_{j\le k}G_j .
$$
$\ell_1<\cdots<\ell_n$ 遍历 $N_3N_5$ 的不同素因子，$Q_0$ 单点。$F_p=\{(a,b):3^{c_1}9^a+5^{c_2}25^b=z_p\bmod p\}$。均匀概率 $\mu$ 下 $w_p^c=\max_{v\in\mathbb F_p}\mu(F_p^c(v))\le1/H_p$，来自完整环面逐行、逐列至多一解，含零目标。

> 将 $p$ 分配给其支撑中最大素因子 $\ell=\ell_k$ 所在的轮 $R_k$。记 $J_p=\{j<k:\ell_j\mid h_pg_p\}$。

支撑即 $h_pg_p$ 的素因子集，$\ell=\operatorname{top}(p)$。同轮作 §2 式 (1) 分解
$$
 h_p=m_ps_p,\quad g_p=n_pt_p,\quad s_p=\ell^{v_\ell(h_p)},\quad t_p=\ell^{v_\ell(g_p)},\quad L_p=\max(s_p,t_p).
$$
给定 $x\in Q_{k-1}$，取其 $a_0\bmod m_p,b_0\bmod n_p$，实际新块 $(a_0+m_pi,b_0+n_pj)$ 取遍 $0\le i<s_p,0\le j<t_p$，解数 $N_p(x)$，$\tau_p(x)=N_p(x)/(s_pt_p)\le1/L_p$。轮并集在同一低位上的新块覆盖比例为 $\alpha_k$。§6 的 **schedule C** 及 §4 式 (4) 的 inflation 为
$$
 \delta_k=\begin{cases}1/4&\ell_k\le31,\\1/2&\ell_k>31,\end{cases}
 \qquad I(J)=\prod_{j\in J}(1-\delta_j)^{-1},\qquad I(\varnothing)=1 .
$$
对同轮不同 $p,q$ 定义（§5 (7)–(9)）
$$
 d_3=\gcd(m_p,m_q),\quad d_5=\gcd(n_p,n_q),\quad D=d_3d_5,\quad
 H_{p|d}=\max(h_p/d_3,g_p/d_5),\quad H_{q|d}=\max(h_q/d_3,g_q/d_5).
$$
**T 全程取 $\bar w_p=1/H_p$**。令
$$
 C_{pq}=\min\left\{D\bar w_p\bar w_q,\ \frac{\bar w_p}{H_{q|d}},\ \frac{\bar w_q}{H_{p|d}}\right\},
$$
$$
 \Psi_{V,k}=\sum_{p\in V\cap R_k}\frac{I(J_p)\bar w_p}{L_p}
 +\sum_{\substack{p,q\in V\cap R_k\\p\ne q}} I(J_p\cup J_q) C_{pq},\qquad
 B_V=\sum_{k=1}^n\frac{\Psi_{V,k}}{4\delta_k(1-\delta_k)} .
$$
**T · UNRESOLVED**，§10 最后一条 CONDITIONAL 的假设逐字为

> 对每个只含 $p>10^7$ 的有限惰性素数集 $V$，在 schedule C 下令 $\bar w_p=1/H_p$，仅以 $V$ 的对角线与 $V$ 内有序异素数 pair 按 (9) 计费，所得 $\sum_k\Psi_{V,k}/[4\delta_k(1-\delta_k)]<0.044$。

$V=\varnothing$ 费用为零。并入旧面板不会改变任何一项。截断按 $p$ 的值实施，所有 top 均计，包括 $\ell=3$。同轮 pair 在 Haar 上条件于共同低位后计算两个比例的乘积，只对支撑并集付一次 inflation。§§3–4 用全部先前新旧 targets 决定的自适应 $P_{k-1}$，以 (4) 回到 Haar，不在 $P_{k-1}$ 内假设独立。不得丢掉 P-z0 的整线或由 P-proj 误推投影界。

## 3. 接口和有限证据

[修订 G1](../../wave4/gates/G1-revision/README.md) 两票共同 ACCEPT 只含 §§2–5 的 $\Phi_k$ 判据及 §6 的有限 no-cover。旧集 $O$ 为所有惰性 $p\le10^7$。X06 复核 332397 个素数、77648 非空轮、53393428 有序异素数对，粗 (9) 向上界 0.892035。更紧的 §9.9 表 0.626804 及 §10 的 0.803313、0.798137 均未由此获独立双审。§7 的 head prefix 需给出 $\nu_H(B_H)$ 和所用每个边际的最大密度比 $K_H(A)$。

- §10 (12) 在全部历史下以同一测度两次用 Cauchy–Schwarz，总二阶费用至多 $(\sqrt{B_O}+\sqrt{B_V})^2$。若 §9.1 的 $B_O<0.64$ 成立，$B_V<0.04$ 足够。
- §10 (13)–(14) 以原始 $\delta$ 建立 inflation。$K_O(\lambda)$ 控制各轮 $\mathbb E_{P_{k-1}}(\alpha_{O,k}-\lambda\delta_k)_+/(1-\delta_k)$ 之和，对任何先前新旧 targets 均须有效。总坏质量 $\le K_O(\lambda)+B_V/(1-\lambda)$。$\lambda=0.78$ 时 §9.1 路线的 $0.803313$ 对应充分门槛 $0.043$，§9.4 路线的 $0.798137$ 对应 $0.044$。通过门槛后，对任意给定面板补齐旧素数 targets，再从全环面共同避点投回原面板。需分清旧数值重放和 T 的无穷证明。

## 4. D-ARITH 前件

按 [02_TARGETS.md](../../wave4/02_TARGETS.md) 与 [frontier/A.md](../../wave4/frontier/A.md)，D-ARITH 要有效的 round masses，D-TAIL 是所有周期素因子均大于某个显式 $L_0$ 的受限命题，N-COND 另需明示标准假设。以下标签保留原作者与审阅者范围，未作新认定。这里 $H=\max(h_p,g_p)=3^k$ 时记 $m=(p-1)/(2H)$，不要混同 §2 的 $m_p$。

| 原卡及报告 | 已交付范围与限制 |
|---|---|
| [R02/S2](../../wave4/rounds/R02/S2-A-D-ARITH/original/W4-R02-S2_D-ARITH.md) §§2–8 | PROVED 作者候选，PARTIAL。固定轮 $A=\sum 1/H$ 分出 $S,Z$ 后的删项预算，有效模数只管被删项。$\ell=3,c=10$ 固定全零实现每项上界，$G_k=\gcd(9^{3^k}-1,25^{3^k}-1)$，$Q_k=G_k/G_{k-1}$，$G_0=8$。第 $k$ 桶只计 $p\mid Q_k$ 的不同惰性素数。$m^8\le H$ 或 $p=2\cdot3^r+1$ 在窗外合计 $<10^{-5}$。|
| [R03/S4](../../wave4/rounds/R03/S4-R-D-ARITH/original/W4-R03-S4-report.md) | REFEREE 第一票 ACCEPT 上述范围。$p=86093443,\lambda=2^{31}$ 排除把删项 $40/\lambda$ 当全轮界。|
| [R03/S2](../../wave4/rounds/R03/S2-A-D-ARITH/original/W4-R03-S2_D-ARITH.md) §§3–9 | PROVED 作者候选，PARTIAL。生成素因子或高重数族 $<4/9$，(10c) 最大因子族 $<9/1000$，两阶差距族 $<4/405$。§6 奇整数 $m\le H^{3/2}$、指定 rough radical $\le\sqrt H$、$Y=(k/M)^2$ 的临界常数为 $2e/\log3$。NEGATIVE STRUCTURAL 只在形式模型中，长关系、阶、有效 $o(H)$ 对数乘积等仍容许发散，不承诺 $P$ 素或 $P\mid Q_k$。|
| [R04/S3](../../wave4/rounds/R04/S3-R-D-ARITH/original/W4-R04-S3-REF-DARITH.md) | REFEREE 第一票 ACCEPT WITH CORRECTIONS。R03 §4.6 立方阈值比下界的分母 64 只用于未取整实数，整数版在所列正性条件下用 512。|
| [R04/S2](../../wave4/rounds/R04/S2-A-D-ARITH/original/W4-R04-S2_D-ARITH.md) §§3–7 | PROVED 作者候选，PARTIAL。按 $25=9^{d_p}$ 的 $r_p=\min(k,v_3(d_p^2+2))$（异阶置零）作矩形乘积、mixed gcd、首现因子。选取 $3^{r_p/2}(k+\log_3P^+(m))\ge3^9 k S T^2 U^2$，$S=1+\ln(\max(k,18)/18),T=1+\ln S,U=1+\ln T$。对 $U^1$ 端点给 CONDITIONAL 输入及模型障碍。|
| [R05/S1](../../wave4/rounds/R05/S1-R-D-ARITH/original/W4-R05-S1_REFEREE_REPORT.md) §§4、7–11 | REFEREE 第一票 ACCEPT WITH CORRECTIONS。上述选取全窗统一 $<1/3000$，$1\le\lambda\le18$ 用 $1/3150$，$1\le\lambda\le6$ 用 $1/3500$。未重放 $(18,6)$ 两支等式，不能仅从共同 gcd 推出逐支相等。|
| [R05/S2](../../wave4/rounds/R05/S2-A-D-ARITH/original/W4-R05-S2-D-ARITH.md) §§2–6 | PROVED 作者候选，PARTIAL。准确中间深度格点用 $\gcd(\Phi_H(b),y^2+yz+z^2)$ 表示，按下一位误差分成两个互素因子，保留重数。惰性按 $(-3,\chi_5(p)5)$ 分符号。未估总量。|
| [R06/S3](../../wave4/rounds/R06/S3-R-D-ARITH/original/W4-R06-S3-REF-DARITH.md) | REFEREE 第一票 ACCEPT R05/S2 的逐素数幂公式和必要上界。须保留两个 signed cyclotomic 条件，真因子条件 $p<D$，细化另管 $Q=5$。|
| [R06/S1](../../wave4/rounds/R06/S1-A-D-ARITH/original/W4-R06-S1-D-ARITH.md) §§1–7 | PROVED 作者候选，PARTIAL。固定 $k$，准确深度 $1\le s\le d$（原 §1 窗口）用联合多项式插值和 Hasse 展开，$X_s=3^{s/2-k}\log_3 C_{k,s}$ 满足 $\|X\|_2\le5/2$（$k\ge78$），首段 $\le16$。未在不同 $k$ 间求和。|

**UNRESOLVED**　全 top 的新新 diagonal 与有序 pair 尚缺。仅有固定轮的一阶子族界、固定 $k$ 的深度平方和，或缺有效桥段的渐近界均不足。先尝试对多层原生阶同时插值，另检查改 reveal、算术等价归约和标准假设。
