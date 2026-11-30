# Exact lower-layer rigidity for one actual full-variable native cubic parent

The fixed degree-three parent is the packet in [#1188](https://github.com/Samsen879/a303656/pull/1188). Varying any of its quadratic, linear, or constant layers with the original coefficient budget cannot produce a bounded integer completion. This does not classify other cubic parents. The exact 16-dimensional native separation was reproduced at depth 280000 by `gen.cpp` and `verify_basis.py` here. Compile with `g++ -O2 -std=c++17 -DDIM=16 gen.cpp -lgmpxx -lgmp -o gen16`, run `./gen16 > basis16.txt`, then `python3 -I -S -B verify_basis.py 16 basis16.txt`. The fixed native basis SHA is c8c9ee474f7afd4d0b6965dc560b79f57d142c0abb075cac1e2eeda2ccce5e78. The ten degree-at-most-two coordinates occur first and are padded with six quartic slots, set to zero in this use.

**固定已知全变量正控的三次主部后，所有下层修正都迫使 \(R\) 成为同一种平方。** 这把原生 \(5\)-进门降回已有 16D 证书覆盖的二次读数，排除了该主部的所有有界整数补全。结论针对这个固定主部，任意 \(v^2\mid D\) 的三次主部仍待处理。

### 五次层和四次层的亲本约束

记 \(x=X_0,u=X_1,v=X_2,y=Y\)，\(h_1=u^2+z^2,\ h_2=v^2+w^2\)。取
\[
s=h_1+h_2,\quad r=h_2-h_1,\quad q=2s-v^2,\quad p=2s+v^2.
\]
固定三次主部
\[
P_0=yq+vr+ixp,\quad
P_1=4xvy-xq+i(yq+vr+4x^2v),\quad
P_2=4xvy+xq+i(yq+vr-4x^2v).
\]
令 \(F_i=P_i+B_i+C_i+E_i\)，后三项依次为齐次二次、一次和常数。要求完整的 \(N(F_i)-N(F_0)=R\Delta_i\)，其中 \(\Delta_i=y^2+x^2-h_i\)。

五次层的精确系数矩阵为 \(504\times182\)，秩 \(176\)。用复验器指定的六个自由坐标 \(t_0,\ldots,t_5\)，其 \(R^{[3]}\) 投影为
\[
t_1x^2v+t_2xv^2+t_3xyv
+t_4x(h_1+w^2)+\tfrac12t_5(vr+yq).
\]
因此只做五次层，仍会接受两类额外的三次抵消项。

**四次层有一条短的锚行约束。** 在 \(x=v=y=z=0\) 上，三个 \(P_i\) 都消失，所以四次层的未知一次修正无法影响下式：
\[
 [u^2w^2]\bigl(N(B_2)-N(B_0)\bigr)
 -
 [u^4]\bigl(N(B_1)-N(B_0)\bigr)
 =-\frac{t_4^2+t_5^2}{16}.
\]
右边的两项 \(R^{[2]}\Delta_i\) 在这两个位置都读到 \(-[u^2]R^{[2]}\)，故左边必须为零。于是 \(t_4=t_5=0\)，零权块的三次项只剩 \(x^2v,xv^2\)。

继续作四次、三次的精确线性消元，两系统分别满列秩 \(57,12\)。二次层随后确定常数项，合起来强迫
\[
\boxed{R=(4xv+L+\kappa)^2,\qquad
 L=\frac{t_1x+t_2v+t_3y}{8},\qquad
 \kappa=\frac{32t_0t_3+2t_1t_2-t_1t_3}{512}.}
\]
这不是把 \(U_3\) 一律删掉。例如把上一正控中的乘子 \(v\) 换成 \(v-1\)，并保持 \(h_1,h_2\) 原式，就得到同一三次主部、完整范数恒等式和 \(R=16x^2(v-1)^2\)，其 \(U_3=-32x^2v\) 确实存活。反之，五次层的 \(t_4=1\) 方向在上述四次读数处留下 \(-1/16\)。

### 原生整性结论

原模型中 \(R\in\mathbb Z[X,Y,z,w]\)，而上式平方根是有理多项式。由 Gauss 引理，它实际有整数系数。平方根的线性系数及常数的平方都可从 \(R\) 的对应纯平方项或常数项读出，因此由原来的 \(\|R\|_1\le4M_*\) 得到系数界，小于 \(2^{38020}\)。

若原生 \(R=c^2T^2\)，整数 \(c\) 和 \(5^{348075}\mid T\) 便要求
\[
4xv+\frac{t_1x+t_2v}{8}+\kappa
\equiv0\pmod{5^{348075}}
\]
于原生 \(X\) 点成立。这里 \(y\) 项已消失。这是既有 16D 证书覆盖的二次读数，且 \(xv\) 系数为 \(4\)。矛盾。因此**固定该三次主部的所有有界整数补全均被排除**，不需要扩大格维数。


Run `python3 -I -S -B polars.py` for the exact polar-layer constraints and square classification.
