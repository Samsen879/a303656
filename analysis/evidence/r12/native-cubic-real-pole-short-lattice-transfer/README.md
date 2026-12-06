**二次首极点已经全部覆盖；三次首极点尚未。** 本轮关闭了三重实线性极点 \(R^3\)，并把短关系格迁移到一类三次共同实极点。另从原分子系数推出了 \(c^2\) 的界，因此这些结论不需要另设公分母常数 \(c\) 的上限。

### 先固定系数口径

设六个整系数分子总次数至多三，系数绝对值至多 \(2^B\)，\(B=18000\)，公分母为非零整数 \(c\) 乘 \(Y_0^2\)。记 \(Y=Y_0\)。

在做逐项提升之前，原生 \(H-h_1>Y^2/2\)，每个分子至多有 \(84\) 项，且每项的半幂单项式至多为 \(Y^3\)。因此从数值范数差先得
\[
c^2\le4\cdot84^2\,2^{2B}<2^{2B+15}.
\]
这与原来的 \(2^{38000}\) 单项式间距足以完成逐项提升。随后比较原式的 \(X_1^2Y^4\) 系数：每个平方至多贡献三个有序乘积，共四个平方，故
\[
\boxed{c^2\le12\cdot2^{2B}.}
\]
这个顺序避免了用尚未证明的形式等式来建立提升所需的系数界。

### 新关闭的三次分支

**一、三重实线性极点 \(R^3\)。** 对齐后写
\[
F_i=R^3+Y(U+iV_i)+Y^2(S_i+iT_i)+Y^3(a_i+ib_i).
\]
前两条约束是
\[
2R^3\Delta S+\Delta(V^2)=0,\qquad
R^3\Delta a+U\Delta S+\Delta(VT)=0.
\]
按 \(V_i\) 的 \(R\)-整除性分类：

- **\(R\nmid V_i\)**：在模 \(R^3\) 的平方等式中，和、差不能都含 \(R\)。共轭对齐后所有 \(V_i\) 相同。第二式迫使 \(\Delta a=\Delta T=0\)，两条差的二次项成比例。
- **恰含一个 \(R\)**：共轭后 \(V_i=R(L+t_iR)\)，其中 \(R\nmid L\)。有重复 \(t_i\) 时，重复对满足 \(R^2\Delta a+(L+t_iR)\Delta T=0\)，故该对的二次差正比于 \(R^{[1]}(L+t_iR)^{[1]}\)，秩至多二。若三个 \(t_i\) 互异，则 \(R\mid U\)，写 \(U=RM\)。以一个合适的标签为基准，使另外两个 \(L+t_iR\) 都非恒定。第二式除以 \(R\) 后模 \(L+t_iR\)，给出
  \[
  T_0+\tfrac12t_iM+(\Delta a/t_i)R\equiv0\pmod{L+t_iR}.
  \]
  两个不同的 \(t_i\) 使 \(M,T_0,T_i\) 都只使用 \(R,L\) 的方向，差式至多再使用公共的 \(S_0\) 方向。
- **\(R^2\mid V_i\)**：写 \(V_i=v_iR^2\)。若 \(v_i^2\) 全相同，共轭对齐后，差式秩至多二，或其铅笔含秩一的 \(R^{[1]2}\)。若平方不同，则 \(R\mid U\)。重复平方仍给出低秩差；三个平方互异时，写 \(U=RM\)，各非零 \(v_i\) 的 \(T_i\) 只使用 \(R,M,T_0\)。若有零 \(v_i\)，该行先把 \(T_0\) 限制在 \(R,M\) 内，自己至多带进一个方向。计入 \(S_0\) 后总支撑仍至多四维。

这些结论都与原生差式铅笔冲突：它的最小非零秩是三，且有秩五成员。

