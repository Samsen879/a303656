# Native integrality rigidity for every squared quotient and one nonconformal cubic parent

The scalar lattice prerequisite is the exact 16D result in [#1207](https://github.com/Samsen879/a303656/pull/1207). The fixed parent below is not in the scaled family of [#1214](https://github.com/Samsen879/a303656/pull/1214). This result proves a general implication for square quotients, not that every parent has square quotient. It completely excludes lower-layer integer completions of the one stated mixed parent under the original bounds.

**得到一个与旧缩放族不共形的全变量正控，以及一条适用于任意平方型 \(R\) 的原生整性判据。** 新判据不依赖固定三次主部的矩阵：在原系数界内，若 \(R\) 是实多项式的平方且原生 \(R=c^2T^2\) 取整数 \(c\)，则必有
\[
\boxed{R=T^2L^2\quad\text{作为多项式恒等式}}
\]
其中 \(L\) 是整数仿射式。特别地，非零纯 \(X\) 四次项与整数条件不相容。

### 跨两个早标签平面的正控

仍记 \(x=X_0,\ u=X_1,\ v=X_2\)，取
\[
g=v+z,\qquad S=h_1+h_2,\quad r=h_2-h_1,\quad
q=2S-g^2,\quad p=2S+g^2.
\]
令
\[
\begin{aligned}
F_0&=Yq+gr+i xp,\\
F_1&=Y(4xg+iq)-xq+i(gr+4x^2g),\\
F_2&=Y(4xg+iq)+xq+i(gr-4x^2g).
\end{aligned}
\]
保留原标签 \(h_1=u^2+z^2,\ h_2=v^2+w^2\)。直接展开得到
\[
N(F_i)-N(F_0)=16x^2(v+z)^2\Delta_i .
\]
三行都是高斯整数齐次三次式，系数绝对值至多 \(4\)。唯一新增的 \(xY\) 方向是含低变量的 \(xzY\)，仍在原首个 \(YX_0X_2\) 支撑范围内。

**不共形可由整个二次铅笔判别。** 铅笔
\[
a\Delta_1+b\Delta_2=(a+b)(x^2+Y^2)-a h_1-b h_2
\]
只有三个奇异成员，其核分别是三个标签平面。任何保持该铅笔的可逆线性变换都必须置换这三个平面。旧族的两个重线性因子 \(x,v\) 各自只读一个平面；新族的因子 \(v+z\) 同时读两个早标签平面。这个差异在铅笔变换、行相位以及共同缩放下都保留。

原生点上 \(v<g<2v,\ xv>16u^2\)，且 \(N(F_0)<400Y^2u^4\)，所以取实数 \(c=4xg/T\) 所得共同目标满足 \(H<n<2H\)。但 \(16x^2(v+z)^2\) 是 \(5\)-进单位，整数 \(c\) 当场失败。这个包通过完整范数恒等式与普通高度，提供的是形式正控。

### 平方型 \(R\) 的整性刚性

设原模型给出 \(\|R\|_1\le4M_*\)，其中 \(M_*=4\cdot84^2\,2^{37962}\)。若 \(R\) 是实多项式的平方，则 \(R=\lambda S_0^2\)，其中 \(\lambda\in\mathbb Q^\times\)、\(S_0\) 为有理多项式。可用基数 \(5\) 的 Kronecker 代换证明这一点：代换在次数至多四的单项式上单射，归一化的一元首一平方根可逐系数从有理数恢复。若原生 \(R=c^2T^2\ne0\)，代入即知 \(\lambda\) 是有理平方。由 Gauss 引理可写 \(R=A^2\)，其中 \(A\) 是整数二次多项式。

1. 在 \(\{-1,0,1\}^6\) 上，\(|A|\le\sqrt{4M_*}\)。用坐标轴和两坐标符号差恢复系数，每项至多 \(2\sqrt{4M_*}\)，因此 \(\|A\|_1<2^{19000}\)。
2. 原生 \(A=\pm cT\)，且 \(5^{348075}\mid T\)。模 \(5^{348075}\) 只剩 \(A|_{Y=z=w=0}\) 的十个二次以下读数。已有 16D 证书覆盖这个支撑及系数界，故该零权多项式恒为零。
3. 按首一式 \(T=Y+\ell_1z+\ell_2w\) 除，写 \(A=TL+E\)。余式 \(E=A|_{Y=-\ell_1z-\ell_2w}\) 无 \(Y\)，每项含 \(z\) 或 \(w\)，且 \(\|E\|_1<2^{19014}\)。原生估计给出
   \[
   |E_{\rm nat}|/T_{\rm nat}<2^{19015}xw/Y<1.
   \]
   这个比值同时是整数，因为 \(A_{\rm nat}/T_{\rm nat}=\pm c\) 且 \(L\) 有整数系数。因此 \(E_{\rm nat}=0\)。二次单项式分离再给出 \(E=0\) 作为多项式。

所以这个非共形主部的**所有平方型**下层补全都被排除。该主部是否允许非平方 \(R\) 的有界补全，仍是下一道门。


 \(R\)

**这是精确系数证书。** 对上一轮 \(g=v+z\) 包固定三个齐次三次主部，允许任意实系数的二次、一次和常数修正。只要完整多项式恒等式 \(N(F_i)-N(F_0)=R\Delta_i\) 成立，就必有
\[
R=(4xg+L+k)^2,\qquad
L=\frac{t_1x+t_2y+t_3g}{8},\qquad
k=\frac{32t_0t_2-t_1t_2+2t_1t_3}{512}.
\]

五次系统 \(504\times182\) 的精确秩为 \(176\)。六个自由坐标给出的 \(R^{[3]}\) 为
\[
t_1x^2g+t_2xyg+t_3xg^2
+t_4x(u^2+w^2-2vz)+t_5(gr+yq).
\]
在 \(x=v=y=z=0\) 上三个三次主部都消失。四次层比较第二早行的 \(u^2w^2\) 与第一早行的 \(u^4\)，得到短锚行约束
\[
[u^2w^2]\bigl(N(B_2)-N(B_0)\bigr)
-[u^4]\bigl(N(B_1)-N(B_0)\bigr)
=-\frac{t_4^2+4t_5^2}{16}=0.
\]
因此 \(t_4=t_5=0\)。四次和三次系统随后分别满列秩 \(57,12\)。检查器在总次数至多六的单纯形格点上用有理数复核剩余多项式恒等式，并逐项比较完整 \(R\) 与平方；这些格点对相应次数的多项式是唯一插值集。

在原模型中，若下层系数满足原界且 \(c\) 为整数，平方刚性要求 \(T^2\mid R\)。然而这里 \(R|_{Y=z=w=0}\) 的四次项固定为 \(16x^2v^2\)。因此**这个非共形固定主部的所有有界整数补全均被排除**。一般非共形主部是否允许非平方 \(R\)，仍未判定。
Use `python3 -I -S -B verify.py` to check all exact finite calculations.
