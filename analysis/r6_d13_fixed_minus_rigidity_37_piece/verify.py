from array import array
from collections import defaultdict
from functools import cache
from hashlib import sha256
from itertools import combinations, product
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
import re

root = Path(__file__).resolve().parent
assert sha256((root/"axes.json").read_bytes()).hexdigest() == (
    "9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88")
assert sha256((root/"verify_axes.py").read_bytes()).hexdigest() == (
    "f3093ab854e955aa8bd15d6e84f62e4d6536efb47d0397fef4ffb6de5869b364")
src = run_path(str(root/"verify_axes.py"))
B,C,A,S,E,F = (src[k] for k in ("B","C","A","S","E","F"))
phi = cache(src["phi_at_3"])
V = isqrt(2*B*B+25)
P,Q = F[-2:]
pp,oo = (73,P,Q,13),(12,68,76,3)
assert all(pow(3,o,p)==1 and len({pow(3,h,p) for h in range(o)})==o
           for p,o in zip(pp,oo))
assert all((pow(3,e,p)==1)==bool((i&(F.index(p)+1)).bit_count()%2)
           for p in pp[:3] for i,e in enumerate(E,1))

def div(x,y):
    q,r = divmod(x,y)
    assert not r
    return q

orig = [(int(x["a_hex"],16),x["q"]*3**e*prod(phi(j) for j in x["J"]))
        for x,e in zip(src["axes"],(19486,21179))]
from ast import literal_eval
content=literal_eval((root/"compact_stock.txt").read_text())
assert sha256(repr(content).encode()).hexdigest()=="15edcf142df14ecae89ec6c454b94c42979592785a1e66dc52c1c8e64185823f"
stock=[(int(z,16),k) for z,k in content]
assert len(stock)==37 and stock==sorted(stock)
assert prod(z**k for z,k in stock)==div(S,C)
L,R=stock[:19],stock[19:]

def table(block):
    out=[(1,)*4]
    for x,k in block:
        out=[tuple(a*b%p for a,b,p in zip(v,w,pp))
             for e in range(k+1) for w in [tuple(pow(x,e,p) for p in pp)] for v in out]
    return out

def core(block,i):
    v=1
    for x,k in block:
        i,e=divmod(i,k+1)
        v*=x**e
    assert i==0
    return v

left,right=table(L),table(R)
assert (len(left),len(right))==(786432,262144)
index=defaultdict(list)
lp=[]
for i,(x,y,z,w) in enumerate(left):
    index[pow(x,12,73),pow(z,76,Q),pow(w,3,13)].append(i)
    lp.append(pow(y,68,P))
rinv=[tuple(pow(x,-o,p) for x,o,p in zip(v,oo,pp)) for v in right]
rp=[pow(v[1],68,P) for v in right]
slot={p:{pow(3,h,p):h for h in range(o)} for p,o in zip(pp,oo)}

inverses={}
for p in pp[:3]:
    inv=array("I",[0,1])+array("I",[0])*(p-2)
    for x in range(2,p):
        inv[x]=p-(p//x)*inv[p%x]%p
    inverses[p]=inv

terminal=[]
for n,(a,d) in enumerate(orig):
    b=div(A,a)
    M=169*a*a+b*b
    W=26*V-M
    delta=isqrt(W*W-676*S*S)
    lo,hi=isqrt((W-delta-1)//338)+1,isqrt((W+delta)//338)
    roots={}
    for p in pp[:3]:
        inv=inverses[p]; s=S%p
        target=((26-M)%p,(-26-M)%p)
        roots[p]=[x for x in range(1,p) if (169*x*x+(s*inv[x])**2)%p in target]
    roots[13]=[-2*S*pow(3*b,-1,13)%13]
    assert all(d%p in roots[p] for p in pp)
    targets={p:{pow(x,o,p) for x in roots[p]} for p,o in zip(pp,oo)}
    z=next(iter(targets[13]))
    counts=[0]*4
    for j,(u,v,w,inv13) in enumerate(rinv):
        for x,y in product(targets[73],targets[Q]):
            candidates=index.get((x*u%73,y*w%Q,z*inv13%13),())
            counts[0]+=len(candidates)
            for i in candidates:
                if lp[i]*rp[j]%P not in targets[P]:
                    continue
                counts[1]+=1
                addr=[]
                for p,c1,c2 in zip(pp,left[i],right[j]):
                    r=pow(c1*c2%p,-1,p)
                    addr.append({slot[p][x*r%p] for x in roots[p] if x*r%p in slot[p]})
                if not any(h%3 in addr[3] and h%4 in {x%4 for x in addr[1]}
                           and h%4 in {x%4 for x in addr[2]} for h in addr[0]):
                    continue
                counts[2]+=1
                C0=core(L,i)*core(R,j)
                h=max(1,(lo.bit_length()-C0.bit_length())*63093//100000)
                T=C0*3**h
                while T<lo: h+=1; T*=3
                while h>1 and T//3>=lo: h-=1; T//=3
                while h<=22609 and T<=hi:
                    counts[3]+=1
                    t=div(S,T)
                    N=M+169*T*T+t*t
                    orient=((3*b+2*t-13*(3*a+2*T))%26==0 and
                            (-2*b+3*t-13*(-2*a+3*T))%26==0)
                    mask=sum(1<<j for j,p in enumerate(pp[:3]) if N%p in (26,-26%p))|orient<<3
                    assert mask==sum(1<<j for j,o in enumerate(oo) if h%o in addr[j])
                    terminal.append((n,i,j,h,mask,T==d))
                    T*=3; h+=1
    print("COUNTS",n,counts,flush=True)
    assert counts==([984532,153,12,1],[984240,110,5,2])[n]
assert sorted(terminal)==[(0,100351,129282,19486,15,True),
                         (1,666577,121725,21179,15,True),
                         (1,666577,121725,21180,0,False)]

W=3**1292
for a,d in orig:
    b,t=div(A,a),div(S,d)
    U=div(169*a*a+b*b+169*d*d+t*t,26)
    for j,x,y in ((8,a,b),(16,d,t)):
        blocks=[prod(phi(j*3**k*r) for r in (1,17,19,323)) for k in (1,2,3)]
        assert all(x%D and y%D for D in blocks)
        assert all(gcd(D,H)==1 for D,H in combinations(blocks,2))
        X=W if j==8 else W*W
        for s,D in zip((1,3,9),blocks):
            assert D==X**(2*s)-X**s+1
            for p in (P,Q):
                assert D*pow(X,-2*s,p**3)%p**3==(
                    pow(X,-s,p**3)*(1+s*s*(X-1)**2)%p**3)
    for p in (P,Q):
        lam=div(W%(p*p)-1,p)
        assert lam
        forbid=set()
        for i,e in enumerate(E,1):
            if (i&(F.index(p)+1)).bit_count()%2:
                digit=div((U*U-pow(3,e,p*p))%(p*p),p)
                forbid.add(-digit*pow(2*U,-1,p)%p)
        for lm,lp in product(range(-13,14),repeat=2):
            c=-lam*pow(13,-1,p)*(
                (169*a*a-b*b)*lm+2*(169*d*d-t*t)*lp)%p
            assert c not in forbid and (c==0)==(lm==lp==0)

print("VERIFIED", sorted(terminal))
