#!/usr/bin/env python3
"""Exact verified double-CRT packing for the open (193,30) pair."""
from collections import defaultdict
from hashlib import sha256
from io import BytesIO
from math import gcd, isqrt, prod
from bisect import bisect_left
from pathlib import Path
from subprocess import run
from zipfile import ZipFile
import sys

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
ap=argparse.ArgumentParser()
ap.add_argument("periodic_zip")
ap.add_argument("split_zip")
ap.add_argument("legacy")
ap.add_argument("periodic")
ap.add_argument("dual")
ap.add_argument("--jobs",type=int,default=4)
ap.add_argument("--pilot-only",action="store_true")
ap.add_argument("--receipt")
ap.add_argument("--expect",help="compare exact residues to the byte-pinned receipt")
ap.add_argument("--check-only",action="store_true",help="verify pinned receipt arithmetic without rerunning products")

args=ap.parse_args()
assert 1<=args.jobs<=8
assert not args.check_only or args.expect
periodic_file,split_file,legacy_binary,periodic_binary,dual_binary=(
    Path(x).resolve() for x in (args.periodic_zip,args.split_zip,args.legacy,args.periodic,args.dual)
)
raw_zip=periodic_file.read_bytes()
assert sha256(raw_zip).hexdigest()=="eaa5c23e112b79eba5f5fd30c860d4efe21d62bb55980b7f435cb5603a84c1c6"
with ZipFile(BytesIO(raw_zip)) as bundle:
    psource=bundle.read("verify_qp2_periodic_mask.py").decode()
psource=psource[:psource.index("\nkey=(3281,32)")]
args0=sys.argv
sys.argv=[args0[0],str(split_file),str(legacy_binary),str(periodic_binary)]
exec(psource)
sys.argv=args0
assert FROZEN_REPOSITORY=="Samsen879/a303656"
assert FROZEN_MAIN=="21ca85cc4eb2058ea165ceedabeb60425532a54d"

key=(193,30)
s,i=key
modulus=res[i]
assert modulus.bit_length()==1351 and orders[i]==2736
P=451*47*61
Q=23*31*37
L=P*Q
halfslice=1440
assert (P,Q,L)==(1293017,26381,34111081477)

stride_file=split_file.with_name("D13_fixed_U_qp2_stride_saturation.zip").read_bytes()
assert sha256(stride_file).hexdigest()=="0b6147be7a918606ff1a67396cb55fc1ac285f8abe243a54bccd77ec60836461"
with ZipFile(BytesIO(stride_file)) as z:
    stride_code=z.read("verify_qp2_stride_saturation.py").decode()
scope=dict(globals())
projection_models={}
scope["projection_models"]=projection_models
definitions=stride_code[stride_code.index("\ndef vp("):]
needle="\n    kept=0\n"
assert definitions.count(needle)==1
definitions=definitions.replace(needle,"\n    projection_models[tuple(rows)]=(tuple(divisions),tuple(terminal))\n    kept=0\n")
exec(definitions,scope)
exact=scope["exact_ledger"]
paid={(3281,29),(13073,29),(3281,32),(13073,32),(6529,30),(13073,30),
      (769,31),(6529,33),(13073,33),(769,33),(769,32),(769,35),(289,31),(769,30),(769,29)}
remaining=set(exact)-paid
old_total=sum(exact[k][1][2] for k in remaining)
old_cut=exact[key][1][2]
assert remaining=={(17,31),(193,30)}
assert (old_total,old_cut,exact[key][0])==(914645137713,192573280318,17)
assert all(old_cut<exact[k][1][2] for k in remaining-{key})
print("B30193_PRIOR_PAIRS",[(k,exact[k][1][2]) for k in sorted(remaining)],flush=True)
print("B30193_SCOPE",len(remaining),old_total,old_cut,old_total-old_cut,flush=True)

def read_p(s,p):
    assert p<B and gcd(F*s,p)==1
    sq={u*u%p for u in range(p)}
    return frozenset(u for u in range(1,p) if all(x in sq for x in paired(F*s*u,p)))

