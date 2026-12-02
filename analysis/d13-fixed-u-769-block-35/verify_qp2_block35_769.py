#!/usr/bin/env python3
"""Exact literal CRT product tree replay for the open (769,35) pair."""
from collections import defaultdict
from hashlib import sha256
from io import BytesIO
from math import gcd, isqrt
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
ap.add_argument("tree")
ap.add_argument("--jobs",type=int,default=4)
ap.add_argument("--pilot-only",action="store_true")
ap.add_argument("--receipt")
ap.add_argument("--expect",help="compare exact residues to the byte-pinned receipt")
ap.add_argument("--check-only",action="store_true",help="verify pinned receipt arithmetic without rerunning products")

args=ap.parse_args()
assert 1<=args.jobs<=8
assert not args.check_only or args.expect
periodic_file,split_file,legacy_binary,periodic_binary,tree_binary=(
    Path(x).resolve() for x in (args.periodic_zip,args.split_zip,args.legacy,args.periodic,args.tree)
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

key=(769,35)
s,i=key
modulus=res[i]
assert modulus.bit_length()==21879 and orders[i]==46512
period0=451*61
period=period0*47
width=960
WORD_CAP=112491*32
words=(2*modulus.bit_length()+16+63)//64
cap=WORD_CAP//words
assert (period,width,words,cap)==(1293017,960,684,5262)

# Input controls above reconstruct the actual original anchors and signed qp3.
stride_file=split_file.with_name("D13_fixed_U_qp2_stride_saturation.zip").read_bytes()
assert sha256(stride_file).hexdigest()=="0b6147be7a918606ff1a67396cb55fc1ac285f8abe243a54bccd77ec60836461"
with ZipFile(BytesIO(stride_file)) as z:
    stride_code=z.read("verify_qp2_stride_saturation.py").decode()
scope=dict(globals())
exec(stride_code[stride_code.index("\ndef vp("):],scope)
exact=scope["exact_ledger"]
paid={(3281,29),(13073,29),(3281,32),(13073,32),(6529,30),(13073,30),
      (769,31),(6529,33),(13073,33),(769,33),(769,32)}
remaining=set(exact)-paid
old_total=sum(exact[k][1][2] for k in remaining)
old_cut=exact[key][1][2]
assert len(remaining)==6 and key in remaining
assert (old_total,old_cut,exact[key][0])==(1125170414385,7981288411,0)
print("B35_SCOPE",len(remaining),old_total,old_cut,old_total-old_cut,flush=True)

def reads(p):
    assert B>p and N%p and gcd(F*s,p)==1
    squares={a*a%p for a in range(p)}
    return tuple(u for u in range(1,p) if all(x in squares for x in paired(F*s*u,p)))

a47=reads(47)
a61=reads(61)
assert a47==(2,5,11,12,14,17,30,33,35,36,42,45)
assert a61==(1,2,8,16,22,27,34,39,45,53,59,60)

def selected_count(n,mask,p):
    return sum(1+(n-1-off)//p for off in mask if off<n)

shapes=[]
d=2
while width*d+2<=cap:
    c=min(width*d+1,cap-width*d-1)
    shapes.append((period*d*c,d,c))
    d*=2
span,best,c0=max(shapes)
assert (span,best,c0)==(7349508628,4,1421)
def windows(n):
    off=0
    result=[]
    while n-off>span:
        size=span if n-off>=span+period*best else span-period*best
        assert size>0
        result.append((off,size,best))
        off+=size
    size=n-off
    d=next(d for _,d,c in shapes if 1<=size//(period*d)<=c)
    result.append((off,size,d))
    return result

rows=sorted(row for row in unresolved if row[:2]==key)
assert tuple((r[2],r[3],r[6]) for r in rows)==(
    (1,1,40050061392),(2,1,4450006821),(3,1,494445202))
jobs=[]
counts={}
by_tile={}
for _,_,j,side,a,b,n in rows:
    assert B<=a<=a+b*(n-1)<B*B and a+b*(n-1)<2**64
    assert gcd(b,period)==1 and b%17==b%19==0
    for p in (17,19):
        _,sig=scope["signature"](F*s*a,p)
        assert all(x and scope["square0"](x,p) for x in sig)
    base=tuple(r for r in range(period0)
               if F*s*(a+b*r)%11 in read11 and F*s*(a+b*r)%41 in read41
               and (a+b*r)%61 in a61)
    assert len(base)==width
    crt0=set()
    lines=[r for r in after[key] if r[:4]==(s,i,j,side)]
    for old_row in lines:
        for u in a61:
            z=intersect_class(*old_row[-3:],u,61)
            if z: crt0.add(z)
    assert crt0=={(a+b*r,b*period0,1+(n-1-r)//period0) for r in base if r<n}
    inv=pow(b*period0,-1,47)
    seen=set()
    count=0
    for u in a47:
        mask=tuple(sorted(r+period0*((u-a-b*r)*inv%47) for r in base))
        assert len(mask)==width and seen.isdisjoint(mask)
        seen.update(mask)
        crt=set()
        for z in crt0:
            q0=intersect_class(*z,u,47)
            if q0: crt.add(q0)
        assert crt=={(a+b*r,b*period,1+(n-1-r)//period) for r in mask if r<n}
        count+=selected_count(n,mask,period)
        old_off=0
        for off,size,d in windows(n):
            assert off==old_off and off%period==0
            jobs.append((j,side,u,off,a+b*off,b,size,d,mask))
            old_off+=size
        assert old_off==n
        by_tile[j,side,u]=selected_count(n,mask,period)
    assert len(seen)==12*width and count==selected_count(n,sorted(seen),period)
    counts[j]=count
    print("B35_PHASE",j,side,a,b,n,count,len(windows(n)),flush=True)
assert counts=={1:356821730,2:39646880,3:4405222}
assert sum(counts.values())==400873832 and len(jobs)==96 and len(by_tile)==36
assert len({w[:4] for w in jobs})==96
print("B35_MASK",a47,a61,period,width,span,best,c0,len(jobs),flush=True)

def direct(mod,a,b,n,p,mask):
    payload=f"{mod} {a} {b} {n} {p} {len(mask)}\n"+" ".join(map(str,mask))+"\n"
    t=perf_counter()
    raw=run([str(tree_binary)],input=payload,text=True,capture_output=True,check=True)
    wall=perf_counter()-t
    lines=raw.stdout.splitlines()
    tag,ct,h,r,chunks=lines[-1].split()
    out=(int(ct),int(r,16),tuple(tuple(map(int,row.split()[1:])) for row in lines[:-1]))
    assert tag=="END" and int(ct)==selected_count(n,mask,p)
    assert gcd(out[1],mod)==int(h) and bool(out[2])==(int(h)!=1)
    assert int(chunks)==(int(ct)+16383)//16384
    return out,wall,int(chunks)

def old(job):
    j,side,u,off,a,b,n,d,mask=job
    c=n//(period*d)
    assert 1<=c<=width*d+1 and width*d+1+c<=cap
    den=max(d,width*d//2,width*d*d//2+d//4,d//2+d*(c-1))
    assert den<B
    return masked_run("fold",modulus,a,b,n,period,mask,d)

def validate(job,data):
    j,side,u,off,a,b,n,d,mask=job
    ct,z,hits=data
    assert 0<=z<modulus and ct==selected_count(n,mask,period)
    assert tuple(sorted(hits))==hits
    for x,h in hits:
        ell=a+b*x
        assert x<n and x%period in mask and gcd(ell,modulus)==h and h>1
        if ell!=h: continue
        assert B<=ell<B*B and modulus%ell==0
        e=F*s*ell
        k,r=divmod(N,e)
        assert not r and EL<=e<=EU and lo<=k<=hi and gcd(e,R)==F*ell
        R0=g*k-13*H*e
        L2=sigma-R0**2
        M2=L2+52*A
        square=lambda q:q>=0 and isqrt(q)**2==q
        print("B35_TRUE_HIT",j,side,u,off+x,ell,R0>0,square(L2),square(M2),flush=True)
        assert not(R0>0 and square(L2) and square(M2))

def hd(x):
    return sha256(format(x,"x").encode()).hexdigest()

# An independent product and hit control with actual q. These short
# controls do not recompute any previously excluded pair.
for mod,a,b,n,p,mask,d in small_cases:
    got,_,_=direct(mod,a,b,n,p,mask)
    assert got==direct_small(mod,a,b,n,p,mask)
print("B35_DIRECT_CONTROLS",len(small_cases),flush=True)
for j in (1,2,3):
    j,side,u,off,a,b,n,d,m=next(w for w in jobs if w[0]==j)
    size=2*period+317
    got,_,_=direct(modulus,a,b,size,period,m)
    assert got==direct_small(modulus,a,b,size,period,m)
    print("B35_SHORT_PREFIX",j,u,got[0],hd(got[1]),flush=True)

def multiply(job):
    j,side,u,off,a,b,n,d,mask=job
    got,t,chunks=direct(modulus,a,b,n,period,mask)
    validate(job,got)
    return got,t,chunks

# Compare complete residues with the old modular-polynomial worker.
comparison_labels={(1,1,a47[0],0),(1,1,a47[-1],span),
                   (2,1,a47[0],0),(3,1,a47[0],0)}
comparison=[job for job in jobs if job[:4] in comparison_labels]
assert len(comparison)==4

def check_archive(path):
    packet=Path(path).read_bytes()
    assert sha256(packet).hexdigest()==EXPECTED_RECEIPT
    items=json.loads(packet)
    assert items["committed"]==FROZEN_MAIN and tuple(items["scope"])==key
    assert items["full_modulus"]==format(modulus,"x")
    assert items["old_cut"]==old_cut and items["old_remaining"]==old_total-old_cut
    marked=set()
    ledger={}
    totals={j:[0,1] for j in counts}
    checks={k:[0,1] for k in by_tile}
    assert len(items["jobs"])==len(jobs)==96
    chunk_sum=0
    for row,job in zip(items["jobs"],jobs):
        j,side,u,off,a,b,n,d,mask=job
        label=(j,side,u,off)
        assert tuple(row["label"])==label and label not in ledger
        assert (row["start"],row["step"],row["size"],row["cycles"])==(a,b,n,d)
        assert row["old_full_check"] is (label in comparison_labels)
        if row["old_full_check"]:
            marked.add(label)
        expect=selected_count(n,mask,period)
        z=int(row["residue"],16)
        assert row["residue"]==format(z,"x") and 0<=z<modulus
        assert (row["terms"],row["gcd"],row["digest"])==(expect,gcd(z,modulus),hd(z))
        assert row["gcd"]==1 and row["chunks"]==(expect+16383)//16384
        chunk_sum+=row["chunks"]
        for acc in (totals[j],checks[j,side,u]):
            acc[0]+=expect
            acc[1]=acc[1]*z%modulus
        ledger[label]=(expect,z,())
    assert marked==comparison_labels
    assert {k:v[0] for k,v in checks.items()}==by_tile
    assert {j:v[0] for j,v in totals.items()}==counts
    combined=1
    for j,(n,z) in totals.items():
        assert items["phase"][str(j)]==dict(count=n,residue=format(z,"x"),digest=hd(z))
        combined=combined*z%modulus
    assert items["combined"]==format(combined,"x") and items["combined_digest"]==hd(combined)
    assert gcd(combined,modulus)==1
    print("B35_PINNED_LEDGER",len(ledger),len(marked),sum(counts.values()),chunk_sum,
          hd(combined),old_total-old_cut,flush=True)
    return ledger

EXPECTED_RECEIPT="45edc60bcbe832194426c3508b2bdf855ec2b404d8955e50c715e42dbdf5b2d6"
expected=check_archive(args.expect) if args.expect else {}
if args.check_only:
    sys.exit(0)

results={}
def crosscheck(job):
    got,t,chunks=multiply(job)
    other,w,d0,wall,_=old(job)
    assert other==got and d0==job[7]
    return got,t,chunks,wall

with ThreadPoolExecutor(max_workers=min(4,args.jobs)) as pool:
    futures={pool.submit(crosscheck,job):job for job in comparison}
    for future in as_completed(futures):
        job=futures[future]
        got,t,chunks,oldwall=future.result()
        if expected: assert expected[job[:4]]==got
        results[job[:4]]=(got,t,chunks)
        print("B35_OLD_FULL_EQUALITY",job[:4],job[6:8],got[0],hd(got[1]),gcd(got[1],modulus),
              chunks,round(t,4),round(oldwall,4),flush=True)
if args.pilot_only:
    sys.exit(0)

t=perf_counter()
with ThreadPoolExecutor(max_workers=args.jobs) as pool:
    futures={pool.submit(multiply,job):job for job in jobs if job[:4] not in results}
    for future in as_completed(futures):
        job=futures[future]
        got,elapsed,chunks=future.result()
        if expected: assert expected[job[:4]]==got
        results[job[:4]]=(got,elapsed,chunks)
        print("B35_WINDOW",job[:4],job[6:8],got[0],hd(got[1]),gcd(got[1],modulus),
              chunks,round(elapsed,4),flush=True)
assert set(results)=={job[:4] for job in jobs}
totals={j:[0,1] for j in counts}
checks={k:[0,1] for k in by_tile}
receipt=[]
for job in jobs:
    j,side,u,off,a,b,n,d,mask=job
    (count,z,hits),nativewall,chunks=results[j,side,u,off]
    assert gcd(z,modulus)==1 and not hits
    for a0 in (totals[j],checks[j,side,u]):
        a0[0]+=count
        a0[1]=a0[1]*z%modulus
    receipt.append(dict(label=list(job[:4]),start=a,step=b,size=n,cycles=d,
                        terms=count,residue=format(z,"x"),digest=hd(z),gcd=1,
                        chunks=chunks,old_full_check=job[:4] in comparison_labels))
assert {key:row[0] for key,row in checks.items()}==by_tile
assert {j:row[0] for j,row in totals.items()}==counts
combined=1
for c,z in totals.values(): combined=combined*z%modulus
assert gcd(combined,modulus)==1
print("B35_PRODUCT",sum(counts.values()),hd(combined),
      {j:(v[0],hd(v[1])) for j,v in totals.items()},round(perf_counter()-t,3),flush=True)
if args.receipt:
    path=Path(args.receipt)
    data=dict(committed=FROZEN_MAIN,scope=list(key),jobs=receipt,full_modulus=format(modulus,"x"),
              phase={str(j):dict(count=c,residue=format(z,"x"),digest=hd(z))
                     for j,(c,z) in totals.items()},
              combined=format(combined,"x"),combined_digest=hd(combined),
              old_cut=old_cut,old_remaining=old_total-old_cut)
    with path.open("x") as f:
        json.dump(data,f,separators=(",",":"),sort_keys=True)
        f.write("\n")
    print("B35_RECEIPT",str(path),sha256(path.read_bytes()).hexdigest(),flush=True)
print("B35_CLOSED",key,len(jobs),sum(counts.values()),old_cut,old_total-old_cut,flush=True)
