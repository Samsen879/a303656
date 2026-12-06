# Third-offset obstructions and a second Pell-29 phase

Continues #766. The old phase cannot supply +13. Its replacement is another genuine eight-positive progression with unchanged negative gates, but eliminating three obstructions does not prove +13. The illustrative +4/+13 integer coordinates are from a point outside the full protected progression.

**原 Pell-29 冻结族的 \(+13\) 已整段排除。** 在它的全部指数上，\(t+13\) 在 \(23,43,59\) 处都恰有赋值一。对更一般的有理参数，也证明了两个整类障碍：保留指定的 \(107\mid t+37\) 时不能统一加入 \(+1\)，保留指定的 \(23\mid t+36\) 时不能统一加入 \(+13\)。

我另构造了**同一 Pell-29 曲线上的第二条实际八正指数类**。它保住全部 47 个负门和 \(e=73\) 的原余数，同时避开上述三个 \(+13\) 阻断。新类的 \(t+13\) 仍未判定，原九正族的第十项也仍未取得。

## 三重选参的精确条件

沿用 \(Y^2=1+\lambda Z^2\)。统一保留 \(+9,+16\) 给出
\[
\lambda=\frac{30-x^2}{9},\qquad 0<x^2<30,\qquad
x^2+15,\ x^2+120\in\mathbb Q^2.
\]
在此基础上，两个备选偏移的**直接函数域**条件分别为
\[
\begin{array}{c|l}
h & t+h\text{ 成为统一高斯范数的额外条件}\\ \hline
1 & x^2+780+180\sqrt{19}\in\mathbb Q(\sqrt{19})^2\\
13 & x^2+60,\ x^2+60/13\in\mathbb Q^2 .
\end{array}
\]

推导仍用简单零点的剩余域。对 \(+1\)，两个 \(Z^2\) 根为 \(-q_\pm\)，其中 \(q_\pm=(9\pm2\sqrt{19})/50\)。\(q_\pm\) 的二次范数是 \(1/500\)，所以 \(\mathbb Q(\sqrt{19},\sqrt{-q_\pm})\) 缺少 \(i\)。加入 \(Y\) 后，此处成为分裂零点恰当且仅当 \(\lambda q_\pm-1\) 在该域是平方。因为 \(\lambda<10/3\)，在至少一个实嵌入下 \(\lambda q_\pm-1<0\)。因此平方只能来自 \(-q_\pm\) 乘实子域中的平方，等价于 \(1/q_\pm-\lambda\) 为平方，乘上 9 即得表中条件。对 \(+13\)，两个 \(q\) 是 \(1/10,13/50\)，均落在同一低分支。反向，所有未分裂零点的赋值均为偶数，极点的阶也是偶数。有理参数点 \(Z=0\) 上的值分别为 1、13，都是高斯范数，故常数因子也满足。

这还能用于**固定整数尺度的有限选参**。若 \(Z=SW,\ Y^2-DW^2=1\)，取 \(r=Sx\)。必有 \(r\in\mathbb Z\)，而
\[
r^2+15S^2,\qquad r^2+120S^2
\]
都必须是整数平方。第一式可通过分解 \(15S^2\) 的差平方枚举全部候选，无须扫 Pell 指数。特别地，\(S=3\) 时唯一可同时统一给出 \(+9,+16\) 的正整数 \(D\) 是 29。若还要统一给出 \(+13\)，任何尺度都必须满足 \(13\mid S\)，否则 \(r^2+(60/13)S^2\) 的 13 进赋值为 \(-1\)。

## 两条指定负门为什么阻止增项

在惰性 \(p\) 处，若 \(Z\) 是单位，则 \(x\) 必须 \(p\)-整。否则 \(1+(30-x^2)Z^2/9\) 的首项是 \(-x^2Z^2/9\)，不能成为 \(Y^2\)。

- **\(107\mid t+37\)** 强制 \(Z^2\equiv23\bmod107\)。同时要求 \(x^2,x^2+15,x^2+120,Y^2\) 的模平方条件后，\(x^2\) 只剩 \(\{1,10,12,14,49,87,92\}\)。由于 \(\sqrt{19}\equiv\pm33\bmod107\)，这七类没有一类能让 \(780+x^2\pm180\cdot33\) 同时为平方。
- **\(23\mid t+36\)** 强制 \(Z^2\equiv16\bmod23\)。同样筛得 \(x^2\in\{1,3,8\}\)，三者加 60 后都非平方，因此排除直接 \(+13\)。

这两个障碍适用于保留指定素数见证的有理参数。**\(e=73\) 自身不排除任一候选。** 在 4259 处，\(Z^2\equiv3496\)，选 \(x^2\equiv1\) 可通过 \(+1\) 的局部平方条件，选 \(x^2\equiv33\) 可通过 \(+13\) 的条件。所用平方剩余均为单位，\(Z^2\) 还可提升到原来 \(4259\cdot4017\bmod4259^2\) 的精确余数。

## 同一目标的坐标对照与新指数类

Pell-29 种子 \(n=1\) 上，\(Z=5460,\ t=444365752646088000\)。除了同一 \(t\) 上原有的八项，还有
\[
t+4=640162002^2+185898800^2,\qquad
t+13=251872962^2+617191837^2.
\]
这是真正的同目标坐标对照，但该点不满足完整筛门。事实上 \(t+36=430672944^2+508808970^2\)，且 \(e=73\) 也不满足原余数。

