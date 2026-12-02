#!/usr/bin/env python3
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
from math import gcd, lcm
import sys

split_archive=Path(sys.argv[1]).read_bytes()
assert sha256(split_archive).hexdigest()=="28b1531ace15a163ca8397391399d2b0db9757a4156af555df8cd1aa7cbd8bac"
with ZipFile(BytesIO(split_archive)) as archive:
    parent_bytes=archive.read("D13_fixed_U_qp2_singleton_low.zip")
    source=archive.read("verify_qp2_low_prime_split.py").decode()
source=source[:source.index("\ndef check_residue(row):")]
needle="\nsource_file=Path(sys.argv[1]).read_bytes()\n"
assert source.count(needle)==1
exec(source.replace(needle,"\nsource_file=parent_bytes\n"))
assert FROZEN_REPOSITORY=="Samsen879/a303656"
assert FROZEN_MAIN=="21ca85cc4eb2058ea165ceedabeb60425532a54d"

from collections import Counter
from resource import RUSAGE_CHILDREN, getrusage
from subprocess import run
from time import perf_counter

fold_native=str(Path(sys.argv[3]).resolve())

def chosen_cycles(n,period,width):
    d=1
    while n//(period*d)>width*d+1:
        d*=2
    return d

def masked_run(mode,modulus,a,b,n,period,mask,d=None):
    if d is None:
        d=chosen_cycles(n,period,len(mask))
    # A sharp sufficient check from the signed barycentric shifts.
    if n//(period*d) and d>1 and mode=="fold":
        peak=max(d,len(mask)*d//2,
                 len(mask)*d*d//2+d//4,d//2+d*(n//(period*d)-1))
        assert peak<B
    payload=f"{mode} {modulus} {a} {b} {n} {period} {d} {len(mask)}\n"
    payload+=" ".join(map(str,mask))+"\n"
    usage0=getrusage(RUSAGE_CHILDREN)
    t=perf_counter()
    proc=run([fold_native],input=payload,text=True,capture_output=True,check=True)
    wall=perf_counter()-t
    usage1=getrusage(RUSAGE_CHILDREN)
    cpu=(usage1.ru_utime+usage1.ru_stime)-(usage0.ru_utime+usage0.ru_stime)
    rows=proc.stdout.splitlines()
    _,count,factor,hexvalue=rows[-2].split()
    _,*w=rows[-1].split()
    assert rows[-2].startswith("END ") and rows[-1].startswith("WORK ")
    value=int(hexvalue,16)
    hits=tuple((int(j),int(h)) for _,j,h in (row.split() for row in rows[:-2]))
    assert 0<=value<modulus and gcd(value,modulus)==int(factor)
    assert tuple(sorted(hits))==hits
    assert int(count)==sum(1+(n-1-r)//period for r in mask if r<n)
    assert all(0<=i<n and i%period in mask and gcd(a+b*i,modulus)==g for i,g in hits)
    assert bool(hits)==(gcd(value,modulus)!=1)
    return (int(count),value,hits),tuple(map(int,w)),d,wall,cpu

def direct_small(modulus,a,b,n,period,mask):
    allowed=set(mask)
    z=1
    hits=[]
    n0=0
    for i in range(n):
        if i%period not in allowed: continue
        x=a+b*i
        z=z*x%modulus
        h=gcd(x,modulus)
        if h!=1: hits.append((i,h))
        n0+=1
    return n0,z,tuple(hits)

# Independent whole-product and raw-index tests, including two real q hits,
# one lying in a full block and the other in a terminal partial block.
small_cases=[
    (10007*10009,10000,1,1073,11,(0,2,7,9),8),
    (v["red"][29],q-7*orders[29],orders[29],15,4,(1,3),2),
    (v["red"][29],q-13*orders[29],orders[29],15,4,(1,3),2),
]
assert N%q==0
for mod,a,b,n,p,mask,d in small_cases:
    direct=direct_small(mod,a,b,n,p,mask)
    assert masked_run("fold",mod,a,b,n,p,mask,d)[0]==direct
    assert masked_run("split",mod,a,b,n,p,mask,d)[0]==direct
    print("PERIODIC_DIRECT_CONTROL",n,p,mask,d,direct[2],flush=True)
assert direct_small(*small_cases[1][:-1])[-1]==((7,q),)
assert direct_small(*small_cases[2][:-1])[-1]==((13,q),)

key=(3281,32)
raw=sorted((row for row in unresolved if row[:2]==key),key=lambda row:row[2])
assert tuple((row[2],row[3]) for row in raw)==((2,17),(3,17))
target_mod=res[32]
assert target_mod.bit_length()==3557
sq19={j*j%19 for j in range(19)}
F0=F*key[0]
assert N%19 and gcd(F0,19)==1
allowed19=[]
for u in range(1,19):
    value=paired(F0*u,19)
    if all(x in sq19 for x in value):
        assert all(value)
        allowed19.append(u)
assert tuple(allowed19)==(2,3,4,6,7,8,9,10,11,12,13,15,16,17)
period=11*41*19
def raw_mask(row):
    s,i,j,side,a,b,n=row
    assert gcd(b,period)==1
    ans=tuple(off for off in range(period) if
              F*s*(a+b*off)%11 in read11 and F*s*(a+b*off)%41 in read41
              and (a+b*off)%19 in allowed19)
    assert len(ans)==len(read11)*len(read41)*len(allowed19)==1120
    # Independently recover the same literal APs by CRT from the frozen
    # mod-11/41 ledger and the accepted ell classes modulo 19.
    split=set()
    for old in after[s,i]:
        if old[:4]!=(s,i,j,side):
            continue
        for u in allowed19:
            col=intersect_class(*old[-3:],u,19)
            if col:
                split.add(col)
    assert split=={(a+b*off,b*period,1+(n-1-off)//period) for off in ans if off<n}
    assert B<=a<=a+b*(n-1)<B**2
    return ans
def select_hits(row,hits):
    s,i,j,side,a,b,n=row
    for index,d0 in hits:
        ell=a+b*index
        assert d0==gcd(ell,target_mod)
        if d0!=ell:
            continue
        assert B<=ell<B**2 and target_mod%ell==0
        e=F*s*ell
        k,rem=divmod(N,e)
        assert not rem and EL<=e<=EU and lo<=k<=hi and gcd(e,R)==F*ell
        trace=g*k-13*H*e
        first=sigma-trace**2
        second=first+52*A
        def is_square(v):
            return v>=0 and isqrt(v)**2==v
        assert not (trace>0 and is_square(first) and is_square(second))

def real(mode,row):
    s,i,j,side,a,b,n=row
    mask=raw_mask(row)
    ans,work,d,wall,cpu=masked_run(mode,target_mod,a,b,n,period,mask)
    select_hits(row,ans[2])
    print("MASK_RESULT",mode,s,i,j,side,n,len(mask),d,ans[0],gcd(ans[1],target_mod),
          sha256(format(ans[1],"x").encode()).hexdigest(),work,round(wall,3),round(cpu,3),flush=True)
    return ans,work,d

expected={
    2:(19816839277,64,2590134204,
       "e7f56ae624716763e433e413e581022766e827bfa071696c003f7b2e849317ea",
       (12,422844,107815,1255520,49084,36134)),
    3:(2201871031,16,287792684,
       "7c4e38af3c7b5729a18ccbd2fe80bdf87ced46abfad343504dff3d995a763f11",
       (8,113888,33980,1255520,15404,16059)),
}
for row in raw:
    n,d,ct,ref,_=expected[row[2]]
    assert row[-1]==n
    assert len(raw_mask(row))==1120 and chosen_cycles(n,period,1120)==d
    assert sum(1+(n-1-off)//period for off in raw_mask(row))==ct
if "--controls-only" not in sys.argv:
    got={}
    for row in reversed(raw):
        j=row[2]
        n,d,ct,ref,shape=expected[j]
        answer,work,size=real("fold",row)
        assert answer[0]==ct and gcd(answer[1],target_mod)==1 and not answer[2]
        assert sha256(format(answer[1],"x").encode()).hexdigest()==ref
        assert work==shape and size==d
        got[j]=answer
    if "--compare" in sys.argv:
        ans,work,_=real("split",raw[1])
        assert ans==got[3]
        assert work==(20160,4009600,1014,2240,499244,561120)
        n=raw[1][-1]
        assert all(chosen_cycles(1+(n-1-off)//period,1,1)==512 for off in raw_mask(raw[1]))
        print("FULL_FOLD_SPLIT_AGREEMENT",3,ans[0],flush=True)
    assert sum(ans[0] for ans in got.values())==2877926888
    print("MASKED_QP2_COMPLETE_PAIR",key,2877926888,1219846805950-2877926888,flush=True)
