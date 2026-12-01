from ast import literal_eval
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict
from functools import cache
from hashlib import sha256
from itertools import combinations, product
from math import isqrt, prod
from pathlib import Path
from runpy import run_path

from sys import argv
root = Path(argv[1]) if len(argv) > 1 else Path(".")
pins = {
    "axes.json": "9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88",
    "verify_axes.py": "f3093ab854e955aa8bd15d6e84f62e4d6536efb47d0397fef4ffb6de5869b364",
    "compact_stock.txt": "5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6",
    "compact_origin_certificate.py": "5fb789fa3101032aae095e337273e8fd9b17a96d58893e0e86c961705c38d15d",
}
for name, digest in pins.items():
    assert sha256((root / name).read_bytes()).hexdigest() == digest
src = run_path(str(root / "verify_axes.py"))
B, C, A, S, E, F, I = [src[k] for k in "B C A S E F I".split()]
minus = run_path(str(root / "compact_origin_certificate.py"))["atoms"]
plus = [(int(x,16), n) for x,n in
        literal_eval((root / "compact_stock.txt").read_text())]
m = 22610
V = isqrt(2*B*B+25)
W = 26*V
assert 7*V < 10*B and B > 25*C and S%13
assert all((169*x*x+(S*pow(x,-1,128))**2)%128 == 26
           for x in range(1,128,2))

def div(x,y):
    q,r = divmod(x,y)
    assert r == 0
    return q

@cache
def p3(k):
    return 3**k

