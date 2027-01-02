"""Here: python3 -I -B -S code/primebands.py | cmp - code/receipts/primebands.txt"""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from tdet import phi,fac

def check():
    total=0
    for b in range(128,1025):
        y=1<<b;z=16*y
        assert 100<y and 3*(1<<19)*b*b*y+2<y*y
        assert 3*(24*b*6*b+37)<433*b*b
        assert (8192*433*b*b)**4<y*(40**4)
        assert (b+1)**8<2*b**8
        assert (b*8192)**3<=y*y
        assert 4*(b+1)*4096<15*(1<<(b//2))
        for N in (10**7+3,y//16+3,y//2+3,y-1):
            h=F(N,(1<<13)*b*y)
            assert 3*h<1 and 1/(1-h)<F(101,100)
            assert 256*(1-h)>255
            assert z*z/(1-h)**2<y*y*N
            assert 4*z*z*N>4096*N*N
            assert 4*z**4>4096*N**3
            assert 8*h*8192<15
            assert 4*(3*b)/h+2<y*y
            total+=1
    assert (F(1,4)+F(1,16))/(15*F(99,100))<F(1,40)
    assert F(2,15*15)<F(1,40)
    assert F(3,1)/F(9,10)+F(1,10)/F(9,10)**2<4
    assert F(32,100)+2*(F(1,32)+F(10,4096))+F(1,10)+F(9,4096)<F(49,100)
    print('constant checks',total)

def densities():
    hits=worst=index=0
    for m in range(3,100001,2):
        u=1<<len(fac(m))
        assert 4*u*u*m<=15*phi(m)**2
        score=F((2*m+1)*u*u,phi(m)**2)
        assert score<16
        if score>worst:worst=score;index=m
        if m<=301:
            assert sum(pow(c,2,m)==1 for c in range(m))==u
        hits+=1
    print('odd moduli',hits,'max squared density x N',index,worst)

def bandterms():
    # Exact cancellation of the repeated square main term and two endpoints.
    count=0
    for length,mix in product((1,2,3,4,5,9,16,20,49,178),range(11)):
        q=[F(1)]+[F((i*123+mix)%17-8,16*length) for i in range(1,length+1)]
        A=1+2*sum(q[1:]);B=1+2*sum((-1)**i*v for i,v in enumerate(q[1:],1))
        a=b=0
        for j,v in enumerate(q[1:],1):
            a+=v*(1+(j>1))
            if j%2==0:b+=2*v
        assert -2<=a==A-1-q[1]<=2
        assert -1<=b==(A+B)/2-1<=1
        count+=1
    print('square coefficients',count)

if __name__=='__main__':
    check()
    densities()
    bandterms()
    print('PASS')
