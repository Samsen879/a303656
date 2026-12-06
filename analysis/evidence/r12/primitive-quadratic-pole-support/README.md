**已关闭三次分子、\(cY_0^2\) 公分母下的本原二次极点分支。** 和上一轮的本原三次结论合并后，在同次的二次和三次分类中，非本原极点仍未排除。这里仍使用原 \(H,h_1,h_2\)，系数上界沿用 \(2^{18000}\)。新排除发生在形式范数恒等式层，因此也覆盖要求六标记的普通高度整数解。

### 二次极点的支撑界

记 \(Y=Y_0\)，三个分子写成
\[
F_i=A_i+YB_i+Y^2C_i+Y^3D_i.
\]
设三个 \(A_i\) 都是二次式，且 \(\gcd(A_i,\bar A_i)=1\)。原生逐项独立性将两个实际范数差提升为形式恒等式，故三个 \(F_i\bar F_i\) 模 \(Y^4\) 相同。

**先约束 \(B_i\) 的二次部分。** 二次本原极点按整体共轭归类，至多有两种高斯因子取向，所以有一对可对齐为同一个 \(A\)。若这对的 \(B_0,B_1\) 相同，比较 \(Y^2,Y^3\) 层便迫使 \(C,D\) 也相同，因为本原二次 \(A\) 没有非零一次协同关系。这与两标签不同矛盾。否则比较 \(Y\) 层给出 \(B_1-B_0=itA\)，其中 \(t\ne0\) 为实常数。再比较 \(Y^2\) 层，
\[
\Re\!\left(\bar A\left[C_1-C_0-itB_0+\tfrac12t^2A\right]\right)=0.
\]
本原性和次数界迫使方括号是 \(iA\) 的实常数倍。因此
\[
B_0=\kappa A+\ell,\qquad B_1=\bar\kappa A+\ell,\qquad \deg\ell\le1.
\]
对第三组，比较 \(Y,Y^2\) 层的最高四次项可知，\(B_2^{[2]}/A_2^{[2]}\) 与 \(\kappa\) 有相同的实部和范数，故等于 \(\kappa\) 或 \(\bar\kappa\)。所以 \(B_2=\kappa_2A_2+\ell_2\)，其中 \(\ell_2\) 也是仿射式。

若三组都属于同一取向，\(Y\) 层还迫使三个仿射余项相同。两个可能的 \(\kappa\) 分给三个分子，必产生前述完全相同的一对。只剩两种确实不同的取向。

**两种取向最多带来四个实方向。** 此时可将两型极点写成 \(UV,U\bar V\)。考虑它们的实部、虚部常系数张成空间之交。若
\[
\Re(\overline{UV}\,a)=\Re(\overline{U\bar V}\,b),
\]
本原性给出 \(\bar V a-Vb=kU\)，其中 \(k\) 是纯虚常数。因 \(V,\bar V\) 不相伴，\(a,b\) 由 \(k\) 唯一确定。因此交空间至多一维。若交空间非零，\(U\) 属于 \(V,\bar V\) 的复线性张成，极点的实支撑就至多二维。

现在在极点实支撑之外取坐标 \(w\)。\(B_i\) 的 \(w\) 系数是常数，范数的 \(Yw\) 层迫使它们全落在上述同一个交空间。因此 \(B_i\) 合计至多增加一个共同实方向。再在扩大后的支撑之外比较 \(Y^2w\) 层，\(C_i\) 合计也至多增加一个方向。若交空间为零，两个步骤都不增加方向。无论哪种情形，三个完整分子在 \(Y\) 之外总共只依赖至多四个实方向。

原生标签差在 \(Y=0\) 后却满足
\[
q_1+q_2=2X_0^2-X_1^2-Y_1^2-X_2^2-Y_2^2,
\]
秩为五。矛盾。这个支撑界也覆盖极点线性因子在某个超平面上合并的情况。

### 正反控与内联复验

代数反控取 \(A=(x+iy)(x+2iy)\)、\(A'=(x+iy)(x-2iy)\)。下方三次分子确实有两型本原二次极点，范数模 \(Y^4\) 相同，范数差非零。它们只有二维实支撑，说明秩条件有实质作用。

独立整数正控使用实际 \(3,5\) 标签 \((34,10,2)\)、普通目标 \(36\)，坐标为 \((1,1),(1,5),(3,5)\)。代码也将该小例写成相同极点类型的高位分母公式。这里两条差只在小例的字面值上成立，不具备原生的逐项提升性质。

```python
from fractions import Fraction as F
from itertools import combinations_with_replacement as cw

C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*(127*103*131*151+1)//2
assert all(x%2==0 for x in (C,K,U,W))
exps=((0,0),(C//2,0),(0,C//2),((K+U)//2,0),(0,U//2),
      (K//2,0),(0,(U+W)//2))

def logs(n):
    x=F(n-1,n+1)
    y=sum(2*x**(2*j+1)/(2*j+1) for j in range(128))
    return y,y+2*x**257/(257*(1-x*x))

_,u2=logs(2)
l3,u3=logs(3)
l5,u5=logs(5)
tab=[]
for ids in cw(range(7),6):
    a=sum(exps[i][0] for i in ids)
    b=sum(exps[i][1] for i in ids)
    tab.append((a*l3+b*l5,a*u3+b*u5))
tab.sort()
assert len(tab)==924
assert min(y[0]-x[1] for x,y in zip(tab,tab[1:]))>38000*u2
assert 2*18000+26<38000

q1=(1,-1,-1,0,0)
q2=(1,0,0,-1,-1)
assert sum(a+b!=0 for a,b in zip(q1,q2))==5

# F=(1+i*s*Y)*A+i*c*Y^3。依次返回范数的 Y^0 到 Y^6 系数。
def norm_y(A,s,c):
    a,b=A
    n=a*a+b*b
    return n,0,n,2*c*b,2*s*c*a,0,c*c

for x,y in ((1,0),(0,1),(1,1),(2,3)):
    A=(x*x-2*y*y,3*x*y)
    B=(x*x+2*y*y,-x*y)
    p,q,r=(norm_y(A,1,F(1,3)),norm_y(A,-1,F(1,3)),
           norm_y(B,1,-1))
    assert p[:4]==q[:4]==r[:4]
    assert q[4]-p[4]==-F(4,3)*(x*x-2*y*y) and q[6]==p[6]
    assert r[4]-p[4]==-F(8,3)*(x*x+y*y)
    assert r[6]-p[6]==F(8,9)

# 实际整数正控：用 75*F_i+Y^2*常向量作分子，公分母为 3Y^2。
labels=[3**a+5**b for a,b in ((2,2),(2,0),(0,0))]
coords=((1,1),(1,5),(3,5))
Y=5
for (a,b),s,c,z,h in zip(((7,9),(7,9),(11,-3)),(1,-1,1),
                          (F(1,3),F(1,3),-1),coords,labels):
    p=(75*(a-s*Y*b),75*(b+s*Y*a+c*Y**3))
    correction=tuple(3*w-F(v,25) for w,v in zip(z,p))
    assert all(t.denominator==1 for t in correction)
    assert tuple(F(v+25*t,75) for v,t in zip(p,correction))==z
    assert h+sum(w*w for w in z)==36
assert labels[0]<36<=2*labels[0]
print("PASS",len(tab),5,labels,36)
```

实测输出 `PASS 924 5 [34, 10, 2] 36`。本轮没有排除非本原二次极点，也没有把这一公式类的排除外推到原生普通高度的全部整数坐标。