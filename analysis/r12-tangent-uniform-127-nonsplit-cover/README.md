# A uniform 127-adic obstruction for shifted quadratic covers

Continues #751. For the original coefficients the obstruction survives arbitrary splitting in the four cancellation fibers if each of the three support fibers has just one closed point. The 127 proof certifies a literal family of all c with the stated shifts, not all quadratic maps or isolated integral points.

**单极点障碍可以转移到非偶二次覆盖，而且四个消去纤维怎样分裂都不影响结论。** 对原系数，只要 \(K,L,D\) 的三个拉回纤维各只有一个闭点，就至少有两个不同的范数极点。这里允许这三个纤维分歧。原物理素数 \(127\) 又给出一个统一证书，覆盖全部有理比例 \(c\ne0\) 的旧偶覆盖，以及一整类没有有理对称固定点的移位覆盖。

### 1. 分裂后的精确次数条件

把原目标余量记为 \(\Phi=n-H\)，沿用 \(W=v-\rho/v\)。设二次映射 \(x(t)\) 的零、极纤维分别是闭二次点 \(\alpha,\beta\)，剩余域为 \(\mathbb Q(\sqrt{R_0})\)、\(\mathbb Q(\sqrt{-\rho_\infty})\)。

在 \(\Phi\) 正则的闭点，原赋值判据给出：

- 在 \(\alpha,\beta\)，\(v\) 的阶分别为 \(-1,0\)，且 \(W\) 都是单位。还须分别满足原轴的平方及深度条件。
- 在 \(K\) 的拉回点，若分歧指数为 \(e\)，则 \(v\) 的阶为 \(0\) 或 \(-e\)，而 \(W\) 的阶恒为 \(-e\)。
- 在 \(L,D\) 的拉回点，\(v\) 的阶为 \(0\) 或 \(e\)，而 \(W\) 是单位。
- 其余正则点上 \(v\) 是单位。\(W\) 若有零点，必须取满一个 \(M_{\epsilon,\nu}\) 的拉回深度，并通过原带符号消去。

设唯一可能的极点为 \(E\)，记 \(d=\deg E,\ \mu=\operatorname{ord}_E(v),\ \omega=\operatorname{ord}_E(W)\)。在正则点上，把 \(v\) 实际取用的 \(K,L,D\) 部分的带重数次数记为 \(K_-,L_+,D_+\)，把 \(W\) 实际取用的 \(M\) 部分次数记为 \(M_+\)。若 \(E\) 位于 \(K\) 上，令 \(k_E=e_Ed\)，否则令 \(k_E=0\)。两个精确次数等式是
\[
\boxed{
\begin{aligned}
\mu d&=2(1-\mathbf1_{E=\alpha})+K_--L_+-D_+,\\
\omega d&=4-k_E-M_+ .
\end{aligned}}
\]
若 \(2\mu\ne\operatorname{ord}_E(\rho)\)，还有
\(\omega=\min(\mu,\operatorname{ord}_E(\rho)-\mu)\)。相等时才可能发生额外消去，下面的证明单独处理这一支。

四个 \(M\) 的分裂有一个额外门槛。若 \(W=0\) 且 \(\Phi\) 正则，消去因子给
\[
(xv)^2=x^2\rho=-(1-\epsilon s_1)^{-2}.
\]
因此该闭点的剩余域必须包含 \(i\)。写原二次因子为 \(Ax^2+B\)，四个 \(M\) 的 \(B/A\bmod173\) 依次为
\[
8,\ 86,\ 147,\ 97 .
\]
它们全是非平方单位，而 \(-1\) 模 173 是平方。这同时证明了四个原二次因子不可约，并且它们的二次域都不是 \(\mathbb Q(i)\)。所以：

- 若某个 \(M\) 拉回分裂为两个二次点，**两支都不能成为正则的 \(W\) 零点**。
- 若拉回分歧，唯一二次点同样不能贡献。
- 只有闭四次点能够贡献，因而原系数下始终有 \(M_+\equiv0\bmod4\)。

例如当 \(E\) 在五个轴及支撑纤维以外，不论 \(\mu=0\) 还是 \(\mu\ne0\)，上面两式都迫使
\[
K_--L_+-D_+\equiv2\pmod4.
\]
所以这种单极点方案必须在 \(K,L,D\) 中取用奇数个分裂半支。只让 \(M\) 分裂无法补足这两次。

