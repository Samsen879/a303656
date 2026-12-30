"""Here: python3 -I -B -S code/netmiddle.py | cmp - code/receipts/netmiddle.txt"""
from fractions import Fraction as F
from math import ceil
from collections import defaultdict
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import expbounds,logbounds,fk,fac,divisors

def verify():
    low,up=logbounds(2)
    assert expbounds(F(1,2))[1]*(up+F(1,512))<F('1.15')
    assert (1-F(1,2**128))**-3<F('1.00001')
    extra=F(90,2**36)*(F('1.15')+F('1.00001')*F('1.556693'))*(F(1,12)+F('.8079'))
    total=F('.000054395656079626')+extra
    assert total<F('.0000544')
    print('additional, total up x1e18',ceil(10**18*extra),ceil(10**18*total))
    assert F(3,2)*4**6<F('4.3')**6
    assert 75*3*F('4.3')*36<2**16
    assert 75*20*F('4.3')*36<2**18
    assert (1-F(1,2**85))**-3<F('1.01')
    assert 3*680*up/2**340+F('1.01')*(8+680*up/2**510)<10
    assert (1+4*F('.694'))**2<16
    factor=F(3,8)/low+F(1,2)
    assert factor<F('1.044')<F(5,4)
    print('combined multiplier up x1e12',ceil(factor*10**12))
    assert F(5,42**2)*(F('.69')*2**42)**2>2**73
    assert F(5,29**2)*(F('.69')*2**29)**3>2**75
    for b in (29,32,42,48,64,128):
        c=b.bit_length()-1
        pi=F(16,3*b*(b-1))+F(1,b*c*(c+1))
        terms=[]
        for a,e in ((2,72),(3,74)):
            rhs=F(1000**3,2**e)*pi*(low*2**b)**a
            l,r=0,1
            while r**3<=rhs:r*=2
            while l+1<r:
                t=(l+r)//2
                if t**3<=rhs:l=t
                else:r=t
            assert l**3<=rhs<r**3
            terms.append(l)
        print('b, factors down x1000',b,*terms)

def rough(n):
    return n>1 and min(fac(n))**4>n

def sample():
    stats=[0]*5
    tab=defaultdict(list)
    for p in fk.inert_primes(5,300000):
        M=(p-1)//2
        for C in divisors(M):
            if C**3<p:continue
            D=M//C
            stats[0]+=1
            for d in divisors(C):
                if d**9<p or not p<=64*d**6 or not d**6<=64*p:continue
                k=C//d
                assert d**6<=64*3*D*C and k**6*2*D<=64*C**5
                stats[1]+=1
                if not rough(d):continue
                stats[2]+=1
                tab[D,1].append((p,C,d,k))
                if not rough(k):continue
                stats[3]+=1
                tab[D,2].append((p,C,d,k))
    for (D,t),rows in tab.items():
        H=max(r[1]for r in rows)
        if len(rows)>len({r[1]for r in rows}):stats[4]+=1
        for p,C,d,k in rows:
            assert p==2*d*k*D+1 and d*k==C and rough(d)
            assert k**6*2*D<=64*H**5 and d**6<=64*3*D*H
            assert t==1 or rough(k)
            assert C**3*(2*D*H+1)<=H**3*p
    print('candidate C, incidences B C D, groups with several d',*stats)
    assert all(stats)

if __name__=='__main__':verify();sample()
