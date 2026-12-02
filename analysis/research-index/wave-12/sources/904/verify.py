from fractions import Fraction as F
from math import isqrt

H,h1,h2 = 3**12+5**16,3**12+5**4,3**9+25
d,T = (H-h1)//2,(h1-h2)//2
r,nu = 12,8
g = 5**nu
p,M = r*g,g//625
R = isqrt(H//2)+1
cap = (p+3*R)//(32*625)
assert d%625==0 and d%3125 and T%25==4 and T%125!=4
phases = [s for s in range(125) if (T-1+3*s*s)%125==0]
assert phases==[32,93] and cap==275

def lift(s):
    A = 1+s*s
    target = (2*r*(T-A)*s*pow(A//25,-1,25)%25)*5**(nu-6)
    z,j = 0,1
    while j<M:
        j = 5 if j==1 else min(j*j,M)
        z = (z-(d//625+(T-A)*z+625*A*z*z-target)
             *pow(T-A+1250*A*z,-1,j))%j
    return z

def floors(n,m,a,b):
    ans = 0
    while True:
        q,a = divmod(a,m)
        r,b = divmod(b,m)
        ans += q*n*(n-1)//2+r*n
        y = a*n+b
        if y<m:
            return ans
        n,b = divmod(y,m)
        m,a = a,m

def hits(n,m,a,b,lo,hi):
    def prefix(t):
        return floors(t,m,-a,hi-b)-floors(t,m,-a,lo-1-b)
    def split(i,j,x,y):
        if x==y:
            return
        if j==i+1:
            yield i
        else:
            k = (i+j)//2
            z = prefix(k)
            yield from split(i,k,x,z)
            yield from split(k,j,z,y)
    if n:
        yield from split(0,n,0,prefix(n))

def crt(a,m,b,h):
    return a+m*((b-a)*pow(m,-1,h)%h)

def verify(s,k):
    A = 1+s*s
    if (T-A)%2 or A%25 or A%125==0:
        return
    c = (T-A)//2
    f = d+T*k+A*k*(k-1)
    E,rem = divmod(f,2*r*(g//25))
    if rem or E%5==0 or (A//25*E-2*c*s)%25:
        return
    V = F(E,25)-p//2
    Y = p+V-k*s
    X = c-s*Y
    w = X+k
    N = w*w+V*V
    if not 0<N<=F(H,2):
        return
    assert N.denominator==1
    if tuple(int(N)%m for m in (64,27,103,127,131,151)) != (
        9,5,36,105,1,46
    ):
        return
    n = int(H+2*N)
    sig = 1 if s%5==2 else -1
    for h,(x,y) in zip((H,h1,h2),((w,V),(X,Y),(X+1,Y+s))):
        u,v = (-7*x-24*sig*y)/25,(24*sig*x-7*y)/25
        assert u.denominator==v.denominator==1
        assert 2*(u*u+v*v)==n-h
    return n

assert [(lift(s+125)-lift(s))%M for s in phases]==[0,125]
for low,high,want in (
    (-12000,-32,{(-32,-142500):302288487620}),
    (32,12000,{}),
):
    brute = {}
    for s in range(low,high+1):
        if s%125 in phases:
            for z in range(-cap,cap+1):
                n = verify(s,625*z)
                if n:
                    brute[s,625*z] = n

    found,checked = {},0
    for s0 in phases:
        base = lift(s0)
        step = lift(s0+125)-base
        for u in range(24):
            seed = crt(s0,125,u,24)
            first = seed+3000*((low-seed+2999)//3000)
            count = max(0,(high-first)//3000+1)
            if not count or (T-1-u*u)%2:
                continue
            for k0 in range(24):  # residue of kappa, paired with u
                k = 625*k0
                if (d+T*k+(1+u*u)*k*(k-1))%24:
                    continue
                b = crt((base+step*((first-s0)//125))%M,M,k0,24)
                a = crt(step*24%M,M,0,24)
                for i in hits(count,24*M,a,b,-cap,cap):
                    s = first+3000*i
                    z = -cap+(a*i+b+cap)%(24*M)
                    assert z<=cap and z%M==lift(s)
                    checked += 1
                    n = verify(s,625*z)
                    if n:
                        found[s,625*z] = n
    assert checked==19 and found==brute==want
    print(low,high,checked,found)
