"""Here: python3 -I -B -S code/measured.py check .work/measured_1227_200_2_0_6
Report: python3 -I -B -S code/measured.py report .work/measured_1227_200_2_0_6.csv
"""
from pathlib import Path
from math import isfinite,sqrt,fsum,lcm
from statistics import mean
from collections import defaultdict
import csv,random,sys,subprocess
sys.path.insert(0,str(Path(__file__).resolve().parent))
from variance import sizes,stat,fmt
from needle import gamma16
from windows import fk
limits=(1,3,5,7,9,12)

def certify(program):
    rng=random.Random(30001227)
    dcs=set()
    for d in range(300003,302003,2):
        for c in (1,3,5,7,31,127,511,4095):
            dcs.add((d,c))
    for _ in range(2400):
        d=2*rng.randrange(2**27,2**30)+1
        c=2*rng.randrange(1<<11)+1
        dcs.add((d,c))
    # All successful tests through the single-coordinate certificate;
    # larger than 64-bit inputs still have independent order witnesses.
    known={}
    for row in csv.DictReader(open('code/receipts/needle_0_96_20.csv')):
        d,c,p,h,g=map(int,row.values())
        assert p==2*d*c+1 and lcm(h,g)==d
        dcs.add((d,c));known[p]=(h,g)
    for p in (606131,608659,615343,1084103,1164811,2161279,2161927):
        h,g=fk.periods(p);d=lcm(h,g)
        assert gamma16(d,h,g)>16
        dcs.add((d,p//2//d))
    dcs=sorted(dcs)
    for c in (1,3,5,7,9,15,17,31,33,511,4095):
        assert 0<=next(i for i,a in enumerate(limits) if c<2**a)<len(limits)
    data=[]
    for d,c in dcs:
        factors=fk.factorize(d)
        data.append(f'{len(factors)} {c} '+' '.join(f'{p} {i}'for p,i in factors.items()))
    output=subprocess.check_output([program,'check'],text=True,input='\n'.join(data)+'\n').splitlines()
    assert len(output)==len(data)
    z=0;large=0
    for (d,c),r in zip(dcs,output):
        a,b,p,t=map(int,r.split(','))
        assert (d,c,2*d*c+1)==(a,b,p)
        if p in known:h,g=known[p]
        else:
            assert p<2**63
            if not fk.is_inert(p):
                assert t==0;continue
            h,g=fk.periods(p)
        if lcm(h,g)==d:
            assert t==gamma16(d,h,g)
            z+=1;large+=t>16
        else:assert not t
    assert large>=7
    print('certification',len(dcs),'accepted',z,'above unit',large)
    for e in range(1,12):
        n=1<<(e-1);s=n//min(2,n)
        a=[(1<<e)+2*(u*s+b)+1 for u in range(min(2,n)) for b in range(s)]
        assert a==list(range(2**e+1,2**(e+1),2))
    print('C partition PASS')
def report(paths):
    data={};counts=defaultdict(lambda:[0,0,0,0])
    stop=-1;ranges={}
    for file in paths:
        _,seed,scale,N,lo,hi=Path(file).stem.split('_')
        spec=tuple(map(int,(seed,scale,N)))
        if ranges:assert spec==next(iter(ranges.values()))
        seed,scale,N=spec;lo,hi=map(int,(lo,hi));assert 0<=lo<=hi<=8
        for k in range(lo,hi+1):
            assert k not in ranges
            ranges[k]=spec
        stop=max(stop,hi)
        for row in csv.reader(open(file)):
            k,o,b,n,j,z,m,c,h,maxc,nz=map(int,row[:11])
            a,v,t,rm,u,r,p=map(float,row[11:])
            assert lo<=k<=hi and j in (38,39) and z in limits and o in (0,1)
            key=b,k,o,j,z
            assert key not in data and n==sizes[o][k]*scale and 0<=b<N
            assert 0<=h<=c<=m<=44*n and ((not c and not maxc) or (c and 0<maxc<2**z))
            assert (nz==0)==(a==0) and 0<=nz<=n
            assert min(a,v,t,rm,r,p)>=0 and isfinite(a+v+t+u+r+p+rm)
            assert o or v==t==rm==0
            assert u*u<=1.00001*n*r and p*p<=r*1.00001
            assert abs(u-(a+.996**2*v-1.992*t))<1e-8*(a+t+v)+1e-35
            data[key]=a,v,t,rm,u,r,p
            if j==38:
                q=counts[z]
                q[0]+=m;q[1]+=c;q[2]+=h;q[3]=max(q[3],maxc)
    ks=sorted(ranges)
    assert len(data)==len(ks)*N*24
    for b in range(N):
        for k in ks:
            for o in range(2):
                x=[data[b,k,o,j,z] for j in (38,39) for z in limits]
                for i in range(4):
                    for lo,hi in [*zip(x[:5],x[1:6]),*zip(x[6:11],x[7:]),*zip(x[6:],x[:6])]:
                        assert lo[i]<=hi[i]*1.000001
    print('seed',seed,'scale',scale,'batches',N,'bands',ks,'draws',N*scale*sum(v[k] for v in sizes for k in ks))
    for z in limits:print('cumulative bound, stratum probes/success/above unit/max',2**z-1,*counts[z])
    def line(j,z,choose):
        y=[[fsum(data[b,k,o,j,z][i] for k in choose for o in (0,1)) for b in range(N)]for i in range(6)]
        p=max(data[b,k,o,j,z][6] for b in range(N) for k in choose for o in (0,1))/N
        raw,mod,t,rm,u,r=y
        rms=sqrt(fsum(r))/N
        e,s=stat(u)
        print(j,2**z-1,fmt([mean(raw),mean(mod),mean(t),mean(rm),e,s,sqrt(max(0,e)),rms,p]))
    print('cutoff maxC A2 B2 AB omitted_same_p residual2 SE norm rawRMS largest')
    for j in (38,39):
        for z in limits:line(j,z,ks)
    print('paired differences per batch: V38-V39, SE, positive batches, V38(4095)-V38(C), SE, positive batches')
    def paired(first,second):
        d=[fsum(data[(b,k,o)+first][4]-data[(b,k,o)+second][4]
                for k in ks for o in (0,1)) for b in range(N)]
        return [*stat(d),sum(x>0 for x in d)]
    for z in limits:
        print(2**z-1,fmt(paired((38,z),(39,z))+paired((38,limits[-1]),(38,z))))
    for k in ks:
        print('band',k)
        line(38,limits[-1],[k])
if __name__=='__main__':
    if sys.argv[1]=='check':certify(sys.argv[2])
    elif sys.argv[1]=='report':report(sys.argv[2:])
    else:raise ValueError
