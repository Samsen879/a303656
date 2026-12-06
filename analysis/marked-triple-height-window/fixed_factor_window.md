# The full ordinary-height window for the marked triple

This is a follow-up to [#765](https://github.com/Samsen879/a303656/pull/765), [#768](https://github.com/Samsen879/a303656/pull/768), and [#774](https://github.com/Samsen879/a303656/pull/774). No native ordinary-height triple is certified. The deterministic bound is for the specified positive direction band and one fixed factor. The leading term describes a scale regime with the height ratio tending to the displayed constant, and the phase average is over translated roots, not over the original target. The executable replay checks the exact native residue data and window identities, not an asymptotic or a native hit.

**原始相位的命中仍未证明。** 把 \(X,Y\) 的完整高度窗纳入后，可以严格界定这个固定因子方案的候选数：在所指定的方向带内，满足六处标记和实高度条件的格点至多为 \(O(\sqrt{\delta_1}/(T/\sqrt{\delta_1}))\)。在明确的均匀相位模型下，预期命中数还要除以 \(5^{\nu-1}\)。这给出了相位匹配的定量障碍，未判定原生相位是否命中。

上一轮消元式漏了 \(-sk^2\)。以下已修正。原因子恒等式、物理读数和整数坐标构造均复核通过。

### 原尺度的完整验收窗

沿用 \(\delta_i=(H-h_i)/G,\ T=\delta_2-\delta_1,\ G=2S^2\)。取原生因子 \(p=46\cdot5^\nu,\ \nu=C/2-16\)，并设
\[
D(k,s)=\delta_1+kT+k(k-1)(1+s^2),\qquad q=D(k,s)/p .
\]
只在 \(p\mid D\) 且 \(p+q\) 为偶数时，构造
\[
Y=(p+q)/2-ks,\quad V=(q-p)/2,\quad
X=(T-1-s^2)/2-sY .
\]
三个归一化范数向量是 \((X+k,V),(X,Y),(X+1,Y+s)\)。这些式子给出原标签差。要成为 \(H<n\le2H\) 的命中，还必须验收
\[
\boxed{\quad
\delta_1<X^2+Y^2\le(2H-h_1)/G .
\quad}
\]
所以整除、六处读数、横坐标够小，都不能单独计作命中。

令 \(Z=p-ks,\ A=1+s^2\)。正确的恒等式是
\[
2pX=(T-A)Z-s(\delta_1+Z^2+k^2).
\]
对 \(s>0\)，令
\[
B_s=1+s^{-2},\quad
\eta=\frac{(T-A)/(2s)+p/s^2}{B_s},\quad
\Delta=\eta^2-\frac{\delta_1+p^2/s^2}{B_s}.
\]
于是 \(2pX=sB_s[\Delta-(Z-\eta)^2]\)。同时
\[
Y=(T-A)/(2s)-X/s .
\]
将这两个式子代入方框即是**完整实窗口**。漏掉的 \(k^2\) 同时改变了窗口中心和判别量。

### 严格计数与相位模型

记
\[
b=\sqrt{\delta_1},\qquad \lambda=T/b,\qquad
\rho=p/b,\qquad c=\sqrt{(2H-h_1)/(G\delta_1)} .
\]
本轮计数限定在正方向带 \(\lambda/5\le s\le\lambda\)。原数据有 \(0.6<\rho<0.7,\ c<2,\ \lambda^2/b<1\)；大步长等其他方向没有纳入。

写 \(u=s/\lambda\)。在上述方向带，修正后的判别量满足
\[
\frac{\Delta}{b^2}=\frac{1}{4u^2}-1+O(\lambda^{-1}).
\]
由 \(|X|\le 2b\)，允许的 \(Z\) 满足 \(|(Z-\eta)^2-\Delta|\ll b^2/\lambda\)。这已经给出一个不使用模根分布的上界：

- \(s>\lambda/2+100\) 时没有候选。
- 距切点 \(\lambda/2\) 不超过 100 的各行，允许的 \(k\) 总长度为 \(O(b/\lambda^{3/2})\)。
- 对 \(j=\lambda/2-s>100\)，每行长度为 \(O(b/(\lambda^{3/2}\sqrt j))\)。

第三条来自平方根区间长度公式，再用 \(dZ/dk=-s\)。按整数 \(s\) 求和，且每行计入两个区间的端点舍入，得几何格点上界 \(O(b/\lambda+\lambda)=O(b/\lambda)\)。直接取宽常数，原数据可用 \(10^6b/\lambda\)。施加六处物理类及完整 \(X,Y\) 高度窗只会减少这个数。

**模型的概率空间如下。** 固定原标签、完整实窗口、六处物理类及 \(s\equiv1,\ k\equiv4\bmod5\) 的支。记 \(N_{\rm geom}\) 为尚未加高阶 5 进根条件的格点数。把每行的原生 \(k\) 根统一平移 \(5u\)，其中 \(u\) 在 \(\mathbb Z/5^{\nu-1}\mathbb Z\) 上均匀。各行可以完全相关。此模型中的精确期望是
\[
\mathbb E_{\rm model}[\#\text{命中}]
=\frac{N_{\rm geom}}{5^{\nu-1}},
\qquad
\Pr_{\rm model}(\text{至少一中})\le
\frac{N_{\rm geom}}{5^{\nu-1}}.
\]
这是对**平移模型**的严格平均，对原固定相位仅是启发式。实际问题对应 \(u=0\)。

完整 \(X,Y\) 窗还给出期望的主项。固定相位模数
\[
J=5\cdot256\cdot27\cdot23\cdot P=205679381863680
\]
不变，在 \(\lambda\to\infty,\ \lambda^2/b\to0\) 的尺度下，
\[
N_{\rm geom}\sim
\frac{8\rho b}{J^2\lambda}
\int_1^c\frac{\sqrt{c^2-y^2}}{\sqrt{y^2-1}}\,dy .
\]
推导是逐行使用 \(Y/b\to y=1/(2u)\)。在 \(1<y<c\) 内，完整高度窗把 \(X/b\) 限制在 \(\pm\sqrt{c^2-y^2}\)，而两支的 \(|dX/dk|\sim s^2\sqrt{y^2-1}/\rho\)。切点附近用前述可求和的上界控制，格点舍入误差为 \(O(\lambda/J)\)。这也解释了为什么积分端点是 \(c\)，而不是只检查 \(X\) 时得到的端点。

因此对固定原数据使用均匀相位启发式，得到
\[
\mathbb E_{\rm heur}\approx
\frac{1840}{J^2\lambda}
\int_1^{\sqrt2}\frac{\sqrt{2-y^2}}{\sqrt{y^2-1}}\,dy
\approx \frac{3.10\cdot10^{-26}}{\lambda}.
\]
主项不是对当前有限原生相位的精确计数。它量化的是为什么给**这一枚**普通尺度因子继续增加局部供给，不能替代一次真实的根命中。

还可严格排除一个较强的期望：在所用 \(s\equiv1,\ k\equiv4\bmod5\) 支上，根映射本身就是 5 进等距映射。两组根相减，\(k'-k\) 和 \(s'-s\) 的系数模 5 都是单位，故其赋值相等。统一平移保留这个等距性质，但上述大多数平移仍无命中。**等距、单根和六处读数合在一起，仍不足以推出真实相位命中。**

### 独立复验

脚本重算原六处读数，并检查修正消元。末尾两例都是真三范数。第二例的 \(X\) 单独合格，但 \(X^2+Y^2\) 超窗，直接检验了不能只数 \(X\) 的问题。小例子不计作原巨幂命中。

```python
from math import prod
from fractions import Fraction as Q

ps=(103,127,131,151)
P=prod(ps)
G,R=72*P*P,(P+1)//2
C,U,V=20186395111860173428050,696150,156026934144900
K,nu=C-U*R,C//2-16

def d(i,m):
    j,l=((R-1,R),(R,R-1))[i]
    w=G*m
    a,b=divmod((pow(3,C,w)+pow(5,C,w)
                -pow(3,C-U*j,w)-pow(5,C-V*l,w))%w,G)
    assert b==0
    return a

def T(m): return (d(1,m)-d(0,m))%m
def D(k,s,m): return (d(0,m)+k*T(m)+k*(k-1)*(1+s*s))%m
def pmod(m): return 46*pow(5,nu,m)%m

rows=((64,0,2,128),(27,0,3,198),(103,64,76,0),
      (127,3,119,127**2),(131,126,95,0),(151,11,135,0))
early=dict(zip(ps,((85,40),(1,122),(15,70),(30,36))))
for m,k,s,off in rows:
    if m==64:
        p=pmod(256); f=D(k,s,256)
        assert p%4==2 and f%4==0
        q=(f//2)*pow(p//2,-1,128)%128
        Y=(p+q)//2-k*s
        V0=(q-p)//2
        X=(T(128)-1-s*s)//2-s*Y
        mod=512
    else:
        p=pmod(m)
        q=D(k,s,m)*pow(p,-1,m)%m
        inv=pow(2,-1,m)
        Y=((p+q)*inv-k*s)%m
        V0=((q-p)*inv)%m
        X=((T(m)-1-s*s)*inv-s*Y)%m
        mod=243 if m==27 else m**3
    assert G*((X+k)**2+V0**2)%mod==off
    if m in ps:
        assert (G*(X*X+Y*Y)%mod,G*((X+1)**2+(Y+s)**2)%mod)== \
               tuple(v*m*m for v in early[m])

assert D(3,15,23)==0 and (d(0,5),T(5))==(0,4)
assert D(4,1,5)==0
assert 300*K>=299*C and 3**299>2**8*25**100
assert 81<125
assert 5*256*27*23*P==205679381863680

H,h1,h2=3**8+5**6,3**6+5**3,3**3+5**2
b2,t=(H-h1)//2,(h1-h2)//2
for s,k,p,q,n,hit in ((2,15,119,149,22686,True),
                      (2,-53,51,73,95390,False)):
    assert p*q==b2+k*t+k*(k-1)*(1+s*s)
    Y=(p+q)//2-k*s
    V0=(q-p)//2
    X=(t-1-s*s)//2-s*Y
    Z=p-k*s
    B=1+Q(1,s*s)
    eta=(Q(t-1-s*s,2*s)+Q(p,s*s))/B
    Delta=eta**2-(b2+Q(p*p,s*s))/B
    assert 2*p*X==(t-1-s*s)*Z-s*(b2+Z*Z+k*k)
    assert 2*p*X==s*B*(Delta-(Z-eta)**2)
    assert (n-H,n-h1,n-h2)==(2*((X+k)**2+V0**2),
             2*(X*X+Y*Y),2*((X+1)**2+(Y+s)**2))
    assert 2*X*X<=2*H-h1
    assert (H<n<=2*H)==hit

print("PASS: six native reads, corrected window, and full-height true/false controls")
```
