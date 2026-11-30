from functools import cache
from math import gcd,lcm,isqrt

Q=103*131*151
P=127*Q
G,D=72*P*P,16*Q*Q
C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*((P+1)//2)
e,j,w=C//U,K//U,W//U
marks=(64,27,103,127,131,151)
L=lcm(*marks)
def F(k):
    return G*D*((2+L*k)**2+179**2)
assert (C,K,W)==(e*U,j*U,w*U)
assert F(0)==G*D*32045 and F(2**100)<2**512 and C>512
assert tuple(F(0)//G%m for m in marks)==(16,2,0,73,0,0)

def det(A):
    prev=sign=1
    for k in range(len(A)-1):
        if not A[k][k]:
            t=next((i for i in range(k+1,len(A)) if A[i][k]),None)
            if t is None:
                return 0
            A[k],A[t]=A[t],A[k]
            sign=-sign
        p=A[k][k]
        for i in range(k+1,len(A)):
            for j in range(k+1,len(A)):
                A[i][j]=(p*A[i][j]-A[i][k]*A[k][j])//prev
        prev=p
    return sign*A[-1][-1]

def divide(a,b):
    a=list(a)
    q=[0]*(len(a)-len(b)+1)
    for i in range(len(q)-1,-1,-1):
        q[i]=a[i+len(b)-1]
        for j,c in enumerate(b):
            a[i+j]-=q[i]*c
    assert not any(a)
    return q

@cache
def phi(d):
    a=[-1]+[0]*(d-1)+[1]
    for i in range(1,d):
        if d%i==0:
            a=divide(a,phi(i)[0])
    h=[1]+[0]*(len(a)-2)
    v=[]
    for _ in range(d):
        v.append(h)
        h=[x-h[-1]*y for x,y in zip([0]+h[:-1],a[:-1])]
    assert h==v[0]
    return a,v

def egcd(a,b):
    if not b:
        return a,1,0
    g,x,y=egcd(b,a%b)
    return g,y,x-(a//b)*y

def mixed(a,b,k):
    d,g=lcm(a,b),gcd(a,b)
    cp,tab=phi(d)
    n=len(cp)-1
    support=[1,1]
    phases={}
    maxbits=0
    for r in range(b):
        if gcd(r,b)==1:
            phases.setdefault(r%g,r)
    for r in phases.values():
        u,v=d//a,d//b*r
        unit,h,jj=egcd(u,v)
        assert unit==1
        for i in (0,1):
            terms=((F(k),0),(1,e*u),(1,e*v),
                   (-1,(j+1-i)*u),(-1,(1+i*w)*v))
            M=abs(det([[sum(c*tab[(s+t)%d][z] for c,s in terms)
                        for t in range(n)] for z in range(n)]))
            assert M
            maxbits=max(maxbits,M.bit_length())
            while (bad:=gcd(M,15*G*d))>1:
                M//=bad
            if M==1:
                continue
            x,y=pow(3,U,M),pow(5,U,M)
            t=pow(x,h,M)*pow(y,jj,M)%M
            z=gcd(M,x-pow(t,u,M),y-pow(t,v,M),
                  sum(c*pow(t,s,M) for s,c in enumerate(cp)))
            z=gcd(z,sum(c*pow(t,s,z) for c,s in terms))
            support[i]=lcm(support[i],z)
    return tuple(support),len(phases),n,maxbits

def actual(k,m):
    M=G*m
    H,*s=[(pow(3,a,M)+pow(5,b,M))%M
          for a,b in ((C,C),(K+U,U),(K,U+W))]
    r=[(F(k)+H-v)%M for v in s]
    assert all(v%G==0 for v in r)
    return tuple(v//G for v in r)

panel=((3,5),(5,7),(5,15),(25,15),(15,25),
       (9,15),(3,25),(7,15),(19,3),(15,9))
rows=[mixed(a,b,0) for a,b in panel]
assert all(z[0]==(1,1) for z in rows)
assert max(z[2] for z in rows)==48
assert max(z[3] for z in rows)==5902
print("native k=0: 10 empty supports, maximum 48 and 5902 bits")

for a,b,k,p,i,c in ((5,15,25475,47251,1,10862),
                     (19,3,46341,87211,0,39911)):
    assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
    for x,m in ((3,a),(5,b)):
        assert pow(x,U*m,p)==1
        assert all(pow(x,U*d,p)!=1 for d in range(1,m) if m%d==0)
    z=mixed(a,b,k)[0]
    assert z==((p,1) if i==0 else (1,p))
    assert actual(k,p*p)[i]==c*p
    print((a,b),k,z,c)
