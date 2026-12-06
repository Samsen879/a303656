#!/usr/bin/env python3
"""Exact two-whole-factor D13 height and CRT exclusion from 42623835."""
from ast import literal_eval
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict
from functools import cache
from hashlib import sha256
from itertools import combinations, product
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
import sys
from time import perf_counter

root = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
pins={
    "axes.json":"9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88",
    "verify_axes.py":"f3093ab854e955aa8bd15d6e84f62e4d6536efb47d0397fef4ffb6de5869b364",
    "compact_stock.txt":"5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6",
    "compact_origin_certificate.py":"5fb789fa3101032aae095e337273e8fd9b17a96d58893e0e86c961705c38d15d"}
for k,v in pins.items():
    assert sha256((root/k).read_bytes()).hexdigest()==v
src=run_path(str(root/"verify_axes.py"))
B,C,A,S,E,F,I=[src[k] for k in "B C A S E F I".split()]
atoms=run_path(str(root/"compact_origin_certificate.py"))["atoms"]
P,Q=F[-2:]
assert len(atoms)==168 and 16*13*73*P*Q*C*prod(q**c for q,c in atoms)==A
assert all(gcd(f,g)==1 for i,(f,c) in enumerate(atoms) for g,b in atoms[:i])
m=22610
V=isqrt(2*B*B+25)
H=26*(V-B)
stock=[(int(q,16),cap) for q,cap in literal_eval((root/"compact_stock.txt").read_text())]
assert C*prod(q**c for q,c in stock)==S
def comp(i,part):
    z=1
    for q,c in part:
        i,e=divmod(i,c+1)
        z*=q**e
    assert not i
    return z
