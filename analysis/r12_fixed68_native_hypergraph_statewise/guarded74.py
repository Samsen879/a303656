from fractions import Fraction as F
from functools import cache
from math import prod

from transport9 import G,P,S,W
from native67 import PHASE as PH0

B,A,C,M=G.B,G.A,G.C,G.M

def scorer(frozen,phase):
    b,outer,sign,mask,place,gm,inner,old=frozen
    assert place is None and mask==(18 if phase==PH0 else 50)
    assert sign==F(87,5*203**2)
    u3=P.masked(b,3)
    r3=outer.get(3,0)

    @cache
    def base(loss,delta):
        v=(b[0]+delta,1-F(loss,15625),*b[2:])
        assert 0<v[0]<=1 and 0<v[1]<=1
        u={m:P.masked(v,m) for m in set(outer)|{gm[p][0] for p in S}|{mask}}
        good=(W.T*prod(v)).__floor__()
        bad=P.ceil(W.T*sign*u[mask])
        bad+=sum(P.ceil(u[m]*r) for m,r in outer.items() if m!=3)
        bad+=sum(P.ceil(old[p]*u[gm[p][0]]/P.masked(inner,gm[p][1])) for p in S)
        return good-bad

    return lambda loss,delta,cap:base(loss,delta)-P.ceil(u3*(r3+W.unit(cap)))

def margin(phase,D,frozen):
    score=scorer(frozen,phase)
    den,cols=G.profiles(phase,D)
    return min(
        (score(loss,delta,F(max(G.dot(g,f) for g in H),den*3125)),(i,j,t))
        for f,(loss,i,j) in G.states(phase).items()
        for t,(delta,H) in enumerate(cols)
    )

def legal(phase,n):
    return tuple(x for x in range(9)
                 if B.label(*phase,7,x)!=n%7 and B.label(*phase,19,x)!=n%19)

OLD0={(0,1,3,7):(0,1,3),(0,1,6,7):(0,1,6),(1,2,5,7):(2,5,7),
      (1,2,7,8):(2,7,8),(1,3,6,7):(1,3,6),(1,5,7,8):(5,7,8)}
