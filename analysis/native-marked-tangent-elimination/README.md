# Tangential lattice elimination for the native marked h1 repair

把原生 \(h_1\) 修复的切向格步长从 \(L\) 降到
\[
M=\frac{L}{6\cdot19427}=361932368792184.
\]
六个物理标记全部保留，\(h_1\) 的余量仍有实际整数两平方坐标，在 \(19427\) 处的估值恰为 \(2\)。新的无条件高度界是
\[
H<n<(1+0.51M)H.
\]
相较上一版的 \(1+L/2\)，超出 \(H\) 的上界系数缩小超过十万倍。这个界仍不足以保证 \(H<n\le2H\)，也没有处理第二个早标签 \(h_2\)。

### 格消元

设位移 \(w=(d,e)=2v\)，其中 \(v=(a,b)\) 本原。若归一化端点为 \(z\)，所需范数差为 \(D=(H-h_1)/G\)，则精确方程是
\[
v\cdot z=D/4-\|v\|^2.
\]
在坐标类 \(z\equiv z_*\pmod M\) 内，切向步长为 \(M(b,-a)\)。降低 \(M\) 用了三处独立的消元。

- **二进头。** 两坐标均被 \(4\) 整除时，模 \(8\) 的坐标已决定模 \(64\) 的范数，所以可从 \(16\) 降到 \(8\)。
- **三进头。** 选 \(v\equiv-z_*\pmod3\)，并让差方程给出 \(v\cdot(z-z_*)\equiv0\pmod{27}\)。写成 \(z-z_*=9k\)，便有 \(z_*\cdot k\equiv0\pmod3\)，因此范数增量 \(18z_*\cdot k+81\|k\|^2\) 被 \(27\) 整除。坐标只需冻结模 \(9\)。对于这种完全正交的分支，\(9\) 也是最小的通用三进步长：若 \(v\) 本原且 \(z\cdot v^\perp\equiv0\pmod{27}\)，则沿 \(z+jv^\perp\) 的范数增量模 \(27\) 为零，当且仅当 \(9\mid j\)。
- **惰性素数 \(p=19427\)。** 取位移满足 \(z_*+w\equiv0\pmod{p^2}\)，且 \(D+\|z_*\|^2\equiv0\pmod{p^2}\)。坐标条件 \(z\equiv z_*\pmod p\) 已保证早端点 \(z+w\) 的两坐标被 \(p\) 整除。精确直线还给出 \(v\cdot(z+w)\equiv0\pmod{p^2}\)。因此 \((z+w)/p\bmod p\) 落在 \(v\) 的一维核里，而切向一步沿该核移动一个非零向量。全体 \(p\) 个切向数字中，**恰有一个**使两坐标再被 \(p\) 整除。避开这个数字即可得到精确范数估值 \(2\)。

最后一条可迁移到任意惰性素数深度 \(r\)。若两坐标已被 \(p^r\) 整除，且切向步除以 \(p^r\) 后仍本原模 \(p\)，则至多一个切向数字会使两坐标同时升到 \(p^{r+1}\)。这样可以守住精确范数估值 \(2r\)，切向步长只需支付 \(p^r\)。本例的**位移**仍使用固定的模 \(p^2\) 同余，这个代价和切向步长分开计算。

令 \(\rho^2=d^2+e^2\)，选 \(d\) 在已验证的固定等差类中靠近 \(\sqrt{D/M}\)。原生幂差的大小保证 \(0.99D/M<\rho^2<1.01D/M\)。实数最优点最近的格点若恰为禁止数字，取较近的相邻格点，离实数最优点至多一个步长。故
\[
\|z\|^2
\le \frac{(D-\rho^2)^2}{4\rho^2}+\frac{M^2\rho^2}{4}
<0.51MD.
\]
这是原生闭式坐标的证明。下方有限对照完整运行坐标求解及反控，使用同余类内的较小差值。


## Replay

Run `python3 -I -S -B replay.py`. The controls exercise the full finite reconstruction and a complete tangent period. The native coordinates are defined symbolically. This does not show a target in the ordinary H<n≤2H range, or a second early norm.
