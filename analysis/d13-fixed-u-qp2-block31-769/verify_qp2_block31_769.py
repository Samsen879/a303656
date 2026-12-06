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
    raise SystemExit("usage: verify.py periodic.zip split.zip legacy periodic batch [--compare] [--plan-only]")
periodic_file,split_file,legacy_binary,periodic_binary,batch_binary=(Path(x).resolve() for x in sys.argv[1:6])
options=set(sys.argv[6:])
assert options<={"--compare","--plan-only"}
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

key=(769,31)
keys=(key,)
modulus=res[31]
assert modulus.bit_length()==3635 and orders[31]==5168
p=61
P=11*41*p
WIDTH=960
WORD_CAP=112491*32
bsize=modulus.bit_length()
base_words=(2*bsize+63)//64
tmax=WORD_CAP//(2*base_words)
WORDS=(2*bsize+tmax.bit_length()+63)//64
CAP=WORD_CAP//WORDS
assert (WORDS,CAP,P)==(114,31576,27511)

assert N%p and gcd(F*key[0],p)==1 and B>p
squares={x*x%p for x in range(p)}
ok=tuple(u for u in range(1,p) if all(x in squares for x in paired(F*key[0]*u,p)))
assert ok==(1,2,8,16,22,27,34,39,45,53,59,60)

alpha=g*N*pow(F*key[0],-1,p)%p
beta=13*H*F*key[0]%p
const1,const2=sigma%p,(sigma+52*A)%p
assert (alpha,beta,const1,const2)==(9,49,13,17)
for u in range(1,p):
    R61=alpha*pow(u,-1,p)-beta*u
    assert paired(F*key[0]*u,p)==((const1-R61*R61)%p,(const2-R61*R61)%p)
assert all(all(paired(F*key[0]*u,p)) for u in ok)
print("B31_GATE",[(u,paired(F*key[0]*u,p)) for u in ok],flush=True)
parts=sorted(row for row in unresolved if row[:2]==key)
assert tuple((r[2],r[3]) for r in parts)==tuple((j,side) for j in (1,2,3) for side in (1,17))

