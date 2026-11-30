# Uniform prime allocation on the tangent surface

This moves beyond fixing the first tangent parameter in #740. The good-prime rules are exact; the fixed bad primes still require separate tests. The p=23 exclusion concerns nonzero valuation of x, not all x. No global integer target or uniform height bound is claimed.

得到了一个随 \(\eta\) 变化仍成立的**全素数分配定理**。除去一组只依赖原 Gram 系数的坏素数，\(v\) 的分子、分母只能从三个二次型中各取整枚素数幂，另有一个由 \(\eta\) 分子强制产生的因子。剩余的消去量 \(\Delta\) 在原模型中分解成**四个两两分离的二次型**。这四个因子还确定了 \(v^2-\rho\) 消去时必须使用的高斯方向。

原指数给出一个对任意 \(v\) 都成立的严格反控：**只要 \(v_{23}(\sigma\eta)\ne0\)，原尺度目标就不可能为整数。** 这两类 \(\eta\) 都能保留原六处标记。

### 1. 移动支撑和逐素数充要条件

写 \(x=\sigma\eta=X/Y\)，其中 \(\gcd(X,Y)=1,\ Y>0\)。用原 \(F,d_i,e_i\) 定义
\[
a_i=\frac{d_i}{F+d_i},\quad b_i=\frac{e_i}{F},\quad J=a_1b_2-a_2b_1,
\qquad
k=a_1x^2+b_1,\quad \ell=a_2x^2+b_2 .
\]
则
\[
\rho=\frac{\ell(k-\ell)}{Jx^2k},\quad R_x=x^2\rho,\quad
W=v-\rho/v,\quad S=v+\rho/v,\quad \delta=a_1R_x-1.
\]
在 \(xvW\rho\ne0\) 的仿射图上，实际第一组和坐标的范数为
\[
\frac{n-H}{F}
=\left(1+\frac{xS}{W}\right)^2+
 \left(\frac{kW}{4}+\frac{\delta}{W}\right)^2.
\]
三个范数相差原整数 \(d_i+e_i\)，共享同一个整值条件。

设
\[
R_0=\frac{b_2(b_1-b_2)}{Jb_1},\qquad
\rho_\infty=\frac{a_2(a_1-a_2)}{Ja_1},\qquad
\Delta_0=4R_0+(a_1R_0-1)^2.
\]
取固定坏素数集 \(\mathcal S\)，包含 \(2,3\) 以及
\[
F,\ a_i,\ b_i,\ a_1-a_2,\ b_1-b_2,\ J,\ \Delta_0
\]
各约分分子、分母的素因子。这里 \(\Delta_0\ne0\) 由下方原生复验给出。把 \(Y^2k,Y^2\ell,Y^2(k-\ell)\) 用同一固定分母化为整系数二次型 \(K,L,D\)。在 \(\mathcal S\) 外，\(X,Y,K,L,D\) 的五个素数支撑两两不交。轴上的检查只读首尾系数，三个二次型之间的检查只用系数行列式 \(\pm J\)。

以下各行是在 \(p\notin\mathcal S\) 时，\(n\in\mathbb Z_p\) 的**充要条件**。表中 \(j\) 是对应因子的正深度。

| \(p\) 落入的因子 | 精确条件 |
|---|---|
| \(X\)，\(v_p(X)=j\) | \(v_p(v)=-j\)，且 \(v_p((xv)^2-R_x)=j\) |
| \(Y\)，\(v_p(Y)=j\) | \(v_p(v)=0\)，且 \(v_p(v^2+\rho)\ge j\) |
| \(K\)，\(v_p(K)=j\) | \(v_p(v)\in\{0,-j\}\) |
| \(L\) 或 \(D\)，深度 \(j\) | \(v_p(v)\in\{0,j\}\) |
| 五个因子均为单位 | \(v_p(v)=0\)。若 \(h=v_p(W)>0\)，还须 \(v_p(\Delta)=h\) 且 \(\Delta/W+2xS\equiv0\bmod p^h\)，其中 \(\Delta=4R_x+\delta^2\) |

