# A303656 · GRH 条件下的 almost-all 研究

## 1. 一句话结论

**C 档（阶段性）。** 在下述 GRH 下，原 (12) 到 (N) 的证明只缺一条明确的算术不等式 [$(297)$](HITFLOW.md)；所有 top 至 $2^{38}$ 的原价已经算完，尚未从 GRH 证明无穷尾满足它。

## 2. GRH 假设原文

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

下文记作 $\mathrm{GRH}_{9,25}$。沿用 [P212](../n-tail-20261213/WEIGHTED.md)，不增加零点假设。基线为 746e4ff051208df29c8ecaf2069cc1875ced14c8。A303656、(N)、T 均为 OPEN。项目既有审阅指 AI 审阅，此处无人工核准声明。

## 3. 定理与待证算术命题

### 3.1 CONDITIONAL

在 $\mathrm{GRH}_{9,25}$ 下，若 §3.2 的 $\mathbf S_{\rm hit}$ 成立，则 [D-CRIT §10 (12)](../../wave4/rounds/R01/S1-A-D-CRIT/report.md) 在原 schedule C、同一个新旧全体历史下，对每个有限面板的新集 $V$ 有 $B_V<1/25$。因而得到 **(N)**。即对每个 $c=(c_1,c_2)\in\{0,1\}^2$、每个有限互异惰性素数集 $P$ 和所有一次选定的 $z_p\in\mathbb F_p$，有
$$
 \exists(a,b)\in\mathbb Z^2\quad\forall p\in P,\qquad
       3^{c_1}9^a+5^{c_2}25^b\ne z_p\pmod p .
$$
可取两轴周期内的非负代表。再用 P1 正向得 LP，另加 A2、V 得
$$
 E=\{n>1:n\ne u^2+v^2+3^s+5^t\ \text{对所有非负整数 }u,v,s,t\},
 \qquad \#(E\cap[2,x])=o(x).
$$
这里有一条未证的附加假设。**没有得出单独的 $\mathrm{GRH}_{9,25}\Rightarrow(N)$，也没有得出 T。**

### 3.2 唯一待证输入 $\mathbf S_{\rm hit}$

惰性素数为 $p>3,\ p\equiv3\bmod4$。记
$$
 h=\operatorname{ord}_p9,\quad g=\operatorname{ord}_p25,\quad
 D=[h,g],\quad k=D/(h,g),\quad C=(p-1)/(2D),\quad
 q=P^+(D),\quad L_p=q^{v_q(D)},\quad r=D/L_p .
$$
$\delta_q=1/4$ 对 $q\le31$，其余为 $1/2$。$I(r)=\prod_{\ell\mid r,\ \ell\ {\rm prime}}(1-\delta_\ell)^{-1}$，$\kappa_q=1/(4\delta_q(1-\delta_q))$。前缀 $P_{38}$ 取 $10^7<p\le2^{38}$。对每个整数 $n\ge38$ 和每个 $c$，取余下候选 $2^{38}<p\le2^n$。

1. 先按 [HISTORY §4.1](HISTORY.md) 的 $G^+$、(289) 及该节最后的取小，得到零和非零两套有理数 $s_{i,p},g_{i,p}$。只在 $i=0$ 检验 $(3^{c_1}5^{c_2})^D=-1\bmod p$，不符时零类型取 0。已付类型也取 0。删除范围为 [ALLOWANCE §1](ALLOWANCE.md) 和 [POWER (286)](POWER.md)。还可按 [CORRIDOR §3](CORRIDOR.md) 删去 (280) 及其有限段。以下以不做最后这项额外删除的版本为准。
2. 每颗选 $0\le\lambda_{0,p},\lambda_{1,p},\eta_p\le1,\ \lambda_{0,p}+\eta_p\le1$，分别代表投影和零线。按 [HITFLOW (295)](HITFLOW.md) 对两种类型的投影权取最大得到 $z'_p$，对剩余的一次和权取最大得到 $u_p$，另以 $v_p=g_{0,p}\eta_p$ 记零线权。写
$$
 U_{qe}=\sum_{p:q_p=q,\ e\mid r_p} I(r_p)z'_p/D_p,\qquad
 C_1=\sum_p\kappa_{q_p} I(r_p)u_p/D_p .
$$
3. $q$ 处内积用权 $\kappa_q j(e)$，$j(e)=\sum_{d\mid e}\mu(e/d)d/I(d)$。取 $P_{38}$ 的 (9) 原价 $Y_q$，以及以 [MIXED (234)](MIXED.md) 的 $\gamma$ 代替 $z'$ 的前缀投影 $v^P$。令 $y_q=\min(\sqrt{Y_q},\|v^P\|_q)$，并取
$$
 K^2=\sum_q\left(y_q^2+\|U\|_q^2+
    2\min(y_q\|U\|_q,\langle v^P,U\rangle_q)\right),\qquad K\ge0 .
