from math import gcd,isqrt
from itertools import product
from hashlib import sha256
C, rem=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert rem==0
assert sha256(str(C).encode("ascii")).hexdigest()=="1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2"
v=[128916982706367659184975506323183631099041300896493020546538744904594774139282385620671300231797933928017912833688229769994187,92113250084859084375297365744225484374862967150530999465421176889665101953781670368156392389000408458984893710275025608812430,2370]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def cross(a,b):return tuple(a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3))
def eg(a,b):
    if not b:return a,1,0
    d,x,y=eg(b,a%b)
    return d,y,x-(a//b)*y
def gram(v):
    x,y,z=v
    g,a,b=eg(x,y)
    U,V=(-y//g,x//g,0),(-a*z,-b*z,g)
    assert cross(U,V)==tuple(v)
    while True:
        if dot(V,V)<dot(U,U):U,V=V,U
        k=(2*dot(U,V)+dot(U,U))//(2*dot(U,U))
        if not k:break
        V=tuple(t-k*s for t,s in zip(V,U))
    A,B,D=dot(U,U),dot(V,V),abs(dot(U,V))
    assert A*B-D*D==C and 0<=2*D<=A<=B
    return A,B,D
points=[v]
for s in [1,-1]:
    n=(1,-1,s)
    t,r=divmod(dot(n,v),3)
    assert r==0
    points.append([x-2*t*y for x,y in zip(v,n)])
assert all(dot(w,w)==C and gcd(*w)==1 and all(gcd(C,d)==1 for d in w) for w in points)
G=[gram(w) for w in points]
K=sum(G[0][:2])+2*G[0][2]
assert len({row[0] for row in G})==3
primes=(3,5,7,11,13,17)
squares={p:{i*i%p for i in range(p)} for p in primes}
def test(z):
    A,B,D=z
    ib,jb=isqrt(B*(K-1)//C),isqrt(A*(K-1)//C)
    dr=[]
    for i,j in product(range(-ib,ib+1),range(-jb,jb+1)):
        n=A*i*i+2*D*i*j+B*j*j
        if (i>0 or i==0 and j>0) and gcd(i,j)==1 and n<K:
            assert isqrt(n)**2!=n
            dr.append((i,j,n))
    ct={p:0 for p in primes}
    for counts in product(*(range((2*K-1)//n+1) for i,j,n in dr)):
        t=sum(c*d[2] for c,d in zip(counts,dr))
        if t>=2*K:continue
        J=sum(counts[k]*counts[l]*(dr[k][0]*dr[l][1]-dr[k][1]*dr[l][0])**2
              for k in range(len(dr)) for l in range(k))
        if J:
            disc=t*t-4*C*J
            p=next(p for p in primes if disc%p not in squares[p])
            ct[p]+=1
    return len(dr),list(ct.values())
assert [test(z) for z in G]==[(3,[10,10,8,1,1,1]),(3,[4,9,5,2,0,0]),(4,[10,12,11,3,1,0])]
for (A,B,_),want in zip(G,[(1,3),(1,3),(2,0)]):
    delta=(A+B)**2-4*C
    assert (delta%3,delta%5)==want
print("three different saturated Gram profiles; 31,20,37 templates rejected; original rank 7 UNKNOWN")
