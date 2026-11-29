from collections import Counter, defaultdict, deque
from itertools import combinations, product
from math import gcd, isqrt, prod

from frontier80 import E, N3, supports
from jointcap79 import guard, legal_labels, mass, points, remainder
from window77 import D, GUARDS, frozen, panel, valuation
from separator81 import PS

def oracle(rows,w):
    best = 0
    for masks in product(*(A.values() for A in rows)):
        u = 0
        for m in masks:
            u |= m
        best = max(best,mass(u,w))
    return best

def solve(rows,w,merge=True):
    supports(rows)
    assert all(q>=0 for q in w)
    H = [{a:mass(a,w) for a in R.values()} for R in rows]
    reads = defaultdict(list)
    for i,A in enumerate(H):
        for a in A:
            for t in points(a):
                reads[t].append((i,a))

    G = [set() for A in H]
    P = defaultdict(lambda:defaultdict(lambda:defaultdict(int)))
    triples = defaultdict(list)
    for t,I in reads.items():
        if len(I)>3:
            raise ValueError("not a pseudoforest")
        if len(I)==3 and w[t]:
            triples[tuple(i for i,a in I)].append((dict(I),w[t]))
        for (i,a),(j,b) in combinations(I,2):
            G[i].add(j)
            G[j].add(i)
            if w[t]:
                P[i,j][a][b] += w[t]
                P[j,i][b][a] += w[t]

    counts = Counter()

    def push(A,B,penalties):
        order = sorted(A,key=A.get,reverse=True)
        out = {}
        counts["entries"] += len(B)
        for b in B:
            O = penalties.get(b,{})
            C = [A[a]-p for a,p in O.items() if a in A]
            counts["penalized"] += len(C)
            outside = next((A[a] for a in order if a not in O),None)
            if outside is not None:
                C.append(outside)
            assert C
            out[b] = B[b]+max(C)
        return out

    live = set(range(len(H)))
    queue = deque(i for i in live if len(G[i])<=1)
    answer = 0
    while queue:
        i = queue.popleft()
        if i not in live:
            continue
        live.remove(i)
        if not G[i]:
            answer += max(H[i].values())
        else:
            j = G[i].pop()
            H[j] = push(H[i],H[j],P[j,i])
            G[j].remove(i)
            if len(G[j])<=1:
                queue.append(j)
    if any(len(G[i])!=2 for i in live):
        raise ValueError("not a pseudoforest")

    stats = []
    while live:
        s = min(live)
        cycle = [s,min(G[s])]
        while True:
            j = next(iter(G[cycle[-1]]-{cycle[-2]}))
            if j==s:
                break
            cycle.append(j)
        live.difference_update(cycle)
        u,t = cycle[-2:]

        T = defaultdict(lambda:defaultdict(int))
        for masks,q in triples[tuple(sorted(cycle))]:
            T[masks[s]][masks[t],masks[u]] += q
        groups = defaultdict(dict)
        for a,v in H[s].items():
            key = (tuple(sorted(P[s,t][a].items())),
                   tuple(sorted(T[a].items())),None if merge else a)
            groups[key][a] = v
        stats.append((len(cycle),len(H[s]),len(groups)))

        best = None
        for (closing,triple,_),first in groups.items():
            scores = first
            for i,j in zip(cycle,cycle[1:]):
                penalty = P[j,i]
                if j==t and triple:
                    penalty = dict(penalty)
                    edited = {}
                    for (b,a),q in triple:
                        if b not in edited:
                            edited[b] = dict(penalty[b])
                        edited[b][a] -= q
                        assert edited[b][a]>=0
                        if not edited[b][a]:
                            del edited[b][a]
                    penalty.update(edited)
                scores = push(scores,H[j],penalty)
            loss = dict(closing)
            value = max(v-loss.get(b,0) for b,v in scores.items())
            best = value if best is None else max(best,value)
        answer += best

    return answer,stats,(counts["entries"],counts["penalized"])

def synthetic():
    rows = tuple({None:0,0:1<<i,1:1<<((i+1)%4)} for i in range(4))
    w = (1,2,4,8)
    assert solve(rows,w)[0]==oracle(rows,w)==15

    rows = tuple({None:0,1:1|(1<<i)} for i in range(1,4))
    w = (2,10,10,10)
    assert solve(rows,w)[0]==oracle(rows,w)==32
    pair_only = max(sum(mass(a,w) for a in B)
                    -sum(mass(a&b,w) for a,b in combinations(B,2))
                    for B in product(*(A.values() for A in rows)))
    assert pair_only==30<32
    print("Four-cycle cap 15; triangle pair-only 30 versus exact 32")

def native():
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
    try:
        solve(M,w)
    except ValueError:
        pass
    else:
        raise AssertionError("the original graph has two cycles")

    order = (0,2,4,1,3)
    total = [0,0]
    loose_total = [0,0]
    cases = 0
    caps = {}
    for t,U in M[5].items():
        G = tuple({a:b&~U for a,b in M[i].items()} for i in order)
        v,cycles,cost = solve(G,w)
        other,_,cost0 = solve(G,w,merge=False)
        assert v==other==oracle(G,w)
        cases += prod(map(len,G))
        loose_total = [a+b for a,b in zip(loose_total,cost0)]
        total = [a+b for a,b in zip(total,cost)]
        assert cycles==[(3,len(set(G[0].values())),8)]
        caps[t] = v+mass(U,w)
        if t==1220:
            B = tuple(next(a for a in A.values() if a&1) for A in G[:3])
            a,b,c = B
            assert F[0]==(8,1) and (a&b&c)==1
            literal = mass(a|b|c,w)
            pair = (sum(mass(x,w) for x in B)
                    -sum(mass(a&b,w) for a,b in combinations(B,2)))
            assert N3%1223==1220 and (v,pair,literal)==(145,16,20)
            assert cost==(156,61) and cost0==(308,109)
            print("Actual branch",v,cycles,"triple test",pair,literal)

    assert caps[1220]==caps[154]==max(caps.values())==169
    assert cases==368640
    assert total==[1608,611] and loose_total==[3039,1049]
    print("Branch caps",caps)
    print("Message counts",total,"unmerged",loose_total,"Cartesian",cases)

    assert sum(w)==317
    for x,y in ((8,1),(8,3)):
        assert (x,y) in F and all(remainder(N3,x,y)%m for m,_,_ in R.values())
    assert remainder(N3,8,1)==4110546645937176500**2+6214061272858082243**2
    p = 22123
    assert p not in R and p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
    assert valuation(remainder(N3,8,3),p)==1
    print("PASS: exact cap 169, certified panel mass 148")

if __name__=="__main__":
    synthetic()
    native()
