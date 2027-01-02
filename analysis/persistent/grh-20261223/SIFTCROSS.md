# 中段首层方向与两端素性合用的条件平均

限于 parity 10 和 (4900) 的中段。**不假定任何方向等分布。** 在 (4946) 的同一已付份额上，用 (5726) 的 D 行，$K=4096$ 的平方价至多
$$
 .009944634154406366 + \mathcal L .
$$
$\mathcal L$ 只读真实活跃者的首层方向及至多四个素数赋值的条件平均。其中至多三个大于 $2^{4280/427}$，至多两个大于 $2^{6840/427}$，至多一个大于 $2^{19}$，全部小于 $2^{22}$。另有只读至多三个赋值的 $K=1024$ 行。在四组共用同一单位范数的 (5775) 中，$K=4096$ 也有只读三个赋值的选择。同一真实内表上，(5733) 直接替换 (5315) 的带符号费用。**尚未**在全表上界住这些低阶平均。这里“阶”只指条件平均的坐标数，与乘法阶分开使用。

## 1. 首层方向中保留共同的 3 与实际 top（P-GRH-93、98 续，PROVED）

基线 746e4ff051208df29c8ecaf2069cc1875ced14c8。本篇证明有限表的比较，不使用 GRH。(5774) 只给出 (5631) 的充分条件，沿用时仍须其原接口全部假设。沿用原 schedule C，新旧全体共同形成历史，目标逐颗指定一次。用 [SIFTCOST (5300)–(5308)](SIFTCOST.md) 的记号，在 $2^{41}<p\le2^{256}$、$p\equiv3\bmod4$ 素数上取
$$
\begin{gathered}
 M=(p-1)/2,\quad h=\operatorname{ord}_p9,\quad g=\operatorname{ord}_p25,\quad
 D=[h,g],\quad C=M/D,\quad L=M^2/(hg),\\
 q=P^+(D),\quad Q=q^{v_q(D)},\quad r=D/Q,\quad
 a=v_q(M),\quad v=M/q^a,\quad
 \mathcal J=\{p:241<q<2^{24}\},\quad\mathcal R=\{p\in\mathcal J:P^+(M)=q\},\\
 I(u)=\prod_{s\mid u}i_s,\quad i_s=4/3\ (s\le31),\quad i_s=2\ (s>31),\qquad
 J(u)=u/I(u)=\sum_{e\mid u} j(e),\quad y_p=I(v)/M,\quad \sigma_p=[3\mid M].
\end{gathered}                                                       \tag{5700}
$$
$s,\ell$ 取奇素数，$j\ge0$。第二颗 $t$ 的量用撇，$d=(r,r'),\ m=(v,v')$。取 $\mathcal R$ 内任意同一子表，双和均同轮、有序、含对角，标 $\sigma$ 的要求两端活跃即 $\sigma_p=\sigma_t=1$。用 [BRIDGEGRAM (4405)–(4407)](BRIDGEGRAM.md) 与 [SIFTDIR (4901)–(4904)](SIFTDIR.md) 的 $U^\star$，检查到 $2^{24}$ 或更深。记
$$
 \begin{gathered}
 w_{p0}=I(v)/(C I(r)),\qquad w_{p1}=\min(1,K/L),\qquad
 \mathcal Q_K=w^{\mathsf T}Bw,\quad K=1024,\ 4096,\\
 P_K=C_K+V_K+K M_{\rm all},\qquad
 P_{1024}=.000968398568307349,\quad P_{4096}=.002582081883016219 .
 \end{gathered}                                                      \tag{5701}
$$
表外份额置零。$P_K$ 使用 (4942)–(4943) 的 all 列，不含零格的对角。仍有 $(\sum w_i b_i)^2\le\mathcal Q_K$。在 $\mathcal J$ 中 $L\le K$ 且 $(C=1\text{ 或 }\sigma=0)$ 的子表上，所有可用格均已全付，因 $C\le64<q$ 强迫 $p\in\mathcal R$。$\mathcal J$ 的其它格只按所取份额付，未付部分及交叉仍需 (4910) 的第一项，用同一个 Cut。

### 1.1 可选的三种方向列

给每个 $\ell\mid r$ 取 (5305) 的真方向 $\theta_p(\ell)$，即模 $\ell$ 满足 $9^{xD/\ell}=25^{yD/\ell}\bmod p$ 的线。若 $\ell\mid v,\ell\nmid r$，指定任一固定线。记两端方向相同为 $A_\ell$。由 (4901)，$\ell\mid c_{pt}$ 必有 $A_\ell=1$。取下表的一行，用 $\nu$ 区分。
$$
 \begin{array}{c|ccc|l}
 \nu&\eta&\beta&\gamma=\beta+(1-\beta)/4&\text{限制}\\\hline
 0&1&1&1&\text{任意}\\
 1&1&4/9&7/12&\text{任意}\\
 2&3/4&1/3&1/2&\text{每一活跃端满足 }3\mid r
 \end{array}                                                        \tag{5702}
$$
例如全部活跃端 $C=1$ 时可取 2。对 $\ell$ 取如下单位向量，$u_s$ 表示模 $s$ 的 $s+1$ 条线上均匀概率列。
$$
 \begin{array}{ll}
 f_{p3}=\delta_{\theta_p(3)}, &\bar f_3=u_3,\\
 f_{p\ell}=\delta_{\theta_p(\ell)}\otimes
       (\sqrt\beta,\sqrt{1-\beta}\,\delta_{\theta_p(3)}),&
 \bar f_\ell=u_\ell\otimes(\sqrt\beta,\sqrt{1-\beta}\,u_3)
                 \qquad(\ell>3).
 \end{array}                                                        \tag{5703}
$$
只用 $\ell\mid v$ 的向量，其余处随意填。记 $R_\ell=\langle f_{p\ell},f_{t\ell}\rangle$，$c_\ell=\|\bar f_\ell\|^2=\langle f_{p\ell},\bar f_\ell\rangle$。于是 $R_3=A_3,\ c_3=1/4$，$\ell>3$ 时 $R_\ell=A_\ell(\beta+(1-\beta)A_3),\ c_\ell=\gamma/(\ell+1)$。只涉及有理内积。

写 $H_{\ell,B}(m)=\sum_{e\mid m,\ e>B,\ P^+(e)=\ell}j(e)$，约定 $P^+(1)=1$。以下是两条逐对比较，第二式取 (5306) 的 $\Psi,\ \chi=96/97$。
$$
 \begin{split}
 c_{pt}/I(d)&\le \eta+(1-\eta)A_3+
                              \sum_\ell H_{\ell,0}(m)R_\ell,\\
 \Psi(d,c_{pt})&\le \chi\sum_\ell H_{\ell,55}(m)R_\ell .
 \end{split}                                                        \tag{5704}
$$
**证明。** 写 $c=c_{pt}$。由 $c\mid d\mid m$，$c/I(d)\le J(c)$。在 $A_3=0$ 时 $3\nmid c$，$\nu=2$ 还给 $3\mid d$，故可将 $J(c)$ 乘 $3/4$。同一乘数也可用于 (5311)，因为 $\Psi$ 减去的非负两项各自至少为相应的 $c$ 项。在 $A_3=1$ 时直接把 $e\mid c$ 逐项送入右侧。在 $A_3=0$ 时，$e\mid c,\ e>1$ 皆不含 3，连同 $3^j e,\ 0\le j\le v_3(m)$ 在右侧同一列，门槛 $e>B$ 对它们都成立，不同 $e$ 不重。总重至少 $J(3)j(e)=9j(e)/4$。乘 $\beta$ 后恰足，$e=1$ 则用首行常数。此证明对 (5702) 第 1 种不需 $3\mid d$。

### 1.2 同一历史的联立费用

