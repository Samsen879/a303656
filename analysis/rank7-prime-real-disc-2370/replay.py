import json
from math import gcd, isqrt
from pathlib import Path

C,rem=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
u=2370
M=C-u*u
assert not rem and gcd(C,10*u)==1 and M%4==1

def add(P,Q,n,a):
    if P is None:return Q
    if Q is None:return P
    x,y=P
    X,Y=Q
    if x==X:
        if (y+Y)%n==0:return None
        assert y==Y
        s=(3*x*x+a)*pow(2*y,-1,n)%n
    else:
        s=(Y-y)*pow(X-x,-1,n)%n
    z=(s*s-x-X)%n
    return z,(s*(x-z)-y)%n

def mul(P,k,n,a):
    R=None
    for bit in bin(k)[2:]:
        R=add(R,R,n,a)
        if bit=='1':R=add(R,P,n,a)
    return R

n=M
rows=json.loads(Path(__file__).with_name("M_ecpp.json").read_text())
for ni,t,s,a,(x,y) in rows:
    assert n==ni and n>3 and gcd(n,6)==1 and s>0
    q,r=divmod(n+1-t,s)
    assert r==0 and (isqrt(isqrt(n))+2)**2<q<n
    a,x,y=a%n,x%n,y%n
    b=(y*y-x*x*x-a*x)%n
    assert gcd(4*a**3+27*b*b,n)==1
    S=mul((x,y),s,n,a)
    assert S is not None and mul(S,q,n,a) is None
    n=q
f=2504323
assert len(rows)==38 and n==4595908526371
assert n-1==2*3**3*5*7*971*f
assert f*f>n and all(f%k for k in range(2,isqrt(f)+1))
assert pow(2,n-1,n)==1 and gcd(pow(2,(n-1)//f,n)-1,n)==1
print("certified prime M", M.bit_length(), len(rows), n)

def cf(M, limit):
    S=isqrt(M)
    P,Q,a=0,1,S
    k,prev=0,1
    seen=set()
    for i in range(limit):
        state=(P,Q,i%2)
        if state in seen:return
        seen.add(state)
        k,prev=a*k+prev,k
        P=a*Q-P
        Q,r=divmod(M-P*P,Q)
        assert not r and Q>0
        a=(S+P)//Q
        yield i,k,Q if i%2 else -Q

small={}
power=5
while (4*power)**2<M:
    small[power]=small[4*power]=True
    power*=5
assert len(small)==356
count=0
for i,k,N in cf(M,8192):
    count+=1
    assert N not in small
assert count==8192
print("aux prefix", count, len(small)//2, k.bit_length())

for m, roots in ((5,(2,3)),(25,(12,13)),(625,(88,537))):
    assert tuple(r for r in range(m) if (r*r-M)%m==0)==roots

assert len(list(cf(401,10)))==3
assert not any(N in (5,20) for _,_,N in cf(401,10))
assert (17,76016042,5) in cf(409,100)
assert 1537329309**2-409*76016042**2==5
print("controls", 401, 409, 1537329309, 76016042)
