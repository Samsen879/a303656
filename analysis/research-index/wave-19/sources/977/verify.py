from math import gcd, isqrt

Q = 103*131*151
P, p = 127*Q, 19427
G = 72*P**2
C,U,W = 20186395111860173428050,696150,156026934144900
K = C-U*(P+1)//2
labels = ((C,C),(K+U,U),(K,U+W))
z0 = (7359532787444057600,1018721500)
v0 = (34067174218295160770//2,70239850202420745448//2)

def diff(m):
    mod=G*m
    h=[(pow(3,a,mod)+pow(5,b,mod))%mod for a,b in labels]
    out=[]
    for x in h[1:]:
        q,r=divmod((h[0]-x)%mod,G)
        assert r==0
        out.append(q)
    return tuple(out)

def N(z):
    return sum(x*x for x in z)

def mul(z,w):
    x,y=z
    a,b=w
    return x*a-y*b,x*b+y*a

def add(z,w):
    return tuple(x+y for x,y in zip(z,w))

def sc(c,z):
    return tuple(c*x for x in z)

def div(z,w):
    a,b=w
    ans=mul(z,(a,-b))
    den=N(w)
    return tuple(x//den for x in ans) if all(x%den==0 for x in ans) else None

def coupled(D,E,v,r,s,m):
    F=(m*s*D//2,m*m*E-m*r*D//2)
    A=(-2*m*s,2*m*r-r*r-s*s)
    w=div(mul((r,s),v),(m,0))
    bar=(v[0],-v[1])
    z=div(add(F,sc(N(v),A)),sc(2*m*s,bar))
    return z,w,div(F,bar)

assert max(max(pair) for pair in labels[1:])<=C-8
assert diff(64)==(4,57) and diff(9)==(0,0) and diff(127)==(0,70)
D,E=diff(Q)
kappa=4*E*pow(D,-1,Q)%Q
assert kappa==78706 and pow(kappa,65,131)==130

first=None
for m in range(1,120,2):
    if gcd(m,Q)!=1: continue
    for n in range(kappa*m*m%Q,144*m*m,Q):
        if n%4!=1: continue
        for r in range(isqrt(n)+1):
            s=isqrt(n-r*r)
            if r*r+s*s==n and s and gcd(gcd(m,r),s)==1:
                first=(m,r,s)
                break
        if first: break
    if first: break
assert first==(119,19,272)

assert p%4==3 and all(p%j for j in range(2,isqrt(p)+1))
marks=(64,27,103,127,131,151)
assert tuple(N(z0)%k for k in marks)==(16,2,0,73,0,0)
assert all(x%9==0 for x in add(z0,v0))
assert all(x%p**2==0 for x in add(z0,sc(2,v0)))
Dp,Ep=diff(p**2)
nv=N(v0)%p**2
assert (Dp,Ep,nv)==(186188897,135576510,47804858)
assert (Dp+4*nv)%p**2==0 and nv%p
kp=(Ep-Dp)*pow(nv,-1,p)%p
assert kp==17629 and N(v0)%127
hits=[]
for m in range(1,6001,2):
    if gcd(m,3*Q*p*127)!=1:continue
    inv=pow(4*m,-1,p)
    for n in range(kappa*m*m%Q,144*m*m,Q):
        if n%4!=1:continue
        a=(n+(4-kp)*m*m)*inv%p
        lim=isqrt(n-1)
        for r in range(-lim+(a+lim)%p,lim+1,p):
            b=isqrt(n-r*r)
            if not b or r*r+b*b!=n or gcd(gcd(m,r),b)!=1:continue
            if ((r-m)**2+b*b-m*m)%9:continue
            for s in (-b,b):
                Y=add(sc(m,z0),mul((r,s),v0))
                if (N(Y)-16*m*m)%127==0:
                    hits.append((m,r,s))
                    assert (N(Y)-9*m*m)%16
assert hits==[(5185,10010,39861)]

def gate(m,r,s):
    e=(m*m*(Ep-Dp)-nv*((r-2*m)**2+s*s))%p**2
    assert e%p==0 and m*s*nv%p
    return (e//p)*pow(2*m*s*nv,-1,p)%p

assert gate(1,309273781,2)==0
assert gate(1,309293208,2)!=0
assert gate(*hits[0])==16286

shifts=tuple(3**a+5**b for a,b in ((4,3),(0,0),(2,1)))
H,h1,h2=shifts
D,E=H-h1,H-h2
z,w,f=coupled(D,E,(1,4),30,-18,17)
assert z==(2,8) and w==(6,6) and f is not None
assert [H+N(z),h1+N(add(z,(2,8))),h2+N(add(z,w))]==[274]*3
z,w,f=coupled(D,E,(-20,-12),30,-18,17)
assert f is not None and w is not None and z is None
print('PASS',kappa,first,hits,gate(1,309293208,2))
