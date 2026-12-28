# 从大指标到类数和单位格的一个加权和

## 1. 条件与算术对象（P-GRH-03、126 续 · CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

下文 $\log$ 为自然对数，$\lg=\log_2$。对每个奇数 $m\ge3,\ u,v\mid m$（有序），取 [SPLIT §§1–2](SPLIT.md) 的
$$
 K=\mathbb Q(\zeta_m,9^{1/u},25^{1/v}),\quad L=K(i),\quad
 d=uv\varphi(m),\qquad c=3^{1-1/u}5^{1-1/v},\quad
 S=\{p:p\mid30m\},\quad \kappa=1/(2d).
$$
$E=K,L$ 全虚，设次数 $2n$。$h_E$ 是理想类数。取 $n-1$ 个独立单位，用每对嵌入取一个的 $\log|\sigma_i|$，前 $n-1$ 个坐标计其平行体体积 $V_E$；$w_E$ 是所取单位生成的子群在全部单位中的指数（含扭部）。零维体积为 1。定义
$$
 R_E^S=\frac{h_E V_E\,2^{n-1}(2\pi)^n}{w_E\sqrt{|\Delta_E|}}
             \prod_{p\in S}\prod_{\mathfrak p\mid p}\left(1-\frac1{N\mathfrak p}\right),
 \qquad U=\frac{\log((R_K^S)^2/R_L^S)}{2d}.                         \tag{1182}
$$
同一 $S$ 用于两个域。$V_E,w_E$ 均按 [MULTIPLICITY §3.1](MULTIPLICITY.md) 可取。那里显示，去有限因子前的右端恰为 $\zeta_E$ 在 1 的留数。的确，该节 $\sum (N\mathfrak c)^s J_\mathfrak c$ 在 1 的留数是 $2h_EV_E/(2n\operatorname{covol}(\sigma\mathcal O_E))$，而 $\operatorname{covol}=2^{-n}\sqrt{|\Delta_E|}$，$d_r=2$。代入即得，与选取的单位无关。以下在 zeta 上写 $S$ 上标一律删去这些 Euler 因子。

对素数 $p\notin S$ 和整数 $r\ge1$ 令 $f_p(r)$ 为下列三条件同时成立的指示函数。
$$
     p^r\equiv3\bmod4,\qquad m\mid p^r-1,\qquad
     9^{(p^r-1)/u}\equiv25^{(p^r-1)/v}\equiv1\bmod p.                  \tag{1183}
$$
指数 $r$ 偶时恒为零。$f_p(1)$ 正好指示 (3) 中的未限定窗口的素数。置 $N_m=\lceil10\lg m\rceil$，令
$$
 \eta=U-\sum_{p\notin S}\sum_{r\ge3}\frac{f_p(r)}{r p^r},\qquad
 \boxed{\quad \mathcal R_{m,u,v}=U-
     \sum_{\substack{p\notin S\\p^5\le m^3}}\sum_{3\le r\le N_m}
                            \frac{f_p(r)}{r p^r}.\quad}                \tag{1184}
$$
$\mathcal R$ 每项是**有限**的数域数据、对数和有理数。局部扣款只需 $p<m$，不含任一个 $f_p(1)=1$ 的素数。$\eta$ 用于证明，级数绝对收敛。注意 $\eta$ 是有符号的量。

取 $J=2^{62},\ N=2^{\lfloor J/5\rfloor}$。对每对正奇数 $u,v$，写
$$
 a=\min(u,v),\quad m=[u,v],\quad k(a)=\max\{k\in\mathbb Z_{\ge0}:k!\le a^5\},
 \quad W(a)=a\,2^{k(a)},\quad
 \mathcal D=\{(u,v):a\ge N,\ m\le a^5\}.
$$
**新的充分条件。** 在 [AXISDIV §1](AXISDIV.md) 保留第 1 项，即任选 [REPORT §3.2](REPORT.md) 的一个已证前缀及相应剩余额度，用 (336) 验证到 $2^J$。其第 2 项 (1066) 可整体换成
$$
 \boxed{\qquad
 \liminf_{b\to\infty}\sum_{\substack{(u,v)\in\mathcal D\\[u,v]\le b}}
                   W(a)\mathcal R_{[u,v],u,v}\ \le\ 3\cdot10^{-12}.
 \qquad}                                                               \tag{1185}
