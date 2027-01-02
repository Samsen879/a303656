# 真共同指标为一颗素数或带大素因子时的同阶重数和 top 方向

## 1. 对 (3969) 的减款（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

保持 [COMMONPAIR §1、(3969)](COMMONPAIR.md) 的原 schedule C、固定 parity、事先逐颗选定的目标、同一个新旧全体历史和同一份 $0\le F_{\rm test}\le5$ 的单位范数检验。不改变 (3969) 继承的零点假设。本篇新增的调用为 §2 第一族 $(\ell,\ell,\ell)$，$\ell$ 为真共同指标里的素数，以及 §4.3 两族 $(Qd,u,u),\ u\mid d,\ d\mid r$。§6.3 的一个推论再用 §2 同一族。均不使用 [CORRECTION](CORRECTION.md) 中撤回的误差常数。

略写 $J=J_I$，其余 $h,g,D,k,C,q,Q,a,r,I,\kappa_q,K,J_0$ 同 [COMMONPAIR (3911)、(3915)](COMMONPAIR.md)。特别
$$
 \begin{gathered}
 p\equiv3\bmod4\ \text{素},\quad M=(p-1)/2,\quad
 D=[h,g],\quad h=\operatorname{ord}_p9,\quad g=\operatorname{ord}_p25,\quad
 k=D/(h,g),\quad C=M/D,\\
 q=P^+(D),\quad Q=q^a\Vert D,\quad r=D/Q,\quad K=\kappa_q I(r),\\
 j=\lfloor\lg p\rfloor,\quad X=2^j,\quad V=\ln X,\quad H=\ln V,\quad
 x=X^{1/4},\qquad Y=\exp(V/H^2),\qquad R_0=\exp(V/H).
 \end{gathered}                                                     \tag{4500}
$$
$\ln$ 为自然对数，$\lg$ 以 2 为底。$v_S$ 为 $v$ 的最大 $Y$-smooth 因子，$v_L=v/v_S$，素数幂全部保留。$\omega$ 只计互异素因子，$\Omega$ 计重数。置 $s_0=\omega(r_S),\ s_1=\omega(r_L)$。

### 1.1 可直接使用的范围

在 $j\ge2^{8192}$、$X^{.21}\le C=\ell\le xV^{.01}$、$\ell$ 素、$\omega(r)\le H$ 时，以下各行任一成立，均可**去掉全部零目标的剩余价**。
$$
 \boxed{\begin{array}{ll}
 Q\ge x/V^{1.92-(.694s_1+1.792s_0)/H}, &\\
 Q\ge x/V^2,\quad s_0\le H/(32\ln H), &
             q^{v_q(k)}\ge D^{2/\ln\ln D},\\
 Q\ge x/V^{2.04},\quad s_0=0, & q\mid k,\\
 (h,g)\le Q/(V^{3.2}\tau(D)^2), &\tau(D)=\#\{d:d\mid D\}.
 \end{array}}                                                      \tag{4501}
$$
首行对 $\omega(r)\le H$ 一律包括 $Q\ge x/V^{.128}$，若 $s_0\le H/2$ 可到 $x/V^{.677}$，若 $s_0=0$ 可到 $x/V^{1.226}$。与 (3910) 有别，这里允许 $r$ 的每个素因子重复很多次。

**对 $C$ 的精细计价和大素因子扩展。** 同一份支出也适用于 $X^{.21}\le\ell\mid C,\ C\le xV^{.01}$，其中 $\ell$ 为素数，$w_p=C/\ell$ 任意。此时可将 (4501) 前三行对 $Q$ 的下限再乘 $T_C/\Xi_H(w_p)$，第四行对 $(h,g)$ 的上限再乘 $w_p$。这里 $T_C=\max(C/x,V^{-1})^3/V^{.03}\le1$，$\Xi_H$ 见 (4504)，至少为 1，$w_p=1$ 时恰等于 1。例如 $C=\ell\le x/V^{.35}$ 时，前三行的分母幂次都可再加 $1.08$。若 $w_p\ge V^{.743}$，第三行亦可省去 $q\mid k$，见 (4532)。

第二、三行即使去掉最右列的条件，尚未删下来的每颗也必须有大量素数共享同一真阶 $D$ 和一条低位方向。第二行所需共享模数 $d$ 满足 $d\mid r,\ r/d\mid r_S,\ d\ge r/R_0$。第三行必须共享整个 $r$，而且在当前 top 的每一层 $q^i,\ 1\le i\le a$ 都要占据许多不同方向。精确门槛和实际合并规则见 §6。特别是同阶完整方向重复再多次也只算一次。第四行不再要求 $Q$ 接近四次根，见 §8 的逐投影版本。

另一个独立范围不限制 $C$ 的因数分解或 $\omega(r)$。写 $D_{>z}=\prod_{t>z,\ t\ {\rm prime}}t^{v_t(D)}$。在
$$
 \boxed{\qquad
 j\ge2^{8192},\qquad X^{.21}\le C\le x\exp(.005V/H),\qquad
 D_{>(V/64)^3}\le\exp(.1V/H)
 \qquad}                                                          \tag{4502}
$$
可去掉全部零目标。若还有 $k\le\sqrt D\exp(.06V/H)$，可整颗删除。这包括 $q\le(V/64)^3$ 的相应各颗。证明见 §7。

### 1.2 在原式中的位置

在 (3912) 内令 $E_0$ 是按 §§2–6、8 的规则删下的零型与 (4502) 的并集，$E_1$ 为 (4502) 中满足上述 $k$ 界的部分。规则可按固定 parity 使用，若本来不活跃则零型直接计入 $E_0$。若需同一张无关 parity 的上界表，可对每张表都列入全部素数，先忽略符号是否允许。沿用 (3969) 的其余各项，替换为
$$
 \boxed{\qquad
 \frac{5K}{M}\left[\max\left\{
   \mathbf1_{p\notin\mathcal E_{10}\cup E_0}\widetilde F_0,\
   \mathbf1_{p\notin E_1}\widetilde F_1\right\}
                 -L_j(C)-J_p-J_{9,p}\right]_+ .
 \qquad}                                                          \tag{4503}
$$
(3912) 外不变。新增内积小于 $2^{-70}+2^{-100}$，与 (3969) 同算仍小于 $2^{-60}$。这是对原 (12) 所需的算术输入的减弱。尚未对 (4503) 合计出目标预算，特别没有解决小 $Q$ 且两个阶都含完整 top 幂的一般情形。

## 2. 按真共同指标合并所有窗

以下到 §6 只取具有指定大素因子 $\ell$ 的真共同指标，$\ell$ 因 $C\le X^{.4}$ 唯一。定义
$$
 \begin{gathered}
 j\ge2^{24},\quad X^{.21}\le\ell\mid C,\quad
 C\le X^{.4},\quad \ell\ \text{素},\quad w_p=C/\ell,\quad H_\ell=\ln\ln\ell,\qquad
 B_p=\frac{w_p\sqrt p}{C^2 H_\ell(\ln H_\ell)^2},\\
 \psi(w)=\min\{w,(1+\ln w)^2\},\qquad
 F(w)=w/\psi(w),\qquad
 \Xi_H(w)=\frac{F(w)}{(1+\ln F(w)/H)^2}.
 \end{gathered}
                                                                    \tag{4504}
