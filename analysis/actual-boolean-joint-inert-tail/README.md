**联合 3/7 截断在布尔自然尺度上一致可求和。** 除了一阶尾界，精确排除惯性素数赋值为 1 的 Selberg 筛还给出了可求和的布尔二阶矩上界。剩下的缺口是实际标签对的带符号中心化平均。有限复验中，有一组不同标签的原始交叉和为 \(90\)，投影中心化后却为 \(-959/55\)。

## 定理与实际窗口

令 \(\mathsf b(u)=\mathbf1_{\{u=x^2+y^2\}}\)，其中 \(\mathsf b(0)=1\)，负数处为零。在
\[
\Omega=\{X<n\le2X:n\equiv r\bmod216\}
\]
取实际均匀平均，记 \(J=|\Omega|\)。保留每条 \(s=3^c+5^d\le2X\) 的指数标签，包括数值重复。写
\[
L=\log X,\quad M_X=\frac{L^2}{\log3\log5},\quad
A=9^i,\quad B=49^j,\quad D=AB,\quad
\xi=\sqrt{\frac{L}{\log(2+X/D)}}.
\]
归一化的正余量尾部是
\[
F_{ij}(n)=\frac{\sqrt L}{M_X}
 \sum_{\substack{s<n\\D\mid n-s}}\mathsf b((n-s)/D).
\]
对所有充分大的 \(X\)、所有 \(i,j\ge0\)、全部切片 \(r\bmod216\) 及任意标签子集，若 \(D\le2X\)，则
\[
\boxed{\quad
\mathbb E_\Omega F_{ij}\ll\frac{\xi}{D},
\qquad
\mathbb E_\Omega F_{ij}^2\ll
\frac{\xi^2}{D}
\left(A^{-1}+\frac{i+1}{L}\right)
\left(B^{-1}+\frac{(\log(2L))^2}{L}\right)
+\frac{\xi}{D L^{3/2}} .
\quad} \tag{1}
\]
\(D>2X\) 时尾部恒为零。常数与深度和切片无关。由于 \(\xi^2\ll1+\log D\) 且 \(i+1\ll L\) 在非空范围内成立，两个深度上的 \(L^1\) 尾和 \(L^2\) 范数尾都一致可求和。对固定 \(i,j\)，(1) 给出 \(\limsup_X\|F_{ij}\|_2\ll D^{-1}\)。

对 \(p=3,7\)，\(p\mid x^2+y^2\) 强制 \(p\mid x,y\)，所以缩放前后的布尔值相等，奇赋值贡献为零。精确层为
\[
H_{ij}=F_{ij}-F_{i+1,j}-F_{i,j+1}+F_{i+1,j+1}.
\]
保留 \(i<I,\ j<K\) 时，正余量遗漏恰为 \(F_{I,0}+F_{0,K}-F_{I,K}\)。零余量单列，始终保留。实际 \(L^2\) 投影是收缩算子，所以矩形截断也给出一致的投影范数误差。层间协方差仍须保留。

在 \(a\bmod D\) 的纤维写 \(n=a+Dm,\ s=a+Dt\)。实际窗口为
\[
(X-a)/D<m\le(2X-a)/D,\qquad t\le(2X-a)/D,\qquad m>t.
\]
令 \(g=(216,D)\)。要求 \(a\equiv r\bmod g\)，随后 \(m\) 满足
\((D/g)m\equiv(r-a)/g\bmod(216/g)\)。纤维按实际样本数 \(J_a/J\) 加权。若再投影到模 \(q\)，在该纤维内用的是模 \(q/(q,D)\) 的实际样本均值。

## 证明

