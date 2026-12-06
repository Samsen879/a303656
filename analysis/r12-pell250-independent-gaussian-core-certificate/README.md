# A second Gaussian certificate for the Pell-250 tenth offset

This route is independent of the discriminant in #745. The exact positive with a nonsquare discriminant is off-orbit; the original frozen family still has no ten-positive witness. The sample on-orbit is a genuine negative for this offset, with all 47 previous negative gates independently replayed.

在原冻结 Pell-250 轨道上，我得到了一套**独立于 \(\Delta\) 的高斯坐标证书**，以及两条适用于全部指数的平方自由核下界。离轨对照在 \(v_{79}(A)=2\) 且 \(\Delta\) 非平方时确实恢复了整数坐标。原冻结族中还没有找到第十个正项。

## 1. 一次高斯 gcd 恢复整数坐标

沿用 \(m=R+Mk\)、\(\beta^{2m}=Y+Z\sqrt{250}\)、\(U=Z/3\)。原式给出
\[
Y^2=1+2250U^2,\qquad
A=1+30U^2,\quad B=1+150U^2,\quad t+9=9AB.
\]
其中 \(\gcd(A,B)=1\)，且
\[
Y^2+74=75A,\qquad Y^2+14=15B.
\]
在冻结轨道上 \(\gcd(Y,AB)=1\)。若素数同时整除 \(Y,A\)，只能是 37。然而 \(Y=2\operatorname{Re}(\beta^m)^2-1\)，而 2 在模 37 下非平方。对 \(Y,B\)，唯一可能的奇素数是 7，原保护条件给出 \(B\equiv1\bmod7\)。

取任何已验证的平方移除 \(A=a s^2,\ B=b v^2\)。若能给出一个整数 \(J\) 满足
\[
\boxed{J^2\equiv74\pmod a,\qquad J^2\equiv14\pmod b,}
\]
就有
\[
\boxed{t+9=\left|\,3sv\,\gcd_{\mathbb Z[i]}(ab,J+iY)\,\right|^2.}
\]
因为 \(Y\) 在模 \(ab\) 下是单位，\(J/Y\) 是 \(-1\) 的平方根。每个 \(p^f\parallel ab\) 因此分裂，且两个共轭高斯素因子中恰有一个方向能整除 \(J+iY\)，其赋值至少为 \(f\)。高斯 gcd 的范数恰为 \(ab\)。验证只需整除、模平方和欧几里得算法。取 \(a,b\) 为真正的平方自由核时，条件也必要：若 \(9AB\) 为两平方和，则核中的每个素数都分裂，模 \(ab\) 的 \(-1\) 平方根乘 \(Y\) 就是所需 \(J\)。

**严格对照。** 取离轨 \(U=21680\)，则 \(A=14100672001,\ B=70503360001\)，且 \(v_{79}(A)=2\)。用 \(a=13369,\ b=B,\ s=79\cdot13,\ v=1\)。模 \(a,b\) 分别取 \(Y\) 的余数 \(5230,9186658946\)，取 \(J\) 的余数 \(4354,13190304398\)，得到
\[
9AB=75707601372^2+56706806325^2.
\]
同一输入的 \(\Delta=20035996820774284\) 非平方。这个实例满足证书所用的真正模根条件，而 \(1+2250U^2\) 非平方，因此它明确属于离轨对照。

## 2. 冻结轨道上的平方自由核障碍

记 \(d_A=\operatorname{sf}(A),\ d_B=\operatorname{sf}(B)\)，其中 \(\operatorname{sf}\) 为去掉最大平方因子后的核。对**每个**原冻结指数 \(m=R+Mk\)，有
\[
\boxed{
d_A>\frac{m}{4\cdot10^{14}(\log m)^3},
\qquad
d_B>\frac{m}{2\cdot10^{15}(\log m)^3}.
}
\]
特别地，全部冻结指数均满足 \(d_A>10^{94}\)、\(d_B>10^{93}\)。所以去平方后任一侧只留下小块的整类分解均被排除，包括两侧都由分裂素数组成的情况。这些下界与 \(v_{79}(A)\) 和 \(\Delta\) 无关。

证明利用两条**固定小负范数**方程。若 \(A=d_A s^2,\ B=d_B v^2\)，则
\[
N_{\mathbb Q(\sqrt{3d_A})}(Y+5s\sqrt{3d_A})=-74,\qquad
N_{\mathbb Q(\sqrt{15d_B})}(Y+v\sqrt{15d_B})=-14.
\]
两字段的判别式分别为 \(12d_A,60d_B\)，因为 \(A,B\) 都与 15 互素且两核均为 \(1\bmod8\)。

