from math import comb, factorial, isqrt, prod
from fractions import Fraction
import rank7_theta_good_reduction as m
c = m.c

def add(a,b):
    z=[0]*max(len(a),len(b))
    for f in (a,b):
        for j,v in enumerate(f):
            z[j]+=v
    return z

def det(A):
    s,b=1,1
    for k in range(len(A)-1):
        j=next((j for j in range(k,len(A)) if A[j][k]),None)
        if j is None:
            return 0
        if j!=k:
            A[k],A[j]=A[j],A[k]
            s=-s
        a=A[k][k]
        for i in range(k+1,len(A)):
            for j in range(k+1,len(A)):
                q,r=divmod(a*A[i][j]-A[i][k]*A[k][j],b)
                assert not r
                A[i][j]=q
        b=a
    return s*A[-1][-1]

JX=[sum(comb(j,i)*c.J[j]*(-c.t)**(j-i) for j in range(i,7))
    for i in range(7)]
K=isqrt(c.J[-1])
primes=(673,863,694635737,45456921049)
assert K==4*prod(primes) and K*K==c.J[-1]
assert all(all(p%d for d in range(2,isqrt(p)+1)) for p in primes)
assert [p for p in primes if p%4==3]==[863]
assert all(K%p for p in (11,29,37))

def norm_j(n,k):
    M=[[0]*n for _ in range(n)]
    for i in range(n):
        for j,v in enumerate(JX):
            q,r=divmod(i+j,n)
            M[r][i]+=v*k**q
    return det(M)

def reciprocal_norm(n):
    seq=[norm_j(n,k) for k in range(7)]
    R,B=[],[1]
    for j in range(7):
        R=add(R,[Fraction(v*seq[0],factorial(j)) for v in B])
        seq=[y-x for x,y in zip(seq,seq[1:])]
        B=c.mul(B,[-j,1])
    assert all(v.denominator==1 for v in R)
    R=list(map(int,R))
    assert sum(v*7**j for j,v in enumerate(R))==norm_j(n,7)
    if n==7:
        G=add([c.G[0]**7],[0]*20+
              [(-1)**(7-i)*comb(7,i) for i in range(8)])
    else:
        G=[0]*28
        G[27]=1
        for i in range(6):
            G[4*i]=comb(5,i)*c.G[0]**(5-i)*(-1)**i
    return c.mul(c.mul([c.t**n,-1],G),R)[::-1]

def ev(f,x):
    r=0
    for a in reversed(f):
        r=r*x+a
    return r

for n in (5,7):
    z=reciprocal_norm(n)
    assert len(z)==35 and z[0]==-K**(2*n)
    h=4*n
    assert z[1]%8==7 and z[2]%2==(n==7)
    for d in range(1,h+4):
        if d==h:
            continue
        j=min(h,d)
        got=[u for u in (1,3,5,7)
             if j%2==0 and ev(z,2**d*u)//2**j%8==1]
        want=([7] if n==5 else [3]) if d==2 else (
            [3] if d==h-2 else [3,7] if d==h+1 else
            [7] if 4<=d<=h-4 and d%2==0 else [])
        assert got==want
    p=863
    a,b=z[0]//p**(2*n)%p,z[1]%p
    assert (a,b)==((515,809) if n==5 else (857,270))
    assert pow(a,431,p)==pow(b,431,p)==p-1
    assert -a*pow(b,-1,p)%p==(473 if n==5 else 537)
    if n==7:
        # Exact norm numerator at k=11/(29*37).
        N=sum(v*11**(34-i)*(29*37)**i for i,v in enumerate(z))
        assert N<0 or isqrt(N)**2!=N

def evmod(f,x,u,p):
    r=[]
    for a in reversed(f):
        r=(c.remainder(c.mul(r,x),u,p) if r else []) or [0]
        r[0]+=a
        r=c.trim(r,p)
    return r

def val(u,p):
    return c.remainder(c.mul([c.t,-1],c.mul(
        evmod(c.G,[0,1],u,p),evmod(c.J,[-c.t,1],u,p))),u,p)

def sq(u,p):
    return c.power(val(u,p),(p**(len(u)-1)-1)//2,u,p) in ([],[1])

p=11
fs=([10,4,5,1],[10,6,7,1])
assert m.product(fs,p)==[1]*7 and all(c.degrees(f,p)==[3] for f in fs)
assert [r for r in range(1,p) if
        all(sq([a*pow(r,3-i,p)%p for i,a in enumerate(f)],p)
            for f in fs)]==[2]
assert val([-2,1],p)==[6] and not sq([-2,1],p)
assert val([0,1],p)==[1]
u=[-5,0,0,0,0,1]
assert c.degrees(u,p)==[5] and val(u,p) and sq(u,p)
print("Exact degree-seven 11-adic phases and both norm annuli verified.")