**完整平方自由惯性画像与实际高斯计数之间，有一个可精确计算的误差下限。** 在模 \(216\) 的第 11 切片，遗漏的模 \(5\) 分量单独贡献 \(1/24\) 的渐近均方误差。加入模 \(13\) 后，下限增至 \(3413/73008\)。把这两个分裂素数的目标分量作为确定的加法修正，实际均方误差恰好减少后一个常数，误差为 \(o(1)\)。这对任意亚幂次移动惯性截点成立，只用实际高斯计数的一阶矩。

### 实际高斯误差的下限与修正

令
\[
\Omega_X=\{X<n\le2X:n\equiv11\pmod{216}\},\qquad
Z_X(n)=\frac{\log3\log5}{\pi(\log X)^2}G_X(n).
\]
\(G_X\) 是带全部指数标签重数的带符号、有序两平方计数，含余量零。令 \(\Phi_V\) 为截至 \(V\) 的完整平方自由惯性画像，使用模 \(1728\) 核心及所有 \(7\le p\le V,\ p\equiv3\bmod4\) 的因子 \(1+1/p-I_p\)。误差 \(D_X(V)\) 定义为 \(\mathbb E_{\Omega_X}(Z_X-\Phi_V)^2\)。 [实际计数归一化 #208](https://github.com/Samsen879/a303656/blob/44bbb5b97bad5ff75649cb48895be9ed92d0f390/analysis/r10_actual_gaussian_growing_profile/README.md) · [惯性画像 #438](https://github.com/Samsen879/a303656/blob/264daa80aee4bea32c44e911251d8c1e2564d386/analysis/tilted_tail_blocks/tilted_blocks.py)

取 \(L=5\) 或 \(65\)，记 \(H_L(a)\) 为 \(Z_X\) 在实际子切片 \(n\equiv a\bmod L\) 上的极限均值。若 \(\log V=o(\log|\Omega_X|)\)，上轮分带比较的单份版本在每个固定的模 \(1728L\) 纤维上仍成立。因为 \(5,13\) 都与惯性行模数互素，各子切片的 \(\Phi_V\) 均值趋于同一个核心均值 \(5/6\)。

设 \(b_L(a)=H_L(a)-5/6\)。在实际窗口上先按 \(n\bmod L\) 取条件均值，再用 Jensen，得到
\[
\liminf_X D_X(V)\ \ge\ B_L,\qquad
B_L=\frac1L\sum_{a\bmod L}b_L(a)^2.
\]
更直接地，展开平方给出
\[
\boxed{
D_X(V)-\mathbb E_{\Omega_X}
  \bigl(Z_X-\Phi_V-b_L(n\bmod L)\bigr)^2
=B_L+o(1).
}
\]
因为真实交叉项 \(\langle Z_X-\Phi_V,b_L\rangle_{\Omega_X}\to B_L\)。在所有固定的模 \(L\) 加法修正中，\(b_L\) 的渐近减误量最大。对任意另一修正 \(c(a)\)，其减误量为 \(B_L-L^{-1}\sum_a(c(a)-b_L(a))^2\)。

### 用实际格点计数算出常数

令 \(m=216L\)，\(R_m(t)=\#\{(x,y)\bmod m:x^2+y^2\equiv t\bmod m\}\)。固定实际子切片 \(n\equiv b\bmod m\)，大小为 \(J_b\)。对每个标签 \(s=3^c+5^d\le2X\) 置
\[
\ell_s=(2X-s)_+-(X-s)_+,\qquad
A_b=\sum_s R_m(b-s)\ell_s,\qquad B_b'=\sum_s R_m(b-s),
\]
两和均保留标签重数。用边长 \(m\) 的方格覆盖每个格点余类，圆盘计数误差至多为 \(\pi(\sqrt2 R/m+1/2)\)，其中 \(R\) 是圆盘半径。对两个实际端点相减，得到有限界
\[
\left|
\mathbb E_{\Omega_{X,b}} Z_X
-\frac{\log3\log5}{(\log X)^2}\frac{A_b}{J_bm^2}
\right|
\le
\frac{\log3\log5}{(\log X)^2}
\frac{B_b'}{J_b}\left(\frac{4\sqrt X}{m}+1\right).
\]
这一步保留原半开窗口和零余量。只有 \(O(\log X)\) 个标签落在有效指数矩形的边缘或幂序列的前周期内。其余标签的圆环面积为 \(\pi X\)，并在固定整模周期中等频到 \(O(\log X)\) 的误差。因此 \(H_L(a)\) 由有限的真实幂余类平均给出。

模 \(5\) 的算式尤其短。第 11 切片的模 \(8\) 核只允许 \(c\) 为偶数。最终 \(5^d\equiv0\bmod5\)，而 \(3^c\bmod5\) 在 \(1,4\) 各占一半。模 \(5\) 的归一化平方和核是 \(4/5+\mathbf1_{\{r=0\}}\)，所以
\[
(H_5(0),\ldots,H_5(4))
=(2/3,13/12,2/3,2/3,13/12).
\]
模 \(65\) 的两轴最终周期为 \(12,36\)。按模 \(8,27,5,13\) 逐格相乘，得
\[
\boxed{B_5=\frac1{24},\qquad B_{65}=\frac{3413}{73008}.}
\]
加入模 \(13\) 额外认证的减误量为 \(371/73008\)。

### 有限实际窗口复验

取 \(X=2^{18}\)、同一模 \(216\) 切片、完整惯性截点 \(V=19\)。程序只按模 \(216\cdot65\) 聚合实际高斯计数，并独立直接复核一个余类。下表的整数以 \(10^{12}\) 为分母，减误量用上下端点包围，误差下限向下取整。

| 目标分量 | 实际修正减误量 | 原误差的条件均值下限 |
|---|---:|---:|
| 模 \(5\) | \((29249992732,29249992733)\) | 61755188876 |
| 模 \(65\) | \((33435940402,33435940403)\) | 67440284304 |

### Replay

Run `python split_phase_gaussian_floor.py`. Additive projection does not automatically preserve nonnegativity or the previous low-profile certificate.
