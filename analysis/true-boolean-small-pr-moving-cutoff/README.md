# Small semiprime core with the literal moving outer-tail cutoff

**小半核 \(a=pr\) 的一个完整外尾分块，可以控制在 \(C_{B,X}/1600\) 以内。** 记 \(p<r<q\) 为模数的三个最大素因子，取 \(Z=X^{3/5}\)。新分块覆盖原支撑内满足
\[
p>X^{1/4},\qquad \sqrt X<a=pr\le\sqrt{2X},\qquad
X^{9/20}\le q\le Z,\qquad m=qac>2X
\]
的**全部辅因子和全部根分配**。它允许 \(qa<X/2\)，所以必须实际处理 \(c>2X/(qa)\) 的移动截断。

对任意固定 \(W\ge\max(7,H)\)，保留原模 7 条件权和赋值屏蔽，在 \(B=4,220\bmod432\) 两个实际子单元分别有
\[
\boxed{\displaystyle
|\mathscr R^{\rm small\text{-}a}_{B,X}|
\le \left(\frac{1813}{2904000}+o(1)\right)C_{B,X},
\qquad \frac{1813}{2904000}<\frac1{1600}.
}
\]
因为 \(r\le\sqrt2X^{1/4}\)，充分大 \(X\) 时最大两素数积 \(qr<X/2\)。又因 \(a\le\sqrt{2X}\)，这个分块也避开了上一轮 \(a,q>\sqrt{2X}\) 的三素数扇区。 [#690 的同侧扇区](https://github.com/Samsen879/a303656/pull/690/files) · [#694 的分侧扇区](https://github.com/Samsen879/a303656/pull/694/files)

### 完整辅因子与移动外带

固定原生异数值标签 \(s,t<X\)，令 \(z_s=(n-s)/4,\ z_t=(n-t)/4\)、\(h=(t-s)/4\)。在活动单元两个商严格介于 \(0\) 与 \(X/2\) 之间。记 \(\nu(n)\) 为实际窗口上的模 7 条件权乘赋值屏蔽，\(P=\sum_n\nu(n)\)。好素数仍为 \(\ell>W,\ \ell\equiv3\bmod4,\ \ell\nmid h\)。

由于 \(qp,qr>Z\)，所有原有序除子对都必须写成 \((qu,av)\) 或其交换，且 \([u,v]=c\)。小截止 \(Z/q\le X^{3/20}\)、\(Z/a<X^{1/10}\) 使辅因子的每个素因子均小于 \(p\)，故核心地址唯一。先对完整支撑求和，再精确减去
\[
\mathcal D(q,a)=\{c:qac\le2X\}.
\]
完整命中权和带符号均匀项分别为
\[
-\frac{2A(q)A(a)}{V_h(Z)^2}
 \sum_n \nu(n)\mathbf1_{qa\mid z_sz_t}
 S_{Z/q}(n)S_{Z/a}(n),
\qquad
-\frac{16P A(q)A(a)}{qa\,V_h(Z)^2}V_h(Z/\max(q,a)).
\]
这里 \(A(d)=\prod_{\ell\mid d}(1+2/(\ell-2))\)，\(S_y(n)\) 是前次的未归一化原权振幅。第一个恒等式来自完整有序除子对，第二个来自 #690 的交叉对角化。由于好素数不整除 \(h\)，命中时每个素数的根分配唯一。

设 \(L=\log X\)、\(\beta=\frac12\log2\)。首个节省来自两个小核心素数：
\[
\sum_{\substack{X^{1/4}<p<r\\pr\le\sqrt{2X}}}\frac1{pr}
\le \frac{\beta^2+o(1)}{L^2}.
\]
令 \(x=\log p-L/4,\ y=\log r-L/4\)，则 \(0<x<y,\ x+y\le\beta\)。每轴的固定模 4 素数倒数测度为 \((2+o(1))\,dx/L\)，所以上式的系数为 \(4\cdot\beta^2/4\)。 [固定模素数倒数和](https://www.sciencedirect.com/science/article/pii/S0022314X07000443)

完整命中部分用两轴 Cauchy–Schwarz 已是小量。固定 \(q\) 后，每个目标至多有 \(\binom62\) 对 \(p,r\)。固定 \(p,r\) 后，两侧合计至多四枚 \(q\ge X^{9/20}\)。对各固定根分配，原边际平方仍是 \(P V_h(Z/d)/d\)，实际 CRT 误差为 \(O((Z/d)^2L^4)\)，对 \(d=q\) 或 \(d=a\) 求和付出至多 \(O(X^{3/4}L^4)\)。于是两轴平方预算分别为 \(O(Pa_WD_hL)\) 与 \(O(Pa_WD_h/L)\)。完整命中绝对值为 \(O(P/(a_WD_hL^2))\)，完整均匀项为 \(O(P/(a_WD_hL^3))\)。 [#694 的原窗口边际估计](https://github.com/Samsen879/a303656/pull/694/files)

### 真正需要支付的是删去的低辅因子

对 \(c\in\mathcal D(q,a)\)，有 \(c\le2X^{1/20}\)。且任意 \(u,v\mid c\) 都有
\[
qu\le 2X/a,\qquad av\le 2X/q .
\]
因此两个原筛系数都有固定幂次的硬截止余量。此处能用 #665 的仿射展开，但小素数卷积的分界取 \(Y_0=e^{\sqrt L}\)，**不要求 \(c\) 由 \(Y_0\) 以下的素数构成**。

具体地，从固定筛 \(V_0(y)=a_W\log y+d_W+O_A((1+\log y)^{-A})\) 出发。将整除 \(hu\) 且大于 \(Y_0\) 的排除素数先去掉，正除子和的改变量为 \(O(L^2/Y_0)\)。其余逆因子用 \(1/\log Y_0\) 的绝对矩展开，固定幂次余量使卷积尾为 \(L^{O(1)}e^{-c_0\sqrt L}\)。大的 \(u\) 素因子仍通过 \(\log u\) 保留。这样对 \(d=q,a\) 一致得到
\[
\lambda_{du}=\mu(du)\left(T_d-\kappa_h\sum_{\ell\mid u}\xi_\ell\right)
+O_A(L^{-A}),
\quad
T_d=\frac{\log(Z/d)}{\theta L}+o(1),\quad
\kappa_h=\frac{1+o(1)}{\theta L},\quad
\xi_\ell=(1-2/\ell)\log\ell ,
\]
其中 \(\theta=3/5\)。每枚辅素数的三种放置带权 \(1,1,-1\)。一次项和不同素数的二次项相消，只留下同素数项：
\[
W_h(qac)
=-2\mu(c)\left[T_qT_a-\kappa_h^2\sum_{\ell\mid c}\xi_\ell^2\right]
+O_A(3^{\omega(c)}L^{-A}).
\]
方括号一致为正，因为 \(T_qT_a\ge1/36-o(1)\)，二次扣项至多 \(1/144+o(1)\)。又 \(T_q\le1/4+o(1)\)、\(T_a=1/6+o(1)\)，所以其绝对权至多 \(1/12+o(1)\)，另加显示的误差。 [#647 的固定筛展开](https://github.com/Samsen879/a303656/pull/647/files) · [#665 的逆因子方法](https://github.com/Samsen879/a303656/pull/665/files)

算删去的实际命中时，固定 \(a,c\)，每个目标至多四个 \(q\) 候选，\(ac\) 有 \(4\cdot2^{\omega(c)}\) 条读法。因此实际 CRT 主项支付系数 \(16\)。删去的均匀项有 \(8\cdot2^{\omega(c)}\) 条读法，另乘其 \(q\) 倒数和上界
\[
\frac12\log(10/9)+o(1)<\frac1{18}+o(1).
\]
同时 \(\sum_{c\le2X^{1/20}}\rho(c)\le V_h(2X^{1/20})=(1/20+o(1))a_WD_hL\)。展开误差使用 \(\sum_{c\le Y}6^{\omega(c)}/c\ll(1+\log Y)^3\)，实际取整总误差为 \(X^{11/20+o(1)}\)。故相对于 \(P/(a_WD_hL)\)，删去部分的绝对成本至多
\[
\frac1{12}\left(16+\frac8{18}\right)
\left(\frac7{20}\right)^2\frac1{20}\left(\frac3{11}\right)^2+o(1)
=\frac{1813}{2904000}+o(1).
\]
这里用 \(\beta<7/20\) 和 #690 的 \(a_WD_h<3/11\)。乘回 \(L/(N_BM_X^2)\) 并保留有序异数值标签对重数，即得预算。原 \(b_H\) 逐点上界与恢复真实 \(0/1\) 的步骤不需改动。其余外尾仍待控制，这里没有给出新的总体异常率。

### 字面截止的真实窗口复验

取 \(X=2^{50},Z=2^{30}=X^{3/5}\)，固定 \(p=5807,r=5827\)。四组原生对照都命中被删的 \(c=11\)，并在相同目标上命中实际保留的辅因子。程序按原有序除子对计算权重，再独立核对完整辅因子的命中和均匀项。为避免无关的大分母，输出保留共同正因子 \(V_h(Z)^2\)。

Run `python3 replay.py`.

输出的最后一列依次为完整余项、删去的余项、实际外带余项，均乘 \(10^6 V_h(Z)^2\) 后向下取整。删去项和实际外带余项都出现了两种符号。

```text
220 5955311 91 [1409301265364716] [1, 11] [71, 781] [432485, 17913, 414572]
4 5935147 91 [2132657070412324] [1, 11] [43, 179, 473, 1969] [1170264, -69657, 1239920]
220 5936647 91 [1745831553555100] [1, 11] [31, 341] [-294485, 36665, -331150]
4 5933167 91 [1961529478580884] [1, 11] [43, 473] [375310, 36852, 338458]
```

In the low-cofactor subtraction, a nonempty cutoff implies q≤2X/a, so both sides have the asserted fixed power of slack. The lower bound on T_q T_a is used only in that subtraction.
