# 用共同约数和两端因子数支付 10 列

在 [SHAREDCUT (5600)](SHAREDCUT.md) 的 10 列，给出两组独立的充分条件。第一组完全不读方向。例如 D3 在组 2 支付全部 $L\le4096$ 的非零格和 (5908) 指定的一大类 $C=1$ 的零格，连同其余份额的平方价至多 $.008429582915913687$。与组 0、1 和前缀等合算后，原 (5659) 用新权可留 $.018483155233$。第二组对零格保持 (5627) 的整份权，只在两端都含较多素因子的异对上读方向。两种做法均绕开 [SIFTCROSS §9](SIFTCROSS.md) 中的低阶条件平均。尚未证明这些权以外的内积或留下的异对总价符合限额。

## 1. 共用表格与已付项（P-GRH-93、98 续，PROVED）

基线 746e4ff051208df29c8ecaf2069cc1875ced14c8，原 schedule C，目标逐颗只指定一次，历史由新旧两集共同生成。本篇只估计有限算术表和半正定约束的可行点，不使用 GRH。应用到 (12) 时仍沿用 [报告 §3](REPORT.md) 的 GRH 与其余三列和远段的原条件，无新增域。

固定 $c=10$ 和整数 $J\ge257$，任取 (5641) 的允许删格集和 (5656) 的一个可行点，含一次越线轮选择。只在 (5615) 组 2 的桥段 $\mathcal A$ 付款。下列集合取 $2^{41}<p\le2^{256}$ 的素数 $p\equiv3\bmod4$，用 [SIFTDIR (4900)](SIFTDIR.md) 的符号
$$
\begin{gathered}
 M=(p-1)/2,\quad h=\operatorname{ord}_p9,\quad g=\operatorname{ord}_p25,\quad
 D=[h,g],\quad C=M/D,\quad L=M^2/(hg),\\
 q=P^+(D),\quad Q=q^{v_q(D)},\quad r=D/Q,\quad v=M/q^{v_q(M)},\\
 \mathcal J=\{p:241<q<2^{24}\},\quad
 \mathcal R=\{p\in\mathcal J:q=P^+(M)\},\quad \sigma_p=[3\mid M],\\
 i_s=4/3\ (s\le31),\quad i_s=2\ (s>31),\qquad
 I(n)=\prod_{s\mid n}i_s,\quad J(n)=n/I(n)=\sum_{e\mid n}j(e),\\
 y_p=I(v)/M,\quad d=(r,r'),\quad m=(v,v'),\quad W_{pt}=y_py_tJ(m).
\end{gathered}                                                       \tag{5900}
$$
$s$ 只取奇素数，$j$ 非负积性。$J(n)$ 与截点 $J$ 分用。第 2 颗 $t$ 的量加撇。双和只取 $\mathcal R$ 中同 $q$ 的**有序对、含对角**，上标 $\sigma$ 要求两个零格均活跃即 $\sigma_p=\sigma_t=1$。正项算术上界可以用全部 $\mathcal R$，点上的格权只用实际列入 $\mathcal A$ 的部分。

按 [SHAREDNORM (5603)–(5608)](SHAREDNORM.md) 写 $B_{ij}=X_iX_j,\ b_i=fX_i$。用 (4903) 的系数和同一份两型边缘 $\pi$。每对的两型联合概率之和为 1，实际命中与指派 Gram 满足 $0\le B_{ij}\le C_{ij}\le U^\star_{ij}\pi_{ij}$。对 (4901) 的相合模数 $c_{pt}\mid d\mid m$ 检查到所有共同低位的素数幂。以 $b_K$ 区别于格的内积 $b_i$。组 2 在 $\mathcal R$ 取
$$
 w_{p0}=\lambda_p w_{p0}^*,\qquad w_{p0}^*=\frac{I(v)}{C I(r)},\qquad
 w_{p1}=\min(1,K/L),\qquad \epsilon_K\le\lambda_p\le1,\qquad
 b_K=\tfrac12+\epsilon_K .
                                                                    \tag{5901}
$$
不活跃零格无费用。组 2 的其余格取 0。$v/r\mid C$，故 $w_{p0}^*\le1$，$C=1$ 时等于 1。$K\le16384$ 时 $\mathcal J$ 中 $L\le K$ 给 $C\le128<q$，自动在 $\mathcal R$。这些非零格全付，不限 $q\mid L$ 与否。

记 $J_B(n)=\sum_{e\mid n,e\le B}j(e)$，沿用 (4907)、(4934)、(4942)–(4943) 和 [SIFTREAL (4625)](SIFTREAL.md) 的上界
$$
\begin{array}{ll}
 A=.074415236937793817\ge\sum^\sigma W_{pt},&
 D_0=.000184901623914816\ge\sum_{\sigma_p=1}W_{pp},\\
 G_B\ge\sum^\sigma y_py_tJ_B(m),&
 P'_K=C_K+V_K+K M_{\rm one}.
\end{array}                                                         \tag{5902}
$$
这里 $V_K$ 用 all 列，$10^{18} M_{\rm one}=13156188851$。数值见 [均值](code/receipts/siftdir.txt) 和 [方差](code/receipts/siftdir_var.txt)。
$$
\begin{array}{r|r|r|r}
 K&10^5\epsilon_K&10^{18}C_K&10^{18}V_K\\\hline
 1024&139&281495690017314&630387758007411\\
 4096&553&284183843363281&2071837558522442\\
 16384&2211&295009163887063&8578740948462478
\end{array}\qquad
\begin{array}{r|r}
 B&10^{18}G_B\\\hline
 1&328325140524560\\
 55&2246262322621295\\
 255&4044632670552704\\
 1023&6561615633519278
\end{array}                                                         \tag{5903}
$$

**分账。** (4911)–(4914)、(4933)–(4934) 已给出 $P'_K$ 支付非零两端的全部方差项、$\sigma_p\sigma_t=0$ 时的均值及这些对的混合余项。缩小零格权保持该上界。对两端均活跃的一对，扣除已列方差后，以 $y_py_t$ 为单位，按所选型别、乘相应 $\pi$ 以前，未付上界为
$$
 \begin{array}{c|c}
 00& \lambda_p\lambda_t c_{pt}/I(d)\\
 11& b_K^2\\
 01& \lambda_p(b_K+\epsilon_K(d-1))/I(d)\\
 10& \lambda_t(b_K+\epsilon_K(d-1))/I(d).
 \end{array}                                                        \tag{5904}
$$
左列在这里是目标型别对。$P'_K$ 不另含双活跃对的混合余项。令 $\lambda=\lambda_p\lambda_t$，则四项同时至多
$$
                  \lambda J(m)+(1-\lambda)b_K .                     \tag{5905}
$$
零零用 $c_{pt}\le d$ 与 $J(d)\le J(m)$。混合用 $\lambda_p\epsilon_K,\lambda_t\epsilon_K\le\lambda$ 及
$b_K+\lambda(d-1)\le\lambda d+(1-\lambda)b_K$。非零均值用 $b_K^2\le b_K\le1$。同一对只支付一次 (5905)。

## 2. 按素因子数选择零格（P-GRH-98 续，PROVED）

计重数，令 $\mathfrak s$ 完全可加，$\mathfrak s(3)=\mathfrak s(5)=\mathfrak s(7)=1$，其余奇素数取 2，$\mathfrak s(1)=0$。活跃端的分数为 $z_p=\mathfrak s(v/3)$，带号 $j_q=\lceil\lg q\rceil$ 从 8 至 24。取 $\ell\in\{19,20,21,22\}$，置
$$
 \begin{split}
 O_\ell&=\{p\in\mathcal R:q^2\mid M\ \text{或 }M\ge q^{10}\
                    \text{或 }M\ge 2^{160}\ \text{或 }j_q>\ell\},\\
 P_\ell^*&=.000559376663317212+\sum_{j=\ell+1}^{24}a_j
   \ \ge\sum^\sigma W_{pt}\,[p\in O_\ell\ \text{或 } t\in O_\ell].
 \end{split}                                                        \tag{5906}
