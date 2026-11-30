# Global denominator restrictions on a fixed tangent slice

This note builds on #736 and #739. The necessary divisibilities require the original normalization; none is permission to scale the point. The verifier checks native controls at 23 and 113, and the independent test checks the rational identity and gcd bounds on 7,204 generated cases. Neither program exhausts the fixed native slice.

固定切平面参数 \(\eta\) 后，**每个可能产生整数目标的 \(v\) 都受三个显式整数的整除约束**。其中 \(v^2-\rho\) 的好素因子还必须取满一个固定判别量的对应深度，并满足下一位带符号的消去同余。原指数在分裂素数 \(113\) 处给出了通过和失败的两种提升。

这些约束也给出一个严格反控族：保留原六处标记，并在 \(23\) 和 \(113\) 处都通过时，仍能显式构造无穷多个非整数目标。尚未找到保留原六处标记的全局整数点。

### 固定 \(\eta\) 的全因子限制

沿用 \(F,d_i,e_i\)，取切平面映射有定义的固定 \(\eta\ne0\)，并记
\[
\zeta=\sigma\eta,\quad a=a_1\zeta^2,\quad b=b_1,\quad
\kappa=a+b,\quad \delta=a\rho-1,\quad
\Delta=4\zeta^2\rho+\delta^2.
\]
这里 \(a_i=d_i/(F+d_i)\)、\(b_i=e_i/F\)，且
\[
t=\frac{a_2\zeta^2+b_2}{a_1\zeta^2+b_1},\qquad
\rho=\frac{t(1-t)}{b_2-tb_1}.
\]
设 \(\rho=q/r\ne0,\ v=u/w\ne0\)，两分数均约分，且 \(r,w>0\)。定义
\[
P=ru^2-qw^2,\qquad Q=ru^2+qw^2,\qquad T=ruw .
\]
只取 \(P\ne0\)。实际第一组和坐标的范数 \(N_0=n-H\) 为
\[
N_0
=F\left[\left(1+\frac{\zeta S}{W}\right)^2+
             \left(\frac{\kappa W}{4}+\frac{\delta}{W}\right)^2\right],
\qquad
W=P/T,\quad S=Q/T .
\]

令 \(m\) 为 \(F,\zeta,a,b\) 的分母的最小公倍数，写
\[
(f,h,A,B)=m(F,\zeta,a,b),\qquad D_\Delta=4h^2qr+(Aq-mr)^2=m^2r^2\Delta .
\]
则 \(N_0\) 的**精确整值检验**是
\[
16m^3T^2P^2\mid
\mathcal R,\qquad
\mathcal R=f\left[16T^2(mP+hQ)^2+
          (AQ^2+BP^2-4mT^2)^2\right].
\]
特别地，任何整数目标都必须满足
\[
\boxed{
u^2\mid f(A+B)^2q^4,\qquad
w^2\mid f(A+B)^2r^4,\qquad
P\mid
\begin{cases}
16fD_\Delta q^2r^6,&D_\Delta\ne0,\\
64fmh q^2r^6,&D_\Delta=0.
\end{cases}}
\]
这些必要约束包括固定 \(F\) 的分母及所有坏素数。它们把固定 \(\eta\) 的候选严格缩为有限集。

前两式来自分别模 \(u^2,w^2\) 读取 \(\mathcal R\)。第三式用 \(Q^2=P^2+4(q/r)T^2\) 展开到第二位：
\[
r^2\mathcal R\equiv
16f\bigl(D_\Delta T^4+2mh r^2T^2P Q\bigr)\pmod{P^2}.
\]
若 \(D_\Delta\ne0\)，先得 \(P\mid16fD_\Delta T^4\)。若 \(D_\Delta=0\)，则得 \(P\mid32fmh r^2T^2Q\)。由 \(\gcd(u,w)=\gcd(q,r)=1\) 可得
\[
\gcd(P,T^4)\mid q^2r^6,\qquad
\gcd(P,T^2)\mid |q|r^3,\qquad
\gcd(P,Q)\mid2|q|r .
\]
例如 \(p\mid q\) 且 \(p\mid P\) 时必有 \(p\mid u\)，只有 \(2v_p(u)=v_p(q)\) 时两项才可能进一步消去。此时 \(v_p(T^4)=2v_p(q)\)。\(p\mid r\) 时同理，消去情形下 \(v_p(T^4)=6v_p(r)\)。这也解释了为什么不必假设 \(P\) 与 \(T\) 互素。

### 好素数的精确深度与符号

称奇素数 \(p\) 为好素数，若 \(F,\zeta,\rho\) 都是 \(p\)-进单位，且 \(a,b\) 在 \(p\) 处整。对这类 \(p\)，整值条件可直接按它落在哪个因子上判断。

- 若 \(p\mid uw\)，条件恰为 \(v_p(uw)\le v_p(\kappa)\)。因为 \(W\) 的阶为 \(-v_p(uw)\)，而 \(S/W\) 整，任何负阶只能来自第二个平方。
- 若 \(p\mid P\)，写 \(j=v_p(P)>0\)，令 \(J=\zeta S\)。条件恰为
  \[
  \boxed{\quad v_p(\Delta)=j,\qquad \Delta/W+2J\equiv0\pmod{p^j}.\quad}
  \]
  证明是
  \[
  W^2N_0/F
  =\Delta+2WJ+W^2(1+\zeta^2+\delta\kappa/2)+\kappa^2W^4/16 .
  \]
  此处 \(J\) 为单位，前两项必须在恰好 \(j\) 阶开始消去。