$$
4. $\mathcal H_{\beta,\rho,\sigma}(v)$ 是 [HITFLOW §1.1 (292)–(294)](HITFLOW.md) 的有限有理排序。零线读模 $D$ 的 $9^A=25^B\bmod p$，$A=2x+c_1,\ B=2y+c_2$，取过点的最大权。转移只读当前块各点的这个值和后续值。本步保留历史可能使用的全部候选，包括已付项。

**命题。** 对每个上述 $n,c$，存在第 2 步的变量和 $0\le\beta<1,\ 0\le\rho,\sigma\le1$，全部为 $2^{-6n}$ 的整数倍，满足
$$
        .001642 + K + 5C_1+5\mathcal H_{\beta,\rho,\sigma}(v)
                                      <(1-\beta)/5 .                 \tag{297}
$$
这是每个有限截断上一条代数数比较，无须假设随 $n$ 一致的严格差。没有目标 $z_p$ 或未知历史的量词。更方便但较强的**充分检验**是只取两种 $\lambda=1$、其它变量全零，证明 $\|U\|\le.1021$；再一个方案是证 [HISTORY (274)、(288)](HISTORY.md) 第一行的有理参照偏差 $\le.0460$（有限网格另有 $2^{1-2n}$）。两者不要求同时成立。都不把外推当作上界。

## 4. 证明

### 4.1 从 (297) 到 (N)

取一个反例，选 $n$ 包含整个面板。在累计新集平方费用首次达到 $1/25$ 的轮 $q_*$ 停下，**保留整轮**，此前所有目标和转移不动。以 $t_\ell$ 和 $a_\ell$ 表示当前状态下新集与总坏集的本轮 Haar 比例，$n_*^2=\sum_{\ell\le q_*}\kappa_\ell\mathbb E t_\ell^2$。有 $n_*\ge1/5$，先前各轮的 $t_\ell^2$ 总价小于 $1/25$，$(a_\ell-t_\ell)^2$ 的总价小于 $16/25$，后者来自 D-CRIT §10 的旧集证书。

* [ALLOWANCE (215)](ALLOWANCE.md) 和 [POWER §1](POWER.md) 在与 $t/n_*$ 的内积中共付 $.001642$。前六行用范数，支持分配用一次和。分裂工具为 [SPLIT (3)](SPLIT.md) 的自证显式估计。次数和判别式对实际使用的奇模数按该篇 §2 核，$i$ 的扩域分别处理。具体 GRH 使用点在 ALLOWANCE §1.1 逐行列出。依次为 $(Cd,C,C)$，$([u,w],u,w)$，$(Cd,C,C),(Ad,A,1),(u_1\ell,u_1,\ell)$，$(Ad,A,1),([u,w],u,w),([qd,u,w],u,w)$，$([u,v],u,v)$ 以及相应交换后两参数的两域；大素数加权和用 $(1,1,1)$ 第一域 $\zeta_{\mathbb Q}$ 的 RH。这里的约数变量各取被引用行中的范围。(286) 重用最后这笔两域的估计，加入一个由真实混合幂的整数高度支付的项。例如在 $j\ge2^{262}, C\le D,\ q\ge D^{.931}$ 已付非零类型。新增 (298) 仅用确定性算术。
* 在每个新点上，对真实命中类型按 (295) 分配。由 [CAPPED (184)](CAPPED.md)、[MIXED (234)](MIXED.md) 和 [HITFLOW §2.2](HITFLOW.md)，前缀与投影项合计的实际范数至多 $K$，一次和项乘 $t_\ell\le1$ 后至多 $C_1$。低位共同模数通过条件投影计算，未假定适应后测度上各素数独立。
* 对留下的零类型，若新点命中，其剩余份额被同一点零线的最大权 $H_\ell$ 覆盖。设 $E_\ell$ 是本轮新坏集。则 (291) 的 $Z=\sum_{\ell\le q_*}\kappa_\ell\mathbb E[t_\ell\int\mathbf1_{E_\ell} H_\ell]$ 支付这笔贡献。真实转移的总坏点集包含 $E_\ell$，在 (292) 取实际点数和集合，再从停止轮向前迭代，即 $Z\le\beta n_*^2+\mathcal H_{\beta,\rho,\sigma}$。排序最大值的证明见 (294)。

把新集并集比例与自身作内积，得到
$$
 (1-\beta)n_*^2\le n_*(.001642+K)+C_1+\mathcal H_{\beta,\rho,\sigma}.
