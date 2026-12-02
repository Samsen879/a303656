#!/usr/bin/env python3
"""Exact low qp2 products for (769,32), with translated seeds."""
from collections import defaultdict
from hashlib import sha256
from io import BytesIO
from math import gcd, isqrt
from pathlib import Path
from subprocess import run
from zipfile import ZipFile
import sys

if len(sys.argv)<6:
    raise SystemExit("usage: verify.py periodic.zip split.zip legacy periodic batch [--compare] [--plan-only] [--seed-worker=PATH] [--transport-control] [--tile35-plan]")
periodic_file,split_file,legacy_binary,periodic_binary,batch_binary=(Path(x).resolve() for x in sys.argv[1:6])
options=set(sys.argv[6:])
seed_options={x for x in options if x.startswith("--seed-worker=")}
assert len(seed_options)<=1
assert options-seed_options<={"--compare","--plan-only","--transport-control","--tile35-plan"}
seed_binary=Path(next(iter(seed_options)).split("=",1)[1]).resolve() if seed_options else None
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

keys=((769,32),)
modulus=res[32]
assert modulus.bit_length()==3557 and orders[32]==7344
gate=61
P=11*41*gate
WIDTH=960
WORD_CAP=112491*32
bsize=modulus.bit_length()
base_words=(2*bsize+63)//64
tmax=WORD_CAP//(2*base_words)
WORDS=(2*bsize+tmax.bit_length()+63)//64
CAP=WORD_CAP//WORDS
assert (WORDS,CAP,P)==(112,32140,27511)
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
    print("B32769_GATE",s,alpha,beta,L,M,ok[s],flush=True)

parts={k:sorted(row for row in unresolved if row[:2]==k) for k in keys}
assert [tuple((r[2],r[3]) for r in rows) for rows in parts.values()]==[((2,1),(3,1))]

