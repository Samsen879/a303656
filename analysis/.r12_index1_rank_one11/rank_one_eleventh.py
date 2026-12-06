from collections import Counter
from hashlib import sha256
from itertools import product
from math import comb, factorial, prod
from pathlib import Path
import json, sys

import replay as r
import sixth121 as s

p = 11
z = lambda n: (0,)*n
red = lambda x,m=p: tuple(t%m for t in x)
path = Path(sys.argv[1])
for name,digest in r.INPUT_HASHES.items():
    assert sha256((path/name).read_bytes()).hexdigest() == digest
sys.path.insert(0,str(path))
from ramified import residual, k

def F(x,m):
    rows = [[k[j]]+list(x[8*j:8*j+8]) for j in range(4)]
    return tuple(residual(rows,m,twist=1))+((x[2]-1)%m,)

def ev(P,x,n):
    return red(s.peval(P,x)) if P else z(n)

def quotient(P,d,m):
    W = r.constant_translation(P,d,m)
    return W,list(r.axis_roots(P,m,d,W.pivots))

cat = json.loads((path/"final_cpp_canonical.json").read_bytes())
x0 = tuple(t for row in cat[1][0] for t in row[1:])
assert tuple(k) == (1740,1722,1688,1362) and x0[2] == 1
S,y = r.initial_chart(F,x0)
J0 = s.central_jet(F,x0,p)
cols = S.pivots
rows = r.Frame(list(zip(*J0)),33).pivots
free = [j for j in range(32) if j not in cols]
out = [j for j in range(33) if j not in rows]
unit = r.Frame([[J0[i][j] for j in cols] for i in rows],27)
assert unit.rank == 27 and free == [27,28,29,30,31]
assert out == [14,15,28,29,30,31]

def raw(a,L):
    x = list(y)
    for j,t in zip(free,a):
        x[j] = (y[j]+p*t)%p**L
    for d in range(1,L):
        m = p**d
        f = F(x,p*m)
        step = unit.solve(r.negative(r.divide(tuple(f[j] for j in rows),m)))
        for j,t in zip(cols,step):
            x[j] = (x[j]+m*t)%p**L
    f = F(x,p**L)
    assert all(not f[j] for j in rows)
    return tuple(f[j] for j in out),tuple(x)

def packet(fun,weights,cut,q):
    dim = len(weights)
    nodes = [a for a in r.indices(dim,cut) if r.dot(a,weights)<=cut]
    vals = {a:fun(a) for a in nodes}
    width = len(vals[z(dim)])
    coeff,falling = {},[(1,)]
    for i in range(cut):
        v = [0]*(i+2)
        for j,c in enumerate(falling[-1]):
            v[j] -= i*c
            v[j+1] += c
        falling.append(tuple(v))
    for a in nodes:
        c = z(width)
        box = list(product(*(range(e+1) for e in a)))
        for b in box:
            w = (-1)**(sum(a)-sum(b))*prod(comb(x,y) for x,y in zip(a,b))
            c = r.add(c,vals[b],w)
        divisor = prod(factorial(e) for e in a)
        c = red(r.add(z(width),c,pow(divisor,-1,q)),q)
        if any(c):
            for b in box:
                w = prod(falling[e][j] for e,j in zip(a,b))%q
                if w:
                    coeff[b] = red(r.add(coeff.get(b,z(width)),c,w),q)
    return {a:c for a,c in coeff.items() if any(c) or a==z(dim)},len(nodes)

def point(w):
    return (16+7*w,55+4*w,6,w,0)

def embed(w,h):
    return r.add(point(w),h,p)

def fixed_packet(w):
    P,n = packet(lambda h:r.divide(raw(embed(w,h),11)[0],p**3),
                 (2,)*5,10,p**8)
    assert n == 252
    assert all(c[j]%p**j==0 for c in P.values() for j in range(6))
    return P

