#!/usr/bin/env python3
"""Bounded exact audit of six-rule signed-band product algebra."""
from itertools import combinations_with_replacement
from pathlib import Path
from zipfile import ZipFile
from io import BytesIO
from hashlib import sha256
from collections import defaultdict
import sys,json,argparse
ap=argparse.ArgumentParser()
ap.add_argument("cross")
ap.add_argument("legacy")
ap.add_argument("--receipt")
ap.add_argument("--expect")
args=ap.parse_args()
parent=Path(args.cross)
if parent.is_dir():
    qbytes=(parent/"D13_fixed_U_mixed_q_order_caps.zip").read_bytes()
    old_bytes=(parent/"qp3_cross_phase_receipt.json").read_bytes()
else:
    raw_parent=parent.read_bytes()
    assert sha256(raw_parent).hexdigest()=="008c0c01e07e9a940d2c252018624489d565711eee608882e6ccb44cfc199741"
    with ZipFile(BytesIO(raw_parent)) as z:
        qbytes=z.read("D13_fixed_U_mixed_q_order_caps.zip")
        old_bytes=z.read("qp3_cross_phase_receipt.json")
assert sha256(qbytes).hexdigest()=="0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957"
assert sha256(old_bytes).hexdigest()=="82e0ef40d83058c0ca1f12aef98e6fb51f0e816da1769b31df046e119fe7d034"
cross=json.loads(old_bytes)
with ZipFile(BytesIO(qbytes)) as z:
    prior_bytes=z.read("D13_fixed_U_mixed_p2p3_low_complete.zip")
    qsrc=z.read("verify_mixed_q_order_caps.py").decode()