对实际筛门，下面的新 \(R+Mk\) 改用 \(719\) 见证 \(t+36\)，并在 \(23,43,59\) 上使 Pell 点为单位元。于是 \(t+13\equiv13\) 于这三个素数，同时 \(+9,+16\) 的整数恒等式和全部 47 个负门仍然成立。这条类与原类的目标在模 23 下已不同。它消除了三个已知阻断，尚未提供第九个正项的坐标。

## 独立复验

```python
from math import isqrt

R0=64098844271224292768182906498995100631730400250360817374431206372243434172569654265283474045279803595350999254197040
M0=183281618168257783784848912553768458289965175268648548028698265710479339561682118160092121730914621956177173154126561440
R=65396421571633785192988665795799908976761183832315208965600461190487137424689259487378897397395758565835217697830340
M=773907807641020057780009262531832291005138444959113164889440712048735469690575180412179232966502654800735695276005814074240

def pell(n,q):
    def mul(a,b):
        y,w=a
        x,z=b
        return (y*x+29*w*z)%q,(y*z+w*x)%q
    a,b=(1,0),(9801,1820)
    while n:
        if n&1:
            a=mul(a,b)
        b=mul(b,b)
        n//=2
    return a

def t(z):
    return 500*z**4+180*z*z

def T(n,q):
    return t(3*pell(n,q)[1])%q

def prime(p):
    return p>1 and all(p%i for i in range(2,isqrt(p)+1))

def candidates(c,e,p):
    sq={i*i%p for i in range(p)}
    zs={z for z in sq if (c*(500*z*z+180*z)+e)%p==0}
    assert 0 not in zs
    a=[a for a in sq if (a+15)%p in sq and (a+120)%p in sq
       and any((1+(30-a)*pow(9,-1,p)*z)%p in sq for z in zs)]
    return zs,sorted(a)

zs,C=candidates(1,37,107)
assert zs=={23} and C==[1,10,12,14,49,87,92]
sq={i*i%107 for i in range(107)}
assert 33**2%107==19
assert all(not all((780+a+s*180*33)%107 in sq
                   for s in (-1,1)) for a in C)
zs,C=candidates(1,36,23)
assert zs=={16} and C==[1,3,8]
assert all((a+60)%23 not in {i*i%23 for i in range(23)} for a in C)

# e=73 a lui seul permet les deux tests locaux, avec des unités.
p=4259
sq={i*i%p for i in range(1,p)}
zs,C=candidates(2,73,p)
assert zs=={3496} and {1,33}<=set(C)
assert 1136**2%p==19
assert all((781+s*180*1136)%p in sq for s in (-1,1))
assert 93 in sq and (33+60*pow(13,-1,p))%p in sq
assert all((1+(30-a)*pow(9,-1,p)*3496)%p in sq for a in (1,33))
a=3496
f=1000*a*a+360*a+73
b=a+p*((4017-f//p)*pow((2000*a+360)%p,-1,p)%p)
assert (1000*b*b+360*b+73)%(p*p)==p*4017

for p,h in ((23,36),(107,37)):
    a=(T(R0,p*p)+h)%(p*p)
    assert pell(M0,p*p)==(1,0) and a and a%p==0
for p,v in ((23,9),(43,21),(59,3)):
    q=p*p
    assert prime(p) and p%4==3 and pell(M0,q)==(1,0)
    assert (T(R0,q)+13)%q==v*p
    assert pell(R,p)==pell(M,p)==(1,0)
    assert (T(R,p)+13)%p==13
print("two direct obstructions; three native blockers removed")

t0=t(5460)
assert t0==444365752646088000
for h,a,b in ((4,640162002,185898800),(13,251872962,617191837),
              (9,178869603,642161520),(16,-397448796,535163720),
              (36,430672944,508808970)):
    assert a*a+b*b==t0+h
assert (2*t0+73)%(4259**2)==8362993

forms={(1,h) for h in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms|={(2,h) for h in range(-31,90,4)}
rows=(
 (2,73,4259),(1,34,1907),(2,53,227),(2,9,587),(1,36,719),
 (2,-19,19),(1,37,107),(2,85,1019),(2,37,83),(1,40,439),
 (2,41,431),(2,45,2467),(2,1,179),(2,13,1523),(2,89,383),
 (2,5,1123),(2,-23,23),(2,29,127),(2,49,347),(1,32,31),
 (2,-31,1447),(2,17,1399),(2,25,751),(2,61,103),
 (2,65,223),(2,81,2459),(1,41,419))
assert 0<R<M and 9801**2-29*1820**2==1 and 1820%4==0
assert len(forms)==47 and len(rows)==27
for c,h,p in rows:
    q=p*p
    a=(c*T(R,q)+h)%q
    assert prime(p) and p%4==3 and a and a%p==0
    assert pell(M,q)==(1,0)
    if (c,h)==(2,73):
        assert a==4259*4017

def vp(n,p):
    v=0
    while n%p==0:
        n//=p
        v+=1
    return v

assert all(pell(R,p*p)==pell(M,p*p)==(1,0) for p in (7,11))
for c,h in forms-{(c,h) for c,h,_ in rows}:
    j=vp(h,2)
    assert (j<=4 and h//2**j%4==3) or any(vp(h,p) in (1,3) for p in (3,7,11))
print("new eight-positive progression: 47 gates, e=73 =",4259*4017)
```