**一阶。** 每条标签的缩放正余量都在 \(1\le u\le Y=\lceil2X/D\rceil\) 内，每个 \(u\) 至多对应一个目标。去掉上述窗口及余类限制，只用于取上界。Landau 的计数给出 \(\sum_{1\le u\le Y}\mathsf b(u)\ll Y/\sqrt{\log(2Y)}\)。乘以 \(O(L^2)\) 条标签及 \(\sqrt L/(M_XJ)\) 即得 (1) 的一阶式。[Nowak，式 (1.1) 及其 Landau 原始文献引用](https://arxiv.org/pdf/math/0410010)

**统一布尔两点上界。** 对每个惯性素数 \(p\equiv3\bmod4\)，只筛掉 \(u\) 或 \(u+h\) 的赋值**恰为 1** 的模 \(p^2\) 余类。三种情况的禁用数为
\[
\begin{array}{c|ccc}
v_p(h)&0&1&\ge2\\\hline
\#\text{禁用余类}&2(p-1)&p&p-1 .
\end{array}
\]
第一种的根模 \(p\) 不同。第二种同根但两组各留下不同的一个模 \(p^2\) 例外，故并集为 \(p\)。第三种的禁用集合完全重合。

记允许比例为 \(\theta_h(p)\)，并写 \(g_h(p)=1/\theta_h(p)-1\)。Nowak 的素数幂 Selberg 筛引理在这里给出 \((Y+z^2)/V_h(z)\)，其中
\[
V_h(z)=\sum_{\substack{d^2<z\\d\ \mathrm{squarefree}\\p\mid d\Rightarrow p\equiv3(4)}}
       \prod_{p\mid d}g_h(p).
\]
所有禁用余类都在平方层，允许比例严格为正，满足引理条件。设 \(V_*(z)\) 在每个素数使用第一列。其 Euler 因子为 \(1+(2/p+O(p^{-2}))p^{-s}\)，所以对应级数在 \(s\downarrow0\) 时渐近于 \(c/s\)，\(c>0\)。与 \(\zeta(1+s)/L(1+s,\chi_4)\) 比较即可看出这一点，余下 Euler 乘积绝对收敛。非负 Tauberian 引理给 \(V_*(z)\asymp\log z\)。[Nowak，引理 1、2](https://arxiv.org/pdf/math/0410010)

换掉一个 \(p\mid h\) 的因子时，分母具有形式 \(U+g_h(p)V\)，其中 \(0\le V\le U\)。因此比值至多 \((1+g_*(p))/(1+g_h(p))\le(1+1/p)(1+2/p^2)\)。逐素数比较并取 \(z=\sqrt Y\)，得到统一于所有整数 \(h\ge1\) 的上界
\[
\sum_{1\le u\le Y}\mathsf b(u)\mathsf b(u+h)
\ll \frac{Y}{\log(2Y)}
\prod_{\substack{p\mid h\\p\equiv3(4)}}(1+1/p)
\le C\frac{Y}{\log(2Y)}\sigma_{-1}(h). \tag{2}
\]
小 \(Y\) 可并入绝对常数。这里全程只计布尔值。

**真实标签碰撞。** 所需的加权计数是
\[
\sum_{\substack{s\ne t\\D\mid s-t}}\sigma_{-1}(|s-t|/D)
\ll L^4
 \left(A^{-1}+(i+1)/L\right)
 \left(B^{-1}+(\log(2L))^2/L\right). \tag{3}
\]
和遍历实际有序标签对。下面给出阶数与有限端点两部分。

令 \(o(e)=\operatorname{ord}_e(3)\)，\(o(1)=1\)，下标 \(7'\) 表示去掉 7 因子。首先
\[
\sum_{(e,3)=1}\frac1{e\,o(e)_{7'}}<\infty.
\]
若 \(o(e)_{7'}\le T\)，每个 \(p\mid e\) 的阶数形如 \(m7^a,\ m\le T\)。当 \(7^a\le2T\) 时，所有候选素数的乘积整除 \(\prod_{m\le T,\,7^a\le2T}(3^{m7^a}-1)\)，其对数为 \(O(T^3)\)。在 \((2T)^3\) 以下用 Mertens 乘积上界，以上素数的倒数和有界。对 \(7^a>2T\)，对应素数满足 \(p\equiv1\bmod7^a\)，其乘积的对数为 \(O(7^aT^2)\)。在 \((2T)^2 7^{2a}\) 以下，直接求该余类所有整数的倒数和，得到 \(O((1+a+\log(2T))/7^a)\)。以上由乘积对数界得到 \(O(7^{-a})\)。对 \(a\) 求和有界。于是所有候选素数的 Euler 乘积为 \(O(\log(2T))\)，已包含任意素数幂。对阶数二进分组即得收敛式。令 \(P=\operatorname{ord}_B(3)\)，\(B=1\) 时取 \(P=1\)。由于 \(P=6\cdot7^{2j-1}\) 在 \(j\ge1\) 时成立，
\[
\sum_{(e,21)=1}\frac1{e\,\operatorname{lcm}(P,o(e))}
\le \frac6P \sum_{(e,3)=1}\frac1{e\,o(e)_{7'}}
\ll B^{-1}.
\]
这是共享阶数的处理步骤。

令 \(w=s-t\ne0\)。以 \((7/4)\sum_{e\mid w,\,(e,21)=1}1/e\) 控制 \(\sigma_{-1}(|w|/D)\)。取 \(E=\exp((\log(2L))^2)\) 和 \(\delta=1/\log(2L)\)。统一对 \(|w|\le2X\)，
\[
\sum_{\substack{e\mid w\\e>E}}\! e^{-1}
\le E^{-\delta}\prod_{p\mid w}(1-p^{-1+\delta})^{-1}=O(1).
\]
小于 \(2L\) 的素数用 \(p^\delta\le\mathrm e\)，其余素数至多 \(O(L/\log(2L))\) 个且各有 \(p^{-1+\delta}\le\mathrm e/(2L)\)。因此乘积至多为 \((\log(2L))^{O(1)}\)，而 \(E^{-\delta}=1/(2L)\)。

当 \(c,c'\ge2i\) 且 \(i\ge1\)，模 \(A\) 碰撞迫使 \(d\equiv d'\bmod(2A/3)\)，由 \(5\) 的精确阶数得出。故只有 \(O(L^2/A+L)\) 对 \(d,d'\)。固定 \(d,d',c'\)，模 \(Be\) 约束若可解，\(c\) 落在一个周期为 \(\operatorname{lcm}(P,o(e))\) 的指数类。其计数主项用上面的阶数和，端点项用 \(\sum_{e\le E}1/e=O(\log E)\)。若一个 \(3\) 幂指数小于 \(2i\)，先固定它，再数另一个指数。\(i=0\) 时容许全部 \(d,d'\)。大除子尾以其 \(O(1)\) 上界乘上 \(e=1\) 的碰撞数。由此得到 (3)。

**二阶合并。** 不同标签数值只在 \(D\mid s-t\) 时有原始交叉贡献。用较大标签 \(t\) 作原点，实际相关变量是 \(u=(n-t)/D>0\)，位移为 \((t-s)/D\)。放宽实际端点后用 (2)，再求 (3)。相同数值的标签对只有 \(O(L^2)\) 个，因为至少一个幂在 \([s/2,s]\) 内，每个底数在该区间至多有一个幂。这里用 \(\mathsf b^2=\mathsf b\) 和 Landau 一阶式。最后乘上 \(L/(M_X^2J)\)，得到 (1) 的二阶式。

## 仍缺的中心化估计

固定 \(i,j\)，令 \(q\) 为 \(216D\) 的任一倍数。令 \(f_s(n)\) 是标签 \(s\) 在 \(F_{ij}\) 中未归一化的布尔指示。对实际占用的 \(a\bmod q\)，设 \(J_a\) 为样本数，\(N_s(a)=\sum_{n\equiv a}f_s(n)\)，以及 \(C_{st}(a)=\sum_{n\equiv a}f_s(n)f_t(n)\)。则精确地
\[
\|R_qF_{ij}\|_2^2=
\frac{L}{M_X^2J}\sum_{s,t}\sum_{a:J_a>0}
\left(C_{st}(a)-\frac{N_s(a)N_t(a)}{J_a}\right).
\]
对不同标签，\(C_{st}(a)\) 是上述**实际端点和同一余类**中的布尔两点和。相同数值项在归一化后为 \(o(1)\)。因此，要沿一条递增精度链证明投影余方差消失，所缺的是不同数值项的带符号和，在先取 \(X\to\infty\)、再提高 \(q\) 精度时，相对 \(JM_X^2/L\) 趋零。(2) 只给正项上界，无法产生这一抵消。二阶矩有界和截断可求和已经闭合，二阶矩主项、条件余方差归零和例外率仍未推出。



## 复验

运行 `python boolean_tail.py`，用实际 0/1 两平方指示验证联合尾、真实标签碰撞及中心化符号对照。二阶矩上界不是渐近主项，也不推出新的例外率。
