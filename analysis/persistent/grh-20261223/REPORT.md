# A303656 · GRH 条件下的 almost-all 研究

## 1. 一句话结论

**C 档（阶段性）**。在指定 GRH 下，原 D-CRIT (12) 已归约到一条显式的算术不等式 [S₁₇](RESIDUE.md)，允许偏差 .0296，尚未证明 GRH 本身足以给出这条界。

## 2. GRH 假设原文

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

以下记作 $\mathrm{GRH}_{9,25}$。沿用 [P212](../n-tail-20261213/WEIGHTED.md)，没有增添其它零点假设。基线为 746e4ff051208df29c8ecaf2069cc1875ced14c8。A303656、(N) 和 T 的状态均为 OPEN。审阅状态只指已有 AI 审阅，本文尚待人工核查。

## 3. 定理与待证输入

### 3.1 条件归约（P-GRH-57 · CONDITIONAL）

在 §2 的假设下，若再有 §3.2 的 $\mathbf S_{17}$，则对每个 $c=(c_1,c_2)\in\{0,1\}^2$、每个有限互异惰性素数集 $P$ 和所有一次选定的 $z_p\in\mathbb F_p$，有
$$
 \exists(a,b)\in\mathbb Z^2\quad\forall p\in P,\qquad
       3^{c_1}9^a+5^{c_2}25^b\ne z_p\pmod p .
$$
可取 $a,b$ 为两轴公共周期内的非负代表。这里惰性指 $p>3,\ p\equiv3\bmod4$。这就是 (N)。结合已审阅的 P1 正向，得到 LP。若再用 A2 和 V，得到
$$
 E=\{n>1:n\ne u^2+v^2+3^s+5^t\ \text{对所有非负整数 }u,v,s,t\},
 \qquad \#(E\cap[2,x])=o(x).
$$
此处有一个附加的未证输入 $\mathbf S_{17}$，**未得到单独的 $\mathrm{GRH}_{9,25}\Rightarrow(N)$**。

### 3.2 算术不等式的量词和形式

采用 [RESIDUE §§1.1–1.3](RESIDUE.md) 的全部显式定义，取 $Q=30001,\ \mathcal L=\{(38,54,127,3,31)\}$。写
$M=(p-1)/2,\ h=\operatorname{ord}_p9,\ g=\operatorname{ord}_p25,\ D=[h,g],\ C=M/D,\ q=P^+(D),\ r=D/q^{v_q(D)}$。
原 schedule C 为 $\delta_q=1/4$ 对 $q\le31$、其余 $1/2$。令 $I(r)=\prod_{\ell\mid r,\ \ell\ {\rm prime}}(1-\delta_\ell)^{-1},\ \kappa_q=1/(4\delta_q(1-\delta_q)),\ d_D=\kappa_q I(r)/D$。在每个奇素数 $q$ 和仅有较小奇素因子的 $e\ge1$ 上，取有限支撑有理数 $0\le t_{qe}\le5$，
$$
   j(e)=\sum_{l\mid e}\mu(e/l)l/I(l),\quad
   \sum_{q,e}\kappa_q t_{qe}^2/j(e)\le1,\qquad S_D(t)=\sum_{e\mid r}t_{qe}.
$$
待证的是对每个 $c$ 和每个这样的 $t$ 都有
$$
 \sum_{p>10^7\ {\rm inert}} d_{D_p}\min(5b_p,\gamma_p S_{D_p}(t))
 -\sum_{j\ge38,\sigma} R_{j\sigma} B_{j\sigma}(t)
 -\sum_{D>1\ {\rm odd}} d_D F^\circ(D) S_D(t)
 \le .0296 .
$$
第一项只检验素数、阶、固定幂的符号、约数和大小。$b_p,\gamma_p$ 是 (219) 的两个系数，已收前缀、面板和已付类型不再收取。第二项在同一联合 gcd 类中将真计数乘以校准模型的平均价格。第三项取 (217) 的固定序列。每项作为非负和分别取极限。没有任意 targets、适应测度或历史。完整有限截断量词、等价的凸最小化式 (224) 见 [RESIDUE §3](RESIDUE.md)。单格给出的必要条件见 [OBSTRUCTION (226)](OBSTRUCTION.md)。

## 4. 证明

### 4.1 按原历史反证

