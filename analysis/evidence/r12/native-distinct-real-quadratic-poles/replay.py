from fractions import Fraction as F
from itertools import combinations_with_replacement as cw

C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*(127*103*131*151+1)//2
assert all(x%2==0 for x in (C,K,U,W))
exps=((0,0),(C//2,0),(0,C//2),((K+U)//2,0),(0,U//2),
      (K//2,0),(0,(U+W)//2))

def logs(n):
    x=F(n-1,n+1)
    a=sum(2*x**(2*j+1)/(2*j+1) for j in range(128))
    return a,a+2*x**257/(257*(1-x*x))

_,hi2=logs(2)
lo3,hi3=logs(3)
lo5,hi5=logs(5)
rows=[]
for inds in cw(range(7),6):
    a=sum(exps[i][0] for i in inds)
    b=sum(exps[i][1] for i in inds)
    rows.append((a*lo3+b*lo5,a*hi3+b*hi5))
rows.sort()
assert len(rows)==924
assert min(y[0]-x[1] for x,y in zip(rows,rows[1:]))>38000*hi2
assert 2*18000+26<38000

# 字面原生差式铅笔在 Y0=0 的秩。
def rank(t,u):
    return sum(w!=0 for w in (t+u,-t,-t,-u,-u))

assert [rank(t,u) for t,u in ((1,0),(0,1),(1,-1),(1,1))]==[3,3,4,5]

# 独立实际整数正控：F_i = RS + i*Y*V + i*d_i*Y^3。
H,h1,h2=[3**a+5**b for a,b in ((12,2),(4,8),(4,2))]
Y=5
R=3**6-724       # R=X0-724
S=5**4-620       # S=Y1-620
V=385+(3**2-9)**2 # V=385+(X2-9)^2
assert R==S==Y
out=[]
for d in (0,-92,-162):
    x,y=R*S,Y*V+d*Y**3
    assert x%Y**2==y%Y**2==0
    out.append((x//Y**2,y//Y**2))
assert out==[(1,77),(1,-383),(1,-733)]
assert H<537396<=2*H
assert [h+x*x+y*y for h,(x,y) in zip((H,h1,h2),out)]==[537396]*3
print("PASS",len(rows),(3,3,4,5),(H,h1,h2),537396)