$$
此时 $V>10^7,\ H>16,\ H-2<H_\ell<H$。$F\ge1$，故 $\Xi_H\ge1$，可用 $e^{z/2}\ge 1+z/H$ 对 $z=\ln F$。第一族 $(\ell,\ell,\ell)$ 的 GRH 在 [FACTORINTEGRAL (2846)](FACTORINTEGRAL.md) 第一式给
$$
 \sum_{p\ \text{如 (4504)}}\frac{B_p}{D_p}
 \le 2.758\sum_{\ln\ell>2^{20},\ \ell\ {\rm prime}}
               \frac1{\ell H_\ell(\ln H_\ell)^2}<16 .               \tag{4505}
$$
确实 $1<\ln p/\ln\ell\le(V+1)/(.21V)<50/9$，而 $B_p/D=\sqrt p/(M\ell H_\ell(\ln H_\ell)^2)$。各个 $\ell$ 在全部窗、全部余因子 $w_p$ 上合计只用一次 (2846)，该式的证明在 FACTORINTEGRAL §2，不需该文 §3 的素数估计。由 [COMMONPAIR §10.3](COMMONPAIR.md) 的初等比较，对 $z\ge e$ 有
$$
 \ln\ln z-1\le\sum_{t\le z,\ t\ {\rm prime}}1/t
 \le\ln(1+\ln z)+2 .                                                \tag{4506}
$$
按 $2^i<\ln\ell\le2^{i+1},\ i\ge20$ 分组，每组素数倒数和至多 4，故 (4505) 的上界至多 $2.758\cdot4/(\ln2\cdot\ln(19\ln2))<16$，用了从 19 起的积分。

只有实际零目标使用下面的付款。在固定 parity $(c_1,c_2)$，允许先排除 $(3/p)^{c_1}(5/p)^{c_2}\ne-1$ 的不活跃标号，括号为 Legendre 符号。其余如 [ORDERLOAD §1.1](ORDERLOAD.md)，零事件为 $(2u+c_1,2v+c_2)\bmod D$ 落在原始线 $\xi_p(D)$ 上。对每个 $d\mid D$ 写
$$
 \xi_p(d)=\{(i,l)\bmod d:(9^i25^{-l})^{D/d}=1\bmod p\}.              \tag{4507}
$$
模 $d$ 的线就是完整线的投影。即使加入不活跃标号，仍可用同一条线作上界。这里的 $u,v$ 是原低位及当前块上的指数坐标，奇模数上的平移与倍乘均可逆。

## 3. 按同阶实际投影收费

### 3.1 候选表和当前重数

任选至多五张不交的 (4504) 候选表。要同时使用 (4501) 和 §6.3 时，从全表顺次取 (4501) 第二行、第三行、§8 的 (4541)、§6.3 的范围、其余各颗，每次只取尚未取过的颗。先去掉已由 (3969) 付清的零项。例如在 (4501) 的范围若 $a>64H$，已有 $K\le2^{1+H}\le V^3,\ \operatorname{rad}(D)\le X^{(1+H)/(64H)}\le X^{7/64}$，直接按 [COMMONPAIR (3918)、(3939)](COMMONPAIR.md) 得 $y_{p,0}^{(1)}>1$。此处只使用 (3939) 的最后一步，不要求 $\Phi_{p,0}\le V^2$。

分表时前两张均用 §1.1 的 $T_C/\Xi_H(w_p)$ 扩展，但第三行的专表仍只收 $q\mid k$ 的标号。$w_p\ge V^{.743}$ 且 $q\nmid k$ 的标号留在后续各表上使用 (4532)。首行的付款可以在任一张表上使用，不另开表。

固定一张表及其中当前未删部分 $U$。对每个 $(p,d),\ d\mid r$，键为 $A=(q,a,d,\xi_p(d))$。记 $v=r/d$。在一个键上、一个真阶 $D=Qdv$ 内，定义
$$
 \begin{split}
 m_{D,A}(U)&=
 \sum_{\eta:\ \eta\bmod d=\xi}
   Q\,\mu_Q\left(\ \bigcup_{\substack{t\in U:\ D_t=D\\
                                   \xi_t(D/Q)=\eta}}\xi_t(Q)\right),\\
 S_A(U)&=\sum_{D=Qdv}\frac{I(dv)}{D}\,m_{D,A}(U).
 \end{split}                                                       \tag{4508}
$$
$\eta$ 取模 $D/Q$ 的原始线，$\mu_Q$ 为两坐标模 $Q$ 的均匀概率，第一式 $\xi$ 是键中的线。第二式只取当前键出现的不同阶。每个 $\eta$ 的贡献至多 $Q$，也至多有此 $\eta$ 的素数颗数。$v=1,\ a=1$ 时若有 $t>0$ 条互异 top 线，则 $m=(1+t(q-1))/q$，因不同线只在零点相遇。这一步在真实 top 上取并集。

即使初始表无限，各 $D$ 的条目也有限。由 $p^{.6}\le p/C\le3D$，固定 $D$ 至多有 $(3D)^{2/3}$ 个 $C$。固定 $q$ 时 $I(D)\le 2^q$，所有 $D$ 上的 $\sum D^{-1/3}$ 不超过有限乘积 $\prod_{t\le q}(1-t^{-1/3})^{-1}$，$t$ 取素数。因此 $S_A$ 有限，且对逐次递减的表连续取极限。

用下列固定权，也可改用对每个 $q$ 满足 $\sum_v\theta_q(v)/v\le1$ 的任意正权，求和范围是全部素因子小于 $q$ 的正奇数，含 1。
$$
 \begin{gathered}
 M_q=\prod_{3\le t<q}(1-1/t)^{-1},\quad
 M_{q,b}=\prod_{\substack{3\le t<q\\t\ge q^{1/2^b}}}(1-1/t)^{-1},\\
 \theta_q(v)=\frac{\mathbf1_{v=1}}4+\frac1{4M_q}+
    \sum_{b\ge1}\frac{\mathbf1_{P^-(v)\ge q^{1/2^b}}}{4(b+1)^2M_{q,b}} .
 \end{gathered}                                                     \tag{4509}
$$
乘积只取素数，$P^-(1)=+\infty$。展开即得所需和式。由 (4506) 及 $\sum_{n\ge2}1/(n(n-1))=1$，
$$
       M_q\le e^4 V,\qquad M_{q,b}\le e^6 2^b,\qquad
                  \theta_q(v)\ge1/(256 V) .                         \tag{4510}
$$
第一式用 $q<X$。第二式在 $q\ge e$ 时，上端 $\ln(1+\ln q)\le\ln\ln q+\ln2$，下端 $z=q^{1/2^b}$ 用 $\sum_{t<z}1/t\ge\ln\ln z-2$，$z<e$ 时也成立。再加对数展开中二次及以上的至多 1。

### 3.2 判定式

