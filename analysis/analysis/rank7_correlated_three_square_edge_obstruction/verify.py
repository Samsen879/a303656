from collections import Counter
from itertools import combinations
from math import gcd,isqrt,prod

def cf_base(C,k,s,count):
    D=k*s*s*C
    a0=isqrt(D)
    assert a0*a0<D
    a,u,Q=a0,0,1
    old,p,prev,q=0,1,1,0
    for i in range(count):
        old,p=p,a*p+old
        prev,q=q,a*q+prev
        u=a*Q-u
        Q,rem=divmod(D-u*u,Q)
        assert rem==0 and Q>0
        e=gcd(p,s*q)
        assert s%e==Q%(e*e)==0
        x,y=p//e,s*q//e
        L=Q//(e*e)
        sign=1 if i%2 else -1
        assert x*x-k*C*y*y==sign*L and gcd(L,C)==1
        yield (k,x,y),(sign,L)
        a=(a0+u)//Q

def batch_other_gcd(values):
    tree=[list(values)]
    while len(tree[-1])>1:
        row=tree[-1]
        tree.append([row[i]*(row[i+1] if i+1<len(row) else 1)
                     for i in range(0,len(row),2)])
    rem=tree[-1]
    for row in reversed(tree[:-1]):
        rem=[rem[i//2]%(v*v) for i,v in enumerate(row)]
    for v,r in zip(values,rem):
        assert r%v==0
        yield gcd(v,r//v)

def strip(n,g):
    return n//gcd(n,pow(g,n.bit_length(),n))

def primorial(B):
    sieve=bytearray(b"\1")*(B+1)
    sieve[:2]=b"\0\0"
    for p in range(2,isqrt(B)+1):
        if sieve[p]:
            sieve[p*p::p]=b"\0"*((B-p*p)//p+1)
    return prod(p for p in range(2,B+1) if sieve[p])

def graph(C,coords):
    L=[C-x*x for x in coords]
    E={}
    for i,j in combinations(range(len(coords)),2):
        x,y=coords[i],coords[j]
        D,r=L[i]*L[j],x*y
        assert D-r*r==C*(C-x*x-y*y)
        assert gcd(D,C)==1
        E[i,j]=(D,r)
    return L,E

C,rem=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert rem==0 and C.bit_length()==832 and gcd(C,21*39929)==1
N=C-2370**2
u,a=N,pow(2,(N-1)//4,N)
assert (a*a+1)%N==0
while a*a>N:
    u,a=a,u%a
v=(a,isqrt(N-a*a),2370)
witnesses=[v]
for h in ((1,-1,1),(1,-1,-1)):
    t,r=divmod(sum(x*y for x,y in zip(v,h)),3)
    assert r==0
    witnesses.append(tuple(x-2*t*y for x,y in zip(v,h)))
coords=[abs(x) for w in witnesses for x in w]
assert all(sum(x*x for x in w)==C for w in witnesses)
assert len(set(coords))==9 and all(gcd(x,C)==1 for x in coords)
L,E=graph(C,coords)
assert len(E)==36
count=0
for i,j,k in combinations(range(9),3):
    pairs=(E[i,j],E[i,k],E[j,k])
    D=prod(d for d,r in pairs)
    R=prod(r for d,r in pairs)
    root=L[i]*L[j]*L[k]
    assert root*root==D and (R+root)%C==0
    count+=1
assert count==84

cf={}
multiplicity=Counter()
for k in (1,39929):
    for s in (1,21):
        for key,row in cf_base(C,k,s,1024):
            if key in cf:
                assert cf[key]==row
            cf[key]=row
            multiplicity[key]+=1
assert Counter(multiplicity.values())=={1:3074,2:511}
V=[row[1] for row in cf.values()]+L
small=primorial(100000)
bits=[]
for x,g in zip(V,batch_other_gcd(V)):
    private=strip(x,g)
    rough=strip(private,gcd(private,small))
    assert isqrt(rough)**2!=rough
    bits.append(rough.bit_length())
assert len(bits)==3594 and (min(bits),max(bits))==(348,832)
print("literal",len(cf),len(L),len(E),count,min(bits),max(bits))

def control(C,witnesses,xy,factors):
    assert all(sum(x*x for x in w)==C for w in witnesses)
    vertices=list(dict.fromkeys(x for w in witnesses for x in w))
    L,E=graph(C,vertices)
    i,j=sorted(vertices.index(x) for x in xy)
    D,r=E[i,j]
    q=isqrt(D)
    assert q*q==D
    assert {gcd(r-q,C),gcd(r+q,C)}==set(factors)
    assert prod(factors)==C and gcd(*factors)==1

control(21,[(1,2,4)],(1,4),(3,7))
assert 21%7==0 and 21%49!=0
control(221,[(3,4,14),(6,8,11)],(11,14),(13,17))
assert 221==5**2+14**2 and gcd(5,14)==1
print("strict controls: 21 nonnorm split, 221 primitive norm split")
