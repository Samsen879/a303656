"""Here: bash code/compare.sh (or python3 -I -B -S code/compare.py on committed receipts)"""
from fractions import Fraction as F
from pathlib import Path
from math import isqrt,ceil
import sys,csv
sys.path.insert(0,str(Path(__file__).resolve().parent))
import paired_grid as pg
from windows import read,total
from complement import fk

small=(5,37,101,251,401,601,1001,2001,5001,9974,30001,100001,262144)
large=(21,24,28,32,40,48,64,80,120,240)
def sqhi(t):
    # Strict upper bound unless 0
    return F(1+isqrt(t.numerator*10**30//t.denominator),10**15) if t else F()

def reference():
    trace=list(csv.DictReader(open('code/receipts/reference.csv')))
    h,a,m=pg.read('code/receipts/paired_grid.csv')
    assert list(map(int,(r['q'] for r in trace)))==list(fk.primes_upto(262144))[1:]
    i=0;q0=[F() for _ in small]
    for r in trace:
        p=int(r['q'])
        while p>=small[i]:i+=1
        q0[i]+=F(int(r['upper']),3*h[4])
    assert sum(q0)==F(a[37][37],3*h[4])
    tail={}
    upper=pg.bounds(tail)[37][37]
    h1=18
    for h2 in large:
        val=sum((tail.get(i,F()) for i in range(h1,h2)),F())
        # The k=52 estimate covers the WHOLE suffix. Copy it in later groups.
        if h1>52:val+=tail[52]
        q0.append(val)
        h1=h2
    assert sum(q0)<=upper+3*tail[52]<F('.659338')
    return q0

def prefix(stop=35):
    y=[];pos=0
    for f in sorted(Path('code/receipts').glob('fee128_*.csv'),key=lambda s:int(s.stem.split('_')[1])):
        _,i,j=map(int,f.stem[3:].split('_'))
        if i>=stop:break
        assert i==pos and j<=stop
        h,b,t,d=read(f)
        assert h==(10**7,2**38,23,2)
        if j==3:y.extend(total(t,lambda k:k[0]==s)[2] for s in (0,1,2))
        elif i>=30:y[-1]+=total(t)[2] # [26,35) may be split at 30
        else:y.append(total(t)[2])
        pos=j
    assert pos in (14,17,20,26,30,35)
    assert len(y)=={14:10,17:11,20:12,26:13,30:14,35:14}[pos]
    return y
def report():
    h=reference();y=prefix()
    print("q limits, Q upper in units 1e-12 and norm/16 in units 1e-9")
    for i,end in enumerate([*small,*['2^%d'%k for k in large[:-1]],'infinity']):
        print(end,ceil(h[i]*10**12),ceil(sqhi(h[i])*10**9/16))
    print("Q",ceil(sum(h)*10**12))
    cross=sum(sqhi(x*z) for x,z in zip(y[:10],h[:10]))/16
    assert cross<=F('.002689031627')
    assert sum(y[:10])<F('.009143929275')
    assert sum(y[:10])+2*cross+sum(h)/256<F('.130758')**2
    print("one-way q<9974 reference x prefix, units 1e-12",ceil(cross*10**12))
    print("q<9974 prefix plus all reference",float(sqhi(sum(y[:10])+2*cross+sum(h)/256)))

def toy():
    from math import prod,gcd,lcm
    from collections import Counter
    from rays import ds,invI,price,fac
    M=3000
    a=Counter();z=Counter()
    for p in fk.inert_primes(11,2*M):
        h,g=fk.periods(p);D=lcm(h,g)
        if p<=500:z[D]+=D//max(h,g)
        else:a[D]+=D//max(h,g)
    def tag(D):
        m=fac(D);q=max(m)
        return q,D//q**m[q]
    tags={D:tag(D) for D in range(3,M+1,2)}
    def vec(w):
        t=Counter()
        for D,b in w.items():
            q,r=tags[D]
            for e in ds(r):t[q,e]+=F(b,D)/invI(r)
        return t
    def energy(w):
        val=F()
        for D,b in w.items():
            q,r=tags[D]
            for T,c in w.items():
                p,s=tags[T]
                if q==p:
                    val+=F(b*c*gcd(r,s),D*T)*F(4 if q<=31 else 1,3 if q<=31 else 1)/invI(lcm(r,s))
        return val
    def norm2(t):
        return sum(price(e)*b**2*(F(4,3) if q<=31 else 1) for (q,e),b in t.items())
    f=Counter({D:F(1,2) for D in a if D>=505})
    r=a-f
    u=Counter({D:F(1,16) for D in tags if D>=211})
    B,H,Z,W,A=map(vec,(r,u,z,f,a))
    for y,t in ((r,B),(u,H),(z,Z),(f,W),(a,A)):
        assert energy(y)==norm2(t)
    assert any(B[k]>H[k] for k in B) and any(B[k]<H[k] for k in H)
    assert all(A[k]<=W[k]+H[k]+(B-H)[k] for k in A)
    # A very small Euler product as an independent check of the support of H.
    cases=0
    for q in (3,5,7,11,13):
        ls=list(fk.primes_upto(q-1))[1:]
        for e in [1,*ls,prod(ls),prod(ls)**2]:
            rnd=F(1,16*e*(q-1))/invI(e)*prod(F(l,l-1) if e%l==0 else
                     1+F(1,l-1)/invI(l) for l in ls)
            rem=sum(F(1,16*D)/invI(r0) for D,(q0,r0) in tags.items()
                     if q==q0 and D<211 and r0%e==0)
            assert rnd-rem>=H[q,e]
            cases+=1
    print("toy",len(a),len(z),len(A),len(B-H),cases)
if __name__=='__main__':report();toy()
