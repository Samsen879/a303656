# A303656 R10-06 独立复验

设 \(\mathcal E\) 是无 \(a^2+b^2+3^u+5^v\) 表示的整数 \(n>1\)，四个变量均取非负整数。采用下列固定来源的 physical head、raw-square、加权 AP 和测试尾定理，复验通过
\[
 \forall X\in\mathbb R,\quad X\ge 2^{71682264748427796}\ \Longrightarrow\
 \frac{\#(\mathcal E\cap(X,2X])}{\lfloor2X\rfloor-\lfloor X\rfloor}
 < \frac{224253923505229}{10^{18}}.
\]

## 冷回放与来源

原始 R10-06 报告及其复验 ZIP 另行经过核验。原 ZIP 的 SHA-256 是
\(\texttt{ee3194f0bbb03a7f403357a9121e3ffb307e72435f445b821825a40414251d37}\)。
报告与 ZIP 内 REPORT.md 逐字节一致。解包前核过全部 230 项清单。审阅驱动后，从新目录运行 `python3 -I -B run_replay.py --cold --extended`，退出码 0，27 个标准库阶段全部通过，用时约 50.8 秒。冷跑从筛开始重建正直方图、selector 与带账，复得 R9 和 R10 的完整账本。head 重聚合 216 个 slice，并冷验一个原始目标 \(566731091\) 的 43/127 共享标签和相位。全部 695,533,608 个 physical 地址的穷举、可选 NumPy 物理样本和外部解析定理的原证明不在这次冷验范围。

冻结主干为 `21ca85cc4eb2058ea165ceedabeb60425532a54d`。通过 GitHub 原始只读来源查到 R9 #3523 head `f95b4c80d87dbfcd6bf4465fce33d6fda55d812f`，B #3457 head `337cbdaaecc50d16d571f14977f977f8d46f3803`，均为未合并草稿。head 源冻结为 `33075aeebf44e6392d59cb35d9ada86ae17f3936`，低 \(Z\) 解析域以 Wave 292 `92cbc829fb5eb88adaf74e267c6c582bba410749` 为准。见 [冻结主干](https://github.com/Samsen879/a303656/tree/21ca85cc4eb2058ea165ceedabeb60425532a54d)、[R9](https://github.com/Samsen879/a303656/tree/f95b4c80d87dbfcd6bf4465fce33d6fda55d812f/analysis/r9-06-complete-window-a-sharp)、[B](https://github.com/Samsen879/a303656/tree/337cbdaaecc50d16d571f14977f977f8d46f3803/analysis/r8-06-complete-window-seven-thirtieths)、[head](https://github.com/Samsen879/a303656/tree/33075aeebf44e6392d59cb35d9ada86ae17f3936/analysis/shared-43-127-actual-window-224201493278458) 与 [Wave 292](https://github.com/Samsen879/a303656/tree/92cbc829fb5eb88adaf74e267c6c582bba410749/analysis/research-index/wave-292)。SOURCES.json 记录逐项 blob 和哈希。

## 共同 Parseval 账及端点提前

保留 \(Z=2^{55}\)、\(H_3=189805729\)、\(H_5=56942116\) 和完整 \(Q=\mathrm{lcm}(q_Z,\mathcal L_3(H_3),\mathcal L_5(H_5))\)。\(I=216R\)，\(R\) 含 \(Q\) 中所有 \(p\ge7,\ p\equiv3\bmod4\) 的素数。signed 模量 \(D=680I\) 故包含 reservoir 引入的 \(p>Z\) 坐标。\(M=680m_0\mid D\mid Q\)。

用未归一化概率测度的 Fourier 变换，所有本原分母恰好是不交字符块，包括分母 1。于是 \(\sum_{d\mid Q}E_d=Q\sum P^2=Q/K_2(P)\)，且 \(E_d\le\varphi(d)\)。对 \(0<\theta\le1/2\)，
\[
d^{\alpha-1}\sqrt{\varphi(d)E_d}
 \le d^{\alpha-\theta}E_d^\theta .
\]
整个和一次 Hölder 给出
\[
\mathcal A_{\alpha,Q}\le 2(Q/K_2)^\theta
 \left(\sum_{d\mid Q}d^{(\alpha-\theta)/(1-\theta)}\right)^{1-\theta}.
\]
因子 2 是原 \(\gamma(d)\) 的统一上界。零支直接 Cauchy 及 \(\sum_{d\mid Q}d^{-1}\le1+\log Q\)。以真实最终三轴周期 \(h\) 与五轴概率卷积，\(\max P_Q\le1/h\)。对 \(2\le j\le H_3\)，底数 3 在 \(3^j-1\) 上阶恰为 \(j\)，且这些模量都整除 \(Q/3^{v_3(Q)}\)。故 \(\log h\ge\psi(H_3)\)。由 \(H_3>(6849/6850)\sqrt Z\)、\(\log H_3>19\) 及 BMOR Cor. 1.7，\(\log K_2>\rho\sqrt Z\)，其中 \(\rho=130055661/130150000\)。[BMOR 原文](https://arxiv.org/pdf/1802.00085)

有限素幂几何和上包为 \(\sum_{p\mid Q}f(p)\)，\(f(p)=-\log(1-p^{-\sigma})\)，\(\sigma=253/500\)。因 \(f(x)/\log x\) 递减且 \(\sum_{p\mid Q}\log p\le L\)，该和至多
\(\sum_{p\le L}f(p)+(f(L)/\log L)(L-\vartheta(L))\)。展开线性部分后，Abel 上端项同上式第二项的线性部分精确合成 \(L^{1-\sigma}/\log L\)。余下的对数误差用 \(0<f(p)-p^{-\sigma}\le2/p\) 付款。底部 \(p<10^6\) 的 Abel 积分小于 4000，高部采用 \(\vartheta(x)<1.002x\) 和
\[
(x^\beta/\log^2x)'\ge(\beta-10/69)x^{-\sigma}/\log^2x,\qquad \beta=1-\sigma .
\]
在 \(\log L\ge38\)，加性误差归一化小于 \(1/400\)，故总系数小于 \(1091/500\)。有理幂比较给出 \(L^\beta/(\sqrt Z\log L)<1011/38000\)。代入 \(\theta=241/741\)，严格节省 \(2297136323/8036762500>1429/5000\)；零支节省 \(499/1000\)。

在继承物理桥的六支中，仅两条 \(H\) 支使用新节省。\(D\) 支保留 \(\log D<L-.499Z\)，来自未进 \(D\) 的低 split primes，扣去 5 和 17。BMOR 模 4 的 Cor. 1.7 在 \(\log Z>38\) 即给 \(\vartheta(Z;4,1)>(.5-.024/38)Z\)，其余量覆盖固定两素数。其余 \(D\) 支、周期和 AP 支沿用完整价格。代入 \(\log X\ge L-(107/250)\sqrt Z\) 后六支各严格小于 \(2^{-223}\)，合计小于 \(2^{-220}\)，最低对数余量为 \(51513133/1250\)。原 \(L_Q=24843179893882023351/500\) 保留。有理 \(\log 2\) 包围及 \(\lfloor\sqrt Z\rfloor\) 给 \(C_{10}=49686359706524284\)，比 \(L_Q-(107/250)\lfloor\sqrt Z\rfloor\) 高 \(283/500\)，且 \((E-1)\log2<C_{10}<E\log2\)。

该节省仅给最终周期 \(H\) 的源。有限差分账保留。原 W292 的有效域 \(\log Z>38\)，低深度需 \(Z\ge3^{31}\)，已保留高幂需 \(Z\ge7481^2,H_3\ge35801\)。这些门与 \(Z=2^{55}\) 兼容。\((3,5),(3,17),(5,17)\) 的单位提升均用模 \(p^2\) 直接验证，底数 5 在模 5 的非单位瞬态另付。完整 raw 尾使用 \(B_Q<(21/10)Z^{-7/9}+11/Z\)，依赖上述冻结解析输入。

## mod5 条件平均及 mod8 联合算子

mean17 测试是 \(5I\)-可测，故先将完整 \(Q\) 上的两个 Gaussian 轮廓投影到 \(5I\)，再平均目标的五坐标。Gaussian 核 \(\nu_5=(9,4,4,4,4)/5\)，split marker 在 \(\pm3^{c_0}\bmod5\) 上权重 \(2/3\)，其余为 1。对 \(v\ge1\)，因 \(5^v\equiv0\)，条件平均为 \(43/50-(-1)^{u-c_0}/30\)。\(v=0\) 两条修正按 \(u\bmod4\) 分别是 \((1,-1,1,0)/15\)、\((-1,1,0,0)/15\)。平均与半差的绝对上界和为 \(1/10\)。代 \(\ell_5\ge .621c\) 后，旧 split5 瞬态的平方系数余量严格为 \(28528/1928205\)。旧 mean 与 centered 两个瞬态仍逐项付费。centered17 保留完整 \(D\)，并实际使用 \(\Gamma_3=1875717831120033/2500000000000000>3/4\)。

在共有的偶 pair-sum 低8坐标上，\((-1)^u=\sigma(3^u+5^v)\)，其中 \(\sigma(0,2,4,6)=(-,+,-,+)\)。奇数目标 \(1,3,5,7\) 的 eligibility 依次强制择相符号 \(s=(-,+,-,+)\)。设 \(x\) 为任意复偶源、\(y=\nu_8*x,\ z=\nu_8*(\sigma x)\)、\(T=\sum x,\ B_0=\sum\sigma x\)。计数平方范数下有
\[
(\alpha+\beta)^2\|y\|^2-\|\alpha y-\beta s z\|^2
=\alpha\beta\!\sum_{r\ {\rm even}}|y_r+s_rz_r|^2
 +4\beta(5\alpha+\beta)|T|^2+4\beta(3\alpha-\beta)|B_0|^2.
\]
短回放逐一核对 16 种偶相和全部实对称矩阵系数。相同矩阵恒等式作用于实、虚部，即证复数情形。\(\alpha=43/50,\ \beta=1/30\) 时得 \(67/75\)。反转强制奇相得到精确负平方差 \(-16/225\)，说明资格条件必要。源变号由共享同一指数得到。奇长度 \(\ell_3\) 时交替差分的 Haar 均值 \(1/\ell_3\) 仍在联合算子里。

原 band 是保留 \(\bmod216\) 和旧历史的完整嵌套条件期望之差。\(s\) 对每个投影均可测，故可穿过这些投影与末带；逐一 primitive conductor 无此通用结论。对每个奇坐标 fibre 应用上述矩阵式再求和。mean 和 centered 项由同一实际 \(V_B\) 给出，两者的带能量预算先作幅度和，之后只优化一次。保留全部平方支付以及完整末带。

## 真实分母、全半线与七项账

任何实数 \(X=k+r\)，\(0\le r<1\)，均有 \(N_X=k+\lfloor2r\rfloor\) 和 \(\lvert N_X-X\rvert\le1/2\)。每个有标签整数位移 \(\sigma\) 的端点为 \(X-\sigma\)、\(2X-\sigma\)，其连续长度为 \(X\)，两个 floor 之差恰为 \(N_X\)。在原平方展开中，两条混合中心合并产生
\[
 -2(X/N_X-1)(\langle FJ\rangle_Q+\langle WJH\rangle_Q).
\]
\(r=1/4,3/4\) 给相反归一化符号。脚本对两个相同物理矩形的 70 个标签逐一核对，包括 shift 28 的两个不同标签。上式保留原绝对付款，外部 raw/AP 分母另付；Poisson 中心使用 \(G(a,d)^2/d^2\) 的带符号值，整窗分母一直是 \(N_X\)。解析端点桥来自冻结输入，上述有限测试核对的是端点规则和标签重数。

令 \(q_i\) 为联合幅度平方的向上有理界，令 \(R_j\) 为 63 条原尾约束。短回放用从当前行开始的最小前缀斜率独立恢复池分割。对一池 \(P\)，质量 \(M_P=R_{\rm first}-R_{\rm stop}\)，能量 \(Q_P=\sum_{i\in P}q_i\)，指定 \(x_i=M_Pq_i/Q_P\)。池内前缀斜率条件给全部原尾可行性，池边界取等。由非降斜率的平方根作乘子，用逐项 AM–GM 和分部求和得等价最优证书 \(2\sum_P\sqrt{M_PQ_P}\)。54 个池，第一池覆盖前九带，其余单带。全半线使用起点冻结的可行尾对偶和非增正包络，允许真实相位和有限 prefix 差分随 \(X\) 非单调地变化。

费用按原序向上单列为
\[
1122620320,\ 36777963523,\ 1,\ 4082511376,\ 2095013306,\ 8352118245,\ 1 .
\]
前述七项依次为 adaptive floor、完整 marked mixed raw、low/deep、标签对角、finite raw、signed 及两瞬态、端点 reserve。先合并七个未量化有理上包再一次向上取整得 52430226769，单项向上舍入和大 3 ticks。继承 head 分子 224201493278458，加付款与 2 ticks 得 224253923505229。

## 已核对的早窗比较

| 点 | 实数半线的二进制指数 | 严格 ppm 上界 |
|---|---:|---:|
| R9 A-sharp | 71682264820174295 | 224.254626443762 |
| R10-06 | 71682264748427796 | 224.253923505229 |
| B #3457，整数展示 | 35260336405426684262264 | 224.201500981391 |

R10-06 支配 R9 A-sharp，起点指数少 71746499，cap 少 \(702938533/10^{18}\)，即 \(0.000702938533\) ppm。B 的精确原指数为 \((7/30)2^{77}\)，取上整数展示，两者仍构成早起点与较紧 cap 的权衡。本结论是冻结比较集的早窗记录更新；全局最优 Pareto 前沿、点态表示及自然密度仍未由此决定。B 的算术账本作为固定对照，本次没有重扫。

短回放在本目录运行 `python3 -I -B verify.py`。输入是从完整冷跑导出的有理账本，本脚本从该证书恢复尾最优解与总额，并重算新工具的独立有限控制。完整冷重建仍使用上面的原 ZIP 命令。cold_receipt.json 保留本次实跑的 27 项结果；SOURCES.json 固定完整输入。

为便于逐文件复验，数值账本按原字节顺序拆成三个 `certificate.part*.txt`。短回放先拼回原字节并核对 SHA-256，再解析账本。
