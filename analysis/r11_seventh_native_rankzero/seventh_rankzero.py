import json
import sys
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import comb, factorial, prod
from pathlib import Path

import replay as r
import sixth121 as s

p = 11
p2, p3, p4, p5, p6, p7 = (p**i for i in range(2, 8))
W6 = (1,1184960,1566005,97884,198581,1209652,1337182,252032,
      872843,1054919,676703,128760,1144211,1031389,312895,1174800,
      1099336,1378878,1606574,204407,1529024,494875,86141,661034,
      1391184,14046,9700,50,7702,95,1199,132)


def mod(x, q):
    return tuple(v % q for v in x)


def odd(F, X, Y, d):
    a, b = (F(r.add(X,Y,sgn*d*p2),p7) for sgn in (1,-1))
    inv = pow(2*d,-1,p7)
    return r.divide(mod(((u-v)*inv for u,v in zip(a,b)),p7),p2)


def graph7(F, X, rows, cols):
    base = F(X,p7)
    f = r.divide(base,p2)
    jac = []
    for j in range(len(X)):
        Y = r.unit(len(X),j)
        a,b = (odd(F,X,Y,d) for d in (1,2))
        jac.append(mod(((4*u-v)*pow(3,-1,p5) for u,v in zip(a,b)),p5))
    A = list(zip(*jac))
    S = s.UnitSchur(A,p,p5,rows,cols)
    assert len(S.free_cols)==7 and len(S.free_rows)==8
    assert not any(v%p2 for col in S.S for v in col)
    assert not any(v%p2 for v in S.project(f,p5))

    def exact(t):
        y = S.graph(f,t)
        for _ in range(2):
            g = r.divide(F(r.add(X,y,p2),p7),p2)
            fix = s.mv(S.inv,[g[i] for i in rows])
            for j,d in zip(cols,fix):
                y[j] = (y[j]-d)%p5
        x = r.add(X,y,p2)
        g = F(x,p7)
        assert all(g[i]==0 for i in rows)
        return r.divide(S.project(g,p7),p4),mod(x,p7)

    def H2(Y):
        a,b = (F(r.add(X,Y,sgn*p2),p7) for sgn in (1,-1))
        return r.divide(mod(((u+v-2*c)*pow(2,-1,p7)
                             for u,v,c in zip(a,b,base)),p7),p4)

    def jet(t):
        y = S.graph(f,t)
        h = H2(y)
        a,b = (odd(F,X,y,d) for d in (1,2))
        H3 = r.divide(mod(((v-u)*pow(3,-1,p5) for u,v in zip(a,b)),p5),p4)
        u = [0]*len(y)
        for j,d in zip(cols,s.mv(S.inv,[h[i] for i in rows])):
            u[j] = -d%p
        cross = r.add(r.add(H2(r.add(y,u)),h,-1),H2(u),-1)
        linear = S.project(r.add(f,s.mv(A,y)),p5)
        gamma = r.add(r.divide(linear,p2),S.project(h,p3))
        return mod(r.add(gamma,S.project(r.add(H3,cross),p),p2),p3)

    return exact,jet,S.free_cols


def rankzero_reps(P, roots, D, center):
    L = s.plane_basis(roots,D,center)
    e = next(r.unit(7,j) for j in range(7)
             if r.Frame(L+[r.unit(7,j)],7).rank==7)
    assert r.Frame(list(D)+L,7).rank==6

    def gd(t):
        A = list(zip(*s.derivative(P,t)))
        return mod((v for ell in L for v in s.mv(A,ell)),p2)

    b = gd(center)
    cols = [r.divide(mod(r.add(gd(r.add(center,d)),b,-1),p2),p)
            for d in list(D)+[tuple(p*t for t in e)]]
    M = r.Frame(list(zip(*cols)),5)
    z = M.solve(r.negative(r.divide(b,p)))
    assert z is not None and M.rank==3

    def to_t(v):
        return r.add(r.shift(center,D,v[:4]),e,p*v[4])

    def plane(w):
        return to_t(r.shift(z,M.right,w))

    reps = []
    for w in product(range(p),repeat=2):
        v = mod(r.shift(z,M.right,w),p)
        t = to_t(v)
        assert not any(u%p2 for u in s.peval(P,t))
        assert not any(u%p for c in s.derivative(P,t) for u in c)
        assert not any(gd(t))
        reps.append((v,t))
    assert len({v for v,t in reps})==121
    return sorted(reps),L,plane


def cubic(exact, jet):
    @lru_cache(None)
    def at(t):
        G,_ = exact(t)
        assert G==jet(t)
        return G

    packet = []
    for ijk in combinations_with_replacement(range(7),3):
        a = tuple(ijk.count(j) for j in range(7))
        total = [0]*8
        for b in product(*(range(v+1) for v in a)):
            w = (-1)**(3-sum(b))*prod(comb(v,u) for u,v in zip(b,a))
            total = r.add(total,at(b),w)
        c = r.divide(mod(total,p3),p2)
        inv = pow(prod(factorial(v) for v in a),-1,p)
        packet.append((a,mod((x*inv for x in c),p)))
    assert at.cache_info().currsize==120 and all(any(c) for a,c in packet)
    assert packet[0][1]==(9,2,7,0,5,8,0,0)
    h = r.digest(packet)
    assert h=="2a546a342972973e7747395afbb038477f466db95132745b841b3a1826d9b123"
    print("cubic jet grid",120,"nonzero vectors",84)
    print("cubic SHA256",h)


