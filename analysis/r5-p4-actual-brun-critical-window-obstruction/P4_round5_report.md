# A303656 P4 第五轮研究交付

## 结论与边界

**临界每窗口、原模 216 两相位分别的 Boolean 下界仍未证明。** 本轮也没有得到相同量词下的实际整数反例。已完成的是：一个可支付的真实 Brun 双端点零频项；一个消去相位差连续谱的精确四轨道与 level-8 表示；以及一个真正转移到实际自守谱、包括纯尖点谱空间的绝对对角估计障碍。后一障碍的真实代价达到 $v^{29+o(1)}$，并非只损失一个对数。最后缺口是有符号、两点、随筛层级增长的高频估计。

本文所有原整数矩阵均保留

\[
M=\begin{pmatrix}x+u&y+v\\v-y&x-u\end{pmatrix},\qquad
\det M=24,\qquad \|M\|_F^2=4m+48.
\]

没有把 $r_2$ 加权数量当成 Boolean 数量；没有用平均窗口或相位和替代两原相位；没有把有限剩余类、有限算子范数或抽象序列反例称为实际整数反例。沿用 #2276 的二阶正权矩界，未重复 Sol 正在进行的弱矩优化。

冻结基准为 `main 21ca85cc4eb2058ea165ceedabeb60425532a54d`。读取的 #2276 证明头为 `e2909766b4ebc89e1dfbc4ea46c0225ff45d23eb`；所附原第四轮档案 SHA256 为 `5a1a12334ea004d26b44f5f0b35ae8cb4c4df47e6ac05c5382054126bc21c39a`。本轮未写 GitHub、未创建 Space、未向外部人员发送消息。

时间记录见 `ROOT_AUDIT.md` 与 `activity.jsonl`：本轮工具起止为 **2026-12-01 15:43:38–17:15:56 UTC（07:43:38–09:15:56 PST）**，可核验墙钟跨度 **92 分 18 秒**。工具时间戳不能独立认证 90 分钟净研究，因此不把净时长要求记为已严格核验；不将并行代理时间相加，也未空等凑时。

## 1. 精确对象与量词

令 $r(n)=r_2(n)$，$r_0(n)=r(n)/4$，$b(n)=1_{r(n)>0}$。目标是找到固定 $C,c>0$ 及 $X_0$，使

\[
\forall X\ge X_0\quad\forall Z\in[X/3,X]\quad
\forall\alpha\in\{73,181\},\qquad
B_\alpha(Z,CX^{2/3})\ge c\frac{CX^{2/3}}{\log X},
\]

其中

\[
B_\alpha(Z,H)=\sum_{\substack{Z<m\le Z+H\\m\equiv\alpha\ (216)}}b(m)b(m+24).
\]

这里 $C$ 是独立于 $X,Z,\alpha$ 的固定常数。我们给出两种门槛：算术未中心化门槛可对任意预先指定的 $C>0$ 表述；谱中心化门槛先取充分大的固定 $C$ 以支付既有固定底层谱。

所有筛权使用原构造。对 $p\equiv1\pmod4$，

\[
G_p=\frac{2(2p-1)}{p(p+1)},\quad
y_p=\frac{p+1}{2p-1},\quad c_p=\frac{p-2}{2p-1},\quad y_pG_p=\frac2p.
\]

素数盒为 $P_j=(v^{2^{-j-1}},v^{2^{-j}}]\cap\{p\equiv1(4)\}$，$m_j=13+2j$，

\[
U_j=\sum_{r=0}^{m_j-1}(-1)^re_r,\quad V_j=e_{m_j},\quad
L=\prod_jU_j-\sum_jV_j\prod_{i\ne j}U_i.
\]

令 $\rho_v(d)$ 为这个多项式的真实系数；它取 $0,\pm1$，平方自由支撑满足 $d\le D=v^{29}$。定义

\[
w_v(N)=\sum_{d\mid N}\rho_v(d)y(d),\quad
A_v=L(2/p)=\sum_d\rho_v(d)\frac{2^{\omega(d)}}d.
\]

已有且本轮沿用：$A_v\asymp1/\log v$，充分大 $v$ 时 $A_v\ge1/(4\log v)$，以及逐整数比较

\[
w_v(N)\le P_v(N):=\prod_{\substack{p\le v,\ p\equiv1\ (4)\\p\mid N}}c_p.
\]

$w_v$ 会在真实整数上为负；本轮给出了两原相位的明确证书。

## 2. 已证：双端点零频误差可在临界尺度支付

### 2.1 精确原矩阵根式

写原矩阵首行为 $(gs,gt)$，$g\mid24$，$\gcd(s,t)=1$，令 $n=24/g$，$A=s^2+t^2$，$r=sc+td$。则

\[
c=\frac{sr-tn}{A},\quad d_{\rm mat}=\frac{tr+sn}{A},\quad
r\equiv nt s^{-1}\pmod A,
\]
\[
Q:=\|M\|_F^2=g^2A+\frac{r^2+n^2}{A}.
\]

原模 216 条件恰为 $Q\equiv340,772\pmod{864}$；筛条件恰为 $d\mid Q^2-2304$。原 determinant 等式不是模同余。可取的 primitive Gaussian norm 是

\[
\mathcal P=\{2^e\prod_{p\equiv1(4)}p^{a_p}:e=0,1\}.
\]

对每个 $r^2\equiv-n^2\pmod A$，恰有四个 primitive 首行方向；包括 $A=1,2$。记 $R(A)=2^{\omega_{\rm odd}(A)}$。

设 $L_d=864d$，$\mathcal C_{g,A,d,\alpha}$ 为模 $AL_d$ 的上述原条件根集，$U_Y(A)=A(4Y+48-g^2A)-n^2$。则真实加权数

