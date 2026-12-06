from fractions import Fraction as F
from itertools import combinations_with_replacement as cw

C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*(127*103*131*151+1)//2
B=18000
assert all(x%2==0 for x in (C,K,U,W))
v=((0,0),(C//2,0),(0,C//2),((K+U)//2,0),(0,U//2),
   (K//2,0),(0,(U+W)//2))

def logs(n):
    x=F(n-1,n+1)
    s=sum(2*x**(2*j+1)/(2*j+1) for j in range(128))
    return s,s+2*x**257/(257*(1-x*x))

_,u2=logs(2)
l3,u3=logs(3)
l5,u5=logs(5)
rows=[]
for ids in cw(range(7),6):
    a=sum(v[i][0] for i in ids)
    b=sum(v[i][1] for i in ids)
    rows.append((a*l3+b*l5,a*u3+b*u5))
rows.sort()
assert len(rows)==924
assert min(y[0]-x[1] for x,y in zip(rows,rows[1:]))>38000*u2
assert 2*B+26<38000

# 低于二次的首极点小于 Y0。
assert C>K+U>K and (U+W)//2*u5<(C//2)*l3
assert (C//2)*u3+(B+3)*u2<(C//2)*l5

# 原生 q1,q2 铅笔的四个完备秩情形。
def rank(t,u):
    return sum(a!=0 for a in (t+u,-t,-t,-u,-u))

assert [rank(t,u) for t,u in ((1,0),(0,1),(1,-1),(1,1))]==[3,3,4,5]

# 独立实际整数正控：F_i=(R+i*t_i*Y^2)*L。
H,h1,h2=[3**a+5**b for a,b in ((6,2),(0,4),(4,2))]
Y,R=5,3**3-2           # R=X0-2
a,b=5**2-24,3**2-8     # L=(Y1-24)+i*(X2-8)
assert R==Y**2 and (a,b)==(1,1)
out=[]
for t in (0,8,18):
    x,y=R*a-t*Y**2*b,R*b+t*Y**2*a
    assert x%Y**2==y%Y**2==0
    out.append((x//Y**2,y//Y**2))
assert (H,h1,h2)==(754,626,106)
assert [h+x*x+y*y for h,(x,y) in zip((H,h1,h2),out)]==[756]*3
assert H<756<=2*H
assert [H-h1,H-h2]==[8**2*2,18**2*2]
print("PASS",len(rows),(3,3,4,5),756,out)
