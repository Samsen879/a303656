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
sys.path.insert(0, str(path))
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
i28,i29 = out.index(28),out.index(29)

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

def positive_packet(fun,weights,cut,q):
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

def packet(fun, weights, cut, q):
    coeff, nodes = positive_packet(lambda point: fun(tuple(-x for x in point)), weights, cut, q)
    return {a: red(v if sum(a)%2==0 else tuple(-x for x in v), q) for a,v in coeff.items()}, nodes

H,nodes = packet(lambda a:r.divide(raw(a[0],a[1:],11)[0],p**4),
                 (1,2,2,2,2,2),10,p**7)
assert nodes == 672
assert all(c[i29] % p**2 == 0 for c in H.values())
for a,c in H.items():
    degree = sum(a[1:])
    if degree >= 3:
        assert not any(red(c,p**(2*degree-4)))

def specialize(u):
    P = {}
    for a,c in H.items():
        b = a[1:]
        P[b] = red(r.add(P.get(b,z(6)),c,pow(u,a[0],p**7)),p**7)
    return P

def quotient(P,n,m):
    D = r.constant_translation(P,n,m)
    return D,list(r.axis_roots(P,m,n,D.pivots))

def proj(M,v):
    return r.matvec(M.left,v)

@lru_cache(None)
def hasse_terms(a,d):
    return tuple((b,tuple(x-y for x,y in zip(a,b)),
                  prod(comb(x,y) for x,y in zip(a,b)))
                 for b in r.indices(5,d)
                 if sum(b) == d and all(x >= y for x,y in zip(a,b)))

def hasse(P,h,d,mod):
    Q = {}
    for a,c in P.items():
        if sum(a) < d or not any(red(c,mod)):
            continue
        for b,exp,w in hasse_terms(a,d):
            w = w*prod(x**e for x,e in zip(h,exp)) % mod
            Q[b] = red(r.add(Q.get(b,z(6)),c,w),mod)
    return Q

def packet_B(P,h):
    B = hasse(P,h,2,p**5)
    for a,c in hasse(P,h,3,p**4).items():
        if any(c):
            B[a] = r.add(z(6),c,p)
    B[z(5)] = r.divide(red(s.peval(P,h),p**7),p*p)
    for j,c in enumerate(s.derivative(P,h)):
        B[r.unit(5,j)] = r.divide(red(c,p**6),p)
    return B

def complement(D,L):
    span = D+L.right
    frame = r.Frame(list(zip(*span)),len(span))
    assert frame.rank == 5-L.rank
    return [span[i] for i in frame.pivots if i >= len(D)]

def original_lift(x):
    x = red(x,p**10)
    assert not any(F(x,p**10))
    f = F(x,p**11)
    carry = r.divide(f,p**10)
    jac = []
    for j in range(32):
        fx = F(r.add(x,r.unit(32,j),p**10),p**11)
        jac.append(r.divide(red(r.add(fx,f,-1),p**11),p**10))
    J = r.Frame(list(zip(*jac)),32)
    assert J.rank == 27
    d = J.solve(r.negative(carry))
    if d is None:
        return None,carry,J
    child = r.add(x,d,p**10)
    assert not any(F(child,p**11))
    return child,carry,J

xdouble = (25414084707,7003910826,1,19814416182,24069498026,12270480063,
           129590945,4264275015,3170753055,3371080761,19643851679,22306151468,
           16736440960,3918835406,20393941755,13470974176,17620216929,10391944094,
           3826088898,5010241176,9484593757,10050717361,2521940476,14780788231,
           22753002287,7559634177,6273138434,1307519,4477121,633234,1001,34529)
xsimple = (20431357100,17239433926,1,22102107038,7463287174,12044533496,
           22351928346,10149758696,1919943143,20995105982,3490614733,6571994513,
           12830503001,5136455502,21808484632,14275831207,21232737269,12487015292,
           5723948488,22721493482,7261536261,8893623159,23802916148,10144052743,
           16547326591,22887250492,801337539,2686435,5738909,810257,12980,9240)
for name,x,want,digest in (
    ("double",xdouble,3,"9c054a7e7445a55742a5c7fdcd27314546aafbccf35f361eb4960210ac848f35"),
    ("simple",xsimple,6,"5fa3a729395d281ecf88eed87ab7f2f98a830285cf7613cf0cd2aee6275a3f4d")
):
    assert r.digest(x) == digest
    child,carry,J = original_lift(x)
    assert child is None and carry[28] == want
    assert r.unit(33,28) in map(tuple,J.left)
    print("prior",name,"row 28",carry[28])

