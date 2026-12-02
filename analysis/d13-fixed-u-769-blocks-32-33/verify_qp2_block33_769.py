#!/usr/bin/env python3
"""Exact low qp2 block-33 products for the remaining s=769 pair."""
from collections import defaultdict
from hashlib import sha256
from io import BytesIO
from math import gcd, isqrt
from pathlib import Path
from subprocess import run
from zipfile import ZipFile
import sys

if len(sys.argv)<6:
    raise SystemExit("usage: verify.py periodic.zip split.zip legacy periodic batch [--compare] [--plan-only] [--seed-worker=PATH] [--seed-only]")
periodic_file,split_file,legacy_binary,periodic_binary,batch_binary=(Path(x).resolve() for x in sys.argv[1:6])
options=set(sys.argv[6:])
seed_options={x for x in options if x.startswith("--seed-worker=")}
assert len(seed_options)<=1
assert options-seed_options<={"--compare","--plan-only","--seed-only"}
seed_binary=Path(next(iter(seed_options)).split("=",1)[1]).resolve() if seed_options else None
assert "--seed-only" not in options or seed_binary is not None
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

keys=((769,33),)
modulus=res[33]
assert modulus.bit_length()==4074 and orders[33]==8208
gate=61
P=11*41*gate
WIDTH=960
WORD_CAP=112491*32
bsize=modulus.bit_length()
base_words=(2*bsize+63)//64
tmax=WORD_CAP//(2*base_words)
WORDS=(2*bsize+tmax.bit_length()+63)//64
CAP=WORD_CAP//WORDS
assert (WORDS,CAP,P)==(128,28122,27511)
assert N%gate and g%gate and H%gate and B>gate

def read_for(s,p):
    assert gcd(F*s,p)==1
    sq={x*x%p for x in range(p)}
    return tuple(u for u in range(1,p) if all(x in sq for x in paired(F*s*u,p)))

ok={s:read_for(s,gate) for s,_ in keys}
reference=(1,2,8,16,22,27,34,39,45,53,59,60)
assert read_for(769,gate)==reference
for s,_ in keys:
    assert set(ok[s])=={769*u*pow(s,-1,gate)%gate for u in reference}
    alpha=g*N*pow(F*s,-1,gate)%gate
    beta=13*H*F*s%gate
    L,M=sigma%gate,(sigma+52*A)%gate
    for u in range(1,gate):
        t=alpha*pow(u,-1,gate)-beta*u
        assert paired(F*s*u,gate)==((L-t*t)%gate,(M-t*t)%gate)
    assert all(all(paired(F*s*u,gate)) for u in ok[s])
    print("B33769_GATE",s,alpha,beta,L,M,ok[s],flush=True)

parts={k:sorted(row for row in unresolved if row[:2]==k) for k in keys}
assert [tuple((r[2],r[3]) for r in rows) for rows in parts.values()]==[((2,1),(3,1))]

