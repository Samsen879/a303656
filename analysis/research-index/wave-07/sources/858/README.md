在 #553 的同一对标签块上，**目标高度变化给实际正交协方差留下一个可算的正项，量级为 \(1/(\log X)^2\)**。把真实窗口分成任意固定对数幂数量的小区间后，整个高度投影的首项都由 \(\log(n/X)\) 决定。这个结果控制了一个随 \(X\) 增长的投影空间，完整的两点余项仍然开放。 [#553 的原切片、标签与权重](https://github.com/Samsen879/a303656/pull/553/files)

### 实际窗口上的有符号估计

保留原切片 \(X<n\le2X,\ n\equiv4\bmod216\)，高标签块 \(X^{1/2}<t\le X^{3/4}\)，低标签块 \(s\le X^{1/4}\)，两轴取上一轮的空掩码。\(S_H,S_L\) 仍是乘 \(\sqrt{\log X}/M_X\) 的真实布尔硬权标签和。令 \(R\) 为任一先固定的 \(Q=432\cdot5\cdot49\) 的倍数，额外部分允许任意固定惯性素数幂。所有投影使用实际纤维大小。

写 \(L=\log X\)。固定 \(B>0\)，把 \((X,2X]\) 等分成 \(\lceil L^B\rceil\) 个实际区间，令 \(P_{R,B,X}\) 按区间及模 \(R\) 取均值，\(D_X=P_{R,B,X}-P_R\)。设 \(f_A(r)\) 是 \(P_RS_A\) 的固定模极限剖面。对轴带 \(\alpha_-\le\log p/L\le\alpha_+\)，记
\[
J_A=\frac12\int_{\alpha_-}^{\alpha_+}(1-\alpha)^{-1/2}\,d\alpha,
\qquad
I_A=\frac12\int_{\alpha_-}^{\alpha_+}(1-\alpha)^{-3/2}\,d\alpha.
\]
则有
\[
\boxed{\displaystyle
\lim_{X\to\infty}L^2\langle D_XS_H,D_XS_L\rangle
=(1-2(\log2)^2)\frac{I_H I_L}{4J_HJ_L}\,
       \mathbb E_r[f_H(r)f_L(r)]>0 .}
\tag{1}
\]
期望取原切片上的模 \(R\) 类。对 \(R=Q\)，单用已核验的 \(r=4\) 纤维就给出右侧下界
\[
(1-2(\log2)^2)\frac{I_H I_L}{4J_HJ_L}
\,\frac{(7/18)^2}{490}\,\kappa_H\kappa_L
> 0.00001124\,\kappa_H\kappa_L,
\]
其中 \(\kappa_H=5KJ_H/21,\ \kappa_L=KJ_L/21\)。小数只用于显示，前面的表达式是精确下界。

### 证明与误差

对固定余量模数，真两平方计数有任意固定阶的对数展开。单位类上可直接使用 Granville–Koukoulopoulos 定理 1：取乘性函数 \(b(n)\chi(n)\)，有 \(|b\chi|\le1\)，固定模素数定理给出任意对数幂精度的素数平均。主字符及模 \(4\) 字符的平均参数为 \(1/2\)，其余为 \(0\)。对后者，展开中的倒 Gamma 系数消失。非单位类按固定素数赋值归约：惯性素数的奇赋值类剔除，偶赋值除以对应平方；若余类为模 \(p^e\) 的零类，则除以 \(p^{2\lceil e/2\rceil}\)。分裂素数可直接除去限定幂。归约后，乘一个与模数互素的分裂素数保持赋值和模 \(4\) 类型，因此所有展开系数都保持。 [Granville–Koukoulopoulos，定理 1](https://link.springer.com/article/10.1007/s11139-018-0119-3)

对带内分裂素数 \(p\) 和实际标签 \(t\)，用 \(b(pz)=b(z)\)，在每个小区间的**两端**应用展开到商 \((n-t)/(4p)\)。商有固定幂裕量，取展开阶数大于 \(B+4\)，足以支付将两个端点误差除以区间长度的损失。固定纤维上的实际格点数与长度除以 \(R\) 相差 \(O(1)\)，也低于该误差尺度。关键的高度依赖来自
\[
\log\frac{n-t}{4p}
=L(1-\alpha)+\log(n/X)-\log4+O(X^{-1/4}).
\]
展开密度的首项 \((\log((n-t)/(4p)))^{-1/2}\) 时，\(\log(n/X)\) 的系数是 \(-\tfrac12 [L(1-\alpha)]^{-3/2}\)。所有其他同阶项在区间均值减去整纤维均值时消失。

更精确地，令
\[
Z_X=P_{R,B,X}\log(n/X)-P_R\log(n/X).
\]
保留实际有限的标签计数和素数和，可写成
\[
D_XS_A(n)=-\frac{d_{A,X}(r)}{L}\,Z_X(n)+O_{R,B}(L^{-2}),
\qquad
d_{A,X}(r)\longrightarrow\frac{I_A}{2J_A}f_A(r),
\]
误差对全部小区间和纤维一致。这里的有限素数和是
\(\sum_{p\in A}(\log p)/(Lp(1-\log p/L)^{3/2})\)，分部求和后趋于 \(I_A\)。因此，在高度投影内部，再去掉这条实际曲线所剩的两轴混合积为 \(O_{R,B}(L^{-4})\)。式 (1) 来自
\(\operatorname{Var}_{v\sim{\rm Unif}[1,2]}(\log v)=1-2(\log2)^2\)。
若按 #553 删共享一个指数的标签对，这个高度项只改变 \(O_{R,B}(L^{-3})\)。每个单标签的未归一化高度增量是 \(O(L^{-3/2})\)，而这类对只有 \(O(L^3)\) 个。

### 对剩余项的约束

嵌套实际投影给出精确等式
\[
\langle(1-P_R)S_H,(1-P_R)S_L\rangle
=\langle D_XS_H,D_XS_L\rangle
 +\langle(1-P_{R,B,X})S_H,(1-P_{R,B,X})S_L\rangle .
\]
所以，仅用固定同余均值无法把**单轴**真实残差平方范数估成 \(o(L^{-2})\)。正的高度分量已经提供了严格下限。对**混合**残差，最后一个内积仍可能抵消这项。此次估计只在先固定 \(R,B\) 的顺序下成立，也未把固定空掩码替换为原商互素条件。短线主阶补偿和 \(\pi/2\) 上界均未改变。

Run `python -I -S check_constant.py` for the exact lower-bound arithmetic (the asymptotic proof is in the text). For each axis I/J is the reciprocal of the product of the two endpoint square roots, so the product term is 1/(4 sqrt(72/1000)). No assertion about the sign of the remaining covariance.
