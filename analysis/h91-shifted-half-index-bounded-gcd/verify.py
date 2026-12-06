from fractions import Fraction as Q
from hashlib import sha256
from math import gcd, isqrt, lcm
from pathlib import Path
from runpy import run_path

orbit = Path(__file__).with_name("frozen_orbit.py")
assert sha256(orbit.read_bytes()).hexdigest() == (
    "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"
)
src = run_path(str(orbit))
R,M,K,pell = (src[k] for k in ("R","M","K","powring"))
a,b,s,xi,L = 2977540,595508,780987795287,4019400,77
t,A,lam,mu = Q(53,12),Q(-120435875,72),Q(-9686810,3),5455555

C1 = int(12*72*A)
G = abs((6*C1*xi)**2*(1+250*xi*xi)-(3*C1*xi*(mu-lam))**2)
assert G.denominator == 1 and G != 0
G = int(G)
r0 = 7*a*b-48*s
res = abs(r0*r0*(s*s-b*b)-250*b*b*(7*a*b*xi)**2)
mod = lcm(7*1276000,7*res,864*L*G)

def check(u,v,expected):
    z = 2*u*v
    assert z%7 == 0 and v%(864*L) == 0
    x,y = 24*(z//7)+a*(v+xi),b*u+s
    D = 2*(x*x+y*y)
    F = D*(200*z*z+36+11*D)-16
    h,rem = divmod(F,100)
    assert rem == 0 and D%40 == 2 and gcd(x,y,res) == 1
    assert [h%p for p in (8,5,11,29)] == [1,1,5,7]
    W = v*(2*u+lam)+mu*xi
    p,q = (t*W+A*(v+xi))/L,W/L
    assert p.denominator == q.denominator == 1
    assert gcd(int(p),int(q),G) == expected
    return int(p),int(q),x,y,F

check(*pell(R+M*K,mod),203)
assert R > 2000000
u,v = 1,0
for _ in range(144):
    u,v = 39480499*u+250*2496966*v,2496966*u+39480499*v
p,q,x,y,F = check(u,v,29)
assert gcd(p,q) == 29 and gcd(x+y,x-y) == 1
assert isqrt(F)**2 != F

pe = [Q(16654097929510462519579114997189,19080),
      Q(9926975086961305735897,1575),Q(48963378037248772,18375),
      Q(197438992,175),Q(10176,6125)]
po = [432413550733127040000,1133694692064000]
c = -107985654048933639343750000
assert lcm(*(Q(x).denominator for x in pe+po)) == 23373000

def poly(coefs,u):
    return sum(x*u**i for i,x in enumerate(coefs))

def row(u):
    v2 = Q(u*u-1,250)
    def mul(x,y):
        return x[0]*y[0]+v2*x[1]*y[1],x[0]*y[1]+x[1]*y[0]
    def add(x,y,k=1):
        return x[0]+k*y[0],x[1]+k*y[1]
    def scale(x,k):
        return k*x[0],k*x[1]
    w = (mu*xi,2*u+lam)
    p = add(scale(w,t),(A*xi,A))
    x = (a*xi,Q(48*u,7)+a)
    D = add(scale(mul(x,x),2),(2*(b*u+s)**2,0))
    kZ = Q(16*u*u*(u*u-1),5)+36
    w2,p2 = mul(w,w),mul(p,p)
    N = add(p2,w2,-11)
    J = add(mul(N,D),w2,-kZ)
    H = scale(mul(p,w),2)
    T = add(mul(add(p2,w2,11),D),w2,kZ)
    bar = (H[0],-H[1])
    B,zero = mul(H,bar)
    assert zero == 0
    E,O = mul(T,bar)
    return (N[0]-Q(4,250)*(t*t-11)*u**4, N[1], J[0], J[1],
            B-Q(53,375)**2*u**8,
            E-B*poly(pe,u), u*(O-B*poly(po,u))-c*B)

# Each polynomial tested here has degree at most 12 before cancellation.
for col,deg,cap in zip(zip(*(row(i) for i in range(13))),
                       (3,2,4,3,7,7,7),
                       (10**100,)*4+(10**120,)*3):
    vals, coefficients = list(col), []
    while vals:
        coefficients.append(vals[0])
        vals = [y-x for x,y in zip(vals,vals[1:])]
    assert not any(coefficients[deg+1:])
    assert sum(map(abs,coefficients)) < cap
