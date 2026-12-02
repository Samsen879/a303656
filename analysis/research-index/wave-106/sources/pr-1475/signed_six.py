from bisect import bisect_left
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import accumulate, combinations, product
from math import prod

pre = (7,19,31,11,71)
marks = (43,127,883,211,631,271)
seed = 566731091
assert all(pow(9,315,p) == pow(5,1890,p) == 1 for p in pre+marks)
assert all(pow(5,90,p) == 1 for p in pre)

def tag(c,d,u,v,p):
    return (pow(3,c+2*u,p) + pow(5,d+18*v,p)) % p

choices = []
for c,d in product(range(2),range(18)):
    if not (1,2,2,0,1,2,0,0)[(seed-3**c-5**d)%8]:
        continue
    r = (seed-5**d)%27
    if r%3 == 0 and r not in (9,18):
        continue
    W = [(u,v) for u,v in product(range(315),range(5))
         if all(tag(c,d,u,v,p) != seed%p for p in pre)]
    choices.append((-len(W),c,d,W))

neg,c,d,W = min(choices)
assert (neg,c,d) == (-1341,0,5)
rows = [tuple(tag(c,d,u,v+5*j,p) for p in marks)
        for u,v in W for j in range(21)]
n = len(rows)
assert n == 28161 and prod(marks) == 173985872558293

U = prod(F(p,p-1) for p in marks)
B = tuple(max(Counter(r[i] for r in rows).values()) for i in range(6))
assert B == (1179,474,393,180,75,1281)
ell = (1-F(sum(B),n))*U
second = F(0)
for k in range(7):
    for I in combinations(range(6),k):
        H = Counter(tuple(r[i] for i in I) for r in rows)
        second += F(sum(w*w for w in H.values()),n*n)*prod(
            F(p if i in I else p*(p-2),(p-1)**2)
            for i,p in enumerate(marks))
b = 1 + (second-1)/(1-ell)
assert 0 < ell < 1 and b < U

def prefix(C):
    keys = sorted(C)
    sums = [list(accumulate((C[t]*t**k for t in keys),initial=0))
            for k in range(4)]
    def ask(z):
        j = bisect_left(keys,z)
        a,b,c,d = (S[j] for S in sums)
        return a*z*z-2*b*z+c, a*z**3-3*b*z*z+3*c*z-d
    return ask

def cut(ps, rows, longest_control=False):
    step = U/n
    mu = step.numerator*b.denominator
    den = step.denominator*b.denominator
    z0 = mu*n-b.numerator*step.denominator
    A = [Counter(r[i] for r in rows) for i in range(6)]
    mg = [Counter(C[t] for t in range(p)) for C,p in zip(A,ps)]

    def hist(I):
        H = {0:1}
        for i in I:
            T = Counter()
            for s,w in H.items():
                for a,v in mg[i].items():
                    T[s+mu*a] += w*v
            H = T
        return H

    f = prefix(hist(range(3,6)))
    M = [0,0]
    for s,w in hist(range(3)).items():
        x,y = f(z0-s)
        M[0] += w*x
        M[1] += w*y
    counts = [0]*4

    for i,j in combinations(range(6),2):
        K = tuple(range(i+1,j))
        f = prefix(hist(tuple(range(i))+tuple(range(j+1,6))))
        E = defaultdict(Counter)
        for r in rows:
            E[r[i],r[j]][tuple(r[k] for k in K)] += 1
        sig = Counter()
        key = lambda C: tuple(sorted(C.items()))
        for (a,t),C in E.items():
            eta = A[i][a]+A[j][t]
            if z0-mu*(eta-sum(C.values())) > 0:
                sig[eta,key(C)] += 1

        @lru_cache(maxsize=6000)
        def avoid(k,state):
            if not state:
                return {}
            counts[0] += 1
            if k == len(K):
                return {-sum(w for _,w in state):1, 0:-1}
            p = K[k]
            hit = defaultdict(Counter)
            live = Counter()
            for a,w in state:
                hit[a[0]][a[1:]] += w
                live[a[1:]] += w
            no_hit = mg[p].copy()
            for a in hit:
                no_hit[A[p][a]] -= 1
            assert min(no_hit.values()) >= 0
            T = Counter()

            def add(shift,multiplicity,D):
                counts[2] += len(D)
                for s,w in D.items():
                    T[s+shift] += multiplicity*w

            D = avoid(k+1,key(live))
            for shift,multiplicity in (+no_hit).items():
                add(shift,multiplicity,D)
            for a,H in hit.items():
                if H != live:
                    add(A[p][a],1,avoid(k+1,key(live-H)))
            D = {s:w for s,w in T.items() if w}
            assert sum(D.values()) == 0
            return D

        P = Counter()
        for (eta,state),v in sig.items():
            D = avoid(0,state)
            counts[1] += len(D)
            for s,w in D.items():
                P[eta+s] += v*w
        assert sum(P.values()) == 0
        assert all(0 <= t <= sum(max(A[k].values())
                   for k in range(i,j+1)) for t,w in P.items() if w)
        total = [0,0]
        for t,w in P.items():
            if w and z0-mu*t > 0:
                x,y = f(z0-mu*t)
                total[0] += w*x
                total[1] += w*y
                counts[3] += 1
        assert min(total) >= 0
        M = [x+y for x,y in zip(M,total)]

        if longest_control and (i,j) == (0,5):
            C = E[0,24]
            assert sum(C.values()) == 84

            @lru_cache(None)
            def old(k,state):
                if k == len(K):
                    return {(0,sum(w for _,w in state)):1}
                p = K[k]
                hit = defaultdict(Counter)
                live = Counter()
                for a,w in state:
                    hit[a[0]][a[1:]] += w
                    live[a[1:]] += w
                no_hit = mg[p].copy()
                for a in hit:
                    no_hit[A[p][a]] -= 1
                H = Counter()
                for shift,v in (+no_hit).items():
                    for (s,h),w in old(k+1,key(live)).items():
                        H[s+shift,h] += v*w
                for a,D in hit.items():
                    for (s,h),w in old(k+1,key(live-D)).items():
                        H[s+A[p][a],h] += w
                return H

            H = old(0,key(C))
            Q = Counter()
            for (s,h),w in H.items():
                Q[s-h] += w
                Q[s] -= w
            Q = {s:w for s,w in Q.items() if w}
            assert Q == avoid(0,key(C))
            report = (84,len(H),len(Q),sum(Q.values()),
                      -sum(s*w for s,w in Q.items()))
            assert report == (84,5098,1023,0,1235032142400)
            print("longest",report,flush=True)

    c2,c3 = (F(v,prod(ps)*den**r) for v,r in zip(M,(2,3)))
    return (1-ell/b)*c2/(ell*b*b)+c3/(b**3*U), tuple(counts)

orders = [(0,1,2,3,4,5),(5,4,3,2,1,0),(0,1,5,2,3,4),(0,2,1,5,3,4)]
expected = [
    (5012838197,(82380,5029716,60561277,3196)),
    (5012838197,(50665,5029716,56434540,3196)),
    (5012838198,(100971,18198880,245246891,4072)),
    (5012839097,(60487,20079915,227306280,3973)),
]
values = []
for k,I in enumerate(orders):
    ps = tuple(marks[i] for i in I)
    v,counts = cut(ps,[tuple(r[i] for i in I) for r in rows])
    assert (v*10**15//1,counts) == expected[k]
    print(ps,v*10**15//1,counts,flush=True)
    values.append(v)
assert values[0] == values[1]
cut(marks,rows,longest_control=True)
