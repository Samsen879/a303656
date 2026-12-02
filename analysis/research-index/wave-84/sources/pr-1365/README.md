# Exclude the entire pure-high triangle-equality cubic anchor branch

**纯高位边界 \(g=2x-u-v\) 在完整形式恒等式层无解，对 \(D\) 的两个符号都成立。** 矛盾来自离开 \(g=0\) 后必须出现的混合项，因此无需原生高度界或 \(5\)-进筛。

更一般地，同一证明适用于
\[
g\propto x-\alpha u-\gamma v,\qquad
\alpha+\gamma=1,\qquad \alpha\gamma\ne0.
\]
高位变量可以先独立变号，三个标签的平方保持不变。这覆盖三个法向分量均非零的纯高位三角等号。

### 完整恒等式的障碍

保留 \(H=x^2+y^2,\ h_1=u^2+z^2,\ h_2=v^2+w^2\)，令 \(s=T=ty+bz+cw\)，\(t\ne0\)。假设三行保持原三次支撑，无 \(y^3\)，且 \([y^2]F_i\) 只含 \(z,w\)。各行差含 \(s\)，并满足
\[
N(F_i)-N(F_0)=s^2D(H-h_i),\qquad 0\ne D\in\mathbb Q[z,w]_2.
\]
非公共 \(T\) 分支的截面为 \(F_0|_{s=0}=gA\)，其中 \(g\) 是实虚部的最大公因子。第一阶范数差与 \(A\) 的实虚互素性给出
\[
F_0=gA+sP+s^2W_0,\qquad
F_i-F_0=i\beta_i sA+s^2C_i .
\]
这里 \(\beta_i\) 是实常数，\(C_i\) 只读低位。比较 \(s^2\) 得
\[
D(H-h_i)|_{s=0}
=\beta_i^2N(A)+2\beta_i\Re(\overline P\,iA)
 +2g\Re(\overline A C_i).
\tag{1}
\]

固定一组 \(D\ne0\) 的实低位值。在 \(g=0\) 上取 \(l=x=\alpha u+\gamma v,\ d=u-v\)，则 \(u=l+\gamma d,\ v=l-\alpha d\)。两个标签差的高位二次部是
\[
-2\gamma ld-\gamma^2d^2,\qquad
2\alpha ld-\alpha^2d^2.
\]
由 (1)，任一 \(\beta_i=0\) 将迫使对应标签差消失，两者相等则将迫使早标签差消失。这些二次部排除了两种情况。以 \(\beta_2,-\beta_1\) 组合两式后，右端是 \(N(A)\) 的非零常数倍。左端若仍有 \(ld\) 项，就随 \(l\) 取两种符号。因此必有
\[
\alpha\beta_1+\gamma\beta_2=0.
\]

现在回到**完整空间**，以 \(\alpha,\gamma\) 加权 (1)。公共投影消失，得到
\[
D\bigl(x^2-\alpha u^2-\gamma v^2+\text{低位项}\bigr)
=\lambda N(A)+2g\Re\!\bigl(\overline A(\alpha C_1+\gamma C_2)\bigr),
\qquad
\lambda=\alpha\beta_1^2+\gamma\beta_2^2
       =\frac{\alpha}{\gamma}\beta_1^2\ne0.
\tag{2}
\]
右端唯一可能的高位四次项是 \(\lambda N(A_2)\)，因此 \(A_2=0\)。再取高位二次部，在 \(g=0,d=0\) 上得 \(A_1(l,l,l)=0\)。所以 \(A_1\) 沿 \((1,1,1)\) 平移不变，\(g\) 也同样不变。

对 (2) 的高位二次部沿该方向求导。右端为零，左端却为
\[
2D(x-\alpha u-\gamma v),
\]
是非零多项式。这排除了完整三行恒等式。

### 精确对照：限制到平面后确实能通过

取
\[
\begin{gathered}
g=2x-u-v,\quad T=2y-z-w,\quad M=z+iw,\\
A=u-v+i(z-w),\qquad P=-z-w+i(u+v),\\
(F_0,F_1,F_2)=M\bigl(gA+T(P-T),\ gA+T(P+iA),\ gA+T(P-iA)\bigr).
\end{gathered}
\]
这组行保持原支撑，模 \(T\) 的实虚最大公因子恰为 \(g\)。取 \(D=-4N(M)\)，两条范数差在 \(g=0\) 上都完整成立。离开平面后，两条的误差都恰为
\[
gT^2N(M)\bigl(2(u-v)+2x+u+v\bigr).
\]
这个对照保留三个不同的真实标签，验证了只检查平面上的完整范数差会漏掉什么。

Replay with `python3 -I -B verify.py`.

证明保留原标签，且在代入原生幂或六标记之前即排除该分支。范围仍限于所有行差含 \(T\)、指定纯高位线性最大公因子的三次模型。
