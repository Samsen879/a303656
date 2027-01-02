"""Here: python3 -I -B -S code/trimbarrier.py | cmp - code/receipts/trimbarrier.txt"""
from fractions import Fraction as F
from pathlib import Path
from math import gcd,lcm,prod
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from empirical import samples,T
from primeindex import divisors
from ordtrim import parts,R
from needle import gamma16
def compare():
    a,b,d,e,f,g=map(F,('.545','.455','.0452','.022','.400','.0005'))
    small=F(1,10**6)
    assert a+b==1 and 6*b>1
    assert 16<2**5 and 3*small<F('.544')
    # t >= 2^80: (lg t)/t < 10^-12
    assert 80*10**12<2**80
    large=[(j,h//2-20) for j,h,*_ in (map(int,s.split()) for s in (R/'caprange.txt').read_text().splitlines()[5:]) if j>=2048]
    assert sum(1<<z for _,z in parts+large)<1<<573
    assert 58*10**6<2**80 and 574*10**6<2**80
    assert F(3,10**6)<d/2 and d/2-e-2*small>g
    assert 2*(b+small)-1<0 and F('.5')-b==F('.045')
    assert F('.045')+2*F('.00001')+small<F('.046')
    assert 1-F('.046')-f-a>g
    assert F(5,2)*F(3,4)**2>1 and F('.003376')>F(1,3000)
    assert F(55,4*255**2)+F(1,20*255)>F(1,3000)
    assert F('.69')*5000>1 and 5000>4900 and 1000000>5000
    print('exponents PASS')
def tiny():
    m=n=0
    for a,q,A,B in [(11,23,3,1),(13,23,1,3),(11,29,9,3),(13,29,3,3)]:
        c=gcd(A,B)
        H=T*a*q
        D=H//c
        assert 16*(A*B//c**2)**2<D
        for p,l,_,_,_ in samples(a,q,A,B):
            u=A*l;v=B*l;M=p//2;j=p.bit_length()-1;X=1<<j
            assert M//u==H//A and M//v==H//B
            assert gcd(u,v)==c*l and lcm(M//u,M//v)==D
            assert gamma16(D,M//u,M//v)==16
            T0=1<<(j//2)
            z=0
            for r in divisors(u):
                for s in divisors(v):
                    t=min(r*s,T0//lcm(r,s))
                    if r%l==0 or s%l==0:
                        assert t*l<=T0
                    else:
                        assert t<=A*B
                    m+=1;z+=t
            assert z<=len(divisors(u))*len(divisors(v))*max(A*B,T0//l)
            n+=1
    print('positions',n,'pairs',m,'PASS')
if __name__=='__main__':compare();tiny()
