# A separate Pell-150 seven-positive family

The new Pell-150 target is an actual integer family and has the +9 representation with the same 47 excluded shifts. It is disjoint from the original nine-positive family, so the +9 result does not augment that family. The bounded uniform function-field lists do not constrain all isolated integer values. For each local exclusion, work in the open neighborhood of the lifted rational witness with exact valuation one and choose a point avoiding any poles of a hypothetical identity.

构造了一个**与原冻结族不相交的 Pell-150 整数族**。它在每个指数上给出七个正项，其中包括 \(t+9\)，并保留原来的 47 个负门及 \(e=73\) 的精确余数。也完成了两个 Pell 族在 \(0\le h\le44\) 上的函数域范数分类，分类对各自冻结平移后的任意整数幂覆盖都成立。**原九正族的第十项仍未取得。**

## 新的整数构造

取
\[
Y+W\sqrt{150}=(49+4\sqrt{150})^n,\qquad
Z=3W,\qquad t=500Z^4+180Z^2.
\]
原 \(+9\) 的两个因子现在满足
\[
A=1+30W^2=\frac{Y^2+4}{5},\qquad B=1+150W^2=Y^2.
\]
所以得到独立于原 Pell-250 判别式的恒等式
\[
\boxed{t+9=\left|\frac{3Y(Y+2i)}{1+2i}\right|^2.}
\]
当 \(n\) 为偶数时，\(Y\equiv1\bmod5\)，两坐标 \(3Y(Y+4)/5\) 与 \(6Y(1-Y)/5\) 都是整数。小型精确正控取 \(n=1\)，此时 \(Z=12\)，将 \(Y\) 换号即可得到 \(t+9=1323^2+2940^2\)。

下方的 \(n=R+Mk\) 是拼合后的实际新指数类，\(k\ge0\)。它使用原来的 47 个负式，部分负式改用不同的已知惰性素数见证。27 行逐一给出精确赋值一，另 20 行由 \(64\mid t\) 或 \(p^4\mid t\) 于 \(p=3,7,11\) 处理。整条类上仍有
\[
2t+73\equiv 4259\cdot4017\pmod{4259^2}.
\]
故实际七正偏移为 \(\{0,5,9,17,18,26,29\}\)。

新族与三个旧族在目标 \(t\) 上严格不相交。等 \(t\) 会强制等 \(Z^2\)，而相应旧 Pell 方程的右侧在新族上遇到以下非平方剩余：

| 旧参数的必要平方 | 模素数 | 新族 \(Z\bmod p\) | 右侧非平方剩余 |
|---|---:|---:|---:|
| \(1+250Z^2\) | 163 | 16 | 105 |
| \(1+125Z^2\) | 211 | 204 | 7 |
| \(1+(100/3)Z^2\) | 1399 | 1310 | 556 |

## 两个参数族的完整函数域分类

记 \(T=(y,w)\) 为 \(y^2-Dw^2=1\) 上的变量点，群运算由二次环乘法给出。在各自已验证的指数类中，先以对应 Pell 单位的固定整数幂平移 \(T\)，再允许任意正整数幂覆盖。以下表格给出 \(t(Z)+h\) 在该有理函数域中为高斯范数的**全部** \(0\le h\le44\)。

| 模型 | 目标坐标 | 全部统一范数偏移 |
|---|---|---|
| 新 Pell-150 | \(Z=3w(T)\) | \(0,5,9,17,18,26,29\) |
| 原 Pell-250 | \(Z=w(T^2)\) | \(0,1,5,13,16,17,18,26,29\) |

排除的证明使用奇阶局部点。对每个出局的 \(h\)，下表代码中的有限证书给出惰性素数 \(p\) 及一个模 \(p^2\) 的奇阶点 \(P\)，使 \(v_p(t(Z(P))+h)=1\)。每个合法平移点 \(C\) 在这些模数上也有奇阶，因为冻结指数能整除对应范数一群的 2 主部。故对任意 \(a\ge0\)，\(C^{-1}P\) 在奇阶子群中都有 \(2^a\) 次根。该根通过有理参数 \(s=w/(y+1)\) 提升到一个真正有理点，仍给出赋值一，排除二次幂覆盖上的函数域范数。

覆盖次数的剩余奇因子也不能改变结论。奇次数函数域扩张中若基域元素成为高斯范数，向下取范数便使该元素的奇次幂成为高斯范数，再除去平方即可。这就覆盖全部整数幂。正向由原六个多项式恒等式、新 \(+9\) 恒等式及原 Pell-250 的 \(+1,+13,+16\) 恒等式给出。**分类约束统一公式，孤立整数值仍可有附加范数表示。**

## 独立内联复验

标准库脚本核验实际指数类、全部 47 个负门、三个不相交证书和两张分类表。原 \(e=73\) 余数为 \(17108403=4259\cdot4017\)。

