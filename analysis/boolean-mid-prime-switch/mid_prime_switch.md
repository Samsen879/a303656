# Mid-prime switching for the actual Boolean pair sum

Scope: the unchanged #553 mod-216 cell 4, with its mod-432 lifts and label multiplicities. In every displayed active window, the reduced variable is restricted to positive integers. This note gives an endpoint-controlled reduction, not a bound on the middle signed error and not an improvement in the best exception bound. The independent replay below checks the finite switching identity, not the analytic limit.

**这轮得到了一条独立于高导子余项的 Boolean 转移。** 对 #553 的真实模 \(216\) 第 \(4\) 单元，可以把原始两平方对和换成中段分裂素数的对数加权商和。删去两端及素数幂的代价，无条件为 \(O(\sqrt\delta)\) 个归一化主阶单位。中段的固定模模型有精确系数 \(\sqrt{1-\delta}-\sqrt\delta\)。于是，若中段的**真实有符号偏差**能压到局部主项的 \(\eta\) 倍，原 \(\pi/2\) 上界系数就能降到 \(1+\eta\)。我没有找到可保留全部原硬权的高导子抵消，也尚未证明这个中段偏差估计。

## 1. 真实对和的单素数切换

沿用 #553 的有序标签对和标签重数。取 \(X=432Z\)、\(L=\log X\)、\(M_X=L^2/(\log3\log5)\)。对每对标签，将数值较大的记为 \(t\)，较小的记为 \(s\)，置
\[
u=(n-t)/4,\qquad h=(t-s)/4>0.
\]
实际活跃窗为
\[
u\in J_{s,t}=\left((X-t)/4,\,(2X-t)/4\right],\qquad u\equiv r_{s,t}\pmod{108}.
\]
两余量 \(u,u+h\) 都是模 \(4\) 的 \(1\) 类、模 \(3\) 的单位。令 \(b\) 为真实两平方布尔指示，\(\Sigma_{s,t}\) 为这个窗内的 \(b(u)b(u+h)\) 之和。 [#553 的真实标签、活跃窗和归一化](https://github.com/Samsen879/a303656/pull/553/files)

对 \(0<\delta\le1/4\)，定义
\[
V_\delta(s,t)=
\sum_{\substack{X^\delta<p\le X^{1-\delta}\\ p\equiv1\ (4)}}\log p
\sum_{\substack{k\ge1,\ pk\in J_{s,t}\\ pk\equiv r_{s,t}\ (108)}}
b(k)b(pk+h),
\]
外和取素数。**统一地对所有实际标签对**，有
\[
0\le \Sigma_{s,t}-\frac{V_\delta(s,t)}L
\ll
\frac{X D(h)}L
\left(\sqrt{\delta+L^{-1}}+\frac{\log L}{L}\right),
\qquad
D(h)=\prod_{\substack{\ell\mid h\\\ell\ge7,\ \ell\equiv3\ (4)}}(1+3/\ell).
\tag{1}
\]
常数独立于 \(\delta,s,t,X\)。原窗的两个端点都保留在 \(V_\delta\) 中。

**证明。** 对 \(u>0\)，两平方乘法判据给出精确恒等式
\[
b(u)\log u=\sum_{d\mid u}\Lambda_b(d)b(u/d).
\]
素数幂 \(p^j\) 处，分裂素数及 \(2\) 的系数是 \(\log p\)，惯性偶次幂的系数是 \(2\log p\)，惯性奇次幂的系数是零。乘上 \(b(u+h)\) 后，中段分裂素数的一次幂项就是 \(V_\delta\)。各项非负，且 \(\log u\le L\)。用 \(L\) 替换 \(\log u\) 时，\(u\le X/L^3\) 的部分直接计数，其余部分的相对误差为 \(O(\log L/L)\)。

小分裂素数用统一仿射对筛
\[
\sum_{v\le N} b(v)b(dv+h)\ll D(dh)N/\log(2N).
\]
在不整除 \(dh\) 的惯性行，筛去两个根的 \(v_\ell=1\) 类，禁用比例是 \(2(\ell-1)/\ell^2\)。坏行删去，非负筛分母比较的损失至多 \(1+3/\ell\)。因此 \(p\le X^\delta\) 的加权成本为 \(O(XD(h)(\delta+L^{-1}))\)。对 \(d=p^j,\ j\ge2\)，在 \(d\le X^{1/4}\) 用同一筛和 \(\sum_{p,j\ge2}\log p/p^j<\infty\)，更大的幂只数倍数，用 Rankin 权得 \(O(X^{15/16})\) 的加权余项。 [Nowak，素数幂筛和非负 Tauberian 引理](https://arxiv.org/pdf/math/0410010)

大分裂素数 \(p>X^{1-\delta}\) 时，商满足 \(k\le X^\delta\)。固定 \(k\)，筛变量 \(p\) 的素性和 \(kp+h\) 的两平方条件。在 \(\ell\nmid kh\) 的惯性行，素性的零根与另一条根模 \(\ell\) 分离，禁用比例恰为
\[
1/\ell+(\ell-1)/\ell^2.
\]
其余素数只读素性，坏惯性行只删第二条根。筛分母为维数 \(3/2\)，给出
\[
\#\{p>X^{1-\delta}:p\le X/k,\ b(kp+h)=1\}
\ll \frac{D(kh)X}{kL^{3/2}}.
\]
具体地，在 Nowak 引理中取水平 \(\sqrt{X/k}\)，分母只保留根基至多 \((X/k)^{1/4}\) 且每素数幂指数至多 \(2\) 的项。干净行的局部系数为分裂素数 \(1/\ell+O(\ell^{-2})\)、惯性素数 \(2/\ell+O(\ell^{-2})\)。坏惯性行的非负比较成本至多 \(1+3/\ell\)。所有待计素数均超过筛水平。最后，
\[
\sum_{k\le y}\frac{b(k)D(k)}k\ll\sqrt{\log(2y)}.
\]
展开 \(D(k)\) 后，每个平方自由惯性除子 \(d\mid k\) 在 \(b(k)=1\) 时强制 \(d^2\mid k\)。用 \(b(k)=b(k/d^2)\) 和一阶 Landau 上界，附加权由收敛乘积 \(\prod_\ell(1+3/\ell^3)\) 支付。这给出 (1) 的平方根项。 [Nowak，引理 1、2](https://arxiv.org/pdf/math/0410010) [Balog–Wooley，式 (1.1)–(1.2)](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf)

## 2. 模型主项与条件收益

记
\[
B_X^+=\frac{L}{2ZM_X^2}\sum_{s,t}\Sigma_{s,t},
\qquad
S_{X,\delta}=\frac1{2ZM_X^2}\sum_{s,t}V_\delta(s,t).
\]
#553 的共享指数除子尾给出 \(M_X^{-2}\sum_{s,t}D(h)=O(1)\)。因此
\[
0\le B_X^+-S_{X,\delta}\ll
\sqrt{\delta+L^{-1}}+\frac{\log L}{L}.
\tag{2}
\]
这个转移没有将共享指数周期拆成各素数独立相位。 [#553 的原生标签除子尾](https://github.com/Samsen879/a303656/pull/553/files)

固定 \(Q=108\prod_{\ell\in A}\ell^{2r_\ell}\)，其中 \(A\) 是有限惯性素数集，\(\ell\ge7\)。令 \(\beta_Q\) 为真实两平方固定模首项系数，即余类首项为 \((K_{\rm LR}/Q)\beta_Q(v)y/\sqrt{\log y}\)。在 \(S_{X,\delta}\) 中只替换 \(b(pk+h)\)，用 \(K_{\rm LR}\beta_Q(pk+h)/\sqrt L\) 得到模型 \(S^{\rm mod}_{X,\delta,Q}\)。则
\[
\lim_{X\to\infty}S^{\rm mod}_{X,\delta,Q}
   =\bigl(\sqrt{1-\delta}-\sqrt\delta\bigr)I_Q,
\tag{3}
\]
其中 \(I_Q\) 是 #553 的固定模投影对和常数，目标进程对应模 \(4Q\)。沿穷尽所有惯性素数并提高精度的固定模链，\(I_Q\to I_*=\mathcal H/16\)。

核对 (3) 时，对 \(pk\equiv v\bmod Q\) 在商轴使用固定模计数。\(\beta_Q(vp^{-1})=\beta_Q(v)\)，因为分裂 \(p\equiv1\bmod4\)，且乘单位保留各惯性赋值。非单位余类先精确除去惯性平方因子。对原窗两个前缀端点逐一应用此计数，低于 \(X/L^3\) 的前缀用总对数权 \(\le Lb(u)\) 支付。在较大端点 \(y\) 处，固定 \(\delta,Q\) 时 \(y/p\ge X^\delta/L^3\)，所以误差统一趋零。素数调和权给出的因子为
\[
\frac1L\sum_{\substack{X^\delta<p\le X^{1-\delta}\\p\equiv1\ (4)}}
\frac{\log p}{p\sqrt{1-\log p/L}}
\ \longrightarrow\
\frac12\int_\delta^{1-\delta}\frac{dv}{\sqrt{1-v}}.
\]
裁短窗的原长因子只影响 \(o(M_X^2)\) 个标签对，因为 \(t>X/L^3\) 的标签只有 \(O(L\log L)\) 个。 [Balog–Wooley，引理 2.1 和素数分部求和](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf) [#553 的固定模投影常数](https://github.com/Samsen879/a303656/pull/553/files)

令 \(\Delta_{X,\delta,Q}=S_{X,\delta}-S^{\rm mod}_{X,\delta,Q}\)。由 (2) 和 (3) 得到精确的过渡关系
\[
\boxed{\displaystyle
\lim_{\delta\downarrow0}\limsup_{X\to\infty}\Delta_{X,\delta,Q}
=\limsup_{X\to\infty} B_X^+-I_Q.}
\]
所以若沿上述固定模链，这个中段偏差的上界最终为 \(\eta I_*\)，就有 \(\limsup_XB_X^+\le(1+\eta)I_*\)。**任何 \(\eta<\pi/2-1\) 都严格改善 #553 的真实 Boolean 对和上界。** 这个条件只涉及中段素数、真实商窗，以及第一轴布尔值相对固定模模型的有符号偏差。它仍待证明，当前没有新的总体例外率。

## 精确复验

对三个增长窗直接枚举整数平方和，并独立在素数商轴复算中段项。用每个素数的整数重数作比较，无需计算对数。最后一行是 \(t>X\) 的裁短窗。

```python
from collections import Counter
from math import isqrt

def factors(n):
    p = 2
    while p*p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e:
            yield p,e
        p += 1
    if n > 1:
        yield n,1

for Z in (256,1024,4096):
    X = 432*Z
    B = bytearray(X//2+1)
    for i in range(isqrt(X//2)+1):
        for j in range(i,isqrt(X//2-i*i)+1):
            B[i*i+j*j] = 1
    P = bytearray(b'\1')*len(B)
    P[0] = P[1] = 0
    for p in range(2,isqrt(len(B)-1)+1):
        if P[p]:
            P[p*p::p] = bytes(len(P[p*p::p]))

    for s,t in ((152,3368),(3152,2130272)):
        if t > 2*X:
            continue
        assert s % 16 == t % 16
        a = 220 if s % 16 else 4
        r,h = ((a-t)//4)%108,(t-s)//4
        lo,hi = max(0,(X-t)//4),(2*X-t)//4
        direct,switched = Counter(),Counter()
        hits = 0
        for n in range(X+a,2*X+1,432):
            u = (n-t)//4
            if u > 0 and B[u] and B[u+h]:
                assert lo < u <= hi and u%108 == r
                hits += 1
                for p,e in factors(u):
                    if p%4 == 1 and X < p**4 <= X**3:
                        direct[p] += 1
        for p in range(5,hi+1,4):
            if P[p] and X < p**4 <= X**3:
                first = lo//p+1
                first += (r*pow(p,-1,108)-first)%108
                for k in range(first,hi//p+1,108):
                    if B[k] and B[p*k+h]:
                        switched[p] += 1
        assert direct == switched
        print(X,(s,t),(lo,hi),hits,sum(switched.values()))
```

```text
110592 (152, 3368) (26806, 54454) 89 62
442368 (152, 3368) (109750, 220342) 327 243
1769472 (152, 3368) (441526, 883894) 1179 866
1769472 (3152, 2130272) (0, 352168) 977 790
```
