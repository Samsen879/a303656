"""Here: python3 -I -B -S code/probe.py .work/probe.csv"""
import sys,csv
from pathlib import Path
from math import sqrt,isfinite,fsum
from statistics import stdev,mean
from collections import defaultdict
sys.path.insert(0,str(Path(__file__).resolve().parent))
from windows import read,total

sizes=[[1,6,8,12,6,2,1,1,1],[1,7,15,50,40,19,6,2,1]]
T=['sieve','C=1','C<=7','only<=7']
Z=['P211','new-cross','new-inner','post-cross','post-inner']
M=['(9)','K0','extra','short','directions','00','10','01','11','c/d','nonplain','C=1-both']
def load(path):
    runs={};d=defaultdict(dict)
    with open(path) as f:
        for row in csv.reader(f):
            b,k,o=map(int,row[1:4])
            if row[0]=='run':
                assert len(row)==8 and (b,k,o) not in runs and int(row[5])==271223+b*1000+2*k+o
                assert int(row[4])==150000*sizes[o][k]
                runs[b,k,o]=int(row[4])
            else:
                assert row[0]=='row' and len(row)==11
                t,z,m,h=map(int,row[4:8]);u,v,a=map(float,row[8:])
                assert 0<=t<len(T) and 0<=z<len(Z) and 0<=m<len(M)
                assert 0<h<=runs[b,k,o] and 0<a<=u*1.0000001 and u*u<=h*v*1.0000001
                assert a*a<=v*1.0000001 and isfinite(u+v+a)
                assert (k,o,z) not in d[b,t,m]
                d[b,t,m][k,o,z]=(u,v,a,h)
    assert set(runs)=={(b,k,o) for b in range(16) for k in range(9) for o in (0,1)}
    for b in range(16):
        for t in range(4):
            for key in d[b,t,0]:
                x=[d[b,t,m].get(key,(0,))[0] for m in range(len(M))]
                assert x[2]<=x[10]*1.00001 and max(x[3:9]+x[10:])<=x[0]*1.00001
                assert max(x[5:9])<=x[4]*1.00001 and x[9]<=x[1]*1.00001
    print('batches',16,'draws',sum(runs.values()),'per batch',sum(runs.values())//16)
    return d

def heldout():
    # Same-round cross with the two excess labels is already in the enlarged files.
    tab=defaultdict(float)
    pos=0
    for f in sorted(Path('code/receipts').glob('fee128_*_*.csv'),key=lambda a:int(a.stem.split('_')[1])):
        _,i,j=map(int,f.stem[3:].split('_'))
        if i>=14:break
        assert i==pos and j<=14
        pos=j
        _,_,values,_=read(f)
        for (k,x,y,r),(n,lo,hi) in values.items():
            assert k<=4
            tab[k,int(x>=9)+int(y>=9)]+=float(lo+hi)/2
    assert pos==14
    return tab

def fmt(v):return ' '.join('%.11f'%x for x in v)
def main(path):
    d=load(path)
    def stat(t,m,zs,ks=range(9),os=(0,1)):
        sums=[];vs=[];peak=0;count=0
        for b in range(16):
            rows=[x for (k,o,z),x in d[b,t,m].items() if z in zs and k in ks and o in os]
            sums.append(fsum(x[0] for x in rows))
            for _,v,a,h in rows:
                vs.append(v);peak=max(peak,a);count+=h
        return mean(sums),stdev(sums)/4,sqrt(fsum(vs))/16,peak/16,count
    print("raw(9) by sample and zone. mean SE RMS/sqrtN largest hits")
    for t in range(4):
        for z in range(5):
            w=stat(t,0,[z])
            print(T[t],Z[z],fmt(w[:4]),w[4])
    obs=heldout()
    print("q<=9973 raw(9) heldout. observed, then mean SE by sample")
    for k in range(6):
        ks=[k] if k<5 else range(5)
        for zs in ([0],[1],[2],[1,2]):
            v=sum(obs[i,j] for i in ks for j in zs)
            print(k if k<5 else 'all','+'.join(map(str,zs)),fmt([v]+[x for t in range(4) for x in stat(t,0,zs,ks)[:2]]))
    print("post-inner. mean SE RMS/sqrtN largest hits diagonal")
    for t in range(4):
        for m in range(len(M)):
            w=stat(t,m,[4]);a=stat(t,m,[4],os=[0])
            print(T[t],M[m],fmt(w[:4]),w[4],fmt(a[:1]))
    print("post-inner by band, mean SE for (9), K0, extra, directions, 00 10 01 11, c/d")
    for t in (1,2,3):
        for k in range(9):
            print(T[t],k,fmt([x for m in (0,1,2,4,5,6,7,8,9) for x in stat(t,m,[4],[k])[:2]]))
    print("both post zones, price of complete (9) above 2^38. mean SE RMS/sqrtN largest")
    for t in range(4):
        print(T[t],fmt(stat(t,0,[3,4])[:4]))

def guard():
    from functools import lru_cache
    from math import gcd,lcm
    from moments import fk,fac
    groups=defaultdict(list);data={}
    for p in fk.inert_primes(7,6000):
        h,g=fk.periods(p);D=lcm(h,g);q=fk.top_prime(p);r=D
        while r%q==0:r//=q
        data[p]=(D,r,fac(D//h),fac(D//g))
        groups[q].append(p)
        for i,j in fk.CLASSES:
            active=bool(i and p%3==1)^bool(j and p%5 in (2,3))
            assert active==(pow(3,h*i,p)*pow(5,g*j,p)%p==p-1)
    @lru_cache(None)
    def line(p,d):
        D=data[p][0];a=pow(9,D//d,p);b=pow(25,D//d,p)
        left=defaultdict(list)
        for i in range(d):left[pow(a,i,p)].append(i)
        ans={(i,j) for j in range(d) for i in left[pow(b,j,p)]}
        assert len(ans)==d
        return ans
    pairs=cuts=cycles=0
    for ls in groups.values():
        for p in ls:
            for t in ls:
                dp,r,ap,bp=data[p];dt,s,at,bt=data[t]
                d=gcd(r,s)
                if p==t or d==1:continue
                pairs+=1
                bound=1
                for l,w in fac(d).items():
                    h=w
                    for a,b in ((ap.get(l,0),at.get(l,0)),(bp.get(l,0),bt.get(l,0))):
                        if a!=b:h=min(h,a,b)
                    if l<=31 and h>0 and l not in bp and l not in bt:
                        same=all((pow(9,dp//l,p)==pow(25,v*(dp//l),p))==
                                 (pow(9,dt//l,t)==pow(25,v*(dt//l),t)) for v in range(l))
                        assert same==(line(p,l)==line(t,l))
                        cycles+=1
                        if not same:h=0
                    bound*=l**h
                assert bound%len(line(p,d)&line(t,d))==0
                cuts+=bound<d
    print("guard",len(data),pairs,cuts,cycles)
if __name__=='__main__':main(sys.argv[1]);guard()
