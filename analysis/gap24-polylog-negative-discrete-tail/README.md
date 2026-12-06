# 原 Gap-24 负支撑尾的对数阈值

冻结 main 为 21ca85cc4eb2058ea165ceedabeb60425532a54d。#3539 的未合并头是 4013e990f32da8448badf6bc0c9c74fcaa89aec9。本增量改用每个窗口内部的双移位除数矩。原有限投影和逐字谱扣除使用固定头，不将 PR 内容当作 main。 [#3539 固定证明](https://github.com/Samsen879/a303656/blob/4013e990f32da8448badf6bc0c9c74fcaa89aec9/analysis/r10-04-negative-discrete-support-tail/README.md)

## 结论

固定 \(C>0\)、\(0<\epsilon\le 1/100\)，令 \(H=CX^{2/3}\)、\(v=\lfloor X^{1/128}\rfloor\)、\(D=v^{29}\)。对每个充分大的实数 \(X\)，每个原实起点 \(Z\in[X/3,X]\)，以及 \(\alpha=73,181\bmod216\) 两相位分别成立。定义整数阈值
\[
 B_{\log}(v)=(1+\operatorname{bitlength}(v))^7 .
\]
保持原平滑环带的两个物理端点，保持原 Brun 系数 \(B_{ab}\) 和完整负正规化子余部。在 \(B_{\log}(v)\le B\le D\) 一致地，同一尾投影的几何绝对总量
\[
 \mathcal G_{\alpha,>B}(X,Z)
 \ll H(1+\log X)^{11/2}\frac{(1+\log B)^{26}}{B}
 =o(Ha_v).
 \tag{1}
\]
此处“绝对总量”是在每个矩阵上对选中原字取绝对值后再求和的上界，允许比实际几何尾更大。逐字使用 #3539 已验证的谱扣除后，其原离散开带净尾也满足 \(o(Ha_v)\)。留在池内的是 \(b\le B_{\log}(v)\) 的原字，所有允许的正支撑 \(a\) 仍保留。逐窗 Boolean 下界仍缺。

## 1. 可复用的既约类双移位界

固定整数 \(R,\Delta\)，取原类 \(m\equiv\alpha\bmod R\)，且 \((\alpha(\alpha+\Delta),R)=1\)。设 \(0<\theta<\lambda<1\)，\(J\) 是任意一个位于 \([cX,C_1 X]\) 的实区间，长度至多 \(C_2 X^\lambda\)。设 \(U,V\) 是互素正整数，与 \(R\Delta\) 互素，\(UV\le X^\theta\)，且其素因子都为 \(1\bmod4\)。定义
\[
 F_3(n)=
 \begin{cases}
 \prod_{p\equiv1(4)}\binom{v_p(n)+2}{2}
       &v_p(n)\ \text{对所有 }p\equiv3(4)\text{ 为偶数},\\
 0&\text{否则}.
 \end{cases}
\]
\(F_3(2^j)=1\)。则
\[
 \sum_{\substack{m\in J,\ m\equiv\alpha(R)\\U\mid m,\ V\mid m+\Delta}}
 F_3(m)F_3(m+\Delta)
 \ll \frac{X^\lambda}{RUV}\,
      \tau_3(U)\tau_3(V)(1+\log X)^{7/2}.
 \tag{2}
\]
\(R\) 固定，常数允许依赖上述固定参数。若把 \(F_3\) 换成完整的 \(\tau_3\)，同式成立，\(7/2\) 换成 \(8\)。因此工具同时给出原双移位 \(\tau_3\) 权本身的每窗平均替换。

**约化。** 令 \(m=Uk\)、\(m+\Delta=Vj\)。则 \(k\) 落在模 \(RV\) 的一个既约类，具体由 \(Uk\equiv\alpha\bmod R\) 与 \(Uk\equiv-\Delta\bmod V\) 给出。\(j\) 落在模 \(RU\) 的一个既约类，由 \(Vj\equiv\alpha+\Delta\bmod R\) 与 \(Vj\equiv\Delta\bmod U\) 给出。任意完全合法的开闭区间可由一个长度 \(\asymp X^\lambda\) 的半开区间覆盖，覆盖只用于正上界。分别除以 \(U,V\) 时，长度是 \(\asymp X^\lambda/U,\asymp X^\lambda/V\)，对应尺度 \(\asymp X/U,\asymp X/V\)。惰性素数奇次为零的条件未受到强制因子影响，因为它们全是 split prime。利用 \(\tau_3\) 在 split 素数幂上的次乘性（可把一个有序三因子分解分配到两个因子的分解中），有
\[
 F_3(Uk)\le \tau_3(U)F_3(k),\quad F_3(Vj)\le\tau_3(V)F_3(j).
\]
这一步允许 \(k\) 含 \(U\) 的进一步素数幂，\(j\) 也一样。它不将 \(F_3\) 在惰性素数上错误当成全局次乘函数。对同一组合法 \(m\) 作 Cauchy–Schwarz，继而放掉两边各自额外的筛条件，只需两个既约类上 \(g=F_3^2\) 的单移位二次矩。

