# Isolate a strict negative empty-line term in the true coprime short band

Complements the long boxes of [#822](https://github.com/Samsen879/a303656/pull/822). The negative main term applies to empty integer lines in the exact g=1 short rectangle. All exact hits are in the complementary sparse occupied lines; their positive weighted main term remains open. There is no sign or saving claim for the sum of both pieces.

**短线区有一个严格负的主阶子和。** 对固定指数矩形，例如
\[
X^{2/3}<p\le X^{7/10},\qquad X^{1/10}<q\le X^{1/5},
\]
将互素商对 \((k,m)\) 按“原硬窗内是否存在任意整数等式解”分开。没有整数解的商对承载了渐近全部面板参考权，因而给出一个可算的负主项。有整数解的商对承载全部真实等式权，但其面板参考权有幂节省。这是短线区的有符号分解。两部分合起来是否节省，仍取决于真实素数命中，#553 的 \(\pi/2\) 上界未变。

## 1. 短线支持与有符号结论

沿用 #553 的原生有序标签、\(X=432Z\)、\(L=\log X\)、\(M=L^2/(\log3\log5)\)、完整增长面板 \(R\) 和补齐纤维大小 \(T=N/R\)。对每对标签，令 \(h=(t-s)/4>0\)。源 \(pk\) 读原活跃窗两个端点，且 \(pk+h\in I=(X/4,X/2]\)。目标 \(qm\in I\)。实际素数均为分裂素数，权为 \(b(k)b(m)\log p\log q/L^2\)，本轮只读 \(g=(k,m)=1\)。[ #553 的原始标签和窗口](https://github.com/Samsen879/a303656/pull/553/files)

定理适用于任意固定指数矩形 \((\alpha_0,\alpha_1]\times(\beta_0,\beta_1]\)，包含于原两条素数带，且 \(\alpha_1+\beta_1\le1-\epsilon\)，其中 \(\epsilon>0\) 固定。记
\[
J_\alpha=\sqrt{1-\alpha_0}-\sqrt{1-\alpha_1},
\qquad
J_\beta=\sqrt{1-\beta_0}-\sqrt{1-\beta_1}.
\]
对每对标签，把 \((k,m)\) 称为**有解商对**，若存在任意正整数 \(p,q\) 落在同一硬带、满足同一两个窗口及源活跃余类，且 \(qm-pk=h\)。这个定义不要求 \(p,q\) 为素数。其补集称为空线商对。

在原归一化 \(L/(2ZM^2)\) 下，空线商对的等式减面板同余贡献为
\[
\boxed{\displaystyle
-\frac{J_\alpha J_\beta}{16}\,
\mathbb E_{\rm sh}\!\left[
 \prod_{\substack{\ell\mid h\\\ell\ge7,\ \ell\equiv3(4)}}(1+1/\ell)
 \prod_{\substack{\ell\mid h\\\ell\equiv1(4)}}(1-1/\ell)
\right]+o(1).}
\tag{1}
\]
括号内的期望严格为正。\(\mathbb E_{\rm sh}\) 使用原生两轴的完整共享指数周期。

**支持稀疏性。** 固定标签对和 \(u=pk\)，整数等式要求 \(qm=u+h\)。因此有解商对至多
\[
\sum_{\text{真实 }u}\tau(u)\tau(u+h)=X^{1+o(1)} .
\]
对每个有解商对，面板项即使放宽全部素性、Boolean 权和同余限制，也至多为 \(X^{\alpha_1+\beta_1}/T\)。因 \(T\asymp X/R,\ R=X^{o(1)}\)，有解商对的参考总量逐标签对为 \(O(X^{1-\epsilon+o(1)})\)。于是渐近全部面板权落在空线商对上，而空线的真实等式项严格为零。

## 2. 面板主项为什么是这个常数

先只排除 \(R\) 中的素数同时整除 \(k,m\)。实际 \(p,q\) 远大于 \(R\) 的素因子，该筛选可以在原面板同余内精确读出：若 \(\ell\mid h\)，则要求源坐标模 \(\ell\) 为单位；若 \(\ell\nmid h\)，两条坐标本来就不能同时为零。模 \(2,3\) 的单位条件已由原活跃进程保证。仍有外部公因子的商对满足 \((k,m)>L^{1/3}\)，由上一轮的真实同余尾界支付为 \(o(1)\)。因此这一步恢复的是实际 \((k,m)=1\) 的面板主项。

两条真实商轴分别在模 \(R\) 进程上计数，保留原窗口两个端点及每个素数的原对数权。移去强制非单位因子后，商长仍为 \(X\) 的固定正幂，\(\log R=O(L^{1/3})\)。统一进程误差可在正权 CRT 平均前支付。大标签引起的边缘窗用单轴上界支付，贡献 \(o(1)\)。商轴上的素数调和权分别给出 \(J_\alpha,J_\beta\)。[Balog–Wooley，引理 2.1 和分部求和](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf)

在新增惯性坐标，若 \(\ell\nmid h\)，局部因子为 \(1-\ell^{-2}\)。若 \(\ell\mid h\)，共同非单位类已被互素条件排除，局部因子为
\[
(1-1/\ell)(1+1/\ell)^2
=(1-\ell^{-2})(1+1/\ell).
\]
分裂坐标的相应因子为 \(1-\mathbf1_{\ell\mid h}/\ell\)。对这些因子展开共享除子权，统一尾由 \(\sum_{e\mid h,\ e>Y}C^{\omega(e)}/e\) 的真实标签平均支付。该尾使截断乘积收敛，也使 \(\sum_{\ell\mid h}1/\ell\) 在共享指数空间几乎处处有限，故极限乘积严格为正。两轴模 \(108\) 因子给出 \(K_{\rm LR}^2/9\)，与惯性基线 \(\prod_{\ell\ge7,\ \ell\equiv3(4)}(1-\ell^{-2})\) 相乘恰为 \(1/16\)。这就给出 (1)。[ #553 的共享指数除子尾和常数归一化](https://github.com/Samsen879/a303656/pull/553/files)

因此，**若要证明整个短线矩形的有符号差值为 \(o(1)\)，必须在稀疏的有解商对上取得与 (1) 等量的真实素数命中首项。** 将面板参考项限制到有解商对再作比较，会漏掉整个负主项。当前没有证明所需的正补偿。

## 精确原生复验

以下用该指数矩形、实际标签 \((32,368)\) 和真实窗核对分解。输出 `eq` 和 `crt` 按 `[空线, 有解]` 排列。代码逐条保留 \((p,q)\)，故原权为各自的 \(\log p\log q/L^2\)；输出的是加权前的整数计数。

```python
from math import gcd, isqrt

X,s,t,R = 442368,32,368,432
h,lo,hi = (t-s)//4,X//4,X//2
T = (hi-lo)//R

def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))

def divs(n):
    for d in range(1,isqrt(n)+1):
        if n%d == 0:
            yield d
            if d*d != n:
                yield n//d

def pband(p):
    return X**2 < p**3 and p**10 <= X**7

def qband(q):
    return X < q**10 and q**5 <= X

b = bytearray(hi+1)
for a in range(isqrt(hi)+1):
    for c in range(a,isqrt(hi-a*a)+1):
        b[a*a+c*c] = 1

qs = [q for q in range(5,hi+1,4) if qband(q) and prime(q)]
# 5^5 > hi is false here; stop the all-integer list at the exact upper band.
all_qs = [q for q in range(1,20) if qband(q)]
assert 20**5 > X
occupied,source = set(),[]
for n in range(X+4,2*X+1,432):
    u,w = (n-t)//4,(n-s)//4
    if not (u>0 and lo<w<=hi):
        continue
    for p in divs(u):
        if not pband(p):
            continue
        k = u//p
        for q in all_qs:
            if w%q==0:
                occupied.add((k,w//q))
        if p%4==1 and prime(p) and b[k]:
            source.append((p,k,w))
target = [(q,m,q*m) for q in qs
          for m in range(lo//q+1,hi//q+1) if b[m]]

eq,crt = [0,0],[0,0]
for p,k,w in source:
    for q,m,z in target:
        if gcd(k,m)!=1:
            continue
        j = int((k,m) in occupied)
        eq[j] += z==w
        crt[j] += (z-w)%R==0
assert eq[0]==0
print(T,qs,len(source),len(target),eq,crt)
```

```text
256 [5, 13] 29 7471 [0, 3] [1118, 13]
```