因此 \(P\) 的好素数部分只能取 \(\Delta\) 分子相应的**整枚素数幂**。它没有好惰性素因子，因为 \(\Delta\equiv0\bmod p\) 会推出 \(\delta^2\equiv-J^2\bmod p\)，且 \(J\) 为单位。在分裂处，两个高斯方向只有一个能模 \(p\) 消去，所选方向必须延续到 \(p^{2j}\)。仅检查 \(p^j\mid\Delta\) 会漏掉这个条件。若 \(\Delta=0\)，则 \(P\) 没有任何好素因子。

### 原指数的分裂对照及整个失败族

用原 \(C,U,V,R,d_i,e_i\) 和同一个 \(F\)，在 \(p=113\) 处规定 \(\eta\equiv7\bmod113^2\)。复验给
\[
\rho\equiv11814,\qquad \Delta\equiv6441=57\cdot113\pmod{113^2}.
\]
下面两个 \(v\) 都是 \(47\bmod113\)，且 \(v_{113}(P)=1\)，但下一位分开了：

| \(v\bmod113^2\) | \(W\bmod113^2\) | \(113^2N_i\bmod113^2\)，对三个 \(i\) |
|---:|---:|---:|
| \(5471\) | \(11187\) | \(0\) |
| \(5584\) | \(11413\) | \(5650=50\cdot113\) |

所以前者三组范数在 \(113\) 处都整，后者三组都恰有一位分母。同样的 \(P\) 深度与同一个 \(\Delta\) 深度，不能代替带符号同余。

现在保留上轮原六处的两组参数剩余类，精度仍取 \(E=C-UR+512\)。在 \(\eta\) 的 CRT 中加上 \(\eta\equiv1\bmod23,\ \eta\equiv7\bmod113^2\)，取最小代表并冻结为 \(\eta_*\)。在 \(v\) 的 CRT 中加上 \(v\equiv2\bmod23,\ v\equiv5471\bmod113^2\)，仍用原来的 \(D_*v\) 整数坐标取最小代表，得到 \(v_*\ge0\)。原六处的精度及除法损失保持原证明，新增两处是互素拼接。复验给 \(23\) 处三个范数均为单位，且 \(\Delta\equiv10\bmod23\)，所以这一固定切片的 \(D_\Delta\ne0\)。

令 \(M\) 为这八处对 \(v\) 的公共整数步长，\(\mathcal C=f(A+B)^2q^4>0\) 按固定 \(\eta_*\) 计算。**对每个整数 \(s\ge1\)**，
\[
v_s=v_*+M(\mathcal C+s)
\]
保留八处读数，但 \(v_s>\sqrt{\mathcal C}\)。由于 \(v=u/w\) 且 \(w\ge1\)，这与整数目标必须满足的 \(u^2\mid\mathcal C\) 矛盾。该反控无需寻找任何遗漏素数，且参数及目标的分子、分母位长为 \(O(\log H+\log(s+1))\)。它排除的是明确的切片尾部。有限切片中是否存在全局整数点，仍须用完整整除式判别。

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

def norm(v): return sum(x*x for x in v)
def add(v,w): return tuple(x+y for x,y in zip(v,w))

def mod(x,m):
    x=Q(x)
    return x.numerator*pow(x.denominator,-1,m)%m

def native(p,eta):
    m=p**4
    d,e=[[(pow(b,C,m)-pow(b,C-L*j,m))%m for j in js]
         for b,L,js in ((3,U,(R-1,R)),(5,V,(R,R-1)))]
    D=2*(w[0]*z[1]-w[1]*z[0])
    W=norm(B)
    assert mod(D,p) and mod(W,p)
    f,g=-d[0]*W-norm(w),(d[1]-d[0])*W-norm(z)
    A=((f*z[1]-g*w[1])/D,(w[0]*g-z[0]*f)/D)
    J,M,N=map(norm,(A,add(A,w),add(A,z)))
    L=-J*J+2*d[0]*W*J+d[0]*(d[1]-d[0])*W*W
    assert all(mod(x,p) for x in (J,M,N,L))
    F=L*L/(4*W*J*M*N)
    assert all(mod(F+x,p) for x in d)
    a1,a2=(x/(F+x) for x in d)
    b1,b2=(x/F for x in e)
    zz=Q(pow(3,1-(C-U*R)//2,m)*eta,2)
    a=a1*zz**2
    assert mod(a+b1,p)
    t=(a2*zz**2+b2)/(a+b1)
    c=b2-t*b1
    assert mod(c,p)
    return F,zz,a,b1,t*(1-t)/c,(0,d[0]+e[0],d[1]+e[1])

def evaluate(data,v):
    F,zz,a,b,rho,ds=data
    v=Q(v)
    W,S=v-rho/v,v+rho/v
    delta=a*rho-1
    Delta=4*zz*zz*rho+delta*delta
    N=F*((1+zz*S/W)**2+((a+b)*W/4+delta/W)**2)
    return W,Delta,Delta/W+2*zz*S,[N+d for d in ds]

data=native(113,7)
assert mod(data[4],113**2)==11814
for v,ww,nn in ((5471,11187,0),(5584,11413,5650)):
    W,D,check,Ns=evaluate(data,v)
    assert mod(D,113**2)==6441 and mod(W,113**2)==ww
    assert [mod(113**2*x,113**2) for x in Ns]==[nn]*3
    assert (mod(check,113)==0)==(nn==0)

W,D,_,Ns=evaluate(native(23,1),2)
assert mod(W,23) and mod(D,23)==10
assert [mod(x,23) for x in Ns]==[11,7,6]
print("PASS: 113 lifts split; all three norms pass at 23")
```
