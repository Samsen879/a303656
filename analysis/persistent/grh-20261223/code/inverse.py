"""Here: python3 -I -B -S code/inverse.py | cmp - code/receipts/inverse.txt"""
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from twincap import powup,exp2,out

def odd(t):
    return 1+exp2(-t)/(2*t)
def budget():
    assert 190==5*38 and 190>11*F('16.65')
    for f,k in [(F(1,120),16),(F('.0086'),17)]:
        u=powup(f,F(1,2))+F(190,2**k)
        print('bridge bound, k, total up x1e15', f,k,out(u))
        assert u<F('.0943')
def model():
    b=F(7,16)
    assert 2*b+F(17,64)==F(73,64)
    assert 1-b-F(17,32)==F(1,32)
    r=F(1,10)
    # Integral over all odd c greater than 2^(255/6)
    assert F(8,9)+exp2(F(-255,6))<F('.889')
    t=r*4*F('.889')*exp2(F(-255,16))
    e=r*exp2(F(-255,8))*odd(F(7,8))
    c=t*odd(F(9,16))**2+e*odd(F(5,16))**2
    d=t+e
    p=r*powup(100,F(17,32))*F(41,9)*exp2(F(-255*9,64))*9*17**2
    assert odd(F(1,16))<9 and odd(F(1,32))<17
    v=r*F(5,3)*exp2(F(-255*3,4))*odd(F(1,4))*odd(F(1,8))**2
    print('C, D, P, S, S* up x1e15',*(out(x) for x in [c,d,p,c+p,d+p/11]))
    print('sum of second moments up x1e70',out(v,10**70))
    assert c+p<F('.00001476') and d+p/11<F('.00000569') and v<F(261,10**59)
    u=F('2.61e-57')*((F(1,2**16)-F('.00001476'))**-2+
                   (F(1,2**17)-F('.00000569'))**-2)
    print('exceptional probability using rounded bounds up x1e58',out(u,10**58))
    assert u<F(1,2**145)
if __name__=='__main__':
    budget()
    model()