**二、公共实一次因子乘本原非实二次因子，且三组取向可对齐。** 写共同极点为 \(RL\)，其中 \(L,\bar L\) 互素，\(\deg L=2\)。第一层给出 \(B_i-B_0=it_iL\)，\(t_i\) 是实常数。第二层模 \(R\) 给出
\[
t_i\bigl(2\Im(\bar L B_0)+t_i|L|^2\bigr)\equiv0\pmod R.
\]
由于 \(R\) 为实因子，本原性保证 \(R\nmid |L|^2\)，所以至多有一个非零 \(t_i\) 值。重复对的 \(B\) 相同，随后两层又迫使其 \(C,D\) 相同，和两标签不同矛盾。这个结论尤其关闭了余因子为单个非实不可约二次因子的情形。

### 短格迁移到三次极点

设三组首极点全实且已对齐，第一虚部也是同一个非零 \(V\)。记共同三次极点为 \(P\)。若 \(\deg\gcd(P,V)\le1\)，第三层的
\[
P\Delta a+V\Delta T=0
\]
迫使 \(\Delta a=\Delta T=0\)，两条二次差成比例。真正需要整数门的是 \(\deg\gcd(P,V)=2\)。

令 \(R\) 是剩下的本原整系数一次因子，写 \(P=QR,\ V=\lambda Q\)。经极点高斯常数的共轭倍乘对齐后，和前一轮一样记范数共同倍数为 \(g\)。第三层给出
\[
\Delta T_i=\tau_i R,\qquad \Delta a_i=-\lambda\tau_i,\qquad \tau_i\in\mathbb Z.
\]
消去第四层的公共项，有
\[
gc^2(\tau_2 q_1-\tau_1q_2)
=2V(\tau_2\Delta b_1-\tau_1\Delta b_2)
 +\tau_1\tau_2(\tau_1-\tau_2)R^2.
\]
字面整数性给出 \(Y\mid V\)。**若 \(R\) 只使用低位 \(Y_1,Y_2\) 与常数**，则模 \(5^{150000}\)，\(R\) 恰为其常数项 \(r_0\)。上式因此给出与前一轮同一个三维关系格中的非零向量。

这个迁移没有放松系数界。设 \(D=\max|\operatorname{coeff}(R)|\)。由 \(\Delta T_i=\tau_iR\) 及原系数界，
\[
|\tau_1|,|\tau_2|,|\tau_1-\tau_2|\le 2^{2B+2}/D,\qquad |r_0|\le D.
\]
故常数项系数至多 \(2^{6B+6}\)。另两项由 \(g\le2^{2B+1}\) 与新得的 \(c^2\le12\cdot2^{2B}\) 控制，仍小于 \(2^{6B+7}\)。字面短格排除整个盒子。因此这类低位剩余因子也已关闭。

### 剩余分类

按 \(\mathbb Q(i)\) 中**共轭稳定的不可约因子**计共同实部分的次数。下表列的是目前尚未排除的类型；上面的同虚部、低位剩余因子排除还要从相应行扣除。

| 共同实部分次数 | 三次首极点仍余类型 |
|---:|---|
| 3 | 实不可约二次乘实一次、\(R^2S\)、或三个不同实一次因子的乘积 |
| 2 | 可约实二次乘非实一次 |
| 1 | 实一次乘两个有不同取向的本原非实一次因子，或乘重复非实共轭组的安排，包括全取 \(L\bar L\) 的情形 |
| 0 | 带重复非实共轭组的非本原三次分配，重数型为 \(3\) 或 \(2+1\) |

零首极点及至多一次首极点已由字面整除和消去一个 \(Y\) 处理。二次首极点的本原、共同实一次乘非实一次、重复组混配、以及全实二次类型均已覆盖。表中的遗漏仍不能视为原生整数正例。

### 内联复验

以下重算原生短格证书，并核对 \(R^3\) 的实际整数边界。后者用独立 \(3,5\) 标签 \((59074,15634,1354)\)、普通目标 \(73716\)。公式确有三重实极点，但其差式铅笔低秩。

