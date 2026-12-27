#!/usr/bin/env python3
"""Here: python3 -I -B -S code/affine_lists.py"""
from collections import Counter,defaultdict
from itertools import product,combinations
from math import gcd,lcm,prod,comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,divisors
from quiet_torsion import subgroup,det

def units(n):
    return [i for i in range(n) if gcd(i,n)==1]

def check_real():
    st=Counter()
    for p in fk.inert_primes(5,1200):
        h,g=fk.periods(p)
        # Full 5-adic first (base 9) axis and unit 3-part of the second.
        if any(q not in (3,5) for q in fk.factorize(lcm(h,g))):continue
        f=h
        while f%3==0:f//=3
        W=lcm(f,g)
        z=subgroup(p,W)
        M3=h//f
        zp=[pow(z,j,p) for j in range(W)]
        for c,d in fk.CLASSES:
            a,b=pow(3,c*h,p),pow(5,d*g,p)
            assert a*a%p==b*b%p==1
            e=a*b%p
            jtab={pow(z,W//f*j,p):j for j in range(f)}
            itab={pow(z,W//g*i,p):i for i in range(g)}
            dct=defaultdict(list)
            for i,j in product(range(g),range(f)):
                t=(pow(z,W//g*i,p)+e*pow(z,W//f*j,p))%p
                dct[t].append((i,j))
            mapped=defaultdict(list)
            for i,j in product(range(h),range(g)):
                if (2*i+c)%M3:continue
                u=3**c*pow(9,i,p)%p
                v=5**d*pow(25,j,p)%p
                t=b*(u+v)%p
                mapped[t].append((itab[b*v%p],jtab[a*u%p]))
                if not t and g%3==0:
                    assert (2*j+d)%3==0
                    st['zero exclusions']+=1
            assert all(sorted(L)==sorted(mapped[t]) for t,L in dct.items())
            st['points']+=f*g
            st['axes']+=1
            for t,L in dct.items():
                if not t or len(L)<2:continue
                for k in units(W):
                    # All embeddings see the originally fixed target by permuting the list.
                    v=pow(k,-1,W)
                    assert all((zp[k*(W//g)*(i*v%g)%W]+e*zp[k*(W//f)*(j*v%f)%W])%p==t for i,j in L)
                    st['rotations']+=1
                st['events']+=1
    assert st['events'] and st['zero exclusions']
    print(st)

def poly_mul(A,B): # multilinear polynomials in X, coefficients in an integral cyclic group ring
    C=Counter()
    for (a,u),v in A.items():
        for (b,t),w in B.items():
            assert not a&b
            C[a|b,u+t]+=v*w
    return C

def tests():
    st=Counter()
    for p in (11, 23, 29, 31, 43, 53, 61, 67, 71, 101, 151, 181):
        for H in (5,7,9,11,13):
            if (p-1)%H or H==9:continue
            z=subgroup(p,H)
            for e in (1,-1):
                F=defaultdict(list)
                for i,j in product(range(H),repeat=2):
                    F[(pow(z,i,p)+e*pow(z,j,p))%p].append((i,j))
                for t,L0 in F.items():
                    if not t:continue
                    # Distinct unordered pairs prevent a tautology at X=the roots of unity.
                    L=list({tuple(sorted((i,j))) if e>0 else (i,j):(i,j) for i,j in L0}.values())[:4]
                    m=len(L)//2
                    if not m:continue
                    # For each inverse conjugation multiply m differences on disjoint pairs.
                    # Multiply over all rotations only for the final univariate norm.
                    val=Counter({0:1})
                    for h in units(H):
                        J=[(i*h%H,j*h%H) for i,j in L]
                        P=Counter({(0,0):1})
                        for (i,j),(a,b) in zip(J[::2],J[1::2]):
                            B=Counter({(1<<i,0):1,(1<<a,0):-1,(0,j):e,(0,b):-e})
                            P=poly_mul(P,B)
                        # Each error term has total degree >=m after translation.
                        C=Counter()
                        lab=dict(J)
                        for (A,d),c in P.items():
                            U=Counter({(0,0,d%H):c})
                            for i in lab:
                                if not A>>i&1:continue
                                R=Counter()
                                for (B,j,k),w in U.items():
                                    R[B|1<<i,j,k]+=w
                                    R[B,j+1,k]+=w
                                    R[B,j,(k+lab[i])%H]-=w*e
                                U=R
                            C.update(U)
                        assert all(not w or k.bit_count()>=m for (k,j,l),w in C.items())
                        V=Counter()
                        for (A,d),c in P.items():
                            V[(d+sum(i for i in range(H) if A>>i&1))%H]+=c
                        U=Counter()
                        for i,v in val.items():
                            for j,w in V.items():U[(i+j)%H]+=v*w
                        val=U
                        st['jets']+=1
                        st['multiple']+=m>1
                    if all(val[i]==val[0] for i in range(H)):
                        st['degenerate']+=1
                        continue
                    M=[[val[(i-j)%H]-val[(H-1-j)%H] for j in range(H-1)] for i in range(H-1)]
                    N=abs(det(M))
                    assert N and N%p**(m*(H-1))==0
                    assert N<=4**(m*(H-1)**2)
                    st['norms']+=1
    assert st['norms']>0 and st['multiple']>0
    print(st)
def constants():
    for s in (64,128,256,512,1024,2048):
        m=s//64
        assert (s+1)*sum(comb(s,j) for j in range(m))<=2**(s//2)
    C=9*(676*3+1)*comb(130,2)
    assert C<13000**2
    for e in (1024,2048,4096):
        K=2**e
        assert 1024*K**4<K**5 and 5*e<2**(e//2)
        assert 8*2**20*2**200<2**(e//4)
if __name__=='__main__':
    assert __debug__
    constants()
    tests()
    check_real()
