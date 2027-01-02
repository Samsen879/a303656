# 同一轮的命中与转移使用完全相同的坏点

## 1. 一个只用有限排序的上界（P-GRH-88 的不依赖 GRH 部分）

采用 [D-CRIT §§2–4、10](../../wave4/rounds/R01/S1-A-D-CRIT/report.md) 的核，$\delta_\ell=1/4$ 对 $\ell\le31$，以后取 $1/2$，$\kappa_\ell=1/(4\delta_\ell(1-\delta_\ell))$。旧集为 $p\le10^7$，新集为 $p>10^7$。在同一全体历史中记
$$
 t_\ell=\alpha_{V,\ell},\qquad a_\ell=\alpha_{O\cup V,\ell},
 \qquad n_*^2=\sum_{\ell\le q_*}\kappa_\ell\mathbb E t_\ell^2 ,
$$
其中 $q_*$ 是累计新集平方费用首次达到 $1/25$ 的轮，若没有这轮就已达到原 (12) 的目标。这里的 $t,a$ 均为给定先前点后的比例，不是布尔值。在 $q_*$ 及以前每一轮，新坏集 $E_\ell$ 都包含在总坏集 $F_\ell$ 中。对完整面板的一切 targets，按 [HISTORY (269)](HISTORY.md) 及 D-CRIT §10 的旧集证书，
$$
 \sum_{\ell<q_*}\kappa_\ell\mathbb E t_\ell^2<1/25,\quad
 \sum_{\ell<q_*}\kappa_\ell\mathbb E(a_\ell-t_\ell)^2<16/25.
                                                               \tag{290}
$$
后式用 $F_\ell\setminus E_\ell$ 包含于旧坏集。所有期望均在此前同一个 $P_{\ell^-}$ 下取。下文 §1 不使用 GRH。

取 $n\ge38$，整个面板的标签均 $\le2^n$，另给同一范围内任一批新素数的零线及各自非负有理权 $v_p$。使用 [RAYCAP §1.1](RAYCAP.md) 的 $H_\ell$，即在当前新点，过该点的零线权的最大值，空集给 0。**不需要假设这些线全在真实新坏集中。** 本篇只给出下列带交集的价格：
$$
 Z=\sum_{\ell\le q_*}\kappa_\ell\,
        \mathbb E_{P_{\ell^-}}\left[t_\ell
                   \int \mathbf1_{E_\ell}H_\ell\,d\mu_\ell\right].
                                                               \tag{291}
$$
这里 $\mu_\ell$ 是本轮两坐标的 Haar 均匀概率。所求的 (12) 本来就有 $t_\ell$ 因子。在以前的 (270) 用 $t_\ell\le1$ 并略去交集，可损失这一因子和本轮坏点将如何影响未来信息。

### 1.1 递推

可用所有 $\ell\le2^{n-1}$ 的奇素数。块大小为 $N=m_\ell^2$，其中 $m_\ell$ 是不超过 $2^{n-1}$ 的最大 $\ell$ 幂。因为 $D_p\le(p-1)/2$，这能按相同 lift 数补全全体面板的两轴。坐标用 $(2x+c_1,2y+c_2)$，它们在每个块上仍是双射。定义两个确定上界
$$
 A_\ell=\min\left(1,\sum_{\substack{p\le10^7\\q_p=\ell}}1/L_p\right),
 \qquad B_\ell=\min\left(1,\sum_{\substack{10^7<p\le2^n\\q_p=\ell}}1/L_p\right).
$$
两和只过惰性素数，$L_p=\ell^{v_\ell(D_p)}$。端点和未付类型的删项都**不能**限制第二个和，因为早先的全体历史包含它们。D-CRIT (1) 给 $a_\ell-t_\ell\le A_\ell,\ t_\ell\le B_\ell$。

给定非负有理数 $\beta,\rho,\sigma$，将终末以后的值置零。依次从大素数向小素数递推，给定更早的坐标前缀，令 $H_i$ 为第 $i$ 个当前点的 $H_\ell$，$W_i$ 为该点的下一层值，$1\le i\le N$。取整数组合
$$
 0\le T\le A\le N,\qquad T/N\le B_\ell,\qquad
     (A-T)/N\le A_\ell,\qquad t=T/N,\quad a=A/N .
$$
此处 $A$ 为点数。用
$$
 (r,c)=
   \begin{cases}
   (1/(1-a),1/(1-a)),&a\le\delta_\ell,\\
   (I(\ell),I(\ell)\delta_\ell/a),&a>\delta_\ell .
   \end{cases}
