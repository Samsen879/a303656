from math import gcd, isqrt, lcm, prod
from sys import argv

T=3**34884
N1,r=divmod(185*(T*T+1)+306*T,26**2*17)
N2,s=divmod(185*(T*T+1)-306*T,8**2*17)
C1,a=divmod(N1,2956614893)
C2,b=divmod(N2,353*1093*3557)
C=(C1,C2)
D=3*29*5501
assert r==s==a==b==0 and gcd(C1,C2)==1
assert all(gcd(n,2*3*5*13*17*29*37*5501)==1 for n in (*C,N1,N2))

def chi(n):
    return (next(j for j in range(4) if pow(3,j,5)==n%5)
           +next(j for j in range(4) if pow(6,j,37)==pow(n,9,37)))%4

qchi=[chi(x) if gcd(x,185)==1 else -1 for x in range(185)]
z29=[pow(x,14,29) for x in range(29)]
z5501=[pow(x,2750,5501) for x in range(5501)]

def rho(n):
    return ((1 if n%3==1 else -1)
            *(1 if z29[n%29]==1 else -1)
            *(1 if z5501[n%5501]==1 else -1))

assert rho(C1)==rho(C2)==1
assert all(rho(p)==1 and pow(D,(p-1)//2,p)==1
           for p in (353,1093,3557,2956614893))

def target_base():
    B=1<<26
    sieve=bytearray(b"\1")*(B+1)
    sieve[:2]=b"\0\0"
    for p in range(2,isqrt(B)+1):
        if sieve[p]:
            sieve[p*p::p]=b"\0"*(((B-p*p)//p)+1)
    count=[0,0]
    batch=[[],[]]
    hits=[[],[]]
    def flush(i):
        if batch[i]:
            g=gcd(C[i],prod(batch[i]))
            if g>1:
                hits[i].extend(p for p in batch[i] if g%p==0)
            batch[i].clear()
    p=sieve.find(b"\1")
    while p!=-1:
        if p%4==1 and qchi[p%185]>=0 and p not in (29,5501) and rho(p)==-1:
            ch=qchi[p%185]
            for i,good in enumerate((ch==2*((p-1)//4)%4,ch==0)):
                if good:
                    count[i]+=1
                    batch[i].append(p)
                    if len(batch[i])==2048:
                        flush(i)
        p=sieve.find(b"\1",p+1)
    for i in range(2):
        flush(i)
    assert count==[247188,247010] and hits==[[],[]]
    print("target prime base",B,count,hits)

def distinct_primes(n):
    d=2
    while d*d<=n:
        if n%d==0:
            yield d
            while n%d==0:
                n//=d
        d+=1
    if n>1:
        yield n

def zpow(j,m):
    x,y=1,0
    a,b=13,4
    while j:
        if j&1:
            x,y=(x*a-y*b)%m,(x*b+y*a)%m
        a,b=(a*a-b*b)%m,(2*a*b)%m
        j//=2
    return x,y

def overlap(n,j,plus):
    x,y=zpow(j,n)
    return gcd(n,x if plus and j%2 else y)

def primitive_index(n,j,plus):
    g=overlap(n,j,plus)
    bad=prod(overlap(n,j//p,plus) for p in distinct_primes(j))
    while (t:=gcd(g,bad))>1:
        g//=t
    # Restore the full valuation in n for each retained prime.
    z,w=g,n//g
    while (t:=gcd(w,g))>1:
        z*=t
        w//=t
    return z

js=(7,88,889,739153723)
replay=[]
for j in js:
    replay.append((primitive_index(N1,j,True),
                   primitive_index(N2,j,False)))
    assert all(overlap(n,j,s)==gcd(n,pow(T,j,n)-1)
               for n,s in ((N1,True),(N2,False)))
assert replay==[(1,1093),(1,353),(1,3557),(2956614893,1)]
K=lcm(*js)
assert K==750980182568
assert [overlap(C1,K,True),overlap(C2,K,False)]==[1,1]
print("native index",replay,"union",K)

x,y=3**46189,3**11305
A,B=(x*x-y*y)//2,(x*x+y*y)//2
R=(A//104)**2+(B//153)**2
h=185**2
labels=(20748,45220,13260,184756,15708,20020,12540)
for j,p,ds,sgn in ((3,29,(2,14,15,27),28),
                   (4,5501,(156,2286,3215,5345),1)):
    assert gcd(2*h*R*C1*C2,p)==1 and len(set(ds))==4
    assert all(p%d for d in range(2,isqrt(p)+1))
    for d in ds:
        U=(h*d+R*pow(d,-1,p))*pow(2,-1,p)%p
        assert all(((U*U-pow(3,k,p))%p==0)==bool((i&j).bit_count()%2)
                   for i,k in enumerate(labels,1))
        assert pow(d,(p-1)//2,p)==sgn

V=isqrt(2*x**4+25)
H=(V+isqrt(V*V-h*R))//h
bounds=[(H//n).bit_length() for n in C]
assert bounds==[35860,35856] and [(t-1)//26 for t in bounds]==[1379,1379]
print("native support upper bound bits",bounds)
target_base()

if "--order" in argv:
    L=lcm(*range(1,512,2))
    assert L.bit_length()==734
    for i,n in enumerate(C):
        x=pow(D,L,n)
        gs=[]
        for s in range(1,17):
            if s>=2:
                gs.append(gcd(n,x+1))
            x=x*x%n
        assert gs==[1]*15
        print("rho order ladder",i,len(gs),set(gs))