$$
前面所列 GRH 加这两项推出原 (12)，从而推出 (N)。两个输入都 **OPEN**，并未大幅缩短有限段。新条件不含 $p$ 的真实阶、top 或历史，不主张它比 (1066) 弱。§§3–4 证明误差、负部和从 (1185) 到 (12) 的常数。§5 证明若在 (1184) 只扣 $p\le\sqrt m$，甚至只漏掉 §5 一族三次幂，则 (1185) **必失败**。这不是原 (12) 的反例。

## 2. 有限修正来自哪些 Euler 项

在 $G=\operatorname{Gal}(L/\mathbb Q)$ 记 $z$ 为固定 $K$ 而变 $i$ 号的中心元。由 [SPLIT §2.1](SPLIT.md)，$G$ 为 $((\mathbb Z/u\times\mathbb Z/v)\rtimes(\mathbb Z/m)^\times)\times C_2$，单位对两坐标同乘。$p\notin S$ 时取 $g_p$ 为任一 Frobenius。三部分幂基的判别式均在 $p$ 可逆，模 $p$ 展开到代数闭包就是所有根的选择。$p^r$ 次方固定 $\zeta_m$ 当且仅当 $m\mid p^r-1$，此时固定 $9^{1/u},25^{1/v}$ 的条件就是 (1183) 最后一项。因此
$$
 \mathbf1_{g_p^r=z}=f_p(r),\qquad
 \frac{\log\zeta_K^S(s)}d-\frac{\log\zeta_L^S(s)}{2d}
       =\sum_{p\notin S}\sum_{r\ge1}\frac{f_p(r)}{r p^{rs}}\quad(s>1).
                                                                         \tag{1186}
$$
事实上两个归一化系数分别是 $g_p^r\in\{1,z\}$ 和 $g_p^r=1$ 的指示函数。$p\in S$ 的未删系数按 [SPLIT (5)](SPLIT.md) 非负，在同一归一化下至多 1，因 $\sum_{\mathfrak p\mid p} f_\mathfrak p\le d$（这里 $f_\mathfrak p$ 为剩余次数）。

另有一种只用 zeta 值的校验式。任取正奇数 $k$，$F_k(g)=\mathbf1_{g^k=z}$ 在同一循环子群的生成元上常值，因为 $z$ 阶为 2。对全部循环子群从大到小递推
$$
 B_k(H)=F_k(\text{任一生成元})-\sum_{\substack{T\supsetneq H\\ T\ {\rm cyclic}}}B_k(T).
$$
于是 $F_k(g)=\sum_{H\ni g}B_k(H)$，$B_k$ 在共轭子群上相同。对 $g$ 取共轭平均，将 $\mathbf1_{g\in H}$ 换成其在 $G/H$ 的固定点比例。对 $p\notin S$，该比例在 $g_p^r$ 处恰为 $\log\zeta_{L^H}^S$ 的 $p^r$ 系数乘 $r/[G:H]$。具体地，$\mathcal O_{L^H}/p$ 注入 $\mathcal O_L/p$，因为 $p\mathcal O_L\cap L^H=p\mathcal O_{L^H}$。扩到 $\overline{\mathbb F}_p$ 后，后者为按 $G$ 标号的函数环，前者嵌入按右乘 $H$ 不变的函数，维数均为 $[G:H]$，故相等。剩余次数是 $g_p$ 左乘的循环长度。这里即使 $p\mid |H|$ 也不需要模 $p$ 除以 $|H|$。

对奇数 $k\ge3$ 设 $A_k=\sum_H B_k(H)\log\zeta_{L^H}^S(k)/[G:H]$，求和只用循环子群。于是
$$
 \eta=U+\sum_{\substack{k\ge3\\k\ {\rm odd}}}\frac{\mu(k)}k A_k,\qquad
 \left|\sum_{\substack{k>N_m\\k\ {\rm odd}}}\frac{\mu(k)}k A_k\right|
                                  \le 3\,2^{-N_m}.                       \tag{1187}
