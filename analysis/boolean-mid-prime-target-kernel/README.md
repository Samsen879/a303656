# Separate one-axis information from the coupled Boolean target kernel

Scope: follow-up to [#780](https://github.com/Samsen879/a303656/pull/780) and [#784](https://github.com/Samsen879/a303656/pull/784). Fibers for this note retain the full active n-window, even when u≤0. Define b(w)=0 for w<0 and A(u)=0 for u≤0. The full window gives each fixed-Q occupied fiber ≍_Q X rows; only the prime switch is clipped to positive u. Rearrangements do not preserve the shared Boolean function across different label pairs.

**在 \(X^{2/3}<p\le X^{3/4}\) 的真实切换带，单轴范数法差一个 \(L^{-1/2}\) 因子。** 我算出了两条中心化轴的二阶首项，并用实际窗口里的纤维重排证明：即使保留每个标签对、每个固定 CRT 余类内的全部单轴数据，所需的相关节省仍推不出来。把所有标签合并成同一个目标核后，可以进一步严格删去共享任一标签的交叉项。剩余部分需要两端标签同时变化的估计。这里没有改变 #553 的 \(\pi/2\) 上界。

## 1. 真实窗上的双线性量

取 \(X=432Z,\ L=\log X,\ M_X=L^2/(\log3\log5)\)。沿用 #553 的有序标签及其重数，将每对中较大的值记为 \(t\)，较小的记为 \(s\)，令 \(u=(n-t)/4,\ h=(t-s)/4\)。只在该对的实际活跃进程上求和，包括裁短窗的真实端点。定义
\[
A(u)=b(u)\!\!\sum_{\substack{p\mid u,\ p\equiv1\ (4)\\X^{2/3}<p\le X^{3/4}}}
               \frac{\log p}{L},\qquad B(u)=b(u+h).
\]
在 \(u\le0\) 令 \(A=0\)。这里 \(b\) 是真实两平方布尔指示。由于 \(u\le X/2\)，和中至多有一个素数。记 \(\langle\cdot\rangle\) 为对所有实际标签和窗口行求和后除以 \(2ZM_X^2\)。固定 \(Q=108\prod_\ell\ell^{2r_\ell}\)，令 \(P\) 按**标签对和实际 \(u\bmod Q\) 纤维**取平均，置 \(A^\perp=A-PA,\ B^\perp=B-PB\)。 [#553 的实际进程、标签计数和归一化](https://github.com/Samsen879/a303656/pull/553/files)

正交分解给出
\[
L\langle AB\rangle
 =J_1 I_Q+L\langle A^\perp B^\perp\rangle+o(1),\qquad
J_j=\frac12\int_{2/3}^{3/4}\frac{v^{j-1}}{\sqrt{1-v}}\,dv .
\tag{1}
\]
\(I_Q\) 是 #553 的固定模投影常数，\(J_1=1/\sqrt3-1/2\)。同一计算还给出
\[
\sqrt L\,\langle (A^\perp)^2\rangle\longrightarrow
\frac{K_{\rm LR}}{24}J_2,\qquad
\sqrt L\,\langle (B^\perp)^2\rangle\longrightarrow
\frac{K_{\rm LR}}{24}.
\tag{2}
\]

证明只用单轴计数。对 \(A^j,\ j=1,2\)，唯一素数允许把 \((\log p/L)^j\) 留在原商窗中，再对商 \(k\) 使用固定模两平方首项。分部求和给出 \(J_j\)。同理，\(A>0\) 的支持计数对应 \(J_0\)。\(B^2=B\)，故第二轴直接用一阶计数。对 \(t\le X/L^3\) 的标签对，两个实际端点均在大尺度，逐纤维给出这些首项。其余 \(O(L^3\log L)\) 对仍在原窗计数，用同一固定模上界，贡献为低阶。每条纤维的 \(PA,PB\) 均为 \(O_Q(L^{-1/2})\)。总体常数 \(K_{\rm LR}/24\) 来自标签对比例 \(1/32\)、活跃窗比例 \(1/2\) 和模 \(108\) 首项因子 \(8/3\)。[Balog–Wooley，引理 2.1 和素数分部求和](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf) [#553 的固定模常数](https://github.com/Samsen879/a303656/pull/553/files)

因此单靠 (2) 和 Cauchy–Schwarz，\(\langle A^\perp B^\perp\rangle\) 的界为 \(O(L^{-1/2})\)。式 (1) 的主项要求在 \(L^{-1}\) 尺度上控制它。

## 2. 保留真实单轴数据的严格反控

保持 \(A\) 及其全部 \(\log p\) 权不动，只允许在每条实际纤维内置换 \(B\) 的 \(0/1\) 值。这保留精确的 \(PB\)、投影能量及纤维计数。对 \(Q=108\)，有
\[
\lim_{X\to\infty}\sqrt L\,
\sup_\sigma\langle A^\perp B_\sigma^\perp\rangle
=\frac{K_{\rm LR}}{24}J_1>0.
\tag{3}
\]
理由是 \(J_0\le \tfrac32J_1<1\)。在每个大窗纤维内，实际 \(B\) 的命中数最终多于 \(A\) 的支持数，所以可把 \(B=1\) 覆盖到所有 \(A>0\) 的位置。上界则是 \(\langle A\rangle\)。投影乘积只有 \(O(L^{-1})\)，裁短窗按前述上界处理。任意固定的惯性精化 \(Q\) 仍有同阶的正下界，只需在两条余量都为单位的纤维上做此置换。其余纤维选最大相关，至少达到独立置换的平均。

反向也有精确结论：对于每个固定 \(Q\)，充分大的 \(X\) 上，两条支持在每个纤维的总大小小于纤维大小，因此可以错开放置，使 \(\inf_\sigma\langle AB_\sigma\rangle=0\)。这些是保留单轴信息的反控。置换不保留同一个整数 \(w\) 在不同标签对中共用的 \(b(w)\)，而这正是可进一步利用的算术约束。

## 3. 合并共同目标后，可以删去哪些交叉项

用 \(w=u+h\) 把所有标签对合到同一个整数坐标。定义实际核
\[
\mathcal K_X(w)=\sum_{s,t}
  {\bf1}_{\,w-h\text{ 在该对的真实活跃窗及余类中}}\,
  A_{s,t}^\perp(w-h).
\]
每个模 \(Q\) 余类上的核和精确为零，并有
\[
L\langle A^\perp B^\perp\rangle
 =\frac{L}{2ZM_X^2}\sum_w b(w)\mathcal K_X(w).
\]
一个足够的真实整数估计是
\[
\boxed{\displaystyle \sum_w|\mathcal K_X(w)|^2
=o\!\left(\frac{X M_X^4}{L^{3/2}}\right).}
\tag{4}
\]
这才会借助 \(\sum_{w\le X/2} b(w)=O(X/\sqrt L)\)，把本子带的中心化误差压到 \(o(1)\)。

在 (4) 的平方展开里，**共享 \(s\) 或共享 \(t\) 的所有项已经是低阶**。当两个 \(h\) 不同时，交叉项每对至多
\[
O_Q\!\left(\frac X L\,D(h-h')\right),\qquad
D(d)=\prod_{\substack{\ell\mid d\\\ell\ge7,\ \ell\equiv3(4)}}(1+3/\ell).
\]
这是因为 \(0\le A\le b(u)\)，两个原项的乘积由粗仿射两平方筛控制。含纤维均值的项用 \(\sup PA=O_Q(L^{-1/2})\) 与单轴和界控制。这样的交叉项有 \(O(L^7)\) 个，且对 \(0<|h-h'|\ll X\)，\(D(h-h')\ll(\log L)^C\)。总成本 \(O_Q(XL^6(\log L)^C)\) 小于 (4) 的 \(XL^{13/2}\) 尺度。若共享一端且 \(h=h'\)，另一端的数值也固定。每个数值至多有 \(O(L)\) 个指数标签，故仅有 \(O(L^5)\) 项，逐项用 \(O_Q(X/\sqrt L)\) 即可。 [#553 的统一粗仿射筛](https://github.com/Samsen879/a303656/pull/553/files)

这把 (4) 的目标缩到了两端均变化的交叉项，保留跨标签共享的真实 \(b(w)\)。即使 (4) 对该子带成立，全带比较还需要其补集的可加上界，才可将这份节省从原 \(\pi/2\) 总预算中扣除。

## 真实窗口复验

下面比较原命中与保留每个实际纤维命中数的置换极值。素数乘积比较等价于精确比较原对数权。第二个窗口的左端为负，第三行在同一窗上进一步保留模 \(49\) 纤维。

```python
from collections import defaultdict
from math import isqrt, prod

def check(X,s,t,a,Q):
    h,r = (t-s)//4,((a-t)//4)%108
    lo,hi = (X-t)//4,(2*X-t)//4
    assert (a-t)%16 == (a-s)%16 == 4
    b = bytearray(X//2+1)
    for i in range(isqrt(X//2)+1):
        for j in range(i,isqrt(X//2-i*i)+1):
            b[i*i+j*j] = 1
    A = {}
    for p in range(5,hi+1,4):
        if not (X**2 < p**3 and p**4 <= X**3):
            continue
        if any(p%d==0 for d in range(2,isqrt(p)+1)):
            continue
        first = max(1,lo//p+1)
        first += (r*pow(p,-1,108)-first)%108
        for k in range(first,hi//p+1,108):
            if b[k]:
                assert p*k not in A
                A[p*k] = p
    fibers = defaultdict(list)
    for n in range(X+a,2*X+1,432):
        u = (n-t)//4
        fibers[u%Q].append((A.get(u,1),u+h>=0 and b[u+h]))
    result = [0]*5
    for rows in fibers.values():
        hits = sum(z for p,z in rows)
        ordered = sorted(p for p,z in rows)
        low,high = ordered[:hits],ordered[len(rows)-hits:]
        true = [p for p,z in rows if z]
        assert prod(low) <= prod(true) <= prod(high)
        values = (sum(p>1 for p,z in rows), hits,
                  sum(p>1 for p in low), sum(p>1 for p in true),
                  sum(p>1 for p in high))
        result = [x+y for x,y in zip(result,values)]
    print(X,(lo,hi),Q,*result)

check(442368,152,3368,220,108)
check(1769472,3152,2130272,4,108)
check(1769472,3152,2130272,4,108*49)
```

末五列依次是切换支持、真实 \(B\) 命中、最小重叠、原重叠、最大重叠。

```text
442368 (109750, 220342) 108 58 589 0 31 58
1769472 (-90200, 352168) 108 231 2220 0 121 231
1769472 (-90200, 352168) 5292 231 2220 0 121 196
```
