from collections import Counter, defaultdict
from itertools import combinations
from math import gcd, isqrt, prod

from frontier80 import N3, E, exact, order_min, supports
from jointcap79 import guard, legal_labels, mass, points, remainder
from window77 import D, GUARDS, frozen, panel, valuation

PS = (71,1951,23,67,179,1223)

def forest(rows,w):
    A = tuple(tuple(dict.fromkeys(row.values())) for row in rows)
    assert all(0 in a for a in A)
    B = supports(rows)
    owners = [{i:a for a in labels for i in points(a)} for labels in A]
    readers = defaultdict(list)
    for i,bag in enumerate(B):
        for t in points(bag):
            readers[t].append(i)
    G = [defaultdict(list) for _ in B]
    for t,I in readers.items():
        if len(I)>2:
            raise ValueError("reader graph is cyclic")
        if len(I)==2:
            i,j = I
            G[i][j].append(t)
            G[j][i].append(t)

    seen = set()
    entry = overlap_count = 0

    def visit(i,parent):
        nonlocal entry,overlap_count
        if i in seen:
            raise ValueError("reader graph is cyclic")
        seen.add(i)
        v = {a:mass(a,w) for a in A[i]}
        for j,shared in G[i].items():
            if j==parent:
                continue
            H = visit(j,i)
            O = defaultdict(lambda:defaultdict(int))
            for t in shared:
                O[owners[i][t]][owners[j][t]] += w[t]
            order = sorted(H,key=H.get,reverse=True)
            entry += len(v)
            overlap_count += sum(map(len,O.values()))
            for a in v:
                hits = O[a]
                disjoint = next(H[b] for b in order if b not in hits)
                v[a] += max([disjoint]+[H[b]-q for b,q in hits.items()])
        return v

    ans = 0
    for i in range(len(A)):
        if i not in seen:
            ans += max(visit(i,None).values())
    return ans,(entry,overlap_count)

def drop(rows,J):
    return tuple(row for i,row in enumerate(rows) if i not in J)

def clear(rows,u):
    return tuple({t:a&~u for t,a in row.items()} for row in rows)

def test():
    R = panel()
    limits = ((1,39),(2,39),(3,25))
    assert N3<3+5**72
    for y,x in limits:
        assert remainder(N3,x,y)>0>=remainder(N3,x+1,y)
    F = tuple((x,y) for y,h in limits
              for x in sorted(frozen(0,h,N3,y,R,D,GUARDS)))
    assert len(F)==22
    guard(N3,F,R)
    w = tuple(4*v+(i==3) for i,v in enumerate(E))
    value = prod(remainder(N3,x,y) for x,y in F)
    rest = set(R)-set(GUARDS)
    g = gcd(value,prod(rest))
    assert {p for p in rest if g%p==0}==set(PS)|{61,89}
    for p in (61,89):
        assert R[p][0]==p*p and valuation(value,p)==1
        assert legal_labels(N3,F,p,p*p)[1]=={None:0}

    M = tuple(legal_labels(N3,F,p,R[p][0])[1] for p in PS)
    B = supports(M)
    assert tuple(map(len,M))==(16,6,12,4,8,10)
    assert R[71]==(71,35,5) and R[23]==(23,11,11)
    assert gcd(35,11)==gcd(5,11)==1 and (B[0]&B[2]).bit_count()==16
    assert R[67][1:]==R[23][1:] and B[2]&B[3]==0
    inc = Counter(tuple(p for p,b in zip(PS,B) if (b>>i)&1)
                  for i in range(22))
    assert inc=={(71,23,179):6,(71,23,1223):9,(71,23):1,
                 (71,179):1,(1951,67):4,(1951,):1}
    order,b = order_min(M)
    assert b==16 and exact(M,w,order)==(169,(16,582,8376))
    assert inc[71,23]+2*(inc[71,23,179]+inc[71,23,1223])==31
    pair_cuts = tuple(sum((B[i]&B[j]).bit_count()
                          for i in order[:k] for j in order[k:])
                      for k in range(1,len(order)))
    assert pair_cuts==(13,31,31,0,4)
    try:
        forest(M,w)
    except ValueError:
        pass
    else:
        raise AssertionError("cyclic graph accepted as forest")

    trade = tuple(min(order_min(drop(M,J))[1]
                      for J in combinations(range(len(M)),k))
                  for k in range(4))
    assert trade==(16,9,4,0)

    core = tuple(M[i] for i in (0,4,5))
    last = tuple(M[i] for i in (1,3))
    assert (B[0]|B[2]|B[4]|B[5])&(B[1]|B[3])==0
    end,metric = forest(last,w)
    assert end==36
    entries,hits = metric
    out = {}
    residual_width = Counter()
    frontier_visits = 0
    for t,u in M[2].items():
        v,(n,m) = forest(clear(core,u),w)
        entries += n
        hits += m
        out[t] = mass(u,w)+v+end
        L = clear(drop(M,(2,)),u)
        ord2,b2 = order_min(L)
        residual_width[b2] += 1
        c,stat = exact(L,w,ord2)
        frontier_visits += stat[2]
        assert out[t]==mass(u,w)+c
    assert max(out.values())==out[8]==169
    assert residual_width=={7:1,8:7,9:4}
    assert (frontier_visits,entries,hits)==(2635,364,181)
    print("Incidences",sorted(inc.items()))
    print("Optimal widths",trade,"pairwise projection width",max(pair_cuts))
    print("Branch caps",out,"width distribution",dict(residual_width))
    print("Frontier transitions, forest entries, penalized pairs",
          frontier_visits,entries,hits)

    assert sum(w)==317
    for x,y in ((8,1),(8,3)):
        assert (x,y) in F
        assert all(remainder(N3,x,y)%m for m,_,_ in R.values())
    assert remainder(N3,8,1)==4110546645937176500**2+6214061272858082243**2
    p = 22123
    assert p not in R and p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
    assert valuation(remainder(N3,8,3),p)==1
    print("PASS: exact cap 169, panel survival at least 148")

if __name__=="__main__":
    test()
