# Replay: python3 -I -B -S code/digit_limits.py
from math import gcd
from random import Random

# Vectors in increasing powers.
def digits(z,a):
    v=[]
    while z:
        z,r=divmod(z,a)
        v.append(r)
    return v

def ev(f,a):
    v=0
    for c in f[::-1]:
        v=a*v+c
    return v

def divide(f,a):
    g=[]
    z=0
    for x in f[:0:-1]:
        z=z*a+x
        g.append(z)
    return g[::-1],z*a+f[0]

def check_power(r,d):
    q=25
    a=9**d
    h=(r-2)//2
    assert gcd(a*(a-1),q)==1
    v=[1]
    for j in range(1,h+1):
        for c in (q**j,a*q**j):
            v=[x-c*y for x,y in zip([0]+v,v+[0])]
    assert gcd(ev(v,1)*ev(v,a),q)==1
    for j in range(1,h+1):
        assert ev(v,q**j)==ev(v,a*q**j)==0
    m=r*r//4
    for j in range(h+1,h+5):
        for z in (q**j,a*q**j):
            for i in (r-2*h-1,r-2*h):
                assert ev(v,z)*z**i % q**m==0
    # Not both zero. P and Q interpolate the ratio at all r points.
    u=[1]
    for i in range(1,r+1):
        u=[x-q**i*y for x,y in zip([0]+u,u+[0])]
    P=[0]*(r+1)
    c=1
    for i in range(1,r+1):
        w,y=divide(u,q**i)
        assert y==0
        b=ev(w,q**i)
        P=[x*b+y*c*a**i for x,y in zip(P,w+[0])]
        c*=b
    f=gcd(c,*P)
    P=[x//f for x in P]
    c//=f
    assert all(ev(P,q**i)==c*a**i for i in range(1,r+1))
    assert gcd(P[0],c)%q**m==0

def check_collapse(a,t):
    f=[a*x for x in digits(a**(t-1),25)]
    if len(f)==1: f.append(0)
    f[0]-=25
    f[1]+=1
    u,z=divide(f,25)
    assert z==a**t
    assert (u[0]-1)%a==0 and all(x%a==0 for x in u[1:])
    assert sum(map(abs,f))<=26+24*a*(1+t*a.bit_length())
    for y in (-4,0,1,9,25,49):
        k=ev(u,y)
        assert k*sum((1-k)**i for i in range(t))%z==1%z

def perturb(d):
    x=9**d
    z=225**(d//250)
    m=(25**(2*d//3)+25**(d//3)+1)//3
    assert gcd(m,z)==1
    b=x+z*((1-x)*pow(z,-1,m)%m)
    assert x<b<x+m*z
    assert (b-1)%m==0 and gcd(b-1,25**d-1)%m==0
    assert (b-x)*51**d<x*50**d
    for i in range(1,10):
        assert (b**i-x**i)%z==0

def folded(a,d,t):
    b=25**d-1
    v=1
    V=[]
    for j in range(t+1):
        f=digits(v,25)
        V.append(f+[0]*(d-len(f)))
        v=v*a%b
    def prod(f,g):
        return [sum(f[j]*g[(i-j)%d] for j in range(d)) for i in range(d)]
    def diff(f,g):
        return [x-y for x,y in zip(f,g)]
    def plus(f,g):
        return [x+y for x,y in zip(f,g)]
    C={}
    for i in range(t+1):
        for j in range(t+1-i):
            w=diff(prod(V[i],V[j]),V[i+j])
            q,r=divmod(ev(w,25),b)
            assert r==0
            old=q
            c=[]
            for x in w:
                old,r=divmod(old+x,25)
                assert r==0 and 0<=old<=24*d
                c.append(old)
            assert old==q
            C[i,j]=c
    for i in range(t+1):
        for j in range(t+1-i):
            for k in range(t+1-i-j):
                assert plus(prod(V[i],C[j,k]),C[i,j+k])==plus(prod(V[k],C[i,j]),C[i+j,k])
    return len(C)

for d in range(1,30,2):
    for r in range(2,13):
        check_power(r,d)
for d in range(1,16):
    for t in range(1,11):
        check_collapse(9**d-1,t)
for k in range(5,10):
    perturb(3**k)
R=Random(572)
n=0
for d in range(1,34):
    for a in (9**d,R.randrange(1,25**d-1)):
        n+=folded(a,d,8)
print("Adams 165, collapse 150, nearby 5, carries",n)
