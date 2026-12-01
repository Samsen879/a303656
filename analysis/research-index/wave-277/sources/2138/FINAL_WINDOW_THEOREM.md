# A303656 N1：真正整窗起点降至 \(2^{2^{76}}\)

## 1. 定理、对象与冻结来源

令
\[
\mathcal E=\{n\in\mathbb Z_{>0}:n\ne a^2+b^2+3^c+5^d
\text{ 对所有 }a,b,c,d\in\mathbb Z_{\ge0}\},
\qquad N(X)=\lfloor2X\rfloor-\lfloor X\rfloor.
\]
本批证明的结论是：

> **对每一个实数 \(X\ge2^{2^{76}}\)，**
> \[
> \frac{\#(\mathcal E\cap(X,2X])}{N(X)}
> <\frac{224202358692674}{10^{18}}
> =224.202358692674\,\mathrm{ppm}.
> \tag{T}
> \]

这严格优于 #2057 的 \(224.202369437801\) ppm，同时把其充分起点中的
参数 174 降为 76。这里没有声称真实整数问题的最优起点是该值，也没有
把某个加权平均、有限局部比例或模型概率当作 (T) 的整数比例。

主线冻结为 `21ca85cc4eb2058ea165ceedabeb60425532a54d`；使用的两个独立
复验分支是 #2057 `44316a4502ed45df8908caa74749ac0c0664dcf1` 和 #2059
`60f7891f82f381e59958a003c8b7a4dad67c67da`。#2057 的真实内矩形、物理
选择器、条件历史、实际平方和相关公式、带形状格点界及真实分母桥梁保持
原定义。#2059 只以其已经成立的逐条件逆矩退款进入同一个零阈值包络。
**43/127 共享指数 Jensen 候选不进入本定理。** 后来探索的三轴矩形
逆矩加强也不进入本定理。

完整模块证明分别见：

- 冻结 #2057 `FINITE_WINDOW_THEOREM.md`、`LOW_HEAD_PROOF.md`、
  `FULL_PERIOD_L2_PROOF.md`、`SHAPED_LATTICE_PROOF.md`；
- `agent_endpoint/COUPON_INVERSE_MOMENT_PROOF.md` 与
  `agent_endpoint/ADAPTIVE_SOFT_SQUARE_PROOF.md`；
- `agent_tail/ENERGY_COMPLETE_TAIL.md`、
  `agent_tail/BMOR_SPLIT_PRODUCT_AUDIT.md`、
  `agent_tail/INERT_SIGNED_PROJECTION.md`；
- `PREFIX_L2_REFINEMENT.md` 和 `GAUSSIAN_MERTENS.md`。

条件方差的原始量词也逐字核对于 `agent_tail/PR327_CONDITIONAL_SOURCE.md`：
它固定的是 \(Y\) 处的**整个目标历史**，而且覆盖每个有限终层，足以支持
下文依赖 \(s,\kappa\) 的自适应测试。

下文明确给出这些模块之间的全部接口、最终常数和量词。

## 2. 实际计数、两种投影与固定参数

固定
\[
Z=21\cdot2^{70}=24792424035065637371904,
\quad q=\operatorname{lcm}(1,\ldots,Z),
\quad q_I=216\prod_{\substack{7\le p\le Z\\p\equiv3\pmod4}}p.
\tag{1}
\]
故 \(q_I\mid q\)。它们在整个实半轴 \(X\ge2^{2^{76}}\) 上固定。

对每个这样的实数 \(X\)，写 \(C=\log X\)，取真正内矩形
\[
L_a=\left\lfloor\frac{\log(X/4)}{\log a}\right\rfloor+1\quad(a=3,5),
\qquad
\mathscr S_X=\{3^c+5^d:0\le c<L_3,\ 0\le d<L_5\}.
\]
\(\mathscr S_X\) 是保留重数的标签多重集，每个标签至多 \(X/2\)。令
\[
Y_X(n)=\frac1{\pi L_3L_5}\sum_{s\in\mathscr S_X}r_2(n-s),
\qquad
A_XF=\frac1X\sum_{X<n\le2X}F(n).
\tag{2}
\]
每个原异常整数都满足 \(Y_X(n)=0\)。这里的 \(r_2\) 仍是有符号、有序
平方和计数；没有把其重数改成 Boolean 指示。

对任意 \(Q\mid q\)，令 \(\mu_{X,Q}\) 为同一实际标签模整个 \(Q\) 的
分布，\(P_Q\) 为两根原生指数的最终整周期分布，并令
\[
\nu_Q(u)=Q^{-1}\#\{v,w\pmod Q:v^2+w^2=u\},\qquad
J_Q=\mu_{X,Q}*\nu_Q,\quad H_Q=P_Q*\nu_Q.
\]
同一根指数在各素数坐标之间始终共享；不假设这些坐标独立。以下内积
使用有限目标模空间的均匀概率测度。简写 \(H=H_q\)、\(J=J_q\)。

## 3. 逐完整条件历史的头部输入

保留冻结的物理相位选择器。令 \(\kappa=\kappa_\phi\in\{1,2\}\)，
\(s=S_Y>0\)，其中固定低层截止为 \(Y=35801\)。对每个完整的已选种子
及低层目标历史、每个包含低层的有限惯性素数终层 \(\mathcal A\)，有
\[
\mathbb E[S_{\mathcal A}\mid\mathcal F_Y]=s,
\qquad
\operatorname{Var}(S_{\mathcal A}\mid\mathcal F_Y)
\le\alpha s^2+\beta s.
\tag{3}
\]
令
\[
(c,d,e)=\frac{(271772074279126736580,\ 759407019371064967,
\ 291803558458345998)}{10^{24}},
\quad A_0=\frac1{1-e},\quad\alpha=A_0-1,
\quad\beta=(c-d)A_0.
\tag{4}
\]
定义 \(b(s)=A_0s+\beta\) 与
\[
Q_0(s)=1-\frac{s}{b(s)}=\frac{\alpha s+\beta}{A_0s+\beta}.
\]
#2059 的逐种子逆矩退款给同一个物理总体中的包络上界
\[
\mathbb E Q_0(S_Y)\le B_*:=
\frac{155939737338825054521745}{695533608\,10^{18}}
<\frac{224201585006408}{10^{18}}=:B.
\tag{5}
\]
这是在原条件历史上的包络改进；没有把仅在最终全窗成立的一个减量
任意减到每个切片。

原顺序 coupon/pencil 凸序证书与物理直方图给严格联合矩界
\[
\mathbb E[\kappa^{-10}S_Y^{-10}]<K_{10}:=\frac{2869}{600},
\quad
\mathbb E[\kappa^{-2}S_Y^{-2}]<\frac7{20},
\quad
\mathbb E[\kappa^{-2}S_Y^{-3}]<\frac{31}{100}.
\tag{6}
\]
第一项由完整续段矩 \(M_{10}<151\) 与物理联合矩
\(H_{10}<19/600\) 相乘得到。后两项的 \(\kappa\) 指数都为 2，特别是
最后一项不能误写成 \(\kappa^{-3}\)。完整 35803 层到 35801 层的转移
是条件 Jensen；\(\kappa\) 在该条件层已可测。
这些矩界有 root 的稠密生成函数实现和 endpoint 的独立 coupon 实现。

## 4. 自适应软平方测试及其合法整数桥梁

取 \(k_0=8/225\)，以及下文证明的确定上界
\[
c_*:=\frac{5571541}{10^6}\ge C_{\rm split}(Z).
\]
冻结低头部引理给真正整模 Gaussian profile 的点态下界
\[
H\ge\zeta:=\lambda\kappa S_{\mathcal A},
\qquad\lambda=\frac{k_0}{c_*}.
\tag{7}
\]
\(\zeta\)、\(s\)、\(\kappa\) 都只读取 \(q_I\) 的目标坐标。
分裂 Euler 因子 \(c_*\) 是确定常数。

最终选取
\[
w=\frac{149}{1000},\qquad
 t=\lambda w=\frac{47680}{50143869},\qquad
T=\max\{t,\lambda\kappa b(s)\},\qquad
 a=T^{-1},\qquad g=(1-\zeta/T)_+.
\tag{8}
\]
\(T\) 在揭示余下惯性目标之前已经由完整低历史确定；\(a,g\) 是
\(q_I\)-周期函数，\(0\le g\le1\)，\(0\le ag\le1/t\)。

若 \(U\ge0\)、\(\mathbb EU=s\)、\(\mathbb EU^2\le s b(s)\)，二次
主函数逐点给
\[
\mathbb E(1-U/z)_+^2
\le Q_0(s)+\frac{s}{b(s)}(1-b(s)/z)_+^2.
\tag{9}
\]
当 \(z\le b\) 时使用 \((1-U/b)^2\)，当 \(z\ge b\) 时使用
\((1-U/z)^2\)。应用于 \(z=\max\{w/\kappa,b(s)\}\)，再乘
\(s^{10}\) 优化正部二次多项式，得到
\[
\mathbb E g^2\le B+\delta,
\quad
\delta=K_{10}\,h_{10}\frac{(w-\beta)^{12}}{A_0^{11}w^2},
\quad h_{10}=\frac{4\cdot10^{10}}{12^{12}}.
\tag{10}
\]
一般阶数的常数为 \(h_r=4r^r/(r+2)^{r+2}\)。保留 \(\kappa\) 的
联合矩是由 \(w-\kappa\beta\le w-\beta\) 得到的上界，没有把相位
与生存质量独立化。

同一个条件计算还给
\[
\mathbb E(a^2g^2)\le D_{\rm test}:=
\frac{c_*^2}{k_0^2 A_0^3}
 \left(\alpha\frac7{20}+\beta\frac{31}{100}\right)
+\frac{\delta}{t^2}.
\tag{11}
\]
关键是
\[
\frac{Q_0(s)}{(\lambda\kappa b(s))^2}
\le \frac{c_*^2\kappa^{-2}}{k_0^2A_0^3}
  \left(\alpha s^{-2}+\beta s^{-3}\right).
\]
这比用 \((B+\delta)/t^2\) 控制测试范数强，但不改变原始平方误差预算。

对每个真正整数 \(n\)，有
\[
\mathbf1_{Y_X=0}\le[g-a(Y_X-H)]^2.
\tag{12}
\]
因为在零事件上，\(g+aH\ge g+a\zeta\ge1\)；在其余点右边是非负
平方。原始平方项仅使用 \(a\le1/t\)，因此仍支付整个 \(q\) 上的
\((R+\Phi)/t^2\)。

而带符号项具有精确投影恒等式
\[
\langle ag,J_q-H_q\rangle_q
 =\langle ag,J_{q_I}-H_{q_I}\rangle_{q_I}.
\tag{13}
\]
这是同一实际标签和同一整指数周期的约化；范数核也精确约化。
因此只在该带符号项中使用
\[
|\langle ag,J_q-H_q\rangle_q|
\le\sqrt{D_{\rm test}\Phi_I},
\quad\Phi_I=\|J_{q_I}-H_{q_I}\|_{q_I}^2.
\tag{14}
\]
实际格点引理接受任意有界周期测试，不要求它只依赖 \(H\) 或具有
光滑性。对 \(ag\) 使用其上界 \(1/t\)，支付同样的端点余项。

## 5. 完整混合导子尾及有限前缀误差

令 \(L=\log Z\)。对每个整数 \(Z\ge3^{31}\)，完整正导子尾满足
\[
\mathcal B_E(Z)=12Z^{-3/4}+168Z^{-7/8}
              +\frac{6019+10L+37/L}{Z}.
\tag{15}
\]
更精确地，令 \(\rho(d)\) 为同一整模最终指数分布的真实碰撞概率，则
\[
\frac4{\pi^2}\sum_{\substack{d\ \mathrm{odd}\\d\nmid q}}\frac{\rho(d)}d
+\frac{24}{\pi^2}\sum_{\substack{4\mid d\\d\nmid q}}\frac{\rho(d)}d
<\frac{24\mathcal B_E(Z)+3936/(25Z)}{\pi^2}.
\tag{16}
\]
这里包含每个混合余因子、每个高素幂、以及 2、3 的恢复项。证明使用
Cochrane–Pinner 的明确子群加法能量定理、真正两轴碰撞、完整余因子
函数 \(I\) 的单调次可加性、带符号 Mellin 下端补款，以及不假设阶数
如何提升的完整深素幂付款。不存在未付的阶数截断。

对每个 \(C=\log X\ge140\) 的实际内矩形，有限前缀转换给
\[
R(C,Z)=\frac{101}{100}
\frac{24\mathcal B_E(Z)+3936/(25Z)}{\pi^2}
+\frac{20000(1+2\log C)+512}{C}.
\tag{17}
\]
最后一项保留全部有限标签、粗导子和对角付款。

Rosser–Schoenfeld 的普通 Mertens 上界给
\[
S(Z):=\frac{891}{500}\left(L+\frac1{2L}\right)
>\sum_{d\mid q}\frac1d.
\]
原始平方误差用全模上界
\[
\Phi(C,Z)=\frac{50}{9C}\left[\frac32(S(Z)-L)+\frac85\right]
+\frac{325}{108}\frac Z{C^2}
+\frac{775}{72}\frac{S(Z)}{C^2}.
\tag{18}
\]
其原始 Gaussian 权重是 \(w(d)=1,0,4\)，分别对应奇数、2 模4和4的
倍数。低导子项使用精确有限轨道误差，而高导子仍全部在 Euler 质量中。

对惯性投影，令 \(W=\sum_{d\mid q_I}w(d)/d\)。BMOR 的惯性 Euler
估计和四个保留的平方自由因子给
\[
W<\sqrt{\frac{761}{100}L}=:W^+(Z).
\]
对 \(\log Z\ge103/2\)，先在 \(D=10^6\) 精确计算合法导子质量
\(W_D>8.46\)，再把每个小导子乘以一个唯一的惯性大素数
\(D<p\le Z/D\)。BMOR Corollary 1.7 的确定区间下界给
\[
\sum_{\substack{D<p\le Z/D\\p\equiv3(4)}}\frac1p>0.497,
\qquad
\sum_{\substack{d\mid q_I\\d\le Z}}\frac{w(d)}d>\frac{63}{5}.
\]
这些乘积两两不同；有限枚举只验证确定的导子质量。由此带符号项可用
\[
\Phi_I(C,Z)=\frac{50}{9C}\left(W^+(Z)-\frac{63}{5}\right)
+\frac{325}{108}\frac Z{C^2}
+\frac{80}{27}\frac{W^+(Z)}{C^2},
\tag{19}
\]
其有效域是每个整数 \(Z\) 满足 \(\log Z\ge103/2\)，以及每个实数
\(C\ge\max(140,2Z)\)。\(q_I\) 无 5-预周期，且其截断 3-adic
归一化矩 \(\mathbb E(v_3+v_3^2)=6/5\)，解释最后的 \(80/27\)。

分裂 Euler 上界为
\[
C_{\rm split}(Z)^2<\frac{301}{500}\log Z
\quad(\log Z\ge32).
\tag{20}
\]
BMOR Theorem 1.2 在 \(q=4\) 时无条件给
\(|\theta(x;4,a)-x/2|<x/(840\log x)\) 对所有 \(x\ge8\cdot10^9\)。
部分求和的两端误差合为
\(1/(840L)+3/(1680L^2)\)，平方 Euler 乘积的指数误差为
\(1/(420L)+1/(280L^2)\)。高次素数幂尾对上界的符号是负的。
结合已证明的 Gaussian Mertens 常数、保留惯性素数
\(3,7,11,19,23\)，其有理常数为
\(197074944/327511835\)。在 \(L\ge32\) 上取指数上界后小于
\(301/500\)。没有 GRH 假设。

所用新增公开主来源：

- Cochrane–Pinner, *Explicit bounds on monomial and binomial exponential sums*,
  Theorem 2.1, PDF p.3：
  <https://math.k-state.edu/about/personal/pinner/binsumRevised.pdf>。
- Bennett–Martin–O'Bryant–Rechnitzer, *Explicit bounds for primes in arithmetic
  progressions*, Theorem 1.2、(1.10)–(1.11)、Corollary 1.7，印刷页431、434：
  <https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf>。
- Rosser–Schoenfeld (1962)，普通素数与 Mertens 界：
  <https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf>。

## 6. 最终整窗付款及有理数证书

令 \(\epsilon=2^{-220}\)、\(f=1+10^{-18}\)。冻结的实际移位与格点
桥梁、(10)–(14) 给下列充分付款：
\[
\Delta=\delta+
 \frac f{t^2}\bigl(R(C,Z)+\Phi(C,Z)+3\epsilon\bigr)
 +2f\sqrt{\Phi_I(C,Z)D_{\rm test}}
 +\frac{6f\epsilon}{t}.
\tag{21}
\]
对原始平方项必须使用 (18)，只能对带符号项使用 (19)。

实际核算取更小的
\[
C_0=\frac{693147}{10^6}\,2^{76}<\log(2^{2^{76}}),
\quad
51.564812<\log Z<51.564883.
\tag{22}
\]
所有平方根及四、八次根按有利于上界的方向取整。\(\pi^{-2}\) 使用
\(2500/24649\) 上界。\(\log C_0<(25/36)76\) 给有限前缀分子中的
有理数上界。特别地，(20)、(22) 证明
\(C_{\rm split}(Z)<5571541/10^6=c_*\)。

以下每项均是概率 \(10^{-18}\) 单位的向上取整：

| 付款 | 向上取整 |
|---|---:|
| 条件软平方增量 \(\delta\) | 113197766 |
| 完整混合导子尾 | 534574487 |
| 实际有限矩形、粗导子和对角 | 45016175 |
| 全模前缀平方误差 | 7318 |
| 惯性投影带符号混合项 | 80890520 |
| 剩余实际端点项 | 1 |

先精确相加各有理上界、最后取整，得到
\[
\lceil10^{18}\Delta\rceil=773686264.
\]
表中逐项上取整之和可以略大，不用于代替该精确合计。原有两 tick 储备
覆盖周期均值及 \(X\)-归一化到真实分母的比较，因此
\[
224201585006408+773686264+2=224202358692674,
\]
即得到 (T)。与 #2057 目标之间还留有 \(10745127\) 个概率
\(10^{-18}\) 单位的严格余量。

独立的最终门是 `agent_threshold/verify_final_s76.py`。root 的
`root_window_gate.py` 从另一份实现得到同一个总付款与最终上界。

## 7. 为何量词覆盖每一个更大的实数 X

首先，最终参数满足
\[
Z\ge3^{31},\quad\log Z>103/2,\quad C_0\ge2Z,\quad C_0\ge140.
\]
冻结的 \(\log q<(26/25)Z\) 及 \(\log2>69/100\) 给
\[
\log_2 q<\frac{104}{69}Z,
\qquad\frac{104}{69}Z+230<2^{75}.
\]
故 \(q/\sqrt X<2^{-230}\) 对整个要求的实半轴成立。原有限谱与实际
格点端点的其他充足门为
\[
2^{76-5}>10\cdot2^{33}+320,
\qquad1000(1+2^{-230})<1024.
\]
它们在短脚本中以整数/有理数直接核对，保证同样的
\(\epsilon=2^{-220}\) 余项。

固定 \(Z,q,q_I,t,c_*\) 后，头部与矩预算不再依赖 \(X\)。
\((1+2\log C)/C\) 在本域单调下降；(18)、(19) 是正系数的
\(C^{-1},C^{-2}\) 组合，亦单调下降；格点及周期端点比率随 \(X\)
增大下降。故在较小的 \(C_0\) 核算已控制每个实际
\(C=\log X\ge\log(2^{2^{76}})\)。

最后仍使用
\(N(X)=\lfloor2X\rfloor-\lfloor X\rfloor\)，并以固定 \(f\) 及两 tick
储备覆盖 \(X/N(X)\) 和周期残余。没有把实数 \(X\) 的窗口偷偷换成
整点端点或只在一列整数 \(X\) 上成立的窗口。

## 8. 同量词的参数证书障碍：为何当前固定预算不能到 s=75

以下是**指定上界证书族的不能通过结果**，不是关于真正异常整数密度的
下界。明确保留的约束为：

1. 原 \(r=10\) 软平方增量 (10)，固定 \(K_{10}=2869/600\)；
2. 原始平方误差仍支付 \(R/t^2\)，其完整能量尾预算至少保留
   \(24\cdot12Z^{-3/4}/\pi^2\)；
3. 使用的分裂 Euler 平方预算 \(G(Z)\) 至少为
   \(c_5\log Z\)，其中 \(c_5=197074944/327511835\)。这包括本文
   BMOR 的 \((301/500)\log Z\) 预算及先前 Gaussian 预算；此处不是
   对实际 Euler 乘积声称下界；
4. 整数截点 \(Z\ge3^{31}\)，且保持本前缀引理的 \(C\ge2Z\)。

即便允许在此族中任意选取阈值、任意选取截点，甚至把所有带符号项、
全部 \(\Phi\)、深素幂、有限矩形及端点付款都删掉，也不能在任何
\(X_0\le2^{2^{75}}\) 的端点通过旧的 ppm 目标。

证明如下。由于 \(\log2<25/36\)，放宽到
\[
C\le C_{\max}=\frac{25}{36}2^{75},
\quad Z\le Z_{\max}=\frac{25}{72}2^{75}.
\]
令 \(w=tc_*/k_0\)，并记
\[
a=K_{10}h_{10}/A_0^{11},\quad
 d(Z)=\frac{c_5\log Z}{k_0^2}
       \frac{288}{\pi^2}Z^{-3/4}.
\]
被保留的付款至少为
\[
F(w,Z)=\frac{a(w-\beta)_+^{12}+d(Z)}{w^2}.
\tag{23}
\]
\(L e^{-3L/4}\) 对 \(L\ge\log(3^{31})>34\) 严格下降，因此最有利
截点是已经放宽的 \(Z_{\max}\)。用 \(\pi<22/7\)、有理数对数下界和
根的上取整，得一个显式有理数 \(d_0\le d(Z_{\max})\)。

对 \(w\le\beta\)，(23) 随 \(w\) 下降；对 \(w>\beta\)，令
\(v=w-\beta\)，导数符号等于
\[
Q(v)=a v^{11}(10v+12\beta)-2d_0.
\]
它严格递增且只有一个正零点。因此有理二分给全连续域的严格下界
\[
\inf_{Z,w}F(w,Z)>
\frac{926408122}{10^{18}}
>\frac{785000000}{10^{18}}
>\frac{224202369437801}{10^{18}}-B_*.
\tag{24}
\]
`agent_threshold/verify_s75_budget_obstruction.py` 以全有理数复验 (24)。
root 的 `root_s75_obstruction.py` 使用另一条更短证明：在 \(w\le1/10\)
时只用尾项；在 \(w>1/10\) 时将头部下界为
\(a(1-10\beta)^{12}w^{10}\)，并利用
\[
\min_{w>0}(a_1w^{10}+d_0/w^2)^6
=\frac{6^6}{5^5}a_1d_0^5.
\]
其精确比值大于允许预算六次方的 2.436 倍。两种独立论证均没有依靠
离散参数网格搜索。

由于任意要覆盖所有 \(X\ge X_0\) 的证书必须在 \(X_0\) 本身通过，
上述全截点、全阈值障碍也允许截点随 \(X\) 变化。它不阻止引入新的
矩信息、更强尾界、条件化原始平方误差或不同证书。

## 9. 下一步的可判别门与最短复验

若保持第8节其他预算、只改善 \(K_{10}\)，要让 s=75 **有可能**通过，
一个必要条件是
\[
K_{10}<\frac{1767061}{10^6}=1.767061.
\tag{25}
\]
推导不是外推：在最优点，若允许总付款放宽为
\(M=785\cdot10^{-12}\)，则
\[
M=\frac{12d_0}{(v+\beta)(10v+12\beta)},
\quad
v=\frac{\sqrt{\beta^2+120d_0/M}-11\beta}{10}.
\]
代回
\(a=2d_0/[v^{11}(10v+12\beta)]\)，以整数平方根向外取整，得到临界
\(K_{10}<1.767060159\)，从而有 (25)。这仍然没有支付其余正项，故是
必要条件而非充分条件。当前约 2.56 的新矩形矩候选单独不足以突破 s=75。
更有针对性的下一步是取得更强联合逆矩，或在实际原始平方误差里利用
自适应 \(T\) 的条件相关结构，替换全局 \(R/t^2\) 付款；只继续缩小
带符号 \(\Phi_I\) 不能突破 (24)。

最短最终标量复验，不构造巨大 \(X\) 或 \(q\)：

```bash
python -I -B agent_threshold/verify_final_s76.py
python -I -B agent_threshold/verify_s75_budget_obstruction.py
python -I -B root_s75_obstruction.py
```

新增有限算术的独立算法复验：

```bash
python -I -B agent_threshold/verify_energy_bmor_independent.py
python -I -B agent_threshold/verify_inert_prefix_independent.py
```

能量尾、BMOR、惯性导子质量各自的主证明包含无限范围论证；上述有限
脚本只认证其中明确列出的有限运算及取整。真实整数结论由这些证明与
(2)、(12)–(21) 的实际窗口桥梁共同给出。

## 10. 补充：更强有限矩已证后，新的 s75 同约束障碍

主定理仍使用 (6)，不增加依赖。主门冻结后，紧邻三 move 的联合几何
另得到并独立复验了更强的**有限联合矩**
\(K_{10}<7/5\)、\(K_{11}<15/2\)。这些矩并不自动证明更早的整数起点。
第8节的旧矩障碍只适用于那里声明的旧预算，不能直接用于这些新矩。
本节给新预算下另一个严格的全截点、全阈值障碍。

保持 (15) 中的 \(12Z^{-3/4}+168Z^{-7/8}\)，以及 (17) 中的非零有限
矩形付款 \([20000(1+2\log C)+512]/C\)，仍按 \(R/t^2\) 支付。
其余尾项、\(101/100\) 放大、所有 \(\Phi\)、所有 signed 项与端点项
全部删除。其余约束仍为 \(G(Z)\ge c_5\log Z\)、\(Z\ge3^{31}\)、
\(C\ge2Z\)，但允许选择 \((r,K_r)=(10,7/5)\) 或 \((11,15/2)\)。

仍取 \(C_{\max}=(25/36)2^{75}\)、\(Z_{\max}=C_{\max}/2\)，并令
\(Z_*=2^{73}\)。若 \(Z\ge Z_*\)，则 \(\log Z>50\)；又有
\(\log C_{\max}>51\)，以及有限矩形函数对 \(C\) 单调下降。因此在
原始平方项的 \(w^{-2}\) 系数里，可保留下界
\[
d_{\rm new}=d_{\rm tail}^{-}(Z_{\max})
 +\frac{50c_5}{k_0^2}\frac{2060512}{C_{\max}},
\]
其中 \(d_{\rm tail}^{-}\) 是
\[
\frac{24c_5\log Z}{\pi^2k_0^2}
       (12Z^{-3/4}+168Z^{-7/8})
\]
的有理数下界。两项 \(L e^{-3L/4},L e^{-7L/8}\) 均严格下降，所以在
\(Z_{\max}\) 取值是有利于尝试通过的放宽。

若 \(Z\le Z_*\)，仅 leading 尾项在 \(Z_*\) 的下界已经严格大于
上述 \(d_{\rm new}\)，由独立有理数门核对。因此所有允许截点均有同一个
\(d_{\rm new}/w^2\) 下界。按第8节的唯一正导数零点隔离，得到

| 已证有限矩预算 | 对所有允许 \(Z,w\) 的保留付款严格下界，ticks |
|---|---:|
| \(r=10,\ K_{10}=7/5\) | 834043747 |
| \(r=11,\ K_{11}=15/2\) | 801092113 |

两者都严格超过放宽后的 785000000 ticks 允许预算。root 的
`root_s75_enhanced_obstruction.py` 与独立的
`agent_threshold/verify_s75_new_moment_obstruction.py` 使用不同对数与
根隔离实现，给出相同整数下界。这不是离散网格中的失败观察。

在本节更完整的保留付款下，只改善相应逆矩还必须至少满足
\[
K_{10}<0.972675\quad\text{或相应的}\quad K_{11}<6.571874,
\]
才可能通过相应阶数的 s75 门；这些仍只是必要条件，所有被删除的正项
还必须另付。改变有限矩形或真实原始平方项的处理方式属于本障碍族之外
的新工具，仍是有判别力的下一步。
