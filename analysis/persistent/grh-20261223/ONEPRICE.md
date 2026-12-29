# 让不同共同阶的价格受同一向量约束

## 1. 一条同时涵盖两个起点的条件（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

固定 [D-CRIT §10 (12)](../../wave4/rounds/R01/S1-A-D-CRIT/report.md) 的原 schedule C、任一 parity $c$、一颗一次选定的目标及新旧共同历史。所有无穷范围只取惰性素数。沿用 [DUALORDER (2532)–(2539)](DUALORDER.md) 的逐颗数据和类型筛选，特别是 $p>2^{256}$ 的保留类型、$b_i,G_i,L_{pi},\Phi_{pi}$。以下不要求先证任何逐阶人数界。新合并是有限维不等式，原已付项的 GRH 见 [USEFIELDS](USEFIELDS.md)，其中包括 (2496)、(2507) 和 (2522)。后文替换已付表时依所选版本增加同表所列的调用。

### 1.1 同一份报价

对奇素数 $q$，坐标为正奇数 $e$，$P^+(e)<q$，约定 $P^+(1)=1$；$j(e)=(\mu*(n\mapsto n/I(n)))(e)>0$。以下 $j(e)$ 不表示窗号。令实数 $w_q,t_{qe}$ 均有限支撑，满足
$$
   w_q\ge0,\quad\sum_q w_q^2\le1,\quad
   0\le t_{qe}\le5,\qquad
   \kappa_q\sum_e t_{qe}^2/j(e)\le w_q^2\quad(\forall q).             \tag{2575}
$$
对奇整数 $D=q^a r>1$，$q=P^+(D)$，$(q,r)=1$，$K_D=\kappa_q I(r)$，置
$$
  S_D(t)=\sum_{e\mid r}t_{qe},\qquad
  \lambda_D(t)=K_D S_D(t)/D,\qquad
  Z_c(t)=\sum_{p>2^{256}}\max_i\Phi_{pi}(\lambda_{D_p}(t)).         \tag{2576}
$$
空集最大值为 0。最后一和是非负项，允许为无穷。引入的变量只有 $w,t$，不能再为每个 $D$ 单选一个价格。$\Phi_{pi}$ 在 $\lambda\ge5K_D/D$ 后恒定，因 $a_i/G_i\le5K_D/D$ 和 (2542)。

对 $Y=2^{41},9\cdot2^{40}$，令 $g_{Yq}^2$ 为 [PAIDMIX (2572)](PAIDMIX.md) 的该 $q$ 项，取区间 $(Y,2^{256}]$。用 [BARE (1608)](BARE.md) 的 $\Gamma_p$，置
$$
  V_Y(w,t)=\sum_q\min\left\{g_{Yq}w_q,\
       \sum_{\substack{Y<p\le2^{256}\\q_p=q}}
            \frac{K_{D_p}\Gamma_p}{D_p}\min(5,S_{D_p}(t))\right\}.    \tag{2577}
$$
这里用第一项时允许放弃第二项。第二项跨桥段和无穷段共用 (2575)。

### 1.2 已付项只看 32 个分量

取 [PAIDMIX §2](PAIDMIX.md) 的 32 个 top 区间 $\mathcal I_\nu$，$\omega_\nu=(\sum_{q\in\mathcal I_\nu} w_q^2)^{1/2}$。按该文 §§2.1、4–7 中所选起点 $Y$ 对应的 P、A、B、R 四类，**不列 H 类**。每行已给定类别 $d_s$、支撑 $S_s$ 和上界 $Y_s$，$Y_s$ 是平方价，与起点 $Y$ 区分。令
$$
 \begin{split}
  \mathcal P_{Yc}(w)
    &=\max_y\sum_{\nu=0}^{31}\omega_\nu
          \sum_{d\in\{\mathrm P,\mathrm A,\mathrm B,\mathrm R\}}
                     \sqrt{\sum_{s:d_s=d} y_{s\nu}},\\
  y_{s\nu}&\ge0,\qquad y_{s\nu}=0\ (\nu\notin S_s),\qquad
          \sum_\nu y_{s\nu}\le Y_s .
 \end{split}                                                         \tag{2578}
