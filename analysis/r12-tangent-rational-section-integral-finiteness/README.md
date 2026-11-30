# Effective integral finiteness on odd-degree tangent sections

Continues #742. Statements concern nondegenerate rational sections in the original tangent chart. The result is an effective restriction on an individual curve, not a uniform height bound on the full two-parameter surface. Native modular controls and a separately labeled toy exhaustive enumeration accompany the proof.

**给定任意有理函数 \(v=g(x)\)，原尺度整数目标只可能出现有限次，而且可以在两个显式因子表中穷尽。** 更一般地，若 \(x=x(t)\) 是奇次数有理函数，则任意固定的 \(v=v(t)\) 也只能给出有限多个整数目标。这是原切平面上关于整数点的限制，不需要增加素数面板。

由此得到一个原生两参数同动反控。它保留原六处物理标记，\(x\) 在 23 处始终为单位，三个范数在 23 和 113 处也始终通过，但超过一个精确系数界后，整条参数尾部都不可能产生整数目标。

### 1. 两个轴上的极点给出有限性

沿用 \(x=\sigma\eta\)、\(a_i=d_i/(F+d_i)\)、\(b_i=e_i/F\)，记
\[
k=a_1x^2+b_1,\quad \ell=a_2x^2+b_2,\quad J=a_1b_2-a_2b_1,\quad
\rho=\frac{\ell(k-\ell)}{Jx^2k}.
\]
设 \(R_x=x^2\rho,\ W=v-\rho/v,\ S=v+\rho/v\)。实际目标余量为
\[
\Phi(x,v)=n-H=
F\left[\left(1+\frac{xS}{W}\right)^2+
\left(\frac{kW}{4}+\frac{a_1R_x-1}{W}\right)^2\right].
\]
原系数满足 \(0<a_1<a_2<1\)、\(b_1>b_2>0\)、\(J<0\)。因此
\[
R_0=R_x|_{x=0}<0,\qquad \rho_\infty=\rho|_{x=\infty}>0 .
\]
另有 \(\Delta_0=4R_0+(a_1R_0-1)^2\ne0\)，下面的模 23 复验给出其非零读数。

把上一轮逐素数分类用在 \(\mathbb Q(t)\) 的闭点赋值上。该处特征为零，非零有理常数都是单位。

- 在 \(x(t)\) 的零点，若 \(\Phi\) 无极点，则必须有 \(xv\) 为单位，且其剩余类平方等于 \(R_0\)。精确条件仍是 \(v_{\mathfrak p}((xv)^2-R_x)=v_{\mathfrak p}(x)\)。深度不足时第二坐标留有极点，深度过高时由 \(\Delta_0\) 留下极点。
- 在 \(x(t)\) 的极点，若 \(\Phi\) 无极点，则必须有 \(v\) 为单位，且其剩余类平方等于 \(-\rho_\infty\)。精确条件仍是 \(v_{\mathfrak p}(v^2+\rho)\ge -v_{\mathfrak p}(x)\)。这里包括 \(v^2-\rho\) 自身消去的分支，该分支会加深第二坐标的极点。

所以，只要零点纤维和极点纤维各有一个剩余域缺少相应平方根的闭点，\(\Phi(x(t),v(t))\) 就有两个来自不同纤维的极点。奇次数 \(x(t)\) 自动满足条件。每个纤维的带重数总次数为奇数，故各含一个奇次数闭点，其剩余域不可能包含该虚二次域。特别地，\(x=t,\ v=g(t)\) 时，\(0,\infty\) 都迫出极点。

