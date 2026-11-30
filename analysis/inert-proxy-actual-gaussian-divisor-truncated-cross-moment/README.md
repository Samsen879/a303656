# Close an actual Gaussian cross moment for the compressed inert proxy

**闭合了低阶压缩轮廓的实际 Gaussian 混合项。** 零位因子可以统一按所选素数的**乘积**截断。实际窗口上的截断误差由真实整数 \(n\) 的约数控制，保留项的指数周期误差则抵消了新增模数的乘积。所得比较不依赖整个面板的 CRT 模数，并给出一个可同时增长旧模数和新增素数范围的有效区间。

### 定理

沿用上一轮的 \(H_q,F_k\)。取 \(216\mid q\)、\(r\equiv3\bmod4\)、\(h=H_q(r)>0\)，新增面板 \(P\) 只含与 \(q\) 互素的 \(p\equiv11,19\bmod20\)。令 \(Y\ge11\) 为面板中素数的上界。记
\[
K_M(v)=\frac1M\#\{(x,y)\bmod M:x^2+y^2\equiv v\bmod M\},\quad
M_X=\frac{\log^2 X}{\log3\log5},\quad
V_X(n)=\frac1{\pi M_X}\sum_{s=3^c+5^d\le2X}r_2(n-s).
\]
这里 \(c,d\ge0\)，保留标签重数，\(r_2\) 计全部有序带符号格点，\(r_2(0)=1\)。令 \(N=\#\{X<n\le2X:n\equiv r\bmod q\}>0\)，\(\mathbb E_X\) 为该实际切片平均，\(\mathbb E_H\) 为固定旧地址后的新增目标 Haar 平均。设
\[
\begin{gathered}
G_k=F_k/h,\qquad B=\prod_{p\in P}(1+1/p),\qquad
J=\sum_{j\le k}2^j\binom{|P|}{j},\\
\overline K=M_X^{-1}\sum_s K_q(r-s),\qquad
K_*=\max_v K_q(v)\le q,\\
L_i=\operatorname{ord}_{q/i^{v_i(q)}}i\quad(i=3,5),\qquad
L_*=1+v_3(q)+v_5(q)+L_3+L_5.
\end{gathered}
\]
阶在模 \(1\) 上约定为 \(1\)。对所有实数 \(X\ge5,\ D\ge1\) 和 \(\epsilon>0\)，有
\[
\boxed{\begin{aligned}
\left|\mathbb E_X(V_XG_k)-\frac{X}{qN}\frac{\mathbb E_H F_k^2}{h}\right|
\le{}&
\frac{J C_\epsilon(2X)^\epsilon}{D}\,\mathbb E_X V_X\\
&+\frac{64 B^2 J\overline K}{\pi N}
       \bigl(\sqrt X+qY^kD\bigr)\\
&+\frac{X}{qN}\left(
  \frac{32K_* B^2 J L_*}{\log X}
  +\frac{3hBJ}{\sqrt D}\right),
\qquad C_\epsilon=3^{\lceil3^{1/\epsilon}\rceil}.
\end{aligned}}
\]
若 \(h=0\)，\(F_k=0\)，未除以 \(h\) 的混合项恒为零。乘回 \(h\) 即得到 \(V_XF_k\) 的比较。

例如，对固定 \(k\ge1\)，取 \(D=X^{1/4}\)、\(\epsilon=1/16\)、\(q\le(\log X)^b\)、\(Y\le(\log X)^a\)。当
\[
2b+(k+2)a<1
\]
时，框中误差为一致 \(o(1)\)。取 \(b=1/4,\ a=1/[4(k+2)]\)，周期项为 \(O((\log X)^{-1/4})\)，其余项有幂节省乘多对数。这里允许 \(\prod_{p\in P}p\) 超出窗口尺度。大到超出所列预算的**活动素数**仍须另付，公式中的 \(Y^k\) 明确记录了这笔成本。

### 推导

令 \(a_p=1-1/[p(p-1)]\)、\(u_p(t)=a_p+\beta_p\mathbf1_{t=0}\)，其中 \(\beta_p=1/(p-1)\)。记 \(\Delta_p=\nu_p-u_p\)，\(\phi_S=\mathbb E_\pi\prod_{p\in S}\Delta_p\)，这里的 \(\pi\) 是旧格点核给出的共同指数后验。展开后
\[
G_k=\sum_{\substack{|S|\le k\\ T\subseteq P\setminus S}}
 c_{S,T}\phi_S\,\mathbf1_{d_T\mid n},\qquad
c_{S,T}=\prod_{p\in T}\beta_p\prod_{p\notin S\cup T}a_p.
\]
记 \(G_k^{(D)}\) 为只保留 \(d_T\le D\) 的式子。

1. **实际尾。** \(|\phi_S|\le1\)，且 \(d_T\) 真正整除 \(n\)。因此每个 \(S\) 的删项绝对和至多
   \[
   D^{-1}\prod_{p\mid n}\left(1+\frac p{p-1}\right)
   \le D^{-1}3^{\omega(n)}
   \le D^{-1}C_\epsilon n^\epsilon.
   \]
   最后一步逐素数使用 \(3\le p^\epsilon\) 于 \(p\ge3^{1/\epsilon}\)。乘 \(V_X\ge0\) 得第一项。

2. **真实格点窗。** 固定 \(S,T,s\)，令 \(d=d_Sd_T,\ Q=qd\)，并令
   \[
   \ell_s=(2X-s)_+-(X-s)_+.
   \]
   在每一个模 \(Q\) 格点陪集上数两个同心圆盘之差，负上界对应空盘。单个圆盘的计数与面积除以 \(Q^2\) 的差可用围住边界的单位方格环带控制。两个端点合计至多 \(64(\sqrt X/Q+1)\)，也容许半径零处的格点。用 CRT 计每个目标地址的模 \(Q\) 格点重数，并用 \(\sum_t|\Delta_p(t,\lambda)|\le2\)，得到按 \(|\phi_S|\) 加权的陪集数至多 \(qK_q(r-s)d\,2^{|S|}B\)。再用 \(d\le Y^kD\) 和 \(\sum_T c_{S,T}\le B\)，得到第二项。保留下来的面积项逐标签使用 \(\ell_s\)，包含边界标签。

3. **周期误差与模数抵消。** 面积项每个标签的归一化测试量，扣除 \(\ell_s/X\)，绝对值至多 \(K_*2^{|S|}B/d\)。在指数矩形 \(3^c,5^d\le X/2\) 内，\(\ell_s=X\)。全标签集与该矩形相差两条宽度至多 \(2\) 的指数边带。记该矩形轴长为 \(n_i\)，则 \(|n_i-\log_i X|\le1\)。在模 \(Q\) 上，第 \(i\) 轴的暂态长度为 \(v_i(q)\)，周期 \(T_i\le L_i d\)。一轴有限均匀分布与完整最终周期的 \(\ell^1\) 差至多 \(2(v_i(q)+T_i)/n_i\)。用 \(n_i\le2\log_i X\) 结算两轴，再加边带和 \(n_3n_5/M_X\) 的归一化误差，合计至多 \(32dL_*/\log X\) 倍测试量上界。**这里的 \(d\) 与格点平均中的 \(1/d\) 抵消。** 最后的标签替换只读模 \(qd\) 上的共同指数律，随后对保留项求和即得第三项中的周期预算。

4. **Haar 尾与混合主项。** 对 \(T\) 中的零位，条件在完整共同标签后，目标坐标积分至多给 \(\prod_{p\in T}b_p/p\)。用 \(\mathbf1_{d_T>D}\le\sqrt{d_T/D}\) 和
   \[
   \prod_{p\ge11}\left(1+\frac{b_p}{(p-1)\sqrt p}\right)<3
   \]
   得 \(\mathbb E_H[H_{qm}|G_k-G_k^{(D)}|]\le3hBJ/\sqrt D\)。该乘积界由 \(\sum_{n\ge11}n^{-3/2}\le2/\sqrt{10}\) 直接给出。最后，上一轮的交互项在 \(U^2\) 加权下仍正交，因此 \(\mathbb E_H[H_{qm}G_k]=\mathbb E_H F_k^2/h\)。实际切片的格点面积归一化留下精确因子 \(X/(qN)\)。

### 原生精确复验

使用 \(X=16384,\ r=71,\ q=216,\ P=(11,19,31),\ k=1\)。窗口有 76 点，标签有 69 个。以下代码分别按实际目标与按移位后的**真实格点**累加。输出是共同分母 \(51010462800000\) 下的原始混合和分子，尚未除以 \(\pi M_XN\)。

Run `node verify.js`.

```text
76 69 51010462800000
1 682460930946816000
11 688973155085966400
31 691150248277286400
6479 691150248277286400
```

这给出了 \(V_XF_k\) 所需的窗内交叉项。要降低 #1592 的已确认阈值，还要在同一实际切片上合并原始 \(\mathbb E_XV_X^2\)、压缩轮廓的低值包络，以及未纳入面板的坐标预算。本轮保留 #1592 阈值，未将 #1596 的分裂坐标增益计入。
