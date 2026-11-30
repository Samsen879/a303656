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
    u=sum(2*x**(2*i+1)/(2*i+1) for i in range(128))
    return u,u+2*x**257/(257*(1-x*x))

_,hi2=logs(2)
lo3,hi3=logs(3)
lo5,hi5=logs(5)
rows=[]
for ix in cw(range(7),6):
    a=sum(exps[i][0] for i in ix)
    b=sum(exps[i][1] for i in ix)
    rows.append((a*lo3+b*lo5,a*hi3+b*hi5))
rows.sort()
assert len(rows)==924
assert min(y[0]-x[1] for x,y in zip(rows,rows[1:]))>38000*hi2
assert 2*18000+26<38000

# 原生秩铅笔的四个完备情形。
def rank(t,u):
    return sum(x!=0 for x in (t-u,-t,-t,u,u))
assert [rank(t,u) for t,u in ((1,0),(0,1),(1,1),(1,2))]==[3,3,4,5]

# 独立实际整数正控。
H,h1,h2=[3**a+5**b for a,b in ((2,2),(0,2),(0,0))]
Y,X0,X1,Y1,X2=5,3,1,5,1
R=(X0-3)**2+(X1-1)**2+25
a,b=Y1-4,X2
zs=[]
for t in (0,2,4):
    rn,im=R*a-t*Y*Y*b,R*b+t*Y*Y*a
    assert rn%(Y*Y)==im%((Y*Y))==0
    zs.append((rn//(Y*Y),im//(Y*Y)))
assert H<36<=2*H
assert [h+x*x+y*y for h,(x,y) in zip((H,h1,h2),zs)]==[36]*3
print("PASS",len(rows),(3,3,4,5),(H,h1,h2),zs)