**从两个极点到有效有限性只需要 Bézout。** 将 \(\Phi(x(t),v(t))\) 约为 \(P(t)/Q(t)\)，写成同次数的整数二元齐次式 \(P_h,Q_h\)。对两个仿射图分别做扩展欧几里得并清分母，得到
\[
A_0P_h+B_0Q_h=c_0w^{e_0},\qquad
A_\infty P_h+B_\infty Q_h=c_\infty u^{e_\infty}.
\]
若 \(t=u/w\) 已约分且 \(\Phi\) 整，则 \(Q_h(u,w)\mid P_h(u,w)\)，从而
\[
|Q_h(u,w)|\mid \operatorname{lcm}(|c_0|,|c_\infty|)=C_* .
\]
再将 \(Q_h\) 分别与 \(x(t)\) 的齐次分子、分母取 gcd，得到两个互素、正次数的原始整系数因子 \(G_0,G_\infty\)。不需要分解 \(Q_h\)。它们的两个仿射图 Bézout 恒等式同样可算。若其中一式为 \(G_0A+G_\infty B=cZ^e\)，在 \(|Z|=\max(|u|,w)\) 的图上就有
\[
\max(|u|,w)^{\min(\deg G_0,\deg G_\infty)}
\le C_*\,\frac{\|A\|_1+\|B\|_1}{|c|}.
\]
这给出完整有限搜索的整数边界。原 CRT 标记仍须在最终候选上照原式验收。

对于有理图 \(v=g(x)\)，有更小的确定性枚举。将 \(\Phi(x,g(x))=P(x)/Q(x)\) 写成约分后的整系数比。两极点保证 \(P(0)\ne0,\ Q(0)=0,\ \deg P>\deg Q\)。所以整数候选 \(x=u/w\) 必须满足
\[
\boxed{|u|\mid |P(0)|,\qquad w\mid |\operatorname{lc}P|.}
\]
直接对齐次分子模 \(u,w\) 读取首尾项即得。枚举这两个因子表，先筛原标记和图的定义域，再检查完整整除，得到确切答案。对中小系数，这是一个可运行的完整枚举。对原巨幂切片，本轮没有展开系数或跑完因子表。

### 2. 两参数都变化的原生失败族

取上一轮六处已复验的参数近似类，精度仍为 \(E=C-UR+512\)。加入
\[
\eta\equiv1,\ v\equiv2\pmod{23},\qquad
\eta\equiv7,\ v\equiv5471\pmod{113^2}.
\]
按原法对 \(\eta\) 及 \(D_*v\) 取 CRT 代表，记为 \(\eta_*,v_*\)。令 \(M\) 为所有这些条件对 \(\eta,v\) 共用的整数步长。取
\[
\eta=\eta_*+Mj,\qquad v=v_*+Mj,\qquad j\ge0.
\]
两参数都变化，且精确落在有理图 \(v=x/\sigma+v_*-\eta_*\) 上。三个范数在 23 处的单位读数为 \(11,7,6\)，在 113 处也通过原带符号消去。\(W\) 在 23 处为单位，所以整条直线没有落到 \(W=0\) 的非仿射边界。原 \(\rho=0\) 也不会发生，因为它要求 \(x^2=(b_1-b_2)/(a_2-a_1)\)，后者模 23 是非平方单位。

对该图取上节的 \(P,Q\)。**凡 \(\sigma(\eta_*+Mj)>|P(0)|\)，目标必定非整数。** 这是一个由原系数完全指定的截断，无需寻找哪枚遗漏素数制造了分母。它也不判定截断之前的任何候选。

次数条件不能直接删去。原系数就允许
\[
x(t)=\frac{t^2-R_0}{t^2+\rho_\infty},\qquad
v(t)=t(1+1/x(t))
\]
同时通过两条原轴的无极点条件。在 \(t^2=R_0\) 处，所需的一阶系数为 \(3R_0+\rho_\infty\ne0\)，其模 23 读数为 2。在 \(t^2=-\rho_\infty\) 处，\(v^2+\rho\) 至少消去一阶。这个例子仍在参数 \(t=0,\infty\) 处出现其他极点，因而也只有有限多个整数输出。它说明，对偶次数曲线必须检查实际剩余域和其他极点。两参数曲面的全局整数存在性仍未闭合。

### 内联复验

下方重算原指数在 23、113 的正控，并用一个**合成的小系数切片**测试完整因子枚举。后者的全部整值输入是 \(-1,1\)，没有将其计入原指数结果。

