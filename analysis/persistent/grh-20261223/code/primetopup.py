"""Here: python3 -I -B -S code/primetopup.py | cmp - code/receipts/primetopup.txt"""
import sys
from pathlib import Path
from fractions import Fraction as F
from math import ceil,isqrt
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,logbounds
def main():
    p=1<<16
    u=1<<96
    b=u
    primes=fk.primes_upto(p)[1:]
    for t in primes:
        den=(t-1)**2
        coeff=F(4,3) if t<=31 else 2
        b=ceil(b*(1+coeff*F(3*t-1,den)))
    lo=logbounds(2)[0]*16
    eps=F('.45')*(6+4/lo)/(16*lo)
    # log(1+2(3t-1)/(t-1)^2) < 6/t+11/t^2  for t>65536.
    # (6t+11)(t-1)^2-(6t-2)t^2 = t^2-16t+11
    cost=F(b,u)/lo**6
    assert 6*eps+F(11,p)<logbounds(F('.027')/cost)[0]
    print('odd primes, product scaled by 2^96, bound before tail x1e15',
          len(primes),b,ceil(cost*10**15))
    assert logbounds(2)[1]<F('.694')
    # The price majorant is .027 (.694(k+1))^6 * 1.001 * 2^(-k/3) / k.
    assert (1+F('1.62')/2**60)*F(2**240,2**240-1)**2<F('1.001')
    assert (F(242,241)**6)**3 < 2*F('.816')**3
    tail=F('.027')*(F('.694')*241)**6*F('1.001')/(240*2**80)/(1-F('.816'))
    assert tail<F('.000000106')**2
    assert F('.101276102229')-F('.000000106')==F('.101275996229')
    print('tail price x1e15 up',1+isqrt(tail.numerator*10**30//tail.denominator))
    # a>=2, t=lg Q>=240, denominator outside sqrt(q) bounded by 2^35*t^6.
    assert logbounds(2)[0]*13>9
    assert 35+6*8 < F(5,12)*240
    assert 6/(240*logbounds(2)[0])<F(5,12)
    print('PASS')
if __name__=='__main__':
    main()
