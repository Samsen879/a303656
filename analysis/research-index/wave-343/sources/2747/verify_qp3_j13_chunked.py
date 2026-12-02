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
signal.alarm(590)
role_cap=256*1024**2
resource.setrlimit(resource.RLIMIT_AS,(role_cap,role_cap))
ap=argparse.ArgumentParser()
ap.add_argument("previous")
ap.add_argument("legacy")
ap.add_argument("selector")
ap.add_argument("--metrics")
ap.add_argument("--checkpoint")
ap.add_argument("--segments")
ap.add_argument("--expect-segments")
ap.add_argument("--receipt")
ap.add_argument("--expect")
args=ap.parse_args()
parent=Path(args.previous)
if parent.is_dir():
    qbytes=(parent/"D13_fixed_U_mixed_q_order_caps.zip").read_bytes()
    old_bytes=(parent/"qp3_cross_phase_receipt.json").read_bytes()
else:
    raw_prev=Path(args.previous).read_bytes()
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

CHUNK=1<<35
EARLY_CAP=45_000_000_000
all_windows=windows
windows=[row for row in all_windows if row["s"]>1]
omitted=[[row["s"],row["phase"]] for row in all_windows if row["s"]==1]
assert omitted==[[1,1],[1,17]] and len(windows)==72
assert sum(w["counts"][PHASE-1] for w in windows)==155080606821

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

def hash_table(arr):
    return sha256(json.dumps([[format(v,"x"),n] for v,n in arr],
                             separators=(",",":")).encode()).hexdigest()

def merge(left,right):
    p,n=left
    q,k=right
    return (p*q%R1,n+k) if k else left

def neutral():
    return [(1,0)]*FULL

def rss(which):
    return int(resource.getrusage(which).ru_maxrss)

control=nonunit_control()
plans=[]
for row in windows:
    z=metadata(row)
    s,ph,*_=z
    plans.append(dict(key=[s,ph],native=list(z[3:6]),physical=list(z[6:8]),
                      q17=z[-2],early=z[-1],segments=sum(1 for _ in exact_chunks(z[5]))))
predeclared=[[p["key"],p["native"][2],p["segments"],p["early"]] for p in plans]
assert sum(p["early"] for p in plans)<=EARLY_CAP
shared=perf_counter()-begin
print("D13_J13_PLAN",len(plans),sum(p["segments"] for p in plans),
      sum(p["q17"] for p in plans),sum(p["early"] for p in plans),omitted,round(shared,6),flush=True)

out=Path(args.segments).open("x") if args.segments else None
exp=Path(args.expect_segments).open() if args.expect_segments else None
log=Path(args.checkpoint).open("x") if args.checkpoint else None
ledger_hash=sha256()
def canonical(row):
    return json.dumps(row,sort_keys=True,separators=(",",":"))+"\n"

def emit(row):
    line=canonical(row)
    ledger_hash.update(line.encode())
    if out is not None:
        out.write(line)
        out.flush()
    if exp is not None:
        assert exp.readline()==line

def checkpoint(row):
    if log is not None:
        log.write(canonical(row))
        log.flush()

emit(dict(kind="plan",j=PHASE,predeclared=predeclared,omitted=omitted,
          chunk_size=CHUNK,early_cap=EARLY_CAP,inventory=format(R1,"x")))