1. [D-CRIT §§2–6、10](../../wave4/rounds/R01/S1-A-D-CRIT/report.md) 在所有素数的同一个先前历史下，按递增素数一次揭示完整 primary 块。对 $U$ 记真实并集的条件比例为 $\alpha_{U,q}$，令 $\mathcal N(U)^2=\sum_q\kappa_q\mathbb E_{P_{q^-}}\alpha_{U,q}^2$。旧集 $p\le10^7$ 有 $B_O<.64$，故新集只须 $\mathcal N<.2$。如此总坏质量严格小于 $(.8+.2)^2=1$，给共同避点。只用原 (12)，不抬阈值。前缀可用 [MOMENTS (8a)](MOMENTS.md) 中的原价 (9) 平方上界。
2. 若新集 $\mathcal N=n\ge.2$，实际并集比例除以 $n$ 得同一个非负检验，逐点不超过 5。[CAPPED (183)–(186)](CAPPED.md) 用共同低位的内积上界和有限凸最小化，给一个共同 $t$ 和分组模长 $w_G\ge|t|_G,\sum w_G^2=1$。由 [UNIFORM (173)](UNIFORM.md)、[SUPPORT](SUPPORT.md) 的真实条件投影和目标大小限制，每颗只需收 (219)，无需在各行选择不同目标。实向量可按有限截断用有理下逼近。
3. [ALLOWANCE (215)](ALLOWANCE.md) 付 $.001642$。其 §1.1 逐行列出各 $(m,u,v)$ 的两域调用及第一域 $(1,1,1)$ 的 RH。包括 $j\ge1152$ 的部分零目标、$j\ge600$ 的部分非零目标及远端的大半指数估计。$j\ge2^{51}$ 付至 $A=M/\max(h,g)\le X^{.23069}$，$j\ge2^{262}$ 另付零类型 $C\le X^{.2494}$、非零类型 $A\le X^{.251}$。支持分配 (207)–(209) 只在反证中收一次和。
4. 模型取全部奇 $M,\ N=2M+1,\ h,g\mid M$，权 $L(M)\varphi(h)\varphi(g)/(M^2\log N)$，其中 $L(M)$ 见 [CALIBRATION (194)](CALIBRATION.md)。[MAIN (198)](MAIN.md) 给完整参照范数 $<.084637858$，(217) 另给 $<.007297677$，此两处只用 $(1,1,1)$ 第一域 $\zeta_{\mathbb Q}$ 的 RH。[ATOMS (201)–(203)](ATOMS.md) 对各类的 $(D_0r,A_0s,B_0t)$ 两域用 GRH，证明 $.996\le R/P\le1.004$。它控制整类质量，类内协方差仍须 (220)。有限面板以 $.996$ 先扣模型再收正偏差，和 (220) 内模型的候选互不重叠。
5. 设 $y_G,m_G,f_G,\eta_G$ 分别为前缀、校准主项、(217)、面板正偏差的分组范数上界。[RESIDUE §§2–3](RESIDUE.md) 逐项合并给
$$
 .2\le n\le .0296+\underbrace{.001642+
       \left(\sum_G(y_G+1.004m_G+f_G+\eta_G)^2\right)^{1/2}}_{U}
   \le .199900889099 .
$$
矛盾。此处 $U\le .170300889099$。计入 [BRIDGE §6](BRIDGE.md) 后可另取 $Q=100001,\delta=.0290,\ U\le .170987830139$，此时 (220) 首项也须相应更改。两套数值不能混用。

### 4.2 后续蕴涵的精确范围

采用 Wave 3 b8c83cdd85da440eb3ee5064b83f94a16f4ab3fa 的 [W 模型](../../wave3/W/A303656-Wave3.tex)。在 $\widehat{\mathbb Z}$ 上取独立 Haar 变量 $\alpha,\beta,U_0,V_0$，令 $T_b(\gamma)$ 在 $p\ne b$ 的 $p^k$ 坐标为 $b^{\gamma\bmod\operatorname{ord}_{p^k} b}$，在 $b$ 坐标为 0。令 $\rho$ 为 $T_3(\alpha)+T_5(\beta)+U_0^2+V_0^2$ 的分布，$f_m(a)=\pi m\rho(a+m\widehat{\mathbb Z}),\ f_\infty=\pi\,d\rho/dH$，$H$ 为 Haar 概率。所有素数共用这两个指数。

* [P1 正向](../../wave3/R4/card.md) 说一次有限零 $f_m(a)=0$ 导致某个未被 2、3 杀死的 parity 上有惰性覆盖，与 (N) 矛盾，故 $\forall m\ge1,\forall a\bmod m,\ f_m(a)>0$，即 LP。
* [A2](../../wave3/R2/card.md) 为 $\{f_\infty=0\}=\bigcup_{m\ge1}\{f_m=0\}$ Haar-a.e.，故 LP 推 $H(f_\infty=0)=0$。引用范围包括原审阅对 smooth orders 文献范围的修正。
* [V](../../wave3/R1/card.md) 给 $\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le H(f_\infty=0)$。由此每个充分大二进区间的比例可任意小。对 $[2,x]$ 逐次对半求和，剩下固定长度的首段除以 $x$ 趋零，得到所述密度。

这里把这三条作为给定输入，见 [dossier §1.2](../../wave4/_seed/01_PROBLEM_DOSSIER.md)。不使用单一 parity 上的反向命题。

## 5. 数值与重放命令

仓库根运行下行，15 项 PASS。

~~~sh
python3 -I -B -S analysis/wave4/tools/test_fibrekit.py
~~~