$$
前三项是 [SIFTCOST (5302)、(5332)](SIFTCOST.md) 的 $E(40,160,300)$，用双活跃的 $\vee$ 列。最后一项用 [BRIDGESIFT (3971)–(3972)](BRIDGESIFT.md) 的逐段[收据](code/receipts/bridgesift.txt)。$10^{18}a_{20},\ldots,10^{18}a_{24}$ 依次为 1356501098232747、883683544105004、566135926809852、357860433882110、223599686015959。即使列交叠也可取和。

对第 $j$ 带，仅在 $q\Vert M,\ q\Vert M'$ 上用 §§5–6 计算的上界
$$
 \begin{aligned}
 X_{j,k}&\ge\sum^\sigma W_{pt}[\max(z_p,z_t)\le k],\\
 Y_{j,k}&\ge\sum^\sigma W_{pt}[\min(z_p,z_t)\le k],\\
 Z_{j,a,b}&\ge\sum^\sigma W_{pt}[(\min(z_p,z_t),\max(z_p,z_t))=(a,b)] .
 \end{aligned}                                                       \tag{5907}
$$
$0\le k\le26,\ 0\le a\le b,\ a+b\le26$，均取整数，$Z$ 已含两种顺序。$X,Y$ 分别限制两端和至少一端。不对这些和再作方向或素性独立假设。

### 2.1 完全用数表的直接付款

任取每带门槛 $0\le k_j\le26$，$\epsilon_K\le\theta\le1$。用
$$
 \lambda_p=
 \begin{cases}
 1 & p\in O_\ell\text{ 或 }z_p\le k_{j_q},\\
 \theta &\text{其余活跃端}.
 \end{cases}                                                        \tag{5908}
$$
记组 2 权的二次型为 $\mathcal Q=w^{(2)\mathsf T}B w^{(2)}$。则
$$
 \boxed{\begin{aligned}
 \mathcal Q\le m_{\rm D}
   &=P'_K+\theta^2 A+(1-\theta^2)(b_KG_1+P_\ell^*)\\
   &\quad +(1-\theta)\sum_{j=8}^{\ell}
                     (X_{j,k_j}+\theta Y_{j,k_j}) .
 \end{aligned}}                                                     \tag{5909}
$$
**证明。** (5905) 用 $1-\lambda\le1-\theta^2$ 付均值部分。$W_{pt}$ 先全付 $\theta^2$ 份，有一端在 $O_\ell$ 的对再付 $1-\theta^2$。余下对的实际乘数恰为
$$
       \theta^2+(1-\theta)\left([\max(z_p,z_t)\le k_{j_q}]
                          +\theta[\min(z_p,z_t)\le k_{j_q}]\right).
                                                                    \tag{5910}
$$
两端均低时增量为 $1-\theta^2$，仅一端低时为 $\theta(1-\theta)$。由 (5907) 求和即得 (5909)。这里尚未取得的份额在 (5659) 保留，不需另付平方交叉。

### 2.2 保持整份零格权，余项只读两端均高的异对

取全部 $\lambda_p=1$，整数 $B\in\{55,255,1023\},\ 3\le H\le97,\ \beta=1/H\ge\epsilon_K$。记
$$
 F(n)=(1-\beta)J_B(n)+\beta J(n),\qquad
 \mathcal S_j\subseteq\{(a,b): k_j<a\le b,\ a+b\le26\}.
                                                                    \tag{5911}
$$
以下只取双活跃对。容易支付的对定义为**有一端在 $O_\ell$**，或第 $j=j_q\le\ell$ 带内 $\min(z_p,z_t)\le k_j$，或排序后的分数对属于 $\mathcal S_j$。其 $W$ 总和至多
$$
 G_{\rm easy}=P_\ell^*+\sum_{j=8}^\ell
               \left(Y_{j,k_j}+\sum_{(a,b)\in\mathcal S_j}Z_{j,a,b}\right).
                                                                    \tag{5912}
$$
留下的异对称为难对。此时 $Q_p=Q_t=q$。令 $\rho_{pt}=1$ 若两条模 $q$ 的 top 线相同，余者为 $1/q$。由 (5607) 与 (5605)，$B_{p0,t0}\le(1-\rho_{pt})C_{p0,t0}$。定义
$$
 \begin{split}
 L_{pt}&=(1-\rho_{pt})c_{pt}/I(d),\qquad
 \mathcal D^\circ=\sum_{\rm 难对} y_py_t[L_{pt}-F(d)]_+\pi_{p0,t0},\\
 m_{\rm A}&=P'_K+\beta A+(1-\beta)(G_B+D_0+G_{\rm easy}).
 \end{split}                                                        \tag{5913}
$$
则
$$
                       \boxed{\ \mathcal Q\le m_{\rm A}+\mathcal D^\circ.\ }       \tag{5914}
$$
**证明。** (5904) 的三种含非零格的项均至多 $F(m)$，用 $F(m)\ge1$ 和 (4914)。零零先付 $F(m)$，容易支付的对及对角所需增量至多 $(1-\beta)J(m)$。对其余零零异对，用 (4903) 与 (5607) 并用 $F(m)\ge F(d)$。将概率保留到最后即得 (5914)。因此 $\mathcal D^\circ$ 可放大为去掉 $\pi$ 的纯算术和。任何正系数都要求
$$
 \begin{gathered}
 q\Vert M,\quad q\Vert M',\quad q\le2^\ell,\quad
 M,M'<\min(q^{10},2^{160}),\qquad \rho_{pt}=1/q,\\
 z_p,z_t>k_{j_q},\qquad
 (\min(z_p,z_t),\max(z_p,z_t))\notin\mathcal S_{j_q},\qquad
 c_{pt}>B,\quad d/c_{pt}<H .
 \end{gathered}                                                      \tag{5915}
$$
最后两项由 (4906)。相合检验只读 (4901) 的真线。这里不以单素数同向代替全部层同向。

### 2.3 只收指派 Gram 的实际余款

(5914) 可把 $\mathcal D^\circ$ 进一步换成以下任一较小量。令 $T$ 为难对中满足 $L_{pt}>F(m)$ 的全体，$w_p^*=w_{p0}^*$。写
$$
 \begin{aligned}
 \mathcal D_{\rm lin}
 &=\sum_{(p,t)\in T}\left(w_p^*w_t^* B_{p0,t0}
                          -y_py_t F(m)\pi_{p0,t0}\right),\\
 \mathcal D_{\rm frac}
 &=\sum_{(p,t)\in T}
          \left(1-\frac{F(m)}{L_{pt}}\right)w_p^*w_t^* B_{p0,t0}.
 \end{aligned}                                                       \tag{5916}
$$
$\mathcal D_{\rm lin}$ 可为负，$\mathcal D_{\rm lin}\le\mathcal D_{\rm frac}\le\mathcal D^\circ$。确实对 $T$ 外的难对，零零已在对应的 $y_py_tF(m)\pi_{p0,t0}$ 内。$T$ 上先收这一金额，正负差正是第一行。再用
$w_p^* w_t^* B_{p0,t0}\le y_py_t L_{pt}\pi_{p0,t0}$ 两次即得两不等式。若部分端点的权小或 top 指派已造成损失，这些条件可比每对按 $\pi$ 收价宽。

另可指定每个活跃端的非负有理数 $h_p^\circ$ 满足
$$
 h_p^\circ+h_t^\circ\ge2w_p^*w_t^*(1-F(m)/L_{pt})\quad((p,t)\in T).
                                                                    \tag{5917}
