"""Here: python3 -I -B -S code/indexscale.py"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import prod,isqrt,comb,gcd,lcm,ceil
from functools import lru_cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,fac,divisors,logbounds

def check_constants():
    assert F('.693')<logbounds(2)[0]
    assert F(11,4)<4*F('.693')
    assert (F(18,100))**2*32>1
    assert F('1.8')*F('.693')*(1-F('.18'))>1
    assert 8/(5*F('.693')*(1-F(5,64)))<3
    high=F('14.4')/32/(1-F(5,64))
    low=F(3*64**3,2**32)
    cost=F(64*(4*(2**32+1)+68),2**64)
    assert high+low+cost<F(1,2)
    assert F(3*65**3,64**3) < 3*F('1.41') and F('1.41')**2<2
    assert F(7,65)<F('.11') and 6<=F('.11')*64
    assert F(1,2*64)+F('.38')<=F('.39')
    for t,d,f in [('.78','1.3','.03'),('.38','2.65','.05')]:
        assert F(t)*F(d)>1
        assert F(65,64)/(F(t)*64)+F(64*(64+8*64),2**64)<F(f)
    assert F(64**2*65,2**64)<F('.001')
    assert F(20,2**20*38)+F(2,2**18*38)<F('.000000703')
    print('histogram overhead j/L at most',ceil(10**9*(high+low+cost)),'x1e-9')
    for L in range(64,4097):
        j=1<<L;R=L-2*(L-1).bit_length()
        for i,r,g in [(2,R,F('.03')),(4,R//2,F('.05'))]:
            assert i**r*L*L<=j
            assert F((L+1)*(i**r-1),r)+(64+8*L)<(g-F('.001'))*j/L
            assert F(L,r)<(F('1.3') if i==2 else F('2.65'))
    print('power and moment margins L=64..4096 PASS')
def thresholds(L,a):
    t=(1-F(5,L))/a
    m=F(1,3)+t/6
    linear=(1-F('1.3')/L)*m-F('.54')/L
    def q(z):
        return max(((1-F('2.65')/L)*m+z-F('1.06')/L)/(2+z-t),
                   (z-F('1.06')/L)/(2+z-t*(2-F('2.65')/L)))
    out=[linear,*[max(linear,q(z)) for z in (F('.5'),F('.9'),F(1))]]
    return [int(10000*x) for x in out]
def table():
    print('L a linear z=.5 z=.9 z=1, exponents down x1e4')
    for L in (64,128,224,256,1024,65536):
        for a in (1,2,4,8):
            print(L,a,*thresholds(L,a))
    for L in range(64,512):
        for a in (1,2,4,8):
            assert all(x<=y for x,y in zip(thresholds(L,a),thresholds(L+1,a)))
    assert thresholds(64,1)==[4686,6961,8072,8233]

def invF(u):return F(1,prod(l*k*(k+1) for l,k in fac(u).items()))

@lru_cache(None)
def hist(u):
    d=Counter()
    for l,k in fac(u).items():d[l.bit_length()-1]+=k
    val=prod(comb(2**(b+1)//b+k-1,k) for b,k in d.items())
    return tuple(sorted(d.items())),val

@lru_cache(None)
def basic(j,u):
    return (F(1,j*u)+invF(u)/j+F(1,2**(4*(isqrt(j-1)+1))*hist(u)[1]))/3

@lru_cache(None)
def pi(j,u):
    return (basic(j,u)+sum(basic(j,d)*d for d in divisors(u))/(j*u))/2

def I(r):return prod((F(4,3) if p<=31 else F(2))for p in fac(r))
def tau(m):return prod(a+1 for a in fac(m).values())

def sample():
    splits=rows=primes=records=0
    for j in range(6,17):
        X=2**j
        h=Counter(hist(u)[0] for u in range(1,X,2))
        assert all(v<=prod(comb((2<<b)//b+k-1,k) for b,k in d) for d,v in h.items())
        assert len(h)<=2**(4*isqrt(j-1)+4)
        assert sum(pi(j,u) for u in range(1,X,2))<=1
        records+=len(h)
        a=defaultdict(list);s=Counter();vals=Counter()
        for p in fk.inert_primes(X+1,2*X):
            primes+=1
            m=p//2
            h,g=fk.periods(p);D=lcm(h,g);n=gcd(h,g)
            C=m//D;q=fk.top_prime(p);r=D
            while r%q==0:r//=q
            c=pi(j,C)*C
            def amp(d):
                v=F(min(d**3,isqrt(X)),16)
                return v
            b=sum(pi(j,u)*amp(u) for u in divisors(C))
            h2=F()
            for u in divisors(m//h):
                for v in divisors(m//g):
                    d=lcm(u,v)
                    z=F(min(d*u*v,isqrt(X)),16)
                    h2+=pi(j,d)*z/tau(d*d)
                    vals[u,v]+=z
                    splits+=1
            W=max(c,(b+h2)/2)
            s['C']+=c;s['U']+=b;s['M']+=h2;s['W']+=W
            a[q].append((r,c,m))
            for u in (C,m//h,m//g):
                assert pi(j,u)>=F(1,6*j*u)
            assert I(r)*tau(r)<=tau(m)**2
        assert all(v<=X for v in vals.values()) and all(s[z]<=X for z in ('C','U','M')) and s['W']<=2*X
        for q,g in a.items():
            for r,_,_ in g[:100]:
                schur=sum(I(lcm(r,t))*gcd(r,t)*c/m for t,c,m in g)
                assert schur<=I(r)*tau(r)*F(j*j,q)
                rows+=1
    print('dyadic sample n, histograms, divisibility checks, Schur rows',primes,records,splits,rows)
    for k in (2,4):
        for R in range(2,10):
            for e in range(1,48):
                assert comb(k+e-1,e)**R<=comb(k**R+e-1,e)
    print('ordered factor counts PASS')

if __name__=='__main__':check_constants();table();sample()
