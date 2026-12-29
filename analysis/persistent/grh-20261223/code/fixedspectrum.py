"""Here: python3 -I -B -S code/fixedspectrum.py | cmp - code/receipts/fixedspectrum.txt"""
from fractions import Fraction as F
from math import ceil,lcm,gcd,isqrt,prod
from itertools import product
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from liftpower import ds,phi,logbounds,fk,expbounds

def constants():
    j=256
    X=2**j
    a,b=logbounds(2)
    assert 24*b*j*(2048*j)**2<X
    assert F(257,256)**3<2
    assert F(5,2)*(logbounds(18)[1]+2*j*a)<6*j*a
    assert 2*expbounds(F(1,40))[1]-expbounds(-F(1,40))[0]<F(6,5)
    assert b+F(1,40)<=1
    assert (F(6,5)+F(1,X))/(2*(1-F(1,isqrt(X)))) < F(11,10)
    assert F(11,10)/isqrt(X)<a*j/4
    assert 4<X**4*a*j
    print('24VT^2/X x1e60 up',ceil(24*b*j*(2048*j)**2*10**60/X))

def layers():
    n=count=0
    for m in range(1,252,2):
        for u,v,e in product(ds(m),ds(m),(1,2)):
            # Test splitting off all 3- and 7-primary components.
            u0,v0=(max(k for k in ds(r) if gcd(21,k)==1)for r in (u,v))
            lengths=Counter(lcm(u//gcd(u,a),v//gcd(v,b),c+1)
                   for a,b,c in product(range(u),range(v),range(e)))
            actual=[]
            for h,N in lengths.items():
                t=h//gcd(2,h)
                assert N%phi(t)==0
                total=sum(prod(phi(q**a)-(phi(q**(a-1)) if t%(q**a) else 0)
                           for q,a in fk.factorize(d).items())
                          for d in ds(m) if d%t==0)
                assert total==phi(m)
                if gcd(t,21)>1:actual.append(total*N)
            assert sum(actual)==e*phi(m)*(u*v-u0*v0)
            n+=1;count+=sum(lengths.values())
    print('layers W, individual elements',n,count)

def early():
    j=16;X=2**j
    V=logbounds(2)[0]*j
    total=F();n=same=additional=0
    for D,l in [(15,2333),(21,1669),(33,1307)]:
        p=2*D*l+1
        assert fk.is_prime(p) and fk.is_prime(l) and fk.periods(p)==(D*l,D*l)
        assert X<p<2*X and 3*l<X and 2*l**6>X and p%4==3
        e=l*pow(l,-1,2*D)
        assert all(pow(x,(p-1)//l,p)!=1 and pow(x,e*((p-1)//l),p)==1 for x in (9,25))
        for m in (l,3*l,l*l,3*l*l,9*5*7*11):
            for u,v,i in product(ds(m),ds(m),(1,4)):
                if m%p==0:continue
                for r in range(1,15):
                    z=p**r-1
                    ans=[]
                    for M,ex in ((D*l,1),(D,e)):
                        val=(z%lcm(i,m,u*M,v*M)==0)
                        assert val==(z%lcm(i,m)==0 and pow(9,ex*(z//u),p)==1 and
                                     pow(25,ex*(z//v),p)==1)
                        ans.append(val)
                    if (u*v)%l:
                        assert ans[0]==ans[1];same+=1
                    if ans[0]!=ans[1]:
                        assert ans==[False,True];additional+=1
                    n+=1
        alpha=(F(6,5)*X+1)/(2*l*l*(l-1)*isqrt(X))
        assert alpha<V/(4*isqrt(X))
        total+=(F(l,2*isqrt(X)))**2
    assert total>F(99,100)*isqrt(isqrt(X))
    print('local tests, fixed, increased',n,same,additional)
    print('sum l^2/(4X), comparison at j=16',total,F(99,100)*isqrt(isqrt(X)))

if __name__=='__main__':
    constants();early();layers();print('PASS')
