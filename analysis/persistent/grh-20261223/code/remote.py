"""Here: python3 -I -B -S code/remote.py | cmp - code/receipts/remote.txt"""
import sys
from pathlib import Path
from math import prod,gcd
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parent))
from linearspectrum import phi,fac,fk,divisors
from moments import logbounds,expbounds
def constants():
    assert expbounds(F(1,4))[1]<F(4,3) and expbounds(F(-1,4))[0]>F(3,4)
    assert logbounds(2)[0]>F(69,100) and 2**41>512*42+1
    assert 3*5*512*2+2<2**14
    assert F(8,510)<F(1,32)
    b=42
    assert 20*512*b**2*32<2**(b-1)
    assert F(5,4)**8<8
    assert 5*65<512
    assert 4*2**11*32<2**(2*(b-1))
    assert 2**(b-1)>4 and b*b*(1+F(1,b))**2<2*b*b
    assert 16*2**(b-1)>3
    assert F(1300)>1280+F(10,3*28)
    assert 1280*b*b<2**(b-1) and 512*b<2**(b-1)
    assert F(2,3)-F(1,4)>F(1,16) and F(1,3)-F(1,4)>F(1,16)
    assert F('0.001446490823011')<F('0.03804')**2
    x=F('0.001446490823011');y=F('0.026233381')
    assert x+y<F(1,25) and 4*x*y<(F(1,25)-x-y)**2
    print("bounds PASS")
def roots():
    hits=near=rows=0
    maxn=0
    for m in range(3,20002,2):
        n=2*m+1
        if gcd(*fac(n).values())>1:continue
        bad=[]
        for p,e in fac(m).items():
            x=m//p**e
            t=p
            while 3*t<4*n:
                if 4*t>3*n and (t-1)%x==0:
                    assert abs(t-n)>=x and t!=n
                    bad.append((p,x,t))
                t*=p
        assert len(set(p for p,x,t in bad))==len(bad)
        assert prod(1+F(2*n,x) for p,x,t in bad)<=m**3
        maxn=max(maxn,len(bad));hits+=len(bad)
        for k in range(1,6):
            t=k*m+1
            if 3*n<4*t and 3*t<4*n:
                assert k==2
                near+=1
        rows+=1
    print('bad roots rows count max candidate',rows,hits,maxn,near)
def arithmetic():
    check=even=odd=axis=cross=0
    for p in fk.primes_upto(1500):
        if p<7:continue
        for m in divisors(p-1):
            if m<3 or m%2==0:continue
            for t in divisors(m):
                f=fac(t)
                if len(f)>1:continue
                for c in (9,25):
                    vals=[]
                    for s in range(1,5):
                        z=p**s-1
                        a=t*int(pow(c,z//t,p)==1)
                        b=0 if t==1 else (t//max(f))*int(pow(c,z//(t//max(f)),p)==1)
                        v=F(a-b,phi(t))
                        assert -1<=v<=1
                        inner=v*(1-(p**s%4==1))
                        if s%2==0:
                            assert inner==0
                            even+=1
                        else:
                            assert (inner==v if p%4==3 else inner==0)
                            odd+=1
                        vals.append(v);check+=1
                    if t>1:assert vals[0] in (1,0,F(-1,max(f)-1))
                    if p%4==3 and m==p//2:
                        h,g=fk.periods(p)
                        assert (vals[0]>F(1,2))==(m//(h if c==9 else g)%t==0)
                        axis+=1
                        cross+=vals[0]<0
    print('arithmetic powers even odd axes negative',check,even,odd,axis,cross)
def recover():
    good=bad=pp=layers=0
    primes=set(fk.primes_upto(14001))
    for n in range(7,14002,4):
        if gcd(*fac(n).values())>1:pp+=1;continue
        m=n//2
        bits=[]
        for c in (9,25):
            values={1:int(n in primes)}
            for l,e in fac(m).items():
                for i in range(1,e+1):
                    t=l**i
                    def S(r):return int(n in primes and pow(c,(n-1)//r,n)==1)
                    values[t]=F(t*S(t)-(t//l)*S(t//l),phi(t))
            bits.append(values)
        for sign in (-1,1):
            err=F(sign,n**5)
            if bits[0][1]+err<F(1,2):
                assert n not in primes
                bad+=1
            else:
                orders=[]
                for values in bits:
                    a=prod(l for l,e in fac(m).items() for i in range(1,e+1) if values[l**i]+err>F(1,2))
                    orders.append(m//a)
                    layers+=len(values)
                assert tuple(orders)==tuple(fk.periods(n))
                good+=1
    print("restored prime composite omitted powers layers",good,bad,pp,layers)
if __name__=='__main__':
    constants();roots();arithmetic();recover();print('PASS')
