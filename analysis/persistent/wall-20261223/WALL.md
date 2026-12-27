# P196 的量词、方法类与指数

## 1. 固定问题

基线 `746e4ff051208df29c8ecaf2069cc1875ced14c8`。以下 Pnnn 均指该提交 [n-tail 的卡](../n-tail-20261213/CLAIMS.md) P-NTAIL-nnn。A303656、(N)、T 均为 UNRESOLVED。引入项沿用各自作者或 AI 审阅状态。没有人工审定。本文只研究 (N) 这一层的证明方法。

真实标签是互异的 $p>3$ 素数，$p\equiv3\bmod4$。写
$$
 h=h_p=\operatorname{ord}_p9,\qquad g=g_p=\operatorname{ord}_p25,\qquad
 H=\max(h,g),\quad m=\min(h,g),\quad D=[h,g],\quad q=P^+(D).
$$
两阶都整除 $(p-1)/2$。固定 $c=(c_1,c_2)\in\{0,1\}^2$ 和全体 $z_p\in\mathbb F_p$。令 $A=2a+c_1,\ B'=2b+c_2$，$F_p=\{3^A+5^{B'}=z_p\bmod p\}$。这是 $h\times g$ 环面上的周期事件。固定有限面板 $V$ 时拉回到 $G=\mathbb Z/[h_p:p\in V]\times\mathbb Z/[g_p:p\in V]$，$\mu$ 是均匀概率。记
$$
 N_p^c(z)=|F_p^c(z)|\ \text{（原环面）},\quad
 \omega_p=\mu(F_p),\quad w_p^c=\max_z N_p^c(z)/(hg),\quad
 w_{p,+}^c=\max_{z\ne0}N_p^c(z)/(hg).
$$
(N) 要求 $\forall c\,\forall V\,\forall z\,\exists(a,b)\in G\,\forall p\in V:(a,b)\notin F_p$。同一标签在所有行和低位共用一个 target，避点亦须共用。即使在模型中也保留这个量词。零目标整线、完整 terminal block 与投影的区别遵守 [dossier §§2–3](../../wave4/_seed/01_PROBLEM_DOSSIER.md)。

## 2. P196 的原命题及依赖

令 $Q\ge10^8$ 是整数，$X$ 是正整数，$V_X=\log X$ 在 $[Q^8,Q^{12}]$ 内，$1\le d\le e^{Q/100}$ 为奇整数，$B=4d$。取 P193 的同一个奇无平方因子例外数 $f=f(Q)>1$，要求 $f\nmid d$。记
$$
 \beta=453/1000,\quad y=X^\beta,\quad a_*=1-\beta/2=0.7735,
$$
$$
 S=S(X,d)=\{X<p\le2X:p\text{ 惰性},\ d\mid p-1,\
         \forall\ell^j\mid p-1\ (\ell\text{ 素},j\ge1),\ \ell^j\le y\}.
$$
默认 $d=1$。P193 → 小模数主项，P194 → 中段大素数因子平均，P195 (P7) → $|S|\ge 10^{-3}X/(\varphi(B)V_X)$，且 $S$ 在 (C1)、(D8) 的未付区。只引用 [SMOOTH §§1–3](../n-tail-20261213/SMOOTH.md) 的结论。$X$ 足够大时总能取合格 $Q$，因为相邻区间重叠。

[TARGET §2](../n-tail-20261213/TARGET.md) 的 T 要求每个 $p>10^7$ 的有限惰性面板在 schedule C 下，以 $\bar w=1/H$ 按 [R01/S1 §5 (9)](../../wave4/rounds/R01/S1-A-D-CRIT/report.md) 的同轮有序二次型含自项计价，归一化总额严格小于 $11/250$。schedule C 按素数递增揭示两轴完整 primary 块，$q\le31$ 时 $\delta=1/4$，其余 $\delta=1/2$。T 的充分性接口是该报告 §10 (13)–(14) 搭配旧集余量，不能将保守的 $0.892035$ 直接当作 (14) 的 $K_O(0.78)$。

**引用 P196 (P13)–(P14)。** T 或 [DIRECT (C6)](../n-tail-20261213/DIRECT.md) 均蕴涵
$$
 \#\left\{p\in S:H_p>\frac{X^{a_*}}{10^4\varphi(B)\sqrt{V_X}}\right\}
 \ge\frac{0.0009 X}{\varphi(B)V_X}.
$$
阈值大于 $(2X)^{.7734}$。任意有限组两两不交的这些面板还有
$$
 \sum_i \frac{V_{X_i}}{16 X_i^\beta}
        \left(\sum_{p\in S_i}\frac1{H_p}\right)^2\le0.044.       \tag{W0}
