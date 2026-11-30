from fractions import Fraction as F
from itertools import combinations_with_replacement as cw

C,U,W=20186395111860173428050,696150,156026934144900
P=127*103*131*151
K=C-U*(P+1)//2
B=120000
assert all(n%2==0 for n in (C,K,U,W))
assert C//2>3*B+5

labels=((C,C),(K+U,U),(K,U+W))
q=5**5
h=[(pow(3,a,q)+pow(5,b,q))%q for a,b in labels]
diff=[(h[i]-h[j])%q for i,j in ((0,1),(0,2),(1,2))]
assert diff==[625,998,373]

def logs(n):
    x=F(n-1,n+1)
    L=sum(2*x**(2*i+1)/(2*i+1) for i in range(128))
    return L,L+2*x**257/(257*(1-x*x))

_,u2=logs(2)
l3,u3=logs(3)
l5,u5=logs(5)
exps=((0,0),(C//2,0),(0,C//2),((K+U)//2,0),(0,U//2),
      (K//2,0),(0,(U+W)//2))
tab=[]
for ids in cw(range(7),4):
    a=sum(exps[i][0] for i in ids)
    b=sum(exps[i][1] for i in ids)
    tab.append((a*l3+b*l5,a*u3+b*u5))
tab.sort()
assert len(tab)==210
assert min(y[0]-x[1] for x,y in zip(tab,tab[1:]))>250000*u2
assert 2*B+26<250000
assert (C//2)*u3+(U+W)*u5+(B+8)*u2<(C//2)*l5

# 同一高位分母类型的实际整数正控。
H,h1,h2=[3**a+5**b for a,b in ((10,8),(10,4),(10,6))]
Y=625
x,y=F(H-h1-4*Y*Y,4*Y),F(H-h2-4*Y*Y,4*Y)
assert (x,y)==(-469,-475)
assert all(d%Y==0 for d in (H-h1,H-h2,h1-h2))
n=H+x*x+y*y
assert H<n<=2*H
assert [n,h1+(x+2*Y)**2+y*y,h2+x*x+(y+2*Y)**2]==[895260]*3
print("PASS",diff,int(n))
