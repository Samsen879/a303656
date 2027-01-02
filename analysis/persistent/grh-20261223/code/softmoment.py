"""Here: python3 -I -B -S code/softmoment.py | cmp - code/receipts/softmoment.txt"""
from fractions import Fraction as F
from math import ceil,isqrt,gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from envelope import Q,P,up,log2up
from moments import expbounds,logbounds,fk


def calc():
    # theta below the range of (121)
    acc=1
    n=0
    worst=(0,0)
    for p in fk.primes_upto(65536):
        acc*=p
        n+=1
        upper=F(694*acc.bit_length(),1000*p)
        assert upper<1
        worst=max(worst,(upper,p))
    print('theta tests, max x1e6 up, at prime',n,ceil(worst[0]*10**6),worst[1])
    l,h=logbounds(2)
    assert F('.69314718')<l<h<F('.693148')
    assert F('.360674')*l>F(1,4)
    assert F('1.507')*l>F('1.04429')
    assert F('3.2')*l*l>F('1.53')
    assert 16*l>11
    assert expbounds(-F(1,4))[1]<F('.78')
    assert logbounds(F('1.78'))[1]<F('.78')-F('.78')**2/3
    assert expbounds(-F(1,2))[0]>F('.6')
    assert F('.6')/3/(1+F('1.5')/11)>=F('.176')
    assert F('2.8')*121*expbounds(-11)[1]/F('.69')<F('.0083')
    assert (F(1,10)+1/F('.69'))*(F(45,44)+F('.07'))*F('1.29')<F('2.3')
    assert F('2.3')*122*expbounds(-10)[1]<F('.013')
    assert 1+F(27,80)*F('.85')<F('1.29') and F('.85')**4>F(1,2)
    # Directed fixed-point quadrature on [0,10]. Only exp is iterated.
    m=128
    def exp_hi(t):return ceil(Q*expbounds(t,90)[1])
    x=Q
    dx=exp_hi(-F(1,m))
    y=exp_hi(-F(1,4))
    dy=exp_hi(F(45,44*m))
    z=exp_hi(-F(11,4))
    dz=exp_hi(F(1,4*m))
    total=F(0)
    for i in range(1,10*m+1):
        y=up(y*dy,Q)
        z=up(z*dz,Q)
        total+=F(x,Q)*F(11,11*m-i)*F(log2up(Q+y),P)*F('.693148')*(1+F(27*z,80*Q))
        x=up(x*dx,Q)
    assert total<F('1.576')
    assert F('1.576')+F('.0083')+F('.013')+F('1.35')/16-F('.176')<F('1.53')
    print('upper integral x1e9',ceil(total*10**9))


def pow16(k):
    # ceil(2^(k/16))
    n=1<<k
    for _ in range(4):n=isqrt(n-1)+1
    assert (n-1)**16<1<<k<=n**16
    return n


def param(n,k):
    R=F(k,16)
    s=F('.360674')/R
    assert 16<=R<=n and s<=F(1,2)
    e=1+pow16(k)*(F('1.507')+F('3.2')/R)
    y=(1-1/R)/3-5*s/(6*R)-(8+3*n+e/R)/(1<<n)
    t=1-(1+s)/R
    return (y+t/6)/(1+t),y,R,s,t,e


def primes_check():
    from moments import fac,divisors
    def iw(M):
        h=F(1)
        for l in fac(M):
            h*=F(4,3) if l<=31 else F(2)
        return h
    tab={}
    labels=terms=diff=steps=0
    for p in fk.primes_upto(2**20):
        if p<64 or p%4!=3: continue
        M=p//2
        D=M
        for l in fac(M):
            while D%l==0 and pow(9,D//l,p)==pow(25,D//l,p)==1:
                D//=l
        C=M//D
        assert D>1 and D*C==M
        K=iw(D)/(2 if max(fac(D))>31 else 1)
        X=1<<(p.bit_length()-1)
        labels+=1
        for d in divisors(C):
            if d**4>X:continue
            y=M//d
            assert y%D==0 and X<=2*d*y<=2*X
            v=tab.setdefault((X,d),set())
            assert y not in v
            v.add(y)
            assert K<=max(F(18),iw(y)/2)
            if d<C:diff+=1
            if d**6>X and d<C:steps+=1
            terms+=1
    print('actual primes, (p,d), d<C, d<C and d^6>X, groups',
          labels,terms,diff,steps,len(tab))
    assert 0<steps<diff<terms


if __name__=='__main__':
    calc()
    primes_check()
    print('n k b_down_1e9 y_down_1e9 a01_down_1e9 a02_down_1e9')
    for n in (21,22,23,24,25,26,30,40,64,96,140,224,266,512,1024):
        b,y,R,s,t,e=max(param(n,k) for k in range(max(256,16*(n-18)),16*n+1))
        assert (b-y)==t*(F(1,6)-b)
        print(n, int(16*R),*[int(10**9*v) for v in (b,y,y-(2*(1-1/R)+s/R)/100,y-t/50)])
