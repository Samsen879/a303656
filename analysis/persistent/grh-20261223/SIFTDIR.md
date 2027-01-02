# 中段的非零格与近乎完全相合的零格

在 $241<q<2^{24}$，任意 parity 的全部 $C^2k\le16384$ 非零格连同 (4944) 的其它份额，平方价至多 $.008844915889698844$。10 类把活跃零格也放进同一表时，(4946) 给出一份只需在高浓度方向列支付异对超额的充分条件。这里没证明这些超额和其余未付格足够小。

## 1. 收费对象（P-GRH-93、98 续，PROVED）

保持原 schedule C、同一新旧全体历史、共同 parity、每颗素数一次选定的目标。本文只在 [REPORT §3.1.3](REPORT.md) 的桥段余表内工作，基线为 746e4ff051208df29c8ecaf2069cc1875ced14c8。**本篇所有估计均不用 GRH。** 结论用于 (12) 的同一历史，不主张由此缩小原来的算术和 $G_0$。

沿用 [BRIDGEGRAM (4401)–(4407)](BRIDGEGRAM.md) 的两格、概率表与 Gram 矩阵。限于
$$
 \begin{split}
 \mathcal J&=\{p:2^{41}<p\le 2^{256},\quad p\equiv3\bmod4\text{ 为素数},
                       \quad 241<q=P^+(D)<2^{24}\},\\
 \mathcal R&=\{p\in\mathcal J:P^+(M)=q\},\qquad
 v=M/q^{v_q(M)},\quad y_p=I(v)/M,\quad L=M^2/(hg)=C^2 k,\\
 \sigma_p&=\mathbf1_{3\mid M},\qquad
 I(\ell)=\begin{cases}4/3&3\le\ell\le31,\\2&\ell>31,\end{cases}
 \quad I(u)=\prod_{\ell\mid u}I(\ell),\qquad J(u)=u/I(u)=\sum_{e\mid u}j(e).
 \end{split}                                                        \tag{4900}
$$
$\ell$ 只取奇素数。全篇 $q$ 在中段素数上求和，$d,m,e,f$ 等约数与乘子均取正奇数。$M=(p-1)/2,\ h=\operatorname{ord}_p9,\ g=\operatorname{ord}_p25,\ n=(h,g),\ D=[h,g],\ C=M/D,\ k=D/n,\ r=D/q^{v_q(D)}$。$j$ 如 [BRIDGESIFT (3970)](BRIDGESIFT.md)，为非负积性函数。这里 $\kappa_q=1$，$E_0$ 不删除任何颗。除纯非零结论外只取 parity 10，按 [ORIENT §1.2](ORIENT.md) 零格活跃标志为 $\sigma_p$。若活跃也不必假定零目标真的可解。

对 $\mathcal R$ 的同轮两颗 $p,t$，省略的第二颗下标写作撇。置 $d=(r,r'), m=(v,v')$，所以 $d\mid m$。准许只检验到任意整数 $T\ge1$。对 $e\mid r$，令 $\theta_{p,T}(e)$ 记录所有 $\ell^a\mid e$ 且 $\ell^a\le T$ 的 (4403) 核。记
$$
 e\mid c_{pt}\ \Longleftrightarrow\
 e\mid d\ \text{且 }\theta_{p,T}(e)=\theta_{t,T}(e).
                                                                    \tag{4901}
$$
各素数只取从第一层起连续通过的深度，未测试的更高层在下层全过时保留。这给唯一 $c_{pt}\mid d$，对角 $c_{pp}=r_p$。共同频率的阶整除 $c_{pt}$，由 (4403) 的正交核检验。可增加 $T$，也可改成检查到 $e$ 的全部素数幂。即使 $T=64$，本定义也可比 (4402) 的 $c_+$ 大，因为没有先交两颗的 $w_p$。

### 1.1 先把两条真实上界加进 (4405)

在 $\mathcal R$ 内，对同轮含对角，写
$$
 \begin{split}
 a&=M/h,\qquad b=M/g,\qquad M=qmf,\quad m_0=(a,qf)(b,qf),\\
 P&=2.001,\quad M_*=2^{40},\quad \mu_p^+=C m_p,\qquad
 V_p(m)=\min\left\{\frac{P L m_0}{q f},
              \ \frac{\mu_p^+m_0}{q f}+\frac{L}{2m}\right\}.
 \end{split}                                                        \tag{4902}