\[
W_{d,\alpha}(Z,H)=4\sum_{g\mid24}\sum_{A\in\mathcal P}
\sum_{c\in\mathcal C_{g,A,d,\alpha}}
\#\{r\equiv c\ (AL_d):U_Z(A)<r^2\le U_{Z+H}(A)\}.
\tag{2.1}
\]

这是完整恒等式，包含首行 content、共享素数 $p\mid A,d$ 和严格左开右闭端点。

### 2.2 真正合并端点的改进

根集数为 $R(A)\kappa_g(A;d)$，两相位完全相同。对 $p\mid d$，局部因子为

\[
\xi_{p,g}(A)=
\begin{cases}
2,&p\mid A,\\
4-1_{p\mid g^2A^2-n^2},&p\nmid A.
\end{cases}
\]

这保留了共享素数的两 lift 与塌缩的零根；不能把它们统一写成四根。

任意 $L$ 周期非负权 $\kappa\le K$ 满足

\[
\sum_{A\le T,A\in\mathcal P}R(A)\kappa(A)
=C_\kappa T+O(KL\sqrt T\log(2T)).
\tag{2.2}
\]

证明把 Möbius 参数在 $\sqrt T/L$ 分开。小参数按每个剩余格点计数；大参数直接计整个非零圆盘格点总体 $O(T/k^2)$，不能对每个剩余类再支付常数误差。这避免多余的 $L^2$。

令 $F_Y(A)=\sqrt{U_Y(A)_+}/A$。由 $gn=24$，有精确积分

\[
\int_0^\infty F_Y(A)\,dA=\frac{2\pi Y}{g}.
\]

合并端点后，设 $\Delta=4H$，$B(A)=4Z+48-g^2A-n^2/A$，

\[
V(A)=\sqrt A(F_{Z+H}-F_Z)
=\sqrt{(B(A)+\Delta)_+}-\sqrt{B(A)_+}.
\]

$B$ 先增后减；函数 $\sqrt{(x+\Delta)_+}-\sqrt{x_+}$ 只有一个峰。因此

\[
0\le V\le\sqrt\Delta,\quad \operatorname{TV}(V)\le4\sqrt\Delta,
\quad \int_1^\infty\sqrt A\,|d(F_{Z+H}-F_Z)|\ll\sqrt H\log X.
\]

将 (2.2) 分部求和，并算出原 2、3 局部常数，得到以下**无条件定理**：对所有 $X\ge900$、所有 $X/3\le Z\le X$、$0<H\le X$、所有平方自由 split $d$ 及两原相位，零频项满足

\[
W_d^0(Z,H)=\frac8{27}HG(d)
+O\!\left(4^{\omega(d)}\sqrt H\log^2(2X)\right).
\tag{2.3}
\]

常数与 $d,X,Z,H,\alpha$ 无关。局部有限核验给出
$\sum_{g\mid24}T_{2,g}\cdot972/g=5308416$，
$36\cdot5308416/864^3=8/27$。

真实权系数满足

\[
\sum_{d\le D}|\rho_v(d)y(d)|4^{\omega(d)}\le3D(1+\log D).
\]

因此

\[
\boxed{\sum_d\rho_v(d)y(d)W_d^0
=\frac8{27}HA_v+O(\sqrt H D\log^3(2X)).}
\tag{2.4}
\]

固定任意 $0<\beta<1/87$、任意 $C>0$，取 $v=X^\beta$、$D=X^{29\beta}$、$H=CX^{2/3}$，误差就是 $o_{\beta,C}(H/\log X)$，统一于每个 $Z$ 和两个 $\alpha$。可明确取 $\beta=1/100$；此时误差为 $O_C(X^{187/300}\log^3X)$，相对目标留有幂次 $13/300$。

进一步的独立复核把临界窗误差改善了一项对数。代换 $A=(n/g)e^u$ 后 $B(A)=T-48\cosh u$，$T=4Z+48$。令 $J(T)=\int_{\mathbb R}\sqrt{(T-48\cosh u)_+}\,du$，则

\[
J'(T)=\int_1^{T/48}\frac{dt}{\sqrt{t^2-1}\sqrt{T-48t}}
\ll\frac{\log(2T)}{\sqrt T}.
\]

在 $t=T/96$ 分段即可直接证明。因此全区间的加权变差为
$O(\sqrt H+H\log X/\sqrt X)$，不必把 $\int V/A$ 粗估成 $\sqrt H\log X$。精确一般式为

\[
\sum_d\rho_v(d)y(d)W_d^0=\frac8{27}HA_v+
O\!\left(D(1+\log D)\log(2X)
\left[\sqrt H+\frac{H\log(2X)}{\sqrt X}\right]\right).
\]

所以对每个固定 $C>0$，临界窗最终可取

\[
\boxed{\sum_d\rho_v(d)y(d)W_d^0=\frac8{27}HA_v
+O_C(\sqrt H D\log^2(2X)).}
\tag{2.4+}
\]

$\beta=1/100$ 时是 $O_C(X^{187/300}\log^2X)$。门槛 $\beta<1/87$ 与下文预算不变。完整全局分部求和、包括 $A<1$ 的处理，见 `critical_zero_mode_log_refinement.md`。

**这只支付零频项，尚未支付实际 oscillatory remainder。**

### 2.3 剩余项的精确接口

令 $q=864Ad$、$R_Y=\sqrt{U_Y(A)_+}$，$K(h)=\sum_{c\in\mathcal C}e(hc/q)$。真实余项是

