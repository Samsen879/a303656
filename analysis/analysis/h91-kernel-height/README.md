# Bound every frozen H91 squarefree kernel via a constant Pell norm

A regulator bound from the real quadratic class-number formula plus Matveev gives h ≫ e/(log e)^3 for the squarefree kernel h of W, and h>10^203 on every frozen phase without assuming a two-square representation. Bounds gcd(x,y)^2 when such a representation exists; does not imply a prime factor >10^203 or a new positive. Root exact controls passed, proof audit queued.

**每个冻结 \(W\) 的平方自由核都严格大于 \(10^{203}\)**，无须假设 \(W\) 能表示为两平方。因此，若某个冻结相位有真实整数表示 \(x^2+y^2=W\)，则
\[
\boxed{\gcd(x,y)^2<10^{-203}W.}
\]
这是对所有整数表示的公因子限制，与坐标方向无关。它是对核的**整体大小**的下界。若另知核至多含 \(r\) 个素因子，才可推出其中一个素因子 \(>10^{203/r}\)。

### 常数范数给出的高度界

写 \(W(Z_e)=h g^2\)，其中 \(h>0\) 平方自由，\(g>0\)。由原恒等式得到
\[
X=50Z_e^2+9,\qquad X^2-h(5g)^2=-44.
\]
对 \(e\ge1\)，\(h=1\) 不可能，因为 \((5g-X)(5g+X)=44\)，而 \(5g+X>44\)。\(W\) 恒奇，所以 \(h\) 为奇数，\(\mathbb Q(\sqrt h)\) 与原 Pell 域 \(\mathbb Q(\sqrt{10})\) 不同。

记 \(T=\gamma^e\)、\(\gamma=39480499+2496966\sqrt{250}\)，并令 \(\alpha=X+5g\sqrt h\)。由于 \(\bar\alpha=-44/\alpha\)，有精确式
\[
\alpha=2X+44/\alpha
       =\frac{T^2+178+T^{-2}}{10}+\frac{44}{\alpha}.
\]
所以 \(T^2/10<\alpha<T^2\)，而
\[
0<10\alpha T^{-2}-1
=\frac{178+T^{-2}+440/\alpha}{T^2}<\frac{200}{T^2}<\exp(-e).
\tag{1}
\]

这次用**实二次类数公式**控制单位高度。令 \(D_h\le4h\) 为 \(\mathbb Q(\sqrt h)\) 的判别式，\(R_h\) 为基本调节子。取基本单位的平方为正范数一单位 \(\varepsilon\)。类数公式给
\[
\log\varepsilon=2R_h\le\sqrt{D_h}\,L(1,\chi_{D_h})
\le\sqrt{D_h}(2+\log D_h).
\]
末步把 Dirichlet 级数切在一个完整周期 \(D_h\)：首段绝对值至多 \(1+\log D_h\)，后段由周期和为零及分部求和至多 1。设 \(J=1+\log(4h)\)，便有 \(\log\varepsilon\le4\sqrt h\,J\)。

写 \(\alpha=\alpha_0\varepsilon^n\)，使 \(1\le\alpha_0<\varepsilon\)。常数范数 \(-44\) 给 \(|\alpha_0'|\le44\)，故 \(h(\alpha_0)\le\log\varepsilon+\log44\)，其中 \(h(\cdot)\) 表示对数 Weil 高度。正范数一单位的迹至少为 3，故 \(\log\varepsilon>1/2\)，从而 \(n<108e\)。对
\[
(10\alpha_0)\varepsilon^n\gamma^{-2e}-1
\]
应用 Matveev 的实数乘积型下界。次数为 4，三个高度参数可取 \(40\sqrt h\,J,\ 20\sqrt h\,J,\ 200\)，指数上界取 \(120e\)。零指数项可以删去。标准常数乘这些参数，小于 \(3\cdot10^{18}hJ^2\)。和 (1) 比较得到
\[
\boxed{e<3\cdot10^{18}h(1+\log(4h))^2(1+\log(120e)).}
\tag{2}
\]
特别地，这给出 \(h\gg e/(\log e)^3\)，不限定核的素数支撑。

若 \(h\le10^{203}\)，则 \(J<477\)。由冻结常数 \(E<10^{230}\) 得 \(1+\log(120E)<543\)，而
\[
3\cdot10^{18}\,10^{203}\,477^2\,543<E.
\]
由于 \(e/(1+\log(120e))\) 递增，(2) 对每个 \(e=E+St,\ t\ge0\) 都矛盾。最后，任何高斯坐标的公因子平方都整除 \(W\)，所以该公因子整除 \(g\)，得到开头的结论。

**精确控制。** 辅助整数 \(Z=4\) 给 \(W=159^2+30^2=2909\cdot3^2\)，其中 2909 为素数，且 \(809^2-2909\cdot15^2=-44\)。实际冻结反控 \(t=712015\) 的 \(W\bmod1439^2=271\cdot1439\)，故其核确含惰性素数 1439，原两平方失败。九个原整数正项、47 个负条件和 \(e=73\) 保护读数已复验。没有展开冻结大整数，没有写入 GitHub，第十个受保护正项仍未知。

### 完整标准库复验

Run `python3 -I -B check.py` in this directory.

```text
kernel floor exponent 203 Matveev envelope 2720977920000000000
auxiliary integer control 4 2909 3 809 15
frozen odd valuation control 712015 1439 389969
protected 9/47/e73 checked
```

Reference: [Matveev (2000)](https://doi.org/10.1070/IM2000v064n06ABEH000314).
