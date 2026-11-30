# Two marked early norms at ordinary height by a primitive direction

This is a different chart from #765. A genuine pair occurs strictly between H and 2H and retains the six same reads. It is not an ordinary-height triple. The third criterion is explicit; the positive local control merely passes 23, and a separate control definitively fails the third norm at 23.

独立复核通过：\(q=1591\) 的旧构造确实给出三个未缩放的整数平方和，保留六处完整物理读数，而且原高度上界成立。不过，**这个固定因子的整族都达不到普通高度**，其目标满足 \(n/H>3^{C/7}\)。

换成两个坐标都可动的图后，我构造出了**同一实际目标上的两个早标签真范数**，原六处读数全部保留，并且
\[
0<n-H<10^{28}5^{C/2}3^{C/4}<H.
\]
这一步完全不需要平衡因子。第三个平方和还没有闭合。同一图上有一个严格反控，两个早标签和六处读数都通过，但第三余量在 \(23\) 处恰有奇赋值。

### 旧图的高度瓶颈

沿用原 \(H,h_1,h_2,S\)，记
\[
G=2S^2,\qquad \delta_i=(H-h_i)/G,\qquad T=\delta_2-\delta_1,\qquad K=C-UR .
\]
若两个早范数在归一化的整数坐标中共享第二坐标，第一坐标差为 \(q\)，则
\[
u_2-u_1=q,\qquad u_2+u_1=T/q,\qquad
n\ge \min(h_1,h_2)+\frac G4\bigl(|q|+|T/q|\bigr)^2.
\]
这对该共享坐标图中的任何锚点和纵向平移都成立。原数据满足 \(GT>3^K,\ 6K>5C\)。将 \(q=1591\) 代入，便得 \(n/H>3^{C/7}\)。所以更换旧图中的 CRT 代表无法达到普通高度。

更一般地，若归一化早坐标的差向量为 \(q\mathbf u\)，其中 \(\mathbf u\) 是本原向量，则上式中的 \(|q|\) 可替换为 \(D=|q|\|\mathbf u\|\)。这是将两点投影到差向量方向得到的精确下界。**可以用长本原方向代替大实因子。** 下面的原生图正是 \(q=1\) 的这种情形。

### 普通高度的新图

令两个早标签的归一化坐标为
\[
(X,Y),\qquad(X+1,L),\qquad
X=\frac{T-1-L^2+Y^2}{2}.
\]
取 \(L,Y\) 都为偶数。恒等式
\[
(X+1)^2+L^2-X^2-Y^2=T
\]
保证
\[
n=h_1+G(X^2+Y^2)
\]
同时保有两个早标签的整数平方和。其实际坐标分别为
\[
\bigl(S(X+Y),S(X-Y)\bigr),\qquad
\bigl(S(X+1+L),S(X+1-L)\bigr).
\]
第一坐标差为 1，两个早点的本原差向量是 \((1,L-Y)\)。原标签和标签差没有改变。

以下是一套可直接用 CRT 的原生读数：

| 模数 | \(L\) | \(Y\) | \(X\) |
|---:|---:|---:|---:|
| 64 | 4 | 2 | 52 |
| 27 | 11 | 11 | 4 |
| 103 | 1 | 1 | 14 |
| 127 | 11 | 11 | 98 |
| 131 | 60 | 58 | 98 |
| 151 | 27 | 26 | 130 |

它们给出原 \(n-H\) 的 \(128\bmod512,\ 198\bmod243\) 和四个模立方读数 \(0,127^2,0,0\)。两个早标签的模立方下一位也分别保持 \((85,40),(1,122),(15,70),(30,36)\)。

加上 \(L\equiv0\bmod529\)，令 \(Y\equiv0\) 或 \(4\bmod529\)。写
\[
m(Y)=X^2+Y^2-\delta_1.
\]
两种选择分别给 \(m(Y)\equiv262,\ 276\bmod529\)。前者是 23 处的单位，后者等于 \(12\cdot23\bmod529\)，所以后者的实际第三余量 \(Gm(Y)\) 恰有一阶 23 因子。这两个控制可用**同一个** \(L\)。

### 如何在指定高度选点

设 \(M=64\cdot27\cdot P\cdot529=236531289143232\)，\(d=\sqrt{\delta_1}\)。在 \(L\) 的 CRT 类中，取唯一
\[
L_0+M\le L<L_0+2M,\qquad L_0=\sqrt{T-1+2d}.
\]
置 \(b=(L^2+1-T)/2=d+e\)。原幂的大小给
\[
M\sqrt T<e<3M\sqrt T<d/4.
\]
此时 \(m(Y)=(Y^2/2-b)^2+Y^2-d^2\)。它在 \(Y^2=2e\) 时为正，在 \(Y^2=4e\) 时为负，并且在这个区间及之前的正半轴段严格递减。令 \(Y_*>0\) 为第一个根。在任一 \(Y\) 的 CRT 类中，取严格小于 \(Y_*\) 的最大非负整数。因为 \(Y_*>M\)，这一定存在，且 \(0<Y_*-Y\le M\)。

