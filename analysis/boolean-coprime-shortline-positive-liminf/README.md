# A strictly positive actual coprime short-line liminf

Complements [#825](https://github.com/Samsen879/a303656/pull/825) and [#826](https://github.com/Samsen879/a303656/pull/826). This is an unconditional positive coefficient for one specified short rectangle, not the whole reference coefficient. The small-prime cutoff is chosen first and its numerical threshold is not optimized. The original true equality, both Boolean weights, and both prime bands remain in force.

**短线矩形的互素占线正贡献严格有正下限。** 对
\[
X^{2/3}<p\le X^{7/10},\qquad X^{1/10}<q\le X^{1/5},
\]
原窗口、原两平方 Boolean 权、原 \(\log p\log q/L^2\) 权下，\((k,m)=1\) 的真实等式和在 #553 归一化下有正的 \(\liminf\)。证明使用同时含高段和低段分裂素因子的共同子权，绕过了此前的单轴下界筛水平缺口。这个下界尚未达到已知的空线参考常数，因此没有证明两者抵消，\(\pi/2\) 上界未变。

## 共同子权给出正下界

沿用 #553 的有序标签及其重数，\(X=432Z\)、\(L=\log X\)、\(M=L^2/(\log3\log5)\)。记 \(E_X\) 为上述矩形中，原硬窗内满足 \(qm-pk=(t-s)/4\)、\((k,m)=1\) 的真实加权和，归一化因子为 \(L/(2ZM^2)\)。[ #553 的标签、实际窗口和归一化](https://github.com/Samsen879/a303656/pull/553/files)

对 \(u>0\)，令 \(w_H(u),w_L(u)\) 分别为上述高、低素数段中分裂素因子的 \(\log p/L\) 权之和。固定 \(W\ge7\)，取
\[
F_W(u)=b(u)\,\mathbf1_{(u,\prod_{\ell\le W}\ell)=1}\,w_H(u)w_L(u).
\]
在实际窗口 \(u\le X/2\)，两段的权各自至多 \(1\)，所以 \(F_W\) 同时下界于原高段源权和原低段目标权。对同组标签的两个余量 \(u,v\)，只要再要求 \((u,v)=1\)，每个由该乘积选中的真实双切换项就自动满足 \((u/p,v/q)=1\)。因此它确实下界原互素商层。

记
\[
\begin{aligned}
J_{HL}
&=\frac14\int_{2/3}^{7/10}\int_{1/10}^{1/5}
           \frac{d\beta\,d\alpha}{\sqrt{1-\alpha-\beta}},\\
U_W&=\prod_{\substack{5\le\ell\le W\\\ell\equiv1(4)}}(1-1/\ell)
     \prod_{\substack{7\le\ell\le W\\\ell\equiv3(4)}}(1-1/\ell^2),
\end{aligned}
\]
其中乘积取素数。则存在绝对常数 \(C\)，对每个固定 \(W\) 有
\[
\boxed{\displaystyle
\liminf_{X\to\infty} E_X
\ge \frac{K_{\rm LR}^{\,2}}9\,J_{HL}^{\,2}U_W^2-CW^{-1/4}.
}
\tag{1}
\]
由于 \(U_W\gg1/\log(2W)\)，取充分大的固定 \(W\)，右侧严格为正。固定 \(W\) 后才取 \(X\to\infty\)。这里不主张已认证一个数值 \(W\) 或正系数的最优值。

### 两个分裂因子可以同时计数

只保留标签值至多 \(X/L^3\)，并将共同目标窗左端提高到 \(X+X/L^3\)。这样每个保留余量都在 \((X/4,X/2]\)，也满足原活跃进程的端点。这个限制只用在正下界，两处裁减均不改变以下首项。

展开 \(F_W\) 的两个素数权，写 \(u=pqz\)。两段不交，\(p,q\) 都是分裂素数，故 \(b(pqz)=b(z)\)。由于 \(pq\le X^{9/10}\)，对商 \(z\) 可在原窗两个端点使用固定模两平方计数。模 \(108\) 的单位首项因子为 \(8/3\)。要求其余小素数坐标都是单位，给出 \(U_W\)。最后两次素数调和权分部求和给出 \(J_{HL}\)，其中分母来自 \(\log z\sim(1-\alpha-\beta)L\)。因此每个保留标签在其活跃进程上的平均为
\[
\frac{8K_{\rm LR}}{3\sqrt L}\,U_WJ_{HL}+o_W(L^{-1/2}).
\]
这一步只计单个余量中出现两个分裂素因子的首项，不调用素数对渐近式。 [Balog–Wooley，引理 2.1 与素数分部求和](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf)

在两个模 \(16\) 支撑组中分别对标签总 \(F_W\) 权取平方，再用 Cauchy–Schwarz。每组有 \(M/8+o(M)\) 条标签，活跃窗占原切片的一半，故得到 (1) 的第一项。等值标签及同轴标签可删去：等值行用单轴两平方上界与每个值 \(O(L)\) 个标签的平凡界；非零差的同轴行用粗两平方对筛。二者均为 \(o(1)\)。 [#553 的标签重数和粗对筛](https://github.com/Samsen879/a303656/pull/553/files)

### 大公共素因子的代价为幂尾

在共同子权中，小于等于 \(W\) 的公因子已经排除。若素数 \(\ell>W\) 同时整除两个真实余量，则 \(\ell\mid h\)。对分裂 \(\ell\) 可除去 \(\ell\)；对惯性 \(\ell\)，两个 Boolean 命中强制 \(\ell^2\) 同时整除两个余量及 \(h\)，可除去 \(\ell^2\)。当 \(\ell\le X^{1/4}\) 时，粗仿射筛给出的逐标签损失至多
\[
\ll \frac X L\,D(h)\sum_{\substack{\ell>W\\\ell\mid h}}\frac1\ell,
\]
其中 \(D(h)\) 可取 \(\prod_{\ell\mid h,\ \ell\ge7}(1+3/\ell)\)。\(\ell>X^{1/4}\) 的部分直接数倍数即有幂节省。 [Nowak 的仿射两平方上界](https://arxiv.org/pdf/math/0410010)

对素数尾，可以比一般除子尾取得更强的量级：
\[
\frac1{M^2}\sum_{s,t}\sum_{\substack{\ell>W\\\ell\mid h}}\frac1\ell
\ll W^{-1/2}+o(1).
\]
在 \(\ell\asymp U\) 的一段，固定三个指数，第四个的比例至多 \(O(\operatorname{ord}_\ell(9)^{-1}+L^{-1})\)。若阶 \(d\le\sqrt U\)，所有该阶素数都整除 \(9^d-1\)，乘上命中比例中的 \(1/d\) 后，每个 \(d\) 至多贡献 \(O(1/(U\log U))\) 到加权和。较大阶直接用素数计数上界。两段合计为 \(O(U^{-1/2}/\log U)\)。指数端点项求和到 \(L^2\)，更大的素因子按 \(h=O(X)\) 直接数。最后用 #553 除子展开给出的有界高阶矩和 Cauchy–Schwarz，乘上 \(D(h)\) 后的尾仍为 \(O(W^{-1/4})+o(1)\)。这就是 (1) 的第二项。 [#553 的共享指数除子矩方法](https://github.com/Samsen879/a303656/pull/553/files)

## 原生复验

下列实际命中同时满足两条余量各有高、低段因子，且两余量互素。取 \(W=7\) 时，它也通过共同子权的单位条件。这个有限样本只核对构造的支持，正的渐近下界来自 (1)。

```python
from math import gcd, isqrt

X,n,s,t = 1811939328,2424123940,32,368
rows = ((606030893,1607509,29,13),
        (606030977,2096993,17,17))
assert s == 3**3+5 and t == 3**5+5**3
assert X<n<=2*X and n%432==4
assert 4*rows[0][0]+t == n == 4*rows[1][0]+s
assert gcd(rows[0][0],rows[1][0])==1

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

for u,p,q,z in rows:
    assert X//4<u<=X//2 and gcd(u,210)==1
    assert u==p*q*z and any(isqrt(z-a*a)**2==z-a*a
                            for a in range(isqrt(z)+1))
    assert p%4==q%4==1 and prime(p) and prime(q)
    assert X**2<p**3 and p**10<=X**7
    assert X<q**10 and q**5<=X

u,p,_,_ = rows[0]
v,_,q,_ = rows[1]
k,m = u//p,v//q
assert q*m-p*k==(t-s)//4 and gcd(k,m)==1
print(p,k,q,m,q*m-p*k)
```

```text
1607509 377 17 35648881 84
```

这给出了占线正系数的独立无条件下界。仍待解决的是把它推进到空线参考主项的精确大小。