def toys():
    for p in (3,5):
        rows = []
        for a,b,c,d in ((0,0,0,0),(0,1,0,0),(1,0,0,0),(1,0,2,0),(0,0,0,1)):
            pair = []
            for level in (6,7):
                m = p**level
                counts = Counter()
                for y in range(0,m,p*p):
                    x = -y*y % m
                    second = x*y+c*p**6+a*p**4*y+b*p*p*y*y+d*y**3
                    if second%m==0:
                        counts[y//(p*p)%p]+=1
                expected = ({t:p**3 for t in range(p)} if level==6 else
                    {t:p**4 for t in range(p)
                     if ((d-1)*t**3+b*t*t+a*t+c)%p==0})
                assert counts==expected
                pair.append(sum(counts.values()))
            rows.append(tuple(pair))

        quartic = []
        for level in (6,7):
            m = p**level
            n = 0
            for y in range(0,m,p*p):
                for x in range((-y*y//p)%(m//p),m,m//p):
                    z = (x+y*y)%m
                    assert x%(p*p)==z%(p*p)==0
                    assert (p*x+y*y)%m==(z-x-y*y)%m==0
                    n += x*x%m==0
            quartic.append(n)
        assert quartic==[p**5,p**5]
        print("toy",p,rows,"quartic",quartic)
    assert all((x**3-3**4*x)%3**7==0 for x in range(0,3**7,9))


def native(path):
    for name,h in r.INPUT_HASHES.items():
        assert r.sha256((path/name).read_bytes()).hexdigest()==h
    sys.path.insert(0,str(path.resolve()))
    from ramified import k, residual

    catalog = json.loads((path/"final_cpp_canonical.json").read_bytes())
    x0 = tuple(t for row in catalog[76][0] for t in row[1:])

    def F(x,q):
        return tuple(residual([[k[i]]+list(x[8*i:8*i+8]) for i in range(4)],
                              q,twist=1))+((x[0]-1)%q,)

    R,x1 = r.initial_chart(F,x0)
    rows = r.Frame(list(zip(*s.central_jet(F,x0,p))),33).pivots
    cols = R.pivots
    A,B,C = (0,0,1,9,0,3,9),(1,0,0,3,5,4,2),(0,1,3,9,8,7,3)
    records = []
    for alpha in range(p):
        beta = (1+3*alpha)%p
        t0 = r.add(r.add(A,B,alpha),C,beta)
        X = mod(r.shift(x1,R.right,t0,p),p2)
        n,P,roots,D,center,free = s.parent_count(F,X,rows,cols)
        assert n==p**25
        exact,jet,f7 = graph7(F,X,rows,cols)
        assert free==f7
        reps,L,plane = rankzero_reps(P,roots,D,center)
        assert all(not any(exact(plane((u,v)))[0])
                   for u in range(4) for v in range(4-u))
        for v,t in reps:
            G,x = exact(t)
            assert G==jet(t)
            carry = r.divide(G,p2)
            assert not any(carry) and not any(F(x,p7))
            records.append((X,v,carry))

        if alpha==0:
            assert mod(W6,p2)==X and not any(F(W6,p6))
            t = tuple(((W6[j]-X[j])//p2)%p3 for j in free)
            dg = s.derivative(P,t)
            assert not any(v%p for col in dg for v in col)
            assert not any(v%p2 for ell in L for v in s.mv(list(zip(*dg)),ell))
            assert exact(t)[0]==jet(t)==(0,)*8
            J = r.Frame(s.central_jet(F,W6,p),len(W6))
            v = J.solve(r.negative(r.divide(F(W6,p7),p6)))
            assert v is not None and J.rank==25
            w7 = r.add(W6,v,p6)
            assert not any(F(w7,p7))
            bad = r.divide(F(r.add(w7,r.unit(32,1),p6),p7),p6)
            assert bad==(0,4,2,3,2,1,7,8)+(0,)*25
            print("given W6 direct p7",True)
            print("given W6 p7 digits",v)
            print("top-negative first rows",bad[:16])
            cubic(exact,jet)

    h = r.digest(sorted(records))
    assert len(records)==1331
    assert h=="a7ee1285d0261b417f3ae5fa864fad00550bfbdd02ae0f78d45a733b77ee677a"
    print("records",len(records),"survive",len(records))
    print("records SHA256",h)
    print("rank-zero coefficient planes",p,"nodes per plane",10)
    print("N7 rank-zero",len(records)*p**27)


if __name__=="__main__":
    toys()
    native(Path(sys.argv[1]))
