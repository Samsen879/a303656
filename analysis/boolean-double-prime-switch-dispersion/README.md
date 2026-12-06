# An exact weighted double-switch reduction for the off-panel Boolean residual

Follows [#806](https://github.com/Samsen879/a303656/pull/806) and [#817](https://github.com/Samsen879/a303656/pull/817). The reduction keeps both hard windows, Boolean halves and actual prime weights. Its arbitrarily small endpoint cost is in the fixed-delta, then delta-to-zero order. Removing the diagonal and large gcd does not prove the low-gcd off-diagonal dispersion.

**可以把完整面板外的真实余项改写成一条双切换的有符号差值和。** 同一对原生标签下，用真实等式 \(qm-pk=h\) 的命中数减去同一目标余类内的面板平均。这个改写保留两个窗口端点、两轴 Boolean 权和原对数权。公共分裂素数以及大公共商因子的部分，两边都可用幂节省移除。剩下的是不同素数、低公因子区间的真实差值色散，目前没有得到所需的有符号上界。#553 的 \(\pi/2\) 上界未变。

## 先修正补零恒等式

你指出得对。设 \(m\) 是 \(I\) 内旧 \(Q\)-纤维均值的周期延拓，\(J\) 是补位区间。先在 \(I\) 中心化再补零得到 \(f_I=A_I-m\mathbf1_I\)。由于 \(Q\mid R\)，在补齐空间上有
\[
(1-P_R)f_I=(1-P_R)A_I+(1-P_R)(m\mathbf1_J).
\]
上轮的式 (2) 对在补齐空间上直接作 \(1-P_Q\) 的版本精确。对实际 \(f_I\)，与 \(b_I\) 配对的额外项至多 \(|J|\|m\|_\infty=O_Q(R/\sqrt L)\)，在所用尺度上可忽略。频谱质量的结论也只针对未乘标签乘子的两条轴。

## 物理窗中的双切换

沿用 #553 的真实有序标签及其重数。每对把较大的值记为 \(t\)，较小的记为 \(s\)，令 \(h=(t-s)/4>0\)。设 \(X=432Z,\ L=\log X,\ M=L^2/(\log3\log5)\)，共同目标窗为 \(I=(X/4,X/2]\)，补齐长度 \(N\) 是完整增长模 \(R\) 的倍数，\(T=N/R\)。源仍读**原活跃窗**
\[
u=pk>0,\qquad (X-t)/4<u\le(2X-t)/4,\qquad u\equiv r_{s,t}\pmod{108},
\qquad u+h\in I.
\]
源素数 \(p\equiv1\bmod4\) 仍取 \(X^{2/3}<p\le X^{3/4}\)。固定 \(0<\delta\le1/4\)，目标素数 \(q\equiv1\bmod4\) 取 \(X^\delta<q\le X^{1-\delta}\)，目标商要求 \(m\ge1,\ qm\in I\)。[ #553 的真实活跃窗与标签规范](https://github.com/Samsen879/a303656/pull/553/files)

在这些范围内定义
\[
D_{\delta,X}=
\frac{L}{2ZM^2}
\sum_{s,t,p,k,q,m}
 b(k)b(m)\frac{\log p}{L}\frac{\log q}{L}
 \left[
 \mathbf1_{qm-pk=h}
 -
 \frac1T\mathbf1_{qm-pk\equiv h\ (R)}
 \right].
\tag{1}
\]
则完整面板外的真实余项满足
\[
\boxed{\displaystyle
\mathcal R_X=D_{\delta,X}+O(\sqrt\delta)+o_\delta(1).
}
\tag{2}
\]
先固定 \(\delta\) 取 \(X\to\infty\)。已证明为 \(o(1)\) 的选定频带可以从 \(\mathcal R_X\) 扣去，(2) 仍适用于剩余部分。

有三个接口需要分开核对。

- **旧 \(Q\) 中心化。** 对正常标签 \(t\le X/L^3\)，旧均值延拓为 \(Q\)-周期函数后被 \(1-P_R\) 消去。它与真实截断的差只有 \(O(X/L^3+R)\) 个边界位置。其余 \(O(L^3\log L)\) 对用完整原窗的 \(\ell^1\) 源界 \(O(X/\sqrt L)\) 支付。此处包括 \(u\le0\) 行的负中心化项。
- **真实命中侧。** 在目标轴使用 \(b(w)\log w=\sum_{d\mid w}\Lambda_b(d)b(w/d)\)，保留中段分裂素数项。之前的小素数、素数幂和大素数尾估计也适用于 \(b(w)b(w-h)\)。模惯性素数的两根分离条件仍是相应素数不整除系数与 \(h\)；只计正余量。大素数切换用素性加仿射两平方的 \(3/2\) 维上界，商的调和权给出 \(O(\sqrt\delta)\) 的归一化成本。 [Nowak 的素数幂筛](https://arxiv.org/pdf/math/0410010) [#553 的共享差值除子尾](https://github.com/Samsen879/a303656/pull/553/files)
- **面板平均侧。** 同一目标切换在每个模 \(R\) 纤维上由统一进程计数给出。其首项相对原 \(b\) 的比例趋于 \(\sqrt{1-\delta}-\sqrt\delta\)。所有目标商的两个端点均保留；移去强制的非单位因子后，商长仍为 \(X^{\delta-o(1)}\)。源配这个纤维首项的归一化总质量有界，由完整局部预算的共享除子平均控制。因此被截去的面板平均也只付 \(O(\sqrt\delta)+o_\delta(1)\)。纤维分母是补齐后的实际 \(T\)，而目标和只读 \(qm\in I\)。 [Balog–Wooley，统一进程计数](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf)

## 两类可严格移除的项

以下界在 (1) 的括号**两边分别**成立，无需假设它们相消。逐标签对计算，最后再按原标签重数求和。

1. **\(p=q\)。** 等式侧强制 \(p\mid h\)。由于 \(p>X^{2/3}\)，这样的素数只有 \(O(1)\) 个，每个只读 \(O(X/p)\) 个位置。面板侧对每条源行固定 \(p\)，有 \(p\nmid R\)，对应纤维里 \(p\mid qm\) 的比例至多 \(1/p+O(R/X)\)。源总权至多 \(X\)，故两边逐对均为 \(O(X^{1/3}+R)\)。
2. **\((k,m)>X^\eta\)，固定 \(0<\eta<1/4\)。** 等式侧令 \(g=(k,m)\)，则 \(g\mid h\) 且 \(g\mid u\)，其总权至多 \(\sum_{g\mid h,\ g>X^\eta}O(X/g)=X^{1-\eta+o(1)}\)。面板侧固定源商 \(k\)，枚举 \(g\mid k,\ g>X^\eta\)。在目标纤维里，\(g\mid m\) 蕴含 \(g\mid qm\)，其占比至多 \(\gcd(g,R)/g+O(R/X)\)。对每个目标整数，全部保留的 \(\log q/L\) 权之和至多 \(1\)。用 \(R=X^{o(1)}\) 和除子数界，仍得 \(X^{1-\eta+o(1)}\)。对正常标签，\(k\gg X^{1/4}\)，所以 \(k=m\) 也包含在这项里。

剩余条件可以精确写为：在 \(p\ne q,\ (k,m)\le X^\eta\) 上，估计 (1) 中的**同权、同窗**差值。特别地，不能在面板侧沿用等式侧的 \(g\mid h\)；同余只强制 \(\gcd(g,R)\mid h\)。这正是下一步双线性色散必须保留的区别。

## 原生复验

取 \((s,t)=(32,368)\)、\(X=442368\)、\(R=432\)。下面用真实平方格在两条原窗中计数，并显示两个相反符号的 \((p,q)\) 项。末列是乘 \(T\) 后的差值。恢复实际权时乘 \((\log p/L)(\log q/L)/T\)。

```python
from math import isqrt

X,s,t,R = 442368,32,368,432
lo,hi = X//4,X//2
T = (hi-lo)//R
assert T*R == hi-lo
h = (t-s)//4
b = bytearray(hi+1)
for x in range(isqrt(hi)+1):
    for y in range(x,isqrt(hi-x*x)+1):
        b[x*x+y*y] = 1

for p,q in ((9929,53),(8741,29)):
    assert p%4 == q%4 == 1
    assert all(a%d for a in (p,q) for d in range(2,isqrt(a)+1))
    assert X**2 < p**3 and p**4 <= X**3
    assert X < q**4 <= X**3

    W = []
    for n in range(X+4,2*X+1,432):
        u,w = (n-t)//4,(n-s)//4
        if u>0 and lo<w<=hi and u%p==0 and b[u//p]:
            W.append(w)
    assert all((w-h)%p==0 for w in W)
    mset = [m for m in range(lo//q+1,hi//q+1) if b[m]]
    hit = sum(q*m == w for w in W for m in mset)
    crt = sum((q*m-w)%R == 0 for w in W for m in mset)
    print(p,q,W,hit,crt,T*hit-crt)
```

```text
9929 53 [129161] 1 4 252
8741 29 [113717] 0 4 -4
```

双切换把待证部分落实到一条真实 CRT 色散式，并严格删去了两类对角。低公因子的有符号差值仍未控制。
