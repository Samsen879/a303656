**纯实三次首极点 \(R^2S\) 已排除**，其中 \(R,S\) 是两个不相伴的实仿射一次因子，也允许它们的超平面平行。范围仍为公分母 \(cY_0^2\)、分子次数至多三、原分子系数绝对值至多 \(2^{18000}\)。原 \(H,h_1,h_2\) 均保留。本轮用同一个原生秩铅笔处理全部整除层，不需要第二个素数模数。

### 分层方程

令 \(Y=Y_0,\ P=R^2S\)，对齐后写
\[
F_i=P+Y(U+iV_i)+Y^2(E_i+iT_i)+Y^3(a_i+ib_i).
\]
由原生逐项提升，比较范数差的 \(Y^2,Y^3,Y^4\) 层得
\[
\begin{aligned}
2P\Delta E+\Delta(V^2)&=0,\\
P\Delta a+U\Delta E+\Delta(VT)&=0,\\
q_{ij}&=\big[\Delta(E^2+T^2)+2U\Delta a+2\Delta(Vb)\big]_2.
\end{aligned}
\]
最后一行取 \(Y=0\) 后其余变量的齐次二次项，并省略公共正比例。原生铅笔的每个非零成员秩至少三，且三个标签的权重都非零时秩为五。

### 第一虚部不含 \(R\)

模 \(R^2\) 对齐符号后，\(V_i=V_0+t_iR^2\)。第一式模 \(S\) 限制至多一个非零 \(t_i\) 值。若 \(V_i\) 全相同，第二式迫使 \(\Delta T=\Delta a=0\)，两条差式的顶项成比例。

若有两个 \(V\) 值，可写成 \(V_\pm=SL\pm bR^2\)，其中 \(b\ne0\)、\(L\) 仿射。重复值的一对给出正比于 \((SL\pm bR^2)^{[2]}\) 的差。若 \(R\mid L\)，该对差式秩至多二。否则，对异值的一对有 \(\Delta E=2bL\)，且
\[
L(2bU+S\Delta T)+R^2\bigl(S\Delta a-b(T_-+T_+)\bigr)=0.
\]
因此 \(2bU+S\Delta T=eR^2\)，并且 \(T_-+T_+=(S\Delta a+eL)/b\)。代入第四层，\(\Delta(T^2)\) 与 \(2U\Delta a\) 中的 \(S\Delta T\Delta a/b\) 项恰好抵消。异值对的差式于是由 \(R^{[1]2}\) 加上 \(L^{[1]}\) 乘一次式构成。用重复对的差消去 \(R^{[1]2}\)，原生铅笔便出现秩至多二的非零成员，矛盾。

### 第一虚部含 \(R\)

写 \(V_i=RL_i\)。模 \(S\) 对齐符号后，\(L_i=L+t_iS\)，而
\[
E_i-E_0=-t_iL-\tfrac12t_i^2S.
\]

**先考虑 \(S\nmid L\)。** 重复 \(L_i\) 的一对满足
\[
RS\Delta a+L_i\Delta T=0.
\]
若 \(R\nmid L_i\)，该对差式顶项正比于 \((RL_i)^{[2]}\)，秩至多二。若三个 \(L_i\) 都是同一个 \(R\) 的倍数，则消去 \(\Delta a\) 后，铅笔中的非零组合只由 \(R^{[1]2},S^{[1]2}\) 张成，仍是低秩。

其余情况下，第二层差式中至少一个 \(\Delta E\) 模 \(R\) 非零，故第三层迫使 \(U=RM\)。若三个 \(t_i\) 互异，选基准使另外两个 \(L+t_iS\) 非恒定。第三层除以 \(R\)，再模 \(L+t_iS\)，给出
\[
T_0+\tfrac12t_iM+(\Delta a/t_i)R\equiv0\pmod{L+t_iS}.
\]
两个不同的 \(t_i\) 使 \(M,T_0,T_i\) 都只使用 \(R,S,L\) 的方向。若重复的是 \(L_i=\lambda R\)，则只需对第三组做上述约化，就把 \(T_0,T_i\) 限制在 \(R,S,M\) 的方向。第三组的 \(L_i\) 若为常数，比较同一等式的最高二次项可得相同限制。两种情况计入共同 \(E_0\) 后都至多四维。

