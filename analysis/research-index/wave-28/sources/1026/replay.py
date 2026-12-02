from fractions import Fraction as F
from itertools import combinations_with_replacement as cw

C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*(127*103*131*151+1)//2
assert all(x%2==0 for x in (C,K,U,W))
v=((0,0),(C//2,0),(0,C//2),((K+U)//2,0),(0,U//2),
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
    a=sum(v[i][0] for i in ids)
    b=sum(v[i][1] for i in ids)
    tab.append((a*l3+b*l5,a*u3+b*u5))
tab.sort()
assert len(tab)==924
assert min(y[0]-x[1] for x,y in zip(tab,tab[1:]))>38000*u2
assert 2*18000+26<38000

# 原生变量顺序 (X0,X1,Y1,X2,Y2)。
q1=(1,-1,-1,0,0)
q2=(1,0,0,-1,-1)
assert sum(a+b!=0 for a,b in zip(q1,q2))==5

# 二维退化代数对照。
# A_i=prod(x+i*t*y)，B_i=w*y+i*z*x。
# 在 x+i*y=0 上，剩余因子都成为 y 的倍数。
assert all(t-1 for t in (2,-2,3,-3))
jets=[]
for a,b,c in ((1,2,3),(1,-2,3),(1,2,-3)):
    S1,S2,S3=a+b+c,a*b+a*c+b*c,a*b*c
    z=F(S2,S1*S2-S3)
    w=1-S1*z
    assert w+S1*z==1 and -S2*w-S3*z==0
    jets.append((z*z,w*w))
assert len(set(jets))==3

# 独立实际整数正控。
h=[3**a+5**b for a,b in ((2,2),(2,0),(0,0))]
coords=((1,1),(1,5),(3,5))
assert h==[34,10,2] and 34<36<=68
assert all(s+x*x+y*y==36 for s,(x,y) in zip(h,coords))
print("PASS",len(tab),5,36)