def selected_count(n,mask,period):
    return sum(1+(n-1-off)//period for off in mask if off<n)

def raw_mask(row):
    s,i,j,side,a,b,n=row
    assert (s,i)==key and gcd(b,P)==1 and B<=a<=a+b*(n-1)<B**2
    mask=tuple(x for x in range(P) if F*s*(a+b*x)%11 in read11
               and F*s*(a+b*x)%41 in read41 and (a+b*x)%p in ok)
    assert len(mask)==WIDTH
    crt=set()
    for old in after[key]:
        if old[:4]!=row[:4]: continue
        for u in ok:
            term=intersect_class(*old[-3:],u,p)
            if term: crt.add(term)
    assert crt=={(a+b*x,P*b,1+(n-1-x)//P) for x in mask if x<n}
    return mask

def geometries(period,width):
    d=2
    while width*d+2<=CAP:
        c=min(width*d+1,CAP-width*d-1)
        yield period*d*c,d,c
        d*=2

shapes=tuple(geometries(P,WIDTH))
span,best,c0=max(shapes)
jobs=[]
labels={}
for row in parts:
    s,i,j,side,a,b,n=row
    mask=raw_mask(row)
    labels[j,side]=(a,b,n,mask)
    jobs0=[]
    off=0
    while n-off>span:
        take=span if n-off>=span+P*best else span-P*best
        jobs0.append((side,j,off,a+b*off,b,take,best,mask))
        off+=take
    rem=n-off
    d=next(d for _,d,c in shapes if 1<=rem//(P*d)<=c)
    jobs0.append((side,j,off,a+b*off,b,rem,d,mask))
    end=0
    for _,_,offset,start,step,length,_,_ in jobs0:
        assert offset==end and offset%P==0 and start==a+b*offset and step==b
        end+=length
    assert end==n
    jobs.extend(jobs0)

assert len({x[:3] for x in jobs})==len(jobs)
expected_counts={(j,side):selected_count(n,m,P) for (j,side),(a,b,n,m) in labels.items()}
assert sum(expected_counts.values())==3140179036
groups=defaultdict(list)
for job in jobs: groups[job[6],job[5]//(P*job[6])].append(job)
batches=[]
for geometry,group in sorted(groups.items(),reverse=True):
    left=[job for job in group if job[0]==1]
    right=[job for job in group if job[0]==17]
    paired_n=min(len(left),len(right))
    batches.extend(tuple(x) for x in zip(left[:paired_n],right[:paired_n]))
    more=left[paired_n:]+right[paired_n:]
    batches.extend(tuple(more[k:k+2]) for k in range(0,len(more),2))
assert sorted(x[:3] for b in batches for x in b)==sorted(x[:3] for x in jobs)
cross=[batch for batch in batches if len({job[0] for job in batch})>1]
assert cross and all(left[7]!=right[7] for left,right in cross)
assert (len(jobs),len(batches),len(cross))==(16,8,8)

# Compare the exact window burden before and after the additional gate.
def count_windows(raw_length,period,width):
    dims=tuple(geometries(period,width))
    maximum,D,cmax=max(dims)
    count=0
    remaining=raw_length
    while remaining>maximum:
        size=maximum if remaining>=maximum+period*D else maximum-period*D
        assert size>0
        remaining-=size
        count+=1
    assert any(1<=remaining//(period*D)<=c for _,D,c in dims)
    return count+1
prior_windows=[count_windows(r[-1],451,80) for r in parts]
assert prior_windows==[32,32,4,4,1,1] and sum(prior_windows)==74
print("B31_PR_CONTEXT",sum(prior_windows),len(jobs),flush=True)
print("B31_PLAN",P,WIDTH,WORDS,CAP,best,c0,span,expected_counts,len(jobs),
      len(batches),len(cross),flush=True)

# The pinned 17/19 all-depth ledger is a different projection than the new 61 mask.
stride_path=split_file.with_name("D13_fixed_U_qp2_stride_saturation.zip")
stride_bytes=stride_path.read_bytes()
assert sha256(stride_bytes).hexdigest()=="0b6147be7a918606ff1a67396cb55fc1ac285f8abe243a54bccd77ec60836461"
with ZipFile(BytesIO(stride_bytes)) as archive:
    stride_source=archive.read("verify_qp2_stride_saturation.py").decode()
audit_scope=dict(globals())
exec(stride_source[stride_source.index("\ndef vp("):],audit_scope)
exact_ledger=audit_scope["exact_ledger"]
preclosed={(3281,29),(13073,29),(3281,32),(13073,32),(6529,30),(13073,30)}
remaining=set(exact_ledger)-preclosed
old_total=sum(exact_ledger[k][1][2] for k in remaining)
old_cut=exact_ledger[key][1][2]
assert len(remaining)==11 and key in remaining
assert old_total==1167968958272 and old_cut==15962576823
assert old_cut==sum(row[-1] for row in after[key])
print("B31_LEDGER",old_total,old_cut,old_total-old_cut,flush=True)
if "--plan-only" in options: sys.exit(0)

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
    side,j,offset,a,b,n,d,mask=job
    s=key[0]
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
        print("ACTUAL_B31_HIT",s,j,offset+r,ell,e,R0>0,isq(L2),isq(M2),flush=True)
        assert not (R0>0 and isq(L2) and isq(M2))

def native_group(batch):
    d=batch[0][6]
    c=batch[0][5]//(P*d)
    assert all(job[6]==d and job[5]//(P*d)==c for job in batch)
    maxden=max(d,WIDTH*d//2,WIDTH*d*d//2+d//4,d//2+d*(c-1))
    assert maxden<B and WORDS*(WIDTH*d+1+c)<=WORD_CAP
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

for (j,side),(a,b,n,mask) in sorted(labels.items()):
    size=5*P+691
    direct=direct_small(modulus,a,b,size,P,mask)
    lines,_,_,_=measured(batch_binary,batch_input(modulus,P,2,WIDTH,[(a,b,size,mask)]))
    got,_=read_batch(lines,modulus,1)
    assert got==[direct] and not direct[2]
    print("B31_PREFIX",j,side,direct[0],hd(direct[1]),flush=True)

expected_windows=[[[235944960,"db414a05dd6d06c780b85f854b65f14846af3d64b26a4d3a9dbac2e28d73e8cc"],[235944960,"f4bf190e0868a8001c78a01d7298323de240292babd97d91ee078ac7e68348d5"]],[[235944960,"669095e643e00e29bd732c549bf535c95f022c098b9e70fe4953158cece1e4bf"],[235944960,"bdbb313ab45a28f93912132392b67a54acfb1129f8f819fafcb7c47963d24747"]],[[235944960,"ad2cb4f9de528a97d5aa7e7c390f3c3c7ff0fdb6abd68778ef31361e5de5e5e4"],[235944960,"1bf8e461b0a8ce1d1edf3a0ae6b5c7d01044b1f39ba5e518168eaafee436f5e5"]],[[235944960,"030d47510b313445ae041333904d167a886fa8dcde287e0dfaf63cc4b8f81233"],[235944960,"f5cba9b274ac6728842db4cdb88ecaff948ba2605aa24701b1ed1c6032097879"]],[[235944960,"5790f866fa80bb0ab028f237f624b6f184ad13ab901dbddd17892d32036d8407"],[235944960,"5c61865f4b9b98f69eb0e209728f6f4be85f87fe66b9e906b670845ca8eb2474"]],[[217827418,"f5de8799f5bd632e606f1f98156370472900331ba1c91741dc40d005265c3cba"],[217827415,"79aa58534495b44dd22476ede7135856024d40a6d92033ddd2ee78f5e9a245ba"]],[[155283577,"8bc716ae38195e312156786a4a91a6a5a805a14eb7a8274b2076617762a155a0"],[155283578,"5c03ba8ac9cd281c33a9d010c0e59ff69cb54de49bd5d9e1117e0695a7d6679e"]],[[17253723,"1ec165203053139292c08a037b33e82bf8f27cd41e99704318d3a7456c63ae93"],[17253725,"3f8bc005e779765d995f46981506cbe319ed96095e3c2824a385714e009201cc"]]]
merged=[]
ac=[0,0,0]
bc=[0,0,0]
rss1=cpu1=wall1=0
max_words=0
for idx,batch in enumerate(batches):
    result,w,rss,cpu,wall=native_group(batch)
    assert [(r[0],hd(r[1])) for r in result]==[tuple(x) for x in expected_windows[idx]]
    merged+=list(zip(batch,result))
    for t in range(3):
        ac[t]+=w[t]
        bc[t]+=w[t]*len(batch)
    max_words=max(max_words,WORDS*w[5])
    rss1=max(rss1,rss)
    cpu1+=cpu
    wall1+=wall
    print("B31_BATCH",idx,tuple(job[:3] for job in batch),
          tuple((x[0],hd(x[1]),gcd(x[1],modulus),len(x[2])) for x in result),
          w,rss,round(cpu,4),round(wall,3),flush=True)

totals={addr:[0,1] for addr in labels}
for (side,j,*_),r in merged:
    totals[j,side][0]+=r[0]
    totals[j,side][1]=totals[j,side][1]*r[1]%modulus
    assert not r[2]
assert {k:t[0] for k,t in totals.items()}==expected_counts
whole_residue=1
for v in totals.values():
    assert gcd(v[1],modulus)==1
    whole_residue=whole_residue*v[1]%modulus
assert gcd(whole_residue,modulus)==1
assert hd(whole_residue)=="39dbd9440f91c1fc952d0ba15f9d5b6536d745a4047e4d454d41adc9789f79f4"
assert ac==[61,100,511652] and bc==[122,200,1023304] and max_words==3502308
print("B31_PRODUCT",sum(expected_counts.values()),hd(whole_residue),
      {k:(v[0],hd(v[1])) for k,v in sorted(totals.items())}, ac,bc,max_words,
      rss1,round(cpu1,4),round(wall1,3),flush=True)
compare=merged if "--compare" in options else [
    (job,ans) for job,ans in merged if job[:3] in {x[:3] for x in cross[0]}]
cpu0=wall0=rss0=0
for job,ans in compare:
    comparison,w,rss,cpu,wall=old(job)
    assert ans==comparison,(job[:3],hd(ans[1]),hd(comparison[1]))
    assert w[0]==geometry_counts(job[6],job[5]//(P*job[6]))[0]
    cpu0+=cpu
    wall0+=wall
    rss0=max(rss0,rss)
print("B31_OLD_AGREEMENT",len(compare),rss0,round(cpu0,4),round(wall0,3),flush=True)
print("B31_CLOSED",key,sum(expected_counts.values()),old_cut,old_total-old_cut,flush=True)
