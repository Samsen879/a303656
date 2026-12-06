"""Exact test of one 66-row selection over all parent branches."""
from inspect import getsource
from itertools import product
from types import SimpleNamespace

import joint66_local as L
from cond6 import coupled, states, D6
from control66 import control

A,B,C,H,M,P=L.A,L.B,L.C,L.H,L.M,L.P
S=H.S|{167}
E45=(2,4,5,8)
D45=(2,2,2,4,4,5,5,5,8,8,8)
E14=(1,2,4,7)
D14=(1,1,2,2,2,4,4,7)
ES=((1,5,8),(1,2,7,8))

def extra14():
    phase=(1,14)
    menu=[(E14,(D14,))]
    old=C.scores_for(phase,menu)
    env=dict(vars(P),M=SimpleNamespace(branches=lambda c,d:menu))
    exec(getsource(P.improved),env)
    return dict(env['improved'](old,keys=[phase]))

def check_native():
    R,_,_=P.W.base()
    assert (R[7],R[19])==((3,1),(9,1))
    for d,x0,E,n in ((6,7,E45,53),(14,5,E14,98)):
        assert tuple(x for x in range(9) if x!=x0
                     and B.label(1,d,7,x)!=n%7
                     and B.label(1,d,19,x)!=n%19)==E
    assert set(D14)==set(E14) and set(D45)==set(E45)
    for E,D in zip(ES,D6):
        assert set(D)<=set(E) and D==C.WEIGHTED[E]
    for j,E in ((2,ES[0]),(5,ES[1])):
        u,v=B.label(1,6,7,0),B.label(1,6,19,j)
        n=next(n for n in range(7*19*151) if (n%7,n%19,n%151)==(u,v,0))
        assert set(E)<=set(x for x in range(9)
                            if B.label(1,6,7,x)!=u and B.label(1,6,19,x)!=v)
        print('native d6 zero',E,n,(u,v),flush=True)

def update(T,menu,phase,E,D,new):
    assert E in dict(menu[phase])
    assert set(D)<=set(E)
    T.update(new)
    menu[phase]=[(F,V+(D,) if E==F else V) for F,V in menu[phase]]

def initial():
    check_native()
    T,menu,_=A.build()
    H.redistribute(T,menu)
    assert sum(len(M.branches(c,d)) for c,d in C.PHASES)==180
    assert sum(map(len,menu.values()))==287
    assert len(S)==66 and P.W.SIX<=S<=P.W.columns().keys()
    print('base replayed',flush=True)
    L.q5_control()
    J=list(L.tables())
    for mode,G in enumerate(J,2):
        T.update({(c,d,(mode,D)):v for (c,d,D),v in G.items()})
    U=dict(M.branches(1,0))[L.E10]
    scope=L.scope(J[2])
    assert len(scope)==27 and frozenset(S) in scope
    assert B.excess(J[2],(1,0),U,67)==(
        2490976681,(5,7,8),63392634626,65883611307)
    p=(1,0)
    menu[p]=[(E,V) for E,V in menu[p] if E[0]==0]+[
        ((mode,E[1]),tuple((mode,D[1]) for D in V))
        for E,V in menu[p] if E[0]==1 for mode in (2,3,4)]
    native=[]
    for m in (2,3,4):
        V=dict(menu[p])[m,L.E10]
        native.append(max((B.margin(T,p,D,S),D) for D in V))
    print('11/151 guards',native,flush=True)
    p=(0,15)
    old=B.margin(T,p,None,S)
    menu[p],G=A.refine_direct(p)
    T.update(G)
    best=[max(B.margin(T,p,D,S) for D in V)
          for u,v in product(range(7),range(19))
          for V in [tuple(D for D,_ in menu[p] if all(
              B.label(*p,7,x)!=u and B.label(*p,19,x)!=v for x in D))]]
    assert min(best)==56982057595 and old==-4187787239
    assert min(B.margin(G,p,D,X) for X in scope for D,_ in menu[p])==44917595998
    print('direct 15 old / exact worst actual pair',old,min(best),flush=True)
    p=(1,6)
    old=max(B.margin(T,p,D,S) for D in dict(menu[p])[E45])
    update(T,menu,p,E45,D45,C.refined(p,[(E45,(D45,))]))
    assert (old,B.margin(T,p,D45,S))==(-3057621949,11240114077)
    assert min(B.margin(T,p,D45,X) for X in scope)==2084470857
    print('weighted E45 old / new',old,B.margin(T,p,D45,S),flush=True)
    update(T,menu,(1,14),E14,D14,extra14())
    assert B.margin(T,(1,14),D14,S)==13335116037
    return T,menu

def finish(T,menu):
    G=coupled(D6)
    checked={}
    for E,D in zip(ES,D6):
        p=(1,6)
        V=dict(menu[p])[1,E]
        old=max(B.margin(T,p,d,S) for d in V)
        assert old<0
        vals=[(m,t,k,states(*p,D)[t])
              for (c,d,D0,t),(m,k) in G.items() if D0==D]
        checked[p,(1,E)]=min(vals)[0]
        print('three-guard',E,len(vals),old,min(vals),sum(m<=0 for m,*_ in vals),flush=True)
    rows=[]
    for p,U in menu.items():
        for E,V in U:
            m=checked[p,E] if (p,E) in checked else max(B.margin(T,p,D,S) for D in V)
            rows.append((m,p,E))
    assert len(rows)==342
    fails=sorted(r for r in rows if r[0]<=0)
    print('bad branches',fails,flush=True)
    print('minimum margin and leaf',min(rows),flush=True)
    assert not fails and min(rows)==(757557,(1,6),(1,(1,5,8)))
    print('PASS: 66 rows, all 180 original branches; remaining',sorted(P.W.columns().keys()-S))
    return rows

if __name__=='__main__':
    control()
    finish(*initial())

