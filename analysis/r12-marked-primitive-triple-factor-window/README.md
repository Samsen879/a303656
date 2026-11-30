# A full marked primitive integer triple and an exact factor-height window

This complements #765 and resolves the third representation in an alternative primitive direction, but not at ordinary height. It does not assert that #768's particular near-H targets work. Labels and all six physical reads are exactly unchanged. The factor-sum window is necessary and sufficient for the stated chart and coordinate bound.

第三余量已在**本原移动方向图**中闭合。用显式因子 \(45086\)，可以构造同一个整数目标上的三个实际平方和，保留原三个标签和六处物理标记。两个早坐标的差向量是 \((1,491678100994)\)，所以这次不需要分解原标签差 \(T\)。

这个新见证仍未达到普通高度，也没有改善旧构造的高度指数。它给出的是另一条无条件整数构造，以及一个**普通高度下可精确检验的因子和短区间**。

### 全局整性改写为一个因子对

沿用原标签 \(H,h_1,h_2\)，令
\[
P=103\cdot127\cdot131\cdot151,\quad S=6P,\quad G=2S^2,\quad
\delta_i=(H-h_i)/G,\quad T=\delta_2-\delta_1 .
\]
在归一化坐标中，取三个余量向量为
\[
(X+k,V),\qquad (X,Y),\qquad (X+1,Y+s),
\]
依次对应 \(H,h_1,h_2\)。\(T\) 为奇数，取 \(s\) 偶数。第二条差式等价于
\[
X=A_s-sY,\qquad A_s=(T-1-s^2)/2.
\]
第一条差式则等价于
\[
(Y+ks)^2-V^2=D(k,s),\qquad
D(k,s)=\delta_1+k(T-1)+k^2+k(k-1)s^2.
\]
因此，给定 \(k,s\)，**全部整数完成**恰由满足 \(pq=D(k,s)\)、\(p\equiv q\bmod2\) 的带符号整数因子对给出：
\[
Y=(p+q)/2-ks,\qquad V=(q-p)/2,\qquad X=A_s-sY.
\]
这个等价也包括 \(D=0\) 的情形。实际平方和坐标由每个 \((a,b)\) 映为 \(S(a+b,a-b)\)。三条范数差分别是原来的 \(H-h_i\)，没有改动标签或对目标清分母。

### 原指数上的完整整数见证

取
\[
\begin{aligned}
p&=45086=2\cdot22543,\qquad s=491678100994,\\
k&\equiv19329884290578324
   \pmod{40318524394373376}.
\end{aligned}
\]
模幂复验给 \(2p\mid D(k,s)\)，故 \(q=D(k,s)/p\) 是偶整数。这里 \(22543\) 处只需核验 \(k\equiv-1,\ s\equiv9383\)，以及
\[
2\cdot9383^2+\delta_1-T+2\equiv0\pmod{22543}.
\]
不需要分解 \(T\)，也不需要假定 \(22543\) 是素数。

设 \(k_*\) 是 \(D(k,s)\) 的较大实根。在上述剩余类中取严格大于 \(k_*\) 的最小整数 \(k\)，再按因子公式定义 \(X,Y,V\)。这指定了一个实际整数目标
\[
n=h_1+G(X^2+Y^2).
\]
在 \(k\) 上继续加同余周期，也得到同三标签的无穷整数族。六处读数全部独立重算，锚余量保持 \(128\bmod512,\ 198\bmod243\)，四个模立方读数保持 \(0,127^2,0,0\)。两个早余量的下一位仍是 \((85,40),(1,122),(15,70),(30,36)\)。

令 \(K=C-UR\)。原幂给 \(3^K<GT<3^{K+U}\)。对所取 \(k\)，实根附近的舍入给 \(0<D(k,s)<2MT\)，其中 \(M=40318524394373376\)。代回坐标可得
\[
H<n<10^{30}3^{2(K+U)}.
\]
这个界仍是早标签差的平方级。事实上，**冻结上述 \(s\) 后，整个图都不能到 \(2H\) 内**。因为
\[
n\ge h_1+G\,\frac{(T-1-s^2)^2}{4(1+s^2)}>2H .
\]

