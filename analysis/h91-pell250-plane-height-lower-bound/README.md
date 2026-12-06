# Uniform frozen-Pell bound: primitive square direction height exceeds 10^20

**在 #213 的整个冻结进程上，任何 \(+25\) 平方方向都必须满足 \(\max(|a|,|b|)>10^{20}\)。** 这同时覆盖平方和非平方首项，没有扫描方向框或 Pell 指数。平方首项还得到一个逐方向的精确高度界。原九正、47 负均已重跑，\(e=73\) 仍为 \(4259\cdot4017\bmod4259^2\)。尚无第十个正项。

### 平方首项：用可达的整数间隙

沿用 #1400 的本原方向 \((a,b)\)，记
\[
L=4a^2+25b^2,\quad C=a^2+5b^2,\quad F=LC-9a^2b^2>0,
\qquad H^2=LZ^2-6abZ+C.
\]
冻结进程有 \(4\mid Z\)，且平方条件迫使 \(H\) 为奇数。若 \(L=A^2\)，置 \(V=LZ-3ab>0\)、\(\delta=AH-V\)。则
\[
F=\delta(2V+\delta),\qquad \delta\equiv A+3ab\pmod{2A}.
\]
令 \(r\) 为该类的最小正代表。由于 \(\delta\ge r\)，得到精确界
\[
\boxed{Z\le \frac{F+6ab\,r-r^2}{2Lr}},
\qquad
LC\ge 2rLZ+(3ab-r)^2 .
\]
若 \(b\) 偶，则 \(4\mid b\)、\(a\) 奇、\(A\equiv2\bmod4\)，所以 \(r\ge2\)，从而 **\(C\ge4Z+1\)**。对 \((a,b)=(6,1)\)，新界精确给出 \(Z\le4\)，而 \(Z=4,H=51\) 恰好取等，回收的实际 \(+25\) 坐标为 \((348,99)\)。这个正控处于冻结轨道之外。

### 非平方首项：原 Pell 高度排除整个方向框

设 \(\max(|a|,|b|)\le10^{20}\)，且 \(L\) 非平方。由 #1400 的二进条件，\(v_2(L)\) 为偶数，故 \(\mathbb Q(\sqrt L)\ne\mathbb Q(\sqrt{250})\)。

令 \(m=R+Mk\)、\(U=\beta^{2m}\)、\(c=L/\sqrt{250}\)。由 \(Z=(U-U^{-1})/(2\sqrt{250})\) 和平方方向，有
\[
\alpha=LZ-3ab+H\sqrt L,\qquad N(\alpha)=-F,\qquad
\alpha-F/\alpha=c(U-U^{-1})-6ab.
\]
取整数 Pell 单位 \(\varepsilon>1\)，写 \(\alpha=\alpha_0\varepsilon^j\)，将 \(\alpha_0\) 约化到 \([\sqrt{F/\varepsilon},\sqrt{F\varepsilon})\)。这个方向框内 \(L<10^{42}\)、\(F<10^{83}\)。\(\sqrt L\) 的连分数周期至多 \(6L\)，因为完整商可由 \(|u|<\sqrt L,\ 0<v<2\sqrt L\) 的整数对 \((u,v)\) 表示。取至多两个周期得到范数一单位，故可取 \(\log\varepsilon<10^{45}\)。

字面 \(m\ge R>10^{116}\)。上式给出 \(\alpha\ge cU/2\)、\(0<j<100m\)，以及
\[
0<\left|\frac{\alpha_0}{c}\varepsilon^j\beta^{-2m}-1\right|
<10^{87}\beta^{-2m}.
\]
非零性来自两个实二次域不同。若 \(\alpha=cU\)，该值必须为有理数，但 \(cU\) 的二次共轭是负数 \(-c/U\)，与它不同。

在四次实合成域中，对 \(\alpha_0/c,\varepsilon,\beta\) 可分别用修正高度 \(10^{46},10^{46},100\)。这里 \(\alpha_0\) 是代数整数，两共轭的绝对值均至多 \(\sqrt{F\varepsilon}\)。应用三对数的实数下界，其常数前因子小于 \(10^{14}\)，得到必要条件
\[
2m\log\beta<87\log10+10^{108}(1+\log(100m)).
\]
在 \(m=10^{116}\) 时，右端已经小于 \(2m\)，之后差距严格增大。这排除了框内所有非平方首项。平方首项由上面的间隙界排除，因为 \(C<10^{41}\)，而字面 \(Z>10^{41}\)。[Bugeaud–Mignotte–Siksek，定理 9.4](https://arxiv.org/pdf/math/0403046#page=16)

### 非平方方向的结式

对任一固定方向，两条平方条件的结式为
\[
\operatorname{Res}_Z(250Z^2+1,\ LZ^2-6abZ+C)
=(250C-L)^2+9000a^2b^2>0.
\]
两二次式均可分且根不相交。双平方覆盖在这四个根处分歧，光滑完备化的亏格为一。若 \(L\) 非平方且平方类不同于 \(250\)，四个无穷远点构成一个 Galois 轨道。

例如 \((a,b)=(1,4)\) 有 \(L=404\)、结式 \(394007716\)，并有离轨点 \((Z,Y,H)=(0,1,9)\)。同一方向在冻结进程上还可独立否决：\(Z\equiv8\bmod25\) 给出 \(H^2\equiv20\bmod25\)。

### 短复验

以下标准库代码实跑通过。它核对高度证明中的整数余量、两个精确控制和字面 \(e=73\)。




这个下界约束的是本原平面方向。尚未证明每个实际两平方表示都能选到这个方向框内，因此较高方向仍是实质未决部分。
The verified [Bugeaud–Mignotte–Siksek formulation of Matveev, theorem 9.4](https://arxiv.org/pdf/math/0403046#page=16) is applied only to a nonzero real product-minus-one in degree four. The standalone checker verifies constants and controls, not the analytic theorem itself.