### 2. 三个支撑纤维不分裂时，障碍与偶对称无关

假设 \(K,L,D\) 的拉回纤维各只有一个闭点。正则部分的 \(K_-,L_+,D_+\) 都是 4 的倍数。

- 若唯一极点 \(E\) 在轴及 \(K,L,D\) 以外，第一式给 \(\mu d\equiv2\bmod4\)，故 \(\mu\ne0\)。此处 \(\rho\) 是单位，所以 \(\omega=-|\mu|\)，与第二式要求的 \(\omega d\equiv0\bmod4\) 矛盾。
- 若 \(E=\alpha\) 或 \(\beta\)，\(v\) 的整个除子是从 \(x\)-直线拉回的。源、靶都是有理直线，故 \(v\in\mathbb Q(x)\)。在另一条轴，所需的 \(v\) 或 \(xv\) 剩余值于是为有理数，无法平方成对应的负数。
- 若 \(E\) 是 \(K,L,D\) 上的闭四次点，第一式直接矛盾。若它是分歧的闭二次点，第一式要求 \(\mu\) 为奇数，第二式却要求 \(\omega\) 为偶数。此时 \(v\) 的除子在二次覆盖的对合下不变，且分歧点的奇阶迫使 \(v\) 变号；\(\rho\) 不变，故 \(W=v-\rho/v\) 也变号。分歧点上的变号函数必有奇阶，矛盾。这一步包括 \(v^2-\rho\) 发生额外消去的情形。

若没有极点，两个轴都须修好，直接对 \(v\) 的除子求次数得到 \(-2\bmod4\)，也不可能。\(W\equiv0\) 同样不构成例外：这要求 \(\rho(x(t))\) 为平方，但 \(L,D\) 的两个不同闭二次纤维不可能都全分歧，至少一个拉回零点为奇阶。

### 3. 原生 \(127\) 证书：所有旧比例 \(c\)，以及非偶覆盖

取
\[
x(t)=c\,\frac{t^2-R_0}{(t-z)^2+\rho_\infty},
\qquad c\in\mathbb Q^\times,\quad v_{127}(z)\ge0.
\]
这仍给出原来的两个轴域。模幂复验给
\[
127^2R_0\equiv83,\qquad127^2\rho_\infty\equiv44=-83\pmod{127},
\]
其中 \(83\) 非平方。三个原 \(K,L,D\) 的根平方都等于 \(1\bmod127\)，所以每个纤维在 \(\mathbb Q_{127}\) 上有两个根，分别约化为 \(+1,-1\)。

令 \(T=127t\)。由于 \(127z\equiv0\)，分子、分母的约化都是无根二次式 \(T^2-83\)。对每个 \(T\in\mathbb P^1(\mathbb Q_{127})\)，两者的商都是 \(1\bmod127\) 的单位。因此 \(x(t)\) 不可能同时命中同一纤维的两个 \(127\)-进共轭根。若该纤维在有理二次域上分裂或分歧，两种嵌入都必有 \(127\)-进原像，矛盾。故三个拉回四次式对上述**所有 \(c\)** 都不可约。特别地，旧偶覆盖 \(z=0\) 不存在漏掉的特殊比例 \(c\)。

取 \(z=23\cdot173=3979\) 得到一个真正非偶的原生对照。其对合固定点的判别式为
\[
(z^2+\rho_\infty+R_0)^2-4z^2R_0\equiv54\pmod{113},
\]
是非平方单位，故对合没有有理固定点，不能经有理 Möbius 变换化为 \(t\mapsto-t\)。

在 \(t=0\)，可对 \(c,v_*\) 做 CRT 以保留原六处参数精度。这里 \(x(0)=-cR_0/(z^2+\rho_\infty)\)。还可同时保留原 113 正控，以及 \(c\equiv6\bmod23,\ c\equiv38\bmod173,\ v_*\equiv1\bmod23,173\)。两轴修复函数可取
\[
v(t)=t/x(t)+(t-z)+\gamma\big((t-z)^2+\rho_\infty\big),
\qquad
\gamma=(v_*+z)/(z^2+\rho_\infty).
\]
它满足 \(v(0)=v_*\)。在零轴，\((xv)^2-x^2\rho\) 的一次系数是 \(\gamma\) 的非恒定线性式，所以至多排除一个有理 \(\gamma\)。在极轴，\(v\) 的剩余值为 \(t-z\)，其平方恰为 \(-\rho_\infty\)。这给了同时修好两轴并保留标记的对照，仍受两个闭极点的障碍。