在 [SHAREDNORM (5603)–(5608)](SHAREDNORM.md) 上，给每轮活跃端加标签 $\tau_p$。同标签要求两条 top 线在 $\min(Q,Q')$ 上相同，例为 $(Q,\theta_p(Q))$，其中 $\theta_p(Q)$ 用 (5100) 的 $\xi_p(Q)$。零型先于非零型，零型先按 $Q$ 再按 $p$ 递增。由 (5607)，同标签零零异对有 $B_{p0,t0}=0$。也可用 (5610)–(5613)，因较早的这一格在较晚格的每一份名单中。普通 (4405) 不作这项扣除。

记 $\mathcal T_1=\sum^\sigma y_p y_t$，$\mathcal T_{1,3}$ 再乘 $A_3$。对任一向量族 $z_{p\ell}$，令
$$
 \begin{aligned}
 \mathcal T(z)&=\sum_{p,t}^\sigma y_p y_t\sum_\ell H_{\ell,0}(m)
                  \langle z_{p\ell},z_{t\ell}\rangle,\qquad
 f^\#_{p\ell}=f_{p\ell}\otimes\delta_{\tau_p},\\
 \mathcal Q_K &\le P_K+\eta\mathcal T_1+(1-\eta)\mathcal T_{1,3}+
    \mathcal T(f)+\min\{0,D_0-\mathcal T(f^\#)\},\qquad
 D_0=.000184901623914816 .
 \end{aligned}                                                       \tag{5705}
$$
普通 (4405) 将 $\min$ 项换成 0。用 (4911)–(4914)，非活跃的均值、非零的方差、混合偏差由 $P_K$ 支付。在活跃对上，任意格的非零或混合均值至多 $b_K y_p y_t$，$b_K\le.50553<\eta$。所以 (5704) 第一行按四格概率总和为 1 即可支付，其余三格无需用方向加项。即使 $\pi$ 没有全局联合分布也如此。可删同标签异对时，对他们只须均值与偏差，故能扣 $\mathcal T(f^\#)$ 中的异对，误扣的对角至多 $\sum_p^\sigma y_p^2J(v)\le D_0$。取两种付款的小者得 (5705)。这没有用 $U^\star$ 自身正半定。

以下有两种读法。**原列**用 $\nu=0,\ z=f$，只需
$\mathcal T_1\le G_0(1)=.000328325140524560$。**中心化**用 $\nu=1,2,\ z=f-\bar f$。记
$$
 R^{(1)}=\sum_q\left\|\sum_{p}^\sigma y_p
                          (\delta_{\theta_p(3)}-u_3)\right\|^2 ,
                                                                    \tag{5706}
$$
内和取本轮。由正交性，
$$
 \eta\mathcal T_1+(1-\eta)\mathcal T_{1,3}+\mathcal T(f)
 \le B_\nu+(1-\eta)R^{(1)}+\mathcal T(z).
                                                                    \tag{5707}
$$
取 $B_0=G_0(1)$。中心化时用 (5309) 的相同 Abel 合并，起点 $G_0(1)$ 的系数先取 $\eta+(1-\eta)/4$，其后按 $c_\ell$ 加累计差，$\ell>241$ 统一取 $\gamma/252$。具体对 $s=1,13$，从 $s=p_0$ 后取接续素数直至 $p_N=241$，置 $p_{N+1}=251,\ G_B(251)=.074415236937793817$，有
$$
 \begin{split}
 B_\nu&=(\eta+(1-\eta)/4)\,G_0(1)+
       \sum_{i=1}^{N+1} c_{p_i}\big(G_0(p_i)-G_0(p_{i-1})\big)
                         &&(s=1,\ \nu=1,2),\\
 B_\nu^{55}&=G_{55}(13)+
       \sum_{i=1}^{N+1} c_{p_i}\big(G_{55}(p_i)-G_{55}(p_{i-1})\big)
                         &&(s=13,\ \nu=1,2).
 \end{split}                                                        \tag{5708}
$$
累积量取自 (5328)–(5329)。合并后全为非负系数，未用两个上界的差去界某一段。第二式在 §3 对 (5315) 的内表使用。

## 2. 只查询若干个素数上的条件平均（P-GRH-45、98 续，PROVED）

这里使用 [RADIALMARKOV (3243)–(3250)](RADIALMARKOV.md) 的普通核与条件投影、[RADIALHAAR (3308)、(3322)–(3324)](RADIALHAAR.md) 的首层行。新增部分是强制活跃 3 后的收缩、将最大素因子也纳入赋值坐标、以及按多个嵌套集合同时截断。检索这些库内证明后，以下把新增常数直接证明。

### 2.1 局部核与最大素因子

在固定 $q,\ell$ 上，$\ell<q$。$v$ 取所有奇数，$3\mid v,\ P^+(v)<q$，记坐标 $x_s=v_s(v)$。在每个 $s<q$ 取
$$
 \begin{split}
 d_s(x)&=i_s^{[x>0]}s^{-x},\qquad
 k_s(x,y)=i_s^{[x+y>0]}s^{-\max(x,y)},\\
 k_s^\circ(x,y)&=d_s(x)d_s(y),\qquad
 h_s=k_s-k_s^\circ,\qquad
 K_\ell=\bigotimes_{s<\ell} k_s\ \otimes h_\ell\,
                        \otimes\bigotimes_{\ell<s<q} k_s^\circ .
 \end{split}                                                        \tag{5709}
$$
$x,y\ge0$，但 $s=3$ 时从 1 起。$h_s$ 的零行零列可略。$k_s^\circ$ 表示该素数两端独立求和。$k_s$ 正半定由 (3244)，$h_s$ 正半定由未限制 3 前的 Schur 补 (3308)，再取主子矩阵。皆逐项非负。对本轮实际方向列及不带方向的列定义
$$
 Z(v)=\sum_{p:\,v_p^*=v}^{\sigma} q^{1-a_p}z_{p\ell},
 \qquad G(v)=\sum_{p:\,v_p^*=v}^{\sigma} q^{1-a_p},\qquad v_p^*=M_p/q^{a_p}.
                                                                    \tag{5710}
$$
$Z$ 也可取 $f,f^\#$ 对应的列，以下由自变量标明。一个 $(q,a,v)$ 至多对应一颗真实素数。由
$$
 K_\ell(v,v')=\frac{I(v)I(v')}{vv'}H_{\ell,0}((v,v')),\qquad
 \mathcal T(z)=\sum_{q,\ell}q^{-2}\sum_{v,v'}K_\ell(v,v')\langle Z(v),Z(v')\rangle
                                                                    \tag{5711}
$$
可直接在赋值坐标上工作。第一式看 $\ell$ 的正幂和 $J(\ell^{\min(x_\ell,x'_\ell)})-1$，更小的素数则取全部幂。这保留了方向与任意共同低位的相关。

对各局部核 $k$ 记 $m_k(x)=\sum_y k(x,y),\ B_k=\sum_x m_k(x)$，概率 $\pi_k=m_k/B_k$，$P_k(x,y)=k(x,y)/m_k(x)$，$\Pi_k$ 为常数投影。对 $k_s$ 简记 $m_s,B_s$。置 $t=1/(s-1)$。几何和给
$$
 \begin{array}{lll}
 s>3:& m_s(0)=1+i_s t,\quad m_s(x)=i_s s^{-x}(x+1+t)\ (x\ge1),
        &B_s=1+i_s(3s-1)t^2,\\
 s=3:&m_3(x)=i_3\,3^{-x}(x+1/2)\ (x\ge1),& B_3=4/3,\\
 s>3:&m_s^\circ(x)=d_s(x)(1+i_st),&
                   m_{h_s}(x)=m_s(x)-m_s^\circ(x),\\
 s\ge3:&m_{h_s}(x)=i_s s^{-x}(x-(i_s-1)t)\ (x\ge1),&
                   B_{h_s}=i_s(s+1-i_s)t^2 .
 \end{array}                                                        \tag{5712}
$$
$P_k$ 关于 $\pi_k$ 自伴、正半定且逐常数不变，Jensen 给范数至多 1。$k_s^\circ$ 归一化后就是 $\Pi_k$。对另两类，在均值零空间可用以下范数上界
$$
 \begin{array}{ll}
 k_3:\quad1/2,\qquad
 k_s\ (s>3):\quad .484\ (s\le31),\quad 1/2-1/s\ (s>31),\\
 h_s:\quad (s-1)/(2s-1-i_s).
 \end{array}                                                        \tag{5713}
$$
$k_s,\ s>3$ 直接由 (3244)–(3245)。对 $k_3,h_s$ 把两个下标都减一，略去正因子 $i_s/s$，核成
$x^{\max(a,b)}-z x^{a+b}$，$x=1/s$，$z=0$ 或 $i_s/s$。记 $c=(1-z)/(1-x)$，行和是 $x^a(a+c)$。从第 $a$ 行到 $a+1$ 行，未归一化的比在 $b\le a$ 为 $x$，在 $b>a$ 为 $(1-zx^{a+1})/(1-zx^a)$。归一化不改这两个值的次序，故各上尾概率非减。直接求和得下一坐标的均值
$$
  (P b)(a)=a/2+t+\frac{(1-c)a}{2(a+c)}.                                \tag{5714}
$$
相邻差在 $c\ge1$ 时至多 $1/2$，$c<1$ 时至多 $1/(1+c)$，恰给 (5713)。如 (3246) 的 $w=0$，对 Lipschitz 函数取相邻差按上尾展开，得到 Lipschitz 常数按该比率缩小。迭代后由独立复制的方差公式，初始常数为 $L$ 的中心化单位向量 $f$ 满足 $\|P^n f\|^2\le L^2\lambda^{2n}\operatorname{Var}_{\pi_k}(a)$，方差有限。自伴与 Cauchy 给 $\langle f,Pf\rangle^{2^j}\le\|P^{2^{j-1}}f\|^2$，取根及极限，再用中心化有限支撑函数的稠密性即得。这里的 $\lambda$ 指该比率。

若至少三个坐标取均值零部分，(5713) 的乘积至多 $2^{-\#\text{坐标}}$。唯一超过 $1/2$ 的可能是 $h_\ell$。它出现时 $\ell\ge7$，至少另有一个 $s\in[5,\ell)$。若 $s\le31$，用 $.484\cdot18/35<1/4$，因 $h_\ell$ 在该范围及以后都不超过 $18/35$。若 $s>31$，用
$(1/2-1/\ell)(\ell-1)/(2\ell-3)\le1/4$。所有坐标都大于 241 时，两个已够，单个则用 $250/499$。

### 2.2 各层的线性输入

对 (5709) 的各局部核取上面的 $\pi_k,P_k,\Pi_k$，下标用素数简写。全乘积概率、总质量记为 $\pi,B$。令 $\mathcal I=\{s:s\le\ell\}$。对任意 $S\subseteq\mathcal I$ 和素数集 $A$ 记
$$
 \begin{split}
 Z_S&=\prod_{s\in S}(1-\Pi_s)
           \prod_{\substack{s<q\\s\notin S}}\Pi_s\, Z,\\
 V_S^A(Z)&=B\left\langle Z_S,
                   \left(\prod_{s\in S\cap A}P_s\right)Z_S\right\rangle_\pi,\qquad
 E_S(Z)=V_S^{\mathcal I}(Z).
 \end{split}                                                        \tag{5715}
$$
与矩阵 $B_{ij}$ 无关。由 (3248)–(3249) 的正交分解，
$$
 \mathcal T(z)=\sum_{q,\ell}q^{-2}\sum_S E_S(Z),\qquad
 0\le E_S(Z)\le V_S^{A'}(Z)\le V_S^A(Z)\quad(A\subseteq A').
                                                                    \tag{5716}
$$
确实各坐标常数与均值零空间约化各 $P_s$，不同 $S$ 互相正交，$s>\ell$ 的均值零部分被 $P_s$ 杀掉。算子比较用各因子正半定张量积，先对简单张量之和，再由有界性取极限。

这些量仅需 $Z$ 在 $T\subseteq S$ 各赋值固定时的条件平均。更具体，写 $C_s(x,y)=m_k(x)m_k(y)/B_k$，$D_s(x,y)=m_k(x)[x=y]$，$k$ 取 (5709) 在 $s$ 的局部核。则 $V_S^A$ 的未归一化矩阵是
$$
 \bigotimes_{s\notin S} C_s\ \otimes
 \bigotimes_{s\in S\cap A}(k-C_s)\ \otimes
 \bigotimes_{s\in S\setminus A}(D_s-C_s).
                                                                    \tag{5717}
$$
指标只到 $s<q$。因此可先对其它坐标按 $m_k$ 求带权和，随后用有限表上的有理双线性式，不必求特征向量。固定赋值的坐标个数不包括方向 $\theta_p(3),\theta_p(\ell)$。即使 $\ell\notin S$，该方向仍要读取。条件平均须对所有未固定的赋值整合，也保留素性和同轮限制。

### 2.3 嵌套截断只付增量

取 $b_s=\lceil427\lg s/40\rceil$，$A_0=\varnothing,\ A_b=\{s:b_s\le b\}$（$b\ge85$），$A_{85}$ 正好是至 241 的奇素数。选一列
$$
 (0,k_0),\ (b_1,k_1),\ldots,(b_n,k_n),\qquad
 k_0\ge4,\quad k_0>k_1>\cdots>k_n\ge1,\quad 85\le b_1<\cdots<b_n .
                                                                    \tag{5718}
$$
这里 $k_i,b_i$ 是整数，与 $D/(h,g)$ 及素数的步长分开。记
$$
 \begin{gathered}
 \mathfrak S_\ell=\{S\subseteq\mathcal I:\ |S\setminus A_{b_i}|<k_i
                                  \ (0\le i\le n)\},\quad b_0=0,\\
 a_i=\begin{cases}2^{-k_i}&k_i\ge2,\\250/499&k_i=1,\end{cases}
 \qquad \delta_i=a_i-a_{i-1},\quad a_{-1}=0,\\
 \Lambda_0=\{\ell>7\}\ (k_0=4),\qquad
 \Lambda_0=\{\ell>11\}\ (k_0\ge5),\qquad
 \Lambda_i=\{\ell:b_\ell>b_i\}\ (i>0).
 \end{gathered}                                                       \tag{5719}
$$
若 $S$ 不在 $\mathfrak S_\ell$，取违反限制的最大 $i$，则 $\ell\in\Lambda_j$ 对 $0\le j\le i$，由 (5713) 及其后乘积界，
$$
 E_S(Z)\le a_i V_S^{A_{b_i}}(Z)
     \le \sum_{j:\ell\in\Lambda_j}\delta_j V_S^{A_{b_j}}(Z).
                                                                    \tag{5720}
$$
首式保留 $A_{b_i}$ 上的全部算子，第二式因 (5716) 及 $\sum_{j=0}^i\delta_j=a_i$。没有在每个截点另付一次 $a_i$。

以下允许 $\ell$ 限在子集 $\Omega$（如 $\ell>13$）。定义
$$
 \begin{split}
 \mathcal L_\Omega(Z)
  &=\sum_{q,\ell\in\Omega}q^{-2}
    \sum_{S\in\mathfrak S_\ell}\left(E_S(Z)-
              \sum_{i:\ell\in\Lambda_i}\delta_i V_S^{A_{b_i}}(Z)\right),\\
 \mathcal M_i&=\sum_{q,\ell\in\Lambda_i}q^{-2}
                           \sum_{S\subseteq\mathcal I}V_S^{A_{b_i}}(G),
 \qquad \mathcal H=\sum_i\delta_i M_i,\qquad \mathcal M_i\le M_i .
 \end{split}                                                        \tag{5721}
$$
双和的集合条件只约束 $\ell$，仍有 $241<q<2^{24},\ \ell<q$。$M_i$ 的显式取值见 §§4–6。只要 $\|Z(v)\|\le G(v)$，就有
$$
 \boxed{\quad \mathcal T_\Omega(z)\le\mathcal H+\mathcal L_\Omega(Z).\quad}
                                                                    \tag{5722}
$$
其中 $\mathcal T_\Omega$ 把 (5705) 的内和限在 $\Omega$。证明还须检查带符号的 $Z$ 可否换成 $G$。在每个固定 $q,\ell\in\Lambda_i$，将 (5717) **对全部 $S$** 求和，得核
$$
 \bigotimes_{s\in A_{b_i}} k_s
 \ \otimes\bigotimes_{\substack{s<\ell\\s\notin A_{b_i}}}
               \operatorname{diag} m_s
 \ \otimes \operatorname{diag}m_{h_\ell}
 \ \otimes\bigotimes_{\ell<s<q} k_s^\circ .                          \tag{5723}
$$
它逐项非负，所以可用 $\langle Z(v),Z(v')\rangle\le G(v)G(v')$，再扩大 $\Omega\cap\Lambda_i$ 到 $\Lambda_i$。从全部层扣去保留层**本来的** $V_S^{A_{b_i}}(Z)$，和 (5720) 相加即证。没有对单独一个 $\mathcal L$ 或单个 $V_S$ 使用点态比较。

## 3. 接回同一份额表和 (5315)（P-GRH-93、98 续，PROVED）

### 3.1 不分长列的主式

令 $\Omega$ 包含所有 $\ell$，省下标。把 $f^\#$ 对应的 (5710) 记为 $Z^\#$。置
$$
 \mathcal R_\nu=(1-\eta)R^{(1)}+\mathcal L(Z)
   +\min\left\{0,D_0-\sum_{q,\ell}q^{-2}
                              \sum_{S\in\mathfrak S_\ell} E_S(Z^\#)\right\}.
                                                                    \tag{5724}
$$
对普通 (4405) 仍将最后一项换成零。由 (5716) 的各项非负，减号内只保留这些项有效。由 (5705)、(5707)、(5722)，
$$
 \boxed{\quad \mathcal Q_K\le P_K+B_\nu+\mathcal H+\mathcal R_\nu .\quad}
                                                                    \tag{5725}
$$
$\mathcal H$ 一项就上界被截掉的所有 $E_S(Z)$ 合计。若希望剩余条件完全非负，可删 (5724) 的末项并删 (5721) 的 $V$ 扣款。

取下列截断。每列项写成 $(b_i,k_i)$。最后两栏是 $10^{18}\mathcal H$ 上整，in 栏用于 $q\Vert M,\ b_q<235$。小数复核见 §7。
$$
\begin{array}{c|l|r|r}
 & (b_i,k_i)& \text{all}&\text{in}\\\hline
 A&(0,4)&8835066409386936&8821772173913173\\
 B&(0,4),(214,1)&8989853754444675&8887426385038576\\
 C&(0,5),(85,4),(193,3),(214,1)&7330308111394201&7199421798459437\\
 D&(0,5),(107,4),(171,3),(193,2),(225,1)&6420444648908680&6287972910279858\\
 E&(0,6),(85,4),(171,3),(214,2),(225,1)&6617709561619901&6487521183407707\\
 F&(0,7),(107,5),(150,4),(193,3),(214,1)&2821699127103690&2687911391442012\\
 G&(0,7),(150,6),(171,5),(193,4),(214,3),(225,1)&1355124109149291&1270196696707228\\
 H&(0,9),(85,7),(150,6),(171,5),(193,4),(214,3),(225,1)&1045422529449041&956671069315396
\end{array}                                                        \tag{5726}
$$
例如 C 同时付掉 $|S|\ge5$，或 $S$ 中至少四个素数大于 241，或至少三个满足 $b_s>193$，或一个满足 $b_s>214$ 的所有项。用 (5720) 交叠不重付。

以下是 (5725) 的常数部分 $P_K+B_\nu+\mathcal H$，与 (5303) 同样用 $b_*^2=.101611277229^2$ 作独立比较。每行单位 $10^{-18}$，末栏为 $10^{18}b_*^2$ 下整后减展示的常数。
$$
\begin{array}{r|cc|r|r}
 K&\text{行}&\nu&\text{常数}&\text{余量}\\\hline
 1024&A&0&10131790118218845&193061541889848\\
 1024&B&0&10286577463276584&38274196832109\\
 4096&C&0&10240715134934980&84136525173713\\
 4096&D&1&9944634154406366&380217505702327\\
 4096&D&2&9822500814789214&502350845319479\\
 4096&E&1&10141899067117587&182952592991106\\
 4096&E&2&10019765727500435&305085932608258\\
 4096&F&1&6345888632601376&3978963027507317\\
 4096&H&1&4569612034946726&5755239625161967
\end{array}                                                        \tag{5727}
$$
例如 D 的 $\nu=1$ 只须 $\mathcal R_1\le.000380217505702327$ 即可使本表的已付平方价小于 $b_*^2$。在 (4949) 的 $\mathcal W$ 内，活跃者均 $C=1$，可选 $\nu=2$。A 与 B 两行用了两边都经过小素数筛的 (5755)。仅对一端筛的 (5751) 给 $\mathcal H=.149889141298393841/16$（这里先不计重复 $q$），代入 A 的常数部分已经超过 $b_*^2$。这些比较均未替其它桥段分配预算。

### 3.2 直接替代 (5315) 的真方向差

取
$$
 E=E(36,160,235)=\{p\in\mathcal R:\ q^2\mid M\ \text{或 }M\ge q^9\,
                  \text{或 } M\ge2^{160}\ \text{或 } b_q\ge235\}.
                                                                    \tag{5728}
$$
以下方向列只用所选活跃端中 $p\notin E$ 的那些。取 $\Omega=\{\ell>13\}$，则 $q\Vert M,\ b_q<235$ 的 in 栏适用。记
$$
 \begin{split}
 U(z)&=\sum_{q}\ \sum_{\substack{1<e\le55\\P^+(e)>13}}
       j(e)\left\|\sum_{\substack{p:\,q_p=q,\ e\mid v}}^{\sigma}
                              y_p z_{p,P^+(e)}\right\|^2,\\
 D_{55}^+&=\sum_{p}^{\sigma} y_p^2
                   \sum_{\ell>13} H_{\ell,55}(v),\qquad
 \mathcal L^+_\nu=\mathcal L_\Omega(Z)-U(z)-D_{55}^+ .
 \end{split}                                                        \tag{5729}
$$
$e$ 只能是一个素数或 $3\ell$，后者因 $3\mid v$ 也只须看一个素数的整除条件。对角扣款 $D_{55}^+$ 只读单端。

**与 $\Delta$ 的记号。** (5315) 取带符号量 $\Delta=\Delta_{55}(E;13,3,0)$，只在同轮、两端都在 $E$ 外且 $\sigma=1$ 的有序异对上取 (5308)，$u_\ell=3/\min(\ell-1,250)$，$d=(r,r')$。当这些端点 $C=1$ 时 $m=d$，有精确恒等式
$$
 \Delta=\mathcal T_\Omega(f)-U(f)-D_{55}^+
        -\sum_{\substack{p\ne t\\p,t\notin E}}^\sigma y_p y_t
                     \sum_{\ell>13} u_\ell H_{\ell,55}(m)
                 \qquad(\nu=0).                                     \tag{5730}
$$
因为 $R_\ell=A_\ell$，头两项的差正是保留 $\ell>13,e>55$ 的方向平方和。一般 $C$ 下，不能把带符号的 $d$ 换成 $m$。我们在取差**以前**回到 (5306) 的非负 $\Psi$，也不再重复收 (5315) 已包含的整笔预算。

对 (4946) 的 $\mathcal D$，由 (5704) 第二式给出
$$
 \boxed{\quad
 \mathcal D\le\chi\left(.001968021867286286+B_\nu^{55}
                      +\mathcal H_{\rm in}+\mathcal L^+_\nu\right),
       \qquad \nu=1,2 .
 \quad}                                                             \tag{5731}
$$
证明时有一端在 $E$ 的对按 (5310) 同样付 $A_\vee^\sigma(E)$，数值用 (5332)。内端将 $\ell\le13$ 的 $R_\ell$ 提至 1。对 $\ell>13$ 写
$R_\ell=c_\ell+\langle z_{p\ell},z_{t\ell}\rangle$。先在含对角的表上做，低素数与高素数常数项合用 (5708) 第二行。中心化的 $e>55$ 价正好为 $\mathcal T_\Omega(z)-U(z)$。新增的高素数对角在常数项与中心化项之和中恰为 $D_{55}^+$，故可扣。此时使用 (5722) 即证。没有以含合数的方向表代替真实方向。

于是可取
$$
 \mathcal Q_{4096}\le .005583176943226228+
       \chi\left(.001968021867286286+B_\nu^{55}
                             +\mathcal H_{\rm in}+\mathcal L^+_\nu\right).
                                                                    \tag{5732}
$$
只对 (5701) 份额。下表两价的末项均是 $\chi\mathcal L^+_\nu$，所列为余下的常数，单位 $10^{-18}$。
$$
 \begin{array}{cc|r|r|r}
 &\nu&\mathcal D&\mathcal Q_{4096}&\text{余量}\\\hline
 G&1&4645422373145256&10228599316371484&96252343737209\\
 G&2&4603984540186604&10187161483412832&137690176695861\\
 H&1&4335128968716227&9918305911942455&406545748166238\\
 H&2&4293691135757574&9876868078983802&447983581124891
 \end{array}                                                       \tag{5733}
$$
这四行不要求另证 $\Delta\le0$。例如 H 的 $\nu=1$ 只须 $\chi\mathcal L^+_1\le.000406545748166238$。没有把 $\chi\mathcal L^+_1$ 判断成零。

### 3.3 和 (5303) 的交叠

(5303) 的 $\wedge$ 仅付所列 $E$ 两端同时出现的对，$\vee$ 还付和列外的双向交叉。四个 $E$ 不同。(5731) 已付 (5728) 这组 $E$ 中至少一端在内的活跃零零超额，不能再把那笔与 (5303) 叠加扣。另一种使用方法，令
$$
 \mathcal U=\{p\in\mathcal J:C=\Gamma_p=1,\quad
                         p\in E\ \text{或 }L\le4096\},
                                                                    \tag{5734}
$$
$\Gamma_p$ 取 REPORT §3.1.1。则在同一可行点上，一端在 $E$ 的**全部格**和交叉由 (5304)、(5332) 的 $A_\vee(E)\le.003374774809125238$ 支付。两端皆在 $E$ 外才用 (5725) 行 F、$\nu=2$ 与 in 栏，故
$$
 \mathbf B^\star_{10}(\mathcal U)^2
       \le .009464742366447784+\mathcal R_2 .                        \tag{5735}
$$
这里 $\mathcal R_2$ 只用 $\mathcal U\setminus E$ 且普通 (4405) 不扣 top。额外采用 SHAREDNORM 时扣款只用于其可行点的平方价。式 (5735) 不另加 (5731) 的 $A_\vee^\sigma$。所有比较均按原二次型拆项，始终保留产生历史的全部事件。

## 4. 价格 $\mathcal M_i$ 的共同准备（P-GRH-45、84 续，PROVED）

对比 (3324)，本篇保留了 (5723) 中两个彼此独立的端点，并只在指定的赋值上改用对角核。以下说明如何不读方向计算它的上界。各算术放大均在 (5723) 之后。

### 4.1 分组只在一个组内再取一次对角

$N=427$，记
$$
 L(v)=\sum_s v_s(v)b_s,\quad b_s=\lceil N\lg s/40\rceil,\qquad
 L(M)\ge N\quad(M\ge2^{40}).
                                                                    \tag{5736}
$$
本节至 §6 的 $L(v)$ 为长度函数，与 (5700) 的 $L$ 分开。对 $s\le241$ 单个处理，其后到 $2^{24}$ 的奇素数按相同 $b_s$ 分成 172 组。$G$ 表示包含当前 $\ell$ 的组，$T$ 为包含 $q$ 的组，$G\le T$ 依步长排序。下式中涉及 $G$ 同组的素数先仅取 $s<q$。

把 (5723) 在 $s>\ell$ 且 $s\in G$ 的 $k_s^\circ$ 换成 $\operatorname{diag}m_s^\circ$。这给上界，因为两者之差按二次型非负，直接由以 $d_s$ 为权的 Cauchy 得到，其它因子均正半定。对 $\ell\in G$ 相加，这一组的对角权成为
$$
       \prod_{s\in G}m_s(x_s)-\prod_{s\in G}m_s^\circ(x_s).
                                                                    \tag{5737}
$$
即把 $m_{h_\ell}=m_\ell-m_\ell^\circ$ 展开后逐项消去。$\Lambda_i$ 是完整组的并，$q$ 所在的末组可只用到 $q$ 以前。没有把对角核与原核逐元素比较。

### 4.2 三类高组权

先按 $s>241$ 讲。取 $m_s(0)=1+2/(s-1)$ 为已提出的归一化因子，则正幂 $a$ 对应的 $m_s,m_s^\circ$ 与差分别有
$$
 \frac{m_s(a)}{m_s(0)}\le(4/s)^a,\qquad
 \frac{m_s^\circ(a)}{m_s(0)}=2/s^a\le(2/s)^a,\qquad
 \frac{m_s(a)-m_s^\circ(a)}{m_s(0)}
        \le 2a/s^a\le (4/s)^a-(2/s)^a.                              \tag{5738}
$$
前两式用 (5712)，末式由 $2a\le4^a-2^a$。因此每组可放宽为该组字母的全部有序串。每个字母 $s$ 的普通权为 $w_s\ge2/s$，令 $s_G=\sum_{s\in G} w_s$。对固定长度 $j$（字母数，步长计为 $j b_G$），三类上界分别为
$$
              (2s_G)^j,\qquad s_G^j,\qquad (2^j-1)s_G^j.             \tag{5739}
$$
第三类用于 (5737)，由乘积差逐个换因子，分别用 (5738) 三个非负上界。每个多重集至少有一个排列，不漏原项。独立端点的 $d_s(a)$ 也可用第二类。到 $q$ 时可将最后一组放满，额外串的权非负。所有 $2s_G<1$ 逐组检查。

§6 的无符号计算还能将 (5739) 的 $j\ge2$ 三项均减半。若用了不同字母，则有至少两个排列。若只用了 $s$，由 (5712) 有 $m_s(j)/m_s(0)\le2(j+1)/s^j$，且 $2(j+1)\le 4^j/2,\ 2\le2^j/2,\ 2j\le(4^j-2^j)/2$。各式先代 $j=2$，再用右侧增长至少一倍。这个减半没有用于 §5 的带符号筛。

### 4.3 相同的长度递推

下标到 $n$ 封顶，越界质量放在 $n$，负下标视为零。$x_j$ 是加入一个组之前的长度质量。加入步长 $b$、字母和 $s<1$ 的全部有序串后
$$
 \begin{split}
 w_j&=x_j+s w_{j-b}\quad(j<n),\\
 w_n&=\left(x_n+s\sum_{j=n-b}^{n-1}w_j\right)/(1-s).
 \end{split}                                                        \tag{5740}
$$
按最后一个字母分解，末格的自项移到左边。若 $s=s_G$，要计算使用 (5739) 末种权后新增的质量 $h$，还可用
$$
 h_j=s(w_{j-b}+2h_{j-b})\ (j<n),\qquad
 h_n=\frac{s}{1-2s}\left(\sum_{j=n-b}^{n}w_j+
                                      2\sum_{j=n-b}^{n-1}h_j\right). \tag{5741}
$$
此时 $w+h$ 是第一种权，$w$ 是第二种权。两式均为正项，无需用两张上界表的差。若操作的是长度**尾和** $X_j$，则 (5740) 改为
$$
 Y_0=X_0/(1-s),\qquad Y_j=X_j+sY_{(j-b)_+}\quad(j>0).                \tag{5742}
$$

### 4.4 $i=0$ 时先分开重复 top

写 $Y=7,11$，即 $\Lambda_0$ 的切口，$P$ 为 $5$ 至 $41$ 的素数集，$\mathfrak p=\prod_{p\in P}p$。对活跃 $v$ 令
$$
 G_1(v)=[qv\ge2^{40}][(2qv+1,\mathfrak p)=1],\qquad
 G(v)\le G_1(v)+(q-1)^{-1}.                                         \tag{5743}
$$
每个 $a\ge2$ 至多一颗，故余项来自几何和，在 in 表余项为零。将 $G_1$ 放在 (5723) 的两端，按 §4.1 组内取对角后，所得总价记 $B_Y^{(2)}$。交叉可保留 (5723) 原核的行和，不必对角化。对给定 $q$ 和 $v$，该行和对 $\ell>Y$ 的合计是
$$
 R_Y(v)=\prod_{s<q}m_s(x_s)
  -\prod_{s\le Y}m_s(x_s)\prod_{Y<s<q}m_s^\circ(x_s),\qquad
 B_Y^{(1)}=\sum_q\frac1{q^2(q-1)}\sum_v R_Y(v)G_1(v).
                                                                    \tag{5744}
$$
这仍是 (5737) 的乘积差。于是
$$
 \mathcal M_0\le B_Y^{(2)}+2 B_Y^{(1)}+
     \frac{4\cdot2.068024882948566}{11\cdot250^2},
 \qquad \mathcal M_{0,\rm in}\le B_Y^{(2)} .                          \tag{5745}
$$
平方余项由 (3252)，因 $q\ge251$，$q^{-2}\le(q-1)^{-2}$，而 3 的活跃总质量 $4/3$ 除以普通总质量 $11/3$ 正好是 $4/11$。交叉项用了单端行和。不将一份端点筛后的均值当作它的平方。

## 5. 两端筛与 $M_0$（P-GRH-84 续，FINITE COMPUTATION）

### 5.1 不同模数使用同一组正测度

在 [单端程序](code/siftcross.cpp)、[双端程序](code/siftcross_pair.cpp) 中均取 $S=2^{48},\ w_p=\lceil 2S/p\rceil/S$（高组），每颗 $q$ 的外层系数为 $2^{-72}$ 格向上取，单端是 $1/(q^2(q-1))$，双端是 $1/q^2$。用以下**固定**归一化因子。先顺次乘 (5712) 的 $B_p$ 到 241，每步按 $1/S$ 上整。再按素数递增乘 $m_p(0)$，同样逐颗上整。记截至某低素数或某高组末的值为 $N_G$。随后的每项都用这同一份 $N_G$，低素数除以的是准确的 $B_p$。

在 $B_Y^{(2)}$ 中，固定 $q$ 所在组 $T$ 与 $G\le T$，把两端的 $v,v'$ 写成 $zy,zy'$。取如下放大后的测度。
* 当 $G=\{\ell\}$ 且 $\ell\le241$，共同 $z$ 的素因子到 $\ell$，$p<\ell$ 各用 $m_p/B_p$，在 $\ell$ 用 $m_{h_\ell}/B_\ell$。两侧 $y,y'$ 的 $\ell<p\le241$ 部分各用 $d_p$，再各接所有高组至 $T$ 的普通串（(5739) 第二种），组间按组号排序。
* 当 $G$ 是高组，共同 $z$ 在低素数用 $m_p/B_p$，到 $G$ 以前的高组用 (5739) 第一种，$G$ 这一组用第三种，串的整数值取其字母之积。$y,y'$ 各用 $G$ 之后至 $T$ 的普通串，允许空串。

都乘 $N_G$、外层系数，并只要求
$$
          L(z)+\min\{L(y),L(y')\}\ge N-b_T .
                                                                    \tag{5746}
$$
这比实际大小要求弱，由 (5736)–(5739) 可知，在这里对两端保留 $(2qzy+1,\mathfrak p)=(2qzy'+1,\mathfrak p)=1$ 后的质量上界 $B_Y^{(2)}$。固定同一个人工测度后才允许在模数之间作减法。

### 5.2 一个端点的有向筛

记 $H=Rh$，$R=1$ 或 35，$(R,h)=1$，$h=1$、一颗额外素数或两颗的积。令
$$
 F_{R,h}(a)=[(2a+1,R)=1][h\mid2a+1],\qquad P'=P\setminus\{5,7\}.
$$
在同一测度上，第一端 $\chi(a)=[(2a+1,\mathfrak p)=1]$ 满足
$$
 F_{35,1}-\sum_{p\in P'}F_{35,p}
 \ \le\ \chi\ \le\,
 F_{35,1}-\sum_{p\in P'}F_{35,p}
          +\sum_{p<t,\ p,t\in P'}F_{1,pt}.                           \tag{5747}
$$
这是把额外命中数 $k$ 放入 $1-k,\ 1-k+\binom{k}{2}$，正的二次项丢掉 35 限制。对 (5746) 的第一端取 $a=qzy$，要求 $(y,h)=1$，否则 $F_{R,h}=0$。$\ell>7$ 保证 $y$ 与 35 互素。

**低表。** 设 $f_j(a)$ 吸收共同 $z$ 中已处理的低素数，在其长度至少 $j$ 时对 $F_{R,h}$ 的加权和。$a\bmod H$ 乘上这些低因子后代入。初值 $f_0=F_{R,h}$，$j>0$ 为 0。只要 $0\le j\le N-b_{241}=342$。加入低素数 $p$，设 $Vf_j(a)=f_{(j-b_p)_+}(pa)$，计算
$$
 Y=\sum_{u\ge1}p^{-u}V^u f=V(f+Y)/p,\qquad
 Z=\sum_{u\ge1}u p^{-u}V^u f=V(f+Y+Z)/p.                            \tag{5748}
$$
$Y,Z$ 此处仅为程序数组。$j=0$ 从上端 1 或下端 0 同步迭代 56 次。真实 $0\le f\le1$，$p/(p-1)^2\le1$，故初值有效。$j>0$ 按递增次序。以 $i=i_p,\ t=1/(p-1)$，对应的更新为
$$
 \begin{array}{c|l}
 \text{核}&\text{新表乘 }B_p\\\hline
 k_3&i_3(Z+Y/2)\\
 k_p,\ p>3&(1+it)f+i(Z+(1+t)Y)\\
 h_p,\ p>7&i\{VZ/p+(p-i)Y/(p-1)\}\\
 k_p^\circ,\ p>7&(1+it)(f+iY)
 \end{array}                                                        \tag{5749}
$$
第三行由 $Z-Y=VZ/p$，全部系数非负。每个可能的 $\ell\in(7,241]$ 取该行输出，再用同一旧表按第二行继续。若 $p\nmid z$ 另有要求，则只取零次项，若该处要求 $h_p$ 则本行清零。

**高字母与 $q$。** 对 $T$ 中 $q$ 各单位余类的外层权合计记 $w(a)$，$W=\sum_a w(a)$，$w_*=\max_a w(a)$。在固定共同高串和第一端 $y$ 后，乘它们只会置换 $q$ 的单位余类。对低表每一行排序，$r=\lfloor W/w_*\rfloor$。上界取最大的 $r$ 个值各乘 $w_*$，再取下一值乘 $W-rw_*$。下界同理取最小的。余权为零就无需下一值。理由是容量 $w_*$、总重 $W$ 下把质量移往较大或较小的格。放满 $T$ 使每个串对该组全部 $q$ 使用同一组权。这里不假设素数在小模数上均匀。

**两端长度。** 对 $y,y'$ 的普通串用 (5740)，各低素数 $p>\ell$ 另乘正幂系数 $i_p/p^a$。例如旧质量 $x$，新增正幂 $u$ 满足
$$
 u_j=(i_px_{j-b_p}+u_{j-b_p})/p\ (j<N),\qquad
 u_N=\left(i_p\sum_{j=N-b_p}^{N}x_j+
                       \sum_{j=N-b_p}^{N-1}u_j\right)/(p-1).
$$
第一端跳过 $p\mid h$。给定两端长度质量 $a_j,b_j$ 及其尾和 $A_j,B_j$，较短者的质量为
$$
       a_j B_j+A_{j+1} b_j\quad(j<n),\qquad
       A_nB_n\quad(j=n),\quad n=N-b_T.                               \tag{5750}
$$
再与共同高串的长度质量卷积，取剩余下限的正部作为低表下标。高组共同质量按 (5740)–(5741) 求出，先按 $G$ 乘 $N_G/N_T$ 汇总，最后乘回同一 $N_T$。两端只要求 (5746)，对第一端用 (5747) 的上界，得到下列上界，第二端此时还没有使用素性。
$$
 \begin{array}{c|r}
 Y& 10^{18}\text{ 上整}\\\hline
 7&149889141298393841\\
 11&148861053935267993
 \end{array}                                                        \tag{5751}
$$

### 5.3 第二端的拒绝量，按最高组的最后字母分配

第二端 $y'$ 有高字母时，唯一写成 $u p$，$p$ 为该串最后一字母。因组间已排序，末字母所在组至少为高前缀 $u$ 所在的最后一组。固定 $q,z,u$，对 $2qzup+1$ 在 $P$ 中**最小的**素因子 $r$ 分类。不同类别不重。只有 $r\nmid zu$ 才能出现。此时命中 $r$ 要求 $p$ 属于一个指定的非零余类。每个更小素数 $s\in P$ 至多排除一个非零余类。

记 $w(I;a\bmod r)$ 为各组区间 $I=[l,T]$ 中该余类字母的 $w_p$ 和，双条件类似。若 $I$ 为空取 0。定义
$$
 \begin{split}
 U_r(l,T)=\max_{l\le l'\le T+1}\,
   \min_{1\le a<r}\left[
   w([l',T];a\bmod r)-
    \sum_{\substack{s\in P\\s<r}}\max_{1\le b<s}
                   w([l',T];a\bmod r,b\bmod s)\right]_+ .
 \end{split}                                                        \tag{5752}
$$
高组编号从 0 起。由并界，这是**任意来值**下可保证的第 $r$ 类末字母质量，限于 $[l,T]$。允许只用较短的后缀区间取大，故 $U_r$ 随 $l$ 递减不增。所有这些区间权均用同一组字母权的整数前缀差。

对第二端高串允许组 $l,\ldots,T$，给定总长度至少 $j$。用 $e(j)$ 表示步长至少 $j$ 的第一组，若无则取 $T+1$。下面是保证能拒绝的质量下界，其中低字母尚未加入：
$$
 D_l(j)=U_r(\max(l,e(j)),T)
          +\sum_{k=l}^T s_k D_k((j-b_k)_+).                         \tag{5753}
$$
首项是串长一个字母的情形。其它串先取首字母，余下非空且组号不降，所有高字母都是模 $r$ 的单位，所以余串接收的来值仍为单位。由此分解或按串长单调取极限得 (5753)。固定 $T$，$l$ 从大向小，$j$ 从 0 向大求。$j=0$ 的自项用 $1-s_l$ 除，几何收敛因 $s_l<1$。程序把 $k>l$ 的和递推保存，下整每项。得到的下端数组 $\widehat D_l(j)$ 逐行检查非增。

将该**同一份**下端尾和在相邻处作差，末格 $n=N-b_T$ 保留 $\widehat D_l(n)$。这组非负长度质量可在 (5750) 作第二端。其作用只需对每个给定 $z,y$ 的长度下限给一个可拒绝的下界，**没有**把相邻下界的差当成某个准确长度上的下界。若 $G$ 是低素数，用 $l=0$，还按 (5750) 之前的正幂更新加入 $\ell<p\le241,\ p\ne r$ 的第二端因子。$G$ 是高组则 $l=G+1$。共同 $z$ 另要求 $r\nmid z$，由 (5749) 处理。由 $r\nmid zu$ 得到上述保证，更小的 $s$ 即使整除 $zu$，(5752) 的排除也只是多删。

在这一份可拒绝的尾和上，对第一端取 (5747) 的**下界**，即 $\chi\ge F_{35,1}-\sum F_{35,p}$。对 $F_{35,1}$ 取下端，减项取上端，二者均作用于相同的 $\widehat D$。先将真实第一端指示与拒绝尾和相乘，再用这个有符号的 Bonferroni 式。由此无需把负数乘单侧未知质量。按 $r$ 与三个互斥的 $G$ 范围分别将拒绝下界与 0 取大，再相加，给出拒绝量下界
$$
 \begin{array}{c|r}
 G&10^{18}\text{ 下整}\\\hline
 \ell=11 &2849687732695\\
 13\le\ell\le241 &2746937285919128\\
 \ell>241 &5990999542131250
 \end{array}                                                        \tag{5754}
$$
因此从 (5751) 扣掉同一人工测度的拒绝量后有
$$
 \boxed{ B_7^{(2)}\le.141148354782610766,\qquad
         B_{11}^{(2)}\le.140123117107217613 . }                       \tag{5755}
$$
实际计算使用十进制取整前的数。对 $Y=11$ 不扣 $\ell=11$ 行。

### 5.4 重复 top 及舍入

在 (5744) 上，两项同时以 $N_T$ 归一。低素数在首项用 $k_p$，被减项仅在 $p>Y$ 换成 $k_p^\circ$。高组在首项用 (5739) 第一种，被减项用第二种。由 (5738) 和乘积差的展开，对同一高串的**差**亦为上界。高组放满及上调公共的 $N_T$ 不会使差变小。再对首项用 (5747) 的上界，对被减项用其下界，模数低表和单位余类排序如 §5.2。得到
$$
 B_7^{(1)}\le .000100337811403339,\qquad
 B_{11}^{(1)}\le .000099523755204496 .                               \tag{5756}
$$
结合 (5745)，供 (5721) 用的 $M_0$ 为
$$
 \begin{array}{c|r|r}
 10^{18}\text{ 上整}&\text{all}&\text{in}\\\hline
 k_0=4&141361062550190963&141148354782610766\\
 k_0\ge5&140334196762400124&140123117107217613
 \end{array}                                                        \tag{5757}
$$
[单端收据](code/receipts/siftcross.txt)、[双端收据](code/receipts/siftcross_pair.txt)、[拒绝收据](code/receipts/siftcross_dual.txt) 的 sieve 行均先给 $R,h$ 和方向位（单端另在最前列给 $0,Y$），1 上、0 下。双端和拒绝的三个整数按 (5754) 的三段排列。单位为 $2^{-216}$，来自低表、长度表、归一化因子的三份 $2^{-48}$ 与 $q$ 权的 $2^{-72}$。拒绝收据的 block 是 $r$，rebate 是各段取正部之前的下界。模数外的固定常数和 (5753) 的固定下端按定义给定。所有其余除法按当前一项所需方向舍入，(5748) 同步迭代及 (5749) 的正项保证上下传递。低表各格、余类权与排序前缀和用无符号 64 位，累加检查溢出，乘法提升至 128 位，回存检查。$H\le1517$，低表每格不超过 $2S$，$p\le241$，(5749) 整分子中系数小于 $2^{32}$。长度递推的标量均为 64 位数乘不超过 $2S$ 的整数，(5750) 两项和不超过两总质量的积，末次转宽整数前行权与余权的和亦不超过两总量的积。最终按组汇总用 GMP。

## 6. 低素数保留原核的全部贡献（P-GRH-84 续，FINITE COMPUTATION）

这里给出 $i>0$ 的 $M_i$，不再用 §5 的两端拒绝量。固定 $b=b_i\ge85$，$\Lambda_i$ 中每一个 $\ell$ 都在高组。由 (5723) 和 (5737)，两端各写
$$
           v=xzy,\quad v'=x'zy',\qquad
           P^+(x),P^+(x')\in A_b,\quad 3\mid x,x' .
                                                                    \tag{5758}
$$
共同 $z$ 只用 $b<b_s\le b_G$ 的素数，$y,y'$ 只用 $b_G<b_s\le b_T$ 的素数。$x,x'$ 不要求相同。此处 $s<q$ 已在 (5723) 限制，放宽组边界只用于上界。低素数贡献
$$
 \prod_{s\in A_b}k_s(v_s(x),v_s(x'))=
        \frac{I(x)I(x')}{xx'}\sum_{e\mid (x,x')}j(e).
                                                                    \tag{5759}
$$
对 $e$ 固定后，两端可各自求和再平方。

### 6.1 低表初始化与共同指标

[分组程序](code/siftcross_block.cpp) 中 $S=2^{50}$，此节 $s_G=S^{-1}\sum_{p\in G}\lceil2S/p\rceil$。先处理 $p\le241$。对含 3 的共同指标 $e$，$R=15015,\ g=(e,R)$，令 $X_g(i)$ 是下式对所有 $(u,R)=g$ 的共同上界
$$
 \sum_{\substack{f\ {\rm odd},\ P^+(f)\le241,\ L(f)\ge i\\
                (2uf+1,R)=1}}
 \frac{1}{f}\prod_{\substack{s\mid f\\s\nmid(u,R)}}i_s .
                                                                    \tag{5760}
$$
$f=1$ 允许。用 [SIFTDIR (4936)](SIFTDIR.md) 与 [BRIDGESIFT (3981)](BRIDGESIFT.md) 的同一低表，到 $N-b_{241}=342$。递推初值在 $i=0$ 为 $[3\mid u][(2u+1,R)=1]$，对正幂按 (5748) 的 $Y$ 更新，若 $p\mid(u,R)$ 加 $Y$，否则加 $i_pY$。$i=0$ 的正幂和从 $\max f_0/(p-1)$ 上整后迭代 56 次。最后逐类取大。调用的是该文的 Table 程序，$3\mid g$ 时活跃条件自动满足。

在 (5759) 中因 $3\mid x,x'$，将每个 $3\nmid e$ 合入 $3e$。对 $e$ 的质量先在 $p\le241$ 维护 $g$ 及 $\min(L(e),342)$ 的直方图，局部权如 (5321)、(5325)
$$
 W(p^a)=j(p^a)i_p^2/p^{2a},\qquad
 W(p)=i_p(p-i_p)/p^2,\qquad W(p^a)=i_p(p-1)/p^{a+1}\quad(a\ge2).
                                                                    \tag{5761}
$$
强制 3，首幂权改成 $i_3/3$，其余次幂不变。这是把 $x=e f$ 提出 $I(e)/e$ 后的权。用 (5326)–(5327) 的正幂更新，$p\mid R$ 时换到 $gp$ 类。对高组中 $b_s\le b$ 的素数，仍属低块 $A_b$，另将 $e$ 与两端的 $X_g$ 都按普通串放宽一次。因为 $W(p^a)\le2/p^a$ 且 $I(ef)\le I(e)I(f)$，用 §4.2 的 $j\ge2$ 减半也成立。高组因子与 $R$ 互素，不改变 $g$。

### 6.2 先处理 $G$，再处理 $T$

对 $b_G>b$ 的共同高组，直方图先并入 $b<b_s<b_G$ 的第一种权，再并入 (5737) 的第三种权。程序用 (5740)–(5741)，进入下一步的完整质量与本步取出的增量分开。这里及后续所有高组均用 §4.2 的减半。若 $w,h$ 为 (5740)–(5741) 的原始解，$D$ 为向上移 $b_G$ 并封顶的算子，则所需第二、第三种质量分别是
$$
       (w+x+s_G D x)/2,\qquad(h+s_G D x)/2 .                        \tag{5762}
$$
第一种取两者之和。对尾和 (5742)，第二种取 $(Y+X+s_G V X)/2$，其中 $V$ 减步长后取下限 0。归一化因子在 $b<b_s\le b_G$ 上顺次乘 $1+2/(s-1)$，先在组内上整到 $1/S$，组间再乘并上整。结果直方图记作 $H_{G,g}(j)$，已合入 $e$，归一化因子另乘。

对 $q\in T,\ T\ge G$，共同质量下标 $j$ 后的剩余长度下限为 $[N-b_T-j]_+$。若 $G<T$，两端各自的因子为 $y q^{a-1}$。在 $G$ 之后至 $T$ 之前的组，$X_g$ 用普通串尾和扩充。记此时为 $X^0$，加入整个 $T$ 后为 $X^1$。这时 $q^{a-1}$ 本身的权为 $1/q^{a-1}$，可以与 $T$ 中 $p<q$ 的字母一同处理。确定 $q$ 后取
$$
 r_q=\frac{\sum_{p\in T,\ p<q}w_p}{s_T},\qquad
 r_q^+=r_q+\frac{\lceil S/q\rceil}{S s_T},\qquad
 w_p=\lceil2S/p\rceil/S .
                                                                    \tag{5763}
$$
$r_q\le r_q^+\le1$。对 in 栏取 $r=r_q$，all 栏取 $r=r_q^+$。任意非空末组长度 $a$ 的权都至多完整减半串的 $r$ 倍。in 栏直接由 $r^a\le r$。all 栏要单独检查重复 $q$，因为不能把纯 $q$ 幂的几何权直接减半。设 $B=\sum_{p\in T,\ p<q} w_p,\ u=1/q$，该长度的总权为 $W_a$，则 $W_1\le B+u$，$s_T\ge B+2u$。对 $a\ge2$，按是否至少有一个 $q$，归纳得
$$
 W_a\le B^a/2+u W_{a-1}
      \le B^a/2+u(B+u)(B+2u)^{a-2}
      \le (B+u)(B+2u)^{a-1}/2
      \le r_q^+ s_T^a/2 .                                           \tag{5764}
$$
因此端点尾和至多 $(1-r)X^0+rX^1$，其平方至多 $(1-r)(X^0)^2+r(X^1)^2$。

若 $G=T$，共同增量至少一个字母且全都 $<q$，故整笔共同高增量可乘 $r_q$。各自的 $q^{a-1}$ 用 $q$ 组第一颗 $q_0$ 的几何权 $1/q_0^{a-1}$，即不减半的 (5742)，in 栏则完全不加。这些上界只省掉确知不允许的字母。

程序先在每组按 $u_q=2^{-72}\lceil 2^{72}/q^2\rceil$ 计 $W_T=\sum u_q$，再将 $\sum u_q r_q,\sum u_q r_q^+$ 上整到同一格。对每张尾和表读
$$
 \mathcal C(X)=\sum_{g,j}H_{G,g}(j)
     \left\lceil X_g([N-b_T-j]_+)^2\right\rceil_{42} ,
                                                                    \tag{5765}
$$
其中 $\lceil\cdot\rceil_{42}$ 是向上到 $2^{-42}$ 格。$T>G$ 时算 $W_T\mathcal C(X^0)+\lceil\sum u_q r\rceil_{72}(\mathcal C(X^1)-\mathcal C(X^0))$。差是两张**固定数表**在凸组合中的代数改写，程序检查非负，故仅将乘差的系数上整即安全。$T=G$ 时用 $\lceil\sum u_q r_q\rceil_{72}$ 直接乘所述相应尾和的 (5765)。in 栏只取 $b_T<235$。最后乘组的归一化因子，逐组相加。

[分组收据](code/receipts/siftcross_block.txt) 的两笔整数单位为 $2^{-214}$，另有两列 $10^{18}$ 上整。所有递推用非负项，上整到 $2^{-50}$，仅外层权和平方如上另定。带除法的 128 位中间数由 64 位乘积或数个 $2^{50}$ 与 64 位数的乘积之和得到，缩回 64 位检查。权合计和 (5765) 用 128 位并检查累加，再转 GMP。所得 (5721) 的 $M_i$ 为
$$
 \begin{array}{r|r|r}
 b_i&10^{18}\text{ all}&10^{18}\text{ in}\\\hline
 85&87478460493557494&86614743365678327\\
 107&51130100618758778&50389607111231240\\
 129&23914215003892914&23264258897561730\\
 150&10106045103992146&9546542838110518\\
 171&3863805834202258&3407360287543733\\
 193&1254994825332884&921075017401912\\
 214&352991191928303&149723856505347\\
 225&154672621426451&25322042075829\\
 234&66180086228904&0\\
 243&19979029617201&0
 \end{array}                                                        \tag{5766}
$$
最后两行 in 为零，因为没有 $b_i<b_\ell\le b_q<235$ 的整数步长。

## 7. 复核与重放（P-GRH-84 续，FINITE COMPUTATION）

### 7.1 金额与方向

[合并程序](code/siftcross.py) 在 $2^{-216}$ 格重算 (5747)、(5754)，检查三个收据的模数组合，在 $2^{-214}$ 格读 (5766)。所有 (5721) 的 $\delta_i$ 与各合价用十进制取整**前**的有理数，(5701)、(5708)、(5731) 所引用的旧上界则直接取已公布的值。用 (5328)–(5329) 的 [smooth 收据](code/receipts/siftcost.txt) 全部 $Y$ 的正系数合并，包括 $Y=1$，得到
$$
 \begin{array}{r|r|r}
 \nu&10^{18} B_\nu&10^{18} B_\nu^{55}\\\hline
 0&328325140524560&\text{未用}\\
 1&942107622481467&1455593625538673\\
 2&819974282864315&1413724148486701
 \end{array}                                                        \tag{5767}
$$
上表显示上整值。[金额收据](code/receipts/siftcross_prices.txt) 的 price 行以 whole、outer、Dcost 区分 (5727)、(5735)、(5733)。列依次为 $K$、方案、$\nu$、(5731) 常数（未用置零）、平方价常数及相对 $b_*^2$ 的余量，后三列单位 $10^{-18}$。

[单独复核](code/siftcross_audit.py) 取
$$
 \begin{array}{rr|r|r|r|r|r|r}
 q&u&\ell&\text{候选}&\text{素数}&C=1,\ L\le4096&\text{取用}&\text{同 top 异对}\\\hline
 251&478125&17&808&128&100&100&21\\
 1009&94125&251&964&149&126&12&0
 \end{array}                                                        \tag{5768}
$$
如 (5337) 遍历 $M=quf,\ 2^{40}<M<3\cdot2^{39}$，$f$ 奇、$P^+(uf)\le251$ 且 $P^+(uf)<q$。使用原 (5337) 同一素性、阶见证与 fibrekit 检验，按 $f$ 递增取前面相应个数。第一轮所有标签有 $17\mid M$，第二轮有 $251\mid M$。在共 5016 个无序异对及 112 个对角上直接验证 (5704) 第 2 种。另按 (5717) 对每个因子生成一次多项式 $C_s+(k-C_s)z$ 或 $C_s+(D_s-C_s)z$，小于等于切口与高于切口使用两个变量。与直接约数定义逐对比较 (5711)。将系数按双次数加总后，在第一轮用切口 7、深度 $4,3$，第二轮用切口 241、深度 $5,1$。第一轮高侧的 $11,13,17$ 三个坐标若全部入选也可用 (5713) 后的三坐标结论。两轮均有严格正的高阶价，逐项核验按双次数合并的 (5716)、(5720)、(5722) 与 $\mathcal T(f^\#)$ 保留项。所用上界保留真实标量 $G$，未靠全中段的大额常数通过样本。

### 7.2 末字母与重放

[复核收据](code/receipts/siftcross_audit.txt) 的 reserve 另对 $241<p\le1021$ 的 119 颗素数字母，取长度为 1 或 2 的所有组号不降串（含相同字母），共 7568 个。令来值取 1 至 128，$j=0,86,93,102,171,189,205$，$r\in P$ 不整除来值。直接按最小拒绝素数分类的和，与 (5752) 及只含 1、2 字母的 (5753) 下界比较。9191 个比较中 2193 个下界严格正。gram 行在 $q,\ell$、标签数、无序异对数之后给同 top、同 $\ell$ 方向、不同 3 方向的异对数，随后是以 $10^{30}$ 除回的六个上整值，分别为中心化方向总价、高阶部分、未扣保留层的 (5720) 右侧合计、带符号保留项、同 top 同方向整价和其保留项。此处第三个金额用方向列本身的 $V$，末两列用 $f^\#$。

从本目录执行，依赖 GNU C++17、GMP、Python 标准库。使用已提交的 [siftdir.txt](code/receipts/siftdir.txt)、[siftdir_var.txt](code/receipts/siftdir_var.txt)、[siftcost.txt](code/receipts/siftcost.txt)、[siftcost_edge.txt](code/receipts/siftcost_edge.txt)，其重放见对应文稿。每条脚本独立单路。
~~~sh
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 610000
ulimit -c 0
bash code/siftcross.sh | cmp - code/receipts/siftcross.txt
bash code/siftcross_pair.sh | cmp - code/receipts/siftcross_pair.txt
bash code/siftcross_pair.sh 41 | cmp - code/receipts/siftcross_dual.txt
bash code/siftcross_block.sh | cmp - code/receipts/siftcross_block.txt
timeout 7200 python3 -I -B -S code/siftcross.py | cmp - code/receipts/siftcross_prices.txt
timeout 7200 python3 -I -B -S code/siftcross_audit.py | cmp - code/receipts/siftcross_audit.txt
~~~


## 8. 给实际历史的强化与合计（P-GRH-93、98 续，PROVED）

### 8.1 top 仅部分相交也能扣款

在 (5607) 的同一可行点上，写 $\beta_{pt}$ 为 (5602) 的两线交点数，$\beta_{pp}=Q_p$。对每个 $q,\ell$ 的活跃端可另选一张有理矩阵
$$
 \rho\succeq0,\quad \rho_{pp}=1,\quad
      0\le\rho_{pt}\le\beta_{pt}/\min(Q_p,Q_t).
                                                                    \tag{5769}
$$
$\rho$ 与 (5301) 的份额分开。除 (5705) 的同标签指示外，还可取
$$
                  \rho_{pt}=\beta_{pt}/\max(Q_p,Q_t).               \tag{5770}
$$
确实，把本轮所有 top 线统一提升到最大 $Q_*$。在模 $Q_*$ 的两坐标取均匀概率，在 $j=1,\ldots,Q_*$ 上取计数测度。给第 $p$ 行用其提升线的示性函数乘 $[j\le Q_p]$，平方范数为 1。若 $Q_p\le Q_t$，两线在模 $Q_t$ 的交点数为 $\beta_{pt}Q_t/Q_p$，故内积等于 (5770)。这是所需的 Gram 证明。特别全体 $Q_p=q$ 时，相同 top 取 1，不同取 $1/q$。

把 $f^\#_{p\ell}$ 中的 $\delta_{\tau_p}$ 换成任意 Gram 为 $\rho$ 的单位向量，仍记其 (5710) 为 $Z^\#_\rho$。可以将 (5724) 的最后一项改为
$$
 -\sum_{q,\ell}\left[
       q^{-2}\sum_{S\in\mathfrak S_\ell}E_S(Z^\#_\rho)
          -\sum_{p:\,q_p=q}^\sigma y_p^2 H_{\ell,0}(v_p^*)\right]_+ .
                                                                    \tag{5771}
$$
**证明。** 由 (5607) 及 (5605)，异对的 $B_{p0,t0}$ 至多为 $C_{p0,t0}$ 乘 $1-\beta_{pt}/\min(Q_p,Q_t)$，因较小 $Q$ 在前。于是 (5704) 第一行对这对的每一个 $\ell$ 加项都可扣掉 $\rho_{pt}$ 份，均值付款保持原状。各个 $\ell$ 可以用不同的 $\rho$，因为每次扣的份额都不大于同一可扣比例。扣掉的异对价是含对角的 Gram 总和减去本轮本列的实际对角，且非负。用 (5716) 只保留部分 Gram，再与零取大即得 (5771)。每个 $q,\ell$ 可在不同 $\rho$ 的扣款间取大，与 (5705) 同标签矩阵相比也可逐列取优。计算只需 (5717) 已有的条件平均与 top 分列、单端对角。没有给普通 (4405) 增加这一项。

### 8.2 与 (5631) 的直接接口

沿用 [SHAREDNORM (5615)–(5623)、(5625)–(5631)](SHAREDNORM.md) 的同一四组、可行域及 10 列。组 0、1 完全按该文 §6.1，组 3 的权为零。组 2 只按 (5701) 选一份。本节只在该文的条件接口内替换组 2 的价格，不从 GRH 另推新估计。取该文公布的上界
$$
 \begin{gathered}
 Q'=.003209330057144010,\quad v=.000916771493375372,\quad
 z=.001450543439587601,\quad d_{10}=.158267629721354937,\\
 l_0=.000095757180879718,\qquad a=r_1^2=.000915824368320 .
 \end{gathered}                                                      \tag{5772}
$$
其中 $v,z$ 分别上界 (5620) 的 $z_2,z_1+z_2$。若 $m$ 为任意非负的组 2 平方价上界，选 $U=4/3,\ V=7/2,\ Z=3/20$，有
$$
 \begin{aligned}
  2\sqrt{az_1}+2\sqrt{mz_2}
    &\le a/U+m/V+U(z-v)+Vv,\\
 \mathcal J_{10}(\sqrt a,\sqrt m)&\le
   \frac{Z^2+Q'+a+a/U+U(z-v)+Vv}{2Z}+\frac{30}{7}m .
 \end{aligned}                                                      \tag{5773}
$$
第一步是两次平方非负，再用 $V\ge U$ 及 $U(z_1+z_2)+(V-U)z_2\le Uz+(V-U)v$。第二步用 $2Z\sqrt y\le Z^2+y$。所以 (5631) 的充分条件可取
$$
 \boxed{\quad
 \mathcal L_{10}(w)+\mathcal R_{10}^{\rm rem}
       +\frac{30}{7}m
       \le \frac{162191429053417817}{3000000000000000000}.
 \quad}                                                             \tag{5774}
$$
$\mathcal L_{10}(w)$ 是 (5630) 的未付内积，$\mathcal R_{10}^{\rm rem}$ 是该文非负远段净价。此处不另收 (4910) 的第一项，因为已按 (5630) 收剩余份额。若采用该文 (5623) 的准确根号和支撑，仍可更紧。

下表 $m=m_0+R$，$m_0$ 一栏乘 $10^{18}$ 上整，末栏乘 $10^{12}$ 下整。whole 取 (5725) 的 $R=\mathcal R_\nu$，Dcost 取 (5732) 的 $R=\chi\mathcal L_\nu^+$，可在一般 $\mathcal R$ 使用 $\nu=0,1$ 中所列的对应式。所有行均为 $K=4096$，组 2 的份额与 (5627) 一致。
$$
 \begin{array}{l|cc|r|r}
 &\text{行}&\nu&m_0&
  \mathcal L_{10}(w)+\mathcal R_{10}^{\rm rem}+\tfrac{30}{7}R\,
                                \text{ 的允许上界}\\\hline
 \text{whole}&A&0&11745473432927715&3726066400\\
 \text{whole}&A&1&12359255914884622&1095570049\\
 \text{whole}&B&0&11900260777985454&3062692064\\
 \text{whole}&B&1&12514043259942361&432195713\\
 \text{whole}&C&0&10240715134934980&10175030534\\
 \text{whole}&D&1&9944634154406366&11443949022\\
 \text{whole}&E&1&10141899067117587&10598527968\\
 \text{whole}&F&1&6345888632601376&26867144116\\
 \text{whole}&H&1&4569612034946726&34479758106\\
 \text{Dcost}&G&1&10228599316371484&10226955471\\
 \text{Dcost}&H&1&9918305911942455&11556784347
 \end{array}                                                        \tag{5775}
$$
特别 A、B 两行在组 2 **仍然付到 $K=4096$**，只保留至多三个赋值的条件平均，B 还要求它们满足 $b_s\le214$。这里的末栏不同于单独同 $b_*^2$ 比较的余量。$R$ 可以带符号，(5773) 中系数 $30/7$ 是精确值。没有假定 $R$ 为零。

### 8.3 独立数值复核（P-GRH-84 续，FINITE COMPUTATION）

[第二套分组程序](code/siftcross_blockcheck.py) 读 (4936) 的低表，按 (5336) 的几何和修正首幂重新生成 $W(e)$ 的直方图，封顶到 342。高组不调用 (5740)–(5742)，直接按字母数展开。设 $c_1=1,\ c_j=1/2\ (j\ge2)$，普通串的系数为 $c_j s^j$，增量为 $c_j((2s)^j-s^j)$。系数从 $j$ 起的尾和用几何式，首幂另补一半。因 $b\ge86$，$\lceil342/b\rceil\le4$，至多四个正长度档就已处理全部幂次。用 $2^{-90}$ 格重新生成 $s,r_q,u_q$ 的合计，端点平方不舍入，合计为 $2^{-450}$ 格。[复核收据](code/receipts/siftcross_blockcheck.txt) 的 20 个上界均不超过 (5766) 在打印前的值。

[合计程序](code/siftcross_joint.py) 对 $p=3,5$ 分别枚举模 $p,p^2,p^3$ 的全部原始线，实际提升到 $p^3$。用 $(1,j)$ 和 $(pj,1)$ 两张不重的表，分别在模 $p^a$ 和 $p^{a-1}$ 遍历 $j$。共 52、186 条，含对角的无序对 1378、17391 个，逐对验 (5770) 的内积与 (5769) 的数值界。另读 [sharednorm.txt](code/receipts/sharednorm.txt) 的 10 列，按有理数验证 (5774) 并合成 [余量收据](code/receipts/siftcross_joint.txt)。沿用 §7.2 的环境与限额。
~~~sh
timeout 7200 python3 -I -B -S code/siftcross_blockcheck.py | cmp - code/receipts/siftcross_blockcheck.txt
timeout 7200 python3 -I -B -S code/siftcross_joint.py | cmp - code/receipts/siftcross_joint.txt
~~~

## 9. 余缺（UNRESOLVED）

(5727)、(5733)、(5735) 是不同的拆法。应对同一批标签和同一份额用一行，不能把各行的余量相加，也不能凭任意样本把 $\mathcal R_\nu$ 或 $\mathcal L^+_\nu$ 判成非正。此次已不需要高阶方向分布假设。未付款的主要输入是若干低阶条件平均的带权平方和。每个 $\ell\mid r$ 都保留真实方向，即使其赋值不在 $S$ 中。其它 parity、未付份额及同轮交叉、别的轮与前后段仍按原 (12) 接口合计。下一步最有用的是在同一个 $q,\ell$ 中，对 (5717) 的低阶方向列和相应 top 子列同时给整数或 GRH 估计，先看 (5727) 的 D 行。