def band(D):
    K = 26*(V-(B-D))
    J = isqrt(K*K-676*D*D)
    return isqrt((K-J-1)//338)+1, isqrt((K+J)//338)

def sides(stock,x,N):
    y = div(N,x)
    up,down = [],[]
    for i,(z,n) in enumerate(stock):
        if n == 1:
            assert (x%z==0)!=(y%z==0)
            (down if x%z==0 else up).append((i,z))
    return up,down

def limbs(side,n):
    return sorted((prod(z for i,z in t),tuple(i for i,z in t))
                  for t in combinations(side,n))

def phases(core,L,H):
    low,high = (L+core-1)//core,H//core
    left,right = 0,m+1
    while left < right:
        mid = (left+right)//2
        if p3(mid) < low:
            left = mid+1
        else:
            right = mid
    return (k for k in (left,left+1) if k<=m and p3(k)<=high)

r = src["axes"][1]
a0 = div(int(r["a_hex"],16),73)*5301533
b0 = div(A,a0)
c0 = r["q"]*prod(src["phi_at_3"](j) for j in r["J"])
S0 = div(S,p3(m))
t0 = div(S0,c0)
assert div(a0,p3(m))%3 and b0%3 and c0%3 and t0%3

left,right = [],[]
L,H = band(A)
scale = 1<<80
lo,hi = L*scale//a0,H*scale//a0+1
up,dn = sides(minus,a0,A)
axis = 0
for i,j in ((1,2),(2,1),(1,3),(3,1)):
    X,Y = limbs(up,i),limbs(dn,j)
    keys = [x for x,_ in X]
    for y,di in Y:
        for x,ui in X[bisect_left(keys,(lo*y+scale-1)//scale):
                      bisect_right(keys,hi*y//scale)]:
            if not L*y <= a0*x <= H*y:
                continue
            axis += 1
            r = x*pow(y,-1,128)%128
            mr = 169*(a0%128*r)**2+(b0%128*pow(r,-1,128))**2
            if (mr+26)%128 != 26*27%128:
                continue
            a,b = div(a0*x,y),div(b0*y,x)
            left.append((169*a*a+b*b,ui,di,m,-2*S*pow(3*b,-1,13)%13,a,b))
    del X,Y,keys
L,H = band(S)
up,dn = sides(plus,c0,S0)
for i,j in ((1,2),(2,1)):
    for (x,ui),(y,di) in product(limbs(up,i),limbs(dn,j)):
        c,f = div(c0*x,y),div(t0*y,x)
        for l in phases(c,L,H):
            if 0<l<m:
                d,t = c*p3(l),f*p3(m-l)
                right.append((169*d*d+t*t,ui,di,l,d%13,d,t))
assert (axis,len(left),len(right)) == (58308,14544,3759)

primes = (29,1181)
marks = tuple(F.index(p)+1 for p in primes)
base,bad = [],[]
for p,j in zip(primes,marks):
    assert all(e%2==0 and
               (pow(3,e,p)==1)==bool((i&j).bit_count()&1)
               for i,e in enumerate(E,1))
    base.append({26%p,-26%p})
    bad.append({s*26*pow(3,e//2,p*p)%(p*p)
                for i,e in enumerate(E,1) if (i&j).bit_count()&1
                for s in (-1,1)})
assert list(map(len,bad))==[8,8]

unclipped,clipped = [],[]
signed = Counter()
for i,j in product((0,1),repeat=2):
    p,q = 29**(1+i),1181**(1+j)
    targets = list(product((base,bad)[i][0],(base,bad)[j][1]))
    index = defaultdict(list)
    for v,r in enumerate(right):
        index[r[4],r[0]%p,r[0]%q].append((r[0],v))
    for bucket in index.values():
        bucket.sort()
    n0,n1 = 0,0
    for u,r in enumerate(left):
        M,ori = r[0],r[4]
        a,b = M%p,M%q
        for x,y in targets:
            bucket = index.get((ori,(x-a)%p,(y-b)%q),())
            n = bisect_right(bucket,(W-M,len(right)))
            n0 += len(bucket)
            n1 += n
            for _,v in bucket[:n]:
                signed[u,v] += (-1)**(i+j)
    unclipped.append(n0)
    clipped.append(n1)
assert unclipped == [1584,8,234,2] and clipped == [1273,6,191,2]
assert set(signed.values()) <= {0,1}
hits = {k for k,n in signed.items() if n}

def row(U,j,p):
    n = pow(U,2,p*p)
    return all((r:=(n-pow(3,e,p*p))%(p*p)) and
               (r%p==0)==bool((i&j).bit_count()&1)
               for i,e in enumerate(E,1))

by_orientation = defaultdict(list)
for v,s in enumerate(right):
    by_orientation[s[4]].append((s[0]%29,s[0]%1181,v))
direct = set()
for u,r in enumerate(left):
    M = r[0]
    p,q = M%29,M%1181
    for x,y,v in by_orientation[r[4]]:
        if (p+x)%29 in base[0] and (q+y)%1181 in base[1]:
            U = div(M+right[v][0],26)
            assert (U%64,U%3)==(27,2) and B<U
            if U<=V and all(row(U,j,p) for j,p in zip(marks,primes)):
                direct.add((u,v))
assert direct==hits and len(hits)==1078
# Output-sensitive variant: base-only bucket, then check the two exact gates.
sparse = defaultdict(list)
for i, t in enumerate(right):
    R,ori=t[0],t[4]
    sparse[ori,R%29,R%1181].append((R,i))
for bucket in sparse.values():
    bucket.sort()
seen=set()
probes=base_hits=bad29=bad1181=badboth=0
for u,x in enumerate(left):
    M,ori=x[0],x[4]
    for a,b in product(base[0],base[1]):
        probes+=1
        bucket=sparse.get((ori,(a-M)%29,(b-M)%1181), ())
        n=bisect_right(bucket,(W-M,len(right)))
        for R,v in bucket[:n]:
            base_hits+=1
            total=M+R
            e29=total%841 in bad[0]
            e1181=total%1394761 in bad[1]
            bad29+=e29
            bad1181+=e1181
            badboth+=e29 and e1181
            if not(e29 or e1181): seen.add((u,v))
assert (probes,base_hits,bad29,bad1181,badboth)==(58176,1273,191,6,2)
assert seen==hits==direct
print("sparse exact equal addresses",probes,base_hits,bad29,bad1181,badboth,len(seen))

def address(pair):
    u,v = pair
    return left[u][1:4],right[v][1:4]

def gaussian(x,y,r,s):
    return 2*(x*r-y*s),2*(x*s+y*r)

ledger = []
for u,v in sorted(hits,key=address):
    M,_,_,k,_,a,b = left[u]
    R,_,_,l,_,d,t = right[v]
    assert (a*b,d*t)==(A,S) and div(a,p3(k))%3 and div(d,p3(l))%3
    x = div(3*(b-13*a)+2*(t-13*d),26)
    y = div(3*(t-13*d)-2*(b-13*a),26)
    U = B+2*(x*x+y*y)
    assert 26*U==M+R and B<U<=V and (U%64,U%3)==(27,2)
    G = gaussian(x,y,x+3*a+2*d,y-2*a+3*d)
    H = gaussian(x+3*a,y-2*a,x+2*d,y+3*d)
    assert (sum(z*z for z in G),sum(z*z for z in H))==(U*U-B*B,U*U-C*C)
    assert tuple(h-g for g,h in zip(G,H))==(24*a*d,10*a*d)
    rows = tuple(p for j,p in enumerate(F,1) if row(U,j,p))
    assert 29 in rows and 1181 in rows
    if all(pow(U,2,p)!=pow(3,e,p) for p in I for e in E):
        ledger.append((address((u,v)),U%2**32,rows))
assert Counter(len(r[-1]) for r in ledger)=={2:289,3:27}
print(sha256(repr(sorted(address(x) for x in hits)).encode()).hexdigest())
print(sha256(repr(ledger).encode()).hexdigest())
