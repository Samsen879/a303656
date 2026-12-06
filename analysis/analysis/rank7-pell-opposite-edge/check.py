from hashlib import sha256
from math import gcd, isqrt

def step(D,s,state):
    P,Q=state
    a=(s+P)//Q
    R=a*Q-P
    S,t=divmod(D-R*R,Q)
    assert t==0 and S>0
    return a,(R,S)

def primitive(D,s,state):
    P,Q=state
    B,t=divmod(P*P-D,Q)
    assert t==0 and gcd(Q,2*P,B)==1
    assert 0<P<=s and s-P<Q<=s+P

def start(C,N):
    D=C*N
    s=isqrt(D)
    assert C>N and C%8==1 and N%8==5 and gcd(C,N)==1 and s*s<D
    A=(s//N*N,N)
    primitive(D,s,A)
    assert step(D,s,A)[1][0]==A[0]
    return D,s,A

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

def opposite(C,N,c,budget):
    assert C==N+c*c
    D,s,A=start(C,N)
    B=A
    p,pp,q,qq=1,0,0,1
    for j in range(budget+1):
        primitive(D,s,B)
        P,Q=B
        a,S=step(D,s,B)
        if j and S[0]==P:
            assert B!=A and P%Q==0 and Q%2==1
            assert D%Q==0 and gcd(Q,D//Q)==1 and Q*Q<D
            if Q==1:
                assert B==(s,1)
                u=(p-(A[0]//N)*q)%C
                if j%2:
                    assert (c*u)**2%C==1
                    return j,B,("uniform",)
                return j,B,("norm",*two_squares(C,c*u))
            d=gcd(Q,C)
            assert 1<d<C and gcd(d,C//d)==1
            return j,B,("factor",d,C//d)
        B=S
        p,pp,q,qq=(a*p+pp)%C,p,(a*q+qq)%C,q
    return None

assert opposite(33,29,2,8)==(3,(30,1),("uniform",))
assert 33*15**2-29*16**2==1 and 33%9==6
assert opposite(41,5,6,8)==(4,(14,1),("norm",4,5))
assert opposite(145,109,6,8)==(8,(125,5),("factor",5,29))
assert opposite(1505,61,38,8)==(6,(300,5),("factor",5,301))
assert opposite(1769,5,42,16)==(13,(94,1),("uniform",))
assert 1769==13**2+40**2

C,r=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
c=2370
N=C-c*c
assert r==0 and sha256(str(C).encode()).hexdigest()==(
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2")
# Prior certified inputs: N prime and no negative unit in Z[sqrt(C*N)].
D,s,A=start(C,N)
assert A==(N,N) and step(D,s,A)==(2,(N,c*c))
a,(P,Q)=step(D,s,(N,c*c))
assert a.bit_length()==811 and s-P==5462787 and Q.bit_length()==833
assert gcd(Q,C)==1
assert opposite(C,N,c,2) is None
print("literal starting transitions and all opposite-edge controls verified")
