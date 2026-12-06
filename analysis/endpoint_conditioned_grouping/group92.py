from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod


def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))


def powers(p,H):
    out = [1]
    while out[-1]*p<=H:
        out.append(out[-1]*p)
    return out


def hits(a,h,p):
    return (a-h)%p==0 and (a-h)%(p*p)!=0


def survives(H,h,p):
    d, m = (H-h)%(p*p), p*p-p+1
    killed = p-1 if d%p else int(d!=0)
    return F(m-killed,m)


def norm2(r,e):
    r %= 2**e
    if not r:
        return True
    v = (r&-r).bit_length()-1
    return v+1==e or (r>>v)%4==1


def planner(H,S,P,check=True):
    W = {h:prod(survives(H,h,p) for p in P) for h in S}
    initial = sum(W.values())
    rows = []
    for p in P:
        old = sum(W.values())
        W = {h:w/survives(H,h,p) for h,w in W.items()}
        groups = defaultdict(lambda:defaultdict(F))
        for h,w in W.items():
            groups[h%p][h%(p*p)] += w

        def gain(a):
            return sum(w for h,w in W.items() if hits(a,h,p))

        best = (gain(H%(p*p)),-(H%(p*p)))
        for b,G in groups.items():
            if b==H%p:
                continue
            if len(G)<p:
                a = next(b+j*p for j in range(p) if b+j*p not in G)
            else:
                a = min(G,key=lambda a:(G[a],a))
            best = max(best,(sum(G.values())-G.get(a,0),-a))
        g, neg = best
        a = -neg
        if check:
            assert g==max(gain(r) for r in range(p*p) if not hits(r,H,p))
        before = len(W)
        W = {h:w for h,w in W.items() if not hits(a,h,p)}
        assert not hits(a,H,p) and sum(W.values())<=old
        rows.append((p,a,before-len(W)))
    assert len(W)<=initial
    return initial,rows,tuple(W)


def crt(R,M):
    P = prod(M)
    return sum(r*(P//m)*pow(P//m,-1,m) for r,m in zip(R,M,strict=True))%P


def coordinate(r,m,unit=1):
    X = {x*x%m:x for x in range(m) if unit==1 or x%unit}
    return next((X[(r-y*y)%m],y) for y in range(m) if (r-y*y)%m in X)


def finish(H,left,rows,a0,A0):
    K = len(left)
    top = max([2*K,*(p for p,a,c in rows)])
    q = (top+1)//4*4+3
    if q<=top:
        q += 4
    Q = {}
    for h in left:
        while not prime(q) or A0%q==0 or (H-h)%q==0:
            q += 4
        Q[q] = h
        q += 4
    mod = [A0,*[p*p for p,a,c in rows],*Q]
    Z = [coordinate(a0-H,A0)]
    Z += [coordinate(a-H,p*p) for p,a,c in rows]
    Z += [coordinate(h-H,p,p) for p,h in Q.items()]
    D = prod(mod)
    x,y = (crt(t,mod) for t in zip(*Z))
    x,y = min(x,D-x),min(y,D-y)
    for t in range(2*K+1):
        u = x+D*t
        n = H+u*u+y*y
        if all(hits(n,h,p) for p,h in Q.items()):
            assert n%A0==a0%A0 and all(n%(p*p)==a for p,a,c in rows)
            return n,u,y,Q,t
    raise AssertionError('union bound')


def penalty(p,H,h):
    b = p*p-2*p+2
    if (H-h)%p:
        return F(0)
    return F(p-1-int((H-h)%(p*p)!=0),b)


def order3(q):
    j,r = 1,3%q
    while r!=1:
        r = (3*r)%q
        j += 1
    assert 3**j>=q+1
    return j


def fixture():
    H = 3**8+5**5
    A0,a0 = 128,126
    P = (7,11,19,23,31,43,47,59)
    assert all(prime(p) and p%4==3 and gcd(p,3*A0)==1 for p in P)
    assert norm2(a0-H,7)
    xs,ys = powers(3,H),powers(5,H)
    S = sorted({a+b for a,b in product(xs,ys) if a+b<H})
    L = [h for h in S if norm2(a0-h,7)]
    assert H==9686 and len(S)==52 and len(L)==24

    p = 7
    h0,h1,h2 = 2,26,82
    legal = [r for r in range(p*p) if not hits(r,H,p)]
    assert all(h in S for h in (h0,h1,h2))
    assert len(legal)==43
    assert [sum(hits(r,h,p) for r in legal) for h in (h0,h1,h2)]==[6,1,0]
    assert [r for r in legal if hits(r,h1,p)]==[H%(p*p)]
    assert planner(H,[h1,h2],[p])[2]==(h2,)

    J,rows,K = planner(H,L,P)
    assert J==F(114999925669905094375,7164707001689909763)
    assert K==(106,628,634)
    assert rows==[(7,0,5),(11,15,4),(19,29,3),(23,6,3),
                  (31,21,2),(43,7,2),(47,9,1),(59,5,1)]

    base = prod(F(p*p-2*p+2,p*p-p+1) for p in P)
    total = F(0)
    for bits in product((0,1),repeat=len(P)):
        R = [p for p,b in zip(P,bits) if b]
        q = prod(R)
        if q>H:
            continue
        eligible = [h for h in L if (H-h)%q==0]
        if q>1:
            r = order3(q)
            count = sum((H-a-b)%q==0 and a+b<H for a,b in product(xs,ys))
            assert len(eligible)<=count<=len(ys)*((len(xs)-1)//r+1)
        total += sum(prod(penalty(p,H,h) for p in R) for h in eligible)
    assert base*total==J

    n,x,y,Q,t = finish(H,K,rows,a0,A0)
    assert Q=={67:106,71:628,79:634} and t==0
    assert all(not norm2(n-h,7) or
               any(hits(n,h,p) for p in (*P,*Q)) for h in S)
    assert n==H+x*x+y*y and n>H
    assert (x,y)==(331422541285873928229320064262,
                    148044261484997121641478061442)
    print('minimum',H,'n',n)
    print('shifts',len(S),'after 2-adic',len(L),'expected',J,'remaining',K)
    print('grouped rows',rows,'private',Q,'t',t)
    print('PASS exact overlaps and divisor expansion')


if __name__=='__main__':
    fixture()
