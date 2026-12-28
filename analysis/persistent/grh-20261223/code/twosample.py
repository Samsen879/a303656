"""Here: python3 -I -B -S code/twosample.py | cmp - code/receipts/twosample.txt"""
from fractions import Fraction as F
from math import gcd,lcm,prod
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from earlycaps import I,J,fk,divisors,root
from moments import fac
def H(r):
    return prod((I(t)**2+i*I(t) for t,i in fac(r).items()),start=F(1))
def common(D,stats):
    rows=[(1,F(1))]
    R=1
    for t in fac(D):
        if t>31:R*=t
        rows+=[(t*d,w*(I(t)-1)) for d,w in rows]
    assert sum(w for _,w in rows)==I(D)
    for y in (1,7,64,1024,4096,65536):
        if R<=y*y:
            assert I(D)**3<=25**3*y
            stats['rad-small']+=1
        else:
            assert 2*sum(w for d,w in rows if d>y)>=I(D)
            stats['complement']+=1
def smooth(j,n,y,stats):
    L=(j-1).bit_length()
    v=prod(t**a for t,a in fac(n).items()if t**L<=1<<j)
    z=[a for a in divisors(n) if a>y and a**L<=y**L*(1<<j) and v%a==0]
    assert bool(z)==(v>y)
    if z:
        stats['cross']+=1
        stats['power']+=any(any(i>1 for i in fac(a).values()) for a in z)
    else:
        stats['small']+=1
        assert I(n)**5<=F('2.142')**5*j**5*y
        assert H(n)**3<=(6*j**3*(1<<17))**3*y
def certificate(j,C,pr,stats):
    # Either find a summand at least K B, or check every claimed factor in k_1.
    # Compare sixth powers at all cutoffs.
    X=1<<j;k=prod(pr);P=C*C*k
    assert C**6<=X and C*k<X and P**2*20000>X
    B=max(F(1),prod((I(t) if t<10**6 else F(2) for t in set(pr)),start=F(1))/(1<<152))
    K6=X*C*C
    assert B**40<=X**3
    big=K6*B**6;small=K6/B**12
    def hit(z):
        assert k%z==0
        return min((C*C*z)**6,F(X**3,(C*z)**6))>=big
    if B>1:stats['inflated']+=1
    z=1
    if hit(z):
        stats['common']+=1;return
    for l in sorted(pr):
        z*=l
        if hit(z):
            stats['partial']+=1;return
        if min(l**6,F(X**3,l**6))>=big:
            stats['axis']+=1;return
    assert C**12<small
    v=prod(l for l in pr if l**6<=small)
    assert (v*C**2)**6<big
    large=[l for l in pr if l**6>small]
    assert 1<=len(large)<=3 and all(l**6*big>X**3 and l**200>X**51 for l in large)
    stats['large']+=1
def generated():
    # Exact order certificate. Each prime over q is 1 mod 2^n.
    n=540
    for t in range(1,5000,2):
        q=(t<<n)+1
        if pow(3,(q-1)//2,q)==q-1:break
    else:assert False
    assert (1<<n)**2>q
    print('q=t*2^n+1; base 3',t,n)
    s=Counter()
    ps=fk.primes_upto(5000)[11:]
    for j in (1024,1030,1040,1050,1060,1070):
        for a in range(0,30,3):
            certificate(j,3**a,[q],s)
            certificate(j,3**a,[3]*115+[q],s)
    for r in (153,155,161,175,198,222,240):
        v=ps[:r]
        for j in range(prod(v).bit_length()+160,2*prod(v).bit_length(),67):
            for c in (1,3,3**20,3**60):
                certificate(j,c,v,s)
    print('generated',*sorted(s.items()))
    assert all(s[k] for k in ('large','inflated','partial'))
def actual():
    s=Counter()
    for p in fk.inert_primes(10000001,10500000):
        s['primes']+=1
        h,g=fk.periods(p);M=p//2
        A=M//h;B=M//g;C=gcd(A,B);P=A*B
        k=P//C**2;n=gcd(h,g);D=lcm(h,g)
        assert n*k==D and D*C==M and lcm(A,B)*n==M and D*n==h*g
        if C**6>1<<23:
            common(D,s);s['first']+=1
        if P**2*20000<=1<<23:continue
        s['second']+=1
        if C**6<=1<<23:certificate(23,C,[t for t,i in fac(k).items() for _ in range(i)],s)
        for y in (1,5,43,128,3001):smooth(23,n,y,s)
        q=max(fac(D));r=D
        while r%q==0:r//=q
        assert I(r)**2*sum(J(d)/d for d in divisors(r))<=H(D)<=H(k)*H(n)
        assert len(divisors(n))**8*I(D)**8*P<=(1<<168)*M*M
    print('fibrekit',*sorted(s.items()))
    assert s['primes']==15546 and all(s[k]for k in ('cross','small','power','large','rad-small','complement'))
if __name__=='__main__':
    generated();actual()
