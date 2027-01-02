# 用同一个共同约数同时筛两端

## 1. 付费对象和桥段里的用法（P-GRH-98 续，PROVED）

本篇 §§1–6 完全不用零点假设。§6 的新表只算 $241<q<2^{24}$。保持原 schedule C、[D-CRIT §10 (12)](../../wave4/rounds/R01/S1-A-D-CRIT/report.md)、真实新旧全体历史和每颗一次选定的目标。沿用 [REPORT §3.1.1](REPORT.md) 的 $M,h,g,D,q,a,r,C,\Gamma,\kappa,I,Z$。在本篇范围 $\kappa_q=1$。取
$$
 \begin{split}
 \mathcal P_q=\{p>2^{41}:&\ p\equiv3\bmod4,\ p\text{ 为素数},\
       M=(p-1)/2,\ 3\mid M,\ P^+(M)=P^+(D)=q\},\\
 v_p&=M/q^{v_q(M)},\qquad y_p=I(v_p)/M,\qquad
 J(d)=d/I(d)=\sum_{e\mid d}j(e).
 \end{split}                                                       \tag{3970}
$$
此处 $v_p$ 是去掉全部 $q$ 幂后的乘子。奇素数 $\ell$ 上 $I(\ell)=4/3$（$\ell\le31$）或 $2$（$\ell>31$），$I(d)$ 乘遍不同素因子。$j$ 为 [FIRSTSIEVE (3484)](FIRSTSIEVE.md) 的非负积性函数，$j(1)=1$。$J$ 对整除单调不降。对 top 段 $B$ 定义
$$
 \mathcal A(B)=\sum_{q\in B}\sum_{p,p'\in\mathcal P_q}
       y_p y_{p'}J((v_p,v_{p'}))
 =\sum_{q\in B}\sum_{e\ge1} j(e)
        \left(\sum_{p\in\mathcal P_q:\ e\mid v_p} y_p\right)^2 .
                                                                    \tag{3971}