\[
\lim_{T\to\infty}\frac8\pi\sum_{g,A}\sum_{h=1}^T
\frac{1-h/(T+1)}h
\left[\sin\frac{2\pi hR_{Z+H}}q-\sin\frac{2\pi hR_Z}q\right]\Re K(h),
\tag{2.5}
\]

再加上右端点半原子减左端点半原子。原子是实际端点 $r(m)r(m+24)1_{d\mid m(m+24)}$ 的一半；Brun 合并后为 $O_\varepsilon(X^\varepsilon)$。没有原生 $r=0$ 退化原子：该情形仅可能给整数高度 $1,8,25$，均不在原相位。

有效周期可缩到 $216Ad$，此时

\[
K_{181}(h)=(-1)^hK_{73}(h).
\]

所以相位和取偶频，相位差取奇频。每相位下界需要 $E_{\rm even}-|E_{\rm odd}|$；只控制相位和不足。

**精确尚缺门槛 A：** 对固定 $0<\beta<1/87$、固定 $C>0$，把 (2.5) 乘真实 $\rho_v(d)y(d)$ 后求和，须证明对每个 $Z\in[X/3,X]$ 和两相位分别

\[
\mathcal E_{v,\alpha}(Z,CX^{2/3})\ge-\frac{H}{54\beta\log X}
\tag{A}
\]

在充分大 $X$ 成立。这里 $\mathcal E$ 包括准确端点约定。因 (2.4) 的主项至少 $2H/(27\log v)$，再给零频误差同样 $H/(54\log v)$ 的预算，可得真实正权一阶量 $T_v\ge H/(432\log v)$。沿用 #2276 二阶矩便推出

\[
B_\alpha(Z,H)\ge \frac{\beta}{432^2C_m}\frac{H}{\log X}.
\]

本轮没有证明 (A)。这个条件式不能标记为已证临界 Boolean 定理。

## 3. 已证：固定底层投影和低谱已可支付

取固定底层 $\Lambda_{\rm base}=\operatorname{im}\Gamma(864)$，共同覆盖 $\operatorname{im}\Gamma(864\prod_{p\le v,\,p\equiv1(4)}p)$。在每个 HNF、每个固定底层 coset 上，CRT 纤维平均真实筛权都**恰好**等于 $A_v$。因此全部底层谱，包括全部底层连续谱，都精确因子化：

\[
S_{v,\alpha}(\psi)=A_vW_{1,\alpha}(\psi)+N_{v,\alpha}(\psi).
\tag{3.1}
\]

$N$ 是相对固定底层的正交补，不是“conductor 恰等于共同大 level”的 newforms。

选固定非负内支撑测试

\[
\phi(u)=16u^2(1-u)^2\,1_{[0,1]}(u),\quad
a=\int\phi=8/15,\quad \psi(m)=\phi((m-Z)/H).
\]

$\phi$ 是 $C^1$、分段 $C^2$，两端函数和一阶导数均为零。由于 $0\le\psi\le1$，即便 $w_v$ 有负值，仍有

\[
16\sum_{\substack{Z<m\le Z+H\\m\equiv\alpha(216)}}h_v(m)h_v(m+24)
\ge S_{v,\alpha}(\psi),\qquad
h_v(n)=r_0(n)\prod_{p\le v,p\mid n}c_p.
\]

所以无需对有符号权做不合法的 sharp unsmoothing。径向半径仍是 $R(m)=\operatorname{arcosh}(1+m/12)$。

对 $\ell\asymp H/X$、$t\ge1$，球面函数估计加一次径向 Laplacian 转移给出

\[
|h_\psi(t)|\ll_\phi\sqrt X\,\ell\,t^{-1/2}
\min(1,(\ell t)^{-2}).
\]

因此原底层

\[
W_{1,\alpha}(\psi)=\frac8{27}aH
+O_\phi\left(\frac X{\sqrt H}+HX^{-25/64}\log(2X)\right).
\]

在 $H=CX^{2/3}$ 时，其相对误差为 $O(C^{-3/2})+o(1)$，且整项精确乘 $A_v$。充分大的固定 $C$ 可以支付它。

沿用已审计 Borel/Cartan codec，低谱的真实权绝对和满足

\[
|N_{\rm low}|\ll_\phi HX^{-25/64}\log(2X)
\sum_d|\rho_v(d)y(d)|6^{\omega(d)},
\quad
\sum_d|\rho_v(d)y(d)|6^{\omega(d)}<4D(1+\log D)^2.
\]

所以所有 $0<\beta<25/1856$ 都有 $N_{\rm low}=o(A_vH)$，统一于每个原窗口。$\beta=1/100$ 同时满足本节和零频节要求。

**精确尚缺门槛 B：** 取充分大的固定 $C$，对所有充分大 $X$、每个 $Z\in[X/3,X]$ 和两个 $\alpha$，真实筛新高谱须满足

\[
N_{\rm high}(\psi)\ge-\frac{2a}{27}A_vH.
\tag{B}
\]

这里原非扭曲空间所有实谱 $|t|\ge1$、所有连续 cusp 都须保留。一旦 (B) 成立，既有正权矩界给出

\[
B_\alpha(Z,H)\ge\frac{a^2\beta}{576^2C_m}\frac H{\log X}.
\]

这只是清晰的条件归约。没有把低谱的支付误认为高谱的支付。

## 4. 新结构：相位差恰为四轨道特征谱，且无连续谱

### 4.1 四轨道与所有常数

两原相位的并是 $m\equiv73\pmod{108}$，不是 $19\pmod{108}$；它等价于 $m\equiv19\pmod{27}$ 且 $m\equiv1\pmod4$。其差是 $\chi_8(m)$。

