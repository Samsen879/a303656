"""Here: python3 -I -B -S code/bandprice.py after bash code/capacity.sh"""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from math import floor,isqrt,ceil
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from capacity import pow2_hi,read
from discount import rows
from complement import S,loglo,loghi,ehi,up,down,sqrt_hi,fk
from early import ex

def test_global():
    assert F(59,100)+F('0.0001')+F('6.4')/120<F('.645')
    assert 6*loglo(2)>loghi(60)
    assert F(9,2)*(F(3,4)+loghi(60)/177)<4
    assert (1-F(26,276))*177>=160
    assert F('.84')**4<F(1,2)
    assert F('.437')>=ehi(F('-.83'))
    for i,x in enumerate((F('.74'),F('.4'))):
        assert F('.68')/(i+1)+(F('1.36')*(1+loghi(128)/2)+F(8,3))/128<x
    for r,sig,cap in ((2,F('.015'),F('7.9')),(5,F('.065'),36)):
        u=2**r-1
        z=u*loghi(1+1/(2*sig))
        for l in fk.primes_upto(1000)[1:]:
            # bracket l^(-1-sig) by adjacent 14-place rationals
            lo=0;hi=S;d=sig.denominator;h=l**(d+sig.numerator)
            while hi-lo>1:
                m=(lo+hi)//2
                if m**d*h<S**d:lo=m
                else:hi=m
            a=F(4,3) if l<=31 else 2
            z+=u*loghi(1-F(lo,S))+loghi(1+(a**r-1)*F(hi,S))
        print('odd Euler log',r,float(z))
        assert z<cap

@lru_cache(None)
def geo(a):
    assert a>0
    b=ehi(-a*loglo(2))
    assert b<1
    return up(1/(1-b))

def small(T,j,y,div,i,H=2048):
    first=j-1-y
    assert 1<div and first>=0 and H<=len(T)
    cap=F(2**y+1,2)**2 if i==0 else F(2**y)
    # Concavity in log D, including saturation at H.
    prev=0;fee=0
    for n in range(first,H):
        t=(2-i)*min(F(n+1-first,div-1),F(H-j,div))
        a=pow2_hi(t.numerator,t.denominator)
        assert a>=prev
        fee+=(a-prev)*T[n]
        prev=a
    return cap*fee

def rate(v,eta):
    h=((F(1,2)-eta)*v-loghi(60*v))/(3-eta)
    r=(F(1,2)-eta-F(1,v))/(3-eta)
    assert r>0
    return h,r

def medium(v,y,div,i):
    t=1+i;f=F(0);last=-F(4,3)**10/v
    s0=geo(F(t,div))/2**(y*t)
    s=s0
    for a,_,_,b in rows:
        assert F(b,100)>last
        f+=(F(b,100)-last)*s
        last=F(b,100)
        h,r=rate(v,F(a,100))
        s=min(s0,up(ex(-h*t)*geo(t*r)))
    return F('.645')*(1 if i==0 else F('.571'))*(F('.74') if i==0 else F('.4'))*f

def high(v,i,beta):
    if i==0:
        R=5;sig=F('.065');m=36;z=1
    else:
        R=2;sig=F('.015');m=F('7.9');z=F('.571')
    t=F(1,R);u=1-t
    def segment(eta,th,L):
        w=(1-th)/(R-th)
        a=1+i-(2-sig)*w
        h,r=rate(v,eta)
        assert a>0 and h>0 and a*r>sig*w
        x=w*(m+sig*v)-a*h+(1-w)*loghi(up(L/v))
        return 2*z*ex(x)*F('1.36')*(1+1/(2*a))*geo(a*r-sig*w)
    f=F('.645')*9*sqrt_hi(sqrt_hi(F('.437')*F('.18')*v))
    mid=segment(F('.24'),F(1,4),f)
    main=segment(F('.18'),F(0),F('.726'))
    d=2-i-(1+sig)*t
    p=u/2-sig*t-d*beta
    assert d>0 and p>0
    fac=1 if d>=1 else max(1,1/(2*d))
    err=2*z*fac*ex(m*t+u*loghi(4)-p*v)*geo(p)
    return mid,main,err

def fees(B,i,j,y,div,beta):
    v=floor(j*loglo(2))
    assert v==floor(j*loghi(2)) and v>=177 and y>=7 and F(0)<beta<=F(1,4)
    a=small(B,j,y,div,i)
    b=medium(v,y,div,i)
    c,d,e=high(v,i,beta)
    return a,b,c,d,e

def value(a,b,c,d,e):return sqrt_hi(a)+sqrt_hi(b+c+d+e)

# i=0 zero targets, i=1 nonzero with L<=1/20
table=[
(0,480,13,48,180),(0,512,13,40,180),(0,550,14,48,180),(0,580,15,48,180),
(0,600,15,48,180),(0,640,16,48,180),(0,680,17,48,180),(0,720,18,48,180),
(0,760,19,48,180),(0,800,19,48,180),(0,900,21,48,180),(0,960,23,56,180),
(1,256,7,32,250),(1,280,8,32,250),(1,300,8,32,250),(1,320,9,32,250),
(1,360,10,32,250),(1,400,11,32,250),(1,460,12,32,250),(1,520,13,32,250),
(1,600,15,32,250)]
caps=(146893,110493,79480,61834,53758,39084,28722,21351,16079,12054,5690,3684,
      71725,44955,29623,20687,9976,4991,1778,665,187)

def quick():
    from collections import defaultdict
    from moments import fac,divisors
    from math import prod,lcm
    def I(n):return prod(F(4,3) if l<=31 else F(2) for l in fac(n))
    K=10**16
    def root(a):return isqrt(isqrt(int(a*K**4)))
    def f(n):return F(root(I(n)),K)
    counts=defaultdict(list)
    for p in fk.inert_primes(11,2**17):
        D=lcm(*fk.periods(p));C=p//2//D
        counts[p.bit_length(),C].append(D)
    U=set(n for cells in counts.values() for n in cells)
    for n in U:
        d=prod(fac(n).keys())
        tot=sum(prod(f(p)-1 for p in fac(a)) for a in divisors(d) if a**50<=n**9)
        assert 9*tot>=f(n)+F(1,K)
    for _,cells in counts.items():
        for R in (2,5):
            A=sum(F(I(n)) for n in cells)
            x=sum(f(n)+F(1,K) for n in cells)
            z=sum(I(n)**R for n in cells)
            assert A**(4*R-1)<=x**(4*R-4)*z**3
    print("fractional samples",len(U),"periods",len(counts),"price groups")
if __name__=='__main__':
    test_global();quick()
    T=read()
    assert len(table)==len(caps)
    for (i,j,y,div,k),limit in zip(table,caps):
        f=fees(T,i,j,y,div,F(k,1000))
        assert value(*f)<F(limit,10**6)
        print(i,j,y,div,k,*("%.5g"%float(sqrt_hi(v)) for v in f),"N",float(value(*f)),flush=True)
