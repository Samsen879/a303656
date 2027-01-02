# 共同指标在四次根附近时，先固定真阶，再计同一 top 的搭档

## 1. 可直接从 (3750) 的远段再删除的份额（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

本篇只用真素数和真阶。结论是对 [REPORT (3750)](REPORT.md) 的额外减款，全部新增检验内积小于 $2^{-60}$。例如 $V=\ln X,\ j=\lg X\ge2^{8192}$ 时，若
$$
 \begin{gathered}
 X^{.21}\le C\le X^{1/4}V^{.01},\qquad
 \text{满足 }P^-(C)>C^{1/32}\ \text{或}\ C=n\ell,\ \ell\text{ 为素数},\ n\le V^4,\\
 Q=q^{v_q(D)}\ge X^{1/4}/V^{.10},\qquad
 \Omega(r)\le\ln V,\qquad r=D/Q,
 \end{gathered}                                                     \tag{3910}
$$
则可去掉**所有零目标**的剩余费用。$P^-$ 取最小素因子，$\Omega$ 在这里计素因子**含重数**。若 $16k^2\le D$，包括 $h=g$，则不论目标都可**整颗删除**。这里 $Q$ 为 top 的完整幂，允许 $Q<X^{1/4}$。实际规则从 $j=1024$ 起逐颗使用，见 (3918)–(3920)。§6 给出更宽的参数和适用界限。不声称真表上余下的总费用已通过预算。

**最终替换见 §10 (3969)**，同时适用 (3750) 和 (3900)，其中一次价用 §8 (3942)–(3943) 与 §9 (3953)–(3954)。当 $j\ge2^{8192}$，对所有 $q,K$，在 $X^{.21}\le C\le X^{1/4+2^{-580}(\ln V)^{-17}}$ 内仍需支付的零型必有 $C=n\ell,\ n<X^{.000031}$，$\ell$ 为素数。若另有 $\Omega(r)\le\ln V$，在 $C\le X^{1/4}V^{.01}$ 内更须 $n<V^{.74}$、$C>X^{1/4}/V^{.36}$ 且 $Q<X^{1/4}/V^{.10}$。没有在 $n=1$ 且小 $Q$ 的一般情形证明整颗删除。

保持 [D-CRIT §10 (12)](../../wave4/rounds/R01/S1-A-D-CRIT/report.md) 的原 schedule C、固定的一个 parity、事先逐颗给定的目标和同一份新旧全体历史。仍用 [REPORT §§3–4](REPORT.md) 的 $F_{\rm test}$，非负、范数为 1、逐点不超过 5。若接回 (3750) 的整份证明，原用域见该报告、[USEFIELDS](USEFIELDS.md)、[SCALEDCHAIN](SCALEDCHAIN.md)、[BRIDGETOP](BRIDGETOP.md)、[COMMONHEIGHT](COMMONHEIGHT.md)。本篇 §§1–8 新增的 GRH 调用只有

* §2.4 的两族 $(C,C,C)$，$C$ 为实际出现的奇共同指标。
* §3.2 的两族 $(Qd,u,u)$，$d\mid r,\ u\mid d$，只在零型使用。

可省去第二项，把下面的 $B_{Q,d}$ 一律改为 1，(3910) 不变。§9 对奇约数增加两族 $(d,d,d)$，§10 对 $u,w,E,b,i,l$ 增加两族 $(uw,u,u)$ 和 $(uEb[i,l],v,v)$，$v\mid uE$，具体支撑在 §9 开头和 §10.1。本文不使用 LOGSPLIT (1144)。

### 1.1 指标和大小

用 $\lg$ 表示以 2 为底的对数，$\ln$ 为自然对数。$p>2^{256}$ 是 $3\bmod4$ 的素数。沿用 REPORT §3 的
$$
 \begin{gathered}
 M=(p-1)/2,\quad h=\operatorname{ord}_p9,\quad g=\operatorname{ord}_p25,\quad
 D=[h,g],\quad k=D/(h,g),\quad C=M/D,\quad P=C^2 k,\\
 q=P^+(D),\quad a=v_q(D),\quad Q=q^a,\quad r=D/Q,\quad
 K=\kappa_q I(r),\quad \kappa_q=(4\delta_q(1-\delta_q))^{-1},\\
 \gamma_s=(1-\delta_s)^{-1},\qquad I(v)=\prod_{s\mid v,\ s\ {\rm prime}}\gamma_s,\qquad
 \delta_s=\begin{cases}1/4&s\le31,\\1/2&s>31.\end{cases}
 \end{gathered}                                                     \tag{3911}
$$
$(u,v)$ 和 $[u,v]$ 分别是 gcd 和 lcm。令 $J_0(t)=t/\varphi(t)$。只在以下范围内作新减款，其外新份额恒为零。
$$
 \begin{gathered}
 j=\lfloor\lg p\rfloor\ge1024,\qquad X=2^j,\quad V=\ln X,\quad H=\ln V,
          \qquad X^{.21}\le C\le X^{.4},\\
 m=\lfloor\lg C\rfloor,\qquad L=2^m,\qquad
 R=1+|4m-j|,\quad S=1+|4\lfloor\lg Q\rfloor-j|.
 \end{gathered}                                                     \tag{3912}
$$
特别 $V>700,\ H>6,\ X^{1/5}\le L\le X^{.4}$，$X/(4L)\le D<X/L$，且 $\lfloor\lg D\rfloor\ge256$。这里 $L,R,S,H$ 都只供本篇使用。

### 1.2 两端分别计整数的权

对 $T\ge700,\ e^{T/5}\le A\le e^T$，$A\le u<2A$ 为正整数，取
$$
 \begin{split}
 m_A(u)&=\#\{s\mid u:s\le A^{1/32},\ s\text{ 素}\},\qquad
 t=\min(1,m_A(u)/\ln T),\\
 w_{T,A}(u)&=\frac1T+
  \frac{t^{m_A(u)}}{(1+m_A(u))^2 T^t},\quad 0^0=1,\\
 w(C)&=w_{V,L}(C)+\mathbf1_{j\ge2^{24}}
    \sum_{\substack{n\mid C,\ n\le\sqrt L\\ C/n\ {\rm prime}}}
                       \frac1{(1+\ln n)^2}.
 \end{split}                                                       \tag{3913}
$$
其中 $w(C)$ 也随窗变化。$C$ 为素数时 $w(C)\ge1$，所有 $C$ 都有 $1/V\le w(C)\le4$，因为不可能有三个不小于 $\sqrt L$ 的素因子。最后一项允许小余因子 $n$ 含很多不同素数。

固定 $d\mid r$，置 $U=X/(LQd),\ v=r/d\in[U/4,U)$。搭档中的余因子也用类似的权
$$
 \begin{split}
 h_U(v)&=\begin{cases}
  1&\ln U<700,\\
  1+2^{-15}(\ln U)\,w_{\ln U,A}(v)&\ln U\ge700,
 \end{cases}\\
 B_{Q,d}&=\min\{1,\ V/d+V^2Qd/\sqrt X\},\\
 \Lambda_{p,d,0}&=h_U(v)+1/B_{Q,d},\qquad
 \Lambda_{p,d,1}=h_U(v).
 \end{split}                                                       \tag{3914}
$$
$h_U$ 所用的 $A$ 从 $U/4,U/2$ 中取使 $v\in[A,2A)$ 的唯一值。$\ln U\ge700$ 时 $\ln(U/4)\ge(\ln U)/5$。使用 $h_U$ 不需要 $v$ 与 $d$ 互素。$h_U$ 同时对全部合格的 $v$ 取值，不按素数选最有利的分组。

### 1.3 支付规则

令 $\nu=0$ 对应零目标，$\nu=1$ 对应非零目标。沿用 [UNIFORM (173)](UNIFORM.md)、[AXISCOUPON (1874)](AXISCOUPON.md) 及 [COMMONHEIGHT (3722) 后](COMMONHEIGHT.md) 的
$$
 \begin{split}
 \Gamma_{p,0}&=1,\qquad
 \Gamma_{p,1}=
 \begin{cases}
 1&16k^2\le D,\\
 \min\{D/\max(h,g),\ \lceil(41^3 k^2/D)^{1/3}\rceil/16\}&16k^2>D,
 \end{cases}\\
 t_p(d)&=\frac{D}{d\max(h/(h,d),g/(g,d))},\qquad
 Z_{p,\nu}(d)=\min(1,t_p(d)/\Gamma_{p,\nu}),\\
 J_I(d)&=\sum_{f\mid d}\mu(d/f)\,f/I(f),
 \end{split}                                                       \tag{3915}
$$
$\mu$ 是 Möbius 函数。$\Gamma_{p,\nu}\ge1$，$t_p(d)$ 是正整数，$Z_{p,0}(d)=1$。本篇的两个系数为
$$
 \boxed{\begin{aligned}
 \Phi_{p,\nu}&=\kappa_q I(r)^2\Gamma_{p,\nu}^2
       \sum_{d\mid r}\frac{J_I(d)Z_{p,\nu}(d)}{d\Lambda_{p,d,\nu}},\\
 \Phi_p^\circ&=\kappa_q I(r)^2\sum_{d\mid r}\frac{J_I(d)}d
  =\kappa_q\prod_{s^b\Vert r}
    \gamma_s^2\left(1+\frac b{\gamma_s}
                     -\frac{1+(b-1)/\gamma_s}{s}\right).
 \end{aligned}}                                                    \tag{3916}
$$
$\Phi_p^\circ$ 是便于比较的上界。各个 $s$ 只取素数。因为 $J_I(s)=s/\gamma_s-1$，$J_I(s^i)=\varphi(s^i)/\gamma_s$ 对 $i\ge2$ 成立，故 $J_I(d)>0$，乘积式成立。特别 $s>31$ 的一次因子是 $6-4/s$，$s\le31$ 的一次因子是 $28/9-16/(9s)$。$s^b$ 整项至多 $4+2b\le6^b$。于是
$$
 0<\Phi_{p,0}\le\Phi_{p,1},\qquad
 \Phi_{p,\nu}\le \Gamma_{p,\nu}^2\Phi_p^\circ,\qquad
                 \Phi_p^\circ\le\kappa_q6^{\Omega(r)}.             \tag{3917}
$$
首个比较用 $\Gamma_{p,1}^2 Z_{p,1}(d)\ge1$ 和 $\Lambda_{p,d,1}\le\Lambda_{p,d,0}$。

记 $\operatorname{rad}(D)$ 为互异素因子之积。对 (3912) 内的颗取
$$
 \boxed{\begin{split}
 y_{p,\nu}^{(2)}
   &=\left(\frac{w(C)^2 Q\sqrt X V^2}{
       2^{176} C^3 a^2 R^4 S^2 H^2 J_0(2D)\Phi_{p,\nu}}\right)^{1/2},\\
 y_{p,\nu}^{(1)}
   &=\frac{D}{2^{69+3\lceil\sqrt j\rceil}j^2 C K\Gamma_{p,\nu}\operatorname{rad}(D)},\\
 y_{p,\nu}&=\min\{1,y_{p,\nu}^{(2)}+y_{p,\nu}^{(1)}\}.
 \end{split}}                                                      \tag{3918}
$$
设原面板中该颗的实际类型为 $\nu_p$，本轮条件命中率为 $\tau_p$，和中包括的颗可先取任意子集。则
$$
 \boxed{\qquad
    \left\langle F_{\rm test},\
        \left(\sum_{p:q_p=q}y_{p,\nu_p}\tau_p\right)_q
                      \right\rangle < 2^{-60} .\qquad}             \tag{3919}
$$
在 (3750) 的远段，采用该报告的 $u_0$（包括指定范围的 (3748)）、$u_{p,1},f_0,f_1,E_*,d_p$。令
$$
 \boxed{\begin{split}
 y_0^\dagger&=\begin{cases} y_{p,0}&10000P^2>M,\\
                             y_{p,1}&10000P^2\le M,\end{cases}\\
 F_0^*&=[1-u_0-y_0^\dagger]_+ f_0,\\
 F_1^*&=\left[[1-u_{p,1}-y_{p,1}]_+
            \min\left(f_1,\frac{ME_*}{hg}\right)-\frac{M d_p}{hg}\right]_+ .
 \end{split}}                                                      \tag{3920}
