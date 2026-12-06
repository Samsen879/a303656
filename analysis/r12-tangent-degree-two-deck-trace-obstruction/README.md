# A deck-involution obstruction for degree-two tangent covers

Continues #754. The theorem applies to degree-two covers with the zero and pole fibers the two specified closed quadratic points. The proof allows arbitrary splitting of all auxiliary fibers. It excludes a one-closed-pole parameterization, not isolated integral values or all higher-degree covers.

**原系数的二次覆盖不存在单极点方案，即使 \(K,L,D\) 全部分裂也一样。** 上一轮需要支撑纤维不分裂。本轮用对合商 \(v^\iota/v\) 的次数约束消去了这个假设。剩下的两个分支都与原两条虚二次轴上的域范数符号矛盾。结论适用于保留原六处标记的覆盖，但不排除单个整数目标，也不覆盖更高次数曲线。

### 规定 \(K\) 分裂的精确方程

沿用原 \(a_i,b_i,F\)，写 \(r=R_0<0,\ h=\rho_\infty>0\)。以 \(K\) 为例，其自然二次域为 \(\mathbb Q(\theta)\)，其中
\[
\theta^2=\xi=-b_1/a_1=-\frac{e_1(F+d_1)}{Fd_1}.
\]
要求两条轴保留原剩余域，并要求 \(K\) 分裂，可以直接取
\[
y^2=-hA^2x^2+2uvx+rB^2,\qquad
u^2+\xi v^2=rB^2-hA^2\xi.
\]
这里 \(A,B\in\mathbb Q^\times\)，且 \(u+v\theta\ne0\)。第二式使 \(x=\theta\) 上的右端恰为 \((u+v\theta)^2\)，所以得到两条不同半支。排除二次式重根后，剩余条件就是这条圆锥曲线具有有理点。对 \(L,D\) 换用各自根平方即可。反过来，将二次扩张写成 \(y^2=P(x)\)，利用两条轴的平方类和在 \(\theta\) 处的平方根，也得到同一个判据。

一个**真正分裂的合成对照**取 \(r=-1/5,\ h=11,\ \xi=-2\) 及 \((A,B,u,v)=(1,5,7,4)\)。圆锥曲线 \(y^2=-11x^2+56x-5\) 有点 \((1/11,0)\)，参数式 \(x=(5t^2+1)/(t^2+11)\) 满足
\[
(5t^2+1)^2+2(t^2+11)^2
=27(t^2-2t+3)(t^2+2t+3).
\]
这是两个不同的闭二次半支。原巨幂系数下是否能实现指定的 \(K\) 分裂，本轮未判定。下面的障碍覆盖该圆锥判据即使成功的情形。

### 对合次数排除所有分裂情况

令 \(\iota\) 为覆盖的对合，\(G=v^\iota/v,\ W=v-\rho/v\)，这里 \(v\) 恢复为原切平面的参数。记零、极轴为 \(\alpha,\beta\)，实际范数为 \(\Phi=n-H\)。

若 \(\Phi\) 在轴上正则，\(G+1\) 在该闭二次点为零。原因是 \(xv\) 或 \(v\) 的剩余值是原负数的平方根，对合交换其正负号。若 \(W\) 在正则点为零，该点必须来自四个 \(M\) 之一，且 \((xv)^2=-(1-\epsilon s_1)^{-2}\)。原四个 \(M\) 的二次域均不含 \(i\)，故这样的拉回点必为闭四次点，对合在该点交换 \(i\) 与 \(-i\)。这里也有 \(G+1=0\)。

设 \(\Phi\) 只有一个极点 \(E\)，记 \(d=\deg E,\ \mu=\operatorname{ord}_E(v),\ \omega=\operatorname{ord}_E(W)\)。令 \(M\) 为所有**正则** \(W\) 零点的总次数，故 \(M\equiv0\pmod4\)。沿用上一轮的次数等式
\[
\mu d=2(1-\mathbf1_{E=\alpha})+K_--L_+-D_+,\qquad
\omega d=4-k_E-M.
\]
每个选取一条半支的正则分裂纤维，对 \(\deg G\) 恰贡献 2。若 \(E\) 与其对合点不同，则另加两处 \(v\) 阶差的绝对值乘 \(d\)。

