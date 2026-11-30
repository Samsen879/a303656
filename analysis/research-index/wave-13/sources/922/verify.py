from hashlib import sha256
from itertools import combinations
from math import gcd

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def cross(a,b):
    return tuple(a[(j+1)%3]*b[(j+2)%3]-a[(j+2)%3]*b[(j+1)%3]
                 for j in range(3))

def egcd(a,b):
    x,y,u,v=1,0,0,1
    while b:
        q,r=divmod(a,b)
        a,b=b,r
        x,y,u,v=u,v,x-q*u,y-q*v
    return (a,x,y) if a>0 else (-a,-x,-y)

def reduced(v):
    x,y,z=v
    g,r,s=egcd(x,y)
    assert gcd(g,z)==1
    a,b=(y//g,-x//g,0),(-z*r,-z*s,g)
    while True:
        if dot(a,a)>dot(b,b):
            a,b=b,a
        A,B=dot(a,a),dot(a,b)
        q=(2*B+A)//(2*A)
        if not q:
            break
        b=tuple(y-q*x for x,y in zip(a,b))
    if cross(a,b)!=v:
        b=tuple(-x for x in b)
    assert cross(a,b)==v
    return a,b

def det(a,b):
    return a[0]*b[1]-a[1]*b[0]

def mul(a,b,C):
    x,y=a
    u,v=b
    return x*u-C*y*v,x*v+y*u

def reflect3(x,n):
    return tuple(3*u-2*dot(x,n)*v for u,v in zip(x,n))

def check(v):
    C=dot(v,v)
    assert C%24==17 and v[0]%3==v[1]%3!=0 and v[2]%3==0
    a,b=reduced(v)
    A,B,H=dot(a,a),dot(a,b),dot(b,b)
    assert A*H-B*B==C and gcd(A,2*B,H)==1
    i=next(i for i in range(3) if v[i])

    def phi(x):
        r,t=cross(x,b)[i],cross(a,x)[i]
        assert r%v[i]==t%v[i]==0 and dot(x,v)==0
        r,t=r//v[i],t//v[i]
        return A*r+B*t,t

    roots=[]
    for e in (1,-1):
        n=(1,-1,e)
        assert dot(v,n)%3==0
        w=tuple(t//3 for t in reflect3(v,n))
        assert dot(w,w)==C
        u,z=reduced(w)
        A1,B1,H1=dot(u,u),dot(u,z),dot(z,z)
        assert A1*H1-B1*B1==C and gcd(A1,2*B1,H1)==1
        L=(phi(reflect3(u,n)),phi(reflect3(z,n)))
        c=cross(v,n)
        lam=next(j for j in (1,-1)
                 if all((a-j*b)%3==0 for a,b in zip(c,n)))
        r=next(j for j in range(-4,5)
               if j%3==(-lam)%3 and (j*j+C)%9==0)
        y=(-r,1)
        G=[mul(h,j,C) for h in ((9,0),(-3*r,3),mul(y,y,C))
             for j in ((A,0),(B,1))]
        index=abs(det(*L))
        assert index==gcd(*(det(*g) for g in combinations(G,2)))==9*A
        assert all(det(L[0],g)%index==det(g,L[1])%index==0 for g in G)
        roots.append(r)
    return roots

assert check((1,4,12))==check((1,4,24))==[-1,1]
assert 161==7*23 and 593==8**2+23**2
v,x=(1,4,24),(168,456,-83)
assert dot(v,x)==0 and dot(x,x)==493**2
for e in (1,-1):
    n=(1,-1,e)
    assert dot(reflect3(v,n),reflect3(x,n))==0
    assert dot(reflect3(x,n),reflect3(x,n))==(3*493)**2

C,r=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert r==0 and C.bit_length()==832
assert sha256(str(C).encode()).hexdigest()==(
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2")
S=C-2370**2
a,b=S,pow(2,(S-1)//4,S)
assert (b*b+1)%S==0
while b*b>S:
    a,b=b,a%b
from math import isqrt
v=(b,isqrt(S-b*b),2370)
assert dot(v,v)==C and check(v)==[4,-4]
assert 3**524<C<3**525
print("both literal ideal identities verified; C UNKNOWN")
