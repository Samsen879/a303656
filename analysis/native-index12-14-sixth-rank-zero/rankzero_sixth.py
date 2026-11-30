from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import product
from math import comb, prod
from pathlib import Path
import json
import sys

base = Path(sys.argv[1]).resolve()
for f,h in {
    "replay.py": "bb4e27f261272c3e986d8712aba45461ff90b5120e5bc5b8910dc1839c2d5d0a",
    "frozen/ramified.py": "277f20025fb32d7680c535985fa05588c589bcbc7a845840b0ed08a2f75b0d40",
    "frozen/final_cpp_canonical.json": "9c630bd0d81a8ca9bcf25b1dc37384b2e4f58d2fcdf0056aee3e14ca3ed4c463",
}.items():
    assert sha256((base/f).read_bytes()).hexdigest() == h
sys.path[:0] = [str(base), str(base/"frozen")]
import replay as r
from ramified import residual,k

p = 11
O = (0,)*5
cat = json.loads((base/"frozen/final_cpp_canonical.json").read_bytes())
assert k == (1740,1722,1688,1362)

def nodes(weights,depth):
    if not weights:
        yield ()
        return
    w,*rest = weights
    for a in range(depth//w+1):
        for b in nodes(rest,depth-w*a):
            yield (a,*b)

def build(i):
    rows = cat[i][0]
    assert tuple(row[0] for row in rows) == tuple(t%p for t in k)
    x = tuple(t for row in rows for t in row[1:])
    g = 1 if i==12 else 0
    assert x[g] == (2 if i==12 else 1)

    def F(y,m):
        f = residual([[k[j]]+list(y[8*j:8*j+8]) for j in range(4)],
                     m,twist=1)
        return tuple(f)+((y[g]-x[g])%m,)

    R,x1 = r.initial_chart(F,x)
    pi = R.pivots
    fc = [j for j in range(32) if j not in pi]
    f0 = F(x,p*p)
    cols = [r.divide(tuple((a-b)%(p*p) for a,b in
                    zip(F(r.add(x,r.unit(32,j),p),p*p),f0)),p)
            for j in range(32)]
    rs = r.Frame(cols,33).pivots
    out = tuple(j for j in range(33) if j not in rs)
    U = r.Frame([[cols[j][h] for j in pi] for h in rs],len(pi))
    assert U.rank==R.rank==27 and out==(14,15,28,29,30,31)

    P,m = r.interpolate(lambda t:r.matvec(R.left,r.divide(
        F(r.shift(x1,R.right,t,p),p**3),p*p)),5,2)
    D = r.constant_translation(P,5,m)
    assert D.pivots==[0,1]
    assert list(r.axis_roots(P,m,5,D.pivots))==[
        (u,(u+6 if i==12 else 2*u)%p,0,0,0) for u in range(p)]

    def raw(alpha,v,L):
        u,*s = alpha
        a = r.shift((u,u+6 if i==12 else 2*u,0,0,0),D.right,s)
        head = r.add(tuple(x1[j] for j in fc),r.add(a,v,p),p)
        y = list(x)
        for j,t in zip(fc,head):
            y[j] = t%p**L
        for e in range(1,L):
            q = p**e
            f = F(y,p*q)
            h = U.solve(r.negative(r.divide(tuple(f[j] for j in rs),q)))
            for j,t in zip(pi,h):
                y[j] = (y[j]+q*t)%p**L
        f = F(y,p**L)
        assert not any(f[j] for j in rs)
        return tuple(f[j] for j in out),tuple(y)

    C = {}
    for e in sorted(nodes((1,)*4+(2,)*5,5),key=sum):
        h,_ = raw(e[:4],e[4:],6)
        for a in product(*(range(t+1) for t in e)):
            if a!=e:
                h = r.add(h,C[a],-prod(comb(x,y) for x,y in zip(e,a)))
        C[e] = tuple(t%p**6 for t in h)
    assert len(C)==376
    for e,c in C.items():
        assert all(t%p**3==0 for t in c)
        if sum(e[4:])==2 or (any(e[1:4]) and any(e[4:])):
            assert all(t%p**4==0 for t in c)

    @lru_cache(None)
    def packet(alpha):
        ans = {}
        for e,c in C.items():
            q = prod(comb(x,y) for x,y in zip(alpha,e[:4]))
            if q:
                a = e[4:]
                ans[a] = r.add(ans.get(a,(0,)*6),r.divide(c,p**3),q)
        return ans

    def G(alpha,v):
        f = (0,)*6
        for a,c in packet(alpha).items():
            f = r.add(f,c,prod(comb(x,y) for x,y in zip(v,a)))
        return tuple(t%p**3 for t in f)

    return F,raw,G

def blocks(fun,d,P=None,m=None):
    if P is None:
        P,m = r.interpolate(fun,d,2)
    T = r.constant_translation(P,d,m,degrees_from=2)
    A = r.jacobian(P,(0,)*d,m)
    U = r.Frame([tuple(r.dot(row,w)%p for w in T.right) for row in A],
                len(T.right))
    E = {a:r.matvec(U.left,c) for a,c in P.items()}
    for t in r.axis_roots(E,len(U.left),d,T.pivots):
        z = U.solve(r.negative(fun(t)))
        yield r.shift(t,T.right,z),[r.lin(T.right,w,d) for w in U.right],P,T.rank,U.rank

def ambient(F,y):
    f = F(y,p**6)
    q = r.divide(f,p**5)
    cols = [r.divide(tuple((a-b)%p**6 for a,b in zip(
             F(r.add(y,r.unit(32,j),p**5),p**6),f)),p**5) for j in range(32)]
    A = r.Frame(list(zip(*cols)),32)
    h = A.solve(r.negative(q))
    if h is not None:
        assert not any(F(r.add(y,h,p**5),p**6))
        return h,None
    w = next(w for w in A.left if r.dot(w,q)%p)
    return None,([(j,t) for j,t in enumerate(w) if t],r.dot(w,q)%p)

for i,u in ((12,8),(14,1)):
    F,raw,G = build(i)
    a = (u,0,0,0)
    b = G(a,O)
    J = r.Frame(list(zip(*[r.add(G(a,r.unit(5,j)),b,-1)
                           for j in range(5)])),5)
    assert J.rank==0
    P,m = r.interpolate(lambda s:r.matvec(J.left,G((u,*s),O)),3,3)
    T = r.constant_translation(P,3,m)
    old = list(r.axis_roots(P,m,3,T.pivots))
    assert len(old)==p and len(T.right)==1
    tables,shapes,records,ctl = Counter(),Counter(),[],{}
    for s in old:
        for a in range(p):
            al = (u,*r.shift(s,T.right,(a,)))
            def Q(v):
                return r.divide(G(al,v),p)
            def lead(v):
                return tuple(t%p for t in Q(v))

            k5=k6=0
            local = Counter()
            for v,N,P,t,e in blocks(lead,5):
                assert t==2 and e<=1
                B = r.Frame(r.jacobian(P,v,6),5)
                d = len(N)
                k5 += p**d
                def carry(w):
                    return r.matvec(B.left,r.divide(Q(r.shift(v,N,w)),p))

                CP,m = r.interpolate(carry,d,2)
                roots = 0
                for w,NN,_,_,_ in blocks(carry,d,CP,m):
                    roots += p**len(NN)
                    if "+" not in ctl:
                        vv = r.shift(v,N,w)
                        h = B.solve(r.negative(r.divide(Q(vv),p)))
                        y = raw(al,r.add(vv,h,p),6)[1]
                        assert len(F(y,p**6))==33 and not any(F(y,p**6))
                        assert ambient(F,tuple(t%p**5 for t in y))[0] is not None
                        ctl["+"] = (al,v,w,y)
                if roots<p**d and "-" not in ctl:
                    w = next(w for w in product(range(p),repeat=d) if any(carry(w)))
                    y = raw(al,r.shift(v,N,w),5)[1]
                    assert len(F(y,p**5))==33 and not any(F(y,p**5))
                    h,cert = ambient(F,y)
                    assert h is None and cert==({12:[(14,1)],14:[(28,1)]}[i],
                                               2 if i==12 else 3)
                    ctl["-"] = (al,v,w,cert,y)
                shapes[e,B.rank,d,max(map(sum,CP),default=-1),roots] += 1
                local[B.rank,roots] += 1
                k6 += p**(10-B.rank)*roots
            if k5:
                records.append((raw(al,O,2)[1],k5,k6,
                                sorted((a,b,c) for (a,b),c in local.items())))
                tables[k5,k6] += 1

    assert len(records)==len({z[0] for z in records})=={12:77,14:66}[i]
    assert ctl["+"][0]==ctl["-"][0]
    assert tables=={
        12:{(22*p*p,0):33,(22*p*p,p**11):22,(p**4,p**12):11,(p**3,p**11):11},
        14:{(22*p*p,0):33,(22*p*p,p**11):22,(p**4,21*p**11):11},
    }[i]
    h = r.digest(sorted(records))
    assert h=={
        12:"98606f8a395e11d25aea843da18ed76c5e3033fbc6bbbc4ab81342b18222a747",
        14:"a3089b8bf2ad5c2eb0a61479f70b985f7cab19d93cf41ed9ee6a4b878d1aec2d",
    }[i]
    print(i,tables,shapes,sum(z[2] for z in records),h,ctl)
