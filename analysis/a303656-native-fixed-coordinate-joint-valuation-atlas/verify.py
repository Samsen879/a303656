from collections import Counter
from math import lcm

Q=103*131*151
P=127*Q
G,D=72*P*P,16*Q*Q
C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*((P+1)//2)
L=lcm(64,27,103,127,131,151)
labels=((C,C),(K+U,U),(K,U+W))

def read(m):
    M=G*m
    H,*hs=[(pow(3,a,M)+pow(5,b,M))%M for a,b in labels]
    ds=[(H-z)%M for z in hs]
    assert all(x%G==0 for x in ds)
    a,b=[x//G for x in ds]
    def at(k):
        N=D*((2+L*k)**2+179**2)
        return (N+a)%m,(N+b)%m
    return at

def chi(x,p):
    return 1 if pow(x%p,(p-1)//2,p)==1 else -1

order=((-1,-1),(-1,1),(1,-1),(1,1))
def atlas(p,d,c,parents,want,expected):
    assert D*L%p!=0
    h,m=p**d,p**(d+1)
    f=read(m)
    x,y=f(0)
    assert (y-x)%m==c*h and c
    roots=[k for k in range(h) if all(v%h==0 for v in f(k))]
    assert tuple(roots)==parents
    assert all((2+L*k)%p for k in roots)
    counts=Counter()
    states=[]
    for k in range(m):
        u,v=f(k)
        if u%h==v%h==0 and u and v:
            key=chi(u//h,p),chi(v//h,p)
            counts[key]+=1
            if key==want:
                states.append(k)
    theoretical=tuple(len(roots)*(p-2-x*chi(-c,p)
                          -y*chi(c,p)-x*y)//4 for x,y in order)
    assert tuple(counts[key] for key in order)==theoretical==expected
    return m,states

p,a=atlas(13,2,5,(63,156),(1,1),(4,6,6,6))
q,b=atlas(751,1,450,(488,546),(1,-1),(374,374,376,374))
rs=sorted(x+p*((y-x)*pow(p,-1,q)%q) for x in a for y in b)
assert len(rs)==len(set(rs))==2256

def count(B):
    return sum((B+p*q-1-r)//(p*q) for r in rs)

A,B=set(a),set(b)
low=10**6
assert count(low)==sum(k%p in A and k%q in B for k in range(low))==1
W0=1<<100
assert G*D*((2+L*W0)**2+179**2)<2**512 and C>512
assert (p*q,rs[0],count(W0))==(
    1239110197,859690,2307962408056016933719543)
assert read(p)(rs[0])==(676,1521)
assert read(q)(rs[0])==(75100,413050)

ss=(3**4+1,3**2+5**2,1+5**2)
assert ss==(82,34,26)
assert [h+x*x+y*y for h,(x,y) in zip(ss,((7,1),(7,7),(5,9)))]==[132]*3
assert 132-34==2*7**2
print(p*q,len(rs),rs[0],count(low),count(W0))
