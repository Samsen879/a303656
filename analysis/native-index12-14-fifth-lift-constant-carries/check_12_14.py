from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import product
from math import comb, prod
from pathlib import Path
import json
import sys

base = Path(sys.argv[1]).resolve()
pins = {
    "replay.py": "bb4e27f261272c3e986d8712aba45461ff90b5120e5bc5b8910dc1839c2d5d0a",
    "frozen/ramified.py": "277f20025fb32d7680c535985fa05588c589bcbc7a845840b0ed08a2f75b0d40",
    "frozen/final_cpp_canonical.json": "9c630bd0d81a8ca9bcf25b1dc37384b2e4f58d2fcdf0056aee3e14ca3ed4c463",
}
for path, expected in pins.items():
    assert sha256((base / path).read_bytes()).hexdigest() == expected
sys.path[:0] = [str(base), str(base / "frozen")]
import replay as r
from ramified import k, residual

p = 11
cat = json.loads((base / "frozen/final_cpp_canonical.json").read_bytes())
O = (0,) * 5

def nodes(weights, degree):
    if not weights:
        yield ()
        return
    w, *rest = weights
    for a in range(degree // w + 1):
        for b in nodes(rest, degree - a * w):
            yield (a, *b)

def field_eval(P, point, m):
    return tuple(sum(c[j] * prod(x**e for x, e in zip(point, a))
                     for a, c in P.items()) % p for j in range(m))

def build(i):
    rows = cat[i][0]
    assert k == (1740, 1722, 1688, 1362)
    assert tuple(row[0] for row in rows) == tuple(t % p for t in k)
    x = tuple(t for row in rows for t in row[1:])
    gauge = {12: 1, 14: 0}[i]
    assert x[gauge] == {12: 2, 14: 1}[i]

    def F(y, m):
        series = [[k[j]] + list(y[8*j:8*j+8]) for j in range(4)]
        return tuple(residual(series, m, twist=1)) + ((y[gauge]-x[gauge]) % m,)

    R, x1 = r.initial_chart(F, x)
    pi = R.pivots
    fc = [j for j in range(32) if j not in pi]
    assert fc == [26 if i == 12 else 27, 28, 29, 30, 31]
    f0 = F(x, p*p)
    step = [r.divide(tuple((a-b) % (p*p) for a,b in
                           zip(F(r.add(x, r.unit(32,j), p), p*p), f0)), p)
            for j in range(32)]
    rs = r.Frame(step, 33).pivots
    out = tuple(j for j in range(33) if j not in rs)
    U = r.Frame([[step[j][h] for j in pi] for h in rs], len(pi))
    assert U.rank == R.rank == 27 and out == (14,15,28,29,30,31)
    P, m = r.interpolate(
        lambda t: r.matvec(R.left, r.divide(F(r.shift(x1,R.right,t,p),p**3),p*p)),
        5, 2)
    D = r.constant_translation(P, 5, m)
    assert D.pivots == [0, 1]
    assert list(r.axis_roots(P,m,5,D.pivots)) == [
        (u, (u+6 if i==12 else 2*u)%p, 0,0,0) for u in range(p)]
    assert tuple(D.right) == {
        12: ((9,5,1,0,0),(1,0,0,1,0),(10,7,0,0,1)),
        14: ((10,5,1,0,0),(1,1,0,1,0),(1,3,0,0,1)),
    }[i]

    def raw(alpha, v, L):
        u, *s = alpha
        a = r.shift((u,u+6 if i==12 else 2*u,0,0,0), D.right, s)
        head = r.add(tuple(x1[j] for j in fc), r.add(a,v,p), p)
        y = list(x)
        for j,t in zip(fc,head):
            y[j] = t % p**L
        for e in range(1,L):
            q = p**e
            f = F(y,p*q)
            h = U.solve(r.negative(r.divide(tuple(f[j] for j in rs),q)))
            for j,t in zip(pi,h):
                y[j] = (y[j]+q*t) % p**L
        f = F(y,p**L)
        assert not any(f[j] for j in rs)
        return tuple(f[j] for j in out), tuple(y)

    C = {}
    for key in sorted(nodes((1,)*4+(2,)*5,4),key=sum):
        f, _ = raw(key[:4],key[4:],5)
        h = list(f)
        for a in product(*(range(v+1) for v in key)):
            if a != key:
                q = prod(comb(x,y) for x,y in zip(key,a))
                h = [b-q*c for b,c in zip(h,C[a])]
        C[key] = tuple(b % p**5 for b in h)
    assert len(C) == 160
    assert all(x % p**3 == 0 for c in C.values() for x in c)
    assert all(x % p**4 == 0 for e,c in C.items() if any(e[1:4])
               and any(e[4:]) for x in c)
    assert all(x % p**4 == 0 for c in C.values() for x in c[2:])
    assert all(c[3] == 0 for e,c in C.items() if any(e[4:]))
    assert all(c[4:] == (0,0) for c in C.values())

    @lru_cache(None)
    def terms(alpha):
        packet = {}
        for key,c in C.items():
            q = prod(comb(v,w) for v,w in zip(alpha,key[:4]))
            if q:
                a = key[4:]
                packet[a] = tuple((x+q*y) % p**2 for x,y in
                                  zip(packet.get(a,(0,)*6),r.divide(c,p**3)))
        return packet

    def G(alpha,v):
        f = [0]*6
        for a,c in terms(alpha).items():
            q = prod(comb(x,y) for x,y in zip(v,a))
            if q:
                f = [x+q*y for x,y in zip(f,c)]
        return tuple(x % p**2 for x in f)

    return x,F,raw,G

def fifth(G, alpha, J):
    v = J.solve(r.negative(G(alpha,O)))
    assert v is not None
    d = len(J.right)

    def gate(z):
        return r.matvec(J.left, r.divide(G(alpha,r.shift(v,J.right,z)),p))

    P,m = r.interpolate(gate,d,2)
    T = r.constant_translation(P,d,m,degrees_from=2)
    A = r.jacobian(P,(0,)*d,m)
    U = r.Frame([tuple(r.dot(row,w)%p for w in T.right) for row in A],
                len(T.right))
    E = {a:r.matvec(U.left,c) for a,c in P.items()}
    roots = list(r.axis_roots(E,len(U.left),d,T.pivots))
    n = len(roots)*p**(len(T.right)-U.rank+10-J.rank)
    return n,roots,T,v,P,U

hashes = {
    12: ("6fb2aaa9814db935e0fc730bf4a1d6308bfcd22ad7b880215373f1c8312a0a06",
         "e1f5af6c46d7c3dcea7622c09b9bf85568bc220e7cea94d7c370478eb31b4972"),
    14: ("299c97494c321d7fcfc1212e25d415579e0ede068ad8109d030c1699bf81644e",
         "f13666c8bec598e2f1d82952e1e033a0acc83715a5925ff419e8fbd45e5fd09c"),
}
for i in (12,14):
    x,F,raw,G = build(i)
    rec, counts, controls = [], Counter(), {}
    for u in range(p):
        al = (u,0,0,0)
        b = G(al,O)
        J = r.Frame(list(zip(*[r.add(G(al,r.unit(5,j)),b,-1)
                               for j in range(5)])),5)
        assert J.rank == (u != (8 if i==12 else 1))
        if J.rank:
            assert tuple(map(tuple,J.left)) == tuple(r.unit(6,j) for j in range(1,6))
        Q,m = r.interpolate(lambda s:r.matvec(J.left,G((u,*s),O)),3,3)
        B = r.constant_translation(Q,3,m)
        assert tuple(B.right) == (((2,1,0),) if i==12 else ((5,1,0),))
        old = list(r.axis_roots(Q,m,3,B.pivots))
        assert len(old) == 11
        for s0 in old:
            for a in range(p):
                al = (u,*r.shift(s0,B.right,(a,)))
                n,roots,T,v,P,U = fifth(G,al,J)
                if J.rank:
                    for e,c in P.items():
                        if any(e):
                            assert sum(e) == 1 and not any(c[1:])
                        else:
                            assert not any(c[3:])
                    assert any(c[0] for e,c in P.items() if any(e))
                    c = field_eval(P,(0,)*len(J.right),5)
                    assert n == (p**12 if c[1:3] == (0,0) else 0)
                else:
                    assert T.rank == 2 and U.rank <= 1
                X = raw(al,O,2)[1]
                counts[J.rank,n] += 1
                rec.append((X,J.rank,n))
                if J.rank and u == 0 and n and "+" not in controls:
                    b0 = roots[0]
                    d = U.solve(r.negative(field_eval(P,b0,len(J.left))))
                    vv = r.shift(v,J.right,r.shift(b0,T.right,d))
                    h = J.solve(r.negative(r.divide(G(al,vv),p)))
                    y = raw(al,r.add(vv,h,p),5)[1]
                    assert len(F(y,p**5)) == 33 and not any(F(y,p**5))
                    assert tuple(z % p**2 for z in y) == X
                    controls["+"] = (al,y)
                if J.rank and u == 0 and not n and "-" not in controls:
                    y = raw(al,v,4)[1]
                    assert len(F(y,p**4)) == 33 and not any(F(y,p**4))
                    f = F(y,p**5)
                    c = r.divide(f,p**4)[29]
                    if c:
                        for j in range(32):
                            yy = r.add(y,r.unit(32,j),p**4)
                            assert F(yy,p**5)[29] == f[29]
                        controls["-"] = (al,c,y)
    assert len(rec) == len({z[0] for z in rec}) == p**3
    assert set(controls) == {"+","-"}
    h = r.digest(sorted(rec)),r.digest(sorted(z[0] for z in rec))
    assert h == hashes[i]
    print(i,x,dict(sorted(counts.items())),sum(n for _,_,n in rec),h,controls)
