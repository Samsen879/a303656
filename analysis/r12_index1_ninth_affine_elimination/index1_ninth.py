from collections import Counter
from functools import lru_cache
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
    rows = [[k[i]]+list(x[8*i:8*i+8]) for i in range(4)]
    return tuple(residual(rows,m,twist=1))+((x[2]-1)%m,)

assert tuple(k) == (1740,1722,1688,1362)
catalog = json.loads((path/"final_cpp_canonical.json").read_bytes())
x0 = tuple(t for row in catalog[1][0] for t in row[1:])
S,y = r.initial_chart(F,x0)
J = s.central_jet(F,x0,p)
cols = S.pivots
rows = r.Frame(list(zip(*J)),33).pivots
free = [i for i in range(32) if i not in cols]
out = [i for i in range(33) if i not in rows]
U = r.Frame([[J[i][j] for j in cols] for i in rows],27)
assert U.rank == 27 and free == [27,28,29,30,31]
assert out == [14,15,28,29,30,31]

def A(u):
    return r.shift((0,0,6,1,2),((0,1,3,1,9),(1,0,3,9,9)),(u,10-u))

def raw(u,h,level):
    x = list(y)
    for j,t in zip(free,r.add(A(u),h,p)):
        x[j] = (y[j]+p*t) % p**level
    for j in range(1,level):
        m = p**j
        f = F(x,p*m)
        step = U.solve(r.negative(r.divide(tuple(f[i] for i in rows),m)))
        for i,t in zip(cols,step):
            x[i] = (x[i]+m*t) % p**level
    f = F(x,p**level)
    assert all(not f[i] for i in rows)
    return tuple(f[i] for i in out),tuple(x)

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
                w = prod(falling[e][j] for e,j in zip(a,b)) % q
                if w:
                    coeff[b] = red(r.add(coeff.get(b,z(width)),c,w),q)
    return {a:c for a,c in coeff.items() if any(c) or a == z(dim)},len(nodes)

H,nodes = packet(lambda a:r.divide(raw(a[0],a[1:],9)[0],p**4),
                 (1,2,2,2,2,2),8,p**5)
assert nodes == 294
i28,i29 = out.index(28),out.index(29)
assert all(c[i29] % p**2 == 0 for c in H.values())
for a,c in H.items():
    degree = sum(a[1:])
    if degree >= 3:
        assert not any(red(c,p**(2*degree-4)))

def specialize(u):
    P = {}
    for a,c in H.items():
        b = a[1:]
        P[b] = red(r.add(P.get(b,z(6)),c,pow(u,a[0],p**5)),p**5)
    return P

def quotient(P,n,m):
    D = r.constant_translation(P,n,m)
    return D,list(r.axis_roots(P,m,n,D.pivots))

def proj(M,v):
    return r.matvec(M.left,v)

W8 = (40721934,179125804,1,92464768,187648529,76536873,144102838,41797305,
      60537474,82858571,102859032,47698713,151181379,183526323,165904211,180611750,
      26509226,142300415,192493504,72983191,19288413,31027890,50897715,141640983,
      126055527,151300156,177798645,63034,26257,2340,1001,1254)

def original_lift(x):
    x = red(x,p**8)
    assert not any(F(x,p**8))
    f = F(x,p**9)
    carry = r.divide(f,p**8)
    jac = []
    for j in range(32):
        fx = F(r.add(x,r.unit(32,j),p**8),p**9)
        jac.append(r.divide(red(r.add(fx,f,-1),p**9),p**8))
    J = r.Frame(list(zip(*jac)),32)
    assert J.rank == 27
    d = J.solve(r.negative(carry))
    if d is None:
        return None,carry,J
    child = r.add(x,d,p**8)
    assert not any(F(child,p**9))
    return child,carry,J

assert r.digest(W8) == "f37aaf57770158a8ebb744303ebd1246ff9f3fe80ba98ef951acc2c4f8e7aba5"
child,carry,J = original_lift(W8)
assert child is None and (carry[14],carry[15]) == (2,6)
assert all(r.unit(33,i) in map(tuple,J.left) for i in (14,15))
print("prior witness obstructed",carry[14],carry[15])

@lru_cache(None)
def pairs(a):
    return tuple((b,tuple(x-y for x,y in zip(a,b)),
                  prod(comb(x,y) for x,y in zip(a,b)))
                 for b in r.indices(5,2)
                 if sum(b) == 2 and all(x >= y for x,y in zip(a,b)))

def packet_B(P,h):
    B = {}
    for a,c in P.items():
        if sum(a) < 2 or not any(red(c,p**3)):
            continue
        for b,d,w in pairs(a):
            w = w*prod(x**e for x,e in zip(h,d)) % p**3
            B[b] = red(r.add(B.get(b,z(6)),c,w),p**3)
    B[z(5)] = r.divide(red(s.peval(P,h),p**5),p*p)
    for j,c in enumerate(s.derivative(P,h)):
        B[r.unit(5,j)] = r.divide(red(c,p**4),p)
    return B

