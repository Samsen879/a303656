from collections import defaultdict
from functools import cache
from itertools import combinations, product
from math import gcd, isqrt, prod

C=(20748,45220,13260,184756,15708,20020,12540)
P=(73,1181,29,5501,53,956353,5301533)
B=(0,2,4,5)
BM=53
N=10**7
FM=[prod(p for i,p in enumerate(P,1) if (i&j).bit_count()%2)
    for j in range(1,8)]

cert={
42521761:(11,(2,3,5,17,193)),
56625998353:(5,(2,3,7,11,83,197,937)),
4795973261:(2,(2,5,13,89,107,149)),
2093124281:(6,(2,5,13,4025239)),
37644053098601:(7,(2,5,13,14831,976231)),
1743831169:(7,(2,3,17,267131)),
6458150122561:(13,(2,3,5,17,43968887)),
43968887:(5,(2,13,499,3389)),
3833564416504313:(6,(2,7,17,15601,36873583)),
36873583:(5,(2,3,6145597)),
1418632417:(10,(2,3,19,31,8363)),
56227703611393:(5,(2,3,762637039)),
762637039:(3,(2,3,197,401,1609)),
282429005041:(23,(2,3,5,7,13,73)),
25480398173:(2,(2,19,335268397)),
335268397:(2,(2,3,37,27967)),
278733912072436804273:(5,(2,3,19,79,602033,6426101533)),
6426101533:(2,(2,3,29,89,207481)),
}
def strip(z,fs):
    for p in fs:
        assert z%p==0
        while z%p==0:
            z//=p
    return z

@cache
def prove(p):
    if p<=N:
        assert p>=2 and all(p%d for d in range(2,isqrt(p)+1))
        return
    a,fs=cert[p]
    assert strip(p-1,fs)==1 and pow(a,p-1,p)==1
    for q in fs:
        prove(q)
        assert gcd(pow(a,(p-1)//q,p)-1,p)==1

F={
40:(2,5,11,41,61,1181,42521761),
56:(2,5,29,41,547,1093,16493,647753,430697),
88:(2,5,23,41,67,89,661,3851,5501,570461,2382953,56625998353),
104:(2,5,41,53,398581,797161,4795973261,2093124281,37644053098601),
136:(2,5,41,103,137,307,1021,1871,34511,956353,1743831169,
     6458150122561,3833564416504313),
144:(2,5,7,13,17,19,37,41,73,97,193,577,757,769,6481,530713,
     1418632417,56227703611393,282429005041),
152:(2,5,41,761,1597,2851,31769,101917,363889,5301533,3302353,
     25480398173,278733912072436804273),
}
assert all(any(d%gcd(C[j]-C[i],C[k]-C[i])==0 for d in F)
           for i,j,k in combinations(range(7),3))
for d,fs in F.items():
    for p in fs:
        prove(p)
    assert strip(3**d-1,fs)==1
assert gcd(*(C[i]-C[B[0]] for i in B[1:]))==8
assert 3**8-1==2**5*5*41

def bit(x,p):
    assert x%p
    return int(pow(x,(p-1)//2,p)==p-1)

base=[]
for c,D in zip(C,FM):
    v=0
    for i,p in enumerate(P):
        r=(1-pow(3,c,p*p))%(p*p)
        z=p if D%p==0 else 1
        assert r%z==0 and r//z%p
        v|=bit((r//z)*(D//z),p)<<i
    base.append(v)
assert base==[15,38,63,80,23,39,103]
assert sum(bit(2,p)<<i for i,p in enumerate(P))==94

def xor(xs):
    r=0
    for x in xs:
        r^=x
    return r

def span(xs):
    s={0}
    for x in xs:
        s|={x^v for v in s}
    return s

def chi(q):
    return sum(bit(q,p)<<i for i,p in enumerate(P)) | ((q%8==5)<<7)

def masks(q):
    def groups(I,d):
        g=defaultdict(list)
        for i in I:
            g[pow(3,C[i],q**d)].append(i)
        return list(g.values())
    def walk(I,d,out):
        if len(I)==1:
            yield out
            yield out^(1<<I[0])
            return
        kids=groups(I,d+1)
        whole=sum(1<<i for i in I)
        if len(kids)<q:
            yield out^(whole if d%2 else 0)
        for J in kids:
            part=sum(1<<i for i in J)
            yield from walk(J,d+1,out^((whole^part) if d%2 else 0))
    return {m for I in groups(range(7),1) for m in walk(I,1,0)}

prime=bytearray(b'\1')*(N+1)
prime[:2]=b'\0\0'
for p in range(2,isqrt(N)+1):
    if prime[p]:
        prime[p*p:N+1:p]=bytes((N-p*p)//p+1)
large={p for fs in F.values() for p in fs if p>N and p%4==1}
pool=large|{p for p in range(5,N+1,4) if prime[p] and
    len({pow(3,C[i],p) for i in B})<4}
pool-=set(P)
pool=[(p,chi(p),sorted(m for m in masks(p) if (m&BM).bit_count() in (2,4)))
      for p in sorted(pool)]

def block(m,w):
    return sum(w<<(8*i) for i in B if m>>i&1)

for u,wanted in ((5,[0,0,3,10]),(11,[0,0,0,6])):
    V=[]
    for c,D,v in zip(C,FM,base):
        r=(u*u-pow(3,c,64))%64
        assert r%16==8 and (r//8*D)%8 in (1,5)
        V.append(v^94^(128 if (r//8*D)%8==5 else 0))
    W=span(V)
    assert len(W)==64 and xor(V[i] for i in B)==0
    assert chi(5) not in W and chi(41) not in W
    O=[(p,m,w) for p,w,ms in pool if w and w in W for m in ms]
    books=[]
    for k in range(4):
        D=defaultdict(list)
        for z in combinations(O,k):
            if len({p for p,m,w in z})==k and len(span(w for p,m,w in z))==2**k:
                D[xor(block(m,w) for p,m,w in z)].append(z)
        books.append(D)
    target=sum(V[i]<<(8*i) for i in B)
    raw=[]
    for k in (3,4,5,6):
        count=0
        for val,L in books[k//2].items():
            for X,Y in product(L,books[(k+1)//2].get(val^target,())):
                if X[-1]>=Y[0]:
                    continue
                Z=X+Y
                S=[w for p,m,w in Z]
                if len({p for p,m,w in Z})<k or len(span(S))!=2**k:
                    continue
                count+=1
                R=[V[i]^xor(w for p,m,w in Z if m>>i&1) for i in (1,3,6)]
                assert len(span(R))!=2**(6-k) or len(span(S+R))!=64
        raw.append(count)
    assert raw==wanted
    print(u,len(O),raw)

p,u=647753,149827813576533349
rr=[(u*u-pow(3,c,p**3))%(p**3) for c in C]
assert all(rr) and 50 in masks(p)
assert [int(r%p==0)+int(r%(p*p)==0) for r in rr]==[2,1,0,0,1,1,0]
M=prod(q*q for q in P)
a=3**(C[3]//2)
z,T=0,1
for r,m in ((1,M),(11,64),(10*3**6630,3**6633),(u,p**3)):
    z+=T*((r-z)*pow(T,-1,m)%m)
    T*=m
U=a+1+(z-a-1)%T
assert 25+a*a<25+U*U<=2*(25+a*a)
assert U%M==1 and U%64==11 and U%(p**3)==u
assert U//3**6630%27==10 and U%3**6630==0
assert prod(FM[i] for i in B)%3==2
print("PASS")