先将两次平方和表示都定向为奇坐标在前。恰保留 $r(m)r(m+24)/4$；gap 24 强迫两偶坐标同模 4。设

\[
N=\begin{pmatrix}A&2B\\2C&D\end{pmatrix},\quad
A=(x+u)/2,\quad D=(x-u)/2,\quad B=(y+v)/4,\quad C=(v-y)/4.
\]

这是辅助坐标：$M=2N$ 始终有 determinant 24，$N/\sqrt6=M/\sqrt{24}$，原双曲半径完全不变。$\det N=6$，$\|N\|^2=m+12$，$A,D$ 奇偶相反，$\chi_8(m)=(-1)^{B+C}$。用 $N\mapsto SNS^{-1}$ 交换两对角奇偶区域，对每个 $m\equiv1\pmod4$ 得到逐整数恒等式

\[
r(m)r(m+24)=8\#\{N:\det N=6,\ A\text{ 奇},\ N_{12},N_{21}\text{ 偶},\ \|N\|^2=m+12\}.
\]

令 $G=\Gamma_0(2)$。这个区域分解为四个互不相交的左轨道 $GH$：

\[
H=\begin{pmatrix}1&0\\0&6\end{pmatrix},\
\begin{pmatrix}1&2\\0&6\end{pmatrix},\
\begin{pmatrix}1&4\\0&6\end{pmatrix},\
\begin{pmatrix}3&0\\0&2\end{pmatrix}.
\]

轨道符号依次为 $(+,-,+,+)$。对 $\gamma=\left(\begin{smallmatrix}a&b\\2c&d\end{smallmatrix}\right)$，

\[
\kappa(\gamma)=(-1)^{b+c}
\]

是确实的二次群特征，$\kappa(-I)=1$，在 $\Gamma(4)$ 上平凡。奇数 $a,d$ 使 $b\bmod2$ 和 $c\bmod2$ 在乘法下各自可加，这是直接证明。

对每个真实筛因子 $d$，取奇数 $q=27d$，$\Lambda_q=G\cap\Gamma^\pm(q)$。原 coset 选择器恰为

\[
\|\eta H\|^2\equiv4\pmod{27},\qquad
(\|\eta H\|^2)^2\equiv144\pmod d.
\]

在以 PSL 代表定义的特征 kernel 上，精确原相位差为

\[
\boxed{S_{v,73}(\psi)-S_{v,181}(\psi)
=16\sum_d\rho_v(d)y(d)\sum_H\epsilon_H
\sum_{\Lambda_q\eta\in E_{H,d}}\kappa(\eta)
K_{q,\kappa,\psi}(i,\eta Hi).}
\tag{4.1}
\]

SL 整数计数因子是 8；PSL kernel 因子是 16。$\det H$ 在模 27 不可逆的事实未被省略。

### 4.2 为什么这里真的没有 Eisenstein 项

这是带完整量词的群论结论：**对每个奇数 $q\ge1$，以及 $G\cap\Gamma^\pm(q)\le\Lambda\le G$ 的每个子群，$\kappa$ 在每个 cusp stabilizer 上均非平凡。**

$G$ 的两个 cusp 由 $T=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$ 与 $U=\left(\begin{smallmatrix}1&0\\-2&1\end{smallmatrix}\right)$ 生成，二者 $\kappa=-1$。任一原抛物元选择 trace 2 的代表 $P$，则满足 $(P-I)^2=0$，故 $P^q\equiv I\pmod q$。覆盖中的宽度倍率 $e$ 因而整除奇数 $q$，所以 $\kappa(P^e)=-1$。

在宽度 $w$ 的 cusp，函数反周期 $f(x+w,y)=-f(x,y)$，只有 $(n+1/2)/w$ Fourier 频率。Poincaré 不等式给出

\[
\|f\|^2_{y\ge Y,\mathrm{hyp}}
\le \frac{w^2}{\pi^2Y^2}\,\mathcal E(f).
\]

固定 level 上，有限 cusp 尾部因此消失，结合紧部 Rellich 得到 compact resolvent。故 (4.1) 的特征谱纯离散，无常数、Eisenstein 或常数通道 residual 项。这里没有声称这个紧性常数随 $q$ 统一，也没有消去 exceptional eigenvalues。

若改用 $\Gamma(864\prod p)$ 的共同偶层级，整个空间仍有连续谱；只有保留 $\kappa$ 投影后的相位差通道消掉它。不能把这两个陈述混淆。

### 4.3 精确 level-8 与 Kloosterman 接口

令 $g(z)=f(2z)$，则特征空间精确嵌入
$\Delta_{8,q}=\Gamma_0(8)\cap\Gamma^\pm(q)$ 的 cusp 空间。它是两个交换 involution

\[
t_q=\begin{pmatrix}1&q/2\\0&1\end{pmatrix},\quad
u_q=\begin{pmatrix}1&0\\4q&1\end{pmatrix}
\]

的共同 $-1$ 空间，且 $\|g\|^2_{\Delta_{8,q}}=4\|f\|^2_{\Lambda_q}$。所以规范化 kernel 另有因子 4、评价点变成 $i/2,(\eta Hi)/2$。该空间恰是两类 level-4 退化像 $F(z),F(2z)$ 的正交补：$q=1$ 时是通常 level-8 newspace；一般奇 $q$ 时只是精确定义的 relative 2-new，未对奇数层级声称 new。

无奇数选择器的基准 cusp 和有实际奇数 level 的 cusp 算术可显式写出。$c>0$ 为偶数时，

\[
S_\kappa(m,n;c)=\frac{(-1)^{c/2}}2S(2m+1,2n+1;2c).
\]

