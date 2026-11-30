from fractions import Fraction as F
from itertools import combinations_with_replacement as cw

C,U,W=20186395111860173428050,696150,156026934144900
P=127*103*131*151
K=C-U*(P+1)//2
assert all(x%2==0 for x in (C,K,U,W))
exps=((0,0),(C//2,0),(0,C//2),((K+U)//2,0),(0,U//2),
      (K//2,0),(0,(U+W)//2))

def logs(n):
    x=F(n-1,n+1)
    y=sum(2*x**(2*i+1)/(2*i+1) for i in range(128))
    return y,y+2*x**257/(257*(1-x*x))

_,u2=logs(2)
l3,u3=logs(3)
l5,u5=logs(5)
assert l5>u3 and C>K+U>K
for d,B,gap in ((2,120000,250000),(3,18000,38000)):
    tab=[]
    for ix in cw(range(7),2*d):
        a=sum(exps[i][0] for i in ix)
        b=sum(exps[i][1] for i in ix)
        tab.append((a*l3+b*l5,a*u3+b*u5))
    tab.sort()
    assert min(y[0]-x[1] for x,y in zip(tab,tab[1:]))>gap*u2
    assert len(tab)<1024 and 2*B+26<gap
    # 首个仍有极点的低层若对高位 3 幂线性，其值小于 Y0。
    assert (C//2)*u3+d*((U+W)//2)*u5+(B+8)*u2<(C//2)*l5
    # 完全消去后，两个高因子的乘积超过普通坐标尺度。
    assert K*l3>(C//2+(d-1)*(U+W)//2)*u5+(2*B+64)*u2

# 原生有理对照所用的 h1,h2 < X0² < Y0²。
assert (K//2)*l3>((U+W)//2)*u5
assert (U+W)*u5<(K+U)*l3
assert (K+U)*u3+u2<C*l3

# 独立实际整数正控，公分母为高位 4Y。
H,h1,h2=[3**a+5**b for a,b in ((10,8),(10,4),(10,6))]
Y=5**4
x,y=F(H-h1-4*Y*Y,4*Y),F(H-h2-4*Y*Y,4*Y)
assert (H,h1,h2,x,y)==(449674,59674,74674,-469,-475)
assert H<895260<=2*H
assert [H+x*x+y*y,h1+(x+2*Y)**2+y*y,
        h2+x*x+(y+2*Y)**2]==[895260]*3
print("PASS high-denominator certificates; integer control",895260)