§4 将给出可直接支付的 $(p,d)$，其余记作 $d\in\mathcal R_p$。一颗的判定式为
$$
 \boxed{\quad
 \frac{a^2\kappa_q I(r)^2}{Q}
 \sum_{d\in\mathcal R_p}\frac{J(d)}d
    \min\left\{\frac{m_{D,A}(U)}{\theta_q(v)},\
                  \frac{dQ}{I(r)}S_A(U)\right\}
                     < 2^{-156} B_p .
 \quad}                                                            \tag{4511}
$$
每次同时删除全部通过者，重算 (4508)。可以中途停止。取连续所有有限步的并时，终表每个成员在终表上仍不通过，因为左端随表递减且按 §3.1 收敛。也可只做一个有限面板上的判定，所得删除只在这份面板使用。

### 3.3 证明

给各个删下的标号按删除轮次和同轮的素数大小排先后。对每个固定 $D,\eta$，按逆序分配 top 上被覆盖的点，令
$$
  y_p=Q\,\mu_Q\left(\xi_p(Q)\setminus
       \bigcup_{\substack{t\ \text{较晚删除}\\D_t=D,\ \xi_t(r)=\eta}}
                       \xi_t(Q)\right)\in[0,1],\qquad\eta=\xi_p(r).
                                                                    \tag{4512}
$$
每个 $D,\eta$ 只有有限项。总分配精确等于该组的 top 并集乘 $Q$，在任一删除时刻一个 $D,A$ 的后缀和（含当时的项）不超过 (4508) 的 $m_{D,A}(U)$。当只检查一份有限面板时，把面板中实际删下零目标涉及的各 $D$ 的整组已删标号都取来作上界，仍为有限和。它们只用该面板已有的模 $D$ 坐标，真实历史与 $F_{\rm test}$ 均未换掉。