$$
除以 $n_*$ 并用 $1/n_*\le5$，与 (297) 矛盾。因此每个有限面板都有 $B_V<.04$。由 D-CRIT (12) 和 (3)，总坏质量 $<(.8+.2)^2=1$，存在共同避点。简化检验只需 $.001642+\sqrt{.009264327851967869}+.1021<.2$。模型参照检验与 (297) 的比较见 HITFLOW §2.2。

### 4.2 后续蕴涵的精确范围

采用 Wave 3 b8c83cdd85da440eb3ee5064b83f94a16f4ab3fa 的 [W 模型](../../wave3/W/A303656-Wave3.tex)。在 $\widehat{\mathbb Z}$ 上取独立 Haar 变量 $\alpha,\beta,U_0,V_0$，令 $T_b(\gamma)$ 在 $p\ne b$ 的 $p^k$ 坐标为 $b^{\gamma\bmod\operatorname{ord}_{p^k} b}$，在 $b$ 坐标为 0。令 $\rho$ 为 $T_3(\alpha)+T_5(\beta)+U_0^2+V_0^2$ 的分布，$f_m(a)=\pi m\rho(a+m\widehat{\mathbb Z}),\ f_\infty=\pi\,d\rho/dH$，$H$ 为 Haar 概率。所有素数共用这两个指数。

* [P1 正向](../../wave3/R4/card.md) 说一次有限零 $f_m(a)=0$ 导致某个未被 2、3 杀死的 parity 上有惰性覆盖，与 (N) 矛盾，故 $\forall m\ge1,\forall a\bmod m,\ f_m(a)>0$，即 LP。
* [A2](../../wave3/R2/card.md) 为 $\{f_\infty=0\}=\bigcup_{m\ge1}\{f_m=0\}$ Haar-a.e.，故 LP 推 $H(f_\infty=0)=0$。引用范围包括原审阅对 smooth orders 文献范围的修正。
* [V](../../wave3/R1/card.md) 给 $\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le H(f_\infty=0)$。由此每个充分大二进区间的比例可任意小。对 $[2,x]$ 逐次对半求和，剩下固定长度的首段除以 $x$ 趋零，得到所述密度。

这里把这三条作为给定输入，见 [dossier §1.2](../../wave4/_seed/01_PROBLEM_DOSSIER.md)。不使用单一 parity 上的反向命题。

## 5. 数值与重放命令

从仓库根运行，15 项 PASS。

~~~sh
python3 -I -B -S analysis/wave4/tools/test_fibrekit.py
~~~

其余命令均从本报告目录运行。完整生成、散列、依赖和核验顺序见 [GRH §§5–10](GRH.md)、[BRIDGE §§1–8](BRIDGE.md)、[COMPLETE](COMPLETE.md)、[CORRIDOR](CORRIDOR.md) 和 [HISTORY §4.3](HISTORY.md)。只读命中行不能验证未遗漏。使用已有收据的部分复核如下。

~~~sh
python3 -I -B -S code/split.py
python3 -I -B -S code/allowance.py
python3 -I -B -S code/power.py
python3 -I -B -S code/progress.py 35
python3 -I -B -S code/bill.py 128 code/receipts
python3 -I -B -S code/chrono.py
python3 -I -B -S code/complete.py code/receipts/complete_*.csv
python3 -I -B -S code/corridor.py full
python3 -I -B -S code/orderprice.py suite 35 3
python3 -I -B -S code/hitflow.py
python3 -I -B -S code/measured.py report code/receipts/measured_222712_40000_16_*.csv
~~~

|项目|结果|状态|
|---|---|---|
|P211 的 $F$，含两颗越界素数|$Y(F)\le.005181480011638148$|[P-GRH-01](GRH.md) · FINITE COMPUTATION|
|全部 $10^7<p\le2^{38}$|5432816255 颗，285236105247603 个有序项，$Y\le.009264327851967869$|[P-GRH-84](BRIDGE.md) · FINITE COMPUTATION|
|新增段 $L$，双向交叉一并计算|$2Y(F,L)+Y(L)\le.004082847840329694$，P211 的充分余额为 $.034735672147921183$|[P-GRH-84](BRIDGE.md) · FINITE COMPUTATION|
|$p>2^{38}$ 以后的两个小 top 范围|六段含复用共 61766 颗，$q\le7$ 接到 $2^{52}$，$q=11,13$ 接到 $2^{48}$|[P-GRH-89](CORRIDOR.md) · FINITE COMPUTATION|
|当前命中与转移的共同排序|1392 个固定数量组合，144 个面板与停止轮组合，均通过|[P-GRH-88](HITFLOW.md) 的局部核验|

