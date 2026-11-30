# Two rank-zero obstructions to direct Pell parameter enrichment

Continues #770. For the direct norm-one conic, uniform +9 and +16 exclude both uniform +4 and uniform +13. A claim about actual isolated protected integers would need more. The same protected second Pell-29 progression does have whole-progression odd-valuation negative controls for +1 and +20.

**直接参数路线已对 \(+13\) 和 \(+4\) 全局排除。** 对任何有理数 \(\lambda>0\)，在 \(Y^2=1+\lambda Z^2\) 的函数域中，若 \(t+9,t+16\) 都是高斯范数，则 \(t+13,t+4\) 都不能再成为高斯范数。证明只需两个秩零椭圆商，与 47 个负门的见证素数无关。

这不决定新 Pell-29 指数类上的单个整数值。该类的 \(t+4,t+13\) 仍未判定，未取得第九项。另核得这条实际指数类上的 \(t+1,t+20\) 分别有固定惰性素数 31、47 的精确赋值一。

## 两个秩零障碍

直接同时给出 \(+9,+16\) 的选参条件为
\[
\lambda=\frac{30-x^2}{9},\qquad
0<x^2<30,\qquad x^2+15,\ x^2+120\in\mathbb Q^2.
\]
这个条件来自三个简单零点 \(Z^2=-3/10,-3/50,-1/5\)。在 \(Z^2=-q\) 处，若 \(1-\lambda q\ne0\)，必要条件是 \(\lambda q-1\) 在 \(\mathbb Q(\sqrt{-q})\) 中为平方。对实数 \(\lambda\)，低分支要求 \(1/q-\lambda\) 为有理平方，高分支要求 \(\lambda q-1\) 为有理平方。区间 \(10/3\le\lambda<50/3\) 被 3 进赋值排除：比较 \({50}/{3}-\lambda\) 与 \(3\lambda/10-1\)，而在 \(v_3(\lambda)=-1\) 时由 \(+16\) 排除。若 \(\lambda\ge50/3\)，写 \(\lambda=5(1+c^2)\)，第一因子要求 \((1+3c^2)/2\) 为平方，在 3 处不可能。因此三个条件都落在低分支。

**加 \(+13\)。** 因式分解
\[
t+13=(1+10Z^2)(13+50Z^2)
\]
的第一因子已要求 \(10-\lambda\) 为有理平方，即 \(x^2+60\) 为平方。于是 \(X=x^2>0\) 给出
\[
E_{13}\colon V^2=X(X+15)(X+60)
\]
上的有理点。下述下降证书证明其有理点只有无穷远点和三个二阶点，均不能给出 \(X>0\)。因此无需再使用 \(+13\) 的第二个条件 \(x^2+60/13\in\mathbb Q^2\)。

**加 \(+4\)。** 此处的两个零点平方值为 \(-q_\pm\)，其中 \(q_\pm=(9\pm\sqrt{61})/50\)。\(q_\pm\) 的二次范数是 \(1/125\)，所以原零点域 \(\mathbb Q(\sqrt{61},\sqrt{-q_\pm})\) 不含 \(i\)。因 \(\lambda<10/3\)，\(\lambda q_\pm-1\) 在至少一个实嵌入下为负，故平方条件只能来自低分支，要求
\[
x^2+\frac{345}{2}+\frac{45}{2}\sqrt{61}
\quad\text{在 }\mathbb Q(\sqrt{61})\text{ 中为平方}.
\]
取二次域范数得 \(x^4+345x^2-1125\in\mathbb Q^2\)。于是 \(X=x^2>0\) 给出
\[
E_4\colon V^2=X(X^2+345X-1125)
\]
上的有理点。该曲线的有理点只有无穷远点和 \((0,0)\)，也排除了 \(X>0\)。

## 下降证书