def selected_count(n,mask,period):
    return sum(1+(n-1-off)//period for off in mask if off<n)

def raw_mask(row):
    s,i,j,side,a,b,n=row
    assert (s,i) in keys and gcd(b,P)==1 and B<=a<=a+b*(n-1)<B**2
    assert b%19==0 and N%19 and gcd(F*s,19)==1
    q19=paired(F*s*a,19)
    assert all(x in {u*u%19 for u in range(1,19)} for x in q19)
    mask=tuple(x for x in range(P) if F*s*(a+b*x)%11 in read11
               and F*s*(a+b*x)%41 in read41 and (a+b*x)%gate in ok[s])
    assert len(mask)==WIDTH
    crt=set()
    for old_line in after[s,i]:
        if old_line[:4]!=row[:4]: continue
        for u in ok[s]:
            term=intersect_class(*old_line[-3:],u,gate)
            if term: crt.add(term)
    assert crt=={(a+b*x,P*b,1+(n-1-x)//P) for x in mask if x<n}
    return mask

def geometries(period,width):
    d=2
    while width*d+2<=CAP:
        c=min(width*d+1,CAP-width*d-1)
        yield period*d*c,d,c
        d*=2

def schedule(n,period,width):
    shapes=tuple(geometries(period,width))
    span,best,c0=max(shapes)
    off=0
    windows=[]
    while n-off>span:
        take=span if n-off>=span+period*best else span-period*best
        assert take>0
        windows.append((off,take,best))
        off+=take
    rem=n-off
    d=next(d for _,d,c in shapes if 1<=rem//(period*d)<=c)
    windows.append((off,rem,d))
    return windows

span,best,c0=max(geometries(P,WIDTH))
jobs=[]
labels={}
for rows in parts.values():
    for row in rows:
        s,i,j,side,a,b,n=row
        mask=raw_mask(row)
        labels[j]=(s,side,a,b,n,mask)
        windows=schedule(n,P,WIDTH)
        end=0
        for offset,length,d in windows:
            assert offset==end and offset%P==0
            jobs.append((s,j,offset,a+b*offset,b,length,d,mask))
            end+=length
        assert end==n
assert len({x[:3] for x in jobs})==len(jobs)
expected_counts={j:selected_count(n,m,P) for j,(s,side,a,b,n,m) in labels.items()}
groups=defaultdict(list)
for job in jobs: groups[job[6],job[5]//(P*job[6])].append(job)
batches=[]
for geometry,group in sorted(groups.items(),reverse=True):
    left=[job for job in group if job[1]==2]
    right=[job for job in group if job[1]==3]
    paired_n=min(len(left),len(right))
    batches.extend(tuple(x) for x in zip(left[:paired_n],right[:paired_n]))
    more=left[paired_n:]+right[paired_n:]
    batches.extend(tuple(more[k:k+2]) for k in range(0,len(more),2))
assert sorted(x[:3] for b in batches for x in b)==sorted(x[:3] for x in jobs)
cross=[batch for batch in batches if len({job[1] for job in batch})>1]
assert cross and all(left[7]!=right[7] for left,right in cross)
baseline_counts={j:len(schedule(n,451,80)) for j,(s,side,a,b,n,m) in labels.items()}
assert (len(jobs),len(batches),len(cross))==(16,9,1)
assert expected_counts=={2:2639820847,3:293313428}
assert baseline_counts=={2:86,3:10}
print("B33769_PLAN",P,WIDTH,WORDS,CAP,best,c0,span,expected_counts,len(jobs),
      len(batches),len(cross),baseline_counts,flush=True)

# Check the complete previously counted 17/19 projection independently.
stride_path=split_file.with_name("D13_fixed_U_qp2_stride_saturation.zip")
stride_bytes=stride_path.read_bytes()
assert sha256(stride_bytes).hexdigest()=="0b6147be7a918606ff1a67396cb55fc1ac285f8abe243a54bccd77ec60836461"
with ZipFile(BytesIO(stride_bytes)) as archive:
    stride_source=archive.read("verify_qp2_stride_saturation.py").decode()
audit_scope=dict(globals())
projection_models={}
audit_scope["projection_models"]=projection_models
body=stride_source[stride_source.index("\ndef vp("):]
needle="\n    kept=0\n"
assert body.count(needle)==1
body=body.replace(needle,"\n    projection_models[tuple(rows)]=(tuple(divisions),tuple(terminal))\n    kept=0\n")
exec(body,audit_scope)
exact_ledger=audit_scope["exact_ledger"]
preclosed={(3281,29),(13073,29),(3281,32),(13073,32),(6529,30),(13073,30),(769,31),(6529,33),(13073,33)}
remaining=set(exact_ledger)-preclosed
old_total=sum(exact_ledger[k][1][2] for k in remaining)
old_cuts={k:exact_ledger[k][1][2] for k in keys}
assert len(remaining)==8 and set(keys)<=remaining
assert old_total==1142760433396
assert old_cuts=={(769,33):5311113767}
print("B33769_LEDGER",old_total,old_cuts,old_total-sum(old_cuts.values()),flush=True)


# Independently recover the joint projection and its per-phase counts.
joint={}
prior={}
terminal_hits=[]
s,i=keys[0]
assert exact_ledger[s,i][0]==17
divisions,terminal=projection_models[tuple(after[s,i])]
for j,(s,side,a,b,n,mask) in sorted(labels.items()):
    count=old_count=0
    tested=accepted17=0
    for row in after[s,i]:
        if row[:4]!=(s,i,j,side):
            continue
        start,step,number=row[-3:]
        for u,m in divisions:
            branch=intersect_class(start,step,number,u,m)
            if branch:
                old_count+=branch[2]
                count+=sum(x[2] for v in ok[s]
                           if (x:=intersect_class(*branch,v,gate)))
        for u,m in terminal:
            branch=intersect_class(start,step,number,u,m)
            if not branch:
                continue
            ell,_,num_terms=branch
            assert num_terms==1
            e=F*s*ell
            assert EL<=e<=EU
            numerator=sigma*e*e-(g*N-13*H*e*e)**2
            assert numerator>0
            d17=audit_scope["vp"](numerator,17)
            digit=numerator//17**d17%17
            accepted=d17%2==0 and audit_scope["square0"](digit,17)
            old_count+=int(accepted)
            if ell%gate in ok[s]:
                count+=int(accepted)
                tested+=1
                accepted17+=int(accepted)
                assert gcd(ell,modulus)==1
                terminal_hits.append((j,ell,d17,digit,int(accepted)))
    assert 0<count<=min(expected_counts[j],old_count)
    joint[j]=count
    prior[j]=old_count
    print("B33769_JOINT17_61",j,side,expected_counts[j],old_count,count,
          len(divisions),len(terminal),tested,accepted17,flush=True)
assert sum(prior.values())==old_cuts[s,i]
assert (len(divisions),len(terminal),len(terminal_hits))==(54,2,18)
assert joint=={2:940328338,3:104480943} and prior=={2:4780002405,3:531111362}
assert [x for x in terminal_hits if x[-1]]==[(2,525759902091904897,8,2,1)]
assert (3,526391039606901697,8,6,0) in terminal_hits
print("B33769_TERMINAL",tuple(terminal_hits),flush=True)
if "--plan-only" in options: sys.exit(0)

wrapper='''import sys
from resource import RUSAGE_CHILDREN, getrusage
from subprocess import run
run(sys.argv[1:],check=True)
u=getrusage(RUSAGE_CHILDREN)
print("MEASURE",u.ru_maxrss,u.ru_utime+u.ru_stime,file=sys.stderr)
'''
assert sys.platform.startswith("linux")
def measured(binary,payload,*args):
    t=perf_counter()
    child=run([sys.executable,"-c",wrapper,str(binary),*args],input=payload,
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
        print("ACTUAL_B33769_HIT",s,j,offset+r,ell,e,R0>0,isq(L2),isq(M2),flush=True)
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

for j,(s,side,a,b,n,mask) in sorted(labels.items()):
    size=5*P+691
    direct=direct_small(modulus,a,b,size,P,mask)
    lines,_,_,_=measured(batch_binary,batch_input(modulus,P,2,WIDTH,[(a,b,size,mask)]))
    got,_=read_batch(lines,modulus,1)
    assert got==[direct] and not direct[2]
    print("B33769_PREFIX",s,j,side,direct[0],hd(direct[1]),flush=True)

def verify_seed_transport():
    batch=next(group for group in batches if len(group)==2 and all(x[1]==2 for x in group))
    x,y=batch
    assert x[6]==y[6]==16 and x[5]==y[5]==span
    assert x[4]==y[4] and x[7]==y[7]
    step=P*x[6]*x[4]
    shift,rem=divmod(y[3]-x[3],step)
    assert not rem and shift==12761 and WIDTH<shift<shift+WIDTH<B
    ordinary,ow,orss,ocpu,owall=native_group(batch)
    lanes=[(a,b,n,mask) for _,_,_,a,b,n,_,mask in batch]
    lines,trss,tcpu,twall=measured(seed_binary,batch_input(modulus,P,x[6],WIDTH,lanes),
                                  "--transport-seed")
    transported,tw=read_batch(lines,modulus,2)
    assert transported==ordinary
    assert [hd(y[1]) for y in transported]==[
        "8d441a5bbba0032b64cc667c0e3167cf9b375e1a049c4589eac521554295cabe",
        "e6e44e2bef21535c832d579b167f6f9b64f7fd0a003add7cea482b9d50e8273c"]
    assert ow==(8,13,66804,16,191224,28122,1845120,0)
    assert tw==(9,14,68725,17,194106,28122,922560,0)
    print("B33769_SEED_TRANSFER",tuple(z[:3] for z in batch),shift,
          [(row[0],hd(row[1])) for row in transported],ow,tw,
          orss,trss,round(ocpu,4),round(tcpu,4),round(owall,3),round(twall,3),flush=True)

if seed_binary is not None:
    verify_seed_transport()
if "--seed-only" in options:
    sys.exit(0)

expected_windows=[[[196008960,"a79772667275e5f6292dec5d24b0c6af98bb6dead7fe8f5add8805a1f86d4e1b"],[196008960,"5128924343526713cff26d881b84311528e1857d778f7ea4664f9b4cf2002c13"]],[[196008960,"8d441a5bbba0032b64cc667c0e3167cf9b375e1a049c4589eac521554295cabe"],[196008960,"e6e44e2bef21535c832d579b167f6f9b64f7fd0a003add7cea482b9d50e8273c"]],[[196008960,"b01f6fd6fcdd14b51c0320c4c3c04f7f72ede049bb67ecbcd4ab3be1c7189abb"],[196008960,"98171b8d6165808d81fa65f1248c65259c16b06d05cd4aec2505279fa377e80b"]],[[196008960,"51936ef1f81cbbdb8d8fffac855bd132265ab40a18c6edb3d30185e7d589032b"],[196008960,"5a710aac5d52f3c532a080be790dff201d7c051bbe76c4792df92d31031b683c"]],[[196008960,"d7ce269bb67fb0e7c45752a7e699d2e0ba6d447d0f4f228dfa7c5db790353ea0"],[196008960,"07b0d9474bbe5dc03789a5879117568d636f13cbf88066b13ddedf4b9718e069"]],[[196008960,"a27f2bd4486d0e65651d55d0027e7057a2c33e438b7bb412abf1b1194bcaa687"],[196008960,"63350723c88297a42196f6cefa5e188216e950c764bdb93d22bae75ce8939116"]],[[196008960,"c959912f917e2c50b049023b3af9d498a654f769381b59c184eb9b4c09faa8f7"],[196008960,"3a5220c80ccb9b42e2479ddd1ef1c697b041eecd671b241389d852e204e567bf"]],[[97304468,"eadc3baddedec9b7b8392f63879dde56d1b13ca0cd5f1c758ceeac075bfd4cb3"]],[[91704367,"b8aa8731bb0d08bc309e670ca10639daa117dc02fe6c05a3e1abc066e362c7b8"]]]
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
    print("B33769_BATCH",idx,tuple(job[:3] for job in batch),
          tuple((x[0],hd(x[1]),gcd(x[1],modulus),len(x[2])) for x in result),
          w,rss,round(cpu,4),round(wall,3),flush=True)

totals={addr:[0,1] for addr in labels}
for (s,j,*_),r in merged:
    totals[j][0]+=r[0]
    totals[j][1]=totals[j][1]*r[1]%modulus
    assert not r[2]
assert {k:t[0] for k,t in totals.items()}==expected_counts
whole_residue=1
for v in totals.values():
    assert gcd(v[1],modulus)==1
    whole_residue=whole_residue*v[1]%modulus
assert gcd(whole_residue,modulus)==1
assert hd(whole_residue)=="d45695bcc90499d1326495b315490335e93ae125bdc8cdbf187c11e8866fe218"
assert {j:hd(v[1]) for j,v in totals.items()}=={
    2:"4f5415d72ab4d4fcbab397f085df51138905f75319ea9ad9885248ee73eb7eea",
    3:"751b43d4215cae218fdebae0d73790d4706b165fa0b4f2295c91f37da8e6f1a3"}
assert ac==[70,115,562498] and bc==[126,206,1030126] and max_words==3599616
print("B33769_PRODUCT",sum(expected_counts.values()),hd(whole_residue),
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
print("B33769_OLD_AGREEMENT",len(compare),rss0,round(cpu0,4),round(wall0,3),flush=True)
print("B33769_CLOSED",keys,sum(expected_counts.values()),sum(old_cuts.values()),old_total-sum(old_cuts.values()),flush=True)
