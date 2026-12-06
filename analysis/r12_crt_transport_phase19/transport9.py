"""Same-marginal transport at the native (1,9) pressure leaf."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations_with_replacement, product
from math import prod

import guard67 as G
from crt_gate import dot,profile,row,stripes
from global67 import targets
from transport_lp import maximize,verify

P,W,S=G.P,G.W,G.S|{223}
PHASE=(1,9)
E=(0,3,6,7)


def scoring(ledger,selected):
    v0,outer,sign,sm,place,gm,inner,old=ledger
    assert place is None and sm==50 and sign==F(87,5*203**2)
    u3=P.masked(v0,3)
    r3=outer.get(3,0)
    @cache
    def base(loss,delta):
        v=(v0[0]+delta,1-F(loss,15625),*v0[2:])
        assert 0<v[0]<=1 and 0<v[1]<=1
        u={m:P.masked(v,m) for m in set(outer)|{gm[p][0] for p in selected}|{sm}}
        good=(W.T*prod(v)).__floor__()
        bad=P.ceil(W.T*sign*u[sm])
        bad+=sum(P.ceil(u[m]*r) for m,r in outer.items() if m!=3)
        bad+=sum(P.ceil(old[p]*u[gm[p][0]]/P.masked(inner,gm[p][1]))
                 for p in selected)
        return good-bad
    return lambda loss,delta,cap:base(loss,delta)-P.ceil(u3*(r3+W.unit(cap)))


def column(phase,D,ledger,selected):
    margin=scoring(ledger,selected)
    den,cols=G.profiles(phase,D)
    for f,(loss,i,j) in G.states(phase).items():
        for t,(n,H) in enumerate(cols):
            cap=F(max(G.dot(g,f) for g in H),den*3125)
            yield (i,j,t),margin(loss,n,cap)


def matrix(phase,E,laws,packs,selected):
    F0=G.ledger(phase,[(E,laws)],packs)
    C=[dict(column(phase,D,F0[D],selected)) for D in laws]
    ids=tuple(C[0])
    assert all(set(v)==set(ids) for v in C)
    A=[tuple(c[s] for c in C) for s in ids]
    return ids,A,F0


def label(p,x,y=0):
    return (pow(3,1+2*x,p)+pow(5,9+18*y,p))%p


def literal():
    f=tuple(sum(label(11,x,y)!=10 and label(151,x,y)!=0
          for x in range(r,125,5) for y in range(125)) for r in range(5))
    assert f==(3000,2375,2375,2375,3000)
    u,v,m=Counter(),Counter(),Counter()
    for x,y in product(range(405),range(3)):
        if x%9 in E and label(163,x,y)!=34:
            a,b=label(31,x,y),label(271,x,y)
            w=f[x%5]
            u[a]+=w
            v[b]+=w
            m[a,b]+=w
    assert max((x+y-m[a,b],a,b) for a,x in u.items() for b,y in v.items())==(
        385125,13,31)
    n=75167580597
    assert n%133==123 and tuple(n%p for p in (7,19,11,151,163,31,271))==(
        4,9,10,0,34,13,31)
    assert label(19,1)==9 and label(19,4)==0
    print('literal pair numerator 385125; same-marginal residue 1 forbidden',flush=True)


def tv(D):
    a,b=Counter(E),Counter(D)
    return F(sum(abs(a[r]-b[r]) for r in a.keys()|b.keys()),8)


def ablation(frozen):
    # Keep row 163 in the inherited 3-block budget, without conditioning on it.
    a,b=G.MIX
    domain=sum(1<<(x*b+y) for x,y in product(range(a),range(b)) if x%9 in E)
    bins=stripes(G.MIX,G.SEP)
    U,V=(set(row(G.MIX,p,*PHASE)) for p in G.PAIR)
    H={profile((u|v)&domain,bins) for u,v in product(U,V)}
    margin=scoring(frozen,S)
    minimum=min((margin(loss,F(0),F(max(dot(g,f) for g in H),
                                   domain.bit_count()*3125)),i,j)
                for f,(loss,i,j) in G.states(PHASE).items())
    assert minimum==(14090733296,10,0)
    print('without conditioning on row 163',minimum,flush=True)


def main():
    literal()
    ns=targets(PHASE,E)
    assert ns==(123,) and len(S)==68
    legal=tuple(x for x in range(9) if label(7,x)!=4 and label(19,x)!=9)
    assert legal==(0,3,4,6,7)
    cls=Counter(x%3 for x in E)
    assert cls=={0:3,1:1}
    laws=tuple(tuple(sorted((*a,b))) for a in combinations_with_replacement((0,3,6),3)
              for b in (4,7))
    assert len(laws)==20 and E in laws
    assert all(set(D)<=set(legal) and Counter(x%3 for x in D)==cls for D in laws)
    ids,A,ledger=matrix(PHASE,E,laws,P.SUPPORT,S)
    ablation(ledger[E])
    assert len(ids)==48411
    minima={D:min((r[j],s) for s,r in zip(ids,A)) for j,D in enumerate(laws)}
    assert minima[E]==(20302841315,(10,0,34))
    assert minima[0,3,4,6]==(-21451010743,(10,0,1))
    assert all(m<0 for D,(m,_) in minima.items() if D!=E)
    for D in laws:
        print(D,minima[D],flush=True)
    x,z,y=maximize(A)
    verify(A,(x,z,y))
    j=laws.index(E)
    i=ids.index((10,0,34))
    assert x[j]==1 and z==20302841315 and y=={i:F(1)}
    r=A[i]
    gap=z-max(v for D,v in zip(laws,r) if D!=E)
    penalty=min((z-v)/tv(D) for D,v in zip(laws,r) if D!=E)
    assert gap==29546933224 and penalty==118187732896
    print('states',len(ids),'primal',x,'objective',z,flush=True)
    print('gap',gap,'TV slope',penalty,flush=True)
    print('dual',[(ids[i],v,A[i]) for i,v in y.items()],flush=True)
    print('inherited law under new guard',min(r[laws.index(E)] for r in A),flush=True)

if __name__=='__main__':
    main()