$$
按 $A_k=\sum_{p\notin S,r\ge1} f_p(kr)/(r p^{kr})$ 展开。对于每个奇数 $n\ge3$，$\sum_{1<k\mid n}\mu(k)=-1$，故得 (1184)；偶数系数为 0。绝对收敛和尾界用 $\sum_{t\ge2}t^{-k}\le 2^{-k}(1+2/(k-1))$ 和 $1/(1-2^{-k})$。**辅助域仅在绝对收敛区用，不对它们假设 GRH。** 不需要用 (1187) 才能定义或计算 (1184) 的有限式。

## 3. 从留数向下看有限高度（P-GRH-03 续）

文献核对范围同 [SPLIT §1](SPLIT.md)；对照了基线 P205、P206 及本分支 SPLIT、LOGSPLIT、LAYERS、MULTIPLICITY。没有从未核的 Mertens 常数或类数估计引用结论。下证这里需要的核及其两个方向的误差。实数 $y\ge2^{16}$，定义
$$
 g_y(t)=
 \begin{cases}1&t\le y,\\(1+\log(t/y))y/t&t>y,\end{cases}
 \quad H_y=\sum_{p\notin S} f_p(1)\frac{g_y(p)}p,\qquad
 E_y=\int_0^1\left(1-\frac{y^{-t}}{(1+t)^2}\right)\frac{dt}t
                   -\int_1^\infty\frac{y^{-t}}{(1+t)^2}\frac{dt}t .
$$
则
$$
 \boxed{\ H_y=\eta+\kappa(E_y-J_y)+Z_y+D_y,\quad
 \begin{array}{rl}
 0\le J_y&\le1/(4y\log y),\\
 |Z_y|&\le\log(64dc)/(\sqrt y\log y),\\
 0\le D_y&\le2|S|/y+4y^{-2/3}.
 \end{array}\ }                                                       \tag{1188}
$$
且 $0<E_y\le\log\log y+1+2/\log y$。这只在 $Z_y$ 处用本三元组 $(m,u,v)$ 对应的 $\zeta_K,\zeta_L$ 的 GRH。

**证明。** 置 $h_y=1-g_y$，$C(n)=c_K(n)/d-c_L(n)/(2d)$ 用 [SPLIT (5)](SPLIT.md)，包括 $S$。对实数 $s>1$，$1<b<s$，
$$
 \sum_{n\ge2} C(n)n^{-s}h_y(n)
   =\frac1{2\pi i}\int_{(b)}\!
 \left(-\frac{\zeta_K'}{d\zeta_K}+\frac{\zeta_L'}{2d\zeta_L}\right)(w)
                B_s(w)\,dw,\qquad
 B_s(w)=\frac{y^{w-s}}{(s-w)(1+s-w)^2}.                                  \tag{1189}
$$
确实对 $t>0$，$1/(z(1+z)^2)=1/z-1/(1+z)-1/(1+z)^2$ 乘 $(t/y)^z$，在 $\Re z=s-b$ 上合起来反演。向左或向右闭合取留数，$t=y$ 时积分为零；在 $\Re w=b$ 上绝对收敛。这里用 [SPLIT (6)](SPLIT.md) 展开算 (1189)。两个全虚域的归一化 Gamma 项抵消，常数的积分为 $h_y(1)=0$；$1/(w-r)$ 的积分为 $B_s(r)$，因其奇点在左，核的奇点均在右。逐对积分可按 SPLIT §3.2 的三段论证：对于固定 $s,b$，$|B_s(b+it)|\le 8(1+(s-b)^{-3})/(1+t^2)$。在 $|\Im\rho|>4(1+b)$ 时，两倒数和于 $|t|\le|\Im\rho|/2$ 至多 $8(b+|t|)/|\Im\rho|^2$，于 $|t|\ge2|\Im\rho|$ 至多 $4/|t|$，中间每项受 $( (b-1)^2+(t\pm\Im\rho)^2)^{-1/2}$ 控制。故由 (6) 上文的 $\sum\log(10|\rho|)/|\rho|^2<\infty$ 即够；有限段没有极点在直线上。得
$$
 \kappa(B_s(1)+B_s(0))-\frac1d\sum_{\rho_K}B_s(\rho_K)
                  +\frac1{2d}\sum_{\rho_L}B_s(\rho_L).
