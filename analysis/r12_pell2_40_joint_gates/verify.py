from math import isqrt, lcm

D, d = 2396217167350200, 2662463519278
K = 1776202894214605029591072187094433950599921752
H = 10506256912702922159396711569052628046016814686520
J = 1668949335538734107925535452875
L = 3623338860914118004227343159737
n, T = K + H*J, H*L
N = 30*lcm(263**2, 67**2, 5039, 11383)

def mul(a,b,d,q):
    x,y = a
    u,v = b
    return (x*u+d*y*v)%q, (x*v+y*u)%q

def pw(a,k,d,q):
    z = (1,0)
    while k:
        if k & 1:
            z = mul(z,a,d,q)
        a = mul(a,a,d,q)
        k //= 2
    return z

s = isqrt(d)
m,Q,a = 0,1,s
x0,x,y0,y = 0,1,1,0
for j in range(150878):
    x0,x,y0,y = x,(a*x+x0)%N,y,(a*y+y0)%N
    m = Q*a-m
    Q,r = divmod(d-m*m,Q)
    assert r == 0 and Q > 0
    a = (s+m)//Q
    assert ((m,Q)==(s,1)) == (j==150877)
x,y = pw((x,y),3,d,N)
assert y%30 == 0 and D == 900*d
g = x,y//30

def row(k,c,e,q):
    y,w = pw(g,n+T*k,D,q)
    z = 2*y*w%q
    return (c*(500*z**4+180*z*z)+e)%q

for p in (67,263,5039,11383):
    assert p%4==3 and all(p%i for i in range(2,isqrt(p)+1))
for p,c,e,h in ((5039,1,40,229),(11383,2,85,1)):
    assert pw(g,4*T*h,D,p)==(1,0)
    assert all(row(k,c,e,p) for k in range(h))
    print("blocked",p,h,row(0,c,e,p))

assert row(0,2,49,11383)==0
assert 500*10**4+180*10**2+40 == 263*19080
assert 2*(500*23**4+180*23**2)+85 == 67*4179575
assert pw(g,4*T,D,263)!=(1,0)
assert [j for j in range(131) if row(j,1,40,263)==0]==[110,116]

for p,c,e,h,a,r,b in ((263,1,40,131,110,247,59),(67,2,85,1,0,4,43)):
    q = p*p
    assert pw(g,4*T*h,D,p)==(1,0)
    assert pw(g,4*T*h,D,q)!=(1,0)
    assert pw(g,4*T*h*p,D,q)==(1,0)
    assert row(a,c,e,q)==p*r
    assert row(a+h,c,e,q)==p*((r+b)%p)
    print("lift",p,h,a,r,b,(-r*pow(b,-1,p))%p)

A,M = 516905,2308351
assert M==263*131*67 and A%(263*131)==110 and A%67==0
for p,c,e,r in ((263,1,40,247),(67,2,85,4)):
    assert pw(g,4*T*M,D,p*p)==(1,0)
    assert [row(A+i*M,c,e,p*p) for i in range(4)]==[p*r]*4
print("joint",A,M,"residues",263*247,67*4)
