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
assert tuple(k) == (1740,1722,1688,1362)
assert next(i for i,x in enumerate(x0) if x) == 2 and x0[2] == 1
S,y = r.initial_chart(F,x0)
J = s.central_jet(F,x0,p)
cols = S.pivots
rows = r.Frame(list(zip(*J)),33).pivots
free = [i for i in range(32) if i not in cols]
out = [i for i in range(33) if i not in rows]
U = r.Frame([[J[i][j] for j in cols] for i in rows],27)
assert U.rank == 27 and free == [27,28,29,30,31]
assert out == [14,15,28,29,30,31]

def raw(a,L):
    x = list(y)
    for j,t in zip(free,a):
        x[j] = (y[j]+p*t)%p**L
    for d in range(1,L):
        m = p**d
        f = F(x,p*m)
        step = U.solve(r.negative(r.divide(tuple(f[j] for j in rows),m)))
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
        unit = prod(factorial(e) for e in a)
        c = red(r.add(z(width),c,pow(unit,-1,q)),q)
        if any(c):
            for b in box:
                w = prod(falling[e][j] for e,j in zip(a,b))%q
                if w:
                    coeff[b] = red(r.add(coeff.get(b,z(width)),c,w),q)
    return {a:c for a,c in coeff.items() if any(c) or a == z(dim)},len(nodes)

G,ng = packet(lambda a:r.divide(raw(a,4)[0],p*p),(1,)*5,3,p*p)
assert ng == 56
bar = {a:red(c) for a,c in G.items() if any(red(c))}
W,old = quotient(bar,5,6)
basis = [(2,7,1,0,0),(7,4,0,1,0),(1,1,0,0,1)]
assert W.rank == 2 and W.right == basis
assert old == [(i,(2*i+5)%p,0,0,0) for i in range(p)]
for i,b in enumerate(old):
    J = r.Frame(list(zip(*s.derivative(bar,b))),5)
    if i == 1:
        assert J.rank == 0
        continue
    assert J.rank == 1

    def carry(v):
        h = r.shift(b,basis,v)
        return r.matvec(J.left,r.divide(red(s.peval(G,h),p*p),p))

    T,_ = r.interpolate(carry,3,3)
    V,rr = quotient(T,3,len(J.left))
    assert V.rank == 2 and V.right == [(0,1,0)] and rr == [(10-i,0,0)]

def point(i,w):
    return (20-i+7*w,75-5*i+4*w,10-i,w,0)

def embed(i,w,h):
    return r.add(point(i,w),h,p)

H,nn = packet(lambda a:r.divide(raw(embed(a[0]+2,a[1],a[2:]),8)[0],p**3),
              (1,1,2,2,2,2,2),7,p**5)
assert nn == 396
assert all(c[j]%p**j == 0 for c in H.values() for j in range(6))

def specialize(i,w):
    P = {}
    for a,c in H.items():
        b = a[2:]
        P[b] = red(r.add(P.get(b,z(6)),c,(i-2)**a[0]*w**a[1]),p**5)
    return P