checkpoint(dict(kind="plan",j=PHASE,predeclared=predeclared,omitted=omitted))
results=[]
real=[]
peak_terminal=0
old_eval=0.0
new_eval=0.0
pair_start=perf_counter()
done_segments=0
for idx,(row,plan) in enumerate(zip(windows,plans),1):
    s,ph,E,a,b,n,L,U,gates,older,newer,atoms,p_old,p_new,q17,qpre=metadata(row)
    key=[s,ph]
    assert key==plan["key"] and q17==plan["q17"] and qpre==plan["early"]
    sum_17=0
    sum_early=0
    stable=neutral()
    meet_fold=neutral()
    union_fold=neutral()
    whole_hits=[]
    current=0
    count_seg=0
    prior_he=-1
    for lo0,hi0 in exact_chunks(n):
        assert lo0==current and hi0>=lo0
        current=hi0+1
        first,last=a+b*lo0,a+b*hi0
        assert EL<=E*first<=E*last<=EU and L<=first<=last<=U
        assert first>prior_he
        if prior_he>=0:assert first==prior_he+b
        prior_he=last

        start_eval=perf_counter()
        o0=clip_old(older.values(),lo0,hi0,323)
        x0=clip_old(p_old,lo0,hi0,ALIGNED)
        v0,h0=stream(hi0+1,x0,ALIGNED,index_filters(a,b,gates))
        pts0=build_points(h0,a,b,None)
        oldval=eval_products(pts0,False)
        old_eval+=perf_counter()-start_eval

        start_eval=perf_counter()
        o1=clip_new(newer.values(),lo0,hi0,323)
        x1=clip_new(p_new,lo0,hi0,ALIGNED)
        v1,h1=packed(a,b,hi0+1,x1,ALIGNED,gates)
        pts1=build_points(h1,a,b,atoms)
        newval=eval_products(pts1,True)
        new_eval+=perf_counter()-start_eval

        assert o0==o1 and x0==x1 and h0==h1 and pts0==pts1 and oldval==newval
        assert all(lo0<=x<=hi0 for x in h1) and v0==v1==counts_in(x1,hi0+1,ALIGNED)
        n17=counts_in(o1,hi0+1,323)
        sum_17+=n17
        sum_early+=v1
        counts,products,meet,union=newval
        total=union[-1][0]
        d=gcd(total,R1)
        local=[]
        if d>1:
            for u,t in pts1:
                e0=gcd(u,d)
                assert e0==gcd(u,R1)
                if e0>1:
                    if e0==u:
                        e,left,right=exact(s,u)
                        local.append([u,t,e0,e,left,right])
                        if left and right:real.append([key,u,e])
                    else:
                        local.append([u,t,e0])
        whole_hits.extend(local)
        mask_row=list(zip(products,counts))
        for t in range(FULL):
            stable[t]=merge(stable[t],mask_row[t])
            meet_fold[t]=merge(meet_fold[t],meet[t])
            union_fold[t]=merge(union_fold[t],union[t])
        mask_amount=sum(t.bit_count()*k for t,k in enumerate(counts))
        assert sum(counts)==len(pts1)
        emit(dict(kind="segment",key=key,index=[lo0,hi0],u=[first,last],
                  e=[E*first,E*last],after_17_19=n17,early_visits=v1,terminal=len(pts1),
                  labels=mask_amount,point_sha256=hash_points(pts1),
                  atom_products=[[t,k,format(products[t],"x")] for t,k in enumerate(counts) if k],
                  meet_sha256=hash_table(meet),union_sha256=hash_table(union),
                  gcd=format(d,"x"),actual=local))
        peak_terminal=max(peak_terminal,len(pts1))
        count_seg+=1
        done_segments+=1
        del oldval,newval,h0,h1,pts0,pts1,counts,products,meet,union,mask_row
    assert current==n and count_seg==plan["segments"]
    assert sum_17==q17 and sum_early==qpre
    p0=[v[0] for v in stable]
    c0=[v[1] for v in stable]
    m0,u0=query_full(p0,c0,R1)
    assert (m0,u0)==query_independent(p0,c0,R1)==(meet_fold,union_fold)
    assert m0[0]==u0[-1] and sum(c0)==u0[-1][1]
    g0=gcd(u0[-1][0],R1)
    assert bool(whole_hits)==(g0!=1)
    record=dict(key=key,native=[a,b,n],physical=[L,U],segments=count_seg,after_17_19=q17,
                early_visits=qpre,terminal=sum(c0),labels=sum(t.bit_count()*k for t,k in enumerate(c0)),
                masks=[[t,k] for t,k in enumerate(c0) if k],atom_sha256=hash_table(stable),
                meet_sha256=hash_table(m0),union_sha256=hash_table(u0),
                gcd=format(g0,"x"),inventory_intersections=whole_hits)
    results.append(record)
    emit(dict(kind="window",**record))
    checkpoint(dict(kind="window",j=PHASE,verified=record))
    if idx<4 or idx%10==0 or idx==len(plans):
        print("D13_J13_PROGRESS",idx,key,done_segments,round(perf_counter()-pair_start,3),
              round(old_eval,3),round(new_eval,3),record["terminal"],record["gcd"],flush=True)
    assert (rss(resource.RUSAGE_SELF)+rss(resource.RUSAGE_CHILDREN))*1024<=512*1024**2

if out is not None:out.close()
if exp is not None:
    assert not exp.read(1)
    exp.close()
if log is not None:log.close()
paired=perf_counter()-pair_start
assert len(results)==len(plans)==72
assert done_segments==sum(plan["segments"] for plan in plans)
assert [r["key"] for r in results]==[r["key"] for r in plans]
summary={k:sum(r[k] for r in results) for k in ("after_17_19","early_visits","terminal","labels")}
assert summary==dict(after_17_19=155080606821,early_visits=44618596205,
                     terminal=1991189,labels=2170694)
assert summary["early_visits"]==sum(z["early"] for z in plans)
assert not real and all(r["gcd"]=="1" and not r["inventory_intersections"] for r in results)
assert done_segments==122 and peak_terminal==153559
assert ledger_hash.hexdigest()=="a2785659e672ca188fa5cc245ff4e33e0fd976089993fe12511fa657734a37bb"
packet=dict(scope="predeclared complete low-s original fixed-U qp3 j=13 windows with s>1",
            omitted=omitted,native_signs=len(results),segments=done_segments,control=control,
            summary=summary,segment_ledger_sha256=ledger_hash.hexdigest(),
            largest_segment_terminal=peak_terminal,verified_windows=results,actual_full_square_hits=real)
payload=canonical(packet).encode()
digest=sha256(payload).hexdigest()
assert digest=="6f40ea8dc70a8441d4e5c5c3fa4070e9408965935c6fb8e3e09d0329804a60fe"
if args.expect: assert Path(args.expect).read_bytes()==payload
if args.receipt:
    with Path(args.receipt).open("xb") as f0:f0.write(payload)
metrics=dict(wall_seconds=perf_counter()-begin,setup_seconds=shared,paired_window_seconds=paired,
             old_eval_seconds=old_eval,new_eval_seconds=new_eval,
             paired_peak_rss_kib=[rss(resource.RUSAGE_SELF),rss(resource.RUSAGE_CHILDREN)],
             individual_as_bytes=role_cap,deadline_seconds=590)
if args.metrics:
    with Path(args.metrics).open("x") as f0:json.dump(metrics,f0,sort_keys=True)
print("D13_J13_COUNTS",len(results),done_segments,summary,
      sum(r["gcd"]!="1" for r in results),len(real),peak_terminal,flush=True)
print("D13_J13_METRICS",json.dumps(metrics,sort_keys=True),flush=True)
print("D13_J13_SHA",digest,ledger_hash.hexdigest(),flush=True)
