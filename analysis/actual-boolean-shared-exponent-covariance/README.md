**共享一个指数的所有有序异值标签对，其绝对中心化总和为 \(O_G((\log X)^{-1})\)。** 在切片 \(11\bmod216\) 上，这个阶可以取到。下面的原生子族有精确负主项
\[
-\frac{229484879}{408948046353}\,
 \frac{K^2\log3}{\log X}
+O_G((\log X)^{-2}).
\]
每对的原始布尔乘积逐点为零，主项完全来自模 \(G=9796248\) 的粗投影。

## 共享指数对的统一上界

令 \(L=\log X\)、\(M_X=L^2/(\log3\log5)\)。在实际窗口 \(X<n\le2X\) 上，记 \(f_s(n)=\mathsf b(n-s)\)，其中 \(\mathsf b\) 是两平方布尔指示，含 \(\mathsf b(0)=1\)，负数处为零。标签是 \((c,d)\)，其数值为 \(s=3^c+5^d\le2X\)。令 \(P_Q\) 按实际模 \(Q\) 纤维取均值，\(R_Q=I-P_Q\)。对有序标签对集合 \(\mathcal P\)，定义
\[
\mathcal C_X(\mathcal P;Q)
=\frac{L}{M_X^2}\sum_{(s,t)\in\mathcal P}
       \langle R_Q f_s,R_Q f_t\rangle .
\]
内积可取全窗口，也可取任一固定模 216 切片。本文使用的 \(Q\) 均为 216 的倍数。

令 \(\mathcal P_{\rm ax}\) 为共享恰好一个指数的全部有序对。共享 \(c\) 时，不同 \(d\) 保证数值不同，共享 \(d\) 时同理。则
\[
\frac{L}{M_X^2}\sum_{\mathcal P_{\rm ax}}
   |\langle R_G f_s,R_G f_t\rangle|
\ll_G L^{-1}. \tag{1}
\]
若只保留 \(H\) 个可能的公共指数值，上界变为 \(O_G(H/L^2)\)。

