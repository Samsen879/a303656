from fractions import Fraction as F
from math import gcd, isqrt, prod

B, L = 65, 864*65

def root(n, k):
    lo, hi = 0, 1 << ((n.bit_length()+k-1)//k)
    while hi-lo > 1:
        m = (lo+hi)//2
        if m**k <= n:
            lo = m
        else:
            hi = m
    return lo

def crt(a, b):
    return a+864*((b-a)*pow(864,-1,B)%B)

def radial(a, u, Y):
    q = a*a*(1+u*u)
    qp = 2*a*a*u
    J = 4*Y+48
    D = J/q-36-16/q**2
    V = qp*(-J/q**2+32/q**3)
    E = -4/q+4*u*qp/q**2
    assert D > 0 and V < 0 and J < 72*q
    return D, V, E

def slope_sign(a, u, Y, target):
    D,V,E = radial(a,u,Y)
    if E <= target:
        return -1
    d = 4*D*(E-target)**2-V*V
    return (d > 0)-(d < 0)

fixtures = (
    (73,656,31240,3,{2:3,5:1,11:1,71:1,7:180}),
    (181,746,65476,2,{2:2,16369:1,7:180}),
)
for phase, rb, C, gen, factors in fixtures:
    p = C*7**180+1
    assert prod(q**e for q,e in factors.items()) == p-1
    assert pow(gen,p-1,p) == 1
    for q in factors:
        assert all(q%d for d in range(2,isqrt(q)+1))
        assert pow(gen,(p-1)//q,p) != 1

    a = B*p
    b0,c0,e0 = crt(rb,1),crt(24,-4),crt(4,16)
    j = (3*a//5-b0+L-1)//L
    b = b0+L*j
    mu,rem = divmod(a*e0-4-b0*c0,L)
    assert rem == 0 and gcd(a,b) == 1
    c = c0+L*((mu-j*c0)*pow(b,-1,a)%a)
    e,rem = divmod(4+b*c,a)
    m = ((6*a-e)//2)**2+((6*b+c)//2)**2
    assert rem == 0 and c%2 == e%2 == 0 and e%L == e0
    assert ((6*a+e)//2)**2+((6*b-c)//2)**2 == m+24
    assert m%216 == phase and m%B == 0

    X = 25*a*a
    H,K,R = root(X**2,3),root(X,5),F(root(X**19,20),X)
    assert all(q**100 <= X for q in (5,13))
    u = F(b,a)
    q = a*a+b*b
    Z = int(9*q+F(4,q)-12)+3*int(X*R)//2
    h0 = (3*L*K//4)//260*260
    step = (h0//10**6)//260*260
    hs = h0,h0+4*step
    rs = F(h0+3*step,h0+step)**2,F(h0+4*step,h0)**2
    assert 1+F(1,10**6) < rs[0] < rs[1] < 1+F(1,10**5)
    assert X <= 3*Z <= 3*X and 4*H < X*R
    assert all(K < F(2*h,L) < 2*K for h in hs)

    def label(t):
        D,V,E = radial(a,t,Z)
        scale = 10**90
        s = F(isqrt(D.numerator*scale**2//D.denominator),scale)
        return B*(h0*(E+V/(2*s))//B)

    w,v = label(u),label(u+R/8)
    W = K*root(X,40)//10**4
    ws,vs = (w,w+B*(W-1)),(v,v+B*(W+3))
    assert ws[1] < 0 and vs[1] < 0
    assert abs(v-w)*R/L > 10**6*B**2
    arcs = [(t-R/25,t+R/25) for t in (u,u+R/8)]

    for (lo,hi),labels in zip(arcs,(ws,vs)):
        assert F(1,2) < lo < hi < F(3,4)
        ql,qh = (a*a*(1+t*t) for t in (lo,hi))
        pl,ph = (2*a*a*t for t in (lo,hi))
        Jl,Jh = 4*Z+48,4*(Z+H)+48
        upper = Jh/ql-36
        slow = pl*(Jl/qh**2-32/ql**3)
        curv = 2*Jh*ph**2/ql**3+64*a*a/ql**3
        drift = (8*ph+8*hi*a*a)/ql**2
        assert Jh < 72*ql and slow > 0
        assert 2*upper*curv+4*(1+upper)**2*drift < slow**2
        for h in hs:
            for t in labels:
                assert (t+4*h)%B == 0 and 0 < abs(h*t) < p
                for Y in (Z,Z+H):
                    assert slope_sign(a,lo,Y,F(t,h)) == 1
                    assert slope_sign(a,hi,Y,F(t,h)) == -1

    offsets = {(v+B*j-w)%p for j in (0,1,3,4)}
    assert len(offsets) == 4 and 0 not in offsets
    assert {i-j for i in (0,4) for j in (1,3)} == {-3,-1,1,3}
    cs = F(101,100),F(7,6)
    assert v < w < 0 and cs[0] < F(v,w)**3
    assert F(v+B*(W-1),ws[1])**3 < cs[1]
    pairs = [(i,j) for i in range(-2,3) for j in range(-2,3)]
    for i,j in pairs:
        for k,l in pairs:
            if i or j or k or l:
                values = [i+j*r-rho*(k+l*r) for rho in rs for r in cs]
                assert min(values) > 0 or max(values) < 0
    for i in range(-6,7):
        for j in range(-6,7):
            if i or j:
                assert (i-rs[0]*j)*(i-rs[1]*j) > 0

    hbad = h0+(h0//10)//260*260
    assert (w+4*hbad)%B == 0 and K < F(2*hbad,L) < 2*K
    assert slope_sign(a,arcs[0][0],Z,F(w,hbad)) == -1
    print(phase, "physical bands, signed strata, and bad cut passed")

p,Q = 17,103
z = next(j for j in range(2,Q) if pow(j,p,Q) == 1)
E = [pow(z,j,Q) for j in range(p)]
inv = [0]+[pow(j,-1,p) for j in range(1,p)]
cp = -4*pow(B*L,-2,p)%p
maps = {(cp*h*B%p,cp*h*B*d%p)
        for d in (2,3,5,6) for h in (260,520)}
assert len(maps) == 8
for t in range(1,p):
    assert {(a,(b+a*t)%p) for a,b in maps} != maps

def S(b):
    return sum(E[(x+b*inv[x])%p] for x in range(1,p))%Q

trace = [prod(S((a*j+b)%p) for a,b in maps)%Q for j in range(p)]
ft = [sum(v*E[-j*k%p] for j,v in enumerate(trace))%Q for k in range(p)]
for t in range(p):
    corr = sum(trace[(j+t)%p]*trace[j] for j in range(p))
    check = pow(p,-1,Q)*sum(ft[k]*ft[-k%p]*E[k*t%p] for k in range(p))
    assert (corr-check)%Q == 0
print("exact spectral Gram passed")
