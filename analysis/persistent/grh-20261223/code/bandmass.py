"""Here: python3 -I -B -S code/bandmass.py | cmp - code/receipts/bandmass.txt"""
from fractions import Fraction as F
from itertools import product
from math import ceil,gcd,isqrt
from functools import lru_cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,fac,divisors,logbounds,expbounds

def constants():
    a=F('.445');V=F(256)
    assert logbounds(4)[1]<F('1.4') and logbounds(60)[1]<F('4.1')
    assert F(7,8)<2*a
    assert expbounds(8)[0]>100 and 256*a>8
    low=2*(1-F(4,7)*(1+F('1.4')/V))
    assert low>F('.85')
    upper=2*a+(F('4.1')+3+(2+8/F('.99'))/(F('1.75')*V))/V
    assert upper<F('.93') and upper<low*F('1.1')
    assert F('2.2')*2/a<10
    assert F('.99')*(1-F(4,3000))>F('.98')
    assert (F('3.5')+20/V)/F('.98')<4
    print('slope lower, total per V upper, each axis x1e6 up',
          low,upper,ceil(upper/low*10**6))

@lru_cache(None)
def sub(y):
    return logbounds(F(y,256),8)[0],logbounds(F(y+1,256),8)[1]

l2,h2=logbounds(2,10)
def logs(n):
    b=n.bit_length()-1
    a,c=sub((n<<8)>>b)
    return a+b*l2,c+b*h2

def tables():
    groups=[(n,u,v) for n in (3,4,5,7,8,9,12,15,20,21,24,27,35,45,60,105)
           for u,v in product((x for x in divisors(n) if x%2),repeat=2)]
    rows=seen=traces=tests=0
    ratios=[]
    limit=ceil(expbounds(12)[1])
    pp=fk.primes_upto(limit)
    data=[]
    scale=10**10
    for p in pp:
        if p<=5: continue
        def order(a):
            e=p-1
            for l in fac(e):
                while e%l==0 and pow(a,e//l,p)==1:e//=l
            return e
        h,g=order(9),order(25)
        if p%4==3:
            assert (h,g)==fk.periods(p)
            tests+=1
        lp=logs(p)[1]
        k=p
        while k<=limit:
            lk=logs(k)[0]
            rr=isqrt((scale*scale)*k)
            w=[ceil(2*lp*scale*scale*max(0,1-lk/H)/rr) for H in (8,10,12)]
            data.append((p,k-1,(k-1)//h,(k-1)//g,w))
            k*=p
    for n,u,v in groups:
        d=u*v*sum(gcd(n,t)==1 for t in range(1,n+1))
        v0=[0]*3
        for p,a,b,c,w in data:
            if a%n or b%u or c%v: continue
            assert gcd(30*n,p)==1
            seen+=1
            if a+1>p:traces+=1
            for i,x in enumerate(w):v0[i]+=x
        for H,total in zip((8,10,12),v0):
            # cosh(H/2)-1 lower by its even Taylor terms
            x=F(H,2)
            co=0;t=F(1)
            for i in range(1,20):
                t*=x*x/(2*i*(2*i-1));co+=t
            low=logs(15*d)[0]+3+F(2,H)+16*co/(H*d)
            assert total<scale*low
            ratios.append((ceil(total*10**6/(scale*low)),n,u,v,H))
            rows+=1
    print('tested inert orders, domain triples, powers with multiplicity, higher, inequalities',
          tests,len(groups),seen,traces,rows)
    print('maximum rounded ratio x1e6 and row',*max(ratios))

if __name__=='__main__':
    constants()
    tables()
