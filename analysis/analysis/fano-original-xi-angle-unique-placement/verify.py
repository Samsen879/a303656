from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt, prod

b,c,T = 3**46189,3**11305,3**34884
A,B = (b*b-c*c)//2,(b*b+c*c)//2
N1 = (185*(T*T+1)+306*T)//(26**2*17)
N2 = (185*(T*T+1)-306*T)//(8**2*17)
N = N1*N2
h,R = 185**2,(B//153)**2+(A//104)**2
V = isqrt(2*b**4+25)
J = isqrt(V*V-h*R)
lo,hi = (V-J+h-1)//h,(V+J)//h

ps = (353,1093,3557,2956614893)
P = prod(ps)
X,rem = divmod(185*(T*T-1),208)
assert rem == 0 and gcd(X,T) == 1 and N%2
assert X*X+T*T == 289*N
assert (T*c)**2*N < 256*X*X*lo
assert c*c*P*P*hi < 4096*N
assert 10**6*X*X > 999**2*(X*X+T*T) and c>32000
assert [d for d in range(1,128,4)
        if (h*d+R*pow(d,-1,128))%128==54] == [
            5,17,37,49,69,81,101,113]

U = sorted(prod(p for p,e in zip(ps,s) if e)
           for s in product((0,1),repeat=4))
ratios = []
for r in range(1,96,4):
    if gcd(r,96)>1:
        continue
    allowed = [u for u in U if r*u%3 == 1 and r*u%32 in (5,17)]
    ratios.extend(Fraction(y,x) for x,y in combinations(allowed,2))
assert min(ratios) == Fraction(385829,3557)
assert 3557*hi < 385829*lo

def mul(z,w):
    a,b=z;c,d=w
    return a*c-b*d,a*d+b*c
def norm(z):return z[0]**2+z[1]**2
def bar(z):return z[0],-z[1]
def div(z,w,exact=False):
    a,b=mul(z,bar(w));n=norm(w)
    if exact:
        assert a%n==b%n==0
        return a//n,b//n
    return (2*a+n)//(2*n),(2*b+n)//(2*n)
def gaussian_gcd(z,w):
    while w!=(0,0):
        a,b=mul(w,div(z,w))
        z,w=w,(z[0]-a,z[1]-b)
    return z
def primary(z):
    a,b=z
    x,=[(x,y) for x,y in ((a,b),(-b,a),(-a,-b),(b,-a)) if y%2==0 and (x+y)%4==1]
    return x
L1=div((13*(T+1),4*(T-1)),(104,-26),True)
L2=div((13*(T-1),4*(T+1)),(32,8),True)
S=mul(mul((15,-8),L1),bar(L2))
assert S==(X,-T)
def phase(D):
    u=gcd(P,D);v=P//u;e,r=divmod(N,v*D)
    assert not r
    Z=primary(gaussian_gcd(S,(e,0)))
    W=div(S,Z,True)
    assert norm(Z)==e and norm(W)==289*v*D
    assert tuple(x%4 for x in Z)==((1,0) if e%8==1 else (3,2))
    return Z,W
assert phase(N1)==phase(1093*N1)
assert phase(N)==((1,0),S) and N>hi
print("actual Gaussian phase, unique bounded allocation, and out-of-height control verified")
