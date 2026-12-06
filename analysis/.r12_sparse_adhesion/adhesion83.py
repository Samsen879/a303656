from collections import Counter, defaultdict
from itertools import groupby, product
from math import gcd, isqrt, prod

from frontier80 import E, N3, supports
from jointcap79 import guard, legal_labels, mass, points, remainder
from separator81 import PS
from window77 import D, GUARDS, frozen, panel, valuation

def oracle(rows,w):
    best = 0
    for masks in product(*(A.values() for A in rows)):
        u = 0
        for m in masks:
            u |= m
        best = max(best,mass(u,w))
    return best

def owners(A):
    out = {}
    for a,mask in A.items():
        for x in points(mask):
            assert a is not None and x not in out
            out[x] = a
    return out

def advance(state,x,left,right):
    if state is None:
        return None
    a,b = state
    if left.get(x)==a:
        return state
    r = right.get(x)
    if r is None or (b is not None and b!=r):
        return None
    return a,r

def join(A,B,lobes,w):
    assert A and B and all(v>=0 for v in w)
    L,R = owners(A),owners(B)
    u = {a:mass(m,w) for a,m in A.items()}
    v = {b:mass(m,w) for b,m in B.items()}
    C = defaultdict(lambda:defaultdict(int))
    for x in L.keys() & R.keys():
        C[L[x]][R[x]] -= w[x]
    cnt = Counter(overlap=sum(map(len,C.values())))
    core_deltas = {(a,b):q for a,col in C.items() for b,q in col.items()}
    seen = base = 0
    for Q in lobes:
        assert None in Q and Q[None]==0
        assert all(m.bit_count()<=1 for m in Q.values())
        S = supports((Q,))[0]
        assert seen&S==0
        seen |= S
        seq = sorted((x for x in points(S) if w[x]),
                     key=w.__getitem__,reverse=True)
        if not seq:
            continue
        levels = [(q,list(g)) for q,g in groupby(seq,key=w.__getitem__)]
        base += w[seq[0]]
        a,b = L.get(seq[0]),R.get(seq[0])
        U = None if a is None else (a,None)
        V = None if b is None else (b,None)
        for j,(q,group) in enumerate(levels):
            d = q-(levels[j+1][0] if j+1<len(levels) else 0)
            for x in group:
                U = advance(U,x,L,R)
                V = advance(V,x,R,L)
            cnt["levels"] += 1
            a = U[0] if U is not None and U[1] is None else None
            b = V[0] if V is not None and V[1] is None else None
            if a is not None:
                u[a] -= d
                cnt["unary"] += 1
            if b is not None:
                v[b] -= d
                cnt["unary"] += 1
            if a is not None and b is not None:
                C[a][b] += d
                cnt["duplicate"] += 1
            pairs = set()
            if U is not None and U[1] is not None:
                pairs.add(U)
            if V is not None and V[1] is not None:
                pairs.add(V[::-1])
            for i,k in pairs:
                if i!=a and k!=b:
                    C[i][k] -= d
                    cnt["mixed"] += 1

    C = {a:{b:q for b,q in s.items() if q} for a,s in C.items()}
    cnt["exceptions"] = sum(map(len,C.values()))
    order = sorted(v,key=v.get,reverse=True)
    best = ans = None
    for a,z in u.items():
        O = C.get(a,{})
        candidates = list(O.items())
        for b in order:
            cnt["lookup"] += 1
            if b not in O:
                candidates.append((b,0))
                break
        for b,q in candidates:
            cnt["scores"] += 1
            y = base+z+v[b]+q
            if best is None or y>best:
                best,ans = y,(a,b)
    return best,ans,(base,u,v,C,core_deltas,cnt)

def table_value(packet,a,b):
    base,u,v,C,*_ = packet
    return base+u[a]+v[b]+C.get(a,{}).get(b,0)

