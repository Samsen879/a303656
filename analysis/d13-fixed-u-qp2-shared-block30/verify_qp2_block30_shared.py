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

p19=19
P=11*41
WIDTH=80
keys=((6529,30),(13073,30))
modulus=res[30]
bits=modulus.bit_length()
assert bits==1351
# The previous block-29 peak packed-input coefficient bound, in 64-bit words.
WORD_CAP=112491*32
# 16 bounds the bitlength of a convolution overlap under this cap.
WORDS=(2*bits+16+63)//64
CAP=WORD_CAP//WORDS
assert WORDS==43 and CAP.bit_length()<=17
assert (CAP//2+1).bit_length()<=16
powers=[]
d=2
while WIDTH*d+2<=CAP:
    powers.append(d)
    d*=2

def c_limit(d):
    return min(WIDTH*d+1,CAP-WIDTH*d-1)
best=max(powers,key=lambda d:P*d*c_limit(d))
span=P*best*c_limit(best)
assert best==512
assert WORDS*(WIDTH*best+1+c_limit(best))<=WORD_CAP

def selected_count(n,mask,period):
    return sum(1+(n-1-off)//period for off in mask if off<n)

def masks(row):
    s,i,j,side,a,b,n=row
    assert i==30 and gcd(b,P)==1 and N%p19 and gcd(F*s,p19)==1
    assert b%p19==0 and B<=a<=a+b*(n-1)<B**2
    sq={r*r%p19 for r in range(1,p19)}
    assert all(v in sq for v in paired(F*s*a,p19))
    mask=tuple(x for x in range(P) if
               F*s*(a+b*x)%11 in read11 and F*s*(a+b*x)%41 in read41)
    assert len(mask)==WIDTH
    expected={old[-3:] for old in after[s,i] if old[:4]==row[:4]}
    assert expected=={(a+b*x,P*b,1+(n-1-x)//P) for x in mask if x<n}
    return mask

parts={k:sorted(x for x in unresolved if x[:2]==k) for k in keys}
assert [tuple((r[2],r[3]) for r in rows) for rows in parts.values()]==[
    ((1,1),(2,1),(3,1)),((1,17),(2,17),(3,17))]
jobs=[]
for key,rows in parts.items():
    for row in rows:
        s,i,j,side,a,b,n=row
        mask=masks(row)
        off=0
        lane=[]
        while n-off>=span+P*best:
            lane.append((s,j,off,a+b*off,b,span,best,mask))
            off+=span
        size=n-off
        d=next(d for d in powers if 1<=size//(P*d)<=c_limit(d))
        lane.append((s,j,off,a+b*off,b,size,d,mask))
        end=0
        for _,_,offset,start,step,length,_,_ in lane:
            assert offset==end and offset%P==0 and start==a+b*offset and step==b
            end+=length
        assert end==n
        jobs.extend(lane)
assert len({x[:3] for x in jobs})==len(jobs)
expected_counts={s:sum(selected_count(job[5],job[7],P) for job in jobs if job[0]==s)
                 for s,i in keys}
assert expected_counts=={6529:15980913367,13073:7981288412}
groups=defaultdict(list)
for job in jobs:
    groups[job[6],job[5]//(P*job[6])].append(job)
batches=[]
for geometry,group in sorted(groups.items(),reverse=True):
    left=[job for job in group if job[0]==6529]
    right=[job for job in group if job[0]==13073]
    paired_n=min(len(left),len(right))
    batches.extend(tuple(x) for x in zip(left[:paired_n],right[:paired_n]))
    more=left[paired_n:]+right[paired_n:]
    batches.extend(tuple(more[k:k+2]) for k in range(0,len(more),2))
assert sorted(x[:3] for b in batches for x in b)==sorted(x[:3] for x in jobs)
cross=[batch for batch in batches if len({job[0] for job in batch})>1]
assert cross and all(left[7]!=right[7] for left,right in cross)
print("B30_PLAN",bits,WORD_CAP,CAP,best,span,expected_counts,len(jobs),len(batches),len(cross),flush=True)
print("B30_JOBS",[(s,j,off,ln,d,ln//(P*d)) for s,j,off,_,_,ln,d,_ in jobs],flush=True)
print("B30_CROSS",[[job[:3] for job in batch] for batch in cross],flush=True)


# Compute exact all-depth membership counts from the pinned missing-17/19 proof.
stride_path=split_file.with_name("D13_fixed_U_qp2_stride_saturation.zip")
stride_bytes=stride_path.read_bytes()
assert sha256(stride_bytes).hexdigest()=="0b6147be7a918606ff1a67396cb55fc1ac285f8abe243a54bccd77ec60836461"
with ZipFile(BytesIO(stride_bytes)) as archive:
    stride_source=archive.read("verify_qp2_stride_saturation.py").decode()
stride_scope=dict(globals())
exec(stride_source[stride_source.index("\ndef vp("):],stride_scope)
exact_ledger=stride_scope["exact_ledger"]
assert set(exact_ledger)==set(after)
deep_closed={k:exact_ledger[k][1][2] for k in keys}
assert deep_closed=={(6529,30):5692547561,(13073,30):4694875547}
deep_removed=sum(deep_closed.values())

# Independent count and packed-input schedule for every pair in the input ledger.
preclosed={(3281,29),(13073,29),(3281,32),(13073,32)}
ledger=defaultdict(lambda: [0,0,0,0])
for s,i in sorted(set(after)-preclosed):
    ct=phases=nwindows=0
    bsize=res[i].bit_length()
    base_words=(2*bsize+63)//64
    overlap_bound=WORD_CAP//(2*base_words)
    radix_words=(2*bsize+overlap_bound.bit_length()+63)//64
    coeff_cap=WORD_CAP//radix_words
    squares19={x*x%19 for x in range(1,19)}
    ok19={l for l in range(1,19) if all(v in squares19 for v in paired(F*s*l,19))}
    assert N%19 and gcd(F*s,19)==1
    for row in (r for r in unresolved if r[:2]==(s,i)):
        _,_,j,side,a,b,n=row
        assert gcd(b,P)==1
        if b%19==0 and a%19 not in ok19:
            continue
        p=P if b%19==0 else P*19
        offsets=tuple(x for x in range(p)
                      if F*s*(a+b*x)%11 in read11 and F*s*(a+b*x)%41 in read41
                      and (a+b*x)%19 in ok19)
        assert offsets
        crt=set()
        for old in after[s,i]:
            if old[:4]!=row[:4]:
                continue
            if p==P:
                crt.add(old[-3:])
            else:
                for l in ok19:
                    term=intersect_class(*old[-3:],l,19)
                    if term:
                        crt.add(term)
        assert crt=={(a+b*x,p*b,1+(n-1-x)//p) for x in offsets if x<n}
        ct+=selected_count(n,offsets,p)
        phases+=1
        w=len(offsets)
        shapes=[]
        D=2
        while w*D+2<=coeff_cap:
            c=min(w*D+1,coeff_cap-w*D-1)
            shapes.append((p*D*c,D,c))
            D*=2
        rawmax,D,c=max(shapes)
        # Keep a full interpolation block with the terminal raw tail.
        full=max((n-p*D)//rawmax,0)
        remain=n-full*rawmax
        assert remain<rawmax+p*D
        if remain>rawmax:
            assert c>1
            remain-=rawmax-p*D
            full+=1
        assert any(1<=remain//(p*D0)<=c0 for _,D0,c0 in shapes)
        assert (w*D+1+c)*radix_words<=WORD_CAP
        used_shapes=[(D,c)] if full else []
        used_shapes.extend((D0,remain//(p*D0)) for _,D0,c0 in shapes
                           if 1<=remain//(p*D0)<=c0)
        assert all(max(D0,w*D0//2,w*D0*D0//2+D0//4,D0//2+D0*(c0-1))<B
                   for D0,c0 in used_shapes)
        nwindows+=full+1
    target=ledger[i]
    target[0]+=1
    target[1]+=ct
    target[2]+=nwindows
    deep=exact_ledger[s,i][1][2]
    target[3]+=deep
    assert 0<deep<=ct
    print("B30_INPUT_PLAN",s,i,bsize,phases,ct,deep,nwindows,
          "selected" if (s,i) in keys else "scheduled",flush=True)
assert sum(t[0] for t in ledger.values())==13
assert sum(t[1] for t in ledger.values())==1649009244345
assert sum(t[3] for t in ledger.values())==1178356381380
print("B30_BLOCK_PLANS",dict(ledger),flush=True)

if "--plan-only" in options:
    sys.exit(0)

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
        print("ACTUAL_B30_HIT",s,j,offset+r,ell,e,R0>0,isq(L2),isq(M2),flush=True)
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

# Independent direct product over six literal prefixes, for both signs/three depths.
for _,rows in parts.items():
    for row in rows:
        s,i,j,side,a,b,n=row
        mask=masks(row)
        size=5*P+53
        direct=direct_small(modulus,a,b,size,P,mask)
        (lines,_,_,_)=measured(batch_binary,batch_input(modulus,P,2,WIDTH,[(a,b,size,mask)]))
        got,_=read_batch(lines,modulus,1)
        assert got==[direct] and not direct[2]
        print("B30_PREFIX",s,j,side,size,direct[0],hd(direct[1]),flush=True)

expected_windows=[[[1677762560,"180de3d0fdca43a743dab6fa8663a87c8b982edf1af914c6e92b76b1bf7dea82"],[1677762560,"9436dca6c7d098ebe98fe08632f97f981bc8c3ed8fc7c156b613e3954bf46446"]],[[1677762560,"c15e9811519aceba3126f34fa0f8df7526521062312073da78451d17b330e1de"],[1677762560,"5a05e2597571ea555e7b547f566eb5105e280235d033936fba6271f98c7e1a9a"]],[[1677762560,"fb16443f04f958cf16874f360a7c2f8dfa28ca785b6f738d537b3a292b922af7"],[1677762560,"8824130910826029acea122b7bf3a73d1b616aa7c8fbc92b2c77f283f2409bed"]],[[1677762560,"d119527aa9bb79bb39434d633b45e20746bf61d45cde734266dfa6f3ac571c51"],[1677762560,"24b3eb6430ccecf5715c23442a0b82a02b3705da5777767cd55cd4d8dcfcad13"]],[[1677762560,"83b083296a32631d76bedfec8d370a49ea4563d198c9e0107779dae15dbd3b13"],[1677762560,"f05858be2df1841d6a5c7b4a6cb0b539ee922df6a19153ae22dc1623b06313ed"]],[[1677762560,"2b87d85afc909bea9db4c785413b3e71b7eb21c44dad010dc51f6a067fbf2aa7"],[1677762560,"9d936953c7ba74037031417b700af4c5bb1bc3abdf01dd4a1beef43ea833d96e"]],[[1580529893,"161d36b1b917d67b752b63f8a9c3cd9890a590d668ad97042cf1d44b84d50977"]],[[802668563,"1673860b3ef270f6c6d1c13364f6a408c69a943d6486398bdc9bb1d8dd0e63bc"]],[[789358193,"f3ea6b10fcc6d71769512bc034c33258f455068508b10ca4e2566e596f19af4e"]],[[393173512,"f0c45560070e1409ef57b7b160770f82a89e3b6ea2025777730199b17a0cccf2"]],[[175614431,"81aac5c0fbfd4a145f717163dd0c80a316a787160182bd4d9db2859ec3d6cd18"]],[[87706467,"f7189d52f7b5db6532e32e3ab57d0c34a076c05dcc1d6c7601f57275d752155e"]]]
expected_products={6529:(15980913367,"f3185fc74027ca7a25a0a90c5dba1c0a8204288edbb8d200ab8c9905662a3310"),
                   13073:(7981288412,"d88b83ab8b1da5fc7d8c8096aaf68e8d8498d99d04b1d20500a17c541a699d5a")}

merged=[]
ac=[0,0,0]
bc=[0,0,0]
rss1=cpu1=wall1=0
max_words=0
for idx,batch in enumerate(batches):
    result,w,rss,cpu,wall=native_group(batch)
    assert [(r[0],hd(r[1])) for r in result]==[tuple(entry) for entry in expected_windows[idx]]
    merged+=list(zip(batch,result))
    for t in range(3):
        ac[t]+=w[t]
        bc[t]+=w[t]*len(batch)
    max_words=max(max_words,WORDS*w[5])
    rss1=max(rss1,rss)
    cpu1+=cpu
    wall1+=wall
    print("B30_BATCH",idx,tuple(job[:3] for job in batch),
          tuple((x[0],hd(x[1]),gcd(x[1],modulus),len(x[2])) for x in result),
          w,rss,round(cpu,4),round(wall,3),flush=True)
result=whole(merged)
assert result==expected_products
assert ac==[205,321,1926474] and bc==[313,489,3152928] and max_words==3522646
print("B30_RESULT",result,ac,bc,max_words,rss1,round(cpu1,4),round(wall1,3),flush=True)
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
print("B30_OLD_AGREEMENT",len(compare),rss0,round(cpu0,4),round(wall0,3),flush=True)
assert all(not x[2] for job,x in merged)
print("B30_CLOSED",keys,sum(expected_counts.values()),
      deep_removed,1178356381380-deep_removed,flush=True)