$$
$q$ 只取素数，$(v,v')$ 表示 gcd。和式含对角和所有有序对，无穷正项和按有限部分和的上确界解释。等式对有限表按 $J$ 展开，再取极限。§6 给出的可核数值为
$$
 \begin{array}{c|r}
 B & 10^{18}\mathcal A(B)\text{ 上界}\\\hline
 (241,9973] &49190072955299131\\
 (9973,2^{24})&33673178319733561\\
 (241,2^{24})&82863251275032692
 \end{array}                                                       \tag{3972}
$$
另有 28 段可各自调用。[FIRSTSIEVE (3484)](FIRSTSIEVE.md) 直接给出，在 $s=10$、活跃零型、每颗权不超过 $1/C$ 时，原历史下命中比例的按轮直和范数**平方**至多 $\mathcal A(B)$。$C$ 可大于 1。这里 $s=10$ 只在识别实际类型时使用。

**还可直接用于所有类型的算术和。** 在 [REPORT (3750)](REPORT.md) 的 $\mathcal B\setminus E_0$ 内，记 $K_{pp'}$ 为 $G_0$ 中同一 $q$ 下这一个有序对的完整项，保留两轴的 $Z$ 折扣。限定 $q\in B$，置
$$
 A_{pp'}=
 \begin{cases}
 y_py_{p'}J((v_p,v_{p'}))&p,p'\in\mathcal P_q,\\
 0&\text{其余}.
 \end{cases}
 \qquad
 G_0(B)\le b_B+\sum_{q\in B}\sum_{p,p'}[K_{pp'}-A_{pp'}]_+
 \quad(b_B\ge\mathcal A(B)).                                       \tag{3973}
$$
逐对用 $K\le A+[K-A]_+$，然后用 (3971)。$p,p'$ 不需要实际有零型目标。若二者在 $\mathcal P_q$ 且均有 $C=\Gamma=1$，则 $r_p=v_p$，$y_p=I(r_p)/D_p$，故正部为零。$3\nmid M$、$P^+(M)>q$ 等未纳入 (3970) 的端点在 (3973) 留原价。

另有保留真实历史的做法。对本段所有标签取
$$
 \rho_p=\begin{cases}
 I(v_p)/(C_p\Gamma_p I(r_p))&p\in\mathcal P_q,\\
 0&\text{其余}.
 \end{cases}
 \qquad
 G_*(B)=\sum_{q\in B}\sum_{p,p'}(1-\rho_p)(1-\rho_{p'})K_{pp'} .
                                                                    \tag{3974}
$$
因 $v_p/r_p\mid C_p$、$I(v_p)/I(r_p)\le v_p/r_p$、$\Gamma_p\ge1$，有 $0\le\rho_p\le1$。在 $\rho$ 份的 (1875) 中舍去 $Z$，用
$\rho_p\Gamma_p I(r_p)/D_p=y_p$（$p\in\mathcal P_q$）和 $J((r_p,r_{p'}))\le J((v_p,v_{p'}))$ 得平方价至多 $b_B$。剩余份保留 $Z$，故实际范数至多 $\sqrt{b_B}+\sqrt{G_*(B)}$。这与 [LOWDIRECT (3865)–(3867)](LOWDIRECT.md) 用法相同，只对同一历史下的实际函数用三角不等式。$K$ 不需半正定，也不由这一范数界反推 $G_0(B)$。

## 2. 先规定共用的正权，再扣去筛掉的两端（P-GRH-98 续）

取
$$
 R=105,\quad \mathcal L=\{11,13,17,19,23\},\quad P_*=241,\quad P_1=9973,
 \quad u=427/40,\ N=40u,\ b_p=\lceil u\lg p\rceil,\quad
 L(n)=\sum_{p^\nu\Vert n}\nu b_p.                                   \tag{3975}
$$
写 $M=eqf$。为放宽 (3971)，$e,f$ 都可取所有 $q$-smooth 奇数，允许含 $q$，含 1。$M\ge2^{40}$ 强迫
$L(f)\ge i=[N-b_q-L(e)]_+$。定义
$$
 \begin{split}
 W(e)&=j(e)I(e)^2/e^2,\qquad I_{a,r_0}(f)=
          \prod_{\ell\mid f,\ \ell\nmid(a,r_0)}I(\ell),\\
 W(\ell)&=\frac{I(\ell)}\ell\left(1-\frac{I(\ell)}{\ell}\right),
 \qquad W(\ell^\nu)=\frac{I(\ell)}{\ell^\nu}(1-1/\ell)\quad(\nu\ge2).
 \end{split}                                                       \tag{3976}
$$
$W$ 是积性函数。因 $I(v_p)\le I(e)I_{eq,R}(f)$，$e$ 端权为 $q^{-2}W(e)$，$f$ 端权为 $I_{eq,R}(f)/f$。初始端点都要求 $3\mid eqf$ 且 $(2eqf+1,R)=1$。每个 $M$ 至多给一个 $p$。这正是 (3485) 的正项放宽。

继续作两层放宽，**均在筛的平方展开以前**。

1. $P_*<p\le\min(q,P_1)$ 时，$e$ 中 $p^\nu,\nu\ge1$ 的权增至 $2/p^\nu$。$f$ 中也是 $2/p^\nu$。$q\le P_1$ 时所有素因子至 $q$ 为止。
2. $P_1<q<2^{24}$ 时，把 $(P_1,2^{24})$ 内素数按相同 $b_p$ 和相同 $\lceil\lg p\rceil$ 分组，按大小排列，$q$ 所在组也整组放入。$e,f$ 的每个高组乘子各自换成该组素数的有限有序串，含空串。令 $H_0=2^{60}$，每个字母 $p$ 赋权 $\alpha_p$，外部 top 的 $q^{-2}$ 换为 $\omega_q$，其中
$$
 \alpha_p=H_0^{-1}\lceil2H_0/p\rceil,\qquad
 \omega_q=H_0^{-1}\lceil H_0/q^2\rceil .                            \tag{3977}
$$
一串按乘积计重、长度相加。每个原高组乘子至少有一个排列，而且 $(2/p)^\nu\ge2/p^\nu$。各组实测 $\sum\alpha_p<1$，故各串总权有限。小组 $q\le P_1$ 仍取 $\omega_q=q^{-2}$。到这里所有列使用**同一份**放大后的 $e$ 权 $W^*$ 和 $f$ 权，下文 $e,f$ 在需要处都带着串的标记。

固定 $e,q$，写 $a=eq$。令 $T$ 为上述初始端点的 $f$ 总权，$D_\ell$ 为再加 $\ell\mid2af+1$ 的总权，$C_{\ell t}$ 为再加 $\ell t\mid2af+1$ 的总权。门槛仍为 $i$。记 $D_\Sigma=\sum_{\ell\in\mathcal L}D_\ell$，$C_\Sigma=\sum_{\ell<t\in\mathcal L}C_{\ell t}$。设 $U$ 为避开 $\mathcal L$ 的总权。对两端 $f,f'$ 记被拒绝的总次数为 $m$，两端在同一素数处可贡献两次。用
$\mathbf1_{m=0}\le1-m+\binom m2$，求和即得
$$
 U^2\le T^2-2T D_\Sigma+D_\Sigma^2+2T C_\Sigma.                    \tag{3978}
$$
其中 $D_\Sigma^2$ 来自两端各一次，$2TC_\Sigma$ 来自同一端两次。在 $\mathcal L$ 上与 $e$ 不互素的筛位自动给零。于是令
$\langle F\rangle_B=\sum_{q\in B}\omega_q\sum_e W^*(e)F(q,e)$，
由 (3978) 与平方范数三角不等式有
$$
 \boxed{\quad
 \mathcal A(B)\le
 \langle T^2\rangle_B-2\sum_\ell\langle T D_\ell\rangle_B
 +\left(\sum_\ell\sqrt{\langle D_\ell^2\rangle_B}\right)^2
 +2\sum_{\ell<t}\langle T C_{\ell t}\rangle_B .
 \quad}                                                            \tag{3979}
$$
只在每个最终计价段内用三角不等式。两端使用同一个 $e$。特别地，$e=1$ 的门槛为 $N-b_q$，$L(e)\ge N-b_q$ 时门槛为零且 $f=1$ 的质量必须保留。后一个区域里，若只从 $f$ 剥离一个或多个大因子，就会留下没有可剥离因子的项。式 (3979) 持续跟踪共同乘子的余类，因而这两端都能使用同样的额外筛。

同端双拒绝项 $\langle T C_{\ell t}\rangle_B$ 中，仅在 $C_{\ell t}$ 一端可把 $R$ 换为 3，同时去掉对 5、7 的筛和它们在 $I_{a,R}$ 的去重，记所得端点为 $\widetilde C_{\ell t}$。另一端 $T$ 用与 $a$ 模 3 相同的全部模 $R$ 输入的最大值作上界。这样只需模 $3\ell t$ 的共同分布。其他三项依次用模 $R$、$R\ell$、$R\ell$。负项保留 $R$ 的每一位及 $\ell$ 的实际拒绝类。

## 3. 逐素数计算和有向取整（P-GRH-98 续）

用 $F_{r_0,h}(i,a)$ 表示端点列，$H=r_0h$，模 $H$ 存表。$(r_0,h)$ 依次为 $(105,1),(105,\ell),(3,\ell t)$。未加任何素因子时，仅在 $i=0$ 取
$$
 \mathbf1_{3\mid a}\mathbf1_{(2a+1,r_0)=1}\mathbf1_{h\mid2a+1}.
                                                                    \tag{3980}
$$
每个小素数 $p\le P_*$ 的正幂由 [PAIREDSIFT (366)–(368)](PAIREDSIFT.md) 的非负递推处理。为明确所有方向，记 $b=b_p$、$x_+=[x]_+$。在端点列 $F$ 上取
$$
 Y_i(a)=\{F_{(i-b)_+}(pa)+Y_{(i-b)_+}(pa)\}/p,\qquad
 F_i'(a)=F_i(a)+I_{a,r_0}(p)Y_i(a).
                                                                    \tag{3981}
$$
$E_j(a)$ 是共同乘子 $e$ 按 $L(e)$ 与 $e\bmod H$ 的质量直方图，末格 $n$ 饱和，初值 $E_0(1)=1$。令 $P$ 把质量从 $(j,a)$ 推到 $(\min(n,j+b),pa)$，发生碰撞时相加。记 $I=I(p)$。用 (3976)，
$$
 Y=P(E+Y)/p,\qquad
 E'=E+P\left(\frac{I(p-I)}{p^2}E+\frac{I(p-1)}{p^2}Y\right).
                                                                    \tag{3982}
$$
在此式的系数中 $I(p-I)$ 和 $I(p-1)$ 表示乘法。$P$ 不要求可逆。两式的网格为 $S^{-1}=2^{-50}$，上界一律上整，下界一律下整。门槛 0 或饱和格的几何方程分别从零下界、常向量上界开始，同步迭代 56 次。上界的常数是 (3981) 的 $\max_a F_0(a)$ 或 (3982) 的 $\sum_{j,a}E_j(a)$ 除以 $p-1$ 的上整。前者按最大值、后者按总质量控制真几何和，因而有限次迭代仍给所需方向。非末格按索引递增处理。算 (3982) 最后的 $P$ 时先保留末格原值，按索引递减写回。

在 $P_*$ 后把共同质量列换成尾和 $V_i(a)=\sum_{j\ge i}E_j(a)$。对 $P_*<p\le P_1$，(3976) 已放宽为 $2/p^\nu$，模 $H$ 的 $p$ 可逆。故 $V,F$ 两列用同一个更新。设 $X=V$ 时 $\pi(a)=p^{-1}a$，$X=F$ 时 $\pi(a)=pa$，则
$$
 Y_i(a)=\{X_{(i-b)_+}(\pi(a))+Y_{(i-b)_+}(\pi(a))\}/p,\quad
 X'_i(a)=X_i(a)+2Y_i(a).                                           \tag{3983}
$$
在 0 号格对有向取整后的方程迭代至向量不变。程序上限 20000 次，未收敛则报错，不输出证书。下界从零开始单调上升，上界从 $\lceil\max X_0/(p-1)\rceil$ 开始单调下降，均按格计。对 $0\le i\le b$ 直接复用 $Y_0$。若原列随 $i$ 不增，则有向取整的更新也随 $i$ 不增，逐格归纳即可。因此 $V$ 给出非负的相邻差。存储时用 $X+Y$ 的旧行计算下一行。

**相邻差不能当作逐格质量的单侧界。** 对模 $H$ 的每个类，若 $g_j$ 非负不降，恒有
$$
 \sum_{j=0}^n E_j g_j=V_0g_0+\sum_{j=1}^n V_j(g_j-g_{j-1}).           \tag{3984}
$$
在 (3979) 每个单独的正乘积上，真实 $g_j$ 是两端以 $(N-b_q-j)_+$ 为门槛的乘积，随 $j$ 不降。先按 (3984) 用有向的 $V$ 界，随后对这个近似 $V$ 的非负相邻差使用端点表的同向界。此顺序不要求两个单侧近似的差是一侧质量的上界。§4 再加入高组时也可先固定追加的所有 $e$ 端字母，因为这些字母对长度仅加一个非负数，对余类仅作置换。故同一论证在接入高组以前即适用。

在 $241<q\le9973$ 先处理 $p=q$，再取模 $H$ 的 $a=e\bmod H$、$qa$ 为端点输入。只需 $n=N-b_q$。起始可取 $N-b_{241}$，随 $q$ 单调截短，两列在较短范围都只读不超过该范围的旧索引。式 (3984) 用到的最后一份质量直接取 $V_n$。逐格把两个端点相乘后舍入至 $S^{-1}$，与相应的质量相乘、求和，最后逐 $q$ 乘 $1/q^2$ 有向取整到 $2^{-132}$。$\langle T D_\ell\rangle$ 用下界，全部其余项用上界。整数快速除法用
$$
 z=\left\lfloor x\lfloor 2^{64}/p\rfloor /2^{64}\right\rfloor,
 \quad r=x-zp,\quad
 \lfloor x/p\rfloor=z+\mathbf1_{r\ge p},\quad
 \lceil x/p\rceil=z+\mathbf1_{r>0}+\mathbf1_{r>p}.                    \tag{3985}
$$
$0\le x<2^{64}$ 保证 $0\le r<2p$。乘积用 128 位，逐格加法、缩位、汇总加法检查溢出，最终使用 GMP 整数。

## 4. 把整组 top 的乘法平均用于高段（P-GRH-98 续）

对 $q>9973$ 只把 §3 的小素数列算到 $P_1$，末格统一取 $n=N-b_{P_1}$。从此把 $V$ 的相邻差当作已确定的辅助测度，末格取 $V_n$。上下界分别使用相应方向在 (3984) 之后得到的辅助测度。每个高组 $G$ 的 $b=b_p$ 固定，先将 $G$ 加入共同乘子和端点，再求该组的全部 top。式 (3977) 使这些辅助测度对同一组的 $q$ 都相同，只有末步输入 $qa$ 的置换和 $\omega_q$ 不同。

### 4.1 共同乘子和端点的余类分布

只取 $(a,H)=d$ 的一个类族 $X_d$。若 $(d,h)>1$ 则拒绝列恒为零，整个乘积可跳过，因为 $h\mid 2af+1$ 不可能。其余类族在所有高组乘法下闭合。对类族上的函数用**均匀概率**定义均值 $\bar x$、标准差 $\sigma_x$、最大值 $x_+$ 和最小值 $x_-$。令
$$
 \begin{array}{ll}
 s=\sum_{p\in G}\alpha_p,&c\ \ge\
      \max_{\chi\ne1}\left|\sum_{p\in G}\alpha_p\chi(p)\right|,\\
 w=\sum_{q\in G}\omega_q,&k\ \ge\
      \max_{\chi\ne1}\left|\sum_{q\in G}\omega_q\chi(q)\right|,
 \end{array}
 \qquad 0\le c\le s<1,\quad 0\le k\le w.                             \tag{3986}
$$
$\chi$ 取模 $H$ 的单位群的全部非平凡乘法字符。若 $\mathcal M x(a)=\sum_{p\in G}\alpha_p x(p^{\pm1}a)$，则
$$
 \overline{\mathcal M x}=s\bar x,\qquad
 (\mathcal M x)_+\le s x_+,\qquad
 (\mathcal M x)_-\ge s x_-,\qquad
 \sigma_{\mathcal M x}\le c\,\sigma_x.                               \tag{3987}
$$
同样以 $(w,k)$ 处理 $\omega$。为证明末式，把 $a\mapsto a/d$ 视为到模 $H/d$ 单位群的双射。$H$ 平方自由，CRT 给出各素数单位群的直积。程序逐一找到生成元并验证各幂无重复。每个循环因子上指数 $j$ 的函数 $\exp(2\pi i j t/m)$（$0\le t<m$，$m$ 为因子阶）由有限几何和两两正交且均方为 1。乘起来有整群大小那么多个，故构成正交基。常数对应平凡字符，其余字符提升后仍是模 $H$ 的非平凡字符。对每个这样的基向量，$\mathcal M$ 乘相应字符和或其共轭。展开去掉常数后的均方即证，无需任何 $L$ 函数假设。

### 4.2 加入一个组的全部有序串

对均值或极值取 $\lambda=s$，对标准差上界取 $\lambda=c$。每个统计量均单独运算，标准差用中心化后的三角不等式。写 $x$ 为该统计量的旧列，$y$ 为正长度串的新增列，更新为 $x+y$。端点列 $F$ 取
$$
 y_0=\frac{\lambda x_0}{1-\lambda},\qquad
 y_i=\lambda(x_{(i-b)_+}+y_{(i-b)_+}),\qquad 1\le i\le n .            \tag{3988}
$$
共同乘子的长度**直方图**列取
$$
 \begin{split}
 y_j&=0\quad(0\le j<b,\ j<n),\qquad
 y_j=\lambda(x_{j-b}+y_{j-b})\quad(b\le j<n),\\
 y_n&=\frac{\lambda}{1-\lambda}
       \left(\sum_{j=(n-b)_+}^n x_j+\sum_{j=(n-b)_+}^{n-1}y_j\right).
 \end{split}                                                       \tag{3989}
$$
取一个字母，剩余部分为空或仍为正长，故有上式。末格和 0 号格可先按串长求有限和，再以几何级数控制无穷尾。这里的上下方向由 (3987) 给出，不把极值当作等式。对 $T D_\ell$，$H=105\ell$ 且 $d\mid105$，均匀 $X_d$ 投影到模 105 对应的 gcd 类仍均匀，每个模 105 输入有 $\ell-1$ 个提升。因此可直接在较小表统计 $T$，仍用 (3986) 的 $c$。对 $T\widetilde C_{\ell t}$，$T$ 只取模 105 中 $(a,3)=d$ 输入的最大值，按 $s$ 更新，完全不用模 $3\ell t$ 的字符约束 $T$ 在模 105 上的偏差。

### 4.3 同一 top 的两端不能分开平均

固定组、$X_d$、共同长度 $j$，两端读门槛 $i=(N-b-j)_+$。记 $E$ 为该长度的共同质量，$F$ 为正在计价的 $T,D_\ell$ 或 $\widetilde C_{\ell t}$。把 $q$ 的乘法平均移到共同质量上，置
$$
 E^\circ(a)=w^{-1}\sum_{q\in G}\omega_q E(q^{-1}a),\qquad
 \overline{E^\circ}=\bar E,\qquad \sigma_{E^\circ}\le z=(k/w)\sigma_E.
                                                                    \tag{3990}
$$
于是这一格的价格为 $w|X_d|$ 乘以 $\mathbb E(E^\circ F^2)$ 或 $\mathbb E(E^\circ T F)$，期望只对 $X_d$ 的均匀输入。这里用同一个 $q$ 改变两端。

令 $d_1=\min\{\bar E F_+,\bar E\bar F+z\sigma_F\}$。正的平方项用
$$
 \mathbb E(E^\circ F^2)\le
 \min\big\{F_+d_1,\
     \bar E(\bar F^2+\sigma_F^2)+z(F_++\bar F)\sigma_F\big\}.         \tag{3991}
$$
$\widetilde C_{\ell t}$ 项只取 $T_+d_1$。对负号前的 $T D_\ell$，令 $F=D_\ell$，用下界
$$
 \begin{split}
 m&=[\bar T\bar F-\sigma_T\sigma_F]_+,\qquad
 v=\min\{T_+\sigma_F+\bar F\sigma_T,\ F_+\sigma_T+\bar T\sigma_F\},\\
 \mathbb E(E^\circ TF)&\ge\max\{0,\bar E m-zv,\
            T_-[\bar E\bar F-z\sigma_F]_+,\
            F_-[\bar E\bar T-z\sigma_T]_+\}.
 \end{split}                                                        \tag{3992}
$$
确实，Cauchy 给 $\mathbb E(E^\circ F)\le d_1$ 及 $\mathbb E(TF)\ge m$。将 $TF-\bar T\bar F$ 写为 $T(F-\bar F)+\bar F(T-\bar T)$，再交换两列，得 $\sigma_{TF}\le v$，因均方距在减去真实均值时最小。令 $T=F$ 亦得 $\sigma_{F^2}\le(F_++\bar F)\sigma_F$。对 $E^\circ$ 与这些乘积再用 Cauchy 即得。每一步都保持 $E$ 的真实长度和它在相应模数上的 gcd 类。

## 5. 给字符和与矩作有理包围（P-GRH-98 续）

### 5.1 有限字符和

[bridgesift_high.cpp](code/bridgesift_high.cpp) 对 (3977) 的整数分子按乘法群指数表做多维离散 Fourier 变换。每维长度 $m\le22$，每个旋转因子 $\exp(2\pi i j/m)$ 的实、虚部各在 $2^{-40}$ 上向零舍入。以下是误差核对，所有坐标先按未归一的整数分子计。

令 $\pi_0=3141592653589793/10^{15}$。由
$$
 \pi=16\arctan(1/5)-4\arctan(1/239),\qquad
 A_n(p)=\sum_{j=0}^{n-1}\frac{(-1)^j}{(2j+1)p^{2j+1}}               \tag{3993}
$$
得 $|\pi-\pi_0|<10^{-15}$。确实，$4\arctan(1/5)$ 的正切为 $120/119$，再减去 $\arctan(1/239)$ 后正切为 1，角在 $(0,\pi/2)$ 内。将 $1/(1+x^2)$ 的有限几何公式积分得 $A_{16}(p)\le\arctan(1/p)\le A_{17}(p)$，程序以两侧有理运算检验所述夹逼。对 $2\pi_0j/m$ 直接计算正余弦 Taylor 多项式至 60 次，余项各至多 $7^{61}/61!<10^{-15}$。连同角度误差与向零舍入，复数绝对误差至多 $3/2^{40}$。

记 $D_0=2^{40}$，输入整数总量为 $A=H_0s$ 或 $H_0w$。每个中间的**精确**输出是原整数子集附单位因子的和。一个变换切片中各输入使用的原子集不交，故此切片精确输入的绝对值之和至多 $A$。对近似输入逐维作变换，累加后才把两个坐标分别向零舍入至整数。若前一维所有复误差均至多 $e$，新误差至多
$$
 e'=\left\lceil\{m e(D_0+3)+3A\}/D_0\right\rceil+2.                  \tag{3994}
$$
第一项包括输入误差乘近似旋转因子，第二项来自精确输入乘因子误差，末尾的 2 包住两坐标的截断。从零开始，最终去掉平凡字符，取其余各项平方模的最大值，开方上整后加末次误差，再与 $A$ 取小，除 $H_0$ 即为 (3986) 的 $c$ 或 $k$。中间坐标检查不超过 $2H_0$，复乘每个坐标至多加 $2m$ 个绝对值至多 $2H_0(D_0+1)$ 的乘积，带符号 128 位足够。

### 5.2 高段各格

在 $S=2^{50}$ 的末表上，对一行同类族的整数 $x_a$ 计算 $n_0=|X_d|$，$\sum x_a=n_0m+r,\ 0\le r<n_0$。用
$$
 S^2\sigma_x^2\le
 \frac{\sum x_a^2-n_0m^2-2mr}{n_0}                                  \tag{3995}
$$
上整后整数开方上整。右边为减去整数 $m$ 后的均方，$x$ 代表 $x_a/S$。总和和平方和检查 128 位溢出。初始均值的两侧、最大值上侧、最小值下侧以及标准差上侧都包到 $2^{-40}$ 格，(3988)–(3989) 逐次按相同方向舍入。这里的 $s,c$ 都有 $2^{60}$ 分母，末格直接乘以 $\lambda/(1-\lambda)$，不在此以前把分母上整。

在 (3990) 把 $k/w$ 上整至 $2^{-40}$。在 (3991) 与各个上界内乘法上整。在 (3992) 每个被减的误差项均用上界及乘法上整，正的均值和极小值用下界与乘法下整，负结果取 0。各格乘 $w|X_d|$ 用整数直接求和，输出分母为 $2^{100}$。$s<1$ 和各位宽都逐次检查。两份表分别按 $2^{132}$ 和 $2^{100}$ 的分母，故在 (3979) 对每段的每个 $\langle D_\ell^2\rangle_B$ 可单独对其整数分子作平方根上整，再求和平方，分母不变。

**所用材料。** 先比对本库 [PAIREDSIFT](PAIREDSIFT.md)、[FIRSTSIEVE](FIRSTSIEVE.md)、[RESCURVE](RESCURVE.md)、[RADIAL](RADIAL.md) 的公共约数和余类处理。新增的两端拒绝恒等式、有限群平均、算子和舍入估计已在 §§2–5 给出推导，不依赖外部有效筛估计。

## 6. 完整收据和独立短检验（P-GRH-84 续，FINITE COMPUTATION）

对 $241<q\le9973$ 逐个奇素数加入两边，按 17 段输出 (3979) 各列。对 $9973<q<2^{24}$ 用 Eratosthenes 筛取全体素数，按 (3975) 和二进窗分为 126 组，输出 11 段。$b_p$ 用 $p^{427}$ 的二进位长除以 40 再上整，大组边界等价用 $\lfloor2^{40b/427}\rfloor$ 取整数根。核验每组首尾的 $b$。16 个模数上各组 $c/s,k/w$ 的最大值乘 $10^6$ 上整见[字符和收据](code/receipts/bridgesift_high_427_9973.norm)，全部分别不超过 $818153,818072$。

下表各格乘 $10^{18}$，负号前的整项下整，其余各格上整。按 (3979) 的四项顺序列出，最终价在十进上整前合并，平方根按每个子段单独处理。

|$B$|$T^2$|$2TD_\Sigma$ 下界|三角平方|同端双拒绝项|最终价|
|---|---:|---:|---:|---:|---:|
|$(241,9973]$|78126197568719402|43291977236391450|6886936532030686|7468916090940494|49190072955299131|
|$(9973,2^{24})$|53727780261893086|30697449295921054|4924895120138535|5717952233622996|33673178319733561|

全部子段的首列为开左端 $x$，次列为闭右端 $y$，即 $x<q\le y$，见[逐段账](code/receipts/bridgesift.txt)。任取若干完整子段时可直接加末列。原始 [低段](code/receipts/bridgesift_427_9973.csv) 与[高段](code/receipts/bridgesift_high_427_9973.csv) 每行第一个整数为列号，0 给 $T^2$，$-\ell$ 给 $TD_\ell$ 下界，$\ell$ 给 $D_\ell^2$，$\ell t$ 给 $T\widetilde C_{\ell t}$ 的上界。其后为各段和与整段和，未乘 (3979) 的 2。原始收据可以重取任意筛子集及任意完整子段，各次均须在同一筛子集上重新计算 (3979) 的四项。

**与旧表同范围比较。** 只为对照，$97<q\le241$ 复用 [RESCURVE §4](RESCURVE.md) 的 $u=12,P_1=97,w_0=4$ 直接主列，逐 $q$ 汇总至 241 为 $.001640152000442311$ 以下。补回项直接多付 [FIRSTSIEVE §4](FIRSTSIEVE.md) 的整个 $97<q\le997$ 上界 $.000947303945908197$，即旧原始收据除 $(-1,-1),(1,1)$ 外的各列按 (3490) 加倍非对角项。额外覆盖 $241<q\le997$ 的这笔未再扣除。于是
$$
 \begin{split}
 \mathcal A((241,2^{24}))&\le .082863251275032692,\\
 \mathcal A((97,2^{24}))&\le .085450707221383200
                   <.7643\cdot .111806532402026746 .
 \end{split}                                                       \tag{3996}
$$
这里改进的是相同整数范围上的平方上界。对 $q\le241$ 使用别的独立付款时只取首行。最后一项比较以有理数交叉相乘。

**重放。** 需要 C++17、GMP 与 Python 3 标准库。各命令从本目录执行，串行，工作文件使用本目录的 .work。两份主表脚本各设虚拟内存上限 550000 KiB，计算超时 9600 秒。以下每条管道都应退出 0。
~~~bash
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
bash code/bridgesift.sh 427 9973 | cmp - code/receipts/bridgesift_427_9973.csv
bash code/bridgesift_high.sh 427 9973 | cmp - code/receipts/bridgesift_high_427_9973.csv
cmp .work/bridgesift_high_427_9973.norm code/receipts/bridgesift_high_427_9973.norm
python3 -I -B -S code/bridgesift.py | cmp - code/receipts/bridgesift.txt
bash code/bridgesift_audit.sh | cmp - code/receipts/bridgesift_audit.txt
~~~

[独立检验](code/receipts/bridgesift_audit.txt) 的低段把 $N$ 改为 12、$u=1$，取 $q=251$ 的 $T^2,TD_{11},D_{11}^2,T\widetilde C_{11,13}$ 四列。Python 不用几何固定点，逐个素数逐次幂直接加到首个 $p^j\ge2^{120}$，按 $2^{-96}$ 格下整。共同端的剩余总量由精确的局部总和乘积减去已算量，任一格都可多付此总余量。对端点表，旧误差 $\delta$ 以格计，旧无筛总量上界为 $A$ 格，加入 $p$ 后误差取
$$
 \left\lceil\delta(1+I(p)/(p-1))+A I(p)/(p^j(p-1))\right\rceil+j.
                                                                    \tag{3997}
$$
这是旧误差的放大、遗漏高次幂和各个正幂的下整。28440 个方向比较均由两侧区间分离验证，另核对四项实际计价。

高段独立短表对 $H=105,429,1155,2415$ 和 $d=1,3$ 用程序所列的非负整数初值和两组素数。在 16 个组与类族组合中以 160 个直接加权置换的均方比较检验 (3986)，另在每次扩展时对正幂 1 至 10 用实际余类置换逐项上下整。未计尾由第 11 次迭代的最大上界除以 $1-8s$ 控制，因为共 8 个长度格，每个字母到任一格至多有 8 个原像，且这些检验均有 $8s<1$。在两端一起使用同一 $q$ 直接求和，核对 (3991)、(3992) 及同端双拒绝共 48 个价格界。短表是对递推与实现的独立检验，生产表的全范围方向依 §§2–5。

## 7. 接回原判据的充分条件（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

取任意互不重叠的完整子段 $B$，令 $\mathcal Q$ 为其并集。以 $b_B$ 表示 §6 对每段的上界。记 $V_B$ 为 (3973) 右边。取 $\mathcal R$ 为 [REPORT (3750)](REPORT.md) 左侧除 $\sqrt{G_0}$ 外的整项，保留原有 $F_0,F_1,L_j(C)$、正部及系数 5。给定本段所引 GRH，可用下式作为**额外**充分条件
$$
 \sqrt{G_0(\mathcal Q^c)+
      \sum_B \min\big\{G_0(B),V_B,
          (\sqrt{b_B}+\sqrt{G_*(B)})^2\big\}}
 +\mathcal R \ \le\ .101611277229 .                                  \tag{3998}
$$
这里 $G_0$ 只取原 $\mathcal B\setminus E_0$，其他 top 仍按原价。若去掉最后一个选择，(3973) 直接控制原算术量。保留最后一项时，在同一首次越线、同一固定 parity 和每颗一次选定的目标下，按轮作直和，(3974) 控制实际命中比例。用 [LOWDIRECT (3868)](LOWDIRECT.md) 的同一论证与原单位见证作内积即可。接回 [REPORT §4.1](REPORT.md) 的 (3900) 时，全部 GRH 使用仍逐项为该节、[USEFIELDS](USEFIELDS.md)、[FULLMASS](FULLMASS.md)、[BRIDGETOP](BRIDGETOP.md) 和 [COMMONHEIGHT](COMMONHEIGHT.md) 的相应调用，本篇没有新增的零点调用。只取 $.101182810893$ 时同样可接回 (3750) 的路线。

因此在本节 GRH 与 (3998) 下，可按 [REPORT §§4.1–4.2](REPORT.md) 的原 (12) 推出 (N)。这里只更换桥段付费，后续通过 P1 得 LP、另加 A2 与 V 得密度结论的假设不变。

**UNRESOLVED。** (3998) 仍需证明。仅 (3996) 首行的上界已大于 $.101611277229^2$。它不能独自支付整段，也不证明真实费用超支。
