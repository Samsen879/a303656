# Quantify the height required by a moving Gaussian direction

Explicit uniform lower bound for the variable denominator/numerator product in the genus-three shared norm cover. Two aligned square classes get stronger exponential height bounds. Only a necessary condition; all 47 gates replayed.

对两条受保护的 Pell-29 指数类，得到一个适用于**随指数变化的 \(K\)** 的下界。设 \(m\) 为实际 Pell 指数，\(K=a/b>0\) 为既约分数。若差范数覆盖
\[
V^2=4K(t+4)-(K-9)^2
\]
在该目标上有有理点，则
\[
\boxed{\quad ab>\frac{m}{10^{16}(\log m)^3}.\quad}
\]
因此，若 \(t+4,t+13\) 同时有整数两平方坐标，**每一种**高斯坐标差的范数 \(K\) 都大于 \(3\cdot10^{92}\)。这个界不依赖选用哪个坐标方向，也不依赖筛外种子。

平方自由类 \(1\) 和 \(29\) 还有指数级下界，见下文。新类的 \(+4,+13\) 仍未判定，未取得第九项。47 个负门及 \(e=73\) 原余数均已复验。

## 把移动判别式配成固定符号的范数

写
\[
Y+W\sqrt{29}=(9801+1820\sqrt{29})^m,\qquad Z=3W,\qquad
X=(9801+1820\sqrt{29})^{2m}.
\]
令
\[
P=ab,\quad H=\max(a,b),\quad S=900W^2+18,\quad
F=25a^2+770ab+2025b^2.
\]
清分母后，\(bV\) 是整数。直接配方得到
\[
\boxed{(5bV)^2-5P S^2=-F.}
\]
取 \(\alpha=\sqrt{5P}\)、\(\xi=5b|V|+\alpha S\)，并记 \(c=450\alpha/29,\ d=144\alpha/29\)。精确的两序列关系为
\[
\xi+\frac F\xi=c(X+X^{-1})+d.
\]
当 \(H\le X\)，利用 \(\xi\ge cX/2,\ F\le2820H^2,\ c^2>1200P,\ P\ge H\)，得
\[
0<\left|\frac{\xi}{cX}-1\right|<\frac7X.
\]
非零性无需区分二次域是否对齐。若 \(\xi=cX\)，精确关系会给出 \(F=c^2+cdX\)，而 \(F,c^2,cd\) 有理，\(cd\ne0\)，\(X\) 非有理。

