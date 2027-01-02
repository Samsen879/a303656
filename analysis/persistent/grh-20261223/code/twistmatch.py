"""Here: python3 -I -B -S code/twistmatch.py | cmp - code/receipts/twistmatch.txt"""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk
from orbitmatch import phi,div,units,ram,orbits
from raygauss import modulo,lm
from complement import loglo,loghi,ehi

def constants():
    s=128
    assert 12+2*loghi(30)+loghi(4)<s/2
    assert 2*(F(1,2)+2+F(1,2)+1)==8
    assert 256*8==4096//2 and loghi(2)<F(256,128)
    assert F(1,32)+F(3,1536)<F(5,54)
    assert 256*2*3==1536
    assert loghi(5)<s/2
    assert F(18,192)<1 and F(1536,32)>5+F(1,2)
    L=1024**2
    assert L-1-loghi(2048)>=loghi(16*L)
    assert 32*ehi(-2*s/3)+4*ehi(-s)<1
    print("conductor, bad powers, sign loss and position radius PASS")

def characters(m):
    parts=[4]+[p**a for p,a in fk.factorize(m).items()]
    order=lcm(*(phi(r) for r in parts))
    # Check every finite character on every group element. The
    # tabulated column powers use only the indicated small groups.
    loc=[]
    for q in parts:
        b=next(x for x in units(q) if lm(x,q)==phi(q))
        loc.append({pow(b,j,q):j*(order//phi(q)) for j in range(phi(q))})
    freq=list(product(*(range(phi(q)) for q in parts)))
    assert len(freq)==phi(4*m)
    r=next(x for x in units(4*m) if x%4==3 and x%m==1)
    v=[[A[x%q] for A,q in zip(loc,parts)] for x in units(4*m)]
    k=units(4*m).index(r)
    signs=[sum(a*b for a,b in zip(f,v[k]))%order for f in freq]
    assert set(signs)=={0,order//2}
    for i,y in enumerate(v):
        H=[0]*order
        for f,eps in zip(freq,signs):
            a=sum(x*z for x,z in zip(f,y))%order
            H[(eps+a)%order]+=1;H[(eps-a)%order]+=1
        if i==k:H[0]-=2*phi(4*m)
        assert not any(modulo(H))
    return len(freq)**2

def prime_tests():
    ct=J=K=AP=couples=positions=0
    for m in (9,15,27,45,63,75):
        ct+=characters(m)
        for p in fk.primes_upto(6500):
            if 30*m%p==0:continue
            for a in range(1,8):
                z=pow(p,a,4*m)
                if z%m==1 and z%4==3:
                    J+=1;assert a%2
            if p%m!=1 or p%4!=3:continue
            AP+=1
            h,g=fk.periods(p);M=p//2
            for n in div(m):
                if n==1:continue
                A=1
                for i,j,t,a,b in orbits(n):
                    if t==1:continue
                    y=pow(3,a,p)*pow(5,b,p)%p
                    r=(p-1)//fk.order(y,p)
                    A+=ram(t,r%t)
                    K+=1
                assert A==n*n*int((M//lcm(h,g))%n==0)
                positions+=1
                couples+=int(A!=0)
    print("character evaluations",ct,"odd surviving powers",J,"inert primes by modulus",AP,"PASS")
    print("directions",K,"joint zeros",couples,"of",positions,"PASS")
if __name__=='__main__':constants();prime_tests()