**范围边界。** 在第一层非塌缩类 \(127z\equiv1\bmod127\)、\(c\equiv6\bmod127\) 中，两个目标 \(+1,-1\) 都有简单原像，分别可取 \(T\equiv52,42\)。所以不能把 \(127\) 的统一证明外推到这一层。这个正控证明的是两个 \(127\)-进原像存在，尚未证明某个原生四次式在 \(\mathbb Q\) 上分裂。对于确有 \(K,L,D\) 分裂半支的任意覆盖，上面的次数式仍有效，单极点问题在该范围内未解决。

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
z1=(52498533093778106765765544227648373909789473703246068113105717946370654496206978359702640775,
    2463009727900660324283915010027071907035613776490966491008755029841614080850919965050907919)

def mod(x,m):
    x=Q(x)
    return x.numerator*pow(x.denominator,-1,m)%m

def norm(a): return sum(x*x for x in a)
def add(a,b): return tuple(x+y for x,y in zip(a,b))

def native(p):
    m=p**12
    d,e=[[(pow(b,C,m)-pow(b,C-L*j,m))%m for j in js]
         for b,L,js in ((3,U,(R-1,R)),(5,V,(R,R-1)))]
    wb=norm(B)
    det=2*(w[0]*z1[1]-w[1]*z1[0])
    assert mod(wb,p) and mod(det,p)
    f,g=-d[0]*wb-norm(w),(d[1]-d[0])*wb-norm(z1)
    A=((f*z1[1]-g*w[1])/det,(w[0]*g-z1[0]*f)/det)
    J,M,N=map(norm,(A,add(A,w),add(A,z1)))
    L=-J*J+2*d[0]*wb*J+d[0]*(d[1]-d[0])*wb**2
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
    return b2*(b1-b2)/(j*b1),a2*(a1-a2)/(j*a1)

p=127
data=native(p)
_,_,a1,a2,b1,b2,*_=data
r,h=axes(data)
assert [mod(p*p*y,p) for y in (r,h)]==[83,44]
assert pow(83,63,p)==126
assert [mod(y,p) for y in
        (-b1/a1,-b2/a2,-(b1-b2)/(a1-a2))]==[1,1,1]

p=173
_,_,a1,a2,b1,b2,s1,s2,_=native(p)
ratios=[mod(((1-e*s1)*b2-(1-f*s2)*b1)/
            ((1-e*s1)*a2-(1-f*s2)*a1),p)
        for e in (1,-1) for f in (1,-1)]
assert ratios==[8,86,147,97]
assert pow(-1,86,p)==1 and all(pow(a,86,p)==172 for a in ratios)

shift=3979
data=native(113)
r,h=axes(data)
assert mod(shift*shift+h,113)==48
assert mod((shift*shift+h+r)**2-4*shift*shift*r,113)==54
assert pow(54,56,113)==112

def norms(data,x,v):
    F,_,a1,a2,b1,b2,_,_,ds=data
    v=Q(v)
    k,l=a1*x*x+b1,a2*x*x+b2
    rho=l*(k-l)/((a1*b2-a2*b1)*x*x*k)
    W,S=v-rho/v,v+rho/v
    N=F*((1+x*S/W)**2+(k*W/4+(a1*x*x*rho-1)/W)**2)
    return W,[N+d for d in ds]

_,ns=norms(data,7*data[1],5471)
assert [mod(113**2*n,113**2) for n in ns]==[0,0,0]
for p,c,expected in ((23,6,[19,15,14]),(173,38,[152,150,92])):
    data=native(p)
    r,h=axes(data)
    W,ns=norms(data,-c*r/(shift*shift+h),1)
    assert mod(W,p) and [mod(n,p) for n in ns]==expected

# First noncollapsed class: Z=127*z=1, c=6 modulo 127.
for e,T,d in ((1,52,49),(-1,42,124)):
    c,p,r,Z=6,127,83,1
    assert (r*(c-e)**2+c*e*Z*Z)%p==d and pow(d,63,p)==1
    assert ((c-e)*T*T+2*e*Z*T-c*r-e*(Z*Z-r))%p==0
    assert (2*(c-e)*T+2*e*Z)%p

print("PASS: uniform 127 obstruction, four M fields, nonsplit deck, marked controls")
```
