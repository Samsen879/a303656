from fractions import Fraction as F
from itertools import combinations_with_replacement as cw

C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*(127*103*131*151+1)//2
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

q1=(1,-1,-1,0,0)
q2=(1,0,0,-1,-1)
assert sum(a+b!=0 for a,b in zip(q1,q2))==5

# F=(1+i*s*Y)*A+i*c*Y^3。依次返回范数的 Y^0 到 Y^6 系数。
def norm_y(A,s,c):
    a,b=A
    n=a*a+b*b
    return n,0,n,2*c*b,2*s*c*a,0,c*c

for x,y in ((1,0),(0,1),(1,1),(2,3)):
    A=(x*x-2*y*y,3*x*y)
    B=(x*x+2*y*y,-x*y)
    p,q,r=(norm_y(A,1,F(1,3)),norm_y(A,-1,F(1,3)),
           norm_y(B,1,-1))
    assert p[:4]==q[:4]==r[:4]
    assert q[4]-p[4]==-F(4,3)*(x*x-2*y*y) and q[6]==p[6]
    assert r[4]-p[4]==-F(8,3)*(x*x+y*y)
    assert r[6]-p[6]==F(8,9)

# 实际整数正控：用 75*F_i+Y^2*常向量作分子，公分母为 3Y^2。
labels=[3**a+5**b for a,b in ((2,2),(2,0),(0,0))]
coords=((1,1),(1,5),(3,5))
Y=5
for (a,b),s,c,z,h in zip(((7,9),(7,9),(11,-3)),(1,-1,1),
                          (F(1,3),F(1,3),-1),coords,labels):
    p=(75*(a-s*Y*b),75*(b+s*Y*a+c*Y**3))
    correction=tuple(3*w-F(v,25) for w,v in zip(z,p))
    assert all(t.denominator==1 for t in correction)
    assert tuple(F(v+25*t,75) for v,t in zip(p,correction))==z
    assert h+sum(w*w for w in z)==36
assert labels[0]<36<=2*labels[0]
print("PASS",len(tab),5,labels,36)
