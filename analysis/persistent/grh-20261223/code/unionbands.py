"""Here: python3 -I -B -S code/unionbands.py (on P-GRH-32,44,84,90 receipts)."""
from fractions import Fraction as F
from functools import lru_cache
from math import ceil, gcd, lcm, prod
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import bandprice as bp
from tranches import split,S
from compare import sqhi
from gram import charges,items
from moments import expbounds,einbounds,fac,fk,divisors
from complement import loglo,loghi

ln=loglo(2)
ln1=loghi(2)
coeff=((3,2,1598),(4,4,2403))
Y=F(9264327851967869,10**18)
ranges=((0,13),(13,14),(14,15),(15,16),(16,17),(17,23))
starts=(288,288,336,390,444,540)
pref=(F('.096252'),F('.001742'),F('.000593'),F('.000084'),F('.000019'),F('.0000041'))
D=10**25
def high(x,d=D):
    return F(ceil(x*d),d)

def ceilroot(x,k):
    if k==4:return sqhi(sqhi(x))
    assert k==3
    v=(x.numerator<<180)//x.denominator
    h=1<<((v.bit_length()+2)//3)
    while True:
        y=(2*h+v//(h*h))//3
        if y>=h:break
        h=y
    assert h**3<=v<(h+1)**3
    return F(h+1,1<<60)

def euler():
    for r,s,a in coeff:
        u=2**r-1
        z=u*loghi(1+F(50,s))
        for p in fk.primes_upto(1000)[1:]:
            lo=0;hi=10**15
            t=p**(100+s)
            while lo+1<hi:
                m=(lo+hi)//2
                if m**100*t<10**1500:lo=m
                else:hi=m
            A=F(4,3) if p<=31 else F(2)
            z+=u*loghi(1-F(lo,10**15))+loghi(1+(A**r-1)*F(hi,10**15))
        assert z<F(a,100)
        print('Euler',r,s,'log upper x1e8',ceil(z*10**8))

def bp_check():
    assert 21*ln>14 and 288*ln>199
    assert (1<<50)>128
    assert F(9,2)*(loghi(60)+164*ln1)/(288*ln)<4
    assert F(1,2**288)<F('.001')
    assert 2**15>2**11 and F(539-288,66)<4
    assert F(2,22*ln)<F('.14')
    q=F(1,1)
    # odd integral; 3^(-.86)<.39 and 3^(-.72)<.46
    assert F(39,100)**50*3**43>1 and F(46,100)**25*3**18>1
    assert (F(39,100)**2+F(46,100)/F('1.44'))/F('.61')<q
    assert 2*F('0.171')+1< F('1.35')
    assert F('.17')+F(1,1009)<F('.171')
    assert 2**21*F(1,1001)>expbounds(2)[1]
    assert F('.571')*(1+15*ln1/2)<4
    assert F('.571')/2**21+F(25,2**43)<F(1,2**21)
    assert 2**100*2**43<=2**143 and 288-1-15==272

def power(j):return F(1<<j) if j>=0 else F(1,1<<(-j))

@lru_cache(None)
def mass(k):
    return (F('.722')+F('1.53')*F((1000,841,708,595)[k%4],1000<< (k//4)))/(k<<k)

def tilt():
    E=high(einbounds(F(2))[1])
    c=F('1.001')*high(expbounds(2+F('1.35')+2*E)[1])
    b=F()
    for k in range(21,64):
        w=c*((k+1)*ln1)**2*high(expbounds(F(-544,k+1))[1])
        b+=mass(k)*w*w
    print('mean 1e-12',ceil(4*sqhi(b)*10**12))
    return 4*sqhi(b)

@lru_cache(None)
def mcoef(d,s,a):
    return high(expbounds((a+s*d*ln1)/100,60)[1],10**10)

@lru_cache(None)
def small_support(j,k):
    v=j*ln
    if (j-k-1)*ln<160:return None
    for b,_,_,C in bp.rows:
        eta=F(b,100)
        if (2-eta)*(k+1)*ln1+loghi(60*j*ln1)<=(F(1,2)-eta)*v:
            return F('1.29')*F(C,100)*F(1<<k,(1<<k)-1)
    return None

def bandfee(j,k):
    z=F(1<<k,(1<<k)-1)
    d=F('1.452')*z/(j*ln)+8*power(2*k+2-j//2)
    p=small_support(j,k)
    # avoid evaluating many unnecessarily high roots in the small modulus range
    if k<30 and p is not None:return p,0
    x=ceilroot(d**3*mcoef(j-k-1,4,2403)*power(k+1),4)
    return (p,0) if p is not None and p<=x else (x,1)

def early():
    r=[F()]*2;c=[0]*2;w=F()
    for j in range(288,540):
        t=21 if j<336 else 24 if j<390 else 28 if j<444 else 32
        e=F('1.452')*F('.74')/(j*ln*2**50)+8*power(50+t-j//2)
        w+=high(ceilroot(e*e*mcoef(j,2,1598),3))
        for k in range(t,64):
            x,i=bandfee(j,k)
            c[i]+=1
            r[i]+=high(mass(k)*x)
    f=5*F('1.142')
    print('early split pieces 1e-12',*[ceil(u*f*10**12) for u in r+[w]],'cells',*c)
    return f*(w+sum(r))

def first(i):
    args=(0,768,19,49,F('.18')) if not i else (1,288,11,66,F('.25'))
    y=bp.fees(bp.read(),*args)
    print('first x5 1e-12',i,*[ceil(5*r*10**12) for r in y[1:]])
    return 5*sum(y[1:])

def norm(a,i,l,h):
    j,y,div=(768,19,49) if not i else (288,11,66)
    def overlap(lo,hi,start):
        v=[F(sum(c[n] for c in a[lo:hi]),3*S) for n in range(2049)]
        return bp.small(v,start,y+ceil(F(start-j,div)),div,i)
    if i==0:return sqhi(overlap(l,h,j))
    if h<23:return sqhi(overlap(l,h,starts[ranges.index((l,h))]))
    return sqhi(overlap(l,20,540)+overlap(20,h,j))

def check_prefix(n=128):
    a=charges(items(n,35))
    for lo,hi,B in zip((0,22,26,30,31,32),(0,35,35,35,35,35),pref):
        b=sum(a[i][k] for i in range(lo,hi) for k in ('G0','Gi','Gc')) if hi else Y
        assert b<=B*B
    print('six prefix bounds, incl. raw PASS')

def total():
    bp_check()
    euler()
    check_prefix()
    a=split()
    v=sqhi(F(sum(g[272] for g in a),64*3*S))
    m=tilt()
    print('variance 1e-12',ceil(v*10**12),'combined',ceil((m+v)*10**12))
    f=first(0)+first(1)+early()
    print('5x first except other masks, 1e-12',ceil(f*10**12))
    prices=[]
    for i,(l,h) in enumerate(ranges):
        b0,b1=norm(a,0,l,h),norm(a,1,l,h)
        prices.append(high(b0+b1,10**9))
        print('group',i,'1e-12, combined 1e-9',ceil(b0*10**12),ceil(b1*10**12),ceil(prices[-1]*10**9))
    slack=F('.000402')+high(f,10**7)
    b=high(v+m,10**7)
    # b is supported on q>2^21 only.
    z=Y+sum(r*r+2*r*x for r,x in zip(prices,pref))
    z+=b**2+2*b*sqhi(sum((r+x)**2 for r,x in zip(prices[2:],pref[2:])))
    assert slack==F('.0012617') and b==F('.0002931')
    assert [int(a*10**9) for a in prices]==[38860,1585083,1019090,722950,439286,5290136]
    out=sqhi(z)+slack+F('.1022')
    print('slack, b x1e7; shared x1e15',int(slack*10**7),int(b*10**7),ceil(out*10**15))
    assert out<=F('.199972581437655')

def samples():
    tests=[0]*4
    def I(x):
        return prod(F(4,3) if p<=31 else F(2) for p in fac(x))
    for p in fk.inert_primes(800,2**17):
        h,g=fk.periods(p);D0=lcm(h,g);n=gcd(h,g);M=p//2
        A=M//max(h,g);B=M//min(h,g);C=M//D0
        q=max(fac(D0));r=D0
        assert q==fk.top_prime(p) and gcd(A,B)==C
        while r%q==0:r//=q
        # Short mock thresholds in the same order as in (300)-(303).
        if q<=32 or C>16:continue
        ell=max(fac(A*B),default=1)
        if ell>32:
            assert ell<=q and I(r)<=I(M//ell)
            tests[0]+=1
        elif B>9:
            d=1
            for f in fac(B):
                for _ in range(fac(B)[f]):
                    if d<=9:d*=f
            assert 9<d<=9*32 and B%d==0
            tests[1]+=1
        else:
            assert n%q==0
            tests[2]+=1
            if p>2**14 or 400*(A*B)**2>M or tests[3]>600:continue
            x={pow(3,2*a+1,p):a for a in range(h)}
            pts=[]
            for b in range(g):
                a=x.get((1-pow(25,b,p))%p)
                if a is not None:pts.append((a,b))
            Z=F(C*len(pts),n)
            assert Z<=F('.571')
            for d in divisors(r):
                hit=Counter((a%gcd(h,d),b%gcd(g,d)) for a,b in pts)
                v=F(C*C*gcd(n,d)*sum(i*i for i in hit.values()),n*n)-Z**2/d
                assert v>=0 and max(0,v-F('.571')*C/q)**2<=625*F((A*B)**2,M)
                tests[3]+=1
    assert min(tests)>0
    print('small primes, large factor, product, remaining, projections',*tests)
if __name__=='__main__':samples();total()
