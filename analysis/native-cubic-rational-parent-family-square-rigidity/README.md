# Parametric square-quotient rigidity for bounded native cubic parents

Continues [#1204](https://github.com/Samsen879/a303656/pull/1204). The [portable checker](verify.py) uses SymPy 1.14.0; publisher replay passed generically and at both exceptional parameters, comparing all five homogeneous quotient layers. The 16D gate remains the fixed #1204 source.

**固定主部的平方障碍推广到一整条有理参数族，包括两个可能掉秩的参数 \(\sigma=\pm\tfrac12\)。** 在原系数界与整数条件下，这一族的所有低次补全都被已有 16D 证书排除。没有扩大格维数。

### 参数族与短锚行约束

保留原标签 \(h_1=u^2+z^2,\ h_2=v^2+w^2\)，置 \(S=h_1+h_2,\ r=h_2-h_1\)。对 \(\sigma\ne0\)，取
\[
q=2\sigma S-v^2/\sigma,\qquad p=2\sigma S+v^2/\sigma
\]
及三次主部
\[
\begin{aligned}
P_0&=yq+vr+i xp,\\
P_1&=4xvy-xq+i(yq+vr+4x^2v),\\
P_2&=4xvy+xq+i(yq+vr-4x^2v).
\end{aligned}
\]
因为 \(p^2-q^2=8Sv^2\)，三行的六次范数差始终为 \(16x^2v^2\Delta_i\)。\(\sigma=1\) 是上一轮主部。

系数系统按五个反射分块：分别反射 \(x,u,z,w\)，以及同时反射 \(v,y\)。每个高斯坐标的主部有固定奇偶性，所以一个未知系数只进入同一奇偶类的方程。原 \(504\times182\) 五次系统的最大块为 \(84\times39\)；四次、三次系统的最大块分别为 \(50\times16\)、\(24\times5\)。

在 \(\mathbb Q(\sigma)\) 上精确消元，五次层仍给出六个自由坐标，并有
\[
R^{[3]}=
 t_1x^2v+t_2xv^2+t_3xyv+t_4x(h_1+w^2)
 +\frac{t_5}{2\sigma}(vr+yq).
\]
原来的短锚行读数在整个参数族中变成
\[
 [u^2w^2]\bigl(N(B_2)-N(B_0)\bigr)
 -
 [u^4]\bigl(N(B_1)-N(B_0)\bigr)
 =-\frac{t_4^2+t_5^2}{16\sigma^2}.
\]
在 \(x=v=y=z=0\) 上，三行主部都消失；这两个位置的 \(R^{[2]}\Delta_i\) 都读到 \(-[u^2]R^{[2]}\)。因此 \(t_4=t_5=0\) 对每个非零实参数都成立。

继续在分块内消元，四次、三次层分别满列秩 \(57,12\)，二次层固定常数项，得到
\[
\boxed{R=(4xv+L+k)^2},\qquad
L=\frac{t_1x+t_2v+t_3y}{8},\quad
k=\frac{t_0t_3}{16\sigma}+\frac{t_1t_2}{256}
  -\frac{t_1t_3}{512\sigma}.
\]
所选秩证书的因子只涉及 \(\sigma,2\sigma-1,2\sigma+1,4\sigma^2+3\)。在 \(\sigma=\pm\tfrac12\) 的实例处另行精确检查，三层秩及五次自由列都不变。用当地非零子式解出的同一组坐标连续延拓，因此上述恒等式也覆盖这两个参数。

### 原生整数排除

允许固定主部为 \(\gamma P_i(\sigma)\)，其中 \(\gamma,\sigma\in\mathbb Q^\times\)，并要求实际分子的全部高斯整数系数满足原界 \(2^{18981}\)。先除以 \(\gamma\) 应用上式，再乘回，便知原 \(R\) 是有理多项式的平方，平方根的 \(xv\) 系数为 \(4\gamma\ne0\)。

由 \(R\in\mathbb Z[X,Y,z,w]\) 及 Gauss 引理，平方根具有整数系数。原来的 \(\|R\|_1\le4M_*\) 通过纯平方项和常数项控制平方根的各个系数。若 \(R_{\rm nat}=c^2T^2\) 且 \(c\) 为整数，平方根在模 \(5^{348075}\) 下必须消失。去掉 \(y\) 项后，它只使用 \(xv,x,v,1\)，而 \(xv\) 系数非零。这与已有 16D 分离证书矛盾。

一个不同于旧主部的合法对照是 \((\sigma,\gamma)=(2,2)\)。此时 \(q,p\) 乘回后为 \(8S\mp v^2\)，早行 \(xvy\) 系数为 \(8\)，均在原界内。其无下层修正的全变量恒等式给出 \(R=64x^2v^2>0\)。原生实余量严格小于 \(2385Y^2/16384<H\)，但 \(R\) 是 \(5\)-进单位，整数 \(c\) 门失败。定理还排除了这个新主部的所有有界下层补全。


