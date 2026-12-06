# Fixed split-factor circuit obstruction on the original Pell-250 orbit

Continues #755. This is a function-field obstruction and a finite-menu specialization statement, not a rejection of arbitrary native norm representations. The explicit finite-height bound applies only to the common-beta subgroup, with r,L,H measured after clearing denominators.

**固定的分裂因子电路只能在有限多个冻结指数上认证 \(t+9\)**，即使它能自选多条辅助 Pell 指数，并从剩余核中移除任意幂次的固定素数块。对只用同一个 Pell 单位的电路，还得到可计算的指数上界。这个结果排除了下文给出的整个有界电路类，并保留原 \(t+13\) 的完整整数范数恒等式作为正控。第十个正项仍未取得。

## 1. 电路范围和零点障碍

设 \(K=\mathbb Q(\sqrt{10})\)，\(X=\beta^{2m}\)，其中 \(m=R+Mk\) 沿用原冻结族。则
\[
A(X)=\frac{X^2+X^{-2}+298}{300},\qquad
B(X)=\frac{X^2+X^{-2}+58}{60},\qquad t+9=9A(X)B(X).
\]

所排除的电路是**固定有限菜单**。每条可用 \(K\) 系数有理运算处理 \(X\) 和有限多个辅助输入，输出有限个高斯范数的积或商，再乘固定标量的可变整数幂。辅助输入可逐点从任意一个预先固定的、由正元素生成的有限生成乘法群中选择。特别地，允许独立选择任意 \(\beta^{n_j}\)，也允许把已认证的 \(6039289^e\) 等固定素数块从目标中移除，其中 \(e\) 可随指数变化。实际采用的分母必须均有定义。

关键是以下函数域命题：
\[
\boxed{\;
9A(cT^d)B(cT^d)\text{ 在 }K(T)\text{ 中不是高斯范数}
\quad(c\in K^\times,\ d\ge1).
\;}
\]
再乘任意非零单项式、再加入任意多个独立变量，结论仍成立。

证明取 \(A\) 的简单零点 \(\alpha=\sqrt{-74}+\sqrt{-75}\)。它与其逆之和、差分别给出两根式，故 \(F=K(\alpha)\) 不含 \(i\)。在
\[
F(i)=K(\sqrt{74},\sqrt{75})(i)
\]
中，\(\alpha/c=i(\sqrt{74}+\sqrt{75})/c\) 仍非平方。若平方根写作 \(a+ib\)，其中 \(a,b\) 在实子域，纯虚条件迫使 \(a=\pm b\)，从而 \((\sqrt{74}+\sqrt{75})/c=\pm2a^2\)。但实子域中存在固定 \(K\) 且同时反转两个根式的自同构，两处实嵌入给出相反符号。

写 \(d=2^v n\)，\(n\) 奇。在 \(F(i)\) 中逐次开平方，每一步仍是二次扩张，理由是新根的范数为负的上一步元素，且 \(-1\) 在该域已是平方。于是某个 \(\theta^{2^v}=\alpha/c\) 满足 \([F(i,\theta):F(i)]=2^v\)，故 \(F(\theta)\) 仍不含 \(i\)。再从 \(T^n-\theta\) 选一个奇次数不可约因子，得到 \(cT_*^d=\alpha\) 且 \(K(T_*)\) 不含 \(i\)。

因此 \(T_*\) 的最小多项式在加 \(i\) 后仍不可约。任何高斯范数在它处的赋值必为偶数，而 \(A(cT^d)\) 在该处有简单零点，\(B\) 非零。单项式在该处没有零极点，所以也不能改变奇赋值。多变量情形对指数向量作整幺模变换即可归约到 \(cT^d\)。

## 2. 从函数恒等式到实际冻结指数

