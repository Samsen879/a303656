# A finite strip reduction for two deep factors in the marked triple

Follow-up to [#781](https://github.com/Samsen879/a303656/pull/781). The statement is restricted to the fixed original labels, 0<s≤λ, both factors sharing the specified deep power of 5, and one factor of ordinary size. It neither handles a single deep factor nor says the finite residual predicate is computationally easy: the modulus itself has an enormous bit length. No native candidate has been accepted.

对一类**真正可变的普通尺度因子 \(p,q\)**，得到了无条件排除和有限归约。若两因子都含 \(5^{C/2-16}\)，则原切点附近的一整段没有见证。在其余的普通方向带内，最多有 **13,266 个 \(s\)** 和 **26,532 个 \((s,k)\)** 需要判别。这个结论不用随机相位，也不要求 \(p\) 固定。

尚未找到原标签在 \(H<n\le2H\) 内的三范数见证。尤其是 \(p=46\cdot5^{C/2-16}\) 而另一因子没有相同深度的分支，本轮结论不排除。

### 定理的范围

沿用原标签、归一化和本原坐标，记
\[
\delta_1=(H-h_1)/G,\quad T=(h_1-h_2)/G,\quad
b=\sqrt{\delta_1},\quad \lambda=T/b,\quad R=\sqrt{2H/G}.
\]
令 \(g=5^{C/2-16}\)。考虑满足下列条件的**真实整数见证**：

- \(H<n\le2H\)，且六处完整物理读数均保持。
- 锚点及两个早点的归一化坐标为 \((X+k,V),(X,Y),(X+1,Y+s)\)，其中 \(0<s\le\lambda\)。
- 带符号因子 \(p=Y+ks-V,\ q=Y+ks+V\) 均为 \(g\) 的倍数，并且 \(\min(|p|,|q|)\le2R\)。不限定两因子的其他素因子。交换两因子只改变 \(V\) 的符号，可以取 \(|p|\le2R\)。

令
\[
s_v=\sqrt{b^2+v^2+T-1}-\sqrt{b^2+v^2}.
\]
则每个这样的见证都满足
\[
\boxed{
\exists\,m\in\{1,\ldots,99\},\quad
3\nmid m,\qquad |s-s_{mg}|\le98 .
}
\]
为给出容易独立重放的计数，用外包区间 \([s_{mg}-100,s_{mg}+100]\)。共有 66 个中心，每带至多 201 个整数 \(s\)，所以总数至多 13,266。每个 \(s\) 至多两个 \(k\)，不需要分解任何巨整数。

更具体地，设 \(s_0=\sqrt{b^2+T-1}-b\) 为原切点。**整段 \(s_0-\lambda/10^6\le s\le\lambda\) 都被排除。**

### 从完整高度到短带

完整高度同时给 \(|X|,|Y|,|X+k|,|V|\le R\)。由 \(p=Y+ks-V\) 得 \(|k|\le4R/s\)。两条真实范数差给
\[
Y^2-(b^2+V^2)=2kX+k^2,\qquad
2sY=T-1-s^2-2X.
\]
原尺度内有 \(R<2b,\ \lambda^2<b,\ \lambda>10^{10}\)，所以对 \(1\le s\le\lambda\)，第二式保证 \(Y>0\)。令 \(b_v=\sqrt{b^2+V^2}\)。第一式给
\[
|Y-b_v|\le \frac{24R^2}{sb}.
\]
再代入第二式，
\[
|T-1-s^2-2b_vs|
\le 2R+48R^2/b <196b.
\]
而 \(s_v^2+2b_vs_v=T-1\)，故
\[
|s-s_v|(s+s_v+2b_v)<196b,
\qquad |s-s_v|<98.
\]
这个推导同时用了两个坐标的高度约束。

因为 \(g\) 为奇数，\(g\mid p,q\) 蕴含 \(g\mid V\)。原三进读数 \(n-H\equiv198\bmod243\) 给
\[
(X+k)^2+V^2\equiv2\pmod3.
\]
所以 \(V\) 非零且不被 3 整除。原数据还给 \(R/g<100\)，得到上述 66 个中心。这个论证也适用于其他奇数共同因子。若共同因子被 3 整除，原三进读数直接排除该支。

每个 \(s\) 上，\(g^2\mid pq=D(k,s)\)。从 \(\delta_1\equiv0,\ T\equiv4\bmod5\) 可知，所有模 5 根都为单根：判别式是 \((4-1-s^2)^2\ne0\bmod5\)，降为一次式时导数也为单位。因此模 \(g^2\) 至多两个根。区间 \(|k|\le4R/s\) 的长度小于 \(g^2\)，每个根类至多取一个 \(k\)。对每个候选 \(s,k,V\)，最后只需检查 \(D(k,s)+V^2\) 是否为完全平方，因为
\[
p=-V\pm\sqrt{D(k,s)+V^2},\qquad q=p+2V.
\]
恢复坐标后再验完整高度和六处读数。这是**无需分解**的有限判别，尚未对原生短带中的巨整数执行完毕。

为核对严格排除区间，原系数给 \(g^2/b^2>1/5000\)、\(s_g>\lambda/3\) 和 \(s_0+s_g+2b<3b\)。因此
\[
s_0-s_g
=\frac{2(b_g-b)s_g}{s_0+s_g+2b}
>\frac{\lambda}{67500}.
\]
所有允许中心均不超过 \(s_g\)。由 \(\lambda>10^{10}\)，即使加上 100 的外包误差，也达不到 \(s_0-\lambda/10^6\)。

### 内联复验

脚本核对原生六处数据所需的归一化与下一位、共同深度界及短带所用尺度。末尾是可直接重跑的正反控。小正控使用实际 \(3,5\) 标签和两个共享 5 因子的真实整数，未计作原巨幂见证。负控说明在同一小问题中更深的共同因子如何被三进标记和完整高度同时排除。

```python
from math import prod

ps = (103,127,131,151)
P = prod(ps)
G, R0 = 72*P*P, (P+1)//2
C,U,V = 20186395111860173428050,696150,156026934144900
K = C-U*R0

def shift(i,m):
    if i == 0:
        return (pow(3,C,m)+pow(5,C,m))%m
    j,l = ((R0-1,R0),(R0,R0-1))[i-1]
    return (pow(3,C-U*j,m)+pow(5,C-V*l,m))%m

def delta(i,m):
    a,r = divmod((shift(0,G*m)-shift(i,G*m))%(G*m),G)
    assert r == 0
    return a

assert shift(0,8)==2 and shift(0,9)==1
assert 22*pow(G//9,-1,27)%27==2
for ell,off,expected in zip(ps,(0,127**2,0,0),
                            ((85,40),(1,122),(15,70),(30,36))):
    m=ell**3
    assert tuple((off+shift(0,m)-shift(i,m))%m for i in (1,2)) == \
           tuple(j*ell*ell for j in expected)
assert (delta(1,5),(delta(2,5)-delta(1,5))%5)==(0,4)
assert all((4-1-s*s)%5 for s in range(5))

# 0.99*5**C/G < b*b < 1.01*5**C/G, and R/g < 100.
assert C>U+3 and C>3000 and 100*3**10<5**10
assert 500000*G>101*5**32 and 100000*G<99*5**32
assert 202*5**32<100*10000*G
# T>3**K/G, T<3**C/G, lambda>1e10 and lambda**2<b.
assert 2*(U+V)<K-1 and 6*K>5*C
assert 243**1000>2*G*10**20*125**1000
assert G>8 and 81<125

# Positive control with two factors sharing g=5.
H,h1,h2=3**8+5**6,3**7+5**4,3**2+5**3
s,X,Y,k,v,p,q,n=8,125,64,-28,25,-185,-135,42254
T=(h1-h2)//2
assert 2*X+1+s*s+2*s*Y==T
assert (p,q)==(Y+k*s-v,Y+k*s+v)
assert p%5==q%5==0
assert (n-H,n-h1,n-h2)==(2*((X+k)**2+v*v),
        2*(X*X+Y*Y),2*((X+1)**2+(Y+s)**2))
assert H<n<=2*H and (n-H)//2%3==2
# Negative control: the same mark requires nonzero v.
# If both factors share 125, then |v| >= 125, beyond full height.
assert 2*125**2>H
print("PASS: native strip bounds, positive shared-factor control, strict height rejection")
```