统一记正嵌入为 \(\xi\)，范数为 \(-K\)，其中 \(K=74\) 或 \(14\)。令 \(\omega=\beta^2,\ X=\omega^m\)。精确等式
\[
\xi=X+X^{-1}+K/\xi
\]
给出 \(0<\xi/X-1<75/X^2\)，同时处理了线性型的非零性。用该字段任意正范数一单位 \(\epsilon\) 写 \(\xi=\theta\epsilon^j\)，取最近整数幂使 \(|\log(\theta/\sqrt K)|\le r/2\)，其中 \(r=\log\epsilon\)。这样 \(\theta\) 仍为代数整数，\(4\,\mathrm h(\theta)\le2\log K+r\)，且 \(0\le j\le81m\)。在次数至多四的实合成域中，Matveev 的三个高度参数可取 \(2r,2\log\omega,r+9\)。定理系数小于 \(6\cdot10^{12}\)。利用 \(m\ge R\)、\(\log R>250\) 与上面的误差，得到
\[
\frac m{\log m}<1.3\cdot10^{13}r(r+9).
\]
[Matveev 原文](https://www.mathnet.ru/eng/im314)、[实乘积版本，定理 2.1](https://real.mtak.hu/104757/1/AMI_50_from131to144.pdf)

取最小正范数一单位。实二次类数公式给出 \(r\le\sqrt f\,L(1,\chi_f)\le\sqrt f(\log f+2)\)，其中 \(f=12d_A\) 或 \(60d_B\)。第二个不等式来自首周期调和和及绝对值至多一的尾。记右端为 \(r_0>9\)，则 \(r(r+9)<2r_0^2\)。当 \(d\le m\)，有 \(\log f+2<(26/25)\log m\)，代入即得所报两界。当 \(d>m\)，相应下界自动满足。 [实二次类数公式，式 (1)](https://link.springer.com/article/10.1007/s00605-026-02202-5)

## 3. 哪些参数公式整族失败

固定有理函数 \(J=F(U,Y)\) 至多在有限多个冻结指数上给出第 1 节的证书，即使允许实际分母随指数变化。证明只需以下两个精确的剩余域：
\[
\begin{aligned}
\mathbb Q[U,Y]/(Y^2-1-2250U^2,\ A)&\cong\mathbb Q(\sqrt{-30},\sqrt{-74}),\\
\mathbb Q[U,Y]/(Y^2-1-2250U^2,\ B)&\cong\mathbb Q(\sqrt{-6},\sqrt{-14}).
\end{aligned}
\]
两者的实二次子域为 \(\mathbb Q(\sqrt{555})\) 和 \(\mathbb Q(\sqrt{21})\)，分别缺少 \(\sqrt{74}\) 和 \(\sqrt{14}\)。写 \(F=P/Q\)，在原 Pell 坐标环中消掉分子分母共同的 \(A,B\) 因子。然后 \(P^2-74Q^2\) 和 \(P^2-14Q^2\) 在各自剩余域都非零。分别清常数分母并取四次域范数，得到两个固定非零整数。若某冻结点的 \(J\) 是合格整数，第一整数必被 \(d_A\) 整除，第二个必被 \(d_B\) 整除。理由是模对应核代入原 \(U,Y\) 后，四个共轭因子中至少一个为零。此论证使用交叉相乘，允许实际 \(Q\) 与核有公因子。第 2 节遂给出有限性。

例如，允许系数随指数变化的仿射分式 \(J=(rY+s)/v\)，\(v\ne0\)，也必须满足
\[
d_B\mid \bigl(s^2-14(r^2+v^2)\bigr)^2+56r^2s^2.
\]
右端非零且至多 \(897\max(|r|,|s|,|v|)^4\)。因此系数绝对值同时不超过 \(10^{22}\) 的**所有**仿射分式在整个冻结轨道上均失败。未排除的路线是从实际大核中构造会随指数增长的根证书。

## 内联复验

以下脚本验证离轨坐标、原生反控 \(k=18160658398237794025414\) 的 \(v_{79}(A)=2,\ v_{1525331}(B)=1\)，以及未改动的全部 47 个负门。原 \(e=73\) 余数仍为 \(4259\cdot4017\bmod4259^2\)。

```python
from fractions import Fraction as Q
from math import gcd, isqrt

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
beta = (39480499, 2496966)

def mul(z,w,d=-1):
    a,b = z
    c,f = w
    return a*c+d*b*f, a*f+b*c

def norm(z):
    return z[0]**2+z[1]**2

def ggcd(z,w):
    while w != (0,0):
        n = norm(w)
        a,b = mul(z,(w[0],-w[1]))
        q = (2*a+n)//(2*n),(2*b+n)//(2*n)
        a,b = mul(w,q)
        z,w = w,(z[0]-a,z[1]-b)
    return z

def crt(x,y,a,b):
    return x+a*((y-x)*pow(a,-1,b)%b)

U = 21680
A,B = 1+30*U*U,1+150*U*U
a,b,s = 13369,70503360001,79*13
Y = crt(5230,9186658946,a,b)
J = crt(4354,13190304398,a,b)
assert A==a*s*s and B==b and A%79**3 != 0
assert gcd(Y,a*b)==1 and (Y*Y+74)%a==(Y*Y+14)%b==0
assert (J*J-74)%a==(J*J-14)%b==0
W = 1+2250*U*U
assert (Y*Y-W)%(a*b)==0 and isqrt(W)**2 != W
z = ggcd((a*b,0),(J,Y))
pair = tuple(3*s*x for x in z)
assert pair==(75707601372,56706806325) and norm(pair)==9*A*B
T = 5*A//79**2
delta = 157*T*T+152*T-1
assert delta==20035996820774284
assert delta-isqrt(delta)**2==1020795
print("off-orbit coordinates:", pair, "nonsquare Delta:", delta)

def pell(e,n):
    a,b = (1,0),beta
    while e:
        if e&1:
            a = tuple(x%n for x in mul(a,b,250))
        b = tuple(x%n for x in mul(b,b,250))
        e //= 2
    return a

def point(k,n):
    return pell(2*(R+M*k),n)

def target(z):
    return 500*z**4+180*z*z

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

assert beta[0]**2-250*beta[1]**2==1 and beta[1]%2==0
fixed = (3,7,11,19,23,31)
assert all(pell(R,p*p)==pell(M,p*p)==(1,0) for p in fixed)
assert pow(2,18,37)==36
k,p = 18160658398237794025414,1525331
assert prime(p) and p%4==3
Z = point(k,p*p)[1]
assert (50*Z*Z+3)%(p*p)==19790*p
Z = point(k,79**3)[1]
assert (1+30*(Z*pow(3,-1,79**3))**2)%79**3==34*79**2

forms = {(1,e) for e in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms |= {(2,e) for e in range(-31,90,4)}
rows = (
 (1,32,2467),(1,34,563),(1,36,443),(1,37,2143),(1,40,463),(1,41,283),
 (2,1,487),(2,5,307),(2,9,163),(2,13,331),(2,17,479),(2,25,151),
 (2,29,643),(2,37,227),(2,41,467),(2,45,787),(2,49,1051),(2,53,751),
 (2,61,431),(2,65,359),(2,73,4259),(2,81,347),(2,85,211),(2,89,587))
for c,e,p in rows:
    n=p*p
    assert prime(p) and p%4==3 and pell(M,n)==(1,0)
    w=(c*target(point(0,n)[1])+e)%n
    assert w and w%p==0
    if (c,e)==(2,73):
        assert w==4259*4017

def vp(n,p):
    v=0
    while n%p==0:
        n//=p
        v+=1
    return v

for c,e in forms-{(c,e) for c,e,_ in rows}:
    v=vp(e,2)
    assert (v<=4 and e//2**v%4==3) or any(vp(e,p) in (1,3) for p in fixed)
assert len(forms)==47
print("native B obstruction and all 47 negative gates verified")

assert 2**387<R<2**388
assert 2**26<beta[0]+15*beta[1]<beta[0]+16*beta[1]<2**27
assert Q(7,5)*30**6*81*Q(7,4)*16*Q(12,5)<6*10**12
assert 2*6*10**12*Q(26,25)+1<13*10**12
for F,C,d0 in ((12,4*10**14,10**94),(60,2*10**15,10**93)):
    assert 2*13*10**12*F*Q(26,25)**2<C
    assert C*d0*272**3<R
assert 897*10**88<10**93
print("squarefree and affine exclusion margins verified")
```
