"""Here: python3 -I -B -S code/firstcap.py | cmp - code/receipts/firstcap.txt"""
from fractions import Fraction as F
from pathlib import Path
from math import ceil
from functools import cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from jointscale import Htable
from ordscale import cap,floorroot,R
@cache
def up(a,b):
    # Upper endpoint for 2^(a/b) with a relative error less than 2^-120
    t,r=divmod(a,b)
    v=floorroot(1<<(120*b+r),b)
    assert v**b<=1<<(120*b+r)<(v+1)**b
    return F(v+1,1<<120)*F(2)**t
def geom(J,a,b):
    return up(-a*J,b)/(1-up(-a,b))
def upper(x):
    return ceil(10**12*x)
def main():
    H=Htable()
    assert len(H)==512
    d=max(range(18,512),key=lambda i:H[i]**6/(1<<i))
    assert d==19 and H[d]**6 < F('1.584')**6*(1<<d)
    assert 147*up(-7*512,150)<F('1.584')
    assert 147*20*up(-13*255,100)<F(1,100)
    assert (F('2.08')+F(1,64))*F('1.584')<F('3.33')
    assert F('2.1')**75<300001**8
    assert F(3,2)**2*2**255>2**256+1
    assert cap(256)==F(652790895,10**12)
    print('J0 d H max',d,H[d],'GRH price',upper(cap(256)))
    W1=5*sum(H[5*j//6]*up(-j,6) for j in range(256,600))
    W2=735*geom(600,1,15)
    V=F('16.65')*geom(256,1,12)
    print('x1e12 weights C first tail, N',*map(upper,(W1,W2,V)))
    for den in (28,32):
        total=2*(W1+W2)/den+2*V
        assert total<F('.0043')
        print('index x1e12',den,upper(2*(W1+W2)/den),upper(2*V),upper(total))
    for J,a,b,k in ((512,7,48,2),(1024,1,8,4)):
        e=F(a,b)-F(1,10)
        u,v=e.numerator,e.denominator
        base=735*geom(J,u,v)
        # P^beta bound as an alternative.
        beta=F(4,5)+3*e
        power=base*up(u+v,v)
        r=1 if J==512 else 2
        assert k*base<F('.0043') and r*power<F('.0043')
        print('joint x1e12',J,F(a,b),k,upper(k*base),'moment',beta,r,upper(r*power))
if __name__=='__main__':main()
