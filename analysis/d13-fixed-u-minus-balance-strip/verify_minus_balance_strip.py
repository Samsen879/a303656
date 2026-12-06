#!/usr/bin/env python3
"""Exact D13 fixed-U negative endpoint strip certificate."""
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

args=[arg for arg in sys.argv[1:] if arg!="--floor-sum"]
root=Path(args[0]) if args else Path(__file__).resolve().parent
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


def ceil_sqrt(x):
    z=isqrt(x)
    return z+int(z*z!=x)

def ceildiv(x,y):
    assert y>0
    return -((-x)//y)

def floor_sum(n,m,a,b):
    # Exact sum over j=0,...,n-1, with signed numerator coefficients.
    assert n>=0 and m>0
    out=0
    while n:
        qa,a=divmod(a,m)
        qb,b=divmod(b,m)
        out+=qa*n*(n-1)//2+qb*n
        h=a*n+b
        if h<m:
            break
        n,b=divmod(h,m)
        m,a=a,m
    return out

def pairs_above(K,Y,M,N,offset):
    # Number of 0<=x<=K and 0<=y<=Y with M*x-N*y>=offset.
    # First x with a nonnegative y, and first x where all y qualify.
    assert K>=0 and Y>=0 and M>0 and N>0
    start=max(0,min(K+1,ceildiv(offset,M)))
    sat=max(start,min(K+1,ceildiv(offset+N*Y,M)))
    lin=floor_sum(sat-start,N,M,M*start-offset)+(sat-start)
    return lin+(K+1-sat)*(Y+1)

def strip_count(K,Y,M,N,lo,hi):
    assert lo<=hi
    return pairs_above(K,Y,M,N,lo)-pairs_above(K,Y,M,N,hi+1)

# Two independent finite controls for the Euclidean algorithm and clipping.
tests=0
for n,m,a,b in product(range(9),range(1,11),range(-5,7),range(-7,6)):
    assert floor_sum(n,m,a,b)==sum((a*j+b)//m for j in range(n))
    tests+=1
s_tests=0
for k,y,m,n,off in product(range(5),range(5),range(1,5),range(1,5),range(-6,7)):
    hi=off+3
    assert strip_count(k,y,m,n,off,hi)==sum(off<=m*x-n*z<=hi for x,z in product(range(k+1),range(y+1)))
    s_tests+=1
def basis_at(M,N,K):
    # Adjacent Farey numerators and denominators supply a short strip basis.
    l,h,p,q=0,1,1,0
    p0,q0=M,N
    while q0:
        a=p0//q0
        dn=h+a*q
        if dn>K:
            break
        l,h,p,q=p,q,l+a*p,dn
        p0,q0=q0,p0-a*q0
    if q0 and q:
        j=(K-h)//q
        cand=((h+j*q,l+j*p),(q,p))
    else:
        cand=((1,0),(0,1))
    v,w=((x,y,M*x-N*y) for x,y in cand)
    if v[0]*w[2]-v[2]*w[0]<0:
        v,w=w,v
    assert v[0]*w[2]-v[2]*w[0]==N
    return v,w

def strip_points(K,Y,M,N,low,high):
    xyz=basis_at(M,N,max(1,K))
    v,w=xyz
    # Area coordinates in (x, L) give an exact outer rectangle bound.
    col=[v[0]*l-v[2]*x for x,l in product((0,K),(low,high))]
    row=[w[2]*x-w[0]*l for x,l in product((0,K),(low,high))]
    j0,j1=ceildiv(min(col),N),max(col)//N
    p0,p1=ceildiv(min(row),N),max(row)//N
    for j in range(j0,j1+1):
        left,right=p0,p1
        for a,b,l,h in zip(v,w,(0,0,low),(K,Y,high)):
            z=j*b
            if a>0:
                left=max(left,ceildiv(l-z,a))
                right=min(right,(h-z)//a)
            elif a<0:
                left=max(left,ceildiv(z-h,-a))
                right=min(right,(z-l)//(-a))
            elif not l<=z<=h:
                left,right=1,0
                break
        for i in range(left,right+1):
            x,y,l=tuple(i*a+j*b for a,b in zip(v,w))
            assert 0<=x<=K and 0<=y<=Y and low<=l<=high and l==M*x-N*y
            yield (x,y,l)
l_tests=0
for k,y,m,n,off in product(range(5),range(5),range(1,5),range(1,5),range(-6,7)):
    hi=off+3
    rows=list(strip_points(k,y,m,n,off,hi))
    assert len(rows)==len(set(rows))==strip_count(k,y,m,n,off,hi)
    l_tests+=1
print("FLOOR_SUM_CONTROLS",tests,s_tests,l_tests,flush=True)

assert A%32==16 and S%4==1 and S%128==25 and S%13 and A%13==0 and A%169
assert all((169*d*d+(S*pow(d,-1,128))**2)%128==26 for d in range(1,128,2))
rec=[]
for (index,adelta,k0),ell,part,i,j,tag,expected in fixtures:
    aa=acore*atoms[index][0]**adelta*power3(k0)
    dd=comp(i,left_stock)*comp(j,right_stock)*(q,g)[part]*power3(ell)
    bb,tt=A//aa,S//dd
    assert aa*bb==A and dd*tt==S
    z=face(aa,dd)
    U=B+2*norm(z)
    verify=replay(aa,bb,dd)
    assert verify[:3]==(tag,True,(Q,)) and not verify[4] and verify[5]==expected
    G=26*(U+B)
    H0=26*(U-B)
    oldM,oldN=bb+13*aa,tt+13*dd
    da,ds=(bb-13*aa)**2,(tt-13*dd)**2
    assert (oldM%4,oldN%4)==(2,2) and oldM*oldM+oldN*oldN==G
    assert da+ds==H0 and oldM*oldM-52*A==da
    m0=ceil_sqrt(52*A)
    m0+=(2-m0)%4
    n0=isqrt(G-52*A)
    n0-=(n0-2)%4
    assert m0*m0>=52*A>(m0-4)**2
    assert n0*n0<=G-52*A<(n0+4)**2
    assert oldM>=m0 and oldN<=n0
    assert (oldM-m0)%4==(n0-oldN)%4==0
    od=(oldM-m0)//4,(n0-oldN)//4
    D,rem=divmod(G-m0*m0-n0*n0,8)
    assert not rem and m0*od[0]-n0*od[1]==D-2*(od[0]**2+od[1]**2)
    from functools import cache
    @cache
    def bound(exp):
        K=1<<exp
        mm=m0+4*K
        minus_balance=mm*mm-52*A
        assert 0<minus_balance<da
        N_low=ceil_sqrt(G-mm*mm)
        Y=(n0-N_low)//4
        assert Y>=0
        lo=D-2*(K*K+Y*Y)
        points=tuple(sorted(strip_points(K,Y,m0,n0,lo,D)))
        return points,K,Y,minus_balance,lo
    exp=(n0.bit_length()-1)//3
    from time import perf_counter
    now=perf_counter()
    while bound(exp)[0]:
        exp-=1
    while not bound(exp+1)[0]:
        exp+=1
    points,K,Y,E0,lo=bound(exp)
    larger,Ku,Yu,Eu,lou=bound(exp+1)
    assert not points and larger
    if "--floor-sum" in sys.argv:
        assert strip_count(Ku,Yu,m0,n0,lou,D)==len(larger)
        print("LARGE_FLOOR_SUM_CONTROL",tag,len(larger),flush=True)
    # The next dyadic interval needs only these exact inhomogeneous strip points.
    survivors=[]
    for x,y,l in larger:
        if l==D-2*(x*x+y*y):
            mp=m0+4*x
            np=n0-4*y
            assert mp*mp+np*np==G
            survivors.append((mp,np))
    assert not survivors
    # The new endpoint band is disjoint from the earlier central Farey band.
    kc=1<<24402
    T=8*oldM*kc-16*kc*kc
    assert 0<T<da-Eu<da
    row=(tag,exp,Y.bit_length(),E0.bit_length(),len(larger),Eu.bit_length(),D>0,
        sha([format(x,'x') for x in (m0,n0,D,K,Y,lo,E0,Eu)]))
    rec.append(row)
    print("STRIP_RESIDUALS",tag,[(l-(D-2*(x*x+y*y))>0, abs(l-(D-2*(x*x+y*y))).bit_length()) for x,y,l in larger],sha([[format(z,"x") for z in v] for v in larger]),flush=True)
    print("NEG_ENDPOINT",row,round(perf_counter()-now,3),flush=True)
assert sha(rec)=="3ce8c9abcf5131a626928c647ff69bcd22dfcfa11ce6ed182789d24c93ee2233"
print("FLOOR_LEDGER",sha(rec),flush=True)
