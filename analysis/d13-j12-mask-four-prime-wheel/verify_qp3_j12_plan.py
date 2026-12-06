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
signal.alarm(570)
role_cap=256*1024**2
resource.setrlimit(resource.RLIMIT_AS,(role_cap,role_cap))
ap=argparse.ArgumentParser()
ap.add_argument("benchmark")
ap.add_argument("legacy")
ap.add_argument("selector")
ap.add_argument("packed_worker")
ap.add_argument("shared_worker")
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

from itertools import product as cartesian
from collections import Counter
from bisect import bisect_left
from fractions import Fraction
from statistics import median

controls_set={(1,1),(1,17),(443713,1)}
control=actual_nonunit()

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

def independent(ordered,step):
    shapes=[]
    for m in (3,4):
        Q=prod(p for p,_ in ordered[:m])
        factors=[]
        for p,mask in ordered[:m]:
            factor=Q//p
            coef=factor*pow(factor,-1,p)
            factors.append([coef*(u*pow(step,-1,p)%p) for u in mask])
        v=sorted(sum(t)%Q for t in cartesian(*factors))
        assert len(v)==len(set(v))==prod(len(g) for p,g in ordered[:m])
        shapes.append((Q,pow(step,-1,Q),v))
    return shapes

def work_independent(h,clipped,hi,shapes):
    a,b,_=h["native"]
    counts={}
    for x in clipped:
        t=h["tags"][x%323]
        n=1+(hi-x)//ALIGNED
        weights=counts.setdefault(t,[0,0,0]);weights[0]+=n
        for j,(Q,di,v) in enumerate(shapes,1):
            r=(a+b*x)*di%Q
            cycles,rem=divmod(n,Q)
            upper=r+rem
            lo0=bisect_left(v,r)
            tail=(bisect_left(v,upper)-lo0 if upper<=Q else
                  len(v)-lo0+bisect_left(v,upper-Q))
            weights[j]+=cycles*len(v)+tail
    return {t:tuple(c) for t,c in counts.items()}

