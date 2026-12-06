from bisect import bisect_left
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod

pre = (7,19,31,11,71)
panel = (43,127,211,631,883)
marks = (43,127,883,211,631)

def tag(c,d,u,v,p):
    return (pow(3,c+2*u,p)+pow(5,d+18*v,p)) % p

def winner(a):
    cand = []
    for c,d in product(range(2),range(18)):
        if not (1,2,2,0,1,2,0,0)[(a-3**c-5**d)%8]:
            continue
        if (a-5**d)%3 == 0 and (a-5**d)%27 not in (9,18):
            continue
        live = [(u,v) for u,v in product(range(315),range(5))
                if all(tag(c,d,u,v,p)!=a%p for p in pre)]
        cand.append((-len(live),c,d,live))
    return min(cand)

def bins(rows,I):
    return Counter(tuple(row[i] for i in I) for row in rows)

def second(rows,ps):
    n = len(rows)
    return sum(prod(F(p if i in I else p*(p-2),(p-1)**2)
                    for i,p in enumerate(ps))
               * F(sum(w*w for w in bins(rows,I).values()),n*n)
               for r in range(len(ps)+1)
               for I in combinations(range(len(ps)),r))

def owners(d):
    assigned = {}
    def augment(I,seen):
        for J in combinations(I,len(I)-1):
            if J in seen:
                continue
            seen.add(J)
            if J not in assigned or augment(assigned[J],seen):
                assigned[J] = I
                return True
        return False
    for r in range(3,d+1,2):
        for I in combinations(range(d),r):
            assert augment(I,set())
    return {I:J for J,I in assigned.items()}

def cut(rows,ps,V,ell):
    d,n = len(ps),len(rows)
    b = 1+V/(1-ell)
    U = prod(F(p,p-1) for p in ps)
    if b >= U:
        return F(0),()
    owner = owners(d)
    A = [[0]*p for p in ps]
    for x in rows:
        for i,z in enumerate(x):
            A[i][z] += 1
    even = {I:bins(rows,I) for k in range(2,d+1,2)
            for I in combinations(range(d),k)}
    odd = {I:bins(rows,I) for I in owner}
    c = U/n
    m = c.numerator*b.denominator
    den = c.denominator*b.denominator
    z0 = m*n-b.numerator*c.denominator
    G = [Counter(m*w for w in a) for a in A]

    def conv(I):
        C = Counter({0:1})
        for i in I:
            Q = Counter()
            for x,w in C.items():
                for y,v in G[i].items():
                    Q[x+y] += w*v
            C = Q
        return C

    def prefix(C):
        Y = sorted(C)
        P = [[0] for _ in range(4)]
        for y in Y:
            for j in range(4):
                P[j].append(P[j][-1]+C[y]*y**j)
        def ask(z,r):
            j = bisect_left(Y,z)
            return sum((-1)**k*comb(r,k)*z**(r-k)*P[k][j]
                       for k in range(r+1))
        return ask

    left,tail = conv(range(2)),conv(range(2,d))
    right = prefix(tail)
    Q = {I:prefix(conv(i for i in range(d) if i not in I))
         for I in list(even)+list(odd)}
    mom = []
    for r in (2,3):
        S = sum(w*right(z0-x,r) for x,w in left.items())
        e = o = 0
        for I,C in even.items():
            for t,w in C.items():
                z = z0-m*sum(A[i][v] for i,v in zip(I,t))
                e += Q[I](z+m*w,r)-Q[I](z,r)
        for I,C in odd.items():
            J = owner[I]
            for t,w in C.items():
                h = even[J][tuple(t[I.index(i)] for i in J)]
                assert h >= w
                z = z0-m*sum(A[i][v] for i,v in zip(I,t))
                o += Q[I](z+m*(h-w),r)-Q[I](z+m*h,r)
        assert S >= 0 and e+o >= 0
        mom.append(F(S+e+o,prod(ps)*den**r))
    support = sum(map(len,even.values())),sum(map(len,odd.values())),len(tail)
    return (1-ell/b)*mom[0]/(ell*b*b)+mom[1]/(b**3*U),support

def score(Q,V,ell,k):
    d0 = prod(F(p-1,p) for p in pre)
    K = F(15007470831624601,14371504259765625)
    K5 = K/prod(1+F(p-(7-j),p*p*(6-j)) for j,p in enumerate(panel))
    C,D,E = (F(a,10**24) for a in
             (271772074279126736580,759407019371064967,291803558458345998))
    alpha,beta = E/(1-E),(C-D)/(1-E)
    b = 1+V/(1-ell)
    m = F(k,1575)/d0
    J = K5*(1+V/(ell*b)-Q)/m
    assert J >= K5/m
    U = F(7,4)*m
    c = (U-m)/(U*J-1)
    v = (U-m)/(U-c)
    def f(s):
        return (alpha+beta/s)/(1+alpha+beta/s)
    return -(-(v*f(c)+(1-v)*f(U))*10**20//1)

for seed in (566731091,511407899,657836027):
    neg,c,d,T = winner(seed)
    rows = [tuple(tag(c,d,u,v+5*j,p) for p in marks)
            for u,v in T for j in range(7)]
    n = len(rows)
    V = F(85488999,10**12) if seed==566731091 else second(rows,marks)-1
    peaks = [max(Counter(tag(c,d,u,v,p)
                        for u,v in product(range(315),range(35))).values())
             for p in marks]
    ell = (1-sum(min(F(1,7),F(h,n)) for h in peaks))/prod(F(p-1,p) for p in marks)
    q4 = max(cut([tuple(row[i] for i in I) for row in rows],
                 tuple(marks[i] for i in I),V,ell)[0]
             for I in combinations(range(5),4))
    q5,support = cut(rows,marks,V,ell)
    s4,s5 = score(q4,V,ell,-neg),score(q5,V,ell,-neg)
    assert q5 > q4 and s5 < s4
    print(seed,(c,d),support,q4*10**15//1,q5*10**15//1,s4-s5)

    if seed == 566731091:
        target = (1,32,704,9,334)
        hits = [sum(x==y for x,y in zip(row,target)) for row in rows]
        assert [sum(comb(h,r) for h in hits) for r in range(1,6)] == [388,66,28,5,1]
        assert hits.count(0) == n-sum(hits)+sum(max(0,h-1) for h in hits) == 9041