$$
只在 (3912) 内可用 $F_i^*$ 替换 $F_i$，余项不动。新支出只计一次 (3919)。这给出一个**较弱的充分输入**，不证明 (3750) 原左边的数值被另一个更小的量上界。以下给出同一历史上的证明。

## 2. 两个方向的计数

### 2.1 固定真阶以后，对未知的 $C$ 筛两类剩余

[OMEGAC §2](OMEGAC.md) 的 (3054) 要求上端至少为 $\sqrt D$，而这里要用到 $C\asymp D^{1/3}$。以下从该文 (3056) 的平方权开始，按实际未知变量的区间取筛高，不套用 (3054)。

设 $T\ge700,\ e^{T/5}\le A\le e^T,\ \epsilon=0,1$，$D$ 为任意正整数。对 $0\le t\le1$ 写
$$
 B_\epsilon(t)=\sum_{\substack{A\le u<2A\\
                   \epsilon=0\ \text{或}\ 2Du+1\ {\rm prime}}}
                         t^{m_A(u)} .
$$
这里的 $\epsilon=0$ 不限制 $2Du+1$。有
$$
 B_\epsilon(t)\le
   \begin{cases}
         2^{10} A/T^{1-t}&\epsilon=0,\\
         2^{18} J_0(2D) A/T^{2-t}&\epsilon=1 .
   \end{cases}                                                     \tag{3921}
$$
取 $Y=A^{1/32}, Z=Y^8=A^{1/4}$。对每个素数 $s\le Y$，独立地以概率 $1-t$ 筛掉 $u\equiv0\bmod s$。记该选择为 $\delta_s^*\in\{0,1\}$。若 $\epsilon=1$，还筛掉 $s\mid 2Du+1$，共 $b_s=\delta_s^*+\epsilon\mathbf1_{s\nmid 2D}$ 个根类。$b_s\le2$ 且 $b_2\le1$。需保留的真素数 $2Du+1>Y$ 一定不会被第二类筛掉。把余下整数的个数取期望即可上界 $B_\epsilon(t)$。

对每个确定的选择，取全体 $d\le Z$ 的平方自由数，素因子只用 $s\le Y,\ b_s>0$。在此支撑上用 [PRIMEINDEX §2.1](PRIMEINDEX.md) 的平方权恒等式和 [OMEGAC (3056)](OMEGAC.md)，局部因子 $g(s)=b_s/s$，得上界
$$
  \frac A G+Z^2(1+\ln Z)^2,\qquad
  G=\sum_{d\text{ 在支撑上}}\prod_{s\mid d}\frac{b_s}{s-b_s}.
                                                                    \tag{3922}
$$
该支撑对取约数封闭，且若 $d$ 在支撑上，则对 $v\le Z/d$ 在支撑上且 $(d,v)=1$，所有 $av,\ a\mid d$ 仍在支撑上，故原证明的权绝对值上界 1 适用。模 $[d,d']$ 每个剩余类的区间计数误差至多 1，根类数不超过 $\tau(d)\tau(d')$，其中 $\tau$ 是约数个数。两端取和即 (3922) 的误差。它至多 $A/T^2$，因为 $T^4\le\exp(T/10)\le\sqrt A$，在 $700$ 及其后用对数导数比较。

去掉 $d\le Z$ 的限制，和为 $G_*=\prod_{s\le Y}(1-b_s/s)^{-1}$。按各项除以 $G_*$ 取概率，$\ln d$ 的期望为
$$
       \sum_{s\le Y}\frac{b_s\ln s}{s}\le4\ln Y=\tfrac12\ln Z .
$$
确实 $\sum_{s\le Y}\lfloor Y/s\rfloor\ln s\le\ln(\lfloor Y\rfloor!)\le Y\ln Y$，而 $\lfloor Y/s\rfloor\ge Y/(2s)$。故 $G\ge G_*/2$。再对筛的选择取期望，
$$
 \begin{split}
 \mathbf E(1/G_*)&=
 \prod_{s\le Y}\left(1-\frac{1-t+\epsilon\mathbf1_{s\nmid2D}}s\right)\\
 &\le\left(\prod_{s\le Y}\left(1-\frac{1-t}s\right)\right)
       J_0(2D)^\epsilon\left(\prod_{s\le Y}(1-1/s)\right)^\epsilon\\
 &\le \frac{\exp(1)\, J_0(2D)^\epsilon}{(\ln Y)^{1+\epsilon-t}} .
 \end{split}                                                       \tag{3923}
$$
末步用 $-\ln(1-1/s)\le1/s+1/(s(s-1))$、$\sum_{n\ge2}1/(n(n-1))=1$，以及展开乘积得 $\prod_{s\le Y}(1-1/s)^{-1}\ge\sum_{n\le Y}1/n\ge\ln Y$。因 $\ln Y\ge T/160$，$2\exp(1)\cdot160^{1+\epsilon}+1$ 对 $\epsilon=0,1$ 分别小于 $2^{10},2^{18}$。这就证得 (3921)。

### 2.2 按 $m_A(u)$ 分层

在每一层 $m_A(u)=b$ 用 (3921) 的 $t=\min(1,b/\ln T)$，乘 $T^{-t}(1+b)^{-2}$，放宽到全部 $u$。另用 $t=1$ 乘 $T^{-1}$，因 $1+\sum_{b\ge0}(1+b)^{-2}<3$，得
$$
 \sum_{A\le u<2A} w_{T,A}(u)\le 2^{12} A/T,\qquad
 \sum_{\substack{A\le u<2A\\2Du+1\ {\rm prime}}}
                      w_{T,A}(u)\le 2^{20} J_0(2D) A/T^2 .
                                                                    \tag{3924}
$$
由第一式可在 (3914) 取 $T=\ln U$ 分两个区间，得到
$$
      \sum_{U/4\le v<U}\frac{h_U(v)}v
             \le 1+\ln4+2\cdot 2^{12-15}<3 .                        \tag{3925}
$$
因首个正整数至少为 $\max(1,U/4)$，常数 1 的调和和上界 $1+\ln4$ 对 $U$ 很小也有效。

### 2.3 留下一个大素因子和任意小余因子

取 $A=L,T=V$。对 $w(C)$ 的末项另行求和。它只在 $j\ge2^{24}$ 时参加。此时对每个 $n\le\sqrt L$ 取
$$
   Y'=L/n\ge\sqrt L\ge X^{1/10},\quad
   \ln Y'\ge .1\cdot .69\cdot2^{24}>10^6,\qquad b'=2Dn .
