"""Use the generic frozen-guard join in the native phase-(1,0) ledger."""
from fractions import Fraction as F
from functools import cache
from inspect import getsource
from itertools import product
from math import prod
from types import SimpleNamespace

from crt_gate import Gate, dot, join, profile, regression, row, separator, stripes
import joint66_local as L
from joint66 import S as S66

A,B,C,P,M=L.A,L.B,L.C,L.P,L.M
W=P.W
BASE=(125,125)
MIX=(405,3)
SEP=separator(BASE,MIX)
PHASE=(1,0)
PAIR=(31,271)
S=S66|{191}

def frozen_ledger(menu):
    old=C.scores_for(PHASE,menu)
    support=P.REFINED[:4]+B.PACK
    assert P.mask(5*7*29,tuple(map(prod,support)))==18
    source=getsource(P.improved)
    source=C.change(source,'        for p in outer:\n            z=outer_mask[p]',
        '        assert not crossing[1]\n'
        '        assert set(PAIR)<=set(outer) and all(outer_mask[p]==3 for p in PAIR)\n'
        '        for p in outer:\n'
        '            if p in PAIR: continue\n'
        '            z=outer_mask[p]')
    source=source[:source.index('            discount={z:masked(v,z)')]+(
        '            yield D,(tuple(v),dict(per_mask[i]),sign,signmask,'
        'signblock,dict(gm),B[i],old[c,d,D][1])\n')
    env=dict(vars(P),PAIR=PAIR,M=SimpleNamespace(branches=lambda c,d:menu))
    exec(source,env)
    return dict(env['improved'](old,support,keys=[PHASE],supports=B.PACK))

def scoring(frozen):
    beta,outer,sign,mask,signblock,gm,inner,old=frozen
    assert signblock is None and mask==18
    u3=P.masked(beta,3)
    r3=outer.get(3,0)
    @cache
    def base(loss5,delta3):
        v=(beta[0]+delta3,1-F(loss5,15625),*beta[2:])
        assert 0<v[0]<=1 and 0<v[1]<=1
        u={m:P.masked(v,m) for m in set(outer)|{m for m,s in gm.values()}|{mask}}
        b=(W.T*prod(v)).__floor__()-P.ceil(W.T*sign*u[mask])
        b-=sum(P.ceil(u[m]*r) for m,r in outer.items() if m!=3)
        charge=sum(P.ceil(old[p]*u[gm[p][0]]/P.masked(inner,gm[p][1])) for p in S)
        return b-charge
    def margin(loss5,delta3,cap):
        return base(loss5,delta3)-P.ceil(u3*(r3+W.unit(cap)))
    return margin

@cache
def states():
    R,_,_=W.base()
    ps=(11,151,251,2251)
    assert SEP==(5,1)
    assert {p for p,(a,b) in R.items() if P.locals_in_period(P.lcm(a,b),5)}==set(ps)
    f=tuple(row(BASE,p,*PHASE) for p in ps)
    n,loose,full,*_=A.gate(*PHASE)
    assert (n,loose,full)==(15625,2705,2675)
    attainer=(10,0,209,0)
    worst=Gate(BASE)
    for r,t in zip(f,attainer):
        worst=worst.extend(r[t])
    assert worst.blocked.bit_count()==full
    tail=sum(max(mask.bit_count() for mask in r) for r in f[2:])
    bins=stripes(BASE,SEP)
    out={}
    for i,g in enumerate(f[0]):
        parent=Gate(BASE).extend(g)
        for j,child in enumerate(parent.children(f[1])):
            q=profile(child.allowed,bins)
            out.setdefault(q,(min(full,n-sum(q)+tail),i,j))
    assert len(out)==297
    return out

@cache
def local_profiles(D):
    a,b=MIX
    domain=sum(1<<(x*b+y) for x,y in product(range(a),range(b)) if x%9 in D)
    hist=[(z&domain).bit_count() for z in row(MIX,163,*PHASE)]
    peak=max(hist)
    den=domain.bit_count()
    R,_,_=W.base()
    assert P.W.union_beta(R,(163,),*PHASE,D)==1-F(peak,den)
    x,y=(set(row(MIX,p,*PHASE)) for p in PAIR)
    pairs={(u|v)&domain for u,v in product(x,y)}
    bins=stripes(MIX,SEP)
    def reduce(mask):
        P0={profile(m&mask,bins) for m in pairs}
        return tuple(g for g in P0 if not any(
            h!=g and all(a<=b for a,b in zip(g,h)) for h in P0))
    out=tuple((F(peak-n,den),reduce(domain&~mask))
              for n,mask in zip(hist,row(MIX,163,*PHASE)))
    return den,out

