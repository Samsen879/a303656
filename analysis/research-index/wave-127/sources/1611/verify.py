from fractions import Fraction as Q
from hashlib import sha256
from math import gcd, isqrt, lcm
from pathlib import Path
from runpy import run_path

orbit = Path(__file__).with_name("frozen_orbit.py")
assert sha256(orbit.read_bytes()).hexdigest() == (
    "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"
)
a,b,s,h,L = 2977540,595508,780987795287,4019400,77
t,A,lam,mu = Q(53,12),Q(-120435875,72),Q(-9686810,3),5455555
Bstep = 2*h*203**2

def row(u,x):
    v2 = Q(u*u-1,250)
    def mul(a,b):
        return a[0]*b[0]+v2*a[1]*b[1],a[0]*b[1]+a[1]*b[0]
    def add(a,b,k=1):
        return a[0]+k*b[0],a[1]+k*b[1]
    def scale(a,k):
        return k*a[0],k*a[1]

    w = (mu*x,2*u+lam)
    p = add(scale(w,t),(A*x,A))
    X = (a*x,Q(48*u,7)+a)
    D = add(scale(mul(X,X),2),(2*(b*u+s)**2,0))
    KZ = Q(16*u*u*(u*u-1),5)+36
    w2,p2 = mul(w,w),mul(p,p)
    N = add(p2,w2,-11)
    J = add(mul(N,D),w2,-KZ)
    H = scale(mul(p,w),2)
    T = add(mul(add(p2,w2,11),D),w2,KZ)
    bar = H[0],-H[1]
    den,zero = mul(H,bar)
    assert not zero
    E,O = mul(T,bar)
    pe = Q(38831616*u**4+26369951771520*u**3
           +62281416863380437984*u*u+147316310290505777120711480*u
           +1257252565219358400000*x*x+89630142443091805076991871556525,
           23373000)
    po = Q(449440*x*(4393*u+1675576980),7)
    c = -Q(241795015783550468750*x,9)
    Je = Q(1954896651577800000*x*x-35401728032391830449580317631,81000)
    Jo = Q(1097447623981350878600*x,27)
    return (N[0]-Q(49,360)*u**4,N[1],J[0]-Je*u**4,J[1]-Jo*u**3,
            den-Q(53,375)**2*u**8,E-den*pe,u*(O-den*po)-c*den)

def differences(vals):
    coefficients = []
    while vals:
        coefficients.append(vals[0])
        vals = [b-a for a,b in zip(vals,vals[1:])]
    return coefficients

# The input bidegrees are at most (12,6). Newton conversion
# lowers degrees in each variable, so the weighted bounds persist.
grid = [[row(u,x) for u in range(13)] for x in range(7)]
for i,(du,weight) in enumerate(((3,9),(2,6),(3,11),(2,8),
                                 (7,21),(7,23),(7,23))):
    rows = [differences([grid[x][u][i] for u in range(13)]) for x in range(7)]
    coeffs = [differences(list(col)) for col in zip(*rows)]
    assert all(not k or (u<=du and 3*u+x<=weight)
               for u,col in enumerate(coeffs) for x,k in enumerate(col))
    assert sum(abs(k) for col in coeffs for k in col) < 10**100
assert Q(1954896651577800000,81000)/Q(49,360) == 500*b*b

src = run_path(str(orbit))
R,M,K,pell = (src[k] for k in ("R","M","K","powring"))
C1 = int(12*72*A)
G = int(abs((6*C1*h)**2*(1+250*h*h)-(3*C1*h*(mu-lam))**2))
r0 = 7*a*b-48*s
res = abs(r0*r0*(s*s-b*b)-250*b*b*(7*a*b*h)**2)
mod = lcm(7*1276000,7*res,864*L*G)
assert R > 2**200

def value(u,v,n):
    z,x = 2*u*v,h+Bstep*n
    assert z%7 == 0 and v%(864*L) == 0
    X,Y = 24*(z//7)+a*(v+x),b*u+s
    D = 2*(X*X+Y*Y)
    F = D*(200*z*z+36+11*D)-16
    W = v*(2*u+lam)+mu*x
    p,q = (t*W+A*(v+x))/L,W/L
    assert p.denominator == q.denominator == 1
    h2,rem = divmod(F,100)
    assert rem == 0 and D%40 == 2 and [h2%p for p in (8,5,11,29)] == [1,1,5,7]
    return int(p),int(q),X,Y,F

p,q,X,Y,F = value(*pell(R+M*K,mod),0)
assert gcd(p,q,G) == 203 and gcd(X,Y,res) == 1
u,v = 1,0
for _ in range(144):
    u,v = 39480499*u+250*2496966*v,2496966*u+39480499*v
for n,expected in ((0,29),(1,87),(2,29),(3,29)):
    p,q,X,Y,F = value(u,v,n)
    assert gcd(p,q) == expected and gcd(X+Y,X-Y) == 1
    assert isqrt(F)**2 != F