d=comp(587364,stock[:19])*comp(139218,stock[19:])
t,rem=divmod(S,d)
assert not rem and d%3
W=5501
menu=atoms[:44]
extra=atoms[44:48]
free=prod(q**c for q,c in menu)
ext=prod(q**c for q,c in extra)
ref=int(src["axes"][0]["a_hex"],16)
pivot=16*13*73*P*Q
of=ref//gcd(ref,pivot*free)
rf,rem=divmod(A//C,pivot*free*of)
assert not rem
base=rf//gcd(rf,ext)
assert extra==[(54163,1),(61561,1),(68477,1),(78031,1)]
assert (A//C)%(base*pivot*free*ext)==0

e,mask,i,j,k=1,11,5732520,4024483,22570
r=prod(q for j,(q,_) in enumerate(extra) if (mask>>j)&1)
a=base*(13*2*73**e*P*Q)*r*comp(i,menu[:22])*comp(j,menu[22:])*3**k
b,rem=divmod(A,a)
assert not rem
L0,R0=b-13*a,t-13*d
x,rx=divmod(3*L0+2*R0,26)
y,ry=divmod(3*R0-2*L0,26)
U=B+2*(x*x+y*y)
assert rx==ry==0 and U%2**32==42623835
assert sha256(format(U,"x").encode()).hexdigest()=="652669b3e89c1d097996aca66c0e32f9ef11b6a95f7b584c5f5247c216c508a4"
def band(D,budget):
    j=isqrt(budget)
    w=j*j+52*D
    q=isqrt(w)
    return (q+(q*q<w)-j+25)//26,(q+j)//26
h0=H-(13*d-t)**2
L,R=band(A,h0)
Lall,Rall=band(A,H)
assert (13*a-b)**2>H and a<Lall<=L<R<=Rall


assert (U%64,U%3)==(27,2) and (U%P,U%Q,U%W)==(1,Q-1,W-1)
assert 26*U==169*(a*a+d*d)+b*b+t*t
def mul(x,y,r,s):
    return 2*(x*r-y*s),2*(x*s+y*r)
gp=mul(x,y,x+3*a+2*d,y-2*a+3*d)
gq=mul(x+3*a,y-2*a,x+2*d,y+3*d)
assert sum(v*v for v in gp)==U*U-B*B and sum(v*v for v in gq)==U*U-C*C
assert tuple(r-s for s,r in zip(gp,gq))==(24*a*d,10*a*d)
rows=[]
for j,p in enumerate(F,1):
    rr=[(pow(U,2,p*p)-pow(3,e,p*p))%(p*p) for e in E]
    if all(r and (r%p==0)==bool((i&j).bit_count()%2) for i,r in enumerate(rr,1)):
        rows.append(p)
assert rows==[W,P,Q] and all(pow(U,2,p)!=pow(3,e,p) for e,p in product(E,I))
assert [10**9*z//a for z in (Lall,L,R,Rall)]==[
    18481839709617960,18497910723905238,62029534246547586,62083472466268790]
assert sha256(f"{L:x}:{R:x}".encode()).hexdigest()=="5b0ae7ea7f4c8d4f0c269ea7da714c61d0aad7d2f53eb02260c55ad22579748c"
assert (13*a-b)**2*10**6//H==692527292059394138320
assert all(A%p==0 and A%p**2 and S%p for p in (P,Q))
assert A%W and S%W and (A&-A)==16 and A%13==0 and A%169 and S%13
print("ORIGIN_CONTROL",U%2**32,tuple(rows),(U%64,U%3),"42 inert and both signed norms","height",B<U<=V,flush=True)

def sqrtmod(x,p):
    x%=p
    if x==0:return (0,)
    if pow(x,(p-1)//2,p)!=1:return ()
    q,s=p-1,0
    while q%2==0:
        q//=2
        s+=1
    z=2
    while pow(z,(p-1)//2,p)!=p-1:z+=1
    c,r,t=pow(z,q,p),pow(x,(q+1)//2,p),pow(x,q,p)
    while t!=1:
        i,w=0,t
        while w!=1:
            i+=1
            w=w*w%p
        g=pow(c,1<<(s-i-1),p)
        r,c=r*g%p,g*g%p
        t,s=t*c%p,i
    assert r*r%p==x
    return tuple(sorted((r,p-r)))
for j,p in ((4,W),(6,P),(7,Q)):
    assert all((pow(3,e,p)==1)==bool((i&j).bit_count()%2) for i,e in enumerate(E,1))
TARGETS=(P,Q,W)
J={p:F.index(p)+1 for p in TARGETS}
def sha(data):
    return sha256(repr(data).encode()).hexdigest()
def feasible_lifts(u,v,p):
    # Map nonzero raw d residues to their sign and excluded second digits.
    s=S%p
    mp=(169*u*u+v*v)%p
    q=p*p
    mq=(169*u*u+v*v)%q
    powers=[pow(3,e,q) for e in E]
    roots={}
    for sign in (1,-1):
        h=(26*sign-mp)%p
        for disc in sqrtmod(h*h-676*s*s,p):
            for r in sqrtmod((h+disc)*pow(338,-1,p),p):
                assert r and (mp+169*r*r+(s*pow(r,-1,p))**2)%p==26*sign%p
                u0=(mq+169*r*r+(S%q*pow(r,-1,q))**2)*pow(26,-1,q)%q
                derivative=(2*(169*r-s*s*pow(r,-3,p))*pow(26,-1,p))%p
                slope=2*u0*derivative%p
                diffs=[(u0*u0-e)%q for i,e in enumerate(powers,1)
                       if (i&J[p]).bit_count()%2]
                assert all(x%p==0 for x in diffs) and len(diffs)==4
                if slope:
                    bad=tuple(sorted({-(x//p)*pow(slope,-1,p)%p for x in diffs}))
                elif any(x==0 for x in diffs):
                    continue
                else:
                    bad=()
                roots[r]=sign,bad
    return roots

def inert_prefix(u,v,p):
    sv=S%p
    m0=(169*u*u+v*v)%p
    pairs=[(x,sv*pow(x,-1,p)%p) for x in range(1,p)]
    if sv==0:
        pairs.extend((0,y) for y in range(p))
    bad={pow(3,e,p) for e in E}
    return tuple(sorted({x for x,y in pairs if
       (((m0+169*x*x+y*y)*pow(26,-1,p))**2)%p not in bad}))

@cache
def power3(k):
    return 3**k

acore,rem=divmod(a,power3(22570))
assert not rem and acore%3
def exact_e(v,p):
    e=0
    while v%p==0:
        e+=1
        v//=p
    return e
assert all(exact_e(a,p)==1 for p in (2,13,73,P,Q))
powers=[exact_e(acore,f) for f,c in atoms]
assert all(e<=c for e,(f,c) in zip(powers,atoms))
assert acore==2*13*73*P*Q*prod(f**e for e,(f,c) in zip(powers,atoms))
assert all((169*r*r+(S*pow(r,-1,128))**2)%128==26 for r in range(1,128,2))
bcore,rem=divmod(b,power3(m-22570))
assert not rem and acore*bcore==A//C
inc=[]
dec=[]
for i,((f,cap),e) in enumerate(zip(atoms,powers)):
    for delta in range(1,cap-e+1):
        x=f**delta
        u,r=divmod(bcore,x)
        assert not r
        inc.append((i,delta,x,u))
    for delta in range(1,e+1):
        x=f**delta
        u,r=divmod(acore,x)
        assert not r
        dec.append((i,delta,x,u))
Kbits=[0]*m
v3=1
for k in range(m):
    Kbits[k]=v3.bit_length()
    v3*=3
nbeg,nend=Lall.bit_length(),Rall.bit_length()
def possible_phases(core):
    n=core.bit_length()
    return range(bisect_left(Kbits,nbeg-n,1),bisect_right(Kbits,nend-n+1,1))

def exchange_family():
    for ia,da,alpha,bc in inc:
        for ib,db,beta,ac in dec:
            if ia!=ib:
                yield (ia,da,ib,-db),ac*alpha,bc*beta,"exchange"
    for left,right in combinations(inc,2):
        ia,da,alpha,bc=left
        ib,db,beta,_=right
        if ia!=ib:
            qq,rr=divmod(bc,beta)
            assert not rr
            yield (ia,da,ib,db),acore*alpha*beta,qq,"both_add"
    for left,right in combinations(dec,2):
        ia,da,alpha,ac=left
        ib,db,beta,_=right
        if ia!=ib:
            qq,rr=divmod(ac,beta)
            assert not rr
            yield (ia,-da,ib,-db),qq,bcore*alpha*beta,"both_remove"

stages=defaultdict(Counter)
gates=Counter()
physical=[]
for key,ac1,bc1,family in exchange_family():
    counts=stages[family]
    counts["moves"]+=1
    for k in possible_phases(ac1):
        u=ac1*power3(k)
        if not Lall<=u<=Rall:
            continue
        counts["minus_height"]+=1
        v=bc1*power3(m-k)
        if (169*(u%128)**2+(v%128)**2+26)%128!=26*27%128:
            continue
        counts["heads"]+=1
        shapes={p:feasible_lifts(u%p**2,v%p**2,p) for p in TARGETS}
        veto=tuple(p for p in TARGETS if not shapes[p])
        if veto:
            gates[veto]+=1
            continue
        counts["three_local"]+=1
        allowed=[inert_prefix(u%p,v%p,p) for p in I[:-1]]
        if not all(allowed):
            continue
        counts["inert_local"]+=1
        orientation=-2*S*pow(3*v,-1,13)%13
        assert orientation==5*(u//13)%13
        left_cost=(13*u-v)**2
        label=(*key,k,orientation,tuple(map(len,shapes.values())),tuple(map(len,allowed)))
        physical.append((label,u,v,shapes,band(S,H-left_cost)))

labels=[row[0] for row in physical]
assert len(set(labels))==len(labels)==sum(x["inert_local"] for x in stages.values())
assert tuple(tuple(v[k] for k in ("moves","minus_height","heads","three_local","inert_local"))
             for v in stages.values())==((7120,6025,1456,624,624),(3159,3504,920,383,383),(3916,747,179,79,79))
assert len(inc)==80 and len(dec)==89 and sha(labels)=="f54bb1d992a4fd579f37abf8acff8f7b5538ea9adb0079d433089b5b90e788f2"
print("MINUS_COUNTS",len(inc),len(dec),{k:dict(v) for k,v in stages.items()},
      sha(labels),dict(gates),flush=True)

# Construct outward fixed-point log2 enclosures with integer arithmetic only.
RAD=256
def fixed_log_bounds(number):
    shift=max(0,number.bit_length()-48)
    cut=number>>shift
    lo=RAD*shift+(cut**RAD).bit_length()-1
    ceil=((cut+bool(shift))**RAD-1).bit_length()
    return lo,RAD*shift+ceil

moduli=(P,Q,13)
D=prod(moduli)
cs=[D//p*pow(D//p,-1,p) for p in moduli]
assert gcd(S,D*W)==1 and len(stock)==37
assert all(gcd(x,y)==1 for i,(x,c) in enumerate(stock) for y,b in stock[:i])
assert all(x%3 for x,c in stock)

def halves(part):
    words=[1]
    bounds=[(0,0)]
    for f,c in part:
        lo,hi=fixed_log_bounds(f)
        words=[v*pow(f,e,D)%D for e in range(c+1) for v in words]
        bounds=[(a+e*lo,b+e*hi) for e in range(c+1) for a,b in bounds]
    return words,bounds

l0,h0=halves(stock[:19])
r0,h1=halves(stock[19:])
assert len(l0)==786432 and len(r0)==262144
lefts=defaultdict(list)
for i,r in enumerate(l0):lefts[r].append(i)
# Sort right IDs by their lower bounds. The width cap bounds which IDs can
# possibly supply the unmet lower height after accounting for the whole left.
max_left=max(hi for lo,hi in h0)
width_cap=max(hi-lo for lo,hi in h1)
right_order=sorted(range(len(r0)),key=lambda j:h1[j][0])
right_lower=[h1[j][0] for j in right_order]
right=[pow(v,-1,D) for v in r0]

def exact_row(qres,sh,p):
    return qres%p in sh and qres//p not in sh[qres%p][1]

def replay_actual(u,v,dd,shapes,ori):
    tt,rem=divmod(S,dd)
    assert not rem and dd%13==ori and u*v==A
    z1,z2=v-13*u,tt-13*dd
    xx,rx=divmod(3*z1+2*z2,26)
    yy,ry=divmod(3*z2-2*z1,26)
    assert rx==ry==0
    uu=B+2*(xx*xx+yy*yy)
    assert (uu%64,uu%3)==(27,2) and 26*uu==169*(u*u+dd*dd)+v*v+tt*tt
    gm=mul(xx,yy,xx+3*u+2*dd,yy-2*u+3*dd)
    gp=mul(xx+3*u,yy-2*u,xx+2*dd,yy+3*dd)
    assert sum(x*x for x in gm)==uu*uu-B*B
    assert sum(x*x for x in gp)==uu*uu-C*C
    assert tuple(h-l for h,l in zip(gp,gm))==(24*u*dd,10*u*dd)
    marks=[]
    for j,p in enumerate(F,1):
        rr=[(pow(uu,2,p*p)-pow(3,e,p*p))%(p*p) for e in E]
        if all(x and (x%p==0)==bool((i&j).bit_count()%2) for i,x in enumerate(rr,1)):
            marks.append(p)
    for p in TARGETS:assert exact_row(dd%(p*p),shapes[p],p)==(p in marks)
    badI=[(i,p) for i,e in enumerate(E,1) for p in I if pow(uu,2,p)==pow(3,e,p)]
    assert all(uu%p==shapes[p][dd%p][0]%p for p in (P,Q))
    return (uu%2**32,tuple(marks),badI,B<uu<=V,
            sha256(format(uu,"x").encode()).hexdigest(),tuple(uu%p for p in TARGETS))

# Independent literal control of the earlier changed-plus singleton, which
# should fail the new geometry and the W base gate even before valuation.
uc=acore*atoms[139][0]*power3(22462)
vc,rr=divmod(A,uc)
assert not rr
dc=comp(101130,stock[:19])*comp(206480,stock[19:])*power3(m)
check=replay_actual(uc,vc,dc,{p:feasible_lifts(uc%p**2,vc%p**2,p) for p in TARGETS},dc%13)
assert check[:5]==(3486667867,(P,Q),[],False,
          "275baee05aaa757c7ff96c3cb8e089d3cab7c4350c950f4f39c766c553af75dd")
print("PRIOR_CONTROL",check,flush=True)

start=perf_counter()
term=[]
phases=[]
nc=Counter()
for label,u,v,shapes,(Lplus,Rplus) in physical:
    ori=label[5]
    targets=sorted(sum(c*r for c,r in zip(cs,(ap,aq,ori)))%D
                   for ap,aq in product(shapes[P],shapes[Q]))
    assert len(set(targets))==len(targets)==len(shapes[P])*len(shapes[Q])
    for ell in (0,m):
        c3=power3(ell)
        targs=[target*pow(c3,-1,D)%D for target in targets]
        Lcores=(Lplus+c3-1)//c3
        Rcores=Rplus//c3
        nc["unpruned_queries"]+=len(right)*len(targs)
        if Lcores>Rcores or Rcores<1:
            phases.append((label[:5],ell,0,0))
            continue
        lo=fixed_log_bounds(max(1,Lcores))[0]
        hi=fixed_log_bounds(Rcores)[1]
        bed=bisect_left(right_lower,lo-max_left-width_cap)
        end=bisect_right(right_lower,hi)
        candidates=0
        for j in right_order[bed:end]:
            rl,ru=h1[j]
            if ru+max_left<lo: continue
            candidates+=1
            g=right[j]
            for r in targs:
                for i in lefts.get(r*g%D,()):
                    il,iu=h0[i]
                    box=(il+rl<=hi and iu+ru>=lo)
                    nc["PQ_orientation"]+=1
                    nc["joint_log_box"]+=box
                    dd=comp(i,stock[:19])*comp(j,stock[19:])*c3
                    if dd==d:
                        nc["old_plus"]+=1
                        continue
                    check=replay_actual(u,v,dd,shapes,ori)
                    assert check[3]==(Lplus<=dd<=Rplus) and (box or not check[3])
                    nc["PQ_exact"]+=P in check[1] and Q in check[1]
                    nc["W_base"]+=dd%W in shapes[W]
                    nc["three_exact"]+=all(p in check[1] for p in TARGETS)
                    nc["height"]+=check[3]
                    nc["three_height"]+=check[3] and all(p in check[1] for p in TARGETS)
                    nc["full"]+=check[3] and not check[2] and all(p in check[1] for p in TARGETS)
                    row=(label[:5],ell,i,j,box,check)
                    term.append(row)
                    print("NEW_CONTROL",row,flush=True)
        nc["queries"]+=candidates*len(targs)
        phases.append((label[:5],ell,candidates,len(targs)))
assert len(phases)==2*len(physical)==2172
assert nc==Counter(unpruned_queries=15988686848,queries=55035648)
assert sha(phases)=="95520c6380b00c54efbc415fff51bef9536f00d9455d7c8a5b3d1b7205c52e7d"
assert not term
print("FINAL","seconds",round(perf_counter()-start,2),dict(nc),sha(phases),sha(sorted(term)),
      flush=True)
