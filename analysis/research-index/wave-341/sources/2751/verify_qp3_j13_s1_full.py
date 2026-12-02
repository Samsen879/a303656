#!/usr/bin/env python3
"""Bounded exact audit of six-rule signed-band product algebra."""
from itertools import combinations_with_replacement
from pathlib import Path
from zipfile import ZipFile
from io import BytesIO
from hashlib import sha256
from collections import defaultdict
import sys,json,argparse,resource,signal
from time import perf_counter
begin=perf_counter()
signal.alarm(710)
role_cap=256*1024**2
resource.setrlimit(resource.RLIMIT_AS,(role_cap,role_cap))
ap=argparse.ArgumentParser()
ap.add_argument("benchmark")
ap.add_argument("legacy")
ap.add_argument("selector")
ap.add_argument("packed_worker")
ap.add_argument("wheel_worker")
ap.add_argument("out_dir")
ap.add_argument("--metrics")
ap.add_argument("--receipt")
ap.add_argument("--expect")
args=ap.parse_args()
parent=Path(args.benchmark)
if parent.is_dir():
    qbytes=(parent/"D13_fixed_U_mixed_q_order_caps.zip").read_bytes()
    old_bytes=(parent/"qp3_cross_phase_receipt.json").read_bytes()
    benchmark_bytes=Path(__file__).with_name("s1_block_receipt.json").read_bytes()
    assert sha256(benchmark_bytes).hexdigest()=="5d4e57c8632981b3c35374c2c0c486223bb8e591c5a9db64862063396df0554e"
    benchmark=json.loads(benchmark_bytes)
else:
    raw_benchmark=Path(args.benchmark).read_bytes()
    assert sha256(raw_benchmark).hexdigest()=="81cf78984cedfea870c825739ecc835ad3cb4627dc54ab842d73f7a30489bdd1"
    with ZipFile(BytesIO(raw_benchmark)) as z:
        raw_subset=z.read("D13_fixed_U_qp3_j13_chunked_subset.zip")
        benchmark_bytes=z.read("s1_block_receipt.json")
    assert sha256(benchmark_bytes).hexdigest()=="5d4e57c8632981b3c35374c2c0c486223bb8e591c5a9db64862063396df0554e"
    benchmark=json.loads(benchmark_bytes)
    assert sha256(raw_subset).hexdigest()=="b173cb6864a4100400f523259490b5138a6f43edf9ff4f415cb24a60f76c8e25"
    with ZipFile(BytesIO(raw_subset)) as z:
        raw_prev=z.read("D13_fixed_U_qp3_j14_complete_paired.zip")
        assert sha256(z.read("verify_qp3_j13_chunked.py")).hexdigest()=="7ebbfc0874527d90e62e7fef1f8a8d81878059b0366d8cc6e1e1bb9da8774d42"
    assert sha256(raw_prev).hexdigest()=="180f9757388d095a3dd4a81b98a4a9505b75bf7404684bdaf6df7ff6bfc61665"
    with ZipFile(BytesIO(raw_prev)) as z:
        raw_tool=z.read("D13_fixed_U_qp3_six_rule_band_products.zip")
        assert sha256(z.read("verify_qp3_j14_full.py")).hexdigest()=="3b75cf18e3f7c8448b2609db794f90ea5aeaef0ef739823eab76d873e7549f2d"
    assert sha256(raw_tool).hexdigest()=="c90b90cf82cdb75413c82c76a30fd34ce779381dc745257f2174ba7b759cae59"
    with ZipFile(BytesIO(raw_tool)) as z:
        raw_parent=z.read("D13_fixed_U_qp3_cross_phase_compression.zip")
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

