"""Here: python3 -I -B -S code/orderbins.py | cmp - code/receipts/orderbins.txt"""
from pathlib import Path
import sys
from fractions import Fraction as F
from itertools import product,permutations
from math import prod,gcd,lcm
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parent))
from primeindex import fk,fac,phi,mu,logbounds
from productsieve import characters

def constants():
    L,Z,H,S,T=map(F,(".455",".0449",".409",".0452",".246"))
    eta=F(1,10**6)
    assert L+Z==F(".4999") and Z<S<H<L
    assert F(".5001")-4*S>F(".3191") and F(".49991")+4*S+F(".3191")<1
    assert T-Z-F(".0002")>F(".200") and F(1)/(F(".499")*F(".3191"))<F("6.29")
    assert F("48.3")*2*eta**2/F(".408")**2<eta
    assert F(16,2**18*200)<F(4,10**7)
    alpha=(1+10*eta)*(1+eta)*logbounds(F(".5001")/(H-eta),95)[1]/F(".24999")
    beta=F("6.31")*F(".04521")**4/prod(F(".200")-i*S for i in range(4))
    assert alpha<F(".805") and beta<F(".121")
    assert (1-eta)*(1-3*eta)-F(".806")-F(".1222")*(1+eta)>F(".07")
    assert F(".07")/23>F(".003")
    assert F("6.31")*F("1.5")*4<100
    print('ceil x1e9 (1885), (1887)', *(1+int(v*10**9) for v in (alpha,beta)), 'PASS')

def sieve():
    nterms=nchars=ntests=0
    for K in [15,45,75,105,255]:
        for z in [8,13,24,43,53]:
            ds=[a for a in range(1,z+1) if mu(a) and gcd(2*K,a)==1]
            G=sum(F(1,phi(d)) for d in ds)
            assert G>=F(phi(2*K),2*K)*logbounds(z)[1]
            weights={d:d*sum(F(mu(v//d)*mu(v),phi(v)) for v in ds if not v%d)/G for d in ds}
            assert weights[1]==1 and max(map(abs,weights.values()))<=1
            i,j=37,215
            def n(t):return sum((2*K*(2*m+1)+1)%t==0 for m in range(i,j))
            base=score=0
            for a,b in product(ds,repeat=2):
                t=lcm(a,b)
                assert abs(n(t)-F(j-i,t))<=1
                base+=weights[a]*weights[b]/t
                score+=weights[a]*weights[b]*n(t)
                nterms+=1
            hits=[m for m in range(i,j) if fk.is_inert(2*K*(2*m+1)+1)]
            assert score>=len(hits) and base*G==1
            assert score==sum(sum(weights[t] for t in ds if (2*K*(2*m+1)+1)%t==0)**2 for m in range(i,j))
            ntests+=1
        # productsieve.characters has the fixed factor 6, absorb the remaining factor into v.
        axes=[[31,37,41,43],[5,7,11],[13,17,19],[K*v//3 for v in range(1,18,2)]]
        for b in (1,7,11,13,17,23,29,77,91,143,187):
            if gcd(2*K,b)>1:continue
            exact=sum((6*prod(t)+1)%b==0 for t in product(*axes))
            nchars+=characters(b,axes,exact)
    print('one-root sieves, pairs, characters',ntests,nterms,nchars,'PASS')

def moments():
    # Upper and lower integral surrogates for the logarithmic mass are not needed.
    # Test the exact combinatorial inequality for positive integer weights.
    n=good=visits=0
    for b in range(1,30001,2):
        f=fac(b)
        v=[p.bit_length() for p in f if p<=97]
        M=sum(v);Y=max(v,default=0)
        n+=1
        if M<=3*Y:continue
        lower=prod(M-i*Y for i in range(4))
        a=list(permutations(range(len(v)),4))
        exact=sum(prod(v[i] for i in r) for r in a)
        assert 0<lower<=exact
        good+=1;visits+=len(a)
    print('factorial rows, positive, terms',n,good,visits,'PASS')
    assert good

def positions():
    for K in [15,45,255]:
        P=17 if K==255 else 1
        hits=high=linear=kept=ind=unequal=0
        histogram=Counter()
        for ell,d in product([59,61,67,71,73,79,83,89,97],[7,11,13]):
            m=K*ell*d
            # For e<=1501 a factor >47 occurs at most once, even with multiplicity.
            for e in range(1,1502,2):
                p=2*m*e+1
                if not fk.is_inert(p):continue
                hits+=1
                if max(fac(e),default=1)>47:high+=1;continue
                R=K*d*e
                q=max(fac(R))
                if e%d==0 or gcd(e,P)>1 or q<=17 or R%(q*q)==0:continue
                assert 17<q<=47<ell and lcm(ell,R)==ell*R
                h,g=fk.periods(p)
                A,B=p//2//h,p//2//g
                assert (gcd(A,ell)==1)==(pow(9,R,p)!=1)
                n=p//2
                for s in (3,5,q):
                    t=n//s
                    root=next(pow(a,2*t,p) for a in range(2,p) if pow(a,2*t,p)!=1)
                    inv={pow(root,i,p): i for i in range(s)}
                    assert len(inv)==s
                    x,z=inv[pow(3,2*t,p)],inv[pow(5,2*t,p)]
                    assert (x==0)==(A%s==0) and (z==0)==(B%s==0)
                    for a,b in ((1,0),(0,1),(1,-1),(2,3),(-5,1)):
                        f=pow(9,a,p)*pow(25,b,p)%p
                        assert (pow(f,t,p)==1)==((a*x+b*z)%s==0)
                        linear+=1
                kept+=1
                if max(A,B)>13 or gcd(A*B,P)>1:continue
                ind+=1;unequal+=A!=B
                assert h%ell==g%ell==0 and lcm(h,g)==ell*(R//gcd(A,B))
                histogram[A,B]+=1
            for v in range(1,1501//47+1,2):
                for s in fk.primes_upto(1501//v):
                    if s>47 and fk.is_inert(2*m*v*s+1):high-=1
        assert high==0 and ind>unequal>0
        print('K, primes, q kept, small indices, unequal, classes, mixed',K,hits,kept,ind,unequal,len(histogram),linear,'PASS')
if __name__=='__main__':
    constants()
    sieve()
    moments()
    positions()