记 $\tau_p^0$ 为 (4507) 的整条线在给定低位后的当前比例。对每个 $D,\eta$，低位事件相同，当前比例为该低位示性函数除以 $Q$。所以实际删下的零目标的条件并集比例逐点至多为相应 $\sum y_p\tau_p^0$。在同一 $q$ 跨 $j,\ell,a$ 使用 [COMMONPAIR (3931)](COMMONPAIR.md) 的零型证明。该证明只用两个真阶、模 $(r,r')$ 的线、同一历史上的一次 inflation 和各自的当前条件比例。再用 $\sum_{a\ge1}1/a^2<2$，得到平方范数
$$
 E=\sum_q\kappa_q\mathbf E_{P_{q^-}}
     \left(\sum_{p:q_p=q}y_p\tau_p^0\right)^2
 \le 2\sum_A a^2\kappa_q J(d)
              \left(\sum_{p\ \text{在键 }A}y_p I(r_p)/D_p\right)^2 .
                                                                    \tag{4513}
$$
同一个 $D,\eta$ 内的并集已经由 (4512) 处理。对不同组，在 (4513) 仍是两个条件比例的乘积，不取两个 top 线在同一个当前点的交。

把每个键内的和在平方前分成至多九部分，代价为外乘 9。六部分由 §4.1–4.2 的直接规则支付，一部分由 §4.3 支付，每部分除去外面 $2\cdot9$ 后均至多 $16\cdot 2^{-156}$。最后两部分在各颗删除时按 (4511) 取达到最小值的一支。具体地，写 $z_p=I(r_p)/D_p$。

* 取 $S_A$ 的部分，每个平方按较早删除的一端计，包括对角，至多 $2\sum_p y_p z_p S_A(U_p)$。$U_p$ 表示删 $p$ 前的整张表。
* 取 $m$ 的部分，先按 $D=Qdv$ 用 Cauchy，权为 $\theta_q(v)/v$。每个平方至多
$$
    \sum_D\frac{v}{\theta_q(v)}
                  \left(\sum_{p:\ D_p=D}y_p z_p\right)^2
    \le 2\sum_p\frac{v}{\theta_q(v)} y_p z_p^2 m_{D_p,A}(U_p).
$$

各自乘 $a^2\kappa_q J(d)$，合计正好由 (4511) 左端乘 $2y_p/D_p$ 控制。因此两支合计小于 $32\cdot 2^{-156}$，用了 (4505)。这给
$$
      E\le 18(7\cdot16+32)2^{-156}<2^{-144}.                         \tag{4514}
$$
每张表在同一检验上的内积小于 $2^{-72}$，五张表的合计小于 $2^{-70}$，因为 $25\cdot18(7\cdot16+32)=64800<2^{16}$。此处的每张表跨所有窗，没有再为窗数或候选集合的大小付费。

## 4. 不检查实际重数就能支付的投影

### 4.1 六组互补因子权

令 $u_t=\lceil\sqrt t\rceil$，$R(v)=\prod_{t^e\Vert v}u_t^{e-1}$，只取素数。下表每行都在该行的条件内定义 $W_i(v)$。第 3、5 行可重叠，任一通过便可，用于证明时每个 $(p,d)$ 只分到一个通过的行。
$$
\begin{array}{c|l|l|c|c}
 i& v=r/d\ \text{的条件}& W_i(v)&(\beta_i,\eta_i,c_i)&(\rho_i,\mu_i)\\ \hline
 0&v=1&1&(0,0,20)&(208,.05)\\
 1&1<v\le R_0,\ v_L=1&R(v)&(0,0,20)&(208,.05)\\
 2&v>R_0,\ v_L=1&R(v)&(3,0,700)&(896,.14)\\
 3&v_L>1,\ v_S>1&(2/3)^{\omega(v_S)}R(v_S)8^{\Omega(v_L)}
                   &(1/3,18,70)&(256,.085)\\
 4&v_L>1,\ v_S=1&16^{\Omega(v_L)}&(1,34,120)&(304,.115)\\
 5&v_L>1,\ v_S>1&H^{-\omega(v_S)}R(v_S)16^{\Omega(v_L)}
                   &(1,34,120)&(304,.115)
\end{array}                                                        \tag{4515}
$$
每颗对每个有至少一个合格约数的行计算
$$
 \begin{gathered}
 T_i(p)=\sum_{\substack{d\mid r\\v\ \text{满足第 }i\text{ 行}}}
              \frac{J(d)}{dW_i(v)},\qquad
 G_i(p)=\frac{\psi(w_p)a^2\kappa_q I(r)^2 T_i(p)}{B_p},\qquad
 n_i=\lceil\lg G_i(p)\rceil,\\
 m=\left\lceil\lg(C/x)\right\rceil,\qquad \Lambda=2^m.
 \end{gathered}                                                     \tag{4516}
$$
这里 $m$ 是新的相对位置，$m,n_i$ 均允许负数。$T_i$ 对满足该行的全部约数求和，不能只留下尚未通过别行的约数。若
$$
 \boxed{\qquad 2^{n_i}\Lambda(1+|n_i|)^2(1+|m|)^2 H^{1+\eta_i}
                  \frac{x}{Q V^{2+\beta_i}}\le 2^{-\rho_i},
 \qquad}                                                          \tag{4517}
$$
第 $i$ 行合格的全部 $(p,d)$ 便直接通过。

先给出各行计数所需的界。对所有 $1\le Z\le X$，
$$
     \sum_{\substack{v\le Z,\ v\ {\rm odd}\\
                    v\ \text{满足第 }i\text{ 行}}} W_i(v)
          \le 2^{c_i} Z H^{\eta_i} V^{-\beta_i}.                    \tag{4518}
$$

**第 0、1 行。** 对奇素数 $t$ 有 $u_t\le2\sqrt t,\ u_t/t\le2/3$。展开 $R$ 的非负约数和，局部差分在 $t$ 处为 0、在 $t^e,\ e\ge2$ 处为 $(u_t-1)u_t^{e-2}$。所以
$$
 \sum_{v\le Z,\ v\ {\rm odd}} R(v)
 \le Z\prod_{t\ge3}\left(1+\frac{u_t-1}{t(t-u_t)}\right)
 \le Z\exp\left(6\sum_{n\ge3}n^{-3/2}\right)\le e^{12}Z .
$$
乘积取素数。第 0 行只有 1。

**第 2 行。** 取 $\sigma=4/\ln Y<.01$。$u_t t^{-1+\sigma}\le3/4$，在 $t=3$ 直接验，在 $t\ge5$ 用 $u_t\le1.5\sqrt t$。故光滑数的 Euler 乘积满足
$$
 \ln\sum_{v_L=1,\ v\ {\rm odd}}\frac{R(v)}{v^{1-\sigma}}
 \le\sum_{t\le Y,\ t\ {\rm prime}}\left(\frac1t+
                \sigma e^4\frac{\ln t}t\right)+8\sum_{n\ge3} n^{-1.48}
 < H+480 .                                                         \tag{4519}
$$
一次项用 $e^w-1\le w e^4$ 对 $0\le w\le4$，再用 (4506) 和 [COMMONPAIR §2.1](COMMONPAIR.md) 的 $\sum_{t\le Y}\ln t/t\le2\ln Y$。二次以上项用等比级数。由于 $R_0^\sigma=V^4$，在和中乘 $Z/R_0^\sigma$ 即得 (4518)，$e^{480}<2^{700}$。

**第 3、4、5 行。** 先按相同乘积定义把 $W_i$ 延伸至所有正奇数，第 4 行仍要求 $v_S=1$。写小素数权的系数为 $\alpha$，分别是 $2/3,0,1/H$，大素数权的底为 $A$，分别是 $8,16,16$。小素数局部和除去 1 为 $\alpha/(t-u_t)$，大素数处为 $A/(t-A)$。由 (4506) 得
$$
 \begin{split}
 \ln \sum_{z\le X,\ z\ {\rm odd}} W_i(z)/z
 &\le \alpha\left(H+3+6\sum_{n\ge3}n^{-3/2}\right)
      + A(4+2\ln H)+1 .
 \end{split}                                                       \tag{4520}
$$
因 $Y=e^{V/H^2}$，$\sum_{Y<t\le X}1/t\le4+2\ln H$，且 $2A^2\sum_{n>Y}n^{-2}<1$。右端对第 3 行至多 $(2/3)H+43+16\ln H$，对第 4、5 行至多 $67+32\ln H$。

取 $v$ 的最大素因子 $t>Y$，写 $z=v/t$，则 $W_i(v)=A W_i(z)$，包括 $t\mid z$。固定 $z$ 时 $Y<t\le Z/z$ 中的素数至多 $4Z/(z\ln Y)$，因为 $\vartheta(w)=\sum_{t\le w,\ t\ {\rm prime}}\ln t\le4w$。后式可把 $w$ 向上取至 2 的幂，再对每个二倍段用 $\binom{2n}{n}\le4^n$。代回 (4520)，用 $32e^{43}<2^{70},\ 64e^{67}<2^{120}$ 及 $1/\ln Y=H^2/V$ 得 (4518)。

### 4.2 固定真阶后的 Cauchy 系数

每个 $(p,d)$ 在第 $i$ 行给权
$$
 b_{p,d,i}=\frac{B_p}D\frac{J(d)}{d W_i(v) T_i(p)} .
$$
对固定 $i$ 的全表合计不超过 16，由 (4505)。在 (4513) 中、每个键的该部分用此权作 Cauchy，$y_p\le1$，除去 $2\cdot9$ 后只须证明
$$
 \sum_{p\text{ 在此键且用此行}}
       \frac{a^2\kappa_q J(d) I(r_p)^2}{D_p^2 b_{p,d,i}}
 =\sum_p \frac{G_i(p)}{\psi(w_p)} W_i(v)\frac d{D_p}\le 2^{-156}.    \tag{4521}
$$
令 $N_{D,w}$ 为一窗内真阶等于 $D$ 且 $w_p=w$ 的 (4504) 素数颗数。此时 $p=2Dw\ell+1$，$X/(2Dw)\le\ell<X/(Dw)$。若非空，$\ln(X/(2Dw))\ge\ln(\ell/2)>.2V>10^6$。在 [PRIMEINDEX (515)](PRIMEINDEX.md) 取偶数 $2Dw$，由 [COMMONPAIR (3938)](COMMONPAIR.md) 的初等证明得 $J_0(2Dw)\le32H$，因为 $2Dw=(p-1)/\ell<X$。于是
$$
          N_{D,w}\le\frac{8.05\cdot32H X}{2Dw(.2V)^2}
               \le \frac{2^{12}H X}{Dw V^2},\qquad
    \sum_w\frac{N_{D,w}}{\psi(w)}\le\frac{2^{14}H X}{D V^2}.         \tag{4522}
$$
末步用 $\sum_w 1/(w\psi(w))\le\sum_w(w^{-2}+1/(w(1+\ln w)^2))<4$，第二项从 1 起作积分。这里必须用 $\ell$ 和 $2Dw\ell+1$ 同为真素数，但不需要 $\ell\nmid D$ 或 $D$ 内各因子互素。

再固定 $j,m,n_i$，有 $v\ge U=X^{3/4}/(2\Lambda Qd)$。按 $[2^bU,2^{b+1}U)$ 分段，(4518) 给
$$
 \sum_{\substack{U\le v\le X\\\text{第 }i\text{ 行}}}
       W_i(v)/v^2\le 4\cdot 2^{c_i}H^{\eta_i}/(U V^{\beta_i}).
$$
若 $U<1$，止于 1 以下的段为空，若末段上端超过 $X$ 则截至 $X$。$v$ 总取奇数。代入 (4522)，该格对 (4521) 的贡献至多
$$
  \frac{2^{n_i+14} H X}{Q^2d V^2}\sum_v\frac{W_i(v)}{v^2}
   \le 2^{c_i+17}\,2^{n_i}\Lambda H^{1+\eta_i}\frac{x}{Q V^{2+\beta_i}}.
                                                                    \tag{4523}
$$
固定其余参数时 $H^{1+\eta_i} x/V^{2+\beta_i}$ 随 $j$ 相邻比至少 $8/7$，用 $2^{1/4}(j/(j+1))^5>8/7$。只加满足 (4517) 的 $j$，故按最大合格项的 8 倍即可。再加 $n_i,m\in\mathbb Z$ 两次用 $\sum_m(1+|m|)^{-2}<3$。每行都有 $72\cdot 2^{c_i+17-\rho_i}<2^{-156}$，得 (4521)。

### 4.3 同向的中间模数

在 $d\mid r$ 的全部投影上另取 $W=1,\ T=\sum_{d\mid r}J(d)/d$，
$$
 \Phi^\circ_p=\kappa_q I(r)^2T,\qquad
 n_*=\max(0,\lceil\lg(a^2\Phi_p^\circ/B_p)\rceil).
$$
以下是第七种直接通过的条件。
$$
 \boxed{\quad
 2^{n_*}\Lambda(1+n_*)^2(1+|m|)^2
      \max\left\{\frac{x J_0(Qd)}{VQd},\frac d x\right\}
                  \le2^{-180}.
 \quad}                                                            \tag{4524}
$$
这里用两族 $(Qd,u,u),\ u\mid d$ 的 GRH，按 [COMMONPAIR §3.2](COMMONPAIR.md) 在 (3929) 之前的同向分裂估计。在每一窗，一个固定键上的素数至多 $X/(Vd\varphi(Qd))+10\sqrt X$。直接在 [SUBFIELD (253)–(255)](SUBFIELD.md) 用模 $Qd$、分母 $d$ 和线的原始生成元得到该式，因 $Qd\le X$。原 §3.2 仅在 $B_{Q,d}<1$ 时才需要这个数，但计数本身不依赖该条件、共同指标的窗或 $v$ 的范围。

仍按 §4.2 用 $b_{p,d}=(B_p/D)(J(d)/d)/T$。固定键及 $j,m,n_*$，因 $D\ge X^{3/4}/(2\Lambda)$，类比 (4521) 的系数至多
$$
      20\cdot2^{n_*}\Lambda
          \left(\frac{x J_0(Qd)}{VQd}+\frac d x\right).
$$
两项分别从末端和首端按相邻比 $8/7$ 求和，再用 (4524) 得总系数至多 $20\cdot16\cdot6\cdot2^{-180}<2^{-156}$。故 §3.3 所用七笔都已经证明。

## 5. 互异素因子数给出的范围

### 5.1 保留重因子

把 (4516) 的约数和放大到相应的完整乘积，去掉 $v$ 的大小和非空条件，但若要求 $v_S=1$ 或 $v_L=1$ 则保留。下列界不随素数幂的指数变大。
$$
 \begin{array}{c|c|c}
 i & I(r)^2T_i\ \text{的上界}& \chi_i H\\ \hline
 0 & I(r)                  & .694(s_0+s_1)\\
 1,2&6^{s_0}2^{s_1}        &1.792s_0+.694s_1\\
 3 &8^{s_0}(5/2)^{s_1}     &2.080s_0+.917s_1\\
 4 &2^{s_0}(9/4)^{s_1}     &.694s_0+.811s_1\\
 5 &(2+4H)^{s_0}(9/4)^{s_1}&s_0\ln(2+4H)+.811s_1
 \end{array}                                                       \tag{4525}
$$
第三列给第二列自然对数的上界。为看清 $d$ 和 $v$ 含同一素数时的系数，固定 $t^b\Vert r$，写 $\gamma=\gamma_t$，$\alpha_i=\gamma J(t^i)/t^i$ 对 $i\ge0$。$\alpha_0=\gamma$，$i\ge1$ 时 $0<\alpha_i\le1-1/t$。局部因子为 $\gamma U_b$，$U_b=\sum_{i=0}^b\alpha_i/W(t^{b-i})$。只准 $i=b$ 时该因子至多 $\gamma$。

对 $W(t^e)=A^e,\ A=8$ 或 $16$，$U_1\le1+2/A$，$U_b\le1+U_{b-1}/A$ 给 $U_b\le1+2/A$。对 $W(t^e)=\alpha u_t^{e-1}$（$e\ge1$），$\alpha=1,2/3,1/H$，令 $w=1/u_t$，则 $w^2\le1/t$，
$$
 U_1\le1+2/\alpha,\qquad
 U_b=wU_{b-1}+\alpha_b+(1/\alpha-w)\alpha_{b-1}\le1+2/\alpha
                 \quad (b\ge2).                                    \tag{4526}
$$
归纳时右边与 $w(1+2/\alpha)+(1+1/\alpha-w)(1-w^2)$ 之差为 $(1-w)^2/\alpha+w^2(1-w)$。乘回 $\gamma\le2$ 就得到 (4525)。特别第 0 行中 $\kappa_q I(r)^2T_0\le K$。

### 5.2 幂次比较

取 $j\ge2^{8192},\ a\le64H,\ C\le xV^\gamma,\ -1\le\gamma\le.01$ 并满足 (4504)。若 $\chi_i\le3$，则
$$
 \boxed{\qquad Q\ge \frac{x}{\Xi_H(w_p)V^{\,2+\beta_i-\mu_i-3\gamma-\chi_i}}
                 \quad\Longrightarrow\quad
              \text{第 }i\text{ 行的全部投影通过 (4517)} .\qquad}       \tag{4527}
$$
有 $1/B_p\le V^{2\gamma}H^3/w_p$。记 $A=2^{13}H^5 V^{\chi_i+2\gamma}$，$F=F(w_p)$，则 $G_i\le A/F$。由 (4516)、(4525) 得
$$
 2^{n_i}(1+|n_i|)^2\le \frac{2^{20}H^7 V^{\chi_i+2\gamma}}{\Xi_H(w_p)},
 \qquad
 \Lambda(1+|m|)^2\le 8 H^2 V^\gamma .
$$
确实 $n_i\ge0$ 时 $1+n_i\le8H$ 且 $2^{n_i}\le2A/F$。$n_i<0$ 且 $A\ge F$ 时用 $2^{n_i}(1-n_i)^2\le3$。若 $A<F$，则 $n_i\le l=\lceil\lg(A/F)\rceil\le0$。写 $n_i=l-j'$，用 $2^{-j'}(1+j')^2\le3$ 得上界 $3\cdot2^l(1+|l|)^2\le 6(A/F)(1+(2H+\ln F)/\ln2)^2$，因 $A\ge V^{-2}$。括号不超过 $3.1(H+\ln F)$，仍满足首式。对末式，若 $m_0=\lceil\gamma H/\ln2\rceil\le-2$，$2^m(1-m)^2$ 在 $m\le m_0$ 的整数上递增，故上界为 $2V^\gamma(1+H/\ln2)^2$。若 $m_0\ge-1$，则 $V^\gamma>1/4$，$m\le0$ 时用 $2^m(1-m)^2\le4$，$m>0$ 时 $m\le1+.01 H/\ln2$。因此只须
$$
             2^{\rho_i+23} H^{10+\eta_i}\le V^{\mu_i}.             \tag{4528}
$$
在 $j=2^{8192}$ 用 $H\le8192,\ V>2^{8191}$ 即得，因为 $\rho_i+23+13(10+\eta_i)<8191\mu_i$ 对每行成立。其后用 $\mu_i H>10+\eta_i$。

下面取 $\gamma=\max(-1,\ln(C/x)/H),\ C\le xV^{.01},\ \omega(r)\le H$。因此 (4527) 的 $V^{3\gamma}$ 等于 $T_C V^{.03}$。第 0 行门槛不高于第 1 行，第 2 行更低。第 3 行与第 1 行允许的分母幂次之差至少
$$
        1/3-.035-(.288s_0+.223s_1)/H>0 .
$$
第 4 行允许幂次至少 $3-.115-.03-.811=2.044$。故 (4501) 首行成立。若 $s_0\le H/(32\ln H)$，则 $\ln(2+4H)<1.2\ln H$，故第 5 行允许幂次至少 $3-.115-.03-.811-1.2/32>2$。所以当
$$
 \begin{array}{lll}
    Q\Xi_H(w_p)\ge T_C x/V^2,\quad s_0\le H/(32\ln H) &
       \Longrightarrow & d\in\mathcal R_p\ \Rightarrow\
                                  r/d\mid r_S,\quad r/d\le R_0,\\
    Q\Xi_H(w_p)\ge T_C x/V^{2.04},\quad s_0=0 &
       \Longrightarrow & \mathcal R_p\subseteq\{r\}.
 \end{array}                                                       \tag{4529}
$$
第一行用第 2、4、5 行，第二行只需第 4 行。很小的 $Q$ 仍然可以直接使用 (4517)、(4524)、(4511)。

## 6. 终表必须留下的真实投影

### 6.1 近乎整个低位方向相同

设 $\tau(n)$ 为正约数数目。在 §5.2 末段的范围及 (4529) 第一行的条件下，若 $p$ 在终表，必有一个 $d\in\mathcal R_p$ 同时满足
$$
 \boxed{\qquad
     d\ge r/R_0,\quad r/d\mid r_S,\quad
     m_{D,A}\ge \frac{w_p Q}{V^3\tau(r_S)},\qquad
     d S_A\ge\frac{w_p}{V\tau(r_S)} .
 \qquad}                                                          \tag{4530}
$$
为看两项确实共用同一个 $d$，在未通过的 (4511) 中共有至多 $\tau(r_S)$ 项，$J(d)/d\le1$。故某个 $d$ 的较小值至少为
$$
       \frac{2^{-156}Q B_p}{a^2\kappa_q I(r)^2 \tau(r_S)} .
$$
由 (4510)、$B_p^{-1}\le V^{.02}H^3/w_p,\ I(r)\le V^{.694},\ a\le64H$ 得 (4530)。两项分别只需 $2^{177}H^5<V^{.592}$ 和 $2^{169}H^5<V^{.286}$。右边的 $\tau(r_S)$ 照实包含重因子。

在 (4501) 第二行的专表，固定 $D$，取最小的 $b\ge1$ 使 $q^b\ge D^{2/\ln\ln D}$。整张表中此 $D$ 的标号均有 $q^b\mid k$。由于 $a=\max(v_q(h),v_q(g))$，一条轴的 $q$ 部分至多 $q^{a-b}$，另一条为 $q^a$。于是模 $q^b$ 的投影只能是两条坐标轴之一。每份完整低位线 $\eta$ 的 top 并集测度至多 $2/q^b$。从一条模 $d$ 的原始线到模 $r$ 的提升数至多
$$
             v\prod_{t\mid v}(1+1/t)\le v J_0(v).
$$
乘积只取素数。局部从 $t^i$ 升到 $t^e$，$i\ge1$ 时把单位坐标规范为 1，有 $t^{e-i}$ 个选择。$i=0$ 时先选哪个坐标为单位，第一个不是单位时第二个必为单位，共 $t^e+t^{e-1}$ 个。由 (3938)、$D\ge X^{.74}$ 及 (4529) 得
$$
 m_{D,A}\le 2Q vJ_0(v)/q^b
      \le64Q H\exp(-.48V/H)<Q/(V^3\tau(r_S)).                       \tag{4531}
$$
末步用 $\tau(r_S)\le(2V)^H$，以及 $6\ln2+\ln H+3H+H(H+1)<.48e^H/H$ 在 $H>.69\cdot8191$ 成立。与 (4530) 矛盾，证明第二行。这一步使用真 $D$ 同时约束整个键的方向，未把两颗的指标当作独立。

### 6.2 必须占据 top 的许多方向

在 (4529) 第二行，若 $p$ 在终表，必有 $d=r$，把 $A=(q,a,r,\xi_p(r))$ 代入 (4511) 第一支。因 $\theta_q(1)\ge1/4$ 及 (4525) 第 0 行，
$$
 \boxed{\qquad
  \mu_Q\!\left(\ \bigcup_{\substack{t\ \text{在终表}:D_t=D\\
                                      \xi_t(r)=\xi_p(r)}}\xi_t(Q)\right)
     =m_{D,A}/Q\ge \frac{2^{-158}B_p}{a^2 K}>\frac{w_p}V .
 \qquad}                                                          \tag{4532}
$$
末步实际可用 $2^{171}H^5<V^{.029}$，由 $B_p^{-1}\le V^{.02}H^3/w_p$ 和 $K\le 2V^{.694}$ 得并集测度严格大于 $w_p/V^{.743}$。因此在任一表上，满足 (4529) 第二行且 $w_p\ge V^{.743}$ 时都不能留到终表。对每个 $1\le i\le a$，模 $q^i$ 的每条线抬回到 $Q$ 上的测度是 $1/q^i$，故这些素数的模 $q^i$ 投影至少有 $2^{-158}B_p q^i/(a^2K)$ 条不同线。

在 (4501) 第三行的专表，因 $q\mid k$，模 $q$ 的投影只可能是两条轴。又因 $D\ge X^{.74},\ a\le64H$，当 $r=1$ 时 $\ln q\ge.74V/(64H)$，$r>1$ 时 $q>Y$，两种情况都有 $q>2V$，违反 (4532)。所以整张专表可删。对于有相同低位线的不同 top 线，如果没有 (4532) 的附加估计，不能只按低位线合并。

### 6.3 小 $Q$ 下的一组例外轮

独立取
$$
 j\ge2^{8192},\qquad p^{.24}\le\ell\mid C,\quad C\le e p^{1/4},\qquad
                    P^-(D)>D^{1/6}.                               \tag{4533}
$$
若此范围在 §3.1 留出的专表上仍有终表成员，每颗必须有以下两种情况之一。

1. 它所在的 $(q,a)$ 满足 $S_{(q,a,1,\xi(1))}\ge2^{-182}/(H(\ln H)^2)$。
2. 它有一个 $d\mid r$ 满足
$$
 \boxed{\qquad d>\frac{x}{2^{220}H(\ln H)^4},\qquad
       m_{D,A}\ge\frac{Q}{2^{200}H(\ln H)^2},\qquad
       dS_A\ge\frac1{2^{182}H(\ln H)^2} .
 \qquad}                                                          \tag{4534}
$$

事实上 $a\le6,\ \Omega(r)\le6,\ B_p^{-1}\le8H(\ln H)^2$，故由 (3917) 得
$$
 a^2\Phi_p^\circ/B_p\le 2^{26}H(\ln H)^2 .
$$
把 (4511) 左端用 $\sum_{d\mid r}J(d)/d$ 乘最大的一项较小值来界。因 $\theta_q(v)\ge1/(64M_{q,3})\ge2^{-18}$（用 $P^-(v)\ge q^{1/8}$），必有一个未直接通过的 $d$ 满足 (4534) 后两式。若 $d>1$，则 $Qd>D^{1/3}>x/2$，故 $x J_0(Qd)/(VQd)\le64H/V$。又 $1+n_*\le8\ln H$ 及 $\Lambda(1+|m|)^2\le36$，所以 (4524) 不成立必有 (4534) 第一式。此处用了 $2^{220}\cdot64H^2(\ln H)^4<V$。

对任意 $Z\ge e^2$，第一种情况的 $(q,a)$ 在 $Z\le q\le Z^2$ 内至多
$$
         2^{193}H_Z(\ln H_Z)^2,\qquad H_Z=\ln(18\ln Z).             \tag{4535}
$$
确实 $Z\le D<Z^{12}$，$p^{3/4}\le3eD$，故 $p\le Z^{18}$，$Z^{.24}\le\ell\le Z^5$。在此专表上把 (4508) 的并集放大为全部标号之和，跨所有这些 $q,a$ 的 $S_{(q,a,1,\xi(1))}$ 总和至多
$$
 \sum_p\frac{I(r)}D\le
             2^6 e^2\sum_\ell\frac1\ell
               \sum_{p:\ \ell\mid C,\ \text{(4533)}}\frac{\sqrt p}M
              \le 2^{11}.
$$
这里 $1/D=C/M\le e^2\sqrt p/(\ell M)$，由第一族 $(\ell,\ell,\ell)$ 的 GRH 在 [HALFWEIGHT (4030)](HALFWEIGHT.md) 取 $d=\ell$，每个内和小于 $1/2$。其 $\ln\ell\ge40$ 和 $P^-(\ell)^4>\ell$ 均满足。外和由 (4506) 至多 8，在 $Z^{.24}<e$ 时以 $\sum_{t<Z^{.24}}1/t\ge\ln\ln(Z^{.24})-2$ 即可。更明确地，若 (4533) 在本段非空，则 $18\ln Z\ge V>10^7$，故 $\ln(1+5\ln Z)+2-(\ln(.24\ln Z)-2)<8$。这就给出 (4535)。该式只限制例外轮的个数，仍缺例外轮的费用和一般真表上 (4534) 的人数上界。

## 7. 真阶的光滑部分

独立证明 (4502)。这一节只使用实际 $p=2DC+1$、各固定 $D$ 在本窗只有 $X/D$ 个以内的可能 $C$，以及真阶上的一次价。此处不另加零点调用。写
$$
    z=(V/64)^3,\quad T=\exp(.1V/H),\quad
    \sigma=2/3-1/(3H),\quad D_0=X^{3/4}/(2\exp(.005 V/H)).
$$
有 $D\ge D_0,\ K\le I(D)$。零型在检验上的一次价至多 $5K/D$。非零型在 $k\le\sqrt D\exp(.06V/H)$ 时，按 [UNIFORM (173)](UNIFORM.md) 和 [COMMONPAIR §4.1](COMMONPAIR.md) 在 $d=1$ 的 Haar 界，$D\mu_p\le\Gamma_{p,1}$。此处 $D>300001$，任一预定非零目标的命中率 $\mu_p$ 均适用。用 $\max(1,\lceil41(k^2/D)^{1/3}\rceil/16)\le 3\exp(.04 V/H)$，故检验内积至多 $15\exp(.04 V/H)K/D$。每颗只计实际一种。

因此一窗内待付内积至多
$$
 \begin{split}
 15 e^{.04V/H}X\sum_{\substack{D\ge D_0,\ D\ {\rm odd}\\D_{>z}\le T}}
                 \frac{I(D)}{D^2}
 &\le 15e^{.04V/H} X D_0^{\sigma-2}
     \sum_{w\le T}\frac{\tau(w)}{w^\sigma}
            \prod_{3\le t\le z}\left(1+\frac2{t^\sigma-1}\right).
 \end{split}                                                       \tag{4536}
$$
$w$ 放宽到所有正整数，乘积只取素数。这里 $X D_0^{\sigma-2}\le 4\exp(-.24 V/H)$，因为 $\frac34(2-\sigma)=1+1/(4H)$。并且
$$
       \sum_{w\le T}\frac{\tau(w)}{w^\sigma}
            \le T^{1-\sigma}(1+\ln T)^2\le\exp(.035V/H) .           \tag{4537}
$$
第一步按 $w=ab$ 展开，第二步用 $(1-\sigma)/10<.034$ 及 $2\ln(1+\ln T)\le2H<.001V/H$。

为保留 $V^3$ 的明确系数，先取 $y\ge2^{20}$。令 $n=\lfloor y/2\rfloor$，由二项式系数及可能多出的一颗 $2n+1$ 得 $\vartheta(y)-\vartheta(y/2)\le y\ln2+\ln y$。二倍段相加，$\vartheta(y)\le 2y\ln2+(\lg y+1)\ln y\le1.5y$。取 $y=z^{.95}$ 起作分部求和，$5/8<\sigma<2/3$，得
$$
 \begin{split}
 \ln\prod_{3\le t\le z}\left(1+\frac2{t^\sigma-1}\right)
 &\le 2\sum_{t\le z,\ t\ {\rm prime}}t^{-\sigma}
             +6\sum_{n\ge3}n^{-2\sigma}\\
 &\le6z^{.95(1-\sigma)}+\frac{9 z^{1-\sigma}}{.95\ln z}+24\\
 &\le 3.4 z^{1-\sigma}/H
             \le .145 V/H.                                         \tag{4538}
 \end{split}
$$
第二行在 $t\le z^{.95}$ 用整数和，其余用 $\sum_{z^{.95}<t\le z}(\ln t)t^{-\sigma}\le1.5 z^{1-\sigma}/(1-\sigma)$。最后 $\ln z\ge2.95 H$，$6H z^{-.05(1-\sigma)}+24H z^{-(1-\sigma)}<.1$，$z^{1-\sigma}\le eV/64$。这些比较均可先取 $H=.69\cdot8191$ 并对指数与多项式之比求导。

故 (4536) 不超过 $60\exp(-.02 V/H)<V^{-4}$，从 $j=2^{8192}$ 起用积分求和小于 $2^{-100}$。为避免重算，先拿走 (4502) 付清的实际类型，§§2–6、8 只再付款给其余零型。余下各实际类型完全照 (3969)，特别 $10000P^2\le M$ 的非零目标若未在此处处理，仍按 (3948) 付清，不需要占用 $\widetilde F_0$ 的位置。原有 $L_j,J_p,J_{9,p}$ 均仍只扣一次。与 (4514) 合计新增内积小于 $2^{-70}+2^{-100}$，加上 (3969) 的 $2\cdot2^{-64}+2^{-75}+2^{-63}+2^{-70}+2^{-100}$ 后仍小于 $2^{-60}$，证得 (4503)。

## 8. 用 $(h,g)$ 排序时，真阶上还能有多少个方向

本节只在 (4504) 的范围，用 §3 的五份内积中的一份，不添零点调用。即使 $Q$ 离 $x$ 很远，也可以在每个 $D$ 内按两个阶的 gcd 限制完整方向数。给定 $D,d,\xi$ 如 (4508)，每个 $t^e\Vert D$ 写 $i=v_t(d)$。当 $i>0$，用模 $t^i$ 的一对原始生成元坐标 $(u,v)$ 表示 $\xi$，令
$$
         w_t=\max\{v_t((u,t^i)),v_t((v,t^i))\}.
$$
这个量不随生成元的选择改变。对 $n\mid D$，置 $c=v_t(n)$，定义
$$
 L_t(n)=
 \begin{cases}
   (1+\mathbf1_{c<e})\varphi(t^c),&i=0,\\
   0,&i>0,\ w_t\ne\min(i,e-c),\\
   \varphi(t^c),&i>0,\ w_t=i\le e-c,\\
   t^{e-i},&i>0,\ w_t=e-c<i .
 \end{cases}                                                       \tag{4539}
$$
再置
$$
 A_{D,d,\xi}(N)=\sum_{\substack{n\mid D\\ n\le N}}\prod_{t\mid D}L_t(n)
 \ \le\ \sum_{\substack{n\mid D\\ n\le N}}
       2^{\#\{t\mid D/n:\ t\nmid d,\ t\ {\rm prime}\}} (n,D/d)
 \ \le\ 2^{\omega(D)}\tau(D)N.                                     \tag{4540}
$$
第一个乘积只取素数。这里真 $n=(h,g)$，在模 $t^e$ 上用本原的 $t^e$ 次单位根表示 $9^{D/t^e},25^{D/t^e}$。两者阶的 $t$ 进指数为 $e,c$（顺序不限）。一条核线可以用两指数对换后作为生成元，两个坐标一个是单位，另一个的截断赋值为 $e-c$。若 $i=0$，有两个单位时规范第一个为 1，有一个非单位时规范单位为 1 并选择哪个是单位，得到首行。若 $i>0$，投影须保留截断赋值。非单位在投影里消失时，固定轴后仍可任选赋值恰为 $e-c$ 的坐标，有 $\varphi(t^c)$ 种。当截断赋值低于 $i$，选定一个单位规范为 1，余下坐标任取 $t^{e-i}$ 种提升都不改赋值。于是 (4539) 是合格的局部线数，CRT 给 (4540) 的上界，每个局部数均不超过 $t^{\min(c,e-i)}$ 乘上式允许的取向数。

**专表。** 列入所有满足下式的候选（已由其他规则付清的可略去）。
$$
 \boxed{\quad
 \frac{a^2\kappa_q I(r)^2}{Q}
 \sum_{d\in\mathcal R_p}\frac{J(d)}{d\theta_q(v)}
           A_{D,d,\xi_p(d)}((h,g))< 2^{-156}B_p .
 \quad}                                                            \tag{4541}
$$
在任一尚非空的阶内取当前 $(h,g)$ 最大的成员 $p$。该阶在每个键上的 $m_{D,A}$ 不超过 (4540) 对 $N=(h,g)$ 的值，因为 (4508) 中每个不同的完整方向最多贡献 1。故 $p$ 通过 (4511)。各个 $D$ 都只含有限项，所以这份表在 §3 的连续删除后为空。这个排序允许 $B_p$ 在同一阶跨许多窗变化。

在 (4501) 的范围取 $a\le64H$。用 (4510)、$I(r)^2\le V^{1.388}$、$2^{\omega(D)}\le2V^{.694}$ 和 $\sum_{d\mid r}J(d)/d\le\tau(D)$，(4541) 左边除以 $B_p$ 至多
$$
      2^{22}H^5 V^{3.102}\tau(D)^2\frac{(h,g)}{w_p Q}.
$$
因 $2^{178}H^5<V^{.098}$，得到 (4501) 第四行。此外在 (4533) 的范围，由 $a^2\Phi_p^\circ/B_p\le 2^{26}H(\ln H)^2$、$\theta_q(v)\ge 2^{-18}$ 和 $2^{\omega(D)}\tau(D)\le2^{12}$，即使不对 $Q$ 作下限要求，只要
$$
             (h,g)\le \frac{Q}{2^{213}H(\ln H)^2}                  \tag{4542}
$$
也通过 (4541)。这没有排除 $h=g$ 时 (4534) 的困难。

## 9. 核验与重放

在本目录运行下行，将 [程序](code/commonprime.py) 的标准输出与[收据](code/receipts/commonprime.txt)逐字比较。

~~~sh
TMPDIR="$PWD/.work" python3 -I -B -S code/commonprime.py | cmp - code/receipts/commonprime.txt
~~~

* 程序用有理数及 [commonpair.py](code/commonpair.py) 的指数上下界核幂次余量、几何级数、(4518) 的系数、五张表合计、(4536)–(4538) 的起点比较。(4528) 六行在起点的 $\lg$ 余量乘 1000 依次为 48550、48550、97740、53235、42965、42965。单素数幂另以 11 个素数、4 个小素数权和 30 个指数核 (4526) 的 1320 例。
* 将 $Y$ 换成 $5,13,29$，$R_0$ 换成 $Y^2$，第 5 行的 $1/H$ 换成 $1/8$，对 $1\le r<4096$ 的正奇数共 6144 例逐约数计算 (4525)。第 1、2 行都有重复素因子，未要求 $d$ 与 $v$ 互素。
* 在 $7\le p<2^{17},\ p\equiv3\bmod4,\ D<1200$ 的全部 209 颗真素数上，按 fibrekit 核 836 份 parity 的实际零目标和完整方向。13 颗有 $q\mid k$。这里 $q$ 取 <code>top_prime</code>，$Q=q^{v_q(D)}$。另一个函数 <code>top_prime_power</code> 是所有素数幂的最大值，有 13 颗与 $Q$ 不同。核 (4513) 的 973 个同轮有序对，其中 132 个 top 指数不同。以正有理数代替 $B_p,\psi(w_p)$ 检查 (4521) 的代数恒等式、权预算和 784 个缩尺键，缩尺 $w_p$ 取 $C$ 除以其最大素因子，$C=1$ 时取 1。
* 分别取全体、$C$ 为素的 32 颗和 parity 10 活跃的 115 颗。给定一个删除顺序、取合法测试权 $\theta(v)=\frac78\mathbf1_{v=1}+\frac1{16v}$，在每份后缀直接以 top 点集并集核 (4508)、(4512)、两支的平方价和 (4532) 用的投影包含关系。全体中 4 颗的 $y_p<1$，(4511) 取重数与取跨阶和的投影数为 24、454。素指标子集中没有低位线相同且 top 并集重叠的样例。
* 模数 $t^e\le1024,\ t=3,5,7,11,29,37,43,97$ 的 20 个素数幂上，枚举 4072 条原始线，逐层、逐赋值核 (4539) 含零的 25378 个局部数。再对上述真表 478 个投影核 (4540)。

所有小表仅作代数及实现检查。没有把这些素数的重数分布外推到 (4504) 的范围。
