**三组全取 \(L\bar L\) 的纯实不可约二次极点已排除。** 证明适用于更一般的实不可约二次极点 \(R\)，只需其齐次二次部分秩至多二。这一结论不依赖 #1009 的三次极点分类。另有一个保持字面原生 \(H,h_1,h_2\) 的**普通高度有理反控**，表明去掉这个秩条件后，形式方程确实可以成立。

### 商环对齐与秩排除

仍取公分母 \(cY_0^2\)、分子总次数至多三、原系数绝对值至多 \(2^{18000}\)。令 \(Y=Y_0\)。原生间距把数值差式提升为形式恒等式。对齐三个实极点后写
\[
F_i=R+Y(U+iV_i)+Y^2(S_i+iT_i)+Y^3(a_i+i b_i),
\]
其中 \(U\) 由第一层确定为公共式。对任一对指标，\(Y^2,Y^3\) 层给出
\[
2R\Delta S+\Delta(V^2)=0,\qquad
R\Delta a+U\Delta S+\Delta(VT)=0.
\]
在模实不可约因子 \(R\) 的商整环中，\(V_i^2=V_0^2\)。

- **若 \(R\nmid V_0\)**，各组必要时整体共轭，便有 \(V_i=V_0+t_iR\)，其中 \(t_i\) 为常数。第一式给出 \(S_i-S_0=-t_iV_0-t_i^2R/2\)。由于左侧至多一次，至多有一个非零 \(t_i\) 值。对任一共享 \(V\) 的重复组，第二式迫使 \(\Delta a=\Delta T=0\)，所以该对差式的最高二次项正比于 \(V^{[2]}\)。若所有 \(V_i\) 相同，两条差式成比例；若存在非零 \(t_i\)，则 \(V^{[2]}\) 正比于 \(R^{[2]}\)，重复组的差式秩至多二。
- **若 \(R\mid V_0\)**，各 \(V_i=b_i'R\)。第一式使 \(b_i'^2\) 相同，共轭后可统一为 \(b'\)。当 \(b'=0\)，差式二次项为两个一次式平方之差。当 \(b'\ne0\)，第二式使 \(\Delta T=-\Delta a/b'\) 为常数。两条差式的二次项于是同在 \(\operatorname{span}(U^{[2]},R^{[2]})\) 中；若独立，该铅笔就含秩至多二的 \(R^{[2]}\)。

原生铅笔每个非零成员秩至少三，两条差式也确实独立。对于 \(R=L\bar L\)，其齐次二次部分是两个实一次式的平方和，秩至多二，故上述排除完整适用。

### 原生高秩反控

记
\[
q_1=X_0^2-X_1^2-Y_1^2,\qquad q_2=X_0^2-X_2^2-Y_2^2
\]
并令
\[
R=\tfrac14+\tfrac38(3q_1-q_2),\qquad
U=1+\tfrac34(3q_1+q_2).
\]
取 \(t=2,1,-1\)，定义
\[
F_t=R+Y(U+iR)+itY^2+(-t+4i/t)Y^3,\qquad z_t=F_t/(3Y^2).
\]
清除分子系数的分母 \(8\) 后，公分母是 \(24Y^2\)。逐层展开恰得
\[
|z_1|^2-|z_2|^2=H-h_1,\qquad
|z_{-1}|^2-|z_2|^2=H-h_2.
\]
这里下标是 \(t\) 的取值。\(R^{[2]}\) 秩为五，故 \(R\) 不可约，也不可能形如 \(L\bar L\)。

这组坐标在**字面原生普通实窗**内。原生 \(0<h_i<X_0^2<Y^2/1000\)，故 \(z_2/Y\) 与 \((-2+2i)/3\) 的距离小于 \(1/100\)，从而 \(0<|z_2|^2<H\)。但原生模幂给出 \((q_1,q_2)\equiv(0,3)\bmod5\)，所以 \(R\equiv1\bmod5\)。\(z_2\) 的实部 \(5\)-估值为 \(-C\)，虚部估值至少为 \(-C/2\)，故形式目标 \(H+|z_2|^2\) 的估值为 \(-2C\)，**不是整数**。这个反控保留了原生秩和高度，说明一般高秩纯实二次分支还需要整数算术。

### 内联复验

脚本用有理对数核对原生间距，以精确多项式系数核对有理反控。最后的实际整数正控独立使用小标签 \((34,26,2)\) 和普通目标 \(36\)。

```python
from fractions import Fraction as F
from itertools import combinations_with_replacement as cw

C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*(127*103*131*151+1)//2
assert all(x%2==0 for x in (C,K,U,W))
assert C>20 and K+U<C and 2*(U+W)<C-1
assert F(3,5)**20<F(1,1000)
v=((0,0),(C//2,0),(0,C//2),((K+U)//2,0),(0,U//2),
   (K//2,0),(0,(U+W)//2))

def logs(n):
    x=F(n-1,n+1)
    lo=sum(2*x**(2*j+1)/(2*j+1) for j in range(128))
    return lo,lo+2*x**257/(257*(1-x*x))

_,hi2=logs(2)
lo3,hi3=logs(3)
lo5,hi5=logs(5)
tab=[]
for ids in cw(range(7),6):
    a=sum(v[i][0] for i in ids)
    b=sum(v[i][1] for i in ids)
    tab.append((a*lo3+b*lo5,a*hi3+b*hi5))
tab.sort()
assert len(tab)==924
assert min(y[0]-x[1] for x,y in zip(tab,tab[1:]))>38000*hi2
assert 2*18000+26<38000
assert [sum(x!=0 for x in (t+u,-t,-t,-u,-u))
        for t,u in ((1,0),(0,1),(1,-1),(1,1))]==[3,3,4,5]

def norm_coeffs(real,imag):
    out=[0]*7
    for a in (real,imag):
        for i,x in enumerate(a):
            for j,y in enumerate(a):
                out[i+j]+=x*y
    return out

# 差式系数对 q1,q2 各至多二次，精确 3x3 网格确定恒等式。
for q1 in (-1,0,1):
    for q2 in (-1,0,1):
        R=F(1,4)+F(3,8)*(3*q1-q2)
        J=1+F(3,4)*(3*q1+q2)
        p=[norm_coeffs((R,J,0,-t),(0,R,t,F(4,t)))
           for t in (2,1,-1)]
        for j,q in enumerate((q1,q2),1):
            assert [x-y for x,y in zip(p[j],p[0])]==[0]*4+[9*q,0,9]

h=[(pow(3,a,5)+pow(5,b,5))%5
   for a,b in ((C,C),(K+U,U),(K,U+W))]
q1,q2=(h[0]-h[1])%5,(h[0]-h[2])%5
assert (q1,q2)==(0,3)
assert (2+9*q1-3*q2)*pow(8,-1,5)%5==1
assert F(8,9)<F(19,20)**2

# 独立实际整数正控。
labels=[3**a+5**b for a,b in ((2,2),(0,2),(0,0))]
zs=((1,1),(-1,3),(-3,5))
assert labels==[34,26,2] and 34<36<=68
assert [h+x*x+y*y for h,(x,y) in zip(labels,zs)]==[36]*3
print("PASS",len(tab),(q1,q2),"native rational norm pole",-2*C,labels,36)
```

实测通过，字面原生有理目标的估值为 \(-40372790223720346856100\)。本轮关闭的是 \(L\bar L\) 全实型及上述低秩不可约推广。一般高秩纯实二次极点的**整数性**，以及原生普通高度的实际整数三标签，仍未判定。