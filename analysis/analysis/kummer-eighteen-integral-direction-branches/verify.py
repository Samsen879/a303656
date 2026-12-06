from itertools import product
from math import gcd, isqrt

def norm(z):
    return sum(x*x for x in z)

def mul(z,w):
    a,b = z
    c,d = w
    return a*c-b*d,a*d+b*c

def bar(z):
    return z[0],-z[1]

def divide(z,w,exact=False):
    a,b = mul(z,bar(w))
    d = norm(w)
    if exact:
        assert a%d == b%d == 0
        return a//d,b//d
    return (2*a+d)//(2*d),(2*b+d)//(2*d)

def gg(z,w):
    while w != (0,0):
        a,b = mul(divide(z,w),w)
        z,w = w,(z[0]-a,z[1]-b)
    return z

def gate(a,b,c,u,v):
    assert c and gcd(u,v)==1
    W = u,v
    S,L,M = norm(W),a*u+b*v,b*u-a*v
    delta = L*L+c*c*S
    T = isqrt(delta)
    if T*T != delta:
        return None
    j = gcd(S,T+L)
    n,s = (T+L)//j,S//j
    assert c*c%n==0 and s%2 and n*(T-L)==c*c*s
    g = gg(W,(T+L,0))
    assert norm(g)==j
    R = divide(W,g,True)
    xy = divide((T,M),mul(g,bar(R)),True)
    assert norm(xy)==a*a+b*b+c*c
    return (n,s),xy

assert gate(12,21,1,63,-16)==((1,5),(-19,15))
assert gate(18,2,1,1,0) is None

P = 130649
assert all(P%d for d in range(2,isqrt(P)+1))
assert P==110**2+343**2+30**2==68**2+355**2 and P%120==89
ks = [gcd(-110-s*x,343-t*y)
      for x,y in ((-68,355),(355,-68))
      for s,t in product((-1,1),repeat=2)]
assert sorted(ks)==[1,2,2,2,3,5,5,6]

C,r = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert not r and C.bit_length()==832 and C%120==89
c = 2370
N = C-c*c
r = pow(2,(N-1)//4,N)
assert r*r%N==N-1
u,a = N,r
while a*a>N:
    u,a = a,u%a
b = isqrt(N-a*a)
assert a*a+b*b+c*c==C and a%2==1 and b%4==2

ds = [3**i*5**j*79**k
      for i in range(2) for j in range(3) for k in range(3)]
assert len(set(ds))==18 and all(468075%d==0 for d in ds)

u = -292057957668645845058795080141858590410212888460629099161548
v = 408749345434449214244378644782852221268069118721287149903331
assert gate(a,b,c,u,v) is None
print("18 exact integral branches; nonintegral square-gate control recovered")
