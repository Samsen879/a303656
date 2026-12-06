"""Transfer the immutable CRT gate to other phases and weighted domains."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from inspect import getsource
from itertools import product
from math import prod
from types import SimpleNamespace

from crt_gate import Gate, dot, profile, row, stripes
from native67 import A,B,C,P,M,W,S,BASE,MIX,SEP,PAIR


def ledger(phase, menu, packs, removed=PAIR):
    old=C.scores_for(phase,menu)
    support=P.REFINED[:4]+packs
    sign=P.mask(5*7*29,tuple(map(prod,support)))
    assert sign in (18,50)
    source=getsource(P.improved)
    source=C.change(source,'        for p in outer:\n            z=outer_mask[p]',
        '        assert not crossing[1]\n'
        '        assert set(REMOVED)<=set(outer) and all(outer_mask[p]==3 for p in REMOVED)\n'
        '        for p in outer:\n'
        '            if p in REMOVED: continue\n'
        '            z=outer_mask[p]')
    source=source[:source.index('            discount={z:masked(v,z)')]+(
        '            yield D,(tuple(v),dict(per_mask[i]),sign,signmask,'
        'signblock,dict(gm),B[i],old[c,d,D][1])\n')
    env=dict(vars(P),REMOVED=removed,M=SimpleNamespace(branches=lambda c,d:menu))
    exec(source,env)
    return dict(env['improved'](old,support,keys=[phase],supports=packs))


def scoring(frozen):
    beta,outer,sign,mask,signblock,gm,inner,old=frozen
    assert signblock is None and mask in (18,50)
    u3=P.masked(beta,3)
    r3=outer.get(3,0)
    @cache
    def base(loss5,delta3):
        v=(beta[0]+delta3,1-F(loss5,15625),*beta[2:])
        assert 0<v[0]<=1 and 0<v[1]<=1
        u={m:P.masked(v,m) for m in set(outer)|{m for m,s in gm.values()}|{mask}}
        b=(W.T*prod(v)).__floor__()-P.ceil(W.T*sign*u[mask])
        b-=sum(P.ceil(u[m]*r) for m,r in outer.items() if m!=3)
        return b-sum(P.ceil(old[p]*u[gm[p][0]]/P.masked(inner,gm[p][1])) for p in S)
    def margin(loss5,delta3,cap):
        return base(loss5,delta3)-P.ceil(u3*(r3+W.unit(cap)))
    return margin


@cache
def states(phase):
    ps=(11,151,251,2251)
    R,_,_=W.base()
    assert SEP==(5,1)
    assert {p for p,(a,b) in R.items() if P.locals_in_period(P.lcm(a,b),5)}==set(ps)
    f=tuple(row(BASE,p,*phase) for p in ps)
    n,loose,full,attainer,*_=A.gate(*phase)
    worst=Gate(BASE)
    for r,t in zip(f,attainer):
        worst=worst.extend(r[t])
    assert n==15625 and worst.blocked.bit_count()==full
    tail=sum(max(mask.bit_count() for mask in r) for r in f[2:])
    bins=stripes(BASE,SEP)
    out={}
    for i,g in enumerate(f[0]):
        parent=Gate(BASE).extend(g)
        for j,child in enumerate(parent.children(f[1])):
            q=profile(child.allowed,bins)
            out.setdefault(q,(min(full,n-sum(q)+tail),i,j))
    return out


@cache
def profiles(phase,D):
    a,b=MIX
    weights=Counter(D)
    domains=tuple(sum(1<<(x*b+y) for x,y in product(range(a),range(b))
                      if weights[x%9]>=t) for t in range(1,1+max(weights.values())))
    def count(mask):
        return sum((mask&m).bit_count() for m in domains)
    den=sum(m.bit_count() for m in domains)
    hist=[count(z) for z in row(MIX,163,*phase)]
    peak=max(hist)
    R,_,_=W.base()
    assert P.W.union_beta(R,(163,),*phase,D)==1-F(peak,den)
    x,y=(set(row(MIX,p,*phase)) for p in PAIR)
    pairs={(u|v)&domains[0] for u,v in product(x,y)}
    bins=stripes(MIX,SEP)
    def reduce(avoid):
        all_h={tuple(count(m&~avoid&s) for s in bins) for m in pairs}
        return tuple(g for g in all_h if not any(
            h!=g and all(a<=b for a,b in zip(g,h)) for h in all_h))
    return den,tuple((F(peak-n,den),reduce(z)) for n,z in zip(hist,row(MIX,163,*phase)))


def check(phase,D,frozen):
    den,columns=profiles(phase,D)
    margin=scoring(frozen)
    minimum=(10**12,None)
    for f,(loss,i,j) in states(phase).items():
        for t,(n,H) in enumerate(columns):
            m=margin(loss,n,F(max(dot(g,f) for g in H),den*3125))
            if m<minimum[0]:
                minimum=(m,(f,loss,i,j,t))
    return minimum
