# python3 -I -B code/power_filtration.py
"""Colour doubling components, compute local lengths, and test filtered norm charges."""
from math import gcd,lcm,prod
from itertools import product,combinations
from pathlib import Path
from collections import Counter
from fractions import Fraction as R
import sys
import sympy as s
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fractional_packets import tot,fac,fk
from nilpotent_contacts import fee,b
from branch_height import span_ideal
from tangent import val
C=Counter()
X,Y=s.symbols('X Y')

def pull(f,n=2):return f.subs({X:X**n,Y:Y**n})
def mu(f):
    z=s.Poly(f,Y).shift(25)
    assert not z.is_zero
    return min(i for (i,),a in z.terms() if a)
def terms(f):
    return {k:int(v) for k,v in s.Poly(f,X,Y).shift_list([9,25]).terms()}
def colour():
    # Chains in separate axes, a mixed doubling chain and an irrelevant cycle.
    h=3*(X-81)-7*(Y-625)
    for T in [[X-9,X-81,X-9**4,Y-25,Y-625],
              [X-81,Y-25,Y-625,h,pull(h)],
              [X-9,Y-25,h,pull(h),X-1,Y-1],
              [X-9,X-81,Y-625,Y-25**4,h]]:
        for i in T: assert s.Poly(i,X,Y).is_irreducible
        E=[(i,j) for i in T for j in T if s.rem(pull(j),i,X,Y)==0]
        C['self']+=sum(i==j for i,j in E)
        assert len(set(i for i,j in E))==len(E)
        d={}
        def assign(i,c):
            if i in d:
                assert c==d[i];return
            d[i]=c
            for j,k in E:
                if i==j and j!=k:assign(k,1-c)
                elif i==k and j!=k:assign(j,1-c)
        for i in T:
            if i not in d:assign(i,0)
        for q in (1,2):
            U=[prod(pull(i,1+(d[i]^a))**(q if j%2 else 1) for j,i in enumerate(T))
               for a in [0,1]]
            L=s.gcd(*U);assert L.subs({X:9,Y:25})!=0
            F,G=[s.cancel(v/L) for v in U]
            assert s.gcd(F,G).is_number
            z=s.resultant(F,G,X)
            bounds=[];H=list(map(terms,[F,G]));order=mu(z)
            for k in (1,3,6,10):
                I=b(k)-len(span_ideal(H,k-1))
                assert I<=order
                bounds.append(I)
                C['length']+=1
                C['positive length']+=int(I>0)
            assert sorted(bounds)==bounds
            C['nontrivial gcd']+=int(not L.is_number)

def norms():
    # F=(X^h-1)^m * product (X^(ht)-9^(hr))^a_r, similarly for G and 25.
    # In the local ring at the j/t-th power these have respective orders a_j,c_j.
    # The leading coefficient of every greedy pivot is univariate in one radical.
    for p in fk.inert_primes(7,45):
        h,g=fk.periods(p);n=lcm(h,g)
        for m,t,K in product((1,2,3),(1,3,5,7,9),(1,3,5,8)):
            if gcd(t,p*n)>1:continue
            for T in (t,t+1,2*t+1):
                z,w=[m+1,2,1,0],[m+2,1,1,0]
                rows=set();J=[];vp=0;cost=0
                for l,(a,c) in enumerate(zip(z,w)):
                    j=T+l
                    A={(u,v) for u in range(K) for v in range(K-u) if u>=a or v>=c}
                    B=A-rows;rows|=A
                    for e,base,orders,r in [(h,9,z,sum(u>=a for u,v in B)),
                                              (g,25,w,sum(u<a for u,v in B))]:
                        if not r:continue
                        # Exact absolute norm per angular conjugate from Q(9^(1/t),25^(1/t)).
                        q=gcd(t,e*j)
                        res=(base**(e*j//q)-1)**(q*t*m)
                        D=prod((j*e*t*base**(j*e) if o==l else
                                abs(base**(j*e)-base**((T+o)*e)))**i
                               for o,i in enumerate(orders))
                        vp+=(val(res,p)+val(D,p)*t*t)*r
                        cost+=r*j
                        C['noncoprime pivots']+=int(q>1)
                    J.append(b(K)-len(rows))
                    assert J[-1]<=sum(1 for u in range(a) for v in range(c) if u+v<K)
                assert vp>=fee(K,m) and cost==T*b(K)+sum(J)
                # The discarded initial block must be paid for when T is not coprime to t.
                assert sum(J)<=t*K*K+R(t,tot(t))*sum(v for i,v in enumerate(J) if gcd(T+i,t)==1)
                C['filtered det']+=1
                C['rank deficient first']+=int(J[0]>0)
                C['more than two steps']+=int(J[1]>0)
                for ell in fac(n):
                    assert ell%2 and (p-1)%ell==0
                    C['angular norms']+=1

def budget():
    # Exact rational lower bound on each harmonic payment, including floor(K).
    for t,m,T0,h in product([1,2,3,5,11,37,73],[1,3,50,1000],[1,7,51,500],[1,3,10,2222]):
        T=t*T0;M=R(10000*t*T*h*(T+2),T+1)
        K=int(m*M/(10000*t*T))
        x=R(K*m,2100*t)*M-2*T*K*K
        assert K>=m and x>=m*m*M*M/(10**8*t*t*T)
        C['rank gain']+=1
    for a in (32,33,34):
        M=10**a;U=int(s.integer_nthroot(M,8)[0])
        for d in (1,15,7*11*13):
            w=[(1,7,3),(5,11,100),(9,19,41),(15,31,10**20),(25,101,99)]
            W=sum(i[2] for i in w)
            H=keep=0;Q=10**25
            for t in range(1,U+1):
                H+=(Q+t-1)//t
                if gcd(t,2*d)>1:continue
                f=R(sum(q for n,p,q in w if gcd(n*p,t)==1),W)
                if f*f*M<1:continue
                keep+=int(Q*f*f*R(tot(t),t*t))
                C['retained']+=1
            L=max(prod(R(z+1,z) for z in fac(2*d*n*m*p*q)) for n,p,a1 in w for m,q,a2 in w)
            assert keep*4*L>=H
            C['sieve']+=1
    for a,b0 in product(range(5),repeat=2):
        n=3**a*5**b0
        dirs={(1,j) for j in range(n)}
        for ell in {3**i*5**j for i in range(a+1) for j in range(b0+1)}:
            lines={v%ell for u,v in dirs}
            assert len(lines)==ell and 2*tot(ell)>=ell
            C['directions']+=1

if __name__=='__main__':
    colour();norms();budget();print(C)
