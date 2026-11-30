# A Pell-29 eight-positive family from a genus-one parameter test

Continues #763. This new family has two simultaneous explicit Gaussian norm identities on the same target and all original 47 exclusions. The seven-, eight- and nine-positive families are disjoint as specified. The function-field exclusion evaluates in a p-adically open valuation-one neighborhood and can therefore avoid any finitely many poles of an alleged identity. No tenth witness is claimed.

构造出一个新的 **Pell-29 八正族**。同一个目标同时有 \(t+9\) 和 \(t+16\) 的整数两平方表示，全部 47 个负门保留，\(e=73\) 的余数仍为 \(4259\cdot4017\bmod4259^2\)。新族与 Pell-150 七正族、原 Pell-250 九正族都不相交。这里没有把各族的正项合并计算，也没有取得原九正族的第十项。

## 用亏格一条件选择 Pell 参数

令 \(t(z)=500z^4+180z^2\)。在直接参数曲线 \(Y^2=1+\lambda z^2\) 上，\(\lambda\in\mathbb Q_{>0}\)，**\(t+9\) 与 \(t+16\) 同时是函数域高斯范数，当且仅当**
\[
\boxed{\quad
\lambda=\frac{30-x^2}{9},\qquad
0<x^2<30,\qquad
x^2+15,\ x^2+120\in\mathbb Q^2.
\quad}
\]

证明从三个二次因子得到。\(t+9\) 的两个因子对应 \(z^2=-3/10,-3/50\)。\(t+16=4(1+5z^2)(4+25z^2)\)，其中只需考察 \(z^2=-1/5\)。在任一这样的零点 \(z^2=-q\) 处，若 \(1-\lambda q\ne0\)，剩余域从 \(\mathbb Q(\sqrt{-q})\) 扩张为
\[
\mathbb Q(\sqrt{-q},\sqrt{1-\lambda q}).
\]
简单零点要成为高斯范数的零点，该扩张必须含 \(i\)。等价地，\(\lambda q-1\) 必须是原二次域中的平方，也就是有理平方或 \(-q\) 乘有理平方。若 \(1-\lambda q=0\)，零点分歧，零平方仍符合该条件。

这三个条件排除全部 \(\lambda\ge10/3\)：

- 在 \(\lambda=10/3\)，第二因子要求 \(40/3\) 为平方。
- 在 \(10/3<\lambda<50/3\)，第一、第二因子分别要求 \(3\lambda/10-1\) 与 \(50/3-\lambda\) 为平方。若 \(v_3(\lambda)\ge0\)，第二个数的赋值为 \(-1\)。若 \(v_3(\lambda)\le-2\)，两数的赋值相差一。若 \(v_3(\lambda)=-1\)，则 \(+16\) 所要求的 \(5-\lambda\) 或 \(\lambda/5-1\) 的赋值为 \(-1\)。
- 在 \(\lambda\ge50/3\)，\(+16\) 要求 \(\lambda=5(1+c^2)\)，第一因子遂要求 \((1+3c^2)/2\) 为平方。若 \(c\) 在 3 处整，模 3 为 2。否则其赋值为负奇数。

故只剩 \(\lambda<10/3\)，三个条件恰为 \(10/3-\lambda,\ 50/3-\lambda,\ 5-\lambda\) 都是有理平方。令 \(x=3\sqrt{10/3-\lambda}\) 即得方框。反向把这三个平方分别用作 \(Y^2\) 的补平方，就直接得到两条高斯范数恒等式。

这确实是一个具体的亏格一选择问题。令 \(u=x+\sqrt{x^2+15}\)、\(v=2u\sqrt{x^2+120}\)，得到
\[
v^2=u^4+450u^2+225,\qquad x=\frac{u-15/u}{2}.
\]
点 \((u,v)=(5,110)\) 给出 \(x=1,\lambda=29/9\)。

## 同一目标上的八个整数正项

取
\[
Y+W\sqrt{29}=(9801+1820\sqrt{29})^n,\qquad Z=3W.
\]
由 \(Y^2-29W^2=1\)，得到两条同时成立的整数恒等式：
\[
\boxed{
\begin{aligned}
t+9&=\left|3(Y+iW)(Y+11iW)\right|^2,\\
t+16&=\left|2(Y+4iW)(2+5iZ)\right|^2.
\end{aligned}}
\]
与六个原多项式恒等式合用，八个偏移为
\[
\{0,5,9,16,17,18,26,29\}.
\]
在 \(n=1,\ Z=5460\) 的小型坐标对照中，\(+9\) 的坐标为 \((178869603,642161520)\)，\(+16\) 为 \((-397448796,535163720)\)。完整负门在下方实际指数类 \(n=R+Mk,\ k\ge0\) 上成立。27 行使用显式惰性素数的赋值一，其余 20 行使用 \(64\mid t\) 或 \(p^4\mid t\)，\(p=3,7,11\)。部分负式采用了不同的见证素数，\(e=73\) 保留原余数。

新族在模 23 下固定 \(Z=19\)，使 Pell-150 所需的 \(1+(50/3)Z^2\equiv7\) 和 Pell-250 所需的 \(1+250Z^2\equiv22\) 都非平方。由于 \(t\) 随 \(Z^2\) 严格递增，这也证明了目标 \(t\) 不相交。

