from math import gcd, prod, isqrt

p = 67763063787851521
r = (29, 137, 293, 1187)
t, s = (5, 11, *r), (11, 43, *r)
qs = (2, 3, 5, 11, 43, *r)
assert all(all(q % i for i in range(2, isqrt(q)+1)) for q in qs)
assert p-1 == 256*81*55*43*prod(r) and pow(14,p-1,p) == 1
assert all(pow(14,(p-1)//q,p) != 1 for q in qs)
M = p*p

def D(n,u):
    x,y = 2,u
    for b in bin(n)[2:]:
        z = (x*y-u) % M
        x,y = (z,(y*y-2)%M) if b == '1' else ((x*x-2)%M,z)
    return x

def F(x): return (x+356)*x+49284
def tr(x):
    v = (x+pow(x,-1,p)) % p
    assert F(v) % p == 0
    v = (v-p*(F(v)//p)*pow(2*v+356,-1,p)) % M
    assert F(v) % M == 0
    return v

roots = [tr(x) for x in (25041164466548384,51647144227538272)]
def U(n): return D(1728*n,38)-1
def rows(n):
    x,y = [D(3*n,v) for v in roots]
    f = lambda u: (((u-1)*u-4)*u+4)*u+1
    return f(x)*f(y)%M, (x+1)*(y+1)%M

def read(ts,ss):
    m,n = prod(ts),prod(ss)
    G = gcd(M,U(m),*rows(n))
    W = prod(U(m//q) for q in ts)*prod(prod(rows(n//q)) for q in ss)
    return G,G//gcd(G,W)

assert read(t,s) == (p,p)
assert read((*t,13),s) == read(t,(*s,13)) == (p,1)

# Independently construct the three trace polynomials from cyclotomic division.
from functools import cache
def pdiv(a,b):
    a=a[:]; q=[0]*(len(a)-len(b)+1)
    for i in range(len(q)-1,-1,-1):
        q[i]=a[i+len(b)-1]
        for j,c in enumerate(b):
            a[i+j]-=q[i]*c
    assert not any(a)
    return q
@cache
def cyclo(n):
    f=[-1]+[0]*(n-1)+[1]
    for j in range(1,n):
        if n%j==0:
            f=pdiv(f,cyclo(j))
    return f
def padd(a,b,z=1):
    c=[0]*max(len(a),len(b))
    for i,x in enumerate(a): c[i]+=x
    for i,x in enumerate(b): c[i]+=z*x
    return c
def psi(n):
    f=cyclo(n); d=len(f)//2
    assert f==f[::-1]
    P=[f[d]]
    x,y=[2],[0,1]
    for i in range(1,d+1):
        P=padd(P,[f[d+i]*t for t in y])
        x,y=y,padd([0]+y,x,-1)
    assert len(P)==d+1 and P[-1]==1
    return P
assert psi(15)==[1,4,-4,-1,1]
assert [len(psi(n))-1 for n in (15,75,33)]==[4,20,10]
assert 15*600836544==1728*5215595 and gcd(5215595,6)==1
print("true small trace polynomial degrees, coprime physical exponent ratio and honest-depth control pass")
