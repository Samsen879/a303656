"""Here: python3 -I -B -S code/polartable.py  # compile .work/polardetail as in POLAR.md first"""
from pathlib import Path
from math import ceil
from fractions import Fraction as F
import csv,sys,subprocess
from collections import defaultdict,Counter
sys.path.insert(0,str(Path(__file__).resolve().parent))
from orient import sample,label,params,sq,fk,table,active,inflate,FIX
from polarprobe import estimate

def price(group):
    data=defaultdict(list);j={};counts=Counter()
    for (q,p),terms in group.items():
        _,_,_,_,n,D,_,_,r=params(p)
        for _,e,v,k,z,s,f,a,R,G in terms:
            t=ceil(F(a*sq(p*1024**2),1024*n))
            u=min(R,ceil(F(t*z,FIX))) if e>1 else R
            j[q,e]=k
            for i in (1,2,3):
                data[q,e,i].append((s,a if active(p,i) else 0,R,D//r==q,u))
    totals=[0,0,0]
    for (q,e,i),rows in data.items():
        counts['units']+=1
        L,v,w,y=estimate(q,[a[:4] for a in rows],sum(a[4] for a in rows))
        totals[i-1]+=y*y*j[q,e]
        counts['chord']+=v<L+sum(a[2] for a in rows)
        counts['disc']+=w<v
        counts['single']+=y<w
    return totals,counts

def check(sign=False):
    samples=sample()
    print('groups, labels',len(samples),sum(map(len,samples.values())))
    for lim in (1,127,997):
        counts=Counter()
        for s,v in sorted(samples.items()):
            inp=''.join('%d,%d,%d,%d\n'%(p,q,*fk.periods(p)) for q,p in v)
            result=subprocess.run(['.work/signdetail' if sign else '.work/polardetail','256',str(s),str(s+1),str(lim),'detail'],
                capture_output=True,text=True,check=True,input=inp)
            rows=list(csv.reader(result.stdout.splitlines()))
            group={(q,p):list(label(p,lim,sign=sign)) for q,p in v}
            assert sorted(tuple(map(int,r[1:])) for r in rows[:-1])==sorted(t for g in group.values() for t in g)
            expected=table(group)
            new,ct=price(group)
            for i,t in enumerate(new):
                assert expected[3*i+2]>=t
                expected[3*i+2]=t
            assert expected==list(map(int,rows[-1][10:]))
            counts+=ct
        print(lim,counts)

if __name__=='__main__':check(sys.argv[1:]==['sign'])
