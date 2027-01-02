"""Here: python3 -I -B -S code/highapply.py"""
from fractions import Fraction as F
from collections import Counter
from math import ceil,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from marginal import fac,phi,fk

def best(L,gap):
    a=(L+1).bit_length()
    r0=(5*(L-24-a))//16
    vals=[]
    for R in range(2,r0+1):
        k=16*R+(L+2)*2**ceil(F(16*R,5))
        if R*20+67<=L:
            e={2:41,3:129,4:500,5:2171}.get(R,8*R*4**R+2**(2+ceil(F(11*(R+1),5))))
            k=min(k,8*R+e)
        v=F(gap+k+R+110+2*a,R-1)
        vals.append((v,R))
    v,r=min(vals)
    return r,ceil(v)

def budgets():
    for L in (262,512,2048):
        print('L',L,'gap: (R, ceil log2)',[(g,best(L,g)) for g in (0,100,1000,10000,10**6,10**9)])
    for L in range(262,20001):
        a=(L+1).bit_length()
        assert a*262<=9*L
        r0=5*(L-24-a)//16
        assert r0>=71 and 19*(r0-1)>=5*L
        loss=(L+2)*2**ceil(F(16*r0,5))+17*r0+110+2*a
        assert loss*2**23<2**L
        assert (F('.000836')+F(1,2**23))*L<F('.00318')*(r0-1)
    assert F(1,4)*F('.00084')+F(5,8)*F('.001')+F(1,8*2**262)<F('.000836')
    assert (F('.000836')+F(1,2**23))/70<F('.00001195')
    for q in range(48,4000):
        r=q//4
        assert 20*r+67<2**q and r>5
        assert 5*(r-1)>=q+1
        assert 9*r+8*r*4**r+2**(2+ceil(F(11*(r+1),5)))+110+2*(q+2)<2**(q-1)
    print('19739 window exponents, 3952 iterated logs PASS')
def supports():
    c=Counter()
    for e in (3,4,5):
        for ns in range(1,13):
            pr=fk.primes_upto(43)[1:ns+1]
            N=prod(p**(1+((p+ns)%e)) for p in pr)
            small=[p for p in pr if p**4<=N]
            b=prod(small[:5*len(small)//16])
            assert b**16<=N**5 and all(p**4<=N for p in fac(b))
            assert 5*len(pr)<=5*3+16*(len(fac(b))+1)
            c['greedy']+=1
    for a,b in [(3,5),(3,7),(5,7),(5,11)]:
        for s in range(1,2500,2):
            if s%a==0 and s%b==0:continue
            for m,uv in [(a,a*a),(a*b,a*b),(a,a)]:
                N=s;M=m*s
                for d in range(1,25,2):
                    if N%d==0:
                        assert M%(m*d)==0 and phi(m*d)>=phi(m)*phi(d)
                        c['mt']+=1
    print('projection tests',sorted(c.items()))
if __name__=='__main__':
    budgets();supports()
