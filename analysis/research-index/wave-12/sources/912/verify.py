from fractions import Fraction as F
from math import isqrt, lcm

# Native derivative bound, before the factor g/(625*S^3).
vp = F(140*39200,9)
vpp = F(39200**2+140*280**3,9)+F((140*39200)**2,9**3)
assert (vpp+280**3)*280+2*(vp+39200)*280**2+2*384*280**3 < 625*4*10**10
assert 281*28001+2*78400*70+1 < 2*10**7
assert 280*(2*10**6+28001) < 625*10**6
assert 5**60 > 10**8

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
    return (floors(n,D*P,int(D*(H-v)),int(D*(h-u)))
            +floors(n,D*P,int(D*(v-L)),int(D*(u-l)))+n)

def ceil(x):
    return -((-x.numerator)//x.denominator)

H0,h1,h2 = 3**9+5**9,1+5**7,3**5+5**3
d,T = (H0-h1)//2,(h1-h2)//2
p = 46*25
R = isqrt(H0//2)+1
cap = (p+3*R)//18
marks = (13,1,26,101,102,47)

def verify(s,k):
    A = 1+s*s
    if (T-A)%2 or A%25 or A%125==0:
        return
    c = (T-A)//2
    E,rem = divmod(d+T*k+A*k*(k-1),92)
    if rem or E%5==0 or (A//25*E-2*c*s)%25:
        return
    V = F(E,25)-p//2
    if not -R<=V<=-100:
        return
    Y = p+V-k*s
    X = c-s*Y
    N = (X+k)**2+V*V
    if not 0<N<=F(H0,2):
        return
    assert N.denominator==1
    if tuple(int(N)%m for m in (64,27,103,127,131,151))!=marks:
        return
    sig = 1 if s%5==2 else -1
    n = int(H0+2*N)
    for h,(x,y) in zip((H0,h1,h2),((X+k,V),(X,Y),(X+1,Y+s))):
        u,v = (-7*x-24*sig*y)/25,(24*sig*x-7*y)/25
        assert u.denominator==v.denominator==1
        assert 2*(u*u+v*v)==n-h
    return n

def residue(s):
    A = 1+s*s
    return ((92*(T-A)*s*pow(A//25,-1,25)-d)*pow(T,-1,25))%25

def edge(a,b,v,sign):
    # Exact projection edge and an outward rational secant.
    c,e = F(p+v),-F(T,2)+sign*R
    def f(s):
        return F(1,2)+(c*s+e)/(1+s*s)
    u,L = max(abs(a),abs(b)),min(abs(a),abs(b))
    D,w = 1+L*L,abs(c)*u+abs(e)
    curvature = 4*abs(c)*u/D**2+2*w/D**2+8*u*u*w/D**3
    slope = (f(b)-f(a))/(b-a) if b>a else F(0)
    return f(a)-slope*a+sign*curvature*(b-a)**2/8,slope

for a,b,want,checks in (
    (18,3000,{(18,-17):2596834},65),
    (-3000,-18,{},78),
):
    oracle = {(s,k):n for s in range(a,b+1)
              for k in range(-cap,cap+1) if (n:=verify(s,k))}
    found,leaves = {},0
    for lo in range(a,b+1,100):
        hi = min(lo+99,b)
        v0,v1 = (-R,-100) if lo>0 else (-100,-R)
        l,L = edge(lo,hi,v0,-1)
        h,H = edge(lo,hi,v1,1)
        for s0 in range(1250):
            A = 1+s0*s0
            if s0%2 or A%25 or A%125==0:
                continue
            s = s0+1250*((lo-s0+1249)//1250)
            n = max(0,(hi-s)//1250+1)
            u = residue(s0)
            predicted = count(n,25,u,0,l+L*s,1250*L,h+H*s,1250*H)
            seen = 0
            for j in range(n):
                t = s+1250*j
                for z in range(ceil((l+L*t-u)/25),(h+H*t-u)//25+1):
                    k = u+25*z
                    seen += 1
                    if abs(k)<=cap:
                        leaves += 1
                        if ans:=verify(t,k):
                            found[t,k] = ans
            assert seen==predicted
    assert found==oracle==want and leaves==checks
    print((a,b),leaves,found)