$$
则 $\mathcal D_{\rm frac}\le\sum_p h_p^\circ b_{p0}/5$，由有序对对称和 (5608) 的行和即得。通用选择是在有邻居的端上取 $(1-\beta)w_p^*$，其余取零，因为 $F(m)\ge\beta L_{pt}$。只要知道 (5915) 可能有邻居的端点超集，就能先用这笔单端合计。该选项用于上界同一可行点的指派余款，不同时收 (5913) 的 $\pi$ 余款。

## 3. 代回同一次优化（P-GRH-93、98 续，PROVED）

组 0、1 的权逐字取 [SHAREDNORM §6.1](SHAREDNORM.md)，组 3 全零。$w$ 合并这三个组与本篇选定的组 2。对给定可行点 $P$，记 $H(P)$ 为 (5656) 最大化以前的目标，仍含远段，记
$$
 U(P,w)=\sum_{i:p_i\in\mathcal A}(1-w_i)b_i+\sum_{i\in\mathcal T_J}s_i .
                                                                    \tag{5918}
$$
这是 (5659) 最大化以前的量。沿用 [SIFTCROSS (5772)](SIFTCROSS.md) 引自 (5620)、(5625)–(5626)、(5629) 的数
$$
 \begin{gathered}
 Q'=.003209330057144010,\quad v_* =.000916771493375372,\quad
 z_* =.001450543439587601,\quad d_{10}=.158267629721354937,\\
 l_0=.000095757180879718,\qquad a_*=r_1^2=.000915824368320 .
 \end{gathered}                                                      \tag{5919}
