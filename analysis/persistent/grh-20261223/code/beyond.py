"""Here: python3 -I -B -S code/beyond.py | cmp - code/receipts/beyond.txt"""
from fractions import Fraction as F
from math import ceil,prod
from collections import defaultdict
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from earlycaps import fk
from threecolors import powup,loglo,ehi
def price():
    # l=lg j, N=sqrt(j l), l>=18; N/l>120; N/j<1/120
    k=18;j=1<<k
    assert j>=k*120**2 and loglo(2)>1/k
    assert F(5,8*120)<F('.01')-F(1,j)
    assert F(1,4)-F(1,12*120)>F('.24')
    assert 1-F(27,100)-F(5,8*120)-F(1,j)>F('.72')
    assert 3*F(27,100)<1 and 3*F('.24')+F('.36')>1+F(k,j)
    assert F(2,5*120)<F(1,4)
    # D
    cd=4*F('1.296')*F('.455')**8
    assert cd<F('.01') and F('2.11')*(F(1,2)+F(1,2**42))<F('1.1')
    assert F('1.1')**2*cd<1
    # Rankin sigma = 2l/(5N)
    assert F(2,5)*F(5,8)==F(1,4)
    assert loglo(2)*F(5*120*k-8,8)>powup(j,F(1,4))
    assert ehi(4)<64 and 2/loglo(2)<3
    assert F(3,10)*2+3<4
    assert F(1,2)**4*3**3>=1 # p^(-3/4)<=1/2
    assert powup(j,F(1,4))<=F(11,1000)*(120*k)
    # Projection
    cr=F('.65')*F('.455')**2/2
    assert cr<F('.07')
    # 4 sum_q 1/(q-1)^2 <=8/R, 4 sum_q q/(q-1)^2 <=16j
    assert 9*cr**2*8*F('.455')**4<1 and 24*16*cr**2*F('.455')**4<1
    print('low, row, high-square coefficients x1e12',
          *(ceil(10**12*x)for x in (cd,cr,24*16*cr**2*F('.455')**4)))
    # After multiplying by Z all six envelopes <= 1/(64 j^2).
    # Bits saved after dividing by j^(-2), conservative affine lower estimates at l>=18.
    n=F(120)*k
    gainD=(3*F(1,12)-F(1,8))/3
    gainS=F('.72')*F(2,5)-F(1,12)-F(1,8)
    gainT=F(5,16)-F(1,12)-F(1,8)
    # NOTE j^(1/4)/N<= .011, with log2 E<= 2l+6+3j^(1/4)
    s=[n*gainD-(F(7,3)+2)*k,
       n*(gainS-3*F(11,1000))-4*k-6,
       n*gainT-6*k-1,
       n*(F(120,50)-F(1,8))-F(7,3)*k,
       n*(120*(F(229,840)-F(1,4))-F(1,8))-19-2*k]
    print('safe bits in excess of j^(-2)',*s)
    assert min(s)>6
    assert 275000<2**19 and 6*F('10.01')<64
    b=F('.09')+F('.0034')+F(1,j-1)
    assert b<F('.09389')
    print('budget before four projection groups x1e15',ceil(10**15*b))
def model():
    # check base j=2^18; j/lg j then increases. 3l+24j<32j.
    l=18;j=1<<l
    assert 1+127*l<j*F('.04')
    assert 5+l<(F('.08')-F(1,16))*j
    assert (1+F(1,j))**16<2 and F(24,23)**16<2
    assert F(165,100)/loglo(2)<3 and loglo(2)*j>177
    assert 1+loglo(2)*j<j and j*F('.694')+1<j
    assert F(27,100)*3+F(1,5)>1+F(l,j)
    assert F(27,100)+F(1,5)+F(2,j)<F(31,32)
    assert (1<<20)>2*300001 and F(20,j)<F('.73') and (F(1,1<<16384))*24 <F(1,10**11)
    assert F('0.000252329')+F(21039939,10**15)+F(1,10**11)<F('.000252351')
    print('model allowance = 24*2^(-16384); full failure <252351e-9')
def bins():
    tested=0;ratios=[F(),F()]
    for j in range(4,14):
        X=1<<j
        for m in range(1,X//3+1,2):
            ww=[w for w in range(3,X//m+1,2) if X<=2*w*m<2*X]
            for R in (2,4,8,16,64):
                for q in (R+1,R*2+3,R*9+1):
                    a=defaultdict(int)
                    for w in ww:
                        if w<=q:
                            u=1<<(w.bit_length()-1)
                            wd=max(1,u//R)
                            stop=min(q,(w//wd+1)*wd-1)
                            a[stop]+=1
                    one=F(sum(a.values())*4*m,X)
                    two=F(max((x*y for x,y in a.items()),default=0)*4*m*R,X*q)
                    assert one<=3 and two<=8
                    ratios=[max(x,y) for x,y in zip(ratios,(one,two))]
                    tested+=1
    print('bin tests, max total and weighted',tested,*ratios)
def reindex():
    n=0;k=0;z=0;zero=0
    for D in range(3,100000,2):
        f=fk.factorize(D)
        a=min(f);q=max(f);e=D//a
        if e==1:continue
        assert e*e>=D and e%q==0
        r=D//q**f[q]
        ds=[1]
        for l,b in f.items():
            if l!=q:ds+=[i*l**j for i in ds for j in range(1,b+1)]
        assert len(ds)==len(set(ds)) and all(r%d==0 for d in ds)
        n+=1
        for d in ds:
            if e%(q*d)==0:k+=1;continue
            assert d%a==0 and e%(q*(d//a))==0 and min(fk.factorize(d))==a
            z+=1
            zero+=d//a>1
    print('D, retained d, divided d, divided d with residual>1',n,k,z,zero)
if __name__=='__main__':
    price();model();bins();reindex()