下方最后一组证书还给出新族的**统一公式边界**：在 \(0\le h\le44\) 内，以合法指数平移后，再作任意整数幂覆盖，函数域中的统一范数偏移恰为这八个。每个出局偏移都有一个模 \(p^2\) 的奇阶点，给出精确赋值一。合法平移也有奇阶，因此该点可沿任意二次幂覆盖取原像。对剩余奇次数覆盖，向下取范数即可下降。这个边界仍允许孤立整数点出现额外表示。

## 独立内联复验

```python
from math import gcd, isqrt

R = 64098844271224292768182906498995100631730400250360817374431206372243434172569654265283474045279803595350999254197040
M = 183281618168257783784848912553768458289965175268648548028698265710479339561682118160092121730914621956177173154126561440

def power(a,n,q):
    def mul(a,b):
        y,w=a
        x,z=b
        return (y*x+29*w*z)%q,(y*z+w*x)%q
    b=(1,0)
    while n:
        if n&1:
            b=mul(b,a)
        a=mul(a,a)
        n//=2
    return b

def pell(n,q):
    return power((9801,1820),n,q)

def t(z):
    return 500*z**4+180*z*z

def norm(a,b):
    return a*a+b*b

def prime(p):
    return p>1 and all(p%i for i in range(2,isqrt(p)+1))

def vp(n,p):
    e=0
    while n%p==0:
        n//=p
        e+=1
    return e

assert 1+15==4**2 and 1+120==11**2 and 30-1==29
assert 110**2==5**4+450*5**2+225
Y,W=9801,1820
Z=3*W
assert Y*Y-29*W*W==1
assert (3*(Y*Y-11*W*W),36*Y*W)==(178869603,642161520)
assert (4*Y-40*W*Z,10*Y*Z+16*W)==(-397448796,535163720)
assert norm(178869603,642161520)==t(Z)+9
assert norm(-397448796,535163720)==t(Z)+16

base={0,5,17,18,26,29}
for z in range(5):  # 多项式等式的次数至多四
    a,b=20*z*z,10*z*z
    pairs=((a-6*z,b+12*z),(a-4*z+2,b+8*z+1),(a+4,b+1),
           (a+3,b+3),(a+5,b-1),(a+2,b+5))
    assert [norm(*g)-t(z) for g in pairs]==sorted(base)

assert 0<R<M and R%16==M%16==0
forms={(1,e) for e in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms|={(2,e) for e in range(-31,90,4)}
rows=(
 (2,73,4259),(2,-19,19),(1,34,1907),(1,36,23),(2,53,227),
 (2,9,587),(1,37,107),(2,85,59),(2,89,383),(2,-31,31),
 (2,29,163),(2,37,719),(2,41,431),(2,45,2467),(1,41,103),
 (2,-23,283),(2,61,331),(2,5,1123),(2,65,223),(1,40,439),
 (2,1,179),(2,13,1523),(1,32,347),(2,25,1019),(2,81,1447),
 (2,49,23),(2,17,1399))
assert len(forms)==47 and len(rows)==27
for c,e,p in rows:
    q=p*p
    assert prime(p) and p%4==3 and pell(M,q)==(1,0)
    a=(c*t(3*pell(R,q)[1])+e)%q
    assert a and a%p==0
    if (c,e)==(2,73):
        assert a==4259*4017

# W 是 4 的倍数，Z=3W，因此 64|t、3^4|t。
assert all(pell(R,p*p)==pell(M,p*p)==(1,0) for p in (7,11))
for c,e in forms-{(c,e) for c,e,_ in rows}:
    j=vp(e,2)
    assert (j<=4 and e//2**j%4==3) or any(vp(e,p) in (1,3) for p in (3,7,11))
print("47 negative gates and unchanged e=73:",4259*4017)

for p,a,b,z,f in ((23,50,3,19,7),(23,250,1,19,22),(1907,125,1,23,1288)):
    assert pell(M,p)==(1,0) and 3*pell(R,p)[1]%p==z
    assert (1+a*pow(b,-1,p)*z*z)%p==f and pow(f,(p-1)//2,p)==p-1
print("disjoint from Pell-150, Pell-250 and Pell-125")

panel=((3,0),(7,0),(7,2),(11,0),(11,3),(19,0),(23,0),(23,3),
       (23,7),(23,8),(43,1),(43,14),(67,10),(67,20),(67,22),
       (103,25),(107,11))
bad=set()
for p,s in panel:
    assert prime(p) and p%4==3 and gcd(29,p)==1
    q=p*p
    d=pow(1-29*s*s,-1,q)
    P=((1+29*s*s)*d%q,2*s*d%q)
    h=p-(1 if pow(29,(p-1)//2,p)==1 else -1)
    two=h&-h
    assert R%two==M%two==0
    assert power(P,p*(h//two),q)==(1,0)
    value=t(3*P[1])%q
    bad.update(e for e in range(45) if (value+e)%p==0 and (value+e)%q)
good=set(range(45))-bad
assert good==base|{9,16}
print("translated power-cover positives:",sorted(good))
```
