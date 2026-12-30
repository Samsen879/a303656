"""Here: python3 -I -B -S code/raygauss.py | cmp - code/receipts/raygauss.txt"""
from pathlib import Path
from functools import lru_cache
from math import gcd,lcm
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from orbitmatch import div,ram,units,orbits
from moments import fk

def quo(a,b):
    t=list(a)
    v=[0]*(len(a)-len(b)+1)
    for i in reversed(range(len(v))):
        r=t[i+len(b)-1]
        v[i]=r
        if r:
            for j,y in enumerate(b):
                t[i+j]-=r*y
    return tuple(v),tuple(t[:len(b)-1])
@lru_cache(None)
def cycl(n):
    f=(-1,)+(0,)*(n-1)+(1,)
    for d in div(n):
        if d==n:break
        f,r=quo(f,cycl(d))
        assert not any(r)
    assert f[-1]==1 and len(f)==len(units(n))+1
    return f
def modulo(v):
    return quo(v,cycl(len(v)))[1]
def norm2(h):
    n=len(h)
    r=[0]*n
    nz=[(i,a) for i,a in enumerate(h) if a]
    for i,a in nz:
        for j,b in nz:
            r[(i-j)%n]+=a*b
    return r

# O=Z[zeta3].  The trace of (a+b*zeta3)/(1+2*zeta3) is b.
def mul(x,y,n):
    a,b=x;c,d=y
    return (a*c-b*d)%n,(b*c+a*d-b*d)%n
def power(x,b,n):
    if b==0:return (1,0)
    z=power(mul(x,x,n),b//2,n)
    return mul(z,x,n) if b%2 else z
def nm(x):
    a,b=x;return a*a-a*b+b*b
def lm(a,mod):
    r=1
    for i in range(1,mod+1):
        r=r*a%mod
        if r==1:return i
    raise ArithmeticError
def finite(p,k):
    n=p**k
    ring=[(a,b) for a in range(n) for b in range(n)]
    U=[x for x in ring if nm(x)%p]
    if k==2:
        assert p%3==2
        A=p
        chi={}
        for x in U:
            a,b=power(x,p*p-1,n)
            assert a%p==1 and b%p==0
            chi[x]=b//p
    elif p%3==2:
        h=next(x for x in U if all(power(x,(p*p-1)//q,p)!=(1,0) for q in fk.factorize(p*p-1)))
        A=(p*p-1)//6
        chi={power(h,i,p):i%A for i in range(p*p-1)}
    else:
        A=p-1
        h=next(a for a in range(2,p) if lm(a,p)==p-1)
        e={pow(h,i,p):i for i in range(p-1)}
        chi={x:e[nm(x)%p] for x in U}
    assert len(chi)==len(U) and max(chi.values())==A-1
    assert all(not chi[x] for x in [(1,0),(0,1),(n-1,n-1),(n-1,0),(0,n-1),(1,1)])
    M=lcm(n,A)
    rows=U[::max(1,len(U)//19)]
    for x in U:
        for y in rows:assert chi[mul(x,y,n)]==(chi[x]+chi[y])%A
    def gauss(y,shift):
        v=[0]*M
        for x in U:
            b=mul(x,y,n)[1]
            v[((chi[x]+shift)*(M//A)+b*(M//n))%M]+=1
        return v
    hist=gauss((1,0),0)
    vv=norm2(hist)
    vv[0]-=n*n
    assert not any(modulo(vv))
    for y in rows:
        assert hist==gauss(y,chi[y])
    zero=0
    for y in ring:
        if y not in chi:
            assert not any(modulo(gauss(y,0)))
            zero+=1
    print("f",n,"units",len(U),"phases",len(rows),"nonunits",zero,"norm",n*n,"PASS")

def realpart():
    checks=mixed=0
    for t in [3,5,7,9,15,21,25]:
        # Character of order four modulo 5, pulled back to 4m,
        # m=lcm(t,5).  Do not use a floating root of unity.
        V=lcm(4,t)
        for p in fk.primes_upto(550):
            if p<=5 or (p-1)%t:continue
            twist={1:0,2:1,4:2,3:3}[p%5]
            for i,j,r,a,b in orbits(t):
                if r!=t:continue
                x=pow(3,a,p)*pow(5,b,p)%p
                u=(p-1)//fk.order(x,p)
                v=[0]*V
                for k in units(t):
                    y=(2*k*u*(V//t)+twist*(V//4))%V
                    v[y]+=1;v[-y%V]+=1
                v[0]-=2*ram(t,u%t)*(1,0,-1,0)[twist]
                assert not any(modulo(v))
                assert ram(t,u%t)==sum((d*mob)for d,mob in goods(x,p,t))
                checks+=1;mixed+=int(a*b!=0)
    print("paired twists",checks,"mixed",mixed,"PASS")
def goods(x,p,t):
    from orbitmatch import mu
    return [(d,mu(t//d))for d in div(t)if pow(x,(p-1)//d,p)==1]

if __name__=='__main__':
    for p,k in [(5,1),(7,1),(11,1),(13,1),(5,2),(11,2)]:finite(p,k)
    realpart()
