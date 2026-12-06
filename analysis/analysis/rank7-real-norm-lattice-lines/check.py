from hashlib import sha256
from math import gcd, isqrt

def basis(N,c,T):
    s=isqrt(N)
    assert s*s<N and T>=1
    W=s+isqrt(max(0,N-2*c-1))
    target=max(1,isqrt(T*W//(2*c+1)))

    def radius(p,q):
        A=p*p-N*q*q
        V=p+q*s
        return (q*(2*c+1)*V+T*abs(A)*W)//(W*V)

    p,q,pp,qq=s,1,1,0
    m,d=s,N-s*s
    while True:
        a=(s+m)//d
        P,Q=a*p+pp,a*q+qq
        if Q>=target:
            k=max(1,(target-qq+q-1)//q)
            S,U=k*p+pp,k*q+qq
            return min(((p,q,P,Q),(P,Q,p,q),(S,U,p,q)),
                       key=lambda row:radius(*row[:2])),radius
        p,q,pp,qq=P,Q,p,q
        m=a*d-m
        d,r=divmod(N-m*m,d)
        assert r==0

def wheel(N,L,K):
    mod=1
    allowed=[0]
    for d in (64,9,5,7,11,13,17):
        squares={i*i%d for i in range(d)}
        roots=[i for i in range(d) if (N*i*i+L*i+K)%d in squares]
        inverse=pow(mod,-1,d)
        allowed=[a+mod*((b-a)*inverse%d) for a in allowed for b in roots]
        mod*=d
    return mod,allowed

def solve(N,c,T):
    C=N+c*c
    (p,q,p2,q2),radius=basis(N,c,T)
    delta=p*q2-p2*q
    assert abs(delta)==1
    R=radius(p,q)
    A=p*p-N*q*q
    B=p*p2-N*q*q2
    E=p2*p2-N*q2*q2
    assert A and B*B-A*E==N and A*q2-B*q==p*delta
    L,K=2*c*p*delta,C*q*q-p*p
    mod,allowed=wheel(N,L,K)
    hits=set()
    tested=squared=0
    for u in allowed:
        for b in range(-R+(u+R)%mod,R+1,mod):
            H=(N*b+L)*b+K
            tested+=1
            if H<0:
                continue
            d=isqrt(H)
            if d*d!=H:
                continue
            squared+=1
            for z in (d,-d):
                a,r=divmod(c*q-B*b+z,A)
                if r:
                    continue
                t,y=a*q+b*q2,a*p+b*p2
                if 0<abs(t)<=T and y>=0:
                    X=c+N*t
                    assert X*X-N*y*y==C
                    hits.add((t,X,y))
    return R,tested,squared,sorted(hits),(p,delta)

def batch(C,c,R,p,delta):
    z=-c*R-p*delta
    product=1
    for _ in range(2*R+1):
        product=product*z%C
        z+=c
    return gcd(product,C)

C,rem=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
c=2370
N=C-c*c
assert rem==0 and sha256(str(C).encode()).hexdigest()==(
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2")
# Uses the previously ECPP-certified primality of this N.
T=c**3*isqrt(N)
out=solve(N,c,T)
assert (T.bit_length(),out[:4])==(450,(5373227,810437,0,[]))
assert batch(C,c,out[0],*out[-1])==1

def probe(N,c,T):
    o=solve(N,c,T)
    return o[3],batch(N+c*c,c,o[0],*o[-1])

assert probe(109,6,1)==([],5)
assert solve(109,6,84)[3]==[]
assert solve(109,6,85)[3]==[(85,9271,888)]
assert 145==1**2+12**2
assert probe(29,2,2)==([],3) and 33%9==6
assert solve(13,70,5)[3]==[(5,135,32)]
print("literal range, discriminant product, and all strict controls verified")
