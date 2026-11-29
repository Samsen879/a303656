"""Disjoint phase-(1,0) repacking and a solver-free 63-row certificate."""
from fractions import Fraction as F
from itertools import product
from math import lcm,prod
from sys import argv
from types import SimpleNamespace

import joint62 as C
from gate5 import gate
from inspect import getsource
from tight10 import phase_scores,with_q5

P,M=C.P,C.M
PACK=((7,13,23,29,31,37,41,47,59,61,67,71,73,83,97),
      (19,43,53,101),(79,89))
E10=(1,5,7,8)
E16=(1,2,5)
D16=(1,2,5)
S=C.S|{3187}
PHASE09=(0,9)

def label(c,d,p,x):
    return (pow(3,c+2*x,p)+pow(5,d,p))%p

def menu09():
    X=range(9)
    leaves={tuple(x for x in X if x%3!=r and x!=j)
            for r in range(3) for j in X if j%3!=r}
    assert len(leaves)==18 and all(len(D)==5 for D in leaves)
    assert all(pow(5,18,p)==1 for p in (7,19))
    assert all(any(all(label(0,9,7,x)!=u and label(0,9,19,x)!=v for x in D)
                   for D in leaves) for u,v in product(range(7),range(19)))
    D=(0,3,4,6,7)
    u,v=label(0,9,7,2),label(0,9,19,1)
    assert tuple(x for x in X if label(0,9,7,x)!=u and label(0,9,19,x)!=v)==D
    return [(D,(D,)) for D in sorted(leaves)]

def refine09(menu):
    old=C.scores_for(PHASE09,menu)
    R,_,_=P.W.base()
    assert (R[7],R[19])==((3,1),(9,1))
    n,loose,hit,*_=gate(*PHASE09)
    assert (n,loose,hit)==(15625,2142,2142)
    # The inherited 5-anchor cap is already sharp here.
    assert P.W.union_beta(R,P.W.A[1],0,9,None)==1-F(hit,n)
    env=dict(vars(P),M=SimpleNamespace(branches=lambda c,d:menu))
    exec(getsource(P.improved),env)
    return dict(env['improved'](old,C.TREE,keys=[PHASE09],supports=P.SPECIAL))

def excess(T,p,V,k):
    return min((sum(sorted(w.values())[:k])-b,D,b,sum(sorted(w.values())[:k]))
               for D in V for b,w in [T[p+(D,)]])

def margin(T,p,D,S):
    b,w=T[p+(D,)]
    return b-sum(w[q] for q in S)

def main(dump=False):
    T,menus=C.build()
    assert len(S)==63 and 3187 not in C.S and P.W.SIX<=S
    V=dict(menus[1,0])[E10]
    assert (label(1,0,7,0),label(1,0,19,2))==(4,16)
    assert tuple(x for x in range(9)
                 if x!=4 and label(1,0,7,x)!=4 and label(1,0,19,x)!=16)==E10
    assert excess(T,(1,0),V,63)[:2]==(2948036328,(5,7,8))
    assert max(margin(T,(1,0),D,S) for D in V)==-3053499067
    R,_,_=P.W.base()
    assert tuple(sum(P.locals_in_period(lcm(*r),prod(B)) for r in R.values())
                 for B in PACK)==(380,5,1)
    assert R[1303]==(217,31) and {7,31}<=set(PACK[0])
    blocks=P.REFINED[:4]+PACK
    sign=P.mask(5*7*29,tuple(map(prod,blocks)))
    assert tuple(i for i in range(len(blocks)) if sign>>i&1)==(1,4)
    n,loose,hit,targets=gate(1,0)
    assert (n,loose,hit)==(15625,2705,2675)
    T.update(with_q5(phase_scores(),1-F(hit,n),PACK))
    assert excess(T,(1,0),V,63)==(-1977002393,(5,7,8),49984577108,48007574715)
    assert min((max((margin(T,(1,0),D,S),D) for D in U),E)
               for E,U in menus[1,0])==((1700247726,(5,7,8)),E10)
    independent=[(excess(T,p,U,63)[:2],p,E)
                 for p,B in menus.items() for E,U in B]
    assert len(independent)==197
    assert max(independent)==((-1822864185,D16),(1,6),E16)

    # A native two-branch obstruction before the (0,9) refinement.
    assert (label(1,6,7,0),label(1,6,19,8))==(4,1)
    assert (39%7,39%19)==(4,1)
    U=dict(menus[1,6])[E16]
    assert tuple(D for D in U if excess(T,(1,6),(D,),63)[0]<0)==(D16,)
    a,u=T[1,6,D16]
    b,v=T[0,9,None]
    demand=sum(sorted(u[q]+2*v[q] for q in u)[:63])
    limit=(a-1)+2*(b-1)
    assert (demand,limit,demand-limit)==(116094854868,114010696587,2084158281)
    assert margin(T,(1,6),D16,S)==1299846001
    assert margin(T,PHASE09,None,S)==-1695110274

    menus[PHASE09]=menu09()
    del T[0,9,None]
    T.update(refine09(menus[PHASE09]))
    assert len(T)==936 and P.W.SIX<=S<=set(T[1,0,E10][1])
    assert min((margin(T,PHASE09,D,S),D) for D,_ in menus[PHASE09])==(
        46051811919,(0,3,4,6,7))
    mapped=[(max((margin(T,p,D,S),D) for D in U),p,E)
            for p,B in menus.items() for E,U in B]
    assert len(mapped)==214
    assert min(mapped)==((150964299,None),(1,10),None)
    bound=excess(T,(1,0),V,64)
    assert bound==(1728538652,(5,7,8),49984577108,51713115760)
    gaps=P.W.columns().keys()-S
    assert len(gaps)==17 and max(gaps)==523
    if dump:
        print('margin\tc\td\toriginal_domain_or_leaf\tchosen_D')
        for (m,D),(c,d),E in mapped:
            print(m,c,d,E,D,sep='\t')
    else:
        print('New (1,0) 63-row budget excess:',excess(T,(1,0),V,63))
        print('Before the (0,9) refinement, joint demand and limit:',demand,limit)
        print('PASS: 63 rows, all 180 original branches covered by 214 leaves')
        print('Minimum margin:', min(mapped))
        print('64 cheapest excess, D, budget, charge:',bound)

if __name__=='__main__':
    assert argv[1:] in ([],['--map'])
    main(dump=bool(argv[1:]))