### 普通高度的精确因子和窗口

给定上限 \(N\)，记 \(\mathcal R^2=(N-h_1)/G\)。将 \(X^2+Y^2\) 配方可知，\(n\le N\) 当且仅当因子和 \(p+q\) 落在以下区间，并满足原物理同余：
\[
\boxed{
\left|p+q-2ks-\frac{2sA_s}{1+s^2}\right|
\le
2\sqrt{\frac{\mathcal R^2-A_s^2/(1+s^2)}{1+s^2}} .
}
\]
根号内为负时无解。给定 \(k,s\)，可以扫描区间内的偶整数 \(z\)，检查 \(z^2-4D(k,s)\) 是否为非负完全平方，再恢复因子对。这个检验不必先分解 \(D(k,s)\)。

对于任何 \(n\le N\) 的见证，两个早坐标同时受界，故
\[
|s|\ge \frac{T-1-2\sqrt{N/G}}{2\sqrt{N/G}}
\]
只要分子为正。因此在 \(N=O(H)\) 时，因子和窗口的长度至多为 \(O(H/(GT))\)。这比仅要求两个因子都在平方根尺度更强。**普通高度余下的任务，是让可增长的 \(s\) 同时满足原六处同余和这个因子和短窗。** 本轮没有找到这样的因子对。

### 内联复验

```python
from math import prod, gcd

ps = (103,127,131,151)
P = prod(ps)
S, R = 6*P, (P+1)//2
G = 2*S*S
C,U,W = 20186395111860173428050,696150,156026934144900
K = C-U*R

def h(i,m):
    if i == -1:
        return (pow(3,C,m)+pow(5,C,m))%m
    j,l = ((R-1,R),(R,R-1))[i]
    return (pow(3,C-U*j,m)+pow(5,C-W*l,m))%m

def delta(i,m):
    a,b = divmod((h(-1,G*m)-h(i,G*m))%(G*m),G)
    assert b == 0
    return a

def T(m):
    return (delta(1,m)-delta(0,m))%m

r,p = 22543,45086
s,k0,M = 491678100994,19329884290578324,40318524394373376

def D(k,s,m):
    return (delta(0,m)+k*(T(m)-1)+k*k+k*(k-1)*s*s)%m

assert gcd(r,30*P)==1 and p==2*r and M==256*27*P*r
assert s%2==0 and T(2)==1 and k0%r==r-1 and s%r==9383
assert (2*9383**2+delta(0,r)-T(r)+2)%r==0
assert D(k0,s,2*p)==0
assert h(-1,8)==2 and h(-1,9)==1

def coords(m):
    q,rem = divmod(D(k0,s,2*m*p),p)
    assert rem==0 and (p+q)%2==0 and M%(2*m*p)==0
    y = ((p+q)//2-k0*s)%m
    v = ((q-p)//2)%m
    a = (T(2*m)-1-s*s)%(2*m)
    assert a%2==0
    x = (a//2-s*y)%m
    return x,y,(y+s)%m,(x+k0)%m,v

offs = {64:128,27:198,127:127**2}
early = dict(zip(ps,((85,40),(1,122),(15,70),(30,36))))
for m in (64,27,*ps):
    x,y,l,a,v = coords(m)
    mod = 512 if m==64 else 243 if m==27 else m**3
    assert G*(a*a+v*v)%mod == offs.get(m,0)
    if m in ps:
        assert (G*(x*x+y*y)%mod,G*((x+1)**2+l*l)%mod) == \
               tuple(t*m*m for t in early[m])

A = 1+s*s
assert C>3000 and K>1000 and 6*K>5*C
assert 2*(U+W)<K-1
assert 243**1000>256*A*G*125**1000
assert 3**1000>16*G*A*(M+p+1)
B = M//p+3
assert 1+(1+s*B)**2+B*B < 10**30*G
print("PASS: full primitive triple, six physical reads, exact size inequalities")
```