$$
证明链只用四步。支撑的两轴至多有 $R_X=2\sum_{\ell\le y}\lfloor\log y/\log\ell\rfloor\le16y/V_X$ 个素数位。共轮 (9) 每项至少 $1/(H_pH_{p'})$，自项用 $L_p\le H_p$。保留各子面板内部项，用 Cauchy 得 (W0)。再用单窗倒数和控制小阶人数并从 (P7) 扣除。范围见 [SMOOTH §4](../n-tail-20261213/SMOOTH.md)。对任一固定 $a<a_*$，由 (W0) 小阶 $H_p\le p^a$ 的个数至多 $(2X)^a\sqrt{.704\,X^\beta/V_X}$，相对于 (P7) 为 $o(1)$，因为 $\log B\le\log4+V_X^{1/8}/100$。所以 .7734 的「绝大多数」来自这一补步。单靠这个计数，在 $a_*$ 处要保留对数损失。后续 [P-WALL-54](ENDPOINTS.md) 还用了阶整除 $p-1$，已补上端点。

## 3. 统一的核与不同的账目

**核。** 以两轴各自的 prime-adic 数字为原子。每个节点可依 $c,V,z$、已读值和独立种子合并一批未读数字，一条路径读完全部，每位只读一次。若用低位到高位的 trace 界就限相应轴按位递增。在节点 $u$ 设新块 $Y_u$、子点坏集 $B_u\subset Y_u$，$\alpha_u=|B_u|/|Y_u|$，$0<\delta_u\le1/2$。每个原来被盖的叶子沿路径至少落入一次坏集。通常 $B_u$ 为最后一个支撑位刚读完的标签的真实并集，允许另加禁位或等价的分组。按 R01/S1 §3 的核，给坏子集总质量 $b_u=(\alpha_u-\delta_u)_+/(1-\delta_u)$，其余给好子集，各自均分，空部为零。记 $P(u)$ 为到达概率。充分接口是对全部固定输入分别给出
$$
 \sum_u P(u)b_u<1,\qquad\text{或用}\quad
 b_u\le \kappa_u\alpha_u^2,\quad
 \kappa_u=(4\delta_u(1-\delta_u))^{-1}.
$$
沿树用并集界即可，随机种子可先条件化再平均。若用扩面板须能投回原环面。只有经过相同历史验证的旧新拼接才构成充分判据。以下必要测试可以仅检验一块尾部预算，单块通过测试不蕴涵 (N)。

**计价类。** 在固定读序下 $\tau_p$ 为给定旧状态时在新块的命中比例，$\mathbb E_\mu\tau_p=\omega_p$。在树上只在实际节点使用相应条件比例，不能把随机到达的节点当作固定轮。

|代号|所要求的上界或证书|
|---|---|
|P|每个标签在末轮全额付费，每一有序 pair 含自项付至少 $1/(H_pH_{p'})$。T 是固定次序实例。|
|U (i)|对真实并集，用 Haar 的 $\sum\mathbb E_\mu\alpha^2$ 作必要测试，或在真实核直接算 $\sum P(u)\kappa_u\alpha_u^2$、$\sum P(u)b_u$。Haar 测试仅用于逐轮支配该量的报价，不给一般 $P$ 强加这个下界。|
|D (ii)|[TWO_CAPS §3](../n-tail-20261213/TWO_CAPS.md) P189 的 $S_{\rm two}$ 与其明列的放宽版。$l+w+v=1$，$l$ 走 (D8)，$w$ 走 (D3)，$v$ 走第一矩，保留 (D5) 禁位。这里的 $w$ 是分数，和 $w_p^c$ 区分。|
|Z (iii)|用依 $z_p$ 的 $\bar w_p\in[\omega_p,1/H_p]$ 代入 (9)，或直接收取 Haar 的 $\mathbb E_\mu(\sum\tau_p)^2$ 的上界。允许先看到全部 targets。单标签下限是 $\omega_p$，只有对所有 targets 的测试才可同时代入每颗各自的最大值。|
|F (iv)|保总价拆分要求非负份额沿每条路径合计至少原质量，只能付到读取其支撑位的节点，共同的轮负荷平方计价。另考察逐点去重分数 $\lambda_{p,u}(y)\ge0$，非命中为零，命中点上合计至少 1，按新块平均后的合计计价。两种有不同守恒量。|
|A (v)|用上述整棵树，区分路径上守恒的报价、Haar 条件比例、实际到达质量。单独平方互不相加的虚拟份额，若没有连接到坏质量的证明，不算充分判据。|
|(N)|直接问全空间有无共同避点，允许完全不用核。相对模型须列明究竟保留了哪些输入。|

## 4. req 的口径与判定

令 $E(a)$ 表示存在常数 $\rho>0,X_0$，使所有合格的 $X\ge X_0$ 在 $d=1$ 时有
$\#\{p\in S:H_p>p^a\}\ge\rho |S|$。令 $E_1(a)$ 将右端改作 $(1-o(1))|S|$。记录
$$
 \operatorname{req}(C)=\sup\{a\in[0,1]: C\Rightarrow E(a)\},\qquad
 \operatorname{req}_1(C)=\sup\{a\in[0,1]: C\Rightarrow E_1(a)\}.
$$
上确界未必取到。对固定真实底数，未知的无条件算术结论也可能推出 $E(a)$，若 $C$ 假，材料蕴涵还会空真。故表中报告实际证明的下界、端点及信息类，绝不把某种估计所需的充分指数倒读成真实 req 的上界。若限于某个信息类的最优指数，将给出相应反模型。另记 $\sigma$ 为检验过的标量价格衰减指数，$p^{-\sigma}$ 的纯幂在 (W0) 型测试的临界值是 $a_*$，这不是一条关于 $H$ 的命题。

BLOCKED 要给出确切必要条件或受限信息下的反例。NOT BLOCKED 只针对写明的必要测试给出通过构造。OPEN 保留没有推出相应结论的范围。对所有问题同时记录是固定正比例、密度一，还是稀疏例外。B(2) 的反例只否定从所列公理推出 (N) 的能力，不自动给出 $(\mathrm N)\Rightarrow E(a)$，更不能当作真实覆盖。