def packed(a,b,length,starts,step,masks):
    width=2048
    periods=[]
    for p in sorted(extra,key=lambda p:(len(masks[p])/p,p)):
        A0,B0=a%p,b%p
        words=[]
        offsets=[B0*step*t%p for t in range(p)]
        for z in range(p):
            w=sum(1<<t for t,delta in enumerate(offsets)
                  if (A0+B0*z+delta)%p in masks[p])
            span=p
            while span<width:
                w|=w<<span
                span*=2
            words.append(w)
        periods.append((p,words))

    hits=[]
    visits=0
    for start in starts:
        for x in range(start,length,step*width):
            terms=min(width,1+(length-1-x)//step)
            visits+=terms
            remaining=(1<<terms)-1
            for p,words in periods:
                remaining &= words[x%p]
                if not remaining:
                    break
            while remaining:
                bit=remaining & -remaining
                hits.append(x+step*(bit.bit_length()-1))
                remaining-=bit
    return visits,sorted(hits)

def stream(length,starts,step,tests):
    assert 0<length<2**64 and 0<step<2**64
    src=[f"{length} {step} {len(starts)} {len(tests)}"," ".join(map(str,starts))]
    src.extend(f"{p} {len(mask)} "+" ".join(map(str,sorted(mask))) for p,mask in tests)
    cmd=run([args.selector],input="\n".join(src)+"\n",text=True,capture_output=True,check=True)
    lines=cmd.stdout.splitlines()
    visits,n=map(int,lines[0].split())
    hits=list(map(int,lines[1:]))
    assert len(hits)==n and hits==sorted(set(hits))
    return visits,hits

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

PHASE=13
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
assert sum(w["counts"][PHASE-1] for w in windows)==752790293406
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

def build_points(hits,a,b,atoms):
    out=[]
    for x in hits:
        u=a+b*x
        literal=sum(1<<i for i,(_,M,L) in enumerate(rules) if u>=L and u%M==1)
        assert literal and any(u>=L and u%M==1 for _,M,L in original)
        if atoms is not None:
            labels=[mask for lo0,hi0,mask in atoms.get(x%323,()) if lo0<=x<=hi0]
            assert labels==[literal]
            literal=labels[0]
        out.append((u,literal))
    return out

def hash_points(points):
    # Match canonical JSON for the exact list of integer tuples, but
    # never allocate a second string proportional to the whole window.
    h=sha256(b"[")
    pending=[]
    for idx,(u,t) in enumerate(points):
        pending.append(("," if idx else "")+f"[{u},{t}]")
        if len(pending)==4096:
            h.update("".join(pending).encode())
            pending.clear()
    if pending:
        h.update("".join(pending).encode())
    h.update(b"]")
    return h.hexdigest()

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

CHUNK=1<<34
EARLY_CAP=1<<29
REPEAT=3
all_windows=windows
windows=[row for row in all_windows if row["s"]==1]
assert [(row["s"],row["phase"]) for row in windows]==[(1,1),(1,17)]
assert sum(w["counts"][PHASE-1] for w in windows)==597709686585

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

def exact_chunks(n):
    for lo0 in range(0,n,CHUNK):
        yield lo0,min(n-1,lo0+CHUNK-1)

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

from statistics import median

def packed_worker(a,b,lo0,hi0,step,starts,tests,paint,modulus=R1):
    assert 0<=lo0<=hi0 and hi0-lo0+1<=CHUNK
    assert counts_in(starts,hi0+1,step)<=EARLY_CAP
    src=[f"{lo0} {hi0} {step} {len(starts)} {len(tests)} {len(rules) if paint else 0}",
         f"{a} {b} {modulus}"," ".join(map(str,starts))]
    src.extend(f"{p} {len(mask)} "+" ".join(map(str,sorted(mask))) for p,mask in tests)
    if paint:
        src.extend(f"{M} {floor}" for _,M,floor in rules)
    now=perf_counter()
    run0=run([args.packed_worker],input="\n".join(src)+"\n",text=True,capture_output=True,check=True)
    outer=perf_counter()-now
    tagged=[]
    atoms={}
    info=None
    for line in run0.stdout.splitlines():
        row=line.split()
        if row[0]=="P":
            assert paint and len(row)==3
            tagged.append((int(row[1]),int(row[2])))
        elif row[0]=="A":
            assert paint and len(row)==4
            mask,n=int(row[1]),int(row[2])
            assert mask not in atoms and n>0
            atoms[mask]=(n,int(row[3],16))
        else:
            assert row[0]=="R" and len(row)==7 and info is None
            v,w,c=map(int,row[1:4])
            info=(v,w,c,int(row[4],16),int(row[5]),int(row[6]))
    assert info is not None
    assert info[0]==counts_in(starts,hi0+1,step)
    assert info[1]==sum(1+((hi0-x)//step)//256 for x in starts)
    assert 0<=info[3]<modulus
    assert paint or not (tagged or atoms)
    return info,sorted(tagged),atoms,outer

def actual_nonunit():
    e,b,p=nonunit_control()
    u=e//q
    m=R//q
    info,_,_,_=packed_worker(u-b,b,0,2,1,[0],[],False,m)
    assert info[:3]==(3,1,3)
    assert info[3]==modular_product((u-b,u,u+b),m)
    assert gcd(u,m)==p
    return [e,b,p]

def all_blocks(n,starts):
    return sum(1+((n-1-x)//ALIGNED)//256 for x in starts)

def planned_cross(row):
    s,ph,E,a,b,n,L,U,gates,older,newer,atoms,p_old,p_new,q17,qpre=metadata(row)
    assert s==1 and E==F and n>=CHUNK
    lo0,hi0=(0,CHUNK-1) if ph==1 else (n-CHUNK,n-1)
    u_lo,u_hi=a+b*lo0,a+b*hi0
    assert n>0 and 0<=lo0<=hi0<n and EL<=E*u_lo<=E*u_hi<=EU
    assert a-b<L<=a<=a+b*(n-1)<=U<a+b*n
    assert max(floor for _,M,floor in rules)<L
    assert all((323*b)%M==0 for _,M,_ in rules)
    assert len(newer)==8 and len(atoms)==8 and len(p_new)==2304
    for r,first in newer.items():
        u=a+b*first
        mask=sum(1<<i for i,(_,M,floor) in enumerate(rules) if u>=floor and u%M==1)
        assert mask==32 and atoms[r]==[(first,first+323*((n-1-first)//323),32)]
    starts=clip_new(p_new,lo0,hi0,ALIGNED)
    assert starts==clip_old(p_old,lo0,hi0,ALIGNED)
    v=counts_in(starts,hi0+1,ALIGNED)
    w=sum(1+((hi0-x)//ALIGNED)//256 for x in starts)
    assert 0<v<=EARLY_CAP and 0<w<=v
    return dict(phase=ph,native=[a,b,n],physical=[L,U],
                full_17_19=q17,full_visits=qpre,full_256_words=all_blocks(n,p_new),
                full_clips=ceil(n,CHUNK),full_starts=p_new,
                onset=[[k,v] for k,v in sorted(newer.items())],
                index=[lo0,hi0],u=[u_lo,u_hi],e=[E*u_lo,E*u_hi],
                starts=starts,block_visits=v,block_256_words=w),atoms,gates

from fractions import Fraction

def wheel_gates(gates):
    return sorted(((p,gates[p]) for p in extra),key=lambda v:(Fraction(len(v[1]),v[0]),v[0]))

def wheel_worker(a,b,lo0,hi0,step,starts,gates,paint):
    src=[f"{lo0} {hi0} {step} {len(starts)} {len(gates)} {int(paint)}",
         f"{a} {b} {R1}"," ".join(map(str,starts))]
    src.extend(f"{p} {len(mask)} "+" ".join(map(str,sorted(mask))) for p,mask in gates)
    proc=run([args.wheel_worker],input="\n".join(src)+"\n",text=True,capture_output=True,check=True)
    points=[]
    summary=None
    for line in proc.stdout.splitlines():
        row=line.split()
        if row[0]=="T":
            assert paint and len(row)==2
            points.append(int(row[1]))
        else:
            assert row[0]=="R" and len(row)==9 and summary is None
            v,w,c=map(int,row[1:4])
            summary=(v,w,c,int(row[4],16),*map(int,row[5:]))
    assert summary is not None
    assert summary[0]==counts_in(starts,hi0+1,step)
    assert summary[6]==prod(p for p,_ in gates[:3])
    assert summary[7]==prod(len(mask) for _,mask in gates[:3])
    assert 0<=summary[2]<=summary[1]<=summary[0] and 0<=summary[3]<R1
    assert (paint and len(points)==summary[2] and len(set(points))==len(points)) or (
           not paint and not points)
    return summary,sorted(points)

def timed(action,*args0):
    t0=perf_counter()
    answer=action(*args0)
    return answer,perf_counter()-t0

def hhex(x):
    return format(x,"x")

def canon(value):
    return (json.dumps(value,sort_keys=True,separators=(",",":"))+"\n").encode()

class Ledger:
    def __init__(self,path):
        self.out=path.open("xb")
        self.hash=sha256()
    def emit(self,row):
        data=canon(row)
        self.out.write(data)
        self.out.flush()
        self.hash.update(data)
    def close(self):
        self.out.close()
        return self.hash.hexdigest()

control=actual_nonunit()
plans=[planned_cross(row) for row in windows]
assert sum(z[0]["full_17_19"] for z in plans)==597709686585
assert all(p["full_visits"]==85984210657 and p["full_clips"]==703 for p,_,_ in plans)
assert control==benchmark["actual_nonunit_control"]
controls=[]
for (plan,atoms,gates),expected in zip(plans,benchmark["windows"]):
    phase=plan["phase"]
    a,b,n=plan["native"]
    lo0,hi0=plan["index"]
    starts=plan["starts"]
    for key in ("phase","native","physical","full_17_19","full_visits","full_clips",
                "full_starts","onset","index","u","e","starts","block_visits","block_256_words"):
        assert plan[key]==expected[key]
    t=index_filters(a,b,gates)
    v0,indices=stream(hi0+1,starts,ALIGNED,t)
    value,tagged,products,_=packed_worker(a,b,lo0,hi0,ALIGNED,starts,t,True)
    wheel,w_indices=wheel_worker(a,b,lo0,hi0,ALIGNED,starts,wheel_gates(gates),True)
    literal=build_points(indices,a,b,None)
    assert literal==build_points(indices,a,b,atoms) and w_indices==indices
    assert tagged==[(x,mask) for x,(_,mask) in zip(indices,literal)]
    assert value[0]==wheel[0]==v0 and value[2:4]==wheel[2:4]
    counts,prods,meet,join=eval_products(literal,False)
    assert counts[32]==len(indices)==value[2]==expected["selected"] and sum(counts)==counts[32]
    assert join[-1][0]==value[3]==int(expected["product"],16)
    assert products=={32:(counts[32],prods[32])}
    assert sha256(json.dumps(tagged,separators=(",",":")).encode()).hexdigest()==expected["points_sha256"]
    controls.append([phase,[lo0,hi0],v0,len(indices),expected["points_sha256"]])
print("D13_S1_FULL_CONTROLS",controls,flush=True)

out=Path(args.out_dir)
out.mkdir()
packed_file=Ledger(out/"packed_exact.jsonl")
wheel_file=Ledger(out/"wheel_exact.jsonl")
pairs=Ledger(out/"paired_checkpoints.jsonl")
predeclared=[{k:p[k] for k in ("phase","native","physical","full_17_19","full_visits","full_clips","onset","full_starts")}
             for p,_,_ in plans]
for ledger,path in ((packed_file,"packed"),(wheel_file,"wheel"),(pairs,"paired")):
    ledger.emit(dict(kind="plan",path=path,j=13,s=1,width=CHUNK,windows=predeclared,
                     R1=hhex(R1),controls=controls,
                     source_sha256="81cf78984cedfea870c825739ecc835ad3cb4627dc54ab842d73f7a30489bdd1"))
setup=perf_counter()-begin
old_seconds=new_seconds=0.0
packed_peak=wheel_peak=0
all_results=[]
full_hits=[]
for (plan,_,gates),row in zip(plans,windows):
    phase=plan["phase"]
    s,ph,E,a,b,n,L,U,_,older,newer,atoms,p_old,p_new,q17,qpre=metadata(row)
    assert (s,ph,E)==(1,phase,F)
    assert p_old==p_new==plan["full_starts"]
    wk=wheel_gates(gates)
    ik=index_filters(a,b,gates)
    p_acc=w_acc=1
    c_acc=0
    visit_acc=0
    wheel_visit_acc=0
    blocks_acc=0
    current=0
    nonunit=[]
    for block,lo0 in enumerate(range(0,n,CHUNK),1):
        hi0=min(n-1,lo0+CHUNK-1)
        assert lo0==current
        current=hi0+1
        uit=[a+b*lo0,a+b*hi0]
        eit=[E*u for u in uit]
        assert L<=uit[0]<=uit[1]<=U and EL<=eit[0]<=eit[1]<=EU
        # Independent old and new clipping on their full start lists.
        sa=clip_new(p_new,lo0,hi0,ALIGNED)
        sb=clip_old(p_old,lo0,hi0,ALIGNED)
        assert sa==sb
        vals_a,empty0,empty1,ta=packed_worker(a,b,lo0,hi0,ALIGNED,sa,ik,False)
        assert not (empty0 or empty1)
        new_seconds+=ta
        packed_peak=max(packed_peak,vals_a[5])
        rec=dict(kind="block",key=[1,phase],block=block,index=[lo0,hi0],u=uit,e=eit)
        packed_file.emit(dict(rec,visited=vals_a[0],words=vals_a[1],count=vals_a[2],product=hhex(vals_a[3])))
        ((vals_b,empty2),tb)=timed(wheel_worker,a,b,lo0,hi0,ALIGNED,sb,wk,False)
        old_seconds+=tb
        wheel_peak=max(wheel_peak,vals_b[5])
        assert not empty2
        wheel_file.emit(dict(rec,visited=vals_b[0],wheel_visits=vals_b[1],count=vals_b[2],
                             product=hhex(vals_b[3]),wheel=[vals_b[6],vals_b[7]]))
        assert (vals_a[0],vals_a[2],vals_a[3])==(vals_b[0],vals_b[2],vals_b[3])
        v,c,z=vals_a[0],vals_a[2],vals_a[3]
        d=gcd(z,R1)
        actual=[]
        if d!=1:
            aud,tagged,_,_=packed_worker(a,b,lo0,hi0,ALIGNED,sa,ik,True)
            z2,addresses=wheel_worker(a,b,lo0,hi0,ALIGNED,sb,wk,True)
            assert aud[:4]==vals_a[:4] and z2[:4]==vals_b[:4]
            assert [(x,32) for x in addresses]==tagged
            for x in addresses:
                u=a+b*x
                r=gcd(u,d)
                assert r==gcd(u,R1)
                if r==1:continue
                if r==u:
                    e,left,right=exact(1,u)
                    actual.append([u,r,e,left,right])
                    if left and right:full_hits.append([phase,x,u,e])
                else:actual.append([u,r])
            assert actual
            nonunit.extend(actual)
        pairs.emit(dict(rec,visited=v,count=c,product=hhex(z),gcd=hhex(d),actual=actual))
        p_acc=p_acc*vals_a[3]%R1
        w_acc=w_acc*vals_b[3]%R1
        c_acc+=c
        visit_acc+=v
        wheel_visit_acc+=vals_b[1]
        blocks_acc+=vals_a[1]
        if block==1 or block%100==0 or block==703:
            print("D13_S1_FULL_PROGRESS",phase,block,current,c_acc,round(perf_counter()-begin,3),flush=True)
        assert (resource.getrusage(resource.RUSAGE_SELF).ru_maxrss+
                resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss)*1024<=512*1024**2
    assert current==n and block==plan["full_clips"] and visit_acc==qpre
    assert blocks_acc==336589056 and p_acc==w_acc
    t=dict(kind="window",key=[1,phase],native=[a,b,n],physical=[L,U],blocks=block,
           visited=visit_acc,count=c_acc,product=hhex(p_acc),gcd=hhex(gcd(p_acc,R1)),
           actual=nonunit)
    assert bool(nonunit)==(t["gcd"]!="1")
    packed_file.emit(dict(t,words=blocks_acc))
    wheel_file.emit(dict(t,wheel_visits=wheel_visit_acc))
    pairs.emit(t)
    all_results.append(t)
    print("D13_S1_FULL_WINDOW",phase,block,visit_acc,blocks_acc,wheel_visit_acc,c_acc,t["gcd"],flush=True)

hashes={"packed_exact.jsonl":packed_file.close(),"wheel_exact.jsonl":wheel_file.close(),
        "paired_checkpoints.jsonl":pairs.close()}
assert len(all_results)==2 and not full_hits
assert [(r["count"],r["gcd"]) for r in all_results]==[(3837367,"1"),(3838845,"1")]
receipt=dict(scope="both complete original low-s D13 qp3 j=13 s=1 signed windows",
             j=13,s=1,width=CHUNK,original_boundary_control=control,
             benchmark_controls=controls,ledger_sha256=hashes,
             windows=all_results,actual_full_square_hits=full_hits)
payload=canon(receipt)
assert sha256(payload).hexdigest()=="4943f9d610f0f86871d97812352375494df80f9bcb7371a3c7e8d2f9e7e38288"
if args.expect:assert Path(args.expect).read_bytes()==payload
with (out/"full_receipt.json").open("xb") as f:f.write(payload)
if args.receipt:
    with Path(args.receipt).open("xb") as f:f.write(payload)
metrics=dict(wall_seconds=perf_counter()-begin,setup_seconds=setup,
             packed_seconds=new_seconds,wheel_seconds=old_seconds,
             parent_peak_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
             any_child_peak_kib=resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss,
             packed_worker_peak_kib=packed_peak,wheel_worker_peak_kib=wheel_peak)
if args.metrics:
    with Path(args.metrics).open("x") as f:json.dump(metrics,f,sort_keys=True)
print("D13_S1_FULL_METRICS",json.dumps(metrics,sort_keys=True),flush=True)
print("D13_S1_FULL_SHA",sha256(payload).hexdigest(),json.dumps(hashes,sort_keys=True),flush=True)
