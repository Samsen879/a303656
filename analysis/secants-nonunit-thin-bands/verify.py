from fractions import Fraction as F
from math import gcd, isqrt, lcm

def fs(n,m,a,b):
    out = 0
    while True:
        q,a = divmod(a,m)
        out += q*n*(n-1)//2
        q,b = divmod(b,m)
        out += q*n
        z = a*n+b
        if z<m:
            return out
        n,b = divmod(z,m)
        a,m = m,a

def af(n,a,b):
    q = lcm(a.denominator,b.denominator)
    return fs(n,q,int(a*q),int(b*q))

def count(M,S,x,h,n,b0=0,v=1,sec=True):
    y = x+h*(n-1)
    assert 0<x<=y and 0<64*S<=x*x
    gap = gcd(2*x*h+h*h,2*h*h,M*(2*b0*v+v*v),2*M*v*v)
    if (x*x-M*b0*b0-S)%gap:
        return 0
    delta = F(S,x*x)
    q = (1024*y*y+S-1)//S
    P = 1<<(q-1).bit_length()
    a = isqrt(M*P*P)
    eps = F(y*y,P*S)
    if sec:
        eta = F((y-x)**2,4*x*y)
        large = lambda z: F(x+y-z,x*y)
        small = lambda z: large(z)/(1+eta)
        lo = 1/(1+eta)-2*eps
        hi = (1+delta)*(1+eta)+2*eps
    else:
        large = lambda z: F(1,x)
        small = lambda z: F(1,y)
        lo = F(x,y)-2*eps
        hi = (1+delta)*F(y,x)+2*eps
    assert lo>0 and delta*hi/2<1
    assert S*(hi-1)<gap and S*(1-lo+delta*hi*hi/4)<gap

    def low(z):
        return (F(P,a+1)*(z-F(S,2)*(1+delta)*large(z))-b0)/v

    def high(z):
        return (F(P,a)*(z-F(S,2)*small(z))-b0)/v

    L,U = low(x),high(x)
    return af(n,high(x+h)-U,U)-af(n,low(x+h)-L,L)

def grid(M,S,a,K,k0,dk,b0,db,ratio,sec):
    n,h,x = (K-k0)//dk+1,M*dk,M*k0+a
    blocks = total = 0
    while n:
        j = min(n,(int(ratio*x)-x)//h+1)
        total += count(M,S,x,h,j,b0,db,sec)
        x += j*h
        n -= j
        blocks += 1
    return blocks,total

C,r = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert r==0
M,S,K = C-2370**2,4*C,(1<<256)-1
assert gcd(S,8*M)==gcd(S,16*M)==4

for a in (-4740,4740):
    assert grid(M,S,a,K,1,2,1,2,F(29,10),False)==(167,0)
    assert grid(M,S,a,K,2,4,0,4,F(49,10),False)==(112,0)
    assert grid(M,S,a,K,1,2,1,2,F(9),True)==(81,0)
    assert grid(M,S,a,K,2,4,0,4,F(16),True)==(64,0)

s = (1<<128)+17
m,k,b = 4*(s*s+1),4*s*s,8*s**3+4*s
assert gcd(m,4)==4 and (m*k+2)**2-m*b*b==4
assert count(m,4,m*k+2,m,1,b%8,8)==1
assert count(m,4,m*k+2,m,1,(b+1)%8,8)==0
print("558 -> 290; zero native hits; nonunit controls pass")

