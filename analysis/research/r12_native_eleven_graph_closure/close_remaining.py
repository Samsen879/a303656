from functools import cache
from pathlib import Path
import sys
import replay as r
import sixth121 as s
import eighth_one_parent as eight
import q1_eighth_family as fam

p, q = 11, 11**10
zero = (0,)*7
labels = tuple(range(11)) if "--all" in sys.argv else (0,5,6,7,8,9,10)
F,parent,R,I = fam.setup(Path(sys.argv[1]))
free = tuple(j for j in range(32) if j not in I)
out = tuple(j for j in range(33) if j not in R)
assert out == (14,15,26,27,28,29,30,31)
witnesses = []
total = 0

def nodes(weights,budget):
    if not weights:
        yield ()
        return
    w,*rest = weights
    for a in range(budget//w+1):
        for b in nodes(rest,budget-a*w):
            yield (a,*b)

n8 = list(nodes((2,2,3,3,3,3,3,3,4),7))
n10 = list(nodes((2,2,3,4,3,3,3,3,4),9))
assert (len(n8),len(n10)) == (76,190)

for alpha in labels:
    X = parent(alpha)
    _,H,plane,B,L,Q = eight.packet(F,X,R,I)
    old,lookup,gamma,_,_,_,_,swap = fam.extract(B,L,Q)
    assert gamma == (0,1,9,2,2,9,1,0,6,8,6)[alpha]
    assert swap == (alpha == 7) and X[0] == 1
    P = plane((gamma,0))
    PU,PV = [r.add(plane(w),P,-1) for w in ((gamma+1,0),(gamma,1))]
    basis = [r.divide(h,p) for h in H[:6]]+[r.divide(H[6],p*p)]
    unit = r.Frame(list(zip(*basis)),7)
    assert unit.rank == 7 and unit.solve(PU)[-1] == unit.solve(PV)[-1] == 0
    J = s.central_jet(F,X,p)
    reg = r.Frame([[J[i][j] for j in I] for i in R],25)
    assert reg.rank == 25

    @cache
    def raw(U,V,y):
        x = list(X)
        for j,v in zip(free,r.shift(P,(PU,PV,*H),(U,V,*y))):
            x[j] = (X[j]+p*p*v)%q
        for k in range(2,10):
            m = p**k
            f = F(x,p*m)
            d = reg.solve(r.negative(r.divide(tuple(f[i] for i in R),m)))
            for j,v in zip(I,d):
                x[j] = (x[j]+m*v)%q
        f = F(x,q)
        assert all(f[i] == 0 for i in R)
        return f,tuple(x)

    def get_head(U,V,A):
        w,_,y = lookup(U,V,A,0,(0,)*5)
        assert w == (gamma+U,V)
        return y[:2]

    h0 = get_head(0,0,0)
    hu,hv,ha = [r.add(get_head(*v),h0,-1)
                for v in ((1,0,0),(0,1,0),(0,0,1))]
    j = next(j for j in range(2) if ha[j]%p)
    ez = r.unit(2,1-j)
    def base(U,V):
        return r.shift(h0,(hu,hv),(U,V))
    def det(t):
        return ha[0]*t[1]-ha[1]*t[0]
    def head(U,V,A,z,t):
        return (*r.shift(base(U,V),(ha,ez),(A,p*z)),*t)

    probe = raw(0,0,(*r.add(h0,ez),*(0,)*5))[0][27]
    kappa = (probe//p**7)*pow(det(ez)**2%p,-1,p)%p
    assert kappa
    for U,V,*t in n8:
        h = det(r.add(t[:2],base(U,V),-1))
        assert raw(U,V,tuple(t))[0][27]%p**8 == p**7*(kappa*h*h%p)

    vals = {y:raw(y[0],y[1],head(*y[:4],y[4:]))[0] for y in n10}
    f = vals[r.unit(9,0)]
    c = (f[29]-55*f[27])%q
    assert c in (p**9,2*p**9)
    eps = 2-c//p**9
    assert all(f[27]%p**8 == 0 for f in vals.values())
    def G(y):
        return vals[y][27]//p**8%p
    assert (G((0,)*8+(2,))-2*G((0,)*8+(1,))+G((0,)*9))%p == 1
    def center(y):
        return (G((*y,1))-G((*y,0))-6)%p

    c0 = center((0,)*8)
    lc = tuple((center(r.unit(8,j))-c0)%p for j in range(8))
    cu = (center((2,)+(0,)*7)-c0-2*lc[0])%p
    assert lc[3] == 0
    def ell(y):
        U,V = y[:2]
        return (c0+r.dot(lc,y[:8])+cu*U*(U-1)//2+4*U*V+y[8])%p

    for y,f in vals.items():
        U,_,A = y[:3]
        a = U-A if eps else A
        E = ell(y)
        assert f[15]%p**8 == p**7*(A*(A-U)%p)
        assert f[27]%p**9 == p**8*((7+7*U**3+2*U*U*a+6*E*E)%p)
        assert f[29] == p**9*((2+4*U**3+9*U*U*a+8*E*E)%p)
    assert all((7+6*x*x)%p for x in range(p))

    U,V,A = 3,0,3*eps
    def point(z):
        w,a,y = lookup(U,V,A,0,(0,0,0,0,z))
        assert w == (gamma+U,V) and not any(old(w,a))
        return y,ell((U,V,A,0,*y[2:]))
    _,e0 = point(0)
    _,e1 = point(1)
    assert (e1-e0)%p == 1
    z = (2-e0)%p
    eta,ev = point(z)
    assert ev == 2

    def value(d):
        f,x = raw(U,V,r.add(eta,d,p))
        return r.divide(tuple(f[i] for i in out),p**8),x
    D = s.poly2(lambda d:value(d)[0],7,p*p)
    assert all(v%p==0 for a,c in D.items() if sum(a)==2 for v in c)
    M = [eight.mod(row,p) for row in zip(*s.derivative(D,zero))]
    S = r.Frame(M,7)
    d = S.solve(r.negative(D[zero]))
    assert S.rank == 3 and d is not None
    x9 = eight.mod(value(d)[1],p**9)
    assert not any(F(x9,p**9)) and x9[0] == 1
    assert F(x9,q)[29] == 10*p**9
    witnesses.append(x9)
    total += raw.cache_info().misses
    print(alpha,eps,kappa,(c0,*lc[:3],cu,*lc[4:]),z,r.digest(x9))

print("graph calls",total,"witness bundle",r.digest(witnesses))

