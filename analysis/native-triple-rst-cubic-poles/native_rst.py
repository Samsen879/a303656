from fractions import Fraction as F
from itertools import combinations_with_replacement as cw

C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*(127*103*131*151+1)//2
assert all(x%2==0 for x in (C,K,U,W))
e=((0,0),(C//2,0),(0,C//2),((K+U)//2,0),(0,U//2),
   (K//2,0),(0,(U+W)//2))

def logs(p):
    x=F(p-1,p+1)
    a=sum(2*x**(2*j+1)/(2*j+1) for j in range(128))
    return a,a+2*x**257/(257*(1-x*x))

_,u2=logs(2)
l3,u3=logs(3)
l5,u5=logs(5)
rows=[]
for ids in cw(range(7),6):
    a=sum(e[i][0] for i in ids)
    b=sum(e[i][1] for i in ids)
    rows.append((a*l3+b*l5,a*u3+b*u5))
rows.sort()
assert len(rows)==924
assert min(y[0]-x[1] for x,y in zip(rows,rows[1:]))>38000*u2
assert 2*18000+26<38000

def rank(t,u):
    return sum(a!=0 for a in (t+u,-t,-t,-u,-u))

assert [rank(t,u) for t,u in ((1,0),(0,1),(1,-1),(1,1))]==[3,3,4,5]

# 平行符号反控：P=x(x-1)(x-2)，F_i=P+iY*V_i+Y²*E_i+i*i*Y³。
V=(lambda x:-x*x+4*x-2, lambda x:-x*x+2*x-2, lambda x:-x*x+2)
signs=tuple(tuple(V[i](x)//V[0](x) for x in (0,1,2))
            for i in range(3))
assert signs==((1,1,1),(1,-1,-1),(-1,1,-1))
E=(0,-2,-4)
for x in range(-2,5):
    P=x*(x-1)*(x-2)
    c2=[V[i](x)**2+2*P*E[i] for i in range(3)]
    assert c2[0]==c2[1]==c2[2]  # 次数至多四，足以核验恒等式

# 独立实际整数正控。形式 R,S,T 分别为 X0+2,X0+7,X0+12。
h=[3**a+5**b for a,b in ((2,2),(0,2),(2,0))]
Y,X0,X2=5,3,3
P=(X0+2)*(X0+7)*(X0+12)
V0=150+(X2-3)**2
out=[]
for d in (0,12,24):
    a,b=P,Y*V0+d*Y**3
    den=30*Y**2
    assert a%den==b%den==0
    out.append((a//den,b//den))
assert out==[(1,1),(1,3),(1,5)]
assert h[0]<36<=2*h[0]
assert [l+x*x+y*y for l,(x,y) in zip(h,out)]==[36]*3
print("PASS",len(rows),5,signs,h,36)
