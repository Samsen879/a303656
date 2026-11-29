"""Literal 5-fiber improvement and full local scope for 66 rows."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from inspect import getsource
from itertools import combinations, product
from math import prod
from sys import argv

import joint65 as H

A,B,C,P,M=H.A,H.B,H.A.C,H.P,H.A.M
PHASE=(1,0)
E10=B.E10
D0=(5,7,8)
E6=(2,4,5,8)
PAIR=(31,271)

@cache
def fibers():
    """Surviving fibers of rows 11 and 151-zero at each row-11 target."""
    X=[[pow(3,1+2*x,p) for x in range(125)] for p in (11,151)]
    Y=[[pow(5,18*y,p) for y in range(125)] for p in (11,151)]
    hits=Counter((a+b)%11 for a,b in product(X[0][:5],Y[0][:5]))
    assert sorted(hits.values())==[2]*5+[3]*5
    assert all(sum((a+b)%151==0 for b in Y[1])==5 for a in X[1])
    out={}
    for t in range(11):
        v=[0]*5
        for x,y in product(range(125),repeat=2):
            if (X[0][x]+Y[0][y])%11!=t and (X[1][x]+Y[1][y])%151:
                v[x%5]+=1
        out[t]=(hits[t]==3,tuple(v))
    return out

@cache
def profiles(D):
    pts=[(x,y) for r in D for x in range(r,45,9) for y in range(3)]
    masks=[]
    for p in PAIR:
        h=defaultdict(int)
        for i,(x,y) in enumerate(pts):
            h[B.label(1,18*y,p,x)]|=1<<i
        masks.append(h)
    bins=[sum(1<<i for i,(x,y) in enumerate(pts) if x%5==r) for r in range(5)]
    return {tuple(((a|b)&s).bit_count() for s in bins):(u,v)
            for u,a in masks[0].items() for v,b in masks[1].items()}

@cache
def cap(D,mode):
    f=fibers()
    targets=[t for t,(heavy,_) in f.items()
             if (t==10 if mode==2 else heavy==bool(mode))]
    return max((F(sum(a*b for a,b in zip(h,f[t][1])),15*len(D)*3125),t,h,uv)
               for t in targets for h,uv in profiles(D).items())

def q5_control():
    ps=(11,151,251,2251)
    ts=(10,0,209,0)
    X=[[pow(3,1+2*x,p) for x in range(125)] for p in ps]
    Y=[[pow(5,18*y,p) for y in range(125)] for p in ps]
    f=[0]*5
    for x,y in product(range(125),repeat=2):
        if all((a[x]+b[y])%p!=t for p,t,a,b in zip(ps,ts,X,Y)):
            f[x%5]+=1
    assert tuple(f)==(2960,2345,2345,2345,2955)
    assert 15625-sum(f)==2675
    assert (cap(D0,0)[0],cap(D0,1)[0],cap(D0,2)[0])==(
        F(16,75),F(232,1125),F(46,225))
    assert cap(D0,2)[1:]==(10,(2,2,0,0,6),(22,185))
    X3=[(x,y) for x,y in product(range(45),range(3)) if x%9 in D0]
    H=[{(x,y) for x,y in X3 if B.label(1,18*y,p,x)==t}
       for p,t in ((31,22),(271,185))]
    assert (len(H[0]),len(H[1]),len(H[0]&H[1]))==(6,4,0)
    assert max(sum(a*b for a,b in zip(h,f)) for h in profiles(D0))==28340
    assert fibers()[10]==(True,(3000,2375,2375,2375,3000))
    assert (83654%7,83654%19,83654%151,83654%11)==(4,16,0,10)
    return f

def tables():
    R,_,_=P.W.base()
    assert tuple(R[p] for p in (31,271,11,151,251,2251))==(
        (15,1),(15,3),(5,5),(25,25),(125,25),(125,125))
    old=A.phase_scores()
    n,loose,full,*_=A.gate(1,0)
    assert (n,loose,full)==(15625,2705,2675)
    source=getsource(P.improved)
    tag='        sign=F(signs[c,d],5*203**2)'
    source=C.change(source,tag,'        for row in cbeta:\n            row[1]=survival\n'+tag)
    tag='        for p in outer:\n            z=outer_mask[p]'
    source=C.change(source,tag,
        '        assert set(PAIR)<=set(outer) and all(outer_mask[p]==3 for p in PAIR)\n'
        '        for i,D in enumerate(opts): per_mask[i][3]+=W.unit(cap(D,mode)[0])\n'
        '        for p in outer:\n            if p in PAIR: continue\n            z=outer_mask[p]')
    sign=P.mask(5*7*29,tuple(map(prod,P.REFINED[:4]+B.PACK)))
    assert sign==18
    for mode in range(3):
        survival=1-F(full if mode else loose-625,n)
        env=dict(vars(P),PAIR=PAIR,cap=cap,mode=mode,survival=survival)
        exec(source,env)
        yield dict(env['improved'](old,P.REFINED[:4]+B.PACK,keys=[PHASE],supports=B.PACK))

def scope(T,k=66):
    """All sets passing the native E10 menu in the specified ledger."""
    V=dict(M.branches(1,0))[E10]
    result={}
    for D in V:
        b,w=T[PHASE+(D,)]
        rows=sorted(w,key=lambda p:(w[p],p))
        slack=b-1-sum(w[p] for p in rows[:k])
        if slack<0:
            continue
        yes={p for p in rows[:k] if w[rows[k]]-w[p]>slack}
        no={p for p in rows[k:] if w[p]-w[rows[k-1]]>slack}
        for tail in combinations(sorted(set(rows)-yes-no),k-len(yes)):
            S=frozenset(yes|set(tail))
            m=b-sum(w[p] for p in S)
            if m>0:
                result[S]=(D,m,len(yes),len(no))
    return result

def unchanged():
    p=(0,15)
    assert M.branches(*p)==[(None,(None,))]
    old=C.scores_for(p,M.branches(*p))
    direct=dict(P.improved(old,keys=[p]))
    p=(1,6)
    V=dict(M.branches(*p))[E6]
    assert len(V)==15 and E6 not in A.H6
    assert tuple(x for x in range(9) if x!=7
                 and B.label(1,6,7,x)!=4 and B.label(1,6,19,x)!=15)==E6
    assert (53%7,53%19)==(4,15)
    T=C.refined(p,[(E6,V)])
    excess=B.excess(T,p,V,66)
    assert excess[:2]==(1227987032,E6)
    return direct,excess

def main(dump=False):
    q5_control()
    light,heavy,native=tables()
    V=dict(M.branches(1,0))[E10]
    for T,expected in zip((light,heavy,native),
                          (-12542162630,-1826732354,-3167538106)):
        assert B.excess(T,PHASE,V,66)[:2]==(expected,D0)
        assert max(B.excess(T,PHASE,U,66)[0] for _,U in M.branches(*PHASE))<0
        assert min(max(B.margin(T,PHASE,D,H.S) for D in U)
                   for _,U in M.branches(*PHASE))>0
    assert B.excess(native,PHASE,V,67)==(2490976681,D0,63392634626,65883611307)
    a,b=scope(heavy),scope(native)
    assert len(a)==6 and len(b)==27 and a.keys()<=b.keys()
    assert all((D,y,n)==(D0,60,9) for D,m,y,n in b.values())
    direct,stop=unchanged()
    fail={S:B.margin(direct,(0,15),None,S) for S in b}
    assert max(fail.values())==-474592271
    if dump:
        print('rows\tdomain\tlocal_margin\tunchanged_0_15_margin')
        for S,(D,m,_,_) in sorted(b.items(),key=lambda t:sorted(t[0])):
            print(','.join(map(str,sorted(S))),D,m,fail[S],sep='\t')
    else:
        print('PASS: 66 locally in every new (1,0) leaf; 65 retained')
        print('Native t11=10: 27 candidates; best unchanged (0,15) margin:',max(fail.values()))
        print('Native t11=10: 67 cheapest excess:',B.excess(native,PHASE,V,67))
        print('Independent unchanged (1,6) 66-row obstruction:',stop)

if __name__=='__main__':
    assert argv[1:] in ([],['--map'])
    main(dump=bool(argv[1:]))

