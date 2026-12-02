# Reduce rational native rotations to an everywhere locally soluble genus-one curve

**原生有理旋转的平方条件等价于一条固定的亏格一曲线有有理点。这条曲线在所有完备化上都有点。** 因此单个实处或 \(p\)-进处无法排除全部有理旋转。全局有理点和原系数盒内的有理点仍未判定。

### 固定曲线与精确像判据

固定原生的 \(x,u,v,z,w\)，令
\[
H=u+iz,\quad G_0=v+iw,\quad h_1=N(H),\quad h_2=N(G_0),\quad
A=4x^2-h_1-h_2,\quad \gamma=G_0\bar H.
\]
把上一轮构造中的 \(G\) 换成 \(\xi G_0\)，其中
\[
\xi=\frac{1-t^2+2it}{1+t^2},\qquad t\in\mathbb Q\cup\{\infty\}.
\]
这是整个有理单位圆。原构造对每个 \(\xi\) 仍给出两条完整的 \(Y\)-仿射范数恒等式，因为 \(N(\xi G_0)=h_2\) 且原推导只用该范数与高斯乘法。此时
\[
D(\xi)=A+2\Re(\xi\gamma).
\]

令 \(\Delta_0=A^2-4h_1h_2\)。平方条件恰好等价于
\[
\boxed{\ \mathcal C:\quad J^2=-s^4+2As^2-\Delta_0.\ }
\]
正向取 \(D(\xi)=s^2,\ J=2\Im(\xi\gamma)\)。反向直接重构
\[
\xi=\frac{s^2-A+iJ}{2\gamma}.
\]
原生 \(A>2\sqrt{h_1h_2}>0\)，所以四次式无重根，光滑射影模型亏格为一。还有一个等价的有理像判据：曲线
\[
\mathcal E:\quad V^2=X(X^2+2AX+\Delta_0)
\]
必须有一个 \(X\) 为**非零负有理平方**的点。映射是 \(X=-s^2,\ V=sJ\)，反向取平方根后令 \(J=V/s\)。

### 所有局部位置都有点

- **实处。** \(A>2|\gamma|\)，所以每个实圆取向都给 \(D>0\)。
- **\(p\equiv1\bmod4\)。** 在四次式取 \(s=p^{-1}\)。所需的 \((J/s^2)^2\) 等于 \(-1+2Ap^2-\Delta_0p^4\)，是模 \(p\) 的非零平方，故由 Hensel 提升。
- **\(p\equiv3\bmod4\)。** 由 \(u,z\) 互素及 \(v,w\) 互素，\(h_1h_2\) 模 \(p\) 非零。模 \(p\) 的圆 \(J^2+(d-A)^2=4h_1h_2\) 有 \(p+1\) 点，故至少读到 \((p+1)/2\) 个不同的 \(d\)。平方集也有 \((p+1)/2\) 个元素，二者必相交。若 \(p\nmid\Delta_0\)，得到的四次曲线点光滑。若 \(p\mid\Delta_0\)，改从 \(j^2+s^2=2A\) 的 \(p+1\) 个点中取 \(s\ne0\)，再令 \(J=sj\)。这同样给出光滑点，可提升。
- **\(p=2\)。** 原取向 \(\xi=1\) 给 \(D\equiv64\bmod512\)，故 \(v_2(D)=6\)，奇单位部分为 \(1\bmod8\)，是 \(\mathbb Q_2\) 平方。同一个取向在模 \(13\) 给 \(D\equiv8\)，是严格的非平方反控。

### 分母、系数盒和整值门

写 \(\xi=(m+in)/q\)，其中 \(q>0\) 且 \(\gcd(m,n,q)=1\)。标准构造用公共实尺度 \(q\) 清分母后，最大系数绝对值恰为 \(2q\)，由早行的 \(2qvx^2\) 项达到。因此该归一化满足原盒 \(2^{18981}\) 当且仅当 \(q\le2^{18980}\)。

还有一个必要的分母限制。若 \(p^e\Vert q\) 且 \(p\nmid h_1h_2\)，则 \(e\) 必为偶数。事实上，\(q\) 的素因子都为 \(1\bmod4\)。在相应的 \(p\)-进分裂中，\(\xi,\xi^{-1}\) 的赋值分别为 \(e,-e\)，而 \(\gamma,\bar\gamma\) 都是单位。因此 \(D=A+\xi\gamma+\xi^{-1}\bar\gamma\) 的赋值恰为 \(-e\)。

清分母只把 \(R\) 乘以 \(q^2\)。即使找到全局 \(D=s^2\)，清分母后仍须独立核验指定分母的 \(cT=\pm qvs\)、实际坐标整性、物理标记和高度。

以下标准库复验已运行，核对原生二进正控、模 \(13\) 反控及若干惯性素数上的光滑点判据。全素数结论来自上面的证明。



Replay: `python3 -I -S -B verify.py`. In the mod p discriminant-zero case, the circle with radius 2A ≠ 0 contains p+1 points and at most two have s=0; the chosen point is smooth. In the noncritical case, simultaneous vanishing of the two affine partials would force h1h2=0 or Δ0=0. Global points remain open.
