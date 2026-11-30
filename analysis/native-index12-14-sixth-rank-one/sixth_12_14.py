from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import product
from math import comb, prod
from pathlib import Path
import json
import sys

base = Path(sys.argv[1]).resolve()
for f, h in {
    "replay.py": "bb4e27f261272c3e986d8712aba45461ff90b5120e5bc5b8910dc1839c2d5d0a",
    "frozen/ramified.py": "277f20025fb32d7680c535985fa05588c589bcbc7a845840b0ed08a2f75b0d40",
    "frozen/final_cpp_canonical.json": "9c630bd0d81a8ca9bcf25b1dc37384b2e4f58d2fcdf0056aee3e14ca3ed4c463",
}.items():
    assert sha256((base / f).read_bytes()).hexdigest() == h
sys.path[:0] = [str(base), str(base / "frozen")]
import replay as r
from ramified import residual, k

p = 11
O = (0,) * 5
cat = json.loads((base / "frozen/final_cpp_canonical.json").read_bytes())
assert k == (1740, 1722, 1688, 1362)

def nodes(weights, depth):
    if not weights:
        yield ()
        return
    w, *rest = weights
    for a in range(depth // w + 1):
        for b in nodes(rest, depth - a*w):
            yield (a, *b)

def build(i):
    rows = cat[i][0]
    assert tuple(row[0] for row in rows) == tuple(t % p for t in k)
    x = tuple(t for row in rows for t in row[1:])
    g = 1 if i == 12 else 0
    assert x[g] == (2 if i == 12 else 1)

    def F(y, m):
        y4 = [[k[j]] + list(y[8*j:8*j+8]) for j in range(4)]
        f = tuple(residual(y4, m, twist=1)) + ((y[g]-x[g]) % m,)
        assert len(f) == 33
        return f

    R, x1 = r.initial_chart(F, x)
    pi = R.pivots
    fc = [j for j in range(32) if j not in pi]
    f0 = F(x,p*p)
    step = [r.divide(tuple((a-b) % (p*p) for a,b in
                     zip(F(r.add(x,r.unit(32,j),p),p*p),f0)),p)
            for j in range(32)]
    rs = r.Frame(step,33).pivots
    out = tuple(j for j in range(33) if j not in rs)
    U = r.Frame([[step[j][h] for j in pi] for h in rs],len(pi))
    assert U.rank == R.rank == 27 and out == (14,15,28,29,30,31)
    assert fc == [26 if i == 12 else 27,28,29,30,31]

    P,m = r.interpolate(lambda t:r.matvec(R.left,r.divide(
        F(r.shift(x1,R.right,t,p),p**3),p*p)),5,2)
    D = r.constant_translation(P,5,m)
    assert D.pivots == [0,1]
    assert list(r.axis_roots(P,m,5,D.pivots)) == [
        (u,(u+6 if i==12 else 2*u)%p,0,0,0) for u in range(p)]

    def raw(alpha,v,L):
        u,*s = alpha
        h = r.shift((u,u+6 if i==12 else 2*u,0,0,0),D.right,s)
        head = r.add(tuple(x1[j] for j in fc),r.add(h,v,p),p)
        y = list(x)
        for j,a in zip(fc,head):
            y[j] = a % p**L
        for e in range(1,L):
            q = p**e
            f = F(y,p*q)
            a = U.solve(r.negative(r.divide(tuple(f[j] for j in rs),q)))
            for j,t in zip(pi,a):
                y[j] = (y[j]+q*t) % p**L
        f = F(y,p**L)
        assert not any(f[j] for j in rs)
        return tuple(f[j] for j in out),tuple(y)

    C = {}
    for key in sorted(nodes((1,)*4+(2,)*5,5),key=sum):
        f,_ = raw(key[:4],key[4:],6)
        h = list(f)
        for a in product(*(range(t+1) for t in key)):
            if a != key:
                q = prod(comb(x,y) for x,y in zip(key,a))
                h = [b-q*c for b,c in zip(h,C[a])]
        C[key] = tuple(b % p**6 for b in h)
    assert len(C) == 376
    for e,c in C.items():
        assert all(t % p**3 == 0 for t in c)
        assert all(t % p**4 == 0 for t in c[2:])
        assert all(t % p**5 == 0 for t in c[4:])
        if any(e[4:]):
            assert c[3] % p**5 == c[5] == 0
            if any(e[1:4]):
                assert all(t % p**4 == 0 for t in c)
        if sum(e[4:]) == 2:
            assert all(t % p**4 == 0 for t in c)
            assert all(t % p**5 == 0 for t in c[2:])

    @lru_cache(None)
    def packet(alpha):
        ans = {}
        for key,c in C.items():
            q = prod(comb(v,w) for v,w in zip(alpha,key[:4]))
            if q:
                a = key[4:]
                ans[a] = r.add(ans.get(a,(0,)*6),r.divide(c,p**3),q)
        return ans

    def G(alpha,v):
        f = (0,)*6
        for a,c in packet(alpha).items():
            f = r.add(f,c,prod(comb(x,y) for x,y in zip(v,a)))
        return tuple(t % p**3 for t in f)

    return F,raw,G

def sixth(raw,G,a,J):
    assert tuple(map(tuple,J.left)) == tuple(r.unit(6,j) for j in range(1,6))
    v = J.solve(r.negative(G(a,O)))
    assert v is not None

    def L(z):
        return r.matvec(J.left,r.divide(G(a,r.shift(v,J.right,z)),p))

    P,_ = r.interpolate(L,4,2)
    for e,c in P.items():
        if any(e):
            assert sum(e) == 1 and not any(c[1:])
        else:
            assert not any(c[3:])
    A = r.jacobian(P,(0,)*4,5)
    M = r.Frame(A,4)
    assert M.rank == 1
    z0 = M.solve(r.negative(L((0,)*4)))
    if z0 is None:
        return None

    def section(w):
        z = r.shift(z0,M.right,w)
        u = r.shift(v,J.right,z)
        h = J.solve(r.negative(r.divide(G(a,u),p)))
        return r.add(u,h,p)

    def tail(w):
        return r.divide(G(a,section(w)),p**2)[2:]

    def lift(w):
        u = section(w)
        f = r.divide(G(a,u),p**2)
        b = M.solve(r.negative(f[1:]))
        if b is None:
            return False,raw(a,u,5)[1]
        u = r.shift(u,J.right,b,p)
        d = J.solve(r.negative(r.divide(G(a,u),p**2)))
        return True,raw(a,r.add(u,d,p**2),6)[1]

    Q,_ = r.interpolate(tail,3,2)
    assert all(sum(e) <= 1 and (not any(e) or not any(c[2:]))
               for e,c in Q.items())
    T = r.Frame(r.jacobian(Q,(0,)*3,4),3)
    q = tail((0,)*3)
    w = T.solve(r.negative(q))

    # Held-out original-row check of the transported slope.
    u,b = section((10,9,8)),(2,3,5,7)
    old = raw(a,u,6)[0]
    new = raw(a,r.shift(u,J.right,b,p),6)[0]
    assert old == tuple(p**3*t for t in G(a,u))
    assert tuple((x-y)%p**6 for x,y in zip(new[1:],old[1:])) == \
           tuple(p**5*t for t in r.matvec(A,b))
    return (0 if w is None else p**(15-T.rank)),T.rank,w,lift,q

for i in (12,14):
    F,raw,G = build(i)
    counts,shapes,records,controls = Counter(),Counter(),[],{}
    for u in range(p):
        if u == (8 if i==12 else 1):
            continue
        a = (u,0,0,0)
        b = G(a,O)
        J = r.Frame(list(zip(*[r.add(G(a,r.unit(5,j)),b,-1)
                               for j in range(5)])),5)
        P,m = r.interpolate(lambda s:r.matvec(J.left,G((u,*s),O)),3,3)
        T = r.constant_translation(P,3,m)
        old = list(r.axis_roots(P,m,3,T.pivots))
        assert len(old) == p and len(T.right) == 1
        for s in old:
            for j in range(p):
                a = (u,*r.shift(s,T.right,(j,)))
                ans = sixth(raw,G,a,J)
                if ans is None:
                    continue
                n,t,root,lift,q = ans
                assert (n==0) == (t==0 or q[3]!=0)
                if i==12:
                    assert (t==0) == (u==4)
                    if u==4:
                        j0 = (a[1]-1)//2
                        assert 0<=j0<p and a==(4,1+2*j0,j0,0)
                        assert q==(1,0,0,0)
                        ok,y = lift((0,0,0))
                        assert not ok and not any(F(y,p**5))
                        assert r.divide(F(y,p**6),p**5)[28]==1
                counts[n] += 1
                shapes[t,n>0] += 1
                records.append((raw(a,O,2)[1],n))
                if n and "+" not in controls:
                    ok,y = lift(root)
                    assert ok and not any(F(y,p**6))
                    controls["+"] = (a,root,y)
                if not n and "-" not in controls and (i==14 or t==0):
                    ok,y = lift((0,0,0))
                    assert not ok and not any(F(y,p**5))
                    f = F(y,p**6)
                    row = 28 if i==12 else 31
                    assert r.divide(f,p**5)[row] == (1 if i==12 else 4)
                    for j in range(32):
                        assert F(r.add(y,r.unit(32,j),p**5),p**6)[row] == f[row]
                    controls["-"] = (a,row,f[row]//p**5,y)

    assert len(records)==len({x for x,n in records})=={12:117,14:116}[i]
    assert set(controls)=={"+","-"}
    assert counts=={12:{0:16,p**14:99,p**13:2},14:{0:4,p**14:110,p**13:2}}[i]
    h = r.digest(sorted(records))
    assert h=={
        12:"a05f5c50a564e96a06d1841023932990bb63b2835573d0b24d4c39ce0476487d",
        14:"e8fa28508a7a25bb34cbbb1a0ddc9c8816a97d7bd1e34c193430df688ed2657b",
    }[i]
    print(i,counts,shapes,sum(n for x,n in records),h,controls)
