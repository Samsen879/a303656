"""Here: python3 -I -B -S code/walkcheck.py
Exact divisor identities, first moments and independent rational checks.
"""
import sys
from pathlib import Path
from random import Random
from fractions import Fraction as F
from math import prod,ceil
sys.path.insert(0,str(Path(__file__).resolve().parent))
from powerwalk import series,lg,constants,levels,fk,top,S,g,V0,V1
from rewalk import candidates,G,exp2,divisor
def algebra():
    # Use additive integer weights instead of logarithms for exact termwise comparisons.
    rng=Random(1367)
    n=hits=over=0
    for _ in range(1024):
        primes=rng.sample(fk.primes_upto(129)[1:],rng.randrange(1,7))
        values={q:rng.randrange(1,15) for q in primes}
        primes=sorted(primes,key=values.get)
        k={p:rng.randrange(1,4) for p in primes}
        D=prod(p**k[p] for p in primes)
        H=sum(k[p]*values[p] for p in primes)
        B=max(values.values())
        L=rng.randrange(0,11)
        if H<=L:continue
        t=rng.randrange((H-L+1)//2)
        u=t+B
        r=H-L-2*t
        assert r>0
        weight={1:(0,0,1,0)}
        for p in primes:
            z=3 if p<=31 else 1
            new={}
            for d,(a,m,b,c) in weight.items():
                for i in range(k[p]+1):
                    s=values[p]
                    new[d*p**i]=(a+i*s,m+(z-1)*s*(i>0),b*(z if i==0 else 1),
                                    c+(z+1)*s*(i>=2))
            weight=new
        def val(d):
            l,m,b,c=weight[d]
            return b*(c if c else r)
        n+=1
        main=fine=left=extra=raw=right=0
        for w,(l,m,b,c) in weight.items():
            f=0
            for p in primes:
                d=w
                while d%p==0:
                    d//=p
                    if weight[d][0]<=t:f+=values[p]*val(d)
            hits+=1
            assert f<=(l+m)*val(w)+b*c*r
            right+=f
            if l<=t:
                raw+=(H-l)*val(w)
                if not c:left+=r*r*b
            elif l<=u:
                main+=(u+L)*b*r if not c else (r+u+L)*c*b
            else:
                over+=f>0
                extra+=f
            if l<=u:fine+=max(0,m-L)*val(w)
        assert raw==right and left<=main+fine+extra
    print('additive identities',n,'terms',hits,'overflow',over,'PASS',flush=True)
def direct():
    # Lower grid for all odd integers up to 2^17, not only squarefree.
    v=0;s=[0]*18
    for w in range(1,1<<17,2):
        A=fk.factorize(w)
        m=prod((3 if p<=31 else 1)*p**(a-1)*(p-1) for p,a in A.items())
        z=sum((4 if p<=31 else 2)*((p**32).bit_length()-1) for p,a in A.items() if a>=2)
        v+=S//m
        s[w.bit_length()-1]+=z*S//(32*m)
    a,t=series()[18]
    assert a>=v
    for i in range(18):assert t[i]>=sum(s[i:])
    print('all odd',1<<16,'tails',len(s),'PASS',flush=True)
def price():
    D,T,_=constants()
    rng=Random(1372)
    n=0;eq=0;overflow=0
    for i in range(2048):
        j=rng.randrange(226,768)
        a=rng.randrange(4*G,20*j-1815)
        H0=G*j-a;H1=H0+rng.randrange(1,31)
        k,r=divmod(exp2(j)-3*a,G)
        z=rng.choice((0,1,2,3,4,6,8))
        u=k-z
        B=rng.randrange(18,65)
        K=divisor(r,z)
        t=u-B
        if u<36 or t<14:continue
        E=S*rng.randrange(5,21)
        M=F(19*K+63,20*K)
        if K>=60:M=min(M,1)
        R,W=series()[B]
        V=F(H1,G)
        Z=F('6.02')*F('1.623')*(V-t)*(10+3*F(a,G)+(u+V+B)/2)/(j*K*B)
        assert Z>0
        for e,(p,l,c) in zip(levels,candidates(j,H0,H1,u,B,K,E)):
            x,y=T[e]
            d=F(H0,G)-1-2*t-e
            assert l==G*d and p==u+e and d>0
            price=M*((x*E+y*R/d)/S+(1+p/d)*W[min(t,256)])
            price+=D[B]*(E+W[0]/d)/S+S*Z*(F('.24')+F('1.06')/d)
            assert price<=c
            n+=1
        if i<150:
            for l in [3,19,37,547,65537,2**B-5]:
                # Check integrated linear majorant for a concrete d, summing over powers.
                q=rng.randrange(1,2**min(t,64))
                term=0
                w=q*l
                while w*2**(a//G)<=2**j:
                    if w>2**u and w**G<=2**H1:
                        term+=lg(l)*((10+3*F(a,G))+lg(w))
                    w*=l
                integ=(V-t)*(10+3*F(a,G)+(u+V+B)/2)
                # Downward endpoints are needed for an independent inequality test.
                if term>integ:
                    term=0; w=q*l
                    while w*2**(a//G)<=2**j:
                        if w>2**u and w**G<=2**H1:
                            term+=F((l**64).bit_length()-1,64)*(10+3*F(a,G)+F((w**64).bit_length()-1,64))
                        w*=l
                assert term<=integ
                overflow+=1
        eq+=1
    print('integer prices',n,'parameters',eq,'power sums',overflow,'PASS',flush=True)
if __name__=='__main__':algebra();direct();price()
