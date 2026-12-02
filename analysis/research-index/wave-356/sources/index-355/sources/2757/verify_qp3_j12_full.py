#!/usr/bin/env python3
"""Independent bitset and CRT-wheel replay of the full signed qp3 j=12 phase."""
from itertools import combinations_with_replacement
from pathlib import Path
from zipfile import ZipFile
from io import BytesIO
from hashlib import sha256
from collections import defaultdict
import sys,json,argparse,resource,signal,struct
from lzma import decompress
from time import perf_counter
begin=perf_counter()
signal.alarm(1230)
role_cap=256*1024**2
resource.setrlimit(resource.RLIMIT_AS,(role_cap,role_cap))
if not __debug__:
    raise SystemExit("Run without Python optimization so the exact checks remain enabled.")

ap=argparse.ArgumentParser(description="Replay the complete native signed qp3 j=12 phase.")
ap.add_argument("inputs", type=Path)
ap.add_argument("legacy")
ap.add_argument("packed_binary")
ap.add_argument("wheel_binary")
ap.add_argument("out_dir", nargs="?", type=Path)
ap.add_argument("--metrics", type=Path)
ap.add_argument("--expect", type=Path, default=Path(__file__).with_name("expected_j12.json"))
ap.add_argument("--check-inputs", action="store_true")
args=ap.parse_args()
if args.check_inputs and (args.out_dir is not None or args.metrics is not None):
    ap.error("--check-inputs does not take an output directory or metrics file")
if not args.check_inputs and args.out_dir is None:
    ap.error("full replay requires a fresh output directory")

def pinned(name, expected):
    data=(args.inputs/name).read_bytes()
    assert sha256(data).hexdigest()==expected, f"input SHA-256 mismatch: {name}"
    return data

# Preserve the historical provenance marker in the regenerated ledger.
PLAN_ORIGIN_SHA256="a7241cb3197a906267fa103c24d2390440be5efdc890eef9f6c3090a993b0eef"
plan_receipt_bytes=pinned("j12_plan_receipt.json",
    "1b81ef564b7d27998ca32710f973cd8ef5787eb5c9dad9c844ab151dacef07e2")
frozen=json.loads(plan_receipt_bytes)
qbytes=pinned("D13_fixed_U_mixed_q_order_caps.zip",
    "0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957")
old_bytes=decompress(pinned("qp3_cross_phase_receipt.json.xz",
    "c8acb8bc6d25649ef675b1440c2492b2682932b04f356320e848098dbe07c144"))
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

def exact(s,u):
    e=F*s*u
    k,rem=divmod(N,e)
    assert not rem and EL<=e<=EU and lo<=k<=hi and gcd(e,R)==F*u
    assert k%f[25]==0
    T=g*k-13*H*e
    L2=sigma-T*T
    M2=L2+52*A
    assert 0<T and 0<L2<M2
    isq=lambda t:isqrt(t)**2==t
    return e,isq(L2),isq(M2)

