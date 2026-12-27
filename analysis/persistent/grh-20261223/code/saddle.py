"""Here: python3 -I -B -S code/saddle.py"""
from fractions import Fraction as F
from math import factorial,prod,ceil,isqrt,log
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,logbounds
a,b=logbounds(2)
rho=F(6,25)
def checks():
    assert F('.69314718')<a<b<F('.69314719')
    s=F(1,4);u=16
    E=6*b+sum(F((-1)**k,k*factorial(k))*(u**k-s**k) for k in range(1,129))+F(1,16*2**22)
    assert 22*b<16 and E<F('1.04429')
    print('upper E x1e10',ceil(E*10**10))
    P=fk.primes_upto(65536)
    k=prod(P).bit_length()-1
    assert len(P)==6542 and k>16*(6542-800)
    v=16*b
    assert rho*(1<<23)>16*65536
    # Endpoints of a convex function on [log 65536, 2 log 65536].
    used=[]
    for i in (1,2):
        w=i*v
        used.append(800*w*(w+b)/65536**i+F('1.03')*(1+b)*i)
    used.append((2*v)*(2*v+b)/65536+F('2.06')*(1+b))
    assert F('.45')/16<=F('.03') and max(used)<F('3.55')
    assert F('3.55')+F('2.25')/16<F('3.7')
    print('prime count, floor log2 primorial, upper costs x1e6',len(P),k,*(ceil(t*10**6) for t in used))
    B=F(3,4)+4*rho*F('1.04429')
    h=4*rho*F('3.7')
    assert B*(B+a/2)-b/8>h
    assert B+b/2<F('2.0992') and logbounds(1/rho)[1]+F('2.0992')<F('3.527')
    # sqrt(j)/log(j)^3 is increasing here. Integral from J including first atom.
    J=1<<23
    assert 23*b<16 and isqrt(J)*a*a*24>8*16**3
    assert isqrt(J)>=120*24 and 170*b<120
    tail=12*(1+48*(isqrt(J)+1)+1152)
    assert tail<2**30
    assert F('0.000005888832')+F(1,10**21)+F(1,2**140)<F('.00000589')
    print('B x1e7, h x1e7, positivity margin x1e6, tail factor',ceil(B*10**7),ceil(h*10**7),int((B*(B+a/2)-b/8-h)*10**6),tail)
def rows():
    print('j>=2^k, Z lower x1e7, exponent down x1e9, (306) down x1e9')
    c=logbounds(rho*F('.69314718'))[0]
    for k in (23,24,30,40,64,96,140,224,266,512,1024,4096):
        y=float(a)*k+float(c)
        x=y
        for i in range(16):x=y-log(x)
        z=F(int(x*10**7)-1,10**7)
        assert z>16*b and z+logbounds(z)[1]<=a*k+c
        den=z-F('2.0992')-F(1,2*z)
        r=12
        while 3*(r+1)*((1<<(r+1))*((16*(r+1)).bit_length())+64*(r+1))<=1<<k:r+=1
        assert 3*r*((1<<r)*(16*r).bit_length()+64*r)<=1<<k
        old=F(1,4)-F(1,8*(r-2))
        new=F(1,4)-b/(8*den)
        assert new>old>F('.18')
        print(k,int(z*10**7),int(new*10**9),int(old*10**9))
if __name__=='__main__':checks();rows()
