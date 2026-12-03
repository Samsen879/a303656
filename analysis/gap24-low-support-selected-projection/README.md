# R11-04 原低负支撑子投影独立审计

冻结 main 21ca85cc4eb2058ea165ceedabeb60425532a54d。已读取 #3539 固定头 4013e990f32da8448badf6bc0c9c74fcaa89aec9 及 #3455 固定头 85c17a187874eb83672d8a89fd085c77c9689ea9。#3546 未合并固定头 9b8df23f62a2b172e35c97fa64afad0a18fb6490 仅确认高尾分界。以下重新给出低子投影、粗连续谱、单位谱格和双号论证。 [#3539 固定证明](https://github.com/Samsen879/a303656/blob/4013e990f32da8448badf6bc0c9c74fcaa89aec9/analysis/r10-04-negative-discrete-support-tail/README.md) · [#3455 固定源公式](https://github.com/Samsen879/a303656/blob/85c17a187874eb83672d8a89fd085c77c9689ea9/analysis/r8-04-gap24-continuous-spectrum-payments/LOCAL_SUPPORT_CONTINUOUS_PAYMENT.md)

**通过的范围。** 固定 \(C>0,0<\epsilon\le1/100\)，对所有充分大的实数 \(X\)、所有实数 \(Z\in[X/3,X]\)，两相位 \(\alpha=73,181\bmod216\) 分别成立。保留 \(H=CX^{2/3},T=X/H,\delta=\epsilon/T,v=\lfloor X^{1/128}\rfloor,D=v^{29}\)。以下原子系数按整个 Laplace 特征空间合并。通过选中 \(\mathcal Q_X\) 的完整原离散开带净下界 \(-o(Ha_v)\)，固定 \(b=5\) 的指定增长窄带的总变差界，以及同一 \(\mathcal Q_X\) 的谱原子及单原子物理符号反控。上端原子归远尾，下端原子归中低段，正实频根计一次。

## 1. 原字及逐矩阵单侧界

