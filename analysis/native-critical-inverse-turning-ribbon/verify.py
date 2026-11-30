from fractions import Fraction as F
from math import isqrt, lcm

assert 2*(4800-104*11)/71-44 > 50
assert F(11,2*69**3) < F(2,10**5)
assert F(1,2*69**3)+F(3*121,2*69**5) < F(2,10**6)
assert 2*(257*(F(1,69)+F(121,69**3))
          +2*F(11,69)*(1+F(11,69))) < 10
assert 625**2*(F(2,10**6*50**2)+F(20,10**5*50**3)) < 1
assert 2+F(80000,2*69**2)+F(2*10**6*11,2*69**3) < 50

def floors(n,m,a,b):
    out = 0
    while True:
        q,a = divmod(a,m)
        r,b = divmod(b,m)
        out += q*n*(n-1)//2+r*n
        y = a*n+b
        if y<m:
            return out
        n,b = divmod(y,m)
        m,a = a,m

def count(n,P,u,v,l,L,h,H):
    D = lcm(l.denominator,L.denominator,h.denominator,H.denominator)
    return (n+floors(n,D*P,int(D*(H-v)),int(D*(h-u)))
             +floors(n,D*P,int(D*(v-L)),int(D*(u-l))))

def ceil(x):
    return -((-x.numerator)//x.denominator)

def crt(a,m,b,h):
    return a+m*((b-a)*pow(m,-1,h)%h)

def edge(a,b,C,sign):
    f = lambda z: C/z
    L = (f(b)-f(a))/(b-a) if b>a else F(0)
    err = abs(C)*F((b-a)**2,4*min(abs(a),abs(b))**3)
    return f(a)-L*a+sign*err,L

H,h1,h2 = 3**12+5**16,3**12+5**4,3**9+25
d,T = (H-h1)//2,(h1-h2)//2
p = 12*5**8
R = isqrt(H//2)+1
cap = (p+3*R)//(32*625)
Vmax = 125000
C0,C1 = F(p-Vmax-2*R,625),F(p+Vmax+2*R,625)
assert C0>0 and cap==275
marks = (9,5,36,105,1,46)

def verify(s,z):
    if s%2 or s%125 not in (32,93):
        return
    k,A = 625*z,1+s*s
    c = (T-A)//2
    E,rem = divmod(d+T*k+A*k*(k-1),24*5**6)
    if rem or E%5==0 or (A//25*E-2*c*s)%25:
        return
    V = F(E,25)-p//2
    if abs(V)>=Vmax:
        return
    Y = p+V-k*s
    X = c-s*Y
    W = X+k
    N = W*W+V*V
    if not 0<N<=F(H,2):
        return
    assert N.denominator==1
    if tuple(int(N)%m for m in (64,27,103,127,131,151))!=marks:
        return
    n = int(H+2*N)
    sig = 1 if s%5==2 else -1
    for label,(x,y) in zip((H,h1,h2),((W,V),(X,Y),(X+1,Y+s))):
        u,v = (-7*x-24*sig*y)/25,(24*sig*x-7*y)/25
        assert u.denominator==v.denominator==1
        assert 2*(u*u+v*v)==n-label
    return n

def root(s):
    A = 1+s*s
    D = 24*(T-A)*s*pow(A//25,-1,25)*25
    return (D-d//625)*pow(T-A,-1,625)%625

for s in range(625):
    if s%125==32: assert root(s)==297
    if s%125==93: assert root(s)==(s+429)%625
assert min(297,625-297)>cap

for low,high,want,hits in (
    (-12000,-32,{(-32,-228):302288487620},1),
    (32,12000,{},0),
):
    oracle = {(s,z):n for s in range(low,high+1) if s%125 in (32,93)
              for z in range(-cap,cap+1) if (n:=verify(s,z))}
    lo,hi = (-cap,-1) if high<0 else (1,cap)
    box,leaves,found = 0,0,{}
    for a in range(lo,hi+1,16):
        b = min(hi,a+15)
        A,B = (C1,C0) if hi<0 else (C0,C1)
        l,L = edge(a,b,A,-1)
        h,H1 = edge(a,b,B,1)
        for u0 in range(0,24,2):
            for z0 in range(24):
                k0 = 625*z0
                if (d+T*k0+(1+u0*u0)*k0*(k0-1))%24:
                    continue
                z = crt(22,125,z0,24)
                z += 3000*((a-z+2999)//3000)
                n = max(0,(b-z)//3000+1)
                u = crt((z-429)%625,625,u0,24)
                v = crt(3000%625,625,0,24)
                predicted = count(n,15000,u,v,l+L*z,L*3000,h+H1*z,H1*3000)
                seen = 0
                for j in range(n):
                    w,t = z+3000*j,u+v*j
                    box += max(0,(high-t)//15000-ceil(F(low-t,15000))+1)
                    for i in range(ceil((l+L*w-t)/15000),
                                   (h+H1*w-t)//15000+1):
                        s = t+15000*i
                        seen += 1
                        if low<=s<=high:
                            leaves += 1
                            assert root(s)==w%625
                            if ans:=verify(s,w):
                                found[s,w] = ans
                assert seen==predicted
    assert box==10 and leaves==hits and found==oracle==want
    print(low,high,box,leaves,found)
