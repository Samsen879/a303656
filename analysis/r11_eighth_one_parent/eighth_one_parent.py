import json
import sys
from itertools import product
from math import comb, factorial, prod
from pathlib import Path

import replay as r
import sixth121 as s
import seventh_rankzero as seven

p = 11
p2, p3, p4, p5, p6, p7, p8 = (p**i for i in range(2, 9))
mod = seven.mod


def raw_native(path):
    for name, h in r.INPUT_HASHES.items():
        assert r.sha256((path/name).read_bytes()).hexdigest() == h
    sys.path.insert(0, str(path.resolve()))
    from ramified import k, residual

    catalog = json.loads((path/"final_cpp_canonical.json").read_bytes())
    x0 = tuple(t for row in catalog[76][0] for t in row[1:])

    def F(x, q):
        return tuple(residual([[k[i]]+list(x[8*i:8*i+8]) for i in range(4)],
                              q, twist=1))+((x[0]-1) % q,)

    R, x1 = r.initial_chart(F, x0)
    A, C = (0,0,1,9,0,3,9), (0,1,3,9,8,7,3)
    X = mod(r.shift(x1, R.right, r.add(A, C), p), p2)
    rows = r.Frame(list(zip(*s.central_jet(F, x0, p))), 33).pivots
    return F, X, rows, R.pivots


def graph8(F, X, rows, cols):
    f0 = F(X, p8)
    f = r.divide(f0, p2)

    def odd(Y, d):
        a, b = (F(r.add(X, Y, sign*d*p2), p8) for sign in (1, -1))
        w = ((u-v)*pow(2*d, -1, p8) for u, v in zip(a, b))
        return r.divide(mod(w, p8), p2)

    jac = []
    for j in range(len(X)):
        a, b = (odd(r.unit(len(X), j), d) for d in (1, 2))
        jac.append(mod(((4*u-v)*pow(3, -1, p6) for u, v in zip(a,b)), p6))
    A = list(zip(*jac))
    S = s.UnitSchur(A, p, p6, rows, cols)
    assert len(S.free_cols) == 7 and len(S.free_rows) == 8
    assert not any(u % p2 for c in S.S for u in c)
    assert not any(u % p2 for u in S.project(f, p6))

    def exact(t):
        y = S.graph(f, t)
        for _ in range(2):
            g = r.divide(F(r.add(X, y, p2), p8), p2)
            u = s.mv(S.inv, [g[i] for i in rows])
            for j, d in zip(cols, u):
                y[j] = (y[j]-d) % p6
        x = r.add(X, y, p2)
        g = F(x, p8)
        assert all(g[i] == 0 for i in rows)
        return r.divide(S.project(g, p8), p4), mod(x, p8)

    def H2(Y):
        a, b = (F(r.add(X, Y, sign*p2), p8) for sign in (1, -1))
        w = ((u+v-2*c)*pow(2, -1, p8) for u, v, c in zip(a,b,f0))
        return r.divide(mod(w, p8), p4)

    def jet(t):
        y = S.graph(f, t)
        h = H2(y)
        a, b = (odd(y, d) for d in (1, 2))
        H3 = r.divide(mod(((v-u)*pow(3,-1,p6) for u,v in zip(a,b)),p6),p4)
        u = [0]*len(y)
        for j, d in zip(cols, s.mv(S.inv, [h[i] for i in rows])):
            u[j] = -d % p2
        cross = r.add(r.add(H2(r.add(y,u)),h,-1),H2(u),-1)
        linear = r.divide(S.project(r.add(f,s.mv(A,y)),p6),p2)
        gamma = r.add(linear, S.project(h,p4))
        return mod(r.add(gamma,S.project(r.add(H3,cross),p2),p2),p4)

    return exact, jet, S.free_cols


def interpol3(fun, d):
    vals = {a:fun(a) for a in r.indices(d,3)}
    m = len(vals[(0,)*d])
    pol = {}
    fall = ((1,),(0,1),(0,-1,1),(0,2,-3,1))
    for a in vals:
        w = (0,)*m
        for b in product(*(range(v+1) for v in a)):
            k = (-1)**(sum(a)-sum(b))*prod(comb(v,u) for v,u in zip(a,b))
            w = r.add(w,vals[b],k)
        inv = pow(prod(factorial(v) for v in a),-1,p4)
        for b in product(*(range(v+1) for v in a)):
            k = inv*prod(fall[v][u] for v,u in zip(a,b))
            pol[b] = r.add(pol.get(b,(0,)*m),w,k)
    return {a:mod(c,p4) for a,c in pol.items()}