对 \(E:y^2=x(x^2+ax+b)\)，二同源曲线的系数为 \((-2a,a^2-4b)\)。横坐标平方类映射在 \((0,0)\) 的值为 \([b]\)。一个候选有符号平方自由类 \(d\mid b\) 若来自有理点，则
\[
N^2=dU^4+aU^2V^2+(b/d)V^4,\qquad \gcd(U,V)=1
\]
有整解。逐个模数检查时，至少一个 \(U,V\) 为单位，故可将其中一个归一为 1。两个平方类像大小之积等于 \(4\cdot2^{\operatorname{rank}E}\)。[Silverman–Tate，二同源下降](https://link.springer.com/chapter/10.1007/978-3-319-18588-0_3)

| 曲线系数 \((a,b)\) | 使用的模数 | 最后保留的平方类 |
|---|---|---|
| \((75,900)\) | \(16,27\) | \(-15,1\) |
| \((-150,2025)\) | \(81,125\) | \(1,15\) |
| \((345,-1125)\) | \(27,125\) | \(-5,1,3\) |
| \((-690,123525)\) | \(16,243\) | \(1,61\) |

两条同源曲线都只有非负横坐标，所以其表中类取正。第三行的 3 也必须删除：平方类像是群，且包含 \(-5=[-1125]\)，若含 3 就必须含已被排除的 \(-15\)。于是两个秩均为零。良好约化点数分别为 \(E_{13}(\mathbb F_7),E_{13}(\mathbb F_{13})\) 的 \(8,12\) 和 \(E_4(\mathbb F_7),E_4(\mathbb F_{11})\) 的 \(4,10\)，扭点上界恰由已知二阶点达到。

## 实际整数对照

- 在**新八正指数类**上，下方重放核得
  \[
  t+1\equiv27\cdot31\pmod{31^2},\qquad
  t+20\equiv3\cdot47\pmod{47^2}.
  \]
  原 47 个负门均通过，\(2t+73\equiv4259\cdot4017\bmod4259^2\)。该类的 \(t+4,t+13\) 在全部指定见证素数处都是单位，且未重新引入 23、43、59 三个已移除的 \(+13\) 阻断。
- 在**筛门之外**的 Pell-29 种子 \(Z=5460\) 上，同一个 \(t\) 确实有
  \[
  t+4=640162002^2+185898800^2,\qquad
  t+13=251872962^2+617191837^2.
  \]
  但该点的 \(t+36=430672944^2+508808970^2\) 也为范数，且 \(e=73\) 不合格。它说明秩零结论约束统一参数化，不能代替对整数值的判定。

## 独立复验

```python
from math import isqrt

def screen(a,b,ps,signed,mods):
    ds=[1]
    for p in ps:
        ds += [p*d for d in ds]
    if signed:
        ds += [-d for d in ds]
    assert all(b%d==0 for d in ds)
    out=[]
    for q in mods:
        sq={x*x%q for x in range(q)}
        ds=[d for d in ds if any(
            v in sq for r in range(q) for v in
            ((d*r**4+a*r*r+b//d)%q, ((b//d)*r**4+a*r*r+d)%q)
        )]
        out.append(set(ds))
    return out

assert screen(75,900,(2,3,5),True,(16,27)) == [
    {-15,-3,1,5},{-15,1}]
assert screen(-150,2025,(3,5),False,(81,125)) == [
    {1,5,15},{1,15}]
assert screen(345,-1125,(3,5),True,(27,125)) == [
    {-15,-5,1,3},{-5,1,3}]
assert screen(-690,123525,(3,5,61),False,(16,243)) == [
    {1,5,61,305},{1,61}]

def count(a,b,p):
    assert b%p and (a*a-4*b)%p
    s={z*z%p for z in range(1,p)}
    vals=(x*(x*x+a*x+b)%p for x in range(p))
    return 1+sum((v==0)+2*(v in s) for v in vals)

assert [count(75,900,p) for p in (7,13)]==[8,12]
assert [count(345,-1125,p) for p in (7,11)]==[4,10]
print("both rank-zero and torsion certificates verified")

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

def prime(p):
    return p>1 and all(p%i for i in range(2,isqrt(p)+1))

assert 9801**2-29*1820**2==1 and 1820%4==0
t0=t(5460)
assert 640162002**2+185898800**2==t0+4
assert 251872962**2+617191837**2==t0+13
assert 430672944**2+508808970**2==t0+36
assert (2*t0+73)%4259**2==8362993

for p in (23,43,59):
    assert pell(R,p)==pell(M,p)==(1,0)
for h,p,v in ((1,31,27),(20,47,3)):
    assert prime(p) and p%4==3 and pell(M,p*p)==(1,0)
    assert (T(R,p*p)+h)%(p*p)==p*v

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
for c,h,p in rows:
    q=p*p
    a=(c*T(R,q)+h)%q
    assert prime(p) and p%4==3 and a and a%p==0
    assert pell(M,q)==(1,0)
    if (c,h)==(2,73):
        assert a==4259*4017

def vp(n,p):
    e=0
    while n%p==0:
        n//=p
        e+=1
    return e

# W 是 4 的倍数且 Z=3W，所以 64|t、3^4|t。
assert all(pell(R,p*p)==pell(M,p*p)==(1,0) for p in (7,11))
for c,h in forms-{(c,h) for c,h,_ in rows}:
    j=vp(h,2)
    assert (j<=4 and h//2**j%4==3) or any(
        vp(h,p) in (1,3) for p in (3,7,11))
assert all((T(R,p)+h)%p for _,_,p in rows for h in (4,13))
print("47 gates, e=73 and the physical controls verified")
```
