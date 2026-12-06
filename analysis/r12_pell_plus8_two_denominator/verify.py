from math import isqrt
from runpy import run_path

v = run_path("verify47.py")
D,d,n,T,pw,raw = (v[k] for k in ("D","d","n","T","pw","raw"))
m0 = n + 66*(T//67) + 67*T*21513
P = 67*T*479**2*3559**2
q = 41*40*123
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
    assert ((m,h)==(s,1))==(j==150877)
x,y = pw((x,y),3,d,N)
assert y%30==0 and D==900*d
g = x,y//30

yy,ww = pw(g,m0,D,q)
Z = 2*yy*ww%q
j,r = divmod((50*Z*Z+9)%q-41*9,41*40)
assert r==0
A,B = 122+533*j,19+83*j
W = (A*A-41*B*B)%123
assert (328*W-raw((yy,ww),1,8,328*123))%(328*123)==0
assert pw(g,4*P,D,41)==(1,0)
assert A%41==40 and W%41==1 and W%3==2

x,y,z,w = 7,1,5,1
a,b = (x*x+z*z+41*(y*y+w*w))//4,(x*y+z*w)//2
assert (a,b,a*a-41*b*b)==(39,6,45)
print(j,A%123,B%123,W,a,b)