**最后考虑 \(S\mid L\)。** 写 \(V_i=v_iRS\)。若 \(v_i^2\) 全同，共轭对齐后，第四层铅笔要么低秩，要么含一个被 \(R^{[1]}\) 整除的非零成员。若平方有变化，则第三层迫使 \(U=RM\)；重复平方的一对仍给出秩至多二的差。因此只剩三个平方互异。

记 \(\alpha_i=(v_i^2-v_0^2)/2\)，考虑铅笔成员 \(\alpha_2q_1-\alpha_1q_2\)。三个标签上的权重都非零，所以原生秩为五。若 \(v_0,v_1,v_2\) 均非零，在 \(R=0\) 上用 \(T_i=(v_0T_0+\alpha_iM)/v_i\) 代入，得到
\[
\alpha_2q_1-\alpha_1q_2
=\alpha_1\alpha_2(\alpha_1-\alpha_2)
\left[S^2+\frac{4}{v_1^2v_2^2}(T_0-v_0M/2)^2\right]
\]
的二次部分。若有零 \(v_i\)，取它为基准，同一组合在该超平面上为
\[
(\alpha_1-\alpha_2)\bigl(\alpha_1\alpha_2S^2+T_0^2\bigr)
\]
的二次部分。两者限制后的秩都至多二，但秩五二次型限制到一个超平面后秩至少三。矛盾。

### 内联复验

下面保留字面原生指数，复验逐项提升和最后的消去恒等式。独立实际整数正控用 \(3,5\) 标签 \((34,26,10)\)、普通目标 \(36\)，坐标为 \((1,1),(1,3),(1,5)\)。其公式确有 \(R^2S\) 首极点，但形式差只有低秩，不是原生正例。

```python
from fractions import Fraction as F
from itertools import combinations_with_replacement as cw

C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*(127*103*131*151+1)//2
assert all(n%2==0 for n in (C,K,U,W))
e=((0,0),(C//2,0),(0,C//2),((K+U)//2,0),(0,U//2),
   (K//2,0),(0,(U+W)//2))

def logs(n):
    x=F(n-1,n+1)
    a=sum(2*x**(2*j+1)/(2*j+1) for j in range(128))
    return a,a+2*x**257/(257*(1-x*x))

_,hi2=logs(2)
lo3,hi3=logs(3)
lo5,hi5=logs(5)
rows=[]
for ids in cw(range(7),6):
    a=sum(e[i][0] for i in ids)
    b=sum(e[i][1] for i in ids)
    rows.append((a*lo3+b*lo5,a*hi3+b*hi5))
rows.sort()
assert len(rows)==924
assert min(y[0]-x[1] for x,y in zip(rows,rows[1:]))>38000*hi2
assert 2*18000+26<38000

# R=0 上的精确消去恒等式。
for v0,v1,v2 in ((1,2,3),(-2,1,4),(0,1,3)):
    a,b=F(v1*v1-v0*v0,2),F(v2*v2-v0*v0,2)
    for S,E,T,M in ((1,0,2,3),(3,-1,5,-2),(0,2,3,7)):
        def q(v,j):
            Ti=(v0*T+j*M)/v
            return (E-j*S)**2-E**2+Ti**2-T**2
        Z=T-F(v0,2)*M
        assert b*q(v1,a)-a*q(v2,b)==(
            a*b*(a-b)*(S*S+F(4,v1*v1*v2*v2)*Z*Z))

# 独立实际整数正控：F_i=R²S+iYV+i*d_iY³。
h=[3**a+5**b for a,b in ((2,2),(0,2),(2,0))]
Y=5
R,S,V=3+2,5,25+(3-3)**2  # R=X0+2, S=Y1, V=25+(X2-3)^2
out=[]
for d in (0,2,4):
    x,y=R**2*S,Y*V+d*Y**3
    den=5*Y**2
    assert x%den==y%den==0
    out.append((x//den,y//den))
assert out==[(1,1),(1,3),(1,5)]
assert h[0]<36<=2*h[0] and [l+x*x+y*y for l,(x,y) in zip(h,out)]==[36]*3
print("PASS",len(rows),h,36,out)
```

实测输出 `PASS 924 [34, 26, 10] 36 [(1, 1), (1, 3), (1, 5)]`。本轮关闭的是 \(R^2S\) 公式类。三个不同实因子的乘积、实不可约二次乘实一次及其他未闭三次类仍须分别处理，原生普通高度整数三标签仍未判定。