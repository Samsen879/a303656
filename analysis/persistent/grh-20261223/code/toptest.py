"""Here after bash code/toploss.sh 15 4 test: python3 -I -B -S code/toptest.py"""
from fractions import Fraction as F
from math import ceil,isqrt,gcd,lcm,prod
from pathlib import Path
from collections import Counter
from itertools import product
import csv,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from risecheck import fk,divisors,sqdown,sq,phi
from topprice import mu,tau,radii
def small():
    R,u=15,4
    n=68*u
    S=1<<44;Z=1<<116;grid=1<<32
    T=[int(not i and gcd(2*a+1,R)==1)*Z for i in range(n+1) for a in range(R)]
    W=[0]*len(T);W[1]=Z
    rec=iter(csv.reader(open('.work/toploss_15_4_test.csv')))
    assert next(rec)==['loss','15','251','4',str(1<<150),*map(str,radii)]
    amax=bmax=ct=0
    for p in fk.primes_upto(101):
        if p<3:continue
        b=(p**u).bit_length()
        I=F(4,3) if p<=31 else F(2)
        g=isqrt(grid*grid//p)
        c=I*(1-I*g/(grid*p))**2/(1-I/p)
        m=ceil(grid*c)
        assert 0<m<=4*grid
        coeff=F(m,grid)
        z=F(g+1,p*grid)
        assert z*z>F(1,p**3)
        x=F(1,p)
        wt=F(1);mt=F(1);wt0=1
        out=T.copy();mass=W.copy()
        for j in range(1,90):
            wt*=z;mt*=x;wt0=wt0*p%R
            a0,d0,m0=int(wt*Z),int(wt*I*Z),int(mt*coeff*Z)
            if not (a0 or d0 or m0):break
            for a in range(R):
                t=(a*wt0)%R;v=a0 if not a%p and not R%p else d0
                for i in range(n+1):
                    out[i*R+a]+=v*T[max(0,i-j*b)*R+t]//Z
                    mass[min(n,i+j*b)*R+t]+=m0*W[i*R+a]//Z
        T,W=out,mass
        if p not in (3,5,13,43,101):continue
        for i in range(n+1):
            for a in range(R):
                tag,*r=next(rec);q,y,h,w,t=map(int,r)
                assert tag=='step' and (q,y,h)==(p,i,a)
                dw=w*Z-W[i*R+a]*S;dt=t*Z-T[i*R+a]*S
                assert 0<=dw<10**5*Z and 0<=dt<10**5*Z
                amax=max(amax,dw);bmax=max(bmax,dt);ct+=1
    assert next(rec,None) is None
    print('cells and gaps /2^44 ceil',ct,-(-amax//Z),-(-bmax//Z))
def inflation(p):return F(2) if p>31 else F(4,3)
def coefficients():
    # Check diagonal/kernels by a direct divisor sum (formal radical coefficients).
    ct=0
    for d in range(1,2049,2):
        D=fk.factorize(d) if d>1 else {}
        scale=F(d,prod(map(inflation,D)))
        a0=a2=F(0);a1=Counter()
        for e in divisors(d):
            f=fk.factorize(e) if e>1 else {}
            ref=F(e,prod(map(inflation,f)))
            t=ref;u=ref*e
            v=F(1)
            for p,k in f.items():
                I=inflation(p)
                a=(I if k==1 else F(1))/p
                t*=1-a;u*=1-a/p
                z=sqdown(F(1,p))
                assert (1-a*z)**2>=(1-a)*(1-a/p)
                assert (1-a*z)**2/(1-a)<=(1-I*z/p)**2/(1-I/p)
                v*=1-a*z
            assert ref**2*e*v*v>=t*u
            a0+=t;a2+=u
            for s in divisors(e):
                if any(s%(p*p)==0 for p in f):continue
                rad=e//s;g=1
                for p,k in f.items():g*=p**((k-int(not s%p))//2)
                z=prod(inflation(p) for p in f if rad%p==0)
                a1[rad//(g*g)]+=(-1)**sum(s%p==0 for p in f)*F(g*rad,z)
            ct+=1
        assert a0==scale and a2==d*scale
        g=prod(p**(k//2) for p,k in D.items())
        assert {t:y for t,y in a1.items() if y}=={d//(g*g):scale*g}
    print('kernel divisor terms',ct)
def samples():
    ct=Counter()
    for p in fk.inert_primes(7,1<<18):
        q=fk.top_prime(p);M=p//2
        if q<7 or max(fk.factorize(M))!=q:continue
        h,g=fk.periods(p);D=lcm(h,g)
        L=M*M//(h*g)
        if gcd(h,g)%q==0:continue
        ct['top']+=1
        assert L%q==0
        if L==q:ct['first']+=1
        if p>80000:continue
        r=M
        while not r%q:r//=q
        s=sq(F(L*L*p,M*M))
        for d in divisors(r):
            f=M//(q*d)
            u,v=gcd(h,d),gcd(g,d)
            a=F(L*u*v,M*d)
            assert a<=F(L,q*f)
            ct['divisors']+=1
            if not (p<=40000 and q<=251):continue
            for y in (1,p//2,p-1):
                par=((ct['fibres']//2)%2,ct['fibres']%2)
                pts=fk.fibre(p,par,y)
                count=Counter((i%u,j%v) for i,j in pts)
                moment=F(L*L*u*v*sum(c*c for c in count.values()),d*M*M)
                mean=F(L*len(pts),M)
                for rad in (1,3,5):
                    w=min(F(1),tau/s,sqdown(mu*q*rad/((F(1,2)+s)*L)))
                    z=w*w*(moment-mean*mean/d)
                    assert 0<=z<=phi(tau,mu,w*w*mean*a/mu)
                    assert z<=phi(tau,mu,0)+mu*rad/f
                    ct['tests']+=1
                ct['fibres']+=1
    print('labels and local tests',sorted(ct.items()))
if __name__=='__main__':
    small();coefficients();samples()
