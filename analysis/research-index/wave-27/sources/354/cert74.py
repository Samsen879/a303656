from fractions import Fraction as F
from inspect import getsource
from itertools import combinations,product
from math import gcd,prod
from sys import argv
from types import SimpleNamespace

from orbit73 import ORB,ORDER
from guarded74 import G,P,S,W,B,C,M,PH0,OLD0,legal,margin

X=tuple(range(9))
FIVE=tuple(tuple(x for x in X if x%3!=r and x!=j)
           for r in range(3) for j in X if j%3!=r)
FOUR=tuple(tuple(sorted((x+k)%9 for x in (1,2,4,5))) for k in X)
TRI=tuple(D for D in combinations(X,3) if len({x%3 for x in D})==2)
HARD=((1,0),(1,6),(1,9),(1,12),(1,15))
P14=(1,14)
REST=tuple(p for p in product(range(2),range(18)) if p not in HARD+ORDER+(P14,))
GUARDS={
    (1,6):((1,2,2,2,4,5,5,5),(1,4,5,5,5,8,8,8),(1,2,2,2,7,8,8,8),
           (1,3,6),(0,1,6)),
    (1,9):((0,3,6,7),),
    (1,12):((0,1,3,6),(0,3,7),(3,6,7),(0,6,7)),
    (1,15):(),
}

def batch(phases,V):
    menu=[(None,V)]
    src=C.change(getsource(M.scores),'for c,d in product(range(2),range(18)):',
                 'for c,d in phases:')
    src=C.change(src,'assert len(table)==900','assert len(table)==len(phases)*len(V)')
    env=dict(vars(M),phases=phases,V=V,branches=lambda c,d:menu)
    exec(src,env)
    old=env['scores']()
    env=dict(vars(P),M=SimpleNamespace(branches=lambda c,d:menu))
    exec(getsource(P.improved),env)
    T={p:{} for p in phases}
    for (c,d,D),(b,w) in env['improved'](old,keys=phases):
        T[c,d][D]=b-sum(w[p] for p in S)
    assert all(len(cost)==len(V) for cost in T.values())
    return T

def coverage(phase,cost):
    positive=[(m,D) for D,m in cost.items() if m>0]
    rows={}
    for n in range(133):
        allowed=set(legal(phase,n))
        if phase in ((1,0),(1,9)):
            allowed.discard(4)
        rows[n]=max(((m,D) for m,D in positive if set(D)<=allowed),default=None)
    return rows

def show(phase,rows,fail=()):
    assert len(rows)==133 and tuple(n for n,v in rows.items() if v is None)==fail
    minimum=min((m,n,D) for n,v in rows.items() if v is not None for m,D in (v,))
    print(phase,'covered',133-len(fail),'uncovered',fail,'minimum',minimum,flush=True)

def standard():
    assert len(REST)==27
    for phases,V in ((REST,FIVE),(ORDER,ORB)):
        for phase,cost in batch(phases,V).items():
            show(phase,coverage(phase,cost))

def hypergraph():
    cost=batch((P14,),TRI+FOUR)[P14]
    assert len(TRI)==54 and len(set(FOUR))==9
    assert min(cost[D] for D in FOUR)==50969914185
    show(P14,coverage(P14,{D:cost[D] for D in FOUR}))
    assert any(v is None for v in coverage(P14,{D:cost[D] for D in FOUR[1:]}).values())
    dual=((1,(1,0,1,0,1,0)),(2,(1,0,1,1,1,1)),(4,(2,2,1,3,1,1)))
    primal=(
        (1,((1,2,4,5),(1,2,7,8),(4,5,7,8))),
        (2,((0,2,3,8),(0,2,3,8),(0,5,6),(2,3,5,6),(5,6,8))),
        (2,((0,1,6,7),(0,1,6,7),(0,3,4),(1,3,4),(3,4,6,7))),
    )
    total=F()
    for r,((q,Y),(k,P0)) in enumerate(zip(dual,primal)):
        U=tuple(x for x in X if x%3!=r)
        y=dict(zip(U,(F(a,q) for a in Y)))
        D=[D for D,m in cost.items() if m>0 and set(D)<=set(U)]
        assert all(sum(y[j] for j in U if j not in d)<=1 for d in D)
        assert all(d in D for d in P0)
        assert all(sum(j not in d for d in P0)>=k for j in U)
        assert sum(y.values())==F(len(P0),k)
        assert all(set(a)&set(b) for a,b in combinations(D,2))
        assert sum(d in FOUR for d in D)==3
        print('hypergraph',r,len(D),sum(y.values()),3,flush=True)
        total+=sum(y.values())
    assert total==8

def guarded():
    for phase,V in GUARDS.items():
        U=dict(M.branches(*phase))
        menu=list(U.items())
        if phase==(1,6):
            from joint66 import E45,D45
            menu=[(e,ds+((D45,) if e==E45 else ())) for e,ds in menu]
            T=C.refined(phase,menu)
            cost={D:B.margin(T,phase,D,S) for _e,ds in menu for D in ds}
        else:
            D=tuple(sorted(set(sum(U.values(),()))))
            cost=batch((phase,),D)[phase]
        if V:
            packs=P.SPECIAL if phase==(1,6) else P.SUPPORT
            T=G.ledger(phase,[(None,V)],packs)
            for D in V:
                cost[D]=max(cost.get(D,-10**12),margin(phase,D,T[D])[0])
        show(phase,coverage(phase,cost))

def zero():
    V=tuple(sorted({OLD0.get(e,e) for e,_ in M.branches(*PH0)}))
    T=G.ledger(PH0,[(None,V)],B.PACK)
    rows=coverage(PH0,{D:margin(PH0,D,T[D])[0] for D in V})
    show(PH0,rows,(34,41,109,118,130))
    from residual74 import residual
    rows.update(residual())
    show(PH0,rows,(34,109,130))

if __name__=='__main__':
    R,_,_=W.base()
    assert len(S)==68 and S==G.S|{223} and W.SIX<=S<=W.columns().keys()
    assert (R[7],R[19])==((3,1),(9,1))
    assert all(pow(5,18,p)==1 for p in (7,19))
    assert gcd(9,5*203)==1
    assert P.mask(5*7*29,tuple(map(prod,P.REFINED)))==50
    assert set(W.sign_counts()[1,d] for d in range(18))=={87}
    for task in argv[1:] or ['standard','hypergraph','guarded','zero']:
        globals()[task]()
