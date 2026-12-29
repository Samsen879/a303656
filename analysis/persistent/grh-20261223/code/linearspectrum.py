"""Here: python3 -I -B -S code/linearspectrum.py | cmp - code/receipts/linearspectrum.txt"""
from pathlib import Path
import sys
from fractions import Fraction as F
from math import ceil,prod,lcm
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
from needle import gamma16
from moments import fac,fk,divisors
root=Path(__file__).resolve().parent/'receipts'

@lru_cache(None)
def phi(m):
    return prod((p-1)*p**(a-1) for p,a in fac(m).items())
@lru_cache(None)
def diff(m):
    v=[(m,1)]
    for p in fac(m):
        v.extend([(t//p,-e) for t,e in v])
    return v
@lru_cache(None)
def inflate(r):
    return prod((F(4,3) if p<=31 else 2 for p in fac(r)),start=F(1))
@lru_cache(None)
def testrow(d):
    v=fac(d);q=max(v);r=d//q**v[q]
    # Rational test vector after taking out sqrt(kappa J) in each coordinate.
    return inflate(r)/d*sum(1+(11*q+13*e)%47 for e in divisors(r))
def mobius():
    count=0;nonzero=0;tests=0;full=0
    p0=2**41+3
    while not fk.is_inert(p0):p0+=4
    for m in [p0//2,3**26,5**18,7**15,3**8*5**12,3**7*11**9,2**40+1]:
        assert m%2==1 and 2*m+1>2**41
        ds=divisors(m)
        costs={};B={};center=0
        for x in ds:
            for y in ds:
                h=m//x;g=m//y;d=lcm(h,g)
                r=costs[x,y]=(F(gamma16(d,h,g),16)*testrow(d) if d>300001 else F(0))
                center+=phi(h)*phi(g)*r
                count+=1;nonzero+=(r!=0)
        comp=0
        for u in ds:
            for v in ds:
                z=B[u,v]=sum(e*f*costs[x,y] for x,e in diff(u) for y,f in diff(v))
                comp+=z/(u*v)
        assert comp*m**2==center
        pairs=[(x,y) for x in ds for y in ds]
        sample=pairs[::max(1,len(pairs)//64)]
        if m==p0//2:
            h,g=fk.periods(p0)
            sample.append((m//h,m//g))
        for x,y in sample:
            assert sum(B[u,v] for u in divisors(x) for v in divisors(y))==costs[x,y]
            tests+=1
        full+=1
    print('mobius M tables labels nonzero lookups first prime',full,count,nonzero,tests,p0)
def check():
    assert 25<27 and 2*9**2<13**2 and 4*9**4<3*5*7*11*24
    eps=F(1,2**43)
    initial=12*2**35*F(42**12,2**147)
    assert F(43,42)**24<2 and initial*F(8,7)<eps
    lines=(root/'signprice_1024_4_12.txt').read_text().splitlines()[-4:]
    assert [int(f.split()[0]) for f in lines]==[0,1,2,3]
    p=F(max(int(f.split()[1]) for f in lines),10**15)
    assert p==F('.001446490823011')
    lines=(root/'bridgebound.txt').read_text().splitlines()
    tau,eta,d2,_=map(int,next(f for f in lines if f.startswith('totals tau')).split()[-4:])
    m=F(int(next(f for f in lines if f.startswith('small, all mean')).split()[-1]),10**12)
    assert tau<=83090377000000 and eta<=117255366 and d2<=9909471 and m<=F('.066852305')
    tau=F('.000083090377');m=F('.066852305')
    s=F('.095114935')
    assert (F('.199999999866')-s-m-eps)**2>p
    w=F(2*(117255366+9909471),10**18)/((s-eps)**2-tau)**2
    assert w<F('3.165313e-6')
    e=F(21764156149404,10**15)
    assert e+ m*m < (s+m)**2 and s*s+2*s*m==F('.021764156149404575')
    print('initial x 2^64 ceil, probability up x1e12, centered test x1e15',
           ceil(initial*2**64),ceil(w*10**12),int(e*10**15))
    print('to block n norm up x1e12 positive S up x1e12')
    counts={int(g.split()[-6]):int(g.split()[-1]) for g in (root/'count_4096.txt').read_text().splitlines() if g.startswith('end,')}
    ends=[]
    for f in (root/'bare4096.txt').read_text().splitlines():
        if f.startswith('from 1024 '):
            u=f.split()
            end,n,c=int(u[2]),int(u[3]),F(int(u[7]),10**15)
            assert n==counts[end]-counts[1024]
            assert c<s and c*c>=F(int(u[6])-1,10**15)
            ends.append(end)
            print(end,n,ceil(c*10**12),ceil((c+eps)*10**12))
    assert ends==list(range(1536,4097,512))
    print('PASS')
if __name__=='__main__':
    check()
    mobius()