```python
from fractions import Fraction as Q
from math import prod, gcd, isqrt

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

def norm(x): return sum(t*t for t in x)
def add(x,y): return tuple(a+b for a,b in zip(x,y))

def coefficients(p):
    m=p**5
    d,e=[[(pow(b,C,m)-pow(b,C-L*j,m))%m for j in js]
         for b,L,js in ((3,U,(R-1,R)),(5,V,(R,R-1)))]
    WB=norm(B)
    det=2*(w[0]*z[1]-w[1]*z[0])
    assert mod(WB,p) and mod(det,p)
    f,g=-d[0]*WB-norm(w),(d[1]-d[0])*WB-norm(z)
    A=((f*z[1]-g*w[1])/det,(w[0]*g-z[0]*f)/det)
    J,M,N=map(norm,(A,add(A,w),add(A,z)))
    L=-J*J+2*d[0]*WB*J+d[0]*(d[1]-d[0])*WB*WB
    assert all(mod(t,p) for t in (J,M,N,L))
    F=L*L/(4*WB*J*M*N)
    assert all(mod(F+t,p) for t in d)
    a1,a2=(t/(F+t) for t in d)
    b1,b2=(t/F for t in e)
    sig=Q(pow(3,1-(C-U*R)//2,m),2)
    return F,sig,a1,a2,b1,b2,(0,d[0]+e[0],d[1]+e[1])

def evaluate(data,eta,v):
    F,sig,a1,a2,b1,b2,ds=data
    x,v=sig*eta,Q(v)
    k,l=a1*x*x+b1,a2*x*x+b2
    j=a1*b2-a2*b1
    rho=l*(k-l)/(j*x*x*k)
    W,S=v-rho/v,v+rho/v
    N=F*((1+x*S/W)**2+(k*W/4+(a1*x*x*rho-1)/W)**2)
    return x,W,[N+d for d in ds]

data=coefficients(23)
_,_,a1,a2,b1,b2,_=data
j=a1*b2-a2*b1
R0=b2*(b1-b2)/(j*b1)
Ri=a2*(a1-a2)/(j*a1)
assert [mod(x,23) for x in
        (R0,Ri,4*R0+(a1*R0-1)**2,3*R0+Ri)]==[15,3,3,2]
assert pow(mod((b1-b2)/(a2-a1),23),11,23)==22
x,W,N=evaluate(data,1,2)
assert mod(x,23) and mod(W,23)
assert [mod(n,23) for n in N]==[11,7,6]
for v,answer in ((5471,0),(5584,5650)):
    _,W,ns=evaluate(coefficients(113),7,v)
    assert mod(W,113)==0 and mod(W,113**2)!=0
    assert [mod(113**2*n,113**2) for n in ns]==[answer]*3
print("native: unit at 23; 113 accepts 5471 and rejects 5584")

def divisors(n):
    out=set()
    for d in range(1,isqrt(n)+1):
        if n%d==0:
            out.update((d,n//d))
    return sorted(out)

def graph_candidates(p0,pinf,evaluate,allowed=lambda x: True):
    result={}
    for a in divisors(abs(p0)):
        for b in divisors(abs(pinf)):
            if gcd(a,b)!=1:
                continue
            for x in (Q(a,b),Q(-a,b)):
                if allowed(x):
                    n=evaluate(x)
                    if n is not None and n.denominator==1:
                        result[x]=int(n)
    return result

def toy(x):
    # F=14400, a1=1/2, a2=2/3, b1=2, b2=1, v=x.
    A=15*x**6+56*x**4+18*x*x+36
    B=15*x**6+64*x**4-18*x*x-36
    C=2*x**4-24*x*x-78
    if not x*A or x*x==6:
        return None
    # Numerator constant and leading coefficients are 36**4 and 15**4.
    return ((120*x**3*(A+x*B))**2+(A*A+120*x**6*C)**2)/(x**6*A*A)

assert graph_candidates(36**4,15**4,toy)=={Q(-1):10057,Q(1):21577}
print("toy: complete integer-output list has x=-1,+1")
```