下列命令均从本报告所在目录运行。完整重建的顺序见 [GRH §§5–8](GRH.md)、[BRIDGE §§2–6](BRIDGE.md)、[MAIN §4](MAIN.md) 和 [NATIVE §§3–5](NATIVE.md)，各大任务分开运行。用附带收据复核部分关键值的短命令如下。

~~~sh
python3 -I -B -S code/split.py
python3 -I -B -S code/progress.py 20
python3 -I -B -S code/panel.py code/receipts/panel_38_54_127_3_31.csv
python3 -I -B -S code/allowance.py
python3 -I -B -S code/finalprice.py 17 1
python3 -I -B -S code/finalprice.py 20 1
python3 -I -B -S code/residue.py
python3 -I -B -S code/escape.py
~~~

* **有限计算。** P-GRH-01 复核 P208 的 94650316 颗及越界两颗，完整 $Y(F)\le .005181480011638148$。$2^{38}$ 以下已生成 5432816255 颗，P-GRH-59 给 $q<100001$ 的 1205330439 颗 $Y\le .009257787757231802$。$2^{38}$ 后的 $q\le31,\ D<2^{54},C\le127$ 正偏差范数 $<.000118443$。
* **HEURISTIC。** Phase 0.5 的 W5 估计 .01279062，含 .00566 的双向交叉，低于 .038818519988250877。后续 429600000 次抽样，对 $2^{38}$ 后的原价含交叉估计 .00866–.00874。新算 $q\le9973$ 部分实测 .004001892，三个模型误差约 $-.21\%,-.20\%,+1.67\%$。原价与 (220) 的单位不同。稀有集中不在抽样误差界内。数据尚不支持 D 档。

## 6. 走不通的路线及原因

原价 (9) 的跨窗合并未取得所需正定性。[GRH §§2–4](GRH.md) 列出 W5 的每笔交叉，说明 P207 在 $(n,n,1),(n,1,n)$ 第一域的 GRH 下越过 P196 的大阶必要条件。它不控制例外素数的加权集中。P212 的起点和余集仍不足以处理 (2)。[SPLIT](SPLIT.md) 自行推显式公式，没有依赖未核实的外部常数。

[RESOLUTION (24)–(26)](RESOLUTION.md) 和 [OBSTRUCTION](OBSTRUCTION.md) 在 §2 的 GRH 下证明，只用已得的逐模数计数、同余位置和两轴 cyclotomic 高度，仍容许一种换底数表。它在一轮的真实平方费用大于 .10，在 $q=7,\ e=3^{20}$ 一格的 (220) 偏差大于 5.41797。此处 (24) 用 $(Dd,u,v)$ 两域，数值误差用 (3)、(23)、(201) 中各自 $(m,u,v)$ 两域。这个障碍给出了已证 GRH 估计还缺什么，未断言对原生底数 GRH 逻辑上不能给出更强结论。

## 7. 人工最该先查的三处

1. [SPLIT §§2–4](SPLIT.md) 的零点重数、Gamma 差和 [ATOMS §2](ATOMS.md) 的类误差。
2. [CAPPED §1](CAPPED.md) 同一历史下的截顶与 [RESIDUE §2](RESIDUE.md) 两次扣款的范围。
3. [MAIN §§2–4](MAIN.md) 的无限尾项和向外取整，以及 (221) 分组与真素数面板的衔接。

## 8. 唯一最好的下一步

控制 (223) 中带符号的类内和，保留固定底数的联合 Euler 系数，以 (226) 的单格集中作为必要检验。

=== RESULT CARD ===
Claim ID: P-GRH-57
Lane / sub-task / target: A / 类内偏差归约 / N-COND
Headline (one sentence): 在所列 GRH 下，任何原 (12) 的反例均推出某个非负有理检验的 (220) 失败。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): RESIDUE §§1–3，在 (221) 的 U+δ<.2 时，原新集范数 ≥.2 蕴涵存在 c,t 使 (220) 左边 >δ。特别 (218) 取 δ=.0296 可用。等价算术检验为 (224)，不是等价于 (N)。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 只使用 ALLOWANCE §1.1 所列域、(121) 的第一域 (1,1,1)、ATOMS §2 的各 (D_0 r,A_0 s,B_0 t) 两域。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §10 (12)、P-NTAIL-93，P-GRH-47–51、53–56。
Proof location (section numbers of this report): RESIDUE.md §§1–3。
Most fragile step: 在 (222) 内外候选完全不交，分母却要保留全类。按所有有限面板同一历史的 n≥1/5 导出 t，不能在单个子面板随意截顶。
Numerical checks done (what, code location, result): code/finalprice.py 17 1 给 U≤.170300889099。code/residue.py 核 12022 个形式阶对，25 个联合类，79 颗真素数，16 个有理恒等式，4 个严格截顶。
What this does NOT show: 未证 (220) 或 T。δ 也不是 W5 的原价余量。
Inputs still missing for the target: 仅 S₁₇，即 (218)、(220) 指定的算术不等式，或同一族中另一个合格实例。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 核 (220) 对局部集中障碍的敏感度，并将未收前缀移入 y_G。
=== END CARD ===
