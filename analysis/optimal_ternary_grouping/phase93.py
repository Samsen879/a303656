from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import isqrt, prod
from random import Random


def powers(p,H):
    out = [1]
    while out[-1]*p<=H:
        out.append(out[-1]*p)
    return out


def lower(H):
    return sorted({x+y for x,y in product(powers(3,H),powers(5,H)) if x+y<H})


def bad3(a,h,e):
    r = (a-h)%3**e
    if r==0:
        return False
    v = 0
    while r%3==0:
        r //= 3
        v += 1
    return v%2==1


def hit(a,h,p):
    return (a-h)%p==0 and (a-h)%(p*p)!=0


def survive(H,h,p):
    z = (H-h)%(p*p)
    m = p*p-p+1
    return F(m-(p-1 if z%p else int(z!=0)),m)


def gain(W,a,e):
    return sum(w for h,w in W.items() if bad3(a,h,e))


def choose3(H,W,e,depth=0,prefix=0):
    assert 0<=prefix<3**depth and depth<=e and not bad3(prefix,H,depth)
    M = 3**e
    S = [(h,w) for h,w in W.items() if h%3**depth==prefix]

    def visit(j,a,L,tight):
        if not L:
            r = H%M if tight and bad3(a,H,e) else a
            return 0,r
        if j==e:
            return 0,a
        q = 3**j
        G = [[],[],[]]
        for h,w in L:
            G[h//q%3].append((h,w))
        T = [sum(w for h,w in g) for g in G]
        z = sum(T)
        opts = []
        for b in range(3):
            keep = tight and b==H//q%3
            if j%2 and tight and not keep:
                continue
            value,r = visit(j+1,a+b*q,G[b],keep)
            opts.append((value+(z-T[b] if j%2 else 0),-r))
        v,r = max(opts)
        return v,-r

    v,r = visit(depth,prefix,S,prefix==H%3**depth)
    v += gain(W,prefix,depth)
    assert r%3**depth==prefix and not bad3(r,H,e) and gain(W,r,e)==v
    return v,r


def periodic(x,base,m):
    out,r = [x],x*base%m
    while r!=x:
        out.append(r)
        r = r*base%m
    return out


def orbit_check():
    H,a,p,e = 2312,4,7,2
    m = 3**e*p*p
    X = periodic(pow(3,e,m),3,m)
    Y = periodic(1,5,m)
    assert (len(X),len(Y))==(42,42)
    T = Counter((x+y)%m for x,y in product(X,Y))
    V = len(X)*len(Y)
    A=B=C=F(0)
    baseline = survive(H,H+1,p)
    for h,mass in T.items():
        g = int(not bad3(a,h,e))
        delta = survive(H,h,p)/baseline-1
        A += mass*g
        B += mass*delta
        C += mass*g*delta
    assert (A/V,B/V,C/V)==(F(2,3),F(5,259),F(3,259))
    assert C/V-A*B/(V*V)==-F(1,777)
    print('periodic covariance',C/V-A*B/(V*V))


def outer(H,S,P):
    W = {h:prod(survive(H,h,p) for p in P) for h in S}
    rows = []
    for p in P:
        old = sum(W.values())
        W = {h:w/survive(H,h,p) for h,w in W.items()}
        G = defaultdict(lambda:defaultdict(F))
        for h,w in W.items():
            G[h%p][h%(p*p)] += w

        def score(a):
            return sum(w for h,w in W.items() if hit(a,h,p))

        a0 = H%(p*p)
        best = (score(a0),-a0)
        for b,T in G.items():
            if b==H%p:
                continue
            if len(T)<p:
                a = next(b+i*p for i in range(p) if b+i*p not in T)
            else:
                a = min(T,key=lambda t:(T[t],t))
            best = max(best,(sum(T.values())-T.get(a,0),-a))
        v,a = best[0],-best[1]
        assert v==max(score(b) for b in range(p*p) if not hit(b,H,p))
        before = len(W)
        W = {h:w for h,w in W.items() if not hit(a,h,p)}
        rows.append((p,a,before-len(W)))
        assert sum(W.values())<=old
    return rows,tuple(W)


def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))


