# Why full-panel prefix data alone cannot control farther-grid frequencies

This is a rearrangement countercontrol following [#808](https://github.com/Samsen879/a303656/pull/808). It preserves the finite fiber weights and prefix-error budgets, but not the actual arithmetic positions or sharing across labels. It is not a counterexample to actual Boolean cancellation, and the far-grid arithmetic remains open.

**前缀能量法的 \(H^2\) 损失在面板外可以达到。** 即使保留两条真实轴在每个完整 \(R\)-纤维内的全部权值、原有正支撑的低模限制，以及每个固定模的通常前缀精度，纤维内仍可形成一个移动频率，使两轴 Fourier 系数的乘积达到 \(X^2H^2L^{-1-4/15}\)。这给出前缀信息本身的严格限制。构造保留原 \(\log p/L\) 权值，但置换了它们的整数地址，因此它不构成真实 Boolean 余项的反例，#553 的 \(\pi/2\) 上界未变。

## 可达到的面板外尺度

保留上一轮完整素数幂面板 \(R=\operatorname{lcm}(Q,\operatorname{lcm}(1,\ldots,\lfloor L^{1/3}\rfloor)^2)\)，其中 \(Q\) 固定，\(L=\log X\)。共同区间仍为 \(I=(X/4,X/2]\)，补齐长度 \(N\) 是 \(R\) 的倍数，\(T=N/R\)。以区间起点为索引零，完整面板的网格为 \(kT\)。设
\[
\varepsilon=L^{-2/15},\qquad
2L^{1/8}\le j\le L^{2/15},\qquad
\nu=\frac{N}{\ell}+j,
\]
其中 \(\ell\le L^{1/3}\) 取一枚趋于无穷的分裂素数。于是 \(\ell\mid R\)，且 \(\nu\) 离完整网格恰为 \(j\)，全程在已支付频带之外。

取实际目标轴 \(b(w)\mathbf1_{w\equiv1\ (4),\,w\equiv2\ (3)}\)，以及某个固定活跃相位的实际源轴 \(A_r(u)\)。后者在原 \(X^{2/3}<p\le X^{3/4}\) 带每个位置至多有一个素数权，非零值在 \([2/3,3/4]\)。存在这两条轴的纤维内置换 \(g_b,g_A\)，均保留原窗口的零补位，满足
\[
|\widehat g_b(\nu)|,\ |\widehat g_A(\nu)|
\gg_Q \frac X{\sqrt L}\,j\varepsilon.
\tag{1}
\]
置换后的前缀仍满足上一轮用到的统一界
\[
O_Q\!\left(\frac{X}{R\sqrt L}\,\varepsilon(1+\beta_R(v))\right)
\]
于每个 \(R\)-纤维 \(v\)。对源轴也可先做原 \(Q\) 中心化再读 (1)，因为旧 \(Q\)-均值未变，其周期部分在 \(\nu\) 处严格为零，补位差可直接支付。 [#553 的实际窗口和原标签规范](https://github.com/Samsen879/a303656/pull/553/files)

**构造。** 在每条纤维内，设实际总权为 \(m_v\)，真实长度为 \(T_v=T+O(1)\)。设 \(d_v\) 为相应轴的固定模首项密度。对目标轴它是 \(K_{\rm LR}\beta_R(v)/\sqrt L\) 乘活跃掩码；源轴还有原有限素数和 \(J_X\)。上一轮的统一进程估计给出 \(m_v/T_v=d_v(1+O_Q(\varepsilon))\)；首项为零的纤维不需放置任何权值。令 \(\alpha=j\varepsilon/8\)，按下面的累计目标分配原权值：
\[
F_v(n)=\frac{m_v n}{T_v}
+\alpha d_v\sum_{0\le i<n}
 \cos\!\left(2\pi\left(\frac{v}{\ell}+\frac{ji}{T_v}\right)\right).
\]
余弦在整条纤维上和为零。把原正权值排成任意顺序，在 \(F_v\) 越过它们的累计和时放入对应权值。对于充分大的 \(X\)，每一步增量小于 \(2/3\)，所以每个位置至多放一个权值。累计舍入误差至多 \(1\)，终点恰为 \(m_v\)。这同时适用于目标的 \(0/1\) 值和源的原始对数权值。余弦前缀为 \(O(T_v/j)\)，故附加前缀成本为 \(O(\varepsilon d_vT_v+1)\)。[Balog–Wooley，引理 2.1 的进程首项和误差](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf)

在 \(\nu\) 处，余弦的同向分量贡献 \(\frac{\alpha}{2}\sum_v T_vd_v\) 至相对 \(o(1)\)。反向分量按纤维整周期相消。纤维起点相位的差异是 \(O(j/T)\)，累计舍入通过分部求和只付 \(O(R(1+j))\)。真实长度 \(T_v\) 与补齐长度 \(T\) 的差也在同一误差预算内。由于 \(\sum_vT_vd_v\asymp X/\sqrt L\)，得 (1)。

这个构造还保留每个**固定模**的通常前缀精度。固定模最终整除 \(R\)，且与移动的 \(\ell\) 互素。\(d_v\) 在新增分裂素数坐标上恒定，故在每条固定模纤维内，\(\exp(2\pi i v/\ell)\) 的调制严格平均为零。不同纤维终点以及舍入只付 \(O(R(1+j))=X^{o(1)}\)。没有调制的线性基线由该固定模下的实际窗总权确定。

因此，在仅给定这些前缀和边际数据时，单频配对已可达到
\[
\bigl|\overline{\widehat g_b(\nu)}\,\widehat g_A(\nu)\bigr|
\gg_Q \frac{X^2}{L}\,j^2L^{-4/15},
\]
与上一轮双轴前缀能量界的 \(j^2\) 依赖一致，至多差其 Euler 对数因子。取 \(j\asymp L^{2/15}\)，这个乘积达到 \(X^2/L\)。要在这条更远频带继续节省，需用到真实质因子地址、共享标签乘子或两轴之间的有符号关系。这里没有证明真实标签乘子在所选移动载频处很大，也没有重新计入任何已投影导子。

## 精确有限对照

以下对真实目标布尔轴做一个有理方波版本的置换，核对每条面板纤维的计数严格相同，同时显示网格外 Fourier 多项式已经改变。有限域值用于检验多项式差异，解析幅度下界来自上面的余弦构造。

```python
from math import isqrt

X,R,T,j = 442368,432,256,8
lo,hi = X//4,X//2
N = hi-lo
assert N == R*T
b = bytearray(hi+1)
for x in range(isqrt(hi)+1):
    for y in range(x,isqrt(hi-x*x)+1):
        b[x*x+y*y] = 1

raw = [int(b[w] and w%4==1 and w%3==2) for w in range(lo+1,hi+1)]
new = [0]*N
peak = 0
for v in range(R):
    m = sum(raw[v::R])
    F, prev = 0,0
    for k in range(T):
        sign = 1 if (2*j*k//T+v)%2 == 0 else -1
        F += m*(4+sign)
        z = F//(4*T)
        new[v+k*R] = z-prev
        assert new[v+k*R] in (0,1)
        peak = max(peak,abs(z*T-m*(k+1)))
        prev = z
    assert prev == m and sum(new[v::R]) == m

P,root = 331777,125
assert all(P%d for d in range(2,isqrt(P)+1))
assert pow(root,N,P)==1 and pow(root,N//2,P)!=1 and pow(root,N//3,P)!=1
nu = (R//2)*T+j
z = pow(root,-nu,P)
def evaluate(a):
    value = 0
    for c in reversed(a):
        value = (value*z+c)%P
    return value

print(N,R,T,j,sum(raw),sum(new),peak,T)
print(nu,evaluate(raw),evaluate(new))
```

```text
110592 432 256 8 5241 5241 592 256
55304 328313 52824
```
