"""Exact fixed (nu11,nu151,nu251) gate and pair bound for phase (1,6)."""
from joint66_local import H,B,C,P,F,PAIR
from collections import Counter, defaultdict
from functools import cache
from inspect import getsource
from itertools import product
from math import prod
from types import SimpleNamespace

S=H.S|{167}
D6=[C.WEIGHTED[E] for E in ((1,5,8),(1,2,7,8))]

@cache
def profiles(c,d,D,t163=None):
    points=[(x,y) for r in D for x in range(r,45,9) for y in range(3)]
    bags=[defaultdict(int) for p in PAIR]
    for p,bag in zip(PAIR,bags):
        for i,(x,y) in enumerate(points):
            bag[B.label(c,d+18*y,p,x)]|=1<<i
    masks=[sum(1<<i for i,(x,y) in enumerate(points) if x%5==j)
           for j in range(5)]
    Q={u|v for u,v in product(*(tuple(b.values()) for b in bags))}
    if t163 is None:
        return {tuple((u&m).bit_count() for m in masks) for u in Q}
    # CRT between x mod 5 and x mod 81, fixing x mod 9.
    H=[sum(1<<i for i,(x,y) in enumerate(points)
           if B.label(c,d+18*y,163,x%9+9*k)!=t163) for k in range(9)]
    return {tuple(sum((u&m&v).bit_count() for v in H) for m in masks) for u in Q}

@cache
def hist163(c,d,D):
    h=Counter(B.label(c,d+18*y,163,x)
              for r in D for x in range(r,81,9) for y in range(3))
    assert sum(h.values())==27*len(D)
    return max(h.values()),tuple(h[i] for i in range(163))

@cache
def geometry(c,d):
    R,_,_=P.W.base()
    ps=(11,151,251,2251)
    assert tuple(R[p] for p in ps+PAIR)==(
        (5,5),(25,25),(125,25),(125,125),(15,1),(15,3))
    assert R[163]==(81,3)
    R5={p for p,(a,b) in R.items() if P.locals_in_period(P.lcm(a,b),5)}
    assert R5==set(ps)
    rows=[]
    for p in ps:
        z=[0]*p
        xs=[pow(3,c+2*x,p) for x in range(125)]
        ys=[pow(5,d+18*y,p) for y in range(125)]
        for x,y in product(range(125),repeat=2):
            z[(xs[x]+ys[y])%p]|=1<<(125*x+y)
        rows.append(z)
    assert rows[1][0].bit_count()==625
    fs=[sum(((1<<125)-1)<<(125*x) for x in range(r,125,5))
        for r in range(5)]
    return rows,fs

@cache
def states(c,d,D):
    rows,fs=geometry(c,d)
    last=sorted(((z.bit_count(),z) for z in set(rows[3])),reverse=True)
    H=profiles(c,d,D)
    val={}
    for i,a in enumerate(rows[0]):
        for j,b in enumerate(rows[2]):
            u=a|rows[1][0]|b
            n=u.bit_count()
            beta=n
            for k,v in last:
                if n+k<=beta:
                    break
                beta=max(beta,(u|v).bit_count())
            r=[3125-(u&f).bit_count() for f in fs]
            alpha=max(sum(a*b for a,b in zip(h,r)) for h in H)
            val[i,j]=(beta,alpha)
    return val

def children(c,d,D,tgt,a,margin,use163):
    rows,fs=geometry(c,d)
    i,j=tgt
    anchor_union=rows[0][i]|rows[1][0]|rows[2][j]
    H=profiles(c,d,D)
    vals={}
    cache_sets={}
    for k,v in enumerate(rows[3]):
        z=anchor_union|v
        assert z&anchor_union==anchor_union
        if z not in cache_sets:
            b=z.bit_count()
            m=margin(b,a)
            if m<=0:
                r=[3125-(z&f).bit_count() for f in fs]
                alpha=max(sum(a*b for a,b in zip(h,r)) for h in H)
                assert alpha<=a
                m=margin(b,alpha)
                if m<=0 and use163:
                    top,counts=hist163(c,d,D)
                    margins=[]
                    for t,n in enumerate(counts):
                        n=top-n
                        candidate=margin(b,alpha,n)
                        if candidate<=0:
                            a3=max(sum(a*b for a,b in zip(h,r))
                                   for h in profiles(c,d,D,t))
                            assert a3<=9*alpha
                            candidate=margin(b,alpha,n,a3)
                        margins.append(candidate)
                    m=min(margins)
            cache_sets[z]=m
        vals[k]=cache_sets[z]
    return min((m,k) for k,m in vals.items())

def coupled(Ds,use163=True):
    phase=(1,6)
    menu=[(D,(D,)) for D in Ds]
    old=C.scores_for(phase,menu)
    source=getsource(P.improved)
    source=C.change(source,
        '        for p in outer:\n            z=outer_mask[p]',
        '        assert set(PAIR)<=set(outer) and all(outer_mask[p]==3 for p in PAIR)\n'
        '        for p in outer:\n            if p in PAIR: continue\n'
        '            z=outer_mask[p]')
    before=source.index('            discount={z:masked(v,z)')
    after=source.index('        if trace:',before)
    lines=source[before:after]
    code=''.join('    '+x for x in lines.splitlines(keepends=True)).replace(
          'yield (c,d,D), (budget,charges)','return budget-sum(charges[p] for p in S)')
    source=(source[:before]+
        '            baseline3=v[0]\n'
        '            @cache\n'
        '            def eval_margin(b,a,n=0,a3=None):\n'
        '                v[0]=baseline3+F(n,27*len(D))\n'
        '                v[1]=1-F(b,15625)\n'
        '                per_mask[i][3]+=W.unit(F(9*a if a3 is None else a3,135*len(D)*3125))\n'+
        code.replace('                return budget',
            '                per_mask[i][3]-=W.unit(F(9*a if a3 is None else a3,135*len(D)*3125))\n'
            '                return budget')+
        '            for tgt,(b,a) in states(c,d,D).items():\n'
        '                m=eval_margin(b,a)\n'
        '                k=None\n'
        '                if m<=0: m,k=children(c,d,D,tgt,a,eval_margin,use163)\n'
        '                yield (c,d,D,tgt), (m,k)\n'+
        source[after:])
    assert P.mask(5*7*29,tuple(map(prod,C.TREE)))==50
    env=dict(vars(P),PAIR=PAIR,states=states,children=children,S=S,
             cache=cache,use163=use163,M=SimpleNamespace(branches=lambda c,d:menu))
    exec(source,env)
    return dict(env['improved'](old,C.TREE,keys=[phase],supports=P.SPECIAL))

if __name__=='__main__':
    from sys import argv
    assert argv[1:] in ([], ['--no163'])
    T=coupled(D6,use163=not argv[1:])
    for D in D6:
        R=[(m,t,k,states(1,6,D)[t]) for (c,d,E,t),(m,k) in T.items() if E==D]
        print(D,len(R),len(profiles(1,6,D)),min(R),sum(m<=0 for m,*_ in R),flush=True)

