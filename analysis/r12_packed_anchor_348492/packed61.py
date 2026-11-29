"""Two-level CRT support packing for the frozen A303656 parent box."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm,prod

import menus50 as M
import weighted as W
import anchor as H
from pair54 import pair_caps
from triangle import triple
from pair54 import S as S54
from q3 import q3
from q11 import block11
from pair13 import cap13

SUPPORT=((7,13,23),(19,29),(31,37),(41,43),(47,67),(59,79),(61,89),(73,83))

def locals_in_period(period,m):
    while (g:=gcd(period,m))!=1:
        period//=g
    return period==1


REFINED=((3,),(5,),(11,),(17,))+SUPPORT

COARSE=((3,), (5,7,13,19,23,29), (11,), (17,), (31,37,41,43),
        (47,53,67), (59,61,71,79,89), (73,83,97,101))

def ceil(t):
    return t.__ceil__()

def masked(values, mask):
    return prod(v for i,v in enumerate(values) if not (mask>>i)&1)

def mask(t, moduli):
    return sum(1<<i for i,m in enumerate(moduli) if gcd(t,m)!=1)

def improved(old, coarse=REFINED, trace=None, keys=None, local=False, supports=SUPPORT):
    R,X,Y=W.base()
    G=W.columns()
    fine=tuple((q,) for q in W.Q)+supports
    fm,cm=tuple(map(prod,fine)),tuple(map(prod,coarse))
    assert len(set(sum(coarse,())))==sum(map(len,coarse))
    parents=[next(i for i,m in enumerate(cm) if gcd(m,f)==f) for f in fm]
    edge=tuple((i,tuple(j for j,k in enumerate(parents) if i==k))
               for i in range(len(cm)))
    oldanchors=set().union(*map(set,W.A))
    period={p:lcm(a,b) for p,(a,b) in R.items()}
    fine_rows=tuple(tuple(p for p,v in period.items()
                          if p not in oldanchors and locals_in_period(v,m))
                    if j>=4 else () for j,m in enumerate(fm))
    far=set().union(*map(set,fine_rows))
    assert len(far)==sum(map(len,fine_rows))
    assert {547,967,599}<=set(fine_rows[4])
    assert all(R[p]==(a,b) for p,a,b in (
        (547,7,91),(967,161,161),(599,299,299),
        (7,3,1),(19,9,1),(163,81,3),(487,243,3),(1459,729,27),
        (39367,19683,27),(23,11,11),(67,11,11),(727,121,121),
        (2179,121,121),(2663,1331,1331)))
    crossing=[[] for m in cm]
    outer=[]
    for p,t in period.items():
        if p in oldanchors|far:
            continue
        z=next((j for j,m in enumerate(cm) if locals_in_period(t,m)),None)
        (outer if z is None else crossing[z]).append(p)

    assert len(R)==len(oldanchors)+len(far)+sum(map(len,crossing))+len(outer)
    outer_mask={p:mask(period[p],cm) for p in outer}
    inner_mask={p:mask(period[p],fm) for row in crossing for p in row}
    gt={p:lcm(W.odd(a),W.odd(b)) for p,(m,a,b) in G.items()}
    gm={p:(mask(t,cm),mask(t,W.Q)) for p,t in gt.items()}
    signset=5*7*29
    signblock=next((i for i,m in enumerate(cm) if gcd(m,signset)==signset),None)
    signmask=mask(signset,cm)
    readsign=mask(signset,fm)
    signs=W.sign_counts()
    Q=pair_caps(R)
    assert pow(5,18*698,599)==pow(5,6,599)
    exact={
        (1,0):F(triple(1,0)[1],2093**2),
        (0,3):F(triple(0,3)[1],2093**2),
    }
    for c,d in (product(range(2),range(18)) if keys is None else keys):
        opts=sorted({D for _,V in M.branches(c,d) for D in V})
        groups=W.A if opts[0] is None else ((163,),)+W.A[1:]
        B=[tuple(W.union_beta(R,g,c,d,D) for g in groups) for D in opts]
        def caps(p):
            a,b=R[p]
            g=gcd(a,9) if opts[0] is not None else 1
            mult=[[sum(x%g==r for x in D) for r in range(g)] if D else [1]
                  for D in opts]
            f=W.exact if p<=12000 else H.upper
            v=f(p,a,b,c,d,g,mult)
            return [F(k,sum(t)*(a//g)*b) for k,t in zip(v,mult)]
        omit={547,967}
        alpha=Q[c,d][0]
        if (c,d%6) in exact:
            alpha=exact[c,d%6]
            omit.add(599)
        if local and (c,d)==(1,3):
            alpha=cap13()+caps(967)[0]
            omit.add(599)
        extra=[sum((caps(p)[0] for p in row if p not in omit),F())
               for row in fine_rows[4:]]
        extra[0]+=alpha
        fbeta=[beta+tuple(1-z for z in extra) for beta in B]
        cbeta=[[prod(fbeta[i][j] for j in L) for _,L in edge]
               for i in range(len(opts))]
        def weight(v,i,k,t):
            return v*prod(fbeta[i][j] for j in edge[k][1] if not ((t>>j)&1))
        for k,rows in enumerate(crossing):
            for p in rows:
                for i,v in enumerate(caps(p)):
                    cbeta[i][k]-=weight(v,i,k,inner_mask[p])
        if local and (c,d)==(1,3):
            assert len(opts)==1 and coarse==tuple((q,) for q in W.Q)+supports
            assert set(crossing[0])=={487,1459,39367}
            assert set(crossing[2])=={727,2179,2663}
            assert q3()[1]==F(245689,531441)
            assert block11()[1]==F(1866,14641)
            cbeta[0][0]=1-q3()[1]
            cbeta[0][2]=1-block11()[1]
        sign=F(signs[c,d],5*203**2)
        if signblock is not None:
            for i in range(len(opts)):
                cbeta[i][signblock]-=weight(sign,i,signblock,readsign)
        assert all(0<x<=1 for v in cbeta for x in v)
        per_mask=[defaultdict(int) for _ in opts]
        for p in outer:
            z=outer_mask[p]
            for i,v in enumerate(caps(p)):
                per_mask[i][z]+=W.unit(v)
        for i,D in enumerate(opts):
            v=cbeta[i]
            discount={z:masked(v,z) for z in set(per_mask[i])|{t for t,_ in gm.values()}}
            budget=(W.T*prod(v)).__floor__()
            budget-=sum(ceil(discount[z]*n) for z,n in per_mask[i].items())
            if signblock is None:
                budget-=ceil(W.T*sign*masked(v,signmask))
            charges={p:ceil(n*discount[gm[p][0]]/masked(B[i],gm[p][1]))
                     for p,n in old[c,d,D][1].items()}
            yield (c,d,D), (budget,charges)
        if trace:
            trace(c,d,opts)

SPECIAL=((7,13,23),(19,29,101),(31,37,53),(41,43),
         (47,67),(59,79),(61,89,71),(73,83,97))
S=S54|{61,431,607,683,2131,2671,3187}

def main():
    old=M.scores()
    base=dict(improved(old))
    C=REFINED[:4]+SPECIAL
    result=base|dict(improved(old,C,keys=[(1,3)],local=True,supports=SPECIAL))
    A=[(c,d,E,V) for c,d in product(range(2),range(18))
       for E,V in M.branches(c,d)]
    assert len(A)==180 and len(result)==900
    assert len(S)==61 and W.SIX<=S and S<=W.columns().keys()
    left=W.columns().keys()-S
    assert len(left)==19 and max(left)==523
    def margin(c,d,D):
        b,w=result[c,d,D]
        return b-sum(w[p] for p in S)
    best=min((max((margin(c,d,D),D) for D in V),c,d,E) for c,d,E,V in A)
    assert best==((137371154,(1,2,8)),1,6,(1,2,7,8))
    def cost(T,k,c,d,V):
        return min((sum(sorted(w.values())[:k])-b,D)
                   for D in V for b,w in [T[c,d,D]])
    assert cost(base,61,1,3,[None])==(41357776,None)
    assert cost(result,61,1,3,[None])==(-688657276,None)
    E=tuple(x for x in range(9) if x!=4 and (pow(3,1+2*x,7)+1)%7!=4
            and (pow(3,1+2*x,19)+1)%19!=16)
    assert E==(1,5,7,8)
    V=next(V for c,d,B,V in A if (c,d,B)==(1,0,E))
    assert len(V)==15
    excess=cost(result,62,1,0,V)
    assert excess[0]==1244090239
    baseline=dict(improved(old,COARSE,keys=[(1,0)]))
    assert cost(baseline,55,1,0,V)[0]==21836708362
    assert triple(1,0)[:6]==((2093,2093),82350,82698,(0,0,496),299,49)
    print("PASS: 61 added on one common parent; 19 gaps")
    print("Minimum branch margin:",best)
    print("Minimum 62-row excess:",excess)
    print("Broad merge 55-row excess:",cost(baseline,55,1,0,V))
    print("Tight-phase adaptation, 61 cheapest:",
          cost(base,61,1,3,[None])[0],cost(result,61,1,3,[None])[0])

if __name__=='__main__':
    main()
