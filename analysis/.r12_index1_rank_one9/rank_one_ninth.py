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
red = lambda x, m=p: tuple(t % m for t in x)
path = Path(sys.argv[1])
for name, digest in r.INPUT_HASHES.items():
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
out = [i for i in range(33) if i not in rows]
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
    nodes = [a for a in r.indices(dim,cut) if r.dot(a,weights) <= cut]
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
    return {a:c for a,c in coeff.items() if any(c) or a == z(dim)},len(nodes)

def point(i,w):
    return (20-i+7*w,75-5*i+4*w,10-i,w,0)

def embed(i,w,h):
    return r.add(point(i,w),h,p)

def line(i):
    return packet(lambda x:r.divide(raw(embed(i,x[0],x[1:]),9)[0],p**3),
                  (1,2,2,2,2,2),8,p**6)

def specialize(H,w):
    P = {}
    for a,c in H.items():
        P[a[1:]] = red(r.add(P.get(a[1:],z(6)),c,w**a[0]),p**6)
    return P

def row(P,j,mod=p):
    return {a:(c[j]//p**j%mod,) for a,c in P.items() if c[j]//p**j%mod}

def restrict(P,a,D,degree):
    return r.interpolate(lambda t:ev(P,r.shift(a,D,t),1),len(D),degree)[0]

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

def normal(P,h,N,k):
    for d in range(1,k+1):
        h = section(P,h,N,d)
    return h

def chart(P):
    a,D,N = z(5),[r.unit(5,j) for j in range(5)],[]
    for j in range(3):
        R = restrict(row(P,j),a,D,(3+j)//2)
        V,rr = quotient(R,len(D),1)
        assert V.rank == 1
        if j < 2:
            assert len(rr) == 1
            assert all(sum(b)<2 or not any(c) for b,c in R.items())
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

def check_source(P,i,w,h,N,label,obstruction=None):
    for d in range(1,6):
        h = section(P,h,N[:min(len(N),6-d)],d)
    _,x = raw(embed(i,w,h),9)
    assert red(x,p*p) == raw(point(i,w),2)[1]
    if obstruction is None:
        assert not any(F(x,p**9))
    else:
        idx,c = obstruction
        assert F(x,p**9) == r.lin([r.unit(33,idx)],(c*p**8,),33)

    old = red(x,p**8)
    assert not any(F(old,p**8))
    f = F(old,p**9)
    carry = r.divide(f,p**8)
    jac = []
    for j in range(32):
        fj = F(r.add(old,r.unit(32,j),p**8),p**9)
        jac.append(r.divide(red(r.add(fj,f,-1),p**9),p**8))
    J = r.Frame(list(zip(*jac)),32)
    assert J.rank == 27
    step = J.solve(r.negative(carry))
    if obstruction is None:
        assert step is not None
        child = r.add(old,step,p**8)
        assert not any(F(child,p**9))
        print(label,"child",child,r.digest(child))
    else:
        assert step is None and carry[idx] == c
        assert r.unit(33,idx) in map(tuple,J.left)
        print(label,"only row",idx,c,x,r.digest(x))

ledger = []
for i in (4,9):
    H,n = line(i)
    assert n == 294
    assert all(c[j]%p**j == 0 for c in H.values() for j in range(6))
    for w in range(p):
        P = specialize(H,w)
        leaves = chart(P)
        good = [(a,D,N,d) for a,D,N,d in leaves if constant(P,3,a,D)==0]
        assert len(leaves) == (1 if i==4 else 2) and len(good) == 1
        a,D,N,der = good[0]
        assert constant(P,4,a,D) == 0
        assert bool(der) == (i == 9)
        X = raw(point(i,w),2)[1]
        assert X == red(r.shift(y,S.right,point(i,w),p),p*p)

        if i == 9:
            T = next_carry(P,3,a,D,N,6)
            assert {b:tuple(c) for b,c in T.items()
                    if any(c) and any(b)} == {(1,0):(7,)}
            g1 = -s.peval(T,z(2))[0]*pow(7,-1,p)%p

            def ninth(g2):
                h = normal(P,r.shift(a,D,(g1,g2)),N,1)
                return (read(P,4,h,1),read(P,5,h))

            expected = (4*(w-1)%p,0)
            assert all(ninth(t) == expected for t in range(7))
            n9 = p**18 if w==1 else 0
            if w in (0,1):
                h = normal(P,r.shift(a,D,(g1,0)),N,2)
                g1 -= p*read(P,3,h,2)*pow(7,-1,p)
                check_source(P,i,w,r.shift(a,D,(g1,0)),N,"simple scalar",
                             None if w else (30,7))
            ledger.append((i,w,X,p**17,n9,expected))
            continue

        def base(v):
            return r.add(r.shift(a,D,v[:2]),N[2],p*v[2])

        def stack(v):
            h = normal(P,base(v),N[:2],3)
            return (read(P,2,h,2,2),read(P,3,h,2),
                    read(P,4,h,1),read(P,5,h))

        B,nodes = packet(stack,(1,1,3),10,p*p)
        assert nodes == 120
        assert all(not c[2]%p and not c[3]%p for c in B.values())
        U = {e:(c[0],) for e,c in B.items() if c[0]}
        U0 = {e:(c[0]%p,) for e,c in B.items() if c[0]%p}
        assert {e:c for e,c in U0.items() if e[2]>=2} == {(0,0,2):(3,)}
        assert all(e[0]+e[1]<=1 for e in U0 if e[2]==1)
        beta = [U0.get(e,(0,))[0] for e in ((0,0,1),(1,0,1),(0,1,1))]

        def bval(g):
            return beta[0]+beta[1]*g[0]+beta[2]*g[1]

        def disc(g):
            return ((bval(g)**2-12*s.peval(U0,(*g,0))[0])%p,)

        dpoly,_ = r.interpolate(disc,2,10)
        assert all(not any(c) or (e[1]==0 and e[0]<=2)
                   for e,c in dpoly.items())
        c0,c1,c2 = [dpoly.get((j,0),(0,))[0]%p for j in range(3)]
        assert c2 == 5
        vertex = -c1*pow(10,-1,p)%p
        assert (disc((vertex,0))[0]==0) == (w in (4,9))

        hist,kept = Counter(),[]
        for g1 in range(p):
            for Y in range(p):
                if Y*Y%p != disc((g1,0))[0]:
                    continue

                def lead(g2):
                    return (g1,g2,pow(6,-1,p)*(Y-bval((g1,g2))))

                critical = Y==0 and g1==vertex
                if critical:
                    vals = (3,1,4) if w==4 else (8,2,7)
                    for g2 in range(p):
                        v = lead(g2)
                        assert s.peval(B,v)[1]%p == vals[0]
                        carry = r.divide(red(s.peval(U,v),p*p),p)[0]
                        assert carry == (vals[1]+vals[2]*g2)%p
                    if w == 9:
                        check_source(P,i,w,base(lead(6)),N[:2],"vertex",(29,8))

                for g2 in range(p):
                    v = lead(g2)
                    assert not s.peval(U0,v)[0]%p
                    der = red(grad(U0,v))
                    assert critical == (not any(der))
                    gate = s.peval(B,v)[1]%p
                    carry = r.divide(red(s.peval(U,v),p*p),p)[0]
                    live = gate==0 and (not critical or carry==0)
                    hist[int(critical),int(live)] += 1
                    if live:
                        kept.append(tuple(red(v)))
                    if live and w==9 and len(kept)==1:
                        j = next(j for j,d in enumerate(der) if d)
                        v = r.add(v,r.unit(3,j),-p*carry*pow(der[j],-1,p))
                        assert not s.peval(U,v)[0]%(p*p)
                        check_source(P,i,w,base(v),N[:2],"regular conic")

        assert hist[1,0] == (11 if w in (4,9) else 0) and hist[1,1] == 0
        assert hist[0,1] == [22,22,0,22,0,0,0,0,11,33,11][w]
        assert sum(hist.values()) == (231 if w in (4,9) else 110)
        n8 = sum(hist.values())*p**17
        n9 = hist[0,1]*p**19+hist[1,1]*p**20
        ledger.append((i,w,X,n8,n9,sorted(hist.items()),kept))

assert len({x[2] for x in ledger}) == 22
print("counts",[(i,w,n8,n9) for i,w,X,n8,n9,*_ in ledger])
print("ledger",r.digest(ledger))
