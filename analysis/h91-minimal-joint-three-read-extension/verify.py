from math import gcd

p,q = 199,6367
S = 157081129293072600000
J = 13*S
j0,n0 = 136817663614266234600099,10995679050515117110960
G,B = (7969,2520),(39480499,12484830)

def A(m):
    return tuple(t*pow(31,-1,m)%m for t in G)

def mul(a,b,m):
    x,y = a
    u,v = b
    return (x*u+10*y*v)%m, (x*v+y*u)%m

def pw(a,k,m):
    o = (1,0)
    while k:
        if k&1: o = mul(o,a,m)
        a,k = mul(a,a,m),k//2
    return o

def poly(z,m):
    return (100*z*z+36*z+5)%m

def Q(r,s,m):
    y = mul(pw(A(m),j0+J*r,m),pw(B,n0+S*s,m),m)[1]
    return poly((y*pow(5,-1,m))**2,m)

def pair(r,s):
    return (101*r+197*s)%p, (160*r+112*s)%p

def label(r,s):
    return (549*(j0+J*r)+n0+S*s)%6368

assert gcd(S,p*q)==1 and S%32==S%48==S%99==0
assert pw(A(p*p),99,p*p)==(1,45*p) and pw(B,99,p*p)==(1,16*p)
x,y = mul(pw(A(p),j0,p),pw(B,n0,p),p)
z = (y*pow(5,-1,p))**2%p
assert (200*z+36)*2*x*y*pow(25,-1,p)%p==75
assert tuple(x%p for x in (45*J//99,16*S//99,549*J,S))==(101,197,160,112)
assert (101*112-197*160)%p==90
assert A(q)==pw(B,549,q) and pw(B,6368,q)==(1,0)
assert all(pw(B,6368//i,q)!=(1,0) for i in (2,p))
roots = (671,2513,3855,5697)
assert len({r%32 for r in roots})==4
assert all(poly((pw(B,h,q)[1]*pow(5,-1,q))**2,q)==0 for h in roots)
assert poly(523,q)==poly(6353,q)==0 and pow(25*523,(q-1)//2,q)==q-1
assert label(0,0)==671
assert pw(A(q*q),p*q*J,q*q)==pw(B,p*q*S,q*q)==(1,0)

for ell,h,b,a,c in ((p,3,190,13,49),(q,2,2015,2822,3950)):
    m,d = ell**h,ell**(h-1)
    assert Q(0,0,m)==b*d
    for R,T in ((A(m),p*J),(B,p*S)):
        x,y = pw(R,T,m)
        assert x==1 and y%d==0
    assert Q(p,0,m)==(b+a)*d%m and Q(0,p,m)==(b+c)*d%m
assert (13+49*150)%p==0 and (2822+3950*150)%q==3191

for m in (128,3125,3,7,11,13,19,31,41,43,59,103,9438893953):
    assert pw(B,S,5*m)==(1,0)
    C = pw(G,J,5*m)
    if m==31: assert mul(C,G,m)==tuple(x%m for x in G)
    else: assert C[1]==0 and gcd(C[0],m)==1
    if m in (128,3125): assert C==(1,0)
for m in (11,23,47):
    assert pw(A(m),J,m)==pw(B,S,m)==(1,0) and Q(0,0,m)

assert -2015*pow(3191,-1,q)%q==3976
k = 3976*p
for r,s,a,c in ((k,150*k,0,4648),(k+127*q,150*k+46*q,1,1251)):
    assert (s-150*r)%q==0 and pair(r,s)==(a,0)
    assert label(r,s)==671 and Q(r,s,q**3)==c*q*q
    assert Q(r,s,p**3)==(190*p*p if a==0 else 6232282)
r,s = k+84*q,150*k+63*q
assert pair(r,s)==(0,1) and label(r,s)==2463 and Q(r,s,q)==4126
print('Native three-read reachable/lost-label controls and retained old panel verified.')
