from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import lcm, prod
from random import Random


def period(b,m,start=0):
    for n in range(1,m+1):
        if pow(b,start+n,m)==pow(b,start,m):
            return n
    raise ArithmeticError((b,m,start))


def keep(a,h):
    return (a-h)%3!=0 or (a-h)%9==0


def coeff(p):
    z = p*p-2*p+2
    return F(p-2,z),F(1,z)


def profile(H,P):
    assert 3 not in P  # The replay uses a deterministic 3-row.
    r = prod(P)
    N,M = period(3,r,2),lcm(6,period(5,r))
    live = {p:tuple(pow(b,L,p*p)!=1 for b,L in ((3,N),(5,M))) for p in P}
    t = Counter()
    R = r*r
    X = [pow(3,c+2,R) for c in range(N)]
    Y = [pow(5,d,R) for d in range(M)]
    for d,y in enumerate(Y):
        for x in X:
            h = x+y
            if (H-h)%r:
                continue
            match = frozenset(p for p in P if (H-h)%(p*p)==0)
            t[(pow(5,d,9),match)] += 1
    return (N,M),live,t


def amount(prof,a,flags):
    (N,M),live,t = prof
    return sum(n*prod(F(1,p) if any(live[p]) else int(p in hit)
                      for p in flags)
               for (z,hit),n in t.items() if keep(a,z))/F(N*M)


def group(prof,a):
    (N,M),live,t = prof
    return sum(n*prod(x+y*(F(1,p) if any(live[p]) else int(p in hit))
                      for p in live for x,y in [coeff(p)])
               for (z,hit),n in t.items() if keep(a,z))/F(N*M)


def literal(H, exps):
    R = prod(p**k for p,k in exps)
    N,M = period(3,R,2),lcm(6,period(5,R))
    C,D = [pow(3,i+2,R) for i in range(N)], [pow(5,j,R) for j in range(M)]
    t = Counter()
    for j,y in enumerate(D):
        t[pow(5,j,9)] += sum((H-x-y)%R==0 for x in C)
    return (N,M),t


def full_literal(H):
    p,q = 7,43
    A,B = p*p,q*q
    N = lcm(period(3,A),period(3,B))
    M = lcm(6,period(5,A),period(5,B))
    assert (N,M)==(1806,1806)
    X = [(pow(3,c+2,A),pow(3,c+2,B)) for c in range(N)]
    Y = [(pow(5,d,9),pow(5,d,A),pow(5,d,B)) for d in range(M)]

    def states(p):
        return [2 if (H-h)%(p*p)==0 else int((H-h)%p==0)
                for h in range(p*p)]

    U,V = states(p),states(q)
    T = [[0]*9 for _ in range(9)]
    for z,y,v in Y:
        row = T[z]
        for x,u in X:
            row[3*U[(x+y)%A]+V[(u+v)%B]] += 1
    return N*M,T


def composed(H):
    P = (7,43)
    supports = [tuple(p for p,k in zip(P,K) if k)
                for K in product(range(2),repeat=2)]
    G = {Q:profile(H,Q) for Q in supports}
    dim,live,_ = G[P]
    assert dim==(42,42) and live=={7:(False,False),43:(True,True)}
    den,T = full_literal(H)
    out = []
    for a in range(9):
        if not keep(a,H):
            continue
        expanded = 0
        for i,j in product(range(3),repeat=2):
            Q = tuple(p for p,k in zip(P,(i,j)) if k)
            flags = tuple(p for p,k in zip(P,(i,j)) if k==2)
            hits = sum(t[3*x+y] for h,t in enumerate(T) if keep(a,h)
                       for x in range(i,3) for y in range(j,3))
            v = amount(G[Q],a,flags)
            assert v==F(hits,den)
            expanded += v*prod(coeff(p)[k-1] for p,k in zip(P,(i,j)) if k)
        assert expanded==sum(group(G[Q],a) for Q in G)
        out.append((expanded,a))
    val,a = min(out)
    B,K,t = G[P]
    wrong = min((group((B,{**K,7:(True,True)},t),b)
                 +sum(group(G[Q],b) for Q in G if Q!=P),b)
                for b in range(9) if keep(b,H))
    assert wrong==(F(5716868,8424345),1)
    diff = amount(G[P],a,(7,))-amount(G[P],a,())/7
    print('composed',H,'optimum',val,'row',a,'blocked fold defect',diff)
    return val,a,diff


