from math import isqrt
from runpy import run_path

v = run_path("verify47.py")
D,d,n,T,pw,raw = (v[k] for k in ("D","d","n","T","pw","raw"))
m0 = n + 66*(T//67) + 67*T*21513
P = 67*T*479**2*3559**2
p = 1483
N = 30*41**2*p**2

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
one = (1,0)

def row(e,r,q):
    return raw(pw(g,m0+P*r,D,q),1,e,q)

assert p%4==3 and all(p%i for i in range(2,isqrt(p)+1))

# 乘以 F_4 在 Z[V]/(V^3+V^2-2V-1) 上的行列式。
a,b,c = 500-360*D+16*D*D,180*D-500,125
u,v1,w = c,a+2*c,b-c
x,y,z = b-c,2*b-c,a-b+3*c
R = a*(v1*z-y*w)-u*(b*z-y*c)+x*(b*w-v1*c)
assert R%p==0

assert pw(g,4*371,D,p)==one
assert all(pw(g,4*j,D,p)!=one for j in (7,53))
z = pw(g,4*(m0+P*10),D,p)
assert z==(570,813) and pw(z,7,D,p)==one
assert pw(g,4*P,D,p)==(7,118)
assert pw(g,4*P*53,D,p*p)==(1,2157765)
assert pw(g,4*P*53*p,D,p*p)==one
assert [j for j in range(53) if row(4,j,p)==0]==[10]
assert [row(4,j,p*p) for j in (0,10,63,10+53*319)] == [
    308095,p*430,p*861,0
]

assert pw(g,4*m0,D,41)==(7,5)
assert pw(g,4*P,D,41)==one
assert row(8,0,41**2)==328
print(371,53*p,p*430,328)
