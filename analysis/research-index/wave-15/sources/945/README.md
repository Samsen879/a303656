# Signed high-determinant smoothing localizes the native CRT roots

Uses #940/#942 on the specified positive-volume interior shape. The determinant band is smooth; the actual D window can remain hard. The residual near-root set may carry the main term and the hard-determinant boundary is open.

**在 \(k\asymp X^{.330}\) 的一整个高行列式带内，可以先对 \(k\) 作带符号求和，再严格支付远离真实 \(D\) 窗的 CRT 根。** 对下面指定的平滑 \(k\) 带，远根贡献为 \(O(HJ^2X^{-1/25})\)，其中 \(J=E/c\)。真实 \(D\) 窗可以保持硬端点，Vaughan 权和两枚素数的符号均用原式。这个结论留下近窗根，也留下硬 \(k\) 截断的边缘预算。 [#942 的高行列式剩项](https://github.com/Samsen879/a303656/pull/942/files) [#940 的近邻窗](https://github.com/Samsen879/a303656/pull/940/files)

### 先求 \(k\) 和，再读真实根

在固定低模类 \(D=\rho+Cz\) 中，令 \(I\) 为实际 \(z\) 窗，\(T\asymp H/c\)。对两枚读素数 \(p,q\) 和两个实际指数 \(e_1,e_2\)，设 \(M=pq\)。令 \(Z\bmod M\) 为由两条实际逆元根合成的地址：
\[
Z\equiv-\bar C(\rho+w\bar e_1)\pmod p,\qquad
Z\equiv-\bar C(\rho+w\bar e_2)\pmod q.
\]
若行列式为 \(k\)，#942 的唯一频率对给出混合相位 \(\mathrm e_M(-kZ)\)。乘上实际硬窗核后，先对 \(k\) 求和的精确表达式为
\[
\sum_{z\in I}\mathbf1_{(\rho+Cz,w)=1}
       \sum_k\psi(k)\,\mathrm e_M(k(z-Z)).
\tag{1}
\]
若使用 #940 的非负窗上界，只需把外层指标换成其原窗权。每对 \((e_1,e_2)\) 的原权 \(B(e_1)B(e_2)\chi_4(pq)/(r_1r_2)\) 仍乘在 (1) 外面。

取奇整数 \(K\asymp X^{.330}\)。令 \(\psi\) 为长度 \(K\) 的居中整数盒作 **64 次卷积**，除以 \(K^{63}\)，再平移到 \(128K\)。负频带可取其共轭。这样 \(\psi\) 支撑在 \(k\asymp K\) 的正宽度带上，且
\[
\left|\sum_k\psi(k)\mathrm e_M(kx)\right|
\ll K\bigl(1+K|x|_M/M\bigr)^{-64},
\]
其中 \(|x|_M\) 是到 \(M\mathbb Z\) 的距离。这直接来自整数盒的几何和。

### 指数范围和扣除量

在 #914 内取如下固定开指数盒：
\[
\log_X p,\log_X q\in(.4278,.4282),\quad
\log_X E\in(.3748,.3752),\quad
\log_X c\in(.1038,.1042),\quad
\log_X H\in(.624,.626).
\]
继续施加原硬带和实际地址门。这里 \(M/T\gg X^{.3334}\)，所以整个 \(k\) 带都在 #940 的近邻窗内，并且高于 #942 已支付的尺度。 [#914 的实际硬带](https://github.com/Samsen879/a303656/pull/914/files)

若
\[
\operatorname{dist}_M(Z,I)\ge R_M:=M X^{.006}/K,
\]
则 (1) 至多为 \(O(TKX^{-.384})\)。**此处才取绝对值。** 对实际 \(e_1,e_2\) 及真伴随素数求和，用 \(B(e_i)\le\log e_i\)、真实伴随素数倒数和的谐和界，以及 \(\sum_{p,q}1/(pq)\ll(\log X)^2\)。对全部低模类求和后，远根预算为
\[
\ll HJ^2 X^{.330-.384}(\log X)^C
=O(HJ^2X^{-1/25}).
\]

在固定 \(p,q\) 下，\((e_1,e_2)\mapsto Z\) 是单射，因为每个 \(e_i\) 都小于相应读素数，且原门保证 \(w\) 为单位。因此近窗根至多有 \(O(T+R_M)=O(X^{.5324})\) 个，而两条完整合格进程各有 \(\asymp J\) 个地址时，\(J^2\gg X^{.5412}\)。远根区确实覆盖这样的地址块中趋于全部的地址对。若两条进程还各有固定比例长度的合格伴随素数区间，这个结论也适用于原权绝对质量：固定模素数定理给出伴随素数倒数和 \(\gg1/\log X\)，而用 \(X^{.013}<p'<X^{.020}\) 的真素数倍数在各 \(e\) 进程中计数，就得到 \(\sum_e B(e)\gg J\log X\)。近根地址的原权至多为对数幂，指数差仍为正。

尚缺的是 \(\operatorname{dist}_M(Z,I)<R_M\) 的**带符号**根密度估计。该小集合仍可能承载主量。上述节省也依赖 \(k\) 带的卷积权，不能直接替换成同宽度的硬截断结论。

### 内联原生复验

第一行是真实双命中，第二行使用同一实际 \(D\) 窗内的两个 \(e\)，各配真正通过低模门的伴随素数，但合成根远离窗口。最后一列验证先求和所读的精确相位分子 \(-kZ\bmod pq\)。

