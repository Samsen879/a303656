from fractions import Fraction as F
from math import gcd

p,q,L,M = 199,6367,42333984,3168
B = (39480499,12484830)
labels = (671,2513,3855,5697)
extra = [(223,224,123,(31,81,143,193)),
         (331,332,201,(14,152,180,318)),
         (367,368,243,(62,122,246,306))]

def A(m):
    return tuple(z*pow(31,-1,m)%m for z in (7969,2520))

def mul(a,b,m):
    x,y = a
    u,v = b
    return (x*u+10*y*v)%m, (x*v+y*u)%m

def pw(a,n,m):
    if n<0: a,n = (a[0],-a[1]),-n
    o = (1,0)
    while n:
        if n&1: o = mul(o,a,m)
        a,n = mul(a,a,m),n//2
    return o

def zval(w,m):
    return (w[1]*pow(5,-1,m))**2%m

def Q(w,m):
    z = zval(w,m)
    return (100*z*z+36*z+5)%m

def point(j,n,m):
    return mul(pw(A(m),j,m),pw(B,n,m),m)

guards = [(47,48,2,11,18),(p,99,45,16,150),(q,6368,2296,1307,4783),
          (223,L,150,222,168),(331,L,139,171,275),(367,L,12,107,144)]
for s,t,u,v,bad in guards:
    assert pw(A(s*s),t,s*s)==(1,s*u) and pw(B,t,s*s)==(1,s*v)
    assert bad==-v*pow(u,-1,s)%s and (u+v)%s
assert -pow(549,-1,p)%p==170 and (17-37*549)%p==2
assert gcd(L,47*p*q*223*331*367)==1 and L==M*7*83*23
assert (45*(L//99)%p,16*(L//99)%p)==(17,37)

for k,s,want in [(0,140,(2,0)),(0,143,(1,1)),(26,36,(2,1))]:
    j,n = 3+L*(k+s),178+L*s
    vals = [Q(point(j,n,r**3),r**3) for r in (p,q)]
    assert tuple(next(i for i in range(3) if v%r**(i+1))
                 for r,v in zip((p,q),vals))==want

def density(a,b):
    m = p*p
    T,W = pw(A(m),b,m),mul(pw(A(m),a,m),B,m)
    u = (45*a+16)*(M//99)%p
    v = pow((549*a+1)*(M//32),-1,p)
    total, eligible, matches = F(0),0,0
    for n in range(M):
        j = a*n+b
        X,T = T,mul(T,W,m)
        if (j-n)%6==3 or (j+n)%12==6: continue
        w = F(1,48) if (38*j+n)%48 in (7,17,31,41) else F(1)
        h = 549*j+n
        label = next((r for r in labels if (r-h)%32==0),None)
        if (45*j+n)%99 in (16,41,58,83):
            w /= p+1
            if label is not None:
                eligible += 1
                x,y = X
                d = 2*x*y*(200*zval(X,p)+36)*pow(25,-1,p)%p
                assert Q(X,m)%p==0
                tp = -(Q(X,m)//p)*pow(u*d,-1,p)%p
                tq = ((label-h)//32)*v%p
                if tp==tq:
                    matches += 1
                    w /= q+1
        elif label is not None:
            w *= 1-F(q,p*(q+1))
        for ell,t,e,roots in extra:
            g = gcd(t,(e*a+1)*M)
            hits = sum((r-e*j-n)%g==0 for r in roots)
            w *= 1-F(hits*g*ell,t*(ell+1))
        total += w
    return 1-total/M,eligible,matches

assert density(1,-175) == (F(36868881645089,209829288345600),32,0)
assert density(1,-175+26*L) == (F(22122123670151,125897573007360),32,4)
print('slice 1', *density(1,-175))
print('slice 2', *density(1,-175+26*L))
