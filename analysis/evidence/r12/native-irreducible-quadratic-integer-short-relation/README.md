**高秩纯实不可约二次极点的整数分支也已关闭。** 在同一个公分母 \(cY_0^2\)、三次分子、原系数绝对值至多 \(2^{18000}\) 的范围内，实际整数性会迫使两个原生标签差满足一条短的 \(5\)-进线性关系。对字面原生幂差，模 \(5^{150000}\) 的三维格证书排除了全部这种关系。上一轮的普通高度有理反控仍然成立，其存在与这次整数排除相容。

### 整数性给出的分层

令 \(Y=Y_0\)、\(B=18000\)。将共同纯实不可约二次极点写成 \(\gamma_i R_0\)，其中 \(R_0\) 是本原整系数实多项式。由系数本原性，\(\gamma_i\in\mathbb Z[i]\)，且共同极点范数给出同一个 \(g=|\gamma_i|^2\)。将各分子乘以 \(\bar\gamma_i\)，得到整系数分子，系数上界为 \(2^{2B+1}\)，共同极点为 \(R=gR_0\)，范数差统一乘以 \(g\)。这个操作保持字面坐标整性。

写对齐后的分子为
\[
F_i=R+Y(U+iV_i)+Y^2(S_i+iT_i)+Y^3(a_i+i b_i).
\]
原生间距使两条差成为形式恒等式。比较 \(Y^2,Y^3\) 层可得
\[
2R\Delta S+\Delta(V^2)=0,\qquad
R\Delta a+U\Delta S+\Delta(VT)=0.
\]

**若 \(R\nmid V_0\)，原生秩铅笔已经排除。** 在模 \(R\) 的商整环取符号，再用次数界，可令 \(V_i=V_0+t_iR\)。第一式限制至多一个非零 \(t_i\) 值。若所有 \(V_i\) 相同，第二式迫使 \(\Delta a=\Delta T=0\)，两条差的二次项成比例。否则两个值可写为 \(V_\pm=\ell\pm bR\)，其中 \(b\ne0\)，\(\ell\) 是非零仿射式。同值的一对给出正比于 \(R^{[2]}\) 的非零差。异值的一对满足
\[
R\bigl(\Delta a-b(T_-+T_+)\bigr)
 +\ell(2bU+T_--T_+)=0.
\]
因此 \(U=eR+u\)，且 \(T_--T_+=-2bu\)、\(T_-+T_+=\Delta a/b+2e\ell\)。由 \(S_--S_+=2b\ell\)，可知异值对的二次差减去一个 \(R^{[2]}\) 倍数后，是 \(\ell^{[1]}\) 乘一个线性式。原生铅笔于是依赖或包含秩至多二的非零成员，均矛盾。

**若 \(R\mid V_0\)，新整数门起作用。** 第一式给出 \(V_i=k_iR\) 且 \(k_i^2\) 相同。共轭后取 \(V_i=kR\)。\(k=0\) 直接给出低秩矛盾；否则第二式使 \(\tau_i=T_i-T_0\) 为整数常数，并且 \(a_i-a_0=-k\tau_i\)。比较完整的 \(Y^4\) 层并消去公共项，有
\[
gc^2(\tau_2 q_1-\tau_1 q_2)
=2V_0\bigl(\tau_2(b_1-b_0)-\tau_1(b_2-b_0)\bigr)
 +\tau_1\tau_2(\tau_1-\tau_2),
\]
其中 \(q_i=(H-h_i)|_{Y=0}\)。实际整数性要求 \(Y^2\mid\Im F_0\)，所以 \(Y\mid V_0\)。于是模任何 \(5^s\mid Y\)，
\[
gc^2\tau_2 q_1-gc^2\tau_1 q_2-\tau_1\tau_2(\tau_1-\tau_2)\equiv0.
\]
原始未旋转的范数差里，\(X_1^2Y^4\) 的系数是 \(\pm c^2\)。对每个原始高斯分子，该系数只来自\(YX_1^2\) 项与 \(Y^3\) 项的交叉、以及 \(Y^2X_1\) 项的平方；若原系数绝对值至多 \(M=2^B\)，它在 \([-4M^2,6M^2]\) 中。故 \(c^2\le10M^2<2^{2B+4}\)。同时 \(g\le2^{2B+1}\)、\(|\tau_i|\le2^{2B+2}\)。关系式三系数的绝对值均小于 \(2^{6B+7}=2^{108007}\)。若两个 \(\tau_i\) 都为零，两个原生差式会成比例，所以这必须是一条**非零**关系。

