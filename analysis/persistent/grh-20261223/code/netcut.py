"""Here: python3 -I -B -S code/netcut.py | cmp - code/receipts/netcut.txt"""
from fractions import Fraction as F
from math import prod,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import expbounds,logbounds,fk,fac

def proto():
    low=logbounds(2)[0]
    assert 512*low>350 and low>F('.69')
    # At w=350, e^-14 < 2^-20 and e^-182 < 2^-250.
    assert logbounds(2)[1]*20<14
    assert 350**2*(F(1,2**20)+F(85**2,2**250))<1
    assert F(4)/F('.24')**2+1<75
    a=F(2880000,2**22)/low+F(75,64)
    assert a<F(5,2)
    local=F(1)
    for l in range(3,256,2):
        if not fk.is_prime(l):continue
        h=l.bit_length()
        I=F(4,3) if l<=31 else F(2)
        z=F(1,l*h)
        u0=1+I*z/(1-z)
        local*=u0
        v=1/(1-z)
        for i in range(1,33):
            v+=h**i
            assert (v*I*F(l,l-1)/u0)**2<l**(3*i)
    mass=F(63,64*33)+F(1,128)
    assert local<F('1.88')
    assert expbounds(F('.6'))[1]<F('1.83')
    assert local*F('1.83')/mass<100
    assert F(96,19)**2<27 and (F(5,2)*3)**2<125
    assert F(5,30**2)*F('.69')**2*2**60>2**51
    print('up x1e12 combined, local, zero product divided by mass',
          *(ceil(x*10**12)for x in (a,local,local*F('1.83')/mass)))
    print('quarter power factor in (2932), lower in 1/1000')
    for b in (30,32,36,40,48,64):
        c=b.bit_length()-1
        pi=F(16,3*b*(b-1))+F(1,b*c*(c+1))
        rhs=F(1000**4,2**50)*(low*2**b)**2*pi
        l,r=0,1
        while r**4<=rhs:r*=2
        while l+1<r:
            t=(l+r)//2
            if t**4<=rhs:l=t
            else:r=t
        assert l**4<=rhs<r**4
        print(b,l)

def small():
    # Exact p, D and C. Count the candidate list without a split test.
    rec={};M=400000
    many=0
    for p in fk.inert_primes(5,M):
        h,g=fk.periods(p)
        from math import gcd
        D=h*g//gcd(h,g);C=(p-1)//(2*D)
        assert p==2*C*D+1 and C%2==1
        if C<2:continue
        typ=int(min(fac(C))**4>C)
        q=fk.top_prime(p)
        assert q==max(fac(D))
        r=D//q**fac(D)[q];key=(D,q,r,typ)
        rec.setdefault(key,set()).add(C)
    fake=raw=points=0
    for (D,q,r,t),cs in rec.items():
        many+=len(cs)>1
        H=max(cs)
        slots={C for C in range(1,H+1,2)if fk.is_prime(2*D*C+1)
               and (not t or C>1 and min(fac(C))**4>C)}
        assert cs<=slots
        fake+=len(slots-cs);raw+=len(slots);points+=len(cs)
        # Removal of constants in (2929) leaves this monotone majorant.
        for C in cs:assert 2*D*C**4<H**3*(2*D*C+1)
    assert fake+points==raw and many
    print('rows, repeated, actual positions, candidates',len(rec),many,points,raw)

if __name__=='__main__':proto();small()
