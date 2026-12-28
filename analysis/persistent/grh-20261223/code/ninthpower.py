"""Here: python3 -I -B -S code/ninthpower.py | cmp - code/receipts/ninthpower.txt"""
from math import ceil
from functools import cache
from pathlib import Path
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from plainpower import costs,params,Z,entries,raw,L,up2,power
from primecheck import strips
from charged import fk
from complement import loghi,loglo
w=F(8,9)
a=F(23,450)
y=2-F(73,450)
extra=[(F(2),F(1,6),F(1,4),F(1,4)),(F(2),F(1,6),F(1,2),F(1,2)),
       (F(2),F(1,6),F(1),F(1))]
@cache
def bracket(p):
    T=10**15
    n=p**73
    v=T**50
    k=0
    for i in reversed(range(T.bit_length())):
        x=k+2**i
        if n*x**50<=v:k=x
    assert k**50*n<=v<(k+1)**50*n
    return F(k,T),F(k+1,T)
def euler9():
    t=4095
    z=sum(bracket(n)[1] for n in range(1,t+1,2))+F(25,23)*t*bracket(t)[1]
    ell=511*loghi(z)
    for p in fk.primes_upto(5000)[1:]:
        l,h=bracket(p);s=F(4,3) if p<=31 else F(2)
        ell+=511*loghi(1-l)+loghi(1+(s**9-1)*h)
    print('log Euler9 x1e12',ceil(ell*10**12))
    print('max allowed x1e12',int(loglo(48**9-36**9)*10**12))
    assert ell<loglo(48**9-36**9)
def terms(J,s,h,gc,gp):
    z=w*s-1+a
    old=costs(J,s,h,gc,gp)
    assert z>F(1,2) and F(1,2)/y+F(1,2**37)<F('.273')
    t2=240*power(F('1.27'),8,9)*F('.273')*L(J,w/2-a-y*h)
    t3=240*power(F(1,18)/z+F('.00001'),1,9)*power(gc,8,9)*L(J,z*h-a,w/100)
    return (t2,t3,old[3])
def main():
    euler9()
    v,_=strips()
    for J in raw:
        k=59-(J-226)//10
        t1=costs(320,*params[0])[0]+costs(J,*params[0],shift=F(121-k,8))[0]
        t1+=F(sum(sum(v[j][:k]) for j in range(J,320)),10**28)
        print('J',J,'eighths',k,'first x1e12',ceil(t1*10**12))
        for i,p in enumerate(params+extra):
            dt=terms(J,*p)
            total=ceil(Z*(t1+sum(dt)))
            print('plan',i,'rest x1e12',*(ceil(t*10**12) for t in dt),
                  'due',total,'left',*(v-total for v in entries(J)))
if __name__=='__main__':main()