**布尔两点筛。** 统一对 \(h\ge1\)，有
\[
\sum_{1\le u\le Y}\mathsf b(u)\mathsf b(u+h)
\ll \frac{Y}{\log(2Y)}\sigma_{-1}(h). \tag{2}
\]
一种直接证明是只筛去惯性素数 \(p\) 处赋值恰为 1 的模 \(p^2\) 余类。对于 \(v_p(h)=0,1,\ge2\)，禁用余类数分别是 \(2(p-1),p,p-1\)。令 \(\theta_h(p)\) 为允许比例。素数幂 Selberg 筛的分母在这一选择下为
\[
V_h(z)=\sum_{\substack{d^2<z\\d\ {\rm squarefree}\\p\mid d\Rightarrow p\equiv3(4)}}
       \prod_{p\mid d}(\theta_h(p)^{-1}-1).
\]
全部使用第一种局部比例的基准分母满足 \(V_*(z)\asymp\log z\)。其 Euler 因子为 \(1+(2/p+O(p^{-2}))p^{-s}\)，与 \(\zeta(1+s)/L(1+s,\chi_4)\) 的商在 \(s=0\) 有正的有限极限，故可用非负 Tauberian 引理。换入一个 \(p\mid h\) 的因子时，分母形如 \(A+gB\)，其中 \(0\le B\le A\)。因此损失至多 \(\theta_h/\theta_*\le(1+1/p)(1+2/p^2)\)。逐素数比较并取 \(z=\sqrt Y\)，即得 (2)。这一步只计布尔值。[Nowak，引理 1–2](https://arxiv.org/pdf/math/0410010)

**标签加权和。** 对 \(A=3,5\)，共享另一指数的数值差为 \(A^i|A^k-1|\)，其中 \(k>0\)。\(A^i\) 的倒数除子和有界。对每个 \(e\mid A^k-1\)，要求 \(\operatorname{ord}_e(A)\mid k\)。在长 \(O(L)\) 的指数盒内，
\[
\sum_{i\ne j}\sigma_{-1}(|A^i-A^j|)
\ll L\sum_{\substack{e\le2X\\(e,A)=1}}
 \frac1e\left(\frac{L}{\operatorname{ord}_e(A)}+1\right)
\ll L^2.
\]
所用的阶数和 \(\sum_{(e,A)=1}1/(e\operatorname{ord}_e(A))\) 收敛。阶数至多 \(T\) 的 \(e\) 只含 \(\prod_{k\le T}(A^k-1)\) 的素因子。该乘积的对数为 \(O_A(T^2)\)。以 \(T^2\) 分割素数，Euler 乘积至多 \(O_A(\log(2T))\)，再按阶数二进分组即可。

乘上公共指数的 \(O(L)\) 个选择，再用 (2)，得到原始内积和 \(O(L^2)\)。零余量每对至多增加一个样本。投影积用 \(\|P_G f_s\|_\infty\ll_G L^{-1/2}\) 和 \(O(L^3)\) 个标签对，也得到 \(O_G(L^2)\)。乘以 \(L/M_X^2\asymp L^{-3}\) 后即为 (1)。

## 取到该阶的原生子族

在实际切片 \(11\bmod216\) 上，取全部下列有序对：
\[
c\ge4,\quad c\text{ 偶},\qquad
d,d'\text{ 属于 }17,35,53\bmod54\text{ 中不同的类}.
\]
每对共享**同一个** \(c\)，两个标签均须不超过 \(2X\)。记这部分为 \(\mathcal T_X\)。

三个族的标签分别为 \(11,38,65\bmod81\)，都为 \(11\bmod27\)。若一个正余量在模 27 为零而在模 81 非零，则其 3 进赋值为 3，布尔值为零。因此每个族只在自己的模 81 支撑上计数，且在支撑内可将余量除以 81。这严格给出 \(f_sf_t=0\)，所以
\[
\langle R_G f_s,R_G f_t\rangle
=-\langle P_G f_s,P_G f_t\rangle .
\]

对 \(s\le X/2\)，在模 \(G\) 的每个实际余类 \(b\) 内，满足模 81 支撑的子纤维占 \(1/3+O_G(X^{-1})\)。在该子纤维内，缩放余量的**两个实际端点**为 \((X-s)/81,(2X-s)/81\)，步长为 \(G/27\)。缩放后余量为 \(5\bmod8\)，二进首项因子为 2。对 \(p\in\{7,11,19,31\}\)，单位首项因子为 \(1+1/p\)，零余类因子为 \(1/p\)，后者由变量除以 \(p^2\)、同时删去模数中的一个 \(p\) 得到。因此
\[
P_G f_s(b)=\frac{2K}{3\sqrt L}
 \prod_{p\in\{7,11,19,31\}}
 \big(1+1/p-\mathbf1_{b\equiv s\bmod p}\big)
 +O_G(L^{-3/2}).
\]
这里的 \(K\) 为 Landau–Ramanujan 常数。[Balog–Wooley，引理 2.1](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf)

将两个首项相乘并在实际切片上平均。目标余类的 CRT 给每个 \(p\) 的乘积因子
\[
1-p^{-2}+p^{-1}\mathbf1_{p\mid s-t}.
\]
标签端的判据为 \(\operatorname{ord}_p(5)\mid d-d'\)，因为 \(c\) 完全相同。对 \(7,19,31\)，阶数分别为 \(6,9,3\)，所以一直命中。对 11，阶数为 5，两个固定模 54 指数类沿各自完整周期均匀扫过该位，平均命中概率为 \(1/5\)。故精确的平均乘积为
\[
\Xi=\left(1-\frac1{121}+\frac1{55}\right)
       \prod_{p\in\{7,19,31\}}(1+p^{-1}-p^{-2})
=\frac{229484879}{186990419}.
\]
有序族方向共有六个。各方向的内区间标签对数为
\[
\frac{L^3}{2\cdot54^2\log3\,(\log5)^2}+O(L^2).
\]
若某个标签越过 \(X/2\)，三个指数中至少一个落在长度 \(O(1)\) 的顶端区间，故这些边界对只有 \(O(L^2)\)。用一阶上界控制它们，再代入归一化，得到
\[
\boxed{\quad
\mathcal C_X(\mathcal T_X;G)
=-\frac{K^2\log3}{2187L}\,\Xi+O_G(L^{-2}).
\quad} \tag{3}
\]

同一个子族也可沿与 #525 对齐的增长链计算。取 \(Q_j=G\prod_{i\le j}p_i\)，且 \(Q_j\ll\sqrt L\)。新增惯性素数的阶为互异的 \(\ell_i=\operatorname{ord}_{p_i}(5)\)，均与 270 互素。对每个固定的有序族方向，新增判断读取 \(d-d'\bmod\ell_i\)，完整指数周期给精确乘积
\[
\Xi_j=\Xi\prod_{i\le j}\left(1-\frac1{p_i^2}+\frac1{p_i\ell_i}\right).
\]
有限指数区间的不完整周期损失为 \(O(Q_j/L)\)，因为每个族上的周期 \(5\prod_{i\le j}\ell_i\ll Q_j\)。一阶等差计数可用原引理的统一误差，非单位缩放至多 \(Q_j^2\)，首项局部因子的乘积一致有界。于是 (3) 中可将 \(\Xi\) 换成 \(\Xi_j\)，误差换成
\[
O\!\left(L^{-1}\left[
   (\log(2Q_j)/L)^{1/5}+Q_j/L
\right]\right).
\]
同一个一阶上界也使 (1) 在这条链上一致成立。由于 \(p_i>\ell_i\) 且 \(\sum_i\ell_i^{-2}<\infty\)，\(\Xi_j\) 有严格正的极限，并有可求和的乘积尾。[#525 的显式阶数链](https://github.com/Samsen879/a303656/blob/aaff4245c08672adce729bf5d01cfab429d96069/analysis/positive-growing-boolean-inert-chain/README.md)

## 独立复验

脚本直接枚举实际模 \(G\) 的粗余类作为 CRT 对照，并给出三个共享 \(c=80\) 的原生标签见证。三个目标都在同一个真实 dyadic 窗内且同为 \(11\bmod G\)。这是选定样本上的支撑对照，完整窗口的渐近由上面的端点计数证明。

运行 `python shared_axis.py`。精确负首项成立于明确指定的共享指数子族，不包括全部异值标签对。
