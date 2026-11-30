# Account for every mixed conductor in a growing Boolean projection panel

Scope: follows [#792](https://github.com/Samsen879/a303656/pull/792) and [#794](https://github.com/Samsen879/a303656/pull/794). This controls the Boolean projection budget uniformly on a growing panel, not the orthogonal true pairing or the #553 upper bound.

**可以在真实窗口上一次扣除一个增长面板的全部导子，不设交互阶数上限。** 取面板包含不整除原模 \(Q\)、且不超过 \((\log X)^{1/3}\) 的全部惯性素数。它覆盖了此前证明必须读入的小素数，以及由面板素数形成的所有平方自由混合导子。对这次扣除的真实 Boolean 投影配对，我得到一个严格为正、有限的极限预算，以及 \(O_Q(\log\log\log X/\log\log X)\) 的误差，保留原切换带的有限素数因子。这个预算可以直接记入原配对；正交余项仍待控制，\(\pi/2\) 上界未变。

## 增长面板与精确扣除

沿用 #553 的有序标签及重数，固定原中心化模 \(Q=108\prod_\ell\ell^{2r_\ell}\)。设 \(X=432Z\)、\(L=\log X\)、\(M_X=L^2/(\log3\log5)\)，保留 \(X^{2/3}<p\le X^{3/4}\) 的原 \(b(u)\log p/L\) 切换权。令 \(\mathcal K_X(w)\) 为上轮按完整实际窗口中心化后的目标核，\(w=(n-s)/4\)。 [#553 的原生标签和实际窗口](https://github.com/Samsen879/a303656/pull/553/files)

取
\[
Y=L^{1/3},\qquad
D=\prod_{\substack{7\le\ell\le Y\\\ell\equiv3\ (4)\\\ell\nmid Q}}\ell,
\qquad R=QD.
\]
在共同区间 \(I=(X/4,X/2]\) 截取 \(b,\mathcal K_X\)，记作 \(b_I,K_I\)，右侧补零至区间长度为 \(R\) 的倍数。令 \(P_R\) 按补齐区间的实际余类取平均。于是有限恒等式
\[
\langle b_I,K_I\rangle
=\langle P_R b_I,P_RK_I\rangle
+\langle(1-P_R)b_I,(1-P_R)K_I\rangle
\tag{1}
\]
一次扣除所有 \(d\mid R\) 的导子，包括旧模和新增面板相交的混合项。每个导子只出现一次。补位不新增标签或切换行。

\(I\) 外的原配对另记。对 \(t\le X/L^3\)，逐对只移动 \(O(X/L^3)\) 个端点位置。其余 \(O(L^3\log L)\) 对仍用原窗口，且 \(\sum|A-P_QA|\le2\sum A\ll X/\sqrt L\)。因此 \(I\) 外的配对在 \(L/(2ZM_X^2)\) 归一化下为 \(O(\log L/\sqrt L)\)。这里没有把 \(u\le0\) 的中心化负项删掉。

## 正预算与统一误差

令 \(C_Q(h)\) 为 \(Q\) 的惯性坐标上的两平方首项自相关，略去恒定的模 \(108\) 因子。对新增素数，精确局部因子为
\[
C_\ell(h)=1-\ell^{-2}+\ell^{-1}\mathbf1_{\ell\mid h}.
\]
设 \(C_\infty(h)\) 为对全部 \(\ell\ge7,\ \ell\equiv3\bmod4,\ \ell\nmid Q\) 的此类因子之积。平均 \(\mathbb E_{\rm sh}\) 始终使用同一组完整共享指数周期。定义
\[
\mathcal A_Q=\mathbb E_{\rm sh}\!\left[C_Q(h)(C_\infty(h)-1)\right],\qquad
J_X=\frac1L
\sum_{\substack{X^{2/3}<p\le X^{3/4}\\p\equiv1\ (4)}}
\frac{\log p}{p\sqrt{1-\log p/L}}.
\]
则
\[
\boxed{\displaystyle
\frac{L}{2ZM_X^2}\langle P_R b_I,P_RK_I\rangle
=\frac{K_{\rm LR}^{\,2}J_X}{9}\mathcal A_Q
+O_Q\!\left(\frac{\log\log(3L)}{\log(2L)}\right),
\qquad 0<\mathcal A_Q<\infty .}
\tag{2}
\]
这里 \(J_X\to 1/\sqrt3-1/2\)。

**窗口误差。** 对体量正常的标签对，在商轴分别计算两个实际端点。非单位惯性余类先精确除去所强制的平方因子。有效商长至少 \(X^{1/4-o(1)}\)，且 \(\log R=O_Q(L^{1/3})\)，故统一进程误差是 \(O_Q(L^{-2/15})\) 的相对误差。直接项在完整 \(R\) 坐标上给出 \(C_Q(h)\prod_{\ell\mid D}C_\ell(h)\)。减去的 \(P_QA\) 项在每条原 \(Q\) 纤维内平均新增坐标，给出 \(C_Q(h)\)。新增坐标成为完整周期时均值恰为 \(1\)，未满周期的计数误差为 \(X^{-1+o(1)}\)。两个非负主项的标签平均均有界，所以统一相对误差无需乘导子数。边缘标签和补零区间另按长度支付，均小于 (2) 所列误差。 [Balog–Wooley，引理 2.1 的统一进程计数](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf)

**共享标签误差。** 用下面的非负展开，可以避免对增长模 \(R\) 假设指数等分布：
\[
\prod_{\ell\mid D}C_\ell(h)
=\prod_{\ell\mid D}(1-\ell^{-2})
 \sum_{\substack{e\mid D\\e\mid h}}
 \prod_{\ell\mid e}\frac{\ell}{\ell^2-1}.
\tag{3}
\]
系数一致为 \(O(1/e)\)。对 \(e\le L^{1/2}\)，固定的 \(Q\) 坐标与模 \(e\) 合并后，完整指数周期为 \(O_Q(e)\)。真实指数盒的端点误差为 \(O_Q(e/L+\log L/L)\)，乘上 \(1/e\) 后可求和。

对 \(e>L^{1/2}\)，固定三个指数，第四个指数的命中比例为 \(O(1/\operatorname{ord}_e(9)+1/L)\)。平方自由 \(e\) 中，阶数至多 \(T\) 的一组满足 \(\sum 1/e\ll\log(2T)\)：其素因子来自 \(\prod_{j\le T}(9^j-1)\)，在 \(T^2\) 两侧分别用 Mertens 乘积及该乘积的对数界。再用 \(\operatorname{ord}_e(9)\gg\log e\) 按阶数分组，尾为 \(O(\log\log L/\log L)\)。其中 \(1/L\) 项先求和到 \(\exp((\log L)^2)\)，更远的实际除子用 Rankin 权支付。相同的阶数尾控制 (3) 中含有某个 \(\ell>Y\) 的项。前置 Euler 乘积的截断误差另为 \(O(1/Y)\)。[ #553 的共享指数除子尾](https://github.com/Samsen879/a303656/pull/553/files)

**正性。** 逐导子展开时，
\[
\prod_{\ell\mid D}C_\ell(h)-1
=\sum_{\substack{d\mid D\\d>1}}\frac{c_d(h)}{d^2}.
\]
\(C_Q(h)\) 的 Fourier 系数非负，因为它是自相关。它乘 \(c_d(h)\) 后再取共享标签差的平均，所得各项也是非负的 Fourier 能量。仅取旧模上的常数频率，已经留下上轮证明严格为正的本原 \(d\) 能量。因此面板预算随纳入的素数单调增长，且由 (3) 的尾界收敛。这个计算保留旧模与新增导子的共同标签，不将它们的碰撞概率相乘。

## 精确复验与剩余项

以下复验在原生窗口 \((s,t)=(32,368)\) 上使用两个嵌套面板。它直接读平方格布尔值，并逐素数核对投影与余项的分账。逐素数核对意味着可以恢复原 \(\log p/L\) 权。第二个面板的有限窗纤维只有一个位置，所以该样本的余项为零；这个有限现象不用于渐近估计。

```python
from collections import Counter
from fractions import Fraction as F
from math import isqrt, prod

X,s,t,a = 442368,32,368,4
u = [(n-t)//4 for n in range(X+a,2*X+1,432)]
Z,h,r = len(u),(t-s)//4,u[0]%108
lo,hi = X//4,X//2
b = bytearray(hi+1)
for x in range(isqrt(hi)+1):
    for y in range(x,isqrt(hi-x*x)+1):
        b[x*x+y*y] = 1

ledger = {}
for p in range(5,u[-1]+1,4):
    if not (X**2 < p**3 and p**4 <= X**3):
        continue
    if any(p%j==0 for j in range(2,isqrt(p)+1)):
        continue
    k = (u[0]-1)//p+1
    k += (r*pow(p,-1,108)-k)%108
    hit = [p*j+h for j in range(k,u[-1]//p+1,108) if b[j]]
    if hit:
        ledger[p] = hit

for primes in ((7,11),(7,11,19)):
    D = prod(primes)
    R = 108*D
    W = [v+h for v in u if lo<v+h<=hi]
    B = Counter(w%R for w in range(lo+1,hi+1) if b[w])
    copies = (hi-lo+R-1)//R
    base = sum(B[w%R] for w in W)
    projected,residual = {},{}
    for p,hit in ledger.items():
        inside = [w for w in hit if lo<w<=hi]
        count = Counter(w%R for w in inside)
        n = len(hit)
        direct = F(Z*sum(b[w] for w in inside)-n*sum(b[w] for w in W),Z)
        dot = Z*sum(v*B[j] for j,v in count.items())-n*base
        projected[p] = F(dot,copies*Z)
        residual[p] = sum(
            (int(w in inside)-F(n,Z))*(b[w]-F(B[w%R],copies))
            for w in W
        )
        assert projected[p]+residual[p] == direct
    p = min(projected)
    print(D,R,copies,len(ledger),p,projected[p],residual[p])
```

```text
77 8316 14 62 5881 3475/14336 2671/14336
1463 158004 1 62 5881 439/1024 0
```

真正尚待估计的是
\[
\frac{L}{2ZM_X^2}\,
\langle(1-P_R)b_I,(1-P_R)K_I\rangle.
\]
它仍使用同一个整数 \(w\) 上的真实 Boolean 值和原有符号核。式 (2) 控制了增长面板的完整投影账目；未读坐标、高次素数幂以及正交于面板的实际相关，都仍在这个余项中。
