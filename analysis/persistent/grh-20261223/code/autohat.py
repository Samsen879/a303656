"""Here: python3 -I -B -S code/autohat.py"""
import sys
from pathlib import Path
from math import ceil
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parent))
from complement import loglo,loghi,ehi
from capacity import pow2_hi
from moments import fk
# D, F0, mean coefficient bound on log conductor, zeta, prime powers, main excess.
data={4:(F(6),F('1.012'),F('.428'),F('.717'),F('.45'),F('.00251')),
      8:(F('11.62'),F('1.003'),F('1.069'),F('1.218'),F('.27'),F('.00063'))}
def arch():
    assert sum(F(1,i) for i in range(1,10001))-loghi(10001)>F('.577')
    for g,(D,B,M,U,C,W) in data.items():
        l=loglo(2)/g
        h=loghi(2)/g
        t=3*h/2
        c=ehi(-3*l)
        assert F(3,2)*(1+c)/(1-c)<D
        assert (ehi(t)-1/ehi(-t))/(2*t)<B
        assert (ehi(h)+ehi(-h)-2)/h**2<1+W
        assert (ehi(h/2)+ehi(-h/2))/2<F('1.01')
        for a in (0,1):
            v=-F('.577')-loglo(F('3.14159'))+D/64
            for n in range(32):
                z=n+F(1+2*a,4)
                v+=F(1,n+1)-1/z+D/(2*z*z)*(1-1/ehi(2*z/D))
            assert v<M
            w=B*(v+2*h*F('1.01'))
            if not a:assert w<U
            print('arch g a x1e9 upper no poles / with poles',g,a,ceil(v*10**9),ceil(w*10**9) if not a else '-')
def inv(a,b):
    n,r=divmod(-a,b)
    return pow2_hi(r,b)*F(2)**n
def high(g):
    h=loghi(2)/g
    b=ehi(h/2)-1/ehi(h/2)+F('.9')*ehi(3*h/8)*inv(33,8)
    c=inv(33,6)+inv(33,4)+29*inv(99,10)
    return (b+F('1.39')*c*ehi(h/2))*ehi(2*h)+F('.001')
def low(g):
    assert loghi(2)<F('.693148')
    s=[0]*(33*g)
    for p in fk.primes_upto(1<<17):
        v=(p**64).bit_length()-int(p==2)
        m=p**g
        a=m*m
        while a<=1<<(33*g):
            n=a.bit_length()-1
            for k in range(max(18*g,n-1),min(33*g,n+2)):
                if 1<<(k-1)<=a<=1<<(k+1):
                    s[k]+=v
            a*=m
    return max((v*F('.693148')/64*inv(k-4,2*g)+F('.001'),k) for k,v in enumerate(s) if v)
def check():
    assert F(3,10)*loglo(2)*29>1 and F(33,2)-F(1,8)>16
    for g in data:
        A,k=low(g);B=high(g)
        print('powers g k x1e9 low high incl .001',g,k,ceil(A*10**9),ceil(B*10**9),flush=True)
        assert max(A,B)<data[g][4]
def row(g,k,r,m):
    assert g in data and k>=18*g and r in (1,2)
    h=loglo(2)/g
    D,B,M,U,C,W=data[g]
    z=inv(k,2*g)
    P=1+(r-1)*W+U*z/h
    E=(B*(loghi(m)+M)+C)*z/h
    return P,min(P,E)
def sample():
    import hatseal
    for g in data:
        for k in range(18*g,80*g+2):
            for r in (1,2):
                for m in (3,255255,255255<<56):
                    a,b=row(g,k,r,m)
                    x,y=hatseal.row(g,k,r,m)
                    assert a<x and b<y
    hatseal.row=row
    hatseal.sample()
if __name__=='__main__':
    arch();check();sample()
