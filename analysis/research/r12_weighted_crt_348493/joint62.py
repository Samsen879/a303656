"""Solver-free joint 62-row certificate using two weighted domains."""
from collections import Counter
from fractions import Fraction as F
from inspect import getsource
from itertools import product
from types import SimpleNamespace

import menus50 as M
import packed61 as P
from gate5 import gate
from tight10 import with_q5

PHASES = tuple(product(range(2),range(18)))
TREE = P.REFINED[:4]+P.SPECIAL
E10=(1,5,7,8)
WEIGHTED={
    (1,2,7,8):(1,1,2,2,2,8,8,8),
    (1,5,8):(1,1,5,5,5,8,8,8),
}
S=(P.S-{3187})|{239,311}

def change(source,before,after):
    assert source.count(before)==1
    return source.replace(before,after)

def direct_menu():
    """Every actual mod-7/19 target pair permits one of the 18 leaves."""
    X=range(9)
    E={tuple(x for x in X if x%3!=r and x!=j)
       for r in range(3) for j in X if j%3!=r}
    assert len(E)==18 and all(len(D)==5 for D in E)
    def label(p,x):
        return (pow(3,1+2*x,p)+pow(5,3,p))%p
    R,_,_=P.W.base()
    assert (R[7],R[19],pow(5,18,7),pow(5,18,19))==((3,1),(9,1),1,1)
    for u,v in product(range(7),range(19)):
        assert any(all(label(7,x)!=u and label(19,x)!=v for x in D) for D in E)
    return [(D,(D,)) for D in sorted(E)]

def weighted_menu():
    menu=M.branches(1,6)
    assert len(menu)==19 and set(WEIGHTED)<={E for E,_ in menu}
    for E,D in WEIGHTED.items():
        assert set(D)<=set(E) and sorted(Counter(D).values())==[2,3,3]
        hist=Counter((pow(3,1+2*(r+9*x),163)+pow(5,6+18*y,163))%163
                     for r in D for x in range(9) for y in range(3))
        assert sum(hist.values())==216 and max(hist.values())==6
    return [(E,V+(WEIGHTED[E],) if E in WEIGHTED else V) for E,V in menu]

def scores_for(phase,menu):
    source=change(getsource(M.scores),'for c,d in product(range(2),range(18)):',
                  'for c,d in (PHASE,):')
    source=change(source,'assert len(table)==900','assert len(table)==expected')
    env=dict(vars(M),PHASE=phase,branches=lambda c,d:menu,
             expected=len({D for _,V in menu for D in V}))
    exec(source,env)
    return env['scores']()

def refined(phase,menu):
    old=scores_for(phase,menu)
    source=getsource(P.improved)
    direct=(phase==(1,3))
    n,loose,hit,*_=gate(*phase)
    assert (n,loose,hit)==(15625,2593,2588)
    if direct:
        # Keep the original pair13 improvement. Rewrite the direct q3 path
        # since the genuinely unused x residues already avoid rows 7 and 19.
        source=change(source,'if local and (c,d)==(1,3):\n            assert len(opts)==1',
                      'if local and (c,d)==(1,3) and opts[0] is None:\n            assert len(opts)==1')
    tag='        sign=F(signs[c,d],5*203**2)'
    override='        for row in cbeta:\n            row[1]=gate_survival\n'
    if direct:
        override+='            row[2]=1-block11()[1]\n'
    source=change(source,tag,override+tag)
    env=dict(vars(P),gate_survival=1-F(hit,n),
             M=SimpleNamespace(branches=lambda c,d:menu))
    exec(source,env)
    return dict(env['improved'](old,TREE,keys=[phase],local=direct,supports=P.SPECIAL))

base_scores = M.scores

def build():
    old=base_scores()
    special={(1,0),(1,3),(1,6)}
    T=dict(P.improved(old,keys=[p for p in PHASES if p not in special]))
    n,loose,hit,targets=gate(1,0)
    assert (n,loose,hit)==(15625,2705,2675)
    T.update(with_q5(old,1-F(hit,n),P.SPECIAL))
    menus={p:M.branches(*p) for p in PHASES}
    menus[1,3]=direct_menu()
    menus[1,6]=weighted_menu()
    for p in ((1,3),(1,6)):
        T.update(refined(p,menus[p]))
    assert len(T)==919
    assert len(S)==62 and P.W.SIX<=S<=set(T[1,0,E10][1])
    return T,menus

def main():
    T,menus=build()
    def margin(p,D):
        b,w=T[p+(D,)]
        return b-sum(w[q] for q in S)
    A=[(max((margin(p,D),D) for D in V),p,E)
       for p,menu in menus.items() for E,V in menu]
    assert len(A)==197
    print("Observed minimum:",min(A),flush=True)
    assert min(A)==((565881555,(5,7,8)),(1,0),E10)
    assert min((margin((1,3),E),E) for E,_ in menus[1,3])==(
        38707157119,(1,3,4,6,7))
    for E,D,yes,no in (
        ((1,2,7,8),WEIGHTED[1,2,7,8],4277462174,-3728767188),
        ((1,5,8),WEIGHTED[1,5,8],3461292036,-3362155611)):
        assert margin((1,6),D)==yes
        assert max(margin((1,6),U) for U in dict(M.branches(1,6))[E])==no
        print('Weighted branch and uniform control:',E,yes,no)
    V=dict(M.branches(1,0))[E10]
    excess=min((sum(sorted(w.values())[:63])-b,D,b,sum(sorted(w.values())[:63]))
               for D in V for b,w in [T[1,0,D]])
    assert excess==(2948036328,(5,7,8),44890819535,47838855863)
    left=P.W.columns().keys()-S
    assert len(left)==18 and max(left)==3187
    print('PASS: 62 rows, all 180 original branches covered by 197 leaves')
    print('Minimum margin:',min(A))
    print('Worst (1,3) leaf:',min((margin((1,3),E),E) for E,_ in menus[1,3]))
    print('63 cheapest excess, D, budget, charge:',excess)

if __name__=='__main__':
    main()