$$
这两个数在每个点给密度 $r-c\mathbf1_{F_\ell}$，包括 $a=0,1$。对当前值取以下两行的所有可能值的最大者，第一行取所有 $|E|=T$，第二行取所有 $E\subseteq F, |E|=T, |F|=A$。
$$
 \begin{split}
 &\kappa_\ell \left(t\frac{\sum_{i\in E}H_i}N-\beta t^2\right),\\
 &\kappa_\ell \left(t\frac{\sum_{i\in E} H_i}N
               -(\beta+\rho)t^2-\sigma(a-t)^2\right)
              +\frac1N\left(r\sum_i W_i-c\sum_{i\in F}W_i\right).
 \end{split}                                                       \tag{292}
$$
首行对应本轮停止，第二行对应继续。第一行的最大者取最大的 $T$ 个 $H_i$。令 $W_\varnothing$ 为计算出的首层值，定义
$$
                 \mathcal H_{\beta,\rho,\sigma}(v)
                     = W_\varnothing+(\rho+16\sigma)/25.
$$
则
$$
 \boxed{\quad Z-\beta n_*^2\le\mathcal H_{\beta,\rho,\sigma}(v)
              \ \le\ \mathscr D_\rho(v)+16\sigma/25 .\quad}        \tag{293}
$$
其中第二不等号可改为 $\mathcal H_{\beta,\rho,\sigma}(v)\le\mathcal H_{0,\rho,0}(v)+16\sigma/25\le\mathscr D_\rho(v)+16\sigma/25$。

**证明。** 在实际 $q_*$ 取首行，再向前每轮取第二行中的实际 $E_\ell,F_\ell$。最后两项正是用真实条件核传递的下一层期望。由后往前迭代再用 (290)，即得第一不等式。这里允许在不同前缀自行选择早停，扩大了上界。若某块对全部 $H$ 都无影响，可略去该块，因为以 $T=A=0$ 原样传递后续常值，所有惩罚均非负。第二式中先放掉 $\beta,\sigma$ 的扣款。剩下的奖励至多 $\kappa_\ell\int H_\ell$。对继续的一行，$1-1/r\le a\le A_\ell+t$；以 [HISTORY §1.1](HISTORY.md) 的插值 $K_\ell$，有 $K_\ell(r)\le\kappa_\ell t^2$。按最大密度 $r$ 的上尾平均计未来值，所得上界即 (270) 此步。首行也被 (270) 取 $r=1$ 支付，因为未来值非负。逐层代入得证。不假定实际 targets 允许任意选择 $E,F$。

### 1.2 固定数量的有限排序

对固定 $T,A$，令 $u_i=\kappa_\ell t H_i,\ w_i=cW_i$，按 $u_i$ 不增排，平手用任意固定次序。以下 $\operatorname{Top}_d$ 和 $\operatorname{Low}_d$ 取指定表最大、最小 $d$ 项的**和**，0 项之和为 0。第二行的可变部分乘 $N$ 为
$$
 \max_{E\subseteq F}\Big\{\sum_{i\in E}u_i-\sum_{i\in F}w_i\Big\}
 =
 \begin{cases}
 -\operatorname{Low}_A(w),&T=0,\\
 \displaystyle\max_{T\le k\le N-A+T}\bigg\{u_k-w_k+
 \operatorname{Top}_{T-1}\big((u_i-w_i)_{i<k}\big)
 -\operatorname{Low}_{A-T}\big((w_i)_{i>k}\big)\bigg\},&T>0.
 \end{cases}                                                      \tag{294}
$$
最大值左边限制 $|E|=T,|F|=A$。固定 $F$ 后，把 $E$ 换成 $F$ 中最早的 $T$ 个不减分。若最后一个入选为 $k$，前后两段的最优选择互不牵制，故得上述排序。可以直接使用 [RAYCAP (263)](RAYCAP.md) 的重数表按等值点批量处理，但不能把一个重数当成一个点。所有比较都是整数或分数比较。

### 1.3 重放

~~~sh
python3 -I -B -S code/hitflow.py
~~~

* 在 $2\le N\le7$ 的合成表、两种 $\delta$ 上，对全部 $T,A$ 用每点三选一穷举，1392 组与 (294) 逐一相等。
* 用 [CAPPED §3](CAPPED.md) 的同一小面板（3、5、7 三轮，块边长 9、5、7），人工分四种新旧集，每次按该分法另算 $A_\ell,B_\ell$。四种 parity 各取三组 $\beta,\rho,\sigma$。直接用 fibrekit 及 (291) 的交集在真实核下计算，依次把每轮当停止轮，核对 (292) 逐前缀递推结果的全局上界，共 144 次通过。此处仅检查 (290) 代入**之前**的净值，不能在小面板上套用大面板的预算。
* 上述 48 组首层值与 (270) 的首层值对比，36 组严格小，其中 12 组完全不用扣款。这里的旧目标和新目标均一次预定。小试提升的数值不能直接作为对大素数余项的扣款。