实际 $q=27d$ 的 cusp width 是 $q$。规范化后模数 $C$ 必须是 $2q^2$ 的倍数，且

\[
S_{q,\kappa}(m,n;C)=\frac{(-1)^{C/2}}2
\sum_{\substack{a\bmod2C\ (a,2C)=1\\a\equiv\pm1\ (q)}}
e\!\left(\frac{(2m+1)\bar a+(2n+1)a}{2C}\right).
\tag{4.2}
\]

负号可准确改写为“level 8 的两倍减 level 4”的模数和，见完整附件。普通 Weil 界只给通常平方根模数尺度；它没有直接给 (A) 或 (B)。cusp 规范化还把点 $i$ 变成 $i/q$，不能省略增长 level 的点值代价。式 (4.2) 仍须接上 (4.1) 的原 coset、四轨道和真实 $\rho_v y$。

还有一个防止错误套用 genus-covariance 的精确控制：暂时移去原 mod27 与 Brun 选择器，仅在 $q=1$，四轨道和可用 good $T_3$ 与 Fricke $W_8$ 合并为

\[
\sum_{m\equiv1(4)}\chi_8(m)r(m)r(m+24)\psi(m)
=64\sqrt3\sum_{g\in\mathrm{New}(8)}
h_\psi(t_g)\epsilon_8(g)\lambda_g(3)|g(i/2)|^2.
\]

这表明形式上的两类 theta 系数并不自动给独立的两个 CM period。它仍可能利用 Fricke/Hecke 符号抵消；但实际 $q=27d$ 时，3 已在 level 中，不能拿这里的标量 $\lambda_g(3)$ 替换原选择器。

## 5. 已证障碍：有限收缩不能支付绝对谱质量

### 5.1 真截断 Brun 算子的精确范数

在 $\Omega_p=\binom{\mathbf P^1(\mathbf F_p)}2$ 上，令 $K_p(A,B)=1_{A\cap B\ne\varnothing}$。这是 literal split divisibility 条件的局部模型。其未规范化特征值为

|空间|特征值|维数|
|---|---:|---:|
|常数|$2p-1$|1|
|point incidence|$p-2$|$p$|
|剩余空间|$-1$|$(p+1)(p-2)/2$|

在乘积均匀概率空间上，令 $T_v$ 的 kernel 恰为 $L(y_pK_p)$。对**每个实数 $v\ge5$**，

\[
\|T_v\|_{2\to2}=A_v,\qquad
\boxed{\|T_v-A_v\Pi_0\|_{2\to2}=\tfrac29A_v.}
\tag{5.1}
\]

这是含截断与所有符号的真多项式结论。证明利用混合导数 block 公式；含 5 的盒永远不截断，单独 $p=5$ point type 恰给 $-2A_v/9$。所有真正截断盒的其他 block 比率至多 $2943/19600<2/9$。附件保留每个导数和有理常数。

但同一真算子还有

\[
\frac{\|T_v-A_v\Pi_0\|_{\rm HS}}{A_v}\asymp(\log v)^{1/4},\qquad
\|T_v-A_v\Pi_0\|_1>\frac75 A_v\pi_1(v).
\tag{5.2}
\]

其中 $\pi_1(v)=\#\{p\le v:p\equiv1(4)\}$。即便把任意预先固定的所有 $p\le B$ 类型吸收入底层，右侧仍至少有 $\frac75A_v(\pi_1(v)-\pi_1(B))$。

这不是 Euler 产品猜测：$\|\cdot\|_{\rm HS}$ 的上下界用真 $L$ 与乘积 $f$ 的 tilted expectation 和盒尾部证明；迹下界只需每个真实 singleton 导数。有限核验在 $v=137$ 明确检测到真二阶矩与 Euler 代替物的非零差，未因浮点舍入将二者当作相同。

最后的独立推导大幅加强了迹范数结果：

\[
\boxed{\frac{\|T_v-A_v\Pi_0\|_1}{A_v}=v^{29+o(1)}\qquad(v\to\infty).}
\tag{5.2+}
\]

它的精确量词为：对每个 $\varepsilon>0$，存在 $v_0(\varepsilon)$，使所有 $v\ge v_0$ 的比率介于 $v^{29-\varepsilon}$ 与 $v^{29+\varepsilon}$ 之间。以下是短证明，完全使用真截断多项式。

固定整数 $J\ge0$。在顶盒选 13 个素数，在盒 $j=1,\ldots,J$ 各选 $12+2j$ 个，合称集合 $S$。顶盒的 13 次混合导数杀死所有含 $U_0$ 的项；其余所选盒取其最高偶次数导数，故准确得到

\[
\partial_SL(g)=-\prod_{j>J}U_j(g).
\]

这不是导数上界，而是恒等式。它的绝对值至少 $A_v$。每个被选素数的两类非平凡类型，连同真实维数，给出迹因子

\[
\ell_p=\frac{(p-2)(3p+1)}{p(2p-1)}>1.
\]

因此设 $n_j=|P_j|$，对每个有限 $v,J$ 都有

\[
\|T_v-A_v\Pi_0\|_1\ge A_v
\binom{n_0}{13}\prod_{j=1}^{J}\binom{n_j}{12+2j}.
\]

固定 $J$ 后使用固定模 4 的素数定理，右侧除以 $A_v$ 的幂次为
$E_J=29-(2J+16)/2^J$，只损失固定幂的 $\log v$。先按 $\varepsilon$ 固定 $J$，再令 $v\to\infty$，得到下界。反向，局部单项算子的迹范数
$\|y_pK_p\|_1=y_p(3-4/p)<2$；真实支撑 $d\le D=v^{29}$ 给出

