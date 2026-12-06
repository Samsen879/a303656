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

def value(z,m):
    return (100*z*z+36*z+5)%m

def Q(j,n,m):
    y = mul(pw(A(m),j,m),pw(B,n,m),m)[1]
    return value((y*pow(5,-1,m))**2,m)

assert S%48==S%99==S%32==0 and gcd(S,p*q)==1
assert pw(A(p*p),99,p*p)==(1,45*p) and pw(B,99,p*p)==(1,16*p)
assert A(q)==pw(B,549,q) and pw(B,6368,q)==(1,0)
assert all(pw(B,6368//i,q)!=(1,0) for i in (2,p))
labels = (671,2513,3855,5697)
assert len({h%32 for h in labels})==4
assert all(value((pw(B,h,q)[1]*pow(5,-1,q))**2,q)==0 for h in labels)
assert value(523,q)==value(6353,q)==0 and pow(25*523,(q-1)//2,q)==q-1
assert (549*j0+n0)%6368==671
assert tuple(t%p for t in (45*(J//99),16*(S//99),549*J,S))==(101,197,160,112)
assert (101*112-197*160)%p==90
x,y = mul(pw(A(p),j0,p),pw(B,n0,p),p)
z = (y*pow(5,-1,p))**2%p
assert value(z,p)==0 and (200*z+36)*x*y%p

for ell,k,c,a,b in ((p,3,190,13,49),(q,2,2015,2822,3950)):
    m,d = ell**k,ell**(k-1)
    assert Q(j0,n0,m)==c*d
    for U,T in ((A(m),p*J),(B,p*S)):
        x,y = pw(U,T,m)
        assert x==1 and y%d==0
    assert Q(j0+p*J,n0,m)==(c+a)*d%m
    assert Q(j0,n0+p*S,m)==(c+b)*d%m

assert (13+49*150)%p==0 and (2822+3950*150)%q==3191
assert (2015+3191*3976)%q==0 and 3950*p%q==2909
assert (13+49*567897)%p==(2822+3950*567897)%q==0

def jac(x,m):
    x %= m
    s = 1
    while x:
        while x%2==0:
            x //= 2
            if m%8 in (3,5): s=-s
        x,m = m,x
        if x%4==m%4==3: s=-s
        x %= m
    return s if m==1 else 0

def F(j,n,m):
    x,y = mul(pw(G,j,5*m),pw(B,n,5*m),5*m)
    assert y%5==0
    b = y//5
    d = x*x-250*b*b
    u = x*b+145136801226917022041956472894336429954*d
    return (11*u*u+(200*b*b+36*d)*u-16*d*d)%m

mods = (128,3125,3,7,11,13,19,31,41,43,59,103,9438893953)
for m in mods:
    assert pw(B,S,5*m)==(1,0)
    C = pw(G,J,5*m)
    if m==31: assert mul(C,G,m)==tuple(t%m for t in G)
    else: assert C[1]==0 and gcd(C[0],m)==1
    if m in (128,3125): assert C==(1,0)
for m in (11,23,47):
    assert pw(A(m),J,m)==pw(B,S,m)==(1,0) and Q(j0,n0,m)

for r,c in ((0,None),(3976,4648),(3976+q,1472)):
    j,n = j0+p*J*r,n0+150*p*S*r
    assert Q(j,n,p**3)==190*p*p
    if c is not None: assert Q(j,n,q**3)==c*q*q
    f = [F(j,n,m) for m in mods]
    assert f[:2]==[36,1846] and all(jac(x,m)==1 for x,m in zip(f[2:],mods[2:]))
print('Literal anchor, both even-even controls, and native kernel-direction failure verified.')
