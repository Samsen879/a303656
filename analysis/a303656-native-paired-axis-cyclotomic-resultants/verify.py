from math import gcd, isqrt, lcm

Q=103*131*151
P=127*Q
G,D=72*P*P,16*Q*Q
C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*((P+1)//2)
e,j,w=C//U,K//U,W//U
assert (C,K,W)==(e*U,j*U,w*U)
marks=(64,27,103,127,131,151)
L=lcm(*marks)

def target(k):
    return G*D*((2+L*k)**2+179**2)

F=target(0)
assert F==G*D*5*13*17*29
assert tuple((F//G)%m for m in marks)==(16,2,0,73,0,0)
assert target(2**100)<2**512 and C>512

def det(A):
    last=sgn=1
    for k in range(len(A)-1):
        if not A[k][k]:
            r=next((i for i in range(k+1,len(A)) if A[i][k]),None)
            if r is None:
                return 0
            A[k],A[r]=A[r],A[k]
            sgn=-sgn
        p=A[k][k]
        for i in range(k+1,len(A)):
            for j in range(k+1,len(A)):
                A[i][j]=(p*A[i][j]-A[i][k]*A[k][j])//last
        last=p
    return sgn*A[-1][-1]

def polynomial(d,r,i,flip,F):
    t,s=(r,1) if flip else (1,r)
    a=[F]+[0]*(d-1)
    for c,n in ((1,e*t),(1,e*s),
                (-1,(j+(i==0))*t),(-1,(1+w*i)*s)):
        a[n%d]+=c
    return a

def resultant(a,d,l):
    step=d//l
    n=d-step
    A=[[0]*n for _ in range(n)]
    for j in range(n):
        for i,c in enumerate(a):
            k=(i+j)%d
            if k<n:
                A[k][j]+=c
            else:
                for h in range(k-n,n,step):
                    A[h][j]-=c
    return abs(det(A))

def branch(d,l,r,i,flip,F):
    a=polynomial(d,r,i,flip,F)
    N=resultant(a,d,l)
    assert N
    b,c=(5,3) if flip else (3,5)
    x,y=pow(b,U,N),pow(c,U,N)
    phi=sum(pow(x,h*(d//l),N) for h in range(l))
    g=gcd(N,phi,y-pow(x,r,N))
    return gcd(g,sum(a[h]*pow(x,h,g) for h in range(d)))

for l,b in ((3,2),(5,2),(7,1),(13,1),(17,1),(19,1),(31,1)):
    for a in range(1,b+1):
        d=l**a
        assert all(branch(d,l,r,i,flip,F)==1
                   for r in range(d) for i in (0,1)
                   for flip in (False,True))
    print(l**b, (1,1))

labels=((C,C),(K+U,U),(K,U+W))
def actual(k,m):
    M=G*m
    H,*hs=[(pow(3,a,M)+pow(5,b,M))%M for a,b in labels]
    v=[(target(k)+H-z)%M for z in hs]
    assert all(a%G==0 for a in v)
    return tuple(a//G for a in v)

p=751
assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
assert pow(3,U,p)==pow(5,U,p)==80 and pow(80,5,p)==1
assert actual(0,64)==(20,9) and actual(0,p)==(334,334)
assert actual(2741,p*p)==(685*p,384*p)
assert actual(32781,p**3)==(360*p*p,138518195)
assert 138518195%p**2==450*p
for k,want in ((0,1),(2741,751),(32781,751)):
    f=target(k)
    a=polynomial(5,1,0,False,f)
    assert a==polynomial(5,1,1,False,f)==[f,-1,1,0,0]
    assert resultant(a,5,5)==f**4-5*f+5
    assert branch(5,5,1,0,False,f)==want
    print(k,want,actual(k,751**3))