\[
\|T_v-A_v\Pi_0\|_1\le\sum_{d\le D}2^{\omega(d)}
\le D(1+\log D).
\]

再用 $A_v\asymp1/\log v$ 即得匹配上界。任意预先固定的小素数底层扩大也不改变指数 29：上述有限个盒的所有素数最终都大于该固定界。

### 5.2 真正转移到自守谱的同量词反控

令 $C_v=T_v-A_v\Pi_0$，共同覆盖的 deck group 为
$F=\prod_{p\le v,\,p\equiv1(4)}\mathrm{SL}_2(\mathbf F_p)$，$J=|F|$。中心符号保留，不能改成各 $\mathrm{PSL}_2$ 的乘积。有限正算子 $|C_v|$ 在 group algebra 的 identity 系数恰为 $\|C_v\|_1/J$。

对固定物理点 $z$，取支撑小于固定底层 injectivity radius 的正卷积核 $\ell_L=f_L*f_L$。完整正 pretrace 只剩几何 identity，给出**实际谱恒等式**

\[
J\,[\text{以 }|C_v|h_{\ell_L}\text{ 加权的完整对角谱质量 at }z]
=\|C_v\|_1\ell_L(0).
\tag{5.3}
\]

其中 $\ell_L(0)\asymp L^2$，变换在 $|t|\le L$ 有统一正下界并有快速衰减。固定小核先移去 low/exceptional，尾部用正质量上界控制。因此存在与 $v$ 无关的 $c_z,C_z,T_z>0$，使

\[
c_z\|C_v\|_1T^2\le\mathcal D_v(T;z)
\le C_z\|C_v\|_1T^2
\quad(v\ge5,\ T\ge T_z),
\tag{5.4}
\]

$\mathcal D_v$ 指 $J$ 倍实际 $1\le|t|\le T$ 的正对角质量；原 untwisted 空间包括全部连续谱。

更强地，这个论证也适用于第 4 节的**纯尖点谱相位差空间**。取固定奇底层 $\Lambda_{27}$，并使用正确的 twisted deck action
$V_\gamma f(z)=\kappa(\gamma)f(\gamma^{-1}z)$。它才下降到 $F$ 的真实表示。特征 pretrace 的小支撑仍仅留 identity，所以 (5.3)–(5.4) 依然成立，而谱和此时完全离散。

于是，在 $v=X^\beta$、$H=CX^{2/3}$、$T\asymp X/H$ 的**同一量词尺度**，

\[
\mathcal D_v(T;z)\gg A_v\pi_1(v)T^2.
\]

因此拟议的统一绝对对角 projector 界 $\mathcal D_v(T;z)=O(A_vT^2)$ 是假的。这是实际自守谱反控，不只是假定独立的剩余类模型。它只排除先把类型/两点系数取绝对值、再以这种对角界支付余项的路线。

结合 (5.2+) 还有更精确的同量词版本：在上述临界尺度下，原 untwisted 完整谱和 $\kappa$ 纯尖点谱均满足

\[
\boxed{\frac{\mathcal D_v(T;z)}{A_vT^2}
=X^{29\beta+o(1)}.}
\tag{5.5}
\]

即这个特定绝对对角方法的损失与 Brun 支撑长度 $D$ 在幂次上相同。它解释了为何有限算子每个单位向量的 $2/9$ 收缩，与所需点源谱估计之间仍有实质缺口。

最后还证明了一个更窄但有符号的对角补充：$\operatorname{Tr}C_v=L(y_p)-A_v$ 最终为负，且
$-\operatorname{Tr}C_v/A_v=v^{29+o(1)}$。在上述 $\kappa$ 纯尖点空间的同一正小核上有精确恒等式

\[
J\sum_jh_{\ell_L}(t_j)c_j|u_j(i)|^2
=(\operatorname{Tr}C_v)\ell_L(0)<0.
\]

证明对前固定多个盒取最高次数，再用 Bernoulli 的偶阶 Bonferroni 恒等式给全部剩余盒下界 $\exp[-O((\log\log v)^2)]$；完整量词和阈值见 `SIGNED_TRACE_REFINEMENT.md`。有限 $v=2000$ 时，两个原相位均已构造真实 all-events 整数，精确有理计算给 $\operatorname{Tr}C_v/A_v\approx-3.020479654387342\times10^{12}$。这是负 Brun 权和小核对角反控，仍非临界窗反例。

这个边界还能用精确几何反证误读：物理四轨道的 $\gamma\eta H$ 是 determinant-6 的整数辅助矩阵。若固定 $i$，就要求 $6=a^2+b^2$，不可能；故其位移至少 $\operatorname{arcosh}(13/12)>0$。把小核支撑取在这个距离以内时，**实际四轨道 cross 小核计数恰为零**，虽然上面的对角量很大。原大半径临界 annulus 不是这个小核。

**它不推出实际两点余项的 $\Omega$ 下界，不推出 Boolean 反例，也不排除有符号抵消。** 式 (5.4)–(5.5) 是 cumulative $[1,T]$，没有声称每个字面 dyadic $(T,2T]$ 均有下界。

### 5.3 两个实际方法反控

一、非负内窗径向 kernel 在原点为零，不能是非零正定 kernel：二阶 PSD 主子式给出 $|k(r)|^2\le k(0)^2=0$。所以“物理窗非负”不意味着径向谱乘子全非负。

