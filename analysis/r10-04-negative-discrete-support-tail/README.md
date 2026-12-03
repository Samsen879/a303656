# A303656 R10-04 独立复验

结论为通过。大负支持是同一个投影下真实离散开频带的跨支持净尾，原两相位分别成立。保留部分仍缺逐窗下界。

冻结 main 为 [21ca85cc4eb2058ea165ceedabeb60425532a54d](https://github.com/Samsen879/a303656/commit/21ca85cc4eb2058ea165ceedabeb60425532a54d)。通过 GitHub 的 PR 元数据核对以下三个 PR 同以该 main 为基线，均为未合并草案。数学引用指向固定文件。

| PR | 固定头 | 本包使用 |
|---|---|---|
| [#3448](https://github.com/Samsen879/a303656/pull/3448) | d0328d3716569b96133b33af497f290c303416d4 | [有限算子校对](https://github.com/Samsen879/a303656/blob/d0328d3716569b96133b33af497f290c303416d4/analysis/r8-04-finite-steinberg-operator/PROOF.md) |
| [#3455](https://github.com/Samsen879/a303656/pull/3455) | 85c17a187874eb83672d8a89fd085c77c9689ea9 | [原相位、计数归一化和全 cusp 均方](https://github.com/Samsen879/a303656/blob/85c17a187874eb83672d8a89fd085c77c9689ea9/analysis/r8-04-gap24-continuous-spectrum-payments/LOCAL_SUPPORT_CONTINUOUS_PAYMENT.md) |
| [#3517](https://github.com/Samsen879/a303656/pull/3517) | 896cb0005bf29a26de1af2b73cefa206b06e67ac | [Gaussian primitive-row 下降及逐字绝对界](https://github.com/Samsen879/a303656/blob/896cb0005bf29a26de1af2b73cefa206b06e67ac/analysis/r9-04-gap24-full-continuous-band/PROOF.md) |

以下独立证明从上述固定输入重建几何尾、投影和谱扣除。Selberg 同余谱隙及 McCurley 零点自由区作为外部定理；全 cusp 模数因子和投影相容性逐项核查。本包没有计算实际 Maass 特征值，也没有运行送审包自带的大规模回放。运行本包只需 Python 标准库。

    python3 -I -B replay.py
    sha256sum -c SHA256SUMS

## 一、量词与结论

固定 \(C>0\)、\(0<\epsilon\le1/100\)，令 \(H=CX^{2/3}, T=X/H, v=\lfloor X^{1/128}\rfloor,D=v^{29},\delta=\epsilon/T\)。对所有充分大的实数 \(X\)，所有实起点 \(X/3\le Z\le X\)，以及 \(\alpha=73,181\bmod216\) 分别成立。用原始物理乘子
\[
h_{X,Z}(t)=\widehat j_{\delta/4}(t)^4
 \left[b_{\operatorname{arcosh}(1+(Z+H)/12)}(t)
       -b_{\operatorname{arcosh}(1+Z/12)}(t)\right].
\]
令 \(B_*(v)=\min\{v,2^{\lceil512\,\mathrm{bitlength}(v)/\mathrm{bitlength}(\mathrm{bitlength}(v))\rceil}\}\)。在 \(B_*(v)\le B\le D\) 一致地，
\[
\left|\sum_{X^{1/6}<t<X^{3/8}}
  \beta_{\alpha,>B,X}(1/4+t^2)h_{X,Z}(t)\right|
 \ll_{C,\epsilon,c} H e^{-c\log X/\log\log X}=o(Ha_v),\qquad
 0<c<\log(16/9).
\]
其中 \(\beta\) 在同一特征值上合并所有选中字、层级和重数。固定 \(0<\kappa\le29\) 的 \(v^\kappa\le B\le D\) 同样得到一致小量。实参数 \(t\) 取正根一次；下端原子在中段，上端原子在远尾。

## 二、原物理数据与有限投影

对 \(M=(A,B;C,E)\)、\(\det M=24\)，原相位条件为 \(A-E,B+C\) 偶且 \(m=((A-E)/2)^2+((B+C)/2)^2\equiv\alpha\bmod216\)。另一对 \((A+E,B-C)/2\) 同为整数，范数 \(m+24\)。加 \(216\) 倍矩阵不改相位，因为半坐标变化为 \(108r\)，其平方变化为 \(216r u+11664r^2\)。距离满足 \(\cosh d(i,Mi)=1+m/12\)。写 \(n=4m\)，则两个原整数平方和为 \(n,n+96\)。

整数行 HNF 为 \((a,b;0,e)\)、\(ae=24\)、\(0\le b<e\)，共 60 个。每个整数矩阵有唯一的 HNF 及唯一的 SL2 左因子。PSL2 取一次全局负号商，原计数外因子 2 恢复 \(M,-M\)。同一几何点的不同 HNF/群标签按源重数保留。split 素数 \(p\ge5\) 处 \(24\) 为单位，CRT 可独立规定基模与各 split 局部因子。字投影在整个模 216 因子上是恒等。为避开局部重复的负号商，可以先在完整 SL2 因子作张量分解再取一次全局商。本源在相关局部中心符号下有对称性。

取 \(i_p^2=-1\bmod p\)。将输入 Gaussian 线 \(s=\pm1\) 送至输出线 \(f=\pm1\) 的条件是
\[
 C+sf B+i_p(sE-f A)=0.
\]
由此四项之和 \(S_p\) 为 0、1 或 2。并集 \(D_p=1_{p\mid n(n+96)}\)；双入射 \(N_p=1_{S_p=2}\) 是无序线对正规化子的陪集，强制同一个整数平方和的两个坐标同时被 \(p\) 整除。因 \(p\nmid96\)，恰有两个互斥根 \(0,-96\)，正规化子事件蕴含 \(p^2\mid n(n+96)\)。四个 Borel 陪集各有 \(p(p-1)\) 个点，重合时扣去一次 \(2(p-1)\) 个点，得到原有限密度 \(G_p=2(2p-1)/(p(p+1))\)。

在 Gaussian 坐标的任意酉表示中，记 \(P_{\mathcal B},P_N,A_p\) 为 Borel、正规化子及全群平均，\(W\) 为 Weyl 元。四个陪集平均的和为 \((1+W)P_{\mathcal B}(1+W)/(p+1)\)。Weyl 元平方属于 Borel 和正规化子，因此中心符号不会改变此式。去掉常数后，只有 Steinberg 的 Borel 固定方向存在，这由 \(P^1\) 上的双传递和 Frobenius 互反推出。在每份 Steinberg 中两点向量扣除均值，其平方范数为 \(2(p-1)/(p+1)\)，投影为
\[
\Pi_+=\frac{p}{2(p-1)}(1+W)(P_{\mathcal B}-A_p)(1+W).
\]
其像正规化子固定。故 \(\Pi_-=P_N-A_p-\Pi_+\) 是完整正交余项，而归一卷积
\(K_{D_p-G_p}=\frac{2(p-2)}{p(p+1)}\Pi_+-\frac2{p(p+1)}\Pi_-\)。
这里用的是整个有限表示，不只 Steinberg 的两个特征向量。

对固定 HNF \(H_0\)，原条件读在 \(gH_0\) 上。Gaussian 坐标共轭后这是上述核的固定**右平移**，可乘固定轴对角矩阵补足行列式。左投影与右平移交换，输入方向随 HNF 运输，输出方向固定。因此所有 HNF 用同一套左 deck 投影，基模相位由 split-deck 作用保持。投影的右端平移没有被错误当作源的自伴性。

原箱 \((v^{2^{-j-1}},v^{2^{-j}}]\)、\(K_j=12+2j\)，原系数 \(\rho_v(r)=(-1)^{\omega(r)}\)，限于各箱不超过 \(K_j\) 或恰有一个箱多一项。由 \(\sum_j K_j2^{-j}=28\) 得原支撑 \(r\le v^{29}\)。用 \(y_p=(p+1)/(2p-1)\)，对 \(D_p=G_p+(D_p-G_p)\) 多线性展开，精确得到
\[
 B_d=\sum_{r:d\mid r}\rho_v(r)y(r)G(r/d),\qquad
 B_{ab}\prod_{p\mid a}k_p^+\prod_{p\mid b}k_p^-,
\]
\[
 k_p^+=\tfrac{p-2}{p-1}S_p-\tfrac{4(p-2)}{p^2-1},\qquad
 k_p^-=\tfrac{S_p}{p-1}-N_p-\tfrac2{p(p-1)}.
\]
\(y_pG_p=2/p\)。字在每个素数只能常数、正线、完整负余部三选一，故 \((a,b)=1\)，不同字正交，即使两字有共同活跃素数或同一 Laplace 特征值。字投影和谱投影交换。同一 \(b>B\) 之下保留所有允许的 \(a\)；补池取 \(b\le B\)。未合并或跨层重复的特征值在取绝对值前线性合并。有限 deck 作用由等距变换给出，也保持常数、离散与连续子空间。

## 三、几何尾的独立估计

逐 \(S_p=0,1,2\) 可得
\[
 |k_p^-|\le 2p^{-1}1_{p\mid n(n+96)}
           +1_{p^2\mid n(n+96)}+3p^{-2}.
\]
对每个固定 \(b\)，展开原 \(B_{ab}\)，在其余积的每个素数允许缺席、进 \(a\) 或进原系数的额外支撑。只在上界取绝对值及放掉原箱约束。这样正支持的总因子至多 \(\prod_{p\le v}(1+y_p(G_p+|k_p^+|))\)。因 \(y_p|k_p^+|\le 2/p,1/2,1\) 分别对应三值，上式至多 \(\prod(1+4/p)\prod(1+S_p/2)\)。每个 S=2 的素数在一侧平方和至少二次；S=1 至少一次。用 \(r_2(u)\le4\tau(u)\) 及 \(\tau_3(p^e)/\tau(p^e)=(e+2)/2\)，连同几何重数得上界 \(16(1+\log v)^{12}\tau_3(n)\tau_3(n+96)\)。Euler 界用 \(s=1+1/\log v\)、\(p^{s-1}\le e<3\)。保留端点的平滑环带非负且至多一，只有其上界支撑需要 \([R_1-\delta,R_2+\delta]\)，对应 \(n\asymp X\) 的实区间长 \(O(H)\)。

将负字拆成选常数、一次整除、平方整除的互素积 \(b_0,b_1,b_2\)。CRT 模数 \(b_1 b_2^2\)，根数 \(2^{\omega(b_1)+\omega(b_2)}\)，每根至多 \(L'/ (b_1 b_2^2)+1\) 个整数，其中 \(L'=O(H)\)。长度部分逐素数是 \((3+4+2)/p^2\)。因平方自由 \(9^{\omega}\le\tau_9\)，除数和及二进分块给出 \(O(H(1+\log B)^8/B)\)。端点部分的逐素数权是 \(2+4/p+3/p^2\)。在平方自由数上是 \(2^{\omega}*g\) 的相应展开，其中 \(g(p)=4/p+3/p^2\)，用 \(\sum g(d)/d<\infty\) 和 \(\sum_{j\le x}\tau(j)\le x(1+\log x)\) 得 \(O(D(1+\log D))\)。平方整除项和端点 \(+1\) 均有独立控制。

分割素数于 \(Y=\log(KX)/(\log\log(KX))^3\)，小素数总成本 \(o(\log X/\log\log X)\)，大素数由 \(\tau_3(p^e)\le3^e\) 得每侧常数 \(\log3+o(1)\)。所以全几何尾至多
\[
 (1+\log v)^{12} e^{(\log9+o(1))\log X/\log\log X}
 \left[O(H(1+\log B)^8/B)+O(D(1+\log D))\right].
\]
\(\log B_*=(\log16+o(1))\log X/\log\log X\)，来自 \(512/128=4\) 和 bitlength 的误差 \(O(1)\)；第一项的阈值函数最终递减。第二项有固定幂差。所需 Brun 下界只须某个固定对数幂。独立用 Rosser–Schoenfeld 的 \(\pi(u)<1.25506u/\log u\) 和分部求和，得每箱 \(\sum 2/p<3\)；上界低于 8 的箱直接核对。令 \(Q_j=\prod(1-2/p)\)，偶截断 \(U_j\ge Q_j\)，其超限项 \(V_j\le3^{13+2j}/(13+2j)!\)，且 \(Q_j\ge e^{-5}\)。故 \(\sum V_j/U_j<1/2\)，而 \(a_v=\prod U_j(1-\sum V_j/U_j)\ge\tfrac12\prod Q_j\gg (1+\log v)^{-10}\)。最后只用 Euler 比较 \(\sum 1/p\le e\log(1+\log v)\)；本证无需送审报告较强的有限常数。 [Rosser–Schoenfeld 原论文](https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-6/issue-1/Approximate-formulas-for-some-functions-of-prime-numbers/10.1215/ijm/1255631807.full)

## 四、同一投影的谱扣除

1. **真实陪集计数。** \(S_p\) 是四个单独入射陪集之和，不是指标 \(D_p\)。\(k^+,k^-\) 的两份绝对系数质量相加为 \(5+G_p<6\)。逐 \(d\) 对任意选中字上界为 \(|B_d|6^{\omega(d)}\)。重新展开 Brun 给 \(\sum |B_d|6^{\omega(d)}\le\sum_{r\le D}5^{\omega(r)}\le D(1+\log D)^4\)，因 \(y_p(6+G_p)\le22/5\)。每个基模单一余数结合每个局部陪集，由 CRT 成为一个实际同余子群的陪集 \(\Gamma\rho\)。它的核于是 \(K_\Gamma(i,\rho H_0 i)\)。投回共同 principal cover 时，归一拉回的两个评价贡献 \(1/[\Gamma:\Gamma_{\rm principal}]\)，被重复评价数抵消，故对每一个谱段均无额外指数。固定 HNF 点和其 SL2 平移上的热核，对角逐项不超过全模群热核，因而 Cauchy–Schwarz 给统一的离散加连续谱质量 \(O(1+U^2)\)。此论证依赖此处明确的陪集展开。常数项由至少一个 \(p\mid b\) 的零均值精确消失。
2. **三段实/补谱。** Mehler 积分给固定大半径 \(R\) 上 \(|\phi_t(R)|\ll e^{-R/2}t^{-1/2}\)（\(t\ge1\)）。直接在距积分端点 \(t^{-1}\) 处分割，并在余区对单调振幅作 Dirichlet 界即可。圆盘积分换序为 \(4\sqrt2\int_0^R\cos(tu)\sqrt{\cosh R-\cosh u}\,du\)；分部积分一次后同样分割，得到 \(b_R(t)\ll e^{R/2}t^{-3/2}\)，小圆盘归一化得到四圆盘界 \(\min(1,(\delta t)^{-6})\)。在物理变量中 \(\partial_Y b_{\operatorname{arcosh}(1+Y/12)}=(2\pi/12)\phi_t\)，因此逐字仍为原端点差。低频可用 Selberg \(3/16\) 让互补参数 \(\le1/4\)，Mehler 界给 \(O(H X^{-3/128}\log^5 X)\)，已够主定理。用 Kim–Sarnak \(7/64\) 可复原报告低段 \(H X^{-21/128}\log^5 X\)。中段 \(1\le t\le X^{1/6}\) 连同下端原子为 \(O(HX^{-3/128}\log^4 X)\)。远尾 \(t\ge X^{3/8}\) 连同上端原子是 \(O(X^{1/2} \delta^{-6}D(X^{3/8})^{-11/2}\log^4 X)=O(X^{85/128}\log^4 X)\)，余量恰 \(1/384\)。各频段同时包括连续部分。 [Kim–Sarnak 原文，附录 2](https://www.ams.org/journals/jams/2003-16-01/S0894-0347-02-00410-1/)
3. **原带连续谱。** 固定头 #3455 的 cusp 归一化是 \(N^{-s}\) 的有向原始行和，平方求和仅一个全局 \(1/2\)。复查其范数编码 \(n\equiv|\beta|^2\bmod M\)：原掩码与有限 Fourier 变换后的掩码，均对同一个原始向量先应用等范数框架，再作积分均值，因此没有将 Fourier 后单个坐标误作仍有同余间距。框架 \(b\varphi(N)\) 与 Parseval 系数 \(b/(2N\varphi(N))\) 相乘给 \(b^2/(2N)\)，即全 cusp 均方中 \(1/N\)。两个 Gaussian AFE 和的动权由 Mellin、Stirling 与间距均方控制。倒数 \(L\) 界使用 McCurley 的**全模数**乘积零点自由区，在 \(|\Im|\ge2\) 远离可能的实零；核对了 Kadiri 2.2，有别于她的另一个有限模数改进。复核到 \(U\log^{17}(2+NU)/N\)。[Kadiri，定理 2.2](https://www.cs.uleth.ca/~kadiri/articles/explicit_zerofree_regions_for_dirichlet_l_functions.pdf)
4. **逐字传递。** #3517 在 60 个固定 index-24 Gaussian 格上以 \(\pi,\bar\pi\) 乘法作下降。原始性必须排除对侧 Gaussian prime。原始行矢量满足 \(F_+=p^{-s}U(F-F_-),F_-=p^{-s}V(F-F_+)\)，合并的逆范数至多 \(1/(1-1/p)\)。正线投影的单位化常数平方 \(2(p-1)^2/(p+1)\) 含全 \(p-1\) 射影重数。两端分别下降给每端 \(5^{\omega(a)}a^{-3/2}\)。原模 216 的相位留在有界 HNF 块里，无需与 HNF 置换交换；剩余 \(P_N-A_p-\Pi_+\) 作为缩小范数的投影留在未下降私因子，Gaussian 相似保持无序线对。原有限源范数给 \(I_N|B_{ab}|2^{\omega(ab)}a/(ab)^2\)；乘 \(25^{\omega(a)}U/(Na^2)\) 并用 \(N=216ab,\ I_N\ll(ab)^3\) 得逐字绝对界 \(|B_{ab}|50^{\omega(a)}2^{\omega(b)} U\log^{17}(2+DU)/a\)。因此确实适用任意选中字，尤其同一个 \(b>B\)，不依赖全连续谱有符号相消。
5. **对字求和。** 直接展开 \(B_{ab}\) 后，合并原额外支撑和 \(a\) 的局部权是 \((50y_p+2)/p=(27+75/(2p-1))/p\)。校正 Euler 乘积收敛，\(\sum_{b\le R}\prod_{p\mid b}2y_p\ll R\) 由卷积求和。对 split 素数的 \(27^{\omega}\) 用 \((\zeta(s)L(s,\chi_4))^{27/2}\) 的非负系数与 \(s=1+1/\log D\)，得到 \(O(R(1+\log D)^{27/2})\)。原物理乘子 dyad 成本是 \(U\min(HX^{-1/2}U^{-1/2},X^{1/2}U^{-3/2})\)，于 \(U=T\) 两边为等比，给 \(O(\sqrt H)\)。取 \(R=D\) 得同投影连续带 \(O(X^{215/384}\log^{61/2}X)\)。几何恒等式减去这项和三个谱段，剩下严格是原离散开带。所有扣项均有固定幂余量，可吸收进第三节的次幂指数。

## 五、保留池的符号与物理非恒消失是另两件事

原两相位的第一壳分别 \(73,181\)，其矩阵重数 \(64,128\)；下一壳至少相差 216。两个首壳的 \(m(m+24)\) 平方自由，故所有正规化子事件为零，原权分别 \(1349/5597,2327/29241\)。令 \(z_p=y_p(G_p+k_p^+), w_p=y_pk_p^-\)，每个负支撑在合并正字后精确为 \(w(b)\partial_b W_v(z)\)。在首壳异常素数外两数反号且 \(O(p^{-2})\)。故 \(\sum_b\sqrt b\,|w(b)\partial_b W_v(z)|\le\prod_p(1+|z_p|+\sqrt p|w_p|)\ll_\alpha1\)。首壳保留系数趋向原正权；这里允许有理 Brun 系数和支撑项取负。

用偶 Gaussian \(Q_T\)（中心 \(\pm3T/2\)，宽 \(T/\sqrt{16\log T}\)）及 \(Q_T(t)\cos(\ell_\alpha t)\) 作两个独立测试，其中 \(\ell_\alpha=\operatorname{arcosh}(1+\alpha/12)\)。一次计正频的逆球变换系数是 \(1/(2\pi)\)。在首壳，固定半径球函数的首项 \((2/(\pi t\sinh\ell_\alpha))^{1/2}\cos(t\ell_\alpha-\pi/4)\) 与余弦相乘留下常频，主常数为 \(3\sqrt2\,r_\alpha P_\alpha/[16\pi(\alpha(\alpha+24))^{1/4}]\)。其余物理壳由固定距离缺口和 Gaussian Abel 核得到超幂衰减；未调制测试所有壳均有正距离缺口。带外远离 \(T\le t\le2T\) 的实频、低频与虚频由上述陪集 Gram 界和 Gaussian 衰减扣除；连续项在字和中用 \(R=B_*\)，为 \(O(TB_*\log^{61/2}X)=o(T^{3/2}/\sqrt{\log T})\)。因此调制和有严格正主项，未调制和是小量。对已经合并的净系数，先由调制和给总变差，再由未调制和劈分，得到正负两部各非空且有报告同一首项的一半为下界。该论证只使用 Gaussian 测试，保持基模全方向。

原物理非恒消失另证。若有限多个不同实参数的球形端点差线性组合在起点开区间恒零，由实解析性及对起点求导，得到有限球函数和 \(F(Y+H)=F(Y)\)；每个实球函数在 \(Y\to\infty\) 衰减，故 \(F=0\)。径向算子 \(-Y(Y+24)\partial_Y^2-(2Y+24)\partial_Y\) 有相异特征值 \(1/4+t^2\)，逐个套上其余一次因子的乘积，推出所有原系数零。中央 dyad 上 \(t\delta/4\le1/200\)，球函数角积分的实部给 \(\widehat j_{\delta/4}(t)\ge1/2\)，因此非零净系数没有被圆盘全灭。固定充分大的 \(X\) 和各相位，剩余物理净项在闭起点区间只有有限零点。

未验证项仍是剩余池的逐窗下界以及物理净项的逐窗符号或数量级。可用的充分门槛是 \(\mathcal D_{\alpha,\le B_*}\ge-Ha_v/9\)，其相对原 \(-4Ha_v/27\) 留 \(Ha_v/27\) 给未知符号尾误差。以上不提供这个门槛。有限回放只核查整数代数、实际反控和幂次账本，外部标准谱论定理作为输入。
