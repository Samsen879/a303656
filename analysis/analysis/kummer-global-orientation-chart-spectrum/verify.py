from collections import Counter
from math import gcd, isqrt

c = 2370
M = c*c//2
assert M == 2808450

def norm(z):
    return z[0]**2 + z[1]**2

def bar(z):
    return z[0], -z[1]

def mul(z,w):
    x,y = z
    u,v = w
    return x*u-y*v, x*v+y*u

def red(z):
    return tuple(x%M for x in z)

def units(z):
    x,y = z
    return (x,y),(-y,x),(-x,-y),(y,-x)

def unit_class(z):
    return min(red(u) for u in units(z))

def normal(z,V):
    w, = [u for u in units(z)+units(bar(z))
          if all((x-y)%6==0 for x,y in zip(u,V))]
    return w

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def gp(z,e):
    w = (1,0)
    while e:
        if e&1:
            w = red(mul(w,z))
        z = red(mul(z,z))
        e //= 2
    return w

def spectrum(V,fac,primitive=False):
    N = norm(V)+c*c
    assert gcd(N,c)==1 and N%120==89 and isqrt(N)**2!=N
    P,h,split = 1,1,[]
    for p,e,pi in fac:
        assert prime(p) and e>=1
        P *= p**e
        if p%4==3:
            if e%2 or primitive:
                return Counter()
            h = h*pow(p,e//2,M)%M
        else:
            assert norm(pi)==p
            split.append((e,pi))
    assert P==N
    states = Counter({(h,0):1})
    for e,pi in split:
        new = Counter()
        for j in ((0,e) if primitive else range(e+1)):
            z = mul(gp(pi,j),gp(bar(pi),e-j))
            for w,n in states.items():
                new[unit_class(mul(w,z))] += n
        states = new
    out = Counter()
    for w,n in states.items():
        x,y = normal(w,V)
        k = gcd(M,V[0]-x,V[1]-y)
        assert k%6==0
        out[k] += n
    assert all(n%2==0 for n in out.values())
    return Counter({k:n//2 for k,n in out.items()})

def gaussian_gcd(z,w):
    while w!=(0,0):
        n = norm(w)
        x,y = mul(z,bar(w))
        a,b = mul(((2*x+n)//(2*n),(2*y+n)//(2*n)),w)
        z,w = w,(z[0]-a,z[1]-b)
    return z

V = (1298,229415)
fac = [(17,1,(4,1)),(3096384937,1,(13811,53904))]
assert norm(V)+c*c==52638543929
assert spectrum(V,fac)==spectrum(V,fac,True)=={6:1,30:1}
x,y = (1340,229427),(109148,-201805)
assert norm(x)==norm(y)==52638543929
assert [gcd(V[0]-w[0],V[1]-w[1]) for w in (x,y)]==[6,30]
assert norm(gaussian_gcd(x,y))==17

V = (-464822,635)
fac = [(7,2,None),(4409500241,1,(-66404,95))]
assert norm(V)+c*c==216065511809==norm((-464828,665))
assert spectrum(V,fac)=={6:1} and not spectrum(V,fac,True)

C,r = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert not r and C.bit_length()==832 and isqrt(C)**2!=C
N = C-c*c
z = pow(2,(N-1)//4,N)
assert z*z%N==N-1
u,a = N,z
while a*a>N:
    u,a = a,u%a
b = isqrt(N-a*a)
assert a*a+b*b+c*c==C and gcd(C,c)==1
assert red((a,b))==(2311637,219980)
assert sum(x*y*z for x in (2,1) for y in (15,4,1)
           for z in (6241,78,1))==379200
print("Two branches and factor extraction checked; ordinary-only control checked.")