def check_domain(D,frozen):
    den,columns=local_profiles(D)
    margin=scoring(frozen)
    best=(10**12,None,None)
    count=0
    for f,(loss,i,j) in states().items():
        for t,(n,H) in enumerate(columns):
            m=margin(loss,n,F(max(dot(g,f) for g in H),den*3125))
            if m<best[0]:
                best=(m,f,t)
            count+=1
    return best,count

def native_control(frozen):
    ps=(7,19,11,151,251,2251,163,31,271)
    ts=(4,16,10,0,209,0,42,22,185)
    n=23045409012775412
    assert tuple(n%p for p in ps)==ts
    g=Gate(BASE).extend(row(BASE,11,*PHASE)[10]).extend(row(BASE,151,*PHASE)[0])
    a,b=MIX
    D=L.D0
    domain=sum(1<<(x*b+y) for x,y in product(range(a),range(b)) if x%9 in D)
    pair=(row(MIX,31,*PHASE)[22]|row(MIX,271,*PHASE)[185])&domain
    guarded=pair&~row(MIX,163,*PHASE)[42]
    assert join(BASE,g.allowed,MIX,pair)==258750
    assert join(BASE,g.allowed,MIX,guarded)==250375
    for p,t in ((251,209),(2251,0)):
        g=g.extend(row(BASE,p,*PHASE)[t])
    assert g.blocked.bit_count()==2675
    assert join(BASE,g.allowed,MIX,pair)==255060
    assert join(BASE,g.allowed,MIX,guarded)==246805
    assert scoring(frozen)(2675,F(0),F(46,225))==-2490976681

def negative():
    phase=(1,14)
    E=(0,2,3,6)
    assert E==tuple(x for x in range(9) if x!=5
                    and B.label(*phase,7,x)!=3 and B.label(*phase,19,x)!=3)
    V=dict(M.branches(*phase))[E]
    menu=[(E,V)]
    old=C.scores_for(phase,menu)
    env=dict(vars(P),M=SimpleNamespace(branches=lambda c,d:menu))
    exec(getsource(P.improved),env)
    table=dict(env['improved'](old,keys=[phase]))
    values={q:max(B.margin(table,phase,D,S66|{q}) for D in V)
            for q in (37,107,191,223)}
    assert values=={37:-9632807155,107:-6558534490,191:-6128963774,223:-14422309154}
    return values

def main(full_phase=False):
    regression()
    assert len(S)==67 and W.SIX<=S<=W.columns().keys()
    E=L.E10
    assert E==tuple(x for x in range(9) if x!=4
                    and B.label(1,0,7,x)!=4 and B.label(1,0,19,x)!=16)
    chosen={
        (0,1,3,7):(0,1,3),
        (0,1,6,7):(0,1,6),
        (1,2,5,7):(2,5,7),
        (1,2,7,8):(2,7,8),
        (1,3,6,7):(1,3,6),
        E:L.D0,
    }
    menu=[]
    for e,V in M.branches(*PHASE):
        if full_phase or e==E:
            D=chosen.get(e,e)
            assert D in V
            menu.append((e,(D,)))
    F0=frozen_ledger(menu)
    native_control(F0[L.D0])
    out=[]
    for e,(D,) in menu:
        result,n=check_domain(D,F0[D])
        margin,f,t=result
        assert n==48411 and margin>0
        out.append((margin,e,D))
        print(e,D,result,n,flush=True)
        if e==E:
            assert result==(2499800284,(3000,2375,2375,2375,3000),42)
    if full_phase:
        assert len(out)==19 and min(out)==(977826444,(0,1,6,7),(0,1,6))
    print('Phase minimum:',min(out),flush=True)
    print('Native (1,14) replay for four add-one candidates:',negative(),flush=True)

if __name__=='__main__':
    from sys import argv
    assert argv[1:] in ([],['--phase'])
    main(bool(argv[1:]))

