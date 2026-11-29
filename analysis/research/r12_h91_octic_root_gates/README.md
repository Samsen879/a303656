# Exact octic root-field discriminant gates

**得到一个全局排除和一个精确判据。** 任何从下层 \(Z\) 坐标或 \(H=y^2+250w^2\) 坐标拉回的二次平方类，都不能产生所求的有理二次 Pell 下拉。一般判别式仍未裁定，但两个零点域的平方条件已化为可逐层执行的精确运算。本轮没有扫描新素数，也没有对孤立整数点作新断言。

### 两个零点域的精确判据

令 \(D=1-250s^2\)、\(N=4s(1+250s^2)\)、\(Z=N/D^2\)。则
\[
t+9=(10Z^2+3)(50Z^2+3).
\]
对 \(a=10,50\)，令 \(\alpha_a\) 是 \(F_a=aN^2+3D^4\) 的一个根。在该根上，零点域是显式二次塔
\[
L_a=\mathbb Q(H,Z,Y),\qquad
Z^2=-3/a,\quad H^2=1-750/a,\quad
Y^2=(1+H)/2,\quad
\alpha_a=\frac{Z}{2Y(Y+1)}.
\]
前两层确为双二次域 \(K_a=\mathbb Q(H,Z)\)。在 \(\mathbb Q(H)\) 中，\((1+H)/2\) 的有理范数分别是 \(75/4,15/4\)，都不是平方。乘以 \(-1\) 或除以有理数 \(Z^2\) 后，范数仍不是平方。这证明两座塔均为八次，且均不含 \(i\)。所以 \(F_{10},F_{50}\) 各自不可约，一次检查便覆盖该因子的全部共轭根。

对次数为二的有理映射 \(\phi(v)\)，令 \(\Delta(s)\) 为方程 \(\phi(v)=s\) 的平方类判别式。**两组零点上的全部范数障碍消失，当且仅当**
\[
-\Delta(\alpha_{10})\in L_{10}^{\times2},
\qquad
-\Delta(\alpha_{50})\in L_{50}^{\times2}.
\]
理由是分支值次数至多二，故八次零点的纤维无分歧。每个拉回的一阶零点都要求其剩余域含 \(i\)，而二次纤维恰在判别式为负平方类时给出 \(L_a(i)\)。两条条件通过后，分解只留下一个有理常数范数门。任取一个避开零极点的有理特殊值即可检验该常数；若映射有有理点映到 \(s=0\) 或 \(\infty\)，则该门自动通过，因为两处 \(t+9=9\)。从抽象判别式出发时，还须检查覆盖圆锥曲线 \(u^2=\Delta(s)\) 有有理点。

这个判据可直接降阶。对 \(\Delta(s)=As^2+Bs+C\)，令 \(q=1/250\)、\(W=s+q/s=2Z/(H-1)\)。顶层共轭送 \(s\) 到 \(q/s\)，所以
\[
N_{L_a/K_a}(\Delta)
=(Aq-C)^2+qB^2+B(Aq+C)W+ACW^2.
\]
精确判平方则逐层使用以下规则：在 \(K(\sqrt d)\) 中，若 \(u+v\sqrt d\) 的 \(v\ne0\)，先在 \(K\) 中求 \(\rho^2=u^2-dv^2\)，再检查 \((u+\rho)/2\) 或 \((u-\rho)/2\) 是否为非零平方。若 \(v=0\)，检查 \(u\) 或 \(u/d\)。这在三层二次塔中递归到底即可，无需通用数域分解。

### 全局障碍及真范数正控

\(s\mapsto Z(s)\) 的度数是四。它只有三个分支值：\(\infty\) 和 \(Z^2=-1/250\) 的两个值；每个分支纤维均由两个重数为二的点组成。这可由 \(Z'=4H/D\) 和 \(H^2=1+250Z^2\) 直接核对。于是，任一降自 \(\mathbb Q(Z)\) 的平方类只要有分支落在这三个值之外，拉回后就至少有四个分支点，亏格至少为一。若分支全在这三个值中，Galois 对称和分支数为偶数只允许空集或两个共轭有限值。后一平方类为常数乘 \(1+250Z^2\)，拉回成为常数类，因为 \(1+250Z^2=H^2\)。这也无法给出具有有理参数的连通二次覆盖。对 \(H\) 坐标，三个全偶分支纤维是 \(H=1,-1,\infty\)，同一论证成立。 [Riemann–Hurwitz 公式](https://stacks.math.columbia.edu/tag/0C1B)

一个直接正控说明这个障碍确实会挡住**已经有范数恒等式**的下层构造。取
\[
\eta^2=1+\frac{100}{3}Z^2.
\]
它有有理点 \((Z,\eta)=(0,1)\)，并且
\[
(10Z^2+3)(50Z^2+3)
=N_{\mathbb Q(i)/\mathbb Q}\!\left[
\left(\frac3{10}+\frac35i\right)(\eta+3i)(\eta+i)
\right].
\]
但它的两个分支值满足 \(Z^2=-3/100\)，都不是 Pell 映射的分支值。拉回到 \(s\) 后出现八个不同分支点，亏格恰为三。这条真范数恒等式因此不能升成有理 Pell 二次下拉。


For the H-coordinate branch check, H−1=2000s²/D² and H+1=2(1+250s²)²/D², with the two D-roots giving the all-even fibre at infinity. The coefficients in the three tower extensions are pinned in `replay_tower.py`; run `python replay_tower.py A B C` to test the two root gates. Checking roots is not a rational parametrization or a proof for an actual Pell integer point.
