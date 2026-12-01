import os, sys
from bisect import bisect_left, bisect_right
from collections import defaultdict
from hashlib import sha256
from itertools import product
from math import isqrt, prod
from pathlib import Path

home = Path.cwd()
sys.path.insert(0,str(home/"independent"))
from rebuild import A,B,C,S,PRIMES,INERT,EXPONENTS
from plus_stock import stock
from plus_joint_certificate import P0 as P,P1 as Q,d_roots
from phase_quotient import psi,MOD,phase_to_target

src = Path(sys.argv[1]).resolve()
assert sha256(src.read_bytes()).hexdigest()==(
    "6c1aba2f5f73423c35024e587f3571ee2b580cfc201c5c102655d0d74f73bdb4")
ns = {}
os.chdir(src.parent)
try:
    exec(src.read_text().split("\ndef join(ps,ls):",1)[0],ns)
finally:
    os.chdir(home)
assert (ns["A"],ns["B"],ns["C"],ns["S"])==(A,B,C,S)
fixtures = ns["good"]
assert len(fixtures)==14

N,V = 22610,isqrt(2*B*B+25)
bar,m = MOD//2,3104628
assert bar%m==0 and S%128==25 and pow(3,(Q-1)//2,Q)==Q-1
assert 4*(2*V-2*A)<17*S

def chi(d):
    assert d%2
    return 1 if d%8 in (1,7) else -1

def leg(d):
    return 1 if pow(d,(Q-1)//2,Q)==1 else -1

def sig(d):
    return psi(d%P,d%Q)%bar,chi(d)*leg(d)

pm = stock()
def half(blocks):
    out = [(0,1,1,1,0)]
    stride = 1
    for p,e in blocks:
        q,t = sig(p)
        s = chi(p)
        out = [((x+i*q)%bar,y*t**i,h*s**i,d*p**i,key+i*stride)
               for x,y,h,d,key in out for i in range(e+1)]
        stride *= e+1
    return out

def bounds(W):
    d = isqrt(W*W-4*S*S)
    return isqrt((W-d+1)//2-1)+1,isqrt((W+d)//2)

def windows(lo,hi):
    return [((lo+3**h-1)//3**h,hi//3**l)
            for l,h in ((2,N-2),(1,N-1))]

def phase(D,lo,hi,parity):
    a,b = 1,N
    while a<b:
        k = (a+b)//2
        if D*3**k<lo:
            a=k+1
        else:
            b=k
    a += (parity-a)%2
    return a if a<N and D*3**a<=hi else None

left,right = half(pm[:16]),half(pm[16:])
L = len(left)
assert (L,len(right))==(98304,8192)
lsup = prod(p**e for p,e in pm[:16])
e0,e1 = windows(*bounds(2*V-2*A))

def included(row,window):
    _,_,_,r,_ = row
    a,b = window
    return r*lsup>=a and r<=b

E0 = {r[4] for r in right if included(r,e0)}
E1 = {r[4] for r in right if included(r,e1)}
assert E0==E1 and len(E0)==1000
assert sha256(b"".join(k.to_bytes(2,"little") for k in sorted(E0))).hexdigest()==(
    "853e06ffa763de97c4ae9e7fa4e475af58b4aff56bd92f23c6c563304d5127cc")
rkeep = [r for r in right if r[4] in E0 and r[4]>>11==2]
assert len(rkeep)==500

boxes = defaultdict(list)
for q,t,h,d,i in left:
    boxes[q%m,t,h].append((d,i,q))
for v in boxes.values():
    v.sort()
leftid = {i:(q,t,h,d) for q,t,h,d,i in left}
rightid = {i:(q,t,h,d) for q,t,h,d,i in right}

def targets(a,b,s):
    out = defaultdict(set)
    for u,v in product(d_roots(a,b,P),d_roots(a,b,Q)):
        if u<=P-u and v<=Q-v:
            out[psi(u,v)%bar,s*leg(v)].add((u,v))
    return out

def check(a,b,D,k):
    d = D*3**k
    e,rem = divmod(S,d)
    assert rem==0 and a*b==A
    U = (a*a+b*b+d*d+e*e)//2
    assert B<U<=V and (U%64,U%3)==(27,2)
    x,y = (b-a)//2,(e-d)//2
    assert U==B+2*(x*x+y*y)
    assert 4*((x*(x+a)-y*(y+d))**2+(x*(y+d)+y*(x+a))**2)==U*U-B*B
    assert 4*(((x+a)*x-y*(y+d))**2+((x+a)*(y+d)+y*x)**2)==U*U-C*C
    rows = []
    for j,p in enumerate(PRIMES,1):
        ds = [(pow(U,2,p*p)-pow(3,E,p*p))%(p*p) for E in EXPONENTS]
        if all(v and (v%p==0)==bool((i&j).bit_count()%2)
               for i,v in enumerate(ds,1)):
            rows.append(p)
    bad = [(p,i) for p in INERT for i,E in enumerate(EXPONENTS,1)
           if (pow(U,2,p)-pow(3,E,p))%p==0]
    return U%2**32,10000*(25+U*U)//(25+B*B),tuple(rows),tuple(bad)

def lookup(a,audit=False):
    b,rem = divmod(A,a)
    assert rem==0 and a%4==2 and a%3
    s = {1:1,17:-1}[(a//2)**2%32]
    lo,hi = bounds(2*V-a*a-b*b)
    ww = windows(lo,hi)
    tags = targets(a,b,s)
    proj = {(q%m,t) for q,t in tags}
    total,full,phase_count,check_count = 0,0,0,0
    for q,t,h,R,j in rkeep:
        ranges = [((low+R-1)//R,high//R) for low,high in ww]
        for w,z in sorted(proj):
            for u in (1,-1):
                rs = boxes.get(((w-q)%m,z*t,u))
                if not rs:
                    continue
                parity = int(s*u*h==-1)
                low,high = ranges[parity]
                if audit:
                    aa,bb = ww[parity]
                    check_count += sum(aa<=d*R<=bb for d,_,_ in rs)
                l = bisect_left(rs,(low,-1,-1))
                r = bisect_right(rs,(high,L,bar))
                for d,i,v in rs[l:r]:
                    total += 1
                    key = ((q+v)%bar,z)
                    if key not in tags:
                        continue
                    full += 1
                    D = d*R
                    k = phase(D,lo,hi,parity)
                    if k is None:
                        continue
                    ks = set()
                    for x,y in tags[key]:
                        for x0,y0 in product((x,P-x),(y,Q-y)):
                            ph = phase_to_target(D%P,D%Q,x0,y0)
                            if ph is not None:
                                ks.add(ph%646)
                    if k%646 not in ks:
                        continue
                    phase_count += 1
                    obs = check(a,b,D,k)
                    assert len(obs[2])<7 or obs[3]
                    print("TERMINAL",i+L*j,k,obs)
    assert total<=25*len(proj)<=400
    if audit:
        assert total==check_count
    return total,full,phase_count

counts = []
for key,(a,_,_) in sorted(fixtures.items()):
    out = lookup(a,key==43251087)
    assert out[1:]==(0,0)
    counts.append(out[0])
    print("ENDPOINT",key,out)
assert counts==[38,39,74,55,31,55,62,30,42,41,40,69,31,31]
assert sum(counts)==638

a,_,_ = fixtures[43251087]
b = A//a
s = {1:1,17:-1}[(a//2)**2%32]
lo,hi = bounds(2*V-a*a-b*b)
tags = targets(a,b,s)

def literal(code):
    jr,il = divmod(code,L)
    _,_,x,dl = leftid[il]
    _,_,y,dr = rightid[jr]
    assert jr in E0 and jr>>11==2
    D = dl*dr
    k = phase(D,lo,hi,int(s*x*y==-1))
    assert k is not None
    return sig(D),k,check(a,b,D,k)

key,k,obs = literal(404236998)
assert (key,k,obs)==((7079208,-1),4376,(2308068187,18094,(),((11,1),(11,5))))
proj = (key[0]%m,key[1])
assert key not in tags and proj==(869952,-1)
assert {z for z,t in tags if (z%m,t)==proj}=={1947471708}
print("PROJECTION_ALIAS",key,proj,k,obs)

a0 = literal(413967195)
a1 = literal(418311538)
assert a0==((740731435,-1),2498,(4043539035,10355,(),()))
assert a1==((740731435,-1),1432,(1764182107,13441,(),()))
assert a0[0] not in tags and 413967195+418311538!=805306367
print("EXACT_KEY_COLLISION",a0,a1)
