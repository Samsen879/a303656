# Two forced closed poles on an even quadratic cover

Continues #746. This is an exact family of quadratic covers selected by two congruences on c. It excludes a single closed pole for every rational v(t) on these covers. It neither excludes every quadratic cover nor settles the full surface or isolated original-scale integer points.

选定了一个真正的二次轴覆盖，并证明：**无论怎样选非零有理函数 \(v(t)\)，原尺度目标函数都至少有两个不同的闭极点。** 证明只用原系数的七个四次不可约证书，以及 \(W=v-\rho/v\) 的零极点次数模 4 的矛盾。这个覆盖仍允许一个四次 \(v(t)\) 同时修好两条轴，并在同一个 \(t=0\) 保留原六处物理标记。

### 二次覆盖和七个四次式

沿用原 \(F,d_i,e_i\) 及
\[
a_i=\frac{d_i}{F+d_i},\qquad b_i=\frac{e_i}{F},\qquad J=a_1b_2-a_2b_1 .
\]
记
\[
r=R_0=\frac{b_2(b_1-b_2)}{Jb_1}<0,\qquad
h=\rho_\infty=\frac{a_2(a_1-a_2)}{Ja_1}>0 .
\]
取
\[
\alpha=t^2-r,\qquad \beta=t^2+h,\qquad
x=c\,\frac{\alpha}{\beta},
\qquad c\equiv6\pmod{23},\quad c\equiv38\pmod{173}.
\]
两条轴分别具有剩余域 \(\mathbb Q(\sqrt r)\)、\(\mathbb Q(\sqrt{-h})\)。原系数给出 \(r+h\ne0\)，所以两个轴点不同。

将上一轮的三个支撑 \(K,L,D\) 和四个消去因子 \(M_{\epsilon,\nu}\) 拉回。对于原二次式 \(Ax^2+B\)，拉回式是
\[
A c^2\alpha^2+B\beta^2.
\]
原系数的证书如下。每对数字是该四次式首一化后，视作 \(t^2\) 的二次式的判别式、常数项。表中每个读数都是相应域的非平方单位。

| 模数 | 覆盖比例 \(c\) | 拉回因子及读数 |
|---:|---:|---|
| 23 | 6 | \(K:(22,19)\)，\(D:(7,7)\) |
| 173 | 38 | \(L:(120,156)\)，\(M_{++}:(80,99)\)，\(M_{+-}:(170,168)\)，\(M_{-+}:(171,63)\)，\(M_{--}:(26,115)\) |

判别式非平方使 \(t^2\) 的根落在真二次扩域，常数项是该根的范数。范数非平方，根本身也非平方，故四次式不可约。表内首项均为单位，因此得到七个在 \(\mathbb Q\) 上不可约的四次式。它们彼此不同，也与 \(\alpha,\beta\) 不交。前者来自 \(\ell/k\) 的七个不同取值 \(0,1,\infty,(1-\nu s_2)/(1-\epsilon s_1)\)，其中 \(s_i=1/\tau_i\)。轴上的不相交分别由 \(\Delta_0\ne0\) 和 \(a_2/a_1\) 不等于四个消去根给出。所有七个首项非零，所以 \(t=\infty\) 也不落入这些支撑。

### 单极点方案的次数矛盾

令 \(W=v-\rho/v\)。上一轮的逐素数判据在 \(\mathbb Q(t)\) 的闭点同样成立，因为剩余特征为零。若实际范数 \(\Phi=n-H\) 在对应闭点正则，必须满足：

| 闭点 | \(v\) 的允许阶 | \(W\) 的阶 |
|---|---:|---:|
| \(\alpha\) | \(-1\)，且 \(xv\) 的剩余平方为 \(r\) | 0 |
| \(\beta\) | 0，且 \(v\) 的剩余平方为 \(-h\) | 0 |
| \(K\) | 0 或 \(-1\) | \(-1\) |
| \(L,D\) | 0 或 1 | 0 |
| 其余闭点 | 0 | 若有正阶，必须取自 \(\Delta\) 的相同深度 |

