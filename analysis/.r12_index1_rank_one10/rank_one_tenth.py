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

def point(i,w):
    return (20-i+7*w,75-5*i+4*w,10-i,w,0)

def embed(i,w,h):
    return r.add(point(i,w),h,p)

def fixed_packet(i,w):
    P,n = packet(lambda h:r.divide(raw(embed(i,w,h),10)[0],p**3),
                 (2,)*5,9,p**7)
    assert n == 126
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
        assert V.rank == 1
        if j < 2:
            assert len(rr)==1 and all(sum(b)<2 or not any(c) for b,c in R.items())
        d = D[V.pivots[0]]
        N = N+[d]
        DD = [r.lin(D,v,5) for v in V.right]
        if j == 2:
            assert V.pivots == [2]
            roots = [r.shift(a,D,v) for v in rr]
            return [(h,DD,N,r.dot(grad(row(P,j),h),d)%p) for h in roots]
        a,D = r.shift(a,D,rr[0]),DD

def constant(P,j,a,D):
    T = restrict(row(P,j),a,D,(3+j)//2)
    assert all(not any(c) for b,c in T.items() if any(b))
    return ev(T,z(len(D)),1)[0]

def next_carry(P,j,a,D,N,degree):
    def val(g):
        h = section(P,r.shift(a,D,g),N,1)
        return r.divide(red(s.peval(row(P,j,p*p),h),p*p),p)
    return r.interpolate(val,len(D),degree)[0]

def read(P,j,h,d=0,k=1):
    m = p**(d+k)
    return r.divide(red(s.peval(row(P,j,m),h),m),p**d)[0]

def base4(a,D,N,v):
    return r.add(r.shift(a,D,v[:2]),N[2],p*v[2])

def high4(P,a,D,N,v):
    h = normal(P,base4(a,D,N,v),N[:2],4)
    return (read(P,2,h,2,3),read(P,3,h,2,2),read(P,4,h,2),read(P,5,h,1))

def coarse(P,a,D,N):
    def values(v):
        h = normal(P,base4(a,D,N,v),N[:2],3)
        return (read(P,2,h,2,2),read(P,3,h,2),
                read(P,4,h,1),read(P,5,h))
    B,n = packet(values,(1,1,3),10,p*p)
    assert n == 120 and all(not c[2]%p and not c[3]%p for c in B.values())
    return B

def fixg(P,a,D,N,g1,g2):
    for j in (1,2):
        h = normal(P,r.shift(a,D,(g1,g2)),N,j+1)
        g1 -= p**j*read(P,3,h,j+1)*pow(7,-1,p)
    return g1

def direct(P,i,w,h,N,label,obstruction=None):
    for d in range(1,7):
        h = section(P,h,N[:min(len(N),7-d)],d)
    _,x = raw(embed(i,w,h),10)
    assert red(x,p*p) == raw(point(i,w),2)[1]
    if obstruction is None:
        assert not any(F(x,p**10))
    else:
        j,c = obstruction
        assert F(x,p**10) == r.lin([r.unit(33,j)],(c*p**9,),33)

    old = red(x,p**9)
    assert not any(F(old,p**9))
    f = F(old,p**10)
    carry = r.divide(f,p**9)
    jac = []
    for j in range(32):
        fj = F(r.add(old,r.unit(32,j),p**9),p**10)
        jac.append(r.divide(red(r.add(fj,f,-1),p**10),p**9))
    J = r.Frame(list(zip(*jac)),32)
    assert J.rank == 27
    step = J.solve(r.negative(carry))
    if obstruction is None:
        assert step is not None
        child = r.add(old,step,p**9)
        assert not any(F(child,p**10))
        print(label,"child",child,r.digest(child))
    else:
        assert step is None and carry[j if False else obstruction[0]] == c
        assert r.unit(33,obstruction[0]) in map(tuple,J.left)
        print(label,"only row",obstruction[0],c,x,r.digest(x))

ledger = []
for i,w in ((4,0),(4,1),(4,3),(4,8),(4,9),(4,10),(9,1)):
    P = fixed_packet(i,w)
    leaves = chart(P)
    good = [(a,D,N,d) for a,D,N,d in leaves if constant(P,3,a,D)==0]
    assert len(leaves) == (1 if i==4 else 2) and len(good)==1
    a,D,N,der = good[0]
    assert constant(P,4,a,D)==0 and bool(der)==(i==9)
    X = raw(point(i,w),2)[1]
    assert X == red(r.shift(y,S.right,point(i,w),p),p*p)

    if i == 9:
        T = next_carry(P,3,a,D,N,6)
        assert {e:tuple(c) for e,c in T.items()
                if any(c) and any(e)} == {(1,0):(7,)}
        g0 = -s.peval(T,z(2))[0]*pow(7,-1,p)%p
        assert g0 == 7

        def lower(g):
            h = normal(P,r.shift(a,D,g),N,1)
            return (read(P,4,h,1),read(P,5,h))

        low,_ = r.interpolate(lower,2,6)
        assert {e:tuple(c) for e,c in low.items() if any(c)} == {
            (0,0):(1,0),(1,0):(3,0)}
        h0 = r.shift(a,D,(g0,0))
        assert red(grad(row(P,4),h0)) == (0,8,4,1,6)
        assert red(grad(row(P,5),h0)) == (3,7,6,6,1)
        result = []
        for g2 in range(p):
            g1 = fixg(P,a,D,N,g0,g2)
            h = normal(P,r.shift(a,D,(g1,g2)),N,3)
            assert read(P,3,h,1,3) == 0
            carries = (read(P,4,h,2),read(P,5,h,1))
            assert carries == ((9+4*g2)%p,10)
            g1h = fixg(P,a,D,N,g0,g2+p)
            hh = normal(P,r.shift(a,D,(g1h,g2+p)),N,3)
            assert (g1h-g1)%(p*p) == 0
            assert (read(P,4,hh,2),read(P,5,hh,1)) == carries
            if g2 == 6:
                direct(P,i,w,r.shift(a,D,(g1,g2)),N,"i9 scalar",(31,10))
            result.append(carries)
        ledger.append((i,w,X,p**18,0,result))
        continue

    B = coarse(P,a,D,N)
    U0 = {e:(c[0]%p,) for e,c in B.items() if c[0]%p}
    T0 = {e:(c[1]%p,) for e,c in B.items() if c[1]%p}
    assert {e:c for e,c in U0.items() if e[2]>=2} == {(0,0,2):(3,)}
    assert all(e[0]+e[1]<=1 for e in U0 if e[2]==1)
    beta = [U0.get(e,(0,))[0] for e in ((0,0,1),(1,0,1),(0,1,1))]

    def bval(g):
        return beta[0]+beta[1]*g[0]+beta[2]*g[1]

    def disc_pair(g):
        return ((bval(g)**2-12*s.peval(U0,(*g,0))[0])%p,)

    dp,_ = r.interpolate(disc_pair,2,10)
    assert all(not any(c) or (e[1]==0 and e[0]<=2) for e,c in dp.items())
    assert dp[(2,0)][0]%p == 5

    hist,retained,results = Counter(),[],[]
    for g1 in range(p):
        for Y in range(p):
            if Y*Y%p != disc_pair((g1,0))[0]:
                continue
            for g2 in range(p):
                v = red((g1,g2,pow(6,-1,p)*(Y-bval((g1,g2)))))
                bo = s.peval(B,v)
                assert not bo[0]%p
                if bo[1]%p:
                    continue
                u,t,aa,bb = high4(P,a,D,N,v)
                assert u%(p*p)==bo[0]%(p*p) and t%p==bo[1]%p
                du,dt = red(grad(U0,v)),red(grad(T0,v))
                assert any(du)
                for j in range(3):
                    vh = r.add(v,r.unit(3,j),p)
                    uh,th,ah,bh = high4(P,a,D,N,vh)
                    assert (uh-u)%(p*p)==p*du[j] and (th-t)%(p*p)==p*dt[j]
                    assert (ah,bh)==(aa,bb)
                J = r.Frame([du,dt],3)
                c = (u//p%p,t//p)
                corr = J.solve(r.negative(c))
                ok = not (aa or bb) and corr is not None
                hist[J.rank,aa,bb,corr is not None] += 1
                results.append((v,J.rank,aa,bb,c,corr is not None))
                if ok:
                    retained.append((v,J.rank))
                if J.rank == 1:
                    assert w==9 and v==red((2,g2,8+4*g2))
                    assert du==(3,6,4) and dt==(1,2,5)
                    assert (c[1]-4*c[0])%p==(1+4*g2)%p and aa==bb==0
                    if g2 in (0,8):
                        j = next(j for j,d in enumerate(du) if d)
                        inv = pow(du[j],-1,p)
                        v1 = r.add(v,r.unit(3,j),-p*c[0]*inv)
                        u1 = high4(P,a,D,N,v1)[0]
                        assert u1%(p*p)==0
                        vf = r.add(v1,r.unit(3,j),-p*p*(u1//(p*p))*inv)
                        direct(P,i,w,base4(a,D,N,vf),N[:2],"rank-one carry",
                               None if g2==8 else (29,1))

    assert sum(hist.values()) == {0:22,1:22,3:22,8:11,9:33,10:11}[w]
    assert Counter(d for v,d in retained) == {
        0:Counter(),1:Counter({2:11}),3:Counter({2:22}),8:Counter({2:11}),
        9:Counter({2:11,1:1}),10:Counter({2:11})}[w]
    if w == 9:
        for j in range(p):
            v = (2,j,8+4*j)
            assert not any(s.peval(B,v)[i]%p for i in (0,1))
            assert red(grad(U0,v))==(3,6,4) and red(grad(T0,v))==(1,2,5)
            u,t,aa,bb = high4(P,a,D,N,v)
            assert (t//p-4*(u//p))%p==(1+4*j)%p
    n9 = sum(hist.values())*p**19
    n10 = sum(p**(22-d) for _,d in retained)
    ledger.append((i,w,X,n9,n10,results))

assert len({entry[2] for entry in ledger}) == 7
print("counts",[x[:2]+x[3:5] for x in ledger])
print("ledger",r.digest(ledger))
