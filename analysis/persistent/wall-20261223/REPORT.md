# P196 到底挡在哪里

**B(2) · 同一批真实光滑素数上，两份局部数据可以逐颗同阶、同目标点数、对每个给定低位也同 trace，甚至每个固定方向最终逐颗越过平方根，却一份能用实际并集核避开全部固定目标，另一份在任意晚的尾部全覆盖。**

## 1. 判据类的精确定义

### 1.1 对象与状态

基线 `746e4ff051208df29c8ecaf2069cc1875ced14c8`。文中 Pnnn 表示该提交的 [P-NTAIL-nnn](../n-tail-20261213/CLAIMS.md)，本轮另用 P-WALL-nn。[CLAIMS](CLAIMS.md) 按卡给出标签、证明位置及缺口。所有结论仍只经 AI 推导或复核。A303656、原生 (N) 和 T 均为 **UNRESOLVED**。没有改动冻结结论，也没有达到 A 档或进入 Phase 2。

取任意有限集 $V$，元素为互异的真实素数 $p>3,\ p\equiv3\bmod4$。固定 $c=(c_1,c_2)\in\{0,1\}^2$，每颗一个 $z_p\in\mathbb F_p$。写
$$
  h=\operatorname{ord}_p9,\quad g=\operatorname{ord}_p25,\quad
  H=\max(h,g),\quad D=[h,g],\quad q=P^+(D),
$$
$$
 F_p^c(z_p)=\{(a,b):3^{2a+c_1}+5^{2b+c_2}=z_p\bmod p\},
 \quad \omega_p=\frac{N_p^c(z_p)}{hg},\quad w_p^c=\max_z\frac{N_p^c(z)}{hg}.
$$
$N$ 在原来的 $h\times g$ 环面上计数。各事件拉回到两轴分别取周期 lcm 的共同环面 $G_V$，Haar 均匀测度记作 $\mu$。(N) 要求对每个 $V,c,z$ 都有一个共同点避开全部事件。一个 $z_p$ 在所有行、低位和历史中不变。

相对模型只把每个标号上的 $3,5$ 换成一对局部非零剩余，四类和所有 fibres、阶、terminal blocks 按同一对值取。保留真实有限域内的加法和乘法，逐颗检查行结构、零线、L3、L4、SC 和 trace 的适用性。另保留哪些全局信息见 §3.4。原生问题还指定了在**每个**素域用同一对小整数 $3,5$。反例不满足这条，因而结论是相对障碍。

### 1.2 树、核和账目

采用 [WALL §§1–3](WALL.md)。节点 $u$ 在看见新值之前选一批尚未读的两轴 prime-adic 数字，允许依赖整份 targets、已读值和独立种子。每条路径每位读一次。坏子集比例为 $\alpha_u$，每个被原事件覆盖的叶子沿途至少被报坏一次。通常用本轮刚读完支撑的标签之真实并集。给 $0<\delta_u\le1/2$，核给坏子集总质量
$b_u=(\alpha_u-\delta_u)_+/(1-\delta_u)$，其余质量给好子集，内部各自均分。$P(u)$ 为实际到达概率。$\sum P(u)b_u<1$ 充分，亦可用 $b_u\le\kappa_u\alpha_u^2$，$\kappa_u=1/(4\delta_u(1-\delta_u))$。多部分拼接必须在同一历史分布下有效。