```python
from math import comb

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def transform(b):
    T=[[int(i==j) for j in range(3)] for i in range(3)]
    k=1
    while k<3:
        for j in range(k-1,-1,-1):
            n=dot(b[0],b[0])
            if j==0:
                p,q=dot(b[k],b[0]),n
            else:
                d=dot(b[0],b[1])
                p=dot(b[k],b[1])*n-dot(b[k],b[0])*d
                q=n*dot(b[1],b[1])-d*d
            assert q>0
            z=(2*p+q)//(2*q)
            if z:
                for A in (b,T):
                    A[k]=[a-z*c for a,c in zip(A[k],A[j])]
        n=dot(b[0],b[0])
        if k==1:
            ok=4*dot(b[1],b[1])>=3*n
        else:
            ok=(4*(n*dot(b[2],b[2])-dot(b[0],b[2])**2)
                >=3*(n*dot(b[1],b[1])-dot(b[0],b[1])**2))
        if ok:
            k+=1
        else:
            for A in (b,T):
                A[k],A[k-1]=A[k-1],A[k]
            k=max(1,k-1)
    return T

B=18000
C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*(127*103*131*151+1)//2
assert max(K+U,U+W)<=C-8
assert 8*comb(9,6)**2<2**16 and 2*B+26<38000
assert 12*2*4<2**7

depth=150000
assert depth<=U//2 and depth<=(U+W)//2 and depth<C//2
M=5**depth
h=[(pow(3,a,M)+pow(5,b,M))%M
   for a,b in ((C,C),(K+U,U),(K,U+W))]
q1,q2=(h[0]-h[1])%M,(h[0]-h[2])%M

A=[[int(i==j) for j in range(3)] for i in range(3)]
r=[1,q1,q2]
rem=M
for s in range(0,depth,48):
    p=5**min(48,depth-s)
    rem//=p
    i=next(i for i in range(3) if r[i]%5)
    inv=pow(r[i],-1,p)
    for j in range(3):
        if i!=j:
            t=(r[j]*inv+p//2)%p-p//2
            A[j]=[a-t*b for a,b in zip(A[j],A[i])]
            r[j]=((r[j]-t*r[i])//p)%rem
    A[i]=[p*x for x in A[i]]
    r[i]%=rem
    cut=max(0,max(abs(x).bit_length() for row in A for x in row)-512)
    T=transform([[x>>cut for x in row] for row in A])
    A=[[dot(t,col) for col in zip(*A)] for t in T]
    r=[dot(t,r)%rem for t in T]

(a,b,c),(d,e,f),(g,h,i)=A
assert abs(a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g))==M
assert all((a+b*q1+c*q2)%M==0 for a,b,c in A)
n=dot(A[0],A[0])
d=n*dot(A[1],A[1])-dot(A[0],A[1])**2
limit=3*2**(2*(6*B+7))
assert n>limit and d>limit*n and M*M>limit*d
bits=(n.bit_length()-1,(d//n).bit_length()-1,
      (M*M//d).bit_length()-1)
assert bits==(232190,232194,232193)

# 独立实际整数正控：F_i=R^3+iYV+i*d_iY^3，分母 5Y²。
labels=[3**a+5**b for a,b in ((10,2),(2,6),(6,4))]
Y,R,V=5,3**5-238,3025+(3-3)**2
coords=[]
for t in (0,120,-390):
    x,y=R**3,Y*V+t*Y**3
    den=5*Y**2
    assert x%den==y%den==0
    coords.append((x//den,y//den))
assert labels[0]<73716<=2*labels[0]
assert [h+x*x+y*y for h,(x,y) in zip(labels,coords)]==[73716]*3
print("PASS",bits,labels,73716,coords)
```

实测输出 `PASS (232190, 232194, 232193) [59074, 15634, 1354] 73716 [(1, 121), (1, 241), (1, -269)]`。原生普通高度的实际整数三标签仍未判定。