def row(P,j,mod=p):
    return {a:(c[j]//p**j%mod,) for a,c in P.items() if c[j]//p**j%mod}

def restrict(P,a,D,degree):
    return r.interpolate(lambda q:ev(P,r.shift(a,D,q),1),len(D),degree)[0]

def grad(P,h):
    return tuple(c[0] for c in s.derivative(P,h)) if P else z(5)

def section(P,h,N,digit):
    m = p**digit
    step = z(5)
    for j,d in enumerate(N):
        R = row(P,j,m*p)
        v = r.add(h,step,m)
        c = r.divide(red(s.peval(R,v),m*p),m)[0]
        unit = r.dot(grad(R,v),d)%p
        step = r.add(step,d,-c*pow(unit,-1,p)%p)
    result = r.add(h,step,m)
    assert all(not any(red(s.peval(row(P,j,m*p),result),m*p))
               for j in range(len(N)))
    return result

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
        DD = [r.lin(D,k,5) for k in V.right]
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
        at = section(P,r.shift(a,D,g),N,1)
        return r.divide(red(s.peval(row(P,j,p*p),at),p*p),p)
    return r.interpolate(val,len(D),degree)[0]

def terminal(P,a,D,N):
    directions = D+[N[2]]

    def lift(g,q):
        h = section(P,r.shift(a,D,g),N[:2],1)
        return section(P,r.shift(h,directions,q,p),N[:2],2)

    def val(v):
        h = lift(v[:2],v[2:])
        return (r.divide(red(s.peval(row(P,2,p**3),h),p**3),p**2)[0],
                r.divide(red(s.peval(row(P,3,p*p),h),p*p),p)[0])

    T,n = packet(val,(1,1,3,3,3),7,p)
    assert n == 99
    assert all(not c[1] and not any(a[2:4]) for a,c in T.items())
    assert {a:c for a,c in T.items() if a[4]>=2} == {(0,0,0,0,2):(3,0)}

    def disc(g):
        x = s.peval(T,(*g,0,0,0))[0]
        b = (s.peval(T,(*g,0,0,1))[0]-x-3)%p
        return ((b*b-12*x)%p,)

    Q,_ = r.interpolate(disc,2,8)
    assert all(not any(c) or (a[1]==0 and a[0]<=2) for a,c in Q.items())
    c,b,d = [Q.get((j,0),(0,))[0]%p for j in range(3)]
    assert d == 5
    return T,(c-b*b*pow(4*d,-1,p))%p,lift

def control(i,w,h,live):
    x = red(raw(embed(i,w,h),8)[1],p**7)
    assert not any(F(x,p**7))
    assert red(x,p*p) == raw(point(i,w),2)[1]
    f = F(x,p**8)
    carry = r.divide(f,p**7)
    cols = []
    for j in range(32):
        v = F(r.add(x,r.unit(32,j),p**7),p**8)
        cols.append(r.divide(red(r.add(v,f,-1),p**8),p**7))
    J = r.Frame(list(zip(*cols)),32)
    assert J.rank == 27
    step = J.solve(r.negative(carry))
    assert (step is not None) == live
    print("control",i,w,live,x,r.digest(x))
    if live:
        child = r.add(x,step,p**7)
        assert not any(F(child,p**8))
        print("child",child,r.digest(child))
    return carry,J

ledger = []
for i in range(p):
    if i == 1:
        continue
    for w in range(p):
        P = specialize(i,w)
        leaves = chart(P)
        n6,n7,n8 = len(leaves)*p**14,0,0
        expected = 0 if i in (2,3,7,8,10) else 2 if i in (5,6,9) else 1
        assert len(leaves) == expected
        vals = []
        for a,D,N,der in leaves:
            assert bool(der) == (i != 4)
            c29 = constant(P,3,a,D)
            vals.append(c29)
            if c29:
                continue
            c30 = constant(P,4,a,D)
            if i == 0:
                assert c30 == 8
                n7 += p**16
                if w == 0:
                    h = section(P,section(P,section(P,a,N,1),N[:2],2),N[:1],3)
                    carry,J = control(i,w,h,False)
                    assert carry[30] == 8 and r.unit(33,30) in map(tuple,J.left)
                continue

            assert c30 == 0 and i in (4,9)
            if i == 9:
                n7 += p**16
                T = next_carry(P,3,a,D,N,6)
                assert {b:tuple(c) for b,c in T.items()
                        if any(c) and any(b)} == {(1,0):(7,)}
                n8 += p**17
                continue

            assert not any(any(c) for c in next_carry(P,2,a,D,N[:2],4).values())
            n7 += p**17
            T,delta,lift = terminal(P,a,D,N)
            assert (delta == 0) == (w in (4,9))
            n8 += (21 if delta == 0 else 10)*p**18
            if w == 0:
                g = (0,0)
                assert all(s.peval(T,(*g,0,0,q))[0]%p for q in range(p))
                carry,J = control(i,w,section(P,lift(g,z(3)),N[:1],3),False)
                assert carry[28] == 7 and r.unit(33,28) in map(tuple,J.left)
                g = (2,0)
                q = next(q for q in range(p) if not s.peval(T,(*g,0,0,q))[0]%p)
                h = section(P,section(P,lift(g,(0,0,q)),N[:2],3),N[:1],4)
                control(i,w,h,True)

        if i in (5,6):
            assert len(vals) == 2 and all(vals)
        if i == 9:
            assert len(vals) == 2 and vals.count(0) == 1
        if i in (0,4):
            assert vals == [0]
        X = raw(point(i,w),2)[1]
        assert X == red(r.shift(y,S.right,point(i,w),p),p*p)
        ledger.append((i,w,X,p**5,p**9,p**12,n6,n7,n8))

assert len({rec[2] for rec in ledger}) == 110
print("nodes",nn)
print("counts",Counter(rec[3:] for rec in ledger))
print("parent frame",ledger[0][2],
      red(r.lin(S.right,(-1,-5,-1,0,0),32)),
      red(r.lin(S.right,(7,4,0,1,0),32)))
print("matched parent",next(rec[2] for rec in ledger if rec[:2] == (4,0)))
print("digest",r.digest(ledger))