证明中需要区分两种端点消去。若 \(p\mid X\)，则 \(\rho\) 的阶为 \(-2j\)。除非 \(v\) 的阶为 \(-j\)，第二坐标的 \(kW/4\) 项会产生无法消掉的极点。取 \(v_p(v)=-j\) 后，记 \(h=v_p((xv)^2-R_x)\)。若 \(h<j\)，第二坐标有极点而第一坐标整。若 \(h=j\)，两坐标都整。若 \(h>j\)，乘上 \(W^2\) 后的范数分子模 \(p\) 等于单位 \(\Delta_0\)，仍有极点。

若 \(p\mid Y\)，则 \(\rho\) 是单位。\(v\) 有非零阶或 \(W\) 有正阶时，第二坐标的极点严格深于第一坐标。余下 \(v,W\) 都是单位，此时用
\[
\frac{kW}{4}+\frac{\delta}{W}
=\frac{a_1 x^2 S^2+b_1W^2-4}{4W}.
\]
若 \(v_p(S)<j\)，第二坐标的阶是第一坐标负阶的两倍，无法消去。若 \(v_p(S)\ge j\)，两坐标都整。

在 \(K\) 处，\(\rho,\delta\) 都有阶 \(-j\)。若 \(v\) 和 \(\rho/v\) 不同阶，第一坐标整，第二坐标的两项只有在 \(v_p(W)=-j\) 时都整。若二者同阶，即使 \(W\) 发生消去，\(\delta/W\) 的极点仍严格深于第一坐标。在 \(L,D\) 处，\(\rho\) 的阶变为 \(j\)，而 \(\delta,k\) 都是单位。同样比较可知必须且只须 \(W\) 是单位，即 \(v\) 取深度 \(0\) 或 \(j\)。最后一行展开 \(W^2(n-H)/F\) 即得，常数项和一次项分别为 \(\Delta,2WxS\)。

因此，记星号为去掉 \(\mathcal S\) 支撑后的正整数部分，任何整值解都必须满足
\[
\boxed{v=\varepsilon\,\frac{L_+D_+}{X_*K_-}},
\]
其中 \(\varepsilon\) 是带符号的 \(\mathcal S\)-单位，\(L_+,D_+,K_-\) 分别是 \(L_*,D_*,K_*\) 的幺因子，即每枚素数幂全取或全不取。另有两个统一的字符限制：\(X_*\) 的每枚素因子都必须使 \(R_0\) 成为平方，\(Y_*\) 的每枚素因子都必须使 \(-\rho_\infty\) 成为平方。这里 \(R_0<0,\ \rho_\infty>0\)，所以两个限制分别来自固定的虚二次域。去坏支撑和幺因子检验都可以用 gcd 完成，Jacobi 符号为 \(-1\) 时也可直接淘汰，无需分解候选整数。

### 2. 四个二次型决定剩余消去方向

原边界证书给出正有理数 \(s_i=1/\tau_i\)，满足 \(s_i^2=1-a_i\)。定义四个齐次二次型
\[
M_{\epsilon,\nu}=(1-\epsilon s_1)L-(1-\nu s_2)K,\qquad
\epsilon,\nu\in\{1,-1\}.
\]
此处取 \(K=Y^2k,\ L=Y^2\ell\) 的有理系数版本。则
\[
\boxed{\displaystyle
\Delta=\frac{\prod_{\epsilon,\nu}M_{\epsilon,\nu}}{J^2K^2Y^4}.}
\]
证明取 \(t=\ell/k\)，代入 \(R_x=t(1-t)/(a_1t-a_2)\)。给定 \(c=1-\epsilon s_1\)，恒等式
\[
R_x+c^{-2}
=-\frac{(ct-1)^2-s_2^2}{c^2(a_1t-a_2)}
\]
给出两个线性因子。再乘两种 \(\epsilon\)，利用 \((1-s_1)(1+s_1)=a_1\)。

在固定坏素数之外，四个 \(M\) 的支撑互不相交，也不与 \(X,Y,K,L,D\) 的支撑相交。四个根 \(t=(1-\nu s_2)/(1-\epsilon s_1)\) 的两两差只需检查 \(2,s_1,s_2,s_1\pm s_2,1\pm s_i\)。这些都是单位：原 \(d_i\) 整，且 \(F,a_i,a_1-a_2\) 在好素数处为单位。与 \(X\) 的交集由 \(\Delta_0\) 排除，与 \(Y\) 的交集由首项的 \(a_1^2R_x^2\) 排除。与 \(K,L,D\) 的交集直接代入 \(K=0,L=0,K=L\) 排除。

