from collections import Counter, defaultdict
from contextlib import redirect_stdout
from fractions import Fraction as F
from hashlib import sha256
from heapq import heappop, heappush
from io import StringIO
from itertools import combinations
from math import comb, gcd, isqrt, lcm
from pathlib import Path
from runpy import run_path
from subprocess import run
from tempfile import TemporaryDirectory

with redirect_stdout(StringIO()):
    original=run_path("sources/pr-213/verify_nine.py")
R,M=original["R"],original["M"]
H=10**12
def power(n,q,d,a,b):
    u,v=1,0
    for bit in bin(n)[2:]:
        u,v=(u*u+d*v*v)%q,2*u*v%q
        if bit=="1":
            u,v=(a*u+d*b*v)%q,(b*u+a*v)%q
    return u,v
def p10(n,q):
    return power(n,q,10,39480499,12484830)
def W(k,q):
    u=p10(4*(R+M*k),q)[0]-1
    return (u*u+180*u+12500)%q   # 2500 times the literal determinant polynomial
def factors(n):
    for p in range(2,isqrt(n)+1):
        if p*p>n:
            break
        if n%p==0:
            yield p
            while n%p==0:
                n//=p
    if n>1:
        yield n

def panel():
    sieve=bytearray(b"\1")*65001
    sieve[:2]=b"\0\0"
    for p in range(2,256):
        if sieve[p]:
            sieve[p*p::p]=b"\0"*(1+(65000-p*p)//p)
    ps=[p for p in range(3,65001,4) if sieve[p]]
    assert len(ps)==3257
    return ps

def count(a,m):
    return 0 if a>=H else 1+(H-1-a)//m
def digest(x):
    return sha256(repr(x).encode()).hexdigest()

def crt(a,m,b,n):
    g=gcd(m,n)
    diff=b-a
    if diff%g:
        return None
    d=n//g
    k=(diff//g)*pow(m//g,-1,d)%d if d!=1 else 0
    return a+k*m,m*d

ps=panel()
rows,roots,side,depth={},{},{},[]
for p in ps:
    symbol=pow(10,(p-1)//2,p)
    side[p]=1 if symbol==1 else -1
    T=p-side[p]
    for q in list(factors(T)):
        while T%q==0 and p10(2*M*T//q,p)==(1,0):
            T//=q
    assert p10(2*M*T,p)==(1,0) and all(p10(2*M*T//q,p)!=(1,0) for q in factors(T))
    u,v=p10(4*R,p)
    a,b=p10(4*M,p)
    addresses=[]
    for k in range(T):
        x=u-1
        if (x*x+180*x+12500)%p==0:
            addresses.append(k)
        u,v=(a*u+10*b*v)%p,(b*u+a*v)%p
    if not addresses:
        continue
    row=[];first=[]
    for s in addresses:
        a,m,r=s,T,0
        while a<H:
            base,q=p**(r+1),p**(r+2)
            f=W(a,q)
            carry=(W(a+m,q)-f)%q
            assert f%base==carry%base==0 and carry
            d=-(f//base)*pow(carry//base,-1,p)%p
            b=a+d*m
            assert W(b,q)==0 and b<m*p
            if not r:
                first.append(b%p)
            if r%2==0:
                row.extend(((a,m,1),(b,m*p,-1)))
            a,m,r=b,m*p,r+1
        depth.append((p,T,s,r,a))
    rows[p]=row
    roots[p]=(T,addresses,first)
assert (len(rows),sum(len(s) for _,s,_ in roots.values()),sum(map(len,rows.values())))==(103,221,624)
assert digest(sorted(roots.items()))=="24f8fbebc48ace5bfd5039f3df403ef8ddb58f1c1a8ad6ce81b346d8da756f3a"
assert digest(depth)=="29f1418933657e6a48e4324b357d0c0d8732888f589c96a022c59629486dfe83"
stops=Counter(t[3] for t in depth)
assert stops=={2:130,3:82,4:9}

weighted1=Counter()
weighted2=Counter()
for p,row in rows.items():
    weighted1[side[p]]+=sum(c*count(a,m) for a,m,c in row)
for p,q in combinations(rows,2):
    for a,m,c in rows[p]:
        for b,n,d in rows[q]:
            z=crt(a,m,b,n)
            if z is not None:
                weighted2[tuple(sorted((side[p],side[q])))]+=c*d*count(*z)
assert [weighted1[i] for i in (-1,1)]==[33127431235,93424684979]
assert [weighted2[i] for i in ((-1,-1),(-1,1),(1,1))]==[351408384,3093242529,3976615962]
print("Full native root/lift hashes, weighted moments and zero unresolved tails match",flush=True)

parent={p:p for p in rows}
def rep(p):
    while parent[p]!=p:
        p=parent[p]
    return p
for p,q in combinations(rows,2):
    if gcd(p*roots[p][0],q*roots[q][0])>1:
        a,b=sorted((rep(p),rep(q)))
        parent[b]=a
cc=defaultdict(list)
for p in rows:
    cc[rep(p)].append(p)
groups=sorted(cc.values())
assert len(groups)==92
scopes=[lcm(*(p*roots[p][0] for p in group)) for group in groups]
assert all(gcd(a,b)==1 for a,b in combinations(scopes,2))

def prod(A,B):
    out=Counter()
    for (a,m),c in A.items():
        for (b,n),d in B.items():
            z=crt(a,m,b,n)
            if z is not None and count(*z):
                out[z]+=c*d
    return {key:v for key,v in out.items() if v}

components=[]
for group in groups:
    keep={(0,1):1}
    for p in group:
        factor={(0,1):1}
        for a,m,c in rows[p]:
            factor[a,m]=factor.get((a,m),0)-c
        keep=prod(keep,{key:v for key,v in factor.items() if v})
    merged={key:-v for key,v in keep.items()}
    merged[0,1]=merged.get((0,1),0)+1
    components.append((group,{key:v for key,v in merged.items() if v}))
assert sum(len(a) for _,a in components)==558 and max(len(a) for _,a in components)==21
assert digest([(c,sorted(u.items())) for c,u in components])=="b89395ad4881b092623ffd57f3f6491b3316b164d52c72493d1119daad8d68d3"
maxT=max(t for t,_,_ in roots.values())
maxterm=max(m for _,u in components for a,m in u)
assert maxT**4<2**63 and maxterm<2**64
assert max(m for row in rows.values() for a,m,c in row)<2**64
print("CRT capacity",maxT,maxT**4,maxterm,"independent component support hash matches",flush=True)

with TemporaryDirectory(prefix="wave105-") as work:
    root=Path(work)
    src=root/"terms.txt"
    with src.open("w") as f:
        print(len(rows),file=f)
        for i,group in enumerate(groups):
            for p in group:
                T,S,_=roots[p]
                print(i,T,len(S),len(rows[p]),file=f)
                print(*S,file=f)
                for row in rows[p]:
                    print(*row,file=f)
        print(len(groups),file=f)
        for _,row in components:
            print(len(row),file=f)
            for (a,m),c in sorted(row.items()):
                print(a,m,c,file=f)
    exe=root/"audit"
    data=root/"cover.bin"
    run(["c++","-std=c++17","-O3","independent.cpp","-o",str(exe)],check=True)
    run([str(exe),str(src),str(data)],check=True)
    assert data.stat().st_size==8*6308807
    cover_hash=sha256(data.read_bytes()).hexdigest()
assert cover_hash=="1e91a6e975fd49e22b703e48ae759a4b5f7ecf952060044f8a98ad88cc945778"
print("Independent positive-cover SHA256",cover_hash,flush=True)

# Recompute the witness with the literal sqrt(250) coefficient, independent of the lift tables.
k=648098657296
hits=[]
for p in ps:
    depth0=0
    q=p
    while True:
        z=power(2*(R+M*k),q,250,39480499,2496966)[1]
        r=(100*z**4+36*z*z+5)%q
        if r:
            break
        depth0+=1
        q*=p
    if depth0%2:
        hits.append((p,depth0,r))
assert [p for p,e,r in hits]==[823,3547,6163,15139,23059,45307,53359,62639]
assert all(e==1 for p,e,r in hits)
assert sum(any(p in group for p,e,r in hits) for group in groups)==8
print("Direct literal witness",k,hits,flush=True)

S=[H,126540713949,7408503009,268463815,6797767]
def back(high):
    h=[0]*4+list(high)
    for j in range(3,-1,-1):
        h[j]=S[j]-sum(comb(t,j)*h[t] for t in range(j+1,9))
    assert min(h)>=0
    return h
high=[6180347,118039,1759,22,1]
h=back(high)
assert S[4]==sum(c*comb(t,4) for t,c in enumerate(h))
D=sum(comb(t-1,3)*h[t] for t in range(4,9))
assert D==6670568 and S[1]-S[2]+S[3]-D==H-h[0]==119394004187

dist=[1000]*70
dist[0]=0
queue=[(0,0)]
while queue:
    c,r=heappop(queue)
    if dist[r]!=c:
        continue
    for step,cost in ((1,1),(5,3),(15,5),(35,5)):
        s=(r+step)%70
        if c+cost<dist[s]:
            dist[s]=c+cost
            heappush(queue,(dist[s],s))
assert dist[S[4]%70]==17
lo,hi=H-back([S[4],0,0,0,0])[0],H-back([2,0,2,1,97110])[0]
assert (lo,hi)==(119393876988,119397275863)
print("Exact full multiplicity histogram",h,"correction",D,"union",H-h[0],"sharp moment interval",lo,hi)
