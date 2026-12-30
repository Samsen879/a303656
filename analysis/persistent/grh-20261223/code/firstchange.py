"""Here: python3 -I -B -S code/firstchange.py | cmp - code/receipts/firstchange.txt"""
from pathlib import Path
from math import comb
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from complement import loglo,loghi
from moments import fk

def constants():
    assert 4*1024*99>100*513*7
    assert F(1,32)-loghi(4)/128-loghi(81)/512>F(1,128)
    assert F(8,512)==F(1,64)
    w=4096;l=8192
    assert F(1,16)<F(1,9) and 1-F(1,16)**2/6>F(99,100)
    assert F(8,1-F(1,8))<16
    assert loghi(32*l)+F(l,w*w)<l
    assert loghi(16*l)+F(l,64)+F(l,w)+F(2*l,w*w)<F(l,2)
    assert loghi(8*l)+F(5*l,8)<2*l
    print('trigonometric margins, exponents and integer gap PASS')

def chebyshev(n,x):
    a,b=F(1),x
    for j in range(n):a,b=b,2*x*b-a
    return a
def power_sum(n,x):
    return sum(F(comb(n,j))*x**(n-j)*(x*x-1)**(j//2) for j in range(0,n+1,2))
def poly():
    c=norms=0
    for b in [F(1,16),F(1,256),F(1,4096)]:
        z0=(1+b)/(1-b)
        # sin(Y) becomes cos(Y) after a translation, preserving the l1 norm.
        z=[-1/(1-b),z0,-1/(1-b)]
        a=[F(1)];v=z
        for n in range(1,49):
            assert len(v)==2*n+1 and v==v[::-1]
            assert sum(map(abs,v))<=9**n
            assert sum(v)==(-1)**n
            den=chebyshev(n,z0);assert den>=1
            # At a quarter turn all odd exponents cancel.
            assert sum(x*(-1)**(((i-n)//2)%2) for i,x in enumerate(v) if not (i-n)%2)==den
            norms+=1
            for y in (F(0),b/2,b,(b+1)/2,F(1)):
                zz=(1+b-2*y)/(1-b)
                t=chebyshev(n,zz);s=power_sum(n,zz)
                assert s==t and (s/den)**2<=1
                if y>=b:assert -1<=s<=1
                c+=1
            r=[F() for _ in range(len(v)+2)]
            for i,x in enumerate(v):
                for j,y in enumerate(z):r[i+j]+=2*x*y
            for i,x in enumerate(a):r[i+2]-=x
            a,v=v,r
    print('coefficient norms',norms,'two polynomial formulas',c)

def test():
    s=[p for p in fk.primes_upto(64000) if p>16000 and p%4==3 and (p-1)%3==0]
    signs=flips=cases=0
    for p in s:
        assert F(1,p+1)>F(1,8*p)+F(1,16*p)
        assert F(1,4*p)<loglo(F(p+1,p))
        h,g=fk.periods(p)
        if (p-1)//2//h%3==0:signs+=1
    # All walks of length 12. Each sign reversal costs at least two steps.
    for n in range(1<<12):
        last=t=count=0
        for j in range(12):
            t+=1 if n>>j&1 else -1
            if last*t<0:
                flips+=1
                assert j>=2*count+2
                count+=1
            if t:last=t
            cases+=1
    print('p, split, integer gaps',len(s),signs,'walk prefixes',cases,'reversals',flips)

if __name__=='__main__':constants();poly();test()
