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



fixtures=[
    # Minus atom, delta, phase. Plus phase, proper component, half indices.
    ((1,1,22584),22610,0,313030,55890,1198448091,
     "bad687aa694dc9e39c0c4ee2a5b3fbd60a812fb4b3a89f8fce60513c26cff524"),
    ((50,1,22575),0,1,607149,71635,2104726299,
     "094e3b71da64c4ca75ece1835dcad885f100b3c93d3000d13e264fb281000349"),
    ((56,1,22574),0,1,175822,71629,3116554459,
     "2203d22dc5cfc273fcb5dda6280d5744ad4d09fedfe9c23b883b415f277bc856")]


def norm(z):
    return z[0]*z[0]+z[1]*z[1]

def transform(w):
    x,y=w
    return (6*x-4*y,4*x+6*y)


def face(u,dd):
    v,t=A//u,S//dd
    assert u*v==A and dd*t==S
    z1,z2=v-13*u,t-13*dd
    x,r=divmod(3*z1+2*z2,26)
    y,s=divmod(3*z2-2*z1,26)
    assert r==s==0 and transform((x,y))==(z1,z2)
    return x,y


from collections import Counter
from time import perf_counter

def ceil_sqrt(n):
    q=isqrt(n)
    return q+int(q*q!=n)


def dyadic_sums(G,m=512):
    assert A%32==16 and S%2
    Av=A//16
    minus=set()
    for h in (1,3):
        for x in range(1,m,2):
            u=2**h*x
            v=2**(4-h)*Av*pow(x,-1,m)%m
            minus.add((13*u+v)%m)
    plus={(13*d+S*pow(d,-1,m))%m for d in range(1,m,2)}
    sq_minus={q*q%m for q in minus}
    sq_plus={q*q%m for q in plus}
    return ({q for q in minus if (G-q*q)%m in sq_plus},
            {q for q in plus if (G-q*q)%m in sq_minus})