def crt(R,M):
    P = prod(M)
    return sum(r*(P//m)*pow(P//m,-1,m) for r,m in zip(R,M,strict=True))%P


def coordinates(r,m,p=1):
    X = {x*x%m:x for x in range(m) if p==1 or x%p}
    return next((X[(r-y*y)%m],y) for y in range(m) if (r-y*y)%m in X)


def finish(H,a,rows,K):
    q = max(p for p,b,t in rows)+4
    Q = {}
    for h in K:
        while q<=2*len(K) or not prime(q) or (H-h)%q==0:
            q += 4
        Q[q] = h
        q += 4
    M = [81,*[p*p for p,b,t in rows],*Q]
    Z = [coordinates(a-H,81)]
    Z += [coordinates(b-H,p*p) for p,b,t in rows]
    Z += [coordinates(h-H,p,p) for p,h in Q.items()]
    D = prod(M)
    x,y = (crt(T,M) for T in zip(*Z))
    x,y = min(x,D-x),min(y,D-y)
    t = next(t for t in range(2*len(K)+1)
             if all(hit(H+(x+t*D)**2+y*y,h,p) for p,h in Q.items()))
    x += t*D
    return H+x*x+y*y,x,y,Q,t


def fixture(H):
    S = lower(H)
    P = (7,11,19,23,31,43)
    assert all(prime(p) and p%4==3 for p in P)
    W = {h:prod(survive(H,h,p) for p in P) for h in S}
    v,a = choose3(H,W,2)
    w,b = choose3(H,W,4,2,a)
    z,c = choose3(H,W,4)
    for depth,k,r,x in ((0,2,0,v),(2,4,a,w),(0,4,0,z)):
        q = 3**depth
        T = [gain(W,i,k) for i in range(r,3**k,q) if not bad3(i,H,k)]
        assert x==max(T)
        if k==2:
            assert T.count(x)==1
    V = sum(gain(W,r,2) for r in range(9) if not bad3(r,H,2))/7
    assert V<v<w<=z
    print('H, row 9, nested 81, best 81:',H,a,b,c)
    print('mean, row 9 gain, nested gain, best gain:',V,v,w,z)
    return S,P,a,b,c


def stress():
    rng = Random(93)
    for _ in range(160):
        H = rng.randrange(200)
        e = rng.randrange(1,7)
        W = {rng.randrange(300):F(rng.randrange(7),1+rng.randrange(6))
             for _ in range(18)}
        x,a = choose3(H,W,e)
        assert x==max(gain(W,r,e) for r in range(3**e) if not bad3(r,H,e))
        j = rng.randrange(e+1)
        b = a%3**j
        y,r = choose3(H,W,e,j,b)
        assert y==max(gain(W,r,e) for r in range(b,3**e,3**j) if not bad3(r,H,e))
    print('PASS 160 seeded whole-trie and fixed-prefix comparisons')


if __name__=='__main__':
    stress()
    orbit_check()
    S,P,a,b,c = fixture(2312)
    assert (a,b,c)==(4,31,31)
    S,P,a,b,c = fixture(3126)
    assert len(S)==39 and (a,b,c)==(2,29,55) and c%9!=a
    rows,K = outer(3126,[h for h in S if not bad3(c,h,4)],P)
    before = outer(3126,[h for h in S if not bad3(a,h,2)],P)[1]
    nested = outer(3126,[h for h in S if not bad3(b,h,4)],P)[1]
    assert K==(6,8,126,134,206,854) and (len(before),len(nested))==(8,7)
    n,x,y,Q,t = finish(3126,c,rows,K)
    assert Q=={47:6,59:8,67:126,71:134,79:206,83:854} and t==0
    assert all(bad3(n,h,4) or any(hit(n,h,p) for p in (*P,*Q)) for h in S)
    assert 3126==1+5**5 and n==3126+x*x+y*y and n>3126
    assert (x,y)==(2088186236072177873547999613,2221547953701862496141194014)
    print('private counts',len(before),len(nested),len(K),'coordinates',x,y,'n',n)
