"""Here: python3 -I -B -S code/diagbias.py | cmp - code/receipts/diagbias.txt"""
from fractions import Fraction as F
from pathlib import Path
import sys
from math import gcd,prod,lcm,isqrt,ceil
sys.path.insert(0,str(Path(__file__).resolve().parent))
from orbitmatch import phi,div,fk
from complement import loglo,loghi

def proof():
    z=F(3780219886853324,10**24)
    assert z<F('.000061484')**2
    final=z*F(973,1000)*F(4,25)
    fee=F('.000024259115')
    assert final<fee**2
    assert 255*loglo(2)>176
    lim=F('.101459245515')+F('.000192225784')-F('.000057489457350')-fee-F('.000037002502')
    assert lim==F('.101532720224650')
    assert F('.09372')+F(1,128)<F('.101532720224')<lim
    print("rescaled ceiling x1e15",1+isqrt(int(final*10**30)),"threshold",int(lim*10**15))
    Y=2**42*F(1414213,10**6);Z=2**64
    assert Y*Y<2**85 and 191*loglo(2)>128 and loghi(2)<F(7,10)
    one=F(5,2)*F('.934')*(F('.68')*7/Y+F('1.36')*(1+F(64*7,20))*3/Y**2)
    assert 3**10<2**16
    # 1+4/(3*(sqrt(3)-1))<3
    assert F(5,3)**2<3
    smooth=F(5,2)*2**16*F(1,2**95)*(1/Y**2+1/Y)
    k=5*F('1.223')*F('1.36')*(1+F(64*7,20))*(1+6*F(43,2)*F('.70'))
    large=k*(F(1,Z*Z)+F(10,9*Z))
    # Use (1+log(t)/2)' and (1+6log(t/Y))' after differentiating in log t.
    assert 1/(2+64*loglo(2))+6/(1+6*F(43,2)*loglo(2))<F(1,10)
    other=F(21,2)*F(1,2**63)*7**2*F(7,4)**2*F(5,2)**4
    total=one+smooth+large+other
    assert total< F(1,2**39)
    print("ceil x1e24",*(ceil(g*10**24) for g in (one,smooth,large,other,total)))
    print("fraction of 2^-39 ceil x1e12",ceil(total*2**39*10**12))

def tests():
    # Directly enumerate exponent pairs. Compare the exact and relaxed
    # first price at every one of 8 auxiliary cutoffs; never use the
    # actual schedule at these reduced thresholds.
    def inflate(t):
        return prod((F(4,3) if p<=31 else 2 for p in fk.factorize(t)),start=F(1))
    count=labels=rows=0
    for n in range(3,222,2):
        c0={d:0 for d in div(n)}
        for a in range(n):
            for b in range(n):
                c=gcd(n,a,b)
                assert c==n//lcm(n//gcd(a,n),n//gcd(b,n))
                c0[c]+=1
                count+=1
        for c,v in c0.items():
            d=n//c
            assert v==d*d*prod(F(l*l-1,l*l) for l in fk.factorize(d))
            if d>1:
                q=max(fk.factorize(d))
                r=d//q**fk.factorize(d)[q]
                assert (F(4,3) if q<=31 else 1)*inflate(r)==inflate(d)/(2 if q>31 else 1)
            for y in [2,4,6,8,12,16,24,32]:
                if n>y and c**6>n:
                    assert c**6>y and d<c**5
                labels+=1
        for h in div(n):
            for g in div(n):
                a=n//h;b=n//g
                assert phi(h)*phi(g)*a*b<=n*n
                assert n%lcm(a,b)==0 and inflate(n)<=len(div(n))
                rows+=1
    print("pairs",count,"cutoff tests",labels,"weights",rows,"PASS")
if __name__=="__main__":proof();tests()
