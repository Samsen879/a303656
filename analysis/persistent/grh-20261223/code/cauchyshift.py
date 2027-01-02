"""Here: python3 -I -B -S code/cauchyshift.py | cmp - code/receipts/cauchyshift.txt"""
import sys
from pathlib import Path
from fractions import Fraction as F
from math import lcm,isqrt
from collections import Counter
from random import Random
sys.path.insert(0,str(Path(__file__).resolve().parent))
from linearspectrum import fk,fac,phi,diff

def bounds():
    b=1024; Y=2**b; L=isqrt(Y)//(2**10*b*b)
    assert L**3>Y and L**2*2<Y
    assert 4**4*2**4<L and 2*(8*b*b)**2<L
    assert 40*isqrt(Y)*b*b*16*L<=Y
    assert 2*512*b*b<L
    assert 2**18*b**4<2**(b//4)
    assert 112*512*b*b<2**(b//10)
    assert (2**18*b**4)**10<Y
    assert 2**29*b**6<isqrt(Y)
    assert (1+F(1,b))**60<2
    assert 27*7<(b-1)*F(69,100)
    # e^(.30+2/log M) <= e^(.31) < 1/(1-.31) < 1.5
    assert F(30,100)+F(200,69*(b-3))<F(31,100)
    assert 2*F(100,69)<3
    b=42; Y=1<<b
    assert (1+F(1,b))**8<2
    assert (1<<23)*b**8<Y*Y
    assert 2*5*(1<<18)*b*b*(2*b+1)+1<Y
    assert 20<Y**12 and 5*Y**3+1<Y**3*isqrt(Y)
    e=F(1,Y**15);R=Y**9
    assert (1+2*Y**2*(2*Y+e))*e*2< F(1,Y**11)
    assert R*(1+2*Y**2*(2*Y+2*e+3*Y**4*R))<Y**25
    print("constant inequalities PASS")

def census():
    N=1<<18; allp=roots=kept=0
    qrow=Counter();drow=Counter()
    for p in fk.primes_upto(N):
        if p<=N//2 or p%4!=3:continue
        m=p//2
        h,g=fk.periods(p);D=lcm(h,g)
        assert m%D==0
        coef=sum(F(a*b*u*v,m*m) for u,a in diff(h) for v,b in diff(g))
        assert coef==F(phi(h)*phi(g),m*m)
        allp+=1
        bad=False
        for t,e in fac(m).items():
            k=t
            while 4*k<=3*p:k*=t
            if 3*k>=4*p:continue
            w=m//t**e
            if (k-1)%w:continue
            assert k>t and abs(k-p)>=w
            bad=True
        if bad:roots+=1;continue
        if D**5<=N**3: continue
        q=max(fac(D))
        qrow[q]+=1;drow[D]+=1;kept+=1
    pairs=sum(x*x for x in qrow.values())-sum(x*x for x in drow.values())
    assert kept**2<=len(qrow)*sum(x*x for x in qrow.values())
    assert max(drow.values())**5<=N**2 and pairs>0
    print("real rows roots kept howmany-q howmany-D ordered-distinct-D",allp,roots,kept,len(qrow),len(drow),pairs)

def rational():
    rng=Random(303656)
    # cos(2*pi*j/n), multiplied by 2. Distinct coordinates can coincide.
    T=((2,), (2,-2), (2,-1,-1), (2,0,-2,0), (2,1,-1,-2,-1,1))
    total=cases=0
    for n in range(2,17):
        for u in (1,2,8,15):
            R=(u+1)*16
            weights=[rng.randrange(1,7) for _ in T]
            A=[sum(w*c[j%len(c)] for w,c in zip(weights,T)) for j in range(R)]
            assert max(A[1:])==A[0] and A.index(A[0],1)==12
            est=[];truth=[]
            for i in range(n):
                true=rng.randrange(2)
                z=[rng.randint(-w,w) for w in weights]
                f=[sum(w*c[j%len(c)] for w,c in zip(z,T)) for j in range(R)]
                assert all(abs(f[0]-v)<=A[0]-a for v,a in zip(f,A))
                # At most 8 nonzero Fourier frequencies (1+1+2+2+2).
                assert (f[0]**2+2*sum(v*v for v in f[1:]))*8>=R*f[0]**2
                truth.append(true);est.append([true+f[0]-v for v in f])
                total+=1
            # Same maximization rule for different price functions.
            def price1(v):return sum((i+1)*a for i,a in enumerate(v))+sum(v)**2-sum(a*a for a in v)
            def price2(v):return sum((i+1)*a*a for i,a in enumerate(v))+sum(v)**2
            for price in (price1,price2):
                penalty=2**30

                assert max(price(v)+penalty*A[j] for j,v in enumerate(zip(*est)) if j)-penalty*max(A[1:])==price(truth)
                cases+=1
    print("rational signals prices",total,cases)
if __name__=="__main__":
    bounds();census();rational();print("PASS")
