"""Direct pair matrix and saturation controls for #1098 and #1102."""
from itertools import product
from math import gcd,isqrt
import json

def norm(z):
    return sum(x*x for x in z)

def mul(a,b,n):
    x,y=a
    u,v=b
    return ((x*u-y*v)%n,(x*v+y*u)%n)

def gp(a,e,n):
    z=(1,0)
    for bit in bin(e)[2:]:
        z=mul(z,z,n)
        if bit=='1':
            z=mul(z,a,n)
    return z

def inv(a,n):
    return (a[0]*pow(norm(a),-1,n)%n,-a[1]*pow(norm(a),-1,n)%n)

def rho(a,n):
    return mul(a,inv((a[0],-a[1]),n),n)

def saturated(n,g):
    # Take factors from n repeatedly until its coprime complement is reached.
    block=1
    remain=n
    common=gcd(remain,g)
    while common>1:
        block*=common
        remain//=common
        common=gcd(remain,g)
    return block

def reflections(v):
    n=norm(v)
    vectors=[v]
    for h in ((1,-1,1),(1,-1,-1)):
        t,rem=divmod(sum(a*b for a,b in zip(v,h)),3)
        assert not rem
        vectors.append(tuple(a-2*t*b for a,b in zip(v,h)))
    out=[]
    for w in vectors:
        assert norm(w)==n
        for j,vj in enumerate(w):
            if gcd(n,vj)==1:
                out.append(tuple(w[i]*pow(vj,-1,n)%n for i in range(3) if i!=j))
    assert all(norm(u)%n==n-1 for u in out)
    return out

def crt(a,m,b,q):
    return (a*q*pow(q,-1,m)+b*m*pow(m,-1,q))%(m*q)

def lift_pair(a,p):
    x,y=a
    # Try all next digits, independent of the upstream Newton step.
    xx,=[x+j*p for j in range(p) if ((x+j*p)**2+y*y+1)%(p*p)==0]
    return xx,y

def extend_scalar(x,p):
    assert (x*x+1)%p==0
    xx,=[x%p+j*p for j in range(p) if ((x%p+j*p)**2+1)%(p*p)==0]
    return xx

def matrix(n,z,w,k,l):
    L=[gp(rho(z,n),2*i+1,n) for i in range(k)]
    R=[gp(rho(w,n),2*j,n) for j in range(l)]
    return [[gcd(n,a-c,b-d) for c,d in R] for a,b in L]

def depth_rows(n,z,E,K):
    old=1
    out=[]
    for i in range(K+1):
        x,y=gp(z,E*2**i,n)
        sat=saturated(n,y)
        assert sat%old==0
        out.append(sat//old)
        old=sat
    return out

def emit(label,x):
    print(label,json.dumps(x,sort_keys=True))

def main():
    p=593
    M=p*p*161
    P=reflections((1,4,24))
    U=reflections((1,4,12))
    z,w=[tuple(crt(a,p*p,b,161) for a,b in zip(lift_pair(v,p),x))
         for v,x in ((P[3],U[0]),(P[4],U[1]))]
    assert all(norm(v)%M==M-1 for v in (z,w))
    zdepth,wdepth=[depth_rows(M,v,111,4) for v in (z,w)]
    assert zdepth==[1,p*p,1,161,1] and wdepth==[1,1,1,M,1]
    A,B=gp(z,111,M),gp(w,111,M)
    same,=[k for k in range(0,8,2) if mul(A,gp(B,k,p),p)[1]==0]
    x,y=mul(A,gp(B,same,M),M)
    assert same==4 and gcd(p*p,y)==p and extend_scalar(x,p)==228382
    D=p*p
    single,mixed=matrix(M,z,w,5,8),matrix(M,z,w,8,8)
    assert all(v==1 for row in single for v in row)
    winners=[(i,j,v) for i,row in enumerate(mixed) for j,v in enumerate(row) if v>1]
    assert winners==[(5,6,p)] and saturated(M,p)==D
    x,y=mul(gp(z,11,M),gp(inv(w,M),12,M),M)
    r=extend_scalar(x,p)
    assert gcd(D,y)==p and r==123267 and (r*r+1)%D==0
    admissible=[(a,isqrt(D-a*a)) for a in range(1,isqrt(D)+1)
                if isqrt(D-a*a)**2==D-a*a and gcd(a,isqrt(D-a*a))==1]
    assert admissible==[(368,465),(465,368)]
    rp=next(t for t in range(p) if (t*t+1)%p==0)
    left=[gp(rho(z,p),2*i+1,p) for i in range(8)]
    right=[gp(rho(w,p),2*j,p) for j in range(8)]
    for (a,b),(c,d) in product(left,right):
        assert ((a-c+rp*(b-d))%p==0)==((a-c-rp*(b-d))%p==0)
    assert all(gp(rho(v,p),8,p)!=(1,0) and gp(rho(v,p),8*37,p)==(1,0) for v in (z,w))

    # Same positive depth blocks: finite cyclic parity check plus symbolic 2-primary order.
    same_depth={}
    for n,seeds,E,parts in ((593,P,37,(593,)),(161,U,3,(7,23))):
        depths=[]
        for prime in parts:
            first=next(i for i in range(1,5) if gp(rho(seeds[0],prime),E*2**i,prime)==(1,0))
            second=next(i for i in range(1,5) if gp(rho(seeds[1],prime),E*2**i,prime)==(1,0))
            assert first==second
            # Residue-class check on both full orders once the odd part is removed.
            for a,b in product(range(2**first),repeat=2):
                if (a+b)%2:
                    assert mul(gp(rho(seeds[0],prime),E*a,prime),gp(rho(seeds[1],prime),E*b,prime),prime)!=(1,0)
            depths.append(first)
        assert all(v==1 for row in matrix(n,seeds[0],seeds[1],8,8) for v in row)
        same_depth[n]=depths
    assert same_depth=={593:[2],161:[3,3]} and 593==8**2+23**2 and 161==7*23

    C,e=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
    assert e==0 and C.bit_length()==832
    core=C-2370**2
    v=pow(2,(core-1)//4,core)
    assert (v*v+1)%core==0
    # Use the complementary root for the Euclidean reconstruction.
    a,b=core,core-v
    while b*b>core:
        a,b=b,a%b
    w0=isqrt(core-b*b)
    assert w0*w0==core-b*b
    triple=(b,w0,2370)
    assert norm(triple)==C
    seeds=reflections(triple)
    assert len(seeds)==9
    old=[depth_rows(C,q,15015,4) for q in seeds]
    assert all(xs==[1]*5 for xs in old)
    literal=matrix(C,seeds[0],seeds[3],8,8)
    assert all(v==1 for row in literal for v in row)
    emit('negative projection',dict(mixed_matrix=mixed,cross_hit=winners[0],saturated=D,root=r,
            primitive=admissible[0],complement=161,
            depth_rows=[zdepth,wdepth],same_depth=same_depth))
    emit('literal',dict(C=C,triple=triple,literal_seed_pair=[seeds[0],seeds[3]],
                        depth_tests=sum(map(len,old)),cross_matrix=literal,hits=0))

if __name__=='__main__':
    main()