在 \(Y_*\) 处早坐标长度为 \(d\)。所选整数点与该实点的距离至多 \(M(Y_*+1)\le5M^{3/2}T^{1/4}\)，故
\[
0<n-H<15GM^{3/2}\sqrt{\delta_1}\,T^{1/4}
<10^{28}5^{C/2}3^{C/4}<H.
\]
上述选点也可仅用整数比较执行，例如用 \(m(Y)>0\) 和 \(Y^2<2(b-1)\) 指定第一个根之前的分支，无需使用浮点根。

第三范数的全局缺口现在是一个精确的原尺度条件：在指定的 \(Y\) 类中，需要证明
\[
\boxed{\ (Y^2-2(b-1))^2-4(\delta_1-2b+1)\ \text{是两个整数平方之和}.\ }
\]
该式等于 \(4m(Y)\)。乘以 \(4\) 或 \(G=2S^2\) 都不改变惯性素因子的赋值奇偶，所以这个条件与真实第三范数等价。目前的正控只在 \(23\) 处通过，不能计作普通高度三标签见证。

### 内联复验

以下用原标签直接相减后除以归一化因子。它重算旧证书的整性与六处读数，也重算新图的两种控制及高度所用的整数不等式。

```python
from math import prod, gcd

ps=(103,127,131,151)
P=prod(ps); S=6*P; G=2*S*S; R=(P+1)//2
C,U,V=20186395111860173428050,696150,156026934144900
K=C-U*R

def H(m):
    return (pow(3,C,m)+pow(5,C,m))%m

def diff(i,m):
    j,l=((R-1,R),(R,R-1))[i]
    return (H(m)-pow(3,C-U*j,m)-pow(5,C-V*l,m))%m

def d(i,m):
    a,b=divmod(diff(i,G*m),G)
    assert b==0
    return a

def T(m):
    return (d(1,m)-d(0,m))%m

# Independent audit of the original q=1591 certificate.
q,r=1591,445932687443
assert T(2*q)==q and gcd(r,30*P)==1 and C%2==0
def first(q,m):
    u,rem=divmod(T(2*q*m),q)
    assert rem==0 and (u-q)%2==0
    return ((u-q)//2)%m
def A(m):
    return (first(q,m)**2-d(0,m))%m
def B(m):
    return 4*r*pow(5,C//2,m)%m

assert A(5)==1 and A(64)==0 and B(8)==4 and (G//8)%4==1
assert 5198532848**2%r==A(r)==165260222398
prior=((27,1,1),(103,0,0),(127,0,33),(131,0,0),(151,0,0))
for m,x,y in prior:
    assert gcd(2*B(m),m)==1
    assert (x*x-A(m)-B(m)**2-2*B(m)*y)%m==0
    assert G*(x*x+y*y)%(243 if m==27 else m**3)== \
           {27:198,127:127**2}.get(m,0)
assert H(8)==2 and H(9)==1
early=((85,40),(1,122),(15,70),(30,36))
for p,want in zip(ps,early):
    _,x,y=next(row for row in prior if row[0]==p)
    for i,w in enumerate(want):
        u=first(q,p)+i*q
        assert G*(u*u+(y+B(p))**2)%p**3==w*p*p
        assert (w*p*p-G*(x*x+y*y))%p**3==diff(i,p**3)
assert 6*K>5*C and C>4200 and 3**100>8*q*q*G
assert 243**2>3*125**2 and 2*(U+V)<K-1
J=27*P
cap=2+G*((1+8*r*J)**2+(2*J+8*r*J*J+2*r+1)**2)
assert cap<10**84 and cap.bit_length()<C

# New ordinary-height pair, with the same L in both 23-adic controls.
M=64*27*P*529
l0,yp,yn=178906780665668,203254117135490,125453655300098
assert M==236531289143232
def xmod(L,Y,m):
    z=(T(2*m)-1-L*L+Y*Y)%(2*m)
    assert z%2==0
    return z//2

low=((64,4,2,52,128),(27,11,11,4,198),(103,1,1,14,0),
     (127,11,11,98,127**2),(131,60,58,98,0),(151,27,26,130,0))
for m,L,Y,X,off in low:
    assert l0%m==L and yp%m==yn%m==Y
    for y in (yp,yn):
        x=xmod(l0,y,m)
        assert x==X
        assert G*(x*x+y*y-d(0,m)) % \
               (512 if m==64 else 243 if m==27 else m**3)==off
for p,want in zip(ps,early):
    for y in (yp,yn):
        x=xmod(l0,y,p)
        assert (G*(x*x+y*y)%p**3,G*((x+1)**2+l0*l0)%p**3)== \
               tuple(t*p*p for t in want)
for y,want in ((yp,262),(yn,276)):
    x=xmod(l0,y,529)
    assert (x*x+y*y-d(0,529))%529==want
assert gcd(G,23)==1 and 276==12*23 and 262%23
assert (d(0,131)-first(1,131)**2)%131==110
assert pow(110,65,131)==130

# Size comparisons from short powers only.
assert K>1000 and C>3000
assert 5**1000>2*10**4*M**6*3**1000
assert 243**1000>32*G*125**1000
assert 3**1000>10**4*M*M*G
assert 15**4*4*G*M**6<10**112
assert 25**250>10**28*3**250
print("PASS: old audit, near-H early norms, six markers, exact 23-adic controls")
```