def intersect(a,b,u,m,L,U):
    h=gcd(b,m)
    if (u-a)%h:return None
    nmod=m//h
    start=a+b*((u-a)//h*pow(b//h,-1,nmod)%nmod)
    step=b*nmod
    start+=step*ceil(L-start,step)
    count=(U-start)//step+1
    return (start,step,count) if count>0 else None

def intersect_opposite(a,b,u,m,L,U):
    h=gcd(b,m)
    if (a-u)%h:
        return None
    step=m*(b//h)
    q=(a-u)//h*pow(m//h,-1,b//h)%(b//h)
    start=u+m*q
    start+=step*ceil(L-start,step)
    n=(U-start)//step+1
    return (start,step,n) if n>0 else None

primes_used=(7,11,13,17,19,23,31,37,41,47,61,79,89)
promoted=(7,11,13)
extra=tuple(p for p in primes_used if p not in (17,19,*promoted))
for p in (7,13):
    squares[p]={u*u%p for u in range(p)}
assert all(p<B for p in primes_used)

def mod_masks(E):
    tab={p:read(E,p) for p in primes_used if p!=17}
    tab[17]=frozenset(u for u in range(1,17) if all(w in squares[17] for w in gate17(E,u)))
    return tab

def index_filters(a,b,masks):
    tests=[]
    for p in extra:
        assert b%p
        tests.append((p,{(u-a)*pow(b,-1,p)%p for u in masks[p]}))
    return sorted(tests,key=lambda z:(len(z[1])/z[0],z[0]))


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

PHASE=12
THREE=3**(2*PHASE+1)
STEP=P*THREE
EARLY=7*11*13
ALIGNED=323*EARLY
FULL=64
PAYLOAD_WIDTH=32
assert len(rules)==6 and gcd(323,EARLY)==1
windows=sorted(cross["windows"],key=lambda z:(z["s"],z["phase"]))
assert [(r["s"],r["phase"]) for r in windows]==[(s,p) for s in parts(inventory,lo_s-1) for p in (1,17)]
assert len(windows)==74
assert sum(w["counts"][PHASE-1] for w in windows)==6775112640595
assert [(w["s"],w["phase"]) for w in windows if not w["counts"][PHASE-1]]==[
    (193,17),(577,1),(577,17),(6529,17),(55777,17)]

def physical(row):
    s,ph=row["s"],row["phase"]
    E=F*s
    L,U=ceil(EL,E),EU//E
    assert row["physical"]==[L,U]
    _,a,b,n=next(t for t in limbs(PHASE,E) if t[0]==ph)
    assert b==32*THREE and gcd(b,ALIGNED)==1 and n>0
    end=a+b*(n-1)
    assert a-b<L<=a<=end<=U<end+b
    assert EL<=E*a<=E*end<=EU and E*(a-b)<EL<=EU<E*(end+b)
    assert 0<n<2**64
    return a,b,n,L,U

def scalar_projection(a,b,n,L,U,gate):
    # Baseline independently rebuilds the 27-rule physical projection
    # and its clipped onset table in the literal native index.
    minimum={}
    end=a+b*(n-1)
    for _,M,floor in original:
        lo0=max(L,floor)
        line=intersect(a,b,1,M,lo0,U)
        assert line==intersect_opposite(a,b,1,M,lo0,U)
        if line is None:continue
        u,d,count=line
        assert a<=u<=u+d*(count-1)<=end<u+d*count
        assert (u-a)%b==0 and d%b==0
        c,h=(u-a)//b,d//b
        assert 323%h==0
        for r in range(c%h,323,h):
            x=r+323*max(0,ceil(c-r,323))
            if x<n and (a+b*r)%17 in gate[17] and (a+b*r)%19 in gate[19]:
                minimum[r]=min(minimum.get(r,n),x)
    return minimum

def compressed_projection(row,a,b,n,L,U):
    # New six-rule path reads the SHA-pinned common height bands.
    # A second independent check on every emitted interval only uses
    # the native step and the literal order and height conditions.
    minimum={}
    atom={}
    for r,u0,top,sh,deep,alpha,gamma,counts in row["states"]:
        assert r==u0%323 and top==(U-u0)//P and deep is not None
        x0=(alpha+gamma*3**(2*PHASE))%THREE
        choices={tuple(key):low0 for key,low0 in deep[1]}
        high0=(top-x0)//THREE
        ranges=[]
        for i,(key,M,height) in enumerate(rules):
            if key in choices:
                low0=choices[key]
                assert low0==ceil(max(L,height)-u0,P)
                low=ceil(low0-x0,THREE)
                if low<=high0:
                    origin=u0+P*(x0+THREE*low)
                    assert origin%M==1 and STEP%M==0 and origin>=max(L,height)
                    ranges.append((low,high0,1<<i))
        terms=0
        for low,size,mask in split_masks(ranges):
            u=u0+P*(x0+THREE*low)
            assert (u-a)%b==0
            x=(u-a)//b
            end=x+323*(size-1)
            assert 0<=x<=end<n
            addr=x%323
            minimum[addr]=min(minimum.get(addr,n),x)
            atom.setdefault(addr,[]).append((x,end,mask))
            terms+=size
        assert terms==counts[PHASE-1]
    return minimum,atom

def forward_starts(a,b,n,minimum,gate):
    cand=[]
    for x in minimum.values():
        for y in range(x,min(n,x+ALIGNED),323):
            u=a+b*y
            if u%7 in gate[7] and u%11 in gate[11] and u%13 in gate[13]:
                cand.append(y)
    return sorted(cand)

def reverse_starts(a,b,n,minimum,gate):
    cand=[]
    y0=[t for t in range(EARLY) if (a+b*t)%7 in gate[7]
        and (a+b*t)%11 in gate[11] and (a+b*t)%13 in gate[13]]
    inv=pow(EARLY,-1,323)
    for t in y0:
        for r,x in minimum.items():
            y=t+EARLY*((r-t)*inv%323)
            y+=ALIGNED*ceil(x-y,ALIGNED)
            if y<n:
                cand.append(y)
    return sorted(cand)

def modular_product(items,m):
    v0=1
    for p in items:
        v0=v0*p%m
    return v0

def query_full(products,counts,modulus):
    # Quotient-free six-rule algebra. Equivalent mask fibres share
    # their actual product, even if an atom contains a zero divisor.
    active=tuple(i for i in range(1,FULL) if counts[i])
    cache={}
    def combine(tags):
        if tags not in cache:
            cache[tags]=(modular_product((products[i] for i in tags),modulus),sum(counts[i] for i in tags))
        return cache[tags]
    meet=[combine(tuple(i for i in active if i&t==t)) for t in range(FULL)]
    union=[combine(tuple(i for i in active if i&t)) for t in range(FULL)]
    return meet,union

def query_independent(products,counts,modulus):
    # Superset transform for intersections, followed by a
    # first-selected-bit partition for unions.
    meet=list(zip(products,counts))
    def merge(left,right):
        p,n=left
        q,k=right
        return (p*q%modulus,n+k) if k else left
    for bit in range(6):
        for t in range(FULL):
            if not t&(1<<bit):
                meet[t]=merge(meet[t],meet[t|(1<<bit)])
    active=[i for i in range(1,FULL) if counts[i]]
    union=[]
    cache={}
    for t in range(FULL):
        v0=(1,0)
        rem=t
        before=0
        while rem:
            bit=rem&-rem
            rem^=bit
            tags=tuple(i for i in active if i&bit and not i&before)
            if tags not in cache:
                p,n=1,0
                for i in tags:
                    p,n=merge((p,n),(products[i],counts[i]))
                cache[tags]=(p,n)
            v0=merge(v0,cache[tags])
            before|=bit
        union.append(v0)
    return meet,union


def eval_products(points,batched,modulus=R1):
    counts=[0]*FULL
    prods=[1]*FULL
    batches=[[] for i in range(FULL)] if batched else None
    for u,t in points:
        counts[t]+=1
        if not batched:
            prods[t]=prods[t]*u%modulus
        else:
            q=batches[t]
            q.append(u)
            if len(q)==PAYLOAD_WIDTH:
                prods[t]=prods[t]*(prod(q)%modulus)%modulus
                q.clear()
    if batched:
        for t,q in enumerate(batches):
            if q:prods[t]=prods[t]*(prod(q)%R1)%R1
    meet,union=query_independent(prods,counts,modulus) if batched else query_full(prods,counts,modulus)
    assert meet[0]==union[-1] and union[0]==(1,0)
    assert union[-1][1]==len(points)
    return counts,prods,meet,union

def nonunit_control():
    e=6065816916062199861209125813070686788456503315399162885777
    u,r=divmod(e,q)
    assert not r and N%e==0 and EL<=e<=EU
    _,a,b,n=next(x for x in limbs(2,q) if (u-x[1])%x[2]==0)
    assert a<=u-b<u<u+b<=a+b*(n-1)
    assert (N//q)%(u-b)!=0 and (N//q)%(u+b)!=0
    val=list(split_masks([(0,1,1),(1,2,2)]))
    assert val==[(0,1,1),(1,1,3),(2,1,2)]
    M=R//q
    assert gcd(u,M)==p3
    points=[(u-b,1),(u,3),(u+b,2)]
    z=eval_products(points,False,M)
    assert z==eval_products(points,True,M)
    assert z[2][3]==(u%M,1) and gcd(z[2][3][0],M)==p3
    assert z[3][3]==(modular_product((u-b,u,u+b),M),3)
    k=N//e
    T=g*k-13*H*e
    C=sigma-T*T
    assert lo<=k<=hi and 0<T and min(C,C+52*A)>0
    assert all(isqrt(v)**2!=v for v in (C,C+52*A))
    return [e,b,p3]

assert len(windows)==74

def counts_in(starts,n,step):
    return sum(1+(n-1-x)//step for x in starts)

def clip_old(starts,L,U,step):
    out=[]
    for x in starts:
        y=x+step*max(0,ceil(L-x,step))
        if y<=U:out.append(y)
    return sorted(out)

def clip_new(starts,L,U,step):
    out=[]
    for x in starts:
        y=max(x,L+(x-L)%step)
        if y<=U:out.append(y)
    return sorted(out)


def metadata(row):
    s,ph=row["s"],row["phase"]
    E=F*s
    a,b,n,L,U=physical(row)
    gates=mod_masks(E)
    older=scalar_projection(a,b,n,L,U,gates)
    newer,atoms=compressed_projection(row,a,b,n,L,U)
    assert older==newer
    p_old=forward_starts(a,b,n,older,gates)
    p_new=reverse_starts(a,b,n,newer,gates)
    assert p_old==p_new
    assert len(p_old)==len({x%ALIGNED for x in p_old})
    q17=counts_in(older.values(),n,323)
    assert q17==row["counts"][PHASE-1]
    qpre=counts_in(p_old,n,ALIGNED)
    return (s,ph,E,a,b,n,L,U,gates,older,newer,atoms,p_old,p_new,q17,qpre)


from collections import Counter
from fractions import Fraction


def prepare(row):
    s,ph,E,a,b,n,L,U,gates,older,newer,atoms,p_old,p_new,q17,qpre=metadata(row)
    assert older==newer and p_old==p_new
    assert max(floor for _,M,floor in original)<L
    assert all(323*b%M==0 for _,M,_ in original)
    tags={}
    stage=Counter()
    for r,x in older.items():
        u=a+b*x
        mask=sum(1<<j for j,(_,M,floor) in enumerate(rules) if u>=floor and u%M==1)
        assert mask and atoms[r]==[(x,x+323*((n-1-x)//323),mask)]
        tags[r]=mask;stage[mask]+=1+(n-1-x)//323
    assert sum(stage.values())==q17
    return dict(key=[s,ph],native=[a,b,n],physical=[L,U],gates=gates,
                tags=tags,stage=stage,starts=p_old,after_prefix=qpre)


def mask_hist(m):
    return [[k,v] for k,v in sorted(m.items()) if v]

MAX_SPAN=1<<39
MAX_VISITS=1<<32
STOP=b"\xff"*8+b"\x00"

def binary_result(command,request):
    t=perf_counter()
    p=run([command],input=request.encode(),capture_output=True,check=True)
    elapsed=perf_counter()-t
    text,binary=p.stdout.split(b"BIN\n",1)
    bits,footer=binary.rsplit(STOP,1)
    assert len(bits)%9==0
    meta=[line.split() for line in text.decode().splitlines()]
    atoms={}
    info=None
    for row in (line.split() for line in footer.decode().splitlines()):
        if row[0]=="A":
            t0,c=int(row[1]),int(row[2])
            assert 1<=t0<64 and t0 not in atoms and c>0
            atoms[t0]=(c,int(row[3],16))
        else:
            assert row[0]=="R" and info is None
            info=tuple(map(int,row[1:]))
    assert info is not None and len(info) in (4,5)
    assert len(bits)//9==sum(c for c,z in atoms.values())
    return bits,atoms,info,meta,elapsed

def make_body(starts,tags):
    return [f"{x} {tags[x%323]}" for x in starts]

def packed_request(h,lo,hi,starts):
    a,b,_=h["native"]
    gates=index_filters(a,b,h["gates"])
    src=[f"{lo} {hi} {ALIGNED} {len(starts)} {len(gates)} 0",f"{a} {b} {R1}"]
    src+=make_body(starts,h["tags"])
    src+=[f"{p} {len(mask)} "+" ".join(map(str,sorted(mask))) for p,mask in gates]
    return "\n".join(src)+"\n"

def wheel_request(h,lo,hi,starts,ordered):
    a,b,_=h["native"]
    src=[f"{b*ALIGNED} {R1} 1"]
    src+=[f"{p} {len(mask)} "+" ".join(map(str,sorted(mask))) for p,mask in ordered]
    src.append(f"{a} {b} {lo} {hi} {len(starts)} 1 1")
    src+=make_body(starts,h["tags"])
    return "\n".join(src)+"\n"

def join_atoms(atoms):
    p=1
    for n,z in atoms.values():p=p*z%R1
    return p

def dual(h,lo,hi,st,ordered):
    a,b,_=h["native"]
    starts=clip_old(st,lo,hi,ALIGNED)
    assert starts==clip_new(st,lo,hi,ALIGNED)
    v=counts_in(starts,hi+1,ALIGNED)
    assert v<=MAX_VISITS
    pa,A,ia,ma,tA=binary_result(args.packed_binary,packed_request(h,lo,hi,starts))
    pb,B,ib,mb,tB=binary_result(args.wheel_binary,wheel_request(h,lo,hi,starts,ordered))
    assert pa==pb and A==B and not ma
    assert ia[:3]==(v,sum(1+((hi-x)//ALIGNED)//256 for x in starts),len(pa)//9)
    assert ib[0]==2 and ib[2]==len(pb)//9
    assert [r[0] for r in mb[:2]]==["W","J"]
    assert tuple(map(int,mb[0][1:]))==(428891,4224,20157877,50688)
    assert tuple(map(int,mb[1][1:]))[0:2]==(0,v)
    assert int(mb[1][-1])==ib[1]
    m={int(r[1]):tuple(map(int,r[2:])) for r in mb[2:] if r[0]=="M"}
    assert sum(z[0] for z in m.values())==v and sum(z[2] for z in m.values())==ib[1]
    return pa,A,B,ia,ib,tA,tB,m

def audit_hits(pa,a,b,s,d):
    found=[]
    for x,t in struct.iter_unpack("<QB",pa):
        u=a+b*x
        z=gcd(u,d)
        if z==1:continue
        assert z==gcd(u,R1)
        if z==u:
            e,left,right=exact(s,u)
            found.append([x,t,u,z,e,left,right])
        else:found.append([x,t,u,z])
    return found

def canon(value):
    return (json.dumps(value,sort_keys=True,separators=(",",":"))+"\n").encode()

class Ledger:
    def __init__(self,path):
        self.out=path.open("xb");self.hash=sha256()
    def emit(self,row):
        data=canon(row);self.out.write(data);self.out.flush();self.hash.update(data)
    def close(self):
        self.out.close();return self.hash.hexdigest()

# The inherited native checker and the local product controls both use
# the literal nonunit e. Check its exact three-address mask stream with
# the same bitset engine used by the complete j=12 calculation.
control=nonunit_control()
assert control==frozen["control"]
e,step,prime=control
u=e//q
modulus=R//q
request=f"0 2 3 3 0 0\n{u-step} {step} {modulus}\n0 1\n1 3\n2 2\n"
points,atoms,info,meta,_=binary_result(args.packed_binary,request)
assert not meta and info[:3]==(3,3,3)
assert list(struct.iter_unpack("<QB",points))==[(0,1),(1,3),(2,2)]
assert atoms=={1:(1,(u-step)%modulus),3:(1,u%modulus),2:(1,(u+step)%modulus)}
assert gcd(atoms[3][1],modulus)==prime

headers=[prepare(row) for row in windows]
bykey={tuple(h["key"]):h for h in headers}
frozen_by={tuple(w["key"]):w for w in frozen["whole_rows"]}
assert len(bykey)==len(frozen_by)==74 and set(bykey)==set(frozen_by)
declared=[]
for h in headers:
    view=frozen_by[tuple(h["key"])]
    assert h["native"]==view["native"] and h["physical"]==view["physical"]
    assert sum(h["stage"].values())==sum(v for t,v in view["after_17_19"])
    assert h["after_prefix"]==view["metadata_totals"][0]
    early=Counter()
    for x in h["starts"]:
        early[h["tags"][x%323]]+=1+(h["native"][2]-1-x)//ALIGNED
    assert mask_hist(early)==[[t,k] for t,k,_,_ in view["by_mask"]]
    count=len(h["starts"])
    width=min(MAX_SPAN,ALIGNED*(MAX_VISITS//count)) if count else MAX_SPAN
    assert width>0 and count*((width+ALIGNED-1)//ALIGNED)<=MAX_VISITS
    ordered=sorted(((p,h["gates"][p]) for p in extra),key=lambda x:(Fraction(len(x[1]),x[0]),x[0]))
    assert [p for p,_ in ordered]==view["wheel_order"]
    key=h["key"]
    declared.append((view["metadata_totals"][0],tuple(key),width,ordered))
declared.sort(key=lambda x:x[:2])
assert sum(x[0] for x in declared)==1949283157326

root_controls=[]
for c in frozen["prefixes"]:
    h=bykey[tuple(c["key"])]
    lo,hi=c["index"]
    ordered=next(g for _,k,_,g in declared if k==tuple(c["key"]))
    pa,A,B,ia,ib,_,_,_=dual(h,lo,hi,h["starts"],ordered)
    tagged=sorted(struct.iter_unpack("<QB",pa))
    assert sha256(json.dumps(tagged,separators=(",",":")).encode()).hexdigest()==c["tagged_sha256"]
    assert [[t,k,format(z,"x")] for t,(k,z) in sorted(A.items())]==c["atoms"]
    assert join_atoms(A)==int(c["product"],16) and gcd(join_atoms(A),R1)==1
    assert ia[0]==c["after_7_11_13"] and ib[1]==c["wheel4"] and len(tagged)==c["terminal"]
    root_controls.append(c["key"])
assert len(root_controls)==3

expected_bytes=args.expect.read_bytes()
expected=json.loads(expected_bytes)
assert expected_bytes==canon(expected)
assert set(tuple(row["key"]) for row in expected["windows"])==set(bykey)
assert [tuple(row["key"]) for row in expected["windows"]]==[key for _,key,_,_ in declared]
assert expected["closed_windows"]==74 and expected["controls"]==root_controls
assert expected["true_original_control"]==control
for row,(visits,key,span,_) in zip(expected["windows"],declared,strict=True):
    native_length=bykey[key]["native"][2]
    assert row["visited"]==visits and row["clips"]==ceil(native_length,span)
    assert row["wheel_visits"]==frozen_by[key]["metadata_totals"][2]
    assert row["closed"] is True and row["gcd"]=="1"
assert sum(row["clips"] for row in expected["windows"])==expected["blocks"]==555
assert sum(row["terminal"] for row in expected["windows"])==expected["terminal"]==87012084
def verify_window(result, check):
    assert all(result[k]==v for k,v in check.items() if k!="record_sha256")
    assert sha256(canon(result)).hexdigest()==check["record_sha256"]

print("D13_J12_INPUT_CONTROLS",len(declared),expected["blocks"],root_controls,control,flush=True)
if args.check_inputs:
    # The first nonempty declared window is a bounded end-to-end control.
    pos=next(i for i,(visits,_,_,_) in enumerate(declared) if visits)
    visits,key,span,ordered=declared[pos]
    h=bykey[key]
    a,b,n=h["native"]
    assert key==(1326817,1) and n<=span and visits==583245
    data,A0,B0,ia,ib,_,_,_=dual(h,0,n-1,h["starts"],ordered)
    product=join_atoms(B0)
    assert gcd(product,R1)==1
    sample=dict(kind="window",key=list(key),native=[a,b,n],physical=h["physical"],
                clips=1,visited=ia[0],wheel_visits=ib[1],terminal=len(data)//9,
                atoms=[[t,k,format(z,"x")] for t,(k,z) in sorted(A0.items())],
                product=format(product,"x"),gcd="1",actual=[],closed=True)
    verify_window(sample,expected["windows"][pos])
    print("D13_J12_DRY_WINDOW",list(key),sample["terminal"],
          expected["windows"][pos]["record_sha256"],flush=True)
    raise SystemExit(0)

folder=args.out_dir
folder.mkdir()
blocks=Ledger(folder/"dual_blocks.jsonl")
winlog=Ledger(folder/"complete_windows.jsonl")
plan=dict(kind="plan",phase=12,source_sha256=PLAN_ORIGIN_SHA256,
          R1=format(R1,"x"),controls=root_controls,original_nonunit=control,
          declared=[[list(key),v,width] for v,key,width,_ in declared])
blocks.emit(plan)
winlog.emit(plan)
print("D13_J12_FULL_PLAN",len(declared),sum(x[0] for x in declared),root_controls,
      round(perf_counter()-begin,6),flush=True)

certs=[]
left_wall=right_wall=0.0
packed_words=0
raw_terminal=0
total_blocks=0
for idx,(v_plan,key,width,ordered) in enumerate(declared,1):
    h=bykey[key]
    a,b,n=h["native"]
    s,ph=key
    chosen=frozen_by[key]
    M=len(h["starts"])
    clip_n=(n+width-1)//width
    old_atoms={}
    new_atoms={}
    v_acc=w_acc=c_acc=0
    actual=[]
    current=0
    for j,lo in enumerate(range(0,n,width),1):
        hi=min(n-1,lo+width-1)
        assert current==lo
        current=hi+1
        u=[a+b*lo,a+b*hi]
        E=F*s
        e=[E*x for x in u]
        assert EL<=e[0]<=e[1]<=EU
        pa,A,B,ia,ib,tA,tB,mm=dual(h,lo,hi,h["starts"],ordered)
        left_wall+=tA;right_wall+=tB
        # As the independent values agree, keep one exact copy together
        # with both explicit receipts (count/atom table digest per path).
        for table,dest in ((A,old_atoms),(B,new_atoms)):
            for t,(k,z) in table.items():
                c0,p0=dest.get(t,(0,1))
                dest[t]=(c0+k,p0*z%R1)
        z=join_atoms(A)
        d=gcd(z,R1)
        found=[]
        if d>1:
            found=audit_hits(pa,a,b,s,d)
            assert found
            actual.extend(found)
        c=len(pa)//9
        packed_words+=ia[1]
        raw_terminal+=c
        total_blocks+=1
        v_acc+=ia[0];w_acc+=ib[1];c_acc+=c
        atom=[[t,k,format(z0,"x")] for t,(k,z0) in sorted(A.items())]
        # Terminal streams are compared byte-for-byte in
        # dual(); R1 atom tables remain in the immutable ledger.
        blocks.emit(dict(kind="block",key=list(key),block=j,index=[lo,hi],u=u,e=e,
                         visited=ia[0],packed_words=ia[1],wheel_visits=ib[1],terminal=c,
                         atoms=atom,wheel_atoms_sha256=sha256(canon([[t,k,format(w,"x")] for t,(k,w) in sorted(B.items())])).hexdigest(),product=format(z,"x"),gcd=format(d,"x"),actual=found,
                         identical_tagged_sha256=sha256(pa).hexdigest()))
        if j==1 and s==1 or j%32==0 or j==clip_n and s==1:
            print("D13_J12_FULL_BLOCK",list(key),j,clip_n,current,c_acc,
                  round(perf_counter()-begin,3),flush=True)
        assert (resource.getrusage(resource.RUSAGE_SELF).ru_maxrss+
                resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss)*1024<=512*1024**2
    assert current==n and j==clip_n and old_atoms==new_atoms
    assert v_acc==v_plan and w_acc==chosen["metadata_totals"][2]
    assert c_acc==sum(c for c,z in new_atoms.values())
    p=join_atoms(new_atoms)
    d=gcd(p,R1)
    assert bool(actual)==(d!=1)
    closed=not any(len(h0)==7 and h0[-2] and h0[-1] for h0 in actual)
    result=dict(kind="window",key=list(key),native=[a,b,n],physical=h["physical"],
                clips=clip_n,visited=v_acc,wheel_visits=w_acc,terminal=c_acc,
                atoms=[[t,k,format(z,"x")] for t,(k,z) in sorted(new_atoms.items())],
                product=format(p,"x"),gcd=format(d,"x"),actual=actual,closed=closed)
    check=expected["windows"][idx-1]
    verify_window(result,check)
    blocks.emit(result)
    winlog.emit(result)
    certs.append(result)
    if idx%10==0 or s==1 or not closed:
        print("D13_J12_FULL_WINDOW",idx,list(key),clip_n,c_acc,result["gcd"],
              closed,round(perf_counter()-begin,3),flush=True)

bh=blocks.close()
wh=winlog.close()
assert len(certs)==74
assert sum(r["visited"] for r in certs)==1949283157326
assert sum(r["wheel_visits"] for r in certs)==4901575099
assert sum(r["terminal"] for r in certs)==raw_terminal
receipt=dict(scope="complete original low-s D13 qp3 signed phase j=12",
             closed_windows=sum(r["closed"] for r in certs),controls=root_controls,
             true_original_control=control,windows=certs,blocks=total_blocks,
             terminal=raw_terminal,packed_words=packed_words,
             block_ledger_sha256=bh,window_ledger_sha256=wh)
payload=canon(receipt)
assert sha256(payload).hexdigest()==expected["detailed_receipt_sha256"]
assert receipt.keys()==expected.keys()-{"detailed_receipt_sha256"}
assert all(value==expected[name] for name,value in receipt.items() if name!="windows")
with (folder/"full_receipt.json").open("xb") as f:f.write(payload)
metrics=dict(wall=perf_counter()-begin,packed_seconds=left_wall,wheel_seconds=right_wall,
             parent_peak_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
             child_peak_kib=resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss)
if args.metrics:
    with Path(args.metrics).open("x") as f:json.dump(metrics,f,sort_keys=True)
print("D13_J12_FULL_COUNTS",len(certs),receipt["closed_windows"],total_blocks,raw_terminal,
      packed_words,flush=True)
print("D13_J12_FULL_SHA",sha256(payload).hexdigest(),bh,wh,flush=True)
print("D13_J12_FULL_METRICS",json.dumps(metrics,sort_keys=True),flush=True)

