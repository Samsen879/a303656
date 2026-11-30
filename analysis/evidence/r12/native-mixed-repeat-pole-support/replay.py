from fractions import Fraction as F
from itertools import combinations_with_replacement as cw

C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*(127*103*131*151+1)//2
assert all(n%2==0 for n in (C,K,U,W))
v=((0,0),(C//2,0),(0,C//2),((K+U)//2,0),(0,U//2),
   (K//2,0),(0,(U+W)//2))

def logs(n):
    x=F(n-1,n+1)
    s=sum(2*x**(2*j+1)/(2*j+1) for j in range(128))
    return s,s+2*x**257/(257*(1-x*x))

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

def rank_member(t,u):
    return sum(z!=0 for z in (t+u,-t,-t,-u,-u))

assert [rank_member(t,u) for t,u in
        ((1,0),(0,1),(1,-1),(1,1))]==[3,3,4,5]

def norm(z):
    return sum(x*x for x in z)

# 混合极点的低秩形式对照。
for x,y,Y in ((1,2,5),(3,-4,2),(0,3,7)):
    R=x*x+y*y
    vals=[norm(z) for z in
          ((x*x-y*y,2*x*y),(R,Y*Y*x),(R,Y*Y*y))]
    assert [v-vals[0] for v in vals[1:]]==[Y**4*x*x,Y**4*y*y]

# 独立实际整数正控。形式 L=(X0-4)+i*(X2-3)，
# 两个实型用 L*conj(L)，本原型用 L^2。
labels=[3**a+5**b for a,b in ((4,2),(0,2),(2,0))]
Y=5
x,y=3**2-4,3-3
R=x*x+y*y
poles=((x*x-y*y,2*x*y),(R,0),(R,0))
want=((0,1),(0,9),(4,9))
for h,(a,b),(x,y) in zip(labels,poles,want):
    assert a%Y**2==b%Y**2==0
    c,d=x-a//Y**2,y-b//Y**2
    z=((a+Y**2*c)//Y**2,(b+Y**2*d)//Y**2)
    assert z==(x,y) and h+norm(z)==107
assert labels==[106,26,10] and labels[0]<107<=2*labels[0]
print("PASS",len(tab),(3,3,4,5),labels,107)