这个问题在实际 $\kappa$ 谱上也存在。对任意固定 $\beta>0$，取 $v=X^\beta$ 及共同奇覆盖 $q=27\prod_{p\le v,\,p\equiv1(4)}p$；充分大 $X$ 时所有非平凡元素在 $i$ 的位移均大于临界 annulus 外半径的两倍。因此纯离散 pretrace 给出 $\sum_jh(t_j)|u_j(i)|^2=0$ 而 $\sum_jh(t_j)^2|u_j(i)|^2>0$，必有实际负变换值；负值必在实谱。这里没有证明该实参数至少为 1，也没有证明它属于 $C_v$ 的非零支撑，不能据此拼出 Brun 高谱负余项。

二、试图将有限收缩迭代后再乘回 $A_v$ 会破坏需要的逐整数 minorant。若 $N_v=|\Omega|$ 且 $N_v(2/9)^k\le1/2$，则规范化卷积幂的密度 $K_k\ge1/2$。但在所有小 split 素数均整除 $m(m+24)$ 的实际整数上，

\[
\frac{P_v(m(m+24))}{A_v}
\le2\prod_{p\le v}\frac p{2p-1}<\frac12\quad(v\ge17).
\]

这些图样在两个原相位都有无限多个真实平方和对（原 determinant-24 seed 的整系数 unipotent 变换加 CRT）。例如 $v=17,k=9$，

\[
A_{17}=99/221,\quad P_{\rm all}=1/15,\quad N_{17}=208845,
\quad A_{17}K_9\ge114274457/352345383>1/15.
\]

对应实际整数证书：

|相位|$m$|$m=u^2+v^2$ 的坐标|$m+24=x^2+y^2$ 的坐标|
|---|---:|---|---|
|73|339401263825|(299735,499560)|(299740,499557)|
|181|52910676325|(24310,228735)|(24357,228730)|

二者均被 $5\cdot13\cdot17$ 整除。该反控击中这个迭代 minorant 建议，不是对临界 Boolean 命题的反例。

**进一步，这个方法反控可以保持原临界每窗口量词。** 对每个固定 $C>0$ 和 $0<\beta<1/3$，存在 $X_0(C,\beta)$，使所有 $X\ge X_0$、所有 $Z\in[X/3,X]$、两个原相位，以及每个满足 $N_v(2/9)^k\le1/2$ 的整数 $k$，在 $H=CX^{2/3},v=X^\beta$ 下，每个窗口都存在一个实际平方和对 $m,m+24$，使这个卷积幂替代违反逐点 minorant。该结论尤其适用于本轮 $\beta=1/100$。

证明只需强迫少量小素数，避免前述全事件图样的尺度问题。令 $B=\log v$，$P_B=\prod_{p\le B,\,p\equiv1(4)}p$。用两个原 determinant-24 seed 的 unipotent 参数 $t$，对每个 split 素数 $p\le B$，平方和的两个线性 Gaussian 因子至少一个斜率非零，故可选择 $m(t)\equiv0\pmod p$；CRT 得到一条 $t\pmod{P_B}$。固定模 4 的素数定理给出

\[
P_B=v^{1/2+o(1)}=X^{\beta/2+o(1)}.
\]

因 $m(t)$ 是正首项二次式，原临界窗对应的正 $t$ 区间长度统一满足 $\asymp_C H/\sqrt X\asymp_C X^{1/6}$。$\beta<1/3$ 使该长度最终大于 $P_B$，所以**每一个**原窗口均有实际 CRT 参数。对其得到的 $m$，

\[
\frac{P_v(m(m+24))}{A_v}
\ll(\log v)\,2^{-\pi_1(\log v)}\longrightarrow0.
\]

其他筛素数只会进一步减小 $P_v$，不需要排除它们。另一方面 $A_vK_{v,k}\ge A_v/2$ 对每个有限配置成立，所以违反比较的是这个实际整数的每个表示配置，平均表示也不能修复。这里构造的本身是 Boolean **见证**，故绝不能称为 Boolean 反例；它严格否决的是指定卷积幂 minorant 的原每窗量词版本。

## 6. 实际整数与独立复验

### 6.1 临界窗原整数控制

选择 $X=N^3,H=N^2$，$Z=X-3^c-25$。表中均是原左开右闭窗；$H=X^{2/3}$ 精确成立。筛权另取有限控制值 $v=37$，其实际 Brun 盒均未触发截断。它不冒充渐近选择 $v=X^{1/100}$。

|$X$|$H$|$Z$|$B_{73}$|$B_{181}$|$W_{1,73}$|$W_{1,181}$|
|---:|---:|---:|---:|---:|---:|---:|
|1000000|10000|993414|15|8|3200|1984|
|1000000000|1000000|999468534|858|870|286496|299328|
|1000000000000|100000000|996513215574|65006|65293|29619936|29693056|

全部结果通过两个独立实现核对：一套以素数估值作分段分解；另一套直接枚举整坐标 $(u,v)$，不使用因子分解或 $r_2$ 的约数公式。它们还逐项核对了真有理权和、首个见证、最大 representation product。完整精确分子保存在 `native_controls.json`。

例：第三行相位 73 的首个见证为
$m=996513217345=112391^2+991908^2$，
$m+24=172688^2+983205^2$；原矩阵
$\left(\begin{smallmatrix}285079&1975113\\8703&60297\end{smallmatrix}\right)$ 的 determinant 恰为 24。

这些有限控制验证实现与量纲，不证明任意大 $X$ 的 every-window 命题。后述 all-events CRT 证书也只验证所标固定 $v$ 的逐整数比较；没有声称它们同时满足 $m\asymp X$ 和 $v=X^{1/100}$。特别是 $\prod_{p\le X^{1/100},\,p\equiv1(4)}p$ 最终大于 $X^2$，不能把全素数图样在该物理尺度当成可实现样本。实际谱对角定理的同量词结论由 pretrace 证明承担。

### 6.2 真 Brun 负值，不用非负产品替换

