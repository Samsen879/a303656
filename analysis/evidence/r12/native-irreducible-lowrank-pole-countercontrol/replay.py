from fractions import Fraction as F
from itertools import combinations_with_replacement as cw

C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*(127*103*131*151+1)//2
assert all(x%2==0 for x in (C,K,U,W))
assert C>20 and K+U<C and 2*(U+W)<C-1
assert F(3,5)**20<F(1,1000)
v=((0,0),(C//2,0),(0,C//2),((K+U)//2,0),(0,U//2),
   (K//2,0),(0,(U+W)//2))

def logs(n):
    x=F(n-1,n+1)
    lo=sum(2*x**(2*j+1)/(2*j+1) for j in range(128))
    return lo,lo+2*x**257/(257*(1-x*x))

_,hi2=logs(2)
lo3,hi3=logs(3)
lo5,hi5=logs(5)
tab=[]
for ids in cw(range(7),6):
    a=sum(v[i][0] for i in ids)
    b=sum(v[i][1] for i in ids)
    tab.append((a*lo3+b*lo5,a*hi3+b*hi5))
tab.sort()
assert len(tab)==924
assert min(y[0]-x[1] for x,y in zip(tab,tab[1:]))>38000*hi2
assert 2*18000+26<38000
assert [sum(x!=0 for x in (t+u,-t,-t,-u,-u))
        for t,u in ((1,0),(0,1),(1,-1),(1,1))]==[3,3,4,5]

def norm_coeffs(real,imag):
    out=[0]*7
    for a in (real,imag):
        for i,x in enumerate(a):
            for j,y in enumerate(a):
                out[i+j]+=x*y
    return out

# 差式系数对 q1,q2 各至多二次，精确 3x3 网格确定恒等式。
for q1 in (-1,0,1):
    for q2 in (-1,0,1):
        R=F(1,4)+F(3,8)*(3*q1-q2)
        J=1+F(3,4)*(3*q1+q2)
        p=[norm_coeffs((R,J,0,-t),(0,R,t,F(4,t)))
           for t in (2,1,-1)]
        for j,q in enumerate((q1,q2),1):
            assert [x-y for x,y in zip(p[j],p[0])]==[0]*4+[9*q,0,9]

h=[(pow(3,a,5)+pow(5,b,5))%5
   for a,b in ((C,C),(K+U,U),(K,U+W))]
q1,q2=(h[0]-h[1])%5,(h[0]-h[2])%5
assert (q1,q2)==(0,3)
assert (2+9*q1-3*q2)*pow(8,-1,5)%5==1
assert F(8,9)<F(19,20)**2

# 独立实际整数正控。
labels=[3**a+5**b for a,b in ((2,2),(0,2),(0,0))]
zs=((1,1),(-1,3),(-3,5))
assert labels==[34,26,2] and 34<36<=68
assert [h+x*x+y*y for h,(x,y) in zip(labels,zs)]==[36]*3
print("PASS",len(tab),(q1,q2),"native rational norm pole",-2*C,labels,36)