若一个好素数进入 \(W\) 的分子，它必须从唯一一个 \(M_{\epsilon,\nu}\) 取**全部深度**。带符号的下一位仍不可省略。对高斯因子
\[
W+xS+i(\delta+kW^2/4)
\]
能消去的方向由
\[
i\longmapsto(1-\epsilon s_1)xv\bmod p
\]
确定。这是因为在该因子上 \(R_x=-(1-\epsilon s_1)^{-2}\)，\(\delta\equiv-2/(1-\epsilon s_1)\bmod p\)。只有这个方向能消到所需的 \(p^{2v_p(W)}\)。

原指数还排除了整个 \(\Delta=0\) 分支。简证如下。原 Cramer 三角形给
\[
d_2<F<10^{610}3^{2C}.
\]
具体地，设 \(J_A=\|A\|^2,\ W_B=\|B\|^2\)，则
\(J_A\ge d_1^2W_B^2/(4\|w\|^2)>256d_2W_B\)。代入原 \(F\) 公式给 \(J_A/(32W_B)\le F\le J_A/(2W_B)\)，而 Cramer 公式给 \(J_A<10^{607}3^{2C}\)。于是
\[
1-\frac{1+s_2}{1+s_1}>\frac{d_2-d_1}{16F}>
1-\frac{b_2}{b_1}.
\]
末步用 \(d_2-d_1>3^{C-UR}\)、\(1-b_2/b_1<2\cdot 5^{U+V-C}\)，以及复验中的整数指数比较。因此两条小于 1 的根都小于 \(b_2/b_1\)，两条大于 1 的根都大于 \(a_2/a_1\)。实际 \(t\) 严格夹在这两个端点间。另一个退化 \(\rho=0\) 要求 \(x^2=(b_1-b_2)/(a_2-a_1)\)，该数是模 23 的非平方单位。

### 3. 原生结论和复验

- **\(23\) 处对所有 \(v\) 的否决。** \(R_0\equiv15,\ \rho_\infty\equiv3\bmod23\)。\(15\) 和 \(-3\) 都是非平方。因此 \(v_{23}(x)\ne0\) 时，表中相应端点条件对所有 \(v\) 失败。对任意 \(j\ge1\)，可取 \(\eta=23^j A\) 或 \(A/23^j\)，其中 \(A\) 是 23 处的单位，再用 CRT 保留原六处的 \(\eta\) 精度 \(C-UR+512\)。原六处的 \(v\) 近似类也仍可同时保留。
- **移动二次型的三路对照。** 同在 \(23\) 处取 \(x\equiv304\bmod23^3\)，则 \(L\) 恰有两位。取 \(v\) 的深度 \(0,1,2\) 时，三个实际范数的阶依次为 \(0,-2,0\)。允许的两端和失败的中间深度都发生在原系数上。
- **\(113\) 处的同向高斯对照。** 原 \(\eta\equiv7\bmod113^2\) 时，四因子中只有 \(M_{+,-}\) 被 113 整除，且恰为一位。\(v=5471,5584\bmod113^2\) 走同一高斯方向 \(i\mapsto98\bmod113\)，但只有前者通过第二位。

这些结论给出随 \(\eta\) 变化的支撑与消去规则。它们没有给出 \(\eta\) 的全局高度界，也未找到满足全部素数及原六标记的整数目标。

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

def norm(v): return sum(x*x for x in v)
def add(v,w): return tuple(x+y for x,y in zip(v,w))