def oneside():
    H,P = 3**4+5**4,(7,71)
    G = profile(H,P)
    assert G[:2]==((210,30),{7:(False,True),71:(True,True)})
    (N,M),T = literal(H,((7,2),(71,1)))
    assert (N,M)==(210,210)
    for a in range(9):
        if keep(a,H):
            v = F(sum(n for h,n in T.items() if keep(a,h)),N*M)
            assert v==amount(G,a,(7,))==amount(G,a,())/7
    v = amount(G,4,(7,))
    assert v>0
    print('one-sided repair',H,'row 4','mean',v)
    return v


def merge(a,m,b,p):
    return a+m*((b-a)*pow(m,-1,p)%p)


def floor_sum(n,m,a,b):
    total = 0
    while True:
        q,a = divmod(a,m)
        z,b = divmod(b,m)
        total += q*n*(n-1)//2+z*n
        if a*n+b < m:
            return total
        n,b = divmod(a*n+b,m)
        a,m = m,a


def count(lines,nc,nd):
    # c = a+b*d mod P, d = z mod Q.
    a=b=z=0
    P=Q=1
    for p,u,v,w in lines:
        if u:
            inv = pow(u,-1,p)
            a = merge(a,P,w*inv,p)
            b = merge(b,P,-v*inv,p)
            P *= p
        elif v:
            z = merge(z,Q,w*pow(v,-1,p),p)
            Q *= p
        elif w:
            return 0
    n = (nd+Q-1-z)//Q
    A,B = a+b*z,b*Q
    return floor_sum(n,P,-B,nc-1-A)-floor_sum(n,P,-B,-1-A)


def lines_at(H,c,d,N,M,P):
    out = []
    for p in P:
        mod = p*p
        x,y = pow(3,c,mod),pow(5,d,mod)
        U = (pow(3,c+N,mod)-x)%mod
        V = (pow(5,d+M,mod)-y)%mod
        W = (H-x-y)%mod
        assert U%p==V%p==W%p==0
        out.append((p,U//p,V//p,W//p))
    return out


def finite():
    P = (7,71)
    c=d=4
    N,M = 210,30
    H = 3**(c+2*N*71)+5**(d+2*M*7*71)
    lines = lines_at(H,c,d,N,M,P)
    assert lines==[(7,0,4,0),(71,37,67,0)]
    R = prod(P)**2
    result = []
    for n,m in ((1,1),(77,103),(81,101)):
        assert 3**(c+N*(n-1))+5**(d+M*(m-1))<H
        literal = sum((H-pow(3,c+N*i,R)-pow(5,d+M*j,R))%R==0
                      for i,j in product(range(n),range(m)))
        assert literal==count(lines,n,m)
        result.append(literal)
    assert result==[1,17,18]
    rng = Random(97)
    for _ in range(120):
        n,m = (rng.randrange(15) for _ in range(2))
        A = [(p, *(rng.randrange(p) for _ in range(3))) for p in (3,7,11)]
        assert count(A,n,m)==sum(
            all((u*i+v*j-w)%p==0 for p,u,v,w in A)
            for i,j in product(range(n),range(m)))
    print('actual finite joint square counts',result)
    return result


if __name__=='__main__':
    assert composed(3**4+1)==(F(8003617,11794083),1,F(1,4116))
    assert composed(3**5+1)==(F(40018106,58970415),1,F(5,6174))
    assert oneside()==F(1,14700)
    finite()