设 \(D=\operatorname{sf}(5P)>1\)。在 \(\mathbb Q(\sqrt D)\) 的最大整环中任取范数一单位 \(\eta>1\)，记 \(r=\log\eta\)。写 \(\xi=\theta\eta^j\)，取最近整数 \(j\) 使 \(\left|\log(\theta/\sqrt F)\right|\le r/2\)。于是 \(\theta\) 仍为代数整数，\(0\le j\le100m\)。对上面的非零乘积误差，合成域次数至多四，三个 Matveev 高度参数可取
\[
2r,\qquad 2\log((9801+1820\sqrt{29})^2),\qquad r+8\log H+50.
\]
最后一个由 \(4\mathrm h(\theta)\le 2\log F+r\) 和 \(c\) 的显式分母得到。实乘积下界与 \(7/X\) 比较，给出更细的结构性界
\[
\boxed{\quad
\frac m{\log m}<3\cdot10^{13}\,r(r+8\log H+50)
\qquad(H\le X,\ D>1).
\quad}
\]
所以即使允许 \(K\) 变化，**固定平方自由类**仍迫使其既约高度至少按 \(\exp(c_Dm/\log m)\) 增长。 [Matveev 原文](https://www.mathnet.ru/eng/im314)、[实乘积形式，定理 2.1](https://real.mtak.hu/104757/1/AMI_50_from131to144.pdf)

为得到开头的统一界，只需考察 \(H\le m\)，否则 \(P\ge H>m\)。对最小范数一单位，实二次类数公式给出 \(r\le2\sqrt D(\log(4D)+2)\)。这里 \(D\le5H^2\) 且 \(\log m>230\)，故 \(r<4.2\sqrt D\log m\)，\(8\log H+50<9\log m\)。代入得
\[
D>\frac{m}{2\cdot10^{15}(\log m)^3}.
\]
因 \(D\le5P\)，即得所报结论。两条指数类的首项均大于 \(10^{16}(3\cdot10^{92})270^3\)，且首项的对数小于 270。用 \(m/(\log m)^3\) 的单调性即可核出数值门槛。 [实二次类数公式，式 (1)](https://link.springer.com/article/10.1007/s00605-026-02202-5)

### 两个对齐平方类的初等加强

- **\(D=1\)**。此时 \(\alpha S\) 和 \(5bV\) 都是整数，平方差 \(F>0\)。因此 \(F\ge2\alpha S-1>15\sqrt P\,X\)。结合 \(F\le2820H^2\) 和 \(P\ge H\)，得到 **\(H^{3/2}>X/200\)**。这也补齐了统一界中 \(D=1\) 的情形。
- **\(D=29\)**。令 \(\zeta=\xi-cX-d=cX^{-1}-F/\xi\)。这次共轭满足 \(\bar\zeta=\zeta+d\)，且 \(29\zeta\) 是代数整数。若 \(\zeta=0\)，会得到 \(F=c^2+cdX^{-1}\)，仍与 \(X\) 非有理矛盾。若 \(H\le X\)，直接估计 \(|\zeta|<223H^2/(\sqrt P X)\)、\(|\bar\zeta|<235\sqrt P\)。非零整范数于是给出 **\(H^2>X/(5\cdot10^7)\)**。若 \(H>X\)，同一结论自动成立。

## 原生算术限制与对照

任何解的既约分母只含 \(1\bmod4\) 的素数，且分子除 3 外也只含这类素数。对奇惰性素数，若它出现在分母，判别式的首项是 \(-K^2\)。若它整除分子且不等于 3，判别式模该素数为 \(-81\)。两种情形都不可能成为平方。2 也不能出现在分母：若 \(v_2(K)<0\)，则 \(D_K/K^2\equiv-1\bmod8\)。再用 \(64\mid t\)，模 256 得
\[
K\bmod32\in\{5,9,25,29\}.
\]
若 \(K\) 是高斯范数，其 3 进赋值只能为 \(0,2,4\)。超过 4 时，\(-81\) 又会给出非平方首项。

原 \(e=73\) 使判别式在 4259 处化为 \(-K^2-112K-81\)。下面的复验给出两个**确实通过该门的候选** \(K=5\) 和 \(K=145\cdot11^2\)，分别属于 \(D=1,29\)。它们也通过模 32 条件，但仍被指数级实高度界排除。另核对了筛外 \(Z=5460\) 的整数及有理旋转坐标，两者确实满足配方恒等式。该种子仍有 \(t+36\) 为范数，不能计作受保护目标。

## 独立复验

```python
from fractions import Fraction as Q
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

def D(K,t):
    return 4*K*(t+4)-(K-9)**2

# 有效界的有理裕量。
for n in (R0,R):
    assert 2**384<n<2**385
    assert 10**16*(3*10**92)*270**3<n
assert 385*7<2700 and 384*2>230*3
assert 2**14<9801+1820*5<9801+1820*6<2**15
assert 28*2>18*3 and 30*7<22*10
assert Q(7,5)*30**6*81*Q(7,4)*16*Q(12,5)<6*10**12
assert 4*6*10**12*Q(26,25)+1<3*10**13
assert 450**2*5>1200*29**2 and 2*2820<5*1200
assert 450**2*5<35**2*29**2 and 144**2*5<12**2*29**2
assert 29**2*223*235<5*10**7 and 2820<15*200
assert Q(21,5)*Q(56,5)*3*10**13<2*10**15

def completed(K,V,W):
    a,b=K.numerator,K.denominator
    S=900*W*W+18
    F=25*a*a+770*a*b+2025*b*b
    assert V*V==D(K,t(3*W)) and (b*V).denominator==1
    assert (5*b*V)**2-5*a*b*S*S==-F

A=(640162002,185898800)
B=(251872962,617191837)
t0=t(5460)
assert sum(x*x for x in A)==t0+4 and sum(x*x for x in B)==t0+13
for C in (B,(Q(3*B[0]-4*B[1],5),Q(4*B[0]+3*B[1],5))):
    u,w=A[0]-C[0],A[1]-C[1]
    completed(Q(u*u+w*w),Q(2*(A[1]*u-A[0]*w)),1820)
assert 430672944**2+508808970**2==t0+36

sq={x*x%256 for x in range(256)}
assert {k%32 for k in range(256) if D(k,0)%256 in sq}=={5,9,25,29}
for rr,mm in ((R0,M0),(R,M)):
    assert pell(mm,4259**2)==(1,0)
    assert (2*T(rr,4259**2)+73)%(4259**2)==4259*4017
    assert T(rr,64)==T(rr,81)==0
    for K,s in ((5,1),(145*11**2,29)):
        assert (5*K)%s==0 and isqrt(5*K//s)**2==5*K//s
        assert K%32 in (5,9,25,29)
        f=D(K,T(rr,4259))%4259
        assert f==(-K*K-112*K-81)%4259 and pow(f,2129,4259)==1
print("completed norm, quantitative constants and local controls verified")

forms={(1,h) for h in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms|={(2,h) for h in range(-31,90,4)}
rows=(
 (2,73,4259),(1,34,1907),(2,53,227),(2,9,587),(1,36,719),
 (2,-19,19),(1,37,107),(2,85,1019),(2,37,83),(1,40,439),
 (2,41,431),(2,45,2467),(2,1,179),(2,13,1523),(2,89,383),
 (2,5,1123),(2,-23,23),(2,29,127),(2,49,347),(1,32,31),
 (2,-31,1447),(2,17,1399),(2,25,751),(2,61,103),
 (2,65,223),(2,81,2459),(1,41,419))
assert len(forms)==47 and len(rows)==27
assert 9801**2-29*1820**2==1 and 1820%4==0
for c,h,p in rows:
    q=p*p
    res=(c*T(R,q)+h)%q
    assert p%4==3 and all(p%j for j in range(2,isqrt(p)+1))
    assert res and res%p==0 and pell(M,q)==(1,0)
    if (c,h)==(2,73):
        assert res==4259*4017

def vp(n,p):
    e=0
    while n%p==0:
        n//=p
        e+=1
    return e

assert all(pell(R,p*p)==pell(M,p*p)==(1,0) for p in (7,11))
for c,h in forms-{(c,h) for c,h,_ in rows}:
    j=vp(h,2)
    assert (j<=4 and h//2**j%4==3) or any(
        vp(h,p) in (1,3) for p in (3,7,11))
print("all 47 gates and e=73 verified")
```
