from fractions import Fraction as F
from itertools import combinations_with_replacement as cw
from math import comb

C,U,W = 20186395111860173428050,696150,156026934144900
Q = 103*131*151
P = 127*Q
G = 72*P*P
K = C-U*(P+1)//2
assert all(x%2==0 for x in (C,K,U,W))
assert C>K+U>K>U+W>U>0

exps = ((0,0),(C//2,0),(0,C//2),((K+U)//2,0),(0,U//2),
        (K//2,0),(0,(U+W)//2))

def log_bounds(n):
    x=F(n-1,n+1)
    lo=sum(2*x**(2*i+1)/(2*i+1) for i in range(128))
    return lo,lo+2*x**257/(257*(1-x*x))

_,hi2=log_bounds(2)
lo3,hi3=log_bounds(3)
lo5,hi5=log_bounds(5)
assert lo5>hi3
assert (K//2)*lo3>((U+W)//2)*hi5

for d,B,L in ((2,120000,250000),(3,18000,38000)):
    rows=[]
    for ids in cw(range(7),2*d):
        a=sum(exps[i][0] for i in ids)
        b=sum(exps[i][1] for i in ids)
        rows.append((a*lo3+b*lo5,a*hi3+b*hi5))
    rows.sort()
    gap=min(y[0]-x[1] for x,y in zip(rows,rows[1:]))
    assert len(rows)==comb(6+2*d,6)<1024
    assert gap>L*hi2 and 2*B+26<L
    assert (K*lo3 >
            (C//2+(d-1)*(U+W)//2)*hi5+(2*B+64)*hi2)
    print(d,len(rows),L)

# 原生六标记与旧 h1 反控，核对实例身份。
D=16*Q*Q
assert tuple(D*18329%q for q in (64,27,103,127,131,151))==(
    16,2,0,73,0,0)
q=19427**2
m=G*q
labels=((C,C),(K+U,U),(K,U+W))
v=[(pow(3,a,m)+pow(5,b,m))%m for a,b in labels]
d,r=divmod((v[0]-v[1])%m,G)
assert r==0 and (D*18329+d)%q==19427*13773

# 独立实际整数正控。
shifts=[3**a+5**b for a,b in ((2,2),(2,0),(0,0))]
z=((1,1),(1,5),(3,5))
assert shifts==[34,10,2] and 34<36<=68
assert [t+x*x+y*y for t,(x,y) in zip(shifts,z)]==[36]*3
print("PASS",shifts,36)
