"""Here: python3 -I -B -S code/hatseal.py"""
from fractions import Fraction as F
from math import ceil,cos,log,sin,pi,isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from complement import loghi,loglo,ehi,sqrt_hi
from capacity import pow2_hi
from moments import fk
def tests():
    # 16 atan(1/5)-4 atan(1/239) < pi with alternating endpoints.
    def atan(x,n):return sum(F((-1)**i,(2*i+1)*x**(2*i+1)) for i in range(n))
    pi0=16*atan(5,8)-4*atan(239,9)
    eul=sum(F(1,i) for i in range(1,10001))-loglo(10000)
    assert eul<F('.57727') and pi0>F('3.14159')
    assert 2+eul-loglo(4*pi0)<F('.047')
    print('zeta sum, ceil e-12',ceil(10**12*(2+eul-loglo(4*pi0))))
    h=loghi(2)/4
    assert h<F('.1733') and loglo(2)/8>F('.08664')
    a=F('.26')
    assert 3*h/2<a
    # 2(cosh a - 1)/a^2, cosh with rational upper endpoints.
    assert ehi(a)+ehi(-a)-2<F('1.006')*a*a
    assert ehi(a)+ehi(-a)+2<F('4.07')
    assert F('4.07')*17/8<F('9.6')
    assert F(1,4)**2/(4*(F(7,120)-F(8,360)))+9+F('1.006')*a*a<F('9.6')
    assert 9*F('1.006')<F('9.6')
    assert (ehi(h)+ehi(-h)-2)/h**2<F('1.003')
    assert (F(3,2)+24/loglo(2))/(2*pi0)*ehi(F(1,1000))<6
    assert F(1,2**16)*(1+F(2,15))<F(1,2000)
    assert F('.047')*F('4.07')<F('.193')
    assert 2*loghi(2)<F('1.39')
    assert 1+F(1,8)+F(1,22)+F(1,42)+F(13,64)<F('1.4')
    assert 22**4<2**18 and 42**10<2**54
    assert F('1.39')*F('1.4')*ehi(5*h/2)+F('.001')<F('3.1')
    assert ehi(2*h)*h/F(512)/(1-F(2,2**36))<F('.001')
    print('constants PASS')
def row(g,k,r,m):
    # Upper bounds, normalized by k*Y^(r-1).
    h=loglo(2)/g
    j,a=divmod(k,2*g)
    z=F(1,2**j) if not a else pow2_hi(2*g-a,2*g)/(1<<(j+1))
    P=1+(r-1)*F('.003')+F('.193')*z/h**2
    E=(F('1.6')*loghi(6*m)+F('3.1'))*z/h
    return P,min(P,E)
def sample():
    # Independent direct sieve over real primes. Roots of unity via cycling
    # powers of a generator. Float checks are diagnostics only.
    mods=(3,5,7,13,31,127)
    Q=fk.primes_upto(2**21)
    roots={}
    for m in mods:
        b=next(b for b in range(2,m) if len({pow(b,k,m) for k in range(m-1)})==m-1)
        roots[m]=[pow(b,k,m) for k in range(m-1)]
    mx=[0.,0.];count=0;total=0
    from bisect import bisect_left
    for g in (4,8):
        for k in range(18*g,21*g):
            y=2**(k/g);h=log(2)/g
            for r in (1,2):
                data=[(p,log(p)*(1-abs(log(p/y))/h)*(y/p)**(r-1)/(p*h))
                      for p in Q[bisect_left(Q,y*2**(-1/g)):bisect_left(Q,y*2**(1/g))]]
                P=sum(t for p,t in data)
                mx[0]=max(mx[0],P/float(row(g,k,r,3)[0]))
                total+=1
                for m in mods:
                    s=[0.]*m
                    for p,t in data:s[p%m]+=t
                    b=roots[m]
                    for u in range(1,m-1):
                        ang=2*pi*u/(m-1)
                        val=sum(s[t]*complex(cos(i*ang),sin(i*ang)) for i,t in enumerate(b))
                        mx[1]=max(mx[1],abs(val)/float(row(g,k,r,m)[1]))
                        count+=1
    assert max(mx)<1
    print('diagnostic rows principal,nonprincipal',total,count,'ratios below',*(ceil(1e4*t) for t in mx),'in 1e-4')
if __name__=='__main__':
    tests()
    for g in (4,8):
        for j in (18,22,26,30,34,40,50,64,80):
            a,b=row(g,g*j,2,2**24)
            print('g j upper x1e8',g,j,ceil(a*10**8),ceil(b*10**8))
    sample()
