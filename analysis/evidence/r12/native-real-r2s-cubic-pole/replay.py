from fractions import Fraction as F
from itertools import combinations_with_replacement as cw

C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*(127*103*131*151+1)//2
assert all(n%2==0 for n in (C,K,U,W))
e=((0,0),(C//2,0),(0,C//2),((K+U)//2,0),(0,U//2),
   (K//2,0),(0,(U+W)//2))

def logs(n):
    x=F(n-1,n+1)
    a=sum(2*x**(2*j+1)/(2*j+1) for j in range(128))
    return a,a+2*x**257/(257*(1-x*x))

_,hi2=logs(2)
lo3,hi3=logs(3)
lo5,hi5=logs(5)
rows=[]
for ids in cw(range(7),6):
    a=sum(e[i][0] for i in ids)
    b=sum(e[i][1] for i in ids)
    rows.append((a*lo3+b*lo5,a*hi3+b*hi5))
rows.sort()
assert len(rows)==924
assert min(y[0]-x[1] for x,y in zip(rows,rows[1:]))>38000*hi2
assert 2*18000+26<38000

# R=0 上的精确消去恒等式。
for v0,v1,v2 in ((1,2,3),(-2,1,4),(0,1,3)):
    a,b=F(v1*v1-v0*v0,2),F(v2*v2-v0*v0,2)
    for S,E,T,M in ((1,0,2,3),(3,-1,5,-2),(0,2,3,7)):
        def q(v,j):
            Ti=(v0*T+j*M)/v
            return (E-j*S)**2-E**2+Ti**2-T**2
        Z=T-F(v0,2)*M
        assert b*q(v1,a)-a*q(v2,b)==(
            a*b*(a-b)*(S*S+F(4,v1*v1*v2*v2)*Z*Z))

# 独立实际整数正控：F_i=R²S+iYV+i*d_iY³。
h=[3**a+5**b for a,b in ((2,2),(0,2),(2,0))]
Y=5
R,S,V=3+2,5,25+(3-3)**2  # R=X0+2, S=Y1, V=25+(X2-3)^2
out=[]
for d in (0,2,4):
    x,y=R**2*S,Y*V+d*Y**3
    den=5*Y**2
    assert x%den==y%den==0
    out.append((x//den,y//den))
assert out==[(1,1),(1,3),(1,5)]
assert h[0]<36<=2*h[0] and [l+x*x+y*y for l,(x,y) in zip(h,out)]==[36]*3
print("PASS",len(rows),h,36,out)
