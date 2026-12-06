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
rows=[]
for ids in cw(range(7),6):
    a=sum(v[i][0] for i in ids)
    b=sum(v[i][1] for i in ids)
    rows.append((a*l3+b*l5,a*u3+b*u5))
rows.sort()
assert len(rows)==924
assert min(y[0]-x[1] for x,y in zip(rows,rows[1:]))>38000*u2
assert 2*18000+26<38000

# 字面原生标签差在 Y0=0 的二次型。
q1=(1,-1,-1,0,0)
q2=(1,0,0,-1,-1)
assert sum(x+y!=0 for x,y in zip(q1,q2))==5

# 两种极点退化形状的独立实际整数正控。
H,h1,h2=[3**a+5**b for a,b in ((6,4),(4,4),(0,0))]
Y,R=5**2,3**3+598
assert R==Y**2==625
for S in (3**0,1):  # 两个形式模板分别用 X2 和常数 1
    a,b=625*S,R
    out=[]
    for t in (0,18,26):
        x,y=R*a-t*Y**2*b,R*b+t*Y**2*a
        den=625*Y**2
        assert x%den==y%den==0
        out.append((x//den,y//den))
    assert out==[(1,1),(-17,19),(-25,27)]
    assert [h+x*x+y*y for h,(x,y) in zip((H,h1,h2),out)]==[1356]*3
assert (H,h1,h2)==(1354,706,2) and H<1356<=2*H
assert [H-h1,H-h2]==[2*18**2,2*26**2]
print("PASS",len(rows),5,(H,h1,h2),1356,out)