def row(P,j,mod=p):
    return {a:(c[j]//p**j%mod,) for a,c in P.items() if c[j]//p**j%mod}

def restrict(P,a,D,degree):
    return r.interpolate(lambda v:ev(P,r.shift(a,D,v),1),len(D),degree)[0]

def grad(P,h):
    return tuple(c[0] for c in s.derivative(P,h)) if P else z(len(h))

def section(P,h,N,digit):
    m = p**digit
    step = z(5)
    for j,d in enumerate(N):
        R = row(P,j,m*p)
        v = r.add(h,step,m)
        carry = r.divide(red(s.peval(R,v),m*p),m)[0]
        pivot = r.dot(grad(R,v),d)%p
        step = r.add(step,d,-carry*pow(pivot,-1,p)%p)
    result = r.add(h,step,m)
    assert all(not any(red(s.peval(row(P,j,m*p),result),m*p))
               for j in range(len(N)))
    return result

def normal(P,h,N,depth):
    for d in range(1,depth+1):
        h = section(P,h,N,d)
    return h

def chart(P):
    a,D,N = z(5),[r.unit(5,j) for j in range(5)],[]
    for j in range(3):
        R = restrict(row(P,j),a,D,(3+j)//2)
        V,rr = quotient(R,len(D),1)
        assert V.rank == 1 and len(rr) == 1
        if j < 2:
            assert all(sum(b)<2 or not any(c) for b,c in R.items())
        d = D[V.pivots[0]]
        h = r.shift(a,D,rr[0])
        N = N+[d]
        DD = [r.lin(D,v,5) for v in V.right]
        if j == 2:
            assert V.pivots == [2] and r.dot(grad(row(P,j),h),d)%p==0
            return h,DD,N
        a,D = h,DD

def read(P,j,h,d=0,k=1):
    m = p**(d+k)
    return r.divide(red(s.peval(row(P,j,m),h),m),p**d)[0]

def base(a,D,N,v):
    return r.add(r.shift(a,D,v[:2]),N[2],p*v[2])

def coarse(P,a,D,N):
    def vals(v):
        h = normal(P,base(a,D,N,v),N[:2],3)
        return (read(P,2,h,2,2),read(P,3,h,2),read(P,4,h,1),read(P,5,h))
    B,n = packet(vals,(1,1,3),10,p*p)
    assert n == 120 and all(not c[2]%p and not c[3]%p for c in B.values())
    return B

def high(P,a,D,N,v):
    h = normal(P,base(a,D,N,v),N[:2],5)
    return (read(P,2,h,2,4),read(P,3,h,2,3),read(P,4,h,2,2),read(P,5,h,1,2))

def row31_packet(P,a,D,N):
    def vals(v):
        h = normal(P,base(a,D,N,v),N[:2],2)
        return (read(P,5,h,1,2),)
    B,n = packet(vals,(1,1,3),9,p*p)
    assert n == 94
    assert all(c[0]%p==0 and (sum(e)<=2 or c[0]==0) for e,c in B.items())
    return B

def lead_points(B):
    U0 = {a:(c[0]%p,) for a,c in B.items() if c[0]%p}
    T0 = {a:(c[1]%p,) for a,c in B.items() if c[1]%p}
    assert {a:c for a,c in U0.items() if a[2]>=2} == {(0,0,2):(3,)}
    assert all(a[0]+a[1]<=1 for a in U0 if a[2]==1)
    beta = [U0.get(e,(0,))[0] for e in ((0,0,1),(1,0,1),(0,1,1))]

    def bval(g):
        return beta[0]+beta[1]*g[0]+beta[2]*g[1]

    def disc(g):
        return ((bval(g)**2-12*s.peval(U0,(*g,0))[0])%p,)

    dp,_ = r.interpolate(disc,2,10)
    assert all(not any(c) or (e[1]==0 and e[0]<=2) for e,c in dp.items())
    assert dp[(2,0)][0]%p == 5
    for g1 in range(p):
        for Y in range(p):
            if Y*Y%p != disc((g1,0))[0]:
                continue
            for g2 in range(p):
                v = red((g1,g2,pow(6,-1,p)*(Y-bval((g1,g2)))))
                b = s.peval(B,v)
                assert not b[0]%p
                if not b[1]%p:
                    yield v,red(grad(U0,v)),red(grad(T0,v)),(g1,Y),beta

def original_veto(x,want):
    old = red(x,p**10)
    assert not any(F(old,p**10))
    f = F(old,p**11)
    carry = r.divide(f,p**10)
    jac = []
    for j in range(32):
        fj = F(r.add(old,r.unit(32,j),p**10),p**11)
        jac.append(r.divide(red(r.add(fj,f,-1),p**11),p**10))
    J = r.Frame(list(zip(*jac)),32)
    assert J.rank==27 and r.unit(33,31) in map(tuple,J.left)
    assert carry[31]==want and J.solve(r.negative(carry)) is None

def near_miss(P,w,a,D,N,v,du,J,eta,want,label):
    v1 = r.add(v,eta,p)
    u,t,A,B = high(P,a,D,N,v1)
    assert not any((u%(p*p),t%(p*p),A,B-p*want))
    xi = J.solve(r.negative((u//(p*p),t//(p*p))))
    assert xi is not None
    v2 = r.add(v1,xi,p*p)
    u,t,A,B = high(P,a,D,N,v2)
    assert not any((u%p**3,t,A,B-p*want))
    j = next(j for j,d in enumerate(du) if d)
    v3 = r.add(v2,r.unit(3,j),-p**3*(u//p**3)*pow(du[j],-1,p))
    h = base(a,D,N,v3)
    for d in range(1,8):
        h = section(P,h,N[:min(2,8-d)],d)
    _,x = raw(embed(w,h),11)
    assert red(x,p*p) == raw(point(w),2)[1]
    assert F(x,p**11) == r.lin([r.unit(33,31)],(want*p**10,),33)
    original_veto(x,want)
    print(label,"only row 31",want,x,r.digest(x))

# (w,g1): coefficients of DA in rows DU,DT, carry intercept and slope, row 31.
regular = {
    (1,1):((4,4),8,5,7),
    (3,0):((3,10),9,6,8), (3,7):((3,10),9,9,7),
    (8,9):((10,1),7,8,6),
    (9,5):((7,4),5,2,10),
    (10,4):((9,9),1,1,2)
}
X10 = (6640667946,7223197553,1,11024031139,12450808174,21386214977,
       25496145312,9149187036,3047631793,4319519571,3170965722,18827781122,
       11214302305,5555532820,17074157705,590900596,12772028595,18818643221,
       25934340910,3542261608,2136379114,25273773198,25873173623,4488099572,
       21050402564,7787146517,6082552951,2106079199,105864748,2357330423,
       1067,9801)
assert r.digest(X10)=="ba7878cc561afe55c0c66ef1814110d789732c85ec998d7e53d815295b038d42"
original_veto(X10,8)

ledger = []
for w in (1,3,8,9,10):
    P = fixed_packet(w)
    a,D,N = chart(P)
    for j in (3,4):
        assert not any(any(c) for c in restrict(row(P,j),a,D,(3+j)//2).values())
    old = coarse(P,a,D,N)
    Bpoly = row31_packet(P,a,D,N)
    hist,groups,records = Counter(),Counter(),[]
    n10 = omitted = 0
    for v,du,dt,conic,beta in lead_points(old):
        u,t,A,B = high(P,a,D,N,v)
        assert any(du)
        assert s.peval(Bpoly,v)[0]%(p*p)==B
        if A%p or B%p:
            continue
        c = (u//p%p,t//p%p)
        J = r.Frame([du,dt],3)
        if J.rank==1:
            assert w==9 and v==red((2,v[1],8+4*v[1]))
            assert du==(3,6,4) and dt==(1,2,5)
            assert (c[1]-4*c[0])%p==(1+4*v[1])%p
        if J.solve(r.negative(c)) is None:
            continue

        n10 += p**(22-J.rank)
        dA = []
        for j in range(3):
            vp = r.add(v,r.unit(3,j),p)
            up,tp,ap,bp = high(P,a,D,N,vp)
            assert (up-u)%(p*p)==p*du[j] and (tp-t)%(p*p)==p*dt[j]
            assert bp==B
            dA.append((ap-A)%(p*p)//p)
        assert B%p==0 and B//p!=0
        M = r.Frame([du,dt,dA],3)
        assert M.rank==2
        eta = M.solve(r.negative((*c,A//p)))
        g1,g2,_ = v

        if J.rank==2:
            mult,b,m,b31 = regular[w,g1]
            assert red(r.lin([du,dt],mult,3))==tuple(dA)
            assert (A//p-r.dot(mult,c))%p==(b+m*g2)%p
            assert (eta is not None)==((b+m*g2)%p==0)
            assert B//p==b31
            if groups[conic]==0:
                gy,Y = conic
                def on_line(t):
                    return (gy,t,pow(6,-1,p)*
                            (Y-beta[0]-beta[1]*gy-beta[2]*t))
                assert all(s.peval(Bpoly,on_line(t))[0]%(p*p)==p*b31
                           for t in range(3))
            groups[conic]+=1
            if eta is not None:
                omitted+=p**21
                if w==9:
                    near_miss(P,w,a,D,N,v,du,J,eta,b31,"rank two")
        else:
            assert J.rank==1 and w==9 and v==(2,8,7)
            assert tuple(dA)==(6,0,0) and (A//p,B//p)==(0,8)
            assert eta==(0,10,0) and M.right==[(0,3,1)]

            def divided(q):
                e = r.shift(eta,M.right,q)
                uh,th,ah,bh = high(P,a,D,N,r.add(v,e,p))
                assert uh%(p*p)==th%(p*p)==0 and ah==0 and bh==8*p
                return (((th-4*uh)//(p*p))%p,)

            T,_ = r.interpolate(divided,1,2)
            assert {e:tuple(c) for e,c in T.items() if any(c)} == {
                (0,):(3,), (1,):(1,)}
            e = r.shift(eta,M.right,(8,))
            omitted+=p**21
            near_miss(P,w,a,D,N,v,du,J,e,8,"rank one")

        hist[J.rank]+=1
        records.append((v,J.rank,tuple(dA),A//p,B//p,eta is not None))

    assert all(n==11 for n in groups.values())
    assert hist == {1:Counter({2:11}),3:Counter({2:22}),8:Counter({2:11}),
                    9:Counter({2:11,1:1}),10:Counter({2:11})}[w]
    assert n10==omitted==({3:2,9:2}.get(w,1))*p**21
    X = raw(point(w),2)[1]
    assert X==red(r.shift(y,S.right,point(w),p),p*p)
    ledger.append((4,w,X,n10,0,omitted,records))

assert red(X10,p*p)==next(t[2] for t in ledger if t[:2]==(4,9))
assert len({t[2] for t in ledger})==5
print("counts",[(i,w,n10,n11,omit) for i,w,X,n10,n11,omit,_ in ledger])
print("ledger",r.digest(ledger))
