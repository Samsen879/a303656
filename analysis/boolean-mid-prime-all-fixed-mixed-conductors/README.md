# Every fixed mixed conductor leaves a signed target-kernel projection

Follows [#792](https://github.com/Samsen879/a303656/pull/792). The sum of projected Boolean contributions is only evaluated after fixing the conductor panel. The statement that fixed interaction depth fails is for the stated centered kernel norm, not for every signed estimation strategy. No result here bounds the full residual or changes #553.

**只扣单素数投影，甚至扣掉任意固定交互阶数，都不足以修复 #553 的目标核范数。** 对每个与原中心化模 \(Q\) 互素的惯性平方自由导子 \(d>1\)，原生 \(3/5\) 标签都产生严格非零的导子 \(d\) 混合矩。实际的 \(d=7\cdot19\) 例中，混合能量是两个单行能量乘积的 \(12303/200\) 倍。可以用真实窗口上的正交投影逐导子扣除这些项，并把它们对真实 Boolean 配对的贡献单独记账。剩余配对仍未估计，\(\pi/2\) 上界未变。

## 1. 在原窗口上精确扣除

沿用上轮 \(X^{2/3}<p\le X^{3/4}\) 的切换带、完整实际窗口中心化 \(P_Q A\) 和有符号目标核 \(\mathcal K_X(w)\)。其中 \(w=(n-s)/4\)，每条切换权仍是 \(b(u)\log p/\log X\)，\(u=(n-t)/4>0\)。在 \(u\le0\) 的实际行上，\(A=0\)，但保留 \(-P_QA\)。令 \(X=432Z,\ L=\log X,\ M_X=L^2/(\log3\log5)\)。 [#553 的真实标签及窗口](https://github.com/Samsen879/a303656/pull/553/files)

取有限平方自由面板 \(D\)，其素因子均为不整除 \(Q\) 的惯性素数 \(\ell\ge7\)。在共同区间 \(I=(X/4,X/2]\) 上截取核与真实 \(b\)，然后向右补至 \(D\) 的整数倍长度，补位赋零。补位只用于构造投影，不新增标签或切换行。记 \(P_e^I\) 为此补齐区间上的实际余类平均。则
\[
\mathcal D_d=\sum_{e\mid d}\mu(d/e)P_e^I,\qquad d\mid D
\]
是互相正交的精确导子投影。对任意所选导子集 \(S\subseteq\{d:d\mid D\}\)，有限恒等式为
\[
\sum_{w\in I} b(w)\mathcal K_X(w)
=
\sum_{d\in S}\langle\mathcal D_d b,\mathcal D_d\mathcal K_X\rangle
+
\left\langle b,\Bigl(1-\sum_{d\in S}\mathcal D_d\Bigr)\mathcal K_X\right\rangle.
\tag{1}
\]
区间 \(I\) 外的原配对另记一项，故保留两端且没有重复扣除。它在 \(L/(2ZM_X^2)\) 归一化下是 \(o(1)\)：对 \(t\le X/L^3\)，逐对只移动 \(O(X/L^3)\) 个端点位置；其余 \(O(L^3\log L)\) 对用完整原窗的 \(\sum|A-P_QA|\le2\sum A\ll X/\sqrt L\) 支付。

## 2. 每个混合导子都留下真实信号

令
\[
T_d(w)=\prod_{\ell\mid d}(\mathbf1_{\ell\mid w}-1/\ell).
\]
它属于精确导子 \(d\) 的空间。记 \(\nu_d\) 为 \(3\cdot9^U+5\cdot25^V\bmod d\) 的完整共享指数分布，并置
\[
E_d=\sum_{\substack{j\bmod d\\(j,d)=1}}|\widehat\nu_d(j)|^2,\qquad
J=1/\sqrt3-1/2.
\]
对每个固定 \(d>1\)，有
\[
\boxed{\displaystyle
\lim_X \frac{\sqrt L}{2ZM_X^2}\sum_{w\in I}\mathcal K_X(w)T_d(w)
=\frac{K_{\rm LR}J}{24}\,
    \frac{(-1)^{\omega(d)}E_d}{d^2}.}
\tag{2}
\]

固定标签差 \(h=(t-s)/4\) 后，商轴在模 \(\ell\) 上的真实首项为 \(1-T_\ell(v)\)。故它与 \(T_\ell(v+h)\) 的局部平均恰是 \((1-\ell\mathbf1_{\ell\mid h})/\ell^2\)。CRT 对固定 \(h\) 合并这些因子；随后才按**同一组实际标签**平均。乘积是 \((-1)^{\omega(d)}c_d(h)/d^2\)，其中 \(c_d\) 是 Ramanujan 和。共享指数平均的 \(\mathbb E c_d(h)\) 恰为 \(E_d\)，因为乘 \(4^{-1}\) 置换本原频率。原 \(P_QA\) 部分在每条纤维整周期相消，固定 \(d,Q\) 下只剩端点误差。原切换商窗的两个前缀分别应用固定模两平方计数，给出 (2)。 [Balog–Wooley，引理 2.1 与分部求和](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf)

**严格性对任意交互阶数成立。** 单轴幂分布在每个 CRT 坐标都避开至少一个地址 \(z_\ell\)。若其精确导子 \(d\) 投影为零，对各坐标张量应用差分 \(f(x_\ell)-f(z_\ell)\)，结果也为零；但展开后所有含 \(z_\ell\) 的项本来就是零，余下正是原分布的质量。这与分布总质量为 \(1\) 矛盾。因此每条单轴至少有一个本原 Fourier 系数非零。有理系数与本原单位根的 Galois 共轭性进一步给出所有本原系数非零。两轴卷积后仍然如此，故 \(E_d>0\)。

于是，若只扣 \(\omega(d)\le k\) 的投影，任取一个由 \(k+1\) 枚遗漏素数组成的固定 \(d\)。式 (2) 的混合矩原样留在残核中。由 Cauchy–Schwarz，残核平方范数仍为 \(\gg_d XM_X^4/L\)，超过拟需的 \(o(XM_X^4/L^{3/2})\) 尺度。

### 真实 Boolean 账目

对固定面板 \(D\)，真实 \(b\) 在 \(I\) 上的模 \(D\) 首项为
\[
\frac{K_{\rm LR}}{\sqrt L}\prod_{\ell\mid D}(1-T_\ell(w)).
\]
因此，对每个 \(1<d\mid D\)，(1) 中的真实投影配对在原归一化下趋于
\[
\boxed{\displaystyle
\frac{K_{\rm LR}^2J}{24}\frac{E_d}{d^2}>0.}
\tag{3}
\]
这给出了可加的固定面板预算。全部平方自由 \(d\) 的这项预算, 在先固定面板取 \(X\) 极限的意义下, 也有有限总和。因为
\[
\sum_d |c_d(h)|/d^2
\le\prod_\ell(1+\ell^{-2}+\ell^{-1}\mathbf1_{\ell\mid h}),
\]
而右侧的共享标签平均受 #553 的一个除子尾权控制。这个结论给出有界的投影账目，尚未给出未读导子或正交余项的实际窗口估计。 [#553 的共享指数除子尾](https://github.com/Samsen879/a303656/pull/553/files)

## 3. 精确复验

共享 \(7/19\) 行的两条完整指数周期都是 \(9\)，而不是将单行周期 \(3\) 和 \(9\) 相乘。复验同时检查原生标签 \((32,368)=(3^3+5,\;3^5+5^3)\) 的字面窗口。对每个出现的分裂素数分别核对，恒等式因此保留原 \(\log p\) 权。

```python
from collections import Counter
from fractions import Fraction as F
from math import isqrt, prod

def cycle(a,d):
    out,x = [1],a%d
    while x != 1:
        out.append(x)
        x = x*a%d
    return out

def energy(ps):
    d = prod(ps)
    x,y = cycle(9,d),cycle(25,d)
    hist = Counter((3*a+5*b)%d for a in x for b in y)
    z = sum(m*n*prod(p-1 if (a-b)%p==0 else -1 for p in ps)
            for a,m in hist.items() for b,n in hist.items())
    return F(z,(len(x)*len(y))**2)

for ps in ((7,), (19,), (7,19), (7,19,31)):
    e = energy(ps)
    print(ps,e,e/prod(energy((p,)) for p in ps))

X,s,t,a,d = 442368,32,368,4,133
assert (a-s)%16 == (a-t)%16 == 4
u = [(n-t)//4 for n in range(X+a,2*X+1,432)]
r,h,Z = u[0]%108,(t-s)//4,len(u)
b = bytearray(X//2+1)
for i in range(isqrt(X//2)+1):
    for j in range(i,isqrt(X//2-i*i)+1):
        b[i*i+j*j] = 1
base = Counter((v+h)%d for v in u)
first,nonzero = None,0

for p in range(5,u[-1]+1,4):
    if not (X**2<p**3 and p**4<=X**3):
        continue
    if any(p%j==0 for j in range(2,isqrt(p)+1)):
        continue
    k = (u[0]-1)//p+1
    k += (r*pow(p,-1,108)-k)%108
    hits = Counter((p*j+h)%d for j in range(k,u[-1]//p+1,108) if b[j])
    n = sum(hits.values())
    if not n:
        continue
    c = [Z*hits[w]-n*base[w] for w in range(d)]
    assert sum(c)==0
    r7  = [sum(c[j::7]) for j in range(7)]
    r19 = [sum(c[j::19]) for j in range(19)]
    mixed = [d*v-7*r7[w%7]-19*r19[w%19] for w,v in enumerate(c)]
    assert all(sum(mixed[j::7])==0 for j in range(7))
    assert all(sum(mixed[j::19])==0 for j in range(19))
    def test(v):
        return sum(x*(7*(w%7==0)-1)*(19*(w%19==0)-1)
                   for w,x in enumerate(v))
    score = test(c)
    assert test(mixed)==d*score
    if score:
        nonzero += 1
        if first is None:
            first = (p,n,score)
print(X,(u[0],u[-1]),Z,first,nonzero)
```

```text
(7,) 8/27 1
(19,) 50/729 1
(7, 19) 2734/2187 12303/200
(7, 19, 31) 292118/54675 35492337/44800
442368 (110501, 220985) 1024 (5881, 1, 984) 62
```
