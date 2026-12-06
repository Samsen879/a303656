#!/usr/bin/env python3
"""Exact shared-shift products for two native qp2 pairs on block 29."""
from collections import defaultdict
from hashlib import sha256
from io import BytesIO
from math import gcd, isqrt
from pathlib import Path
from subprocess import run
from zipfile import ZipFile
import sys

if len(sys.argv)<6:
    raise SystemExit("usage: verify.py periodic.zip split.zip legacy periodic batch [--batch-only/--controls-only]")
periodic_file,split_file,legacy_binary,periodic_binary,batch_binary=(Path(x).resolve() for x in sys.argv[1:6])
options=set(sys.argv[6:])
assert options<={"--batch-only","--controls-only"}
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

p19=19
P=11*41*p19
WIDTH=1120
CAP=112491
modulus=res[29]
assert modulus.bit_length()==1013
keys=((3281,29),(13073,29))
assert all(k in after for k in keys)
parts={k:[x for x in unresolved if x[:2]==k] for k in keys}
assert all(tuple(x[2] for x in rows)==(1,2,3) for rows in parts.values())
powers=[]
d=2
while WIDTH*d+2<=CAP:
    powers.append(d)
    d*=2
def c_limit(d):
    return min(WIDTH*d+1,CAP-WIDTH*d-1)
best=max(powers,key=lambda d:P*d*c_limit(d))
span=P*best*c_limit(best)
assert (best,span)==(64,22380856960)

