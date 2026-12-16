# OPENBLAS_NUM_THREADS=1 python3 -I -B code/power_plateau.py
"""Check the truncated inverse powers, actual congruences and asymptotic margins."""
from math import comb,prod,gcd,lcm,ceil
from decimal import Decimal,localcontext
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from plateau import add,scale,mul,zeros,unit,data,Matrix,F
C=Counter()

def inv(z,m,n):
    if not m:return unit(n)
    return [F((-1)**i*comb(m+i-1,i),z**i) for i in range(n)]

def compute(a,b,k,w,bits,d,r,p):
    # U=(a/(a+x))^d and V=(b/(b+y))^d.
    n=k//2
    co=[[F(z) for z in row[:n]] for row in bits]
    H=[unit(n)]+[zeros(n) for _ in range(w-1)]
    V=[H]
    for t in range(w*n):
        Y=[zeros(n)]+V[-1][:-1]
        for j in range(w):Y[j]=add(Y[j],mul(co[w-1-j],V[-1][-1]))
        V.append(Y)
    assert V[-1]==[zeros(n) for _ in range(w)]
    inds=[(u,v) for m in range(r+1) for u in range(m+1) for v in (m-u,)]
    cols=[]
    for i,j in inds:
        A=inv(a,i*d,n);B=inv(b,j*d,w*n)
        z=[]
        for y in range(w):
            z+=mul(A,add(*(scale(T[y],f) for f,T in zip(B,V))))
        cols.append(z)
    W=Matrix(cols).T
    assert W.cols>w*n
    den=lcm(*(x.denominator for row in co for x in row))
    D=a**n*b**(w*n)*den**(w*n)
    assert all((D*v).q==1 for v in W)
    C['matrix']+=1
    S=W.nullspace()
    assert S
    # Compute displacement to original torsion point at p; unramified.
    s=w*k
    e=0;z=gcd(a**d-1,b**d-1)
    while z%p==0:e+=1;z//=p
    assert e>0 and (p-1)%d==0 and gcd(p,den)==1
    m=p**(s*e)
    x=(pow(a,p**(s*e),m)-a)%m;y=(pow(b,p**(s*e),m)-b)%m
    assert pow(x+a,d,m)==pow(y+b,d,m)==1
    z=y**w
    for j,row in enumerate(bits,1):
        z-=sum(v.numerator*pow(v.denominator,-1,m)*pow(x,i,m) for i,v in enumerate(map(F,row)))*y**(w-j)
    bound=gcd(m,z,x**k)
    for t in [0,1,3]:
        for row in S[:4]:
            D=lcm(*(int(h.q) for h in row))
            out=sum(int(f*D)*a**(d*i)*b**(d*j) for f,(i,j) in zip(row,inds))
            assert pow(out,ceil(k/n),bound)==0
            assert (x**t*out**ceil(k/n))%(bound*p**(t*e))==0
            C['divisibility']+=1
            C['true output']+=out!=0
    C['nontrivial cap']+=bound>1

def limits(x):
    with localcontext() as ctx:
        ctx.prec=70;ctx.Emax=30000000000;ctx.Emin=-ctx.Emax
        U=Decimal(10)**x;K=U**100000;D=U**100000000
        c=D/U**10
        for w in [1,3,12*K*U**10,100*K*U**10]:
            n=U**30*w*K**2
            r=5*(w*n).sqrt()
            L=K**40
            W=3*D*K
            v=W/c
            Z=c*L
            k=Z/(200*W*v)
            assert w<=K**2 and n<=K**5 and r<=K**4
            assert k>=K**35 and k>4*n
            # Use symbolic upper envelopes, keeping ln D = K.
            B=24*w*n**2*Z/k**2+150*w*n*K
            assert B<D/K**19
            A=20*w*n*(B+K)
            assert A<D/K**11
            h=2*w*n*A
            C['coarse h bound']+=h<D/K**4
            assert Decimal(10)**61*r**3*(h+1)<D/2
            assert (4*r*D+h)*K*2/n<c/4
            C['constants']+=1

def fine(x,sharp=False):
    with localcontext() as ctx:
        ctx.prec=90;ctx.Emax=800000000000;ctx.Emin=-ctx.Emax
        U=Decimal(10)**x;K=U**100000;D=U**10000000
        for M in (1,K):
            for W in [D/(2*U**10),D/U,2*D,3*K*D]:
                for c in [W,D/(2*U**10)]:
                    v=W/c;A=M*max(Decimal(1),D/c)
                    L=Decimal(10)**100*(W/D)*v**(Decimal(65 if sharp else 87)/11)*A**(Decimal(54)/11)
                    assert Decimal(10)**100*v**4*A**2<=L*(1+Decimal(10)**(-75))
                    assert L<K**(12 if sharp else 14)
                    if W<=2*D:assert L<K**5
                    for w in [Decimal(1),8*v]:
                        n=Decimal(10)**7*w*A**2
                        r=4*(w*n).sqrt()
                        S=L/v
                        k=S/(200*v)
                        assert k>2*w*n and k<=D
                        H=c*L
                        h0=(4 if sharp else 8*w*w)*(n/k)**2*H+20*w*w*n*3*K
                        h=h0/(w*n)+30*w*n*K
                        assert h+1<=10**16*(W*v**(3 if sharp else 5)*A**2/L+v**2*A**2*K)
                        assert (10**61*2*(h+1))**11*r**32<D**11
                        assert (4*r*D+h)*M*2/n<c/4
                        C['sharp constants' if sharp else 'optimized constants']+=1

if __name__=='__main__':
    for k,w in [(4,1),(6,2),(7,3),(8,2)]:
        for a,b,d,p in [(9,25,1,2),(9,25,3,7),(9,25,5,11),(9**3,25**3,1,7)]:
            for b0 in [ [[0]*k for _ in range(w)],
                         [[0,F(1,13),F(2,17)]+[0]*(k-3) for _ in range(w)],
                         [[-comb(w,j)*F(-2,13)**j if i==j else 0 for i in range(k)] for j in range(1,w+1)]]:
                compute(a,b,k,w,b0,d,ceil(2*(w*(k//2))**.5),p)
    for x in (100,180,220):limits(x);fine(x);fine(x,True)
    print(C)