def selected_count(n,mask,period):
    return sum(1+(n-1-off)//period for off in mask if off<n)

def raw_mask(row):
    s,i,j,side,a,b,n=row
    assert (s,i) in keys and gcd(b,P)==1 and B<=a<=a+b*(n-1)<B**2
    assert b%19 and N%19 and gcd(F*s,19)==1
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
assert (len(jobs),len(batches),len(cross))==(15,9,1)
assert expected_counts=={2:2950388025,3:327820884}
print("B32769_PLAN",P,WIDTH,WORDS,CAP,best,c0,span,expected_counts,len(jobs),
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
preclosed={(3281,29),(13073,29),(3281,32),(13073,32),(6529,30),(13073,30),(769,31),(6529,33),(13073,33),(769,33)}
remaining=set(exact_ledger)-preclosed
old_total=sum(exact_ledger[k][1][2] for k in remaining)
old_cuts={k:exact_ledger[k][1][2] for k in keys}
assert len(remaining)==7 and set(keys)<=remaining
assert old_total==1137449319629
assert old_cuts=={(769,32):12278905244}
print("B32769_LEDGER",old_total,old_cuts,old_total-sum(old_cuts.values()),flush=True)


# The old 19 gate has only unit-square cylinders; 17 is fixed along both rows.
s,i=keys[0]
assert exact_ledger[s,i][0]==19
divisions,terminal=projection_models[tuple(after[s,i])]
assert not terminal and len(divisions)==14 and all(m==19 for _,m in divisions)
ok19=tuple(u for u,_ in divisions)
joint={}
prior={}
for j,(s,side,a,b,n,mask) in sorted(labels.items()):
    count=old_count=0
    assert b%17==0 and all(x in {u*u%17 for u in range(1,17)}
                           for x in audit_scope["signature"](F*s*a,17)[1])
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
    assert 0<count<=min(expected_counts[j],old_count)
    joint[j]=count
    prior[j]=old_count
    print("B32769_JOINT19_61",j,side,expected_counts[j],old_count,count,flush=True)
assert sum(prior.values())==old_cuts[s,i]
assert joint=={2:2173970136,3:241552220}
assert prior=={2:11051014722,3:1227890522}
print("B32769_MOD19_UNITS",ok19,flush=True)

# Finite schedule comparison on the seven input-ledger pairs. This does not
# multiply any product. Each recipe uses a single flat periodic mask.
def recipe_shape(s,i,row,gates):
    _,_,j,side,a,b,n=row
    w,period=80,451
    assert gcd(b,period)==1
    for p in gates:
        assert p<B and gcd(F*s,p)==1 and gcd(period,p)==1
        allow=read_for(s,p)
        if not allow:
            return (0,0,0,0,0,0)
        if b%p:
            period*=p
            w*=len(allow)
        elif a%p not in allow:
            return (0,0,0,0,0,0)
    modbits=res[i].bit_length()
    min_words=(2*modbits+63)//64
    width_words=(2*modbits+(WORD_CAP//(2*min_words)).bit_length()+63)//64
    cap=WORD_CAP//width_words
    geometries0=[]
    d=2
    while w*d+2<=cap:
        c=min(w*d+1,cap-w*d-1)
        den=max(d,w*d//2,w*d*d//2+d//4,d//2+d*(c-1))
        if den<B:
            geometries0.append((period*d*c,d,c))
        d*=2
    if not geometries0:
        return (w,period,cap,-1,-1,-1)
    # A window of any admissible geometry includes at most one tail.
    max_any=max(base+period*d-1 for base,d,c in geometries0)
    lower=(n+max_any-1)//max_any
    span,d,c=max(geometries0)
    rest=n
    count=0
    while rest>span:
        size=span if rest>=span+period*d else span-period*d
        assert size>0
        rest-=size
        count+=1
    assert any(1<=rest//(period*d0)<=c0 for _,d0,c0 in geometries0)
    count+=1
    assert lower<=count
    return (w,period,cap,lower,count,count*w*(w+1))

recipes=((),(19,),(23,),(31,),(47,),(61,),(19,61),(47,61))
plans={}
for s,i in sorted(remaining):
    rows=sorted(row for row in unresolved if row[:2]==(s,i))
    assert rows
    plan={}
    for gates in recipes:
        answer=tuple(recipe_shape(s,i,row,gates) for row in rows)
        plan[gates]=answer
    plans[s,i]=plan
    summary={g:(sum(x[3] for x in a0),sum(x[4] for x in a0),sum(x[5] for x in a0))
             for g,a0 in plan.items() if all(x[3]>=0 for x in a0)}
    best_recipe=min(summary,key=lambda g:(summary[g][1],summary[g][2]))
    print("B32769_RECIPE",s,i,best_recipe,summary[best_recipe],summary.get((61,)),
          tuple(g for g in recipes if g not in summary),flush=True)
out35=plans[769,35]
assert all(x[3]==-1 and x[0]*2+2>x[2] for x in out35[47,61])

assert sum(x[3] for x in out35[(61,)])==289 and sum(x[4] for x in out35[(61,)])==290
print("B32769_WIDE35",out35[(61,)],out35[47,61],flush=True)
print("B32769_SELECTED_RECIPES",
      [(g,plans[769,32][g]) for g in ((19,),(61,),(19,61),(47,61))],flush=True)

if "--tile35-plan" in options:
    # Diagnostic tiled 47/61 comparison for the untested 21879-bit block.
    s,i=769,35
    p47=47
    period=451*61*p47
    vals=read_for(s,p47)
    assert len(vals)==12
    cap=5262
    w=960
    options35=[]
    d=2
    while w*d+2<=cap:
        c=min(w*d+1,cap-w*d-1)
        options35.append((period*d*c,d,c))
        d*=2
    span35,d35,c35=max(options35)
    all_count=0
    nwindows=0
    nw=[]
    for row in sorted(r for r in unresolved if r[:2]==(s,i)):
        _,_,j,side,a,b,n=row
        assert gcd(b,period)==1
        raw61=tuple(off for off in range(P) if F*s*(a+b*off)%11 in read11
            and F*s*(a+b*off)%41 in read41 and (a+b*off)%61 in ok[s])
        assert len(raw61)==960
        count=0
        shifted=set()
        invert=pow(b*P,-1,p47)
        for u in vals:
            sub={off+P*((u-a-b*off)*invert%p47) for off in raw61}
            assert len(sub)==960 and shifted.isdisjoint(sub)
            shifted.update(sub)
            count+=selected_count(n,sorted(sub),period)
        assert len(shifted)==11520
        assert count==selected_count(n,sorted(shifted),period)
        tail=n
        count_win=1
        while tail>span35:
            tail-=span35 if tail>=span35+period*d35 else span35-period*d35
            count_win+=1
        assert any(1<=tail//(period*d0)<=c0 for _,d0,c0 in options35)
        nw.append(count_win)
        nwindows+=12*count_win
        all_count+=count
        print("B32769_35_TILE_PHASE",j,side,n,count,count_win,flush=True)
    assert nw==[6,1,1] and nwindows==96
    print("B32769_35_TILES",vals,period,options35,nwindows,nwindows*w*(w+1),all_count,flush=True)
    sys.exit(0)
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
        print("ACTUAL_B32769_HIT",s,j,offset+r,ell,e,R0>0,isq(L2),isq(M2),flush=True)
        assert not (R0>0 and isq(L2) and isq(M2))

def native_group(batch,use_transport=True):
    d=batch[0][6]
    c=batch[0][5]//(P*d)
    assert all(job[6]==d and job[5]//(P*d)==c for job in batch)
    maxden=max(d,WIDTH*d//2,WIDTH*d*d//2+d//4,d//2+d*(c-1))
    assert maxden<B and WORDS*(WIDTH*d+1+c)<=WORD_CAP
    lanes=[(a,b,n,mask) for _,_,_,a,b,n,_,mask in batch]
    transport=False
    if seed_binary is not None and use_transport and len(batch)==2:
        x,y=batch
        if x[1]==y[1]:
            assert x[4]==y[4] and x[7]==y[7]
            shift,remainder=divmod(y[3]-x[3],P*d*x[4])
            if remainder==0 and WIDTH<shift and shift+WIDTH<B:
                transport=True
    payload=batch_input(modulus,P,d,WIDTH,lanes)
    if transport:
        lines,rss,cpu,wall=measured(seed_binary,payload,"--transport-seed")
    else:
        lines,rss,cpu,wall=measured(batch_binary,payload)
    results,stats=read_batch(lines,modulus,len(batch))
    p,iv,kern,inp=geometry_counts(d,c)
    t=int(transport)
    assert stats[:7]==(p+t,iv+t,kern+t*(2*WIDTH+1),p*len(batch)+t,
                       inp*len(batch)+t*(3*WIDTH+2),
                       max(WIDTH*d+1+c,t*(3*WIDTH+2)),
                       WIDTH*(WIDTH+1)*(len(batch)-t))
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
    print("B32769_PREFIX",s,j,side,direct[0],hd(direct[1]),flush=True)

if "--transport-control" in options:
    assert seed_binary is not None
    batch=next(b for b in batches if len(b)==2 and all(x[1]==2 for x in b))
    result,w,rr,ct,elapsed=native_group(batch)
    direct0=tuple(old(job)[0] for job in batch)
    assert tuple(result)==direct0
    assert [hd(x[1]) for x in result]==[
        "f0030196c8f6cbcbf8cc866cf4ef8a6550fb42cafe3e4058da258d0a89c1819d",
        "91ff8b2058a50672318b17f0188ea927e03b42f88ead5bd0d46fb83289c8823b"]
    assert w[6]==922560
    print("B32769_TRANSPORT_CONTROL",tuple(x[:3] for x in batch),w,flush=True)
    sys.exit(0)

expected_windows=[[[235944960,"880bbf04884c21d6a46ed27653cca95387cfb84a77c8d4ec7e62da6b0ae2b9db"],[235944960,"28acf8ae036237a1dd4f01d34dbeedf64da3a9eeaa69214010e8b7727a5b1ab0"]],[[235944960,"f0030196c8f6cbcbf8cc866cf4ef8a6550fb42cafe3e4058da258d0a89c1819d"],[235944960,"91ff8b2058a50672318b17f0188ea927e03b42f88ead5bd0d46fb83289c8823b"]],[[235944960,"5430c870b81d2d74c2a07c6c229229895a5fcbf6fcf7a8f4e1d6423b8e080feb"],[235944960,"0069b3fecfa747d5dec567196156caee738c39914a3baa897622741d052c1e09"]],[[235944960,"adbcd2b93f10268686b2ae4f9dfc4ef76e241767534ddc32af2940cbd7227edc"],[235944960,"f8489ba100c06da9477ef42e543ef6a102f2e046acd7751185fcfc6c5e1f24d1"]],[[235944960,"c522fb59b1aac403609223ac4c13419f795fb3d5deeabc3446543cf1dbebec37"],[235944960,"72ab8efd4f4018e4e579cc1cbcfa604f27c2a9f648b82aa85c71c0e4fb4b2e04"]],[[235944960,"cf0ff4b80513d10370d77e065338a05a5ac1dfb1cc22a605e367257025d97aa2"],[235944960,"e380fd2a9aa8d6013666f60a129a609e7b3cf12e8906b680d9d0e0bfbcf4749a"]],[[235944960,"3af646d351598e650ce103ab03bfaabd2a2cc5b16b6419f2c039fd785855c2f2"]],[[119048505,"ccf144f490966df6725a154f87b819909e7905e5184ec803b7ca00166755188c"]],[[91875924,"446edcd8187323f109ac5b027c4997f6db1f266b978036dd6e194ecb5ff665bf"]]]
merged=[]
ac=[0,0,0]
bc=[0,0,0]
rss1=cpu1=wall1=0
max_words=0
seed_factors=0
for idx,batch in enumerate(batches):
    result,w,rss,cpu,wall=native_group(batch)
    assert [(r[0],hd(r[1])) for r in result]==[tuple(x) for x in expected_windows[idx]]
    merged+=list(zip(batch,result))
    seed_factors+=w[6]
    for t in range(3):
        ac[t]+=w[t]
        bc[t]+=geometry_counts(batch[0][6],batch[0][5]//(P*batch[0][6]))[t]*len(batch)
    max_words=max(max_words,WORDS*w[5])
    rss1=max(rss1,rss)
    cpu1+=cpu
    wall1+=wall
    print("B32769_BATCH",idx,tuple(job[:3] for job in batch),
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
assert hd(whole_residue)=="0fa80df21f445821f0fa83e19cfc5db9bc1e8fc72a62572cb21cdc3f34442963"
assert {j:hd(v[1]) for j,v in totals.items()}=={
    2:"8b16588d855cb2421ed0bbd28b7aef278d3ff4619dd3bae42176b756f643f507",
    3:"69b827b05fe2d9b07b85baecdbf9a65cc56083dc47ebbd191a24022a9044056b"}
assert bc==[119,194,1040098] and max_words==3440864
assert (ac,seed_factors)==([76,121,617679],9225600) if seed_binary else (
    ac,seed_factors)==([71,116,608074],13838400)
print("B32769_SEEDS",seed_factors,len(jobs)*WIDTH*(WIDTH+1),flush=True)
print("B32769_PRODUCT",sum(expected_counts.values()),hd(whole_residue),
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
print("B32769_OLD_AGREEMENT",len(compare),rss0,round(cpu0,4),round(wall0,3),flush=True)
print("B32769_CLOSED",keys,sum(expected_counts.values()),sum(old_cuts.values()),old_total-sum(old_cuts.values()),flush=True)
