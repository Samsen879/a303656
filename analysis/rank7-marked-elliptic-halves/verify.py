from hashlib import sha256
from math import gcd, isqrt, prod

def saturated(n,a):
    a=gcd(n,a)
    while (b:=gcd(n,a*a))!=a:
        a=b
    return a

def curve(v,n):
    a,b,c=(x*x%n for x in v)
    assert (a+b+c)%n==0
    assert gcd(n,2*prod(v)*(a-b)*(a-c)*(b-c))==1
    A,B=(a*b+a*c+b*c)%n,a*b*c%n
    return A,B,(0,prod(v)%n)

def add(P,Q,A,n):
    if P is None:return Q
    if Q is None:return P
    x,y=P
    u,v=Q
    if x==u and (y+v)%n==0:return None
    a,b=(3*x*x+A,2*y) if P==Q else (v-y,u-x)
    assert gcd(b,n)==1,('denominator',gcd(b,n))
    l=a*pow(b,-1,n)%n
    X=(l*l-x-u)%n
    return X,(l*(x-X)-y)%n

def halves(v,n):
    s=prod(v)
    H=set()
    for a,b in ((1,1),(1,-1),(-1,1),(-1,-1)):
        r,t,u=a*v[0],b*v[1],-a*b*v[2]
        x=r*t+r*u+t*u
        H.add((x%n,(-s-(r+t+u)*x)%n))
    assert len(H)==4
    return H

def cov(A,B):
    return A,A**3+8*B**2,A**6-32*A**3*B**2-256*B**4

for z,want in [(168,31),(9468,31**2)]:
    v=(1,4,z)
    n=sum(t*t for t in v)
    A,B,P=curve(v,n)
    assert n%8==1 and saturated(n,cov(A,B)[2])==want
    q=31
    A,B,P=curve(v,q)
    q2=add(P,P,A,q)
    q3=add(q2,P,A,q)
    assert add(q2,q3,A,q) is None
    assert all(add(H,H,A,q)==P for H in halves(v,q))
    print('control',n,want)

assert 28241%31**2==372 and 31%4==3
assert 89643041==496**2+9455**2

C,r=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert r==0 and C.bit_length()==832
assert sha256(str(C).encode()).hexdigest()==(
    '1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2')

m0=C-2370**2
a,b=m0,pow(2,(m0-1)//4,m0)
assert (b*b+1)%m0==0
while b*b>m0:a,b=b,a%b
v=(b,isqrt(m0-b*b),2370)
assert sum(t*t for t in v)==C

W=[v]
for e in (1,-1):
    normal=(1,-1,e)
    k,r=divmod(sum(x*y for x,y in zip(v,normal)),3)
    assert r==0
    W.append(tuple(x-2*k*y for x,y in zip(v,normal)))

for v in W:
    assert sum(t*t for t in v)==C
    A,B,P=curve(v,C)
    assert gcd(C,prod(cov(A,B)))==1
    assert all((y*y-x**3-A*x-B)%C==0 and add(Q,Q,A,C)==P
               for Q in halves(v,C) for x,y in (Q,))
    P2=add(P,P,A,C)
    P3=add(P2,P,A,C)
    P5=add(P2,P3,A,C)
    PP=(P2,add(P3,P3,A,C),add(P5,P5,A,C))
    assert all(Q is not None and (Q[1]**2-Q[0]**3-A*Q[0]-B)%C==0
               for Q in PP)
    print('native: [2]P, [6]P, [10]P affine at every divisor prime')
print('C UNKNOWN')
