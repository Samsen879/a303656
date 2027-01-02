"""Here: python3 -I -B -S code/lineguard.py
Paired sieve: diagonal, expected divisibility under the small residue conditions, and larger levels.
"""
from fractions import Fraction as F
from pathlib import Path
from math import isqrt,ceil,prod
from functools import lru_cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from linesieve import fk,small,top,data,root,sqrt_hi
Q=10**12
stop=17
cut=1<<stop
bits=28
r=32
N=8192
def up(x):return ceil(x*Q)
def large():
    return [p for p in fk.primes_upto(cut) if p>=19]
def residue(m,c):
    # Mean over D with zero residues indexed by m, and unit residues elsewhere.
    h=m|c
    a=1 if h&1 else 0
    p3=F(1) if a else F(1,2)
    b0,b1=(F(1),F(0)) if h&2 else (F(1,4),F(1,2))
    z=p3*prod(F(p-2,p-1) for k,p in enumerate(small) if k>=2 and not h>>k&1)
    x=z*(b0+b1)
    return x,(a*x,z*b1,z*(b0 if a else b1))
def increment(n,pr):
    # (u(d)^3-1)*Q up, and sum over squarefree d of its divisor coefficients.
    W=[Q]*(n+1)
    D=[F(1) for _ in range(n+1)]
    z=Q
    for p in pr:
        u=(p-2)**3;v=(p-3)**3
        z=top(z*(v*p+u-v),v*p)
        if p>n:continue
        f=F(u-v,v)
        for i in range(p,n+1,p):
            W[i]=top(W[i]*u,v)
            D[i]*=f
            if i%(p*p)==0:D[i]=0
    for p in small+[2]:
        for i in range(p,n+1,p):D[i]=0
    delta=F(z-Q,Q)
    d=sum(int(f*Q/i) for i,f in enumerate(D[2:],2))/F(Q)
    a=sum(up(f) for f in D[2:])/F(Q)
    assert 0<d<=delta
    return [v-Q for v in W],delta,d,a
def estimates(pr):
    W,delta,d,A=increment(2*N,pr)
    print('delta d A scaled',up(delta),int(d*Q),up(A))
    rho=[]
    for c in range(1,2*N,2):
        m=sum(1<<j for j,p in enumerate(small) if c%p==0)
        a=718*718*32768**2
        t=1+isqrt((a-1)//(1000000*c))
        assert 1000000*c*(t-1)**2<a<=1000000*c*t*t
        rho.append((m,t,W[c]))
    bank=data(True)
    for m in range(65):
        C=[]
        for a in range(64):
            x,v=residue(m,a) if m<64 else (F(1),[F(1)])
            C.append([(up(b),up(x-b)) for b in v])
        for j in range(3 if m<64 else 1):
            L=bank[m,4,j][1] if m<64 else F(1)
            out=up(L*(delta+(F(17,2) if m<64 else F(1,2))*A/N)+2*(delta-d))
            values=[out]*11
            cur=0
            for n,(a,t,w) in enumerate(rho,1):
                x,y=C[a][j]
                cur+=w*(x*32768+y*t)
                if n<8:continue
                k=min(10,(n-1).bit_length())
                # Exact or one place below the next length transition.
                if k>=4:
                    v=top(2*cur,max(2*n,2**k+1)*Q*32768)
                    values[k]=max(values[k],v)
            for y in range(9,3,-1):values[y]=max(values[y],values[y+1])
            # Compare the last n before the transition at 2**(y-1).
            cur=0
            for n,(a,t,w) in enumerate(rho,1):
                x,y=C[a][j]
                cur+=w*(x*32768+y*t)
                if n>=8 and n&(n-1)==0 and n<=512:
                    k=n.bit_length()
                    values[k]=max(values[k],top(2*cur,(2*n+1)*Q*32768))
            for y in range(9,3,-1):values[y]=max(values[y],values[y+1])
            assert all(0<=v<=up(2*delta) for v in values[4:])
            print('mean',m,j,*values[4:])
def sums(pr):
    hi=r*bits
    n=hi+1
    # Downward G_1,G_2 (upper-rounded lengths), upward P,R (lower-rounded lengths).
    A=[Q]+[0]*hi;B=A[:];C=A[:];D=A[:]
    for p in pr:
        k=(p**r).bit_length()
        a,b=p-2,p-3
        for i in range(hi,k-1,-1):
            A[i]+=A[i-k]//a
            B[i]+=2*B[i-k]//b
        j=k-1
        l=4*(p-1)+6;d=3*(p-3)
        for i in range(hi,j-1,-1):
            C[i]+=(4*C[i-j]+2)//3
            D[i]+=(l*D[i-j]+d-1)//d
    for k in range(5,bits+1):
        q=k*r+1
        v=tuple(sum(t[:q]) for t in (A,B,C,D))
        assert Q<=v[0]<=v[1] and Q<=v[2]<=v[3]
        print('sieve',k,*v)
if __name__=='__main__':
    pr=large()
    print('level',stop,bits,r,Q,len(pr))
    estimates(pr);sums(pr)