$$
这是紧集上的有限运算，可以把根号换为非负变量和平方约束。给定正数 $v_{d\nu}$（只在可能支撑处需要），用
$$
 \mathcal P_{Yc}(w)\ \le\ \frac12\sum_{d,\nu}v_{d\nu}\omega_\nu^2+
                \frac12\sum_sY_s \max_{\nu\in S_s}\frac1{v_{d_s\nu}} \tag{2579}
$$
即可作上界，因 $2\omega\sqrt z\le v\omega^2+z/v$。取 PAIDMIX (2552) 的 $D_{0c}$，其中 $E_0=0$。

**定理。** 以下一条算术输入连同开头的 GRH 足以推出原 (12)、(N)、LP，附加 A2、V 得 [REPORT §3.1](REPORT.md) 的密度结论，
$$
 \boxed{\quad
 \forall c,\ \forall (w,t)\ \text{满足 (2575)},\qquad
   D_{0c}+Z_c(t)+
      \min_{Y=2^{41},\,9\cdot2^{40}}
       \{\mathcal P_{Yc}(w)+V_Y(w,t)\}\ \le\ .2-10^{-15}.
 \quad}                                                              \tag{2580}
$$
没有证明此输入。它只检查 $p,h,g$ 及给定底数的符号，不要求知道历史、方向、目标或验证某个 $p$ 上的最优份额。也可对 $Z_c$ 的每个有限截断要求同一不等式。固定 $w,t$ 时其它各项不随截断改变。

## 2. 证明

在原面板第一次完成一轮而新集平方价达到 $1/25$ 时，用这轮为止的实际新并集比例，除以其范数 $n\ge1/5$ 得非负检验函数 $F\le5$。每个 $q$ 上取 $w_q=\|F_q\|$，内积均使用该轮的 $\kappa_q P_{q^-}$。于是 $\sum w_q^2=1$。先对所有可能进入任一桥段的实际单颗和无穷段中未付的实际类型同时应用 [CAPPED §1.1](CAPPED.md) 的 (184)–(185)，以单个 $q$ 为组。有限面板只需有限多个组。桥段用 $b=\gamma=\Gamma_p$，由 (173) 满足 (184)；无穷段用 $b=b_i,\gamma=G_i$，由 (2535) 满足 (184)。因此有**一个**满足 (2575) 的 $t$，使所有这些单颗的实际条件比例 $\tau_p$ 满足
$$
  \langle F,\tau_p\rangle\le
       \min\{5K_D b/D,\gamma\lambda_D(t)\}.                          \tag{2581}
$$
此界在后面选系数、选端点以前已对每颗成立。桥段还可以在每一轮独立用 (1875) 的平方界，故付 (2577) 足够。

对余下每颗实际类型，按 (2539) 中 $\Phi_{pi}(\lambda_D(t))$ 的最小点取 $s_p$。其中 $s_p$ 的部分按 DUALORDER §3.2 取 $x_p=\min(s_p,1/(2000t_i^*))$，仍用 (2537) 及 (2512) 的同一条切线，按 (2522) 只付一次常数和 $W_p$。扣除这些已付项后剩 $L_{pi}(s_p)$。其余 $1-s_p$ 按 (2581) 的第二项收取。所以合计至多 (2576)。这里允许 $s_p$ 依赖同一历史导出的 $t$，因为 (2537) 对任一组同时选定的绝对份额均成立；没有改变任何目标或筛序。原 PAIDMIX 中由 $H^{(m)}$ 支付的部分亦已在这里计算。

