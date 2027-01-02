"""Here: python3 -I -B -S code/polar.py check .work/polar_334860_60000_16_0_4_3_4096
Report: python3 -I -B -S code/polar.py report code/receipts/polar_334860_60000_16_*_3_4096.csv
"""
from math import gcd,lcm,sqrt,isfinite,isclose,fsum
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
from statistics import mean,stdev
import sys,subprocess,csv
sys.path.insert(0,str(Path(__file__).resolve().parent))
from variance import sizes
from spread import psi,invI,h,ds,fk
from needle import gamma16
caps=(1,7,127,4095)

def same(x,y):
    assert isclose(x,y,rel_tol=1e-12,abs_tol=1e-35),(x,y)
def direct(program):
    dc=set()
    for i in range(3800):
        d=(1<<38)+1+2*i
        dc.add((d,1))
        if i%9==0:dc.add((d,3))
    for row in csv.DictReader(open('code/receipts/needle_0_96_20.csv')):
        d,c,p,u,v=map(int,row.values())
        if 2**39<p<2**63:dc.add((d,c))
    dc={(d,c) for d,c in dc if max(fk.factorize(d))<=100000000}
    words=[]
    for d,c in sorted(dc):
        f=fk.factorize(d)
        words.append(f'{c} {len(f)} '+' '.join(f'{l} {e}' for l,e in f.items()))
    resp=subprocess.check_output([program,'cert'],input='\n'.join(words)+'\n',text=True).splitlines()
    assert len(resp)==len(words)
    ok=0
    for (d,c),line in zip(sorted(dc),resp):
        p=2*c*d+1
        if not fk.is_inert(p) or lcm(*fk.periods(p))!=d:
            assert line=='0';continue
        u,v=fk.periods(p)
        t,a,b,i,z,w=map(float,line.split())
        k=d//gcd(u,v)
        assert int(line.split()[0])==p and a==k and 16*b==gamma16(d,u,v)
        assert i==int(pow(3,d,p)==p-1)*2+int(pow(5,d,p)==p-1)
        same(z,min(b,1/(2*c)+sqrt(p)*k/d))
        same(w,min(b*b,z*k*15/d+sqrt(p*k**3)/d,15*p*k*k/(d*d)))
        ok+=1
    assert ok>100
    print('true primality and orders',len(resp),'accepted',ok,'PASS')
    cand=defaultdict(list);cs={}
    for p in fk.inert_primes(7,12000):
        d=lcm(*fk.periods(p));c=p//2//d;cs[p]=(d,c)
        for l,e in fk.factorize(d).items():
            if l<=43:
                for j in range(1,e+1):
                    if l**j<=400:cand[l,j].append(p)
    lines=[];want=[]
    def project(p,l,j):
        if not j:return 0
        d,c=cs[p];e=l**j
        # Independent normalized vector by direct modular comparison.
        for b in range(e):
            if pow(9,d//e,p)==pow(25,b*(d//e),p):return (1,b)
        for a in range(0,e,l):
            if pow(9,a*(d//e),p)==pow(25,d//e,p):return (a,1)
        raise AssertionError
    for (l,j),ps in sorted(cand.items()):
        e=l**j
        for x in ps[:22]:
            for y in ps[:22]:
                k=j
                while k>0 and project(x,l,k)!=project(y,l,k):k-=1
                for lim in (1,23,4096):
                    lines.append('%d %d %d %d %d %d %d'%(*cs[x],*cs[y],l,j,lim))
                    want.append((e,l**k,lim))
    out=subprocess.check_output([program,'check'],input='\n'.join(lines)+'\n',text=True).splitlines()
    assert len(out)==len(lines)
    loose=0
    for row,(e,c,lim) in zip(out,want):
        d,r,A,lo,hi=map(float,row.split())
        assert d==e
        same(r,1/invI(e))
        def hh(m):return h(m) if m>1 else F(1)
        same(A,sum(hh(u)/psi(u) for u in ds(e)))
        L=sum(hh(u) for u in ds(c))
        assert lo<=float(L)*(1+1e-12) and hi>=float(L)*(1-1e-12)
        if e<=lim:same(lo,hi)
        if lo<hi:loose+=1
    print('local powers, two-sided orientation',len(want),'coarse',loose,'PASS')

def report(paths):
    data={}; seen=set();runs=set();counts=[0]*5;largest=0
    for path in sorted(paths):
        seed,scale,batch,lo,hi,cmax,lim=map(int,Path(path).stem.split('_')[1:])
        runs.add((seed,scale,batch,cmax,lim))
        assert len(runs)==1
        for k in range(lo,hi+1):
            assert k not in seen;seen.add(k)
        for row in csv.reader(open(path)):
            k,o,i,n,c,s,a,u,mc,t,m=map(int,row[:11])
            peak,*w=map(float,row[11:])
            assert 0<=i<batch and 0<=o<=1 and lo<=k<=hi and n==sizes[o][k]*scale
            assert c in caps[:cmax+1] and len(w)==22
            assert s>=a>=u>=0 and 0<=m<=t and mc<=caps[cmax]
            assert all(y>=0 and isfinite(y) for y in w)
            assert 0<=peak<=w[0]*(1+1e-8) and max(w[1:5])<=w[0]*(1+1e-8)
            assert w[3]==w[6] and w[7:10]==[0.]*3
            assert all(w[j+2]<=w[j+3]*(1+1e-8) for j in range(6,22,4))
            if o==0:assert m==0
            if c==caps[cmax]:
                for j,r in enumerate((s,a,u,t,m)):counts[j]+=r
                largest=max(largest,peak)
            key=k,o,i,c
            assert key not in data;data[key]=w
    ks=sorted(seen);N=sum(sizes[o][k] for k in ks for o in (0,1))*batch*scale
    assert len(data)==len(ks)*2*batch*(cmax+1)
    for k in ks:
        for i in range(batch):
            for o in (0,1):
                for j in range(1,cmax+1):
                    assert all(x<=y*(1+1e-8) for x,y in zip(data[k,o,i,caps[j-1]],data[k,o,i,caps[j]]))
    print('seed,scale,batches,cap index,limit',next(iter(runs)),'bands',ks,'draws',N)
    print('probes true C>511 usable_pairs undecided_lifts G_peak',*counts,f'{largest/batch:.9g}')
    def stat(x):
        return mean(x),stdev(x)/sqrt(batch)
    def f(a):return ' '.join(f'{x:.9g}' for x in a)
    def s(x):return sqrt(max(x,0))
    print('C parity G R M B A Zlo Zhi Delta2_lo SE Delta2_hi SE / sqrt(G) sqrt(R) sqrt(Delta2_hi) price_lo price_hi SE_hi')
    for c in caps[:cmax+1]:
        v=[[fsum(data[k,o,i,c][j] for k in ks for o in (0,1)) for i in range(batch)] for j in range(22)]
        for ix in range(4):
            j=6+4*ix
            g,r,m,b,a,L,H=[mean(v[t]) for t in (0,1,j,2,j+1,j+2,j+3)]
            dl=[x-y for x,y in zip(v[j+2],v[j+1])]
            dh=[x-y for x,y in zip(v[j+3],v[j+1])]
            def val(m,b,Z):return s(m+(s(b)+s(Z))**2)
            y=[val(*item) for item in zip(v[j],v[2],v[j+3])]
            print(c,format(ix,'02b'),f([g,r,m,b,a,L,H,*stat(dl),*stat(dh),s(g),s(r),s(H-a),val(m,b,L),val(m,b,H),stat(y)[1]]))
    print('band Cmax G R M10 B Zhi10 A10')
    for k in ks:
        v=[fsum(data[k,o,i,caps[cmax]][j] for o in (0,1) for i in range(batch))/batch for j in (0,1,14,2,17,15)]
        print(k,caps[cmax],f(v))
if __name__=='__main__':
    if sys.argv[1]=='check':direct(sys.argv[2])
    else:report(sys.argv[2:])
