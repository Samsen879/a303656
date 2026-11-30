# Conditional weighted dispersion for the true growing-panel residual

Follows [#797](https://github.com/Samsen879/a303656/pull/797). The low-frequency estimate and compression retain the signed original kernel; the higher-frequency input (4) is explicitly conditional. No remaining full band comparison or new global bound is claimed.

**增长面板后的真实余项，可以化成有限个带原硬权的三角标签色散问题。** 这一步保留两端窗口、共享标签和原 \(\log p\) 权。它还给出一个严格反控：面板外的频率上，标签乘子不能一致变小，连第一个非零频率都可以有主阶大小。但该频率附近的**带权能量**可以无条件支付。我得到的是余下频段的充分色散条件，尚未证明该条件，\(\pi/2\) 上界未变。

## 窗口压缩与完整投影

沿用 #553 的有序标签及其重数、\(X=432Z\)、\(L=\log X\)、\(M=L^2/(\log3\log5)\)，以及切换带 \(X^{2/3}<p\le X^{3/4}\)。记原中心化模为固定 \(Q\)，增长面板为 \(R\)，其中 \(\log R=O(L^{1/3})\)。共同区间 \(I=(X/4,X/2]\) 右侧补零至长度 \(N=R\lceil |I|/R\rceil\)。下文 Fourier 变换不除以 \(N\)，Plancherel 带 \(1/N\)。 [#553 的真实窗口及归一化](https://github.com/Samsen879/a303656/pull/553/files)

先保留标签值至多 \(X/L^3\) 的部分。对每个较大标签相位 \(r=t\bmod432\)，令 \(f_r\) 为在共同 \(u\)-区间 \(I\)、对应活跃 \(u\bmod108\) 上的
\[
A_X(u)-P_Q^I A_X(u),\qquad
A_X(u)=b(u)\!\!\sum_{\substack{p\mid u,\ p\equiv1\ (4)\\ X^{2/3}<p\le X^{3/4}}}\frac{\log p}{L}.
\]
\(P_Q^I\) 按 \(I\) 内实际纤维中心化，之后才补零。令
\[
H_r(\nu)=2\sum_{\substack{s<t,\ t\bmod432=r\\s\equiv t\ (16)}}
       e\!\left(-\frac{\nu(t-s)}{4N}\right).
\tag{1}
\]
此处允许将等值标签按稳定顺序并入三角和，随后把这些项计入低阶误差。系数 \(2\) 恢复 #553 的两个有序副本。

在补齐区间上，真实核 \(K_I\) 与循环平移的压缩核满足
\[
K_I=\sum_r\sum_{s<t}^{(r)}2\,\tau_{(t-s)/4} f_r+E_X,
\qquad
\|E_X\|_2=o\!\left(\frac{\sqrt X\,M^2}{L^{3/4}}\right).
\tag{2}
\]
理由如下：

- 大标签、同轴标签对及等值标签对合计 \(O(L^3\log L)\) 项。每项的真实中心化范数为 \(O(\sqrt X/L^{1/4})\)，因为 \(0\le A_X\le b\)，且实际纤维投影是收缩。
- 其余标签的 \(u\) 和 \(w\) 两端各移动 \(O(X/L^3)\) 个位置。每对的边界范数成本为 \(O_Q(\sqrt{X/L^3+R})\)。在重叠内部，固定 \(Q\) 的实际纤维均值变化为 \(O_Q(L^{-3})\)。循环绕回也包含在边界成本中。
- 大标签处原来的负中心化权保留在第一项误差估计中，包括 \(u\le0\) 时的 \(-P_QA_X\)。

完整 \(P_R\) 去除的离散频率集合是
\[
\mathcal G_R=\{\nu\bmod N:N\mid R\nu\}.
\]
这是所有约分导子整除 \(R\) 的频率，包含常数频率。只扣精确导子 \(d\) 时，应只去除约分导子等于 \(d\) 的频率。两种扣除对应不同的余项。

## 一个足够的带权色散输入

在 (2) 的误差范围内，真正的有符号余项等于
\[
\frac{L}{2ZM^2N}
\sum_{\nu\notin\mathcal G_R}
\overline{\widehat b_I(\nu)}
\sum_r\widehat f_r(\nu)H_r(\nu)+o(1).
\tag{3}
\]
这里 \(\widehat b_I\) 取自实际两平方布尔指示和相同补零规则。误差用 \(\|b_I\|_2\ll\sqrt X/L^{1/4}\) 支付。

\(H_r\) 可以精确拆成矩形块。将每个模 \(16\) 标签组排序并递归平分，每对 \(s<t\) 在首次分开它们的节点只读一次。该节点的项是右半部相位 \(r\) 的指数和乘左半部指数和的共轭。只保留到 \(2^j\ge L^{1/2+\epsilon}\) 的深度即可：更深层总共至多 \(O(M^2/2^j+M)\) 对，用单项范数支付后仍是 (2) 的低阶。这个拆法保留真实排序及重数。

再令 \(\mu_r(\nu)=|\widehat f_r(\nu)|^2/\sum_\nu|\widehat f_r(\nu)|^2\)，零序列直接略去。一个明确、足够的色散输入是：对每个相位 \(r\)，存在固定 \(\eta>0\)，使
\[
\boxed{\displaystyle
\mu_r\!\left\{\nu\notin\mathcal G_R,\ |\nu|_N>L^{1/3},
       \ |H_r(\nu)|>\frac{M^2}{L^{1/2+\eta}}\right\}
=o(1/L).}
\tag{4}
\]
原因是 \(|H_r|\ll M^2\)、\(\|f_r\|_2^2\ll X/\sqrt L\)，且相位数有固定上限。将频谱按 (4) 的门槛拆开，便得
\[
\frac1N\sum_{\nu\notin\mathcal G_R,\ |\nu|_N>L^{1/3}}
  \left|\sum_r\widehat f_r(\nu)H_r(\nu)\right|^2
=o(XM^4/L^{3/2}),
\]
恰好足够令 (3) 为 \(o(1)\)。

**低频已经可以无条件支付。** 在固定 \(Q\) 的每条纤维上，商轴的前缀计数有共同线性首项，保留有限素数和 \(J_X\) 后误差为 \(O_Q(X/L^{3/2})\)。\(f_r\) 的精确纤维中心化消去线性项。分部求和给出 \(|\widehat f_r(\nu)|\ll_Q X(1+|\nu|_N)/L^{3/2}\)。因此 \(|\nu|_N\le L^{1/3}\) 的核平方能量为 \(O_Q(XM^4/L^2)\)。另一方面，\(\nu=1\) 在面板外，且 \(H_r(1)=H_r(0)+O(M^2/L^3)\)，因为保留的每个标签差都至多 \(X/L^3\)。至少一个相位有 \(H_r(0)\gg M^2\)。这排除了在面板外对 \(H_r\) 做无权一致小界的路线。 [Balog–Wooley，引理 2.1 的固定模误差](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf)

我没有证明 (4)。它要求的是原切换权的 Fourier 能量避开大标签乘子，强于单独估计任一轴。即使本子带余项由此归零，全带比较仍需其补集的可加预算，才能改动 #553 的总体常数。

## 精确复验

以下用一个实际切换素数检查三角块分解和完整面板的 Plancherel 账目。数组乘以纤维大小，故全程整数运算；对该素数的整个数组再乘 \(\log p/L\) 即恢复真实权。

```python
from collections import Counter
from fractions import Fraction as F
from math import isqrt

X,p,R = 442368,5881,756
assert X**2 < p**3 and p**4 <= X**3 and p%4 == 1
assert all(p%d for d in range(2,isqrt(p)+1))
lo,hi = X//4,X//2
N = (hi-lo+R-1)//R*R
labels = sorted(3**c+5**d for c in range(3,13,2)
                for d in range(1,13,2)
                if 3**c+5**d <= X//8 and (3**c+5**d)%16 == 0)
r = 368
direct = Counter()
for j,t in enumerate(labels):
    if t%432 == r:
        for s in labels[:j]:
            direct[(t-s)//4] += 2

def blocks(a):
    if len(a)<2:
        return Counter()
    m = len(a)//2
    left,right = a[:m],a[m:]
    out = blocks(left)+blocks(right)
    for t in right:
        if t%432 == r:
            for s in left:
                out[(t-s)//4] += 2
    return out

assert direct == blocks(labels)
fiber = [u for u in range(lo+1,hi+1) if u%108 == ((4-r)//4)%108]
def norm(n):
    return any(isqrt(n-x*x)**2 == n-x*x for x in range(isqrt(n)+1))
hits = {u for u in fiber if u%p == 0 and norm(u//p)}
kernel = Counter()
for h,m in direct.items():
    for u in fiber:
        kernel[(u+h-lo-1)%N] += m*(len(fiber)*(u in hits)-len(hits))

sums = Counter()
for w,z in kernel.items():
    sums[w%R] += z
copies = N//R
res = [copies*kernel[w]-sums[w%R] for w in range(N)]
assert all(sum(res[j::R]) == 0 for j in range(R))
energy = sum(z*z for z in res)
assert copies*sum(z*z for z in kernel.values()) == (
    sum(z*z for z in sums.values())+F(energy,copies))
print(len(labels),r,len(fiber),len(hits),sum(direct.values()),N,copies,energy)
```

```text
6 368 1024 1 12 111132 147 540098229552
```
