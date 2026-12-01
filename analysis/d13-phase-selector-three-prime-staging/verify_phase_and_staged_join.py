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

def lower(core,cut):
    lo,hi=1,m
    while lo<hi:
        k=(lo+hi)//2
        if core*power3(k)<cut: lo=k+1
        else: hi=k
    return lo

def squared_shapes(a,b,p):
    # Each nonzero square root z retains the U sign and the forbidden p-adic digits.
    inv26=pow(26,-1,p*p)
    q=p*p
    mq=(169*(a%q)**2+(b%q)**2)%q
    s=S%q
    M=mq%p
    roots={}
    for eps in (1,-1):
        r=(26*eps-M)%p
        for disc in sqrtmod(r*r-676*s*s,p):
            z=(r+disc)*pow(338,-1,p)%p
            if not z or pow(z,(p-1)//2,p)!=1:
                continue
            U0=(mq+169*z+s*s*pow(z,-1,q))*inv26%q
            assert U0%p==eps%p
            slope=2*U0*(169-s*s*pow(z,-2,p))*inv26%p
            diffs=[(U0*U0-pow(3,e,q))%q for i,e in enumerate(E,1)
                   if (i&J[p]).bit_count()%2]
            assert len(diffs)==4 and all(v%p==0 for v in diffs)
            if slope:
                bad=tuple(sorted({-(v//p)*pow(slope,-1,p)%p for v in diffs}))
            elif 0 in diffs:
                continue
            else:
                bad=()
            roots[z]=(eps,bad)
    return roots

def square_exact(d,p,shapes):
    z=d*d%(p*p)
    return z%p in shapes and z//p not in shapes[z%p][1]

def checked_square_shapes(u,v,p):
    squ=squared_shapes(u,v,p)
    raw=feasible_lifts(u%(p*p),v%(p*p),p)
    assert len(raw)==2*len(squ)
    assert {r*r%p:eps for r,(eps,bad) in raw.items()}=={z:eps for z,(eps,bad) in squ.items()}
    # Pull back its exact bad digits through (r+p*h)^2.
    for r,(eps,bad) in raw.items():
        z=r*r%p
        offset=(r*r-z)//p
        expected=tuple(sorted((j-offset)*pow(2*r,-1,p)%p for j in squ[z][1]))
        assert bad==expected
    return squ
counts=Counter()
gates=Counter()
physical=[]
for iv,((f,c),e0) in enumerate(zip(atoms,powers)):
    for e1 in range(c+1):
        j=e1-e0
        if not j: continue
        counts["moves"]+=1
        core=acore*f**j if j>0 else acore//f**(-j)
        for k in range(lower(core,Lall),lower(core,Rall+1)):
            u=core*power3(k)
            v,rem=divmod(A,u)
            assert not rem and Lall<=u<=Rall and 0<k<m
            left_cost=(13*u-v)**2
            assert left_cost<=H
            counts["minus_height"]+=1
            if (169*u*u+v*v+26)%128!=26*27%128:continue
            counts["heads"]+=1
            shapes={p:checked_square_shapes(u,v,p) for p in TARGETS}
            veto=tuple(p for p in TARGETS if not shapes[p])
            if veto:
                gates[veto]+=1
                continue
            counts["three_local"]+=1
            allowed=[inert_prefix(u,v,p) for p in I[:-1]]
            if not all(allowed):continue
            orientation=-2*S*pow(3*v,-1,13)%13
            assert orientation==5*(u//13)%13
            label=(iv,j,k,orientation,tuple(2*len(shapes[p]) for p in TARGETS),tuple(map(len,allowed)))
            physical.append((label,u,v,shapes,band(S,H-left_cost)))
labels=[d0[0] for d0 in physical]
assert len(physical)==18 and list(counts.values())==[169,151,43,18]
assert sha(labels)=="8ceff278a9295cdcbfb9efd0d1037dd4b483abe00456d0a81935835690272b90"
assert sum(gates.values())==25
print("MINUS",dict(counts),sha(labels),dict(gates),flush=True)


# A proper, capacity-one split of the right-hand stock.
split=29
f,cap=stock[split]
q=1326817
g,rr=divmod(f,q)
assert cap==1 and not rr and 1<q<g and gcd(q,g)==1
assert all(q%i for i in range(2,isqrt(q)+1))
assert sha256(format(f,"x").encode()).hexdigest()=="52ccf2db4140d6dd446cbc32570c0ec547e99611f25cefff1115fb90e4e27a3e"
assert sha256(format(g,"x").encode()).hexdigest()=="7fb505f99d3bcce1867e71354f023ad13a625d0199fa542b433e3e4ad9b15746"
assert S%f==0 and S%(f*f)!=0
print("AUTHENTICATED_SPLIT",split,(q,g.bit_length()),sha256(format(f,"x").encode()).hexdigest(),
      sha256(format(g,"x").encode()).hexdigest(),flush=True)
left_stock=stock[:19]
right_stock=stock[19:split]+stock[split+1:]
assert C*f*prod(t**e for t,e in left_stock+right_stock)==S
assert all(gcd(x,y)==1 for i,(x,c) in enumerate(stock) for y,b in stock[:i])
assert all(x%3 for x,c in stock)

moduli=(P,Q,13)
D=prod(moduli)
crt=[D//p*pow(D//p,-1,p) for p in moduli]
assert gcd(S,D*W)==1
def key(zp,zq,sgn):
    return (crt[0]*zp+crt[1]*zq+crt[2]*sgn)%D
def signed_square_key(d):
    return key(d*d%P,d*d%Q,d%13)

RAD=256
def box(x):
    s=max(0,x.bit_length()-48)
    z=x>>s
    return RAD*s+(z**RAD).bit_length()-1,RAD*s+((z+bool(s))**RAD-1).bit_length()

def make_half(part):
    values=[(1,0,0)]
    for f,e in part:
        lo,hi=box(f)
        value=signed_square_key(f%D)
        variants=[pow(value,j,D) for j in range(e+1)]
        values=[(g*v%D,l+j*lo,h+j*hi)
                for j,v in enumerate(variants) for g,l,h in values]
    return values

from bisect import bisect_right
def replay(u,v,dd):
    tt,rem=divmod(S,dd)
    assert not rem and u*v==A
    lm,lp=v-13*u,tt-13*dd
    xx,xr=divmod(3*lm+2*lp,26)
    yy,yr=divmod(3*lp-2*lm,26)
    assert xr==yr==0
    U=B+2*(xx*xx+yy*yy)
    assert (U%64,U%3)==(27,2) and 26*U==169*(u*u+dd*dd)+v*v+tt*tt
    gm=mul(xx,yy,xx+3*u+2*dd,yy-2*u+3*dd)
    gp=mul(xx+3*u,yy-2*u,xx+2*dd,yy+3*dd)
    assert sum(z*z for z in gm)==U*U-B*B
    assert sum(z*z for z in gp)==U*U-C*C
    assert tuple(r-s for r,s in zip(gp,gm))==(24*u*dd,10*u*dd)
    vals=[U*U-3**e for e in E]
    assert all(value>0 for value in vals)
    matrix=tuple(tuple(exact_e(value,p) for p in F) for value in vals)
    marked=tuple(p for j,p in enumerate(F,1) if all(
        row[j-1]==bool((i&j).bit_count()%2) for i,row in enumerate(matrix,1)))
    failI=tuple((i,p) for i,value in enumerate(vals,1) for p in I if value%p==0)
    for p in TARGETS:
        sh=checked_square_shapes(u,v,p)
        assert square_exact(dd,p,sh)==(p in marked)
    assert dd%13==(-2*S*pow(3*v,-1,13))%13
    return U%2**32, B<U<=V, marked, matrix, failI, sha256(format(U,"x").encode()).hexdigest()

for axis in (A,S):
    low,high=band(axis,H)
    assert 0<low<=high<4*low

def proper_factor_interval(low,high,backbone,ell):
    common=backbone*power3(ell)
    return (low+common-1)//common,high//common

qcontrols=[]
for data in src["axes"]:
    u=int(data["a_hex"],16)
    dd=data["q"]*power3(data["ell"])*prod(src["phi_at_3"](j) for j in data["J"])
    dc,rem=divmod(dd,power3(data["ell"]))
    assert not rem and dc%3
    for atom,capacity in stock:
        while dc%atom==0:
            dc//=atom
            capacity-=1
            assert capacity>=0
    assert dc==1
    v,rem=divmod(A,u)
    assert not rem
    r=replay(u,v,dd)
    assert r[1] and r[2]==F and not r[4]
    qcontrols.append((r[0],r[5]))
assert [x[0] for x in qcontrols]==[1694572635,337744603]
orig=replay(a,b,d)
assert orig[0]==42623835 and not orig[1] and orig[2]==(W,P,Q) and not orig[4]
a1=acore*atoms[139][0]*power3(22462)
b1,rem=divmod(A,a1);assert not rem
d1=comp(101130,stock[:19])*comp(206480,stock[19:])*power3(m)
hard=replay(a1,b1,d1)
assert hard[0]==3486667867 and not hard[1] and hard[2]==(P,Q) and not hard[4]
assert tuple(signed_square_key(d1)%p for p in (P,Q))==tuple(signed_square_key(-d1)%p for p in (P,Q))
assert signed_square_key(-d1)%13!=signed_square_key(d1)%13
print("CONTROLS",qcontrols,orig[:3],hard[:3],sha([orig[3],hard[3]]),flush=True)


# Three hard prime addresses with the genuine unsquared orientation at 13.
mods3=(P,Q,W,13)
D3=prod(mods3)
crt3=[D3//p*pow(D3//p,-1,p) for p in mods3]
assert gcd(S,D3)==1
def key3(x):
    return sum(e*v for e,v in zip(crt3,x))%D3
def same_key(d):
    return key3((d*d%P,d*d%Q,d*d%W,d%13))

def make_half3(part):
    words=[(1,0,0)]
    for f,cap in part:
        lo,hi=box(f)
        fkey=same_key(f)
        variants=[pow(fkey,j,D3) for j in range(cap+1)]
        words=[(k*v%D3,l+j*lo,h+j*hi)
               for j,v in enumerate(variants) for k,l,h in words]
    return words

Dq=13*Q
crq=(13*pow(13,-1,Q),Q*pow(Q,-1,13))
def keyq(qr,orient):
    return (qr*crq[0]+orient*crq[1])%Dq

left3=make_half3(left_stock)
right3=make_half3(right_stock)
assert len(left3)==786432 and len(right3)==131072
left_full={v:i for i,(v,l,u) in enumerate(left3)}
assert len(left_full)==len(left3)
left_q=defaultdict(list)
for i,(v,l,u) in enumerate(left3):
    left_q[v%Dq].append(i)
occ=Counter(map(len,left_q.values()))
lmax=max(h for _,l,h in left3)
rwidth=max(h-l for _,l,h in right3)
rlist=sorted((l,h,j,pow(v,-1,D3)) for j,(v,l,h) in enumerate(right3))
rbase=[l for l,_,_,_ in rlist]
print("Q_BUCKETS",len(left_q),max(occ),dict(sorted(occ.items())),flush=True)

tot=Counter()
rec=[]
first=[]
out=[]
full_out=[]
for label,u,v,sh,(L,R) in physical:
    ori=label[3]
    qtags=[keyq(qr,ori) for qr in sh[Q]]
    alltags=[key3((pr,qr,wr,ori)) for pr,qr,wr in product(sh[P],sh[Q],sh[W])]
    assert len(set(alltags))==len(alltags)
    for ell,fidx in product((0,m),(0,1)):
        scale=power3(ell)*(q,g)[fidx]
        s3=same_key(scale)
        sinv=pow(s3,-1,D3)
        tq=[target*(sinv%Dq)%Dq for target in qtags]
        tf=[target*sinv%D3 for target in alltags]
        low=(L+scale-1)//scale; high=R//scale
        assert 0<low<=high
        lo=box(low)[0]; hi=box(high)[1]
        beg=bisect_left(rbase,lo-lmax-rwidth)
        end=bisect_right(rbase,hi)
        cell=Counter(right_candidates=0,q_probes=0,q_records=0,q_height=0,
                     after_p=0,after_w=0,three=0,all_probes=0,all_height=0)
        for rl,ru,j,iv in rlist[beg:end]:
            if ru+lmax<lo: continue
            cell["right_candidates"]+=1
            cell["q_probes"]+=len(tq)
            for t0 in tq:
                for i in left_q.get(t0*(iv%Dq)%Dq,()):
                    cell["q_records"]+=1
                    lv,ll,lu=left3[i]
                    if rl+ll>hi or ru+lu<lo: continue
                    cell["q_height"]+=1
                    z=lv*right3[j][0]*s3%D3
                    assert z%Q in sh[Q] and z%13==ori
                    backbone=comp(i,left_stock)*comp(j,right_stock)
                    dd=backbone*scale
                    native=replay(u,v,dd)
                    assert native[1]==(L<=dd<=R)
                    intervals={e:proper_factor_interval(L,R,backbone,e) for e in (0,m)}
                    l0,r0=intervals[ell]
                    assert l0<=(q,g)[fidx]<=r0 and min(q,g)>=4
                    old=tuple((e,c,intervals[e][0]<=c<=intervals[e][1])
                              for e in (0,m) for c in (1,f))
                    assert native[1] and native[2]==(Q,) and not any(v for _,_,v in old)
                    early=(label[:3],ell,fidx,i,j,native[0],native[1],
                           native[2],native[4],native[5],tuple(v for _,_,v in old),
                           (z%P,z%Q,z%W))
                    first.append(early)
                    print("FIRST_Q",early,flush=True)
                    ppass,wpass=z%P in sh[P],z%W in sh[W]
                    cell["after_p"]+=ppass
                    cell["after_w"]+=wpass
                    if ppass and wpass:
                        cell["three"]+=1
                        out.append((label[:3],ell,fidx,i,j,native))
            cell["all_probes"]+=len(tf)
            for t0 in tf:
                i=left_full.get(t0*iv%D3)
                if i is None: continue
                _,ll,lu=left3[i]
                if rl+ll>hi or ru+lu<lo: continue
                cell["all_height"]+=1
                full_out.append((label[:3],ell,fidx,i,j))
        tot.update(cell)
        rec.append((label[:3],ell,fidx,tuple(cell.values())))
assert sorted(x[:5] for x in out)==sorted(full_out)
assert len(rec)==72 and len(left_q)==780004 and dict(occ)=={1:773580,2:6420,3:4}
assert dict(tot)==dict(right_candidates=30479,q_probes=84670,q_records=2116,q_height=4,
    after_p=0,after_w=0,three=0,all_probes=596064,all_height=0)
assert sha(rec)=="bf4bbe1a6ff77797dd02ba7c9f21c643c46ebb99499a206ac8b3d47a7cb2f06f"
assert sha(first)=="954c0b42ace155fa16a7fec045068545a7317de034606143f555d4db3311d446"
assert [x[5] for x in first]==[1198448091,2104726299,3116554459,451996315]
assert [x[8] for x in first]==[(),(),(),((3,23),)] and not out
print("THREE_PRIME",len(rec),dict(tot),sha(rec),sha(out),sha(first),flush=True)
