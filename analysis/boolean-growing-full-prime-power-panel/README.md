# A growing prime-power panel pays the full local Boolean budget

Follows the squarefree-panel obstruction in [#802](https://github.com/Samsen879/a303656/pull/802). The full panel removes every fixed conductor eventually and its original Boolean projected budget is uniform. The actual signed orthogonal residual remains open; a condition that now has more coordinates is not thereby proved.

**有一个可证明的增长素数幂面板。** 取 \(Y=(\log X)^{1/3}\)，把原中心化模 \(Q\) 扩成
\[
R=\operatorname{lcm}\!\left(Q,\operatorname{lcm}(1,\ldots,\lfloor Y\rfloor)^2\right).
\]
则 \(\log R=O_Q(Y)\)，每个 \(d\le Y\) 都整除 \(R\)，而且每个固定素数的精度最终任意高。它消除了 \(2107\) 所揭示的固定混合导子障碍。对原切换带，能统一算出完整面板的真实 Boolean 投影预算，其极限恰为 #553 的局部常数乘切换带系数。**这项修复没有估计投影后的有符号余项，\(\pi/2\) 上界未变。**

## 1. 素数幂预算

对惯性素数 \(\ell\ge7\)，两平方的局部首项是 \((1+\ell^{-1})\mathbf1_{v_\ell\ {\rm 偶}}\) 在有限模上的条件均值。它在精确导子 \(\ell^j\) 的每个本原频率上的 Fourier 系数为 \((-1)^j/\ell^j\)。这由展开成 \(\mathbf1_{\ell^i\mid u}\) 的交替和直接得到。因此深度 \(a\ge1\) 的首项自相关既有导子展开，也有非负除子展开：
\[
\begin{aligned}
C_{\ell,a}(h)
 &=1+\sum_{j=1}^{a}\frac{c_{\ell^j}(h)}{\ell^{2j}}\\
 &=(1-\ell^{-2})\sum_{j=0}^{a-1}\frac{\mathbf1_{\ell^j\mid h}}{\ell^j}
   +\frac{\mathbf1_{\ell^a\mid h}}{\ell^a}.
\end{aligned}
\tag{1}
\]
其中 \(c_{\ell^j}\) 是 Ramanujan 和。端点系数 \(\ell^{-a}\) 不能提前换成无限深度系数 \((1-\ell^{-2})\ell^{-a}\)。

令 \(C_R=\prod_{\ell\ge7,\ \ell\equiv3(4)} C_{\ell,v_\ell(R)}\)，规定 \(C_{\ell,0}=1\)。新增的分裂素数坐标没有首项代价，因为 \(b(pu)=b(u)\)。原活跃进程的 \(u,w\) 都是模 \(3\) 的单位、模 \(4\) 的 \(1\) 类，细化这两处也不改变活跃首项因子 \(8/3\)。[Balog–Wooley，引理 2.1](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf) [#553 的活跃进程](https://github.com/Samsen879/a303656/pull/553/files)

对完整共享标签差 \(h\) 取平均，每个导子项都是非负能量。具体地，若 \(R_{\rm in}\) 是 \(R\) 的惯性 \(\ell\ge7\) 部分，则
\[
\mathbb E_{\rm sh} C_R(h)=
\sum_{d\mid R_{\rm in}}\frac{E_d}{d^2},
\qquad
E_d=\sum_{(j,d)=1}|\widehat\nu_d(j)|^2 .
\tag{2}
\]
\(\nu_d\) 使用两条幂序列各自的完整模 \(d\) 周期，共享指数没有按素数拆开。式 (2) 因而给出单调的面板预算，也涵盖 \(7^2\cdot43\) 一类混合导子。它是**完整活跃进程的投影预算**。若只在未限制活跃余类的目标轴扣一个精确导子，应使用相应的单导子配对系数，不能再把它加进 (2)。

## 2. 真实窗口上的定量结论

沿用 #553 的有序标签对、\(X=432Z,\ L=\log X,\ M=L^2/(\log3\log5)\)。保留字面活跃窗口和 \(X^{2/3}<p\le X^{3/4}\) 的原 \(b(u/p)\log p/L\) 权。令 \(K_I\) 是原 \(Q\) 中心化目标核在 \(I=(X/4,X/2]\) 上的限制。按同一规则将 \(K_I,b_I\) 补零至 \(R\) 的倍数，在这条实际区间上作完整投影 \(P_R\)。定义
\[
J_X=\frac1L\sum_{\substack{X^{2/3}<p\le X^{3/4}\\p\equiv1\ (4)}}
 \frac{\log p}{p\sqrt{1-\log p/L}},
\qquad
I_Q=\frac{K_{\rm LR}^2}{9}\mathbb E_{\rm sh}C_Q(h).
\]
则固定 \(Q\) 时，
\[
\boxed{\displaystyle
\frac{L}{2ZM^2}\langle P_R b_I,P_R K_I\rangle
=J_X\left(\frac{\mathcal H}{16}-I_Q\right)
+O_Q\!\left(\frac{\log\log(3L)}{\log(2L)}\right).}
\tag{3}
\]
这里保留了有限 \(X\) 的 \(J_X\)。它的极限为 \(1/\sqrt3-1/2\)。\(\mathcal H\) 是 #553 的共享标签常数。 [#553 的投影归一化与共享除子尾](https://github.com/Samsen879/a303656/pull/553/files)

证明中有三个需要分别控制的误差。

- **两个窗口端点。** 对较大标签 \(t\le X/L^3\)，在原商窗两个前缀分别计数。非单位类先除以强制的惯性平方或分裂素因子，缩放因子至多 \(R\)。有效商长仍为 \(X^{1/4-o(1)}\)，统一进程相对误差为 \(O_Q(L^{-2/15})\)。直接项给出 \(C_R(h)\)。旧 \(P_QA\) 项在原纤维内平均 \(\beta_R\)，得到 \(\beta_Q\)，故扣掉 \(C_Q(h)\)。两个非负首项的标签平均均有界，无需逐导子累加进程误差。较大标签超过 \(X/L^3\) 的 \(O(L^3\log L)\) 对按原窗支付，使用 \(\sum|A-P_QA|\le2\sum A\ll X/\sqrt L\)。这也保留了 \(u\le0\) 行的负中心化项。
- **增长模下的共享标签平均。** 把 (1) 相乘，除去前置 Euler 因子后，每个 \(e\mid h\) 的系数一致为 \(O(1/e)\)，包括非平方自由 \(e\)。对 \(e\le L^{1/2}\)，完整指数周期为 \(O(e)\)，真实指数盒端点误差求和为低阶。对较大的 \(e\)，先用命中比例 \(O(1/\operatorname{ord}_e(9)+1/L)\)。阶数至多 \(T\) 的一组，即使允许素数幂，也有 \(\sum 1/e\ll\log(2T)\)：其素因子来自 \(\prod_{j\le T}(9^j-1)\)，Euler 乘积可以直接包含全部幂。结合 \(\operatorname{ord}_e(9)\gg\log e\)，得到阶数尾 \(O(\log\log L/\log L)\)。\(1/L\) 项先求和至 \(\exp((\log L)^2)\)，再对更远的实际除子用 Rankin 权。
- **面板外局部预算。** 对 \(e\le Y\)，每个素数幂指数都严格低于面板的终止指数，故 (1) 的终止系数不影响它。这些项与无限深度展开一致，差别只有前置 Euler 乘积的 \(O(1/Y)\) 尾。其余除子用同一个阶数尾支付。最后
  \[
  C_\infty(h)=
  \prod_{\ell\ge7,\ \ell\equiv3(4)}(1-\ell^{-2})
       \sum_{j=0}^{v_\ell(h)}\ell^{-j}.
  \]
  因此 \((K_{\rm LR}^2/9)\mathbb E_{\rm sh}C_\infty=\mathcal H/16\)。常数中的 \(1/9\) 来自标签比例 \(1/32\)、活跃窗比例 \(1/2\) 以及两轴的 \((8/3)^2\)。[Balog–Wooley 的统一进程误差](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf) [#553 的完整局部投影与常数](https://github.com/Samsen879/a303656/pull/553/files)

设 \(S_X\) 为原切换子带的真实 Boolean 对和，使用 #553 归一化。把原 \(Q\) 预算加回 (3)，得到
\[
S_X=J_X\frac{\mathcal H}{16}
+\frac{L}{2ZM^2}\langle(1-P_R)b_I,(1-P_R)K_I\rangle
+O_Q\!\left(\frac{\log\log(3L)}{\log(2L)}\right).
\]
这是必要修复后的精确目标。它解决了固定遗漏导子及增长投影的预算，仍需对这里的真实有符号配对作估计。

## 精确复验

下面核对不同精度下的局部公式、增长面板覆盖，以及一个原生实际窗内逐素数的投影分账。最后两行的每项再乘 \(\log p/L\) 就恢复原权；恒等式对窗内全部 62 个相关素数逐一检查。

```python
from collections import Counter
from fractions import Fraction as F
from math import isqrt, lcm

def beta(p,a,u):
    u %= p**a
    if not u:
        return F(1)
    j = 0
    while u%p == 0:
        u //= p
        j += 1
    return F(p+1,p) if j%2 == 0 else F(0)

checks = 0
for p in (7,11,19):
    for a in (2,4):
        m = p**a
        v = [beta(p,a,u) for u in range(m)]
        for h in (1,p,p*p,p**(a-1),0):
            direct = sum(v[u]*v[(u+h)%m] for u in range(m))/m
            spectral = 1+sum(
                F(p**j*(h%p**j==0)-p**(j-1)*(h%p**(j-1)==0),p**(2*j))
                for j in range(1,a+1))
            divisors = (1-F(1,p*p))*sum(
                F(int(h%p**j==0),p**j) for j in range(a))
            divisors += F(int(h%m==0),m)
            assert direct == spectral == divisors
            checks += 1
print("local checks",checks)

for Y in (20,50,200):
    R = lcm(108,lcm(*range(1,Y+1))**2)
    assert all(R%d == 0 for d in range(1,Y+1))
    print("panel",Y,R.bit_length(),R%2107==0)

X,s,t,a = 442368,32,368,4
lo,hi = X//4,X//2
u = [(n-t)//4 for n in range(X+a,2*X+1,432)]
Z,h,r = len(u),(t-s)//4,u[0]%108
b = bytearray(hi+1)
for x in range(isqrt(hi)+1):
    for y in range(x,isqrt(hi-x*x)+1):
        b[x*x+y*y] = 1

ledger = {}
for p in range(5,u[-1]+1,4):
    if not (X**2<p**3 and p**4<=X**3):
        continue
    if any(p%j==0 for j in range(2,isqrt(p)+1)):
        continue
    k = (u[0]-1)//p+1
    k += (r*pow(p,-1,108)-k)%108
    hits = [p*j+h for j in range(k,u[-1]//p+1,108) if b[j]]
    if hits:
        ledger[p] = hits

for D in (7*11,49*11):
    R = 108*D
    W = [v+h for v in u if lo<v+h<=hi]
    B = Counter(w%R for w in range(lo+1,hi+1) if b[w])
    copies = (hi-lo+R-1)//R
    answers = {}
    for p,hits in ledger.items():
        inside = set(w for w in hits if lo<w<=hi)
        kernel = {w:int(w in inside)-F(len(hits),Z) for w in W}
        buckets = Counter()
        for w,v in kernel.items():
            buckets[w%R] += v
        projected = sum(F(B[j],copies)*v for j,v in buckets.items())
        residual = sum(v*(b[w]-F(B[w%R],copies)) for w,v in kernel.items())
        assert projected+residual == sum(b[w]*v for w,v in kernel.items())
        answers[p] = projected,residual
    p = min(answers)
    print(D,R,copies,len(ledger),p,*answers[p])
```

```text
local checks 30
panel 20 56 False
panel 50 143 True
panel 200 595 True
77 8316 14 62 5881 3475/14336 2671/14336
539 58212 2 62 5881 227/512 -15/1024
```