依报告的整数选择器，取最大 split \(p\le v\) 使 \(P(p)=\prod_{q\le p}q\le2\operatorname{bitlength}(v)\) 且 \(r(p)=\#\{q<p^2\}\le12+2j(p,v)\)，其中 \(j(q,v)=\max\{j:q^{2^j}\le v\}\)。令 \(s=\max(5,\lceil p^{3/4}\rceil)\)，高选中集 \(\mathcal H=[s,p]\cap\{q\text{ split}\}\) 非空。每个固定 split \(p\) 最终可选，故 \(p(v)\to\infty\)。

#3539 的三个同素数投影 \(A,\Pi^+,\Pi^-\) 两两正交，和为 \(P_N\)，\(\Pi^-\) 是正规化子完整余部。以前缀下方 \(A+\Pi^++\Pi^-\)、高段的全乘积减只含 \(A+\Pi^+\) 的乘积、前缀以上 \(A\) 组成 \(\mathcal Q_X\)，基模 216 取恒等。逐字展开精确留下 \((a,b)=1,ab\mid P(p), b\) 至少含一个高选中素数。不同字正交且允许同一特征值。先选 \(\Pi^-\) 不会删去同一字中其他素数的正方向。所有非平凡素数不超过 \(p\)，所以投影在主层 \(N=216P(p)=O(\log X)\) 上实现。主层拉回时水平覆盖的重复源数和归一化评价抵消，如 #3539 的同投影接口。

每个 \(q\le p\) 所属原二分箱的上端 \(u_j\) 满足 \(q\le u_j<q^2\le p^2\)，且 \(j(q,v)\ge j(p,v)\)。故整个箱的 split 素数数目不超过 \(r(p)\le K_j\)，原偶截断等于完整有限乘积，单溢出项在该箱为零。原多项式因而精确析出前缀 \(\prod_{q\le p}(1-y_q D_q)\)，即使箱里还有前缀以外素数也成立。其余素数取有限 deck 平均，在**原** Brun 均值上给 \(a_v\mathcal A\)，其中 \(\mathcal A=\prod_{q\le p}(1-2/q)^{-1}\)。未改正负 Brun 系数。

记 \(r_q=1-y_q D_q,\ e_q=1-y_q(G_q+k_q^+)\)。由原 \(S_q\in\{0,1,2\}\) 的核，两列的三行恰为 \((1,1-z_q),(c_q,c_q(1+\beta_q)),(c_q,-c_q/q)\)，其中 \(c_q=(q-2)/(2q-1),\beta_q=(q+1)/(q(q-1)),z_q=2y_q/(q(q-1))\)。每个带原相位指标的矩阵的实际归一化源为
\[
 F(M)=\mathcal A\prod_{q<s}r_q
                 \left(\prod_{q\in\mathcal H}r_q-\prod_{q\in\mathcal H}e_q\right).
\]
仅在 \(\prod e_q>0\) 时可能为负。设高段有 \(h\) 个状态 1，其余的 \(|e_q|/r_q\le1\)。由于 \(c_q<1/2\)、\(\beta_q\le\beta_s<1\)，负部至多 \(\mathcal A2^{-h}((1+\beta_s)^h-1)\le\mathcal A\beta_s\)，末步由逐项 \(\beta_s^j\le\beta_s\) 得到。同时 \(|F|\le2\mathcal A\)。将 \(q=4k+1\) 扩到所有整数 \(k\le(p-1)/4\)，逐项用 \((4k+1)^2/(4k-1)^2<(2k+1)/(2k-1)\)，望远镜给 \(\mathcal A^2<(p+1)/2\)。所以 \(\mathcal A\beta_s\ll p^{-1/4}=o(1)\)。

## 2. 真环带与同层谱扣除

原乘子为
\[
h_{X,Z}(t)=\widehat j_{\delta/4}(t)^4\,[b_{R(Z+H)}(t)-b_{R(Z)}(t)],
\qquad R(Y)=\operatorname{arcosh}(1+Y/12).
\]
物理核非负，所选几何总和故不低于 \(-a_v\mathcal A\beta_s U_\alpha\)，其中无权环带 \(U_\alpha\ll_{C,\epsilon}H\)。独立证明后者时，只在无权正上界放掉相位，用固定 60 个 HNF 核及原全局负号外因子 2。常数项为 \(60H\)，因为环带面积为 \(\pi H/6\)，全模群面积为 \(\pi/3\)。固定点的对角谱质量由全模群热核给 \(O(1+U^2)\)；Cauchy 给交叉上界。低补谱用 Selberg \(3/16\) 与 \(\partial_Y b_{R(Y)}=(2\pi/12)\phi_t(R(Y))\)。实频使用 #3539 的两端点估计
\[
 |h_{X,Z}(t)|\ll \min(HX^{-1/2}t^{-1/2},X^{1/2}t^{-3/2})
          \min(1,(\delta t)^{-6})\quad(t\ge1).
\]
段界在 \(T\) 和 \(\delta^{-1}\) 处分，求和至多 \(O(H+X^{1/2}\delta^{-1/2})=O_{C,\epsilon}(H)\)。此证不需要报告给出的数值轨道常数。

同一 \(N\) 级的源带重数至多 \(O(N^3)\) 个标记，逐点权为 \(O(a_v\mathcal A)\)。相位只读 \(gH_0\bmod216\)，较大 deck 代表 \(\rho\) 在主层通过共轭移基点，故所需点仍只用 \(i,H_0i\) 的固定热核上界。常数项因选中某个非平凡负方向精确为零。低补谱及实频至 \(X^{1/6}\) 按 \(t^2\) 质量给相对误差 \(O(\mathcal A N^3 X^{-1/4}\log(2X))\)。远尾从 \(X^{3/8}\) 起的 \(t^2\) 质量给 \(X^{1/2}\delta^{-6}(X^{3/8})^{-11/2}=O_{C,\epsilon}(X^{7/16})\)，相对误差 \(O(\mathcal A N^3 X^{-11/48})\)。

### 连续谱的独立粗证明

沿用固定 #3455 的原始行恒等式。单位宽 cusp 序列的因子是 \(N^{-s}\)，原始行余数按一次全局符号商。对 \(z=(A+iB)/D_0\) 的固定 61 点，\(b_0=BD_0\in\{1,24\}\)。用周期 \(M=b_0 N\) 的 Gaussian 掩码，在有向既约行上作 Möbius 和有限字符展开，每个 cusp 正好是 \((b_0/N)^s/\varphi(N)\) 乘 \(\sum_\chi Z_{F_\chi}(s)/L(2s,\chi)\)。两个 Gaussian 坐标是 \((Ac+D_0d,Bc)\)，编码不要求 \(N\) 与 24 互素。原掩码 \(\|F_\chi\|_\infty\le1\)，归一有限 Fourier 的对偶掩码用平凡界 \(\|F_\chi^\#\|_\infty\le M\)。两边各整数范数系数至多 \(4M\tau(n)\)。

周期 Poisson 给完成式 \((M/\pi)^s\Gamma(s)Z_F(s)=(M/\pi)^{1-s}\Gamma(1-s)Z_{F^\#}(1-s)\)。插入 \(e^{w^2}/w\) 后移线，两边 AFE 权以尺度 \(MU\) 为界，极点项有 Gaussian 衰减。为看清层级成本，低截长 \(L_0\asymp MU\) 用 \(\Re w=1/\log(2MU)\)。Stirling 给权积分的 \(O(1+\log\log(2MU))\) 代价，且保留 \(n^{-i\Im w}\) 造成的虚部平移。普通 Dirichlet 多项式均方用逐对积分和 \(1/\log(n/m)\le L/(n-m)\)，得到 \(O(U+L(1+\log L))\) 乘系数平方和，在所有虚部平移下统一。低截长的平方系数和至多 \(O(M^2\log^4(2MU))\)，用 \(\tau(n)^2\le\tau_4(n)\)。高 dyad \(L>L_0\) 用 \(\Re w=2\)，平方系数和至多 \(M^2 L^{-4}(1+\log L)^3\)，整体平方成本 \(O(M^2(MU)^4 L^{-3}(1+\log L)^4)\)，其平方根几何求和。由此单个分子均方 \(\ll M^3 U\log^7(2MU)\)。

倒数 \(L(1+iu,\chi)^{-1}\ll \log^2(N(|u|+3))\) 可用 McCurley 全模数区及以下余量。记 \(L_*=\log(N(|u|+3))\)，圆心 \(1+1/(1000L_*)+iu\)，外半径 \(1/(100L_*)\)，目标距圆心为外半径的 \(1/10\)。\(|u|\ge2\) 时圆盘远离唯一可能实零。圆心 Euler 级数给 \(|\log L|\le\log L_*+O(1)\)，圆内周期部分求和给 \(\Re\log L\le\log L_*+O(1)\)。Borel–Carathéodory 的系数之和为 \(13/9<2\)。故倒数平方成本至多 \(\log^4\)。对字符作归一 Cauchy，平方前因子 \(b_0/N\)，cusp 数 \(O(N^2)\)。得全 cusp 均方 \(O(N^4 U\log^{12}(2NU))\)。deck 平移只置换 cusp 并改单位模规范，界不变。此证明不取用精细的 \(1/N\) 框架增益。 [McCurley 全模数区，Kadiri 第 2.2 定理](https://www.cs.uleth.ca/~kadiri/articles/explicit_zerofree_regions_for_dirichlet_l_functions.pdf)

乘 \(O(a_v\mathcal A N^3)\) 的源总量，连续 dyad 界为 \(O(a_v\mathcal A N^7 U\log^{12}(2NU))\)；原乘子在 \(T\) 两侧的 dyad 代价为 \(O(\sqrt H)\)。原带连续谱相对 \(Ha_v\) 的余量是 \(O_C(\mathcal A N^7 X^{-1/3}\log^{12}(2NX))\)。于是三个扣项均为 \(o(Ha_v)\)，且几何项逐窗至少 \(-o(Ha_v)\)。得到原开带净下界，未给整个带的负部总变差。

## 3. 固定 b=5 的增长窄带

使用 #3539 的精确 CRT 陪集及逐素数两方向合计 \(5+G_q<6\)，保留全部原正支撑。绝对权和 \(M_X=D(1+\log D)^4\)，无需再乘一次字数，也无需把整个大层 \(216D\) 当作谱计数常数。

单位谱格界可从预迹独立得到。以偶的 \(\operatorname{sinc}^4(\eta(t-U))+\operatorname{sinc}^4(\eta(t+U))\) 作测试，固定小 \(\eta>0\)，在 \(U\) 附近的单位格有固定正下界。Abel 支撑的半径 \(4\eta\)，反演核处处 \(O(1+U)\)，来自实球函数模不超过一及 \(\int h(t)t\,dt=O(1+U)\)。任何同余子群在固定评价点的有限邻域几何对角由全模群控制，陪集另一端共轭后同样。可能有符号的虚参数项用热核的 \(O(1)\) 质量扣掉。实连续部分对角非负。交叉 Cauchy 给 \(O(1+U)\)，再对原陪集取绝对和。即使不同层有同一特征值，按 \(\lambda\) 合并后再取绝对值只会减小上界。

在 \(T\) 附近，\(T|h_{X,Z}|\ll\sqrt H\)。令 \(L_X=T a_v/[M_X(\log X)^2]\)，用固定 #3539 的直接 Brun 下界 \(a_v\gg(1+\log v)^{-10}\)，得 \(L_X\gg_C X^{41/384}/(\log X)^{16}\to\infty\)；原 Bonferroni 均值至多一，故 \(L_X=o(T)\)。单位格覆盖给
\[
 \sum_{|t_\lambda-T|<L_X}|\beta_{\alpha,5,X}(\lambda)h_{X,Z}(t_\lambda)|
 \ll M_X(1+L_X)\sqrt H
 \ll_C Ha_v/(\log X)^2 .
\]
这支付任意 \(Z\)-依赖同号子集。固定 \(b=5\) 的整个原开带和逐窗窄带内谱原子非空性仍未证。

## 4. 真实合并谱的双号，以及单原子两物理符号

第一壳 \(\ell_\alpha=R(\alpha)\) 的原矩阵重数为 \(64,128\)，本地原权为 \(P_{73}=1349/5597,P_{181}=2327/29241\)，两个范数的积平方自由。下一可能原壳至少相差 216。\(s>181\) 后，高段第一壳全部 \(S_q=0\)。同一投影的首壳系数为 \(a_v q_\alpha\)，
\[
 q_\alpha=r_\alpha P_\alpha\mathcal A\left(1-\prod_{q\in\mathcal H}(1-z_q)\right)
           \gg_\alpha\mathcal A/p^2 ,
\]
因为 \(p\) 在高段且 \(z_p\ge p^{-2}\)。

取报告的 \(Q_T\)，以 \(\operatorname{sinc}u=\sin(u)/u\) 归一，宽尺度 \(W=T^{3/4}\)。普通测试的 Abel 时间支撑半径 \(2/W\)，所以原相位几何端为零。乘 \(\cos(\ell_\alpha t)\) 把时间支撑移向 \(\pm\ell_\alpha\)，Abel 反演仅保证空间半径至多 \(\ell_\alpha+2/W\)。较小半径没有原物理壳，故最终恰留下首壳。正频一次反演的前因子 \(1/(2\pi)\)。固定半径的球函数首项 \((2/(\pi t\sinh\ell_\alpha))^{1/2}\cos(t\ell_\alpha-\pi/4)\) 与调制余弦相乘给常频系数 \(1/(2\sqrt2)\)。用 \(\int_{\mathbb R}\operatorname{sinc}^4 u\,du=2\pi/3\)，主项是 \(T^{5/4}/(3\sqrt{\pi\sinh\ell_\alpha})\)。在主积分把 \(\sqrt t\) 换成 \(\sqrt T\) 成本 \(O(W^2/\sqrt T)=O(T)\)，之后振荡频率 \(2\ell_\alpha\) 不在紧 Fourier 支撑。反向中心尾和球函数余项均为小量，故原 \(O(T^{9/8})\) 容许。

扣出 \([T/2,2T]\) 外的谱时，\(Q_T(t)\ll T^3/(T+t)^4\) 在该范围外成立。虚谱也只需 \(O(T^{-1})\) 和低谱质量，实带外由 dyad 热质量给 \(O(a_v\mathcal A N^3 T)\)。全连续部分用第二节的粗界，为 \(O(a_v\mathcal A N^7 T\log^{12}(2NT))\)。与正主项相比，误差至多 \(O(T^{-1/8}+p^2N^7T^{-1/4}\log^{12}(2NT))=o(1)\)。因此调制和有正主项，未调制和为小量。因 \(Q_T\ge0\)、\(|\cos|\le1\)，先得净系数的总变差下界，再由未调制和迫使正负两部均非空。整个论证对合并后的同特征空间作用。中央区间最终包含在原开带内。

对其中任一固定非零原子，实球函数的 \(w=\sqrt{\sinh R}\phi_t(R)\) 满足 \(w''+(t^2+1/(4\sinh^2R))w=0\)。在 \(R([3X/4,X])\) 内 Sturm 比较给连续两个零点，原因是半径区间长度趋向 \(\log(4/3)>0\)，而零间距至多 \(\pi/t\)。相邻零点在此大半径区间的距离严格大于 \(3/t\)，从上方和频率 \(\pi t/3\) 的常系数方程比较。取两个零点对应的原实起点。由于 \(R(Z+H)-R(Z)\le4/(3T)\le8/(3t)<3/t\)，导数公式把两个原端点差化为同一下一节瓣内的有符号积分，两个起点所得符号严格相反。又 \(t\delta/4\le1/200\)，球函数角积分给归一小圆盘因子严格为正。该结论针对**单个合并后的物理原子**，整体物理净和未得变号或绝对下界。

## 5. 几何双号与回放边界

取 \(q_0=\min\mathcal H\)。全 \(S=0\) 给正源 \(\ge\mathcal A/p^2\)。仅 \(S_{q_0}=1\) 时，利用 \(z_q\le2/q^2\) 和相隔至少 4，\(\sum_{q\ne q_0}z_q\le1/(2q_0)\)，得源 \(\le-\mathcal A/(6q_0)\)。原 HNF \(\operatorname{diag}(4,6)\) 在两相位分别可取 \(g=(-3,-2;-1,-1),(-3,-4;1,1)\) 作基模种子。每个 split 局部可在 determinant-24 矩阵上实现状态 0 或 1。与原模 216 合 CRT 后，在 \(\mathrm{SL}_2\) 模 \(N\) 上可作 \(O(N^3)\) 整数提升。选第一列的非零下分量 \(O(N)\)，再沿 \(N\) 改第一列上分量，避开其余素因子各一个坏类，得到原始列。Bézout 给行列式 1，沿第一列加到第二列修正模 \(N\) 即可。

整数剪切 \((1,Nt;0,1)\) 保持全部门槛且 \(m(t)=\|u+t d\|^2,\ \|d\|=O(N^4)\)。首次越过 \(Z+H/3\) 的步长至多 \(O(N^4\sqrt X+N^8)=o_C(H)\)，故置入中三分之一。原半径距两端均远于 \(\delta\)，四圆盘卷积在那里恰为一。因此每个实窗口均有两类实际几何项，逐点负价上下界为 \(\mathcal A/(6q_0)\) 及 \(\mathcal A\beta_{q_0}\)。这里只需要定性几何常数与步长常数。

运行 python3 -I -B replay.py。独立回放含完整 \(SL_2(\mathbf F_5)\) 投影秩、原首壳、选择器与大整数 CRT 两相位双号样本。大样本使用本包自己选择的提升，未核对候选包样本的哈希。未复核候选的显式常数 \(141200000\)、轨道枚举 \(353\) 或数值起效点。无数值 Maass 谱计算，谱存在性由上面预迹推导承担。原低池未选字、固定 \(b=5\) 整带和逐窗 Boolean 门槛仍未结。
