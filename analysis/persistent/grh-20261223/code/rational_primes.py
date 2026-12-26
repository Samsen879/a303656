"""Here: python3 -I -B -S code/rational_primes.py"""
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from complement import ehi,loglo,loghi,fk

def constants():
    # Lower approximation to pi via the alternating series and addition.
    def atan(n,k):return sum(F((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(k))
    pi=4*(atan(2,16)+atan(3,16))
    assert pi>F('3.14159')
    gamma=sum(F(1,j) for j in range(1,4097))-loglo(4096)
    assert 2+gamma-loglo(4*pi)<F('.047')
    a=F('.44');R=16;d=a/R
    smooth=ehi(d)*a/2+F('.047')*((1+ehi(d/2))/a+F('3.5')/R**3)+F('2.5')/R**3
    assert smooth<F('.45')
    print("gamma upper",float(gamma),"zero mass upper",float(2+gamma-loglo(4*pi)),
        "weighted error",float(smooth))
    b=F('.84')
    assert b**4<F(1,2)
    E1=F('.45')*(5-3*b)
    E2=F('.45')*(F(13,5)-F(3,5)*b/2)
    assert E1/loglo(2)<F('1.62') and E2/loglo(2)<F('1.53') and F(1,2)/loglo(2)<F('.722')
    print("dyadic remainders",float(E1/loglo(2)),float(E2/loglo(2)))

def scan():
    # Checks against actual upper-rounded prime and prime-power weights.
    # Rigorous lower logs on n by factoring into a leading bit and a
    # number in [1,2), then using integer atanh terms with interval ends.
    U=1<<64
    L=loglo(2);a=int(U*L);b=int(U*loghi(2))+1
    def ln(x):
        k=x.bit_length()-1;t=1<<k
        z=(x-t)*U//(x+t);w=z
        s=0
        for i in range(14):
            s+=w//(2*i+1)
            w=w*z//U*z//U
        # atanh remainder <(1/3)^29 / (29*(1-1/9))
        # Each downward multiplication costs < 1 unit and contracts
        # previous error by 1/3, z also loses <1 unit.
        return k*a+2*s,k*b+2*s+100000
    LMAX=22
    A=[0]*LMAX;B=A.copy();terms=[]
    cnt=0
    for p in fk.primes_upto(2**LMAX):
        k=p.bit_length()-1
        A[k]+=(U+p-1)//p;B[k]+=(U+p*p-1)//(p*p)
        f,g=ln(p)
        if p<=1000 or p%1871==1:
            assert F(f,U)<=loglo(p)+F(1,10**14)
            assert F(g,U)>=loghi(p)-F(1,10**14)
        x=p
        while x<=2**LMAX:terms.append((x,f,g));x*=p
        cnt+=1
    for k in range(16,LMAX):
        assert F(A[k]*k,U)<1 and F(B[k]*k*2**k,U)<F('.722')
    low=high=0;cnt2=0
    assert F(2*U,29*3**29)*F(9,8)+128<100000
    for x,f,g in sorted(terms+[(2**16,0,0),(2**LMAX,0,0)]):
        if x>=2**16:
            # Both endpoints of each jump, using 0.45*x^(3/4).
            z=max(abs(low-U*x),abs(high+g-U*x))
            assert (100*z)**4<(45*U)**4*x**3
            cnt2+=1
        low+=f;high+=g
    print(cnt,"rational primes",cnt2,"jumps and endpoints",LMAX-16,"dyadic intervals PASS")

if __name__=='__main__':constants();scan()
