"""Here: python3 -I -B -S code/slopecheck.py"""
import sys
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parent))
from linegrid import pw
from linesieve import fk,data
def test():
    a=data(True);b=data(True,True)
    n=better=0
    for k in a:
        assert a[k][-1]==b[k][-1]
        for x,y in zip(a[k][:-1],b[k][:-1],strict=True):
            assert 0<y<=x
            better+=y<x;n+=1
    print('positive, nonincreasing with smaller candidate weight',n,'strict',better)
    p=fk.primes_upto(1<<18)
    n=0
    for t in p[1:11]:
        for f in [0,1,4,5,6,8,16,32]:
            r=pw((t**8).bit_length()*f,512)
            z=r/(t-r)
            x=F(1,t)
            v=x/r
            assert 1<=r<t
            for i in range(13):
                j0=v**i
                # j>0 summed first over j<=i, then the infinite tail beyond i.
                rest=sum(r**(j-i)*x**max(i,j) for j in range(1,i+1))+x**i*z
                j=sum(x**s*v**(i-s) for s in range(1,i+1))
                assert rest==j+x**i*z
                assert x**i*r**(-i)==j0
                n+=1
    print('tilted small-prime pairs',n)
    n=equal=0
    for t in p[11:]:
        I=10 if t<257 else 3
        b=[1]+[F(2,t**i) for i in range(1,I)]
        w=[1]+[x*(1-F(2,t)) for x in b[1:]]
        for i in range(I):
            for j in range(i,I):
                v=sum(w[k]*b[i-k]*b[j-k] for k in range(i+1))
                assert v>=b[j]
                n+=1;equal+=v==b[j]
    print('joint positive coefficients',n,'equal',equal,'PASS')
if __name__=='__main__':test()