```python
from fractions import Fraction as Q
from math import gcd, isqrt

R = 230440496724844249130362289009522543243672347904841595001205504437894454185045498613405298176
M = 246565885945030389352973252606985563009577692597855070655480048153734685784806050668113777839600
RF = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
MF = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400

def power(D,x,n,p):
    def mul(a,b):
        y,w=a
        u,v=b
        return (y*u+D*w*v)%p,(y*v+w*u)%p
    a=(1,0)
    while n:
        if n&1:
            a=mul(a,x)
        x=mul(x,x)
        n//=2
    return a

def pell(n,p):
    return power(150,(49,4),n,p)

def t(z):
    return 500*z**4+180*z*z

def vp(n,p):
    s=0
    while n%p==0:
        n//=p
        s+=1
    return s

def prime(p):
    return p>1 and all(p%i for i in range(2,isqrt(p)+1))

assert 0<R<M and R%16==M%16==0 and 49**2-150*4**2==1
forms={(1,e) for e in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms|={(2,e) for e in range(-31,90,4)}
rows=(
 (2,73,4259),(2,81,1399),(2,41,163),(2,53,211),(1,34,59),(1,41,2143),
 (2,29,283),(2,49,383),(2,5,167),(1,32,479),(1,36,47),(1,40,443),
 (2,-19,1319),(2,-23,23),(2,37,643),(2,1,227),(1,37,359),
 (2,65,19),(2,89,1439),(2,9,59),(2,17,107),(2,25,47),
 (2,61,431),(2,45,487),(2,85,787),(2,-31,31),(2,13,907))
for c,e,p in rows:
    q=p*p
    assert prime(p) and p%4==3 and pell(M,q)==(1,0)
    a=(c*t(3*pell(R,q)[1])+e)%q
    assert a and a%p==0
    if (c,e)==(2,73):
        assert a==4259*4017

# W est divisible par 4, Z=3W, donc 64|t et 3^4|t.
# Pour p=7,11, ces identités donnent également p^4|t.
assert all(pell(R,p*p)==pell(M,p*p)==(1,0) for p in (7,11))
assert len(forms)==47 and len(rows)==27
for c,e in forms-{(c,e) for c,e,_ in rows}:
    j=vp(e,2)
    assert (j<=4 and e//2**j%4==3) or any(vp(e,p) in (1,3) for p in (3,7,11))
print("47 gates, e=73:",4259*4017)

def norm(a,b):
    return a*a+b*b

base={0,5,17,18,26,29}
for z in range(5):
    x,y=20*z*z,10*z*z
    pairs=((x-6*z,y+12*z),(x-4*z+2,y+8*z+1),(x+4,y+1),
           (x+3,y+3),(x+5,y-1),(x+2,y+5))
    assert [norm(*g)-t(z) for g in pairs]==sorted(base)
assert norm(1323,2940)==t(12)+9
assert pell(R,5)[0]==pell(M,5)[0]==1
for y in range(5):
    assert norm(y*(y+4),y*(2-2*y))==5*y*y*(y*y+4)

# 清分母后的次数至多 16，17 个有理点核对原三条恒等式。
for s in range(17):
    H=1-250*s*s
    y,w=Q(1+250*s*s,H),Q(2*s,H)
    z=2*y*w
    assert norm(20000*w**4+280*w*w,10000*w**4-360*w*w-1)==t(z)+1
    assert norm(1400*w**3*y-40*w*w-4,200*w**3*y+20*w*y+280*w*w)==t(z)+16
    assert norm((-6*y*y+16*y+15)/25,(-8*y*y-12*y+20)/25)==1+10*z*z
    assert norm(200*w*w+2,-100*w*w+3)==13+50*z*z
    assert (1+10*z*z)*(13+50*z*z)==t(z)+13

for p,a,b,z,f in ((163,250,1,16,105),(211,125,1,204,7),
                  (1399,100,3,1310,556)):
    assert pell(M,p)==(1,0) and 3*pell(R,p)[1]%p==z
    assert (1+a*pow(b,-1,p)*z*z)%p==f and pow(f,(p-1)//2,p)==p-1

def surviving(D,c,a,R,M,panel):
    bad=set()
    for p,s in panel:
        assert prime(p) and p%4==3 and gcd(D,p)==1
        q=p*p
        den=pow(1-D*s*s,-1,q)
        P=(1+D*s*s)*den%q,2*s*den%q
        order=p-(1 if pow(D,(p-1)//2,p)==1 else -1)
        two=order&-order
        assert R%two==M%two==0
        assert power(D,P,p*(order//two),q)==(1,0)
        z=c*power(D,P,a,q)[1]
        bad.update(h for h in range(45) if (t(z)+h)%p==0 and (t(z)+h)%q)
    return set(range(45))-bad

P150=((7,0),(11,0),(11,3),(19,0),(19,2),(19,6),(19,7),(19,9),
      (23,1),(23,4),(23,6),(23,9),(43,0),(43,1),(43,13),(43,19),
      (47,17),(59,20),(59,24),(67,31),(167,20),(179,42))
P250=((3,0),(7,0),(11,0),(11,1),(19,0),(19,9),(23,1),(31,8),
      (31,9),(31,10),(31,11),(31,13),(31,15),(43,0),(59,23),
      (67,8),(67,23),(179,2))
a=surviving(150,3,1,R,M,P150)
b=surviving(250,1,2,RF,MF,P250)
assert a==base|{9} and b==base|{1,13,16}
print("translated power-cover offsets:",sorted(a),sorted(b))
```
