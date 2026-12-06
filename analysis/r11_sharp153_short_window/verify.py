from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations, product
from math import isqrt, lcm

R = [tuple(map(int,s.split())) for s in open("rows.txt") if s.strip()]
W,H,J = R[:14],R[14:44],R[44:]
assert len(R) == len({r[0] for r in R}) == 47
assert sha256(''.join('%d\t%d\t%d\t%d\n'%r for r in sorted(R)).encode()).hexdigest() == (
    "83d81bbccb4db5f9cecc7fa026da575b8f933fbcceb3002eb85157385a2fd324")

def factors(n):
    out = []
    for q in range(2,isqrt(n)+1):
        if n%q == 0:
            out.append(q)
            while n%q == 0:
                n //= q
    return out+([n] if n>1 else [])

def prime(p):
    return all(p%i for i in range(2,isqrt(p)+1))

for p,m,a,b in R:
    assert prime(p) and m == (p if p%4==3 else p*p)
    for z,k in ((9,a),(5**18,b)):
        if (p,z) == (5,5**18):
            assert k==1 and z%m==0
        else:
            assert pow(z,k,m)==1 and all(pow(z,k//d,m)!=1 for d in factors(k))
    assert (p>=max(factors(lcm(a,b)),default=1)**2) == ((p,m,a,b) in H)

extra = {2191199,2505631,3016583,3507883,4038487,4136747,4451179,4549439}
readers = set()
for p in range(1+2*4913,5_000_001,2*4913):
    if p%4 != 3 or not prime(p):
        continue
    ks = []
    for z in (9,5**18):
        k = p-1
        for d in factors(k):
            while k%d == 0 and pow(z,k//d,p)==1:
                k //= d
        ks.append(k)
    if p>=max(factors(lcm(*ks)),default=1)**2 and any(k%4913==0 for k in ks):
        readers.add(p)
assert readers == {r[0] for r in H} | extra

def masks(a):
    return [sum(1<<x for x in range(r,153,a)) for r in range(a)]

A,B,C,D,E = map(masks,(3,5,10,11,21))
S = {a|b|c|d|e for a,b,c,d,e in
     product(A,B,C,[u|v for u,v in combinations(D,2)],E)}
hist = Counter()
for s in S:
    u = s.bit_count()
    if u <= 102:
        continue
    F,G = [0]*39,[0]*65
    for x in range(153):
        if not (s>>x)&1:
            F[x%39] += 1
            G[x%65] += 1
    hist[u,sum(sorted(F)[-2:])+max(G)] += 1
assert len(S)==111375
assert hist=={(103,8):156,(103,9):88,(103,10):18,(104,8):8,(104,9):6}
assert max(map(sum,hist))==113

core,tail = W[:10],sorted(W[10:]+H+J)
P = (3,5,10,11,11,21,39,39,65,136)
r = (1,3,0,3,4,2,17,27,6,5)
assert tuple(row[2] for row in core)==P
assert len(tail)==37 and min(row[2] for row in tail)==406
assert 113+2+len(tail)==152
free = [x for x in range(152) if all(x%a!=t for a,t in zip(P,r))]
assert len(free)==37

def read(row,x):
    m=row[1]
    return (pow(9,x,m)+5**18)%m

nu = [read(row,x) for row,x in zip(core+tail,r+tuple(free))]
assert all(any(read(row,x)==v for row,v in zip(core+tail,nu)) for x in range(152))
assert all(read(row,152)!=v for row,v in zip(core+tail,nu))

q=17
assert Counter((a%q**3==0,b%q**3==0) for _,_,a,b in H)=={
    (True,True):29,(True,False):1}
rows=[]
for p,_,a,b in H:
    if b%q**3:
        continue
    L=lcm(a,b)
    U=[pow(9,i*(a//q),p) for i in range(q)]
    assert len(set(U))==q
    reps={}
    for g in U[1:]:
        for h in U[1:]:
            if g!=h:
                t=(g-1)*pow(h-g,-1,p)%p
                reps[pow(t,q,p)]=t
    caps=defaultdict(lambda:1)
    for t in reps.values():
        z=pow(t,L,p)
        C=Counter(pow(1+t*u,q,p) for u in U if (1+t*u)%p)
        caps[z]=max(caps[z],max(C.values()))
    g=pow(9,(a//q)*pow(a//q**3,-1,q),p)
    h=pow(5**18,(b//q)*pow(b//q**3,-1,q),p)
    slope=next(j for j in range(1,q) if pow(g,j,p)==h)
    rows.append((p,L,caps,slope,len(reps)))
assert sum(r[-1] for r in rows)==3277

bounds=[]
for c,d in product(range(2),range(18)):
    T=q
    Z=defaultdict(list)
    for p,L,caps,slope,_ in rows:
        z=pow(3,c*L,p)*pow(5,-d*L,p)%p
        T+=caps[z]
        if z==p-1:
            Z[slope].append(max(0,16-caps[z]))
    bounds.append(T+max(sum(map(max,Z.values())),
                        max(map(sum,Z.values()),default=0)))
assert max(bounds)==229
assert all(a%4913==0 or b%4913==0 for _,_,a,b in J)
assert 289-max(bounds)-3*17==9
print("PASS: 47 exact rows; 276 residual tests; sharp 153; digit spares 60 and 9")
