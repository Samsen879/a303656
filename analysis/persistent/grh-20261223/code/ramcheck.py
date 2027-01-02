"""End-to-end test, from here: bash code/ramcheck.sh"""
from pathlib import Path
import csv,sys
from collections import defaultdict
from bisect import bisect_right
from math import prod,gcd
sys.path.insert(0,str(Path(__file__).resolve().parent))
from orient import label,table
from cost39 import ray,fk,inflate,tau,J,cuts
def sample(i):
    vals=[]
    for v in [i,i+1]:
        width=65536 if v<=256 else 8192
        for x in [v<<31,((v+1)<<31)-width]:
            for p in range(x+3,x+width,4):
                if fk.is_inert(p):
                    vals.append((p,fk.top_prime(p),*fk.periods(p)))
    tags=defaultdict(list)
    for r in csv.reader(open(f'.work/rc{i}.csv')):tags[r[0]].append(tuple(map(int,r[1:])))
    assert tags['range']==[(i,i+2,35,997)] and tags['done']==[(len(vals),)]
    assert tags['sample']==vals and len(tags['gram'])==35 and len(tags['orient'])==33
    bands=defaultdict(list)
    for t in vals:
        bands[min(34,bisect_right(cuts,t[1])-1)].append(t)
    total=0
    for s,rr in enumerate(tags['gram']):
        g=defaultdict(list);y={};vis=count=0
        for v in bands[s]:
            p,q,h,z=v
            terms,a=ray(v)
            g[q].append(terms);count+=a;vis+=tau(terms[2][0])
            if s>=2:y[q,p]=list(label(p,997))
        inner=sum(len(v)**2 for v in g.values());total+=inner
        assert rr[:7]==(s,len(g),0,len(bands[s]),0,inner,max(map(len,g.values()),default=0))
        assert rr[8:10]==(vis,count)
        for k in range(3):
            su=0
            for a in g.values():
                for u in a:
                    for t in a:
                        d=gcd(u[k][0],t[k][0])
                        su+=J*d/inflate(d)*u[k][1]*t[k][1]
            assert su==rr[10+2*k] and rr[11+2*k]==0
        if s>=2:
            r=tags['orient'][s-2]
            assert r[:5]==(s,len(y),len(g),vis,inner)
            assert table(y)==list(r[10:]) and r[10]==rr[14]
    if i==255:assert total>len(vals)
    print('blocks, labels, ordered, matched',i,i+1,len(vals),total,'PASS')
def bound():
    primes=fk.primes_upto(60)[1:]
    assert prod(primes[:11])>(1<<41)
    def rec(i,m,r,f):
        best=f
        for e in range(1,m+1):
            r*=primes[i]
            if r>=(1<<41)//3+1:break
            best=max(best,rec(i+1,e,r,f*(e+1)))
        return best
    ans=rec(0,41,1,1)
    assert ans<=8192
    print('odd low factor divisors upper',ans,'PASS')
if __name__=='__main__':
    bound()
    for i in (255,511,1023,2046):sample(i)