**外部定理与全范围核验。** 使用 Shiu, J. Reine Angew. Math. 313 (1980), 161–170, 定理 1。若 \(g\ge0\) 乘性，满足 \(g(p^e)\le A^e\) 及对每个 \(\eta>0\) 的 \(g(n)\ll_\eta n^\eta\)，则对于固定 \(0<a,b<1\)、\(x^a<y<x\)、\(q_0\le y^b\) 和 \((r,q_0)=1\)，任意既约类的短区间和至多
\[
 \ll \frac{y}{\varphi(q_0)\log x}
       \exp\!\left(\sum_{\substack{p\le x\\p\nmid q_0}}\frac{g(p)}p\right).
 \tag{3}
\]
Nair–Tenenbaum 原文第 119 页也逐项列明此输入。这里两个 \(g\) 都满足 \(g(p^e)\le9^e\) 和任意小幂界，后一性质由除数函数素数幂的多项式增长和有限小素数给出。选择 \(a<(\lambda-\theta)/(1-\theta)\) 与 \(b>\theta/\lambda\)。把 \(U=X^t\)、\(0\le t\le\theta\) 代入，第一项指数余量 \(\lambda-t-a(1-t)>0\)，模数指数余量 \(b(\lambda-t)-(\theta-t)>0\)，都与起点无关。\(V\) 同理。由于 \(V\le X^\theta/U\)，它的全部素因子都在第一边 \(x\asymp X/U\) 的素数和内；\(U\) 的素因子都在第二边的素数和内。这一点保留了 (3) 的模数素因子扣除。 [Shiu 原论文书目信息](https://geodesic.mathdoc.fr/item/JRAM_1980__313_152201/) · [Nair–Tenenbaum 原论文，第 119 页](https://www.researchgate.net/publication/226736759_Short_sums_of_certain_arithmetic_functions)

两平方和权的平方在 split 素数值是 9、惰性素数值是 0、在 2 处是 1。故 Shiu 给出的对数指数为 \(9/2-1=7/2\)；完整 \(\tau_3^2\) 的指数为 \(9-1=8\)。两边取几何平均后，活动素数的额外因子恰是
\[
 \prod_{p\mid UV}\left(\frac p{p-1}\right)^{1/2}e^{-9/(2p)}\le1 .
\]
固定基模的 Euler 因子吸收到常数内。由此得到 (2)，没有另加逐窗口逐根的 \(+1\) 误差。这里的理由是适用整个短区间上界 (3)，从来没有把字面的整数计数写成 \(H/q_0\) 的等式。

素数和只需 \(\sum_{p\le t}1/p=\log\log t+O(1)\) 和 \(\sum_{p\le t,\ p\equiv1(4)}1/p=\tfrac12\log\log t+O(1)\)。二式可用 Euler 乘积在 \(s=1+1/\log t\) 比较得到。由 \(\pi(x)\ll x/\log x\) 分部求和，从 \(\sum_{p\le t}1/p\) 换到 \(\sum_p p^{-s}\) 的两个误差皆 \(O(1)\)，对任一素数子集也如此。分别使用 \(\log\zeta(s)\) 和 \(\tfrac12\log(\zeta(s)L(s,\chi_4))\)，后者的一次素数项正好是 split primes；\(2/3\le L(s,\chi_4)\le1\) 来自交错级数。无需短区间素数分布输入。

## 2. 原模 216 和 CRT 大模端的完整覆盖

写 \(n=4m\)，原基模条件是 \(n\equiv4\alpha\bmod864\)，规约为 \(m\equiv\alpha\bmod216\)，两端范数为 \(m,m+24\)。\(73,97,181,205\) 均与 216 互素。split prime 不整除 96 或 24。每个局部 \(p^e\)（\(e=1,2\)）的两个互斥根 \(n=0,-96\bmod p^e\) 因此就是 \(m=0,-24\bmod p^e\)。二根的每一个联合指派精确等于一对互素强制因子 \(U,V\)。

原负局部核的绝对上界是
\[
 \frac3{p^2}+\frac2p 1_{p\mid m(m+24)}
       +1_{p^2\mid m(m+24)} .
\]
平方整除项来自完整正规化子方向而保留。把负字 \(b\) 按三选项拆为 \(b_0 b_1 b_2\)，每个指派有 \(UV=q_*=b_1b_2^2\le D^2\le X^{29/64}\)。取 \(\theta=29/64,\lambda=2/3\)，(3) 可用 \(a=1/3,b=3/4\)。令 \(t=\log U/\log X\)，最坏长度余量为 \(1/32\)，模数余量为 \(3/64+t/4\)。\(V\) 同样。**这包括 \(b_2\) 的平方达到最大值的端点，原范围没有未付的大模补集。** 更一般工具支付任何固定 \(\theta<\lambda\) 的强制模数。若要将 \(q_*\) 推到和窗口同一幂次，证明中的两个既约类短区间/模数余量不再由此得到。

## 3. 原矩阵质量及 Brun 归一化

沿用原 \(B_{ab}=\sum_{r:ab\mid r}\rho_v(r)y(r)G(r/(ab))\)，其中 \(y_p=(p+1)/(2p-1)\)、\(y_pG_p=2/p\)。先加和所有原允许的正支撑 \(a\)，只在绝对上界放开 Brun 箱。对每个矩阵所得因子至多
\[
 \prod_{p\le v,\ p\equiv1(4)}(1+4/p)\prod_{p\le v,\ p\equiv1(4)}(1+S_p/2),
\]
其中 \(S_p=0,1,2\) 是原双 Gaussian 线对的入射数。单入射时该素数在一侧范数至少一次，双入射时至少二次。若 \(p^e\) 是该侧的 split 因子，则 \(\binom{e+2}{2}/(e+1)=(e+2)/2\) 在对应两情形分别至少 \(3/2,2\)。两侧 \(r_2\) 的准确因子为 \(4\prod_{p\equiv1(4)}(e+1)\)，惰性奇次时为零。于是同一 \(m\) 上的原矩阵质量，连同正支撑，至多 \(16P_v F_3(m)F_3(m+24)\)，其中 \(P_v=\prod_{p\le v,p\equiv1(4)}(1+4/p)\ll(1+\log v)^2\)，用上一节素数和。用 \(n,n+96\) 表示时，乘四不改变 \(F_3\)。

原平滑环带非负且不超过一，只在上界用它的 \(O(H)\) 物理支撑。原乘子仍是半径 \(\operatorname{arcosh}(1+(Z+H)/12)\) 与 \(\operatorname{arcosh}(1+Z/12)\) 处的球盘变换之差，再乘原四圆盘变换。没有对起点或端点作平均。逐指派用 (2)。在 \(b_0,b_1,b_2\) 三个选项上，合计每个素数的贡献依次是
\[
 3/p^2,\qquad (2/p)\,2\cdot3/p=12/p^2,\qquad
 1\cdot2\cdot6/p^2=12/p^2 .
\]
两个根的乘数 2 保留了，强制除数代价分别为 \(\tau_3(p)=3,\tau_3(p^2)=6\)。故
\[
 \mathcal G_{\alpha,>B}\ll H(1+\log X)^{11/2}\!
       \sum_{b>B}\frac{\mu^2(b)27^{\omega(b)}}{b^2}.
\]
平方自由 \(27^{\omega(b)}=\tau_{27}(b)\)。平凡除数和及 dyad 分块给 \(O((1+\log B)^{26}/B)\)。若只用未精化的原 \(\tau_3\) 权，仍得 \(H(1+\log X)^{10}(1+\log B)^{26}/B\)，因此 \((\log X)^{12}\) 阈值已足够。

原分箱 Brun 均值 \(a_v\gg(1+\log v)^{-1}\)。确实，沿用固定证明中每箱 \(\sum 2/p<3\)、偶 Bonferroni 截断 \(U_j\) 和单溢出 \(V_j\) 的 \(\sum_j V_j/U_j<1/2\)，得到 \(a_v\ge\tfrac12\prod_{p\le v,p\equiv1(4)}(1-2/p)\)。新的对数指数用上一节 split 素数和。从而 (1) 除以 \(Ha_v\) 在 \(B=B_{\log}(v)\) 至多 \(O((\log X)^{-1/2}(1+\log\log X)^{26})=o(1)\)，对更大 \(B\) 一致，因为 \((1+\log B)^{26}/B\) 最终递减。这是渐近余量，不给数值起点。

## 4. 同一谱投影的现成扣除

#3539 的正交字、基模恒等投影及真实陪集展开均与阈值大小无关。其常数项精确为零，低频及中频至少有 \(X^{-3/128}\) 的相对幂余量，远尾 \(X^{85/128}(1+\log X)^4\) 相对 \(H\) 余 \(1/384\)，原带连续部分是 \(O(X^{215/384}(1+\log X)^{61/2})\)。这些是对任意选中原字的绝对支付，既不要求 \(B\ge B_*\)，也不借全带的符号抵消。由相同恒等式扣除，其原真实离散开带净尾在新阈值为 \(o(Ha_v)\)，下频端点原子归中频，上频端点原子归远尾。此处复用固定头的已审计谱界，不重新证明外部谱论。未付的逐窗原问题仍是 \(b\le B_{\log}(v)\) 的净池下界，例如 \(\mathcal D_{\alpha,\le B_{\log}}\ge-Ha_v/9\)。

## 5. 精确有限控制

运行 python3 -I -B replay.py。回放枚举 \(5,13\) 的一次及二次 CRT 选项和两相位，并核对除因子前后为同一批整数点，包括实端点的开闭和强制因子的超额素数幂。还给出两相位各自两种实际正规化子方向指派，均有行列式 \(24\) 整数矩阵。有限检验并不试图数值认证 Shiu 常数、无限谱或渐近起点。