def pack(group,ordered):
    jobs=[]
    for h in group:
        n=h["native"][2];jobs.append((h,0,n-1,0,0))
        if tuple(h["key"]) in controls_set:
            width=min(CHUNK,n//16);assert 0<width<n
            jobs.append((h,0,width-1,1,3))
    step=group[0]["native"][1]*ALIGNED
    assert all(h["native"][1]*ALIGNED==step and h["gates"]==group[0]["gates"] for h in group)
    lines=[f"{step} {R1} {len(jobs)}"]
    lines.extend(f"{p} {len(mask)} "+" ".join(map(str,sorted(mask))) for p,mask in ordered)
    clipped=[]
    for h,lo,hi,go,repeats in jobs:
        a,b,_=h["native"]
        starts=clip_old(h["starts"],lo,hi,ALIGNED)
        assert starts==clip_new(h["starts"],lo,hi,ALIGNED)
        lines.append(f"{a} {b} {lo} {hi} {len(starts)} {go} {repeats}")
        lines.extend(f"{x} {h['tags'][x%323]}" for x in starts)
        clipped.append(starts)
    return step,jobs,clipped,"\n".join(lines)+"\n"

def parse(text):
    shape=None;jobs=[]
    for line in text.splitlines():
        row=line.split();tag=row[0]
        if tag=="W":
            assert shape is None;shape=tuple(map(int,row[1:]))
        elif tag=="J":
            i,e,n,m=map(int,row[1:]);assert i==len(jobs)
            jobs.append(dict(pref=e,w3=n,w4=m,masks={},points=[],runs=[]))
        elif tag=="M":
            t,e,n,m=map(int,row[1:]);assert t not in jobs[-1]["masks"]
            jobs[-1]["masks"][t]=(e,n,m)
        elif tag=="T":
            jobs[-1]["points"].append(tuple(map(int,row[1:])))
        elif tag=="R":
            mode,v,h,us=map(int,row[1:])
            jobs[-1]["runs"].append(dict(mode=mode,visited=v,hit=h,micros=us,atoms={}))
        elif tag=="A":
            t,k=int(row[1]),int(row[2]);jobs[-1]["runs"][-1]["atoms"][t]=(k,int(row[3],16))
        else:raise ValueError(tag)
    assert shape is not None
    return shape,jobs

def mask_hist(m):
    return [[k,v] for k,v in sorted(m.items()) if v]

headers=[prepare(row) for row in windows]
totals=[Counter() for _ in range(4)]
out=[];controls=[];observed=[]
for s in sorted({h["key"][0] for h in headers}):
    group=[h for h in headers if h["key"][0]==s]
    ordered=sorted(((p,group[0]["gates"][p]) for p in extra),
                   key=lambda q:(Fraction(len(q[1]),q[0]),q[0]))
    step,jobs,clipped,lines=pack(group,ordered)
    checks=independent(ordered,step)
    data=run([args.shared_worker],input=lines,text=True,capture_output=True,check=True)
    shape,result=parse(data.stdout)
    assert shape==tuple(v for Q,di,r0 in checks for v in (Q,len(r0)))
    assert len(result)==len(jobs)
    for (h,lo,hi,go,_),starts,w in zip(jobs,clipped,result):
        a,b,n=h["native"]
        q0,q3,q4=w["pref"],w["w3"],w["w4"]
        assert w["masks"]==work_independent(h,starts,hi,checks)
        assert q0==counts_in(starts,hi+1,ALIGNED)
        assert all(sum(v[j] for v in w["masks"].values())==q for j,q in enumerate((q0,q3,q4)))
        if not go:
            assert (lo,hi)==(0,n-1) and not w["runs"] and not w["points"] and q0==h["after_prefix"]
            out.append(dict(key=h["key"],native=h["native"],physical=h["physical"],
                        after_17_19=mask_hist(h["stage"]),wheel_order=[p for p,_ in ordered],
                        wheel_shape=list(shape),by_mask=[[t,*v] for t,v in sorted(w["masks"].items())],
                        packed_words=all_blocks(n,starts),metadata_totals=[q0,q3,q4]))
            totals[0].update(h["stage"])
            for i in range(3):totals[i+1].update({t:c[i] for t,c in w["masks"].items()})
        else:
            vals,tagged,atoms,outer=packed_worker(a,b,lo,hi,ALIGNED,starts,index_filters(a,b,h["gates"]),True)
            assert vals[0]==q0 and tagged==sorted(w["points"]) and vals[2]==len(tagged)
            assert all(h["tags"][x%323]==t for x,t in tagged)
            c,p,meet,join=eval_products([(a+b*x,t) for x,t in tagged],False)
            assert meet[0]==join[-1] and join[-1][0]==vals[3] and gcd(vals[3],R1)==1
            assert atoms=={i:(c[i],p[i]) for i in range(1,FULL) if c[i]}
            assert len(w["runs"])==9
            for i,k in enumerate(w["runs"]):
                assert k["mode"]==i%3 and k["hit"]==len(tagged) and k["atoms"]==atoms
                assert k["visited"]==(q3 if i%3==0 else q4)
            controls.append(dict(key=h["key"],index=[lo,hi],u=[a+b*lo,a+b*hi],
                after_7_11_13=q0,wheel3=q3,wheel4=q4,terminal=len(tagged),
                atoms=[[t,n0,format(p0,"x")] for t,(n0,p0) in sorted(atoms.items())],
                tagged_sha256=sha256(json.dumps(tagged,separators=(",",":")).encode()).hexdigest(),
                product=format(vals[3],"x"),gcd=1))
            observed.append(dict(key=h["key"],
                worker_micros=[median(k["micros"] for k in w["runs"] if k["mode"]==i) for i in range(3)],
                packed_scan_micros=vals[4],packed_outer_seconds=outer,packed_peak_kib=vals[5]))
            print("D13_J12_PREFIX",h["key"],q0,q3,q4,len(tagged),observed[-1]["worker_micros"],flush=True)
summary=[sum(c.values()) for c in totals]
assert summary==[6775112640595,1949283157326,19197819906,4901575099]
assert len(out)==74 and len(controls)==3
receipt=dict(scope="j=12 whole signed residue-mask metadata and three short prefixes only",
             F=F,phase=12,control=control,whole_rows=out,aggregate_masks=[mask_hist(c) for c in totals],
             aggregate=summary,prefixes=controls)
payload=(json.dumps(receipt,sort_keys=True,separators=(",",":"))+"\n").encode()
digest=sha256(payload).hexdigest()
assert digest=="1b81ef564b7d27998ca32710f973cd8ef5787eb5c9dad9c844ab151dacef07e2"
if args.expect:assert Path(args.expect).read_bytes()==payload
metrics=dict(wall_seconds=perf_counter()-begin,parent_peak_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
             any_child_peak_kib=resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss,samples=observed)
if args.receipt:
    with Path(args.receipt).open("xb") as f:f.write(payload)
if args.metrics:
    with Path(args.metrics).open("x") as f:json.dump(metrics,f,sort_keys=True)
print("D13_J12_TOTAL",summary,digest,flush=True)
print("D13_J12_METRICS",json.dumps(metrics,sort_keys=True),flush=True)

