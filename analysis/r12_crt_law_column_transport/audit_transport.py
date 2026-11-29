"""Literal branch and sign audit, independent of the target maps in global67."""
from collections import Counter
from fractions import Fraction as F
from inspect import getsource
from itertools import product
from types import SimpleNamespace

from global67 import CHANGES
from guard67 import B,C,M,P,S,W


def label(p,c,d,x,y=0):
    return (pow(3,c+2*x,p)+pow(5,d+18*y,p))%p


def audit():
    hard=(0,6,8,9,12,14,15,16)
    direct=((0,9),(0,15),*((1,d) for d in (2,3,4,5,7,10,17)))
    X=range(9)
    assert all(pow(5,18,p)==1 for p in (7,19))
    assert (pow(9,3,7),pow(9,9,19))==(1,1)
    checked=0
    for d in hard:
        phase=(1,d)
        observed=set()
        for u,v in product(range(7),range(19)):
            r=next((x for x in range(3) if label(7,1,d,x)==u),0)
            j=next((x for x in X if label(19,1,d,x)==v),-1)
            E=tuple(x for x in X if x%3!=r and x!=j and x!=(4+2*d)%9)
            if d==6 and r==0:
                E={2:(1,5,8),5:(1,2,7,8),8:(1,2,5)}.get(j,E)
            observed.add(E)
            D=CHANGES.get(phase,{}).get(E,(E,0))[0]
            assert all(label(7,1,d,x)!=u and label(19,1,d,x)!=v for x in set(E+D))
            checked+=1
        assert observed==set(dict(M.branches(*phase))) and len(observed)==19
    leaves={tuple(x for x in X if x%3!=r and x!=j)
            for r in range(3) for j in X if j%3!=r}
    assert len(leaves)==18
    for c,d in direct:
        hit=set()
        for u,v in product(range(7),range(19)):
            E=tuple(x for x in X if label(7,c,d,x)!=u and label(19,c,d,x)!=v)
            assert any(set(D)<=set(E) for D in leaves)
            if E in leaves:
                hit.add(E)
            checked+=1
        assert hit==leaves
    assert checked==2261 and sum(len(M.branches(*p)) for p in product(range(2),range(18)))==180

    # Even representatives give 203 x- and y-values modulo 29^2.
    # Mod 25 there is at most one forced-sign stripe among five.
    assert pow(9,203,841)==840 and pow(9,5,25)==24
    assert pow(5,18*203,841)==1 and pow(5,18,25)==0
    U={pow(81,i,25) for i in range(5)}
    assert len(U)==5 and not U&{(-x)%25 for x in U}
    expected={}
    for c,d in product(range(2),range(18)):
        expected[c,d]=max(max(Counter(label(841,c,d,2*x+eps,y)
            for x,y in product(range(203),repeat=2)).values()) for eps in (0,203))
    assert expected==W.sign_counts() and F(expected[1,6],5*203**2)==F(87,206045)
    print('literal audit: 2261 native pairs; all 36 sign caps reproduced',flush=True)


def pressure_control():
    f=tuple(sum(label(11,1,6,x,y)!=6 and label(151,1,6,x,y)!=0
          for x in range(r,125,5) for y in range(125)) for r in range(5))
    assert f==(2375,2375,2375,3000,3000)
    for D in ((1,1,2,2,2,5,5,5),(1,2,2,2,4,5,5,5)):
        u,v,h=Counter(),Counter(),Counter()
        for x,y in product(range(405),range(3)):
            w=D.count(x%9)*f[x%5]
            if w and label(163,1,6,x,y)!=19:
                a,b=label(31,1,6,x,y),label(271,1,6,x,y)
                u[a]+=w
                v[b]+=w
                h[a,b]+=w
        assert max((x+y-h[a,b],a,b) for a,x in u.items() for b,y in v.items())==(
            684000,23,168)
    n=222971383982
    assert tuple(n%p for p in (7,19,11,151,163,31,271))==(4,1,6,0,19,23,168)
    assert n%133==39 and label(19,1,6,8)==n%19
    print('native pressure: pair count 684000 for both laws; residue 8 is illegal')


def inherited_obstruction():
    p=(1,9)
    E=(0,3,6,7)
    n=123
    assert E==tuple(x for x in range(9) if x!=4 and
                   label(7,*p,x)!=n%7 and label(19,*p,x)!=n%19)
    menu=[(E,dict(M.branches(*p))[E])]
    old=C.scores_for(p,menu)
    env=dict(vars(P),M=SimpleNamespace(branches=lambda c,d:menu))
    exec(getsource(P.improved),env)
    T=dict(env['improved'](old,keys=[p]))
    A=tuple(max((B.margin(T,p,D,K),D) for D in menu[0][1])
            for K in (S,S|{223}))
    assert A==((8375768,E),(-3679933383,E))
    print('native (1,9) inherited menu, 67 and with 223:',A,flush=True)

if __name__=='__main__':
    audit()
    pressure_control()
    inherited_obstruction()