def sq_gate(n,p,power):
    if n%p==0:
        return power==1 or n%(p*p)==0
    return pow(n%p,(p-1)//2,p)==1

def crt_extend(words,L,res,p):
    assert gcd(L,p)==1
    z=pow(L,-1,p)
    out=sorted(w+L*((r-w)*z%p) for w in words for r in res)
    assert len(out)==len(set(out))==len(words)*len(res)
    return out,L*p

def roots_of_sum(N,D):
    delta=N*N-52*D
    if delta<0:return (), "negative"
    rr=isqrt(delta)
    if rr*rr!=delta:return (), "nonsquare"
    out=set()
    for v in (N-rr,N+rr):
        r,rem=divmod(v,26)
        if not rem and r>0 and D%r==0 and 13*r+D//r==N:
            out.add(r)
    return tuple(sorted(out)), "integer" if out else "divisor"

assert S%13 and S%128==25
assert all((169*r*r+(S*pow(r,-1,128))**2)%128==26 for r in range(1,128,2))
N0=ceil_sqrt(52*S)
assert N0*N0>=52*S>(N0-1)**2 and N0*N0!=52*S
primes=tuple(sorted({3,*F,*I}))
assert 13 not in primes and all(p%2 and all(p%i for i in range(2,isqrt(p)+1)) for p in primes)
wheel_p=(3,7,11,19)
scopes=[]
depth_ledger=[]
from itertools import combinations
cover_parts=[]
for (index,adelta,k0),ell,part,i,j,tag,expected in fixtures:
    aa=acore*atoms[index][0]**adelta*power3(k0)
    dd=comp(i,left_stock)*comp(j,right_stock)*(q,g)[part]*power3(ell)
    bb,tt=A//aa,S//dd
    assert aa*bb==A and dd*tt==S
    zz=face(aa,dd)
    U=B+2*norm(zz)
    ctrl=replay(aa,bb,dd)
    assert ctrl[:3]==(tag,True,(Q,)) and not ctrl[4] and ctrl[5]==expected
    G=26*(U+B)
    H0=26*(U-B)
    oldN=tt+13*dd
    oldM=bb+13*aa
    assert oldN*oldN+oldM*oldM==G
    da,ds=(bb-13*aa)**2,(tt-13*dd)**2
    assert da+ds==H0 and oldN*oldN-52*S==ds

    def triples_mod(p,power):
        m=p**power
        return (p,power,m,52*S%m,G%m,(G-52*A)%m,N0%m)

    def local(test,d0):
        p,power,m,s,g,a,b=test
        t=(b+d0)%m
        t2=t*t%m
        return sq_gate(t2-s,p,power) and sq_gate(g-t2,p,power) and sq_gate(a-t2,p,power)

    minus_words,plus_words=dyadic_sums(G)
    words=sorted(plus_words)
    assert oldM%512 in minus_words
    assert oldN%512 in words
    base_words=frozenset(words)
    mod=512
    base_sizes=[len(words)]
    for p in wheel_p:
        res=[r for r in range(p) if local((*triples_mod(p,1)[:-1],0),r)]
        words,mod=crt_extend(words,mod,res,p)
        base_sizes.append(len(words))
    assert oldN%mod in words
    offsets=sorted((r-N0)%mod for r in words)
    tests=[triples_mod(p,2) for p in primes]
    x13=N0%13
    assert (x13+oldN-N0)%13 and all(local(z,oldN-N0) for z in tests)
    stamp=perf_counter()
    count=Counter()

    # A full first period of the CRT projection, ordered from the balance edge.

    blocks={13:sum(1<<c for c,j0 in enumerate(offsets) if (x13+j0)%13==0)}
    for chk in tests:
        p=chk[0]
        blocks[p]=sum(1<<c for c,j0 in enumerate(offsets) if not local(chk,j0))
    cover_parts.append((len(offsets),blocks))
    offset_hit=None
    for j0 in offsets:
        count["wheel_reads"]+=1
        if (x13+j0)%13==0:
            count[13]+=1
            continue
        for chk in tests:
            if not local(chk,j0):
                count[chk[0]]+=1
                break
        else:
            offset_hit=j0
            break

    # Independent check builds the projected wheel by clearing residue slices.
    bitmap=bytearray(mod)
    for r in base_words:
        z0=(r-N0)%512
        bitmap[z0::512]=bytes([1])*len(range(z0,mod,512))
    for p in wheel_p:
        check=triples_mod(p,1)
        for j in range(p):
            if not local(check,j):
                bitmap[j::p]=bytes([0])*len(range(j,mod,p))
    assert [j for j,v in enumerate(bitmap) if v]==offsets

    if offset_hit is None:
        assert sum(v for k,v in count.items() if k!="wheel_reads")==len(offsets)
        last=N0+mod-1
        modes=("empty","empty")
    else:
        hit=N0+offset_hit
        fp=G-hit*hit
        aa_roots,amode=(), "nonsquare"
        if isqrt(fp)**2==fp:
            aa_roots,amode=roots_of_sum(isqrt(fp),A)
        dd_roots,dmode=roots_of_sum(hit,S)
        assert not (aa_roots and dd_roots)
        last=hit
        modes=(dmode,amode)
    step_value=last*last-52*S
    assert N0<=last<oldN and 0<step_value<ds
    K=1<<(24404 if tag==1198448091 else 24402)
    farey_right=8*oldM*K+16*K*K
    assert 0<farey_right<ds-step_value<=ds
    row=(tag,base_sizes,mod,offset_hit,dict(count),step_value.bit_length(),
         modes,sha([format(x,'x') for x in (last,step_value)]))
    scopes.append(row)
    print("PLUS_ENDPOINT",row,round(perf_counter()-stamp,3),flush=True)

    # Conditional phase-depth boundary. Either the minus or the plus is the
    # unique interior axis, and on that axis the positive sum is 0 mod 3^depth.
    m=22610
    assert A%3**m==S%3**m==0 and (A//3**m)%3 and (S//3**m)%3
    depth=min(k0,m-k0)
    hd=3**depth
    phase_mod=512*hd
    M_cap=isqrt(G-52*S)
    qplus,mp=crt_extend(sorted(plus_words),512,(0,),hd)
    qminus,mm=crt_extend(sorted(minus_words),512,(0,),hd)
    assert mp==mm==phase_mod
    nextN=N0+min((r-N0)%phase_mod for r in qplus)
    prevM=M_cap-min((M_cap-r)%phase_mod for r in qminus)
    w_plus=nextN*nextN-52*S
    w_minus=G-52*S-prevM*prevM
    w=min(w_plus,w_minus)
    assert step_value<w<ds and da>0 and prevM>0
    assert farey_right < ds-w
    assert nextN%hd==prevM%hd==0
    assert nextN%512 in plus_words and prevM%512 in minus_words
    assert all((nextN-r)%phase_mod==0 or N0+(r-N0)%phase_mod>nextN for r in qplus)
    assert all((prevM-r)%phase_mod==0 or M_cap-(M_cap-r)%phase_mod<prevM for r in qminus)
    bnd=[]
    for which in ("plus","minus"):
        if which=="plus":
            n2=nextN*nextN
            m2=G-n2
        else:
            m2=prevM*prevM
            n2=G-m2
        rr,ss=isqrt(m2),isqrt(n2)
        nm=rr*rr==m2
        np=ss*ss==n2
        am=roots_of_sum(rr,A)[1] if nm else "sum_nonsquare"
        ap=roots_of_sum(ss,S)[1] if np else "sum_nonsquare"
        assert (am,ap)!=("integer","integer")
        bnd.append((which,am,ap))
    dr=(tag,depth,(nextN-N0).bit_length(),(M_cap-prevM).bit_length(),
        w_plus.bit_length(),w_minus.bit_length(),w.bit_length(),tuple(bnd),
        sha([format(x,'x') for x in (nextN,prevM,w_plus,w_minus)]))
    depth_ledger.append(dr)
    print("DEPTH_ENDPOINT",dr,flush=True)
assert all(s[2]==2247168 and s[3] is None for s in scopes)
assert sha(scopes)=="86fc953f1cc9c08515b36118e9ef1b2d21c86e82a0fca85bedb8e9a5cc10874f"
assert sha(depth_ledger)=="3da158b69c34032b6e075030992d48831c34abf91a25dd10fa21c2297953cb72"
print("ENDPOINT_LEDGER",sha(scopes),sha(depth_ledger),flush=True)

Cmask={}
shift=0
for n0,block in cover_parts:
    for p,bits in block.items():Cmask[p]=Cmask.get(p,0)|(bits<<shift)
    shift+=n0
mask_full=(1<<shift)-1
for k in range(1,len(Cmask)+1):
    answers=[]
    for ks in combinations(sorted(Cmask),k):
        cc=0
        for p in ks:cc|=Cmask[p]
        if cc==mask_full:answers.append(ks)
    if answers:break
assert shift==5472 and k==4 and len(answers)==7 and answers[0]==(23,29,31,1181)
print("ENDPOINT_COMMON_COVER",shift,k,len(answers),answers[:4],flush=True)