$$
计数区间严格为 $Y'\le\ell<2Y'$，且 $b'$ 是正偶数。[PRIMEINDEX (515)](PRIMEINDEX.md) 给 $\ell,b'\ell+1$ 同为素数的颗数至多
$$
      8.05\,J_0(b')Y'/(\ln Y')^2
          \le 805\,J_0(2D)J_0(n)L/(nV^2).
$$
若只要求 $\ell$ 为素数，取 $N=\lceil Y'\rceil$，用区间 $(N,2N]$ 的素数都整除 $\binom{2N}N\le4^N$，另加可能的 $N$，至多 $4Y'/\ln Y'\le40 L/(n V)$。计算
$$
 \sum_{n\ge1}\frac1{n(1+\ln n)^2}\le2,\qquad
 \sum_{n\ge1}\frac{J_0(n)}{n(1+\ln n)^2}
 \le 2\prod_s\left(1+\frac1{s(s-1)}\right)<6 .
$$
首式用首项再积分，次式展开 $J_0(n)=\sum_{d\mid n}\mu(d)^2/\varphi(d)$，在 $n=du$ 处用 $1+\ln n\ge1+\ln u$。和 (3924) 合并，得到
$$
 \boxed{\begin{split}
 \sum_{L\le C<2L} w(C)&\le 2^{13} L/V,\\
 \sum_{\substack{L\le C<2L\\2DC+1\ {\rm prime}}}\frac{w(C)}{J_0(2D)}
                     &\le 2^{21} L/V^2 .
 \end{split}}                                                      \tag{3926}
$$
第二行固定任意 $D$，尚未要求该 $D$ 为 $p=2DC+1$ 的真阶。放宽这一端后无需再对每个 $d\mid r$ 和每个 $C$ 分别付一次分裂误差。

### 2.4 在另一端保留真指标

固定 (3912) 中的 $j,C$。由 $C\mid M/h,\ C\mid M/g$，只用两族 $(C,C,C)$ 的 GRH，在 [SPLIT (3)](SPLIT.md) 取 $d_*=C^2\varphi(C),\ c_*\le15$。人数不超过
$$
 \frac{1/(2d_*)+.725X/d_*+4.5\sqrt X\ln(4d_*c_*)}{V}
 \le 8\sqrt X .
$$
因 $C$ 为奇数，逐素数幂有 $\varphi(C)\ge\sqrt C$，所以 $d_*\ge X^{.525}$ 且 $\ln(60C^3)\le1.21V$。乘 (3926) 第一行可得本窗真素数的界
$$
           \boxed{\quad\sum_{p:\ j,m}w(C)\le2^{16}L\sqrt X/V .\quad} \tag{3927}
$$
以下各式在 $p$ 上的和均限于 (3912) 中的真实位置。没有把一个分裂域上的人数界用于任意指定阶。

## 3. 分开每个投影后对搭档求和

### 3.1 不限制方向的搭档

固定 $\mathcal G=(j,m,q,a)$ 和 $d\ge1$。记
$$
 \mathcal T_d=\{p'\in\mathcal G:d\mid r_{p'}\}.
$$
其中 $\mathcal G$ 也代表具有指定参数的素数集。此时 $M_{p'}=C'Qdv'$，$D'=Qdv'$。特别有 $p'\equiv1\bmod 2C'Qd$，余因子 $v'\in[U/4,U)$。先固定 $v'$，用 (3926) 第二行，得到
$$
 \sum_{p'\in\mathcal T_d}\frac{w(C')h_U(v')}{J_0(2D')D'}
 \le\frac{2^{21}L}{V^2 Qd}
               \sum_{U/4\le v'<U}\frac{h_U(v')}{v'}
 <\frac{3\cdot 2^{21} L}{V^2 Qd}.                                  \tag{3928}
$$
这里即使 $U$ 小到只有一个可能余因子，也不丢失固定阶后筛得的 $V^{-2}$。未要求 $C',Q,d,v'$ 两两互素。

### 3.2 同一实际方向的搭档

取 $\nu=0$ 时，对 $d\mid r_p$ 用 [COMMONHEIGHT §6.1](COMMONHEIGHT.md) 的 $\xi_p(d)$，即
$$
  \left\{(u,v)\bmod d:
      (9^u25^{-v})^{D_p/d}=1\bmod p\right\}.
$$
这是模 $d$ 的原始线。取定一条这样的线 $\xi$，以 $\mathcal T_d(\xi)$ 代表 $\mathcal T_d$ 中 $\xi_{p'}(d)=\xi$ 的素数。

当 $B_{Q,d}<1$ 且 $\mathcal T_d(\xi)$ 非空，取线的一个生成元 $(i,l)$，$(i,l,d)=1$。各搭档满足
$$
 Qd\mid M_{p'},\qquad (9^i25^{-l})^{(p'-1)/d}=1\bmod p' .
$$
因为后式的指数是 $D'/d$ 的 $2C'$ 倍。在 [SUBFIELD (253)–(255)](SUBFIELD.md) 取模数 $Qd$、根分母 $d$、子群 $\langle(i,-l)\rangle$，次数为 $d\varphi(Qd)$。只用开头两族 $(Qd,u,u),\ u\mid d$ 的 GRH。用 (255) 第一式首支，$c_*\le15,\ \ln(60d\varphi(Qd))\le 2.01 V$，因为 $Qd\le X$。人数至多
$$
       \frac{X}{Vd\varphi(Qd)}+10\sqrt X .
$$
再用 $J_0(2D')\ge J_0(Qd)$，$D'\ge X/(4L)$ 及 $w(C')\le4$，得
$$
 \sum_{p'\in\mathcal T_d(\xi)}
       \frac{w(C')}{J_0(2D')D'}
   \le \frac{16 L}{QdV^2}
          \left(\frac Vd+\frac{10V^2Qd}{\sqrt X}\right)
   \le\frac{160 L B_{Q,d}}{QdV^2}.                                 \tag{3929}
$$
若 $B_{Q,d}=1$ 改用 (3928) 和 $h_U\ge1$，无需 (3929)。因此 $\nu=0$ 时取 $\mathcal T=\mathcal T_d(\xi)$，$\nu=1$ 时取 $\mathcal T=\mathcal T_d$，均有
$$
  \boxed{\quad
      \sum_{p'\in\mathcal T}
        \frac{w(C')\Lambda_{p',d,\nu}}{J_0(2D')D'}
           \le \frac{2^{24} L}{Qd V^2}.\quad}                       \tag{3930}
$$
$\nu=0$ 且 $B_{Q,d}=1$ 时使用了两次 (3928)，系数 $6\cdot2^{21}<2^{24}$。角度限制只在 (3929) 使用，非零目标不要求存在这条实际投影线。

## 4. 在同一历史上计算第二矩

### 4.1 从真实有序对到非负平方和

固定 $\nu=0$ 或 1。在一组 $\mathcal G$ 内给该型的各颗非负权 $y_p$，其余视为 0。令
$$
 E_{\mathcal G,\nu}=\kappa_q\,\mathbf E_{P_{q^-}}
                  \left(\sum_{p\in\mathcal G}y_p\tau_p\right)^2 .
$$
$P_{q^-}$ 是完整面板在该轮前的实际分布。对零型用 $\xi_p(d)$ 分类，对非零型只用唯一的空标记。则
$$
 \boxed{\quad
 E_{\mathcal G,\nu}
 \le\sum_{d,\xi}\kappa_q J_I(d)
       \left(\sum_{p\in\mathcal T}
            \frac{y_p I(r_p)\Gamma_{p,\nu}\sqrt{Z_{p,\nu}(d)}}{D_p}
       \right)^2 .
 \quad}                                                            \tag{3931}
$$
以下核对两个类型和对角。

对一对 $p,p'$，令 $e=(r,r')$。由 D-CRIT (4) 只对两颗在 $q$ 以前所读位的并集乘一次
$$
                   I([r,r'])=I(r)I(r')/I(e).
$$
之后才按 Haar 计算。给定两个坐标模 $e$ 的余类，其余低位各自独立。对角时整个所需低位已经给定。当前块的条件比例始终先在各颗上分别平均，不能把两个条件比例的乘积换成同一当前块的交集概率。

* **零型。** 如 COMMONHEIGHT §6.1，若符号允许，必要线性同余用两坐标 $(2x+c_1,2y+c_2)$。乘 2 在奇模数可逆。对模 $e$ 的两条原始线，交点数是最大的相合约数 $b\mid e$，即满足 $\xi_p(b)=\xi_{p'}(b)$ 的最大约数。具体地，把第一条化为水平线，第二条的方程为 $ux+vy=0$，$(u,v,e)=1$。交点数为 $(u,e)$，相合的全部约数就是 $(u,e)$ 的因子。单条线长 $e$，且在该线上方的全部提升等量，故乘积的 Haar 期望至多为 $b/(DD')$。若不相容只会更小。乘上述 inflation 后用
$$
    b/I(e)\le b/I(b)=\sum_{d\mid b}J_I(d)
$$
即得按 $\xi$ 分组的 (3931)。自项取 $b=e=r$，此处 $Z_{p,0}(d)=1$。

* **非零型。** 只用 [AXISCOUPON §2](AXISCOUPON.md) 的单对证明。将其中 $2^{256}$ 的计数上端去掉是合法的，因为 [UNIFORM (173)](UNIFORM.md) 对任意 $D>300001$ 的惰性素数和预定的非零目标均有效，而 (3912) 确保 $D\ge2^{256}$。对 $d\mid r$，记给定两轴模 $d$ 后的 Haar 命中率为 $\eta_{p,d}$，则 $\int(D\eta_{p,d})^2\le d\Gamma_{p,1}^2$。在 $d=1$ 得 $\int D\eta_{p,d}\le\Gamma_{p,1}$，逐点界 $D\eta_{p,d}\le d t_p(d)$ 则只需固定较短轴。对 $d=e$ 分别用 Cauchy 和两种逐点界，得到乘积的 Haar 期望至多为
$$
     \frac{e\Gamma_{p,1}\Gamma_{p',1}}{DD'}
                \min\{Z_{p,1}(e), Z_{p',1}(e)\}.
$$
每一端的 $t_p(d)$ 随整除非增，由 $D(h,d)/(dh)$ 和相应的 $g$ 式取小即可。因此最小项至多为 $\sqrt{Z_{p,1}(d)Z_{p',1}(d)}$，对每个 $d\mid e$ 都成立。展开 $e/I(e)=\sum_{d\mid e}J_I(d)$ 得 (3931)。

### 4.2 在搭档一端同时保留 $C'$ 和 $D'$

在 (3931) 每个平方内取 Cauchy，第一个因子用 (3930)。第二个因子为
$$
     \sum_{p\in\mathcal T}
      \frac{y_p^2 I(r_p)^2\Gamma_{p,\nu}^2 Z_{p,\nu}(d)J_0(2D_p)}
           {w(C_p)\Lambda_{p,d,\nu}D_p} .
$$
相当于对称行中在 $1/I(r)$ 基础上再按搭档整数的稀疏程度给权。每颗每个 $d\mid r$ 只在一个 $\xi$ 中，故
$$
 \boxed{\qquad
 E_{\mathcal G,\nu}\le
     \frac{2^{24}L}{Q V^2}
       \sum_{p\in\mathcal G}
       \frac{y_p^2 J_0(2D_p)\Phi_{p,\nu}}{w(C_p)D_p}.
 \qquad}                                                           \tag{3932}
$$
这里已经把 (3931) 中的 $\kappa_q$ 纳入 $\Phi_{p,\nu}$。$I(r)^2$ 来自同一端 Cauchy 的平方，而 $J_I$ 包含两端共同部分的 $1/I(e)$。没有再给搭档一端乘一次 inflation。

### 4.3 按 top 跨窗合计

下取 $0\le y_p\le y_{p,\nu}^{(2)}$。在固定的 $q$ 上给各个 $(j,m,a)$ 赋权
$$
       \lambda_{\mathcal G}=\frac1{a^2 R^2 S^2},\qquad
       \sum_{\mathcal G:\,q\ \text{固定}}\lambda_{\mathcal G}<18.    \tag{3933}
$$
因为固定 $j$ 的 $\sum_m R^{-2}<3$，固定 $q,a$ 的 $\sum_j S^{-2}<3$，且 $\sum_{a\ge1}a^{-2}<2$。两处 3 都可把到给定整数的距离放宽到两侧全体整数，再用 $\sum_{u\ge2}u^{-2}<1$。同一 $q$ 上先用 (3933) 作加权 Cauchy，仍在 $P_{q^-}$ 下，跨 $q$ 累加。因此该型全部贡献的平方范数至多为
$$
               18\sum_{\mathcal G} E_{\mathcal G,\nu}/\lambda_{\mathcal G}.
$$
这是允许 $Q$ 在 $X^{1/4}$ 邻域略低于四次根的关键。若先对每个 $j$ 开根再作三角，会少掉约一个对数的余量。

代入 (3918) 的第一行和 (3932)。用 $C\ge L$ 和 $D\ge X/(4L)$ 有
$$
 \frac{E_{\mathcal G,\nu}}{\lambda_{\mathcal G}}
       \le 2^{26-176}\sum_{p\in\mathcal G}
                         \frac{w(C_p)}{L\sqrt X R^2 H^2}.           \tag{3934}
$$
先对 $q,a$ 求和，每颗只出现一次。然后 (3927) 对 $j,m$ 的整组用一次，
$$
 \begin{split}
 18\sum_{\mathcal G}\frac{E_{\mathcal G,\nu}}{\lambda_{\mathcal G}}
   &\le18\cdot 2^{42-176}
                 \sum_{j\ge1024}\frac{1}{V H^2}\sum_m R^{-2}
      <2^{-128},\\
 \sum_{j\ge1024}\frac1{V H^2}
   &\le\frac1{(\ln2)\ln(1023\ln2)}<1 .
 \end{split}                                                       \tag{3935}
$$
最后一个积分对 $x\mapsto1/((x\ln2)\ln^2(x\ln2))$ 从 $1023$ 起作。至此两个目标类型各自的范数均小于 $2^{-64}$，含所有跨窗的同轮混合项。

## 5. 少数阶的直接费用与衔接

### 5.1 用真阶的根基按整个 $C$ 段合计

[Radical (696)](RADICAL.md) 对 $j\ge1$ 的 $X=2^j$ 给出
$$
   \sum_{\substack{D\le X\\D\ {\rm odd}}}\frac1{\operatorname{rad}(D)}
                 \le 2^{3\lceil\sqrt j\rceil}.
$$
这里只用其正奇数求和的初等部分。固定真阶 $D$，有 $p=2DC+1$，故本窗中各 $C$ 互异且属于 $[X/(2D),X/D)$。于是 $\sum_{p:D,j}1/C\le1+\ln2<2$。按单次历史增幅得单颗内积至多 $5K\Gamma_{p,\nu}/D$，其中非零型用 §4.1 在 $d=1$ 的估计。故 (3918) 的直接份额，两个类型合起来至多
$$
 \sum_p\frac{5K\Gamma_{p,\nu_p}}{D_p}y_{p,\nu_p}^{(1)}
        \le 10\cdot 2^{-69}\sum_{j\ge1024}j^{-2}<2^{-75}.            \tag{3936}
$$
这里只按实际类型计每颗一次。将 $y_{p,\nu_p}$ 先分给 (3935)（不超过 $y^{(2)}$），剩下的不超过 $y^{(1)}$。同一个检验函数取内积，两个平方范数和一次费用共小于 $2\cdot2^{-64}+2^{-75}<2^{-60}$，得到 (3919)。

### 5.2 不改变已付部分

按 [COMMONHEIGHT §§4、6](COMMONHEIGHT.md) 在 $b=\lfloor\lg D\rfloor\ge256$ 的实际未付子表操作。$y_{p,0}\ge y_{p,1}$，由 (3917) 和 $\Gamma_{p,1}\ge1$。对已付份额不再收费，对剩下的比例用 (3919) 支付其与新份额的较小者。

* 零目标的剩余比例至多 $[1-u_0-y_0^\dagger]_+$。如果非零目标满足 $10000P^2\le M$，它用的是 $u_{p,1}=u_0$，也恰可取 $y_0^\dagger=y_{p,1}$。这两种的原一次价上端都是 $f_0/M$。
* 其余非零目标用 $[1-u_{p,1}-y_{p,1}]_+$ 乘原来的 $\min(f_1/M,E_* /(hg))$。余下这笔可以再扣 $d_p/(hg)$ 后取正部，因为 [COMMONHEIGHT (3727)](COMMONHEIGHT.md) 第二项是不依赖已付份额的总价上界。

仍对真实整组的每颗取两项较大者，再按 [REPORT §4.1](REPORT.md) 减去 $L_j(C)$ 并取正部。这个次序证明了 (3920)。它没有把已经删除的颗在同一历史中隐去，也没有把某一颗的扣项给另一颗使用。若与 (3750) 直接合用，原严格余量仍够，因为
$$
      2^{-42}+2^{-46}+2^{-60}<243\cdot10^{-15}
                         <423357\cdot10^{-18}<650\cdot10^{-15}.      \tag{3937}
$$
这里较小的余量 $423357\cdot10^{-18}$ 来自 [REPORT §4.1](REPORT.md) 在 (3900) 采用共同最小值的合账。因 (3900) 的远段逐颗式与 (3750) 相同，(3920) 也直接适用于 (3900)。

## 6. 逐颗的明确范围

### 6.1 辅助界

在 (3912) 内有
$$
             J_0(2D)\le32H,\qquad
             \Phi_{p,\nu}\ge\kappa_q I(r)^2\Gamma_{p,\nu}/V .       \tag{3938}
$$
第一式把所有素因子均整除 $2D$ 的正整数 $n$ 按 $1/n$ 加权，总重 $J_0(2D)$。归一化后 $\ln n$ 的期望等于 $\sum_{s\mid2D}\ln s/(s-1)$，只过素数。到 $V$ 由 §2.1 的阶乘比较至多 $4\ln V$，其余至多 $\ln(2D)/(V-1)\le2$。至少一半质量在 $\ln n\le10H$，故 $J_0(2D)\le2(1+10H)\le32H$。第二式只取 $d=1$，此时 $B_{Q,1}=1,\ \Lambda_{p,1,\nu}\le V$，且 $Z_{p,\nu}(1)\ge1/\Gamma_{p,\nu}$。

下设 $j\ge2^{24}$ 且 $\Phi_{p,\nu}\le V^2$。于是
$$
   K\Gamma_{p,\nu}\le V^3,\qquad
   \omega(r)\le 3H/(2\ln(4/3))<6H .
$$
这里 $\omega$ 不计重数。若 $a>64H$，则 $q\le X^{1/(64H)}$，$\operatorname{rad}(D)\le q^{1+\omega(r)}\le X^{7/64}$。并且 $D/C\ge X^{.2}/2$。所以
$$
      y_{p,\nu}^{(1)}
         \ge\frac{X^{.2-7/64}}{2^{70+3\lceil\sqrt j\rceil}j^2 V^3}>1.
                                                                    \tag{3939}
$$
末步用 $70+3(\sqrt j+1)+5\lg j<.09j$ 在 $2^{24}$ 及其后成立。故在这个 $\Phi$ 范围内，$a^2$ 对很高的 top 幂不会成为损失。

### 6.2 可变的对数界

定 $0\le\gamma,\rho\le1,\ 0\le\delta,\chi\le2$，令
$$
       \alpha=2-\chi-\delta-3\gamma-2\rho>0 .
$$
在 (3912) 内且 $j\ge2^{24}$，若
$$
 \begin{gathered}
 C\le X^{1/4}V^\gamma,\qquad Q\ge X^{1/4}/V^\delta,\qquad
 w(C)\ge \frac{V^{-\rho}}{25 H^2},\qquad \Phi_{p,\nu}\le V^\chi,\\
                    V^\alpha\ge2^{223}H^{15},
 \end{gathered}                                                     \tag{3940}
$$
则 $y_{p,\nu}=1$。证明时若 $a>64H$ 已由 (3939) 处理。否则直接用
$$
 \left(\frac C{X^{1/4}}\right)^3 R^4\le2^{12}H^4 V^{3\gamma},
       \qquad
       \frac{X^{1/4}}Q S^2\le 2^8 H^2 V^\delta .                    \tag{3941}
$$
在 $C\ge X^{1/4}$ 时 $R\le5+4\gamma\lg V\le8H$。若 $C<X^{1/4}$，取 $x=\ln(X^{1/4}/C)$，$R\le5+6x\le8\exp(3x/4)$。第二式在 $Q\le X^{1/4}$ 时用 $S\le5+4\delta\lg V\le16H$，否则取 $x=\ln(Q/X^{1/4})$，$S\le5+6x\le12\exp(x/2)$。代入 (3918) 和 (3938)，得
$$
 \left(y_{p,\nu}^{(2)}\right)^2
   \ge\frac{V^{2-\chi-\delta-3\gamma-2\rho}}
         {2^{176+12+8+12+5+10}H^{4+2+2+2+1+4}}\ge1 .
$$
这里 $25^2<2^{10}$，$a^2\le 2^{12}H^2$。

下表各行给出 (3940) 最后一项的充分范围。在每行仍要代入该式第一行的条件。末列是 $\lfloor1000\alpha\rfloor$。

|$j$ 下端|$\gamma$|$\delta$|$\rho$|$\chi$|$1000\alpha$|
|---:|---:|---:|---:|---:|---:|
|$2^{4096}$|.005|.075|0|1.8|110|
|$2^{8192}$|.01|.10|0|1.8|70|
|$2^{8192}$|.01|.10|.008|1.8|54|
|$2^{8192}$|.01|1|0|.90|70|
|$2^{8192}$|.01|1.7|0|.18|90|
|$2^{65536}$|.01|.164|0|1.792|14|

取表内 $j$ 下端 $2^l$，此处 $\lg V\ge l-1,\ H\le l$，验 $\alpha(l-1)>223+15\lg l$。以后看 $H\mapsto \alpha H-15\ln H$，因 $H\ge .69(l-1)$，导数为正。

* 若 $P^-(C)>C^{1/32}$，则 $m_L(C)=0$，$w(C)\ge1$。若 $C=n\ell$ 且 $n\le V^4$、$\ell$ 为素数，则 $4H\le V/10\le(\ln L)/2$ 保证 $n\le\sqrt L$，故 $w(C)\ge(1+4H)^{-2}$。两者均可取 $\rho=0$。此外 $m_L(C)\le H/1000$ 时，取 $b=m_L(C)/H$，有 $b(1-\ln b)<.008$（在零取极限），由 (3913) 可取 $\rho=.008$。
* 对零型及 $\Gamma_{p,1}=1$ 的非零型，$\Omega(r)\le H$ 时 $\Phi_{p,\nu}\le(4/3)6^H\le V^{1.8}$，这在 $j\ge2^{4096}$ 已成立。$\Omega(r)\le H/2$ 或 $\le H/10$ 分别可取 $\chi=.90,.18$。末行 $\Omega(r)\le H$ 也够，因为 $\ln6<1.79176$。若改为直接验 (3916)，重因子只按 $b$ 的一次式计，例如 $s^4\Vert r,\ s>31$ 给 $12-10/s$。
* 由第二行即得 (3910)。若 $10000P^2\le M$，则 $10000 C^3 k^2\le D$，故 $16k^2\le D$，两种类型的份额均为 1。即使 $16k^2>D$，(3910) 也使 $y_0^\dagger=y_{p,0}=1$。这给出 (3920) 第一项完全消失的结论。

### 6.3 何处仍须别的方法

以 $C\asymp X^{1/4}$ 为例。(3927) 给 $L\sqrt X/V$ 的量级，(3928) 在固定真阶端再取 $L/V^2$ 的人数尺度，完整 $Q$ 来自 $D'=Qdv'$。在 (3932) 依次代入后，单窗主要因子为 $C^3/(\sqrt X Q V^3)$，另乘真因子 $\Phi_{p,\nu}$ 等。因而这里的改善是对数级，未在一般 $r$ 上支付 $Q=X^{1/4-\epsilon}$ 的固定 $\epsilon>0$ 区间。当 $d=r$ 很大，(3929) 的 $\sqrt X$ 项通常已经超过按剩余整数个数得到的上界；该项可退用 (3928)，仍未证明高度集中的同阶真方向数能再省一个固定幂。这里只指出本组上界的剩余损失，不给出关于 GRH 逻辑强度的结论。

## 7. 数值与重放

在本目录运行

~~~bash
set -o pipefail
TMPDIR="$PWD/.work" python3 -I -B -S code/commonpair.py | cmp - code/receipts/commonpair.txt
~~~

[程序](code/commonpair.py) 和 [收据](code/receipts/commonpair.txt) 只用整数及有理数。$\exp$ 的下界取到 24 次，上界用余项首项除以 $1-x/26$，$0\le x\le8$。§6.2 表内六行的 $1000(\alpha(l-1)-223-15\lg l)$ 依次为 47450、155370、24314、155370、319190、454490。

1. 平方筛的缩尺检查取 $A=257,\ Z=23,\ s=2,3,5,7,11$，$D=1,3,35,231$，对 $\epsilon=0,1$ 及全部 32 种筛的选择核 256 份支撑和平方恒等式。$t=0,1/4,2/3,1$ 时另核 32 项平均公式。
2. 用 fibrekit 的 $7\le p<2^{17}$ 全部 6155 颗惰性素数，逐一核真阶整除、(3915) 的 $t_p(d)$ 和 (3916) 的乘积。117 颗有 $a\ge2$，71 颗有 $\Gamma_{p,1}>1$，26 颗满足 (3912) 中关于 $C$ 的幂次区间。另核 72 个单素数幂，含 $b=1,4$ 和 $s=31,37$ 的分界。
3. 在 $p<4096$ 用四个 parity，取 $z_p=0$ 或 $3^{c_1}+5^{c_2}\pmod p$，直接数 fibre 及每个 $d\mid r$ 的条件期望。共 5792 份表、12784 次同一 top 有序对检验，含对角。4512 次对应不同素数且 $(r,r')>1$，9104 次跨 $(j,m,a)$ 组。在同一投影格上比较两端时，保留两条轴各自的 $(h,d),(g,d)$。
4. 按真 $(j,m,q,a)$ 分组，对两个类型核 7046 个 Cauchy 上界，32133 个投影格中 5299 个含多颗。此项用有理样本权替换 $w,\Lambda$，用每组实算的最大行和验证 (3932) 的代数。只有 $p<4096$ 的零型在此检查中按真 $\xi_p(d)$ 分格，较大者合并方向。

小素数不在 (3912) 的窗内。上述小例仅检验代数、局部参数和计数步骤，既未使用小例验证 $D>300001$ 的 (173)，也未以小例代替 GRH 上界或估计未付总量。

## 8. 不限制 top 的一次费用，同时截住重的历史增幅

本节可与 (3919) 同时用。保持 §1 开头的 GRH，此节自身只在调用 §2.4 时用两族 $(C,C,C)$。以下全部推论只认 (3912) 内的真素数、真阶和真共同指标。按 [ENVELOPE §§1–2](ENVELOPE.md) 的做法先在每个真 $C$ 上合计。这里对增幅 $K$ 的大值用互异素因子个数的尾和，保留 (3913) 的共同指标筛权，容许 $C$ 在四次根两侧，且对 $K$ 本来就小的颗不损失它的真实大小。

### 8.1 与 (3920) 一起使用的替换

在 (3912) 内设 $c=\ln C/V$，本节用这个字母表示指数。本节不再用它表示 parity。若 $j\ge2^{24}$，令
$$
       A_*=H-2\ln H-6,\qquad
       n_*=\left\lceil\frac{(.5-c)V}{A_*}\right\rceil,\qquad
       K_*=\min(K,2^{n_*}).
$$
此时 $H>16,\ A_*>4,\ n_*\ge2$。若 $1024\le j<2^{24}$，只取 $K_*=K$。定义
$$
 \boxed{\qquad J_p=\frac{\sqrt X\,w(C)}
                   {2^{84} C K_* R^2 H^2}.\qquad}                  \tag{3942}
$$
$J_p$ 是一次费用的减款，与 $J_0(t),J_I(d)$ 均无关。对 (3750) 及 (3900) 都允许将 (3912) 内的逐颗式换成
$$
 \boxed{\begin{split}
   \widetilde F_0&=[1-u_{p,0}^{+}-y_{p,0}]_+ f_0,\qquad
   \widetilde F_1= F_1^*,\\
  \frac{5K}{M}\,[\max(F_0,F_1)-L_j(C)]_+
       &\quad\longmapsto\quad
  \frac{5K}{M}\,[\max(\widetilde F_0,\widetilde F_1)-L_j(C)-J_p]_+ .
 \end{split}}                                                      \tag{3943}
$$
这里 $F_1^*$ 仍是 (3920) 第二项。$u_{p,0}^{+}$ 在 (3912) 内均用 (3748) 的式子，不再限制 $10000P^2>M$。若不想扩大 (3748) 的使用范围，也可原样保留 (3920) 的 $F_0^*$，只在正部内减 $J_p$。二者择一，均不改变 (3912) 外的收费。以下证明原内积与新增的直接收费合计仍小于 $2^{-60}$。

### 8.2 真共同指标和大增幅不能同时按最大值计算

固定 $j,C$，有
$$
           \sum_{p:\ j,C}\frac{K}{K_*}\le 8.5\sqrt X .             \tag{3944}
$$
$K_*=K$ 的版本由 §2.4 立即得到。否则仍以 §2.4 支付每颗的 1，只需给 $K>2^{n_*}$ 的颗另付 $K/2^{n_*}$。$\kappa_q\le\gamma_q$，故 $K\le2^{\omega(D)}$。固定真 $C$ 时不同素数给出互异 $D<X/C$。这是以下计数中不能把 $C$ 改成只要求整除的原因。

先对素数作如下初等比较，不需要素数定理。取 $\sigma=1+1/V$，有
$$
 \sum_{s\le X,\ s\ {\rm prime}}\frac1s
  \le e\sum_{s\le X,\ s\ {\rm prime}}s^{-\sigma}
  \le e\ln\sum_{n\ge1}n^{-\sigma}
  \le e\ln(1+V)<4H.
$$
展开有限 Euler 乘积即得中间一步。因此至多 $(X/C)(4H)^b/b!$ 个正整数 $D<X/C$ 含至少 $b$ 个互异素因子，按全部 $b$ 元素数集的倍数数目即可。对 $\omega(D)=b$ 的一层直接套这个界。因 $n_*\ge .1V/H$，有
$$
 \ln\frac{n_*}{8eH}
       \ \ge\ H-2\ln H-\ln(80e)> A_* .
$$
从 $b=n_*$ 起相邻比 $8H/(b+1)<1/2$。用 $\ln(n!)\ge n\ln n-n$，
$$
 \sum_{\substack{p:\ j,C\\K>2^{n_*}}} K
     \le\frac XC\sum_{b\ge n_*}\frac{(8H)^b}{b!}
     \le\frac{2X}C \exp(-n_* A_*)
     \le 2\sqrt X .                                                \tag{3945}
$$
除以 $2^{n_*}\ge4$ 即得 (3944)。这里的整数尾和只在大增幅处使用，未假设分裂的素数均匀散布在各个 $D$ 上。

对 (3944) 乘 $w(C)$ 后用 (3926) 第一行。按 $C\ge L,\ M\ge X/2$，得到
$$
 \begin{split}
   5\sum_{p\ {\rm 满足}\ (3912)}\frac{KJ_p}M
       &\le 10\cdot 8.5\cdot 2^{13-84}
                   \sum_{j\ge1024}\frac1{V H^2}\sum_m\frac1{R^2}\\
       &<255\cdot 2^{-71}<2^{-63}.
 \end{split}                                                       \tag{3946}
$$
两个收敛和正是 (3933)、(3935) 用过的估计。与 (3935)、(3936) 的原值相加，
$$
        2\cdot2^{-64}+2^{-75}+2^{-63}<2^{-60}.                     \tag{3947}
$$
所以 (3937) 的预算还可照旧使用。

### 8.3 为什么可以直接使用零型较大的份额

若 $10000P^2\le M$，则 $C\le X^{1/4}$。由 [ORDSCALE (1596)](ORDSCALE.md) 在 $b=\lfloor\lg D\rfloor$ 的第一项，
$$
  K\le147\cdot 2^{3(b+1)/25}<2^8 D^{.12}\le2^8 X^{.095}
$$
（$D<X^{.79}$）。在 (3912) 内 $R\le j$，$V,H\le j$，又有 $w(C)\ge1/V$，故此时
$$
         J_p\ge\frac{X^{.155}}{2^{92}j^5}>1 .                      \tag{3948}
$$
最后在 $j=1024$ 检验，再用对数导数。因此 [FIRSTCAP §2.1](FIRSTCAP.md) 对实际非零目标给出的 $M\mu_p\le.515$ 已完全由 $J_p$ 覆盖。这种目标不再需要占用 $\widetilde F_0$ 的位置。

现在对零型在全部 (3912) 颗上考虑 (3748)。[COMMONHEIGHT §6.1](COMMONHEIGHT.md) 的线展开只要求真零目标、同一 $b,i,a$ 和低位投影。其 $T_3$ 的 (3731) 是对所有真素数的上界，$T_4$ 的 (3733) 用 $\ln p\ge T_4>100\ln(200Y)$，且两笔均有 $b\ge256$。故同一个 $2^{-51}$ 在把 (3912) 内的零型并入原子表后仍然成立，未把 $10000P^2\le M$ 的非零目标当作有方向的标签。再沿 §5.2 用 (3919)。对每颗只使用一个实际目标，最后以
$$
 x\le L_j(C)+J_p+[x-L_j(C)-J_p]_+
$$
处理两种剩余价的较大者。上面直接由 (3948) 支付的实际非零目标也只用这同一份 $J_p$。这就证明 (3943)，没有增加第二份 (3748) 预算或重复扣除 $J_p$。

### 8.4 不限制 $q,a$ 或 $r$ 的幂次范围

只要 $J_p\ge C$，(3943) 的零型槽即消失。若还满足
$$
           9.261\,k^2\le D\quad\text{或}\quad\max(h,g)=D ,          \tag{3949}
$$
则 (3943) **整颗为零**。第一支用 $f_1\le 2.1 C(k^2/D)^{1/3}$，第二支用 $E_*\le\min(h,g)$。两支合在一起包括 $\Gamma_{p,1}=1$ 的情形，因为 $41^3>16^4$。即使 (3949) 不成立，只要 $2.1 C(k^2/D)^{1/3}\le J_p$ 也可整颗去掉。

在 $j\ge2^{24}$ 写
$$
     \phi=\frac{\ln2}{H-2\ln H-6},\qquad \eta=\frac{85+5\lg j}{j}.
$$
从 $K_*\le2^{n_*}\le2 X^{(.5-c)\phi}$，$w(C)\ge1/V$ 及 $R,V,H\le j$，得到
$$
 \frac{J_p}C\ge X^{.5-2c-(.5-c)\phi-\eta} .
                                                                    \tag{3950}
$$
所以
$$
 \boxed{\qquad
  c\le \frac14-\frac{\phi/4+\eta}{2-\phi}\quad\Longrightarrow\quad
            J_p\ge C .\qquad}                                      \tag{3951}
$$
此处仍限 (3912)，特别 $c\ge .21$，但不用限制 $\Omega(r)$、$\Omega(C)$ 或 $q$。表中 $j\ge2^l$ 时列出足以使用 (3951) 的 $c$ 上端，均向下取整。

|$l$|64|128|256|512|1024|2048|
|---:|---:|---:|---:|---:|---:|---:|
|$c$ 上端|.2469797|.2487864|.2494523|.2497399|.2498734|.2499376|

|$l$|4096|8192|16384|32768|65536|
|---:|---:|---:|---:|---:|---:|
|$c$ 上端|.2499690|.2499845|.2499923|.2499961|.2499980|

确实两个参数随 $j$ 递减，$j=2^l$ 时可将 $\phi$ 放大到 $.694/(.69(l-1)-1.40\lg l-6)$，因 $.69(l-1)\le H\le l$。表中没有用 $j$ 的对数幂近似 $j$。

### 8.5 有限素因子个数时的对数范围

在 (3912) 内若 $\Omega(r)\le H$，下表给出 $J_p\ge C$ 的另一份充分条件，仍不限制 $q$。两列分别写出 $C\le X^{1/4}/V^\delta$ 时足够的 $\delta$。第一列还要求 (3910) 中的粗糙条件或 $C=n\ell,\ n\le V^4$，$\ell$ 为素数。

|$j$ 下端|加上述任一条件时的 $\delta$|一般 $C$ 的 $\delta$|
|---:|---:|---:|
|$2^{2048}$|.40|.90|
|$2^{8192}$|.36|.86|
|$2^{65536}$|.35|.85|

对两列顺次取 $\rho=0,1$，有 $w(C)\ge V^{-\rho}/(25H^2)$。设 $x=\ln(X^{1/4}/C)-\delta H\ge0$。则 $R\le5+6\delta H+6x\le8H e^x$，$K_*\le(4/3)2^H\le2 V^{.694}$，故
$$
    \frac{J_p}C\ge
       \frac{V^{2\delta-\rho-.694}}{2^{96}H^6}.                       \tag{3952}
$$
如 §6.2，在 $j=2^l$ 查 $(2\delta-\rho-.694)(l-1)>96+6\lg l$，之后比较对数导数。对 $j\ge2^{8192}$ 的第一列，(3952) 与 (3910) 使尚未完全覆盖的低 $Q$ 范围，从下方的幂次界逼近到 $C>X^{1/4}/V^{.36}$，仍未填平四次根附近的一整条带。

### 8.6 检验

用 §7 同一命令。[收据](code/receipts/commonpair.txt) 另列 (3951) 的 11 个整数下端和 (3952) 三行的对数余量。程序对 $7\le p<2^{17}$ 的真实表按 $(j,C)$ 去重 $D$，在 54 组各用 7 个替代阈值检验 $K/\min(K,2^n)$ 的分拆，共 378 次。6093 颗满足 (3949)，直接核相应的立方比较。对 63、255、1023、4095 这四个上端的整数尾和检查，用全部素数倒数之和与取 $b$ 个因子的阶乘界作 24 次有理数比较。不把这些小窗当作 (3945) 的大参数起点。

## 9. 按 $C$ 的约数推到大合数余因子

保持 §1 支付条件和 GRH。**本节新增用域**为两族 $(d,d,d)$，$d$ 为真共同指标的奇约数，$X^{.10}\le d\le X^{.4}$，只用 [SPLIT (3)](SPLIT.md)。不再要求 (3910) 的 $Q$ 下限。用 [SOFTMOMENT (2755)](SOFTMOMENT.md) 的 $M/d$ 去重，结合 §8 截断。按 [ZEROFRONT §2](ZEROFRONT.md) 的约数区间观察剩下的形状。下面的常数、越过四次根的区间及同时适用于两个目标的 (3943) 版本单独证明，不取这两篇的旧付款。

以下新增量只在 (3912) 且 $j\ge2^{8192}$ 时非零。每个允许的约数 $d\mid C,\ X^{.10}\le d\le X^{.4}$ 令
$$
 \begin{split}
 t&=\frac{\ln d}V,\qquad \lambda(t)=\min(2t,.5-t),\qquad
        n_d=\left\lceil\frac{\lambda(t)V}{H-2\ln H-6}\right\rceil,\\
 U_p(d)&=\frac{\min(d^2,\sqrt X/d)}
                     {2^{84} j^3\min(K,2^{n_d})}.
 \end{split}                                                      \tag{3953}
$$
记 $\mathcal E_{\rm sq}$ 为 $c\le.2699$ 且 $C$ 含某个 $s^2$ 的颗，$s>X^{.095}$ 为素数。另取 §9.3 的集合 $\mathcal E_{\rm mid}$。在 (3943) 的**同一个正部内**把 $J_p$ 换成 $J_p+J_{9,p}$，其中
$$
 \boxed{\qquad
   J_{9,p}=\sum_{d\ {\rm 允许}} U_p(d)+
                 C\,\mathbf1_{\mathcal E_{\rm sq}\cup\mathcal E_{\rm mid}},
   \qquad 5\sum_p\frac{KJ_{9,p}}M<2^{-70} .
 \qquad}                                                          \tag{3954}
$$
只要 $J_{9,p}\ge C$，零型即可去掉，若再有 (3949) 可整颗去掉。下面同时说明任意 $K$ 留下的两种情况以及 $K\le 2V^{.694}$ 时对大合数余因子的进一步处理。

### 9.1 截断到 $M/d$ 和平方因子

同一窗内满足 $d\mid C$ 的惰性素数个数记 $N_d$。此处 $d$ 必为奇数。由两族 $(d,d,d)$ 的 GRH，按 §2.4 的 (3) 首支，因 $\ln(60d^3)\le1.21 V$，
$$
      N_d\le \frac{X}{V d^2\varphi(d)}+8\sqrt X
           \le \frac{32H X}{V d^3}+8\sqrt X .
$$
第二步 $J_0(d)\le32H$ 用 (3938) 的首段证明，那里只需 $d\le2X$。这里没有把 $N_d$ 解释为共同指标恰好等于 $d$。

固定 $d$，$D\mid M/d$，$K\le 2^{\omega(M/d)}$，且 $M/d<X/d$ 互异。照 (3944)–(3945)，$n_d\ge.1V/H$，额外的尾和在除以 $2^{n_d}$ 以前至多
$$
      2(X/d)e^{-\lambda(t)V}=2\max(X/d^3,\sqrt X).
$$
由于 $32H<V$，得到
$$
 \sum_{p:\ j,\ d\mid C}\frac{K}{\min(K,2^{n_d})}
      \le 9(\sqrt X+X/d^3).
$$
乘 $\min(d^2,\sqrt X/d)$ 后至多 $18X/d$。对允许的 $d$ 取和，$\sum_{d\le X^{.4}}1/d<j$，(3954) 第一笔费用小于 $180\cdot2^{-84}\sum_{j\ge2^{8192}}j^{-2}<2^{-76}$。

本节另有一个便于使用的粗界 $K<X^{.0002}$。确实 $b=\omega(D)$ 时 $D\ge b!$，若 $b\ge V/H$，有 $b(H-\ln H-1)\le V$。用 $H>.69\cdot8191$ 即够。若 $b<V/H$ 直接成立。在 $\mathcal E_{\rm sq}$ 取 $d=s^2$，则 $.19<t\le .2699$，上面的 $N_d\le9\sqrt X$，而 $s\le X^{.135}$。因此本窗该笔费用小于 $90 X^{.0002+.2699+.135-.5}$，从本节起点用几何和小于 $2^{-100}$。

### 9.2 任意 $K$ 的剩余形状

令 $\phi$ 如 §8.4，另记
$$
 \beta=\frac{c+(85+3\lg j)/j}{1-\phi},\qquad
       g_*=\frac12-\frac{3\beta}{2}.
$$
此处 $\beta$ 仅在本节使用，和 REPORT 的 $\beta(j)$ 不同。对每个允许的 $d$，
$$
   U_p(d)\ge X^{(1-\phi)\lambda(t)-(85+3\lg j)/j},
   \qquad \frac\beta2\le t\le \frac12-\beta
              \quad\Longrightarrow\quad U_p(d)\ge C.             \tag{3955}
$$
当 $.21\le c\le .2699$，有 $\beta<.27$。故 (3955) 指定的区间完全在允许范围内。若 $J_{9,p}<C$，则 $c+\beta>1/2$，且只能是以下两种之一。
$$
 \boxed{\begin{array}{ll}
 C=n\ell,&
   \ell=P^+(C)>X^{1/2-\beta},\qquad n<X^{c+\beta-1/2},\\[2pt]
 C=a\ell_1\ell_2,&
   X^{g_*}<\ell_2<\ell_1,\qquad a\ell_1<X^{\beta/2},\qquad
                         a\ell_1/\ell_2<X^{\beta-c}.
 \end{array}}                                                     \tag{3956}
$$
$\ell,\ell_1,\ell_2$ 是素数。这里 $n,a$ 只是分解中的正整数。证明时先取 $d=C$，由 $c>\beta/2$ 及禁区得 $c>1/2-\beta$。若有素因子跨过整个禁区，就得到第一行。否则全部素因子的指数都低于 $\beta/2$。任何从 1 或一颗素因子开始、每次乘以指数不超过 $g_*$ 的另一个因子的过程，都不能越过宽为 $g_*$ 的禁区。因而指数 $>g_*$ 的因子至少两个，任意两个的指数和 $>2g_*>\beta/2$，于是该和 $>1/2-\beta$。三个这样的因子会给 $c>3(1/2-\beta)/2>.2699$，不可能。也不能重复同一颗，因为 $g_*>.095$，已付 $\mathcal E_{\rm sq}$。余下因子之积为 $a$，上面的禁区给出 $a\ell_1<X^{\beta/2}$。平方除以 $C$ 得末式。

例如 $c\le.250000001$ 时，从 $j=2^{8192},2^{16384},2^{32768},2^{65536}$ 起，$c+\beta-1/2$ 和 $\beta-c$ 的共同上界分别为 $.000031,.000016,.000008,.000004$。更宽的一例是 $c\le.2539,\ P^-(C)>C^{1/32}$ 且 $\Omega(C)\ge3$。第一个分支须有 $n\ge C^{1/32}$，但 $31c/32+\beta<.5$。第二个分支须有 $a\ge C^{1/32}$，但 $\beta-c<.000032<c/32$。因此该例也可在任意 $K$ 下去掉零型。以上小数同 §8.4 用 $\phi$ 的有理上界核验。

### 9.3 允许所有 top 的合数范围

写 $\ell=P^+(C),\ n=C/\ell$，取 $u$ 为使 $C\le B_u=X^{1/4}V^{.01}2^u$ 的最小非负整数。取以下两行的并集为 $\mathcal E_{\rm mid}$。第一行对 $C$ 无附加限制，第二行要求 $P^-(C)>C^{1/32}$。
$$
 \boxed{\begin{gathered}
 W=V^{.14}\quad\text{或}\quad W=V^{.28}\ \text{且}\ P^-(C)>C^{1/32},\\
 B=X^{1/4}\exp(W),\qquad X^{1/4}/V\le C\le B,\qquad
 K\le 2V^{.694},\qquad
               n\ge V^{.74}4^u(1+u)^2 .
 \end{gathered}}                                                  \tag{3957}
$$
$K$ 的条件包含 $\Omega(r)\le H$。当 $X^{1/4}/V\le C\le X^{1/4}V^{.01}$ 且 $K\le2V^{.694}$，只要 $n\ge V^{.74}$ 即够。与 §8.5 合用时，在该 $C$ 上端内、$\Omega(r)\le H$ 时仍须支付的零型必有 $n<V^{.74}$。由于 $n\le V^4$，可进一步用 §8.5 第一列和 (3910)，从而只剩
$$
     C=n\ell>X^{1/4}/V^{.36},\quad n<V^{.74},\qquad
                     Q<X^{1/4}/V^{.10}
$$
（仅指 (3912) 且 $j\ge2^{8192}$）。这里没有把缺漏的大素因子情形称为已证。

**约数分类。** 分开证明 (3957) 的两行，$T=e^{2W}V^3,\ Z=X^{1/8}/\sqrt V$。每颗均有一个 $d\mid C$ 属于
$$
 \begin{array}{lll}
 {\rm I}&d=\ell\ge\sqrt C,& d\le X^{1/4}V^{-.73}2^{-u}(1+u)^{-2},\\
 {\rm II}&\sqrt C\,V\le d\le C/T,&\\
 {\rm III}& \sqrt C<d\le\sqrt C VT,\quad
     d=a s,&s\ {\rm prime},\quad s\ge\sqrt C/(VT),\quad a\le(VT)^2 .
 \end{array}                                                      \tag{3958}
$$
确实 $\ell\ge\sqrt C$ 给 I。若 $\ell<\sqrt C$ 且全部因子至多 $\sqrt C/(VT)$，逐因子相乘，第一次达到 $\sqrt C V$ 即得 II。否则 $\sqrt C/(VT)<\ell<\sqrt C$，$n\le\sqrt C VT$。若 $n$ 有素因子 $s\ge\sqrt C/(VT)$，取 $d=n$ 得 III。其余情形从 $\ell$ 开始，逐次乘入 $n$ 的素因子得到 II。III 的选择必有 $a>1$，因为 $n>\sqrt C>\ell$。故第二行的粗糙条件排除了 III，由 $(VT)^2=e^{4W}V^8\le e^{5W}<C^{1/32}$。

所有这些 $d\ge Z>X^{.1}$，III 的素数 $s\ge X^{.1}$。II 和 III 都有 $d\le B/T=\sqrt X/(BV^3)$，对 III 只需 $\sqrt B VT\le B/T$。这些比较以及后文的 $H\le V^{.005}$ 均可先用 $H>.69\cdot8191$，$8H\le V^{.14}$，$V^{.28}<.0001V$。在第二行，只要 $C$ 是合数，余因子条件自动成立，因为 $4^u\le4e^{2W},\ 1+u\le 3W$，$V^{.74}4^u(1+u)^2<e^{5W}$。

### 9.4 同时支付全部搭档的计数

费用逐颗至多 $20 V^{.694} C/X$。按 (3958) 对每个 $d$ 一次使用 §9.1 的 $N_d$，不再乘以 $C/d$ 的可能值数。为求主项，在区间 $A\le d<2A$ 内先计算 $d=a s,\ s$ 素且 $s\ge X^{.1}$ 的可能总数。固定 $a$，非空必有 $A/a\ge X^{.1}/2$，用 §2.3 的二项式系数比较，至多 $80 A/(aV)$ 颗。故 I 和 III 最多 $2^9 A W/V$ 个，因 $\sum_{a\le e^{5W}}1/a\le 6W$。第二行只有 I，改成 $2^9 A/V$ 个。按 $A=2^i Z,\ i\ge0$ 加总，
$$
  \sum_{i\ge0}\min(1,B/(4^i Z^2))\le 2+\frac{W+H}{\ln4}\le3W .
$$
故 I 和 III 中 $\sum_d\min(B,d^2)/d^3$ 至多 $2^{11}W^2/V$ 或 $2^{11}W/V$，两者均不超过 $2^{11}V^{.28}/V$。II 从 $A=2^i ZV$ 起用所有整数，$\sum_d\min(B,d^2/V^2)/d^3\le 6W/V^2$。这三种上界足以乘上 $N_d$ 的主项。

对 $8\sqrt X$ 的误差，II、III 合起来至多用 $B/T$ 个 $d$，各处用 $C\le B$。I 按 $u$ 分组，用 $C\le B_u$；写 $D_u$ 为 (3958) 第一行的 $d$ 上端。按从 $D_u$ 起递减的二倍段数素数，至多 $128D_u/V$ 颗。端点可闭，$A$ 至 $2A$ 内计素数时至多另加 $\lceil A\rceil$ 这一个点，仍在 $4A/\ln A$ 以内。于是 $\sum_u128B_u D_u/V\le256\sqrt X V^{-1-.72}$。两笔相加，对每行、每窗总费用至多
$$
 \begin{split}
   &640H V^{.694-1}(2^{11}V^{-.72}+6W/V^2)
            +160 V^{.694}(V^{-3}+256 V^{-1-.72})\\
   &\hspace{22mm}<2^{23}V^{-1-.021}.                               \tag{3959}
 \end{split}
$$
从 $J=2^{8192}$ 起求和，$\sum_{j\ge J} V^{-1-.021}\le 4 (J-1)^{-.021}/.021$，两行合计小于 $2^{-130}$。连同 §9.1 的两个界得到 (3954)。这次减款用同一个 $5K/M$，既适用于零型也适用于非零型。非零型若超过一次减款，仍要支付 (3943) 中的剩余正部。

## 10. 余下两颗相近素因子时，保留整个小素数方向

### 10.1 有效范围与使用的零点

在 §1 原假设、原 schedule 和同一个首次越线检验上，仍限 $j\ge2^{8192}$。写
$$
       W=V^{.90},\qquad B_-=X^{1/4}e^{-W},\qquad B_+=X^{1/4}e^W .
$$
这里 $W$ 与 §9.3 的参数分开。§10.4 末段还允许从一开始就改用更大的 $W=2^{-580}V/H^{17}$，两种证明择一。作完 (3943)、(3954) 后，只在如下两种情形把 $\widetilde F_0$ 另置为 0，$\widetilde F_1$ 不动。

* $X^{.24}\le C<B_-$，存在奇数 $u\mid C$ 使 $\sqrt C\le u\le X^{.126}$。
* $B_-\le C\le B_+$，且 $C=a\ell_1\ell_2$，$a\le X^{.001}$，$\ell_1\ge\ell_2$ 为素数，$u=a\ell_1\le X^{.126}$。

记上述并集为 $\mathcal E_{10}$。新增的实际内积小于 $2^{-100}$。连同前文付款，得到对任意 $K,q$ 均有效的必要条件
$$
 \boxed{\begin{gathered}
  X^{.21}\le C\le B_+\quad\text{且零型仍有剩余}\\
   {}\Longrightarrow\
       C=n\ell,\quad \ell=P^+(C)> X^{.5-\beta},\qquad
           n<X^{c+\beta-.5}<X^{.000031}.
 \end{gathered}}                                                   \tag{3960}
$$
这里 $\beta$ 用 (3955) 前的式子。因此在这段内，若 $C$ 为合数、$P^-(C)>C^{1/32}$，零型全可去掉。若再有 $k\le X^{.3749}$ 则**整颗**去掉，特别包括 $h=g$。仍然没有去掉第一行分解中 $n=1$ 的全部情况。

**与前文材料及勘误的关系。** [ZEROFRONT §§3–4](ZEROFRONT.md) 把类似的第二种分解付到 $X^{1/4+w_j}$，使用的起点为 $j\ge2^{1000000}$。这里采用单一截点 $y=\exp(V^{.9955})$，使历史中大于 $y$ 的增幅可按八分之一子集计算。目标是将起点提前。$V^{.90}$ 与 $w_j V$ 不作全程大小比较。只用 [ANGLEMEAN §§2.2、3.1](ANGLEMEAN.md) 的方向投影、子群及平方筛计算，不套用那一篇的 $R_h,Y,y_0,K_A$ 或它的任何合账。逐次调用如下，参数均为正奇整数。

* §10.2 的固定 $u$ 及 $w\le X^{.112}$，用两族 $(u w,u,u)$ 的 [SPLIT (3)](SPLIT.md)。
* §10.3 用两族 $(u E b[i,l],v,v)$，$v\mid u E$，其中 $E\le X^{.004}$，$b\le X^{.112}$，$i,l\le y$ 为奇平方自由数。通过 [SUBFIELD (253)、§2](SUBFIELD.md) 只在这种支撑上取混合根，用 [ATOMS (201)](ATOMS.md) 第一行的三角权。该行从 SPLIT (7)–(8) 直接以 $\min(.701,5.95/(1/4+\gamma^2))$ 控制 Mellin 变换。其零点系数是 $(5.95+8.75\cdot.701)/6<2.02$，没有使用 [CORRECTION](CORRECTION.md) 中撤回的 LOGSPLIT (1149) 或 (1144)、(1219) 的旧误差数值。
* §10.4 另在固定真 $C$ 时沿用 §2.4 两族 $(C,C,C)$。

### 10.2 一个角度和以及小素数部分太大的例外

按 ANGLEMEAN §1，在固定面板历史上，$P_p$ 表示对**目标零**的单颗命中比例取平均，到期轮 $q$ 用 Haar，以前用原历史。即使该颗未被面板选中，仍在原历史外补齐所需的独立 Haar 块及高位，从而各个有限和都可用同一概率空间。没有把历史按新的目标重算。固定 $X^{.12}\le u\le X^{.126}$ 的奇整数，写
$$
 \boxed{\qquad A_u=\frac X{V u^2\varphi(u)},\qquad
   \sum_{\substack{X<p<2X,\ p\ {\rm inert}\\u\mid C_p}}
                      D_p P_p\le2^{122} V^{.0675} A_u .\qquad}     \tag{3961}
$$
这里**不要求 $C_p\le B_+$**，也不要求 $u$ 为素数。先准备两个初等估计。

给 $m\le X^{.88}$，取其素因子的任一子集 $\mathcal B$，$h_*=|\mathcal B|$。下式 $b$ 只过平方自由正整数，$b=1$ 也取。
$$
 2^{h_*}\le 2^{25}\sum_{\substack{b\le X^{.112}\\s\mid b\Rightarrow s\in\mathcal B}}
                                      14^{\omega(b)},\qquad
 4^{h_*}\le 2^{29}\sum_{\substack{b\le X^{.112}\\s\mid b\Rightarrow s\in\mathcal B}}
                                    4096^{\omega(b)} .             \tag{3962}
$$
条件中的 $s$ 只取素数。证明时取 $k_*=\lfloor h_*/8\rfloor$。$k_*=0$ 时用 $b=1$。否则从 $\mathcal B$ 等概率取 $k_*$ 元子集，乘积的对数期望至多 $.88V/8=.11V$。故至少 $1/56>1/64$ 的子集满足上限。又有
$$
 \binom{h_*}{k_*}\ge
 \frac1{h_*+1}\left(\frac{h_*}{k_*}\right)^{k_*}
         \left(\frac{h_*}{h_*-k_*}\right)^{h_*-k_*}
       \ge\frac{20^{k_*}}{h_*+1}.
$$
首式取参数 $k_*/h_*$ 的二项分布，其第 $k_*$ 项由相邻比为最大。第二式用 $8(8/7)^7>20$ 和 $(1+1/x)^x$ 递增。对两条式子分别置 $(z,L)=(2,14),(4,4096)$，左边除以不带常数的和至多
$$
    64\cdot8\, z^7 (k_*+1)\left(\frac{z^8}{20L}\right)^{k_*}
         \le \frac{512 z^7}{(1-z^8/(20L))^2}.
$$
这就给 (3962) 的两个常数。

现在只对 $u\mid C$ 取 $m=M/u<X^{.88}$，本节不再用 $m$ 表示 (3912) 的窗号。给奇数 $w\le X^{.112}$，同时满足 $w\mid m$ 的颗数至多 $2 A_u/\varphi(w)$。由两族 $(uw,u,u)$ 的 GRH 在 SPLIT (3) 用 $d_*=u^2\varphi(uw)\le X^{.49}$，其中次数主项按 $\varphi(uw)\ge\varphi(u)\varphi(w)$ 得到，误差不超过 $8\sqrt X\le X^{.51}/V$。取 $w=b$，(3962) 第二式对 $m$ 全部互异素因子使用。由 §8.2 的素数倒数和及 $\sum_{n\ge2}1/(n(n-1))=1$，有 $\sum_{s\le X,\ s\ {\rm prime}}1/(s-1)\le4H+1\le5H$，故
$$
 \sum_{p:\ j,\ u\mid C} 4^{\omega(m)}
       \le 2^{30} \exp(20480 H) A_u .
$$

取 $y=\exp(V^{.9955})$，$E=\prod_{s\mid m,\,s\le y}s^{v_s(m)}$，始终按整个素数幂取。若 $E>X^{.004}$，则 $m$ 有约数 $w$ 满足 $P^+(w)\le y,\ X^{.003}<w\le X^{.004}$，因为 $y<X^{.001}$，逐因子乘入即可。写 $\sigma=1/\ln y\le1/4$，在 $1/\varphi(w)$ 上插入 $(w/X^{.003})^\sigma$，得到
$$
 \sum_w\frac1{\varphi(w)}
  \le e^{-.003 V^{.0045}}
       \prod_{3\le s\le y}
        \left(1+\frac{s^\sigma}{(s-1)(1-s^{\sigma-1})}\right)
  \le \exp(30H-.003 V^{.0045}).
$$
乘积只过素数，用 $s^\sigma<3,\ s^{\sigma-1}<1/2$。单颗 $DP_p\le I(D)\le2^{\omega(m)}$。对上述筛出的例外与 $4^{\omega(m)}$ 表作 Cauchy，
$$
 \boxed{\quad
   \sum_{\substack{p:\ j,\ u\mid C\\ E>X^{.004}}} D P_p
       \le 2^{16}\exp\!\left(\frac{20510H-.003 V^{.0045}}2\right) A_u
       < A_u .\quad}                                                \tag{3963}
$$
在 $j=2^{8192}$ 用 $H\le8192,\ V^{.0045}>2^{36}$ 验证，随后由 $V^{.0045}/H$ 递增。以上的 $4^{\omega(m)}$ 界保留全部位置，后面还会使用。

### 10.3 固定小素数方向，再对其余素数取子集

现取 $E\le X^{.004}$，$\mathcal B$ 为 $m$ 中所有 $>y$ 的互异素因子。按 ANGLEMEAN §2.2，在模 $p$ 的平方群中写 $9,25$ 的指数为 $\lambda,\lambda'$，都被 $u$ 整除。置
$$
       \mathbf v=(\lambda/u,\lambda'/u)\bmod E,\qquad
       F=\operatorname{ord}(\mathbf v)\quad\text{在加法群 }(\mathbb Z/E)^2.
$$
$F$ 是 $D$ 的全部 $\le y$ 的素数幂之积。低位坐标换为 $x=2x_0+c_1,\ x'=-(2y_0+c_2)$。以 $\nu_0$ 表示全历史最终分布，$\nu_F$ 表示仅用 $P^+(F)$ 以前历史、再补 Haar 的分布，$F=1$ 时后者任取 Haar。由该文 (480) 的投影计算得
$$
 D P_p\le 2^{|\mathcal B|}\sum_{\nu=\nu_0,\nu_F}
         F\int\mathbf1_{\mathbf v\cdot(x,x')=0\bmod E}\,d\nu.       \tag{3964}
$$
若 $q>y$，初段用 $\nu_0$ 的边际，余下每个所需素数块至多付一次密度增幅 2，$q$ 自身为 Haar。若 $q\le y$，则 $F=D$，直接用 $\nu_F$。命中线只取必要条件，不必反推符号。整组只需这两份按 $F$ 确定的测度，不以每个 $p$ 的方向另选历史。

将 (3962) 第一式用于 (3964) 的系数。每个得到的 $b$ 满足 $b\mid m,\ b\le X^{.112},\ P^-(b)>y$（$b=1$ 时视为真），令 $w=Eb$。下面固定 $E,b,F,x,x'$，并把 $\mathbf v$ 限制到
$$
   B_{F,x,x'}=\{v\in(\mathbb Z/E)^2:Fv=0,\ v\cdot(x,x')=0\}.
$$
由 ANGLEMEAN (481) 有 $|B_{F,x,x'}|=F\cdot(F,x,x')$，其中 $(F,x,x')$ 表示三者的 gcd，且 $\int(F,x,x')\,d\nu\le\prod_{s\mid F}(1+2/s)$。后式来自 $\gcd$ 的 $\varphi$ 展开，每个除数 $l\mid F$ 都有 $\nu(l\mid x,\ l\mid x')\le2^{\omega(l)}/l^2$，只用了同一历史的 D-CRIT (4)。

所计素数满足 $uw\mid M$，$M/(uw)$ 没有 $\le y$ 的奇素因子。对固定的 $E,b,F,x,x'$，允许把 $\mathbf v$ 的阶等于 $F$ 放宽到整除 $F$。按 ANGLEMEAN (482)–(483) 的筛，人数至多
$$
 \boxed{\quad
       \frac{2.2 X F\cdot(F,x,x')}{V\ln y\,\varphi(uw)u^2 E^2}
                              +16\sqrt X\,y^2 .\quad}              \tag{3965}
$$
这里不要求该文 (479) 取到的第一个 $h$，也不要求本处的 $w$ 满足它的 $Y$。为核对这一点，逐项给出该切片在本处的条件。

* 固定附加整除 $[i,l]\mid M/(uw)$，令 $m_0=uw[i,l],\ t_0=uE$，子群取 $(uB_{F,x,x'})^\perp\subset(\mathbb Z/t_0)^2$。因为 $uE\mid m_0$ 且 $m_0\le X^{.126+.004+.112}y^2<X$，可用 SUBFIELD §2 扩展的 ATOMS (201) 第一行，调用的 GRH 是两族 $(m_0,v,v),\ v\mid t_0$。次数 $d_*=\varphi(m_0)(uE)^2/|B_{F,x,x'}|$。平方群指数到乘法群指数只差单位倍和因子 2，在奇模数上不改变该子群条件。
* 在 $X$ 和 $2X$ 上各用一次三角权 $\psi$，两权之和在本窗为 1。未筛的 $\ln p$ 加权主项合为 $3X/(4\ln(2)d_*)$，误差至多 $16 V\sqrt X$，由 $d_*\le X^3,\ c_*\le15$ 及 $(1+\sqrt2)(2.02(3+\ln(30)/V)+.70/V)<16$。这里先对整个平方筛用同一份非负平滑权。
* 令 $g(k)=\varphi(uw)/\varphi(uwk)$，在奇平方自由数上乘性，$\frac1s\le g(s)\le\frac1{s-1}$，包括 $s\mid uw$。对全部不超过 $y$ 的奇平方自由 $i,l$，用 ANGLEMEAN §3.1 的平方恒等式，权绝对值至多 1，主项乘数 $1/G$ 中 $G\ge\sum_{i\le y,\ i\ {\rm odd}}1/i\ge(\ln y)/2$。把误差按至多 $y^2$ 个有序对放大，最后才除以 $V$。因 $3/(2\ln2)<2.2$，得到 (3965)。没有对带负号的筛项单独引用分裂上界。

设 $B_*(z)=\prod_{s\mid z}(1+5/s)$，只乘素数。先在 (3965) 乘 $F$ 后积分，累加两个测度和 $F\mid E$。用 $\sum_{F\mid E}(F/E)^2<2$ 及 $(1+2/s)/(1-1/s)\le1+5/s$，主项至多 $9 A_u B_*(w)/(w\ln y)$。误差至多 $32\sqrt X\, y^2 E B_*(w)$，因 $\sum_{F\mid E}F\le E B_*(E)$。注意
$$
  u^2\varphi(u) E w\, y^2 V\ln y
       \le X^{.378+.008+.112} y^2 V^2\le\sqrt X .
$$
内含 $E^2 b$，没有把较大的 $b$ 放在平方内。末步用 $V^{-.0045}<2^{-36}$ 和 $H/V<.0001$。故 (3965) 对这组的合计至多 $41 A_u B_*(w)/(w\ln y)$。

最后汇总 $E,b$。展开 $B_*$ 可得 $\sum_{E\le X^{.004}} B_*(E)/E\le e^5 V$，因为互异素数乘积展开后额外因子至多 $\prod_s(1+5/s^2)<e^5$。再用
$$
 \sum_{y<s\le X}\frac{1+5/s}{s}\le 4+.0045H ,
$$
该和只取素数。确实 $\sum_{s\le X}1/s\le\ln(1+V)+2$，由 §8.2 的 $\sigma=1+1/V$ 和 §2.1 的 $\sum_{s\le X}\ln s/s\le2\ln X$ 补回差值。§2.1 又有 $\sum_{s\le y}1/s\ge\ln\ln y-1$。最后 $\ln(1+1/V)+5\sum_{n>y}n^{-2}<1$。因此对平方自由的 $b$，
$$
   \sum_b 14^{\omega(b)} B_*(b)/b\le e^{56} V^{.063}.
$$
这两项、(3962)、(3963) 合在一起给
$$
  \sum_{p:\ j,\ u\mid C} D P_p
    \le \left(1+2^{25}\cdot41e^{61} V^{.063+.0045}\right) A_u
    \le 2^{122} V^{.0675} A_u .                                    \tag{3966}
$$
由此证得 (3961)。没有把这个零型的投影估计用于任意非零目标。

### 10.4 只从实际的零型槽扣除

先算 $\mathcal E_{10}$ 第一类。每个固定真 $C$ 按 §2.4 用两族 $(C,C,C)$ 的 GRH，故 $\sum C/X\le8e^{-2W}$。这里仅在 $C<B_-$ 上求和。另由 $C\le u^2$ 及 §10.2 的 $4^{\omega(m)}$ 估计，$K^2\le4^{\omega(m)}$，有
$$
 \sum \frac{C K^2}X
   \le 2^{30}\exp(20480 H)
       \sum_{X^{.12}\le u\le X^{.126}}\frac1{V\varphi(u)}
   \le 2^{35}H\exp(20480 H).
$$
最后一步用 $u/\varphi(u)\le32H$，和式放宽到该范围内所有整数。相乘后开根，再用 $M\ge X/2$，得本窗
$$
   5\sum \frac{K C}M
       \le 10\big(8e^{-2W}2^{35}H\exp(20480 H)\big)^{1/2}
       \le V^{-4}.                                                 \tag{3967}
$$
末步 $W=V^{.90}> 2^{20}H$，取起点后对 $V^{.90}/H$ 单调比较。允许同颗在第二个估计中参加多个 $u$，第一个估计仍对每颗只计一次 $C$。

第二类使用 (3961)。固定 $a$ 写
$$
       U=\sqrt{B_-/a},\qquad T=\sqrt{B_+/a}.
$$
有 $\ell_1\ge U\ge X^{.12}$，$C/u^2\le a^{-1}\min(1,T^2/\ell_1^2)$，且 $\varphi(u)\ge(\ell_1-1)\varphi(a)$。按 $p$ 的实际零型，内积至多 $5\sum\kappa_q P_p\le(40/3)\sum (C/X) D P_p$。先在合格的 $u=a\ell_1$ 使用 (3961)，不再枚举 $\ell_2$，之后才把素数上端放宽。结果为
$$
 \begin{split}
 5\sum\kappa_q P_p
  &\le\frac{40}{3}\,2^{122} V^{.0675-1}
       \sum_{a\le X^{.001}}\frac1{a\varphi(a)}
       \sum_{\ell_1\ge U}
          \frac{\min(1,T^2/\ell_1^2)}{\ell_1-1}\\
  &\le 2^{138}V^{-1-.0325}.
 \end{split}                                                       \tag{3968}
$$
确实按 (3958) 后的计素数比较，在 $2^i U$ 起的二倍段有 $\sum_{\ell_1}1/(\ell_1-1)\le160/V$，乘上权后所有段合计不超过 $640W/V$，因 $T/U=e^W$。外部 $\sum_{a\ge1}1/(a\varphi(a))<4$，用 §2.3 的 $J_0(a)$ 展开、$\sum_{a\ge1}1/a^2<2$ 两次即可。于是 $2^{138}$ 足够。总和从 $j=2^{8192}$ 起按 (3959) 后的积分方法，以 $4(2^{8192}-1)^{-.0325}/.0325$ 界住 $\sum V^{-1-.0325}$，再加 (3967) 的和小于 $2^{-100}$。

**把 $W$ 增大到 $2^{-580}V/H^{17}$。** 同一证明还可在每窗取 $R_y=2^{23}H,\ y=\exp(V/R_y)$，并从 §10.1 开始使用这个较大的 $W$。从 $j=2^{8192}$ 起有
$$
      2^{35}<R_y\le V^{.0045},\qquad
      V^{.90}< 2^{-580}V/H^{17}<10^{-9}V .
$$
确实在起点 $H\le8192$，$23+13<.0045\cdot8191$，$580+17\cdot13<.10\cdot8191$，之后比较 $V^{.0045}/H$ 和 $V^{.10}/H^{17}$ 的对数导数。因 $B_+<X^{.250000001}$，$U\ge X^{.12}$，(3967) 原样成立。其余改变逐项如下。

* §10.2 中 $y<X^{.001}$ 仍成立。(3963) 中将 $V^{.0045}$ 换成 $R_y$，因 $.003\cdot 2^{23}>20510+32$，右边仍小于 $A_u$。
* §10.3 仅将两族 $(uEb[i,l],v,v)$ 的筛范围相应取为 $i,l\le y$。合并 (3965) 的余项时 $y^2<X^{2/2^{35}}$ 仍足够。素数和改为 $\le4+\ln R_y$，故 (3966) 以 $2^{122}R_y^{15} A_u$ 为界，$14$ 次幂来自 $b$，另一次来自 $V/\ln y$。
* (3968) 每窗变为 $2^{138}R_y^{15}W/V^2=2^{-97}/(VH^2)$。和式由 (3935) 的积分、从 $2^{8192}-1$ 起计算，$\sum_{j\ge2^{8192}}1/(VH^2)\le1/(\ln2\cdot\ln((2^{8192}-1)\ln2))<2^{-11}$。与 (3967) 加在一起仍小于 $2^{-100}$。

两种 $W$ 分别指定完整的 $\mathcal E_{10}$，不用对同一颗分两次扣款。

**合并。** 本节先把 $\mathcal E_{10}$ 中的实际零型在同一检验函数上付清。其余实际类型仍按 §§1–9，特别是 $10000P^2\le M$ 的非零型仍可用 (3948)。若 $J_p+J_{9,p}$ 已够，就不必再走 (3968)。因此在 (3912) 内对 (3750) 或 (3900) 使用的最终逐颗式可取
$$
 \boxed{\quad
  \frac{5K}M\left[\max\{\mathbf1_{p\notin\mathcal E_{10}}\widetilde F_0,
                          \widetilde F_1\}
                       -L_j(C)-J_p-J_{9,p}\right]_+ .
 \quad}                                                            \tag{3969}
$$
(3912) 外完全不变。在 [REPORT §3.1.3](REPORT.md) 的 (4100) 中，若按 (3943) 记 $F_i^\#=\widetilde F_i$，则只需把零型乘上述指示函数、在同一正部中多减一次 $J_{9,p}$。检验内积新支出合计
$2\cdot2^{-64}+2^{-75}+2^{-63}+2^{-70}+2^{-100}<2^{-60}$，仍在 (3937) 以内。这是对旧条件所需算术输入的减弱，不是对旧算术和的反向估计。

最后核对 (3960)。$B_+<X^{.250000001}$。当 $c<.24$ 时 (3951) 已足够。其余情况下如 (3956) 第二行发生，有 $a<X^{.000031}$ 且 $\sqrt C\le a\ell_1<X^{\beta/2}<X^{.126}$，恰好落入 $\mathcal E_{10}$，故只剩第一行。若 $P^-(C)>C^{1/32}$ 且 $C$ 为合数，第一行不可能。对非零型，$c\le.250000001$ 时由 (3950) 得 $J_p/C\ge X^{-.000032}$。若 $k\le X^{.3749}$，则 $2.1(k^2/D)^{1/3}\le 2.1(2X^{.7498+.250000001-1})^{1/3}<X^{-.000032}$，故该整颗结论也成立。

### 10.5 第 9、10 节的校验和重放

仍用 §7 的一行重放命令和[同一收据](code/receipts/commonpair.txt)。[程序](code/commonpair.py) 以整数和有理数核 (3956) 的四个上界、(3959) 的级数、(3962) 中两种权、(3963) 的起点、(3965) 的零点系数和筛余项、(3966)–(3969) 的合账常数。另作以下缩尺检查。

1. 对 $3\le C<2^{14}$ 的每个奇数取 $(100c,100\beta)=(23,24),(24,25),(24,27),(25,26),(26,27)$，以 $X=C^{1/c}$ 检验 (3955) 的区间及 (3956) 的分类。34,445 例落入中段，5,801 例有一个跨过禁区的素因子，90 例有大素数平方，619 例落入第二行。另取 $(V,T)=(1,2),(2,4),(3,5)$ 并要求 $C\ge(VT)^2$，只查 (3958) 的约数选择，三类依次有 19,826、2,155、2,449 例。
2. 令 $m$ 用前 $h_*$ 个奇素数，$0\le h_*\le33$，幂次全为 1 或依次循环取 $1,2,3,4,5$。因为 $.112/.88=7/55$，在这 68 例都用 $b^{55}\le m^7$ 核 (3962) 的子集数下界，保留 171,201 个子集。另取九个 $uw$、五个 $y$，核 45 份 (3965) 用的平方权、主项恒等式和 $G$ 的下界。
3. 取 $F=1,3,5,7,9,11,15,21,25,27$，$E=F,3F$，共 20 组，在 4,612 个模 $F$ 坐标上逐个核 $|B_{F,x,x'}|$。每个素数幂块按坐标的字典序使前半部分相对 Haar 的密度为 2，中间点为 1，后半部分为 0，取各块乘积核 $\gcd$ 的积分上界。
4. 对 §7 的 6,155 颗真素数，逐个取 $u\mid C$ 与 $y=3,7,29$，共 19,794 个投影。核 $F=E/(E,C/u)$ 正是 $D$ 的小素数部分，$m/E$ 除尽这些素数。$F\le21$ 的 15,850 例还直接数模 $F$ 的 $(i,l)$ 满足 $9^{(m/E)i}=25^{(m/E)l}\bmod p$，每例恰有 $F$ 个点。

这些小例分别检验各步骤的代数与计数。所取数值不代表真实远端的 $(c,\beta,V,T,y)$ 同时满足假设。尤其没有用有限表检查 GRH 或剩余零型总价。