def selected_count(n,mask,period):
    return sum(1+(n-1-off)//period for off in mask if off<n)

def masks(row):
    s,i,j,side,a,b,n=row
    assert i==29 and gcd(b,P)==1 and N%p19 and gcd(F*s,p19)==1
    assert B<=a<=a+b*(n-1)<B**2
    sq={r*r%p19 for r in range(1,p19)}
    ok=tuple(r for r in range(1,p19) if all(v in sq for v in paired(F*s*r,p19)))
    assert len(ok)==14
    mask=tuple(x for x in range(P) if (a+b*x)%p19 in ok and
               F*s*(a+b*x)%11 in read11 and F*s*(a+b*x)%41 in read41)
    assert len(mask)==WIDTH
    expected=set()
    for old in after[s,i]:
        if old[:4]!=row[:4]:
            continue
        for u in ok:
            col=intersect_class(*old[-3:],u,p19)
            if col:
                expected.add(col)
    assert expected=={(a+b*x,P*b,1+(n-1-x)//P) for x in mask if x<n}
    return mask

jobs=[]
for key,rows in parts.items():
    for row in rows:
        s,i,j,side,a,b,n=row
        mask=masks(row)
        from_index=0
        while n-from_index>=span+P*best:
            jobs.append((s,j,from_index,a+b*from_index,b,span,best,mask))
            from_index+=span
        size=n-from_index
        d=next(d for d in powers if 1<=size//(P*d)<=c_limit(d))
        jobs.append((s,j,from_index,a+b*from_index,b,size,d,mask))
        assert from_index%P==0 and all(job[2]%P==0 for job in jobs)
assert all({j for s0,j,*xs in jobs if s0==s}=={1,2,3} for s,i in keys)
expected_counts={s:sum(selected_count(job[5],job[7],P) for job in jobs if job[0]==s)
                 for s,i in keys}
assert expected_counts=={3281:26189134714,13073:6572825762}
groups=defaultdict(list)
for job in jobs: groups[job[6],job[5]//(P*job[6])].append(job)
batches=[]
for geometry,group in sorted(groups.items(),reverse=True):
    left=[job for job in group if job[0]==3281]
    right=[job for job in group if job[0]==13073]
    paired_n=min(len(left),len(right))
    batches.extend(tuple(x) for x in zip(left[:paired_n],right[:paired_n]))
    more=left[paired_n:]+right[paired_n:]
    batches.extend(tuple(more[k:k+2]) for k in range(0,len(more),2))
assert sorted(x[:3] for b in batches for x in b)==sorted(x[:3] for x in jobs)
assert len({x[:3] for x in jobs})==len(jobs)
cross_sets={tuple((job[0],job[1],job[2]) for job in batch)
            for batch in batches if len({job[0] for job in batch})>1}
assert len(jobs)==14 and len(batches)==10 and len(cross_sets)==2
for batch in batches:
    if len({job[0] for job in batch})==2:
        left,right=batch
        assert left[1]==right[1]==1 and left[4]==right[4]
        assert left[7]!=right[7]
        assert right[0]*pow(left[0],-1,11)%11==9
        assert sum(read11)%11==0 and pow(9,5,11)==1 and 9!=1
        assert len(read11)==4
for s0,i0 in keys:
    for row in parts[s0,i0]:
        js=[job for job in jobs if job[:2]==(s0,row[2])]
        end=0
        for sj,jj,off,a,b,n,d,mask in js:
            assert off==end and a==row[4]+row[5]*off and b==row[5]
            end+=n
        assert end==row[-1]
print("B29_JOBS",[(s,j,off,ln,d,ln//(P*d)) for s,j,off,_,_,ln,d,_ in jobs],flush=True)
print("B29_CROSS_BATCHES",sorted(cross_sets),flush=True)

wrapper='''import sys
from resource import RUSAGE_CHILDREN, getrusage
from subprocess import run
run([sys.argv[1]],check=True)
u=getrusage(RUSAGE_CHILDREN)
print("MEASURE",u.ru_maxrss,u.ru_utime+u.ru_stime,file=sys.stderr)
'''
assert sys.platform.startswith("linux")
def measured(binary,payload):
    t=perf_counter()
    child=run([sys.executable,"-c",wrapper,str(binary)],input=payload,
              text=True,capture_output=True,check=True)
    kind,rss,cpu=child.stderr.strip().splitlines()[-1].split()
    assert kind=="MEASURE"
    return child.stdout.splitlines(),int(rss),float(cpu),perf_counter()-t

def batch_input(mod,p,d,width,lane):
    lines=[f"{mod} {p} {d} {width} {len(lane)}"]
    for a,b,n,mask in lane:
        lines.extend((f"{a} {b} {n}"," ".join(map(str,mask))))
    return "\n".join(lines)+"\n"

def read_batch(lines,mod,count):
    hits=defaultdict(list)
    data={}
    for line in lines[:-1]:
        fields=line.split()
        tag,id0=fields[:2]
        idx=int(id0)
        assert 0<=idx<count
        if tag=="HIT":
            hits[idx].append(tuple(map(int,fields[2:])))
        else:
            assert tag=="END" and idx not in data
            k,g,val=fields[2:]
            residue=int(val,16)
            assert 0<=residue<mod and gcd(residue,mod)==int(g)
            assert bool(hits[idx])==(int(g)!=1)
            data[idx]=(int(k),residue,tuple(hits[idx]))
    assert set(data)==set(range(count))
    assert lines[-1].startswith("WORK ")
    return [data[k] for k in range(count)],tuple(map(int,lines[-1].split()[1:]))

# Check independent raw gcd witnesses on both a full block and a tail, in one
# reused-kernel invocation on a real residue inventory before q removal.
test_mod=v["red"][29]
test_lanes=[(q-7*orders[29],orders[29],15,(1,3)),
            (q-13*orders[29],orders[29],15,(1,3))]
o,_,_,_=measured(batch_binary,batch_input(test_mod,4,2,2,test_lanes))
got,_=read_batch(o,test_mod,2)
assert got==[direct_small(test_mod,a,b,n,4,mask) for a,b,n,mask in test_lanes]
assert tuple(x[2] for x in got)==(((7,q),),((13,q),))
print("SHARED_REAL_GCD_CONTROLS",tuple(x[2] for x in got),flush=True)

def geometry_counts(d,c):
    h=1
    p,iv,kern,inp=0,1,0,0
    while h<d:
        deg=WIDTH*h
        count=c if h*2==d else 2*deg+1
        # Right shift has inverse prefix and inverse lambda. Left has only one.
        p+=1
        iv+=2
        kern+=deg+count
        inp+=2*deg+1+count
        extra=count-deg-1
        if extra>0:
            p+=1
            iv+=1
            kern+=deg+extra
            inp+=2*deg+1+extra
        h*=2
    return p,iv,kern,inp

def validate(job,result):
    s,j,offset,a,b,n,d,mask=job
    count,z,hits=result
    assert count==selected_count(n,mask,P)
    assert tuple(sorted(hits))==hits
    for r,divisor in hits:
        assert 0<=r<n and r%P in mask
        ell=a+b*r
        assert divisor==gcd(ell,modulus) and divisor>1
        if divisor!=ell: continue
        assert B<=ell<B**2 and modulus%ell==0
        e=F*s*ell
        k,rem=divmod(N,e)
        assert not rem and EL<=e<=EU and lo<=k<=hi and gcd(e,R)==F*ell
        R0=g*k-13*H*e
        L2=sigma-R0**2
        M2=L2+52*A
        isq=lambda x:x>=0 and isqrt(x)**2==x
        print("ACTUAL_B29_HIT",s,j,offset+r,ell,e,R0>0,isq(L2),isq(M2),flush=True)
        assert not (R0>0 and isq(L2) and isq(M2))

def native_group(batch):
    d=batch[0][6]
    c=batch[0][5]//(P*d)
    assert all(job[6]==d and job[5]//(P*d)==c for job in batch)
    maxden=max(d,WIDTH*d//2,WIDTH*d*d//2+d//4,d//2+d*(c-1))
    assert maxden<B and WIDTH*d+1+c<=CAP
    lanes=[(a,b,n,mask) for _,_,_,a,b,n,_,mask in batch]
    lines,rss,cpu,wall=measured(batch_binary,batch_input(modulus,P,d,WIDTH,lanes))
    results,stats=read_batch(lines,modulus,len(batch))
    p,iv,kern,inp=geometry_counts(d,c)
    assert stats[:6]==(p,iv,kern,p*len(batch),inp*len(batch),WIDTH*d+1+c)
    for job,r in zip(batch,results):
        validate(job,r)
    return results,stats,rss,cpu,wall

def old(job):
    s,j,offset,a,b,n,d,mask=job
    payload=f"fold {modulus} {a} {b} {n} {P} {d} {WIDTH}\n"+" ".join(map(str,mask))+"\n"
    lines,rss,cpu,wall=measured(periodic_binary,payload)
    tag,ct,g0,hexz=lines[-2].split()
    assert tag=="END" and lines[-1].startswith("WORK ")
    z=int(hexz,16)
    assert 0<=z<modulus and gcd(z,modulus)==int(g0)
    hits=tuple(tuple(map(int,row.split()[1:])) for row in lines[:-2])
    assert bool(hits)==(gcd(z,modulus)!=1)
    result=(int(ct),z,hits)
    validate(job,result)
    dims=tuple(map(int,lines[-1].split()[1:]))
    return result,dims,rss,cpu,wall

def hd(z):
    return sha256(format(z,"x").encode()).hexdigest()

def whole(values):
    out={}
    for s,i in keys:
        z=1
        ct=0
        for job,r in values:
            if job[0]==s:
                ct+=r[0]
                z=z*r[1]%modulus
        assert ct==expected_counts[s] and gcd(z,modulus)==1
        out[s]=(ct,hd(z))
    return out

expected_windows=[["9da499b67e0e4fdda0bc303562fd41e28e5638c09a9de43831b75f491cb8f951","0a211b91fa7c2eb62f98f34a35f84d9037c2049c00d3043f3f93c5cdb34ce7a1"],["9c4da8d35dceee6391d554adbbdfd5df7683f32de394bf18bb35c6a7e1dbb749","35c299baa702a2a5f4b078b9904e77ea0aab0a0066a168c8c26484a4f73dc61c"],["88c33e130334465ca2935898019b836c672d21ecdd11608e3db5a7d284d425d3","cc6875ff72da0ebd66ae56df307abd2c6bf5bd3421a0acf851f3788ed2f29bd2"],["436e2d2c08f520cd4e2392b424e53fb63bff4ef101cca97cbbcd1f79005b5156","5d8b931a0da37efe17520814fc04e19aacbfb04337aa34d72657d926744f5d37"],["cd729bcb8997f986d07e70d82008552751348039fd8a2f991bd3701f3c8da27c"],["74ffc89e12b8f985d4ead57e72873e11140d91f940105eec99cbd0dcad34dbd9"],["b6eb9bd5472b5a6283dfd4636d122fbef58b74cc2fd6b59cf3a08ef04a677a85"],["cc92ed75d3f866b363a1cc72863e89e795b1755172d03355a22e67f6caed4849"],["ef34f2b794662e8cd9e371db107a9010a9bdc4ddefa8482b066846d2ee9da386"],["756d388251cb72dc54740c9d98b8d4017176a3ac7bebd77a4eba1a150f096bc8"]]
expected_pairs={
    3281:(26189134714,"78ac00e422e5d1e7972d7720c203c1818011a832bbfd0eeedaf018fa70817abd"),
    13073:(6572825762,"91a5803a7ce7c382dddbe1cb4192bed5503496f8a7d5cabf12378b2b5ffb6b5e"),
}
def verify():
    if "--controls-only" in options: return
    merged=[]
    stat=[0,0,0]
    baseline_model=[0,0,0]
    rss1=0
    cpu1=0
    wall1=0
    for k,batch in enumerate(batches):
        result,w,rss,cpu,wall=native_group(batch)
        assert [hd(x[1]) for x in result]==expected_windows[k]
        assert all(not x[2] for x in result)
        merged+=list(zip(batch,result))
        for a0 in range(3):
            stat[a0]+=w[a0]
            baseline_model[a0]+=w[a0]*len(batch)
        rss1=max(rss1,rss)
        cpu1+=cpu
        wall1+=wall
        labels=tuple(job[:3] for job in batch)
        print("B29_BATCH",k,labels,tuple(hd(x[1]) for x in result),
              w,rss,round(cpu,4),round(wall,3),flush=True)
    result=whole(merged)
    assert result==expected_pairs
    assert stat==[108,172,2281440] and baseline_model==[156,248,3445696]
    print("B29_BATCH_TOTAL",result,len(jobs),len(batches),stat,baseline_model,
          rss1,round(cpu1,4),round(wall1,3),flush=True)
    if "--batch-only" not in options:
        cpu0=wall0=0
        rss0=0
        for job,r in merged:
            old_result,w,rss,cpu,wall=old(job)
            assert r==old_result,(job[:3],hd(r[1]),hd(old_result[1]))
            assert w[0]==geometry_counts(job[6],job[5]//(P*job[6]))[0]
            cpu0+=cpu
            wall0+=wall
            rss0=max(rss0,rss)
        print("B29_FULL_OLD_AGREEMENT",len(merged),result,rss0,round(cpu0,4),round(wall0,3),flush=True)
    print("B29_CLOSED",keys,sum(expected_counts.values()),1211118341856-sum(expected_counts.values()),flush=True)

verify()