ledger,found = [],False
for u in range(p):
    P = specialize(u)
    Q = {a:red(c) for a,c in P.items() if any(red(c))}
    W,bb = quotient(Q,5,6)
    assert W.rank == 2 and len(bb) == 11
    stats,tenth,blocked,details = Counter(),Counter(),Counter(),[]
    n7 = n8 = n9 = n10 = 0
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

                        def first_digit(f):
                            v = r.shift(e0,R.right,f[:len(R.right)])
                            return r.shift(t,D.right,v)

                        def center(f):
                            t0 = first_digit(f)
                            c = r.divide(red(s.peval(B,t0),p*p),p)
                            eta = L.solve(r.negative(c))
                            assert eta is not None
                            return r.shift(r.add(t0,eta,p),K,f[len(R.right):],p)

                        def carry2(a):
                            return r.divide(red(s.peval(B,a),p**3),p*p)

                        def G(f):
                            return proj(M,proj(L,carry2(center(f))))

                        if L.rank:
                            assert dim == 3 and M.rank == 1
                            assert all(not any(G(f)) for f in r.indices(dim,4))
                            n9 += p**(dim+len(M.right)+20-L.rank)
                            stats[1,1,0,1] += 1
                            assert all(c[i29] % p**3 == 0 for c in B.values())

                            def row29(f):
                                v = r.shift(e0,R.right,f)
                                return s.peval(B,r.shift(t,D.right,v))[i29]//p**3 % p

                            c = row29(z(len(R.right)))
                            assert c and all(row29(f) == c
                                             for f in r.indices(len(R.right),3))
                            tenth["row29"] += 1
                            details.append((h,t,e0,1,1,0,1,c))
                            continue

                        Gp,_ = r.interpolate(G,dim,2)
                        N,roots = quotient(Gp,dim,len(M.left))
                        n9 += len(roots)*p**(len(N.right)+len(M.right)+20)
                        stats[0,M.rank,N.rank,len(roots)] += 1
                        details.append((h,t,e0,0,M.rank,N.rank,len(roots)))
                        for q0 in roots:
                            assert len(N.right) == len(M.right) == 2
                            grad = s.derivative(Gp,q0)
                            C = r.Frame(list(zip(*grad[len(R.right):])),len(K))
                            assert C.rank == r.Frame(list(zip(*grad)),dim).rank

                            def tau(f):
                                a = center(r.shift(q0,N.right,f[:2]))
                                d = M.solve(r.negative(proj(L,carry2(a))))
                                assert d is not None
                                return r.shift(a,D.right,r.shift(d,M.right,f[2:]),p)

                            def projected_ten(f):
                                c = r.divide(red(s.peval(B,tau(f)),p**4),p**3)
                                return proj(C,proj(M,c))

                            P4,nn = packet(projected_ten,(1,1,2,2),4,p)
                            assert nn == 30
                            if C.rank:
                                assert C.rank == 1 and not any(any(c) for c in P4.values())
                                tenth["simple"] += 1
                            else:
                                columns = [P4.get(r.unit(4,j),z(len(C.left)))
                                           for j in (2,3)]
                                linear = r.Frame(list(zip(*columns)),2)
                                assert linear.rank == 1
                                assert all(not any(proj(linear,c)) for c in P4.values())
                                assert all(sum(a) < 2 or not any(a[2:]) or not any(c)
                                           for a,c in P4.items())
                                tenth["double"] += 1
                            n10 += p**27

                            assert all(c[i28] % p**3 == 0 for c in B.values())
                            R28 = {a:(c[i28]//p**3,) for a,c in B.items() if c[i28]}

                            def t0(g):
                                return first_digit(r.shift(q0,N.right,g))

                            def r28(g):
                                return r.divide(red(s.peval(R28,t0(g)),p*p),p)[0]

                            assert all(not any(red(tuple(col[0] for col in
                                           s.derivative(R28,t0(g)))))
                                       for g in r.indices(2,2))
                            c = r28(z(2))
                            assert c and all(r28(g) == c for g in r.indices(2,3))
                            blocked[C.rank,c] += 1
                            details.append((q0,C.rank,c))

                            if u == 0 and C.rank == 1 and not found:
                                T0 = tau(z(4))
                                J1 = r.Frame(list(zip(*(r.divide(red(a,p*p),p)
                                             for a in s.derivative(B,T0)))),5)
                                d = r.divide(red(s.peval(B,T0),p**5),p**3)
                                a = J1.solve(r.negative(d))
                                assert J1.rank == 2 and a is not None
                                T1 = r.add(T0,a,p*p)
                                carry4 = r.divide(red(s.peval(B,T1),p**5),p**4)
                                target = r.lin([r.unit(6,i28)],(c,),6)
                                b1 = J1.solve(r.add(target,carry4,-1))
                                assert b1 is not None
                                _,x = raw(u,r.add(h,r.add(T1,b1,p**3),p),11)
                                assert not any(F(x,p**10))
                                assert F(x,p**11) == r.lin([r.unit(33,28)],(c*p**10,),33)
                                child,check,J = original_lift(x)
                                assert child is None and check[28] == c
                                assert r.unit(33,28) in map(tuple,J.left)
                                assert red(x,p*p) == red(r.shift(y,S.right,A(u),p),p*p)
                                print("all rows except 28",c,x,r.digest(x))
                                found = True

    assert stats == {(1,1,0,1):220,(0,1,1,0):44,(0,1,1,1):22,
                     (0,1,1,2):44,(0,0,2,0):11}
    assert tenth == {"row29":220,"simple":88,"double":22}
    assert blocked == {(1,2):22,(1,5):22,(1,6):22,(1,9):22,(0,3):11,(0,8):11}
    assert (n7,n8,n9,n10) == (31*p**19,31*p**22,30*p**25,10*p**28)
    X = red(r.shift(y,S.right,A(u),p),p*p)
    assert raw(u,z(5),2)[1] == X
    ledger.append((u,X,n7,n8,n9,n10,0,details))

assert found and len({w[1] for w in ledger}) == 11
print("nodes",nodes)
print("counts",Counter(w[2:7] for w in ledger))
print("digest",r.digest(ledger))
