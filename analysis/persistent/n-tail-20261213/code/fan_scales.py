# python3 -I -B -S code/fan_scales.py
"""Check scale inequalities with large exponents, and arithmetic at small exact orders."""
from collections import Counter,defaultdict
from decimal import Decimal,localcontext
from math import gcd,lcm,log,prod,ceil
from random import Random

C=Counter()
def scales(x):
    with localcontext() as ctx:
        ctx.prec=70;ctx.Emax=2000000000;ctx.Emin=-ctx.Emax
        U=Decimal(10)**x; K=U**100000
        # Reduced lower bounds. We keep ln D=K in all additive terms.
        D=U**1000000
        assert K>1000000*U.ln()*10**7
        for b in [U**100/2,U**100]:
            for q in (U**8000,5*U**8000):
                J=D/(2*q*b**3*U**20)
                c=D/U**10
                assert J>10*U**5000
                R=D*U**11/q
                for u in (U**43000,5*U**43000):
                    d={}
                    for w,j in [(q,46001),(q*u,24501)]:
                        T=U**103*D/(w*K).sqrt()
                        N=D**2/(w*K)
                        assert T>=1000*14*b*D/K and T>=100*N.sqrt()
                        assert 2*T<=D/(2*w)
                        d[w]=54*T
                        assert 6*D**Decimal('.75')<c
                        f=2*D**2/w
                        r=f/c
                        assert r<=R*q/w
                        top=f+(r+N)*2*(21*b**3).ln()
                        assert 100*top/(b**3*27*T)<=D*U**j
                        if w==q:
                            assert 200*top/(b**3*J)<=D*U**21
                            S=D*(2*K.ln()+1)*10**6/K+40*K+D/U**100000
                            assert S<=D/U**90000
                        C["table"]+=1
                    assert 2*d[q]+2*u*d[q*u]+2*U**44000*d[q]<J/10
                    assert (4*D**2/q/J)*(5000*U.ln()/Decimal(2).ln()+2)<D*U**322
                    for t,y in ((1,334),(U**670,1004)):
                        assert 100*t*b*q*7<K
                        assert 2*(D*U**322*t+R)/c<=U**y
                        C["kernels"]+=1
                    h=D*U**21;hp=D*U**24501
                    deg=10**6*(R/u.sqrt()+R/b**4)
                    height=10**6*(R*(2*u**2).ln()+b**3*hp/u+(h*hp/u).sqrt()+h/b)
                    deg+=8*U**11*u+44800*R*q*u/(K*b**3)
                    height+=4*U**11*u
                    assert deg<=D/(q*U**387)
                    assert height<=D/U**77
                    assert 2*b*h/(q*U**2000)<D/(q*U**1800)
                    assert 2*J*b**3*q*130<D/U**19
                    C["budget"]+=1

def primepowers(Y):
    mark=bytearray(Y+1)
    buckets=defaultdict(list)
    for p in range(2,Y+1):
        if mark[p]:continue
        for a in range(p,Y+1,p):mark[a]=1
        if p<=5:continue
        t=1
        for ell in (3,5):
            while (p-1)%(t*ell)==0:t*=ell
        if any(pow(r,t,p)!=1 for r in (9,25)):continue
        for ell in (3,5):
            while t%ell==0 and all(pow(r,t//ell,p)==1 for r in (9,25)):t//=ell
        d=t;z=1
        while t%3==0:t//=3;z*=3
        buckets[1<<(d-1).bit_length(),3 if z>=t else 5].append((p,d))
        C['prime']+=1
    for (D,ell),L in buckets.items():
        assert all(D<2*d<=2*D for p,d in L)
        w=1
        while all(d%w==0 for p,d in L):
            R=defaultdict(set)
            for p,d in L:
                e=d//w
                assert all(pow(r,w*e,p)==1 for r in (9,25))
                assert all(any(pow(r,w*(e//k),p)!=1 for r in (9,25))
                           for k in (3,5) if e%k==0)
                # All simultaneous power directions and one exact lift modulus.
                for i in range(-4,5):
                    for j in range(-4,5):
                        if i==j==0:continue
                        if pow(9,w*i,p)*pow(25,w*j,p)%p==1:R[i,j].add(p)
                a=gcd(pow(9,d,p**5)-1,pow(25,d,p**5)-1,p**5)
                assert a>1
                assert gcd(pow(9**w,e,p**5)-1,pow(25**w,e,p**5)-1,p**5)==a
                C['power']+=1
            for (i,j),S in R.items():
                x,y=w*i,w*j
                assert (9**max(x,0)*25**max(y,0)-9**max(-x,0)*25**max(-y,0))%prod(S)==0
                assert len(S)*log(D/2)<=6*w*max(abs(i),abs(j))
                C['direction']+=1
            w*=ell

def dyadic():
    rng=Random(52143)
    for J in [100,1000,5000]:
        for t in range(30):
            f=[];s=0
            for i in range(2*J+1):
                s+=rng.getrandbits(rng.randint(0,48))
                f.append(s)
            size=J//4
            A=[2**i for i in range(size.bit_length()+1)]
            assert all(sum(f[i]-f[i-a] for i in range(J,2*J+1))<=a*s for a in A if a<=J)
            good=min(range(J,2*J+1),key=lambda i: max((f[i]-f[i-a])/a for a in A))
            assert all(J*(f[good]-f[good-a])<=2*a*len(A)*s for a in range(1,size+1))
            C['dyadic']+=1

if __name__=='__main__':
    for x in (100,180,300):scales(x)
    primepowers(300000)
    dyadic()
    print(C)
