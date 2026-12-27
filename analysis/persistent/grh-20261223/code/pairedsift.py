"""From here: python3 -I -B -S code/pairedsift.py test .work/pairedsift_105_61_4_2
Report: python3 -I -B -S code/pairedsift.py report code/receipts/pairedsift_15015_251_8_*.csv
"""
from pathlib import Path
from fractions import Fraction as F
from math import gcd,ceil,isqrt,lcm
from collections import defaultdict
import csv,sys,subprocess
sys.path.insert(0,str(Path(__file__).resolve().parent))
from siftranges import S,generate,quarter,tag
from spread import fk
def mask(a,c,R):
    p=2*a+1
    if gcd(p,R)>1:return 0
    if c==4:return 1
    return (int(p%3==1)*(c//2)+int(p%5 in (2,3))*(c%2))%2
def direct(program,r,u,c):
    # Exact local Euler factors via the eventual residue period, no fixed point.
    data=subprocess.check_output([program,str(r),'31',str(u),str(c),'details'],text=True)
    rows={}
    for row in csv.reader(data.splitlines()):
        p,i,a,w,t=map(int,row[1:])
        assert (p,i,a) not in rows
        rows[p,i,a]=w,t
    n=u*12;D=2**44
    W={(0,1):F(1)}
    T={(i,a):F(not i and mask(a,c,r)) for i in range(n+1) for a in range(r)}
    checked=0
    for p in fk.primes_upto(31)[1:]:
        b=(p**u).bit_length();m=max(2,(n+b-1)//b)
        I=F(4,3)
        powers={}
        y=1
        for h in range(m):
            powers[h]=(y,F(1,p**h))
            y=y*p%r
        cyc=[y]
        while cyc[-1]*p%r!=y:
            cyc.append(cyc[-1]*p%r)
            assert len(cyc)<=r
        for k,x in enumerate(cyc):
            powers[k+m]=(x,F(1,p**(m+k))/(1-F(1,p**len(cyc))))
        assert sum(t for x,t in powers.values())==F(p,p-1)
        WW=defaultdict(F)
        for (i,a),w in W.items():
            for h,(x,f) in powers.items():
                rho=F(1) if h==0 else I*(p-I)/p if h==1 else I*(p-1)/p
                WW[min(n,i+h*b),a*x%r]+=w*rho*f
        TT={}
        for i,a in T:
            coef=1 if r%p==0 and a%p==0 else I
            TT[i,a]=T[i,a]+coef*sum(f*T[max(0,i-h*b),a*x%r]
                                    for h,(x,f) in powers.items() if h)
        W,T=WW,TT
        for i,a in T:
            w,t=rows[p,i,a]
            assert 0<=w-W[i,a]*D<10**5
            assert 0<=t-T[i,a]*D<10**5
            checked+=1
    assert checked==len(rows)
    print('r,u,parity,exact pairs',r,u,c,checked,'PASS')
def ranges(file):
    # Independent prime list and upward rounding of each reciprocal.
    with open(file) as handle:
        p,u,n,s=map(int,next(handle).split())
        assert s==S
        rr=[tuple(map(int,line.split())) for line in handle]
    assert len(rr)==n
    h=defaultdict(lambda:[0,0,0])
    for q in fk.primes_upto(2**24):
        if q<=p:continue
        b=(q**u).bit_length()
        a=h[tag(q),b]
        a[0]+=1+(2*S-1)//q
        a[1]=max(a[1],1+(S-1)//q)
        a[2]+=1+(S-1)//(q*q)
    assert sorted((g,b,*v) for (g,b),v in h.items())==rr[:-160]
    assert (F(957,1000)**16*2<1 and F(84,100)**4*2<1)
    assert F(45,100)*(5-3*F(957,1000))<F(96,100)
    assert F(45,100)*(F(26,10)-F(6,10)*F(957,1000)**5)<F(96,100)
    # exp(.693)<2 follows by a positive exponential series.
    x=F(693,1000);t=F(1);a=t
    for k in range(1,20):t=t*x/k;a+=t
    assert a+t/10<2
    for j,(g,b,s,z,w) in enumerate(rr[-160:]):
        k=24+j//4;v=j%4
        assert g==tag(2**k+1) and b==k*u+(v+1)*(u//4)
        l=F(693*(4*k+v),4000)
        assert z**4*2**(4*k+v)>=S**4
        assert (F(s,S)-F(2,4*k+v))*l>0
        assert (((F(s,S)-F(2,4*k+v))*l)/F(192,100))**16*2**(4*k+v)>=1
        assert F(w,z)*l>=F(16,100)
        # z/S is an upper bound for x^-1. Check (w X log x / S - .16)/.96 >= x^-1/4,
        # with directed rational rounding at the exact dyadic left endpoint.
        X=F(isqrt(isqrt(S**4*2**(4*k+v))),S)
        d=F(w,S)*l*X-F(16,100)
        assert d>0 and (d/F(96,100))**16*2**(4*k+v)>=1
    print('range rows',n,'sieve to 2^24 and 160 quarter intervals PASS')
def extraction(file):
    r=list(csv.reader(open(file)));name,R,P,u,c,Z=r[0]
    assert name=='sieve' and int(Z)==S
    a={int(t[0]):tuple(map(int,t[1:])) for t in r[1:]}
    want=[38,40,44,48,52,56,60,64,68,70,72,74,76,78,80,84,88,92,96,100,104,112,120]
    if Path(file).name.startswith('close_'):want=list(range(38,53))
    assert list(a)==want
    assert len(r)==len(a)+1
    prev=None
    for v in a.values():
        assert len(v)==11 and min(v)>=0
        if prev:assert all(x<=y for x,y in zip(v,prev))
        prev=v
    return (int(R),int(P),int(u),int(c)),a
def upper(z,d=12):
    k=10**d
    r=isqrt(int(z*k*k))
    return r+(r*r<z*k*k)
def report(files):
    src={}
    for f in files:
        head,a=extraction(f)
        c=head[-1]
        assert c in (1,2,3) and c not in src
        src[c]=a
        print('R,P,u,parity',*head)
    print('j and upper norms x1e12 for active parity',*sorted(src))
    for j in a:
        out=[upper(F(sum(src[c][j]),S)+F(3610,10**12)) for c in sorted(src)]
        print(j,*out)
if __name__=='__main__':
    if sys.argv[1]=='test':
        for r,u,c in [(15,2,1),(105,1,2),(15,2,3)]:
            direct(sys.argv[2],r,u,c)
        ranges(sys.argv[2]+'.txt')
    else:report(sys.argv[2:])
