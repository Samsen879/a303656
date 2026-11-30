from functools import cache
from math import gcd, isqrt, prod

C = (20748,45220,13260,184756,15708,20020,12540)
P = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)
M,N = 46189,11305
b,a = 3**M,3**(2*N)
A,B = (b*b-a)//2,(b*b+a)//2
H = 25+b**4

@cache
def phi(g,d):
    x = 3**(g*d)-1
    for e in range(1,d):
        if d%e == 0:
            x,r = divmod(x,phi(g,e))
            assert r == 0
    return x

def odd(x):
    return x//(x&-x)

def vp(x,p):
    e = 0
    while x%p == 0:
        x //= p
        e += 1
    return e

def good(U,p):
    i = P.index(p)+1
    r = [(U*U-pow(3,c,p*p))%(p*p) for c in C]
    return all(r) and all((x%p==0)==bool((i&j).bit_count()%2)
                         for j,x in enumerate(r,1))

us = (1,3,6,17,18,34,36,153,204,216,408,459,612,1224,3672)
raw = 2*prod(odd(phi(19,d)) for d in us)
assert raw%7 == 0
u = raw//7
v = 97*3**951*prod(odd(phi(1,d)) for d in
                   (432,816,912,2448,5168,139536))
assert A%u==B%v==0 and 10000*u>1428*b and 100*(A//u)>349*b
s,t = A//u,B//v
x,y = 3*s+2*t-13*(3*u+2*v),-2*s+3*t-13*(-2*u+3*v)
assert x%26==y%26==0
x,y = x//26,y//26
U = b*b+2*(x*x+y*y)
assert H<25+U*U<=2*H and (U%3,U%64,U%2**32)==(2,27,174009051)
for j,((r,k),(z,w)) in ((4,((x,y),(x+3*u+2*v,y-2*u+3*v))),
                        (2,((x+3*u,y-2*u),(x+2*v,y+3*v)))):
    assert 4*((r*z-k*w)**2+(r*w+k*z)**2)==U*U-3**C[j-1]
assert tuple(p for p in P if good(U,p))==P[:5]
assert all((U*U-pow(3,c,p))%p for p in I for c in C)
for i,p in enumerate(P,1):
    assert all(p%q for q in range(2,isqrt(p)+1)) and B%p
    assert any((i&j).bit_count()%2 and pow(3,c,p)==1
               for j,c in enumerate(C,1))

def sqrt(a,p):
    a %= p
    if a == 0:
        return 0
    if pow(a,(p-1)//2,p)!=1:
        return None
    k = vp(p-1,2)
    q = (p-1)>>k
    z = next(z for z in range(2,p) if pow(z,(p-1)//2,p)==p-1)
    c,r,t = pow(z,q,p),pow(a,(q+1)//2,p),pow(a,q,p)
    while t!=1:
        i = next(i for i in range(1,k) if pow(t,1<<i,p)==1)
        d = pow(c,1<<(k-i-1),p)
        r,c = r*d%p,d*d%p
        t,k = t*c%p,i
    assert r*r%p==a
    return r

def squares(D,p):
    X = (s*s+D*D*u*u)%p
    if D%p==0:
        return {-B*B*pow(s*s,-1,p)%p} if s%p else set()
    W = set()
    for e in (1,-1):
        T = (2*D*e-X)%p
        r = sqrt(T*T-4*D*D*B*B,p)
        if r is not None:
            for z in (r,-r):
                w = (T+z)*pow(2*D*D,-1,p)%p
                if w and pow(w,(p-1)//2,p)==1:
                    W.add(w)
    return W

Ds = sorted({x*x+y*y for x in range(10) for y in range(10)
             if gcd(x,y)==1 and 7<=x*x+y*y<=89 and (x*x+y*y)%2})
assert [D for D in Ds if all(squares(D,p) for p in P[:5])
        and any(squares(D,p) for p in P[5:])]==[41,61]
for p,want in ((956353,(646370,710082,31499)),
               (5301533,(1008922,3309805,2207033))):
    X = (s*s+169*u*u)%p
    vals = (X,X*(X-52)%p,X*(X+52)%p)
    assert vals==want and B%p==p-1
    assert all(pow(r,(p-1)//2,p)==p-1 for r in vals[1:])

K = prod(P[5:])
S = [(0,0,0,0,1)]
for d in range(16,139537,16):
    if 139536%d:
        continue
    F = phi(1,d)
    k = sum(gcd(j,d)==1 for j in range(1,d+1))
    e,f,g = vp(F,2),vp(F,17),vp(F,97)
    R = F//(2**e*17**f*97**g)
    S += [(m+k,i+e,j+f,l+g,z*R%K) for m,i,j,l,z in S]
assert len(S)==65536 and S[-1][1:4]==(1,2,1)

@cache
def options(e,f,g):
    menu = []
    for i in range(3):
        for j in range(2):
            m = 17**i*97**j
            for delta in range(-12,11):
                rn = 3**max(delta,0)*m
                rd = 2**e*3**max(-delta,0)*17**f*97**g
                if 4000*rn>99*rd and 297*rn<200*rd:
                    menu.append((delta,m*m))
    return menu

period = {p:next(j for j in range(1,40) if pow(9,j,p)==1)
          for p in P[5:]}
assert tuple(period.values())==(34,38)

def phases(D,p):
    tab = {}
    for w in squares(D,p):
        for h in range(period[p]):
            z = w*pow(pow(9,h,p),-1,p)%p
            tab[z] = tab.get(z,0)|(1<<h)
    return tab

for D in (41,61):
    p,q = P[5:]
    L,R = phases(D,p),phases(D,q)
    counts = [0]*5
    for k,e,f,g,z in S:
        zz = z*z%K
        for delta,m in options(e,f,g):
            h = M+delta-k
            if not 0<=h<=2*N:
                continue
            t = zz*m
            x,y = L.get(t%p,0),R.get(t%q,0)
            counts[0] += 1
            counts[1] += bool(x)
            counts[2] += bool(y)
            counts[3] += (x>>(h%period[p]))&1
            counts[4] += (y>>(h%period[q]))&1
    assert counts==[140978,48 if D==41 else 9,0,0,0]
    print(D,counts)

p = 956353
ds = (48,272,304,912,2448,2736,5168,7344,15504,46512)
base = prod(odd(phi(1,d)) for d in ds)//(17*97)
assert base*base%p==462045 and phases(41,p)[462045]==1<<13
for h,ok in ((20945,False),(20957,True)):
    v = base*3**h
    assert B%v==0 and (v*v%p in squares(41,p))==ok
assert 3*base*3**20957>2*b
print("PASS",U%2**32)
