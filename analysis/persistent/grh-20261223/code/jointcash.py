"""Here: python3 -I -B -S code/jointcash.py 0 | cmp - code/receipts/jointcash0.txt"""
from fractions import Fraction as F
from pathlib import Path
from math import ceil,isqrt,prod
from functools import cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from firstcap import up,geom
from firsttest import amounts,lg
from ordscale import fk
def moment():
    # The entry at 2 is excluded. Check prime support by trial division by
    # each previous prime up to the square root, without a sieve.
    R=1<<17
    primes=fk.primes_upto(R)[1:]
    z=[]
    for n in range(3,R,2):
        good=True
        for p in z:
            if p*p>n:break
            if n%p==0:
                good=False
                break
        if good:z.append(n)
    assert primes==z and z[10]==37
    D=10**36
    a=b=D
    low=3**14
    for p in primes:
        x=4**14 if p<=31 else 2**14
        y=(p*p-1)*(low if p<=31 else 1)
        a=a*(x+y)//y
        b=(b*(x+y)+y-1)//y
    # A second enclosure, in reverse order using the increment instead.
    c=d=1<<320
    for p in reversed(z):
        L=F(4,3) if p<37 else F(2)
        c+=ceil(c*L**14/(p*p-1))
        d+=int(d*L**14/(p*p-1))
    assert F(a,D)<=F(d,1<<320)<=F(c,1<<320)<=F(b,D)
    t=F(8,7)*F(b,D)*F(1025,4096)
    assert t**2<1<<149
    assert (F(1,2*R)+F(1,2*(R+1)))*(1<<14)<F(1,8)
    print('odd primes',R,len(primes),'finite x1e36',a,b)
    print('square/2^149 up x1e12',ceil(t**2*10**12/(1<<149)))
    return t
def total():
    assert 18>F(4,3)**10
    assert F('2.1')*F('1.584')<F('3.33')
    assert F(22,25)-F(5,6)==F(7,150)
    a=F(5,32);t=(13*a-1)/14
    assert t==F(33,448)
    v=a+F(7,150)
    main=F(5,2)*up(149,28)*geom(256,t.numerator,t.denominator)
    small=110*geom(256,5,32)
    large=735*up(264,25)*geom(256,v.numerator,v.denominator)
    print('x1e15 main small large total',*(ceil(p*10**15) for p in (main,small,large,main+small+large)))
    assert main+small+large<F('.00423')
    assert F('.00423')+F('.09')<F('.0943')
    assert F(5,2)*up(149,28)*geom(256,1,12)*up_ratio(6,13,14)+6*(small+large)<F('.00403')
def up_ratio(g,a,b):
    from ordscale import floorroot
    z=floorroot(g**a<<(120*b),b)
    assert z**b<=g**a<<(120*b)<(z+1)**b
    return F(z+1,1<<120)
def evidence(q):
    H=amounts(q)
    print('j nbox upper X^(5/32)*sum X^(1/6)*sum (x1e9)')
    count=0;vals=[]
    for j in range(23,39 if not q else lg(q)+31):
        a=b=F();n=0
        for (t,d,f),(w,*_) in H.items():
            if not w or j!=t:continue
            z=d+f
            assert 3*z<5*j
            n+=w
            a+=w*up(5*j-16*z,32)
            b+=w*up(j-3*z,6)
        vals.append((ceil(a*10**9),ceil(b*10**9),j))
        print(j,n,*vals[-1][:2])
        count+=n
    print('max',max(vals),max((x[1],x[2]) for x in vals),'total',count)
    assert max(vals)[0]<10**9
if __name__=='__main__':
    moment();total();evidence(int(sys.argv[1]))
