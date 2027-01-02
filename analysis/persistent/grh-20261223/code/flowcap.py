"""Here: python3 -I -B -S code/flowcap.py"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd,lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from raycap import masks,panels,fk,invI,fibre,h,D,robust,local
from raycap import largest

def kap(p):return F(4,3) if p<=31 else F(1)
S=16
def seg(r,I):
    i=min(S-1,int((r-1)*S/(I-1)))
    a=1+(I-1)*i/S;b=1+(I-1)*(i+1)/S
    return 1/(a*b),1-1/a-1/b

def penalty(r,I,A):
    x,y=seg(r,I)
    return max(0,x*r+y-A)**2

def step(dist,q,A,nu,brute=False):
    # dist maps rational child value -> multiplicity, including all absent masks.
    I=1/invI(q);N=sum(dist.values())
    pairs=sorted(dist.items(),reverse=True)
    B=nu*kap(q)
    if nu==0:
        area=F();rem=N/I
        for t,m in pairs:
            z=min(rem,m);rem-=z;area+=t*z
        assert rem==0
        return area*I/N
    if len(pairs)==1:return pairs[0][0]
    # For a given cap r, fill the atoms with largest t first.
    value=pairs[-1][0]
    n=0;s=F()
    for t,m in pairs:
        lo=max(F(1),F(N,n+m));hi=min(I,F(N,n)) if n else I
        slope=(s-t*n)/N
        if lo<=hi:
            for i in range(S):
                u=max(lo,1+(I-1)*i/S);v=min(hi,1+(I-1)*(i+1)/S)
                if u>v:continue
                a,b=seg((u+v)/2,I)
                z=(A-b+slope/(2*B*a))/a
                for r in (u,v,min(v,max(u,z))):
                    value=max(value,t+slope*r-B*penalty(r,I,A))
        n+=m;s+=t*m
    assert s/N<=value<=pairs[0][0]
    if brute:
        for i in range(129):
            r=1+(I-1)*i/128
            room=F(1);f=F()
            for t,m in pairs:
                w=min(room,r*m/N);f+=w*t;room-=w
            assert not room
            assert f-B*penalty(r,I,A)<=value
    return value

def program(ps,v,A,nu):
    L=lcm(*map(D,ps))
    mods=tuple((l,l**a) for l,a in sorted(fk.factorize(L).items()))
    qs=[fk.top_prime(p) for p in ps]
    @lru_cache(None)
    def calc(i,M):
        if i==len(mods):return F()
        q,m=mods[i];raw=Counter();reward=F()
        for mask,c in masks(q,m,ps).items():
            live=mask&M
            reward+=c*max([F()]+[v[j] for j,p in enumerate(ps) if live>>j&1 and qs[j]==q])
            tail=sum(1<<j for j in range(len(ps)) if live>>j&1 and qs[j]>q)
            raw[calc(i+1,tail)]+=c
        return kap(q)*reward/(m*m)+step(raw,q,A.get(q,F()),nu)
    return calc(0,(1<<len(ps))-1)

def constants():
    hist=Counter()
    for q in (3,5,31,37,101):
        I=1/invI(q)
        for i in range(257):
            r=1+(I-1)*i/256
            a,b=seg(r,I)
            assert 0<=a*r+b<=1-1/r<=a*r+b+F(1,4*S*S)
        for j in range(24):
            v=[F((w**3+j**2+7*j*w)%53,67) for w in range(q%11+3)]
            d=Counter(v)
            A=F(j%6,10);nu=F(j+1,17)
            val=step(d,q,A,nu,True)
            b=step(d,q,A,F())
            assert val<=b
            hist[val<b]+=1
    print('smoothing intervals',5*257,'local maxima',sum(hist.values()),'strict penalty',hist[True])

def actual(ij,kind,old,ps,v):
    mass={(0,0):F(1)}
    V=dict(zip(ps,v));cost=F();score=F();d=1
    for q,rows in panels.items():
        m={3:9,5:5,7:7}[q]
        G={p:fibre(p,ij,(kind+3*j)%4) for j,p in enumerate(rows)}
        W={p:fibre(p,ij,0) for p in rows}
        after={}
        for (a,b),prob in mass.items():
            events={};count=0;weighted=F()
            for x in range(a,d*m,d):
                for y in range(b,d*m,d):
                    hit={p for p,(t,n,*_) in G.items() if (x%n,y%n) in t}
                    events[x,y]=bool(hit)
                    count+=bool(hit-old)
                    weighted+=max([F()]+[V[p] for p,(t,n,*_) in W.items() if (x%n,y%n) in t])
            score+=prob*kap(q)*weighted/(m*m)
            cost+=prob*kap(q)*F(count,m*m)**2
            if q==7:continue
            alpha=F(sum(events.values()),m*m)
            for pt,bad in events.items():
                if alpha<=F(1,4):r=0 if bad else 1/(1-alpha)
                else:r=(4*alpha-1)/(3*alpha) if bad else F(4,3)
                if r:after[pt]=prob*r/(m*m)
        if q<7:assert sum(after.values())==1
        mass=after;d*=m
    return score,cost

def check():
    ps=tuple(sum(panels.values(),[]))
    n=improved=0;best=F()
    for ij in product(range(2),repeat=2):
        v=[(F((3*i+2)%11+1,11) if fibre(p,ij,0)[0] else F()) for i,p in enumerate(ps)]
        oldbound=sum(kap(q)*robust(rows,[v[ps.index(p)] for p in rows]) for q,rows in panels.items())
        shared=program(ps,v,{},F())
        assert shared<=oldbound
        for k in range(4):
            old={p for i,p in enumerate(ps) if i%4==k}
            A={q:min(F(1),sum(F(1,h(p,q)) for p in rows if p in old)) for q,rows in panels.items()}
            a,b=actual(ij,k,old,ps,v)
            assert a<=shared
            for nu in (F(1,1000),F(1,20),F(1,4),F(1)):
                z=program(ps,v,A,nu)
                assert a<=z+nu*b and z<=shared
                n+=1
                gain=oldbound-z-nu/25
                improved+=gain>0;best=max(gain,best)
    print("actual energy checks",n,"penalized gain",improved,"best",best)
    assert n==64

def gates():
    # q>5e6, k successive allowed events each of Haar probability <=.51.
    # A=0. Compute the maximum of indicator reward less one joint penalty.
    worst=F()
    for m in (10,20,50,100):
        nu=F(10,m)
        t=F(1)
        for i in range(m):
            t=step({F(0):49,t:51},5000011,F(),nu)
            t=F(-((-t.numerator*10**18)//t.denominator),10**18)
        bound=t+nu/25
        assert bound<=F(15,m)
        worst=max(worst,bound*m)
        print("restrictions",m,"paid",float(bound))
    assert worst<15

if __name__=='__main__':
    constants();check();gates()