$$
$m_p=E^+/n$ 是 (4401) 的单颗均值上界，与共同约数 $m$ 不同。取 (4404) 的 $U$，把零零、非零非零两种格分别再与以下数取小，得到 $U^\star$。其余格照旧。
$$
 \frac{I([r,r'])\,c_{pt}}{DD'},\qquad
 \frac{I([r,r'])}{(MM')^2}
   \left\lfloor MM'\left(\mu_p^+\mu_t^+
                +m\sqrt{V_p(m)V_t(m)}\right)\right\rfloor .           \tag{4903}
$$
只用整数平方根即可给出这两条有理系数。记相应的 (4405) 最优值为 $\mathbf B^\star$，对原 SDP 只有 $\mathbf B^\star\le\mathbf B$，没有反向使用这个比较。

**证明。** 先对未删除的非负乘积用 D-CRIT (4) 一次。对零零用 (4901) 和 [SELECTOR (311)–(312)](SELECTOR.md)。对非零端，模 $m$ 两坐标下的 Haar 条件命中率乘 $M$，其均值为 $\mu_p\le\mu_p^+$，其方差至多 $mV_p(m)$。这里对 $L$ 和 $q\mid L$ 都不作限制。具体地，$u=(m,h),w=(m,g)$ 满足 $Luw=m^2m_0$，由 $(m,h)=m(a,qf)/a$ 及另一轴同式。每个非常 Fourier 系数绝对值至多 $L\sqrt p/M$，见 (313)。保留的频率数至多 $uw$，给出第一支。第二支按 [SIGNENERGY (791)–(792)](SIGNENERGY.md) 数同格互异点对。其证明对这两个格宽给出 $R\le(h/u)(g/w)/2$，也可直接把该式的分母取成 $(m,D)$，两格宽完全相同。于是第二矩至多
$$
 (M/(hg))^2 uw\left(E+\frac{hg}{2uw}\right)
       =\frac{m\mu_p m_0}{q f}+\frac L2 .
$$
真实的共同低位只须到 $d$，由 CRT 两端在给定该位后其余低位分离。模 $d$ 投影的方差不超过模 $m$ 投影的方差，因为 $d\mid m$。对两个中心化投影取 Cauchy，得到 (4903) 的根式。未乘 inflation 的原始 Haar 乘积均值分母整除 $[r,r']^2(q^{v_q(D)}q^{v_q(D')})^2\mid(MM')^2$，只须枚举共同低位和两份独立到期位。因此可先向下到此格再乘 inflation，取整没有用在实际历史或删除后的函数上。由此 (4406) 的实际见证仍对 $U^\star$ 可行。

### 1.2 非零格的三种份额

$K\in\{256,1024,4096,16384\}$。对每颗在 $\mathcal R$ 中的非零格，任选下面**同一列**，列内可任意调低。写
$$
 \begin{gathered}
 \chi=\mathbf1_{q^2\nmid M,\ q\mid L},\qquad
 w^{\rm all}=\min(1,K/L),\qquad
 w^{\rm res}=\min\left(w^{\rm all},\sqrt{\frac{\min(K,L)}{Lq^\chi}}\right),\\
 w^{\rm mid}=
 \begin{cases}
 w^{\rm all}& q\le K,\\
 w^{\rm res}& q>K.
 \end{cases}
 \qquad
 w_{p0}=I(v)/(C I(r)),\qquad w_{p1}=w^{\rm res},\,w^{\rm mid}
                   \ \text{或 } w^{\rm all}.
 \end{gathered}                                                      \tag{4904}
$$
非活跃零格可视为已全付。其余 $\mathcal J\setminus\mathcal R$ 的两格份额均置零。若要用有理数，含根号的份额可下整至 $2^{-64}$ 格。$v/r\mid C$ 保证 $w_{p0}\le1$。$w^{\rm mid},w^{\rm all}$ 都支付全部 $L\le K$ 的非零格，不需 $q\nmid L$。事实上 $L\le K$ 给 $C\le128<q$，由此 $\mathcal J$ 中的这些颗自动属于 $\mathcal R$。$w^{\rm res}$ 只在 $\chi=1$ 时可能较小。

## 2. 一张稀疏的剩余表（P-GRH-98 续，PROVED）

令 $B\ge1,\ 3\le H\le97$ 为整数，$\beta=1/H$。对任意 $d$ 和 $c\mid d$ 记
$$
 \begin{split}
 J_B(d)&=\sum_{e\mid d,\ e\le B}j(e),\qquad
 F(d)=(1-\beta)J_B(d)+\beta J(d),\\
 \Psi(d,c)&=[c/I(d)-F(d)]_+,\qquad
 \mathcal D=\sum_{\substack{p\ne t\in\mathcal R,\ q=q'\\
                     \sigma_p=\sigma_t=1}} y_p y_t\,\Psi(d,c_{pt}).
 \end{split}                                                        \tag{4905}
$$
用有序对。$\Psi>0$ 强迫
$$
                 c>B,\qquad d/c<H .                                 \tag{4906}
$$
因为 $c/I(d)\le J(c)$，在 $c\le B$ 时 $J(c)\le J_B(d)$，在 $d/c\ge H$ 时直接用 $\beta J(d)$。例如 $B=55,H=11$，真正留下的两端必须在一个大于 55 的共同约数上通过全部指定检验，且 $d/c$ 为 $1,3,5,7,9$ 之一。

写 $\nu_p=\sigma_p+(1-\sigma_p)b_K$，其中 $b_K=1/2+\epsilon_K$，按上面 $K$ 的顺序取
$$
             10^5\epsilon_K=35,\ 139,\ 553,\ 2211 .
$$
它们均满足 $K\sqrt{P/M_*}\le\epsilon_K$。下列全是算术上界。总和均在 $\mathcal R$ 内同轮有序对上，未写 $p\ne t$ 时**含对角**。
$$
 \begin{array}{rl}
 A &\displaystyle\ge \sum_{\sigma_p=\sigma_t=1} y_p y_t J(m),
                  \qquad A=.074415236937793817,\\
 G_B &\displaystyle\ge \sum_{\sigma_p=\sigma_t=1} y_p y_t J_B(m),\qquad
 D_0\ge\sum_{\sigma_p=1} y_p^2 J(v_p),\\
 C_K &\displaystyle\ge\sum_{\sigma_p\sigma_t=0} y_p y_t\nu_p\nu_t,\qquad
 N_K\ge b_K^2\sum y_p y_t .
 \end{array}                                                        \tag{4907}
$$
$A$ 引自 [SIFTREAL (4625)](SIFTREAL.md)，其余在 §5 给出。$V_K$ 为 (4904) 对应列的非零方差价，$\mathcal M_K$ 是混合价，见 §4–5。定义
$$
     \mathcal P(\alpha)= C_K+(1-\alpha)G_B+\alpha A
                   +(1-\beta)D_0+V_K+\mathcal M_K .
                                                                    \tag{4908}
$$
在同一历史的 (4405) 中，对 $U^\star$ 的每个可行点成立
$$
 \boxed{\begin{split}
 \left(\sum_{i\in\mathcal J\times\{0,1\}} w_i b_i\right)^2
    &\le \mathcal P(\beta)+\mathcal D,\\
 \left(\sum_{p\in\mathcal J} w_{p1} b_{p1}\right)^2
    &\le N_K+V_K\qquad(\text{任意 parity}).
 \end{split}}                                                       \tag{4909}
$$
第一行用 10。若只支付活跃零格，则第一行去掉 $C_K,V_K,\mathcal M_K$ 仍成立。还可以连其余格一起使用
$$
 \boxed{\quad
 \mathbf B^\star_{10}(\mathcal J)^2\le\mathcal P(\beta)
   +\mathrm{Cut}\left(
       \sum_{i,j}(1-w_i w_j)U^\star_{ij}\pi_{ij}
       +\sum_{p,t}^{\rm off}y_p y_t\Psi(d,c_{pt})\pi_{p0,t0}\right).
 \quad}                                                             \tag{4910}
$$
$\sum^{\rm off}$ 取 (4905) 的指标，$\mathrm{Cut}$ 是 (4405) 前定义的同一组边缘约束，可用 (4414)。若加入其它整轮的上界，先按 (4407) 对各轮的 $\mathbf1^{\mathsf T}B\mathbf1$ 分别上界，再加总开一次方。(4909)–(4910) 的右端都上界相应的二次型，理由见下。

### 2.1 证明

记 $\eta_p=K\sqrt{P/M_p}$。对 $\mathcal R$ 中任一非零端，由 (4401) 或 [RADIAL (3192)](RADIAL.md) 的单颗估计，
$$
 \mu_p^+\le\tfrac12+L\sqrt p/M,\qquad
 w_{p1}\mu_p^+\le b_K,\qquad
 w_{p1}C T_p\le \eta_p\le\epsilon_K .
                                                                    \tag{4911}
$$
第一式也可直接把 (4401) 的分子与 $p-1+a_1a_2\sqrt p$ 比较，差为 $(a_1+a_2+l-2)(\sqrt p-1)+2$，再用 $a_1a_2n=4CM$。末式用 $w_{p1} L\le K$ 以及 $(\sqrt p+1)^2\le P M$，后者由 $p=2M+1,\ M\ge2^{40}$ 即得，故包括 (4401) 的上整。

对每个 $p,t$，按 (4407) 计算加权二次型。$\pi_{ps,tj}$ 对这两颗的四格和为 1，因此可先支付一笔与所选格无关的金额
$$
 y_p y_t
 \begin{cases}
     F(m)&\sigma_p\sigma_t=1,\\
     \nu_p\nu_t&\sigma_p\sigma_t=0 .
 \end{cases}                                                        \tag{4912}
$$
$F$ 整除单调，$F(m)\ge F(d)\ge1$。

* 零零格由 (4903) 只须 $y_p y_t c_{pt}/I(d)$，未付至多 $y_p y_t\Psi(d,c_{pt})$。对角用 $\Psi(r,r)=(1-\beta)(J(r)-J_B(r))\le(1-\beta)J(v)$。
* 非零非零格由 (4903)、$I([r,r'])\le I([v,v'])$ 以及 (4911)，均值乘积已被 (4912) 覆盖。余下只须
  $$ y_p y_t J(m) w_{p1}w_{t1}\sqrt{V_p(m)V_t(m)} .                 \tag{4913} $$
  只支付非零格时均值另用 $b_K^2y_py_t$ 即可。
* 零非零格由 (4402)，其 $w_p=(uD/h,v_{\rm BG}D/g)$ 整除 $d$，因为 $u,v_{\rm BG}$ 均整除 $d$ 且 $D/h,D/g$ 互素。加权价至多 $y_p y_t(b_K+\eta_t(d-1))/I(d)$。均值已付，剩余至多 $y_p y_t\eta_t J(m)$。若两颗均活跃，由 $b_K\le1,\ d\mid m$ 得
  $$
  \frac{b_K+\eta_t(d-1)}{I(d)}
   \le (1-\beta)+\beta J(m)+[\eta_t-\beta]_+J(m)
   \le F(m)+[\eta_t-\beta]_+J(m).
                                                                    \tag{4914}
  $$
  另一顺序同理。因此可对全部混合对计两种顺序，也可仅在一端不活跃时计两种顺序，再加 $[\epsilon_K-\beta]_+ A$。后一项只用一次 $A$，因同一个有序对上两种顺序的概率之和至多 1。

求和后 (4912) 至多 $C_K+(1-\beta)G_B+\beta A$。用 §4 的界支付 (4913) 与混合价，即得 (4909)。把整格分为 $w_i w_j B_{ij}$ 与 $(1-w_iw_j)B_{ij}$，在前项的零零异对上保留其真实概率上界，在后项用 $B_{ij}\le U^\star_{ij}\pi_{ij}$，即得 (4910)。全程不对 $U^\star$ 假定正半定性。

## 3. 异对可以怎样核查（P-GRH-98 续，PROVED）

### 3.1 只需检验 $d/e<H$ 的方向列

在任一 $d$ 上，对 $e\mid d$ 取
$$
 A(d,e)=\sum_{f\mid e}\mu(e/f)\Psi(d,f),\qquad
 \Psi(d,c)=\sum_{e\mid c}A(d,e).
                                                                    \tag{4915}
$$
这里 $\mu$ 为 Möbius 函数。第二式按 $\sum_{a\mid n}\mu(a)=\mathbf1_{n=1}$，逐素因子展开即得。**所有系数非负**，且 $A(d,e)>0$ 须 $e>B,\ d/e<H$。支撑由 (4906) 给出。令 $x=I(d)F(d)/e\ge 1/H$。则
$$
     A(d,e)=\frac e{I(d)}
           \sum_{k\mid e}\mu(k)(1/k-x)_+ .                            \tag{4916}
$$
$x\ge1$ 时为零。其余情形只见到 $k<97$，奇数的三个不同素因子之积至少 105。所有双素因子项非负，只保留 $15,21$ 中整除 $e$ 的那些。在这份下界中补入所有小于 97 的奇素数及相应的保留项只会降低它。确实，补 3 时 $(1/3-x)_+\ge(1/15-x)_++(1/21-x)_+$，补 5 或 7 时也盖住各自一项。得到
$$
        1-x-\sum_{3\le\ell<97}(1/\ell-x)_+
                +(1/15-x)_++(1/21-x)_+\ge0 .                         \tag{4917}
$$
和只取素数。在 $[1/97,1]$ 把 1、97、15、21 和这些素数的倒数作为端点，逐段线性。[核对程序](code/siftdir_audit.py) 对 27 个端点作有理比较，除 $x=1$ 外的最小值在 $1/97$，大于 $.027$。

固定 $q$、$e\mid d$。以 $Z_{a,e,\theta}$ 表示轮内 $\mathcal R$ 的全体活跃颗中，$a\mid r_p,\ \theta_{p,T}(e)=\theta$ 的 $y_p$ 之和，$Z_{a,e,\theta}^{[2]}$ 为同表的 $y_p^2$ 之和。置
$$
 X_{q,d,e}=\sum_{n\ge1}\mu(n)\sum_\theta
        (Z_{dn,e,\theta}^2-Z_{dn,e,\theta}^{[2]}),\qquad
 D^{(1)}_{q,e}=\frac1{j(e)}
       \sum_{\substack{1\le h<H\\h\text{ 奇}}} A(eh,e)X_{q,eh,e}.
                                                                    \tag{4918}
$$
只在 $e>B$ 取第二式。每对异颗的重数为 1 当且仅当 $(r,r')=d$ 且 $e\mid c_{pt}$，其余为 0。故 $X_{q,d,e}\ge0$，并且
$$
            \mathcal D=\sum_q\sum_{e>B}j(e)D^{(1)}_{q,e}.             \tag{4919}
$$
只需枚举实际出现的约数。平方前按方向分组，不必扫描全体异对，也不用算 RADIAL 的带符号偏差。

### 3.2 仅在真合格率与方向集中度同时高时留下余项

另一种非负拆法有不同的用途。令 $D^{(2)}_{q,e}$ 为对 (4905) 的同轮异对、满足 $\Psi(d,c)>0,\ e\mid c$ 的下列求和，仍取 $e>B$，
$$
  D^{(2)}_{q,e}=\sum y_p y_t\frac{\Psi(d,c)}{J(c)-J_B(c)} .
                                                                    \tag{4920}
$$
这也满足 (4919)。并且 $\Psi(d,c)\le(1-\beta)(J(c)-J_B(c))$，由 $c/I(d)\le J(c),\ J_B(d)\ge J_B(c),\ J(d)\ge J(c)$ 得出。

给定 $q$，建立以下**无阶和方向条件**的有限表。取 $M=q u,\ M_*\le M<2^{255}$，$u$ 正奇，$3\mid u,\ P^+(u)\le q$。要求 $2M+1$ 与所有不超过 23 的素数互素。$q\le9973$ 时，若 [SIFTREAL (4602)](SIFTREAL.md) 的长度 $L_{\rm tick}(M)$ 小于 $N_q$，再要求与所有不超过 503 的素数互素，且 $2^M\equiv\pm1\bmod(2M+1)$。这里 $N_q$ 在 $(241,503], (503,4001], (4001,9973]$ 依次为 $468,460,452$。用 $v=M/q^{v_q(M)}$ 令
$$
        \Phi_{q,e}=\sum_{e\mid v} I(v)/M,\qquad
        \sum_{q,e}j(e)\Phi_{q,e}^2\le A,\quad
        \sum_q\sum_{e\le B}j(e)\Phi_{q,e}^2\le G_B .                       \tag{4921}
$$
第一条界仍可用 (4625)。新表对短端是 (4606) 的子表，对全部端点满足 (4604) 的必要条件，对长端满足 (3975)–(3979) 中的双端筛条件。故 (4603) 的两项原样受控，$q>9973$ 时也适用原 (3972) 的那一段。第二条界由 §5 的算表直接给出。若不愿使用含合数的表，也可在 (4921) 只取实际活跃 $\mathcal R$，两界仍成立。

令 $Y=\sum_{p:\,e\mid r_p}y_p$，$Y_\theta$ 再限相应方向，均在该轮的实际活跃 $\mathcal R$ 上，故 $Y\le\Phi_{q,e}$。由 (4920)，
$$
 D^{(2)}_{q,e}\le(1-\beta)
       \left(\sum_\theta Y_\theta^2-\sum_{p:\,e\mid r_p}y_p^2\right).
                                                                    \tag{4922}
$$
给定 $0\le\lambda\le1-\beta$，两种拆法各可按全表取
$$
       E_a(\lambda)=\sum_q\sum_{e>B}j(e)[D^{(a)}_{q,e}-\lambda\Phi_{q,e}^2]_+ .
                                                                    \tag{4923}
$$
(4909) 首行允许把右侧换成
$$
                     \mathcal P(\beta+\lambda)+\min_{a=1,2}E_a(\lambda).
                                                                    \tag{4924}
$$
理由是按 (4921) 同一份候选表支付 (4912) 的活跃对和 (4923) 提出的部分。$e\le B$ 的总系数为 1，其余为 $\beta+\lambda$。两种分配不能逐 $e$ 取小。在第二种分配中，若一列留下余项，则必有
$$
   Y>\sqrt{\lambda/(1-\beta)}\,\Phi_{q,e},\qquad
   \max_{p:\,e\mid r_p}
       (Y_{\theta_{p,T}(e)}-y_p)>\frac{\lambda}{1-\beta}\Phi_{q,e}.   \tag{4925}
$$
第一式由 (4922) 的括号不超过 $Y^2$，第二式由其不超过 $Y$ 乘左侧的最大值。因而这条检验只对同列上**两种**浓度都超过指定值，且真的有 (4906) 异对的地方收费。

## 4. 允许 $q$ 整除指标，并保留准确的共同约数（P-GRH-93 续，PROVED）

### 4.1 同时控制三列

对每个实际端点取 (4902) 的 $m,f,m_0$。按 (4904) 的三列依次取
$$
  t_p=1,\qquad
  t_p=\begin{cases}q&q\le K,\\1&q>K,\end{cases}
       \qquad t_p=q,\qquad
  R_p(f)=\min(K,t_p f^2).
                                                                    \tag{4926}
$$
令 $w=w_{p1}$。有
$$
          w^2m_0\le R_p(f),\qquad w^2L m_0\le K R_p(f).
                                                                    \tag{4927}
$$
确实，$m_0\le L,\ wL\le K,\ w\le1$ 给出其中的 $K,K^2$ 两界。若 $q^2\mid M$，因 $m\mid v$，有 $q\mid f$，故 $f^2\ge q^2>K$。若 $q\nmid L$，两个 gcd 里都可以去掉 $q$，从而 $m_0\le f^2$，用 $w^2L\le K$ 即可。余下正是 $\chi=1$。此时 $q\Vert M$，而 $q\mid D$，所以 $q\nmid C,\ q\Vert k$。两轴指标中恰有一个含 $q$，故 $m_0\le q f^2$。若 $t_p=q$，仍用 $w^2L\le K$。若 $t_p=1$，(4904) 保证 $w^2\le1/q,\ w^2 L\le K/q$。这一步使 $K$ 可以远超过最小的 $q$。

由 $\mu_p^+\le1/2+L\sqrt p/M$ 及两条 (4927)，$w^2\mu_p^+m_0\le b_K R_p(f)$。因而
$$
  w^2 V_p(m)\le
  \mathcal V(q,m,f)=\min\left\{P K z(f)^2,\ b_K z(f)^2+\frac K{2m}\right\},
  \quad z(f)=\sqrt{\frac{\min(K,t_p f^2)}{q f}} .                    \tag{4928}
$$
这里 $t_p$ 已是 $q$ 的函数。对 $t_p=q$，$z(f)=\min(\sqrt f,\sqrt{K/q}/\sqrt f)$。当 $q\le K$ 时，$\sqrt{K/q}<9$，所以在全部奇数 $f$ 上只需单列 $1,3,5,7$ 就能精确处理两支的切换。将 $q$ 丢出 $m_0$、或者在所有 $f$ 都用 $K/(qf)$，都会失去这一分段。

### 4.2 为什么必须先保留准确的 $m$

这里 $m=(v,v')$ 是**完整**共同约数。写 $M=qmf,\ M'=qmf'$。那么 $3$ 不能同时整除 $f,f'$。对任何真对，包括对角，$3\mid f$ 等价于 $3\mid v/m$。以下先保留这一限制再做放宽，不能把 $m$ 改为任意共同约数后仍声称此限制。

设 $R=15015$。对固定 $q,m$，$a=qm$，用 [BRIDGESIFT (3976)](BRIDGESIFT.md) 的
$$
 I_{a,R}(f)=\prod_{\ell\mid f,\ \ell\nmid(a,R)} I(\ell),\qquad
 T(u)=\sum_f \frac{I_{a,R}(f)}f\,u(f).
                                                                    \tag{4929}
$$
$f$ 取 $q$-smooth 正奇数，含 1，满足 $qmf\ge M_*,\ (2qmf+1,R)=1$。$T_0$ 表示再要求 $3\nmid f$，$T_A$ 表示再要求 $3\mid mf$。这里 $T,T_0,T_A$ 都是求和算子，与 (4901) 的检验深度无关。用 $I(v)\le I(m)I_{a,R}(f)$ 且每个 $M$ 至多一颗，(4913) 总和至多
$$
 \sum_{q,m}\frac{I(m)}{q^2m}
   \left(Z^2-(Z-Z_0)^2\right),\qquad
 Z=T(\sqrt{\mathcal V}),\qquad Z_0=T_0(\sqrt{\mathcal V}).
                                                                    \tag{4930}
$$
$m$ 放至所有 $q$-smooth 正奇数。这一处的权为 $I(m)/m$，由 $J(m)I(m)^2/m^2$ 得到。内层先按有序对保留 $3\nmid(f,f')$，因此新加合数、重复顶幂等只会增大非负的两端和。给定 $U\ge Z^2,\ U_0\ge Z_0^2$，可对括号使用
$$
    2\sqrt{U U_0'}-U_0',\qquad U_0'=\min(U,U_0).
                                                                    \tag{4931}
$$
先在 $2Z Z_0-Z_0^2$ 中增大 $Z$，再把 $Z_0$ 增至 $\sqrt{U_0'}$。没有用两份上界直接相减。

混合项取 $X=T_A(1), Y=T(\sqrt{P/(qmf)})$，$X_0,Y_0$ 为其中再要求 $3\nmid f$ 的部分。若 $3\nmid m$，必有 $X_0=0$。给定非负上界 $x,x_0,y,y_0$，其中 $x_0\le x,\ y_0\le y$ 可由取小保证，则
$$
          XY-(X-X_0)(Y-Y_0)
          \le xy-(x-x_0)(y-y_0).
                                                                    \tag{4932}
$$
将左端展开为 $X_0 Y+X Y_0-X_0Y_0$，先增大 $X,Y$ 即证。记 $M_{\rm all}, M_{\rm one}$ 分别为
$$
       2\sum_{q,m}\frac{I(m)}{q^2m}\left(xy-(x-x_0)(y-y_0)\right)
                                                                    \tag{4933}
$$
的全表上界和仅取 $3\nmid m$ 时的上界。若仅一端活跃，必有 $3\nmid m$，右侧允许另一端也活跃。由 (4914) 可取
$$
  \mathcal M_K=\min\{K M_{\rm all},\
              K M_{\rm one}+[\epsilon_K-\beta]_+ A\}.
                                                                    \tag{4934}
$$
这两条仍适用于 (4405) 的任意相容边缘，不要求它们来自联合选法。

## 5. 全部算术上界的有理证书（P-GRH-84 续，FINITE COMPUTATION）

### 5.1 长度、均值和对角

相同的长度用于两张大表。令 $b_\ell=\lceil427\lg\ell/40\rceil,\ N=427$，以 $l(x)=\sum_{\ell^a\Vert x}a b_\ell$ 计长度。除了 $x=1$ 的零长度，均有
$$
        2^{6 l(x)/65}\le x\le 2^{40 l(x)/427}.                       \tag{4935}
$$
右侧由上整，左侧在 $\ell\le241$ 直接比较 $\ell^{65}$ 与 $2^{6 b_\ell}$，在其后用 $\lg\ell\ge7$ 及 $427/40+1/7<65/6$。$l(qmf)\ge N$，故可用 $i=[N-b_q-l(m)]_+$ 代替 (4929) 的门槛。若 $l(m)$ 只保留到 $N$，末格仍能用 (4935) 的下界。

在 $3\le\ell\le241$，用 [siftdir.cpp](code/siftdir.cpp) 的 $R=15015$ 表按 (3980)–(3981) 算 $T_A(1)$ 与 $T(1)-T_A(1)$，**分别初始化** $3\mid a$ 和 $3\nmid a$，均要求 $(2a+1,R)=1$。保留长度下限至 $N-b_{241}$。每个 $(a,R)=g$ 类逐长度取最大值，第二张表只须 $g=1$。大于 241 的素数都与 $R$ 互素，按 (4938) 加入高组。下文以 $A_{q,g}(i)$ 和 $B_{q,1}(i)$ 记相应组处理完后的两个上界。$A_q=A_{q,1}(N-b_q), B_q=B_{q,1}(N-b_q)$。于是 (4907) 可用如下上界
$$
 \begin{split}
 D_0&=\sum_q A_q/q^2,\qquad
 C_K=\sum_q(2 b_K A_q B_q+b_K^2 B_q^2)/q^2,\\
 N_K&=\sum_q b_K^2(A_q+B_q)^2/q^2,\\
 G_B&=\sum_{1\le e\le B,\ e\ {\rm odd}}\frac{j(e)I(e)^2}{e^2}
       \sum_{\substack{q\\ b_{P^+(e)}\le b_q}}\frac1{q^2}
       A_{q,(e,R)}([N-b_q-l(e)]_+)^2 .
 \end{split}                                                        \tag{4936}
$$
$e=1$ 取 $b_1=0$。在 $D_0$ 用 $M=q f$，实际 $y^2J(v)=I(v)v/M^2\le I(f)/(q^2 f)$，也包括 $q\mid f$。两种均值按 $3\mid M$ 与否拆项。最后一式按 $J_B(m)$ 的正项展开，每端 $e\mid v$ 时有 $M=q e f,\ I(v)\le I(e)I_{qe,R}(f)$，且 $P^+(e)<q$。对 (4921) 亦然。只用步长比较扩大了支撑。每个 $e$ 的 $j(e)I(e)^2/e^2$ 用 (3976) 的局部有理数。

### 5.2 分母和端点的独立表

对 (4930)、(4933) 需要分母 $m$ 的质量 $I(m)/m$。在 $l(m)$ 的格 $j$（末格含更长）和 $g=(m,R)$ 上合并。低组 $\ell\le241$ 依次加入时，对原质量 $D_j$，正幂未乘 $I(\ell)$ 的部分为
$$
      Y_j=\frac{D_{j-b}+Y_{j-b}}\ell\quad (j<N),\qquad
      Y_N=\frac{\sum_{i=N-b}^N D_i+\sum_{i=N-b}^{N-1}Y_i}{\ell-1}.
                                                                    \tag{4937}
$$
$b=b_\ell$，负下标取零。旧质量保留，$I(\ell)Y$ 加到 $g\ell$（若 $\ell\mid R$）或 $g$。每个低素数只加入一次。

端点需同时保存下列带权尾和。对 $r=1,2$、$s=1,3,5,7,9$ 定义
$$
 \begin{array}{ll}
 H_a=T(f^{-a/8})&(a=0,1,2,3,4,8),\\
 R_{K,r}=T\big(\min(\sqrt f,\sqrt{K/f})^r\big),&
 Z_{s,r}=T\big(\min(\sqrt f,s/\sqrt f)^r\big).
 \end{array}
$$
记号 $H_0=T(1)$，$Z_{1,1}=H_4,\ Z_{1,2}=H_8$。每一项都另算禁用 3 的 $T_0$ 版本。[siftdir_hist.cpp](code/siftdir_hist.cpp) 先算低端 $q=241$ 按 $l(f)$ 分格的质量。起点是 0 号格的 $\mathbf1_{(2a+1,R)=1}$，用禁 3 版时不加入 3。对每个加入的素数 $\ell$，沿 (4937) 的非末格递推，读旧行和 $Y$ 时改读 $a\ell$。末行先算
$T(a)=\sum_{i=N-b}^N D_i(a)+\sum_{i=N-b}^{N-1}Y_i(a)$，
再按 $Y_N(a)=(T(a\ell)+Y_N(a\ell))/\ell$ 迭代。从 $\max T/(\ell-1)$ 上整起步，作 56 次同步上整后仍是上界。正幂乘 $I_{a,R}(\ell)$，因为乘 $\ell$ 不改变先前素数的去重状态。

在每个余类上先乘以各长度格的权上界，求尾和，最后对 gcd 类取最大。令 $j$ 为长度格，$H_a$ 用 $2^{-3ja/260}$，$R_{K,r}$ 用
$\min(2^{20jr/427},2^{10}, K^{r/4}, K^{r/2}2^{-3jr/65})$。前两个数在末格不会被取到，$K^{r/4}\le128$。$Z_{s,r}$ 除 $1,3,5,7$ 所在格外一律用 $s^r2^{-3jr/65}$。这些四格分别是 $0,17,25,30$，只含所列的数，因为 $f\ge9$ 必有 $l(f)\ge34$。这四格直接用精确权的上整。所有这些上界均由 (4935) 或 $\min(A,B)\le\sqrt{AB}$ 得出。

### 5.3 把素数加到 $2^{24}$

按 $(241,2^{24})$ 内素数相同的 $b_\ell=b$ 分组。每组最小素数为 $q_0$。使整个组都可用，组内乘子改用有序串，字母 $\ell$ 权 $2/\ell$，允许重复。原来该素数的 $h$ 次幂权至多 $2/\ell^h\le(2/\ell)^h$，每个乘子至少有一种排列。各余类只在同一 gcd 类中置换。令 $s$ 为全组 $\sum 2/\ell$ 的上界，逐组验 $0<s<1$，$s_a\ge s q_0^{-a/8}$，取 $s_0=s$。则加入整个组时
$$
 \begin{split}
 H'_a(i)&=H_a(i)+s_a H'_a([i-b]_+),\\
 R'_{K,r}(i)&=R_{K,r}(i)+K^{r/2}s_{4r}H'_{4r}([i-b]_+),\\
 Z'_{t,r}(i)&=Z_{t,r}(i)+t^r s_{4r}H'_{4r}([i-b]_+).
 \end{split}                                                        \tag{4938}
$$
等式表示上界更新。分出空串和第一字母即得。第二、三行在非空串只用 $K^{r/2}f^{-r/2}$ 与 $t^r f^{-r/2}$。第一行的 0 格除以 $1-s_a$ 后依次递增。均值表用第一行的 $a=0$，保持其原来的两个起始标志。处理完一组只需保留到 $i=N-b$。分母 $D_j$ 变成
$$
     D'_j=D_j+sD'_{j-b}\ (j<N),\qquad
     D'_N=(D_N+s\sum_{i=N-b}^{N-1}D'_i)/(1-s) .                     \tag{4939}
$$
$q^{-2}$ 在组内逐颗上整相加。算入一组自己的全部价格前，端点和分母都先加入了整组。只形成正项的单侧界，再按 (4931)–(4932) 用两套表。

### 5.4 在每个分母格计算四个上界

第 $j$ 格取 $d_-=2^{6j/65}$。$j<N$ 时再取 $d_+=2^{40j/427}$。这些数分别位于真实 $m$ 的下侧和上侧。端点尾和的下标为 $i=[N-b-j]_+$，类为 $g=(m,R)$。取 $u_1,u_2$ 分别上界 $T(z)$、$T(z^2)$，两者使用同一个 $z$，但可以独立取小。

1. 通用上界是 $(K/q_0)^{r/2}H_{4r}$，$r=1,2$。
2. 当 $t_p=1$ 时可改用 $q_0^{-r/2}R_{K,r}$。故每组都可对 res 使用，在 $q_0>K$ 时还可对 mid 使用。
3. $q_0\le K$ 时三列均可用 $Z_{s,r}$，$s=\sqrt{K/q_0}$，因为 $t_p\le q$。在相邻 $1,3,5,7,9$ 的节点间，以 $s^r$ 线性插值。每个奇数 $f$ 的实际权为 $\min(\sqrt f,s/\sqrt f)^r$，转折只能在 $s=f$，故两个节点之间它对 $s^r$ 是仿射的。对 $s^r$ 先上整再插值也成立，因每个实际权非降。即使两侧上界用到不同余类的最大值，这个比较仍逐个实际余类成立。

接着记 $T=H_0$，并取
$$
 \begin{split}
 c_a&=(P K^2/q_0)^{a/8}(K/(2d_-))^{(4-a)/8},\qquad
 Y=\min_{0\le a\le3} c_a H_a,\\
 U&=\min\left\{P K u_1^2,\
          \big(\sqrt{b_K}u_1+Y\big)^2,\
          T\big(b_K u_2+c_0^2T\big),\
          P K^2 d_+ T^2/M_*\right\}.
 \end{split}                                                        \tag{4940}
$$
末格不用第四项。确实，第一项直接用 (4928) 第一支。第二项用
$$
 \sqrt{\mathcal V}\le \sqrt{b_K}z+
     \min\left\{\sqrt{P K^2/(q_0 f)},\,\sqrt{K/(2d_-)}\right\}.
$$
右端的最小值小于等于两支按 $a/4,1-a/4$ 幂相乘，给 $c_a f^{-a/8}$。第三项用 Cauchy 及 (4928) 第二支。第四项用 $q f=M/m\ge M_*/d_+$。各项均独立上界 $T(\sqrt{\mathcal V})^2$，所以程序可以逐组取小。禁用 3 时同法算出 $U_0$。把 (4931) 乘分母质量和组的 $q^{-2}$ 上界，按组、$g,j$ 累加，得到 $V_K$。另计一列不加 (4931) 直接用 $U$，以便量出要求准确共同约数的收益。

(4933) 用 $x=A_{q,g}(i)$，$x_0=0$ 当 $3\nmid g$，否则取 $x$ 与禁 3 表的 $H_0$ 之小。$y$ 取
$$
     \min\{\sqrt{P/(q_0 d_-)}\,H_4,\ \sqrt{P/M_*}\,H_0\}.            \tag{4941}
$$
$y_0$ 同时不超过 $y$ 及其禁 3 版本。这一步在先加入放宽的 $f$ 以前使用 $M\ge M_*$，和 (4940) 第四项同理。

### 5.5 整数细节

[均值低表](code/siftdir.cpp) 直接复用 [bridgesift.cpp](code/bridgesift.cpp) 的上界递推，两个[端点低表](code/siftdir_hist.cpp) 也用相同的 $2^{-50}$ 网格。整数除法向上，预置乘法倒数的修正如 (3983) 后的说明。端点权在求和前用 GMP 的整数根上整至 $2^{-48}$，例如 $2^{a/b}$ 用 $2^{48b+a}$ 的 $b$ 次方根。四个单独小数的 $\sqrt{n/d}$ 用 $\lfloor\sqrt{\lfloor(n2^{96}-1)/d\rfloor}\rfloor+1$。非负加法和转回 64 位均核溢出，尾和先乘后以 128 位累加。最大权小于 $2^{11}$，故 $2^{48}$ 单位下每项的乘法也在 128 位内。

[均值总表](code/siftdir.py) 及[方差总表](code/siftdir_var.py) 用 $S=2^{90}$。各组的首颗素数用 $\ell^{427}$ 的位数求步长，其后按 $\ell^{427}\le 2^{40b}$ 的精确二分边界分入各组。共 1,077,818 颗与 172 组。使用 $s=S^{-1}\sum\lceil2S/\ell\rceil,\ s_a=S^{-1}\lceil s\lceil S q_0^{-a/8}\rceil\rceil$。第八根上整用三次整数平方根作用于 $\lfloor(n S^8-1)/d\rfloor$ 再加 1。$2^{a/b}$ 的上界先在 $2^{-160}$ 格精确上整 $2^{1/b}$，逐次乘同一数上整，再按商余分解乘上 2 的整数幂并上整到 $S^{-1}$。其它非负除法也逐步上整。分母质量和组外权是 $S^{-1}$，(4940) 各平方数用 $S^{-4}$，(4931) 先截小后用整数上平方根并可再与 $U$ 取小。最终按 $S^{-6}$ 累加。均值表用有理数，$G_B$ 每个 $e$ 上整至 $S^{-3}$。代码中的 raw 列是未用方差或方向的 $\sum q^{-2}D_j H_0^2$ 组上界，仅供比较。

## 6. 价格与具体的充分条件（P-GRH-84 续，FINITE COMPUTATION）

下表均为将费用上界乘 $10^{18}$ 后向上取整。按 [均值收据](code/receipts/siftdir.txt)、[方差收据](code/receipts/siftdir_var.txt)，
$$
 \begin{array}{r|r|r|r}
 K&C_K&N_K&\epsilon_K\cdot10^5\\ \hline
 256&280821341634606&244450512654799&35\\
 1024&281495690017314&245467771557113&139\\
 4096&284183843363281&249538184329681&553\\
 16384&295009163887063&266174941236366&2211
 \end{array}
 \quad
 \begin{array}{r|r}
 B&G_B\\ \hline
 1&328325140524560\\
 9&1132345005164075\\
 25&1628728307694551\\
 55&2246262322621295\\
 255&4044632670552704\\
 1023&6561615633519278
 \end{array}                                                        \tag{4942}
$$
$10^{18}D_0\le184901623914816,\ 10^{18}M_{\rm all}\le55190547151,\ 10^{18}M_{\rm one}\le13156188851$。$V_K$ 三列顺序为 res、mid、all，末列为 all 在 (4930) 不要求 $3\nmid(f,f')$ 时的上界。
$$
 \begin{array}{r|r|r|r|r}
 K&\mathrm{res}&\mathrm{mid}&\mathrm{all}&\text{去掉共同限制}\\ \hline
 256&34311265563012&39447740044872&182485328157099&197308939297719\\
 1024&151284614603660&440995282946586&630387758007411&701869600119427\\
 4096&850658451899575&1941465006847795&2071837558522442&2439273487000095\\
 16384&5514219092440109&8499613200882636&8578740948462478&10514877647976163
 \end{array}                                                        \tag{4943}
$$
在 $K=16384$，末列**单是方差上界**就高于 (4100) 的整笔平方余量。保留共同限制后，(4909) 第二行给出本中段的独立结论
$$
 \boxed{\quad\text{任意 parity},\qquad
   \left(\sum_{p\in\mathcal R}\min(1,16384/L_p)b_{p1}\right)^2
                \le .008844915889698844,\qquad
   \sum_{p\in\mathcal R}\min(1,16384/L_p)b_{p1}\le .094047412988.
   \quad}                                                           \tag{4944}
$$
包括所有 $p\in\mathcal J,\ C^2 k\le16384$ 的非零格。这个结论单独使用，不允许与零格的平方价直接相加。

对 10 类同时付款，取 $b_*=.101611277229$。以下每行给两种可代入的余量下界
$$
  R_1=\left\lfloor10^{18}(b_*^2-\mathcal P(\beta))\right\rfloor,\qquad
  R_2=\left\lfloor10^{18}(b_*^2-\mathcal P(\beta+(1-\beta)/t))\right\rfloor .
$$
若只比较 (4909) 左边与这笔余量，可分别要求 $10^{18}\mathcal D\le R_1$，或 $10^{18}\min_a E_a((1-\beta)/t)\le R_2$。若要并入未支付部分须按 (4910) 或同一历史的实际范数再合计。第一行是只支付 (4904) 的零格。
$$
 \begin{array}{l|r|r|r|r|r|r}
  &K&B&H&t&R_1&R_2\\ \hline
  \text{零}&-&25&9&169&444376505589943&61541483209408\\
  \mathrm{all}&256&9&9&169&418931453701694&33485605272346\\
  \mathrm{all}&1024&55&11&169&424325692595551&36111735547824\\
  \mathrm{all}&4096&55&15&121&684840362735983&128165076448151\\
  \mathrm{all}&4096&55&23&32&2354036258185437&196811473492780\\
  \mathrm{all}&4096&55&97&16&4741674716882465&277614431407876\\
  \mathrm{all}&4096&255&21&225&343231897872883&45366906265513\\
  \mathrm{all}&4096&1023&97&169&470809584447348&73448049328068\\
  \mathrm{res}&16384&55&97&169&438113687452728&15480761017264
 \end{array}                                                        \tag{4945}
$$
例如 $K=4096,\ B=55,\ H=97$ 这一行即
$$
 \left(\sum w_i b_i\right)^2
 \ \le\ \min\big\{
       .005583176943226228+\mathcal D,\quad
       .010047237228700817+E_2(6/97)\big\}.                          \tag{4946}
$$
对于第二支，只须保留 $e>55$、$Y>\Phi_{q,e}/4$、同一方向另有质量大于 $\Phi_{q,e}/16$ 的列。这些列内仍只计 $c>55,\ d/c\le95$ 的相合异对，且只计超过配额的部分。第一支不查 $\Phi$，可用 (4918) 的精确有序对统计。$K=1024,\ B=55,\ H=11$ 那行的第一支为 $.009900525967513143+\mathcal D$，所需的 $d/c$ 只有五种可能。各行都是独立选择。

## 7. 在真实分母上的检查与重放（P-GRH-84 续，FINITE COMPUTATION）

### 7.1 故意放大共同因子的样本

取下面六个 $(q,R_0)$，各取 $M=q R_0 f,\ 2^{40}<M<3\cdot 2^{39}$ 的所有正奇 $f$，要求 $P^+(R_0 f)<q$。另一组把 $R_0$ 换为 $5R_0/3$，且 $3\nmid f$，覆盖非活跃例子。
$$
 (251,1276275),\ (1009,255255),\ (10007,26565),\
 (50021,5565),\ (1000003,291),\ (10000019,33).
$$
[真实样本程序](code/siftdir_real.py) 试除分解 $2M$。对 $p=2M+1$，拒绝时有 $a^{2M}\ne1\bmod p$ 的整数见证。接受时对每个素数 $\ell\mid 2M$ 都有 $2\le a\le255$ 满足 $a^{2M}=1,\ a^{2M/\ell}\ne1\bmod p$。这些单位的阶的最小公倍数是 $2M$，它整除单位群大小，故 $p$ 是素数。两种判断均与 fibrekit 核对。两轴阶的每个去素因子模幂均复核。取真 $P^+(D)=q$，此样本没有顶下降。共 6801 个候选，925 颗素数，759 颗活跃，139 颗 $C>1$，180 颗 $L>97$，26 颗 $L>4096$，2 颗 $q\mid L$。

取 $B=55,H=11$。对每颗用 $2^{-96}\lceil 2^{96}y_p\rceil$ 代 $y_p$，只用在本段样本，保留全部权的上界。每个测试的素数幂直接找 (4403) 的一个原始生成元。[$\mathcal D$ 收据](code/receipts/siftdir_real.txt) 的 pairs 行先列 $q$ 和无序异对数，接着是对角 $J(v)$ 价及有序异对的 $J(m),J(d),c_{64}/I(d),c_{256}/I(d)$ 四价，再列两种深度下 $\Psi>0$ 的无序异对数和 $\mathcal D$ 的有序价。这里 $c_T$ 表示 (4901) 检验至 $T$ 的结果，金额乘 $10^{36}$ 上整。活跃的 51716 个同轮无序异对，深度 64、256 时分别只留 6060、83 对。特别是 $q=1000003$ 的 $R_0=3\cdot97$，该行共有 6670 对，检验 64 时留 6035 对，而检验 256 时只留 59 对。对应异对余项为
$$
  10^{36}\mathcal D_{64}\le17346055998498270113,\qquad
  10^{36}\mathcal D_{256}\le203613660579283027 .                     \tag{4947}
$$
这说明只查 64 的表可以把一个共同的 97 几乎全数留给后续检验。最后两轮对两个深度另用 (4915)–(4919) 直接按方向分组，1864 个有重数的 $(q,T,a,e)$ 分组，4 次总额均在上整前完全相同。各轮按素数大小取首 24 颗，另查 1656 个异对，(4903) 的第二个数在 162 对上严格低于 (4402) 的非零价与原 $K_{pt}$ 取小后的数。这里比较的是 (4404) 中尚未与 $L_i/Q'$ 等取小的两项。未将这些样本比例外推到整张桥段表。

### 7.2 更小的直接枚举

[独立核对](code/siftdir_audit.py) 在 $q=251,263,271,293,313,397$、$M=q v,\ v=5,7,\ldots,41$，取 $2M+1$ 为素数且 $P^+(D)=q$ 的全部 21 颗。对 $z=1,2,5$ 枚举 $3\cdot 9^x+25^y=z\bmod p$ 在两轴整周期的 199637 个点，检查 204 个条件方差、2448 个加权上界以及 261 个双端非零目标的 (4903) 取整。这里 $M$ 较小，各颗用自身的 $\tfrac12+K(\lfloor\sqrt p\rfloor+1)/M$，没有挪用 $M\ge M_*$ 的常数。另在代码给出的两个指标和 $q,f$ 值上检查 41580 次 (4927) 的 gcd 不等式，包含 $q$ 同时整除两轴指标、$q^2\mid M$ 的情形。

为检验低表，试除所有奇数 $f\le8192$，取其中 1999 个 $241$-smooth 数，逐 gcd 类 $g\mid15015$ 各取 $g$ 和 $19g$ 两个输入。以直接有理下界验 801 个分母格，均值表 22638 个尾和、带幂权的两张端点表共 1205248 个尾和。$f^{-a/8}$ 以三次整数平方根向下取整，其余幂直接使用真实 $f$ 的平方根或平方。此项为有限局部检查，不替代 (4937)–(4940) 的正项证明。

### 7.3 重放

工作目录为本目录，Linux x86-64，GNU C++17、GMP、Python 标准库。单路执行。收据文件 [siftdir.csv](code/receipts/siftdir.csv) 的前两列是是否活跃、gcd 类。另两表 [siftdir_hist.csv](code/receipts/siftdir_hist.csv)、[siftdir_hist3.csv](code/receipts/siftdir_hist3.csv) 前两列为 gcd 类与端点权编号，依次为 $0,1,2,3,4,8$ 表示 $H_a$，$\pm(30+s)$ 表示 $Z_{s,r}$，$\pm K$ 表示 $R_{K,r}$，正负分别对应 $r=1,2$。其余列从下标 0 起，单位 $2^{-50}$。所有合计和 (4945) 的有理比较见[价格收据](code/receipts/siftdir_prices.txt)。

~~~sh
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -c 0
ulimit -v 1048576
bash code/siftdir.sh | cmp - code/receipts/siftdir.csv
bash code/siftdir_hist.sh | cmp - code/receipts/siftdir_hist.csv
bash code/siftdir_hist.sh 3 | cmp - code/receipts/siftdir_hist3.csv
for n in siftdir siftdir_var siftdir_real siftdir_audit siftdir_prices
do
    timeout 8000 python3 -I -B -S "code/$n.py" | cmp - "code/receipts/$n.txt"
done
~~~

### 7.4 在指定真子表上直接使用（P-GRH-47、98 续，PROVED）

(4944) 的实际用法之一是
$$
 \begin{split}
 \mathbf B^\star_{00}(\{p\in\mathcal J:L_p\le16384\})&\le .094047412988,\\
 \mathbf B^\star_{10}(\{p\in\mathcal J:L_p\le16384,\ p\equiv11\bmod12\})
             &\le .094047412988 .
 \end{split}                                                        \tag{4948}
$$
00 的零格恒不活跃，第二行由 $3\nmid M$。两行均是整张子表的所有格，无需角度输入。10 类另看含两种活跃标志的子表
$$
 \mathcal W=\{p\in\mathcal J:L_p\le4096,\quad C_p=1
                                     \text{ 或 } 3\nmid M_p\}.
                                                                    \tag{4949}
$$
在 $\mathcal W$ 上，(4946) 直接上界 $\mathbf B^\star_{10}(\mathcal W)^2$。因 $q=P^+(M)$ 自动成立，所有非零格全付。活跃时 $C=1$，故 $w_{p0}=1$ 且 $r=v$。计算 $\mathcal D$、$E_2$ 的实际标签只需本子表的活跃端，即 $C=1,\ k\le4096,\ 3\mid M$。上界用的候选表 $\Phi$ 可以保持不变。此处对子表用 (4406)，没有从产生历史的事件中删去表外标签。

### 7.5 仍未付的部分（UNRESOLVED）

本篇没有证明 (4905) 或 (4923) 在整个中段小到可以结账。$C>1$ 的活跃零格余份、(4904) 非零格余份以及 $P^+(M)>q$ 者在 (4910) 仍有真实的同轮交叉。其它轮和远段在本文一律没有支用余量。用 (4945) 比较的是独立子表与整笔平方余量，不能把不同选法合并成 (4100) 的证明。
