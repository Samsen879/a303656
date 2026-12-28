"""Here: python3 -I -B -S code/marginal.py"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd,lcm,prod,ceil,isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,fac,divisors,expbounds,einbounds,logbounds
from lowkernel import inflation

def roundup(a,b):
    return (a+b-1)//b
def square_sum():
    Q=2**96
    m=2**20
    isp=bytearray([1])*(m+1)
    for p in range(2,isqrt(m)+1):
        if isp[p]:isp[p*p::p]=bytes(1+(m-p*p)//p)
    Z=G=Q;A=0;count=0;ratio=F(1)
    for t in range(3,m+1,2):
        if not isp[t]:continue
        count+=1
        a,b=(4,3) if t<=31 else (2,1)
        A+=roundup(Z*Z*G,Q*Q*(t-1)**2)
        Z+=roundup(Z*(a-b),b*(t-1))
        G+=roundup(G*a*(b*(t+1)-a),b*b*(t-1)**2)
        if t<=31:
            ratio*=(1+F(a-b,b*(t-1)))**2*(1+F(a*(b*(t+1)-a),b*b*(t-1)**2))*F(t-1,t)**4
    assert expbounds(F(17,100)+F(1,1009))[1]<F('1.19')
    assert ratio<F('.117') and F(A,Q)<F('.982')
    tail=F('.117')*F('1.19')**4*(1+F(1,m))**2*(14**4+4*14**3+12*14**2+24*14+24)/m
    assert tail<F('.013') and F(A,Q)+tail<F('.995')
    print('odd primes',count,'head x2^96 up',A,'ratio, head, tail scaled 1e12 up',*[ceil(x*10**12) for x in (ratio,F(A,Q),tail)])

@lru_cache(None)
def I(d):return inflation(d)
@lru_cache(None)
def phi(d):return prod(((p-1)*p**(k-1) for p,k in fac(d).items()),start=1)
@lru_cache(None)
def J(d):
    d0=prod((p**(k-1)*(p-1) if k>1 else p-I(p) for p,k in fac(d).items()),start=F(1))
    return d0/I(d)
rows=[('2.01',4,5,3,8),('3.1',4,8,7,12),('4.1',5,13,11,17),('6.25',8,45,27,35),('8.01',10,160,63,72)]
def constants():
    # Form directed rational bounds at all transcendental comparisons.
    def up(t):return F(ceil(t*10**14),10**14)
    assert 16+48*256+104*256**2+60<2*(4000000-8)
    assert (16+48*256+104*256**2+90+6)<2**26
    assert logbounds(160)[1]<F('5.1') and F('5.1')/2**40<F(1,10**10)
    for k,u,b in [(1,160,'.000001'),(8192,2,'.0007'),(8192,2,'.0014')]:
        val=F('3.11')*(u-1)*k/2**40
        if k>1:val+=einbounds(F('5.1')*(1 if b=='.0007' else 2)/8192)[1]
        assert val<F(b)
    assert 1/(1-F('.34'))<=1+5*F('.34') and (1+5*F('.34'))*(1-F('.34'))**2>1
    assert F(1,3)/(1-F('.011'))<F('.34') and logbounds(3)[1]<F('1.1')
    assert F(1000,49)<100 and 27*F('.0014')<F('.04')
    assert F('.000001')+F('.0007')+F(100,10**10)<F('.001')
    assert F('10.2')/8192<F('.002')
    assert expbounds(F('.044'))[1]+F(1,64)<expbounds(F('.08'))[0]
    assert 3*expbounds(F('.001'))[1]+6*expbounds(F('.04'))[1]<10
    assert F(9,19)/F('8.01')-F(1,20)>F(1,128)
    assert F('.971')<expbounds(F(-1,64))[0]
    assert 4000000+80+8+2**20<2**33
    for a,g,B,k,m in rows:
        A=F(a)
        assert 2<=A<=F('8.01') and g<=k+1
        b=up(logbounds(B)[1])
        c=up(einbounds(b)[1])
        # integer certificates for rho=2*B^(-1/(A-1))
        u,v=(A-1).as_integer_ratio()
        lo,hi=0,10**8
        while hi-lo>1:
            z=(lo+hi)//2
            if (2*10**8)**u<=z**u*B**v:hi=z
            else:lo=z
        r=F(hi,10**8)
        assert 0<r<F('.971') and (2/r)**u<=B**v
        val=9*2**k+10*expbounds(c,250)[1]*B*r**k/(1-r)+1
        assert val<2**m
        print('A',a,'E x1e8 up',ceil(c*10**8),'xi x1e8 up',hi,'K upper',ceil(val),'bits',m)
    # Exact local G formula using a rational geometric tail.
    cnt=0
    for t in (3,5,7,11,13,23,31,37,41,127):
        G=1+sum(J(t**i)*I(t)**2/phi(t**i)**2 for i in range(1,13))
        G+=I(t)*F(1,t**11*(t-1)**2)
        assert G==1+I(t)*(t+1-I(t))/(t-1)**2
        for i in range(1,13):
            assert sum(J(t**r) for r in range(i+1))==F(t**i)/I(t)
            cnt+=1
    print('local J',cnt,'PASS')

def cuts():
    # Small exact models with exp(H) equal to the integer bound L.
    cnt=Counter()
    for a,g,B,k0,m in rows:
        A=F(a);u,v=A.as_integer_ratio()
        for L in (1201,5001,30001):
            ok=1
            while (ok+1)**u<=L**v:ok+=1
            def allowed(p):return p**g<=L
            for n in range(1,L+1,2):
                f=fac(n);w=1;ell=None
                for p,i in sorted(f.items()):
                    if not allowed(p):break
                    for _ in range(i):
                        if w*p>ok:
                            ell=p;break
                        w*=p
                    if ell:break
                if ell is None:
                    assert sum(not allowed(p) for p in f)<=g-1
                    cnt['complete']+=1
                    continue
                cnt['overflow']+=1
                k=sum(p>=ell for p in f)
                assert w<=ok<w*ell and w*ell**k<=n
                assert ell**(u*(k-1))<L**(u-v)
                cnt['partial power']+=w%ell==0
                cnt['more than one dropped']+=k>1
                for p in f:
                    if p<ell:
                        assert not w%(p*prod(q**i for q,i in f.items() if q<p))
        # Construct a case past the grouped cutoff without allocating exp(H).
        L=3**800
        f=[p for p in range(5,1000,2) if p in fac(p)][:k0+2]
        w=3**(800*v//u);ell=3;k=1+len(f)
        assert w**u<=L**v<(w*ell)**u and w*ell*prod(f)<=L
        assert k>k0 and w*ell**k<=L and ell**(u*(k-1))<L**(u-v)
        cnt['late model']+=1
    print('cuts',sorted(cnt.items()))

def samples():
    from spent import history,primes
    test=(331,463,547,571,691,911,967,1231,1291,1723,1831,2011,2131,2311,2371,2591,2671,2731,3571)
    stat=Counter()
    for i,j in fk.CLASSES:
        laws,alph=history(i,j,stat)
        nu=sum(sum(laws[d][z]*f*f for z,f in vals.items()) for t,vals in alph.items() for d in [prod(q for q in primes if q<t)])
        assert nu<1
        margs={}
        for r in divisors(105):
            mm=Counter()
            for (x,y),w in laws[105].items():mm[x%r,y%r]+=w
            margs[r]=mm
        labels=[]
        for p in test:
            h,g=fk.periods(p);D=lcm(h,g);q=fk.top_prime(p)
            r=D
            while not r%q:r//=q
            assert 105%r==0 and q>7
            xs={pow(3,i+2*a,p):a for a in range(h)}
            for z in sorted({0,1,(3**i+5**j)%p}):
                pts=[]
                for b in range(g):
                    a=xs.get((z-pow(5,j+2*b,p))%p)
                    if a is not None:pts.append((a,b))
                if not pts:continue
                c=F(0)
                for d in divisors(r):
                    u,v=gcd(d,h),gcd(d,g)
                    eta=Counter((a%u,b%v) for a,b in pts)
                    c=max(c,F(sum(t*t for t in eta.values())*u*v,h*h*g*g*d))
                    stat['L2 tests']+=1
                assert d==r
                mu=sum(margs[r][a,b]*F(eta[a%u,b%v]*u*v,h*g) for a,b in margs[r])
                bound=F(isqrt((2**80*c.numerator-1)//c.denominator)+1,2**40)
                assert bound*bound>=c
                labels.append((r,mu/bound,p,z))
                stat['labels']+=1
        for seed in range(20):
            base=F(0);cost=F(0);T=Counter();H=Counter()
            used=set()
            for n,(r,mu,p,z) in enumerate(labels[seed:]+labels[:seed]):
                if p in used:continue
                used.add(p)
                cuts=sorted(fac(r));cap=(seed*7+3*n)%(len(cuts)+1)
                e=prod(cuts[:cap]);w=F(1+(seed+5*n)%7,p)
                b=w*I(r//e);base+=b;cost+=w*mu
                for a in divisors(e):T[a]+=b
                for ell in fac(e):
                    e0=prod(t for t in fac(e) if t<ell)
                    for d in divisors(e0):H[ell,d]+=b*I(e0)
            A=sum(J(d)*t*t for (ell,d),t in H.items())
            U=max(phi(d)*t for d,t in T.items())
            assert base==T[1] and A<=F('.995')*U*U
            assert max(F(0),cost-base)**2<=4*nu*A
            assert cost<=3*U
            stat['positive correction']+=cost>base
            stat['tables']+=1
    print('history',sorted(stat.items()))
if __name__=='__main__':
    square_sum()
    constants()
    cuts()
    samples()