**HEURISTIC。** Phase 0.5 的 W5 估计 .01279062，交叉约 .00566。更新后的 429600000 次抽取给 $2^{38}$ 以后原价含交叉约 .00866–.00874（$q\le10^8$）。三列对新算增量的相对差约 $-.2271\%,-.2126\%,+1.5740\%$。按最大实际端点落窗，第 31–37 窗总增量下降，但 $q\ge1009$ 的两个大组均上升。另 82560000 次抽取在 $D<2^{300},C\le4095,q\le10^8$ 用真阶给出投影范数约 .0698；$\|A-.996B\|$ 约 .00868。在 $C>511$ 只命中 43 次。不同核、正部和参考的数值不能相互代替。未见足以转 D 档的外推证据，也没有对稀有大 $C$ 集中的可靠排除。

## 6. 走不通的路线及原因

1. [GRH §§2–4](GRH.md) 列出 W5 每笔交叉。P207 在第一族 $(d,d,1),(d,1,d)$ 对应奇数分母的 Dedekind zeta GRH 下直接越过 P196 的大阶必要条件。例外素数仍可能在同一低位方向和多个 top 集中。P212 从 $j_0=2^{10017}$ 起只付长轴的内部项。原 (9) 也没有已证的跨窗正定性。
2. [SPECTRUM (227)–(231)](SPECTRUM.md) 对 $(M,u,v)$ 两域的零点使用 GRH，取高度 $256\lceil\log_2(2M+1)\rceil$ 可把单候选分裂指示恢复到可取整。需要带符号的联合零点和控制，逐域绝对值的平方根误差无法支持这个精度。[OBSTRUCTION (226)](OBSTRUCTION.md) 给出了较早条件的单格压力测试。
3. [REPEATED (275)–(276)](REPEATED.md) 给出严格的方法限制。仅在改动前的真实域使用 §2 假设，方向计数通过 [SUBFIELD §1.4](SUBFIELD.md) 使用 $(Dd,u,u)$ 的两族，$u\mid D$；选取辅助素数用 $(1,1,1)$ 两域。把稀少位置的底数同时升至依赖 $p$ 的幂后，保留 (255)、(256)、混合整数高度 (261)、联合次数界 (275) 和右半平面全部形式零极点，却能使原核对一组固定零目标的平方费用大于 $.13F$，其中 $F$ 可任意大。故仅靠这些信息不能推出 (297)。形式改动不能保留原函数方程与带符号显式公式。**未证明 GRH 对真实的 9、25 在逻辑上不蕴涵 (297)。** 这是上述已证推论的局限。

## 7. 人工最该先查的三处

1. [SPLIT §§2–4](SPLIT.md) 的两域零点重数和显式误差，以及 [POWER §1](POWER.md) 在同一分裂矩中增加混合高度的余量。
2. [HITFLOW §§1–2](HITFLOW.md) 对新旧坏集、同一真实历史、停止轮和零类型重合的处理，尤其是 (290)、(293)、(295)。
3. [BRIDGE §8](BRIDGE.md) 对两个越界标签和有序交叉项的记账，以及 [REPEATED §§2–4](REPEATED.md) 的形式表究竟保留了哪些信息。

## 8. 唯一最好的下一步

约束未付零线在真实底数下的联合重数，保留不同 $D$ 在同一低位方向的关联。优先检验 (277) 那类同时共享多个低位、却分散在不同 top 的簇。检验需要使用改底数时确实被破坏的算术恒等式。

=== RESULT CARD ===
Claim ID: P-GRH-88
Lane / sub-task / target: A / 原核的当前命中与后续历史 / N-COND
Headline (one sentence): 当前的坏点同时限制零线贡献与下一步偏置，(297) 不再需要模型参照。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): (290)–(294) 不需 GRH。(297) 蕴涵原 (12) 全体历史的新集平方价 <.04，进而给 (N)。P-GRH-86 第一行假设 (274) 蕴涵 (297)。候选的 (295) 全投影范数 ≤.1021 是另一充分输入。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 另需对每个整数 $n\ge38$、$c\in\{0,1\}^2$，存在 (295) 三份变量、$0\le\beta<1$ 与 $0\le\rho,\sigma\le1$，均在 $2^{-6n}$ 网格，满足 $.001642+K+5C_1+5\mathcal H_{\beta,\rho,\sigma}((v_p)_p)<(1-\beta)/5$，定义见 HITFLOW §§1.1、2.1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §§2–4、10，P-GRH-47、55、65、77–80、84–86。
Proof location (section numbers of this report): HITFLOW.md §§1–2。
Most fragile step: 本轮的乘子为新集比例，转移用新旧并集，(290) 两份罚项在停止轮前终止。
Numerical checks done (what, code location, result): code/hitflow.py 核 1392 组数量，144 个停止实例，3366 个一次和分配及表中常数。
What this does NOT show: 模型吻合不能替代 (297)。形式表的原历史超支仍在。
Inputs still missing for the target: 在真实大阶和大 C 上验证 (297)。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用真前缀实算的全投影增量核对 (297) 的首个非空实例。
=== END CARD ===
