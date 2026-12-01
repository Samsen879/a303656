from ast import literal_eval
from bisect import bisect_left
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, log, prod
from pathlib import Path
from runpy import run_path
import sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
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
m=22610
V=isqrt(2*B*B+25)
H=26*(V-B)
N=69757
n=38*N
assert Q-1==2*n and gcd(38,N)==1
assert A%Q==0 and A%Q**2 and S%Q==Q-1
assert A%13==0 and A%13**2 and -2*S*pow(3*(A//13),-1,13)%13==5
def logs(g,n,p):
    out={}
    r=1
    for i in range(n):
        out[r]=i
        r=r*g%p
    assert len(out)==n and r==1
    return out
L=logs(pow(4,38,Q),N,Q)
L13=logs(2,12,13)
L16={s*3**i%16:i for i,s in product(range(4),(1,-1))}
trace={13*S*(pow(9,k,Q)+pow(9,-k,Q))%Q for k in range(38)}
cut={(26*s-r)%Q for s,r in product((1,-1),trace)}-{0}
orbit=Counter(pow(t,38,Q) for t in cut)
assert (len(trace),len(cut),len(orbit),set(orbit.values()))==(20,38,19,{2})
assert all(pow(t,(Q-1)//2,Q)==1 for t in cut)
for k,row in enumerate(src["axes"]):
    a=int(row["a_hex"],16)
    b,rem=divmod(A,a)
    assert not rem and (169*a*a+b*b)%Q==(4011147,1241798)[k] and (169*a*a+b*b)%Q not in cut
assert 16*13*73*P*Q*C*prod(q**c for q,c in atoms)==A
assert len(atoms)==168 and all(gcd(q,2*3*13*Q)==1 for q,c in atoms)
total=prod(c+1 for q,c in atoms)
assert total==3*2**167
def log_pair(x):
    x%=Q
    assert pow(x,(Q-1)//2,Q)==1
    return L[pow(x,38,Q)],int(pow(x,(Q-1)//4,Q)==Q-1)
def table(q):
    return L[pow(q,76,Q)], L13[q%13]%4, (int(pow(q,(Q-1)//2,Q)==Q-1)-L16[q%16])%2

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
W2=W*W
R=(169*d*d+t*t)%W2
AR=A%W2
assert (AR,R)==(9091100,30063202)
assert all(W%i for i in range(2,isqrt(W)+1)) and W-1==4*5**3*11
lg=logs(4,2750,W)
assert lg[9]==2375 and gcd(lg[9],2750)==125
bad={}
targets={}
for a0 in range(1,W):
    b0=AR*pow(a0,-1,W2)%W2
    U=(169*a0*a0+b0*b0+R)*pow(26,-1,W2)%W2
    rr=[(pow(U,2,W2)-pow(3,e,W2))%W2 for e in E]
    if [(r%W==0) for r in rr]!=[bool((i&4).bit_count()%2) for i in range(1,8)]:
        continue
    slope=2*(169*a0-AR*AR*pow(a0,-3,W))*pow(26,-1,W)%W
    digits=[-(r//W)*pow(2*U*slope,-1,W)%W for i,r in enumerate(rr,1) if (i&4).bit_count()%2]
    assert len(set(digits))==4 and U%W in (1,W-1)
    bad[a0]=sorted(digits)
    targets[lg[a0*a0%W]]=1 if U%W==1 else -1
assert targets=={853:1,2601:1,1418:-1,2036:-1}
assert bad=={
    513:[150,2019,2965,5141],939:[179,2372,3209,4838],
    2009:[509,1970,2681,4894],2534:[1387,1810,3753,3761],
    2967:[1739,1747,3690,4113],3492:[606,2819,3530,4991],
    4562:[662,2291,3128,5321],4988:[359,2535,3481,5350],
}
assert pow(3,42636,W2)==1+1552*W
print("W5501",targets,sorted(bad.items()))

p=11
assert (A%p,S%p,d%p,t%p)==(2,3,5,5)
assert (169*d*d+t*t)%p==4
sq=(1,3,4,5,9)
bad11={pow(3,e,p) for e in E}
tab={x:(1+x+pow(x,-1,p))%p for x in sq}
assert bad11=={1,3,5} and [x for x in sq if tab[x]**2%p not in bad11]==[1,3,4]
J=42636*W*P*Q
assert all(pow(3,J,w*w)==1 for w in (P,Q,W)) and pow(3,J,13)==1 and J%4==0
assert all(sum(tab[x*pow(9,J*k,p)%p]**2%p not in bad11 for k in range(5))==3 for x in sq)
print("I11",tab,sorted(bad11))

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
print("HEIGHT",[(10**9*z//a) for z in (Lall,L,R,Rall)],flush=True)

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
testj=[j for j in range(30) if Lall<=a*3**j<=Rall]
assert all(pow(c,(Q-1)//2,Q)==Q-1 for c in (2412838,2498973))
assert 3**30*a>Rall and testj==[16]
for j0 in testj:
    u=a*3**j0
    v,rem=divmod(A,u)
    assert not rem
    print("PURE_MINUS",j0,[(p,(169*u*u+v*v+169*d*d+t*t)*pow(26,-1,p)%p) for p in (P,Q,W)])
    for p in (P,Q,W):
        assert S%p
        M=(169*u*u+v*v)%p
        print("ANY_PLUS",p,"M",M,
            [((26*s-M)%p,((26*s-M)**2-676*(S%p)**2)%p,
              [v for z in sqrtmod((26*s-M)**2-676*(S%p)**2,p)
              for v in sqrtmod((26*s-M+z)*pow(338,-1,p),p)]) for s in (1,-1)],flush=True)
from time import monotonic
Z=10**15
cut=Z*a//L
clock=monotonic()
sieve=bytearray(b"\1")*(cut+1)
sieve[:2]=b"\0\0"
for p in range(2,isqrt(cut)+1):
    if sieve[p]:
        start=p*p
        sieve[start::p]=b"\0"*((cut-start)//p+1)
small=[]
def add(block):
    g=gcd(a,prod(block))
    if g==1:
        return
    for p in block:
        if g%p:
            continue
        e,v=1,p
        while v*p<=cut and a%(v*p)==0:
            e+=1
            v*=p
        small.append((p,e))
block=[]
p=sieve.find(b"\1",2)
while p!=-1:
    block.append(p)
    if len(block)==128:
        add(block)
        block.clear()
    p=sieve.find(b"\1",p+1)
add(block)
del sieve
divs=[1]
for q,e in small:
    old=divs
    divs=list(old)
    for j in range(1,e+1):
        z=q**j
        divs.extend(v*z for v in old if v<=cut//z)
assert len(divs)==len(set(divs)) and all(v<=cut and a%v==0 for v in divs)
divs.sort()
print("DENOMINATORS",Z,cut,len(small),len(divs),sha256(repr(divs).encode()).hexdigest(),flush=True)
print("SUPPORT",small,flush=True)
mods=(16,13,P,Q,W)
N=prod(mods)
assert N>Z
cs=[N//p*pow(N//p,-1,p) for p in mods]
assert a%13==0 and a%(13*13) and a%P==a%Q==0 and a%(P*P) and a%(Q*Q)
assert a&-a==2 and (A&-A)==16 and S%13 and (3*b*d+2*S)%13==0
assert -2*S*pow(3*(A//13),-1,13)%13==5
assert all((169*d0*d0+(S*pow(d0,-1,128))**2)%128==26 for d0 in range(1,128,2))
for h,u1 in product((1,3),range(1,16,2)):
    v1=(A//16)*pow(u1,-1,16)%16
    T=(169*(2**h*u1)**2+(2**(4-h)*v1)**2+26)%128
    yes=u1 in ((7,9) if h==1 else (1,15))
    assert (T==26*27%128)==yes
def Rminus(p):
    return (169*d*d+t*t)%p
def roots(p,a1,b1):
    if a1%p:
        old=(13*a1)**2%p
        val=lambda x: x*pow(old,-1,p)
    else:
        old=b1*b1%p
        val=lambda x: old*pow(x,-1,p)
    assert old
    values=[]
    for s in (1,-1):
        want=(26*s-Rminus(p))%p
        if want:values+=sqrtmod(val(want),p)
    return sorted(set(values))
records=[]
for h,f,g in product((1,3),(0,1),(0,1)):
    nu,delta=2**(h-1),P**f*Q**g
    aa,rem=divmod(a*nu,delta)
    bb,rem2=divmod(A,aa)
    assert not rem and not rem2 and aa&-aa==2**h
    vlist=[w//delta for w in divs if w%delta==0 and gcd(w//delta,2*13*P*Q*W)==1]
    p_res=roots(P,aa,bb)
    q_res=roots(Q,aa,bb)
    w_res=sorted({z*pow(aa,-1,W)%W for z in bad})
    direction=d*pow(5*(aa//13),-1,13)%13
    odd=pow(aa//2**h,-1,16)
    h_res=[n*odd%16 for n in ((7,9) if h==1 else (1,15))]
    addresses={sum(c*x for c,x in zip(cs,key))%N for key in product(h_res,(direction,),p_res,q_res,w_res)}
    assert len(addresses)==len(h_res)*len(p_res)*len(q_res)*len(w_res)
    allowed=0
    feasible=[]
    crt_survivors=[]
    for v in vlist:
        low=(L*v+aa-1)//aa
        high=min(Z//nu,R*v//aa)
        for r in addresses:
            u=r*v%N
            if low<=u<=high and gcd(u,v)==1:
                allowed+=1
                crt_survivors.append((nu*u,delta*v,bb%u))
                if bb%u==0:
                    a1=(aa//v)*u
                    b1,rem=divmod(A,a1)
                    assert aa%v==0 and not rem and L<=a1<=R
                    tr=169*(a1*a1+d*d)+b1*b1+t*t
                    U,rem=divmod(tr,26)
                    assert not rem
                    rows=[]
                    for j,p in enumerate(F,1):
                        rr=[(pow(U,2,p*p)-pow(3,e,p*p))%(p*p) for e in E]
                        if all(r and (r%p==0)==bool((i&j).bit_count()%2) for i,r in enumerate(rr,1)):
                            rows.append(p)
                    fails=[(i,p) for i,e in enumerate(E,1) for p in I if pow(U,2,p)==pow(3,e,p)]
                    feasible.append((nu*u,delta*v,U%2**32,rows,fails))
    records.append((h,f,g,len(vlist),len(addresses),allowed,feasible))
    print("BRANCH",records[-1],flush=True)
    if crt_survivors:
        assert all(rem for _,_,rem in crt_survivors)
        print("CRT_ONLY",h,f,g,sorted(crt_survivors),flush=True)
assert len(divs)==2958 and cut==54060159 and len(small)==47
assert sha256(repr(records).encode()).hexdigest()=="bb98fd65d2528fcd3245a320a912dfa095d80f35ea965f236c71aaefedeea3cd"
assert sha256(repr(divs).encode()).hexdigest()=="34c7f4af566ca9414387073746f90c554db2ff1050df88126c5a5aab4ea96aeb"
print("BOUNDED",sha256(repr(records).encode()).hexdigest(),flush=True)
# Keep the same minus core outside 2,3,73,P,Q. Allow arbitrary plus residue locally.
k0=22570
base=divmod(a,3**k0*2*73*P*Q)
assert base[1]==0 and gcd(base[0],2*3*73*P*Q)==1
base=base[0]
def lower(q,cut):
    l,r=1,m
    while l<r:
        k=(l+r)//2
        if q*3**k<cut:l=k+1
        else:r=k
    return l
def roots_plus(a0,b0,p):
    M=(169*a0*a0+b0*b0)%p
    assert S%p
    out={}
    for s in (1,-1):
        q=(26*s-M)%p
        for z in sqrtmod(q*q-676*(S%p)**2,p):
            for u in sqrtmod((q+z)*pow(338,-1,p),p):
                assert u and (M+169*u*u+(S*pow(u,-1,p))**2)%p==26*s%p
                out[u]=s
    return out
def inert_plus(uv,bv,p):
    M=(169*uv*uv+bv*bv)%p
    bad={pow(3,e,p) for e in E}
    q=S%p
    pairs=[(u,q*pow(u,-1,p)%p) for u in range(1,p)]
    if q==0:pairs += [(0,v) for v in range(p)]
    return {x for x,y in pairs if (((M+169*x*x+y*y)*pow(26,-1,p))**2)%p not in bad}
possible=[]
ledger=[]
for h,e,f,g in product((1,3),(0,1),(0,1),(0,1)):
    core=base*2**h*73**e*P**f*Q**g
    low=lower(core,Lall)
    high=lower(core,Rall+1)
    for k in range(low,high):
        u=core*3**k
        v,rem=divmod(A,u)
        assert not rem and Lall<=u<=Rall and 0<k<m
        M=(169*u*u+v*v+26)%128
        if M!=26*27%128:
            ledger.append((h,e,f,g,k,"head",M))
            continue
        roots={p:roots_plus(u,v,p) for p in (P,Q,W)}
        fails=tuple(p for p in (P,Q,W) if not roots[p])
        if fails:
            ledger.append((h,e,f,g,k,"marked",fails))
            continue
        allowed={p:inert_plus(u,v,p) for p in I[:-1]}
        bad=tuple(p for p in I[:-1] if not allowed[p])
        if bad:
            ledger.append((h,e,f,g,k,"inert",bad))
            continue
        possible.append(((h,e,f,g,k),u,v,roots,allowed))
        ledger.append((h,e,f,g,k,"possible",tuple(map(len,roots.values()))))
assert sha256(repr(ledger).encode()).hexdigest()=="0ca1902eacc13611a2a6aa989095861464a83bb27a852b4ca124d752eb0ba217"
print("ANCHORS",len(ledger),len(possible),sha256(repr(ledger).encode()).hexdigest())
for row in ledger:print(row)

# Plus endpoints only, since every surviving minus valuation is interior.
moduli=(P,Q,13)
Mcrt=prod(moduli)
co=[Mcrt//q*pow(Mcrt//q,-1,q) for q in moduli]
assert gcd(S,Mcrt)==1
def half(part):
    words=[1]
    for p,c in part:
        words=[x*pow(p,e,Mcrt)%Mcrt for e in range(c+1) for x in words]
    return words
left=defaultdict(list)
for i,w in enumerate(half(stock[:19])):
    left[w].append(i)
right=[pow(x,-1,Mcrt) for x in half(stock[19:])]
assert sum(map(len,left.values()))==786432 and len(right)==262144
term=[]
for anchor,aa,bb,roots,allowed in possible:
    orientation=-2*S*pow(3*bb,-1,13)%13
    assert orientation
    targets=[sum(c*x for c,x in zip(co,(ap,aq,orientation)))%Mcrt
             for ap,aq in product(roots[P],roots[Q])]
    assert len(targets)==len(set(targets))
    for ell in (0,m):
        scale=pow(3,-ell,Mcrt)
        targets0=[x*scale%Mcrt for x in targets]
        ledger=[]
        for j,v in enumerate(right):
            for target in targets0:
                for i in left.get(target*v%Mcrt,()):
                    dd=comp(i,stock[:19])*comp(j,stock[19:])*3**ell
                    tt,rem=divmod(S,dd)
                    assert not rem and dd%13==orientation
                    N=169*(aa*aa+dd*dd)+bb*bb+tt*tt
                    assert all(N%p==26*roots[p][dd%p]%p for p in (P,Q))
                    rowW=dd%W in roots[W]
                    height=(13*aa-bb)**2+(13*dd-tt)**2<=H
                    U,rem=divmod(N,26)
                    assert not rem and (U%64,U%3)==(27,2)
                    rows=[]
                    for z,p in enumerate(F,1):
                        rr=[(pow(U,2,p*p)-pow(3,e,p*p))%(p*p) for e in E]
                        if all(r and (r%p==0)==bool((i&z).bit_count()%2) for i,r in enumerate(rr,1)):
                            rows.append(p)
                    inert=[(i,p) for i,e in enumerate(E,1) for p in I if pow(U,2,p)==pow(3,e,p)]
                    if height:
                        L0,R0=bb-13*aa,tt-13*dd
                        x,r=divmod(3*L0+2*R0,26)
                        y,s=divmod(3*R0-2*L0,26)
                        assert r==s==0 and U==B+2*(x*x+y*y)
                        def mul(x,y,r,s):
                            return 2*(x*r-y*s),2*(x*s+y*r)
                        G=mul(x,y,x+3*aa+2*dd,y-2*aa+3*dd)
                        K=mul(x+3*aa,y-2*aa,x+2*dd,y+3*dd)
                        assert sum(v*v for v in G)==U*U-B*B and sum(v*v for v in K)==U*U-C*C
                    ledger.append((i,j,rowW,height,tuple(rows),inert,U%2**32))
        ledger.sort()
        term.append((anchor,ell,ledger))
        print("PLUS_STOCK",term[-1],flush=True)
assert all(not ledger for _,_,ledger in term)
assert sha256(repr(term).encode()).hexdigest()=="5c9e28b909dfca757d51f7ab5c24fe7d73b2569d824b85086f666cf45e58bf5a"
print("PLUS_LEDGER",sha256(repr(term).encode()).hexdigest(),flush=True)