### 字面格证书与独立正控

取 \(s=150000\)。复验从字面 \(3,5\) 幂模 \(5^s\) 读取两个差值，无需展开原生幂。它构造关系格的一组基，直接核对行列式及三条模同余，再用整数算术核对 Gram–Schmidt 下界。三条正交长度的平方分别至少为 \(2^{232190},2^{232194},2^{232193}\)，均超过 \(3\cdot2^{216014}\)。按任一非零格向量最后一个非零基系数投影，这就排除了整个系数盒。

独立实际正控仍是 \(3,5\) 标签 \((34,26,2)\) 和普通目标 \(36\)。下方用纯实不可约极点 \(R=625+(X_0-3)^2+(X_1-1)^2\) 的字面读数，重建整数坐标 \((1,1),(-1,3),(-3,5)\)。这个小例没有原生逐项提升条件。

```python
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def matmul(a,b):
    return [[dot(r,c) for c in zip(*b)] for r in a]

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
                for x in (b,T):
                    x[k]=[a-z*c for a,c in zip(x[k],x[j])]
        n=dot(b[0],b[0])
        if k==1:
            ok=4*dot(b[1],b[1])>=3*n
        else:
            ok=(4*(n*dot(b[2],b[2])-dot(b[0],b[2])**2)
                >= 3*(n*dot(b[1],b[1])-dot(b[0],b[1])**2))
        if ok:
            k+=1
        else:
            for x in (b,T):
                x[k],x[k-1]=x[k-1],x[k]
            k=max(1,k-1)
    return T

def basis(q1,q2,depth):
    A=[[int(i==j) for j in range(3)] for i in range(3)]
    rem=5**depth
    r=[1,q1,q2]
    for s in range(0,depth,48):
        p=5**min(48,depth-s)
        rem//=p
        i=next(i for i in range(3) if r[i]%5)
        inv=pow(r[i],-1,p)
        for j in range(3):
            if j!=i:
                k=(r[j]*inv+p//2)%p-p//2
                A[j]=[a-k*b for a,b in zip(A[j],A[i])]
                r[j]=((r[j]-k*r[i])//p)%rem
        A[i]=[p*x for x in A[i]]
        r[i]%=rem
        # 截取高位只用于选择换基。最终证书使用完整整数。
        cut=max(0,max(abs(x).bit_length() for row in A for x in row)-512)
        T=transform([[x>>cut for x in row] for row in A])
        A=matmul(T,A)
        r=[dot(t,r)%rem for t in T]
    return A

def det(A):
    (a,b,c),(d,e,f),(g,h,i)=A
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)

C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*(127*103*131*151+1)//2
depth=150000
assert depth<C//2
M=5**depth
h=[(pow(3,a,M)+pow(5,b,M))%M
   for a,b in ((C,C),(K+U,U),(K,U+W))]
q1,q2=(h[0]-h[1])%M,(h[0]-h[2])%M
A=basis(q1,q2,depth)
assert abs(det(A))==M
assert all((a+b*q1+c*q2)%M==0 for a,b,c in A)

n=dot(A[0],A[0])
d=n*dot(A[1],A[1])-dot(A[0],A[1])**2
limit=3*2**(2*(6*18000+7))
assert n>limit and d>limit*n and M*M>limit*d
bounds=(n.bit_length()-1,(d//n).bit_length()-1,
        (M*M//d).bit_length()-1)
assert bounds==(232190,232194,232193)

# 独立普通整数正控，R=625+(X0-3)^2+(X1-1)^2。
labels=[3**a+5**b for a,b in ((2,2),(0,2),(0,0))]
Y,c,R=5,25,625
out=[]
for t,d in ((0,0),(10,8),(20,16)):
    x=R-t*Y**3
    y=Y*R+(-100+t)*Y**2+d*Y**3
    den=c*Y**2
    assert x%den==y%den==0
    out.append((x//den,y//den))
assert [h+x*x+y*y for h,(x,y) in zip(labels,out)]==[36]*3
assert labels[0]<36<=2*labels[0]
print("PASS",bounds,labels,36,out)
```

实测格证书通过。结论只关闭给定公分母、次数和系数界内的**纯实不可约二次极点**，没有把上一轮单个有理反控的估值推广到所有坐标。原生普通高度的实际整数三标签仍未判定。