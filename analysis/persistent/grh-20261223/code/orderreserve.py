"""Here: python3 -I -B -S code/orderreserve.py | cmp - code/receipts/orderreserve.txt"""
from math import gcd,lcm,prod,ceil,isqrt
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk
from sparsedirections import exactorder

def I(l):
    return F(4,3) if l<=31 else F(2)

def kap(q):
    return F(4,3) if q<=31 else F(1)

def smooth(q):
    return fk.primes_upto(q-1)[1:]

def price(b):
    return prod(I(l)for l in fk.factorize(b))/F(b)

def local(l,m):
    if m==1:return 1+I(l)/(l-1)
    return 1+I(l)*F(3*l-1,(l-1)**2)

def mu(l,k,m):
    if not k:return F(1)
    h=F(1)if m==1 else k+1+F(2,l-1)
    return I(l)*h*F(l,l-1)/l**k/local(l,m)

def weight(b,m):
    return prod(mu(l,k,m) for l,k in fk.factorize(b).items())

def algebra():
    n=comps=rows=0
    for l in (3,5,7,11,37,103,65537):
        for k in range(7):
            for m in (1,2):
                v=sum(F(1,l**max(a,b))*(I(l) if a or b else 1)
                    for a in range(k,20)for b in range(20 if m==2 else 1))
                main=mu(l,k,m)*local(l,m)
                assert v<=main and main-v<=F(100,l**20)
                if k:assert mu(l,k,m)<=I(l)*(1 if m==1 else k+1)/l**k
                n+=1
    for q in (3,5,7,11,13,17):
        ls=smooth(q)
        R=[prod(l**a for l,a in zip(ls,x))for x in product(range(3),repeat=len(ls))]
        rows+=len(R)
        den=sum(range(1,len(R)+1))
        batches=[{r:F(i+1,den)for i,r in enumerate(R)}, {1:F(1,4),R[-1]:F(3,4)} if q!=3 else {1:F(1)}]
        cc={lcm(r,s):price(lcm(r,s))for r in R for s in R}
        marg={r:sum(cc[lcm(r,s)] for s in R)for r in R}
        for W in batches:
            assert sum(W.values())==1
            for m in (1,2):
                L=prod(local(l,m)for l in ls)
                one={b:v/weight(b,m) for b,v in W.items()}
                A={r:sum(w for b,w in one.items()if r%b==0)for r in R}
                assert sum((cc[r] if m==1 else marg[r])*A[r] for r in R)<=L
                if m==2:
                    # Independently sum the kernel using directed rounding of the square roots.
                    B={r:F(isqrt(A[r].numerator*2**112//A[r].denominator)+1,1<<56)for r in R}
                    assert all(B[r]**2>A[r] for r in R)
                    total=sum(cc[lcm(r,s)]*B[r]*B[s]for r in R for s in R)
                    assert total<=L*(1+F(1,1<<36))
                    comps+=len(R)**2
    print('local factors, low rows, pair checks',n,rows,comps)

def upper(l,k,b):
    # Upper dyadic for l^(-k/8).
    scale=1<<b
    v=isqrt(isqrt(isqrt(scale**8//l**k)))
    assert v**8*l**k<=scale**8<(v+1)**8*l**k
    return F(v+1,scale)

def real():
    p0=3**1278
    def floorlg(y):
        v=y.numerator.bit_length()-y.denominator.bit_length()
        return v-int(y<F(2)**v)
    for n in (2802785,): # j=2048, p and C from sparsedirections.py
        M=p0*n;p=2*M+1
        t=[3]+list(fk.factorize(n))
        D=lcm(*(exactorder(a,p,M,t)for a in (9,25)))
        assert D==M
        q=max(t);r=D//q
        ls=smooth(q)
        Z=1+sum(F(1,l)for l in ls)+F(1,q)
        assert q==181 and r%3**1278==0
        R=(r.bit_length()-1).bit_length()
        assert 2**(1<<R)>=r and 2**(1<<(R-1))<r
        w=F(1,2**R*(R+1)*(R+2))
        # Tilt s=3/4 and 1/2 (two exact grid candidates).
        for v in (4,6):
            P=Q=1
            for l in ls:
                a=upper(l,8-v,48);b=upper(l,8-v//2,48)
                P*=1+I(l)*a/(1-a)
                Q*=1+I(l)*((1+b)/((1-b)*(1-a))-1)
            x=isqrt(isqrt(isqrt(r**v)))
            assert x**8<=r**v<(x+1)**8
            lin=F(q,2*2**18)/(q*kap(q)*Z**2)*w*x/P
            sq=F(q*q,4*2**32)/(q*kap(q)*Z**2)*w*w*x/Q
            print('n q 8s lg lower linear and quadratic',n,q,v,floorlg(lin),floorlg(sq)//2)
            assert lin>2**940 and sq>2**900
        b=3**1278
        for m in (1,2):
            L=prod(local(l,m)for l in ls)
            # All mass on one divisor, then all masses 1/(k(k+1)) on its powers.
            val=F(q**m,2**(m*(1+(18 if m==1 else 16))))/(q*kap(q)*Z**2*L*weight(b,m))
            print('m, lg lower single and distributed',m,floorlg(val)//m,floorlg(val/(1278*1279))//m)
            assert val>(1<<(920*m))*1278*1279

def numbers():
    left=F('.101319824399')-F(5,1<<18)-F(1,1<<16)
    assert left>F('.101285492123')>F('.101275996229')
    assert F('.101285492123')+F('.000001845')/2==F('.101286414623')
    print('after both, floor x1e18',int(left*10**18))

if __name__=='__main__':
    numbers()
    algebra()
    real()
    print('PASS')