最后对 P、A、B、R 逐类逐段限制实际向量。使用投影上包时，只需其逐段内积的 Cauchy 上界，因同一 $F$ 的各段范数仍为 $\omega_\nu$。每段用 Cauchy 乘以 $\omega_\nu$，每类分配平方价按 PAIDMIX §2.1 的实际非负和及 (2551) 可取 (2578) 的某个可行 $y$。于是对两个 $Y$ 都有 (2580) 左边去掉最小号前的上界。取小后得 $n<.2$，矛盾。这里同一轮内的并集始终由所分配的非负单颗或已付组覆盖。没有把不同的历史做直和。

## 3. 为何旧的四种共同阶额度都还有效

把 (1993) 的和限于 $q\in\mathcal I_\nu$ 记作 $\mathcal E_\nu$。对每个非负 $H$ 可用
$$
  \sum_{D:q_D\in\mathcal I_\nu} H(D)\lambda_D(t)
       \le\omega_\nu\sqrt{\mathcal E_\nu(H)}.                        \tag{2582}
$$
由 (2575) 对 $\kappa_q\sum_{D:q_D=q,e\mid r} I(r)H(D)/D$ 与 $t_{qe}$ 作 Cauchy，展开后用 $\sum_{e\mid(r,r')}j(e)=(r,r')/I((r,r'))$，即得 (1993)。先作有限和，再单调取极限。没有在真实事件的核上假设正定性。

固定 $m,c$。取 $\lambda=\min(\lambda_D(t),5K_D/D)$ 代 (2539) 可得
$$
 Z_c(t)\ \le\ \sum_D R^{(m)}_{D,c}+
                          \sum_D H^{(m)}(D)\lambda_D(t).
$$
后一和按 (2548) 分为有限阶梯及 $H_1,H_2$；后两项由 (2582) 全计至多 $E_m$。有限阶梯用 (2582) 并按 PAIDMIX §2.1 第 5 项的细分先取每个 52 段内的三角上界，再按实际支撑将其平方价分配到 32 段。这给 (2578) 同形的一类 H。把它与原四类合在一起，先对 $\omega$ 作 Cauchy，再用 (2550)，上界为 $B_{mc}$。最后 $V_Y\le\sqrt{G_{\rm ax}(Y,2^{256})}$。故有 (2553) 余量至少 $10^{-15}$ 的任何一行 (2549) 或 (2573) 都蕴涵 (2580)，允许逐列不同。还允许根据 $w,t$ 再选行。原 (2549)、(2554)、(2573) 和 PAIDMIX §§6–7 表均满足所需严格余量。由于 (2582) 在公共坐标上使用，退回 H 的价格时不要求每一阶分别用完额度。

## 4. 一维逐阶检验也能保留部分限制（P-GRH-126 续，CONDITIONAL）

这里给 (2580) 的一个独立可算上界。每个 $q$ 选一个 $3/4\le z_q\le 2$；不是每个 $D$ 各选。按 [FLATROW (1344)](FLATROW.md) 对固定 $q$ 取该 $z_q$ 的 $f_\ell,c_\ell,H_\ell$。定义
$$
 \begin{split}
   A_D&=\frac{\kappa_q}{D(q-1)}
                  \prod_{2<\ell<q} c_\ell\prod_{\ell\mid r}H_\ell ,\\
   \boxed{\qquad\sum_{D:q_D=q}\frac{\lambda_D(t)^2}{A_D}
                         \le w_q^2 .\qquad}                          \tag{2583}
 \end{split}
$$
只在本节 $A_D$ 表示这一行的系数。所有 $\ell$ 乘积只过素数。

**证明。** 对固定 $q$，设 $K_{DD'}$ 是 (1993) 的有序核，$f_D=\prod_{\ell<q,\ell>2} f_\ell(v_\ell(r))$。有 $\sum_{D'} K_{DD'}f_{D'}/f_D=A_D$，因为 $q$ 的幂在第二端加成 $1/(q-1)$，其它各处正是 (1344) 的全行，各处几何和有限。对有限非负列 $u$ 用
$$
      2u_Du_{D'}\le u_D^2 f_{D'}/f_D+u_{D'}^2 f_D/f_{D'}
$$
可得 $\mathcal E_{\{q\}}(u)\le\sum_D A_Du_D^2$。应用 (2582) 的单素数版本，取 $u_D=\lambda_D(t)/A_D$，先截于任意有限子集，两边约去同一个平方根，即得 (2583)。这只用 (1344) 中的几何求和，不需 (1346) 的素数估计。

### 4.1 可以直接替换原余额条件中的左边

对给定 $m,c$，设 $\varepsilon_q\ge0$。仍取 (2539) 的 $G_i,\Phi_{pi}$ 与 (2548) 的共同阶额度，计算
$$
 \widetilde R_{D,c}^{(m)}
   =\max_{0\le x\le 5K_D/D}
     \left\{\sum_{p:D}\max_i\Phi_{pi}(x)
      -H^{(m)}(D)x-\frac{\varepsilon_q x^2}{2 A_D}\right\}.           \tag{2584}
$$
各 $D$ 一维、分段至多二次，同 DUALORDER §3.1。对代数输入可比较实代数数；无穷和仍指非负部分和的上确界。取 $\eta>0,\ 0\le\varepsilon_q\le\eta$；$\varepsilon_q=\eta$ 仅许在 $g_{Yq}=0$，相应 $0/0$ 作 0。则在 §1 逐字 GRH 下，满足
$$
 \boxed{\quad
  \frac{\eta}2+\frac12\sum_q\frac{g_{Yq}^2}{\eta-\varepsilon_q}
      +\sum_D\widetilde R_{D,c}^{(m)}\ \le\ b_{mc}(Y)
 \quad}                                                              \tag{2585}
$$
即足以替代 (2549) 或 (2573) 的该列。每列仍可单选 $m,Y,\eta,(\varepsilon_q),(z_q)$，$b_{mc}(Y)$ 为 PAIDMIX §§6–7 的任一适用余额。新项只依赖整数阶，未出现投影向量或方向。

**证明。** 同 §3，用 $x=\min(\lambda_D(t),5K_D/D)$ 代入 (2584)，退回共同阶额度的总价和原来一样。多出的 $\varepsilon_q x^2/(2A_D)$ 在同一 $q$ 上由 (2583) 只需 $\varepsilon_q w_q^2/2$。在 (2577) 用
$$
      g_{Yq} w_q\le
         \frac{g_{Yq}^2}{2(\eta-\varepsilon_q)}
              +\frac{\eta-\varepsilon_q}2 w_q^2 .
$$
加总并用 $\sum_q w_q^2\le1$。这给 (2580)。使用的 GRH 清单完全同 §1，没有对未知的 $q$ 级别平方和再用渐近式。

### 4.2 无须知道桥段的逐轮分布

写 $G=G_{\rm ax}(Y,2^{256})$。若只使用 $G$ 的上界 $B^2$（$B>0$），取 $\eta=B+\varepsilon$，在 $q\le2^{255}$ 取 $\varepsilon_q=\varepsilon\ge0$，在更高的 $q$ 取 $\varepsilon_q=\eta$。因为桥段有 $q\le D\le(p-1)/2<2^{255}$，(2585) 左边只需检查
$$
                   B+\varepsilon/2+\sum_D\widetilde R^{(m)}_{D,c}.     \tag{2586}
$$
特别取 $\varepsilon=0$，在高于 $2^{255}$ 的 top 免费保留严格的二次扣除。若从前的输入成立，取 $B=\sqrt G$ 即可（$G=0$ 时另用 §3）。对所有 $\varepsilon_q>0$，$\widetilde R<R$ 当且仅当原 $R>0$，因为 $x=0$ 只给零，有限闭区间上的非零最大值必在某个 $x>0$ 取到。还有简化上界
$$
 0\le\widetilde R_{D,c}^{(m)}
 \le \min\left\{R^{(m)}_{D,c},\
    \frac{A_D}{2\varepsilon_q}
       \left[\sum_{p:D}\max_i G_i(1-\sigma_{pi})-H^{(m)}(D)\right]_+^2\right\}.
                                                                        \tag{2587}
$$
在 $\Phi$ 中试 $s=\sigma_{pi}$ 后对抛物线直接取大即得。这里增量很小时只付其平方。例如只有零型的 $D$，把方括号正部记作 $E$，当 $\varepsilon_q>0,\ E>0$ 时，(2587) 的第二项与 $5K_DE/D$ 之比为
$$
       \frac{E}{10\varepsilon_q(q-1)}
        \prod_{2<\ell<q}c_\ell
        \prod_{\ell\mid r}\frac{H_\ell}{I(\ell)} .
$$
不会因单独一个 $D$ 上有超额就必须从头按一次和收费。但这些式子仍没有排除很多阶同时有很大的超额。

## 5. 全体归一化迹的逐模误差能否保证 (2580)（P-GRH-142 续，CONDITIONAL）

沿用 §1 逐字 GRH 及 [JOINTTRACE §§1、3、5–6](JOINTTRACE.md) 供给真位置和保留区间的完整用域。取其中的 $j_0\ge2^{2^{2000}}$、$V_0=j_0\log2$ 以及 (2229) 的同一张变动表。按 [DUALORDER §4](DUALORDER.md) 的约定，只在这些位置 $E$ 计算 (2576)，符号与低位按那里的局部底数，得到 $\widetilde Z_{10}(E,t)$。则存在一份满足 (2575) 的实数 $w,t$，使
$$
                 \widetilde Z_{10}(E,t)>\exp(V_0^{3000}/3).           \tag{2588}
$$
特别是允许在 (2580) 的两个起点间选择、任意使用 (2583) 的 $z_q$，都不能仅由 (2231) 等逐项保留的约束排除该情形。

**证明。** (2547) 证明中 (2230) 给出的检验函数在全部改动轮上仍是非负单位向量且不超过 5。对这些位置只用零型，$b_0=G_0=1$，且均满足 (2532) 和 $C^6>X$。应用 CAPPED §1.1，得到同时适用的 (2581)，无须 H 类。像 §2 一样取 $\Phi_{p0}$ 的最小点。对所选 $s_p$ 部分用 (2537)，其中没有已付第二类，取 $s_2^2=0$；这一步只用位置是素数和 $D\mid M$。把剩下的份额用 (2581) 合并。
$$
  \exp(V_0^{3000}/2)<\mathcal N_{\rm changed}(E)
    \le .00005+\sum_{p\in E}w_p+\widetilde Z_{10}(E,t),
    \qquad \sum_{p\in E}w_p<X_0^{-.11}.
$$
这里 $w_p$ 为 (2539) 中 $5W_p/M$ 的单颗折扣，与 (2575) 的轮变量 $w_q$ 无关。最后的估计逐字用 (2547) 的约数上界；没有对改动后的表用 (2507)。于是有 (2588)。由于 (2578) 和 (2577) 非负，该有限截断已超出 (2580)。此证明不依赖 H 价或新的 GRH 调用。

这是一条有关**哪些估计不够**的结论。那些位置并没有继续取固定 $3,5$ 的全部局部值。本文没有证明真实 Dedekind zeta 的 GRH 不能逻辑推出 (2580)，也没有找到原 (12) 或 T 的反例。

## 6. 数值与重放

### 6.1 真实小阶上的共同约束（P-GRH-115 续，FINITE COMPUTATION）

对 [RARE §1](RARE.md) 使用的 $10^7<p\le 2^{39}$ 样本，取 $C\ge513$ 的全部 12383 颗，再按相同 $D$ 补进 $C\le511$ 的 1617 颗。先用 fibrekit 逐颗复算阶和 top，核阶的所有素因子商的幂测试。这里**不**把 (2539) 的 $p>2^{256}$ 公式套到小素数上。只比较它的共同检验约束，把每个允许的标签赋零型的简单价格 (183)，不扣 $W_p$，不用 Schur 分配。全体组忽略符号，另三组按 (2532) 的可解性，00 为空。记每阶人数 $N_D$。所核的两个对象分别为
$$
 \begin{split}
  B_{\rm sep}
    &=\sum_D \frac{K_D N_D}D\min\{5,\sqrt{r/K_D}\},\\
  B_{\rm joint}
    &=\max_{(2575)}\sum_D \frac{K_D N_D}D\min\{5,S_D(t)\}.
 \end{split}                                                         \tag{2589}
$$
第一行就是每阶分别最大化，由 (187)；第二行只保留表中出现的坐标即可。以下界均为 $10^{-15}$ 单位。

|parity|颗数|阶数|坐标数|$B_{\rm sep}$ 下界|$B_{\rm joint}$ 下界|$B_{\rm joint}$ 上界|
|---|---:|---:|---:|---:|---:|---:|
|全部|14000|12383|67096|4625132202961|1103983303781|1103983303782|
|01|5605|5214|23893|1542712521288|555845558334|555845558335|
|10|9730|8824|55133|3233531692540|827601908029|827601908030|
|11|7613|7095|43853|2900780669455|908509258611|908509258612|

**证书。** 取 $L=2^{80},\,U=2^{24}$。按 $l_D\le L N_D I(r)/D\le h_D$ 下整和上整，选整数 $0\le y_D\le l_D$。记 $x_{qe}=\sum_{D:q_D=q,e\mid r} y_D$，$J_e=Uj(e)$。程序对每个 $J_e$ 的整除及 $\sum_{e\mid r}J_e=Ur/I(r)$ 都有检验。令 $B$ 为使 $\sum_{q,e}\kappa_q J_e x_{qe}^2\le UB^2$ 的最小正整数。则
$$
    \sum_D\frac{\kappa_q l_D}L\min\{5,S_D(t)\}
    \ \le\ B_{\rm joint}\ \le\
              \frac{B+5\sum_D\kappa_q(h_D-y_D)}L ,
    \qquad t_{qe}=\min(5,J_e x_{qe}/(UB)).
$$
左边的 $t$ 满足 (2575)，右边只对 $y_D$ 走 Cauchy，其余直接用 5。坐标迭代时试图使 $\sum_{e\mid r}J_e x_{qe}$ 接近 $5UB$，每次夹回整数区间。最后从零重算所有 $x_{qe}$ 验上下界，不要求迭代的最优性。样本上两侧取整只差 1。这里的倍率不外推到真无穷段。

### 6.2 行约束与扣款的检查

[orderquad.py](code/orderquad.py) 在 $q=3,5,7,13,31,37,43,53$ 和五个 $z$，取 $q,q^2,q^3$ 乘全部 $r\le127,\ P^+(r)<q$ 的奇数，直接对 380700 个有序项求和；3240 行都小于 (2583) 的整行，320 个投影检验通过。对齐次二次式 (2583)，左右同时放大，检验无须先将 $t$ 归一化。另按固定种子试了 1024 对 (2542) 的代数输入，各用两种正二次扣除量。在各分段上从端点和中点插值、另验四分点并试驻点，261 对正价都严格变小。该项只检验 (2584)、(2587) 的代数部分。

~~~sh
set -euo pipefail
r=code/receipts
python3 -I -B -S code/oneprice.py | cmp - "$r/oneprice.txt"
python3 -I -B -S code/orderquad.py | cmp - "$r/orderquad.txt"
~~~

两次实测墙钟分别在 173 秒和 25 秒内，用户 CPU 在 45 秒和 7 秒内。$p>2^{256}$ 的精确大阶数据没有被当作已算完。