最后一行来自 \(W^2\Phi/F=\Delta+2Wx(v+\rho/v)+O(W^2)\)。所以在正则点上，\(W\) 的零点只能落入四个不可约的 \(M\)。每个这样的闭点次数为 4。\(K\) 是 \(\rho\) 的简单极点，也保证了 \(W\) 不会恒为零。

反设 \(\Phi\) 至多有一个闭极点。若 \(v(t)\) 是偶函数，它不能修好任一条轴：需要的 \(xv\) 或 \(v\) 的剩余值会是有理数，而 \(r,-h<0\)。因此 \(v\) 必有一个非偶不可约因子 \(E\) 出现在其除子中。它不属于上述偶多项式支撑，因而其非零阶会在 \(E\) 处迫出 \(\Phi\) 的极点。于是 \(E\) 必是唯一极点。

令 \(m=v_E(v)\ne0\)、\(d=\deg E\)。其余点都正则，强制
\[
v=\text{常数}\cdot\alpha^{-1}K^{-a}L^bD^eE^m,
\qquad a,b,e\in\{0,1\}.
\]
无穷处也正则，故 \(v\) 在无穷处的阶为零，得到
\[
md+4(b+e-a)-2=0,\qquad |m|d\equiv2\pmod4.
\]
此时 \(W\) 的极点仅在 \(K\) 和 \(E\)，总次数是 \(4+|m|d\equiv2\bmod4\)。但 \(E\) 处 \(W\) 是极点，其余零点只能来自四个四次 \(M\)，故零点总次数为 \(0\bmod4\)。这与有理函数的零极点总次数相等矛盾。

因此该覆盖上**没有单极点或多项式参数化**，有理换参也无法合并两个不同极点。对每个固定 \(v(t)\)，上一轮的两因子 Bézout 界随即可用。这里没有得到随 \(v(t)\) 一致的高度界，也没有求得原尺度整数目标。

### 两轴确实能修好，六处标记确实能保留

在 \(t=0\) 有 \(x(0)=-cr/h\)。对 \(c\) 做有限 CRT 近似，使 \(-cr/(\sigma h)\) 命中原六处 \(\eta\) 的精度类，同时保留表中的两个 \(c\) 条件。再取非零有理数 \(v_*\)，命中原六处 \(v\) 的精度类。可同时取 \(v_*\equiv1\bmod23,173\)，以及原 113 正控 \(x(0)\equiv7\sigma,\ v_*\equiv5471\bmod113^2\)。这些条件的素数互异。复验给出 \(t=0\) 时三范数在 23、173 的读数分别为 \((19,15,14)\)、\((152,150,92)\)，在 113 处也通过原消去条件。

令 \(\gamma=v_*/h\ne0\)，取
\[
v(t)=t(1+1/x(t))+\gamma\beta(t).
\]
它的分子次数为 4，且 \(v(0)=v_*\)。在 \(\alpha=0\) 处，
\[
(xv)^2-R_x
=\alpha\left(1+\frac{2cr}{r+h}+2\gamma c\,t\right)+O(\alpha^2).
\]
括号在 \(\mathbb Q(\sqrt r)\) 中非零，因为 \(t=\sqrt r\) 且线性项非零，故恰好消去一阶。在 \(\beta=0\) 处，\(v=t+O(\beta)\)，故 \(v^2+\rho\) 至少消去一阶。这个低次正控同时修好两条轴，仍受上面的其他极点障碍约束。

### 内联复验