把某条电路的成功等式清分母，得到一个 Laurent 多项式 \(P\)。对实际的零点，把单项式划分成极小消和块。每块除以一个基准项，就得到无真子和消失的乘法群方程。由 Evertse–Schlickewei–Schmidt，每块的项比只有有限种。固定这些比值后，解落在有限个环面平移上。具体地，对单项式比值的整指数矩阵作 Smith 正规形。选一个实际正点作为平移原点后，齐次条件中的正实单位根只能为 1。 [Evertse–Schlickewei–Schmidt，定理 1.1](https://annals.math.princeton.edu/2002/155-3/p04)

在每个保留的平移上，\(P\) 恒为零。实际点的分母非零保证这些分母在该平移上也非恒零。若目标坐标 \(X\) 在其中变化，它就是 \(c\) 乘一个非恒定单项式，电路等式于是违反第 1 节。故每个平移只允许一个 \(X\)，继而只允许一个 \(m\)。这证明了有限性，也覆盖了固定素数块的任意幂次。这里没有给一般有限生成群版本计算具体的最大指数。

### 同一 Pell 底的显式上界

当所有输入都是 \(\beta^{n_i}\)，可绕过乘法群定理。设清分母后的非零 Laurent 多项式共有 \(J\) 项、\(r\) 个变量，单项式指数绝对值至多 \(L\ge1\)。再清常数分母，使系数为代数整数，且在 \(K\) 的两个嵌入下绝对值至多 \(H\ge1\)。对于任何命中，
\[
\boxed{\;
2m\le r!(2L)^{r-1}\,
2(J-1)\bigl(\operatorname{bitlen}(J)+\operatorname{bitlen}(H)\bigr).
\;}
\]

理由是把一个极小消和块按实际指数降序排列，减去首项指数，记指数差为 \(\delta_1=0\le\delta_2\le\cdots\)。非零前缀 \(S_j\) 的共轭绝对值至多 \(JH\beta^{\delta_j}\)，故由非零整范数，\(|S_j|\ge(JH\beta^{\delta_j})^{-1}\)。尾的绝对值至多 \(JH\beta^{-\delta_{j+1}}\)。于是相邻指数差至多 \(2\log_\beta(JH)\)。所有极小块产生的线性约束中，右端绝对值都被方框最后一因子控制，矩阵系数至多 \(2L\)。其整数齐次核必须固定首坐标 \(2m\)，否则沿那条方向会产生第 1 节排除的恒等式。用 Cramer 法则控制首坐标即得上界。

具体到**清分母后** \(r\le20,\ L\le64,\ H\le2^{4096}\) 的整个类，即使用满 \(129^{20}\) 个单项式，仍有 \(2m<3.657\cdot10^{104}<2R\)。因此这个类在原冻结轨道上一次也不能命中。次数或电路结构无界、能引入新素数底的逐点构造，以及孤立整数范数，仍在证明范围之外。

## 原生对照和复验

对原 \(t+13\)，写 \(\beta^m=y+w\sqrt{250}\)、\(Z=2yw\)。下列两个高斯整数的范数为 \(1+10Z^2\) 和 \(13+50Z^2\)，乘积恰为 \(t+13\)：
\[
\frac{15+16y-6y^2+i(20-12y-8y^2)}{25},
\qquad
(2+200w^2)+i(3-100w^2).
\]
原指数为偶数，故 \(y\equiv1\bmod25\)，第一分母整除。这是同一冻结族上的完整符号正控。以下标准库脚本同时验证根域所需的平方类、显式上界、正控系数及原 47 个负门。\(e=73\) 仍精确给出 \(4259\cdot4017\bmod4259^2\)。

```python
from itertools import product
from math import factorial, isqrt, prod

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
beta = (39480499, 2496966)

def square(n):
    return n >= 0 and isqrt(n)**2 == n

def products(gs):
    return [prod(g for g,b in zip(gs,bits) if b)
            for bits in product((0,1), repeat=len(gs))]

for a,b,c in ((74,75,298),(14,15,58)):
    assert b-a==1 and 4*a+2==c
    assert not any(square(x) for x in products((10,a,b))[1:])
    assert not any(square(-x) for x in products((10,-a,-b)))

J=129**20
bound=factorial(20)*128**19*2*(J-1)*(J.bit_length()+4097)
assert bound < 2*R
print("upper bound for 2*m:",bound)

def pell(e,n):
    def mul(a,b):
        x,y=a
        u,v=b
        return (x*u+250*y*v)%n,(x*v+y*u)%n
    a,b=(1,0),beta
    while e:
        if e&1:
            a=mul(a,b)
        b=mul(b,b)
        e//=2
    return a

def ss(a,b):
    out=[0]*(2*max(len(a),len(b))-1)
    for v in (a,b):
        for i,x in enumerate(v):
            for j,y in enumerate(v):
                out[i+j]+=x*y
    return out

assert ss((15,16,-6),(20,-12,-8))==[625,0,-100,0,100]
assert ss((2,0,200),(3,0,-100))==[13,0,200,0,50000]
assert pell(R,25)[0]==pell(M,25)[0]==1
assert (15+16-6)%25==(20-12-8)%25==0
print("native +13 identity verified")

def prime(p):
    return p>1 and all(p%i for i in range(2,isqrt(p)+1))

def target(z):
    return 500*z**4+180*z*z

assert beta[0]**2-250*beta[1]**2==1 and beta[1]%2==0
fixed=(3,7,11,19,23,31)
assert all(pell(R,p*p)==pell(M,p*p)==(1,0) for p in fixed)
forms={(1,e) for e in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms|={(2,e) for e in range(-31,90,4)}
rows=(
 (1,32,2467),(1,34,563),(1,36,443),(1,37,2143),(1,40,463),(1,41,283),
 (2,1,487),(2,5,307),(2,9,163),(2,13,331),(2,17,479),(2,25,151),
 (2,29,643),(2,37,227),(2,41,467),(2,45,787),(2,49,1051),(2,53,751),
 (2,61,431),(2,65,359),(2,73,4259),(2,81,347),(2,85,211),(2,89,587))
for c,e,p in rows:
    n=p*p
    assert prime(p) and p%4==3 and pell(M,n)==(1,0)
    v=(c*target(pell(2*R,n)[1])+e)%n
    assert v and v%p==0
    if (c,e)==(2,73):
        assert v==4259*4017

def vp(n,p):
    v=0
    while n%p==0:
        n//=p
        v+=1
    return v

# beta 的第二坐标为偶数，故 64|t。
# 受保护奇素数处 beta^m 为模 p² 单位元，故 p⁴|t。
for c,e in forms-{(c,e) for c,e,_ in rows}:
    v=vp(e,2)
    assert (v<=4 and e//2**v%4==3) or any(vp(e,p) in (1,3) for p in fixed)
assert len(forms)==47
print("all 47 negative gates and e=73 verified")
```
