#!/usr/bin/env python3
"""Close the genuine fixed-U qp3 subgroup f[20]|s by opposite CRT."""
from pathlib import Path
from zipfile import ZipFile
from io import BytesIO
from hashlib import sha256
import sys,json,argparse
from concurrent.futures import as_completed
from bisect import bisect_left
from time import perf_counter
ap=argparse.ArgumentParser()
ap.add_argument("caps")
ap.add_argument("legacy")
ap.add_argument("dual")
ap.add_argument("--jobs",type=int,default=5)
ap.add_argument("--receipt")
ap.add_argument("--expect")
args=ap.parse_args()
assert 1<=args.jobs<=8
qbytes=Path(sys.argv[1]).read_bytes()
assert sha256(qbytes).hexdigest()=="0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957"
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
stock=f[20]
assert stock==56227703611393 and (stock,1) in known and v["P"]%stock==0
control=6065816916062199861209125813070686788456503315399162885777
assert control%stock==42965625074454
assert 0<g*N-13*H*EU**2
assert (g*N-13*H*EL**2)**2<sigma*EL**2
assert stock>=lo_s and F*stock*B**2>EU and F*stock*p2>EU
R1=R//(q*p2*p3)
assert R1*q*p2*p3==R and gcd(R1,v["P"]*q*p2*p3)==1
mods={i:v["red"][i]//gcd(v["red"][i],q*p2*p3) for i in orders}
assert prod(mods.values())==R1

def parts(U):
    out=[1]
    for p,k in known:
        if p==stock: continue
        out=sorted(x*p**j for x in out for j in range(k+1) if x*p**j<=U)
    assert len(set(out))==len(out) and all(v["P"]%(stock*d)==0 for d in out)
    return out

pure_lo,pure_hi=ceil(EL,F*stock),EU//(F*stock)
pure=[d for d in parts(pure_hi) if d>=pure_lo]
for d in pure:
    e=F*stock*d
    k,rem=divmod(N,e)
    assert not rem and EL<=e<=EU and lo<=k<=hi and gcd(e,R)==F
    T=g*k-13*H*e
    L2=sigma-T*T
    M2=L2+52*A
    isq=lambda t:t>=0 and isqrt(t)**2==t
    assert 0<T and 0<L2<M2
    print("QP3_PURE_EXACT",d,e,isq(L2),isq(M2),flush=True)
    assert not isq(L2) and not isq(M2)
print("QP3_PURE",pure_lo,pure_hi,len(pure),flush=True)

opts=parts(hi_s//stock)
assert opts==[1,17,97,193,289,577,769,1649,3281,6529]
def intersect(a,b,u,m,L,U):
    h=gcd(b,m)
    if (u-a)%h:return None
    nmod=m//h
    start=a+b*((u-a)//h*pow(b//h,-1,nmod)%nmod)
    step=b*nmod
    start+=step*ceil(L-start,step)
    count=(U-start)//step+1
    return (start,step,count) if count>0 else None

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

def split_count(left,right,n,p,q):
    inv=pow(p,-1,q)
    shaped=sorted(inv*t%q for t in right)
    tested=0
    for r in left:
        if r>=n:continue
        cycles,rem=divmod((n-1-r)//p+1,q)
        off=inv*r%q
        tested+=cycles*len(right)
        tested+=bisect_left(shaped,min(q,off+rem))-bisect_left(shaped,off)
        if off+rem>q: tested+=bisect_left(shaped,off+rem-q)
    return tested

jobs=[]
raw_total=0
zero_lanes=[]
rows=[]
for d0 in opts:
    S=stock*d0
    E=F*S
    L,U=max(B,ceil(EL,E)),EU//E
    assert L<=U and U<B*B
    allowed={p:read(E,p) for p in squares if p!=17}
    allowed[17]=frozenset(u for u in range(1,17) if all(z in squares[17] for z in gate17(E,u)))
    assert (1 in allowed[17],1 in allowed[19])==symbols(E)
    lanes0=0
    row_count=0
    for i,M in orders.items():
        if M%17==0 and 1 not in allowed[17]:continue
        if M%19==0 and 1 not in allowed[19]:continue
        for j in range(1,20):
            for side,a,b,n0 in limbs(j,E):
                if not n0:continue
                line=intersect(a,b,1,M,max(L,a),min(U,a+b*(n0-1)))
                assert line==intersect(a,b,1,M,L,U)
                if not line:continue
                a,b,n=line
                e0,e1=E*a,E*(a+b*(n-1))
                assert EL<=e0<=e1<=EU and lo*e1<=N<=hi*e0
                assert 0<a<=a+b*(n-1)<2**64 and B<=a
                label=(d0,i,j,side)
                rows.append((*label,a,b,n))
                raw_total+=n
                row_count+=n
                lanes0+=1
                if not allowed[17] or not allowed[19]:
                    zero_lanes.append(label)
                    continue
                complexity=lambda p,q,w:w*(1+ceil(n,p*q))
                if complexity(11,41,80)<=complexity(451,47*61,11520):
                    pp,qq,left,right=11,41,(11,),(41,)
                else:
                    pp,qq,left,right=451,47*61,(11,41),(47,61)
                assert gcd(b,pp*qq)==1
                am=tuple(r for r in range(pp) if all((a+b*r)%p in allowed[p] for p in left))
                bm=tuple(r for r in range(qq) if all((a+b*r)%p in allowed[p] for p in right))
                assert len(am)*len(bm)==(80 if pp==11 else 11520)
                filters={}
                for p in (17,19,23,31,37,47,61,79,89):
                    if p in (*left,*right):continue
                    if b%p: filters[p]=allowed[p]
                    else: assert a%p in allowed[p]
                visits=split_count(am,bm,n,pp,qq)
                jobs.append((label,E,a,b,n,pp,qq,am,bm,filters,visits))
    print("QP3_ROW_COUNTS",d0,lanes0,row_count,flush=True)
assert len(rows)==83 and raw_total==474722401
assert len({r[:4] for r in rows})==len(rows)
assert len(jobs)+len(zero_lanes)==len(rows)
print("QP3_PLAN",len(rows),raw_total,len(jobs),len(zero_lanes),
      sum(job[-1] for job in jobs),flush=True)

def hd(z):
    return sha256(format(z,"x").encode()).hexdigest()

def worker(mod,a,b,n,p,q,A0,B0,filters,other=False):
    lines=[f"{mod} {a} {b} {n} {p} {q} {len(A0)} {len(B0)} {len(filters)} 0 0",
           " ".join(map(str,A0))," ".join(map(str,B0))]
    for r,set0 in filters.items():
        vv=sorted((u-a)*pow(b,-1,r)%r if other else u for u in set0)
        lines.append(f"{r} {len(vv)} "+" ".join(map(str,vv)))
    cmd=[args.dual]+(["--transpose"] if other else [])
    proc=run(cmd,input="\n".join(lines)+"\n",text=True,capture_output=True,check=True)
    out=proc.stdout.splitlines()
    tag,vis,screen,c,ck,g0,v0,reds=out[-1].split()
    assert tag=="END" and screen==c
    z=int(v0,16)
    hits=tuple(tuple(map(int,line.split()[1:])) for line in out[:-1])
    assert gcd(z,mod)==int(g0) and 0<=z<mod and bool(hits)==(int(g0)!=1)
    return (int(vis),int(c),int(ck),z,hits),int(reds)

def direct_controls():
    n,p,q,a,b=867,12,5,5,1
    LA=(0,1,4,7,11)
    RB=(0,1,3)
    filters={7:{0,1,3,6}}
    mod=1515
    z=1
    hits=[]
    pre=[x for x in range(n) if x%p in LA and x%q in RB]
    kept=[x for x in pre if (a+b*x)%7 in filters[7]]
    for x in kept:
        ell=a+b*x
        z=z*ell%mod
        if gcd(ell,mod)!=1: hits.append((x,gcd(ell,mod)))
    target=(len(pre),len(kept),sum(kept),z,tuple(hits))
    assert hits
    assert len(pre)==split_count(LA,RB,n,p,q)
    for rev in (False,True):
        got,_=worker(mod,a,b,n,p,q,LA,RB,filters,rev)
        assert got==target
    print("QP3_DIRECT",len(pre),len(kept),gcd(z,mod),len(hits),flush=True)
direct_controls()

def compare(job):
    label,E,a,b,n,pp,qq,lm,rm,filters,vis=job
    d0,i,j,side=label
    mod=mods[i]
    forward,c=worker(mod,a,b,n,pp,qq,lm,rm,filters)
    backward,r=worker(mod,a,b,n,pp,qq,lm,rm,filters,True)
    assert forward==backward and forward[0]==vis
    v,n1,ck,z,hits=forward
    assert r==n1 and c==(n1+8191)//8192
    proper=[]
    for x,h in hits:
        ell=a+b*x
        assert 0<=x<n and gcd(ell,mod)==h
        if h!=ell:
            proper.append((x,h))
            continue
        assert B<=ell<B*B and mod%ell==0
        e=E*ell
        k,rem=divmod(N,e)
        assert not rem and EL<=e<=EU and lo<=k<=hi and gcd(e,R)==F*ell
        assert k%f[25]==0
        T=g*k-13*H*e
        L2=sigma-T*T
        M2=L2+52*A
        isq=lambda z:z>=0 and isqrt(z)**2==z
        print("QP3_TRUE_FACTOR",label,ell,e,T>0,isq(L2),isq(M2),flush=True)
        assert not(T>0 and isq(L2) and isq(M2))
    return forward,c,proper

dt=perf_counter()
results={}
with ThreadPoolExecutor(max_workers=args.jobs) as pool:
    pending={pool.submit(compare,job):job for job in jobs}
    for future in as_completed(pending):
        job=pending[future]
        data,chunks,proper=future.result()
        label=job[0]
        results[label]=(data,chunks,proper)
        v,n1,ck,z,hits=data
        print("QP3_WINDOW",label,v,n1,ck,gcd(z,mods[label[1]]),hd(z),len(hits),flush=True)
assert set(results)=={job[0] for job in jobs}
summary={i:[0,0,1] for i in orders}
receipt=[]
for label,E,a,b,n,pp,qq,lm,rm,filters,vis in jobs:
    (v,n1,ck,z,hits),chunks,proper=results[label]
    i=label[1]
    assert not hits and not proper and gcd(z,mods[i])==1
    data=summary[i]
    data[0]+=v
    data[1]+=n1
    data[2]=data[2]*z%mods[i]
    receipt.append(dict(label=list(label),start=a,step=b,length=n,periods=[pp,qq],
                        visited=v,terms=n1,checksum=ck,residue=format(z,"x"),
                        digest=hd(z),gcd=1,chunks=chunks,dual_exact=True))
for i,(v,n1,z) in summary.items():
    assert gcd(z,mods[i])==1
    print("QP3_BLOCK",i,v,n1,hd(z),flush=True)
print("QP3_RESULT",len(rows),raw_total,sum(d[0] for d in summary.values()),
      sum(d[1] for d in summary.values()),round(perf_counter()-dt,4),flush=True)
payload=dict(scope="qp3_f20",known_prime=stock,rows=[list(x) for x in rows],
                 pure=pure,zero_lanes=[list(x) for x in zero_lanes],
                 moduli={str(i):format(m,"x") for i,m in mods.items()},
                 jobs=receipt,summary={str(i):dict(visited=v,terms=n1,residue=format(z,"x"))
                         for i,(v,n1,z) in summary.items()})
encoded=(json.dumps(payload,separators=(",",":"),sort_keys=True)+"\n").encode()
digest=sha256(encoded).hexdigest()
assert digest=="1108a763e0ada3aa6157075762f404dc6bee9f275aaee55adb81363a66377df8"
if args.expect:
    assert Path(args.expect).read_bytes()==encoded
if args.receipt:
    with Path(args.receipt).open("xb") as file:
        file.write(encoded)
print("QP3_RECEIPT",digest,flush=True)
print("QP3_CLOSED_F20",stock,len(pure),len(rows),raw_total,len(jobs),flush=True)
