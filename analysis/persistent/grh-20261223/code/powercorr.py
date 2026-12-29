"""Here: python3 -I -B -S code/powercorr.py | cmp - code/receipts/powercorr.txt"""
from fractions import Fraction as F
from pathlib import Path
from math import gcd, lcm, ceil
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from primeindex import fk,fac,phi,divisors,expbounds,logbounds
from firstcap import up

def constants():
    a,b=logbounds(2)
    d=F(1,40)
    assert F('.69')<a<b<F('.7')
    w=2*expbounds(d)[1]-expbounds(-d)[0]
    assert w<F('1.077') and b+d<1
    assert (2*expbounds(d)[1])**2<5 and 3*4<d*2048/4
    j=256
    X,T,V=2**j,2048*j,b*j
    assert 8*V*T*T<X and F(257,256)**3<2
    assert 3*a*j+logbounds(30)[1]+F(8,3)<4*a*j
    assert (w+F(1,X))/2<F('.54')<F(4,5)*a
    assert (1-F(1,X**5))**2>F('.99')
    assert F(5,4)**3<2 and a*j/3>27 and 40*up(-j,6)*(V/3)**2<F('.02')
    assert a*a*(1-F(1,X))**2/9>F(1,25)>V**2*up(-3*j,4)
    assert 120*V*up(-5*j,12)<1 and F(257,256)**2*up(-3,4)<1
    assert F(257,256)*up(-5,12)<1
    assert F('.54')*X/(X-1)**2+F(1,X**6)<a/6
    assert F('.54')*up(-j,3)+F(1,X**6)<a*j/6
    assert 36*F('.54')/X+F(1,X**6)<logbounds(7)[0]/2
    assert F(1,3)+F(3,10000000)+F(3,100000)<F('.334')
    print('j',j,'W(1) x1e12 up',ceil(w*10**12),'tail x1e60 vs X^-7 up',ceil(8*V*T*T*10**60/X))

def all_roots(p,r,u,z):
    # Frobenius iterates on T in F_p[T]/(T^u-z).  Test identity there.
    e,c=1,1
    for i in range(r):
        n,e=divmod(e*p,u)
        c=pow(c,p,p)*pow(z,n,p)%p
    return (e,c)==(1%u,pow(z,1//u,p))

def euler():
    count=hits=entries=dyadic=even=0
    for p in fk.primes_upto(127):
        if p in (3,5):continue
        for r in range(1,13):
            y=p**r
            for m in range(1,100,2):
                if m%p==0:continue
                # The whole m-th cyclotomic algebra splits iff a primitive m-th root is fixed.
                fixed=all_roots(p,r,m,1)
                assert fixed==((y-1)%m==0)
                for u in divisors(m):
                    for v in divisors(m):
                        if lcm(u,v)!=m:continue
                        count+=1
                        good=fixed and all_roots(p,r,u,9) and all_roots(p,r,v,25)
                        hit=(y-1)%m==0 and pow(9,(y-1)//u,p)==pow(25,(y-1)//v,p)==1
                        assert good==hit
                        hits+=hit
                        un=good and (p==2 or p%4==3 and r%2)
                        assert un==(hit and y%4 not in (1,))  # p=2, or inert odd power
                        entries+=un
                        dyadic+=un and p==2
                        even+=hit and p!=2 and r%2==0
    print('finite field maps',count,'K split after extension',hits,'nonzero',entries,'at two',dyadic,'discarded odd-prime even exponents',even)

def examples():
    n1=n2=n3=0
    for j in (256,257,300,511,512,1024,4096):
        X=2**j
        m=X-1
        assert (X-1)%m==0 and m**2 * F(69,300)**2 > F(X**2,25)
        n1+=1
    for l in fk.primes_upto(16384):
        if l%4!=3 or l<7:continue
        X=1<<((l**3).bit_length()-1)
        m=l*l+l+1
        assert m<X<l**3<2*X and 2*m**6>X
        assert (l-1)*m==l**3-1 and gcd(30*m,l)==1
        assert pow(9,l-1,l)==pow(25,l-1,l)==1
        n2+=1
    for r in range(93,512,2):
        y=7**r
        m=(y-1)//6
        j=y.bit_length()-1
        X=2**j
        assert j>=256 and m%2 and m<X and m*6==y-1>=X and gcd(7,30*m)==1
        assert pow(9,(y-1)//m,7)==pow(25,(y-1)//m,7)==1
        assert m*m*F(19,20)**2>j*j*X*up(j,4)
        n3+=1
    print('two, cubes, seven',n1,n2,n3,'PASS')

if __name__=='__main__':
    constants()
    euler()
    examples()