prefix=qsrc[:qsrc.index("\ncheck_signed_controls()")]
read_line="\nseed_bytes = Path(sys.argv[1]).read_bytes()\n"
assert prefix.count(read_line)==1
exec(prefix.replace(read_line,"\nseed_bytes = prior_bytes\n"))
check_signed_controls()
F=q*p3
B=isqrt(isqrt(EU//q))+1
lo_s=EU//(F*B**2)+1
hi_s=EU//(F*B)
assert (F,B,lo_s,hi_s)==(44207255603145529268429377537,296728550909,1588373,471315330545295571)
assert (f[20],1) in known
assert F*B**3>EU and F*(lo_s-1)<EL
assert 0<g*N-13*H*EU**2
assert (g*N-13*H*EL**2)**2<sigma*EL**2
assert lo*EU<=N<=hi*EL
inventory=[(p,k) for p,k in known if p!=f[20]]
assert prod(p**k for p,k in inventory)*f[20]==v["P"]
R1=R//(q*p2*p3)
assert R1*q*p2*p3==R and gcd(R1,v["P"]*q*p2*p3)==1
mods={i:v["red"][i]//gcd(v["red"][i],q*p2*p3) for i in orders}
assert prod(mods.values())==R1
minprime={i:1+M*ceil(B-1,M) for i,M in orders.items()}
assert all(B<=v<B+orders[i] and v%orders[i]==1 for i,v in minprime.items())

def parts(factors,U):
    out=[1]
    for p,k in factors:
        out=sorted(x*p**j for x in out for j in range(k+1) if x*p**j<=U)
    assert len(set(out))==len(out)
    return out

def vp(z,p):
    assert z
    k=0
    while z%p==0:
        z//=p
        k+=1
    return k

def pair(e,m):
    assert gcd(e,m)==1
    T=(g%m)*(N%m)*pow(e,-1,m)-13*(H%m)*(e%m)
    return ((sigma-T*T)%m,(sigma+52*A-T*T)%m)

def gate17(E,u):
    h=vp(E,17)
    pwr=17**h
    m=17**(3 if h==1 else 1)
    assert h<=2 and N%pwr==0 and u%17
    T=((g%m)*(N//pwr%m)*pow((E//pwr)*u,-1,m)-13*(H%m)*(E*u%m))%m
    L0=(sigma-T*T)%m
    M0=(sigma+52*A-T*T)%m
    if h==1:
        assert M0%289==0
        return (L0%17,M0//289)
    return (L0,M0)

assert N%17**2==0 and (sigma+52*A)%17**2==0
squares={p:{u*u%p for u in range(p)} for p in (11,17,19,23,31,37,41,47,61,79,89)}
r11={e for e in range(1,11) if all(x in squares[11] for x in pair(e,11))}
r41={e for e in range(1,41) if all(x and x in squares[41] for x in pair(e,41))}
sq41={x*x%1681 for x in range(1681)}
assert r11=={2,5,6,9} and len(r41)==20
assert {e for e in range(1,1681) if e%41 and all(x in sq41 for x in pair(e,1681))}=={
    e for e in range(1,1681) if e%41 in r41}
assert all(p<B and all(p%j for j in range(2,isqrt(p)+1)) for p in squares)
print("QP3_41_FULL",sorted(r41),flush=True)

def read(E,p):
    assert gcd(E,p)==1
    if p==11: return frozenset(u for u in range(1,p) if E*u%p in r11)
    if p==41: return frozenset(u for u in range(1,p) if E*u%p in r41)
    return frozenset(u for u in range(1,p) if all(x in squares[p] for x in pair(E*u,p)))

P=32*323
rules=[
  ((29,),orders[29],minprime[29]),((30,),orders[30],minprime[30]),
  ((31,),orders[31],minprime[31]),
]
rules += [((i,h),gcd(orders[i],orders[h]),minprime[i]*minprime[h])
          for i,h in ((29,30),(29,31),(30,31))]
original=[((i,),M,minprime[i]) for i,M in orders.items()]
original += [((i,h),gcd(orders[i],orders[h]),minprime[i]*minprime[h])
             for i,h in combinations_with_replacement(orders,2)]
assert len(rules)==6 and len(original)==27
assert all(any(M0%M==0 and L<=L0 for _,M,L in rules) for _,M0,L0 in original)
assert int(cross["period"])==P

W=16
CAP=16
UCOUNT=64
MAX_NATIVE=100000
MAX_PROJECTED=25000

def split_masks(ranges):
    # Each input is one closed interval per rule, all in one progression.
    events=defaultdict(int)
    used=0
    for start,end,bit in ranges:
        assert start<=end and bit>0 and bit&(bit-1)==0 and not used&bit
        used|=bit
        events[start]^=bit
        events[end+1]^=bit
    old=None
    mask=0
    for x,bit in sorted(events.items()):
        if old is not None and mask and x>old:
            yield old,x-old,mask
        mask^=bit
        old=x
    assert mask==0

def mul_poly(a,b,m):
    ans=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            ans[i+j]=(ans[i+j]+x*y)%m
    return ans

def remainder_monic(f,d,m):
    assert d[-1]==1
    k=len(d)-1
    r=f.copy()
    for i in range(len(r)-1,k-1,-1):
        lead=r[i]
        if lead:
            for j in range(k):
                r[i-k+j]=(r[i-k+j]-lead*d[j])%m
    return r[:k]

def point_tree(points,m):
    if len(points)==1:
        return ([-points[0]%m,1],None,None)
    t=len(points)//2
    a=point_tree(points[:t],m)
    b=point_tree(points[t:],m)
    return (mul_poly(a[0],b[0],m),a,b)

def eval_many(f,points,m):
    if not points:return []
    root=point_tree(points,m)
    ans=[]
    def push(poly,node):
        d,a,b=node
        r=remainder_monic(poly,d,m)
        if a is None:
            ans.append(r[0] if r else 0)
        else:
            push(r,a)
            push(r,b)
    push(f,root)
    return ans

def block_poly(step,m):
    f=[1]
    for k in range(W):
        f=mul_poly(f,[(step*k)%m,1],m)
    return f

def horner(c,x,m):
    acc=0
    for v0 in reversed(c):
        acc=(acc*x+v0)%m
    return acc

def eval_atoms(atoms,step,m,f):
    products=[1]*UCOUNT
    counts=[0]*UCOUNT
    blocks=0
    tails=0
    batches=0
    pending=[]
    def flush():
        nonlocal batches
        if not pending:return
        xx=[u for u,_ in pending]
        values=eval_many(f,xx,m)
        assert values==[horner(f,u,m) for u in xx]
        for (_,mask),v0 in zip(pending,values):
            products[mask]=products[mask]*v0%m
        batches+=1
        pending.clear()
    for origin,n,mask in atoms:
        assert n>0 and 0<mask<UCOUNT
        counts[mask]+=n
        q0,r0=divmod(n,W)
        for z in range(q0):
            pending.append((origin+z*W*step,mask))
            blocks+=1
            if len(pending)==CAP:flush()
        for k in range(r0):
            u=origin+(q0*W+k)*step
            products[mask]=products[mask]*u%m
            tails+=1
    flush()
    assert sum(counts)==W*blocks+tails
    return products,counts,(blocks,tails,batches)

def query_tables(products,counts,m):
    # Superset zeta transform, no inversions.
    meet=list(products)
    meet_c=list(counts)
    for bit in range(6):
        q0=1<<bit
        for mask in range(UCOUNT):
            if not mask&q0:
                meet[mask]=meet[mask]*meet[mask|q0]%m
                meet_c[mask]+=meet_c[mask|q0]
    join=[1]*UCOUNT
    join_c=[0]*UCOUNT
    for req in range(1,UCOUNT):
        rem=req
        while rem:
            bit=rem&-rem
            rem^=bit
            # First selected bit defines a disjoint cover.
            f0=1
            c0=0
            before=req & ~(rem|bit)
            for t in range(1,UCOUNT):
                if t&bit and not t&before:
                    f0=f0*products[t]%m
                    c0+=counts[t]
            join[req]=join[req]*f0%m
            join_c[req]+=c0
    return meet,meet_c,join,join_c

def plain(points,m):
    prod0=[1]*UCOUNT
    c0=[0]*UCOUNT
    for u,mask in points:
        prod0[mask]=prod0[mask]*u%m
        c0[mask]+=1
    return prod0,c0

def certify_queries(products,counts,m):
    meet,meet_c,join,join_c=query_tables(products,counts,m)
    for req in range(UCOUNT):
        i=[t for t in range(1,UCOUNT) if t&req==req]
        v0=[t for t in range(1,UCOUNT) if t&req]
        assert meet[req]==prod(products[t] for t in i)%m
        assert join[req]==prod(products[t] for t in v0)%m
        assert meet_c[req]==sum(counts[t] for t in i)
        assert join_c[req]==sum(counts[t] for t in v0)
    return meet,join

def u_masks(E):
    allowed17={u for u in range(1,17) if all(y in squares[17] for y in gate17(E,u))}
    return allowed17,read(E,19)

phases={(r["s"],r["phase"]):r for r in cross["windows"]}
controls=(
    (1326817,1,16,"whole",0),(1326817,17,16,"whole",0),
    (1326817,1,17,"whole",0),(1326817,17,17,"whole",0),
    (443713,1,16,"whole",0),(443713,1,17,"whole",0),
    (443713,1,15,"first",4096),(443713,1,15,"last",4096),
)

def prepare(spec):
    s,ph,j,mode,width=spec
    E=F*s
    row=phases[s,ph]
    L,U=row["physical"]
    assert [L,U]==[ceil(EL,E),EU//E]
    _,start,delta,n=next(t for t in limbs(j,E) if t[0]==ph)
    last=start+delta*(n-1)
    assert n>0 and start-delta<L<=start<=last<=U<last+delta
    if mode=="first":
        lo0,hi0=0,width-1
    elif mode=="last":
        lo0,hi0=n-width,n-1
    else:
        assert mode=="whole"
        lo0,hi0=0,n-1
    assert 0<=lo0<=hi0<n
    u_lo,u_hi=start+delta*lo0,start+delta*hi0
    assert L<=u_lo<=u_hi<=U and EL<=E*u_lo<=E*u_hi<=EU

    power=3**(2*j+1)
    assert delta==32*power
    step=P*power
    atoms=[]
    for r,a0,top,sh,deep,alpha,gamma,counts in row["states"]:
        assert r==a0%323 and top==(U-a0)//P
        choices=sh if j==1 else deep
        if not choices:continue
        from_old={tuple(key):floor for key,floor in choices[1]}
        x0=(alpha+gamma*3**(2*j))%power
        assert (a0+P*x0-start)%delta==0
        clip_L=ceil(u_lo-a0,P)
        clip_U=(u_hi-a0)//P
        k_hi=(clip_U-x0)//power
        ranges=[]
        for i,(key,M,height) in enumerate(rules):
            if key in from_old:
                old_start=from_old[key]
                assert old_start==ceil(max(L,height)-a0,P)
                k_lo=ceil(max(clip_L,old_start)-x0,power)
                if k_lo<=k_hi:
                    ranges.append((k_lo,k_hi,1<<i))
        for k,n0,mask in split_masks(ranges):
            origin=a0+P*(x0+power*k)
            assert u_lo<=origin<=origin+step*(n0-1)<=u_hi
            atoms.append((origin,n0,mask))
    return spec,(start,delta,n),(lo0,hi0),(u_lo,u_hi),step,atoms

planned=[prepare(spec) for spec in controls]
assert sum(hi-lo+1 for _,_,(lo,hi),_,_,_ in planned)<=MAX_NATIVE
assert sum(n for *_,atoms in planned for a,n,t in atoms)<=MAX_PROJECTED
assert len({(s,ph,j,mode) for (s,ph,j,mode,*_),*_ in planned})==len(planned)
for ph,sv,jv in ((1,443713,15),):
    slices=[bounds for (s,p,j,*_),_,bounds,*_ in planned if (s,p,j)==(sv,ph,jv)]
    assert len(slices)==2 and slices[0][1]<slices[1][0]

def audit(job,poly):
    spec,(start,delta,n),(lo0,hi0),(ul,uu),step,atoms=job
    s,ph,j,mode,width=spec
    E=F*s
    allowed17,allowed19=u_masks(E)
    direct=[]
    for x in range(lo0,hi0+1):
        u=start+delta*x
        if u%17 not in allowed17 or u%19 not in allowed19:continue
        t=sum(1<<i for i,(_,M,L) in enumerate(rules) if u>=L and u%M==1)
        assert bool(t)==any(u>=L and u%M==1 for _,M,L in original)
        if t:
            direct.append((u,t))
    expanded=sorted((a+k*step,t) for a,n0,t in atoms for k in range(n0))
    assert direct==expanded and len(direct)==len({u for u,_ in expanded})
    line0=phases[s,ph]
    if mode=="whole":
        assert len(direct)==line0["counts"][j-1]
        if j in (16,17):assert line0["old_native"][str(j)]==[start,delta,n]
    residues,counts,effort=eval_atoms(atoms,step,R1,poly)
    assert (residues,counts)==plain(direct,R1)
    meet,join=certify_queries(residues,counts,R1)
    assert gcd(join[-1],R1)==1
    assert all(gcd(u,R1)==1 for u,_ in direct)
    occup=[[t,c] for t,c in enumerate(counts) if c]
    return dict(key=list(spec),native=[start,delta,n],indices=[lo0,hi0],bounds=[ul,uu],
                step=step,atoms=[list(a) for a in atoms],masks=occup,
                labelled=sum(t.bit_count()*c for t,c in occup),
                unique=len(direct),effort=list(effort),gcd=1,
                atom_products=[format(p0,"x") for p0 in residues],
                meet=[format(p0,"x") for p0 in meet],
                union=[format(p0,"x") for p0 in join])

polys={}
receipts=[]
for job in planned:
    step=job[4]
    if step not in polys:polys[step]=block_poly(step,R1)
    receipts.append(audit(job,polys[step]))

# Two exact overlap controls. The first exercises changing clipped
# membership and zero divisors even under an intentionally small modulus.
def synthetic_test():
    m=6
    x0,step=1,1
    atoms=[(x0+a*step,n,t) for a,n,t in split_masks(
        [(0,5,1),(2,7,2),(4,8,4),(1,9,8),(0,0,16),(3,3,32)])]
    literal=[(a, sum(1<<i for i,(lo0,hi0) in enumerate(((1,6),(3,8),(5,9),(2,10),(1,1),(4,4)))
             if lo0<=a<=hi0)) for a in range(1,11)]
    assert sorted((a+i*step,t) for a,n,t in atoms for i in range(n))==literal
    p0,c0,_=eval_atoms(atoms,step,m,block_poly(step,m))
    assert (p0,c0)==plain(literal,m)
    meet,join=certify_queries(p0,c0,m)
    assert join[-1]==0
    # Degree-16 polynomial and repeated nonunit-separated abscissae.
    points=[0,2,4,0,3,5]
    poly=block_poly(2,m)
    assert eval_many(poly,points,m)==[prod(t+2*i for i in range(W))%m for t in points]

synthetic_test()

def true_control():
    e=6065816916062199861209125813070686788456503315399162885777
    u,rem=divmod(e,q)
    assert not rem and N%e==0 and EL<=e<=EU
    k=N//e
    assert lo<=k<=hi
    T=g*k-13*H*e
    lo2=sigma-T*T
    hi2=lo2+52*A
    assert min(T,lo2,hi2)>0 and all(isqrt(z)**2!=z for z in (lo2,hi2))
    _,a,b,n=next(row for row in limbs(2,q) if (u-row[1])%row[2]==0)
    assert a<=u-b<u<u+b<=a+b*(n-1)
    assert (N//q)%(u-b)!=0 and (N//q)%(u+b)!=0
    assert gcd(u,R//q)==p3 and gcd(p3,R//q)==p3
    # Inclusive upper and lower endpoints of two actual overlapping clips.
    # Their shared point is exactly the native nonunit, counted once.
    atoms=[(u-b+x*b,n0,t) for x,n0,t in split_masks([(0,1,1),(1,2,2)])]
    pts=[(u-b,1),(u,3),(u+b,2)]
    assert sorted((z+i*b,t) for z,n0,t in atoms for i in range(n0))==pts
    mod=R//q
    poly=block_poly(b,mod)
    p0,c0,_=eval_atoms(atoms,b,mod,poly)
    assert (p0,c0)==plain(pts,mod)
    meet,join=certify_queries(p0,c0,mod)
    assert meet[3]==u%mod and gcd(meet[3],mod)==p3
    assert join[3]==(u-b)*u*(u+b)%mod
    print("D13_PRODUCT_NATIVE_NONUNIT",e,b,p3,flush=True)
    return [e,b,p3]

nonunit=true_control()
native=sum(r["indices"][1]-r["indices"][0]+1 for r in receipts)
unique=sum(r["unique"] for r in receipts)
labels=sum(r["labelled"] for r in receipts)
effort=[sum(r["effort"][i] for r in receipts) for i in range(3)]
assert effort[0]*W+effort[1]==unique
assert (len(receipts),native,unique,labels,len(polys),*effort)==(8,77360,17900,24817,3,816,4844,51)
assert any(t==63 for r in receipts for t,c in r["masks"])
print("D13_PRODUCT_NATIVE",len(receipts),native,unique,labels,len(polys),*effort,flush=True)
for r in receipts:
    print("D13_PRODUCT_WINDOW",r["key"],r["unique"],r["labelled"],r["effort"],len(r["masks"]),flush=True)
# Hash wide ring residues per window in the portable receipt. The verifier
# still compares every exact residue of both constructions before hashing.
for r in receipts:
    for key in ("atom_products","meet","union"):
        r[key+"_sha256"]=sha256(json.dumps(r.pop(key),separators=(",",":")).encode()).hexdigest()
receipt=dict(scope="bounded cross-phase six-rule interval product audit",
             width=W,batch_cap=CAP,native_cap=MAX_NATIVE,projected_cap=MAX_PROJECTED,
             native=native,unique=unique,labelled=labels,effort=effort,
             polynomial_builds=len(polys),nonunit=nonunit,windows=receipts)
payload=(json.dumps(receipt,sort_keys=True,separators=(",",":"))+"\n").encode()
digest=sha256(payload).hexdigest()
assert digest=="5f9ce42c3903b7f0d31dd4dc8045c9f2b14e22fd4cbe6c94c26a5c8d670c692d"
if args.expect: assert Path(args.expect).read_bytes()==payload
if args.receipt:
    with Path(args.receipt).open("xb") as stream:stream.write(payload)
print("D13_PRODUCT_RECEIPT",digest,flush=True)
