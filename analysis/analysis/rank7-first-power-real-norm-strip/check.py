from hashlib import sha256
from math import gcd, isqrt

def bracket(N,T):
    s=isqrt(N)
    assert s*s<N and T>1
    p,q,pp,qq=s,1,1,0
    m,d=s,N-s*s
    while True:
        a=(s+m)//d
        Q=a*q+qq
        if Q>=T:
            k=(T-qq+q-1)//q
            P,Q=k*p+pp,k*q+qq
            assert 1<=k<=a and T<=Q<2*T
            assert abs(P*q-p*Q)==1
            assert (P*P-N*Q*Q)*(p*p-N*q*q)<0
            return P,Q,q
        p,q,pp,qq=a*p+pp,Q,p,q
        m=a*d-m
        d,r=divmod(N-m*m,d)
        assert r==0

def cut(N,c,T):
    assert N%8==5 and c%4==2
    s=isqrt(N)
    W=s+isqrt(max(0,N-2*c-1))
    P,Q,q=bracket(N,T+1)
    R=(Q*(2*c+1)*q+T*W)//(W*q)
    g=gcd(P,4*Q)
    mod=4*Q//g
    z=(-pow(P//g,-1,mod))%mod
    n=R//g
    t=(-n*z)%mod
    r=-n*g
    C=N+c*c
    strip,product=0,1
    hits=[]
    for _ in range(2*n+1):
        if 1<=t<=T and t%2:
            y,rem=divmod(P*t+r,Q)
            assert rem==0 and y%4==0
            strip+=1
            val=y*y-N*t*t+1
            product=product*(val-2*c*t)*(val+2*c*t)%C
            if abs(val)==2*c*t:
                X=c+(1 if val>0 else -1)*N*t
                assert X*X-N*y*y==C
                hits.append((t,X,y))
        t+=z
        if t>=mod:
            t-=mod
        r+=g
    return (R,g,strip),sorted(hits),gcd(product,C)

C,r=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
N=C-2370**2
assert r==0 and sha256(str(C).encode()).hexdigest()==(
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2")
# N is the previously ECPP-certified prime.
T=2370*isqrt(N)
assert T.bit_length()==428
assert cut(N,2370,T)==((5711710,4,1404520),[],1)

assert cut(109,6,4)[1:]==([],5)
assert cut(109,6,84)[1]==[]
assert cut(109,6,85)[1]==[(85,9271,888)]
assert 145==1**2+12**2
assert cut(29,2,32)[1:]==([],3) and 33%9==6
assert cut(13,70,5)[1]==[(5,135,32)]
print("literal strip and factor probe checked, all controls pass")
