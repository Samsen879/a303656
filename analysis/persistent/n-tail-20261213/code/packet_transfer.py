#!/usr/bin/env python3
"""Here: python3 -I -B -S code/packet_transfer.py"""
from collections import Counter,defaultdict
from itertools import combinations,product
from math import gcd,prod,sqrt,log,pi
from cmath import exp
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,divisors
from pattern_norm import PHI,reduce,raw,det,subgroup,ev,values,prodval
from jet_weights import piv

def row(I,J,c,q,S):
    b=Counter(I);d=Counter(J)
    x=list((b-d).elements());y=list((d-b).elements())
    assert x or y
    F=raw(x,q);G=raw(y,q)
    while len(F)<len(G):F.append([0]*q)
    while len(G)<len(F):G.append([0]*q)
    W=[reduce([u[i]-v[(i-c)%q] for i in range(q)],PHI[q]) for u,v in zip(F,G)]
    while not any(W[-1]):W.pop()
    while not any(W[0]):W.pop(0);S['removed']+=1
    return W

def minor(R,q):
    d=len(PHI[q])-1;n=max(1,max(len(u)-1 for u in R))
    assert n>=1
    z=subgroup(2521,q)
    rows=[];basis=[]
    for u in R:
        for i in range(n):
            v=[0]*i+ev(u,z,2521)+[0]*(2*n-i-len(u))
            if len(piv(basis+[v],2521))>len(basis):
                basis.append(v)
                rows.append([(0,)*d]*i+u+[(0,)*d]*(2*n-i-len(u)))
            if len(basis)==2*n:break
        if len(basis)==2*n:break
    if len(rows)<2*n:return 0
    A=[]
    for V in rows:
        for j in range(d):
            a=[]
            for u in V:a.extend(reduce([0]*j+list(u),PHI[q]))
            A.append(a)
    N=abs(det(A));assert N
    return N

def check():
    S=Counter();rng=Random(117)
    assert fk.factorize(2521)=={2521:1}
    for q in PHI:
        for p in fk.inert_primes(7,175):
            if (p-1)%q:continue
            z=subgroup(p,q)
            for t in [2,3,5]:
                E=[i for i in range(q) if pow(z,i,p)!=t]
                for k in [2,3]:
                    if k>len(E):continue
                    R=[];M=defaultdict(list)
                    B=[u for j in range(k+1) for u in combinations(E,j)]
                    rng.shuffle(B)
                    for u in B[:42]:
                        b=prodval(u,t,z,p)
                        for J,c in M[b][:1]:
                            V=row(u,J,c,q,S)
                            assert not values(ev(V,z,p),t,p)
                            R.append(V);S['collisions']+=1
                            if c:S['tagged']+=1
                        for c in range(q):M[b*pow(z,c,p)%p].append((u,c))
                    if not R:continue
                    N=minor(R,q)
                    if N:
                        assert N%p==0
                        # Phi(q) conjugates, at most 2k rows, every row has l1 <= 2^(k+1).
                        assert N<=2**(2*k*(k+1)*(len(PHI[q])-1))
                        S['full']+=1
                    else:S['insufficient test rank']+=1
    print(S)

def fourier():
    S=Counter();rng=Random(119)
    for q in list(PHI)+[25,27,45,75,125,225,243,625]:
        U=[k for k in range(q) if gcd(q,k)==1]
        L=[exp(2j*pi*i/q) for i in range(q)]
        C=sqrt(q/len(U))*sum(1/sqrt(d) for d in divisors(q))
        assert C<7
        for _ in range(5):
            I=Counter(rng.choices(range(q),k=rng.randint(2,q)))
            w2=sum(x*x for x in I.values());m=sum(I.values())
            for v in [1,2,3,5,7,q,q+3]:
                a=sum(abs(sum(w*L[i*v*k%q] for i,w in I.items()))**2 for k in U)
                assert a<=q*gcd(v,q)*w2+.01
                pairs=sum(x*y for i,x in I.items() for j,y in I.items() if (i-j)*v%q==0)
                assert pairs<=gcd(v,q)*w2;S['Fourier']+=1
            if q>75:continue
            val=0
            for k in U:
                F=[1]
                for i in I.elements():
                    F=[u-L[i*k%q]*v for u,v in zip([0]+F,F+[0])]
                val+=.5*log(sum(abs(x)**2 for x in F))
            assert val/len(U)<=m/q+C*sqrt(w2)*log(q)
            S['means']+=1
    print(S)

def limits():
    S=Counter()
    for K in (8,16,20,50,1000,10**10,10**100):
        n=10**6*K
        assert (n-1)/120000-1 > 1.45*K+(n+1).bit_length()
        for f in (3**2000,5**500,3**500*5**300):
            for u in (1,K,K**4):
                if f<n*u:continue
                q=1
                while q<n*u:
                    q*=3 if (f//q)%3==0 else 5
                assert f%q==0 and n*u<=q<5*n*u
                assert 2*n*(1+2*n/q+14*sqrt(n)*log(q))<=40*n*sqrt(n)*log(5*n*u)
                S['thresholds']+=1
    for q in [3,5,9,15,25,27]:
        for R in [1,2,3,7]:
            for u in range(1,10):
                A=[i for i in range(q*R) if (11*i+i*i)%17<u]
                I=[[e for e in A if e%R==j] for j in range(R)]
                assert R*max(map(len,I))>=len(A)
                S['cosets']+=1
    print(S)

if __name__=='__main__':
    check();fourier();limits()
