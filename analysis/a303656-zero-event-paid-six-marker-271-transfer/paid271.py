from bisect import bisect_left
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache, lru_cache
from hashlib import sha256
from itertools import accumulate, combinations, product
from math import isqrt, lcm, prod
from pathlib import Path
import gzip
import json
import sys

B = (7,19,31,11,71)
P5 = (43,127,211,631,883)
P6 = (43,127,883,211,631,271)
PH = tuple(product(range(2),range(18)))
M = prod(B)
d0 = F(prod(p-1 for p in B),M)
Q = 10**20
C,D,E = (F(a,10**24) for a in (
    271772074279126736580,759407019371064967,291803558458345998))
alpha,beta = E/(1-E),(C-D)/(1-E)

def pinned(path,digest):
    raw = Path(path).read_bytes()
    assert sha256(raw).hexdigest() == digest
    return raw

def up(x):
    return -(-x.numerator//x.denominator)

@cache
def order(g,p):
    return next(j for j in range(1,p) if pow(g,j,p)==1)

def tag(phi,u,v,p):
    c,d = phi
    return (pow(3,c+2*u,p)+pow(5,d+18*v,p))%p

def factor(p,q):
    return 1+F(p-q,p*p*(q-1))

def cert(path):
    raw = pinned(path,
        "3700141f7ecac7b7cc20e4e4f0a1e304e841a0b994e347ec8b8975cead04e540")
    proof = json.loads(gzip.decompress(raw))
    assert proof["limit"] == 35803
    moves = list(reversed(proof["moves"]))
    steps = []
    for move in moves:
        ps = sorted(p for p in move["rows"] if p%4==3)
        if "block" not in move:
            for j,p in enumerate(ps):
                q = move["ell"]-j
                steps.append((p,q,factor(p,q)))
            continue
        c = move["certificate"]
        assert ps == sorted(c["rows"])
        q,h = c["ell"],c["survivors_lower"]
        v = prod(F(p*(p-2),(p-1)**2) for p in ps)
        v = v*(1+(prod(F(p-1,p-2) for p in ps)-1)/q)-1
        g = 1-F(c["axes_bound"]+c["nonzero_sum"],q*q)-F(2,q)
        f = 1+v/g+F(q*q,h)*sum(F(1,p) for p in ps)**3/6
        steps.append((tuple(ps),None,f))

    cross = (34651,23,67,199,331,463,991,2311)
    p0 = B+P5+cross+(271,2971)
    q0 = (3,3,5,5,7,7,6,5,4,3,11,11,10,9,8,7,6,5,3,2)
    assert [(p,q) for p,q,_ in steps[:20]] == list(zip(p0,q0))
    assert [(m["axis"],m["ell"],m["e"]) for m in moves[6:9]] == [
        (0,11,1),(1,11,1),(1,3,1)]
    ords = [(order(9,p),order(pow(5,18,p),p)) for p in p0]
    assert tuple(lcm(*a) for a in zip(*ords[:10])) == (315,35)
    assert tuple(lcm(*a) for a in zip(*ords[:18])) == (3465,385)
    assert ords[18:] == [(15,3),(495,165)]
    assert all(v%3 for u,v in ords[:18])

    H = sha256()
    for p,(u,v) in zip(p0,ords):
        H.update(f"{p} {u} {v}\n".encode())
    for phi,u in product(PH,range(15)):
        a = [tag(phi,u,v,271) for v in range(3)]
        assert len(set(a)) == 3
        H.update(bytes(z for t in a for z in (t//256,t%256)))
    assert H.hexdigest() == (
        "e730fae7b89fdaee212d937fd7663e5cdd42af06441dc2f593c07ee28f355ee6")
    print("fiber SHA256",H.hexdigest(),flush=True)

    R = j = 10**40
    for _,_,f in steps:
        j = up(j*f)
    assert len(steps)==1805 and j==11347356755922202906345218847573656980115
    assert F(j,R) < F(1134736,10**6)
    K5 = F(1134736,10**6)/prod(f for _,_,f in steps[:10])
    f271 = steps[18][2]
    assert f271 == F(73575,73441)
    ps = [p for p in range(7,35802,4) if p not in B
          and all(p%d for d in range(2,isqrt(p)+1))]
    assert len(ps)==1908 and prod(F(p,p-1) for p in ps)<F(7,4)
    return K5,K5/f271

@cache
def coord(phi,p,L):
    c,d = phi
    return ([pow(3,c+2*u,p) for u in range(315)],
            [pow(5,d+18*v,p) for v in range(L)])

@cache
def posterior(seed,phi):
    sieve = [(p,seed%p,*coord(phi,p,5)) for p in B]
    return [(u,v) for u,v in product(range(315),range(5))
            if all((a[u]+b[v])%p!=t for p,t,a,b in sieve)]

def eligible(phi,r):
    c,d = phi
    a = (r-pow(5,d,27))%27
    k = (1,2,2,0,1,2,0,0)[(r-pow(3,c,8)-pow(5,d,8))%8]
    return k>0 and (a%3!=0 or a in (9,18))

def lattice(seed,phi,ps):
    g = [(p,*coord(phi,p,105)) for p in ps]
    assert all(pow(9,315,p)==pow(5,1890,p)==1 for p in ps)
    return [tuple((a[u]+b[v+5*j])%p for p,a,b in g)
            for u,v in posterior(seed,phi) for j in range(21)]

def moments(rows,ps):
    n = len(rows)
    U = prod(F(p,p-1) for p in ps)
    peaks = [max(Counter(r[i] for r in rows).values()) for i in range(6)]
    ell = (1-F(sum(peaks),n))*U
    fac = [(F(p*(p-2),(p-1)**2),F(p,(p-1)**2)) for p in ps]
    second = F(0)
    for k in range(7):
        for I in combinations(range(6),k):
            H = Counter(tuple(r[i] for i in I) for r in rows)
            second += (prod(f[i in I] for i,f in enumerate(fac))
                       * F(sum(w*w for w in H.values()),n*n))
    assert second >= 1
    return U,ell,second-1

def envelope(m,J):
    U = F(7,4)*m
    c = (U-m)/(U*J-1)
    assert 0<c<=m<U
    w = (U-m)/(U-c)

    def f(s):
        return (alpha*s+beta)/((1+alpha)*s+beta)

    return up(Q*(w*f(c)+(1-w)*f(U)))

def cutoff(ps,rows,U,ell,V):
    n,d = len(rows),len(ps)
    b = 1+V/(1-ell)
    if b>=U:
        return F(0),0,0
    c = U/n
    mu = c.numerator*b.denominator
    den = c.denominator*b.denominator
    z0 = mu*n-b.numerator*c.denominator
    A = [Counter(row[i] for row in rows) for i in range(d)]
    mg = [Counter(a[t] for t in range(p)) for a,p in zip(A,ps)]
    amin = [min(C) for C in mg]

    def hist(I):
        C = {0:1}
        for i in I:
            T = Counter()
            for x,h in C.items():
                for y,w in mg[i].items():
                    T[x+mu*y] += h*w
            C = T
        return C

    def prefix(C):
        Y = sorted(C)
        S = [list(accumulate((C[y]*y**k for y in Y),initial=0))
             for k in range(4)]

        def ask(z):
            j = bisect_left(Y,z)
            a,b,c,d = (r[j] for r in S)
            return z*z*a-2*z*b+c,z**3*a-3*z*z*b+3*z*c-d

        return ask

    f = prefix(hist(range(3,d)))
    total = [0,0]
    for h,w in hist(range(3)).items():
        x,y = f(z0-h)
        total[0] += w*x
        total[1] += w*y
    updates = asks = 0

    def key(C):
        return tuple(sorted(C.items()))

    for i,j in combinations(range(d),2):
        K = tuple(range(i+1,j))
        outside = tuple(range(i))+tuple(range(j+1,d))
        f = prefix(hist(outside))
        E = defaultdict(Counter)
        for row in rows:
            E[row[i],row[j]][tuple(row[k] for k in K)] += 1
        sig = Counter()
        for (a,t),C in E.items():
            eta = A[i][a]+A[j][t]
            if z0-mu*(eta-sum(C.values()))>0:
                sig[eta,key(C)] += 1
        if not sig:
            continue
        top = (z0-1)//mu-min(eta for eta,_ in sig)-sum(amin[p] for p in outside)
        H = [top-sum(amin[p] for p in K[:k]) for k in range(len(K)+1)]

        @lru_cache(maxsize=6000)
        def avoid(k,state):
            nonlocal updates
            if not state:
                return {}
            mass = sum(w for _,w in state)
            if sum(amin[p] for p in K[k:])-mass>H[k]:
                return {}
            if k==len(K):
                return {t:w for t,w in ((-mass,1),(0,-1)) if t<=H[k]}
            p = K[k]
            hit = defaultdict(Counter)
            live = Counter()
            for a,w in state:
                hit[a[0]][a[1:]] += w
                live[a[1:]] += w
            misses = mg[p].copy()
            for a in hit:
                misses[A[p][a]] -= 1
            assert min(misses.values()) >= 0
            T = Counter()

            def add(shift,mult,D):
                nonlocal updates
                for s,w in D.items():
                    if s+shift<=H[k]:
                        T[s+shift] += mult*w
                        updates += 1

            D = avoid(k+1,key(live))
            for a,v in (+misses).items():
                add(a,v,D)
            for a,X in hit.items():
                if X!=live:
                    add(A[p][a],1,avoid(k+1,key(live-X)))
            return {s:w for s,w in T.items() if w}

        P = Counter()
        for (eta,state),v in sig.items():
            for t,w in avoid(0,state).items():
                P[eta+t] += v*w
        val0 = val1 = 0
        for t,w in P.items():
            if w and z0-mu*t>0:
                x,y = f(z0-mu*t)
                val0 += w*x
                val1 += w*y
                asks += 1
        assert val0>=0 and val1>=0
        total[0] += val0
        total[1] += val1

    c2,c3 = (F(v,prod(ps)*den**r) for v,r in zip(total,(2,3)))
    D = (1-ell/b)*c2/(ell*b*b)+c3/(b**3*U)
    return D,updates,asks

@cache
def score(seed,phi,K5,K6,signed=False):
    n = len(posterior(seed,phi))
    m = F(n,1575)/d0
    rows = lattice(seed,phi,P6)
    U,ell,V = moments(rows,P6)
    assert 0<ell<1 and len(rows)==21*n
    b = 1+V/(1-ell)
    D = F(0)
    if signed:
        D,updates,asks = cutoff(P6,rows,U,ell,V)
        assert (D*10**15//1,updates,asks) == (5012838197,42759452,2733)
        D = F(D*10**15//1,10**15)
    J = K6*(1+V/(ell*b)-D)/m
    assert J>=K6/m
    return envelope(m,K5/m),envelope(m,J)

def main():
    K5,K6 = cert(sys.argv[1])
    seeds = (566731091,511407899,657836027)
    assert score(seeds[0],(0,5),K5,K6) == (
        23272007886958585,23233722736366125)
    assert score(seeds[0],(0,5),K5,K6,True) == (
        23272007886958585,23233606479743827)
    print("native AP",seeds[0],216*M,23233606479743827,flush=True)

    old = json.loads(pinned(sys.argv[2],
        "3c2c5010f978435028031d830a1f1a34a7d7812ef95d45864f00291ef6805e95"))
    assert [r["slice"] for r in old] == list(range(216))
    prev = [int(r["new"]) for r in old]
    assert (sum(prev),max(prev)) == (
        15641421317531544207558399,73280987802786772131906)
    delta = [0]*216
    assert len({seed%M for seed in seeds}) == len(seeds)
    for seed in seeds:
        by = Counter()
        for r in range(216):
            phi = min((p for p in PH if eligible(p,r)),
                      key=lambda p:(-len(posterior(seed,p)),p))
            lo,j = score(seed,phi,K5,K6)
            dec = max(0,lo-j)
            by[phi,dec] += 1
            delta[r] += dec
        print("seed",seed,sorted(by.items()),flush=True)

    vals = [v-d for v,d in zip(prev,delta)]
    top = [r for r in range(216) if vals[r]==max(vals)]
    result = (sum(delta),sum(d>0 for d in delta),sum(vals),max(vals),top)
    assert result == (24660368756839258,216,15641421292871175450719141,
                      73280987689027847178456,[35,143])
    print("totals",*result,flush=True)
    bounds = up(F(sum(vals),216*100*M)),up(F(max(vals),100*M))
    assert bounds == (224883759935741,227576254529890)
    print("bounds",*bounds,flush=True)

if __name__ == "__main__":
    main()
