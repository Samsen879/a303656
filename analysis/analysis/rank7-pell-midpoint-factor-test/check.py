from hashlib import sha256
from math import gcd, isqrt

def step(D,s,P,Q):
    a=(s+P)//Q
    R=a*Q-P
    S,r=divmod(D-R*R,Q)
    assert r==0 and S>0
    return a,R,S

def midpoint(C,N):
    # Used only on the small controls. Assumes an even period.
    D=C*N
    s=isqrt(D)
    P,Q=0,1
    p,old=1,0
    a,P,Q=step(D,s,P,Q)
    p,old=(a*p+old)%D,p
    j=1
    while True:
        a,R,S=step(D,s,P,Q)
        if R==P:
            assert Q>1 and Q%2==1 and D%Q==0 and gcd(Q,D//Q)==1
            assert P%Q==0 and Q*Q<D
            return j,P,Q,p
        P,Q=R,S
        p,old=(a*p+old)%D,p
        j+=1

def mul(z,w):
    x,y=z
    u,v=w
    return x*u-y*v,x*v+y*u

def two_squares(C,r):
    assert (r*r+1)%C==0
    a,b=(C,0),(r%C,1)
    while b!=(0,0):
        u,v=mul(a,(b[0],-b[1]))
        n=b[0]**2+b[1]**2
        z=mul(((2*u+n)//(2*n),(2*v+n)//(2*n)),b)
        a,b=b,(a[0]-z[0],a[1]-z[1])
    assert a[0]**2+a[1]**2==C
    return tuple(sorted(map(abs,a)))

C,r=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
c=2370
N=C-c*c
D=C*N
s=isqrt(D)
assert r==0 and sha256(str(C).encode()).hexdigest()==(
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2")
# N is the previously ECPP-certified prime.
assert (C%8,N%8)==(1,5) and N<s<2*N and s<C
assert pow(c,(N-1)//2,N)==N-1
assert step(D,s,N,N)==(2,N,c*c)
assert step(D,s,N,c*c)[1]!=N
_,P,Q=step(D,s,0,1)
assert P==s and (P,Q)!=(N,N)
print("literal: unique uniform midpoint candidate (N,N), outgoing Q=c^2")

j,P,Q,p=midpoint(145,109)
assert (j,P,Q)==(9,116,29)
assert (gcd(Q,145),145//gcd(Q,145))==(29,5)

j,P,Q,p=midpoint(33,29)
assert (j,P,Q)==(3,29,29)
assert 33*15**2-29*16**2==1 and 33%9==6

j,P,Q,p=midpoint(41,5)
assert (j,P,Q)==(4,10,5) and p%5==0
assert two_squares(41,6*(p//5))==(4,5)
assert 5*63**2-41*22**2==1
print("controls: proper factor, odd uniform midpoint, even Gaussian recovery")
