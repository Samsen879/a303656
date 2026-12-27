"""Here: python3 -I -B -S code/primitive.py | cmp - code/receipts/primitive.txt"""
from collections import defaultdict,Counter
from fractions import Fraction as F
from math import factorial,prod,comb,lcm,gcd
from functools import lru_cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from spread import fk,fac,ds,psi,h
from rays import rays,mu
from moments import logbounds,expbounds

def constants():
    assert F(10**6,1994000)>F(501,1000)
    assert expbounds(F(69,100))[1]<F('1.994')
    assert expbounds(F(2,5))[1]<F('1.495')
    assert F('1.38')*expbounds(F('.345'))[1]<2
    assert F('1.38')/F('.54')+1<4 and logbounds(3)[0]>F('1.08')
    assert F('1.38')*F('4.01')+F(1,3)<6
    assert 4*2**39<F('4.01')*(2**39-1)
    ps=fk.primes_upto(36)[1:]
    assert 36**len(ps)<191**2*prod(ps) and 2*4*5*191<8192
    assert F('2.76')**8>2**11
    assert 2**26*(F(2**11)/F('2.76')**8)**40<1
    assert logbounds(2)[1]<F('.694') and logbounds(2)[0]>F('.693')
    for b in range(40,2049):
        assert (8*5*16*b*b*F('.694'))**2 < (1<<(b-1))
        assert F(b+1,b)**4<2
    assert F(7,3)*F('.52')**2<F('.8')**2
    assert 1+1/(39*F('.693'))<F('1.04')
    assert F('.4')/(4*(2**39-1))<F(1,2**42)
    print('logarithms, shift errors, 16b and 2^-42 PASS')
    for k in (8,12,16,160,164,200,256,400):
        # Center of k-fold convolution of the density 1/(2d/k).
        a=F('1.38')/k
        s=sum((-1)**j*comb(k,j)*(k//2-j)**(k-1) for j in range(k//2))
        c=F(s,factorial(k-1))/a
        assert F(1)/F('1.38')<=c<=1/a
        if k<30:
            val=[sum((-1)**j*comb(k,j)*(r-j)**(k-1) for j in range(r)) for r in range(k+1)]
            assert val[k//2]==max(val) and val==val[::-1]
    print('box convolution centers PASS')

def hits(N):
    M=(N-1)//2;out=set()
    for l,e in fac(M).items():
        A=l**e;H=M//A;n=l
        while 2*n<=N:n*=l
        while n<2*N:
            if (n-1)%H==0:
                out.add(n)
                assert F(abs(n-N),max(n,N))*F('4.01')*A>1
            n*=l
    return out

def scan(limit=65536):
    alt=defaultdict(set);c=Counter()
    for p in fk.primes_upto(2*limit):
        v=p;k=1
        while v<2*limit:
            for H in ds(v-1):
                if H%2==0:continue
                A=1
                while 2*A*H<limit:
                    N=2*A*H+1
                    if N>=1027 and N<2*v and v<2*N:
                        if A!=1:
                            alt[N].add(v)
                            c['ramified']+=1
                        elif v==N:c['prime' if k==1 else 'power']+=1
                        elif v==N+H:c['extra']+=1
                        else:
                            assert 1000*v<501*N or 1000*v>1994*N
                            c['outside']+=1
                    if p==2:break
                    A*=p
            v*=p;k+=1
    seen=0
    for N in range(1027,limit,4):
        assert alt[N]==hits(N)
        seen+=1
    ex=close=0
    for p in fk.primes_upto(101)[1:]:
        v=p
        while v<2**63:
            if v>2**38:
                A=1
                for a in range(1,63):
                    A*=p
                    if A>=2**62:break
                    H=v//(2*A)
                    for t in (H,H+1,1,5,7):
                        if not(t%2 and t%p) or (v-1)%t:continue
                        N=2*A*t+1
                        if not (2**39<N<2**63 and N<2*v<4*N):continue
                        assert v in hits(N)
                        ex+=1;close+=100*abs(N-v)<N
            v*=p
    print('prime power scan',seen,sorted(c.items()),'extra large tests, within 1%',ex,close)

@lru_cache(None)
def red(f,x,r):
    if r==1:return (0,0)
    return min((x[0]*a%r,x[1]*a%r) for a in range(r) if gcd(a,r)==1)

def project(f,vec):
    z={x:F() for x in rays(f)}
    for m in ds(f):
        if mu(f//m)==0:continue
        avg=Counter()
        for x,v in vec.items():avg[red(f,x,m)]+=v
        for x in z:z[x]+=mu(f//m)*avg[red(f,x,m)]*F(psi(m),psi(f))
    return z

def sq(z):return sum(y*y for y in z.values())

def testproj():
    cards=0;orth=0
    for e in (3,5,7,9,11,15,21,25,27,33,35,45,63):
        R=rays(e);assert len(R)==psi(e)
        for i in range(4):
            z={x:(j*(7+2*i)+x[1])%13-3 for j,x in enumerate(R)}
            w=F()
            for f in ds(e):
                y=Counter()
                for x,t in z.items():y[red(e,x,f)]+=t
                P=project(f,y)
                assert P==project(f,P)
                if f>1:w+=F(psi(f),psi(e))*sq(P)
                orth+=1
            assert w==sq(z)-F(sum(z.values())**2,psi(e))
        assert sum(h(f)*psi(f) for f in ds(e))<=e*e
        for C,m in ((1,1),(3,1),(1,3),(1,5),(5,3)):
            f=e
            for x in R[:4]:
                L=lcm(m,f);t=C*L
                W={((i*(L//m)+r*x[0]*(L//f))%t,(j*(L//m)-r*x[1]*(L//f))%t)
                    for i in range(C*m) for j in range(C*m) for r in range(f)}
                assert len(W)==(C*m)**2*(f//gcd(f,m))
                cards+=1
    print('orthogonal splits, mixed degrees',orth,cards,'PASS')

def primes():
    pairs=ford=exact=0
    for p in fk.inert_primes(7,9000):
        M=p//2;u,v=fk.periods(p)
        for D in ds(M):
            if D<=1:continue
            C=M//D;q=max(fac(D));r=D
            while r%q==0:r//=q
            for f in ds(r):
                if f==1 or f>45:continue
                y={x:int(pow(9,x[0]*(D//f),p)==pow(25,x[1]*(D//f),p)) for x in rays(f)}
                z=project(f,y)
                t=0
                for m in ds(D):
                    if not mu(m):continue
                    good=(D//m)%u==0 and (D//m)%v==0
                    if gcd(m,f)>1:
                        if good:assert not any(z.values())
                        ford+=1
                    elif good:t+=mu(m)
                ok=D==lcm(u,v)
                if ok:assert sum(y.values())==1
                assert all((t-ok)*a==0 for a in z.values())
                pairs+=1;exact+=ok
    print('prime-D-f groups, exact, suppressed',pairs,exact,ford,'PASS')

if __name__=='__main__':constants();scan();testproj();primes()
