"""Here: python3 -I -B -S code/allindices.py | cmp - code/receipts/allindices.txt"""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd,lcm,comb,factorial,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from envelope import Q,P,log2up,euler,rows
from softmoment import param
from moments import fk,fac,divisors,logbounds

def H(h,x):
    return sum(comb(h,r)*x**r/factorial(r) for r in range(h+1))

def constants():
    l,u=logbounds(2)
    assert F('.693')<l<u<F('.694')
    assert logbounds(960)[1]<F('.04')*256*l
    assert 2*(1+F(1,1<<256))*(F('.35056')+F(1,1<<257))/l<F('1.014')
    assert 2*(1+F(1,1<<256))*F('2.221')*F('1.54')<7
    assert F('1.014')*F('1.36')*(F(1,256)+F('.694')/4)<F(1,4)
    debit=F(5,255*4096)
    assert debit<F('.000004787072')
    alt=F('.101285807258')-debit
    chi=F('.101267939787')+F('.000065835227')*15/16-debit-F('.000037002502')-F('.000018382353')
    print("debit up, two limits down x1e12",
          ceil(debit*10**12),int(alt*10**12),int(chi*10**12))

def exposure():
    # All odd m up to 2^15, independently sum the local coefficients.
    by={}
    pairs=0
    for m in range(1,1<<15,2):
        fr=fac(m)
        div=divisors(m)
        top={}
        for u in div:
            for v in div:
                if lcm(u,v)==m:
                    b=gcd(u,v)
                    top[b]=top.get(b,0)+1
                    pairs+=1
        assert len(top)==len(div)
        for b,c in top.items():
            assert c==2**len(fac(m//b))
        for h in (2,3,5):
            count=sum((h-1)**len(fac(m//b)) for b in div)
            cf=1
            n=m
            for p in fr:
                a=0
                while n%p==0:a+=1;n//=p
                assert 1+a*(h-1)<=comb(a+h-1,h-1)
                cf*=1+a*(h-1)
            assert n==1 and cf==count
            by[h]=by.get(h,0)+ceil(F(count*10**12,m))
    for h,x in sorted(by.items()):
        val=H(h,15*F('.694')/2)
        assert x<val*10**12
        print('odd m<=32768 h, pairs, mass up, budget down x1e12',h,pairs,x,int(val*10**12))

@lru_cache(None)
def iw(n):
    y=F(1)
    for l in fac(n):y*=F(4,3) if l<=31 else 2
    return y

def labels():
    seen={}
    count=terms=neq=extra=canonical=0
    for p in fk.primes_upto(1<<20):
        if p<=64 or p%4!=3:continue
        M=p//2
        def o(a):
            d=M
            for l in fac(M):
                while d%l==0 and pow(a,d//l,p)==1:d//=l
            return d
        h,g=o(9),o(25)
        D=lcm(h,g)
        a,b,C=M//h,M//g,M//D
        assert gcd(a,b)==C and D>1
        K=iw(D)/(2 if max(fac(D))>31 else 1)
        X=1<<(p.bit_length()-1)
        count+=1
        actual=set()
        for u in divisors(a):
            for v in divisors(b):
                m=lcm(u,v)
                if m*m>X:continue
                terms+=1
                if u!=v:neq+=1
                t=m//gcd(u,v);y=M//m
                assert t*y%D==0 and y%2 and X<=2*m*y<=2*X
                if y%D:extra+=1
                s=seen.setdefault((X,u,v),set())
                assert y not in s
                s.add(y)
                assert K<=iw(t)*max(18,iw(y)/2)
                actual.add((u,v))
        for m in divisors(lcm(a,b)):
            if m*m>X:continue
            u,v=gcd(m,a),gcd(m,b)
            assert (u,v) in actual and lcm(u,v)==m and gcd(u,v)==gcd(C,m)
            canonical+=1
    print('primes, pairs, unequal, D does not divide y, canonical, distinct groups',
          count,terms,neq,extra,canonical,len(seen))

def lg(z):
    return F(log2up(ceil(Q*z)),P)

def table():
    print('J R16 S128 or *, at quarter, width .01, width .01 two primes, mixed, x1e9 down')
    cases=[(256,7,40)]+[(j,R,w) for j,R,w,b in rows if j in (352,512,768,1024,2048,4096,8192,16384,65536,1048576)]
    cases.extend((1<<n,k,None) for n,k in ((23,273),(30,376),(40,528),(64,899),(140,2095),(266,4095)))
    for J,w,u in cases:
        if u is not None:
            R=F(w);s=F(u,128);e=euler(w,u)
            assert 6<=w<=J.bit_length()-1
        else:
            _,_,R,s,_,e=param(J.bit_length()-1,w)
        rho=1-1/R
        def low(l,r,v,d=5):
            x=F('.694')*J/4
            pen=lg(3*4096*J*(J-1)*H(d,x)*(16 if d==2 else 1))
            return rho*min(l+v,F(1,2)-r)-s*(1-l)/R-(3*rho+pen+e/R)/J
        numbers=low(F(1,4),F(1,4),0),low(F('.24'),F('.26'),0),low(F('.24'),F('.26'),0,2),low(F('.195'),F('.205'),F('.1'))
        print(J if u is not None else '2^'+str(J.bit_length()-1),int(16*R),u or '*',*(a*10**9//1 for a in numbers))

if __name__=='__main__':
    constants()
    exposure()
    labels()
    table()
