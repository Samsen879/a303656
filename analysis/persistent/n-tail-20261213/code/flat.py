#!/usr/bin/env python3
"""Here: python3 -I -B -S code/flat.py"""
from collections import Counter
from itertools import product
from math import gcd,prod,isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from value import directions,reduced,lift,rel,fac,sat,section,divisors

def size(v):
    return max(map(abs,v))

def det(a,b):
    return a[0]*b[1]-a[1]*b[0]

def bz(a,b):
    g=gcd(a,b)
    assert g>0
    c=pow(a//g,-1,abs(b//g)) if abs(b)>g else 0
    t=(g-c*a)//b
    assert a*c+b*t==g
    return g,c,t

def fold(seq,x):
    if not seq:return 0
    while len(seq)>1:
        if len(seq)%2:seq.append(0)
        seq=[a+b*x for a,b in zip(seq[::2],seq[1::2])]
        x=x*x
    return seq[0]

def evaluate(P,x,y):
    if not P:return 0
    if len(P)<60:
        return sum(e*x**a*y**b for (a,b),e in P.items())
    a0=min(a for a,b in P);b0=min(b for a,b in P)
    # Combine two adjacent digits in each sparse coordinate.
    seq=Counter({(a-a0,b-b0):e for (a,b),e in P.items()})
    u,v=x,y
    while len(seq)>1:
        ns=Counter()
        for (a,b),e in seq.items():
            ns[a//2,b//2]+=e*(u if a%2 else 1)*(v if b%2 else 1)
        seq=ns;u*=u;v*=v
    (a,b),e=seq.popitem()
    return x**a0*y**b0*u**a*v**b*e

def expand(x,N):
    assert abs(x)==3
    if abs(N).bit_length()>200:
        # Split at x^128 first, using a centred remainder.
        digits=[];z=N;m=x**128
        while z:
            r=(z+m//2)%m-m//2
            ds=expand_direct(x,r)
            z=(z-r)//m
            digits.extend(ds)
            if z:digits.extend([0]*(128-len(ds)))
        assert N==fold(digits[:],x)
        return digits
    return expand_direct(x,N)

def expand_direct(x,N):
    z=N;digits=[]
    while z:
        u=(z+1)%3-1
        digits.append(u)
        z=(z-u)//x
    assert N==fold(digits[:],x)
    return digits

def phipair(A,B,n):
    f={}
    for d in divisors(n):
        val=A**d-B**d
        for g in divisors(d):
            if g==d:continue
            assert val%f[g]==0
            val//=f[g]
        f[d]=val
    return f[n]

def reps(D,u,v,r,w,K,S,M):
    # Round a particular lift around a prescribed centre.
    _,_,a,b=lift(u,v,D)
    h=det(r,w)
    def nint(t):
        return (2*t+h)//(2*h)
    c=(5*S,K+5*S)
    P={}
    for j,k in M.items():
        if not k:continue
        assert abs(k)<=8
        z=a*j-c[0],b*j-c[1]
        q,p=nint(det(z,w)),nint(det(r,z))
        y=(z[0]+c[0]-q*r[0]-p*w[0],z[1]+c[1]-q*r[1]-p*w[1])
        for i in range(-4,abs(k)-4):
            x0,y0=y[0]+i*r[0],y[1]+i*r[1]
            assert (u*x0+v*y0)%D==j and 0<=x0<=10*S and K<=y0<=K+10*S
            assert (x0,y0) not in P
            P[x0,y0]=1 if k>0 else -1
    return P

def primitive_kernel(D,R):
    # Explicitly test that sum R_j T^j is divisible by Phi_D in Z[T].
    # Suitable only for small D.
    def lop(A):
        while A and not A[-1]:A.pop()
    def div(A,B,exact=True):
        lop(A);out=[0]*max(len(A)-len(B)+1,0)
        while len(A)>=len(B):
            j=len(A)-len(B)
            assert B[-1]==1
            out[j]=A[-1]
            for i,b in enumerate(B):A[i+j]-=b*out[j]
            lop(A)
        if exact:assert not A
        return out
    tab={}
    for d in divisors(D):
        z=[-1]+[0]*(d-1)+[1]
        for s in divisors(d):
            if s!=d:z=div(z,tab[s])
        tab[d]=z
    div([R[i] for i in range(D)],tab[D])

def make(D,u,v,x,y,H):
    r,w=reduced(u,v,D)
    R=size(r);S=max(R,size(w))
    assert R*S<=2*D<=4*S*S
    G=gcd(rel(x,y,r),rel(x,y,w))
    assert G>=2 and gcd(G,15)==1
    _,_,a,b=lift(u,v,D)
    T=pow(x,a,G)*pow(y,b,G)%G
    assert pow(T,u,G)==x%G and pow(T,v,G)==y%G and pow(T,D,G)==1
    Qs=list(fac(D))
    sums={q:sum(pow(T,i*(D//q),G) for i in range(q))%G for q in Qs}
    # Work in Z/G via successive gcds. For zero addend skip bz.
    co={};M=G
    for q in Qs:
        if not sums[q]:
            co[q]=0
            continue
        z,c,d=bz(M,sums[q])
        co={t:e*c for t,e in co.items()}
        co[q]=d;M=z
    assert M%2 and M==gcd(G,*sums.values())
    assert (sum(co[q]*sums[q] for q in Qs)-M)%G==0
    if D<=201:
        cv=phipair(T,1,D) if T!=1 else Qs[0] if len(Qs)==1 else 1
        assert M==gcd(G,cv)
    if D<=125:assert sat(M,120*D)==section(x,y,D,D,u,v)
    # Consecutive powers of x, with a possible phase, in the quotient of order D/q.
    # Toy data mostly have G/M small. Use complete residue choices for the generic test below.
    def summand(q,j):
        t=D//q;h=t//gcd(t,u)
        m=G//gcd(G,sums[q])
        assert m<=15**isqrt(t)+1 and (x**h-1)%m==0
        z=(co[q]*pow(T,-j,G))%m
        z=(z+m//2)%m-m//2
        if z==-(3**h+1)//2:
            digits=expand(x,z+1)
            digits[0]-=1
            H['double']+=1
        else:digits=expand(x,z)
        assert len(digits)<=min(h,3*isqrt(t)) and all(abs(e)<=2 for e in digits)
        tab={}
        for i,e in enumerate(digits):
            if e:
                for b in range(q):
                    t0=(j+i*u+b*t)%D
                    assert not t0 in tab
                    tab[t0]=e
        assert len(tab)**2<=9*D*q
        assert (sum(e*pow(T,i,G) for i,e in tab.items())-co[q]*sums[q])%G==0
        return tab
    for shifts in product(*(range(D//q) for q in Qs)):
        parts=[summand(q,j) for q,j in zip(Qs,shifts)]
        if max(Counter(t for part in parts for t in part).values(),default=0)<=4:break
    else:raise AssertionError
    row=Counter()
    for tab in parts:row.update(tab)
    assert max(map(abs,row.values()),default=0)<=8
    if D<=125:primitive_kernel(D,row)
    # The binomials use four disjoint horizontal rows.
    r0,w0=r,w
    if not r0[1]:r0=(r[0]+w[0],w[1])
    if not w0[1]:w0=(r[0]+w[0],r[1])
    k=abs(r0[1])+1
    K=k+abs(w0[1])+1
    A=rel(x,y,r0);B=y**k*rel(x,y,w0)
    assert gcd(A,B)==G
    P=reps(D,u,v,r,w,K,S,row)
    P0=evaluate(P,x,y)
    assert (M-P0)%G==0 and abs(P0)<=3**(43*S)
    c=((M-P0)//G)*pow(A//G,-1,abs(B//G))%abs(B//G) if abs(B)>G else 0
    d=(M-P0-c*A)//B
    assert c*A+d*B==M-P0
    for val,(a,b),shift in [(c,r0,0),(d,w0,k)]:
        digs=expand(x,val)
        assert len(digs)<=46*S
        for i,e in enumerate(digs):
            if not e:continue
            for s in (-1,1):
                pt=i+max(s*a,0),shift+max(s*b,0)
                assert pt not in P
                P[pt]=e*s
    assert len(P)<=376*D and max(a+b for a,b in P)<=53*S
    assert all(e in (-1,1) and a>=0 and b>=0 for (a,b),e in P.items())
    assert evaluate(P,x,y)==M
    residues=Counter()
    for (a,b),e in P.items():residues[(a*u+b*v)%D]+=e
    assert all(residues[i]==row[i] for i in set(row)|set(residues))
    deg=max(a+b for a,b in P)
    assert len(P)>=sum(e!=0 for e in residues.values())>=min(Qs)
    g=gcd(*r);n,m=(r[0]//g,r[1]//g)
    t=abs(phipair(x**max(n,0)*y**max(m,0),x**max(-n,0)*y**max(-m,0),g))
    assert t%M==0
    phi=prod((q-1)*q**(e-1) for q,e in fac(D).items())
    if M!=t:
        assert 2*R*deg>=phi
        H['wide']+=1
    else:
        assert g>1
        H['short']+=1
    assert 2*R*deg>=phi or deg>=max(max(n,0)+max(m,0),max(-n,0)+max(-m,0))*prod((q-1)*q**(e-1) for q,e in fac(g).items())
    H['count']+=1;H['extra']+=gcd(M,D)>1;H['nonunit']+=sat(M,120*D)>1
    H['largest degree']=max(H['largest degree'],deg)
    H['max terms']=max(H['max terms'],len(P))
    H['largest q row']=max(H['largest q row'],max(map(abs,row.values()),default=0))
    return P,M,r,w,G

def main():
    H=Counter()
    samples={}
    for D in range(3,68,2):
        for u,v in directions(D):
            for x,y in product((-3,3),(-5,5)):
                P,M,r,w,G=make(D,u,v,x,y,H)
                for label,ok in [('short',gcd(*r)>1 and M>1),('power',gcd(D,M)>1),('odd',M>5),('unit',len(P)<=9 and M==1)]:
                    if ok and label not in samples:
                        samples[label]=(D,u,v,x,y,r,w,G,M,len(P),max(a+b for a,b in P))
    print('small',dict(H),samples,flush=True)
    for D in (81,105,1155,15015,19683,93729,283765,299967):
        for u,v in (((1,0),(1,37),(1,D//2),(3,5)) if D<=15015 else ((1,isqrt(D)),(3,isqrt(D)+1))):
            while gcd(u,v,D)>1:v+=1
            for x,y in ((-3,5),(3,-5)):
                make(D,u,v,x,y,H)
    print('total',dict(H))
    D=15015;u=1
    def row(q,j):
        t=D//q
        return {(j+l*u+i*t)%D for l in range(min(t,3*isqrt(t))) for i in range(q)}
    Qs=list(fac(D))
    first=set.intersection(*(row(q,0) for q in Qs[:-1]))
    assert 0 in first and 0 in row(Qs[-1],0)
    j=next(j for j in range(D//Qs[-1]) if first.isdisjoint(row(Qs[-1],j)))
    print('collision',len(first),j)
    # Exercise the endpoint of the digit interval explicitly.
    for h in range(1,101):
        z=-(3**h+1)//2
        dd=expand(-3,z+1)
        dd[0]-=1
        assert len(dd)==h and max(map(abs,dd))==2 and fold(dd,-3)==z

if __name__=='__main__':
    assert __debug__
    main()