## 2. 一个无需模型参照的算术输入（P-GRH-88 · CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

以下只在 [ALLOWANCE (215)](ALLOWANCE.md) §1.1 的各三元组两域，及 [POWER (286)](POWER.md) §1.1 的 $(m,u,v),(m,v,u)$ 两域、$m=[u,v]$，调用 GRH，包含前者列出的 $(1,1,1)$ 第一域的 RH。给出的是**充分输入**和严格归约，不假定模型能预测全部真标签。

### 2.1 量词和算术

给定整数 $n\ge38$，一次固定 $c=(c_1,c_2)\in\{0,1\}^2$。前缀 $P$ 是全部 $10^7<p\le2^{38}$ 的惰性素数，余下的候选是 $2^{38}<p\le2^n$ 的全部惰性素数。按 [HISTORY §4.1 (289)](HISTORY.md) 的 $G^+$ 取四个系数 $s_{i,p},g_{i,p}$，含该节最后的取小，$i=0$ 是零类型，$i=1$ 是非零类型。保留 $a_*=.001642$。对每颗候选，用下列三份变量：
$$
 0\le \lambda_{0,p},\lambda_{1,p},\eta_p\le1,\qquad
                       \lambda_{0,p}+\eta_p\le1 .
$$
两个类型的投影和一次和各只需预留较大者。令
$$
 \begin{split}
 z_p'&=\max(g_{0,p}\lambda_{0,p},g_{1,p}\lambda_{1,p}),\\
 u_p&=\max(s_{0,p}(1-\lambda_{0,p}-\eta_p),
           s_{1,p}(1-\lambda_{1,p})),\quad v_p=g_{0,p}\eta_p,\\
 U_{qe}&=\sum_{\substack{p\ {\rm 候选}\\q_p=q,\ e\mid r_p}}
                                       I(r_p) z'_p/D_p,\qquad
 C_1=\sum_{p\ {\rm 候选}}\kappa_{q_p} I(r_p) u_p/D_p .
 \end{split}                                                       \tag{295}
$$
$z'_p$ 是估价权，不是目标。依 [MIXED (234)](MIXED.md) 取前缀向量 $v^P=V(r,\gamma/D)$，这里 $\gamma$ 按该文 §1 前缀的固定规则，$Y_q$ 为 **(9) 原价** 在 $P$ 的该轮之和，含 $\kappa_q$。按 [DIFFERENCE §1](DIFFERENCE.md)，$q$ 处的内积为 $\sum_{e}\kappa_q j(e)x_{qe}y_{qe}$，其中 $j(e)=\sum_{d\mid e}\mu(e/d)d/I(d)$。定义
$$
 \begin{split}
 y_q&=\min\{\sqrt{Y_q},\ \|v^P\|_q\},\\
 K^2&=\sum_q\left(y_q^2+\|U\|_q^2+
       2\min\big(y_q\|U\|_q,\langle v^P,U\rangle_q\big)\right),
 \qquad K\ge0 .
 \end{split}                                                       \tag{296}
$$
只需 $P$ 与候选的支撑，量均为非负实代数数。可以将 $q$ 合并，合并后的 $y$ 用同一公式对组范数及原价和开方，或只取原价开方并只用 Cauchy 的交叉项，均为充分上界。

**单一算术命题 $\mathbf S_{\rm hit}$（未证）。** 对每个上述 $n,c$，存在全体 (295) 的变量以及 $0\le\beta<1$, $0\le\rho,\sigma\le1$，全部为 $2^{-6n}$ 的整数倍，使
$$
 \boxed{\qquad
       a_*+K+5C_1+5\mathcal H_{\beta,\rho,\sigma}((v_p)_p)
                                   <(1-\beta)/5 .
 \qquad}                                                          \tag{297}
$$
无须有对 $n$ 一致的严格间隙。每个 $n,c$ 只有有限次比较。(292) 是只读**零线方向权表**的排序，不用逐素数选择目标，不读取实际历史。可用 $\eta=0,\ \beta=\rho=\sigma=0$ 跳过该步。网格只为给出完全有限的定义，不要求以穷举执行。

### 2.2 条件定理和证明

在 §2 的假设下，$\mathbf S_{\rm hit}$ 给出 D-CRIT (12) 新集平方费用 $<.04$，因而给 (N)。此外 [HISTORY (288)](HISTORY.md) 第一行的 (274) 蕴涵 $\mathbf S_{\rm hit}$。本节没有用 (274) 作为必要条件。

**证明。** 若有反例，取 $q_*$ 如 §1，$n$ 大到容纳原始全体面板。选 (297) 的分配，在同一真实历史上工作。把原新集并集比例 $t_\ell$ 与自身作内积。已付类型用 (215)、(286) 在与 $t_\ell/n_*$ 的内积中付至多 $a_*$，因为 $n_*\ge1/5$，并始终保留全部较早目标。低位变长只复制各个 lift。