def synthetic():
    A = {None:0,1:1,2:2}
    B = {None:0,3:1,4:2}
    Q = {None:0,5:1,6:2}
    cap,_,data = join(A,B,(Q,),(1,1))
    assert cap==oracle((A,B,Q),(1,1))==2
    assert data[-1]["mixed"]==2 and data[-1]["duplicate"]==0
    try:
        join(A,B,(Q,Q),(1,1))
    except AssertionError:
        pass
    else:
        raise AssertionError("overlapping lobe supports accepted")

def main():
    synthetic()
    R = panel()
    limits = ((1,39),(2,39),(3,25))
    for y,x in limits:
        assert remainder(N3,x,y)>0>=remainder(N3,x+1,y)
    assert N3<3+5**72
    F = tuple((x,y) for y,h in limits
              for x in sorted(frozen(0,h,N3,y,R,D,GUARDS)))
    guard(N3,F,R)
    assert len(F)==22
    value = prod(remainder(N3,x,y) for x,y in F)
    rest = set(R)-set(GUARDS)
    g = gcd(value,prod(rest))
    assert {p for p in rest if g%p==0}==set(PS)|{61,89}
    for p in (61,89):
        assert R[p][0]==p*p and valuation(value,p)==1
        assert legal_labels(N3,F,p,p*p)[1]=={None:0}

    M = tuple(legal_labels(N3,F,p,R[p][0])[1] for p in PS)
    w = tuple(4*v+(i==3) for i,v in enumerate(E))
    A,B,Q,S = (M[i] for i in (0,2,4,5))
    side = (M[1],M[3])
    c,d = supports(side)
    assert c|d==((1<<22)-(1<<17))
    assert all(m<1<<17 for Y in (A,B,Q,S) for m in Y.values())

    cap,winner,data = join(A,B,(Q,S),w)
    end,_,_ = join(*side,(),w)
    assert end==oracle(side,w)==36
    assert cap==133 and cap+end==oracle(M,w)==169
    assert winner==(43,8) and prod(map(len,M))==368640
    for a,b in product(A,B):
        actual = max(mass(A[a]|B[b]|c|d,w)
                     for c,d in product(Q.values(),S.values()))
        assert table_value(data,a,b)==actual
    stat = data[-1]
    assert stat=={"duplicate":1,"exceptions":19,"levels":10,"lookup":22,
                  "mixed":3,"overlap":16,"scores":35,"unary":2}
    print("Core",cap,"side",end,"sparse stats",dict(sorted(stat.items())))

    base,u,v,_,old,_ = data
    def baseline(a,b):
        return base+u[a]+v[b]+old.get((a,b),0)
    assert A[43]&B[15]==0
    assert (baseline(43,15),table_value(data,43,15))==(137,129)
    assert (baseline(43,8),table_value(data,43,8))==(132,133)
    assert max(baseline(a,b) for a,b in product(A,B))==137

    ww = tuple(2 if i in (0,1) else 1 for i in range(len(F)))
    def h(X,L):
        return max(mass(m&~X,ww) for m in L.values())
    def signature(a,b):
        X,Y = A[a],B[b]
        return (mass(X,ww),mass(Y,ww),mass(X&Y,ww),
                h(X,Q),h(Y,Q),h(X,S),h(Y,S))
    assert F[:2]==((8,1),(14,1))
    assert signature(69,22)==signature(43,22)==(2,3,0,2,2,1,1)
    _,_,log = join(A,B,(Q,S),ww)
    assert (table_value(log,69,22),table_value(log,43,22))==(7,8)
    assert tuple(oracle(({0:A[a]},{0:B[22]},Q,S),ww)
                 for a in (69,43))==(7,8)

    assert sum(w)==317
    for x,y in ((8,1),(8,3)):
        assert (x,y) in F and all(remainder(N3,x,y)%m for m,_,_ in R.values())
    assert remainder(N3,8,1)==4110546645937176500**2+6214061272858082243**2
    p = 22123
    assert p not in R and p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
    assert valuation(remainder(N3,8,3),p)==1
    print("PASS: 169 covered, 148 panel survival lower bound")

if __name__=="__main__":
    main()