|记号|接受何种证书或作何种测试|
|---|---|
|P，含 T|末轮全额付，每个同轮有序对含自项至少 $1/(H_pH_{p'})$。T 还规定 schedule C 和预算 $11/250$。|
|Z，(iii)|Haar 相加平方，或把 (9) 中每颗的上界改为 $\omega_p\le\bar w_p\le1/H_p$。另列把指定非零上界公式直接当价格的情况。|
|D，(ii)|[P189 §3](../n-tail-20261213/TWO_CAPS.md) 的 $S_{\rm two}$ 及明列放宽版，$l+w+v=1$，完整使用 (D1)–(D5) 与 (D8)。这里的 $w$ 是份额。|
|F，(iv)|非负分拆后同轮负荷合计再平方。分为守住标签总质量、只守住每个命中点的 1 两种。|
|A，(v)|上述可预测树。分开按路径或均值守恒的相加价、按 Haar 及按实核计的真实并集。|
|U，(i)|用真实并集。分别问 Haar 二阶、实际核二阶、实际核正部。只对确有相应支配证明的账目施加测试。|

若不要求统一余量，且允许整块一次读完，取 $\delta=1/2$，实核二阶 $\alpha^2<1$ 与正部 $(2\alpha-1)_+<1$ 都恰好等价于该份输入存在避点。不能把这类算法强行放在同一个 $b<1$ 的预算下。

## 2. req 表

记 $S_b(X,d)$ 为 $(X,2X]$ 中 $d\mid p-1$ 且每个素数幂因子均 $\le X^b$ 的惰性素数。$S=S_{.453}(X,1)$。$\operatorname{req}(C)$ 为 $C$ 蕴涵「每个充分大的 $S$ 中至少固定正比例有 $H>p^a$」的指数上确界。$\operatorname{req}_1$ 将正比例换成密度一。下表给出**已证下界**。固定光滑窗内 $H,D$ 的密度一门槛均含端点，可再加任意趋零增量。真正的 incidence 幂和由细窗取极限得到的正比例幂仍按开端点读。实际固定底数下没有凭空给出最优上界。见 [WALL §4](WALL.md)、[LIMITS](LIMITS.md)。

**先看量词。** Erdős–Murty (1999) Theorem 5(1) 的原文容许任意趋零增量。由 [P-WALL-04](SOURCES.md) 的不交窗反证，给定任意固定例外比例 $\eta>0$，已有某个固定 $\gamma>0$ 使每个充分晚的 $S$ 中至少 $1-\eta$ 比例同时有 $\min(h,g)>p^{1/2+\gamma},\ D>p^{2/3+\gamma}$。同样适用于任何可证固定正密度的素数族。这里的 $\gamma$ 可依赖 $\eta$，该论证未有效化。固定一个 $\gamma$ 让例外比例趋零，是强得多的要求。

**原生数值版。** 两个独立的初等上筛与除数论证还给出

* [P-WALL-52](DIVISOR_INTERVAL.md) 在每个充分晚的原 $S$ 中，无条件有 $\ge5\cdot10^{-14}X/\log X$ 颗素数满足 $\min(h,g)>p^{.5002}$。起点未有效化。这使所有行（甚至前提恒真）都有 $\operatorname{req}\ge.5002,\operatorname{req}_1\ge1/2$。
* [P-WALL-53](MAJORITY.md) 给出有效的多数版。$\log X\ge10^{240}$ 时，P196 的**每个合格进程**的 $S(X,d)$ 中，至少 $99.99\%$ 有 $\min(h,g)>p^{1/2+10^{-200}},\ D>p^{2/3+10^{-200}}$。增量极小，起点极大。给任何固定例外比例也有显式选法。下述同阶正反表在各自充分晚的窗同样满足这些输入。

|对象|原 $S$ 的密度一 $\operatorname{req}_1$ 或相应必要量|原 $S$ 正比例 $\operatorname{req}$ 或相应必要量|判定范围|
|---|---|---|---|
|P、Z 的行价|$.7735$|$.8483673350\ldots$|BLOCKED，P196 与 P-WALL-36|
|Z 的第三幂公式|$.580125$|$.6362755013\ldots$|BLOCKED，已计 $h\ne g$|
|Z 的平方根公式|$.63675$|$.6741836675\ldots$|BLOCKED，同上|
|Z 的真正最大值|$w_p^c$ 衰减幂 $.7735$；$d=3$ 上 $D$ 的幂 $.7735$|前两量的相应幂 $.8483673350\ldots$|最大 incidence BLOCKED，同幂的 $H$ OPEN|
|D 的 (D4)；行价|$.6282$；$.698$，两者含端点|$.7180408020\ldots$；$.7978231134\ldots$|BLOCKED，P-WALL-06–07|
|D 的一般有效非零价|$H\le p^{.547}$ 的光滑例外倒数和有限，另有非零最大值二择一|细窗对应倒数和幂趋近 $.6967346701\ldots$|倒数和 BLOCKED，更强的逐窗幂 OPEN|
|F、A 守恒价|随对应原价|随对应原价|BLOCKED，P-WALL-11|
|U、逐点去重、实核变序|原相加式 NOT BLOCKED，统一二阶预算仍需共同测度下的最大 incidence|二阶相应幂 $.8483673350\ldots$，正部 $.6967346701\ldots$|P-WALL-11–12、17、37。原生 $H$ 超半密度一 OPEN|
|(N)|共同测度下同时约束一切投影；原生 $H$ 超半密度一 OPEN|共同测度最大 incidence 幂 $.6967346701\ldots$|B(2) 成立。相对模型中 $\operatorname{req}_1=1/2$。正比例 $\operatorname{req}$ 对 (N) 与提前报坏树 $\le3/4$，对原 (X1) 正部 $\le7/9$|

表内 $w,D,\nu$ 的幂都按各自对象读，不能直接填到 $H$ 栏。「NOT BLOCKED」只指已反驳相加下界。原生正部或二阶的完整无条件充分性均未由此通过。

## 3. 主要证明

### 3.1 一路的支撑位能承担多少质量

P193–195 按原卡引用。P196 的逐项条件、$d$ 的例外、(P13) 的精确阈值和常数见 [WALL §2](WALL.md)。核心是每条路径在 $S_b$ 上至多有 $R=O_b(X^b/\log X)$ 个支撑位。对任意路径概率，若 $\mathbb E\sum\ell_u\ge\sum a_p$，且份额只落在这至多 $R$ 个节点，则
$$
           \mathbb E\sum\ell_u^j\ge R^{1-j}(\sum a_p)^j .
$$
树的不同分支不能相加作分母。相加的 $j$ 次矩有界，必须使大多数标签价格小于 $p^{-a}$，每个 $a<1-b+b/j$。若不限制阶次但共用有界的逐轮阈值，仍有 $\sum a_p=O(1+R)$，对应 $1-b$。范围见 [MOMENTS §§1–2](MOMENTS.md)、[LIMITS §2](LIMITS.md)。

对固定目标，单价下限为 $\omega_p$。要对**一切**目标证明时，可同时把每颗选到自己的最大值。非零目标的第三幂和平方根报价分别用 P20 的 $41/(20(hg)^{2/3})+4/p$ 和 PINNED (R2) 的 $1/p+\sqrt p/(hg)$，可与行界取小。写 $u=\log_p H,v=\log_p\min(h,g)$。在所需衰减幂为 $a$ 时，除整个窗的密度零例外，前者必须有 $u>a$ 或 $u+v>3a/2$，后者为 $u>a$ 或 $u+v>a+1/2$。用 $v\le u$ 才得到表中的 $H$ 幂。零目标另计，质量为 0 或 $1/D$。在 $3\mid p-1$ 的惰性素数上统一取 $c=10,z_p=0$ 就都有 $1/D$，与非零目标的 incidence 改进无关。详见 [TARGETS §§1–3](TARGETS.md)。

D 的 $w,v$ 不满足这个二阶守恒。[CAPS](CAPS.md) 用两份 Euler 容量和 (D5)，对给定 top 先证 $\sum_{P^+(D)=q}U_j(D)/D\le q^{-1/d_q}(\log q)^{-2/d_q}$，再保留折扣中的同一 $d_q$ 汇总。若实际非零上界有公用下限 $W_*\ge1/(2p)$，则在自身 $p^b$ 光滑且 $H^2/W_*\le2p^{3-2b}$ 的素数上 $\sum1/p<\infty$。加上 $W_*\ge p^{-1+\epsilon}$ 后才能在每窗得到密度零。原 (D4) 用 $W_*\ge H^{-4/3}$，故门槛 $3(3-2b)/10$ 含端点。只拿 (D8) 最后一行不能套这个结论。

### 3.2 为什么要在更窄的正比例窗上重测

[P-WALL-34](REFLECTION.md) 与 [P-WALL-35](HALVES.md) 证明，对任意固定 $b>b_*=\tfrac12 e^{-1/2}=.30326532985\ldots$，在 P193 的非例外 $d$ 上有
$$
                 |S_b(X,d)|\gg_b X/(\varphi(4d)\log X).
$$
起点未有效化，只用于必要条件。证明在平方根左边对粗糙无平方因子除数作有符号平均。主项的符号由 $1-2\log(.5/b)$ 决定。有一个大素因子时，把负项取补除数变到平方根右边。两侧**逐个整数先相减、取绝对值再平均**的误差用 $2^{\omega(T)}$ 倾斜，给一颗因子加标记后按二进段人数条件化，Fourier 二阶衰减超过 1。最后把那个大素因子作为双式上筛变量，模数内只筛一个根，损失只含一次 $d/\varphi(d)$。

因此 $d=1,3$ 均有正比例子窗。先固定 $b$，在此子窗证密度一，再令 $b\downarrow b_*$，得到表中原 $S$ 的正比例下界。也解释了为何只提高矩的次数仍不够。连次数无界的共享阈值相加法，也要在 $d=3$ 子窗将 $D$ 的幂推至 $1-b$，极限 $.6967346701\ldots>2/3$。即使只按非零第三幂公式收费，也要 $H$ 的幂越过 $3(1-b)/4$，极限 $.5225510026\ldots>1/2$。这些阈值没有断言实际 $w$ 违反相应不等式。

**端点由什么决定。** [MACRO](MACRO.md) 与 [DIVISOR_INTERVAL](DIVISOR_INTERVAL.md) 在 $(p-1)/2=qR$ 中标记 $q\approx X^{.453}$。若有近半幂除数，取它和补除数中含 $q$ 的一项，$R$ 就在约 $X^{.047}$ 处有除数。用精确平方预筛，换元上筛仅作用于平方权减保留示性后的非负差，可在原 $S$ 内留下一小块明确的无除数区间。低于区间的阶则用整数乘积的高度扣除，得 $.5002$。

[MAJORITY](MAJORITY.md) 与 [ENDPOINTS](ENDPOINTS.md) 走另一方向。对固定 $0<a<1$，随窗口允许的进程，在指数 $a$ 的宽度 $O(\Delta)$ 内有任一除数的 $p-1$，只占 $O_a(\Delta^{.0860713320})$，范围见 (Q1)、(E1)。在除数与补除数中选不含最大素因子的项，使最大素因子可以另作双式上筛变量。其余子集按固定因子个数先取两界的小者，再求和。任何 $p-1$ 的单个除数都适用，故 (W0) 的对数损失不妨碍 $H>p^{.7735}$ 的密度一，甚至可加趋零增量。真正最大概率和两阶乘积没有这个除数性质。反向将例外人数与累计高度合用，[P-WALL-55](CRITICAL.md) 还给出 $\sum_p p^{-1/3}\max_c w_p^c<\infty$。所以纯总量按放宽轮数测试，在 $b=j/(3(j-1))$ 的临界也能付。$b=.304$ 则已越过这条线。

### 3.3 真实并集丢掉了什么，(N) 还必须留下什么

在同一历史，命中重数 $m$ 给 $t=\mathbb E m,\ \alpha=\Pr(m>0)$。逐点分数合计至少 1 的最优价恰为 $\alpha$，可在命中处各取 $1/m$。$t-\alpha=\mathbb E(m-1)_+$。Haar 下若 $W=\sum\omega_p$，总重数折损均值为 $L$，则正确下界是 $(W-L)^2/R$。[ORDERS (A5)](ORDERS.md) 还给压低所需的成对相交量。真实 $23,67$ 的 $01$ 类只有一轮，两颗各有 11 个零点，交一点。对**全部** targets 最大化后实际二阶仍只有 $(21/121)^2$，严格小于 $(22/121)^2$。换成真实核后连单颗条件比例的历史均值也未必等于 $\omega_p$。

但 [COMMON (U1)–(U2)](COMMON.md) 给出直接适用于 (N) 的约束。在同一 parity 上，若每份 targets 都有共同避点，则存在**同一个**概率 $\nu$，同时对每个标签子集 $A$ 有
$$
   \sum_{p\in A}-\log(1-\max_z\nu(F_p^c(z)))
                   \le \mathsf H(\nu_{G_A})\le\log|G_A|.
$$
用独立目标先验作一次后验 KL 比较，按每颗输出频率更新先验，混合极限同时取到各颗最大值。任意给定的避点选择都适用。该式和 [INFORMATION (I1)–(I3)](INFORMATION.md) 进一步给实际核必要量。若实核二阶有统一预算 $b_0<1$，相应最大值之和 $O(\sqrt R)$，若仅正部有统一余量则为 $O(R)$。直接 (N) 有 $O(X^b)$。特别在 $S_{.304}$ 上，直接 (N) 已迫使同一 $\nu$ 在几乎所有标签上对每个目标给出 $\le p^{-.69}$ 的界。这里 $\nu$ 可以偏离 Haar。Proposition H 的 $\sum1/p$ 正是不能把全体标签的一阶和压成小常数的理由，并不反驳上面的投影预算。

在原生输入上，[DIRECTIONS (U11)–(U17)](DIRECTIONS.md) 给出一种通过大投影测试的共同测度。先选两颗不同的小素数作方向，给第二轴随机符号，再乘同一个随机单位。零目标用整数积的高度，非零点用方向间行列式的间距。当 $h=g\le X^{7/9}$ 时，有 $\sum l_p(\nu)\le2^{26}(\log X)^3 X^{7/27}$。这比 $b=.304$ 的放宽整窗容量小。但 (U2) 还含许多实际支撑很短的子面板，不能由整窗推出。

### 3.4 相对障碍的三条独立读法

|要保留的输入|正面与负面|代价和边界|
|---|---|---|
|实际原生阶分布和任意前缀|[MODEL](MODEL.md)、[POWER](POWER.md)、[MULTIPLE](MULTIPLE.md)。只动 $Z^{o(1)}$ 颗，仍有真正全覆盖。加强版甚至在 $S_{.304}$ 的子面板上违背上面的共同测度预算无界倍。|只取负面时未改处全用原生底数，允许极稀疏的小阶。|
|所有固定方向最终逐颗有固定超半幂，每个 $a<1$ 都密度一|[HIGHORDER §8](HIGHORDER.md) 第一对 $\mathcal H_\pm$。真实二阶 $<.955$ 对任意晚全覆盖。两表逐颗同 $h,g$、各 $N_p^c(z)$、支撑与 trace 多重集。|两表彼此在 $p\le Z$ 至多 $2Z^{.651}$ 处不同。实际原生前缀至 $10^9$。其共同背景是模型。|
|全部趋零增量的阶分布基线，且每个固定方向最终逐颗大于 $\sqrt p\exp(\log p/\log\log p)$|[WHOLE](WHOLE.md) 在 [HIGHORDER §8](HIGHORDER.md) 第二对上给出 $\mathcal W_\pm$。正表实核正部 $<.965$，负表仍任意晚全覆盖。对所有 $c>1/2$，二者都不满足 $E_1(c)$，对任何 $a>7/9$ 连 $E(a)$ 也不满足。|区别正部与二阶。第二对不再声称每个 $a<1$ 都有密度一大阶，也不把原生阶分布逐项复制给背景。|

**全覆盖的机制。** 第一行用高素数幂支撑的方向分表，短方向被删后用较小支撑的标量点补齐。还可仅在一个有限窗内要求两个底数各自来自一个共同的大整数，连同前缀和固定幂剩余商一起保留，见 [GLOBAL](GLOBAL.md)。这个变体放弃了无限稀疏的改动数保证。

第二、三行共用 [RESERVE](RESERVE.md) 和 [HIGHORDER §§1–6](HIGHORDER.md)。取 $S_{.4}(X,1)$ 的真实标号，在负表用两底数 $w^s,-w$，$w$ 为 $D$ 阶元，$s$ 为模 $D$ 的单位。对固定 $\delta=10^{-5}2^{-256}$，每个改动处都有
$$
             p^{.5+7\delta}<h=g=D<X^{.501},
              \qquad P^+(D)\le X^{.013}.
$$
原生符号、预定小素数的 primary 分量、短方向的准确阶比较、全部本原方向的高度上界 (K7) 与公共幂次数检验 (K15) 同时保持。用 $c=01$，零目标给 $sA=B'\bmod D$。一般点可用零线；落在许多短方向上的点，用其中许多素因子组成 $D$ 的大部分，按关系抽一个点。若唯一斜率因准确阶过小而不合格，则在 $D/e$ 上已有一条短关系，可在这条关系上抽点。

选择每个标号时**看不到**待覆盖的点。上述分类只用于对每一点分别下界成功概率。关键供给是 (K3) 对小素数池中**任意子集**的一致性，由一颗遍历整个区间的标记素数控制非主字符。全体输入数的对数 $<X^{.014}$，每点期望命中 $\gg X^{.039}/\log X$，故存在一次选择可在去重后同时给每点至少 $X^{.03}$ 个命中。指定补点后再用 (K14) 变为每颗一个固定目标。覆盖的是两轴完整环面，未用一条 $\beta$-line 或投影截面替代。

正表只转动第一轴的单位幂，在同一最大素因子 $q$ 处一律用同一斜率。因此零线的本轮并集至多 $1/q$，预留标记集合的倒数和可任意小。非零目标用 $O(X^{-2/3})$ 的单颗界乘至多 $X^{.651}$ 颗和固定的支撑密度因子。放回 [OPPOSITE §§2–3](OPPOSITE.md) 的实际前缀和共同背景，采用同一历史中的平方范数三角不等式。第一对两面连放宽支撑数的 (W0)、(Z1) 对所有 $\beta>.302$ 都有任意小晚尾，但实际子面板负荷相对其投影对数可超出 $X^{.016}$ 倍。

**逆向检验。** 第三行另按 [SWITCH](SWITCH.md) 和 [NOEXPONENT (L6)](NOEXPONENT.md) 在每个固定奇模数的每个惰性单位类、每个足够晚的窗中插入正比例的两阶近根号标签。对每个 $c>1/2$ 和 $b>e^{-1/4}/2$，这些标签有 $\sqrt p<\min(h,g)\le H<p^c$。比例依赖 $c,b$ 和进程。它们的联合阶接近满阶，且 $q\ge X^{.3894}$。[LIGHT](LIGHT.md) 在相同历史下把七次相加矩连同全部交叉项付清，接入正部。于是**正表能避，但相加原价的 (W0) 已失败**。这就给出相对模型中 $\operatorname{req}_1=1/2$ 的上界。这里的联合阶及最大素因子输入没有推广到所有原生光滑标签。

### 3.5 正比例本身的反向检验

第三行同时满足比上面逆向检验更强的性质。对每个 $\alpha>7/9$，在每个充分晚的 $S(Y,1)$ 中 $H>p^\alpha$ 只占 $o(1)$。这说明在所列信息类中，**未经改动的 (X1) 真实并集正部的正比例 req 至多为 $7/9$**。相加行价则至少为 $.848367\ldots$。两个界都针对原来的 $S$。

证明见 [SHARED](SHARED.md)、[PACKING](PACKING.md)、[WHOLE](WHOLE.md)。在原来两组特殊标签之外的标号，令 $n=(p-1)/2$。保留小素数部分 $F$，从其余完整素数幂里抽出两组互素的 $A,B'$，均至少 $X^{2/9-\epsilon}$。两轴分别缺少其中一组。$D\ge n/F$，而 $H\le X^{7/9+\epsilon}$。总体费用的关键是同一个 $q$ 轮上 $n/q$ 互异。$s=\log_X(AB')$ 较小时用 P276 低位二阶矩。其余在 $\log_X q=Q$ 处，用 P361 先在完整环面标出高占用格，再对余项计高次矩。两种可付的范围合起来在 $Q\ge\epsilon$ 时包括
$$
            s\le\max(1/2+Q,(3+\lambda)Q)-\epsilon,
            \qquad \lambda=\mathbf1_{q\mid(h,g)} .
$$
P-WALL-46 把两组同时配到所需范围，关键小段是没有子集能达到 $[1,5/4]$ 倍最低缺额的情形。此时中等大小因子的三元组只能全部落在区间同一侧，用最小六项或八项。让精度逐窗递增，并把 $S$ 略放宽到 $.46$ 做分配，最后回到任意平移的 $S$。保留全部方向的准确阶高度用 (Y11) 中公共部分的单位斜率。所有费用在同一实际历史中用 (Y13)–(Y14) 拼接。这些可付条件依赖模型里安排好的因子分配，原生 $3,5$ 没有这项输入。

**允许提前报坏就能再降。** [QUARTER](QUARTER.md)、[EARLY](EARLY.md) 和 [THREEQUARTERS](THREEQUARTERS.md) 给出另一对 $\mathcal Q_\pm$，保持第三行的共同约束。在同样的全部晚窗内，只要 $\alpha>3/4$，$H>p^\alpha$ 就只有密度零。正表将各组最低缺额改为 $1/4-\epsilon$。若只在 top 结算，九个近等份已有某些输入不满足前述两种可付界。改在读取 $X^z$ 以上的第一个支撑素数前启动一批，按 P268 的势标出危险子点。从第一次报坏起不再计费。对仍存活的子概率直接证势下降。在几乎所有标号上可做到原两种界或
$$
                  s\le c_z+3z-\epsilon',\quad
             c_z=\sum_{\ell\ge X^z}\log_X\ell^{v_\ell((h,g))}.
$$
这时多个共同高位都可分担。正面在实际历史的正部总额 $<.965$，四类和全部固定 targets 有共同避点；反面仍可在任意晚的尾部固定目标全盖。因此 **(N) 和这种树的模型正比例 req 至多为 $3/4$**，已低于 P196 对原 $S$ 的密度一门槛。这个数字不能移给只报真实并集的原核。

### 3.6 单颗 trace 相同到什么程度

[SCALED](SCALED.md)、[LAST](LAST.md)、[DISTANCE](DISTANCE.md) 把正反差异限定在第一底数的**一个**分量。每个改动处取 $D$ 无平方因子，只换 $s\bmod q$，$q=P^+(D)$。这使第一轴置换在 $D/q$ 上为恒等。因此对每个给定的低位状态、每个 parity 和每个 target，结算时单颗 $\tau_p$ 的值都不动。R01/S1 的 $\Phi_k$ 连每一个 Haar 乘积都一样。能变的是不同标签在**同一个新子点**上是否一起命中，进而实际历史分布也能变。

先固定负表，再指定各 $q$ 要测试的斜率，正表保留被测斜率，把其余零线的 $q$ 部合并到两个值。用实际正部时，可给每个 $q$ 额外列出 $q/1000$ 个斜率，连半径 $\sqrt q/200$ 的**全部**方向的准确阶也相同。若扩大到 $\lfloor\sqrt q\rfloor$，用小方框中两个点的差，已能查出任何一行的这种改动。用较少的指定方向还能得到实际二阶 $<.955$ 的整表。对任意给定 $f(p)=p^{o(1)},\ \eta(p)\to0$，后一个版本可使半径 $f(p)$ 内全部非零方向同时同阶且最终逐颗 $>p^{1/2+\eta(p)}$。低指数背景的 $3/4$ 结论也可与指定低位 trace 相同合用，见 (B26)，不要求它对增长方框有这个逐颗下界。

**至少改几颗。** 有固定余量的正表核若逐素数块密度有界，正面避开全部 targets 的那部分概率，必须被负表的改动行新增的命中点覆盖。若这些行 $H_p>\sqrt p$，每行在该核下至多有 $X^{-1/2+o(1)}$ 的质量。故晚窗翻成全覆盖至少要改 $X^{1/2-o(1)}$ 行。上述两种背景都能做到 $X^{1/2+o(1)}$，原有行数再多也不降低这个主幂。这里须有核的正余量，未由单独 (N) 推出改动下界。

## 4. 数值与重放命令

从仓库根运行。每个脚本开头说明重放入口。除已注明的 C++17、GMP 外只需 Python 3 标准库。各组可单独执行，长计算分开运行。

```sh
python3 -I -B analysis/wave4/tools/test_fibrekit.py
cd analysis/persistent/wall-20261223
for name in baseline targets caps overlap trees information common directions
do
    python3 -I -B -S "code/$name.py"
done
python3 -I -B -S code/overlap.py --direct
for name in shifted moments reflection halves thresholds switch light no_exponent shared packing whole quarter early three_quarters
do
    python3 -I -B -S "code/$name.py"
done
for name in macro_sieve band native_gap majority endpoints critical
do
    python3 -I -B -S "code/$name.py"
done
for name in cover model_bounds global_pair supply select_cover background twin_panel twin_directions multiple reserve high_order scaled_pool last_axis
do
    python3 -I -B -S "code/$name.py"
done
```

|检验|结果|细节|
|---|---|---|
|fibrekit、最大 incidence|15 项通过。另有 7264 颗的全目标轨道计数。|[TARGETS §4](TARGETS.md)、[MOMENTS §4](MOMENTS.md)|
|同轮重叠|51 对四类共 7676428 组 targets，191470 组原相加 Cauchy 下界失败。左右各自取最大后仍失败的有 20 个素数对与 parity 组合。光滑小窗 848 组指定最大 targets 中失败 0 组。|[ORDERS §§3–4](ORDERS.md) 的双重枚举和两份 CSV|
|可变顺序|真实 $105^2$ 环面八例，实核二阶有三例严格改善，正部有一例。|[ORDERS §5](ORDERS.md)|
|极光滑子窗|$X=2^{22}$ 时 $S_{.304}$ 有 2035 颗，$3\mid p-1$ 有 1451 颗。|[HALVES §7](HALVES.md)、[LIMITS §5](LIMITS.md)|
|有限同阶两表|$S_{.304}(10^9,1)$ 取 1248 颗，局部 $h=g=53$。负表 2809 点至少八重全盖。正表同目标只中 131 点，异号、同号所有目标最大 1300、2496 点。|[MULTIPLE §4](MULTIPLE.md)，有限例允许方向重复|
|逐颗超半版|2048 个子集缩尺选位最小数 37。另在 $D=1309$ 逐点核验 1713481 个局部输入的补点规则及 44 组两表 fibre。|[RESERVE §4](RESERVE.md)、[HIGHORDER §7](HIGHORDER.md)，这两项未枚举天文尺度的完整覆盖|
|指定低位与改动数|四类共 6853924 格低位置换验证。模 257 保护半径 15 时只改一行，最大覆盖由 66049 点降到 65794 点，(B22) 前两步恰取等。|[LAST §6](LAST.md)、[DISTANCE §2](DISTANCE.md)，缩尺例未满足逐颗超半|
|整窗反向检验|9468 次低位投影，652074 个整数分拆先按间隔筛选，30852 颗惰性标号做缩尺分组。另有 5528 颗做赋值。|[SHARED §4](SHARED.md)、[PACKING §3](PACKING.md)、[WHOLE §5](WHOLE.md)|
|提前报坏|96 棵树，16872 个未报坏父节点。另有九个及四个近等份的真实标号各 48 颗。|[EARLY §3](EARLY.md)、[THREEQUARTERS §4](THREEQUARTERS.md)|
|原生增量与端点|预筛取整 1718 步。六个窄段的最大一组 10270 颗光滑素数。16 颗 601 位二进制素数逐个除数核对。|[DIVISOR_INTERVAL §6](DIVISOR_INTERVAL.md)、[MAJORITY §6](MAJORITY.md)、[ENDPOINTS §4](ENDPOINTS.md)|

同一目录另行复算实际前缀和背景参照。

```sh
python3 -I -B -S code/twin_replay.py exterior
python3 -I -B -S code/twin_replay.py ordinary
python3 -I -B -S code/twin_replay.py excess
python3 -I -B -S code/twin_replay.py check
```

四份大程序输出与基线逐字节一致，首份含 $p\le10^7$ 的 332397 颗。各 SHA-256、范围、旧 `refined_cap.json` 输入和未重算部分均在 [OPPOSITE §5](OPPOSITE.md)。使用的是 P29–31 证明中的前缀和参照，不把 $0.892035$ 直接代进另一种归一化费用。

## 5. 走不通的路线及原因

1. 换非零点数公式或只提高矩数。$z=0$ 和 $b<1/3$ 的正比例子窗都能单独造成强制条件。按幂公式收费与有证据的逐素数平均必须区别。未从文献最优性作任何反推。
2. 只靠分拆或分岔增加轮数。同一路径的数字总数不变。只靠逐点去重确能省钱，但 (U2) 仍须同时适用于全部子集，(K7) 也没有排除覆盖。
3. 希望由大阶分布直接得到 (N)。同一颗的全部 fibre 点数也看不到不同标号在共同环面上的方向兼容性。把一切次数的代数高度当作已给输入同样不行，见 [POWER §1](POWER.md) 的 P55 下界。
4. 文献边界见 [SOURCES](SOURCES.md)。已核 Erdős–Murty 与 Pappalardi 两份原文。Agrawal–Pollack、Kurlberg–Pomerance、García–Voloch、Heath-Brown–Konyagin、Vyugin–Shkredov、Shkredov、Corvaja–Zannier 及 Ford 的其余定位均为 **UNVERIFIED**，不靠它们定案。没有声称已穷尽更新的进展。

## 6. 人工最该先查的三处

1. [RESERVE §§2–3](RESERVE.md) 与 [SCALED §§2–3](SCALED.md) 对任意临时子集的一致性，尤其分固定进程后的小导子、主项 $1/\varphi(4B)$ 和标记稀薄度的极限顺序。
2. [LAST §§3–5](LAST.md) 从每点成功概率到一张固定表，再到去重指派、(B14) 和正面的同历史并集费用。可先用 [MODEL §§3–5](MODEL.md) 核查不依赖这条新供给的 B(2) 版本。
3. [REFLECTION §§3–5](REFLECTION.md) 和 [HALVES §§4–6](HALVES.md) 的绝对值位置、条件化 Fourier 界与双式筛中的单次 $d/\varphi(d)$。这是加强 req 数字的独立依赖，B(2) 的基础版不需要它。

## 7. 唯一最好的下一步

在原生 $3,5$ 上找一个**能检测同支撑内多个方向同时出现**的必要限制，先测试能否排除 (K7) 尚允许的高重覆盖。最具体的靶子是 [COMMON (U2)](COMMON.md) 中只取短支撑子集、异号零线和补点的共同投影预算。单独强化固定比例的大阶结论不会区分这两张表。

```text
=== RESULT CARD ===
Claim ID: P-WALL-58
Lane / sub-task / target: A / 相反数据的最少改动 / P196 与 (N)
Headline (one sentence): 从有固定余量的实核翻成晚窗全盖，逐颗超半时最少改动的主幂是 1/2，逐状态 trace 也可以完全相同。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE
Exact statement(s): (B22) 给改动行的新增质量下界。改动处 H>√p 时至少改 X^(.5−o(1)) 行。对任意 f(p)=p^o(1), η(p)→0，存在两完整表对半径 f 的全部方向逐颗同阶、最终同时超 p^(.5+η(p))，单颗 τ_p(y;z) 及 (5) 逐项相同，任意晚 S(X,1) 中仅改 X^(.5+o(1)) 行，从二阶 <.955 翻成全盖。另一背景保留 (B15)、(K17) 与模型 req≤3/4、req₁=1/2。
Hypotheses / conditions (verbatim): 完整真实惰性素数，局部底数，前缀到 10^9。下界要正表有固定成功余量及逐块有界密度。正表对所有面板、parity 和固定目标；负表 c=01 一份固定 targets。存在起点未有效化。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8。R01/S1 §§3–4；P-WALL-24、29–30、32–33、42、47、50、56–57。
Proof location (section numbers of this report): DISTANCE.md §§1–4。
Most fragile step: 差集须用两表支撑并集的 inflation。对不同窗用互不相交的标记素数范围及同一历史中的二阶费用。
Numerical checks done (what, code location, result): code/last_axis.py 对半径 15 的改一行例在 (B22) 前两步恰取等值 320/66049，另核非平凡低位的新增质量和全部指数、费用常数。
What this does NOT show: 不能把下界前提换成仅有 (N)，不声称原生 3,5 的真值或 req 上界。两种背景的分布要求须区别。
Inputs still missing for the target: 排除同一批数字上分布极不均匀的重合方向，须用底数特有的算术。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 检验哪些跨标签关系能区别同一低位的两种联合律。
=== END CARD ===
```
