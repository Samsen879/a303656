from bisect import bisect_left
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import accumulate, combinations, product
from math import prod

pre = (7,19,31,11,71)
marks = (43,127,883,211,631,271)
seed = 566731091
assert all(pow(9,315,p)==pow(5,1890,p)==1 for p in pre+marks)
assert all(pow(5,90,p)==1 for p in pre)

def tag(c,d,u,v,p):
    return (pow(3,c+2*u,p)+pow(5,d+18*v,p)) % p

options = []
for c,d in product(range(2),range(18)):
    if not (1,2,2,0,1,2,0,0)[(seed-3**c-5**d)%8]:
        continue
    if (seed-5**d)%3 == 0 and (seed-5**d)%27 not in (9,18):
        continue
    live = [(u,v) for u,v in product(range(315),range(5))
            if all(tag(c,d,u,v,p)!=seed%p for p in pre)]
    options.append((-len(live),c,d,live))
neg,c,d,live = min(options)
assert (neg,c,d)==(-1341,0,5)
rows = [tuple(tag(c,d,u,v+5*j,p) for p in marks)
        for u,v in live for j in range(21)]
n = len(rows)
assert n==len(set(rows))==28161

def second(rows,ps):
    out = F(0)
    for r in range(len(ps)+1):
        for I in combinations(range(len(ps)),r):
            C = Counter(tuple(a[i] for i in I) for a in rows)
            coef = prod(F(p if i in I else p*(p-2),(p-1)**2)
                        for i,p in enumerate(ps))
            out += coef*F(sum(h*h for h in C.values()),len(rows)**2)
    return out

A6 = [Counter(a[i] for a in rows) for i in range(6)]
ell = ((1-sum(F(max(A.values()),n) for A in A6))
       / prod(F(p-1,p) for p in marks))
V = second(rows,marks)-1
b = 1+V/(1-ell)
assert 0<ell<1

def conv(C,D):
    out = Counter()
    for x,h in C.items():
        for y,w in D.items():
            out[x+y] += h*w
    return out

def prefix(C):
    Y = sorted(C)
    S = [list(accumulate((C[y]*y**k for y in Y),initial=0))
         for k in range(4)]
    def ask(z):
        j = bisect_left(Y,z)
        a,b,c,d = (row[j] for row in S)
        return z*z*a-2*z*b+c, z**3*a-3*z*z*b+3*z*c-d
    return ask

def cut(ps,rows):
    d = len(ps)
    U = prod(F(p,p-1) for p in ps)
    if b>=U:
        return F(0),(0,0,0)
    c = U/n
    m = c.numerator*b.denominator
    den = c.denominator*b.denominator
    z0 = m*n-b.numerator*c.denominator
    A = [Counter(row[i] for row in rows) for i in range(d)]
    G = [Counter(m*a[t] for t in range(p)) for a,p in zip(A,ps)]

    def hist(I):
        C = Counter({0:1})
        for i in I:
            C = conv(C,G[i])
        return C

    f = prefix(hist(range(3,d)))
    M = [0,0]
    for s,w in hist(range(3)).items():
        x,y = f(z0-s)
        M[0] += w*x
        M[1] += w*y

    stats = [0,0,0]
    for i,j in combinations(range(d),2):
        K = tuple(range(i+1,j))
        f = prefix(hist(tuple(range(i))+tuple(range(j+1,d))))
        E = defaultdict(Counter)
        for a in rows:
            E[a[i],a[j]][tuple(a[k] for k in K)] += 1

        branches = entries = 0
        @lru_cache(maxsize=6000)
        def avoid(k,state):
            nonlocal branches
            if not state:
                return {}
            branches += 1
            if k==len(K):
                return {(0,sum(w for _,w in state)):1}
            p = K[k]
            dead = defaultdict(Counter)
            live = Counter()
            for a,w in state:
                dead[a[0]][a[1:]] += w
                live[a[1:]] += w
            nohit = G[p].copy()
            for a in dead:
                nohit[m*A[p][a]] -= 1
            assert all(w>=0 for w in nohit.values())
            out = Counter()
            T = avoid(k+1,tuple(sorted(live.items())))
            for a,v in (+nohit).items():
                for (s,h),w in T.items():
                    out[s+a,h] += v*w
            for a,X in dead.items():
                if X==live:
                    continue
                T = avoid(k+1,tuple(sorted((live-X).items())))
                for (s,h),w in T.items():
                    out[s+m*A[p][a],h] += w
            return out

        for (a,t),C in E.items():
            z = z0-m*(A[i][a]+A[j][t])
            control = d==6 and (i,j,a,t)==(0,5,0,24)
            if not control and z+m*sum(C.values())<=0:
                continue
            T = avoid(0,tuple(sorted(C.items())))
            entries += len(T)
            if control:
                linear,check = Counter(),Counter()
                for (s,h),w in T.items():
                    linear[s] += w*h
                for row,w in C.items():
                    D = Counter({0:w})
                    for p,a0 in zip(K,row):
                        D = conv(D,G[p]-Counter({m*A[p][a0]:1}))
                    check.update(D)
                assert linear==check
                assert (sum(C.values()),len(T),len(linear),
                        sum(linear.values())) == (84,5098,332,1235032142400)
            for (s,h),w in T.items():
                x,y = f(z-s+m*h)
                x0,y0 = f(z-s)
                assert x>=x0 and y>=y0
                M[0] += w*(x-x0)
                M[1] += w*(y-y0)
        for k,a in enumerate((len(E),branches,entries)):
            stats[k] += a
    c2,c3 = (F(v,prod(ps)*den**r) for v,r in zip(M,(2,3)))
    return (1-ell/b)*c2/(ell*b*b)+c3/(b**3*U),tuple(stats)

q5,S5 = cut(marks[:5],[a[:5] for a in rows])
q6,S6 = cut(marks,rows)
assert q6 > q5
assert [q5*10**15//1,q6*10**15//1] == [2748262671,5012838197]
assert S5 == (55737,31062,4265151)
assert S6 == (88919,88862,7911736)

target = (0,59,785,78,272,24)
hits = [sum(x==y for x,y in zip(a,target)) for a in rows]
assert hits.count(6)==1 and hits.count(0)==26133
assert sum(max(0,h-1) for h in hits)==216
assert n-sum(hits)+216==26133
print(n,prod(marks))
print(5,q5*10**15//1,S5)
print(6,q6*10**15//1,S6)