$$
**GRH 使用处。** 对本三元组的两域用上述 GRH，零点实部都是 $1/2$。按 SPLIT §2.3 的重数包含，取模后零点系数只需 $1/(2d)$ 乘整个 $L$ 的多重集。对 $s\ge1$，
$$
 |B_s(1/2+i\gamma)|\le y^{1/2-s}\frac{2}{1+\gamma^2},\qquad
 \frac1{2d}\sum_{\rho_L}\frac2{1+\gamma^2}\le\log(64dc)
$$
由 (8) 取 $\beta=1,\ s_0=3/2,\ d\ge2,\ \pi>3$。从 $s=1+\sigma$ 到 $\infty$ 积分再令 $\sigma\downarrow0$，零点绝对可积，贡献满足 $Z_y$ 界。$B_s(0)$ 的积分为 $J_y=\int_1^\infty y^{-s}ds/(s(1+s)^2)$。在完整的两域对数差中减去上述 (1189) 的积分，左边得到 $\sum_{n\ge2} C(n)g_y(n)/(n\log n)$（极限由绝对收敛）。右边 $B_s(1)$ 的积分和两域对数的发散部分合并为
$$
 \kappa\lim_{\sigma\downarrow0}
  \left(-\log\sigma-\int_\sigma^\infty\frac{y^{-t}}{(1+t)^2}\frac{dt}t\right)
                   =\kappa E_y.
$$
$E_y$ 为正，因第一段即使去掉指数衰减也有 $\log2+1/2$，第二段至多 $1/(4y\log y)$。第一段在 $1/\log y$ 处切开，左段的被积函数至多 $\log y+2$，右段至多 $1/t$。这给出所述上界。

最后对 $S$ 以及其外的高次幂，左边移走 $g_y$ 加权项，右边从完整留数改用 $\eta$。留下的 $D_y$ 正是这些系数乘 $h_y$ 后的和。每个 $S$ 中的素数所费至多 $\sum_{p^r>y}p^{-r}\le2/y$。其余只可能 $r\ge3$。对 $p\le y^{1/3}$ 的部分也逐颗至多 $2/y$，对 $p>y^{1/3}$ 则共至多 $\sum_{t>y^{1/3}}(2/3)t^{-3}\le 2y^{-2/3}$，含首项再积分。得 (1188)。

## 4. 误差的加总及充分性

对 $\mathcal D$ 的每个三元组取 $y=m^{10}$，(1188) 给
$$
 \sum_{\mathcal D} W(a)|H_{m^{10}}-\eta|\ <\ 2000 N^{-1/2}.                \tag{1190}
$$
下面逐个列常数。记 $T=\lg m\ge \lg a\ge2^{59}$。若 $k>.1\lg a$，则 $\lg k>55$，用 $\log(k!)\ge k\log k-k$ 得 $k!>a^5$，故 $W(a)\le a^{1.1}$。有 $\varphi(m)^{-1}\le 3m^{-15/16}$，因为 $3,5,7$ 三项的积 $(3/2)(5/4)(7/6)<3$，从 $t=11$ 起 $t/(t-1)\le t^{1/16}$。又
$$
 \log(10\log m)+2\le m^{1/16},\quad
 \log(64dc)\le 10\log m,\qquad |S|\le T+3 .
$$
首式由 $\log(10T)+2\le T\le 2^{T/16}$，次式用 $d\le m^3$。因而 $\kappa(E_y+J_y)\le 3m^{-7/8}/(uv)$，其余两项的模之和至多 $m^{-5}+2(T+3)m^{-10}+4m^{-20/3}\le 3m^{-7/8}/(uv)$。写排序后的 $(u,v)$ 为 $(gi,gt)$，$(i,t)=1,\ i\le t$，则 $a=gi,m=git$。支付 $N^{1/2}\le(gi)^{1/2}$ 后，所需上界为
$$
 2\cdot6 \sum_{g\ge1}g^{-51/40}
       \sum_{i\ge1}i^{-11/40}\sum_{t\ge i} t^{-15/8}
             <2\cdot6\cdot5\cdot8\cdot3<2000 .