先记录两个原生符号障碍：

1. **\(W\in\mathbb Q(x)\) 不可能。** 至少一条轴正则，故 \(v\notin\mathbb Q(x)\)。由 \(v^2-Wv-\rho=0\) 得 \(vv^\iota=-\rho\)。在极轴 \(\beta\)，右端剩余值为 \(-h<0\)，而虚二次域的非零范数为正。
2. **\(vv^\iota=c\rho\) 也不可能，其中 \(c\in\mathbb Q^\times\)。** 在 \(\alpha\) 处取 \(xv\) 的范数，在 \(\beta\) 处取 \(v\) 的范数，分别得到 \(cr\) 和 \(ch\)。两者必须正，但 \(r,h\) 异号。

若 \(G\) 为常数，修好的轴迫使它为 \(-1\)。此时 \(v\) 的除子对合不变。除非异常点 \(E\) 分歧且 \(v\) 在那里为奇阶，此除子是拉回除子，因而 \(v\in\mathbb Q(x)\)，矛盾。若 \(E\) 分歧且位于 \(K,L,D\)，第二个次数式迫使 \(\omega\) 为偶数，而变号的 \(W\) 在分歧点必为奇阶。若分歧点在其余纤维，支撑取用次数都是 4 的倍数，第一式给 \(\mu d\equiv2\bmod4\)，与 \(\omega=-|\mu|\) 及第二式矛盾。以下因此可用
\(\deg(G+1)=\deg G\)。

| 唯一极点的位置 | 次数比较及结论 |
|---|---|
| **轴和 \(K,L,D\) 之外，\(\mu\ne0\)** | \(W\) 在 \(E\) 有极点，故 \(M=4+|\mu|d\)。两轴加正则零点给 \(\deg G\ge8+|\mu|d\)，而三个支撑加异常点至多给 \(6+|\mu|d\)。 |
| **轴和 \(K,L,D\) 之外，\(\mu=0\)** | \(\Phi\) 要有极点，\(W\) 必在 \(E\) 为零。故 \(M=0\)。两轴要求至少两条不对称支撑，模 4 又要求奇数条，所以三条都分裂且各取一半。此时 \(vv^\iota\) 与 \(\rho\) 的除子相同，触发符号障碍 2。 |
| **轴 \(\alpha\) 或 \(\beta\)** | 若 \(\mu\) 偏离原轴允许阶 \(-1\) 或 0，则 \(M\ge8\)，仅另一条轴和正则零点就超过 \(\deg G\le6\)。因此 \(\mu\) 取原阶，且 \(M=0\) 或 4。若 \(M=0\)，\(W\) 的除子是拉回除子，触发障碍 1。若 \(M=4\)，次数下界为 6，三条支撑都必须各取一半，触发障碍 2。 |
| **\(K,L,D\) 上的闭四次点** | 模 4 要求另两个支撑中恰有一个取半支，因此 \(\deg G\le2\)。两条修好的轴已经要求至少 4。 |
| **\(K,L,D\) 上的分歧二次点** | 两轴要求另外两个支撑都取半支，因此 \(M=0\)。第二式给异常点处 \(W\) 的阶为 0 或 2。整个 \(W\) 除子是拉回除子，触发障碍 1。 |
| **\(K\) 的一个分裂半支** | 写 \(\omega=-j,\ j\ge1\)。则 \(M=2+2j\)，异常半支与其同胞的 \(v\) 阶差至多 \(j\)。所以 \(\deg G\le2j+4\)，而零点需要 \(2j+6\)。 |
| **\(L,D\) 的一个分裂半支** | 写 \(\omega=-j,\ j\ge0\)。则 \(M=4+2j\)，阶差至多 \(j+1\)。所以 \(\deg G\le2j+6\)，而零点需要 \(2j+8\)。 |

若完全没有极点，则 \(W\) 的极点总次数为 4，故 \(M=4\)。此时两轴和正则零点需要 \(\deg G\ge8\)，仍超过三个支撑给出的 6。退化 \(W\equiv0\) 也不可能：它要求 \(\rho(x(t))\) 为平方，但 \(L,D\) 两个不同闭二次纤维不可能都全分歧，至少一个拉回零点为奇阶。