D=2*(w[0]*z[1]-w[1]*z[0])
WB=norm(B)
assert C-V*R==U and C>2000
assert 4*((C-V-U)//3)>C+U*R+2000 and 32*10**610<3**2000
assert all(abs(c)<10**100 for c in B+w+z) and WB>1 and abs(D)>=1

def mod(x,m):
    x=Q(x)
    return x.numerator*pow(x.denominator,-1,m)%m

def val(x,p):
    x=Q(x)
    assert x
    def depth(n):
        j=0
        while n%p==0:
            n//=p
            j+=1
        return j
    return depth(x.numerator)-depth(x.denominator)

def native(p):
    m=p**12
    d,e=[[(pow(b,C,m)-pow(b,C-L*j,m))%m for j in js]
         for b,L,js in ((3,U,(R-1,R)),(5,V,(R,R-1)))]
    assert mod(D,p) and mod(WB,p)
    f,g=-d[0]*WB-norm(w),(d[1]-d[0])*WB-norm(z)
    A=((f*z[1]-g*w[1])/D,(w[0]*g-z[0]*f)/D)
    J,M,N=map(norm,(A,add(A,w),add(A,z)))
    L=-J*J+2*d[0]*WB*J+d[0]*(d[1]-d[0])*WB*WB
    assert all(mod(x,p) for x in (J,M,N,L))
    F=L*L/(4*WB*J*M*N)
    assert all(mod(F+x,p) for x in d)
    a1,a2=(x/(F+x) for x in d)
    b1,b2=(x/F for x in e)
    sigma=Q(pow(3,1-(C-U*R)//2,m),2)
    s1=1/(1-2*d[0]*WB*N/L)
    s2=1/(1-2*d[1]*WB*J/L)
    assert (s1*s1,s2*s2)==(1-a1,1-a2)
    return F,sigma,a1,a2,b1,b2,s1,s2,(0,d[0]+e[0],d[1]+e[1])

def read(data,x,v):
    F,_,a1,a2,b1,b2,s1,s2,ds=data
    x,v=Q(x),Q(v)
    k,l=a1*x*x+b1,a2*x*x+b2
    j=a1*b2-a2*b1
    rho=l*(k-l)/(j*x*x*k)
    W,S=v-rho/v,v+rho/v
    delta=a1*x*x*rho-1
    Delta=4*x*x*rho+delta*delta
    factors=[(1-e*s1)*l-(1-f*s2)*k
             for e in (1,-1) for f in (1,-1)]
    assert Delta==prod(factors)/(j*j*k*k)
    imag=k*W/4+delta/W
    N=F*((1+x*S/W)**2+imag**2)
    return l,rho,W,S,Delta,factors,imag,[N+d for d in ds]

p=23
data=native(p)
F,sigma,a1,a2,b1,b2,*_=data
j=a1*b2-a2*b1
R0=b2*(b1-b2)/(j*b1)
Ri=a2*(a1-a2)/(j*a1)
D0=4*R0+(a1*R0-1)**2
assert [mod(c,p) for c in
        (F,a1,a2,b1,b2,a1-a2,b1-b2,j,R0,Ri,D0)] == [
        10,16,20,16,6,19,10,6,15,3,3]
assert all(pow(mod(c,p),(p-1)//2,p)==p-1
           for c in (R0,-Ri,(b1-b2)/(a2-a1)))
assert [mod(n,p) for n in read(data,sigma,2)[-1]]==[11,7,6]
for x,v,h in ((23,Q(1,23),-2),(Q(1,23),1,-4)):
    assert [val(n,p) for n in read(data,x,v)[-1]]==[h]*3
for v,h in ((1,0),(23,-2),(529,0)):
    l,rho,*_,ns=read(data,304,v)
    assert val(l,p)==val(rho,p)==2
    assert [val(n,p) for n in ns]==[h]*3
print("p=23: both endpoint characters fail; L depths 0,1,2 give 0,-2,0")

p=113
data=native(p)
x=7*data[1]
s1=data[6]
for v,w0,n0 in ((5471,11187,0),(5584,11413,5650)):
    _,rho,W,S,Delta,fs,imag,ns=read(data,x,v)
    assert [mod(c,p*p) for c in fs]==[9322,9718,12748,375]
    assert [mod(c,p*p) for c in (rho,W,Delta)]==[11814,w0,6441]
    assert [mod(p*p*n,p*p) for n in ns]==[n0]*3
    i=mod((1-s1)*x*v,p)
    assert i==98
    i+=p*(((-1-i*i)//p)*pow(2*i,-1,p)%p)
    assert mod(W+x*S-i*W*imag,p)!=0
    assert (mod(W+x*S+i*W*imag,p*p)==0)==(n0==0)
print("p=113: only (+,-) contributes; the same orientation splits at depth 2")
```