在 $v=137$ 时顶盒恰有 14 个素数，真实局部下多项式截到 13 次（缺 14 次项），真实多项式在两个原相位都有实际整数取值

\[
w_{137}(m(m+24))=-30348323325121/482393548410648875<0.
\]

证书用 seed $\left(\begin{smallmatrix}75&117\\3&5\end{smallmatrix}\right)$ 与 $\left(\begin{smallmatrix}67&625\\5&47\end{smallmatrix}\right)$ 左乘 $\left(\begin{smallmatrix}1&216t\\0&1\end{smallmatrix}\right)$，分别取
$t=7423767731891278682941572$ 和 $6944607134273410231747277$。短代码完整验证原相位、两个平方和、determinant 24 和负有理数；不用浮点。

### 6.3 最小复验与完整复验

最小独立入口：

```bash
python verify_p4_minimal.py
```

仅用 Python 标准库，不导入项目或代理实现。它独立枚举四轨道矩阵并与平方坐标逐整数比较，验证实际负 Brun 权、卷积幂反控和 $X=10^6$ 的两原相位 Boolean 控制。它明确输出高频门槛 UNKNOWN。

完整包另外提供：primitive-row/lift/零频局部常数复验；四轨道至 $m=10000$ 的独立核验；真 $v=137$ 全 $2^{15}$ 图样的有理数/算子核验；根 Fourier 恒等式的整数 cyclotomic 验证；两套 C++ 原整数实现。数学无穷量词由证明承担，有限代码不替代证明。

## 7. 给 Codex 的下一动作

推荐继续在网页 Pro 做数学与反向审稿；普通 Codex 负责独立实现和后续获授权的仓库集成。当前不推荐把未明门槛交给 Ultra 消耗算力。

1. **优先冻结四轨道特征 codec 与 level-8 归一化。** 普通 Codex 从零实现原坐标→四 HNF→原 mod27 与真实 divisor gate，核准 SL=8、PSL=16、level-8 kernel=4，及原物理半径。不要复制本轮函数再称独立验证。
2. **把原问题的高谱写成有符号 bilinear 形式。** 使用 (4.1)、(4.2) 及 level-8/4 的差，保留两端点、四轨道符号、原 coset 与所有 $\rho_v(d)y(d)$。目标是直接证明门槛 (A) 或 (B)，或给出针对该精确表达式的同量词反控。
3. **相位差和相位和分开承担正确任务。** 相位差可使用纯尖点、relative 2-new 结构；相位和仍含主项与连续谱。最终须核 $E_{\rm even}-|E_{\rm odd}|$，不能仅证 union。
4. **明确停止条件。** 若方案在某一步要求统一的绝对对角 $O(A_vT^2)$、遗漏点源维数/覆盖指数、把内窗核当 PSD，或把卷积幂当原 minorant，应立即用本轮已证反控否决该步。无需继续做相同弱矩或只扩大有限窗口扫描。

最值得补的真正分析定理，是对原 CM 两点评价、四轨道和真实 Brun 系数合并后的有符号高频/Kloosterman 表达式，取得统一于每个原窗口的单边下界。仅有固定 level 的对数节约，再按 $d\le X^{29\beta}$ 取绝对和，不能自动抵消增长 level 的正幂代价。

## 8. 参考与研究定位

下列来源只用于所述范围；新证明见本文和包内完整附件。

- 项目冻结源：[仓库](https://github.com/Samsen879/a303656)，[#2276](https://github.com/Samsen879/a303656/pull/2276)。原 $\theta>2/3$、Brun 构造、正权二阶矩与 Borel/Cartan 低 Gram 为沿用输入。原档案已经有 sharp 双端点绝对值预算障碍和 full-level oldspace 障碍；本轮不冒充重做这些是新结果。
- Petridis–Risager, *Local average in hyperbolic lattice point counting*, [arXiv:1408.5743](https://arxiv.org/pdf/1408.5743)：使用球面变换/完整 pretrace 公式；没有把其局部平均定理改成 every-window。
- Nair–Tenenbaum, [Short sums](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf)：原正权矩输入的背景；本轮不改弱矩指数。
- Chatzakos–Cherubini–Lester–Risager, [arXiv:2506.13883](https://arxiv.org/pdf/2506.13883)：检查了其不同基本判别式、full-level 假设。本文的 conductor-four order、原 mod27 选择器和增长 Brun level 不满足直接套用条件。形式上 $\chi_8$ 系数的 prime covariance 为零，并不等于实际两点评价谱已经取得对数节约。
- Chamizo, [Additive problem for sums of two squares](https://link.springer.com/article/10.1007/s00009-021-01959-3)：检查固定 shift 与增长 shift 的区别，未把后者的改善搬到 literal gap24。
- Bantle, [Acta Arithmetica 46 (1986)](https://matwbn.icm.edu.pl/ksiazki/aa/aa46/aa4643.pdf)：公开短区间 Boolean twins 结果的范围不直接覆盖本轮临界指数与原同余条件。
- 另核对了 2026 年新预印本的原始摘要：[Chatzakos–Dimakis 2609.33829](https://arxiv.org/abs/2609.33829) 针对 cocompact 群的几乎处处点对；[Dimakis 2609.33957](https://arxiv.org/abs/2609.33957) 对每个固定源点给满测度目标集合。预先指定的可数 CM 点对可能全部属于例外集，故这些量词没有自动支付本轮门槛。这里只核定摘要中的适用范围，不声称已审完两篇全文。

**最终状态：已证的新归约、实际谱路线障碍和整数控制已交付；(A)、(B) 以及临界 $H/\log X$ Boolean 每窗口下界仍为 UNKNOWN。**
