"""Here: python3 -I -B -S code/anglediagonal.py | cmp - code/receipts/anglediagonal.txt"""
from collections import defaultdict,namedtuple
from fractions import Fraction as F
from math import gcd,lcm,prod
from pathlib import Path
from functools import cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rarejoins import angle,common
from rays import fk,ds,fac,price
from cost39 import inflate

Point=namedtuple('Point','p h g d q r')

@cache
def theta(u,d):
    return tuple((p,*angle(u,p**i,p))for p,i in sorted(fac(d).items()))

@cache
def z(p,mode):
    return F(1,p+1) if mode==0 else F(1,2)

@cache
def values(q,r,mode):
    h=price(r);b=U=F(1)
    for p in fk.primes_upto(q-1):
        if p<=2:continue
        t=z(p,mode)
        i=fac(r).get(p,0)
        H=1+inflate(p)*t/(1-t)
        b*=(p*t)**i
        if not i:
            U*=H
            h*=H
        else:
            U*=1/(1-t)+sum((p*t)**(-j) for j in range(1,i+1))
            h*=inflate(p)*t**i/(1-t)
    return b,U,h

def run():
    charts=defaultdict(lambda:defaultdict(dict))
    active=pairs=rows=layers=dirs=diff=actual=tests=0
    best=F(1);example=()
    for p in fk.inert_primes(11,1<<20):
        h,g=fk.periods(p);d=lcm(h,g)
        q=fk.top_prime(p);r=d//(q**fac(d)[q])
        assert r%2==1 and r%q and (r==1 or max(fac(r))<q)
        if q>23 or r>256 or pow(3,d,p)!=p-1:continue
        u=Point(p,h,g,d,q,r)
        active+=1
        # One uniform artificial unit per distinct full line at fixed D.
        charts[q][r][(d,theta(u,d))]=u
    for q,groups in sorted(charts.items()):
        t=[{}for _ in range(5)]
        used=set()
        a=[F(0)]*len(t)
        for r,full in sorted(groups.items()):
            rows+=1
            pts=list(full.values());actual+=len(pts)
            W=defaultdict(F)
            lines={}
            for u in pts:
                v=theta(u,r)
                W[v]+=F(q*r,u.d)
                lines[v]=u
            for d in ds(r):
                for u in lines.values():
                    at=(d,theta(u,d))
                    if at not in used:
                        for j,k in enumerate(t):
                            k[at]=F(((5*j+7)*(len(used)+19)+d)%43-21,13)
                        used.add(at)
            total=sum(W.values())
            entries=list(lines);dirs+=len(entries)
            mu={v:W[v]/total for v in entries}
            assert sum(mu.values())==1
            rs={}
            for v in entries:
                for w in entries:
                    u,m=lines[v],lines[w];e=common(u,m,r);pairs+=1
                    assert [d for d in ds(r) if theta(u,d)==theta(m,d)]==list(ds(e))
                    rs[v,w]=e
            layer=0;plain=0
            for k in range(2):
                b,U,H=values(q,r,k)
                assert sum(values(q,d,k)[2]for d in ds(r))==b*U
                summary=[]
                for v in entries:
                    value=F(0)
                    for w in entries:
                        e=rs[v,w]
                        bb,UU,_=values(q,e,k)
                        direct=sum(values(q,d,k)[2]for d in ds(e))
                        assert bb*UU==direct
                        value+=mu[w]*bb*UU/b
                    summary.append(value)
                B=max(summary)
                assert (B<U)==(len(entries)>1) and 0<B<=U
                layer+=F(1,2)/B
                plain+=F(1,2)/U
                layers+=1
            if plain<layer:
                diff+=1
                if plain/layer<best:
                    best=plain/layer;example=(q,r,len(entries),len(pts))
            for j,k in enumerate(t):
                xsum=sum(mu[v]*sum(k[d,theta(u,d)]for d in ds(r))**2 for v,u in lines.items())
                a[j]+=inflate(r)/r*layer*xsum
        for j,k in enumerate(t):
            assert 0<=a[j]<=sum(t*t/price(d) for (d,i),t in k.items())
            tests+=1
    print('p active, distinct full, projected',active,actual,dirs)
    print('rows, layers, ordered pairs, strict, signed checks',rows,layers,pairs,diff,tests)
    print('best q r lines full',*example,'ratio',best)
    assert active>=actual>dirs>rows and diff>0
    # All candidates are distinct full lines in this sample. Exercise the max
    # rule also on marked duplicates of the same finite keys, purely synthetic.
    copied=0
    for q,groups in charts.items():
        for r,full in groups.items():
            weights={}
            for key in full:
                for x in (F(2,3),F(1),F(1,4)):
                    weights[key]=max(weights.get(key,0),x)
                    copied+=1
            assert len(full)==len(weights) and set(weights.values())=={F(1)}
    print('synthetic entries',copied)
    print('PASS')
if __name__=='__main__':run()