$$
这里末和至多 $3i^{-7/8}$。因此 $\eta$ 的加权负部可和，$\mathcal R$ 逐项更大，负部也可和。在 (1185) 取 $\liminf$ 不会用某个取极限顺序隐藏负无穷。

对完整修正还可定量比较，
$$
    0\le \sum_{\mathcal D} W(a)(\mathcal R-\eta)<2^{-100}.                \tag{1191}
$$
先去掉 $r>N_m$，逐项至多 $3\cdot2^{-N_m}\le3m^{-10}$（用 (1187) 下方的几何和），每个 $m$ 至多 $m^2$ 对，乘 $m^{1.1}$ 后从 $N$ 起和小于 $2^{-200}$。其余遗漏处 $p>m^{3/5},\ m\mid p^r-1$，又 $m=[u,v]$，故固定 $p,r$ 最多有 $\tau(p^r-1)^2$ 对。若 $H=\lg n\ge2^{59}$，则
$$
 \tau(n)\le(H+1)^{2^{42}}n^{1/42}\le n^{1/40}.
$$
因素数 $t>2^{42}$ 的分量 $e+1\le2^e\le t^{e/42}$，且 $1/42+60/2^{17}<1/40$，$\lg(H+1)/H$ 递减。此处 $p^r-1\ge m$。故遗漏总和至多
$$
 \sum_{p>N^{3/5}}\sum_{r\ge3}p^{11/6-19r/20}
 \le 3\sum_{t>N^{3/5}}t^{-1-1/60}
 \le 183 N^{-1/100} <2^{-200}.
$$

回到原检验。只用 [AXISDIV §1.1](AXISDIV.md) 的有限段和 [EARLYFIFTH (1053)](EARLYFIFTH.md) 的 $Y_p\le X^{1/5}$ 部分，GRH 使用点及三元组与这两节逐项相同。对 $j\ge J,\ X=2^j$ 中剩下的 $p$，按 9、25 的顺序取
$$
 u=M/h,\qquad v=M/g,\qquad Y_p\le a,\qquad
  a>X^{1/5},\quad [u,v]=m\mid M<X<a^5 .
$$
所以 $(u,v)\in\mathcal D$，且 $p\le2X\le m^{10}$，$f_p(1)=1$。注意这里 $M=(p-1)/2$，$m$ 奇。按 [TRIM §1](TRIM.md) 的单颗检验，$I(r_p)\le 2^{\omega(M)}\le 2^{k(a)}$，因为 $\omega(M)!\le M<a^5$。于是对任何首次越线整轮，剩余这些颗的检验内积总额至多
$$
 \frac{35}2\sum_p I(r_p)\frac{Y_p}{M}
   \le\frac{105}2\sum_{\mathcal D} W(a)H_{m^{10}}
   \le\frac{105}2\big(3\cdot10^{-12}+2000N^{-1/2}\big)
   <.00000000017 .                                                       \tag{1192}
$$
前一不等式只用 $1/M\le3/p$，每颗一次；后一不等式由 (1185)、(1190)、$\eta\le\mathcal R$，用有限部分和后令上端趋无穷。GRH 的新使用只有 (1188) 上述 $(m,u,v)$ 两域。按 (1067) 同一份预留可付，故 (12) 成立。这里并不需要 $I(r_p)Y_p/M$ 能直接控制原始平方和，而是用首次越线的有界检验函数。

### 4.1 有限算术和究竟测了什么

同一假设与 $\mathcal D$ 下有更直接的双侧对照
$$
 \sum_{\mathcal D} W(a)\left|\mathcal R_{m,u,v}
       -\sum_{\substack{p\notin S\\ m<p\le2m^5}}\frac{f_p(1)}p\right|
                                                     <2^{-100}.         \tag{1193}
