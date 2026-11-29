"""Native law-column LP. This file is a supplement to the certified-67 bundle."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import prod

import guard67 as G
from global67 import targets
from transport_lp import maximize,verify

PHASE=(1,6)
W,P,S=G.W,G.P,G.S


def common_domain(E):
    ns=targets(PHASE,E)
    assert ns
    return tuple(x for x in range(9) if all(
        G.B.label(*PHASE,7,x)!=n%7 and G.B.label(*PHASE,19,x)!=n%19 for n in ns))


def column(D,ledger,selected):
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
    den,cols=G.profiles(PHASE,D)
    for f,(loss,i,j) in G.states(PHASE).items():
        for t,(n,H) in enumerate(cols):
            cap=F(max(G.dot(g,f) for g in H),den*3125)
            yield (i,j,t),base(loss,n)-P.ceil(u3*(r3+W.unit(cap)))


def case(E,base,columns,selected,expected):
    legal=common_domain(E)
    assert columns[0]==base
    assert all(set(D)<=set(legal) and Counter(r%3 for r in D)==
               Counter(r%3 for r in base) for D in columns)
    assert all(len(D)==8 for D in columns)
    ledger=G.ledger(PHASE,[(E,columns)],P.SPECIAL)
    matrix=[dict(column(D,ledger[D],selected)) for D in columns]
    scenario=tuple(matrix[0])
    assert len(scenario)==48411 and all(set(q)==set(scenario) for q in matrix)
    A=[tuple(q[s] for q in matrix) for s in scenario]
    cert=maximize(A)
    verify(A,cert)
    x,z,y=cert
    assert min(matrix[0].values())==expected[0] and z==expected[1]
    signed={scenario[i]:v for i,v in y.items()}
    transport={r:sum(x[j]*F(D.count(r),8) for j,D in enumerate(columns)) for r in legal}
    assert sum(transport.values())==1
    assert all(sum(v for r,v in transport.items() if r%3==a)==F(
        sum(r%3==a for r in base),8) for a in range(3))
    print(E, 'native', targets(PHASE,E), 'legal',legal,flush=True)
    print('columns',columns,'minima',tuple(min(q.values()) for q in matrix),flush=True)
    print('primal',x,'optimum',z,'dual',signed,'transport',transport,flush=True)
    print('dual rows',tuple((scenario[i],A[i]) for i in y),flush=True)
    return cert


def laws(a,b):
    return tuple(tuple(sorted((r,s,a,a,a,b,b,b)))
                 for r in (1,4,7) for s in (1,4,7) if r<=s)

if __name__=='__main__':
    pressure=S|{223}
    assert len(pressure)==68 and 223 not in S
    E=(1,2,5)
    assert common_domain(E)==(1,2,4,5,7) and 39 in targets(PHASE,E)
    D=laws(2,5)
    cert=case(E,D[0],D,pressure,(-1457953702,11438843081))
    assert G.B.label(1,6,19,8)==39%19
    assert (F(-1457953702)+cert[1])/2==F(9980889379,2)

    E=(1,5,8)
    D=laws(5,8)
    case(E,D[0],D[:3],S,(-2971243176,10326367153))

    E=(1,2,7,8)
    D=laws(2,8)
    case(E,D[0],D[:3],S,(-2114602159,10791259714))
