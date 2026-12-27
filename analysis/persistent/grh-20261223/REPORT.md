# A303656 · GRH 条件下的 almost-all 研究

## 1. 一句话结论

**C 档（阶段性）。** 在下述 GRH 下，原 (12) 到 (N) 只缺 [算术命题 (336)](BLEND.md)，(12) 全前缀已核到 $2^{40}$，其后余项范数与截顶费用合计不超过 $.16022659$ 就足够。

## 2. GRH 假设原文

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

下文记作 $\mathrm{GRH}_{9,25}$。沿用 [P212](../n-tail-20261213/WEIGHTED.md)，不增加零点假设。基线为 746e4ff051208df29c8ecaf2069cc1875ced14c8。A303656、(N)、T 均为 OPEN。项目既有审阅指 AI 审阅，此处无人工核准声明。

## 3. 定理与待证算术命题

### 3.1 CONDITIONAL

在 $\mathrm{GRH}_{9,25}$ 下，若 §3.2 的 $\mathbf S_{\rm GRH}(\mathbf t)$ 成立，则 [D-CRIT §10 (12)](../../wave4/rounds/R01/S1-A-D-CRIT/report.md) 在原 schedule C、同一个新旧全体历史下，对每个有限面板的新集 $V$ 有 $B_V<1/25$。因而得到 **(N)**。即对每个 $c=(c_1,c_2)\in\{0,1\}^2$、每个有限互异惰性素数集 $P$ 和所有一次选定的 $z_p\in\mathbb F_p$，有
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

### 3.2 唯一待证输入 $\mathbf S_{\rm GRH}(\mathbf t)$

精确定义见 [BLEND §1 (334)–(336)](BLEND.md)。固定 $c=c_1c_2$，惰性素数为 $p>3,\ p\equiv3\bmod4$。对每个整数 $n\ge39$ 取全部 $2^{39}<p\le2^n$，写
$$
 h=\operatorname{ord}_p9,\quad g=\operatorname{ord}_p25,\quad
 D=[h,g],\quad k=D/(h,g),\quad C=(p-1)/(2D),\quad
 q=P^+(D),\quad r=D/q^{v_q(D)} .
$$
$\delta_q=1/4$ 对 $q\le31$，其余为 $1/2$。$I(r)=\prod_{\ell\mid r,\ \ell\ {\rm prime}}(1-\delta_\ell)^{-1}$，$\kappa_q=1/(4\delta_q(1-\delta_q))$。

