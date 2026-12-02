from math import isqrt

p,q,l,h = 199,6367,1523,761
S = 157081129293072600000
J = 13*S
j0,n0 = 136817663614266234600099,10995679050515117110960
j,n = j0+p*J*3976,n0+p*S*150*3976
D = p*p*q*q*S
G,B = (7969,2520),(39480499,12484830)
assert G[0]**2-10*G[1]**2==31**2 and B[0]**2-10*B[1]**2==1

def A(m):
    return tuple(t*pow(31,-1,m)%m for t in G)

def mul(a,b,m):
    x,y = a
    u,v = b
    return (x*u+10*y*v)%m, (x*v+y*u)%m

def pw(a,k,m):
    w = (1,0)
    while k:
        if k&1: w = mul(w,a,m)
        a,k = mul(a,a,m),k//2
    return w

def f(z,m):
    return (100*z*z+36*z+5)%m

def Q(k,m):
    y = mul(pw(A(m),j,m),pw(B,n+D*k,m),m)[1]
    return f((y*pow(5,-1,m))**2,m)

def marked(m):
    a,y = mul(pw(G,j,5*m),pw(B,n,5*m),5*m)
    assert y%5==0
    b = y//5
    d = a*a-250*b*b
    u = a*b+145136801226917022041956472894336429954*d
    return (11*u*u+(200*b*b+36*d)*u-16*d*d)%m

mods = (128,3125,3,7,11,13,19,31,41,43,59,103,9438893953)
assert all(m%l and pw(B,S,5*m)==(1,0) for m in mods)
assert tuple(marked(m) for m in mods)==(
    36,1846,1,2,9,12,6,4,25,36,35,1,4805622625)
for m,v in ((p**3,190*p*p),(q**3,4648*q*q)):
    assert pw(B,D,m)==(1,0) and Q(0,m)==v
for m in (11,23,47,223):
    assert pw(B,D,m)==(1,0) and Q(0,m)
assert (123*j+n)%224==161
for m,e,z,zbad,bad,labels in (
    (331,201,104,81,1+250*81,(14,152,180,318)),
    (367,243,129,267,25*267,(62,122,246,306)),
):
    assert A(m)==pw(B,e,m) and pw(B,(m+1)//2,m)==(m-1,0)
    assert f(z,m)==f(zbad,m)==0 and pow(bad,(m-1)//2,m)==m-1
    roots = {pw(B,i,m) for i in labels}
    assert len(roots)==4 and all(i%2==0 for i in labels)
    assert all(f((y*pow(5,-1,m))**2,m)==0 for x,y in roots)
    assert (e*j+n)%2 and D%2==0

assert 2*h==l-1
assert all(all(t%i for i in range(2,isqrt(t)+1)) for t in (l,h))
assert l%4==3 and pow(11,h,l)==l-1
theta = 1034
assert theta*theta%l==10
def ev(w):
    return (w[0]+theta*w[1])%l

C = ev(mul(pw(A(l),j,l),pw(B,n,l),l))
T = ev(pw(B,D,l))
assert (C,T)==(1337,585) and pow(C,h,l)==l-1
assert T!=1 and pow(T,h,l)==1
assert f(606,l)==f(1404,l)==0 and pow(25*1404,h,l)==l-1
assert 365**2%l==(1+250*606)%l and 67**2%l==25*606%l
roots = {ev((e*365,g*67)) for e in (1,-1) for g in (1,-1)}
assert {v for v in roots if pow(v,h,l)==l-1}=={1145,1108}
assert [C*pow(T,k,l)%l for k in (426,522)]==[1145,1108]

assert pw(B,h*D,l*l)==(1,539*l)
for k,c,v,u in ((426,1289,986,442),(522,824,537,1218)):
    assert Q(k,l*l)==c*l
    assert (Q(k+h,l*l)-Q(k,l*l))%(l*l)==v*l
    assert (c+v*u)%l==0
assert Q(426+h*442,l**3)==1487*l*l
assert Q(522+h*1218,l**3)==952*l*l
assert h*l==1159003 and 2*(l-1)==3044
print('Native split-prime subgroup, two roots, exact lift controls and retained panel verified.')
