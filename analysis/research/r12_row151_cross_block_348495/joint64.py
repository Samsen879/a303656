"""Exact row-151 interference certificate for common-parent row 64."""
from collections import Counter
from fractions import Fraction as F
from inspect import getsource
from itertools import product
from sys import argv
from types import SimpleNamespace

import joint63 as B
from gate5 import gate
from tight10 import phase_scores

C,P,M=B.C,B.P,B.M
W=P.W
PAIR=(31,271)
D10=(5,7,8)
S=(B.S-{3187})|{167,179}
H6={(1,2,5),(1,2,7,8),(1,5,8)}
DIRECT=((1,2),(1,4),(1,10))

def guard(d):
    """Survival bounds for the nonzero and zero row-151 targets."""
    R,_,_=W.base()
    assert tuple(R[q] for q in (31,271,151))==((15,1),(15,3),(25,25))
    xs=[pow(3,1+2*x,151) for x in range(25)]
    ys=[pow(5,d+18*y,151) for y in range(25)]
    assert all(sum((x+y)%151==0 for y in ys)==1 for x in xs)
    count=Counter((x+y)%151 for x,y in product(xs,ys))
    assert (count[0],max(v for u,v in count.items() if u))==(25,5)
    n,loose,hit,*_=gate(1,d)
    assert (n,loose,hit)=={0:(15625,2705,2675),6:(15625,2593,2588)}[d]
    return 1-F(loose-500,n),1-F(hit,n)

def case_tables(d,menu,trace=None):
    old=phase_scores() if d==0 else C.scores_for((1,d),menu)
    support=B.PACK if d==0 else P.SPECIAL
    source=getsource(P.improved)
    tag='        sign=F(signs[c,d],5*203**2)'
    source=C.change(source,tag,'        for row in cbeta:\n            row[1]=gate_survival\n'+tag)
    tag='        for p in outer:\n            z=outer_mask[p]'
    source=C.change(source,tag,
        '        assert set(PAIR)<=set(outer) and all(outer_mask[p]==3 for p in PAIR)\n'+tag)
    source=C.change(source,'per_mask[i][z]+=W.unit(v)',
                    'per_mask[i][z]+=W.unit(v*factor if p in PAIR else v)')
    tag='            yield (c,d,D), (budget,charges)'
    source=C.change(source,tag,
        '            if capture is not None: capture[D]=(tuple(v),dict(per_mask[i]))\n'+tag)
    for zero,beta in enumerate(guard(d)):
        env=dict(vars(P),PAIR=PAIR,gate_survival=beta,factor=F(24,25) if zero else F(1),
                 capture=trace if zero else None,
                 M=SimpleNamespace(branches=lambda c,d:menu))
        exec(source,env)
        yield dict(env['improved'](old,P.REFINED[:4]+support,keys=[(1,d)],supports=support))

def cross_control(trace):
    X=[(x,y) for x,y in product(range(45),range(3)) if x%9 in D10]
    assert len(X)==45
    masks=[]
    for p,n,t in ((31,6,27),(271,4,185)):
        h=Counter(B.label(1,18*y,p,x) for x,y in X)
        assert max(h.values())==n and h[t]==n
        masks.append({(x,y) for x,y in X if B.label(1,18*y,p,x)==t})
    assert not masks[0]&masks[1]
    beta,buckets=trace[D10]
    caps=(F(2,15),F(4,45))
    delta=sum(W.unit(a)-W.unit(a*F(24,25)) for a in caps)
    before=dict(buckets)
    before[3]+=delta
    charges={z:(P.masked(beta,z)*v).__ceil__() for z,v in before.items()}
    assert max((v,z) for z,v in charges.items())==(173430551048,3)
    pair=(W.T*sum(caps)*P.masked(beta,3)).__floor__()
    assert pair==167600718972
    return charges[3],pair

def refine_direct(p):
    menu=B.menu09()
    assert M.branches(*p)==[(None,(None,))]
    assert all(any(all(B.label(*p,7,x)!=u and B.label(*p,19,x)!=v for x in D)
                   for D,_ in menu) for u,v in product(range(7),range(19)))
    old=C.scores_for(p,menu)
    n,_,hit,*_=gate(*p)
    tag='        sign=F(signs[c,d],5*203**2)'
    src=C.change(getsource(P.improved),tag,'        for row in cbeta:\n            row[1]=new_gate\n'+tag)
    env=dict(vars(P),new_gate=1-F(hit,n),M=SimpleNamespace(branches=lambda c,d:menu))
    exec(src,env)
    return menu,dict(env['improved'](old,C.TREE,keys=[p],supports=P.SPECIAL))

def build():
    T,menus=C.build()
    menus[0,9]=B.menu09()
    T.update(B.refine09(menus[0,9]))
    for p in DIRECT:
        menus[p],extra=refine_direct(p)
        T.update(extra)
    trace={}
    for d in (0,6):
        split=[(E,V) for E,V in menus[1,d] if d==0 or E in H6]
        stay=[(E,V) for E,V in menus[1,d] if d!=0 and E not in H6]
        assert len(split)==(19 if d==0 else 3)
        menus[1,d]=stay
        for z,sub in enumerate(case_tables(d,split,trace if d==0 else None)):
            menus[1,d].extend(((z,E),tuple((z,D) for D in V)) for E,V in split)
            T.update({(1,d,(z,D)):v for (_,_,D),v in sub.items()})
    return T,menus,cross_control(trace)

def main(dump=False):
    T,menus,driver=build()
    assert len(S)==64 and W.SIX<=S
    for n,t in ((3322,0),(17819,1)):
        assert (n%7,n%19,n%151)==(4,16,t)
    assert (B.label(1,0,7,0),B.label(1,0,19,2))==(4,16)
    A=[(max((B.margin(T,p,D,S),D) for D in V),p,E)
       for p,menu in menus.items() for E,V in menu]
    assert len(A)==287
    assert min(A)==((196959850,(1,2,4,7)),(1,14),(1,2,4,7))
    V=dict(menus[1,0])
    for z,x,y in ((0,-11281175323,11120753903),(1,-4975490107,4820687023)):
        U=V[z,B.E10]
        assert B.excess(T,(1,0),U,64)[:2]==(x,(z,D10))
        assert max((B.margin(T,(1,0),D,S),D) for D in U)==(y,(z,D10))
    bound=B.excess(T,(1,0),V[1,B.E10],66)
    assert bound[:2]==(3536490653,(1,D10))
    missing=W.columns().keys()-S
    assert len(missing)==16 and max(missing)==3187
    if dump:
        print('margin\tc\td\tdomain_or_target_case\tchosen_D')
        for (m,D),(c,d),E in A:
            print(m,c,d,E,D,sep='\t')
    else:
        print('Original cross-block charge and pair contribution:',driver)
        print('PASS: 64 rows; 180 original branches covered by 287 leaves')
        print('Minimum margin:',min(A))
        print('66 cheapest excess, D, budget, charge:',bound)

if __name__=='__main__':
    assert argv[1:] in ([],['--map'])
    main(dump=bool(argv[1:]))

