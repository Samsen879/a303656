# Finite rectangle lower bound and moving-prime tail for the native profile

Companion to [#1190](https://github.com/Samsen879/a303656/pull/1190). The lower bound concerns exact Jensen compression on one original seed; the tail uses the original shared Haar exponent address and separate independent uniform target coordinates. It makes no integer zero-density or new aggregate-bound claim.

**原生五行的矩形条件化树至少需要 6,480 个叶，才能使凸扣量的投影误差恰好为零。** 这是种子 `566731091` 上的严格下界，允许任意坐标查询顺序和自适应分桶。同时，未展开的大素数有一个独立的 \(L^2\) 上界，对任意固定多项式截断 \(Z\le Y^A\) 一致趋零。两条结论分别诊断有限树压缩与移动截断的误差。 [原生五行与选择器](https://github.com/Samsen879/a303656/pull/367) · [凸扣量接口](https://github.com/Samsen879/a303656/pull/1174)

### 树复杂度下界

设 \(D=\prod_i p_i\)，\(\mathcal T\) 为任意矩形叶分割。假设一个目标子网格 \(G=\prod_i G_i\) 上满足：

- 所有 \(R(t)\ge a>b\)。
- 在 \(G\) 中仅改变一个坐标时，\(R\) 的变化绝对值至少为 \(\delta>0\)。

令 \(\kappa=2/(\ell b^2)-2/a^3>0\)。对至多 \(L\) 个叶的树，
\[
E\psi(R)-E\psi(E[R\mid\mathcal T])
\;\ge\;
\frac{\kappa\delta^2}{8D}(|G|-L)_+.
\]
每个叶与 \(G\) 的交仍是矩形。可依次沿各轴把其中的点配成只差一个坐标的对，每叶最多余一点。每对的两点 Jensen 差至少为 \(\kappa\delta^2/4\)。对叶中其余目标取单点，再用一次 Jensen，便可把这些互不重叠的配对差全部计入原叶误差。

原生复验给出一个 \(6\times6\times6\times6\times5\) 网格。9,387 个活地址中，每个网格目标至多屏蔽 338 个，同轴任意不同目标的屏蔽数相差至少 1。故可用 \(a=(9387-338)/(9387d)\)、\(\delta=1/(9387d)\)，其中 \(d=\prod_i(1-1/p_i)\)。32 叶树的误差至少为 `2337034 / 10^24`。若**始终不读 883 行**，无论其余轴用了多少叶，误差仍至少为 `1878906 / 10^24`。后一个证书直接沿 883 轴配对。数值很小，它证明的是精确压缩的障碍。

### 未展开素数的定量上界

固定原生相位与种子存活事件，记该事件在均匀指数空间的质量为 \(s>0\)。令 \(R_Z\) 为任意有限集合 \(\mathcal J\subseteq\{p:7\le p\le Z\}\) 的归一化存活量，\(R_Y\) 只保留其中 \(p\le Y\) 的行。指数相位继续共享，独立的是目标余数。设 \(U_Z=\prod_{p\in\mathcal J}(1-1/p)^{-1}\)。对整数 \(Z\ge Y\ge9\)，
\[
\boxed{\ \|R_Z-R_Y\|_2^2 \le \frac{7 U_Z^2}{s\sqrt Y}\ }.
\]

证明可逐坐标进行。冻结除 \(p\) 外的全部目标，把 \(p\) 行尚可拒绝的未归一化权记为 \(w_a\)，原活地址的行边际记为 \(\pi_p(a)\)。有 \(0\le w_a\le U_Z(1-1/p)\pi_p(a)\)。平均掉 \(p\) 行的平方误差至多为 \(U_Z^2p^{-1}\sum_a\pi_p(a)^2\)。这些坐标投影可交换，所以删掉多行的平方误差至多为各行界之和。固定第二指数后，每个目标值在第一指数上至多对应一个模 \(\operatorname{ord}_p9\) 的余类。再条件于种子事件，得到
\[
\sum_a\pi_p(a)^2\le\max_a\pi_p(a)\le \frac1{s\,\operatorname{ord}_p9}.
\]
在一个二进段 \(P\le p<2P\) 内，阶为 \(j\) 的不同素数之积整除 \(9^j-1\)。对 \(j\le\lfloor\sqrt P\rfloor\) 按阶计数，对更大的阶直接用 \(1/j\)，得 \(\sum_{P\le p<2P}1/(p\operatorname{ord}_p9)\le 2/\sqrt P\)。对各段求和给出常数 7。

具体地，阶乘估计给 \(\sum_{p\le Z}(\log p)/p\le2\log Z\)，分部求和后有
\[
U_Z^2\le e^{14/3}(\log Z/\log2)^{14/3}.
\]
故上界对固定 \(A\) 的 \(Z\le Y^A\) 一致趋零，甚至允许 \(Z\le \exp(Y^\eta)\)、固定 \(\eta<3/28\)。对于固定的凸函数 \(\psi\)，将它在 \(b\) 以下延续为零，则 \(E\psi(R_Z)-E\psi(R_Y)\) 至多为上述平方误差除以 \(\ell b^2\)。若一棵树只读保留的行，平方误差还精确拆成删行误差与保留行分桶误差，二者正交。

这给的是移动截断的**局部归一化轮廓**控制。新增行后，原五行的严格正支撑下界 \(\ell\) 未必继续成立，因此这里没有把结果转成完整新逆矩、无限截断的一致结论或新的真实整数例外率。

### 标准库复验

Run `python3 -I -S -B native_tree_tail.py` for exact native controls.

实跑输出：

```text
grid 6480 338 1
scaled lower controls 362 2337034 1878906
omit 883 L2 squared, floor at 1e12 2676761
```
