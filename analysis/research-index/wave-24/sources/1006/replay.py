from fractions import Fraction as F
from itertools import combinations_with_replacement as cw

C,U,W=20186395111860173428050,696150,156026934144900
P=127*103*131*151
K=C-U*(P+1)//2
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

# 退化形式反控。A=prod(x+i*t*y), B=b*y+i*c*x。
# Re(conj(A)*B) 的两个非零候选项系数固定为 (1,0)。
jets=[]
for a,b,c in ((1,2,3),(1,-2,3),(1,2,-3)):
    S1,S2,S3=a+b+c,a*b+a*c+b*c,a*b*c
    z=F(S2,S1*S2-S3)
    w=1-S1*z
    assert w+S1*z==1 and -S2*w-S3*z==0
    jets.append((z*z,w*w))
assert len(set(jets))==3  # |B|² 不同，正是 Y^4 层的范数差

# 实际小正控。三次极点取自下列线性因子的乘积。
def mul(v,w):
    a,b=v
    c,d=w
    return a*c-b*d,a*d+b*c

h=[3**a+5**b for a,b in ((2,2),(2,0),(0,0))]
z=((1,1),(1,5),(3,5))
Y=5
for i,((a,b),label) in enumerate(zip(z,h)):
    # 字面读数来自 L=X0+iX1, M=Y1+iX2, N=Y2+i。
    L=(3,3)
    M=(1,-1 if i==1 else 1)
    N=(1,-1 if i==2 else 1)
    u,v=mul(mul(L,M),N)
    # 分子为 25*A_i + Y^2*(z_i-A_i(原值))，极点非零。
    fx,fy=25*u+Y*Y*(a-u),25*v+Y*Y*(b-v)
    assert (fx//25,fy//25)==(a,b)
    assert label+a*a+b*b==36
assert h==[34,10,2] and 34<36<=68
print("PASS",len(tab),jets,36)
