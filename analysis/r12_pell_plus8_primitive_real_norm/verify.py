from math import isqrt, lcm
from runpy import run_path

v = run_path("verify47.py")
D,d,n,T,pw,raw = (v[k] for k in ("D","d","n","T","pw","raw"))
m0 = n + 66*(T//67) + 67*T*21513
P = 67*T*479**2*3559**2
q = lcm(41*40,41**2,83**2)
N = 30*q

s = isqrt(d)
m,h,a = 0,1,s
x0,x,y0,y = 0,1,1,0
for j in range(150878):
    x0,x,y0,y = x,(a*x+x0)%N,y,(a*y+y0)%N
    m = h*a-m
    h,r = divmod(d-m*m,h)
    assert r==0 and h>0
    a = (s+m)//h
    assert ((m,h)==(s,1)) == (j==150877)
x,y = pw((x,y),3,d,N)
assert y%30==0 and D==900*d
g = x,y//30
y,w = pw(g,m0,D,q)
Z = 2*y*w%q
assert (50*Z*Z+9)%(41*40)==41*9
assert pw(g,4*P,D,41)==(1,0)
assert raw((y,w),1,8,41**2)==328
assert raw((y,w),1,8,83**2)*pow(328,-1,83**2)%83**2==255

C = 40*D*D-900*D+2500
b = 15155008034446913
assert D%16==8 and C%8==4 and b*b<C<(b+1)**2

def real_norm(j):
    s = 9+40*j
    A,B = 122+533*j,19+83*j
    W = A*A-41*B*B
    assert 40*W==41*s*s-1 and 83*A-533*B==-1
    return W

assert real_norm(0)==83
assert real_norm(3)==41**2+124**2
print(C-b*b,(b+1)**2-C,real_norm(0),real_norm(3))