# Before choosing a pair, compare provable bounds for identical visitor recipes.
# Each raw phase has complete periods, plus one residue prefix.
P0=451*47*61*23*31
choices={}
for sk,ik in sorted(remaining):
    rows0=[r for r in unresolved if r[:2]==(sk,ik)]
    assert rows0 and all(gcd(r[-2],P0)==1 for r in rows0)
    w=80*prod(len(read_p(sk,p)) for p in (47,61,23,31))
    assert w==921600
    base=sum(r[-1]//P0 for r in rows0)*w
    end=base+len(rows0)*w
    choices[sk,ik]=(base,end)
    print("B30193_CHOICE",sk,ik,res[ik].bit_length(),base,end,flush=True)
assert all(choices[key][1]<r[0] for k,r in choices.items() if k!=key)


# Bounds for the exact prefilter used in this proof, including the mod-37 layer.
W=11520*960
live_bounds={}
for sk,ik in sorted(remaining):
    rows0=[r for r in unresolved if r[:2]==(sk,ik)]
    assert all(gcd(r[-2],L)==1 for r in rows0)
    assert 80*prod(len(read_p(sk,p)) for p in (47,61,23,31,37))==W
    lo0=sum(r[-1]//L for r in rows0)*W
    hi0=lo0+len(rows0)*W
    live_bounds[sk,ik]=(lo0,hi0)
    print("B30193_PROVEN_VISIT_BOUNDS",sk,ik,lo0,hi0,flush=True)
assert live_bounds[key]==(962150400,995328000)
assert all(live_bounds[key][1]<=lo0 for k,(lo0,hi0) in live_bounds.items() if k!=key)

primes1=(11,41,47,61)
primes2=(23,31,37)
extras=(79,97,89,67)
assert all(p>1 and all(p%d for d in range(2,isqrt(p)+1))
           for p in (*primes1,*primes2,*extras))
greek={p:read_p(s,p) for p in (*primes1,*primes2,*extras)}
assert greek[11]=={u for u in range(1,11) if F*s*u%11 in read11}
old41=frozenset(u for u in range(1,41) if F*s*u%41 in read41)
assert old41=={u for u in greek[41] if all(paired(F*s*u,41))}
greek[41]=old41
assert tuple(len(greek[p]) for p in (*primes1,*primes2,*extras))==(4,20,12,12,8,10,12,16,20,22,20)
print("B30193_GATES",[(p,sorted(greek[p])) for p in greek],flush=True)

def split_count(A0,B0,n,p,q):
    # Count visits without enumerating the joint CRT classes.  For each row
    # r, multiplying the inner residues by p^-1 makes one sorted cyclic set.
    transformed=sorted(pow(p,-1,q)*z%q for z in B0)
    inv=pow(p,-1,q)
    out=0
    for r in A0:
        if r>=n: continue
        q0,t=divmod((n-1-r)//p+1,q)
        start=inv*r%q
        end=start+t
        out+=q0*len(B0)
        out+=bisect_left(transformed,min(q,end))-bisect_left(transformed,start)
        if end>q: out+=bisect_left(transformed,end-q)
    return out

rows=sorted(row for row in unresolved if row[:2]==key)
assert tuple((row[2],row[3],row[-1]) for row in rows)==(
    (1,1,2712820997796),(2,1,301424555311),(3,1,33491617256))

# The exact 17-adic projection is a disjoint union of cylinders and
# terminal singleton reads on the original finite 11/41 columns.
divisions,terminal=projection_models[tuple(after[key])]
for ix,(u,m) in enumerate(divisions):
    assert all((u-v)%gcd(m,k) for v,k in divisions[:ix])
    assert all((u-v)%gcd(m,k) for v,k in terminal)
for ix,(u,m) in enumerate(terminal):
    assert all((u-v)%gcd(m,k) for v,k in terminal[:ix])
ordinary=defaultdict(list)
for u,m in divisions:
    ordinary[m].append(u)
cylinders={m:tuple(sorted(rs)) for m,rs in sorted(ordinary.items())}
print("B30193_DEPTH_CYLINDERS",[(m,len(rs)) for m,rs in cylinders.items()],terminal,flush=True)
old_counts={}
atoms_per_phase={}
jobs=[]
ignores=0
for _,_,j,side,a,b,n in rows:
    assert B<=a<=a+b*(n-1)<B*B and a+b*(n-1)<2**64
    e_min,e_max=F*s*a,F*s*(a+b*(n-1))
    assert EL<=e_min<=e_max<=EU and lo*e_max<=N<=hi*e_min
    assert gcd(b,L*prod(extras)*17)==1 and b%19==0
    _,sig=scope["signature"](F*s*a,19)
    assert all(x and scope["square0"](x,19) for x in sig)
    a61p=451*61
    seed0=[r for r in range(a61p)
           if all((a+b*r)%p in greek[p] for p in (11,41,61))]
    assert len(seed0)==960
    inv=pow(b*a61p,-1,47)
    first=tuple(sorted(r+a61p*((u-a-b*r)*inv%47) for r in seed0 for u in greek[47]))
    assert len(first)==len(set(first))==11520
    old_cols=[x for x in after[key] if x[:4]==(s,i,j,side)]

    # Capture exact old terminal reads and reconstruct the entire old count
    # phase by phase before adding any of the new small-prime tests.
    old_ordinary=0
    end_reads=[]
    accepted=[]
    for old_row in old_cols:
        for u,m in divisions:
            hit=intersect_class(*old_row[-3:],u,m)
            if hit: old_ordinary+=hit[-1]
        for u,m in terminal:
            hit=intersect_class(*old_row[-3:],u,m)
            if not hit: continue
            ell,_,count=hit
            assert count==1 and ell%17
            e=F*s*ell
            assert EL<=e<=EU and (ell-a)%b==0 and 0<=(ell-a)//b<n
            num=sigma*e**2-(g*N-13*H*e**2)**2
            d17=scope["vp"](num,17) if num else None
            digit=num//17**d17%17 if num else 0
            okay=num==0 or (d17%2==0 and scope["square0"](digit,17))
            end_reads.append((ell,d17,digit,okay))
            if okay: accepted.append(ell)
    terminal_digests={1:"5d63dea995fd4eca36a94a813376c9c961a10f755432364ee2dadc5ae03d4172",2:"4cf509a47b99be9b2bf35ea9a6894dfdb242e147d904191d6617a44d0e37a940",3:"4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945"}
    assert sha256(repr(end_reads).encode("ascii")).hexdigest()==terminal_digests[j]
    assert len({x[0] for x in end_reads})==len(end_reads)
    atoms_per_phase[j,side]=tuple(sorted(accepted))
    old_counts[j,side]=old_ordinary+len(accepted)
    print("B30193_TERMINAL",j,side,old_ordinary,len(end_reads),len(accepted),end_reads,flush=True)
    from_old=set()
    for old_row in old_cols:
        for u in greek[61]:
            q0=intersect_class(*old_row[-3:],u,61)
            if q0:
                for v0 in greek[47]:
                    q1=intersect_class(*q0,v0,47)
                    if q1: from_old.add(q1)
    assert from_old=={(a+b*r,b*P,1+(n-1-r)//P) for r in first if r<n}
    second=tuple(r for r in range(Q) if all((a+b*r)%p in greek[p] for p in primes2))
    assert len(second)==960
    local=[]
    for k in range(0,len(first),halfslice):
        A0=first[k:k+halfslice]
        visit=split_count(A0,second,n,P,Q)
        local.append((j,side,k//halfslice,a,b,n,A0,second,visit))
    assert tuple(x for job in local for x in job[6])==first
    visits=sum(job[8] for job in local)
    assert visits==split_count(first,second,n,P,Q)
    ignores+=visits
    jobs+=local
    print("B30193_PHASE",j,side,a,b,n,visits,len(local),flush=True)
assert len(jobs)==len({x[:3] for x in jobs})==24
assert old_counts=={(1,1):171411381396,(2,1):19045709044,(3,1):2116189878}
assert [len(atoms_per_phase[j,1]) for j in (1,2,3)]==[67,4,0]
assert [(m,len(rs)) for m,rs in cylinders.items()]==[(17,6),(4913,16),(1419857,16),(410338673,16)]
assert terminal==((5006961586,6975757441),(1968795855,6975757441))
assert sum(old_counts.values())==old_cut
assert ignores==988111475
assert ignores<min(r0[0] for k,r0 in live_bounds.items() if k!=key)
print("B30193_PLAN",P,Q,11520,960,halfslice,len(jobs),ignores,flush=True)

def hd(z):
    return sha256(format(z,"x").encode()).hexdigest()

def worker(mod,a,b,n,p,q,A0,B0,filters,depth,atoms,other=False):
    lines=[f"{mod} {a} {b} {n} {p} {q} {len(A0)} {len(B0)} {len(filters)} {len(depth)} {len(atoms)}",
           " ".join(map(str,A0))," ".join(map(str,B0))]
    for r,hold in filters.items():
        allowed=sorted(((u-a)*pow(b,-1,r)%r if other else u) for u in hold)
        lines.append(f"{r} {len(allowed)} "+" ".join(map(str,allowed)))
    for r,hold in depth.items():
        allowed=sorted(((u-a)*pow(b,-1,r)%r if other else u) for u in hold)
        lines.append(f"{r} {len(allowed)} "+" ".join(map(str,allowed)))
    if atoms:
        assert all((ell-a)%b==0 and 0<=(ell-a)//b<n for ell in atoms)
        lines.append(" ".join(str((ell-a)//b if other else ell) for ell in atoms))
    cmd=[str(dual_binary)]+(["--transpose"] if other else [])
    raw=run(cmd,input="\n".join(lines)+"\n",text=True,capture_output=True,check=True)
    out=raw.stdout.splitlines()
    tag,visit,screened,ct,sd,g,r,chunks=out[-1].split()
    assert tag=="END"
    z=int(r,16)
    hits=tuple(tuple(map(int,line.split()[1:])) for line in out[:-1])
    assert 0<=z<mod and gcd(z,mod)==int(g)
    assert bool(hits)==(int(g)!=1)
    return (int(visit),int(screened),int(ct),int(sd),z,hits),int(chunks)

def direct_controls():
    p,q,n,a,b=12,5,867,5,1
    A0=(0,1,4,7,11)
    B0=(0,1,3)
    filters={7:{0,1,3,6}}
    mod=15*101
    depth={9:(1,5)}
    atoms=(next(a+b*x for x in range(n) if x%p in A0 and x%q in B0
               and (a+b*x)%7 in filters[7] and (a+b*x)%9 not in depth[9]),)
    tested=screened=ct=total=0
    z=1
    hits=[]
    for x in range(n):
        if x%p not in A0 or x%q not in B0: continue
        tested+=1
        if (a+b*x)%7 not in filters[7]: continue
        screened+=1
        if (a+b*x)%9 not in depth[9] and (a+b*x) not in atoms: continue
        ct+=1
        total+=x
        z=z*(a+b*x)%mod
        d=gcd(a+b*x,mod)
        if d!=1:hits.append((x,d))
    expected=(tested,screened,ct,total,z,tuple(hits))
    assert tested==split_count(A0,B0,n,p,q) and len(hits)>1
    for mode in (False,True):
        result,_=worker(mod,a,b,n,p,q,A0,B0,filters,depth,atoms,mode)
        assert result==expected
    print("B30193_DIRECT",tested,screened,ct,total,gcd(z,mod),len(hits),atoms,flush=True)
direct_controls()

def compare(job):
    j,side,k,a,b,n,A0,B0,visit=job
    filters={p:greek[p] for p in extras}
    before=perf_counter()
    forward,chunks=worker(modulus,a,b,n,P,Q,A0,B0,filters,cylinders,atoms_per_phase[j,side])
    backward,steps=worker(modulus,a,b,n,P,Q,A0,B0,filters,cylinders,atoms_per_phase[j,side],True)
    assert forward==backward and forward[0]==visit
    v,screened,count,checksum,z,hits=forward
    assert 0<count<=screened<=v
    assert count>0 and chunks==(count+8191)//8192 and steps==count
    for x,h in hits:
        assert 0<=x<n
        ell=a+b*x
        assert gcd(ell,modulus)==h
        if h!=ell: continue
        assert B<=ell<B*B and modulus%ell==0
        e=F*s*ell
        k,rem=divmod(N,e)
        assert not rem and EL<=e<=EU and lo<=k<=hi and gcd(e,R)==F*ell
        R0=g*k-13*H*e
        L2=sigma-R0**2
        M2=L2+52*A
        sq=lambda y:y>=0 and isqrt(y)**2==y
        print("B30193_TRUE_HIT",j,side,x,ell,R0>0,sq(L2),sq(M2),flush=True)
        assert not (R0>0 and sq(L2) and sq(M2))
    return forward,chunks,perf_counter()-before




def verify_archive(path):
    raw=Path(path).read_bytes()
    assert sha256(raw).hexdigest()==EXPECTED_RECEIPT
    obj=json.loads(raw)
    assert obj["committed"]==FROZEN_MAIN and tuple(obj["scope"])==key
    assert obj["full_modulus"]==format(modulus,"x")
    assert (obj["old_cut"],obj["old_remaining"])==(old_cut,old_total-old_cut)
    assert len(obj["jobs"])==len(jobs)==24
    indexed={}
    accum={(r[2],r[3]):[0,0,0,1] for r in rows}
    for job,record in zip(jobs,obj["jobs"]):
        j,side,k,a,b,n,A0,B0,visit=job
        label=job[:3]
        assert tuple(record["label"])==label
        assert (record["start"],record["step"],record["size"])==(a,b,n)
        assert (record["left_count"],record["right_count"])==(len(A0),len(B0))
        assert record["visited"]==visit and record["dual_exact"] is True
        z=int(record["residue"],16)
        assert 0<=z<modulus and record["residue"]==format(z,"x")
        assert gcd(z,modulus)==record["gcd"]==1 and record["digest"]==hd(z)
        screen,c=record["screened"],record["terms"]
        assert 0<c<=screen<=visit and 0<=record["checksum"]<2**64
        assert record["chunks"]==(c+8191)//8192
        indexed[label]=((visit,screen,c,record["checksum"],z,()),record["chunks"])
        v0,w0,c0,z0=accum[j,side]
        accum[j,side]=[v0+visit,w0+screen,c0+c,z0*z%modulus]
    total=1
    for (j,side),(v,w,c,z) in accum.items():
        assert obj["phases"][f"{j}/{side}"]==dict(visited=v,screened=w,terms=c,residue=format(z,"x"))
        total=total*z%modulus
    assert len(indexed)==24 and gcd(total,modulus)==1
    assert obj["combined"]==format(total,"x") and obj["combined_digest"]==hd(total)
    sums=tuple(sum(t[k] for t in accum.values()) for k in range(3))
    assert sums==(988111475,3045282,1084493)
    print("B30193_ARCHIVE_CHECK",len(indexed),sums,hd(total),flush=True)
    return indexed

EXPECTED_RECEIPT="7ee601f643ed894d0de336107fcc657ee6790e23dedda2874cf09caa28214eac"
want=verify_archive(args.expect) if args.expect else {}
if args.check_only: sys.exit(0)

begin=perf_counter()
results={}
target=jobs[:1] if args.pilot_only else jobs
with ThreadPoolExecutor(max_workers=args.jobs) as pool:
    futures={pool.submit(compare,job):job for job in target}
    for future in as_completed(futures):
        job=futures[future]
        ans,chunks,wall=future.result()
        if want: assert want[job[:3]]==(ans,chunks)
        results[job[:3]]=(ans,chunks)
        v,screen,c,ck,z,hits=ans
        print("B30193_WINDOW",job[:3],v,screen,c,ck,gcd(z,modulus),hd(z),chunks,round(wall,4),flush=True)
if args.pilot_only: sys.exit(0)
assert set(results)=={x[:3] for x in jobs}
phases={(r[2],r[3]):[0,0,0,1] for r in rows}
receipt=[]
for job in jobs:
    j,side,k,a,b,n,A0,B0,visit=job
    (v,screen,c,ck,z,hits),chunks=results[j,side,k]
    assert not hits and gcd(z,modulus)==1
    data=phases[j,side]
    data[0]+=v
    data[1]+=screen
    data[2]+=c
    data[3]=data[3]*z%modulus
    receipt.append(dict(label=list(job[:3]),start=a,step=b,size=n,
                        left_count=len(A0),right_count=len(B0),visited=v,screened=screen,terms=c,
                        checksum=ck,residue=format(z,"x"),digest=hd(z),gcd=1,
                        dual_exact=True,chunks=chunks))
combined=1
for j,side in sorted(phases):
    v,screen,c,z=phases[j,side]
    combined=combined*z%modulus
    print("B30193_PHASE_PRODUCT",j,side,v,screen,c,hd(z),flush=True)
screened=sum(row[1] for row in phases.values())
tested=sum(row[2] for row in phases.values())
assert sum(row[0] for row in phases.values())==ignores and gcd(combined,modulus)==1
assert (tested,screened)==(1084493,3045282)
assert hd(combined)=="f154566fa9983fa767f459ee77620de96fa59e1182c76bd09d6c17ff6e4ef27f"
print("B30193_PRODUCT",tested,screened,ignores,hd(combined),round(perf_counter()-begin,3),flush=True)
if args.receipt:
    path=Path(args.receipt)
    payload=dict(committed=FROZEN_MAIN,scope=list(key),jobs=receipt,full_modulus=format(modulus,"x"),
                 phases={f"{j}/{side}":dict(visited=v,screened=w,terms=c,residue=format(z,"x"))
                         for (j,side),(v,w,c,z) in phases.items()},
                 combined=format(combined,"x"),combined_digest=hd(combined),
                 old_cut=old_cut,old_remaining=old_total-old_cut)
    with path.open("x") as f:
        json.dump(payload,f,separators=(",",":"),sort_keys=True)
        f.write("\n")
    print("B30193_RECEIPT",sha256(path.read_bytes()).hexdigest(),flush=True)
print("B30193_CLOSED",key,len(jobs),tested,old_cut,old_total-old_cut,flush=True)
