"""Here: python3 -I -B -S code/majority.py | cmp - code/receipts/majority.txt"""
from pathlib import Path
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from tdet import fk,fac

def params():
    count=0
    assert 30*(1<<19)<(1<<24)
    for b in range(128,1025):
        Y=1<<b;Z=16*Y
        r=(1<<24)*b**4*Y;n=32*r;m=16*b
        L=m*(n-1)+2
        if b==128:
            print('bit 128: n=2^',n.bit_length()-1,'L=2^', (L+2046).bit_length()-1,'-2046')
            assert n==1<<185 and L==(1<<196)-2046
        assert 4*3*(2*r+2)<n and L<Y**2 and (b+1)**5<2*b**5
        assert 3*(1<<19)*b*b*Y+1<Y*Y
        assert 20*Y**3*b*L<Y**8 and 3**(b-1)>Y
        for N in (10**7+3,Y-1):
            for t in (1,3,N//2):
                h=F(t,(1<<13)*b*Y)
                assert 2*h*N<F(t,2) and h<=F(1,8192*b)
                assert 3*h*Z**2/(N*t)==F(3*Y,32*b*N)
                assert 3*(1+F(N+1,Z-1))<15*(1-h)
                assert 1<F(1,1)/(1-h)<F(101,100)
                assert F(1,Y**22)+h+F(1,10)+F(1,512)+F(1,4096)<F(11,100)
                count+=1
    print('parameters',count)

def arcs():
    tests=0
    for n in range(10,81):
        for j in range(n*4):
            ok=sum(min((4*i-j)%(4*n),(j-4*i)%(4*n))<5 for i in range(n))
            assert ok<=3;tests+=1
    print('open arcs',tests)

def rows():
    # An exhaustively checked lower and upper perturbation of all good
    # signals. Remaining readings may be adversarial.
    primes=tests=unselected=hits=0
    for N in range(10**7+3,10**7+20004,4):
        M=N//2
        yes=fk.is_inert(N)
        if yes:
            primes+=1
            hv=fk.periods(N)
        else:unselected+=1
        for j,A in enumerate((9,25)):
            d=1
            for t in [1]+[l**a for l,e in fac(M).items() for a in range(1,e+1)]:
                bit=int(yes and pow(A,(N-1)//t,N)==1)
                near=4+8*(t%7)
                n=32*near;bad=3*(2*near+2)
                for delta,x in [(-11,0),(11,1)]:
                    got=(n-bad)*(100*bit+delta>50)+bad*x>n//2
                    assert bit==got
                if t==1:
                    assert bit==yes
                else:
                    l=next(iter(fac(t)))
                    power=l
                    while power<N//2:power*=l
                    for pp in (power,power*l):
                        assert abs(N-pp)>=t-1
                    if bit:d*=l
                tests+=1;hits+=bit
            assert not yes or d*hv[j]==M
    print('prime rows',primes,'other',unselected,'readings',tests,'ones',hits)

if __name__=='__main__':
    params()
    arcs()
    rows()
    print('PASS')
