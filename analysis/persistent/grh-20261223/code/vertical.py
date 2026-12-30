"""Here: python3 -I -B -S code/vertical.py | cmp - code/receipts/vertical.txt"""
from pathlib import Path
from fractions import Fraction as F
from math import lcm
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from orbitmatch import phi,units
from moments import fk
from complement import loglo,loghi,ehi
def bounds():
    assert F(23,24)**8>F(1,2)
    assert F(12)*(1+F(2,7)*F(7,6))==16
    assert F(4)*(F(1,2)+F(1,6))<3
    assert 42*loglo(2)-loghi(900*393219)-6>F('3.4')
    assert 2**48>=2**42*3**3
    assert loghi(393219)<13
    # lambda=e^32 is enough after division by lambda
    assert 83*ehi(-32)+4*ehi(-16)+4*ehi(-32)<1
    assert F(1,6)+F(64,3)*ehi(-16)<1 and 16*ehi(-16)<1
    count=0
    for n in range(3,149,2):
        assert n<=phi(n)**2
        for j in range(1,102,2):
            m=n*j
            assert (900*m*n*n)%lcm(4*m,(30*n)**2*n)==0
            count+=1
    print('conductor multiples',count,'kernel endpoints, logarithms PASS')
def kernels():
    # The logarithmic derivative of paired rational factors, with
    # arbitrary translated ordinates. All arithmetic is rational.
    c=0
    for t in (F(-43,5),F(-1),F(0),F(8,9),F(71)):
        for x in (F(5,8),F(1),F(3,2)):
            z,dz=1,0;S=0
            for i in range(2,46):
                y=F(((i*73)%17)-8,(i*7)%13+1)
                u=x*x+(y-t)**2
                dz=dz*u+2*x*z;z*=u
                S+=x/u
                assert dz/(2*z)==S
                c+=1
    print('off-center logarithmic derivatives',c)
def terms():
    # Characters modulo 5, taking the generator 2 to i, lifted to 4m.
    # A primitive or trivial direction over n=3, m=15.
    D={pow(2,k,5):k for k in range(4)}
    col=[0]*4
    for p in fk.primes_upto(100000):
        if p<=5 or p%3!=1:continue
        h,g=fk.periods(p)
        for w in (0,1):
            a=2 if not w or (p-1)//2//h%3==0 else -1
            val=pow(9,w*((p-1)//3),p)
            assert a==(2 if val==1 else -1)
            phase=D[p%5]
            # Check the two conjugate coefficients of the Fourier test
            # against traces over both generators of the cyclic group.
            x,y=((1,0),(0,1),(-1,0),(0,-1))[phase]
            assert (a*x)%p==x*(val+pow(val,-1,p))%p
            assert (a*y)%p==y*(val+pow(val,-1,p))%p
            assert -a*y==a*((1,0),(0,1),(-1,0),(0,-1))[-phase%4][1]
            col[phase]+=1
    print('mod 5 phases on p=1 mod 3',*col,'PASS')
if __name__=='__main__':bounds();kernels();terms()
