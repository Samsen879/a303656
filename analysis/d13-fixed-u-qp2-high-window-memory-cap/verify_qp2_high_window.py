#!/usr/bin/env python3
"""Cold fixed-U qp2 benchmark with cycle-aligned memory-capped windows."""
from hashlib import sha256
from io import BytesIO
from math import gcd, isqrt
from pathlib import Path
from subprocess import run
from time import perf_counter
from zipfile import ZipFile
import sys

if len(sys.argv)<5:
    raise SystemExit("usage: verify.py periodic.zip split.zip legacy_worker periodic_worker [options]")
periodic_file,split_file,base_binary,mask_binary=(Path(x).resolve() for x in sys.argv[1:5])
options=set(sys.argv[5:])
assert options<={"--controls-only","--capped-only"}
data=periodic_file.read_bytes()
assert sha256(data).hexdigest()=="eaa5c23e112b79eba5f5fd30c860d4efe21d62bb55980b7f435cb5603a84c1c6"
with ZipFile(BytesIO(data)) as z:
    source=z.read("verify_qp2_periodic_mask.py").decode()
source=source[:source.index("\nkey=(3281,32)")]
args0=sys.argv
sys.argv=[args0[0],str(split_file),str(base_binary),str(mask_binary)]
exec(source)
sys.argv=args0
assert FROZEN_REPOSITORY=="Samsen879/a303656"
assert FROZEN_MAIN=="21ca85cc4eb2058ea165ceedabeb60425532a54d"

key=(13073,32)
raw=[x for x in unresolved if x[:2]==key]
assert len(raw)==1 and raw[0][:4]==(13073,32,1,17)
s,i,j,side,a,step,n=raw[0]
modulus=res[i]
assert n==44761833321 and modulus.bit_length()==3557
assert N%19 and gcd(F*s,19)==1
units19={z*z%19 for z in range(1,19)}
allowed19=tuple(u for u in range(1,19)
                if all(v in units19 for v in paired(F*s*u,19)))
assert allowed19==(1,2,3,4,5,7,9,10,12,14,15,16,17,18)
period=11*41*19
assert gcd(step,period)==1
mask=tuple(off for off in range(period)
           if F*s*(a+step*off)%11 in read11 and F*s*(a+step*off)%41 in read41
           and (a+step*off)%19 in allowed19)
width=len(mask)
assert width==1120 and B<=a<=a+step*(n-1)<B**2
# An independent CRT construction checks each literal column, including its endpoint.
match=set()
for line in after[key]:
    assert line[:4]==raw[0][:4]
    for u in allowed19:
        col=intersect_class(*line[-3:],u,19)
        if col:
            match.add(col)