因此原来的**分裂半支不再是单极点障碍的未决分支**。剩下的是在有两个或更多闭极点的曲线上找实际整数目标，或转向更高次数与其他坐标。

### 内联复验

此脚本核对原 \(D\) 的二次域、四个 \(M\) 域不含 \(i\) 的原生读数、合成圆锥的真实分裂，以及表中最末两行的次数比较。

```python
from fractions import Fraction as Q
from math import prod

R = (prod((103,127,131,151))+1)//2
C,U,V = 20186395111860173428050,696150,156026934144900
B = (Q(36583480988743621527728343103506158134432055850749773277896359978846115805661067748540736067,6),
     Q(23122898807311856197945900702290181598183493558190596499394551249552972676533085395907803329,2))
w = (49638263732345081873048739699875000082264244801514623155805228234296522015218813238998360612,
     42846490410616713182768619149478905302062494551910223215854730342255804992475581614522269140)
z = (52498533093778106765765544227648373909789473703246068113105717946370654496206978359702640775,
     2463009727900660324283915010027071907035613776490966491008755029841614080850919965050907919)

def mod(x,p):
    x=Q(x)
    return x.numerator*pow(x.denominator,-1,p)%p

def norm(a):
    return sum(x*x for x in a)

def native(p):
    m=p**5
    d,e=[[(pow(b,C,m)-pow(b,C-L*j,m))%m for j in js]
         for b,L,js in ((3,U,(R-1,R)),(5,V,(R,R-1)))]
    wb=norm(B)
    det=2*(w[0]*z[1]-w[1]*z[0])
    assert mod(wb,p) and mod(det,p)
    f,g=-d[0]*wb-norm(w),(d[1]-d[0])*wb-norm(z)
    A=((f*z[1]-g*w[1])/det,(w[0]*g-z[0]*f)/det)
    J=norm(A)
    M=norm(tuple(x+y for x,y in zip(A,w)))
    N=norm(tuple(x+y for x,y in zip(A,z)))
    L=-J*J+2*d[0]*wb*J+d[0]*(d[1]-d[0])*wb**2
    assert all(mod(x,p) for x in (J,M,N,L))
    F=L*L/(4*wb*J*M*N)
    assert all(mod(F+x,p) for x in d)
    a1,a2=(x/(F+x) for x in d)
    b1,b2=(x/F for x in e)
    s1=1/(1-2*d[0]*wb*N/L)
    s2=1/(1-2*d[1]*wb*J/L)
    assert (s1*s1,s2*s2)==(1-a1,1-a2)
    return a1,a2,b1,b2,s1,s2

p=23
a1,a2,b1,b2,_,_=native(p)
J=a1*b2-a2*b1
r=b2*(b1-b2)/(J*b1)
h=a2*(a1-a2)/(J*a1)
assert [mod(x,p) for x in
        (r,h,4*r+(a1*r-1)**2,(b1-b2)/(a2-a1))]==[15,3,3,14]
assert pow(14,11,p)==22

p=173
a1,a2,b1,b2,s1,s2=native(p)
ratios=[mod(((1-e*s1)*b2-(1-f*s2)*b1)/
            ((1-e*s1)*a2-(1-f*s2)*a1),p)
        for e in (1,-1) for f in (1,-1)]
assert ratios==[8,86,147,97]
assert pow(-1,86,p)==1 and all(pow(a,86,p)==172 for a in ratios)

# Synthetic split conic over Q(sqrt(-2)).
assert 7**2-2*4**2==Q(-1,5)*5**2-11*(-2)
for t in range(-4,5):
    x=Q(5*t*t+1,t*t+11)
    y=(5-x)*t
    assert y*y==-11*x*x+56*x-5
    assert (5*t*t+1)**2+2*(t*t+11)**2==27*(t*t-2*t+3)*(t*t+2*t+3)

# Exceptional split K, and exceptional split L or D.
for M in range(0,17,4):
    for pole in (True,False):
        omega=(1 if pole else 2)-M//2
        rho_order=-1 if pole else 1
        siblings=(0,-1) if pole else (0,1)
        for mu in (omega,rho_order-omega):
            if min(mu,rho_order-mu)==omega:
                assert 2*max(abs(mu-j) for j in siblings)+4 < 4+M

print("PASS: native field gates, split conic control, exceptional trace bounds")
```