1. 对每颗按 [BLEND §1](BLEND.md) 的三组删除规则，允许再选 [KERNELPRICE (463)–(464)](KERNELPRICE.md)、[RATIOPRICE (473)](RATIOPRICE.md)、[ANGLEMEAN (486)–(488)](ANGLEMEAN.md)、[ALIGN (500)](ALIGN.md)、[TOPPOWER (527)–(528)](TOPPOWER.md)、[POWERSTRIP (681)](POWERSTRIP.md)、[RADICAL (690)、(694)](RADICAL.md)、[TWOINDICES (542)](TWOINDICES.md)、[LAYERSHAPE (598)](LAYERSHAPE.md)、[ORDERLOAD (727)](ORDERLOAD.md) 和 [TOPLINES §§1–7](TOPLINES.md) 的额外删除，得到尚未付款的零型、非零型标志 $\chi_{0p},\chi_{1p}$。零型还要求 $(3^{c_1}5^{c_2})^D=-1\bmod p$。只需看素数和实际阶。每种类型选一个有理数 $0\le u_{ip}\le\chi_{ip}$。
2. 按 (334)–(335) 算逐颗投影系数、一次和 $L$ 和每轮共同低位投影平方价 $G_q$。按 [SPREAD (325)](SPREAD.md) 算均值平方价 $M_{0q}$、非零条件方差价格 $B_{0q}$ 和零方向平方价 $Z_q$。方向由每个 $1<e\mid r$ 上 $9^{(D/e)x}=25^{(D/e)y}\bmod p$ 的原始解在同时乘单位下的类给出。将 $Z_q$ 的 $H(e)$ 换成 $j(e)$ 得 $Z'_q$。
3. **命题**要求对每个 $n,c$ 存在第 1 步的份额，满足
$$
     5L+\sqrt{\sum_q\min\{G_q,M_{0q}+Z'_q+2\sqrt{Z_qB_{0q}}+B_{0q}\}}
                  \ \le t_c,\qquad
     (t_{00},t_{01},t_{10},t_{11})=(.1829,.1700,.1608,.1647).
$$

也可用 [FRONT §3 (550a)](FRONT.md) 的分组。这时 $2^{39}$ 后可取 $(.18294743,.17002402,.16081570,.16474833)$。若用较大的已核前缀，则把此处的 $n\ge39,\ 2^{39}<p\le 2^n$ 一并改为 $n\ge40,\ 2^{40}<p\le 2^n$，对应的 $\mathbf t=(.18225432,.16881013,.15945688,.16350438)$。每个 parity 可独立选一个端点及其额度。

若以 [TOPPAIR §5.2](TOPPAIR.md) 重算前两片，$2^{39}$ 后可改取 $(.18294743,.17002405,.16081616,.16474871)$，$2^{40}$ 后可改取 $(.18225432,.16881016,.15945733,.16350474)$。此外可以在 (336) 的逐轮最小值中加入 (775) 和 (782) 的值，按同一个 $u$ 与同一轮计算。原始版本不需要这些选项。[POLAR §§6.3–6.4](POLAR.md) 再改低位方向的估价后，$2^{39}$ 后可取 $(.18294743,.17007133,.16098999,.16489128)$，$2^{40}$ 后可取 $(.18225432,.16891195,.15979541,.16377369)$。[SIGNENERGY §6](SIGNENERGY.md) 以 (797) 改第 2 片后，$2^{39}$ 后可取 $(.18335058,.17032904,.16121952,.16514245)$，$2^{40}$ 后可取 $(.18264101,.16910059,.15984003,.16388033)$。再改第 3 片，$2^{39}$ 后可取 $(.18368201,.17062457,.16161700,.16551462)$，$2^{40}$ 后可取 $(.18295943,.16938589,.16022659,.16424194)$。

其中不含目标或实际历史变量。在原 $2^{39}$ 截断取 $u=\chi$ 且 $\sum_q G_q\le .1608^2$ 是更强的充分条件。比较早的 [HITFLOW (297)](HITFLOW.md) 版本使用较小前缀，允许对零线重合与历史变化做有限排序，仍为另一独立充分条件。

另可在 §3.2 的 $G_q$ 位置代入 [AXISCUT (612)–(614)](AXISCUT.md)。不改变任何付款或零点假设。令 $S_p(e)=\min\{(D/h,D/e),(D/g,D/e)\}$，则单颗在两轴模 $d$ 投影后的条件比例至多为 $d S_p(e)/D$（$e\mid d\mid r$）。把该上界与 (334) 的二阶矩同时送进 $j(e)$ 的积分，公共参数取 1 时不会增加费用。该文 (608) 给原 T 另一条正半定上界，逐项不超过 (W1)。

[TWIN (343)](TWIN.md) 还给出只用第一族奇模数 $(M,u,u),\ u\mid M$ 的另一充分条件。对每个 $N=2M+1$ 用次数 $M\varphi(M)$ 的单混合根域的零点，把准确阶和方向指示写成两个方向差的乘积，完整投影范数误差 $<2^{-172}$。只需 (341) 的范数 $\le .1627$。这是绕开解析预删的备选输入，并不要求同时证明两条。

## 4. 证明

### 4.1 从 (336) 到 (N)

取使累计新集平方费用首次达到 $1/25$ 的轮，保留这一整轮和此前全部选择。以 $t$ 表示每轮新集坏点占比，$\nu^2=\sum_q\kappa_q\mathbb E t_q^2\ge1/25$，期望用新旧全体历史。于是 $f=t/\nu$ 范数为 1 且 $0\le f\le5$。取 $n$ 包含整个有限面板。逐点选一颗新坏点的见证，把 $\nu=\langle f,t\rangle$ 分项计费。

* $10^7<p\le2^{39}$ 的前缀已实算。[SELECTOR (314)](SELECTOR.md) 对 $q\le31$ 用固定选型，[ORIENT (317)](ORIENT.md) 对 $37\le q\le100000$ 保留共同分母上的方向，余下用 [GRAM (299)](GRAM.md)。逐轮正交相加，四种 parity 中最大平方价为 $.001387453491079992$。这里用的是原 (12) 上界，不能从 W5 扣除这笔费用。
* [TOPPAIR (773)–(782)](TOPPAIR.md) 把命中点分给见证素数。用两份独立的终止轮 Haar 坐标表示给定低位后的加权并集平方。每个异对只收超过自身两对角最大值的正部。对两颗零型可把它写成原低位乘积乘 (780) 的两个因子，分别由真实终止方向交集和份额给定。高位重叠先扣，余下非负函数再用 (4)。也可逐行删去若干方向后解一个二次式。两种方式都无 GRH 使用点。
* [SIGNENERGY (791)–(799)](SIGNENERGY.md) 给出非零目标必要的三个相对符号条件。互异点对由差唯一确定，在共同子群上按三列的置换精确计数，得到 (793) 及全平方群的精确谱 (795)。在任意两轴上按频率阶 $e$ 展开，实核的正部仍可按一个坐标取负的 involution 减半，给出 (797)。在 (316) 右端可取这份新上界，接着用下项。
* [POLAR (783)–(790)](POLAR.md) 把 (317) 的每个非零方向上界和可能的零方向作为同一颗的两个选择。在非负单位球上先对每颗选较大者，用两段弦或三段弦上界。两段时只须最大的四个方向组，再对 $Q=q$ 一组同权零型取终止轮交集折扣，非零型每个方向只用 $\varphi(e)$ 个频率。对 $37\le q\le97$，$2^{40}$ 前缀 10 类本片的方向平方价从 $.000231350327424191$ 降为 $.000218812373771220$。
* 对更大 $p$ 的已付类型，[UNIONBANDS (301)](UNIONBANDS.md) 用六个 top 组连同前缀计费。含 [ALLOWANCE §1](ALLOWANCE.md)、[POWER (286)](POWER.md)、[CORRIDOR (298)](CORRIDOR.md)，再加 [QUARTER §1](QUARTER.md)（零目标从第 $2^{23}$ 窗起另可并入 (460)，费用不变）、[INDEXSCALE (320)](INDEXSCALE.md)。按 [BLEND §§2–3](BLEND.md) 的 (337)，共同上界按 $00,01,10,11$ 顺序为
$$
    .017019618202220,\quad .029932761711857,\quad
    .039138074954742,\quad .035206530536845 .
$$
  本项的 GRH 使用如下。分裂工具为自证的 [SPLIT (3)](SPLIT.md)。逐笔范围见 BLEND §2 及所引各行。用两族 $(Cd,C,C),(m,u,w),(Ad,A,1),(u_1\ell,u_1,\ell),([qd,u,w],u,w),(\ell d,\ell,1),(u,u,1)$ 和互换后两个根指数的域，$m=[u,w]$。大素数和用 $(1,1,1)$ 第一域的 RH。没有对方向的独立性加假设。

[PAIRS (720)–(724)](PAIRS.md) 先固定三个平移的交集，在大类上加第五对，按第四移位的条件方差计数。对 $\log\log X\ge180$ 的非零目标，同一份 (51) 现可处理 $X^{.22}\le A\le X^{205/814-2s/15-\epsilon}$，右端指数至少 $.251279$，$s,\epsilon$ 见 [PRICE (49)](PRICE.md)。没有另加 GRH，所用为 $m=[u,v],u\mid A,v\mid B$ 的上述两族和两个顺序。加 (215) 其余行后，该区间可以从 $A=1$ 起算。

还可把上述 (320) 的两个额度同时扩张为 [INDEXSCALE (451)–(452)](INDEXSCALE.md)，费用仍为 $.000000703$，已含在 (337) 的 $a$ 中。把 $w\mid M/[u,v]$ 与两指标的分裂条件合用，分别在 $([u,v]w,u,v)$ 的两族上调 (3)。$j\ge 2^{64}$、$P^+(D)\le j$ 时对 $C$ 的素因子没有限制，零型可到 $C\le X^{.4659}$，任意非零型可到 $C\le X^{.3525}$，此处 $X=2^j$。若两边都只含至 $j$ 的素因子，分别升到 $.8867,.8301$ 次幂。这是在 (336) 中可进一步删掉的范围。

按同篇 [§6 (455)–(459)](INDEXSCALE.md)，用八个固定光滑上限及逐素数幂乘积，可在较早的窗做以下删除。只要 $q\le97,j\ge256$，零型可付至 $C\le X^{.2586}$，任意非零型至 $C\le X^{.0903}$。在 $j\ge512$ 时分别至 $.3596,.2214$ 次幂；若再有 $P^+(C)\le97$ 可到 $.5875,.3732$ 次幂。上述几行的新增项只按 $(C,D)$ 计数。另在 $j\ge4096$，仅限制 $P^+(C)\le99991$，零型可付至 $X^{.2734}$，使用 $(u,u,u)$ 的两族 GRH 及 (300)、(215)。不额外收费。
* 尚未支付的实际类型用 $1-u_{ip}$ 份额与 $f\le5$ 配对，按 D-CRIT (4) 付至多 $5L$。另 $u_{ip}$ 份额的本轮平方价由 [CAPPED (184)](CAPPED.md) 和 [SPREAD §1.2](SPREAD.md) 给出两个上界。各用相同历史，均保留全部同轮有序项，故可逐轮取小并与 $f$ 作 Cauchy。只在非负乘积转入 Haar 后分离均值。合计得到 (336) 左边。

(337) 上界加对应的 $t_c$ 后距 $.2$ 至少还差 $.000061925045258$。[KERNELPRICE §§1–4](KERNELPRICE.md) 对同一阶的实际指标用不同正奇数之和至少为个数的平方，按素数幂分解 (46)，将跨窗项一次计入。在 (463) 对两族 $(C,C,C)$、$([u,v]w,u,v)$ 及第一族 $(1,1,1)$ 的 GRH 下支付 $.000048$ 的范数；在 (464) 以两轴整除支付 $.00000477$ 的内积。总价至多 $.199990844954742$。例如 $q\ge D^{.9}$ 的两型从第 96 窗起到 $C\le X^{.1734}$，第 512 窗起到 $C\le X^{.3148}$。这里 $X=2^{\lfloor\lg p\rfloor}$。

再用 [RATIOPRICE §§1–3](RATIOPRICE.md) 的固定阶比计数 P-NTAIL-360，(473) 在 (465) 的第一族 $(1,1,1)$ 假设下另付 $.0000011$，总价至多 $.199991944954742$。例如 $D\ge2^{512}$ 时，非零目标的 $q\ge D^{.937284}$ 部分不用限制 $C$，$h=g=D$ 时只须 $q\ge D^{.838876}$。显式 $L(\epsilon)$ 以后，指数分别可用 $5/6+\epsilon$ 和 $2/3+\epsilon$。上述新增规则只加入 (336) 主版本，其它计费未单独说明时沿用原表。此处额外删除须与份额同时存在，不能把 (473) 单独通过的组一概取并。

在这两笔原价内，[TOPPOWER §§1–4](TOPPOWER.md) 对不同 top 幂按 (527) 分配一次质量，把 (463)、(473) 的右侧换成 $\widehat Q$，另对指定组按 (528) 核对同阶人数。使用的零点假设与前两段相同。$Q=q^{v_q(D)}$ 时，$\lg D\ge512$ 的非零型可不限制 $C$ 的充分范围包括 $Q\ge D^{.963238}$，$h=g=D$ 时包括 $Q\ge D^{.880693}$。在 (536) 的显式下端后分别可换成 $16/19+\epsilon,\ 2/3+\epsilon$，排除 $v_q(D)=2$ 时第一项可降至 $5/6+\epsilon$。命令为 python3 -I -B -S code/toppower.py，真值样本另见该文 §6。

对零型还可用 [ANGLEMEAN (478)](ANGLEMEAN.md) 的方向平均。取奇数 $u\mid C$，把 $M/u$ 的小素数幂整段投影到低位。给定一个低位点，穿过它的方向可由一个子群作上界。对 §3 的 $m=uef[a,b]$、$v\mid ue$ 只用两族 $(m,v,v)$，正权筛除遗漏的小因子，再对原历史的点积分，得到含 $1/\log X$ 的上界。由此 (486)、(488) 和另用两族 $(u,u,u)$ 的 (487) 在相同 $t_c$ 下再付 $.00000141$，总价至多 $.199993354954742$。同时 (462) 第一项可换成 (487) 的 $W_p^*$。例如 $j\ge2^{64}$，$C\le X^{.296329}$ 的未付零型只剩 (491) 的 I 或 II 中 $b$ 为素数的情形；$C\le X^{.303356}$ 时 II 允许两个素因子。这里 $b$ 为 $C$ 不小于平方根的最小约数。两类都不保证空。

[ALIGN (498)–(506)](ALIGN.md) 只在两个 $(uw,u,u)$、$(u,u,u)$ 和 $(uqe,u,u)$ 域上使用 (3)。小 top 和约数多的情况按完整小素数幂及迟到截点付款。小分母按整除计数，大分母按同一阶同一方向的重数乘以跨阶调和和。额外付款小于 $2^{-110}$，合计上界 $.199993354954743$。因此 $j\ge2^{64},\ C\le X^{.296329}$ 的 (491) 分支 I 还须满足 (509)，存在 $e\mid r,\ e>X^{.047}$，同一阶在同一方向的重数大于 $(q^{v_q(D)})^{63/64}$。

[TWOINDICES §§1–3](TWOINDICES.md) 另付小于 $2^{-22}$，合计上界 $.199993593373323$。在整窗 $j\ge2048$ 上按双指标、同一 top 幂及 $(h,g)$ 的共同低位计算 (542)。只用两族 $(m,u,v)$、$(b,u,v)$、$(d,d,1)$、$(d,1,d)$ 的 (3)。采用 (544)、(550) 的全部自动删除后，每窗除 (546) 中至多 $10X^{.9}$ 个例外素数之外，未付者只能是 (548) 中两个不同 $>X^{.4}$ 的素因子分居两指标，且非零表示数超过 (549)。人数界本身不能支付例外费用。

[ARITHROW (615)–(621)](ARITHROW.md) 在相同 (543) 预算内将 (544) 改为 (617)。按同一 $Q$ 内实际共同约数计算 (618) 的行和。只在 (545) 使用两族 $(m,u,v)$ 的分裂估计。$C\ge X^{.2},\ j\ge2048$ 时，行和右端可乘 $.132344231$，$j\ge65536$ 可乘 $.005684487$。这些系数只用于 (542)，不对其余组的范数作相同折扣。

在 (548) 的 $b=1$ 子表上，[HARDY (578)–(579)](HARDY.md) 给出双向检验。把每颗在该 parity 的最大表示数除以 $qt$，按 top 相加得 $M_q$。若 (12) 成立，必须有 $\|M\|_2<.201$。反向可以从 §3.2 单独取出这些素数，在左端另加 $\|M\|_2+2^{-167}$。这一步不需要 GRH，也没有得出该范数的算术上界。

对全部 (548)，[TWOLEVEL (587)–(588)](TWOLEVEL.md) 给另一种可选付款。只对两轴中小于 $t$ 的周期计共同因子，保留每颗最大表示数，按 (587) 计算 $P$。可在 §3.2 中另付 $P+P^{\rm near}+2^{-80}$，其中 $P^{\rm near}$ 只取 $2048\le j<2^{24}$。证明用同一个 $t$ 块上的二阶矩与较小位的十四阶矩，不用 GRH。上式与 (579) 不能在同一颗上重复抵扣。

[ORDERLOAD (725)–(731)](ORDERLOAD.md) 在各个分母上择用同阶重数或跨阶总量，删掉一颗后重算，可与 (606) 合用。两型合计新增范数 $<.00000000654$，仍在 $2^{-22}$ 内，只在 (545) 用 $(m,u,v)$ 的两族。零型可先合并同阶同完整方向。在 $j\ge2^{128}$、$X^{.326}<C\le4X^{.326}$ 为素数、$Q\ge X^{.1739}$ 的单独一表上删到底，若仍有零型，它在同窗同阶要有超过 $X^{.010071}$ 条不同的完整方向。

[TOPLINES (758)–(772)](TOPLINES.md) 按混合阶 $D/\operatorname{ord}_p(9^u25^v)$ 约束命中点的直线，同一轮、同一低位素因子用公共的方向表。特别地，所有 $q\mid k,\ k\ge2^{1889}$ 或 $q^{v_q(k)}>2^{88}$ 的零型都可删。对 (768) 的临界常数，取原新集首次越线，严格在此前的全历史平方费用之和小于 1。先分离早到达的路径，其余路径在乘积较大时改用略小的指数，见 (770)–(772)。全部增加的范数小于 $2^{-39}$，连上段仍低于 $2^{-22}-.000000003426$。这些新估计不需要任何 GRH。

以 (587) 和每个小因子组合的分裂界相配，可在 (543) 的总额内再删 [LAYERSHAPE (598)](LAYERSHAPE.md) 的八种类型。用两族 $(b,u,v)$ 和第一族 $(1,1,1)$。若 $800\cdot2^i\le\log_2q<1600\cdot2^i$，则 $b=1$ 的未付者须有 $R>2^{-22+7i/8}\sqrt q$。对 $b$ 为素数幂者，须有 $R>2^{-36+3i/8}\sqrt{q[b/u,b/v]}$。由 (606)，这不占用 (550a) 以外的余额。

改用 (550a) 的各行时，以实际平方价在前缀片和六个组的交集上分配。每片的平方上界只乘一个最大系数。这样在 $2^{40}$ 端点，10 类的前缀及已付价合计至多 $.040543113064517$。其它三类及 $2^{39}$ 的完整数字见 [FRONT §3](FRONT.md)，已把上述额外付款全部计入。后续 GRH 的使用不因端点变化增加。

每行加对应的 $t_c$ 和新增费用后严格小于 $.2$，与 $\nu\ge1/5$ 矛盾。旧集平方费用由 [D-CRIT §10](../../wave4/rounds/R01/S1-A-D-CRIT/report.md) 小于 $16/25$，于是 (12) 和 (3) 给总坏质量 $<(.8+.2)^2=1$，存在共同避点。

(336) 还可放宽。按 [FIRSTFACTORS (389)](FIRSTFACTORS.md) 在三组删除后对 $D>\exp(X^4)$ 再抽取份额，只用余量检验 (336)。这里 $X\ge\exp(\exp(10000))$，逐阶加权份额总和至多 $\exp\sqrt{t(\log t+\log\log t-2-\log2)_+/2}$，$t=\log D$，零型权 1，非零型权 $D/\max(h,g)$。由 (380) 与同一 $f$ 的内积至多再付 $2/X^4$，合计仍严格小于 $1/5$。关键在只对较早的低位因子改用真实核的累计预算，并为两对标签各保留一份独立的未来平均。这一步不增加零点假设，也未断言真实重数都满足该界。

[AVERAGECAP (633)–(643)](AVERAGECAP.md) 放宽逐阶要求。另取一个不重叠份额，令 $F(D)$ 是上段的指数函数。在相同 $X$ 下，$h=g$ 的这一份只要各阶总份额 $A_D$ 满足 $\sum_D\kappa_q A_D^2/(DF(D))\le1$，就可再付范数 $2X^{-4/3}$ 以内。对任意 $h,g$，用 (633) 的两种权 $A_D,B_D$ 把分子换成 $A_D B_D$。证明是 (638) 每阶选一次或二次上界，再用 (639) 同时控制多个期望的乘积。只对一个期望的变化作平方估计，故先前的公因子只出现一次。(634) 还给要求的矩次数趋于 1 的版本，不额外使用零点假设。该文 §7 估计 $C\ge33$ 子表的这个和约为 $.00042125$，只作有限示数。没有把这个量外推成证明。

对 $c=10$，[ROTATION §3.1](ROTATION.md) 用同一枚硬币为整张表选输入轴，在 $C=1,k\le31$ 且满足 (425) 的每颗上同时预留至少 $16/31$ 的非零份额。按该文 §1 所列 EIGHT、TWOMARKS 的原 GRH，$J=46$ 若有 $R'\le.0006$ 则三个首轮分支最大上界为 $.039971223965538$。原先 $R'=0$ 的上界仍达 $.040573666031029$。只计一次 (425) 的预算，$J$ 仍是共同阶下限。

[POWERSTRIP §§1–4](POWERSTRIP.md) 保留 $Q=q^a$ 在真实共同阶中的整除性，只沿 (529) 使用第一族 $(1,1,1)$ 的 RH。在 (683) 的显式下端后，若 $a\ge6$ 且 $Q\ge D^{4/5+\epsilon}$，或者 $a\ge16$ 且 $Q\ge D^{96/125+\epsilon}$，不限制 $C$ 即可移出全部非零型。$a=2$ 另按两轴是否都含 $q^2$ 分开，(680) 给出高重数和非零表示数同时很大的必要条件。额外范数小于 $2^{-34}$，(529) 后的 $.0000011$ 总价不变。该法要求 $a\ge2$，与 §6 第 7 点的一次 top 不冲突。逐项重放见该文 §5。

[RADICAL (690)–(705)](RADICAL.md) 在同一 $.0000011$ 内再按素因子计费。只在 (529) 用第一族 $(1,1,1)$ 的 RH。令 $\operatorname{rad}(d)$ 为不同素因子乘积，在 (703) 下端后，一轴缺少 $q$ 时零型、非零型分别只须 $Q\ge D^{1/2+\epsilon},D^{2/3+\epsilon}$。若 $a=1,q\mid(h,g),\operatorname{rad}(k)\le\sqrt r$，非零型只须 $Q\ge D^{7/9+\epsilon}$。若 $a\ge2,\operatorname{rad}(r)\le\sqrt r$，同一类对任意阶比只须 $Q\ge D^{13/16+\epsilon}$。一般齐全的零型仍未付清。数值与整数复核见该文 §5。

[CAPRANGE (644)–(651)](CAPRANGE.md) 对同一并集直接作 Hölder 插值，(634) 的系数 2 可省。只用第一族 $(1,1,1)$ 的 RH 放大低位 Euler 乘积，得到从 $D\ge2^{1024}$ 每阶可以抽一单位，全部平方价 $\le2^{-65}$。单位用 $L_p$ 即 (633) 的低位二阶范数上界，零型用 1。还可用 §6 的六类不重叠份额，三次矩、二次矩按 (651) 计，方向分散按 (647) 计，范数一共加 $.0000000028$ 以内。实际采用时只对扣掉这些份额后的余额验 (336)。只要使用的 (550a) 表价与 $t_c$ 相加离 $.2$ 至少有 $.00000000488$ 余量就可并用；到 $2^{40}$ 的八行均满足。核算见 python3 -I -B -S code/caprange.py 及 code/capcheck.py。

另一项可选付款 [ADAPT (390)–(402)](ADAPT.md) 用 (373) 的先前预算。$q>5000000$，设任意 $d\mid r_p$ 上、固定两个指数模 $d$ 后的 Haar 比例至多 $c_p d/D_p$。每轮每阶的加权份额不超过 $A$ 时，该轮的平方价至多 $290 A^2(\log q)^3/(q-1)^2$。在第一族 $(1,1,1)$ 的 $\zeta_{\mathbb Q}$ 的 RH 下，按 (397) 求和，对 $q>2^{40}$ 每阶可抽出
$$
 \frac{q-1}{7168\sqrt q(\log q)^{3/2}(1+\log(\log q/27.72))}
$$
个单位，(391) 规定两型的权。第 5 组范数另付 $.002376$，在 [17 片前缀](code/receipts/blend256_17.txt) 上按 (337) 结算后，(402) 的剩余检验可统一取 $.1601$。实际按哪一版取小须连同该版的扣款一起计算。仅靠此额度还不能覆盖剩余素数。

还可选择 [PAST (417)–(421)](PAST.md)，单列部分活跃零型，按到达条件的 Haar 比例递推，让本轮已付贡献同时约束下一轮转移。取 $q>997$ 的旧集比例，其四类历史范数都不超过 $.015829065077$。这条检验包含 (336) 已能处理的情形，仍需验证无界截断。它与上一段的额外删除是分别给出的选项。

[TWOMARKS (425)–(432)](TWOMARKS.md) 将这条递推实际用到 $C=1$。固定动作策略，用两个等权随机约数保持每个约数的期望权。先用凸性，再用 [CREDIT (423)](CREDIT.md) 对同一段中没有改变的约数做同余筛。取 $D\ge2^{56}$ 时，$97<q\le2^{24}$ 的零型所需递推上界不超过 $.022479829672345$。这项与实际历史的其它费用按 (431) 相加，只在 §6 给定的整套付款下使用。删去包括 $C=1,D\ge2^{56}$ 的全部活跃零型后，(336) 对余下部分的上限按四类分别为 $.0752,.0445,.0035,.0095$。改用每个二进位 8 格，起点可到 $D\ge2^{55}$，相同次序的余项上限为 $.0752,.0434,.0011,.0072$。这进一步缩短了该类零型的桥段，仍缺对余项的证明。

[NONZERO (433)–(440)](NONZERO.md) 再按两端最后一个共同低位的位置决定何时可先作 Haar 平均。$p>2^{39},q>97,C=1,k\le31$ 的非零型范数至多 $.013218385025235$。小 top 两段已在前面付过。换入 (432) 后，$J=55$ 的余项上限分别升至 $.0821,.0503,.0079,.0140$。以每位 10 格再算，$J=54$ 时分别为 $.0821,.0482,.0031,.0093$。这里额外用到的零点假设仅为第一族 $(1,1,1)$ 的 $\zeta_{\mathbb Q}$ 的 RH。

按 [NONZERO §6 (446)](NONZERO.md) 在同一个 top 段内先计交叉，不同段加平方，$J=54$ 时可取 $.0903,.0539,.0076,.0145$。再按 §6.3 以每位 11 格，$J=53$ 时可取 $.0903,.0532,.0056,.0120$。改用 [CURVE (442)](CURVE.md) 从 $q=101$ 起作后缀扣款，$J=52$ 每位 10 格时，10 的上界为 $.040315209753946$，这行未通过。按 §6.4 仅在 10 把插值端点移到 $.475$ 并改用 11 格，上界降至 $.039854933324131$。此时 $J=52$ 可以取 $.0903,.0503,.0003,.0056$。再用 [WEIGHTMARK (447)–(449)](WEIGHTMARK.md) 改变两条记录的抽取概率，并把交叉扣款优先计入系数较大的一端，10 的上界为 $.038953330146056$，该类可用 $.0026$。最后按 [NONZERO §6.6](NONZERO.md)，在 10 将辅助素数 17、19、23 同时加入 (450)，在 01 和 11 仅用 (442) 及 $.815$ 的端点。$J=51$ 时，四类上限分别为 $.0903,.0509,.0006,.0114$。再按 [EIGHT (537)](EIGHT.md) 仅取与每组相交的片，先乘各片的权再对交叉项用 Cauchy，四类可取 $.0904,.0520,.0025,.0130$。在 10 另用 [EIGHT §4 (538)](EIGHT.md) 及 (537)，$J=50$ 四类上限为 $.0904,.0493,.0014,.0075$，改用 §3 的轮权后 10 类可放至 $.0090$。继续到 $J=49$，用 [EIGHT §4.2](EIGHT.md) 和 [REST §5](REST.md) 的十六颗辅助素数，四类可取 $.0904,.0459,.0036,.0008$。在 $J=48$，按 [EIGHT §5.2](EIGHT.md) 和 [TANGENT §5.1](TANGENT.md) 改为 $.0904,.0498,.0006,.0099$。这些上界不提供费用下限。

[THREE (628)–(631)](THREE.md) 对 10 类另算首轮 3 的实际概率。若旧素数 7 或 19 用零目标，则它的坏点子群必截住每条后来活跃的零线至少 $1/3$ 或 $1/9$。否则这两颗总共最多占 $13/81$。对本轮的新坏点，直接用支撑在 3 上的单位检验函数，包括 (336) 的余项。因 (425) 的全部活跃指标都读 3，首轮递推没有常数项，只在该递推价格上乘 (629)。由此 $J=48$ 的 10 类额度升至 $.0059$，$J=49$ 升至 $.0085$，均已把余项对首轮的作用计回。所用 GRH 域同 (537)，首轮估计本身不加零点条件。重放命令为 python3 -I -B -S code/three.py。

按 [PASTFIX (632)](PASTFIX.md) 固定旧集目标类型，用完整轨道计数及真实方向交，$q>997$ 的旧项历史范数上界从 $.015829065077$ 降至 $.015223953595$。只改 (537) 内的 $O$，10 仍用 (630)，$J=48$ 的四类上限变成 $.0904,.0512,.0074,.0114$。$J=49$ 的 10 类可用 $.0100$。在 [TANGENT §7.2](TANGENT.md) 以 (597) 合并两种筛，$J=47$ 的 10 类可用 $.0037$。原旧集证书照用。这一步没有增加 GRH 假设，重放见 [PASTFIX §§2–3](PASTFIX.md)。

[THREE §6 (652)](THREE.md) 在 10 类的三种情况中分别计价。若 7、19 都不取零，首轮核的逐点上界可同时改进旧项、前缀和大轮，另保留两端都不读 3 的有序项。其余两种情形只改实际子群事件。$J=47,48,49$ 的 10 类额度分别升至 $.0048,.0083,.0109$，沿用同一组 GRH 域。具体输入与独立检查见 §6.2。按 [EIGHT §5.3](EIGHT.md) 的同一计价，$J=47$ 四类的可用上限为 $(.0904,.0480,.0048,.0048)$。

[FIBREGRAPH (655)–(659)](FIBREGRAPH.md) 允许同一表混合原始零线和非零目标。先对整块的非负续值增量用一次真实密度上界，再在 Haar 平均下倒序处理数字。图像的较早输出可依赖未读输入；这只在辅助积分中使用。固定第一轴为输入时，$g=D$ 的非零目标在 (418) 的到期重量也只须 $1/Q_p$，未用 GRH。

[SLOTS (660)–(665)](SLOTS.md) 可替换 (425) 的整笔分配。对 $P^+(M)=q_p$ 且真零线活跃的素数，模数 $M$ 在第二张表允许同时预留零端 $1/C_p$ 和非零端 $g_p/M$。还可用 $T\mid D_p$ 且 $2T+1$ 是合数的空位。在 $J=47$ 仍用上述四类额度，10 的第二张表权重为 $.18$。这一步沿用 (537) 的 GRH 域。定向抽取的 6954 颗真素数中取得 134 颗 $C>1$ 的整额跨阶分配，重放见 §5。未证明所有截断的分配和剩余费用。

[ROWMIX (666)–(672)](ROWMIX.md) 在全表共用同一次本原投影，由整数流给出最小图像覆盖。记 $Q_p=q^{v_q(D)},r=D/Q_p,k=D/(h,g)$。若 $q\nmid k,Q_p\ge2^{20},k\le125,\Omega(r)\le5$，每颗非零目标的归一化价至多 $.931410894$。由投影碰撞求和得到的 (670) 对 3168 颗刻意选取的大 top 真素数均不超过 1，包括两轴均未满阶的 80 颗。此步不需 GRH。

对 10 可整体换为 [SLOTS §6](SLOTS.md) 的 (673)–(676)。在 3 先保留实际的齐次条件，名义深度用随机抽取补齐。非零目标用首轮以后的图像覆盖和全周期平均两者的较大值。$J=47,\beta=.9082$ 时，(674) 的三支总价至多 $.039999338299821$，余表额度仍为 $.0048$。此时 (676) 给上述大 top 面板的每颗非零目标全额，包含 348 颗 $C>1$ 的素数。该替换沿用 (537) 的 GRH 域。

另按 [EIGHT §5.4](EIGHT.md) 取 $J=46$，01 类可取 $R'\le.0444$，已含该值的总价至多 $.039960748065639$。11 类用同一三角点上界尚未通过。

在 [ROTATION (718)](ROTATION.md) 统一取 $J=46$，把三类非零型的一部分并入 (425)，01、11 同时用 [TANGENT §8](TANGENT.md) 的斜率。对每个有限截断，原余表 $R'$ 限额依次为 $(.0904,.0462,.0006,.0009)$。另在 [PAIREDSIFT (710)–(717)](PAIREDSIFT.md) 把完整半周期 $M$ 用作放大后的模数。若 $P^+(M)=q>2^{24}$，无论符号可将零型 $1/C$ 和非零型 $\min(1,1/(C\sqrt{G_p}))$ 同时列入可付份额。每颗实际只用一种目标。保留单位群上的一次平移，按第一族 $(1,1,1)$ 的 RH 对加权素数和两次分部求和，按 §8.4 的 $R=255255$，此段范数至多 $.024945947956304$。其余 GRH 域与 (537) 相同。用该文完整的剩余定义，(719) 的 §8.4 加强版给 $R_M$ 各自的上限 $(.1593,.0455,.0007,.0008)$。再按 [THREE (732)–(733)](THREE.md) 穷举六个旧素数的单颗纤维，在首轮按最小的可解旧零目标素数分支。10 类的 $R'$ 在 $J=46,47$ 可放至 $.0015,.0074$，$R_M$ 可放至 $.0015,.0075$。均需另证实际余表过关。

[THREE §8 (734)–(735)](THREE.md) 在 01 把读 3 的增量和不读 3 的基项分开。后者的递推价至多 $.003948379902702$。在 $J=38$，按 §8.4，若 $R'\le .0041$ 或按 PAIREDSIFT §8.4 对应的 $R_M\le .0034$，则检验价分别至多 $.039994844566846$、$.039984950427481$。$C=1$ 的全部可解零目标已从 $2^{39}$ 接上，另含 $q>97,k\le31,C=1$ 的全部非零目标。这是该 parity 的一个删减，不支付其它指标。

[SIGNVAR (800)–(803)](SIGNVAR.md) 对 $C=1,k\le31,q>97$ 的非零型保留 (793) 的有序差折扣，并利用 $(k,f)$ 只能取 $f$ 的实际小约数。均值沿用原表时，$2^{39}$ 之后这组的范数上界降至 $.012927072356845$。合并前缀 (797) 和 ROTATION 后，$J=46$ 的 $R'$ 四类可分别取 $(.0904,.0467,.0022,.0015)$。10 的 $J=47$ 改用 $R_M$ 可取 $.0082$，01 的 $J=38$ 取 $R'$ 可留 $.0045$。所有分支都按各自的余表定义和同一历史分别核算。

[ROUNDMASS (804)–(809)](ROUNDMASS.md) 将外部份额在首轮的实际比例与后续截顶内积同时受限的条件代回 (419)，再联合枚举首轮旧标签的部分目标。10 在 $J=46,47$ 时，对 $R'$ 可取 $.0025,.0089$，对 $R_M$ 可取 $.0026,.0090$。01 在 $J=38$ 时两者分别为 $.0050,.0042$。

[CLONE §§1–5](CLONE.md) 允许在一次跳转同时保留两种指数。按 (623) 把每一对的共同 CRT 筛除分别计入 (625)。在相同参数 $J=45,u=3,B=38$ 下，10 类的 $W_*$ 上界从 $.037967842691560$ 降到 $.037482225567395$，连同旧项等仍只能给 $.047388656479904$，即使把未付量暂置零也未过门槛。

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

其余命令均从本报告目录运行。完整生成、散列、依赖和核验顺序见 [GRH §§5–11](GRH.md)、[BRIDGE §§1–9](BRIDGE.md)、[BLEND §3](BLEND.md)、[COMPLETE](COMPLETE.md)、[CORRIDOR](CORRIDOR.md) 和 [HISTORY §4.3](HISTORY.md)。只读命中行不能验证未遗漏。使用已有收据的部分复核如下。

~~~sh
python3 -I -B -S code/oldjoint.py check | cmp - code/receipts/checkoldjoint.txt
python3 -I -B -S code/masscheck.py 4 1000000 256 | cmp - code/receipts/masscheck4.txt
python3 -I -B -S code/signvar.py report 1000000 | cmp - code/receipts/signvar_report.txt
python3 -I -B -S code/signprice.py 4 1000000 | cmp - code/receipts/signprice4.txt
python3 -I -B -S code/signenergy.py | cmp - code/receipts/signenergy.txt
python3 -I -B -S code/signstrata.py | cmp - code/receipts/signstrata.txt
python3 -I -B -S code/polarprice.py 512 3 sign | cmp - code/receipts/signprice_512_3.txt
python3 -I -B -S code/toplines.py >.work/toplines.csv
cmp .work/toplines.csv code/receipts/toplines.csv
node code/topcert.cjs
node code/topverify.js
python3 -I -B -S code/toppair.py
python3 -I -B -S code/topsel.py 512 bands
python3 -I -B -S code/polarprice.py 256 3
python3 -I -B -S code/polarprice.py 512 4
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
python3 -I -B -S code/indexscale.py
python3 -I -B -S code/kernelprice.py table | cmp - code/receipts/kernelprice.csv
python3 -I -B -S code/arithrow.py | cmp - code/receipts/arithrow.txt
python3 -I -B -S code/axiscut.py | cmp - code/receipts/axiscut.txt
python3 -I -B -S code/kernelcheck.py | cmp - code/receipts/kernelcheck.txt
python3 -I -B -S code/fibregraph.py | cmp - code/receipts/fibregraph.txt
python3 -I -B -S code/slots.py combined_47_12_50 tangent0_48_12_50 bonus_49_12_50 | cmp - code/receipts/slots.txt
python3 -I -B -S code/slotcheck.py | cmp - code/receipts/slotcheck.txt
python3 -I -B -S code/rowmix.py test | cmp - code/receipts/rowmixtest.txt
for p in rowmix rowlarge rowrange rootshare rootcheck; do python3 -I -B -S code/$p.py | cmp - code/receipts/$p.txt; done
python3 -I -B -S code/ratioprice.py | cmp - code/receipts/ratioprice.txt
python3 -I -B -S code/anglemean.py | cmp - code/receipts/anglemean.txt
python3 -I -B -S code/orderload.py | cmp - code/receipts/orderload.txt
python3 -I -B -S code/branchpairs.py
python3 -I -B -S code/spread.py
python3 -I -B -S code/primitive.py
python3 -I -B -S code/twin.py
python3 -I -B -S code/packet.py
python3 -I -B -S code/smallpacket.py
python3 -I -B -S code/layers.py
python3 -I -B -S code/tracefit.py
python3 -I -B -S code/pairedsift.py report code/receipts/pairedsift_15015_251_8_*.csv
python3 -I -B -S code/siftsum.py
python3 -I -B -S code/controlcheck.py
python3 -I -B -S code/control.py panel
python3 -I -B -S code/firstfactors.py | cmp - code/receipts/firstfactors.txt
python3 -I -B -S code/adapt.py | cmp - code/receipts/adapt.txt
python3 -I -B -S code/adaptcheck.py | cmp - code/receipts/adaptcheck.txt
python3 -I -B -S code/gram.py 256 35 8
python3 -I -B -S code/orient.py report 256 20
python3 -I -B -S code/blend.py 20
python3 -I -B -S code/measured.py report code/receipts/measured_222712_40000_16_*.csv
python3 -I -B -S code/polar.py report code/receipts/polar_334860_60000_16_*_3_4096.csv
~~~

|项目|结果|状态|
|---|---|---|
|P211 的 $F$，含两颗越界素数|$Y(F)\le.005181480011638148$|[P-GRH-01](GRH.md) · FINITE COMPUTATION|
|全部 $10^7<p\le2^{38}$|5432816255 颗，285236105247603 个有序项，$Y\le.009264327851967869$|[P-GRH-84](BRIDGE.md) · FINITE COMPUTATION|
|新增段 $L$，双向交叉一并计算|$2Y(F,L)+Y(L)\le.004082847840329694$，P211 的充分余额为 $.034735672147921183$|[P-GRH-84](BRIDGE.md) · FINITE COMPUTATION|
|$p>2^{38}$ 以后的两个小 top 范围|六段含复用共 61766 颗，$q\le7$ 接到 $2^{52}$，$q=11,13$ 接到 $2^{48}$|[P-GRH-89](CORRIDOR.md) · FINITE COMPUTATION|
|原 (9) 全部接至 $2^{39}$|$Y(P_{39})\le.009841609703805088$，(284a) 的充分余额 $.034158390296083964$|[BRIDGE §9.6](BRIDGE.md)，python3 -I -B -S code/raw39.py|
|原 (9) 至 $2^{40}$ 的下一整窗|增量 $[.000246293147508925,.003538064202042279]$，充分余额 $.030620326094041685$，此窗未判单调|[BRIDGE §10](BRIDGE.md)，python3 -I -B -S code/ufront.py 512|
|全部 $10^7<p\le2^{39}$ 的投影|10575634156 颗，新窗 5142817901 颗，新增投影平方价中的双向交叉占比超过 95.62%|[P-GRH-97](GRAM.md) · FINITE COMPUTATION|
|同一前缀的 (12) 费用|方向分组到 $q\le100000$，四组最大平方价 $\le.001387453491079992$|[P-GRH-100 §3](BLEND.md) 的前缀实算|
|(12) 前缀至 $2^{40}$|20601232713 颗，四类中最大平方价 $\le.001489597461886$，同一历史下按片计交叉|[FRONT §§2–3](FRONT.md)，python3 -I -B -S code/frontbands.py 512 8|
|双指标形状至 $2^{39}$|37549415 颗双过 $X^{.1}$。9 颗共同过 $X^{.4}$，其余都含中等约数，(548) 共 0 颗|[TWOINDICES §4](TWOINDICES.md)，bash code/twoindices.sh 0 256|
|同窗同阶的零方向|$C>32$ 的同阶异素数对 1548 对中 712 对同窗，其中 139 对在某个非平凡分母同向，最大相合模数 69|[ALIGN §5](ALIGN.md)，python3 -I -B -S code/align.py|
|同一前缀的大指标|$C>511$ 的 12383 颗有 12383 个不同的 $D$，另有 1617 颗较小指标的同阶搭配。大指标内部 6073 对同轮异素数有 505 对在非平凡分母方向相合|[RARE §§1–3](RARE.md) · FINITE COMPUTATION|
|只沿已知阶向外搜索|取前缀中 $C>31$ 的 3240702 个 $D$，续查 $p>2^{39},C<4096$ 有 1414 颗，内含 26 对同轮异素数|[RARE §4](RARE.md) · FINITE COMPUTATION|
|旧集的历史费用，原表不变|$q>31$ 的 330252 颗，(9) 和 (317) 逐轮取小，分 17 组|[PAST §4](PAST.md)，本目录 bash code/past.sh|
|$C=1$ 零型的两个续接点|取 $D\ge2^{68}$ 或 $D\ge2^{80}$，按 (372) 同付其余三条后，余项可用 $.0047$ 或 $.0524$|[P-GRH-106 §§4、6](PAIREDSIFT.md) · CONDITIONAL|
|$C=1$ 零型的历史递推|取 $D\ge2^{56}$，228 个素数组。小表核 5184 个输出与 22545579 次约数访问|[TWOMARKS §7](TWOMARKS.md) · 本目录 bash code/twomarks.sh 56 4 401|
|首次到达前的低位预算|119415 颗的双层面板，含同轮交叉的上界小于原 (9) 单算对角的 .433867 倍|[P-GRH-107–108](CONTROL.md) 的局部检验|
|当前命中与转移的共同排序|1392 个固定数量组合，144 个面板与停止轮组合，均通过|[P-GRH-88](HITFLOW.md) 的局部核验|

**HEURISTIC。** Phase 0.5 的 W5 估计 .01279062，交叉约 .00566。更新后的 429600000 次抽取给 $2^{38}$ 以后原价含交叉约 .00866–.00874（$q\le10^8$）。三列对新算增量的相对差约 $-.2271\%,-.2126\%,+1.5740\%$。按最大实际端点落窗，第 31–38 窗总增量下降，但 $q\ge1009$ 的两个大组均上升。另 82560000 次抽取在 $D<2^{300},C\le4095,q\le10^8$ 用真阶给出投影范数约 .0698；$\|A-.996B\|$ 约 .00868。在 $C>511$ 只命中 43 次。[GRH §11](GRH.md) 另用 123840000 次抽取直接测 $p>2^{39}$、同样截断的 (326)。投影范数约 .06655，保留方向后最坏 parity 10 在两种提升处理下约 .01172 和 .01251，此次 $C>511$ 只命中 30 次。不同核、正部和参考的数值不能相互代替。未见足以转 D 档的外推证据，也没有对稀有大 $C$ 集中的可靠排除。

两窗方法检验的 2438 颗小样按 [NEARHALF §7](NEARHALF.md) 重放。区分先行轮的原点和非零斜率，后组平方价 $.1381329256$，总价 $.1672889984$，两数为近似值，只针对所选的形式局部值。

~~~sh
python3 -I -B -S code/nearhalf.py >.work/nearhalf.csv
cmp .work/nearhalf.csv code/receipts/nearhalf.csv
~~~

完整投影的独立小样见 [FULLPROJECTION §7](FULLPROJECTION.md)，3993 颗候选，1331 条匹配方向，共用的低位逐点枚举。其总价约 $.002286$，只核对机制。

~~~sh
bash code/fullprojection.sh
cmp .work/fullprojection.csv code/receipts/fullprojection.csv
python3 -I -B -S code/fullprojection.py | cmp - code/receipts/fullprojection.txt
~~~

## 6. 走不通的路线及原因

1. [GRH §§2–4](GRH.md) 列出 W5 每笔交叉。P207 在第一族 $(d,d,1),(d,1,d)$ 对应奇数分母的 Dedekind zeta GRH 下直接越过 P196 的大阶必要条件。例外素数仍可能在同一低位方向和多个 top 集中。P212 从 $j_0=2^{10017}$ 起只付长轴的内部项。原 (9) 也没有已证的跨窗正定性。
2. [SPECTRUM (227)–(231)](SPECTRUM.md) 对 $(M,u,v)$ 两域的零点使用 GRH，取高度 $256\lceil\log_2(2M+1)\rceil$ 可把单候选分裂指示恢复到可取整。需要带符号的联合零点和控制，逐域绝对值的平方根误差无法支持这个精度。[OBSTRUCTION (226)](OBSTRUCTION.md) 给出了较早条件的单格压力测试。
3. [REPEATED (275)–(276)](REPEATED.md) 给出严格的方法限制。仅在改动前的真实域使用 §2 假设，方向计数通过 [SUBFIELD §1.4](SUBFIELD.md) 使用 $(Dd,u,u)$ 的两族，$u\mid D$；选取辅助素数用 $(1,1,1)$ 两域。把稀少位置的底数同时升至依赖 $p$ 的幂后，保留 (255)、(256)、混合整数高度 (261)、联合次数界 (275) 和右半平面全部形式零极点，却能使原核对一组固定零目标的平方费用大于 $.13F$，其中 $F$ 可任意大。[BLEND §4 (338)](BLEND.md) 在新删除表下证明 (336) 左端也可大于 $\sqrt{.13F}$。故仅靠这些信息不能推出 (336)。形式 Euler 乘积与原函数方程不相容。**未证明 GRH 对真实的 9、25 在逻辑上不蕴涵 (336)。** 这是上述已证推论的局限。
4. [TWIN (339)–(343)](TWIN.md)、[PACKET (346)–(348)](PACKET.md) 把余项化为第一族奇数 $(M,u,u)$ 的单混合根子域的联合零点和。即使采用正半定平方和也仍缺其估计。[TRACEFIT (355)–(363)](TRACEFIT.md) 证明上述稀疏改动可以另配一套对称、正整数重数、按 [LAYERS (350)](LAYERS.md) 共享的点列，均在实部 $1/2$。对 $\log M\ge2^{1024}$，每个域的显式公式对所有 Fourier 支撑在 $[-B,B]$ 的 (355) 测试精确成立，$e^B=M^2/(\log M)^{12}$，截断误差满足 (330)，而两种检验范数都可以无界。这些点并非改动 Euler 乘积的零点，未要求任意大支撑的公式。

   同一方向上更强的限制见 [LONGTRACE §§1–8](LONGTRACE.md)。先在无限稀疏面板指定局部剩余类，保留圆分域真点列，对非平凡奇阶层按本原角色的方差、平衡排列和有界重抽选取其余位置。此时同一份形式表可在 $\log M\ge2^{1024}$ 对每个域把整数支撑扩大至 $\exp(\sqrt M)$，素数 $M$ 时可到 $\exp(2^{-50} M\sqrt{\log M})$，并保留 (564)–(565) 和 $X\ge2^{J+2}$ 的分裂检验，$J=2^{2^{2048}}$。该选择仍可使原 (12) 的形式并集与 (363) 无界。这里没有保留 (260)，只说明加长截断后缺口仍在。数值核验命令为 python3 -I -B -S code/longtrace.py。
5. [THRESHOLD §§1–6](THRESHOLD.md) 缩小上述方法限制所需的重数。只在改动前的真域上用第 3 点相同的 GRH。对任意 $c>-2-\log2$，每阶标号数压至 $F_c(D)$ 以内、$\operatorname{rad}(D)\ge D^{1-1/\log\log X}$，(405) 仍可任意大。按 (389)、(402) 同时抽取两份，(336) 左端仍有 (416) 的下界。因此 (380) 对这一类形式表的常数已到分界。缩小检验命令为 python3 -I -B -S code/threshold.py。
   [AVERAGECAP §5](AVERAGECAP.md) 对相同两族真域使用 (403)–(411)，可使换用该 $F_c$ 的 (634) 达到 $Z_m\le1$，而在停止轮平方价已达 $1/25$。这也限制按阶矩的临界常数。
6. [BALANCED §§1–5](BALANCED.md) 给出较小指标处的限制。对 $1/4$ 右侧任意小的幂次带，允许 $C$ 恰由两个近等素数构成。只在真域上使用两族 $(m,v,v),v\mid t$ 的 GRH 和第一族 $(1,1,1)$ 的 RH。保留符号、固定小素数的全部投影、所有奇模数及混合子群在任意子区间的 (492)，仍可在局部表中使 parity 10 的完整零型 Haar 概率之和发散。命令为 python3 -I -B -S code/balanced.py。此处没有平方下界，不能据此否定 (12)。
7. [PRIMEINDEX §§1–8](PRIMEINDEX.md) 对单个大素指标给出同时涉及 (12)、(336) 的限制。只用真两族 $(m,1,1)$ 的 GRH 及第一族 $(1,1,1)$ 的 RH。改后的表保留全部 (492)、(255)、(256) 及 (201) 第一行，且每颗两轴阶超过 $p^{.67}$，近满阶例外数满足 (511)。在 $j\ge 2^{1000000}+1,\ X=2^j$ 的每窗，$X^{.326}<C\le4 X^{.326}$ 为素数、$X^{.1739}<q\le Q_D\le X^{.477}$，parity 10 的零型实际并集平方价可大于 $X^{.0009}$。即使用 §8 列出的所有扣款，(336) 左端仍大于 $X^{.00045}$。命令为 python3 -I -B -S code/primeindex.py。[TOPPOWER §5](TOPPOWER.md) 说明可在同样的真域假设下同时容纳 (527)–(528)，只需在选取位置时先剔除重复 top 幂。这个表和第 3–6 点的表不同，没有同时断言高度与全体显式公式。

8. [NEARHALF §§1–6](NEARHALF.md) 在两个窗把阶提高到 $\sqrt p/(\log p)^{2002}$ 以上，仍能同时保留任意固定范围内的小素数分量、混合高度、全多项式次数和 (255)、(256)、(492)、(201) 第一行。只在真域使用两族 $(b,u,u),u\mid b$ 的 GRH，具体筛选见该文 §2.3，取素数另用第一族 $(1,1,1)$。在同一组真实标号、$s=2^a,a\ge2^{20}$ 上，真实底数的 (12) 并集平方价 $<s^{-390}$，局部替换后 $>s^{100}/4$。即使允许 §3.2 第 1 条的删除，(336) 左边仍超过 $s^{50}/2-2$。代价是模完整 $D$ 的真实方向和函数方程可以变化。与第 7 点及保留真方向的例子各自独立，不能把不同形式表的性质叠加，也未证明 GRH 逻辑上不足。

9. [FULLPROJECTION §§1–6](FULLPROJECTION.md) 的第二张表把第 8 点的改后阶调到 $p^{.299}$ 以上，指数能任意接近 $.30$，而模完整 $D$ 的两底数投影全部为真。用两族 $(Dd,e,e)$、$(Dz,e,e)$、$(D,e,e)$ 的 GRH，参数见该文 §3，及第 8 点任意奇模数的原假设。对每个 top 配很多不同的辅助素数，按 (753) 的容量匹配来确定局部方向。先行轮共用辅助坐标时 (755) 用条件化与凸性，得到与第 8 点相同的三项价格对照。故连这种真投影约束仍有缺口。此例在 $C$ 部分改动真实底数，未保留原函数方程。

## 7. 人工最该先查的三处

1. [SPLIT §§2–4](SPLIT.md) 的两域零点重数和显式误差，以及 [UNIONBANDS §§2–4](UNIONBANDS.md) 各项是否仍只用登记的域。
2. [SPREAD §1.2](SPREAD.md) 把零零内积与常数项合并后再用 $j(e)$，以及 [BLEND §§1–3](BLEND.md) 的同一历史、截顶和分组加法。
3. [FULLPROJECTION §§3–6](FULLPROJECTION.md) 如何在保留完整投影、混合高度和次数的条件下给出 (756)，以及 [LONGTRACE §§2–7](LONGTRACE.md) 从 (553) 到 (552) 的条件方差、反演及给定支撑与完整函数方程的区别。

## 8. 唯一最好的下一步

约束未付零线在真实底数下的联合重数，保留不同 $D$ 在同一低位方向的关联。优先检验 (406)–(411) 那类以稀少的先行轮配合许多共同阶、分散在不同 top 的簇。检验需要使用改底数时确实被破坏的算术恒等式。

=== RESULT CARD ===
Claim ID: P-GRH-100
Lane / sub-task / target: A / (12) 前缀与未付方向 / N-COND
Headline (one sentence): 至 $2^{39}$ 的前缀与 (337) 各项合付至多 .039138074954742，增用 (463)–(464)、(473) 后仍只需 (336) 的原额度。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): 在下列两条假设下，原 (12) 所有有限新集在全体历史上平方价格 <1/25，从而 (N) 成立。前缀平方价本身 ≤.001387453491079992，无须两条假设。只在第一条假设下有形式表的方法障碍 (338)。另加 (463)–(464)、(473) 仍有相同 $t_c$ 及 (338)。非零型允许 RATIOPRICE §3 的全 $C$ 区间。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 另需对每个 $c=00,01,10,11$ 和每个整数 $n\ge39$，按 BLEND §1 的 (334)–(335) 对 $2^{39}<p\le2^n$ 的全部惰性素数，存在有理数 $0\le u_{ip}\le\chi_{ip}$ 使 $5L+\sqrt{\sum_q\min\{G_q,M_{0q}+Z'_q+2\sqrt{Z_qB_{0q}}+B_{0q}\}}\le t_c$，按上述顺序取 $\mathbf t=(.1829,.1700,.1608,.1647)$。允许将 (463)–(464) 的类型也置为 0，参数逐行用 KERNELPRICE §1，其中 $j\ge39$ 且 $D>300001$。还可同时取 RATIOPRICE §1 中 $\lfloor\lg D\rfloor\ge128$ 且每个 $(D,t)$ 组满足 (473) 的任一额外集合，置相应标志为 0。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §§2–4、10、P208 及 P-NTAIL-360，P-GRH-03、13、25、30、43、47、55、65、81、85、89、91–98。
Proof location (section numbers of this report): BLEND.md §§1–4，KERNELPRICE.md §§1–5，RATIOPRICE.md §§1–4。
Most fragile step: 先固定同一实际目标和全体历史，逐轮取两种上界的较小值。前缀的分组上界可以重叠，平方总价只能用一次。
Numerical checks done (what, code location, result): code/orient.py、code/blend.py，9581 轮 2118791260 颗的 G 分子一致，前缀 10575634156 颗四种 parity 全部通过 (337) 与本表 $t_c$ 的比较。code/kernelprice.py 核 32 行乘积，kernelcheck.py 核 10208 个主子式和 10438 个共同阶项。ratioprice.py 核 333 个阶比窗与 42 个端点。
What this does NOT show: (336) 尚未在全部真素数上证明。(338) 只涉及形式底数，不能推出 GRH 对真底数不蕴涵 (336)。
Inputs still missing for the target: 证明 $\mathbf S_{\rm GRH}(\mathbf t)$ 或给出更强的目标费用估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对未付共同指标和方向控制联合分裂的加权和，特别检查大 C 上多重同向集中。
=== END CARD ===