def packet(F, X, rows, cols):
    n,P,roots,D,center,free = s.parent_count(F,X,rows,cols)
    exact,jet,f8 = graph8(F,X,rows,cols)
    assert free==f8 and n==p**25
    _,L,plane = seven.rankzero_reps(P,roots,D,center)
    e = next(r.unit(7,j) for j in range(7)
             if r.Frame(L+[r.unit(7,j)],7).rank==7)
    H = [tuple(p*v for v in ell) for ell in L]+[tuple(p2*v for v in e)]

    def g(t):
        val,_ = exact(t)
        assert val==jet(t)
        return val

    G = interpol3(g,7)
    assert all(u%p2==0 for a,c in G.items() if sum(a)==3 for u in c)
    Q2 = {a:c for a,c in G.items() if sum(a)==2}
    Q = s.poly2(lambda eta:r.divide(mod(s.peval(Q2,r.lin(H,eta,7)),p4),p3),7,p)
    Q = {a:c for a,c in Q.items() if sum(a)==2}
    assert all(not any(c) for a,c in Q.items() if a[0]==a[1]==0)
    B = {a:r.divide(c,p3) for a,c in
         interpol3(lambda w:mod(s.peval(G,plane(w)),p4),2).items()}

    def slopes(w, pol=G):
        dg = list(zip(*s.derivative(pol,plane(w))))
        return tuple(v for h in H for v in r.divide(mod(s.mv(dg,h),p4),p3))

    M = s.poly2(slopes,2,p)
    G7 = {a:mod(c,p3) for a,c in G.items()}
    assert M==s.poly2(lambda w:slopes(w,G7),2,p)
    return exact,H,plane,B,M,Q


def proof(path):
    F,X,rows,cols = raw_native(path)
    exact,H,plane,B,L,Q = packet(F,X,rows,cols)

    def K(w,eta):
        coeff = s.peval(L,w)
        M = [coeff[j:j+8] for j in range(0,len(coeff),8)]
        return mod(r.add(r.add(s.peval(B,w),r.lin(M,eta,8)),s.peval(Q,eta)),p)

    def heads(u,v):
        return (2-3*v,3+6*u-v),(2+4*u-3*v,3+3*u-v)

    for u,v,a,b,*tail in r.indices(9,3):
        assert K((u,v),(a,b,*tail))[3]==6*(b-2*a+1-6*u-5*v)**2%p
    for u,v,a,*tail in r.indices(8,3):
        b = 2*a-1+6*u+5*v
        assert K((u,v),(a,b,*tail))[1]==9*(a-2+3*v)*(a-2-4*u+3*v)%p
    for u,v,*tail in r.indices(7,3):
        C = (3+8*v+9*u+2*u*v+9*u*u,5+10*v+7*u+10*u*v+u*u)
        for i,W in enumerate(((5,9,4,1,6),(2,6,4,8,8))):
            eta = heads(u,v)[i]+tuple(tail)
            assert K((u,v),eta)==(u*(C[i]+r.dot(W,tail))%p,)+(0,)*7

    for eta,live in (((2,3,0,0,0,0,0),True),((0,)*7,False)):
        t = r.shift(plane((0,0)),H,eta)
        G,x8 = exact(t)
        x7 = mod(x8,p7)
        assert not any(F(x7,p7))
        c = r.divide(G,p3)
        J = r.Frame(s.central_jet(F,x7,p),32)
        obstruction = r.matvec(J.left,r.divide(F(x7,p8),p7))
        assert J.rank==25 and c==K((0,0),eta)
        assert (not any(obstruction))==live
        if live:
            assert not any(F(x8,p8))
        print("same base",eta,"carry",c,"raw left",obstruction,
              "x hash",r.digest(x8 if live else x7))

    W6 = seven.W6
    J = r.Frame(s.central_jet(F,W6,p),32)
    d = J.solve(r.negative(r.divide(F(W6,p7),p6)))
    W7 = r.add(W6,d,p6)
    assert not any(F(W7,p7))
    assert F(W7,p8)[15]==4*p7
    assert all(F(r.add(W7,r.unit(32,j),p7),p8)[15]==4*p7 for j in range(32))
    print("published W7 row 15 carry",4,"no eighth lift")

    records = []
    for u,v in product(range(p),repeat=2):
        head = sorted({mod(a,p) for a in heads(u,v)})
        rank = int(u!=0)
        good = [(a,rank) for a in head]
        records.append(((u,v),K((u,v),(0,)*7),good,len(good)*p**(5-rank)))
    h = r.digest(records)
    assert h=="9afaf184fa9ac72071ca7fcfbcf908b07598fd7208938292e26a429d8b223800"
    hashes = [r.digest(sorted(poly.items())) for poly in (B,L,Q)]
    assert hashes==[
        "623f2b039834c007058a098536e2f866560ed20cac2f2aeeb8b451fae51ffc28",
        "afa311aceeefb3f442e08c825bb01a8e310f83747e74f9fbea326e5d924a4b95",
        "66525c5cdbbf66cf5c65c6531ffeec0aefa6b87115f70dcf72d8ab09b4696c82",
    ]
    print("packet",*hashes)
    n = sum(z[-1] for z in records)
    assert n==31*p**5
    print("counts",110,2*p**4,11,p**5,"N8",n*p**27,"records SHA256",h)


def toys():
    for p in (3,5):
        counts = []
        for delta in range(5):
            pair = []
            for j in (7,8):
                m, n = p**j, 0
                for y in range(0,m,p*p):
                    x = -y*y%m
                    gains = (0,p**7,p**5*y,p**3*y*y,p*y**3)
                    n += (x*y+y**3+gains[delta])%m==0
                pair.append(n)
            counts.append(tuple(pair))
        assert counts==[(p**5,p**6),(p**5,0)]+[(p**5,p**5)]*3
        split = []
        for j in (7,8):
            m = p**j
            split.append(sum(((-y*y%m)*y+y**3+p*y*y)%m==0
                             for y in range(0,m,p**3)))
        assert split==[p**4,p**4]
        print("toy",p,counts,"split",split)


if __name__=="__main__":
    toys()
    proof(Path(sys.argv[1]))
