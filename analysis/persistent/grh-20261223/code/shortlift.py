"""Here: python3 -I -B -S code/shortlift.py"""
import sys
from fractions import Fraction as F
from math import isqrt,ceil
from pathlib import Path
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
from charged import fk,top,inv
from complement import loglo
from linegrid import pw
L=1<<80
@lru_cache(1)
def primes():
    return fk.primes_upto(2**18)[1:]
def up(x):return top(x.numerator*L,x.denominator)
def dn(x):return x.numerator*L//x.denominator
def root(v):
    a=isqrt(v.numerator*L*L//v.denominator)
    return F(a+1,L)
@lru_cache(None)
def penalties(b):
    assert 6<=b<=16
    v=[p for p in primes() if p<(1<<b)]
    first=[p for p in v if p>(1<<(b-1))]
    mmax=4*b
    width=8*mmax
    F0=[L]+[0]*width
    bad=[0]*(mmax+1);bad3=bad[:]
    G=L
    for p in reversed(v):
        k=(p**8).bit_length()
        x=[top(F0[0]*p,(p-1)**2)]
        for d in range(1,width+1):
            j=max(0,d-k)
            x.append(top(p*F0[j]+(p-1)*x[j],p*(p-1)))
        tar=bad3 if p==3 else bad
        for m in range(1,mmax+1):tar[m]+=x[max(0,8*m+1-k)]
        for d in range(width+1):F0[d]+=x[d]
        if p>3:
            i=F(4,3) if p<=31 else F(2)
            G=up(F(G,L)*(1+((p+1)/i-1)/(p-1)**2))
    h=F(sum(L//(p-1) for p in first),L)
    z=F(sum(top(L,(p-1)**2) for p in first),L)
    nu=F(372 if b<=7 else 288 if b<=10 else 216,1000)
    return bad,bad3,F(G,L),h,z,nu

@lru_cache(None)
def rebate(b,split):
    bad,bad3,G,h,z,nu=penalties(b)
    s=F('.475') if split else F('.95')
    t=F('.95')
    R=[0]*(4*b+12)
    for k in range(2,11):
        e=F('3.15')/2**k
        # Worst conditional GRH constants when 3 does, does not divide the prefix.
        G1=G*((s+e)**2+F(1,2)*(t+e)**2)
        history=nu*root(z*G1)
        for m in range(b,4*b+1):
            badmass=F(bad[m],L)*(s+e)+F(bad3[m],L)*(t+e)
            gain=h*(s-e/2**m-badmass)/2-history
            R[m+k]=max(R[m+k],dn(gain))
    for j in range(1,len(R)):R[j]=max(R[j],R[j-1])
    return [(j,r-R[j-1]) for j,r in enumerate(R) if r and r>R[j-1]]
if __name__=='__main__':
    for b in range(6,17):
        a,c,G,h,z,n=penalties(b)
        print('group',b,'bad x1e6',*(top((a[j*b]+c[j*b])*10**6,L) for j in (2,3,4)),
             'harmonic x1e6',int(h*10**6))
        for s in (0,1):
            r=rebate(b,s)
            print(s,'gain x1e6',*(sum(x for i,x in r if i<=m)*10**6//L
                  for m in (2*b,2*b+4,3*b,4*b+10)))
