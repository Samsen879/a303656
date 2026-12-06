from functools import cache
from itertools import product
from math import gcd, isqrt, prod

b,c = 3**46189,3**11305
A,B = (b*b-c*c)//2,(b*b+c*c)//2
T = 3**8
ds = [d for d in range(1,8722) if 8721%d==0]

@cache
def phi(n):
    v=3**n-1
    for d in range(1,n):
        if n%d==0:
            v,r=divmod(v,phi(d))
            assert not r
    return v

W={d:phi(16*d)//(phi(16*d)&-phi(16*d)) for d in ds}
K={d:8*sum(gcd(j,d)==1 for j in range(1,d+1)) for d in ds}
ps=(97,577,769)
J=T*T-T+1
assert J==prod(ps) and B%J==0 and gcd(A,J)==1
assert all(all(p%d for d in range(2,isqrt(p)+1)) for p in ps)

for p in ps:
    q=T%p
    assert pow(q,3,p)==p-1 and pow(q,2,p)!=1
    for d in ds:
        v=W[d]*pow(pow(3,K[d],p),-1,p)%p
        if d==3:
            assert v==0
        elif d==1:
            assert v==(q+1)*pow(2*q,-1,p)%p
        elif d==17:
            continue
        elif d in (9,27):
            assert v==3
        elif d==51:
            assert v==17*pow(q,-1,p)%p
        elif d==57:
            assert v==19
        else:
            assert v==1

hits=[]
for k,j,l in product(range(-2,3),(-1,1),(-1,0,1)):
    ff=[]
    for p in ps:
        q=T%p
        C=9*pow(2,-1,p)*pow(3,k,p)*pow(17,j,p)*pow(19,l,p)%p
        rr=3*C*C*pow(q,-1-2*j,p)%p
        rho=C*(q+1)*pow(q,-1-j,p)%p
        assert rr==rho*rho%p
        if rr==1:
            ff.append(p)
    if ff:
        hits.append((k,j,l,tuple(ff)))
assert hits==[(-2,-1,0,(97,)),(2,1,-1,(769,))]
assert gcd(3*T-4*17**2,J)==97
assert gcd(3*(1-T)-4*17**2,J)==1
assert gcd(3**9*17**2+4*19**2,J)==769

def vp(a,p):
    k=0
    while a%p==0:
        a//=p
        k+=1
    return k

for S,R,p,e0,G0 in (
    ((1,),(9,27,51),97,442,1177),
    ((1,9,27,51),(57,513),769,2426,76),
):
    e=2-sum(K[d] for d in S)+sum(K[d] for d in R)
    assert e==e0
    X=3**e*prod(W[d] for d in S)
    Y=prod(W[d] for d in R)
    r,s=abs(X*X-Y*Y)//2,X*Y
    assert B%s==0 and gcd(X,Y)==gcd(r,s)==1
    assert s<3*r<9*s
    assert (r*r+s*s)*(A*A*s*s+B*B*r*r)<=(2*b**4+25)*r*r*s*s
    assert r%p==0 and A%p==(88 if p==97 else 760)
    assert [vp(r,l) for l in (2,5,7,13,73,6481)] == (
        [3,1,0,0,0,0] if p==97 else [3,1,1,0,0,0])

    q=73**2
    N=((A*pow(r,-1,q))**2+(B*pow(s,-1,q))**2)%q
    H=(r*r+s*s)%q
    G=G0
    assert (H*G+N*pow(G,-1,q))%q==2
    v=[(1-pow(3,d,q))%q for d in
       (20748,45220,13260,184756,15708,20020,12540)]
    assert all(v) and [i for i,a in enumerate(v,1) if a%73==0]==[1,3,5,7]

print("PASS", hits)