```python
from fractions import Fraction as Q
from math import prod

R=(prod((103,127,131,151))+1)//2
C,U,V=20186395111860173428050,696150,156026934144900
B=(Q(36583480988743621527728343103506158134432055850749773277896359978846115805661067748540736067,6),
   Q(23122898807311856197945900702290181598183493558190596499394551249552972676533085395907803329,2))
w=(49638263732345081873048739699875000082264244801514623155805228234296522015218813238998360612,
   42846490410616713182768619149478905302062494551910223215854730342255804992475581614522269140)
z=(52498533093778106765765544227648373909789473703246068113105717946370654496206978359702640775,
   2463009727900660324283915010027071907035613776490966491008755029841614080850919965050907919)

def mod(x,m):
    x=Q(x)
    return x.numerator*pow(x.denominator,-1,m)%m

def norm(a): return sum(x*x for x in a)
def add(a,b): return tuple(x+y for x,y in zip(a,b))

def native(p):
    m=p**5
    d,e=[[(pow(b,C,m)-pow(b,C-L*j,m))%m for j in js]
         for b,L,js in ((3,U,(R-1,R)),(5,V,(R,R-1)))]
    wb=norm(B)
    det=2*(w[0]*z[1]-w[1]*z[0])
    assert mod(wb,p) and mod(det,p)
    f,g=-d[0]*wb-norm(w),(d[1]-d[0])*wb-norm(z)
    A=((f*z[1]-g*w[1])/det,(w[0]*g-z[0]*f)/det)
    J,M,N=map(norm,(A,add(A,w),add(A,z)))
    L=-J*J+2*d[0]*wb*J+d[0]*(d[1]-d[0])*wb*wb
    assert all(mod(x,p) for x in (J,M,N,L))
    F=L*L/(4*wb*J*M*N)
    assert all(mod(F+x,p) for x in d)
    a1,a2=(x/(F+x) for x in d)
    b1,b2=(x/F for x in e)
    s1=1/(1-2*d[0]*wb*N/L)
    s2=1/(1-2*d[1]*wb*J/L)
    assert (s1*s1,s2*s2)==(1-a1,1-a2)
    sig=Q(pow(3,1-(C-U*R)//2,m),2)
    return F,sig,a1,a2,b1,b2,s1,s2,(0,d[0]+e[0],d[1]+e[1])

def axes(data):
    _,_,a1,a2,b1,b2,*_=data
    j=a1*b2-a2*b1
    return b2*(b1-b2)/(j*b1), a2*(a1-a2)/(j*a1)

def at_zero(data,c,v):
    F,_,a1,a2,b1,b2,_,_,ds=data
    r,h=axes(data)
    x,v=-c*r/h,Q(v)
    k,l=a1*x*x+b1,a2*x*x+b2
    rho=l*(k-l)/((a1*b2-a2*b1)*x*x*k)
    W,S=v-rho/v,v+rho/v
    N=F*((1+x*S/W)**2+(k*W/4+(a1*x*x*rho-1)/W)**2)
    return W,[N+d for d in ds]

covered=set()
for p,c,cert,control in (
    (23,6,{0:(22,19),2:(7,7)},[19,15,14]),
    (173,38,{1:(120,156),3:(80,99),4:(170,168),
             5:(171,63),6:(26,115)},[152,150,92]),
):
    data=native(p)
    _,_,a1,a2,b1,b2,s1,s2,_=data
    r,h=axes(data)
    pairs=[(a1,b1),(a2,b2),(a1-a2,b1-b2)]
    pairs += [((1-e*s1)*a2-(1-f*s2)*a1,
               (1-e*s1)*b2-(1-f*s2)*b1)
              for e in (1,-1) for f in (1,-1)]
    for i,expected in cert.items():
        a,b=pairs[i]
        lead=a*c*c+b
        assert mod(lead,p)
        disc=-4*a*b*c*c*(r+h)**2/lead**2
        constant=(a*c*c*r*r+b*h*h)/lead
        got=tuple(mod(x,p) for x in (disc,constant))
        assert got==expected
        assert all(pow(x,(p-1)//2,p)==p-1 for x in got)
        covered.add(i)
    W,ns=at_zero(data,c,1)
    assert mod(W,p) and [mod(n,p) for n in ns]==control

assert covered==set(range(7))
data=native(23)
r,h=axes(data)
assert [mod(x,23) for x in (r,h,4*r+(data[2]*r-1)**2)]==[15,3,3]
assert mod(r+h,23)==18
assert all(pow(mod(x,23),11,23)==22 for x in (r,-h))

data=native(113)
r,h=axes(data)
_,ns=at_zero(data,-7*data[1]*h/r,5471)
assert [mod(113**2*n,113**2) for n in ns]==[0,0,0]
print("PASS: seven irreducible quartics, both axes, three native controls")
```