assert match=={(a+step*off,step*period,1+(n-1-off)//period) for off in mask if off<n}
selected=sum(c[-1] for c in match)
assert selected==5850537206

def full_and_tail(size,d):
    return divmod(size,period*d)

def promised_peak(size,d):
    c,_=full_and_tail(size,d)
    assert d>=2 and d&(d-1)==0 and 1<=c<=width*d+1
    return width*d+1+c

mono=128
cap_d=64
total_blocks,last_tail=full_and_tail(n,cap_d)
assert (total_blocks,last_tail)==(81620,119401)
cap=width*cap_d+1+(total_blocks+1)//2
assert cap==112491 and promised_peak(n,mono)==184171
# With D fixed, a full-block shard may hold at most min(wD+1, cap-wD-1) blocks.
# Find the largest capacity across the feasible powers of two.
def maximum_capacity(limit):
    best=0
    choice=0
    d=2
    while width*d+2<=limit:
        c=min(width*d+1,limit-width*d-1)
        service=period*d*c
        if service>best:
            best,choice=service,d
        d*=2
    return choice,best

d,capacity=maximum_capacity(cap)
assert d==cap_d and capacity*2<=n and n-capacity*2==last_tail
assert maximum_capacity(cap-1)[1]*2<capacity*2
# Two aligned shards, same phase mask. The second includes the final raw tail.
long_windows=((0,capacity,d),(capacity,n-capacity,d))
assert all(off%period==0 and promised_peak(length,d)<=cap
           for off,length,d in long_windows)
assert sum(length for _,length,_ in long_windows)==n

# Each process below has exactly one native child, so Linux RUSAGE_CHILDREN
# reports that child's peak RSS instead of the historical maximum of this driver.
worker='''from resource import getrusage,RUSAGE_CHILDREN
from subprocess import run
import sys
p=run([sys.argv[1]],check=True)
u=getrusage(RUSAGE_CHILDREN)
print("USAGE",u.ru_maxrss,u.ru_utime+u.ru_stime,file=sys.stderr)
'''
assert sys.platform.startswith("linux")
def timed_fold(off,length,d):
    start=a+step*off
    c,tail=full_and_tail(length,d)
    denominator=max(d,len(mask)*d//2,len(mask)*d*d//2+d//4,d//2+d*(c-1))
    assert denominator<B
    payload=f"fold {modulus} {start} {step} {length} {period} {d} {len(mask)}\n"
    payload+=" ".join(map(str,mask))+"\n"
    t0=perf_counter()
    job=run([sys.executable,"-c",worker,str(mask_binary)],input=payload,
            text=True,capture_output=True,check=True)
    elapsed=perf_counter()-t0
    usage,rss,cpu=job.stderr.strip().splitlines()[-1].split()
    assert usage=="USAGE"
    lines=job.stdout.splitlines()
    tag,n0,g0,z0=lines[-2].split()
    assert tag=="END" and lines[-1].startswith("WORK ")
    counts=tuple(map(int,lines[-1].split()[1:]))
    z=int(z0,16)
    assert counts[2]==promised_peak(length,d)
    assert 0<=z<modulus and gcd(z,modulus)==int(g0)
    assert int(n0)==sum(1+(length-1-r)//period for r in mask if r<length)
    hits=[]
    for line in lines[:-2]:
        tt,r,g0=line.split()
        assert tt=="HIT"
        r,g0=int(r),int(g0)
        assert 0<=r<length and r%period in mask
        ell=start+step*r
        assert g0==gcd(ell,modulus) and g0>1
        hits.append((off+r,g0))
        if g0!=ell: continue
        # Entire term is a prime by the previous least-factor and height bounds.
        assert B<=ell<B**2 and modulus%ell==0
        e=F*s*ell
        k,rem=divmod(N,e)
        assert not rem and EL<=e<=EU and lo<=k<=hi and gcd(e,R)==F*ell
        trace=g*k-13*H*e
        L2=sigma-trace**2
        M2=L2+52*A
        isq=lambda x:x>=0 and isqrt(x)**2==x
        print("ACTUAL_HIT",ell,e,trace>0,isq(L2),isq(M2),flush=True)
        assert not (trace>0 and isq(L2) and isq(M2))
    assert bool(hits)==(gcd(z,modulus)!=1)
    digest=sha256(format(z,"x").encode()).hexdigest()
    expected={
        (0,22380856960,64):(2925260800,(12,432196,112491,1255520,0,40810),
            "691047e961a95a2e4f561ff822698747237c942ed2e9972a729bc1a2ee262336"),
        (22380856960,22380976361,64):(2925276406,(12,432196,112491,1255520,15606,40810),
            "5eae2414efe27b57e69c9b6584c7816d69f0d0c60a3aa64d93cfddc782882d25"),
        (0,44761833321,128):(5850537206,(13,678109,184171,1255520,15606,40810),
            "948057a36f61ef906cceabcbaf490c030befd6dfc17352a7055c00f1b6d898d6"),
    }
    assert (int(n0),counts,digest)==expected[off,length,d] and not hits
    print("WINDOW",off,length,d,c,tail,n0,int(rss),float(cpu),
          round(elapsed,3),counts,gcd(z,modulus),digest,flush=True)
    return (int(n0),z,tuple(hits),counts,int(rss),float(cpu),digest)

def verify():
    print("MASK_SCHEDULE",key,n,period,width,selected,cap,d,capacity,last_tail,flush=True)
    # Direct full integer product for a short prefix of the same original lane.
    prefix=5*period+431
    direct=direct_small(modulus,a,step,prefix,period,mask)
    folded=masked_run("fold",modulus,a,step,prefix,period,mask,2)[0]
    expanded=masked_run("split",modulus,a,step,prefix,period,mask,2)[0]
    assert direct==folded==expanded
    assert direct[0]==5654 and not direct[2]
    assert sha256(format(direct[1],"x").encode()).hexdigest()==(
        "3519263a632e118d30502c66e841ad87b13267e3dcb594495fcbdc2eb777e432")
    print("EXACT_NATIVE_PREFIX",prefix,direct[0],len(direct[2]),
          sha256(format(direct[1],"x").encode()).hexdigest(),flush=True)
    if "--controls-only" in options:
        return
    windows=[timed_fold(*x) for x in long_windows]
    z=windows[0][1]*windows[1][1]%modulus
    count=sum(x[0] for x in windows)
    hits=tuple(hit for r in windows for hit in r[2])
    summary=("CAPPED",count,sha256(format(z,"x").encode()).hexdigest(),
             gcd(z,modulus),len(hits),max(x[4] for x in windows),
             round(sum(x[5] for x in windows),3))
    print("SCHEDULE_SUMMARY",*summary,flush=True)
    assert summary[2]=="948057a36f61ef906cceabcbaf490c030befd6dfc17352a7055c00f1b6d898d6"
    assert count==selected and gcd(z,modulus)==1 and not hits
    if "--capped-only" not in options:
        combined=timed_fold(0,n,mono)
        assert combined[:3]==(count,z,hits)
        print("FULL_RESIDUE_AGREEMENT",key,count,summary[2],combined[4],
              max(x[4] for x in windows),flush=True)
    print("QP2_HIGH_WINDOW_CLOSED",key,selected,1216968879062-selected,
          flush=True)
if __name__=="__main__":
    verify()
