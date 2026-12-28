"""HEURISTIC. Here: python3 -I -B -S code/rangeprobe.py .work/rangeprobe_434112_200_2_0_8.csv"""
import csv,sys
from collections import Counter,defaultdict
from math import fsum,gcd,isfinite,lcm,prod,sqrt
from pathlib import Path
from statistics import stdev
sys.path.insert(0,str(Path(__file__).resolve().parent))
from windows import fk
from variance import sizes
from needle import gamma16

cuts=(1,31,511,4095)
ends=(1<<38,1<<39,1<<41,3<<41,1<<43,1<<64,1<<128,1<<226,1<<256,1<<512,1<<1024)
top=(1,3,31,97,997,9973,99991,999983,9999991,99999989)
Q=((0,1),(0,3),(2,2),(2,3),(2,4),(2,5),(2,6),(2,7),(2,8),(2,9),(4,7))
def verify(path,u,v):
    seen=set()
    n=small=extra=largest=0
    for line in path.read_text().splitlines():
        p,D,c,g,a,*raw=map(int,line.split())
        assert p==2*c*D+1 and c%2 and 1<=c<=4095 and D>300001 and p%4==3
        assert 0<=a<10 and ends[a]<p<=ends[a+1] and p<(D+1)**2
        assert len(raw)%2==0 and raw[0]==max(raw[::2]) and top[u]<raw[0]<=top[v+1]
        facts=dict(zip(raw[::2],raw[1::2],strict=True))
        assert 2*len(facts)==len(raw) and prod(l**e for l,e in facts.items())==D
        assert all(l%2 and e>0 and fk.is_prime(l) for l,e in facts.items())
        n+=1
        if p in seen:continue
        seen.add(p)
        # Each prime factor of p has joint order D. Use the two squares directly.
        assert all(pow(b,D,p)==1 for b in (9,25))
        assert all(gcd(p,pow(9,D//l,p)-1,pow(25,D//l,p)-1)==1 for l in facts)
        def order(b):
            h=D
            for l in reversed(facts):
                while h%l==0 and pow(b,h//l,p)==1:h//=l
            return h
        h,k=order(9),order(25)
        assert lcm(h,k)==D and g==gamma16(D,h,k) and g>=16
        largest=max(largest,p.bit_length())
        if p<1<<60:
            assert fk.is_inert(p) and fk.periods(p)==(h,k)
            small+=1
        extra+=g>16
    print('check',u,v,n,len(seen),small,extra,largest)
def meanse(row):
    return fsum(row)/len(row),stdev(row)/sqrt(len(row))
def fmt(row):
    return ' '.join('%.11g'%x for x in row)
def run(paths):
    spec=None
    data={};cnt={};bands=set();stats=defaultdict(Counter)
    for path in sorted(map(Path,paths)):
        name,s,t,m,u,v=path.stem.split('_')
        assert name=='rangeprobe'
        s,t,m,u,v=map(int,(s,t,m,u,v))
        if spec is None:spec=(s,t,m)
        assert spec==(s,t,m) and 0<=u<=v<=8 and m>=2
        assert bands.isdisjoint(range(u,v+1))
        bands.update(range(u,v+1))
        verify(path.with_suffix('.samples'),u,v)
        with open(path) as f:
            for row in csv.reader(f):
                k,o,b,n,c=map(int,row[1:6])
                assert k in range(u,v+1) and o in (0,1) and 0<=b<m and n==sizes[o][k]*t and c in cuts
                if row[0]=='stat':
                    nt,nh,ng,mx=map(int,row[6:])
                    assert 0<=ng<=nh<=nt<=44*n and 0<=mx<=c
                    assert (mx>0)==(nh>0)
                    if nh:assert mx%2 and (c==1 or mx>cuts[cuts.index(c)-1])
                    tag=k,o,b,c
                    assert tag not in cnt
                    cnt[tag]=nt,nh,ng,mx
                    d=stats[c];d['tests']+=nt;d['hits']+=nh;d['big']+=ng;d['max']=max(d['max'],mx)
                    continue
                assert row[0]=='sum'
                l,na=map(int,row[6:8])
                x,p,r=map(float,row[8:])
                assert 0<=l<len(Q) and 0<=na<=22*22*n and isfinite(x+p+r)
                assert 0<=p<=x*1.000001 and (x>0)==(na>0)
                assert p*p<=r*1.000001 and r<=x*p*1.000001 and x*x<=na*r*1.000001
                tag=k,o,b,c,l
                assert tag not in data
                data[tag]=x,p,r,na
    K=sorted(bands);N=range(m)
    assert len(cnt)==len(K)*2*m*len(cuts) and len(data)==len(cnt)*len(Q)
    print('seed size batches bands',s,t,m,K)
    print('draws',*(sum(sizes[o][k] for k in K)*m*t for o in (0,1)))
    for c in cuts:
        d=stats[c]
        print('stratum tests hits G>1 maxC',c,d['tests'],d['hits'],d['big'],d['max'])
    for k in K:
        for o in (0,1):
            for b in N:
                for c in cuts:
                    for i,(a,z) in enumerate(Q):
                        x,pk,r,n=data[k,o,b,c,i]
                        for l,(d,e) in enumerate(Q):
                            if a>=d and z<=e:
                                y,q,w,j=data[k,o,b,c,l]
                                assert x<=y*1.000001 and pk<=q*1.000001 and n<=j
                        if c!=cuts[0]:
                            y,q,w,j=data[k,o,b,cuts[cuts.index(c)-1],i]
                            assert x*1.000001>=y and pk*1.000001>=q and n>=j
                        if i==7:
                            f=fsum(data[k,o,b,c,l][0] for l in (3,10))
                            assert f<=x*1.000001 and (o or x<=f*1.000001)
    def entry(c,i,L=K):
        return [[fsum(data[k,o,b,c,i][0] for k in L) for b in N] for o in (0,1)]
    def total(c,i,L=K):
        diag,off=entry(c,i,L)
        return [x+y for x,y in zip(diag,off)]
    def delta(B,D):
        return [x-y for x,y in zip(B,D)]
    print('query cut contributions mean SE diagonal off peak/nsets sqrt deltam deltaSE delta-positive-batches')
    for i in range(len(Q)):
        last=[0]*m
        for c in cuts:
            v=total(c,i)
            z=delta(v,last);last=v
            p=max(data[k,o,b,c,i][1] for k in K for o in (0,1) for b in N)/m
            h=sum(data[k,o,b,c,i][3] for k in K for o in (0,1) for b in N)
            x,y=meanse(v)
            diag,off=entry(c,i)
            print('range',i,c,h,fmt([x,y,meanse(diag)[0],meanse(off)[0],p,sqrt(x),*meanse(z)]),sum(t>1e-22 for t in z))
    for c in (31,4095):
        for k in K:
            v=total(c,7,[k]);w=total(c,2,[k])
            print('top',c,k,fmt([*meanse(v),*meanse(w)]))
        r=delta(delta(total(c,7),total(c,3)),total(c,10))
        print('cross43',c,fmt(meanse(r)))
        for i in range(3,10):
            z=delta(total(c,i),total(c,i-1))
            print('growth',c,i,fmt(meanse(z)))
    print('PASS',len(cnt),len(data))
if __name__=='__main__':run(sys.argv[1:])