def complement(D,L):
    span = D+L.right
    frame = r.Frame(list(zip(*span)),len(span))
    assert frame.rank == 5-L.rank
    return [span[i] for i in frame.pivots if i >= len(D)]

ledger,seen = [],set()
for u in range(p):
    P = specialize(u)
    Q = {a:red(c) for a,c in P.items() if any(red(c))}
    W,bb = quotient(Q,5,6)
    assert W.rank == 2 and len(bb) == 11
    stats,details = Counter(),[]
    n7 = n8 = n9 = 0
    for b in bb:
        J = r.Frame(list(zip(*s.derivative(Q,b))),5)
        T = {a:proj(J,r.divide(c,p))
             for a,c in s.restrict(P,b,W.right).items()}
        V,ww = quotient(T,len(W.right),len(J.left))
        if J.rank:
            assert J.rank == 1 and V.rank == 1 and len(ww) == 2
            directions = [r.lin(W.right,v,5) for v in V.right]
            for w0 in ww:
                h = r.shift(b,W.right,w0)

                def c29(v):
                    return s.peval(P,r.shift(h,directions,v))[i29]//p**2 % p

                c = c29(z(2))
                assert c and all(c29(v) == c for v in r.indices(2,3))
            continue

        assert V.rank == 2 and len(ww) == 11
        for w0 in ww:
            for v in product(range(p),repeat=len(V.right)):
                h = r.shift(b,W.right,r.shift(w0,V.right,v))
                B = packet_B(P,h)
                B0 = {a:red(c) for a,c in B.items() if any(red(c))}
                D,tt = quotient(B0,5,6)
                n7 += len(tt)*p**(len(D.right)+15)
                for t in tt:
                    L = r.Frame(list(zip(*s.derivative(B0,t))),5)
                    restricted = s.restrict(B,t,D.right)
                    if D.rank == 3:
                        assert L.rank == 2 and r.unit(6,i28) in map(tuple,L.left)
                        assert restricted[z(2)][i28]//p % p
                        assert all(c[i28] % p**2 == 0
                                   for a,c in restricted.items() if any(a))
                        continue

                    assert D.rank == 2 and L.rank in (0,1)
                    E = {a:proj(L,r.divide(c,p)) for a,c in restricted.items()}
                    R,ee = quotient(E,len(D.right),len(L.left))
                    K = complement(D.right,L)
                    for e0 in ee:
                        M = r.Frame(list(zip(*s.derivative(E,e0))),len(D.right))
                        n8 += p**(len(R.right)+20-L.rank)
                        dim = len(R.right)+len(K)

                        def center(f):
                            v = r.shift(e0,R.right,f[:len(R.right)])
                            t0 = r.shift(t,D.right,v)
                            carry = r.divide(red(s.peval(B,t0),p*p),p)
                            eta = L.solve(r.negative(carry))
                            assert eta is not None
                            return r.shift(r.add(t0,eta,p),K,f[len(R.right):],p)

                        def carry2(a):
                            return r.divide(red(s.peval(B,a),p**3),p*p)

                        def G(f):
                            return proj(M,proj(L,carry2(center(f))))

                        if L.rank == 1:
                            assert dim == 3 and M.rank == 1
                            assert all(not any(G(f)) for f in r.indices(dim,4))
                            n9 += p**(dim+len(M.right)+20-L.rank)
                            rank,roots = 0,[z(dim)]
                        else:
                            Gp,_ = r.interpolate(G,dim,2)
                            N,roots = quotient(Gp,dim,len(M.left))
                            rank = N.rank
                            n9 += len(roots)*p**(len(N.right)+len(M.right)+20)
                        stats[L.rank,M.rank,rank,len(roots)] += 1
                        details.append((h,t,e0,L.rank,M.rank,rank,len(roots)))
                        if u == 0 and roots and L.rank not in seen:
                            a = center(roots[0])
                            d = M.solve(r.negative(proj(L,carry2(a))))
                            assert d is not None
                            a = r.shift(a,D.right,d,p)
                            f = L.solve(r.negative(carry2(a)))
                            assert f is not None
                            t9 = r.add(a,f,p*p)
                            residual9,x = raw(u,r.add(h,t9,p),9)
                            assert not any(residual9) and not any(F(x,p**9))
                            independent,_,_ = original_lift(x)
                            assert independent is not None
                            assert red(independent,p**8) == red(x,p**8)
                            assert red(independent,p*p) == red(r.shift(y,S.right,A(u),p),p*p)
                            print("rank",L.rank,"original-Jacobian child",
                                  independent,r.digest(independent))
                            seen.add(L.rank)

    assert stats == {(1,1,0,1):220,(0,1,1,0):44,(0,1,1,1):22,
                     (0,1,1,2):44,(0,0,2,0):11}
    assert (n7,n8,n9) == (31*p**19,31*p**22,30*p**25)
    X = red(r.shift(y,S.right,A(u),p),p*p)
    assert raw(u,z(5),2)[1] == X
    ledger.append((u,X,n7,n8,n9,details))

assert seen == {0,1} and len({w[1] for w in ledger}) == 11
print("nodes",nodes)
print("counts",Counter(w[2:5] for w in ledger))
print("digest",r.digest(ledger))
