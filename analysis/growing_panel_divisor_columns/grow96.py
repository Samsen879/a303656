from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import lcm, prod


def cycle(b,m,start=0):
    x = pow(b,start,m)
    out,y = [x],b*x%m
    seen = {x}
    while x!=y:
        assert y not in seen
        out.append(y)
        seen.add(y)
        y = b*y%m
    return out


def orbit(b,M,start=0):
    seq = [cycle(b,m,start) for m in M]
    N = lcm(*map(len,seq))
    return [tuple(v[i%len(v)] for v in seq) for i in range(N)]


def legal(a,h,p,e):
    n = (a-h)%p**e
    if n==0:
        return True
    v = 0
    while n%p==0:
        n //= p
        v += 1
    return v%2==0


def sparse(H,e,u):
    # One deterministic 3-row. Its 3^c coordinate is eventually zero.
    X = Counter(cycle(3,u,e))
    T = [0]*3**e
    Y = orbit(5,(3**e,u))
    for h,y in Y:
        T[h] += X[(H-y)%u]
    A,B = sum(X.values()),len(Y)
    O = len(cycle(5,u))
    assert sum(T) <= A*B//O
    return T,A,B


def local_literal(H,p):
    # Count literal endpoint-legal rows, including the endpoint's zero lift.
    M = p*p
    rows = [a for a in range(M) if legal(a,H,p,2)]
    counts = [sum(legal(a,h,p,2) for a in rows) for h in range(M)]
    B = counts[(H+1)%M]
    assert (len(rows),B)==(p*p-p+1,p*p-2*p+2)
    return counts,B


def full_literal(H,e,p,q):
    # Product of literal local counts on one common full orbit.
    M,N = p*p,q*q
    U,A = local_literal(H,p)
    V,B = local_literal(H,q)
    X,Y = orbit(3,(M,N),e),orbit(5,(3**e,M,N))
    T = [0]*3**e
    for h,y,v in Y:
        T[h] += sum(U[(x+y)%M]*V[(u+v)%N] for x,u in X)
    den = A*B*len(X)*len(Y)
    f = {a:F(sum(w for h,w in enumerate(T) if legal(a,h,3,e)),den)
         for a in range(3**e) if legal(a,H,3,e)}
    return f,(len(X),len(Y))


def native(H, goal):
    e,P = 2,(7,19)
    assert all(6%p and all(len(cycle(b,q))%p for q in P if q!=p
                           for b in (3,5)) for p in P)
    assert all(len(cycle(3,p*p))==p*len(cycle(3,p)) for p in P)
    assert all(pow(b,2394,49*361)==1 for b in (3,5))
    active = [a for a in range(3**e) if legal(a,H,3,e)]

    def column(u):
        T,A,B = sparse(H,e,u)
        return {a:F(sum(w for h,w in enumerate(T) if legal(a,h,3,e)),A*B)
                for a in active}

    low = {u:column(u) for u in (1,7,19,133)}
    T,A,B = sparse(H,e,133)
    assert (A,B)==(18,18)
    raw = Counter()
    for c,d in product(range(18),repeat=2):
        h = 3**(c+18)+5**d
        if (H-h)%133==0:
            raw[h%9] += 1
    assert T==[raw[h] for h in range(9)] and sum(T)==(2 if H==82 else 3)

    pool = {}
    for E in product(range(3),repeat=len(P)):
        u = prod(p**k for p,k in zip(P,E))
        rad = prod(p for p,k in zip(P,E) if k)
        wt = prod(F(p-2 if k==1 else 1,p*p-2*p+2)
                  for p,k in zip(P,E) if k)
        pool[u] = {a:wt*v/(u//rad) for a,v in low[rad].items()}
        assert pool[u]=={a:wt*v for a,v in column(u).items()}
    literal,dim = full_literal(H,e,*P)
    assert dim==(2394,2394)
    joined = {a:sum(col[a] for col in pool.values()) for a in literal}
    assert literal==joined
    v,a = min((v,a) for a,v in joined.items())
    split = sum(min(col.values()) for col in pool.values())
    cut = sorted((sum(col[b] for u,col in pool.items() if u<=133),b)
                 for b in active)
    tail = sum(max(col.values()) for u,col in pool.items() if u>133)
    assert (v,a,v-split)==goal
    assert cut[0][1]==a and cut[1][0]-cut[0][0]==F(17,779220)>tail
    assert 0<v-cut[0][0]<=tail
    print('H',H,'full',v,'row',a,'false split gap',v-split,
          'cut',cut[0][0],'tail cap',tail,'mixed low hits',sum(T))


def nonprivate(H,a,goal):
    assert legal(a,H,43,2)
    assert (len(cycle(3,43)),len(cycle(5,43)))==(42,42)
    X,Y = orbit(3,(49,1849)),orbit(5,(49,1849))
    assert (len(X),len(Y))==(1806,1806)
    pass43 = [legal(a,h,43,2) for h in range(1849)]
    low=high=0
    for y,v in Y:
        for x,u in X:
            r = (x+y-H)%49
            if r%7==0 and pass43[(u+v)%1849]:
                low += 1
                high += r==0
    delta = F(7*high-low,7*len(X)*len(Y))
    assert delta==goal
    print('43 reader H',H,'row',a,'failed private-fold difference',delta)


if __name__=='__main__':
    native(3**4+1,(F(652576,959595),5,F(1,6175)))
    native(3**4+5**4,(F(652753,959595),4,F(0)))
    nonprivate(3**4+1,0,F(1,1806))
    nonprivate(3**5+1,1,-F(1,12642))