$$
这里每个模数只用到 $2m^5$，也没有接续 $m^{10}$ 的空白区。证明取 $y=2m^5$。对任意 $P\ge y,\ \log P\ge20$，由 [LOGSPLIT (1144)](LOGSPLIT.md)（同一 $(m,u,v)$ 的 $\zeta_K,\zeta_L$ 的 GRH），在 $P$ 后漏掉的 $H_y$ 至多
$$
 \frac yP\frac{2+2(1+\log_2(P/y))\log 2}{\log P}
      \left(\frac{.507}d+\frac{3.141\log(64dc)}{\sqrt P}\right).          \tag{1194}
$$
这是按 $(2^iP,2^{i+1}P]$ 分段，以 $P_i=2^iP$ 和 $(1+\log(P_i/y))y/P_i^2$ 作段内上界；$\sum 2^{-i}=\sum i2^{-i}=2$。取 $P=y$，主项 $\le1/d$，误差 $\le26m^{-5/2}$。小于等于 $m$ 的 $f_p(1)$ 消失。(1188) 在此取值时 $|Z_y|\le 2m^{-5/2}, D_y\le m^{-5/2}$，故换 $\eta$ 与尖截断的误差至多
$$
           6m^{-7/8}/(uv)+30m^{-5/2}.
$$
前者加权和同 (1190)，后者按每 $m$ 至多 $\tau(m)^2\le m^{1/20}$ 对，$\sum_{m\ge N}30m^{-1.35}\le120N^{-.35}$。再用 (1191) 证明中的 $2\cdot2^{-200}$，得 (1193)。因此该加权算术和收敛与这个**允许约数重计**的素数和收敛等价。它并非对 (12) 的必要条件。

(1188) 在 $y=m$ 时零点模上界仍为 $\log(64dc)/(\sqrt m\log m)$。在 $u=v=m$ 就算只留此项，乘 $W(m)$ 后上界本身趋向无穷。改用 (1193) 时，所缺是 $m<p\le2m^5$ 中两根同时分裂的加权量。若逐个 $m$ 仅用进程 $p\equiv1\bmod m$，对所有整数照收，连 $2m+1$ 一项的上界乘 $W(m)$ 都不趋零。直接使用 (3) 或 (1144) 的误差，在 $X$ 与 $m^2$ 同级的窗也损失至少常数。以上逐项放大不能给出 (1185)；没有证明 GRH 逻辑上不能蕴涵它。特别地，(1182) 的单位格和类数都是**原来的域**的，不能用局部更换底数所得的 Euler 表替代这些留数。

## 5. 一个会发散的缩短法

若把 (1184) 的 $p^5\le m^3$ 换成 $p^2\le m$，其余照旧，**(1185) 左边为正无穷**。对每个充分大的 $p\equiv7\bmod12$ 取
$$
                  u=v=m=(p^2+p+1)/3 .
$$
则 $m$ 奇，$p\notin S$，$m<p^2$，$m\ge N$ 从 $p>3N$ 起必成立。$p^3\equiv3\bmod4$ 且 $(p^3-1)/m=3(p-1)$，故 $f_p(3)=1$。从 $p\ge31$ 起 $p^5\le m^3$。新截断漏下原先扣掉的正项，乘 $W(m)$ 后至少 $m/(3p^3)>1/(9p)$。这样的 $p$ 的倒数和发散，只要在 (1186) 用 $(m,u,v)=(3,1,1)$，$s\downarrow1$ 时左边发散如 $-\frac14\log(s-1)$ 加有界量，$r\ge3$ 绝对可和，$f_p(1)$ 就是这个剩余类。这一发散不用 GRH。原 (1184) 的加权负部在 §§3–4 的 GRH 下可和，故无从抵消。即使仅仅缺失本族的三次幂，也有同样结论。直接取未修正的 $U$ 当然也不行。

### 5.1 数值复核与重放

本目录运行

~~~sh
for n in 18 30 31
do
    bash code/zetar.sh "$n"
    cmp ".work/zetar$n.csv" "code/receipts/zetar$n.csv"
done
python3 -I -B -S code/zetar.py | cmp - code/receipts/zetar.txt
python3 -I -B -S code/zetacheck.py | cmp - code/receipts/zetacheck.txt
~~~