对其余候选在真实类型 $i$ 上，以 $\lambda_{i,p}$ 倍事件指示作投影项。在本轮取 Haar 平均后，前缀并集与这些投影项之和的实际范数至多 $K$。确实，按 (234) 前缀自身受 $y_q$ 控制。按 [CAPPED (184)](CAPPED.md) 和 POWER §1，任意投影对由条件二阶矩和低位共同模数计，非负加权后至多 $\|U\|_q^2$；投影项与前缀间也可用 $\langle v^P,U\rangle_q$，实际范数直接 Cauchy 则给另一项。所有和扩大到全部候选和全部前缀只增上界，无须所选面板有这些标签。一次项系数非零类型取 $1-\lambda_{1,p}$，零类型取 $1-\lambda_{0,p}-\eta_p$，用 (184) 均值与 D-CRIT (4) 后至多 $C_1$，乘 $t_\ell\le1$ 仍然成立。

最后在任何命中当前未付零类型的点，该颗剩余的 $\eta_p$ 由 $\mathbf1_{E_\ell} H_\ell$ 支付。因为只需覆盖**并集**指示函数，在重叠点可取任何一颗被命中的标签；已计投影项和一次项均非负。其它已付标签和前缀也可重复覆盖这些点。将上述点态式在新块取 Haar 平均再乘 $t_\ell$，即有
$$
 n_*^2\le n_*(a_*+K)+C_1+Z
       \le n_*(a_*+K)+C_1+\beta n_*^2+\mathcal H_{\beta,\rho,\sigma}.
$$
用 (293) 且 $C_1,\mathcal H\ge0$，除以 $n_*$ 即与 (297) 矛盾。全过程没有更改原来核、阈值或旧集预算。

**与有参照的归约比较。** 假设 (288) 第一行的 (274) 成立。对给定 $n,c$ 取该网格的分配，令 $\lambda_{0,p}=\lambda_{1,p}=\lambda_p$，$\eta_p,\rho$ 原样取，$\sigma=\beta=0$。按 (295) 有 $u_p\le x_p s_p+\eta_p s_{1,p}$。由 (293)，$C_1+\mathcal H_{0,\rho,0}\le C_{\rm hist}$。记
$$
 d=\|(U-B(7n^2))_+\|_{\mathcal J},\qquad
 \Delta=.0460+2^{1-2n}<.046001.
$$
这里 $B(7n^2)$ 用 (248)，且 $d+5C_{\rm hist}\le\Delta$，$U\le T(b)+(U-B(7n^2))_+$。将 (296) 按 HISTORY §4.2 同样分组。普通组用 Cauchy，混合组用投影内积，则 [MIXED §3.1](MIXED.md) 给 $K^2\le A+2d\sqrt R+d^2$。故 (297) 左边至多
$$
 .001642+\sqrt{.022656224945958+2\cdot.046001
              \sqrt{.024975891416104}+.046001^2}<.199916 ,
$$
用的仍是 $R\ge A$ 时把 $d$ 提高到 $\Delta$ 的单调性。这也证明只使用有限的网格变量不影响这条蕴涵。

(297) 还允许把零类型完全交给 (292)，把非零类型放进投影或一次项，或在每颗使用不同的份额。因此 (289) 在两种类型并存时也能发挥作用。它依旧要求估计真正底数下的剩余素数。对 [REPEATED](REPEATED.md) 的形式表而言，其原核已经违反 (12)，改动的零标签不能用 (286) 移出。因此若 (297) 在该表也成立，只取改动零线，直接用上述不含 GRH 的点态和转移证明，连 $a_*$ 也不必动用，就会与 (276) 矛盾。

### 2.3 可先检验的特例

同时取 $\lambda_0=\lambda_1=1$、其它份额和三个扣款都为零。从 (296) 和 [BRIDGE §8](BRIDGE.md)，若 $p>2^{38}$ 的全部剩余 $U$ 在每个 $n,c$ 都有
$$
              \|U\|_{\mathcal J}\le .1021 ,
$$
就足以给 (297)，因为 $.001642+\sqrt{.009264327851967869}+.1021<.2$。这个特例只需素数、两阶、(286) 的混合关系和符号，不用逐方向求交。事实上还可以全取 $\Gamma_p$、不删项、不用 $a_*$，得到另一条充分输入 $\|T(\sum_{p:D_p=D}\Gamma_p)\|\le.1037$（和式只含 $p>2^{38}$ 的候选），此时完全不需零点假设。这里列出的是与 §1 同单位的对照，均未断言成立。
