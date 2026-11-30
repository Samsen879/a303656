from fractions import Fraction as F
from itertools import combinations_with_replacement as cw

C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*(127*103*131*151+1)//2
assert all(x%2==0 for x in (C,K,U,W))
v=((0,0),(C//2,0),(0,C//2),((K+U)//2,0),(0,U//2),
   (K//2,0),(0,(U+W)//2))

def logs(n):
    x=F(n-1,n+1)
    a=sum(2*x**(2*j+1)/(2*j+1) for j in range(128))
    return a,a+2*x**257/(257*(1-x*x))

_,u2=logs(2)
l3,u3=logs(3)
l5,u5=logs(5)
tab=[]
for ix in cw(range(7),6):
    a=sum(v[i][0] for i in ix)
    b=sum(v[i][1] for i in ix)
    tab.append((a*l3+b*l5,a*u3+b*u5))
tab.sort()
assert len(tab)==924
assert min(y[0]-x[1] for x,y in zip(tab,tab[1:]))>38000*u2
assert 2*18000+26<38000

# 原生 Y=0 铅笔的四个完备秩情形。
def rank(t,u):
    return sum(w!=0 for w in (t+u,-t,-t,-u,-u))

assert [rank(t,u) for t,u in ((1,0),(0,1),(1,-1),(1,1))]==[3,3,4,5]

# 独立实际整数正控，真平方极点。
H,h1,h2=[3**a+5**b for a,b in ((10,2),(2,6),(6,4))]
Y=5
R=3**5-238
V=605+(3-3)**2
out=[]
for d in (0,24,-78):
    a,b=R*R,Y*V+d*Y**3
    assert a%(Y*Y)==b%(Y*Y)==0
    out.append((a//(Y*Y),b//(Y*Y)))
assert out==[(1,121),(1,241),(1,-269)]
assert [h+x*x+y*y for h,(x,y) in zip((H,h1,h2),out)]==[73716]*3
assert H<73716<=2*H
print("PASS",len(tab),(3,3,4,5),(H,h1,h2),73716)