$$
下文 $m'$ 表示组 2 二次型 $\mathcal Q$ 的任意非负上界，与共同约数 $m$ 分开。对每个这样的上界，(5620)–(5622) 给
$$
 H(P)\le U(P,w)+l_0+
 \sqrt{Q'+a_*+m'+2\sqrt{a_* z_1}+2\sqrt{m' z_2}},
 \qquad z_2\le v_*,\quad z_1+z_2\le z_* .
                                                                    \tag{5920}
$$

任取锚点 $m_r\ge a_*v_* /(z_*-v_*)$，令
$$
 \begin{split}
 R_r&=\sqrt{Q'+a_*+m_r+2\sqrt{a_*(z_*-v_*)}+2\sqrt{m_r v_*}},\\
 \gamma_r&=\frac{1+\sqrt{v_*/m_r}}{2R_r} .
 \end{split}                                                        \tag{5921}
$$
(5920) 的根号不超过 $R_r+\gamma_r(m'-m_r)$，即使 $m'<m_r$ 也成立。证明取 $u=\sqrt{a_* /(z_*-v_*)},\ v=\sqrt{m_r/v_*}\ge u$。内层两项由平方非负合计至多
$a_*/u+m'/v+u(z_*-v_*)+v v_*$。此时根号下至多 $R_r^2+(1+1/v)(m'-m_r)$，外层再用一次平方非负。

把每个平方根向下、向上取至 $10^{-24}$ 格，外根读同向上界或下界，得到 $R_r^\pm$。以分子下端、分母上端求 $\gamma_r^-$，反向求 $\gamma_r^+$，分别向下、向上到 $10^{-12}$ 格。令
$$
 \rho_r=\left\lfloor 10^{12}\big(d_{10}-l_0-R_r^+
                  -(\gamma_r^+-\gamma_r^-)m_r\big)\right\rfloor 10^{-12}.
                                                                    \tag{5922}
$$
由于 $m'\ge0$，取 (5922) 的差额后有同一点的仿射上界
$$
 \boxed{\,H(P)-d_{10}
       \le U(P,w)+\gamma_r^+(m'-m_r)-\rho_r .\,}                    \tag{5923}
$$
不需先对每种权分别取最大值。下表 D 行锚点为 (5909) 上整到 $10^{-18}$ 格，取 $m'=m_r$ 即可。A 行锚点为 (5913) 的 $m_{\rm A}$ 同样上整，可取 $m'=m_r+\mathcal D^\circ$ 或用 (5916)、(5917) 代替余项。

### 3.1 独立条件的参数

D 行取 $k_j=\max(x,j-d_0+[j\ge j_0])$。A 行取 $k_j=\max(x,j-13)$，$\mathcal S_j$ 为 (5911) 中满足 $a+b\le u_0$ 的全体。难对须 $z_p+z_t>u_0$。
$$
\begin{array}{l|rr|rrrr}
 &K&\ell&x&d_0&j_0&10^5\theta\\\hline
 D1&4096&20&8&6&25&553\\
 D2&1024&19&8&6&17&139\\
 D3&4096&21&7&7&25&553\\
 D4&4096&21&7&8&25&10000\\
 D5&4096&22&6&10&25&25000\\
 D6&16384&22&6&9&25&2211\\
 D7&16384&22&6&10&25&2211
\end{array}\qquad
\begin{array}{l|rr|rrrr}
 &K&\ell&x&u_0&B&H\\\hline
 A1&4096&20&5&15&55&97\\
 A2&4096&21&5&16&55&97\\
 A3&4096&22&5&14&55&23\\
 A4&1024&22&4&12&55&11\\
 A5&1024&19&5&14&55&97\\
 A6&4096&21&5&14&255&97\\
 A7&4096&22&4&12&1023&97
\end{array}                                                         \tag{5924}
$$
下表最后两列的定义见 §7，只描述未筛整数表。前三列用于 (5923)。均为 [合计收据](code/receipts/siftlow.txt) 的有向整数。
$$
\begin{array}{l|r|r|r|rr}
 &10^{18}m_r&10^{12}\rho_r&10^{12}\gamma_r^+&10^6 f_\mu&10^6 f_y\\\hline
 D1&11936234085096602&3008369358&4115460432152&952229&887980\\
 D2&12126595711760714&2227580555&4087852957201&955819&902959\\
 D3&8429582915913687&18483155233&4759806126087&924697&838775\\
 D4&8540019670146460&17958905640&4734380835403&901005&798197\\
 D5&10123554308558035&10726985565&4411577188583&822187&677948\\
 D6&12112935811222937&2283433615&4089814710510&859779&732295\\
 D7&11455639418174156&5003473764&4187848640394&822187&677948\\\hline
 A1&10895131555406582&7375656637&4277553222149&534595&261836\\
 A2&12050401774254580&2539467899&4098833286358&630989&340553\\
 A3&11157280477746113&6259926984&4234853349747&444975&195035\\
 A4&11956834762163862&2923619163&4112444556351&289896&110928\\
 A5&9614511622096445&12996838007&4507636733080&452954&214905\\
 A6&11054841390400952&6694586198&4251378880447&445326&197020\\
 A7&12092662784064602&2366376097&4092731646115&289896&110928
\end{array}                                                         \tag{5925}
$$
例如 D3 条件只需 $U(P,w)\le .018483155233$。$L\le4096$ 时非零格全付，活跃零格在 $C=1,\ q>2^{21}$ 或 $C=1,\ \mathfrak s(v/3)\le\max(7,j_q-7)$ 等 (5908) 的全份范围内也全付。D4 对分数较高的内端仍给 $w^*_{p0}/10$。D6、D7 保留 (5660) 的全部非零份额并加入指定零格，余量须改用相应行。A1 的单独充分条件为
$$
   U(P,w)+4.277553222149\mathcal D^\circ\le .007375656637 .           \tag{5926}
$$
只在两端分数都超过 $\max(5,j_q-13)$、合计至少 16 且满足 (5915) 时有方向余款。A6 与 A7 分别要求 $c_{pt}>255$ 与 $c_{pt}>1023$，A4 强迫 $d/c_{pt}\in\{1,3,5,7,9\}$。任一单独条件都要求对每个 $J$ 能选**同一份**允许删格集，使对应的每个可行点满足。

## 4. 各带可以各自选门槛（P-GRH-93 续，PROVED）

取 (5923) 的上界族 $\mathscr F$。可固定用 (5924) 的 14 行，也可保持各行 $m_r,\rho_r,\gamma_r^+$ 不变，独立改变各带 $k_j$，此时 D 行 $m'$ 必须用新 (5909)，A 行用新 (5913) 的 $m_{\rm A}$ 加实际选定的余项。还把 (5660) 的 nonzero 行
$$
                   U(P,w^{\rm old})-.016525858103                    \tag{5927}
$$
作为上界加入 $\mathscr F$。由 (5631) 它有效。令 $\mathscr P_{J,\mathscr D}$ 表示允许删格集 $\mathscr D$ 下 (5656) 全部可行点，包括所有越线轮选择。**10 列的一个充分条件**为
$$
 \boxed{\ \sup_{J\ge257}\ \min_{\mathscr D\in\mathscr D_{10,J}}\
       \max_{P\in\mathscr P_{J,\mathscr D}}\ \min_{F\in\mathscr F}F(P)\le0 .\ }   \tag{5928}
$$
空可行集的最大值这里取 0。每个候选逐点上界 $H(P)-d_{10}$，所以 (5928) 蕴涵 (5600) 的 10 列。它可直接接受原 (5660) 作为充分输入。反向不作断言。没有把不同删格集、历史、边缘或越线轮上的最小项拼在一起。

**实现方式。** 组 2 固定一行和锚点，在 D 行扣除不随门槛变化的部分，每带只需对 $0\le k\le26$ 取下列量的最小值
$$
 (1-\theta)\left[
   \gamma_r^+(X_{j,k}+\theta Y_{j,k})
      -\sum_{p\notin O_\ell,\ j_q=j,\ \sigma_p=1,\ z_p\le k}
                    w_{p0}^* b_{p0}\right].                         \tag{5929}
$$
和只用 $\mathcal R\cap\mathcal A$。A 行对每带每个 $k$ 先允许 (5911) 的任意子集。分数都高于 $k$ 且和不超过 26 的每个分数对，可选择付 $(1-\beta)Z_{j,a,b}$ 或按 (5913)、(5916) 付该格的难对余款，再乘 $\gamma_r^+$。大于 26 的和一律留作难对，另加该带的 $(1-\beta)Y_{j,k}$ 所占价格。显式读齐所有异对时可直接用余款，$Z$ 的主要用途是免读大批异对。最后按带独立取小，再将各行取小。对于每个有限最小值，最大化时可引入一个实变量，要求它不大于各个候选仿射式。每带变量在合计中系数非负，故可同时取各自的上限。不必列出 $27^{\ell-7}$ 个门槛向量。若用 (5917) 的合并上界，需预先固定相应的 $h^\circ$ 并保持 (5917) 成立。

## 5. 同一共同约数下保留两端的素性筛（P-GRH-98 续，PROVED）

本节证明 (5907) 上界的算法。保留三个条件，即真实起点 $M\ge2^{40}$ 的必要长度、模 $5\cdot7\cdot11$ 的同一余类筛和两端各自的完全可加分数。粗分长度时保留整列余类按大小排列的部分和，不把每个余类一律换成最大值。

### 5.1 先剥去公共的 3

写 $R=385$。$q\Vert M,\ \sigma_p=1$ 时 $M=3qu$，$P^+(u)<q$，含 $u=1$ 的约定。置 $i'_3=1$，其余 $i'_s=i_s$。依此定义 $I',J',j'$，有 $y_p=4I'(u)/(9qu)$ 及
$$
 W_{pt}=\frac4{9q^2}\frac{I'(u)I'(u')}{uu'}J'((u,u')),\qquad
 W'(e)=\frac{j'(e)I'(e)^2}{e^2}.                                    \tag{5930}
$$
确实 $J(3n)=9J'(n)/4$ 对任意奇数 $n$ 成立。用 $J'((u,u'))$ 的正项展开，令 $u=ef,\ u'=ef'$，则
$$
 \begin{aligned}
 W'(s)&=(i'_s/s)(1-i'_s/s),&
 W'(s^a)&=(i'_s/s^a)(1-1/s)\quad(a\ge2),\\
 I'(ef)&\le I'(e) I'_{A,R}(f),&
 I'_{A,R}(f)&=\prod_{\substack{s\mid f\\s\nmid(A,R)}}i'_s,\qquad A=eq\bmod R .
 \end{aligned}                                                       \tag{5931}
$$
这里 $q$ 与 $R$ 互素，故 $(A,R)=(e,R)$。每个端点还须 $(6Af+1,R)=1$，因为 $p=6eqf+1>11$ 为素数。筛位落在 $e$ 上时已从 $I'_{A,R}$ 去重。其它素因子的重复只会放大上界。

取素数字母的长度 $b_s=\lceil12\lg s\rceil$，完全可加延拓为 $l(n)$。按 $b=b_q$ 从小到大分组。$b_3=20,\ b_{251}=96$，组号从 96 至 288，$j_q=\lceil b/12\rceil$。用
$$
 N=364,\qquad l(f)\ge t=[460-b-l(e)]_+,\qquad
       \mathfrak s(u)=\mathfrak s(e)+\mathfrak s(f).                  \tag{5932}
$$
必要长度由 $l(M)\ge480$ 得到，$l(e)$ 只需封顶到 $N$。$s\le241$ 的奇素数逐颗处理，大于 241 的每个长度组在第 $b$ 组计价前包含至该组的全部素数。对这类组，同组的因子替换为任意有限有序串，三个位置 $e,f,f'$ 分别处理，每个字母 $s$ 付
$$
 S=2^{50},\qquad \alpha_s=S^{-1}\lceil2S/s\rceil,\qquad
 \alpha=\sum_{s\ {\rm 本组}}\alpha_s<1 .                             \tag{5933}
$$
保留空串。幂 $s^a$ 的原权至多 $2/s^a\le(2/s)^a$，任一合法乘子至少有一种排列。每组的 $\alpha<1$ 由程序核对。各组几何和均有限，非负和按有限部分和放大后取极限。

### 5.2 小素数递推

公共约数表 $E_g(a,l)$ 存 $W'(e)$ 之和，$g=(e,R),\ a=\mathfrak s(e),\ l=\min(N,l(e))$，只列 $0\le a\le26$。大组部分改为 (5933) 的串权。初值仅 $E_1(0,0)=1$。加小素数 $s$ 时，用 $\mathcal P_s$ 表示把每项除以 $s$ 后送入
$$
        ((gs,R),\ a+\mathfrak s(s),\ \min(N,l+b_s)).
$$
超分数范围者丢去。正幂辅助表和新表为
$$
 T=\mathcal P_s(E+T),\qquad
 E_{\rm new}=E+i'_s(1-i'_s/s)\mathcal P_s E
                  +i'_s(1-1/s)\mathcal P_s T.                       \tag{5934}
$$
按分数递增即得。首幂与高幂的系数分别按 (5931)，没有把同一个 $i'_s$ 逐次乘上。

端点表 $F_A(k,t)$ 存 $I'_{A,R}(f)/f$ 的和，模 $R$ 保留 $A$，要求 $(6Af+1,R)=1,\ l(f)\ge t$。分数条件有两次独立计算，main 用 $\mathfrak s(f)\le k$，matrix 用 $\mathfrak s(f)=k$。两次都列 $0\le k\le26$ 以及 $k=\infty$ 的不限分数列。空因子表只有 $t=0$ 可非零，以通过筛的 $f=1$ 初始化。加小素数 $s$ 时
$$
 \begin{split}
 T_A(k,t)&=s^{-1}(F_{sA}+T_{sA})(k-\mathfrak s(s),[t-b_s]_+),\\
 F_{A,\rm new}&=F_A+i'_{s,A}T_A,\qquad
 i'_{s,A}=1\ (s\mid(A,R)),\qquad i'_{s,A}=i'_s\ (s\nmid(A,R)).
 \end{split}                                                        \tag{5935}
$$
下标 $sA$ 取模 $R$，负分数读 0，$\infty-\mathfrak s(s)=\infty$。乘 $s$ 不改变先前小素数的去重状态。辅助表累加的是正幂尚未乘 $i'_{s,A}$ 的质量。唯一自循环在 $(\infty,0)$，先以全体余类 $\max F_A(\infty,0)/(s-1)$ 为各项上界，再同步代入第一行 20 次仍为上界。其它下标按分数、长度递增。

### 5.3 大组中的余类部分和

对每个 $g\mid R$ 的余类集 $\mathcal A_g=\{A\bmod R:(A,R)=g\}$ 和固定 $(k,t)$，设非负递减列 $z$ **控制**向量 $x$，意指 $x$ 最大的 $j$ 项之和至多 $\sum_{i\le j}z_i$，对每个 $j$ 成立。小素数结束时将各类中的 $F$ 降序排列即得控制列。每个大组把 $E$ 更新成
$$
 E_{\rm new}=E+\alpha\mathcal U_b E_{\rm new},
 \qquad\mathcal U_b:(g,a,l)\longmapsto(g,a+2,\min(N,l+b)).
                                                                    \tag{5936}
$$
对端点，分离空串与首字母，新表满足
$$
 F_{A,\rm new}(k,t)=F_A(k,t)+\sum_{s\ {\rm 本组}}
                 \alpha_s F_{sA,\rm new}(k-2,[t-b]_+).                \tag{5937}
$$
对 $k=\infty,t=0$，第二项是若干置换的加权和。反复代入，$j$ 项部分和最多放大至原控制列部分和的 $1/(1-\alpha)$ 倍。其它位置只读已经控制的子列。

将同余 $s\bmod R/g$ 的 $\alpha_s$ 相加，降序列为 $a_i$，补零到 $|\mathcal A_g|$。令 $z_i$ 控制 (5937) 右侧的子列。该式增量的前 $j$ 项和至多
$$
   D_j=\min\left(j\sum_i a_i z_i,\ \alpha\sum_{i\le j} z_i\right),
               \qquad D_0=0.                                        \tag{5938}
$$
固定 $A$ 时，各个单位余类 $s\bmod R/g$ 给互异的 $sA\bmod R$，所以单项由排序配对再按 $a_i$ 分部求和得第一界。固定 $s$ 时 $A\mapsto sA$ 在类内为置换，故任取 $j$ 项都有第二界。排序配对可由两项逆序交换时乘积和不减得到。两函数分段线性延拓后皆非降且凹，取小仍凹，故 $D_j-D_{j-1}$ 非负递减。将这些差加于旧控制列，仍控制新列，因同一组 $j$ 项在旧列与增量上各不超过相应的前 $j$ 项和。无需记录每次排序后是哪一份余类。

### 5.4 在同一组 $q$ 上合成两端

对每个 $g$，将外部权 $\omega_q=2^{-70}\lceil 2^{70}/q^2\rceil$ 按 $q\bmod R/g$ 合并成降序列 $w_i$。固定一个实际 $e$ 满足 $(e,R)=g$。若 $z$ 控制该组完成后的端点 $F(k,t)$，则
$$
            \sum_{q\ {\rm 本组}} q^{-2} F_{eq}(k,t)^2
                         \le\sum_i w_i z_i^2 .                       \tag{5939}
$$
先按 $w_i$ 与非负端点平方同序配对。若端点降序为 $x_i$，则 $\sum_{i\le j}(z_i-x_i)\ge0$。再以非负递减的 $w_i(z_i+x_i)$ 分部求和即得。每个 $e$ 可独立用此上界，即使实际余类不同。

记 main 在分数 $k,t$ 上的 (5939) 上界为 $x$，不限分数的上界为 $y$，先用 $x\gets\min(x,y)$。限制两端的上界即 $x$，限制至少一端的上界为
$$
                             2\sqrt{xy}-x .                          \tag{5940}
$$
确实实际端点的两列分别为 $U_q\le V_q$，所求量按 $q^{-2}$ 加权为 $\sum q^{-2}(2U_qV_q-U_q^2)$。先用 Cauchy，再用 $2\sqrt{xy}-x$ 在 $0\le x\le y$ 上对两变量非降。减项是同一放大表上的准确交叠，未从上界减去真实未知交叠的上界。

对每个 $E_g(a,l)$，$t=[460-b-l]_+$。求 $X_{j,k},Y_{j,k}$ 时只取 $a\le k$，使用上面 $k-a,t$ 的 $x$ 和 (5940)，分别乘 $E_g(a,l)$ 加总。同一带的各个 $b$ 相加后乘 $4/9$，即 (5930)–(5932) 的双端总和上界。求 $Z_{j,r,s}$ 时在 matrix 的准确分数表中取 $a\le r$，分别读 $r-a,t$ 与 $s-a,t$ 的平方范数上界 $x_1,x_2$，用
$$
       (1+[r\ne s]) E_g(a,l)\sqrt{x_1}\sqrt{x_2}.                    \tag{5941}
$$
这是同一 $e$ 下先对 $q$ 用 Cauchy，再计顺序。求和亦乘 $4/9$。当 $a>26$ 时根本不能出现要求的分数，故公共约数表截断安全。

## 6. 有向计算与收据格式（P-GRH-84 续，FINITE COMPUTATION）

[程序](code/siftlow.cpp) 以普通筛列出 $241<q<2^{24}$ 的 1077818 个素数，用 GMP 整数根 $\lfloor(2^b)^{1/12}\rfloor$ 定每组右端。低端 52 个奇素数，接着 193 个非空高组。$F,E,T$ 的每步正项取 $2^{-50}$ 格上界。式 (5938) 的两支按已取整的输入在 $2^{-100}$ 格比较，先作精确差再逐差向上到 $2^{-50}$，仍为有序控制列。(5939) 中平方先上整至 $2^{-44}$，再乘 $2^{-70}$ 格的权，合计上整至 $2^{-64}$。式 (5940) 在这最后一格以整数乘积的上平方根计算，式 (5941) 则每个单独根号上整到 $2^{-32}$。

程序用无符号 64 和 128 位。64 位存储入口用 fit 或已知上界，长和式用带进位核对的 add。组内 $\sum S\alpha_s<S$、每个端点整数小于 $2^{64}$，故 (5938) 的前缀与单项上界累加到至多 $288\cdot 2^{114}<2^{128}$。小素数递推的有理系数未约分前分母不超过 $(3\cdot241)^2$，除法前亦在范围内。(5939) 逐项是两个 64 位数的积，求和核进位。两根各不大于 $2^{32}$，(5941) 存一个顺序时单项不超过 $2^{64}(2^{64}-1)$。两种顺序的倍数在 Python 中才乘。上平方根均用整数二分。

* [main](code/receipts/siftlow_main.txt) 的 group 行为 $b$、首末素数、数量、$460-b$，score 行为 $k$、双端、至少一端两个整数。
* [matrix](code/receipts/siftlow_matrix.txt) 的 entry 行为 $j,r,s$ 和一个顺序的整数，零项略去。两份收据的合计单位均为 $4/(9\cdot2^{114})$。
* [合计程序](code/siftlow.py) 对照两表的组信息，读旧收据 (5902)–(5906)，以有理数重建各行。首两行见 §7，此后每行先给 $10^{18}P_\ell^*$，再给 D 的 $\sum X,\sum Y$ 或 A 的 $\sum Y,\sum Z$ 各乘 $10^{18}$ 上整。后五列即 (5925)。$m_r$ 在精确分数上合计完才上整，根号、斜率和余量按 (5921)–(5922) 用整数平方根和有理上下端。逐行检查锚点门槛、$\epsilon_K$ 条件、余量为正及 $0<10^{12}(\gamma_r^+-\gamma_r^-)\le2$。

## 7. 这些门槛覆盖了什么（P-GRH-84 续，FINITE COMPUTATION）

### 7.1 未筛整数表的有理比较

本小节单独取
$$
 \mathcal N=\{2^{40}\le M<2^{255}: M\text{ 奇},\ 3\mid M,\
                   241<q=P^+(M)<2^{24}\},\qquad
 \mu(M)=1/M,\quad y(M)=I(M/q^{v_q(M)})/M .                           \tag{5950}
$$
不要求 $2M+1$ 素或 $P^+(D)=q$，不作方向检验。D 的 $f_\mu,f_y$ 是 (5908) 中第一种选择占全表两种质量的比例下界。A 则取同 $q$ 有序对含对角的 $\mu\mu'$ 和 $yy'$ 两种乘积质量，给出 (5912) 定义的容易支付的对所占比例下界。**不是**对 $W_{pt}$、真素数或某次历史的份额保证。$y$ 与 $\mu$ 的比较用以看到 $I$ 对因子多的端点的额外影响。

以 $h=128$，$\underline l(s)=\lfloor h\lg s\rfloor,\ \overline l(s)=\lceil h\lg s\rceil$ 完全可加延拓，按 $\overline l(q)=b$ 分组。奇素数的两个长度相差 1，端点仍用整数根比较。对于 $q\Vert M$ 写 $M=3qu$，用
$$
 \mu(M)=\frac1{3q}\frac1u,\qquad
 y(M)=\frac4{9q}\frac{I'(u)}u.                                       \tag{5951}
$$
下界总质量时，小素数 $s\le241$ 各次幂均可用，之后只取严格早于 $q$ 的组，且每组至多选一个字母一次。由唯一分解无重复。保留
$$
 40h-\underline l(3)-(b-1)\le\underline l(u)\le220h .
$$
左端保证 $M\ge2^{40}$。右端因 $\underline l(s)\ge202$，得 $\lg M<\lg3+24+220(1+1/202)<255$。按准确下整长度作卷积，单端小素数用未乘首因子的正幂递推 $T(l)=(F+T)(l-\underline l(s))/s$，负下标为零。再加 $iT$，在 $\mu$ 表 $i=1$，在 $y$ 表 $i=i'_s$。大组用至多一个字母的更新，按长度递减加入。每步向下到 $2^{-50}$ 格。

上界未覆盖质量时，$q^2\mid M$ 的端已完全覆盖，故只需 (5951)。去掉 $M$ 上限，用 $\overline l(u)\ge 40h-b-\overline l(3)$，此组自身也加入大组串。用 $(k,t)$ 记录分数**至少** $k$、长度至少 $t$ 的权和，$0\le k\le27$。小素数的 $T$ 递推换成
$$
  T(k,t)=s^{-1}(F+T)([k-\mathfrak s(s)]_+,[t-\overline l(s)]_+),
 \qquad T(0,0)=F(0,0)/(s-1).
$$
大组用 (5937) 去掉余类，分数下标也以零为下限，字母权为 $i\lceil S/s\rceil/S$。每步向上到 $2^{-50}$ 格。顶层单端 $1/q$ 向相应方向取 $2^{-50}$ 格，双端同 $q$ 则将 $1/q^2$ 取 $2^{-70}$ 格，平方直接用相应的端点上下界。

在每个 $b$ 组，令 $U_k$ 为递推得到的 $\mathfrak s(u)>k$ 的上界，尚未乘外面只与 $q$ 有关的因子。D 行直接用 $U_{k_j}$。A 行令 $k=k_j$，尚未覆盖的对须两端分数都大于 $k$、和大于 $u_0$，因此可用
$$
 U_k^2-\sum_{r=k+1}^{u_0-k-1}
                   (U_{r-1}-U_r)(U_k-U_{u_0-r}).                    \tag{5952}
$$
这里也没有单独对减项上整。具体地，(5952) 的真实事件在任一端的分数上非降。把大于 26 的分数全部置 27 不改变事件。$U_k$ 非负非增，用 $U_{r-1}-U_r$ 作为分数 $r>k$ 的质量，末格 27 放 $U_{26}$。对任意非负非降函数，按尾和分部求和知这一列控制真实列。先换第一端再换第二端，最后在这个共同上界列上减去分数和不超过 $u_0$ 的部分，就得到 (5952)。

[整数质量收据](code/receipts/siftlow_mass.txt) 中 kind 为 0、1 时分别是 $\mu,y$。mass 行按带列总质量下界与各 $k$ 未覆盖的单端上界，单位为 $(1/3)2^{-100}$ 或 $(4/9)2^{-100}$。tail 行为 kind、组、同组 $q^{-2}$ 的下上端、$u$ 的下端及 27 个 $U_k$，后二者单位 $2^{-50}$。合计得
$$
\begin{array}{c|rr}
  &\mu&y\\\hline
 10^{18}\text{单端总质量下界}&808433882843785100&9476690462867864064\\
 10^{18}\text{同顶乘积总质量下界}&3536013921624&675503091427251
\end{array}                                                         \tag{5953}
$$
最后用 1 减去未覆盖的上界除以总质量下界，乘 $10^6$ 下整为 (5925) 末两列。D2 的两个下界分别为 $.955819,.902959$。同顶乘积偏向较小 $q$，且 A 行保留了更窄的已付范围。

### 7.2 在真正的起点作检验

[样本程序](code/siftlow_sample.py) 取 $M=1099511627781+6i,\ 0\le i<2^{19}$。分段筛 $2M+1$ 至全段最大值平方根，得到 55216 颗惰性素数。对这些 $M$ 也试除到全段平方根。对 $241<q=P^+(M)<2^{24}$，由 $M$ 开始按素因子去掉可去的幂分别求两轴阶。核对 $C=1$ 等价于对每个 $s\mid M$ 至少一个底数的 $M/s$ 次方不为 1，另以 fibrekit 交叉核对最初 100 颗及 $i\equiv1\bmod97$ 的颗，共 387 颗。保留 $C=1$ 的 23838 颗，共 20880 个 top，5 颗 $q^2\mid M$。这些端均 $M<\min(q^{10},2^{160})$。

[样本收据](code/receipts/siftlow_sample.txt) 中 D1 有 22849 个零格全付，其中 22828 颗两格均全付。D3 有 21945 和 21927 颗，D6 有 20346 和 20341 颗。全样本含 8600 个同顶有序异对。A1 先由分数或外端支付 5518 个，其余 3082 个中仅两个顺序有正余款。去掉 $\pi$ 后的 (5913) 样本余款上界为 $2980066554\cdot10^{-30}$。A6、A7 的样本余款为零。上述正例的真素数为
$$
     p=2199029483179,\qquad t=2199026796247,\qquad
     q=8293,\quad z_p=z_t=10,\qquad d=c_{pt}=81 .                   \tag{5954}
$$
因此只靠两端素性和分数条件不能把 A1 的正部逐对设为零。

具体检查时只对可能留下的 3100 个无序对读取低位，其 $q\Vert M,M'$，$d\le(\max M-\min M)/q$。对每个素数幂 $s^a\mid d$ 穷举两张图 $(1,j),(j,1)$，$j\bmod s^a$。共同原始点存在当且仅当两条原始线相同，因为原始向量至少有一个单位坐标，且决定唯一原始线。故共同通过的各层给出 $c_{pt}$，再按需同法检查 top 线。$J_B$ 逐约数相加，$J$ 另由 $d/I(d)$ 核对。正例两个顺序合计后按 $10^{-30}$ 格上整。样本检验不用于证明全表的任何方向分布。

## 8. 在同一可行点连续选择各分数份额（P-GRH-93、98 续，PROVED）

这一节给出 (5929) 的强化。对每带只添一个 28 阶半正定块和若干 2 阶块，可把 $0,\ldots,26$ 各个准确分数的份额作为连续变量选取，也可混合多个门槛。所有系数均为有理数。选份额不改变任何真实历史的约束。之所以能和 (5656) 的**最大化**一起用，是因为内层选份额的**最小化**有显式的等值最大化式。

### 8.1 精确分数的非负矩阵

固定一 D 行，以下省略带号 $j\le\ell$。取端点分数 $0\le r,s\le26$。[joint 收据](code/receipts/siftlow_joint.txt) 的 entry 行仍按 §6 的单位，$s\le26$ 的值给对称矩阵 $G_{rs}$ 的上三角，$s=27$ 的值给列 $g_r$，零项略去。**不乘顺序倍数**。有
$$
 \begin{aligned}
 G_{rs}&\ge\sum^\sigma W_{pt}\,[z_p=r,z_t=s],&
 g_r&\ge\sum^\sigma W_{pt}\,[z_p=r],\qquad G\succeq0 .
 \end{aligned}                                                        \tag{5960}
$$
和式仍如 (5907) 限本带并要求 $q\Vert M,\ q\Vert M'$。这里的 $G,g$ 只用于本节，与 (5902) 的标量 $G_B$ 和乘法阶分开。

**证明。** 对 (5941) 的每个组、余类集和公共分数 $a$、长度 $l$，写 $u_r$ 为端点准确分数 $r-a$ 的范数上界，在 $r<a$ 时置零。$u_\infty$ 则取端点不限分数的范数上界。全部用 §6 的 $2^{-32}$ 格上端。将
$$
       \tfrac49 E_g(a,l)\,u u^{\mathsf T},\qquad
       \tfrac49 E_g(a,l)\,u u_\infty                                  \tag{5961}
$$
分别加到矩阵和列。第二项允许另一端的**总分数任意大**，第一端仍然限制 $a\le26$，所以公共表不需扩大。由 (5939) 和 Cauchy 得 (5960) 的逐项比较。第一项是非负向量的 Gram 外积，取整在外积以前，两项累加时均未再取整。故 $G$ 本身半正定。不主张它与真系数矩阵之差半正定。

### 8.2 容许非单调的份额

记 $h_*=1-\theta,\ X_k=X_{j,k},Y_k=Y_{j,k}$。在 $p\notin O_\ell$ 的活跃端，令
$$
 \lambda_p=\begin{cases}
    \theta+\eta_r+\sum_{k\ge r}\delta_k,&z_p=r\le26,\\
    \theta,&z_p>26 ,
 \end{cases}\qquad
 \eta_r,\delta_k\ge0,\quad
        \eta_r+\sum_{k\ge r}\delta_k\le h_*\quad(0\le r\le26).
                                                                    \tag{5962}
$$
外端仍取 1，各带各自选变量。写 $a_k=\sqrt{X_k}$，则 (5909) 右端可改为
$$
 \begin{aligned}
 m'&=P'_K+\theta^2A+(1-\theta^2)(b_KG_1+P_\ell^*)+\sum_{j=8}^{\ell}M_j,\\
 M_j&=(a^{\mathsf T}\delta+\sqrt{\eta^{\mathsf T}G\eta})^2
       +\theta\sum_k(X_k+Y_k)\delta_k+2\theta g^{\mathsf T}\eta .
 \end{aligned}                                                       \tag{5963}
$$
**证明。** 在本带内端双活跃标签上 $W$ 是半正定核，因为 (3971) 把它表示为各个 $q,e$ 的非负加权外积之和。对 $\lambda-\theta$，门槛 $k$ 示性函数的范数不超过 $a_k$，准确分数增量的平方范数由 $\eta\ge0$ 和 (5960) 控制。所以第一项由三角不等式成立。与常数 $\theta$ 的交叉中，两次同序门槛乘单端总和正好是两个指标的和，即“两端均过”和“至少一端过”的指标之和。准确分数的交叉则用 $g$ 列。其余逐项同 (5909)。只取 $\delta_k=h_*$，其它增量为零，便有 $M_j=(1-\theta)(X_k+\theta Y_k)$，故全部 (5929) 都包括在内。也可以只取 $\eta$，无需较小分数的份额先达到上限。

### 8.3 把每带的最小值放进原 SDP

记 $w^{\rm base}$ 为 (5962) 所有增量取零的权，$m_{\rm base}$ 为 (5963) 去掉 $\sum_jM_j$ 的数。$\gamma=\gamma_r^+$ 用所选行的 (5925)，下标 $r$ 在此指行名。令
$$
 b_s^\circ=\sum_{\substack{p\in\mathcal R\cap\mathcal A,\ p\notin O_\ell\\
               j_q=j,\ \sigma_p=1,\ z_p=s}} w_{p0}^* b_{p0},\qquad
 \mathcal V_j=\min_{(5962)}
   \left\{\gamma M_j-\sum_s b_s^\circ
                      \left(\eta_s+\sum_{k\ge s}\delta_k\right)\right\}.
                                                                    \tag{5964}
$$
所有求和下标 $s,k$ 仍为 0 至 26。由 (5923)，可用下式替换该行原来的上界
$$
        U(P,w^{\rm base})+\gamma(m_{\rm base}-m_r)-\rho_r+
                           \sum_j\mathcal V_j.                      \tag{5965}
$$
下面给出 $\mathcal V_j$ 的等值最大化式。取实变量 $t\ge0,\ T\ge0,\ l_k\ge0,\ z\in\mathbb R^{27},\ v_s\ge0$。要求
$$
 \begin{gathered}
 \begin{pmatrix}T&t\\ t&1\end{pmatrix}\succeq0,\qquad
 \begin{pmatrix}t&(Gz)^{\mathsf T}\\Gz&tG\end{pmatrix}\succeq0,\qquad
 \begin{pmatrix}tX_k&l_k\\ l_k&t\end{pmatrix}\succeq0\quad(\forall k),\\
 v_s\ge b_s^\circ-2\gamma\big(\theta g_s+(Gz)_s\big),\\
 \sum_{s\le k}v_s\ge
  \sum_{s\le k}b_s^\circ-\gamma\theta(X_k+Y_k)-2\gamma l_k
                                      \quad(\forall k).
 \end{gathered}                                                       \tag{5966}
$$
则
$$
             \boxed{\quad
              \mathcal V_j=\max_{(5966)}\left(-\gamma T-h_*\sum_s v_s\right).
                    \quad}                                          \tag{5967}
$$
可把 $Gz$ 写成一个列空间内的变量，或将 $z$ 限于 $\ker(G)^\perp$，两者均只需有理线性等式。(5966) 的第一行恰好要求 $T\ge t^2,\ z^{\mathsf T}Gz\le t^2,\ 0\le l_k\le t\sqrt{X_k}$，结合变量的非负性理解。中间块的等价性可由配方得出，$t=0$ 时等价于 $Gz=0$，允许奇异。

**下界方向。** 记 $A=a^{\mathsf T}\delta$，$D=\sqrt{\eta^{\mathsf T}G\eta}$。对任意 (5966)，由 $z^{\mathsf T}G\eta\le tD$，
$$
     \gamma(A+D)^2\ge
              2\gamma\left(\sum_k l_k\delta_k+z^{\mathsf T}G\eta\right)
                      -\gamma T .                                   \tag{5968}
$$
代入 (5964)，用 (5966) 的后两行，得到下界
$-\gamma T-\sum_s v_s(\eta_s+\sum_{k\ge s}\delta_k)\ge-\gamma T-h_*\sum_s v_s$。

**可以取到。** 对固定 $t,z$ 先取 $T=t^2,\ l_k=ta_k$。以 $-u_s,-d_k$ 记 (5968) 代入 (5964) 后 $\eta_s,\delta_k$ 的系数，故 $u_s,d_k$ 正是 (5966) 后两行的右边。线性部分的最小值为
$$
 -h_*\max\left(\sum_s[u_s]_+,\quad
                \max_k\left(d_k+\sum_{s>k}[u_s]_+\right)\right).
                                                                    \tag{5969}
$$
确实固定 $\delta$ 后，把每个 $u_s>0$ 的 $\eta_s$ 补满。剩下的 $\delta$ 只满足非负和总和不超过 $h_*$，故取全零或某个坐标为 $h_*$ 即可。另一方面令 $v_s=[u_s]_+$，再将所有前缀中最大的正不足加到 $v_0$，总和恰为 (5969) 括号中的最大值，且满足 (5966)。

最后证明存在令 (5968) 对最优值无损的 $t,z$。取 $\xi>0$，把 (5964) 中的 $D$ 换成 $D_\xi=\sqrt{D^2+\xi^2}$。在紧集 (5962) 取一最小点。该点取 $t=A+D_\xi,\ z=t\eta/D_\xi$，满足 $z^{\mathsf T}Gz\le t^2$。此时 (5968) 右边（用 $T=t^2,\ l_k=ta_k$）加上线性部分后的梯度，正是平滑目标在该点的梯度。沿向任一可行点的线段，右导数非负，所以该点也最小化这个仿射式，其值由 (5969) 实现。与平滑目标值相差 $2\gamma t\xi^2/D_\xi\le2\gamma t\xi$。当 $\xi$ 递减到 0，$t$ 有界，平滑目标在 (5962) 一致收敛。把 $z$ 投影到 $\ker(G)^\perp$ 不改变任何式子，投影后由 $z^{\mathsf T}Gz\le t^2$ 得有界。上述 $v_s$ 也有界。取收敛子列，极限可行并达到 (5964) 的值，证毕。这没有把给定可行点外的极大与极小交换。

在 (5928) 的每个给定 $J,\mathscr D$ 和越线轮中，把外层最大化的目标设为一个变量，要求不超过 (5965) 及其它各行。对一行的每带，右端 $\mathcal V_j$ 用 (5967) 的目标加上 (5966)。这些新变量彼此独立，给定原点时可以同时达到各自的最大值，故恰好实现逐点取小。一份 (5966) 的 $28$ 阶块及 $28$ 个二阶块只用于一个带和一个 D 行，不随该带真素数的个数增长。

### 8.4 有理检查（P-GRH-84 续，FINITE COMPUTATION）

[核对程序](code/siftlow_psd.py) 逐项检查 joint 取 $r+s\le26$ 后与 matrix 完全相同。对 17 个 $G$ 用整数逐次配方检验半正定，主元为零时要求该行剩余全零，非零时每次只除先前正主元并验整除。[收据](code/receipts/siftlow_psd.txt) 的秩为 19 至 25，因而不能以 $G^{-1}$ 作判据。还核对 (5919) 引用的共享量和 (5925) 的合计整数。

为检验 (5967) 的符号与因子，另造非负系数 $b_s^\circ$，不声称这些系数来自 (5656) 的可行点。取 D3 的 $\theta,\gamma$，在各带从最靠近 $\max(7,j-7)$ 的 $k$ 依次尝试，同距先小者。令 $x=X_k>0$，$C=\sum_{r,s\le k}G_{rs}\ge x$，选
$$
 \delta_k=h_*/2,\quad\text{其它增量全零},\qquad
 t=h_*\sqrt{x}/2,\quad z_s=[s\le k]\,h_*x/(2C),\quad v_s=0 .
                                                                    \tag{5970}
$$
取 $T=t^2,\ l_i=t\sqrt{X_i}$。将 $\gamma(h_*x+\theta(X_k+Y_k))$ 从第 $k$ 个坐标倒序填入 $b_s^\circ$，至多填 $2\gamma(\theta g_s+(Gz)_s)$，其余为零。只保留总数填完且 (5966) 全部通过的项。含根号不等式先取正部再平方核对。最小化与最大化的见证都恰给 $-\gamma t^2$，故同时最优。另对每个整门槛及零增量比较。D3 涉及的 14 个带均有严格改进的测试点，总改进至少 $.000459587006109008$。这只校验连续选择能给出真正不同的界，**不能**从 (5925) 各行再扣此数。收据 test 后三列依次为 $10^{18}$ 乘系数和上整、$10^{18}\gamma t^2$ 下整、超过最佳整门槛的金额乘 $10^{18}$ 下整。

## 9. 独立小表核验与重放（P-GRH-84 续，FINITE COMPUTATION）

[小表程序](code/siftlow_audit.py) 不用 (5934)–(5939) 递推重算下侧。取小素数 $3,5,7,11$，大组字母 $37,41,43,47,53,59,61,67$，步长 2，起点 $2^{15}$。直接列分数不超过 8 的 4641 个单项式。用共同分母 $3^3\prod s^{\lfloor8/\mathfrak s(s)\rfloor}$ 记录 $I'_{A,R}(f)/f$，外层 $q^{-2}$ 用大组字母乘积的平方作分母。对每个余类和 $0\le k\le5$，逐长度检查 main 的两个范数上界和 matrix 的准确分数范数上界。另用 $P^+(u)<q,\ 3qu\ge2^{15},\ (6qu+1,R)=1$ 的单项式直接作有序对，按 $I'([u,u'])/[u,u']$ 求和，与主程序的双端、任一端门槛及准确分数对格比较。此式由 (5930) 约去共同系数即得。小表只取有限单项式，未代替无限上界的正项递推证明。[收据](code/receipts/siftlow_audit.txt) 给出 103950 组范数比较、16010312 个有序对、198 个整体比较，含 joint 另列的 27 个不限搭档分数的比较。

在本目录依次执行。依赖 GNU C++17、GMP、Python 标准库和原 fibrekit。需已有上文引的 [bridgesift](code/receipts/bridgesift.txt)、[siftcost_edge](code/receipts/siftcost_edge.txt)、[siftdir](code/receipts/siftdir.txt)、[sharednorm](code/receipts/sharednorm.txt)、[siftdir_var](code/receipts/siftdir_var.txt) 收据。主程序和以下核对均单路。
~~~sh
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 459000
ulimit -c 0
bash code/siftlow.sh | cmp - code/receipts/siftlow_main.txt
bash code/siftlow.sh matrix | cmp - code/receipts/siftlow_matrix.txt
bash code/siftlow.sh joint | cmp - code/receipts/siftlow_joint.txt
bash code/siftlow.sh mass | cmp - code/receipts/siftlow_mass.txt
timeout 7200 python3 -I -B -S code/siftlow.py | cmp - code/receipts/siftlow.txt
timeout 7200 python3 -I -B -S code/siftlow_psd.py | cmp - code/receipts/siftlow_psd.txt
timeout 7200 python3 -I -B -S code/siftlow_sample.py | cmp - code/receipts/siftlow_sample.txt
timeout 7200 python3 -I -B -S code/siftlow_audit.py | cmp - code/receipts/siftlow_audit.txt
~~~

## 10. 余缺（UNRESOLVED）

(5928) 尚未经全表证明。D 行无需方向估计，但高分数零格、低于整份的 $C>1$ 端、高 $L$ 非零格、$\mathcal J\setminus\mathcal R$ 以及其它组未付内积和远段仍在 $U$ 内。A 行的困难集中于 (5915) 与 $U$ 的同一可行点，(5954) 说明不能逐对抹掉方向超额。最值得先查的是按 (5964)–(5967) 在每带汇总实际 $w^*_{p0}b_{p0}$，与 (5916) 仅剩的高分数异对合用 (5654) 在相同方向上的约束。任一数表的覆盖比例都不能直接当作 (5659) 的折扣。
