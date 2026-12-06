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
ap.add_argument("band_products")
ap.add_argument("legacy")
ap.add_argument("selector")
ap.add_argument("--metrics")
ap.add_argument("--checkpoint")
ap.add_argument("--receipt")
ap.add_argument("--expect")
args=ap.parse_args()
parent=Path(args.band_products)
if parent.is_dir():
    qbytes=(parent/"D13_fixed_U_mixed_q_order_caps.zip").read_bytes()
    old_bytes=(parent/"qp3_cross_phase_receipt.json").read_bytes()
else:
    raw_tool=parent.read_bytes()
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

PHASE=14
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
assert sum(w["counts"][PHASE-1] for w in windows)==83643365915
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

def run_window(row,batched):
    s,ph=row["s"],row["phase"]
    E=F*s
    a,b,n,L,U=physical(row)
    gate=mod_masks(E)
    if batched:
        lower,atoms=compressed_projection(row,a,b,n,L,U)
        starts=reverse_starts(a,b,n,lower,gate)
        visited,hits=packed(a,b,n,starts,ALIGNED,gate)
    else:
        lower=scalar_projection(a,b,n,L,U,gate)
        atoms=None
        starts=forward_starts(a,b,n,lower,gate)
        visited,hits=stream(n,starts,ALIGNED,index_filters(a,b,gate))
    assert len(starts)==len(set(y%ALIGNED for y in starts))
    assert visited==sum(1+(n-1-y)//ALIGNED for y in starts)
    q17=sum(1+(n-1-y)//323 for y in lower.values())
    assert q17==row["counts"][PHASE-1]
    points=build_points(hits,a,b,atoms)
    counts,prods,meet,union=eval_products(points,batched)
    return (a,b,n,L,U,q17,lower,starts,visited,points,counts,prods,meet,union)

def rss(which):
    return int(resource.getrusage(which).ru_maxrss)

control=nonunit_control()
shared=perf_counter()-begin
print("D13_J14_PLAN",len(windows),sum(w["counts"][PHASE-1] for w in windows),role_cap,round(shared,6),flush=True)
pair_start=perf_counter()
results=[]
real=[]
old_eval=0.0
new_eval=0.0
peak_terminal=0
log=Path(args.checkpoint).open("x") if args.checkpoint else None
def checkpoint(row):
    if log is not None:
        log.write(json.dumps(row,sort_keys=True,separators=(",",":"))+"\n")
        log.flush()
checkpoint(dict(kind="plan",j=PHASE,predeclared=[[r["s"],r["phase"]] for r in windows],
                expected_after_17_19=83643365915,deadline_seconds=590,
                role_cap_bytes=role_cap))
for j,row in enumerate(windows,1):
    key=(row["s"],row["phase"])
    start_eval=perf_counter()
    baseline=run_window(row,False)
    old_eval+=perf_counter()-start_eval
    start_eval=perf_counter()
    actual=run_window(row,True)
    new_eval+=perf_counter()-start_eval
    assert actual==baseline
    del baseline
    a,b,n,L,U,q17,lower,starts,visited,points,counts,prods,meet,union=actual
    joined=union[-1][0]
    d=gcd(joined,R1)
    hit=[]
    if d>1:
        for u,t in points:
            h=gcd(u,d)
            assert h==gcd(u,R1)
            if h>1:
                if h==u:
                    e,left,right=exact(key[0],u)
                    hit.append([u,t,h,e,left,right])
                    if left and right:real.append([key,u,e])
                else:hit.append([u,t,h])
    # Compare both exact arrays first; serialize hashes only afterward.
    digest_points=hash_points(points)
    def htable(arr):
        return sha256(json.dumps([[format(v,"x"),n] for v,n in arr],
                                 separators=(",",":")).encode()).hexdigest()
    results.append(dict(key=list(key),native=[a,b,n],physical=[L,U],after_17_19=q17,
                        classes=len(lower),early_starts=len(starts),early_visits=visited,
                        terminal=len(points),labels=sum(t.bit_count() for u,t in points),
                        exact_masks=[[t,n] for t,n in enumerate(counts) if n],
                        terminal_sha256=digest_points,quotient_union=htable(union),
                        quotient_intersection=htable(meet),gcd=format(d,"x"),
                        inventory_intersections=hit))
    peak_terminal=max(peak_terminal,len(points))
    del actual,lower,starts,points,counts,prods,meet,union
    checkpoint(dict(kind="window",j=PHASE,verified=results[-1]))
    if j<3 or j%10==0 or j==74:
        print("D13_J14_PROGRESS",j,list(key),round(perf_counter()-pair_start,3),
              round(old_eval,3),round(new_eval,3),results[-1]["terminal"],flush=True)
    assert (rss(resource.RUSAGE_SELF)+rss(resource.RUSAGE_CHILDREN))*1024<=512*1024**2
if log is not None:log.close()
paired_windows_wall=perf_counter()-pair_start
paired_rss=[rss(resource.RUSAGE_SELF),rss(resource.RUSAGE_CHILDREN)]
assert len(results)==74
summary={key:sum(r[key] for r in results) for key in ("after_17_19","early_visits","terminal","labels")}
assert summary==dict(after_17_19=83643365915,early_visits=24065224187,terminal=1074339,labels=1094115)
assert peak_terminal==426654
assert all(r["gcd"]=="1" and not r["inventory_intersections"] for r in results)
assert not real
assert [r["key"] for r in results if r["after_17_19"]==0]==[
    [193,17],[577,1],[577,17],[6529,17],[55777,17]]
packet=dict(scope="complete low-s original fixed-U qp3 signed phase j=14",
            native_signs=len(results),control=control,summary=summary,verified_windows=results,
            actual_full_square_hits=real)
payload=(json.dumps(packet,sort_keys=True,separators=(",",":"))+"\n").encode()
digest=sha256(payload).hexdigest()
assert digest=="d797ad069b255fe056bfa351de11ce6c2f97086be867acd6c04bbdf0dcb25975"
if args.expect: assert Path(args.expect).read_bytes()==payload
if args.receipt:
    with Path(args.receipt).open("xb") as f0:f0.write(payload)
metrics=dict(wall_seconds=perf_counter()-begin,setup_seconds=shared,
             paired_window_seconds=paired_windows_wall,
             old_eval_seconds=old_eval,new_eval_seconds=new_eval,
             paired_peak_rss_kib=paired_rss,individual_as_bytes=role_cap,
             largest_window_terminal=peak_terminal,deadline_seconds=590)
if args.metrics:
    with Path(args.metrics).open("x") as f0:json.dump(metrics,f0,sort_keys=True)
print("D13_J14_COUNTS",len(results),summary,sum(r["gcd"]!="1" for r in results),len(real),flush=True)
print("D13_J14_METRICS",json.dumps(metrics,sort_keys=True),flush=True)
print("D13_J14_SHA",digest,flush=True)
