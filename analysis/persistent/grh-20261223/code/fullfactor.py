"""Here: python3 -I -B -S code/fullfactor.py | cmp - code/receipts/fullfactor.txt"""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
from math import gcd,prod,isqrt
from bisect import bisect_right
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from primeindex import fk,phi,fac

def constants():
    # a=log L. Coarse log comparisons are enough.
    a=2**2999
    assert 6*3006<a//10 and a>10**10
    assert 10**7*a<a*a//2 and 8*a+20<a*a//10
    assert F(4,1)/F('.49')*F(101,100)<12
    assert 2*F('8.05')/F('.9')**2<21
    assert F(99-51-1-1,100)==F('.46')
    assert F(46-6,100)==F('.4')
    assert 2*12*5==120 and F(120*2,49)/10**5<F('.01')
    assert F(3,4)<=F(1,3)+F(4,9)
    for r in (3,5,7,11,13,17,19):
        assert F(r,(r-1)**2)<=F(1,r)+F(4,r*r)
    for d in (1,3,5,15):
        assert sum(x%15==y%15 and x%d==0 for x in range(15) for y in range(15))==15//d
    print('constants and low projection PASS')

def sample(j,K,w=11):
    X=1<<j
    # Upper list bound follows from M < X. Test only powers in the window.
    Ls=fk.primes_upto(X//K)
    supply=defaultdict(list)
    total=raw=keepers=ia=0
    forbidden=prod(r for r in fk.primes_upto(w) if K%r and r!=2)
    for R in range(K,isqrt(X)+1,2*K):
        if gcd(R,forbidden)!=1:continue
        a=bisect_right(Ls,max(isqrt(X),X//(2*R)))
        b=bisect_right(Ls,(X-1)//R)
        for l in Ls[a:b]:
            p=2*R*l+1
            assert X<p<2*X and p%4==3 and l*l>X
            total+=1
            if not fk.is_prime(p):continue
            raw+=1
            M=R*l
            low=pow(9,M//15,p)==pow(25,M//15,p)
            # Check in the original group, independently of the squared bases.
            assert low==(pow(3,(p-1)//15,p)==pow(5,(p-1)//15,p))
            if not low:continue
            ia+=1
            both=fk.periods(p)==(M,M)
            assert both==all(pow(z,M//q,p)!=1 for q in set(fac(R))|{l} for z in (9,25))
            if not both:continue
            keepers+=1
            if max(fac(R))>max(w,max(fac(K))):supply[R].append(l)
    used=set();taken=[];support=set();tops=set()
    for R in sorted(supply,key=lambda n:(-len(supply[n]),n)):
        q=max(fac(R))
        if q in support or any(R%a==0 for a in tops):continue
        free=sorted(set(supply[R])-used)
        if not free:continue
        take=min(R,len(free),4)
        used.update(free[:take]);taken.append((R,q,len(supply[R]),take))
        support.update(fac(R));tops.add(q)
    assert len(taken)==len(tops) and sum(z for a,b,c,z in taken)==len(used)
    assert all(R%q!=0 for R,Q,*_ in taken for q in tops if Q!=q)
    print(j,K,total,raw,ia,keepers,len(supply),len(taken),len(used),taken[:3])
    return keepers,len(taken)
if __name__=='__main__':
    constants()
    print('j K candidates primes low full R selected distinct-l first-three')
    rows=[sample(j,K) for j,K in ((20,15),(22,15),(24,15),(26,15),(26,195),(26,225))]
    assert sum(b for a,b in rows)>20 and sum(a for a,b in rows)>2000
    print('PASS')