* 取 $3\le m\le41$ 奇，$u,v\mid m$ 且 $[u,v]=m$ 或 $u=v=1$，共 118 个三元组。在 $2^{18}$ 内 23000 颗素数与 fibrekit 逐颗复核，31627 个带重数的命中。再分别筛到 $P=2^{30},2^{31}$，共 54400028、105097565 颗，$3\bmod4$ 的分别 27200932、52549599 颗（人数含 3，求和不含）。三次 C++ 用 CPU .008、22.681、43.600 秒以内，峰值 2824 KiB。用 $y=2^{16},2^{20},2^{23},2^{25}$ 的 $H_y$ 到 $P$，按 (1194) 和 (1188) 得八个闭区间取交。这里数值区间有条件地依赖所列 118 组的两个域的 GRH。
* 有理误差。$\log 2$ 及 $1\le x=p/2^{\lfloor\lg p\rfloor}<2$ 的 $\log x$ 用 $2\operatorname{atanh}((x-1)/(x+1))$ 前 17 项，向下到 $2^{-52}$ 的整数网格；真自变量至多 $1/3$，幂乘一次的误差以格计从 $e$ 至多变成 $e/3+2$，级数尾小于 1 格。至 $2^{31}$，每个所需对数累积损失小于 $2^{12}$ 格。改到 $2^{-64}$ 收费网格左移 12 位，加 $y$ 的二进位数再除以 $p^2$。$y\sum_{t>y}t^{-2}\le1$，总损失小于 $2^{31-64}+2^{13-52}<10^{-9}$。各项模乘小于 $2^{62}$，累计和用 128 位。Python 对 $E_y$ 第一段将 $y^{-t}$ 展至 96 次，用 $\int_0^1t^{i-1}/(1+t)^2\,dt$ 的分部积分递推，余量至多 $(\log y)^{97}/(97\cdot97!)$，第二段用 $1/(4y\log y)$，对数和平方根都用有理包围。
* 对 $(3,1,1)$ 再独立按模 60 的 16 个单位类求和。$1_{p\equiv7\bmod12}=(1+\chi_3)(1-\chi_4)/4$ 对 $p\notin S$ 成立，两个实非平凡符号在 $1\bmod 3,1\bmod4$ 取 1。对奇幂保号、偶幂乘积为 0。故 $4U$ 是 $\log(4/15)+\log L^S(1,\chi_3)-\log L^S(1,\chi_4)-\log L^S(1,\chi_3\chi_4)$，由 Euler 因子和右极限，$4/15$ 来自有理主项。这三个值按 200000 整周期求，部分和模至多 16，尾至多 $16/(60\cdot200000)$，正性也由包围验证。高次幂扣到 $p\le2^{16}, r\le21$，剩余用每颗 $2p^{-23}$ 与大素数共 $2^{-32}$。所得 $\eta\in[-.243169727,-.243167587]$ 含于前述八区间交。这次独立复核不需要 GRH。
* 另核了四个群共 16000 次指示函数展开、402 个 Möbius 系数。$p^r\le2^{30}$ 的未扣幂按 (1183) 直接计，共 1010 项，余量至多 $4\cdot 2^{-20}$ 同 (1188) 的尾估。下表为外包，全部行见收据。有限和列由高次幂差与 $\eta$ 推出，没有独立计算大数域的类数。

|$(m,u,v)$|$\eta$|$\mathcal R$|
|---|---:|---:|
|$(3,1,1)$|$[-.243781564,-.242662824]$|$[-.242730847,-.241608291]$|
|$(19,19,19)$|$[-.000449514,-.000066805]$|$[.000773449,.001159973]$|
|$(39,39,1)$|$[.000091791,.000438722]$|$[.000091963,.000442710]$|
|负、跨零、正|104、13、1|103、13、2|

$(19,19,19)$ 有 $7^3$，单项 $1/(3\cdot7^3)>.00097$，已足以变号。§5 取 $p\le10^6$ 共 19667 颗，漏掉的 $\sum m/(3p^3)>.065151760$，这里连同不受 $p^5\le m^3$ 扣款的起首 7 和 19 一起相对**全**幂校正计算。均非 $\mathcal D$ 内部的大模数数据，不能据此判定 (1185)。
