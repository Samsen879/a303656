#!/usr/bin/env python3
"""Exact low-phase qp2 paired-modulus and divisor certificates."""
from zipfile import ZipFile
from io import BytesIO
from pathlib import Path
from hashlib import sha256
import sys

FROZEN_REPOSITORY="Samsen879/a303656"
FROZEN_MAIN="21ca85cc4eb2058ea165ceedabeb60425532a54d"
source_file=Path(sys.argv[1]).read_bytes()
assert sha256(source_file).hexdigest()=="ad4be9ee6674dc0b67b4b0e2e2c8e55b30d3c3aed85d6b140b2374d7d7ea6f0c"
with ZipFile(BytesIO(source_file)) as container:
    previous=container.read("verify_qp2_singleton_low.py").decode()
    caps_from_zip=container.read("D13_fixed_U_mixed_q_order_caps.zip")
previous=previous.split('if "--controls-only" not in sys.argv:')[0]
needle="\ncaps=Path(sys.argv[1]).read_bytes()\n"
assert previous.count(needle)==1
exec(previous.replace(needle,"\ncaps=caps_from_zip\n"))

from time import monotonic

def deep17_jobs():
    for s,i in sorted(pairs17):
        for row in unresolved:
            s0,i0,j,side,a,b,n=row
            if (s0,i0)!=(s,i):
                continue
            end=a+b*(n-1)
            h=gcd(b,depth17)
            step=b*(depth17//h)
            for u in expect17[s][1]:
                start=a+b*((u-a)//h*pow(b//h,-1,depth17//h)%(depth17//h))
                start+=step*ceil(a-start,step)
                cnt=max(0,(end-start)//step+1)
                if cnt:
                    assert start%depth17==u and step%depth17==0
                    yield s,i,j,side,u,start,step,cnt


from itertools import groupby
from time import monotonic
p=11
assert N%p
read11={2,5,6,9}
assert read11=={e for e in range(1,p) if all(v in {j*j%p for j in range(p)} for v in exact_square_read(1,e*pow(F,-1,p)%p,p))}
def intersect_class(a,b,n,u,m):
    d=gcd(b,m)
    if (u-a)%d:
        return None
    step=b*(m//d)
    start=a+b*((u-a)//d*pow(b//d,-1,m//d)%(m//d))
    start+=step*ceil(a-start,step)
    cnt=max(0,(a+b*(n-1)-start)//step+1)
    return (start,step,cnt) if cnt else None
rows11={}
for s,i,j,side,a,b,n in unresolved:
    if (s,i) in pairs17: continue
    assert gcd(b,p)==1 and gcd(F*s,p)==1
    for e in sorted(read11):
        result=intersect_class(a,b,n,e*pow(F*s,-1,p)%p,p)
        if result:
            rows11.setdefault((s,i),[]).append((s,i,j,side,e,*result))
limit=32768*32769
cut11={key:rows for key,rows in rows11.items()
       if max(x[-1] for x in rows)<=(16384*16385 if key[1]==35 else limit)}
assert len(cut11)==15 and (13073,35) in cut11 and len(rows11)==32

from math import isqrt
p41=41
assert N%p41 and 52*A%(p41*p41)==1599
def paired(e,m):
    return exact_square_read(1,e*pow(F,-1,m)%m,m)
sq41={x*x%p41 for x in range(p41)}
read41={e for e in range(1,p41) if all(x and x in sq41 for x in paired(e,p41))}
zer41={e for e in range(1,p41) if paired(e,p41)==(0,0)}
assert sorted(zer41)==[1,19,22,40]
assert len(read41)==20
mod=p41**2
sq1681={x*x%mod for x in range(mod)}
assert {e for e in range(1,mod) if e%p41 and all(x in sq1681 for x in paired(e,mod))}=={e for e in range(1,mod) if e%p41 in read41}
print("MOD41_COMPLETE",sorted(read41),sorted(zer41),52*A%mod,flush=True)
# An explicit CRT pair separates the joint-depth gate from two mod-prime reads.
bad0=1+p41*((2-1)*pow(p41,-1,11)%11)
bad=bad0+451*((1-bad0)*pow(451,-1,96)%96)
good=2+451*((1-2)*pow(451,-1,96)%96)
sq11={x*x%11 for x in range(11)}
assert all(x in sq11 for x in paired(bad,11)) and paired(bad,41)==(0,0)
assert not all(x in sq1681 for x in paired(bad,mod))
assert all(x in sq11 for x in paired(good,11))
assert all(x in sq1681 for x in paired(good,mod))
assert bad%96==good%96==1
print("CRT41_FINITE_CONTROLS",bad,good,paired(bad,mod),paired(good,mod),flush=True)

rest={k:rows for k,rows in rows11.items() if k not in cut11}
def pressure(rows):
    return len(rows),sum(r[-1] for r in rows),max(r[-1] for r in rows),sum(isqrt(r[-1]-1)+1 for r in rows),sum(ceil(r[-1],limit) for r in rows)
after={}
L0=[];L11=[];L41=[]
for key,rows in sorted(rest.items()):
    raw=[r for r in unresolved if r[:2]==key]
    out=[]
    s,i=key
    for _,_,j,side,r11,a,b,n in rows:
        for u in sorted(read41):
            assert gcd(b,p41)==1
            x=intersect_class(a,b,n,u*pow(F*s,-1,p41)%p41,p41)
            if x:
                out.append((s,i,j,side,r11,u,*x))
    L0+=raw;L11+=rows;L41+=out;after[key]=out
    print("TWO_PRIME_REMAINDER",key,pressure(raw),pressure(rows),pressure(out),flush=True)
print("TWO_PRIME_TOTAL",len(after),len({x[0] for x in after}),pressure(L0),pressure(L11),pressure(L41),flush=True)

assert len(after)==17 and len({x[0] for x in after})==7
assert pressure(L0)==(51,9863423235258,2712820997796,13780427,9215)
assert pressure(L11)==(204,3586699358282,246620090709,16619872,3464)
assert pressure(L41)==(4080,1749609443049,6015124164,51913680,5120)
actual_negative=6065816916062199861209125813070686788456503315399162885777
assert N%actual_negative==0
assert (actual_negative%11,actual_negative%41,paired(actual_negative,11),
        paired(actual_negative,41))==(6,27,(4,9),(32,32))
print("LITERAL_QP3_CONTROL_NEW_RESIDUES",actual_negative%11,actual_negative%41,paired(actual_negative,11),paired(actual_negative,41),flush=True)

def check_residue(row):
    s,i,j,side,u,a,b,n=row
    return u,check_lane((s,i,j,side,a,b,n))
def parse_expected(lines):
    result={}
    for line in lines.strip().splitlines():
        s,i,lanes,points,hits,dig=line.split()
        result[(int(s),int(i))]=(int(lanes),int(points),int(hits),dig)
    return result

expected17=parse_expected("""
97 31 54 22217174571 0 ca408406ca28fb55d4f8e709170889ad4f909bf55d40344f2c2c9d23d882c0fc
16417 31 54 131270389 0 9407160969ba6b7da8d3b1a7b9ebf6d335d20e2c5fe4c9abc6c93f7c47822fbb
55969 31 54 38504636 0 63d37928947212edab806f9c36a59b1780f5a11db438b812656a6d83d03c4e62
""")
expected11=parse_expected("""
443713 29 12 538771549 0 60bd5c4afe5a1531dc9e7b43543a3dde9acbb3950eb4b825b2ecc80c4775dd76
222241 30 12 962449486 0 52650231f00193e2fc30d65961450deeae37273794979828be1684b228e1b6e1
166753 31 24 150907055 0 424956020c5443cd198944c93fe018ca0443dc7855ff9dad2e12afeeef28df9f
149873 30 12 1427179919 0 86a858fa48eac288633c64cc06fd4572963167e707d1fa5bfe4300d55a17a953
111361 33 8 211070535 0 d1f96f348519aebf8de234a321e21970a81512baaf4ce2434734aa9f76ac6245
111361 30 12 1920741874 0 dd8d8b40469701946dd8814a4f6e5688f787269dbbb02a32c84db98f51dd48a4
110993 31 24 226718840 0 1a128d674c4c518ed987f9c58735994717fe035cc2da3bc1b8ea0aa74b3c7f49
110993 30 12 1927110140 0 3710b91df6fe0e36a1d4629b7cf2dffa2f66af4709ed8a9345fbe786e301a23e
110993 29 12 2153828983 0 5b6cd981ff12efd3322583f91dc929cbfa1c20ca7d390d7eb8ebf7b9e82c11bb
55777 30 12 3834837584 0 93c936d6a0c387c2ef1c93968849f6ce96da8bde92fb92ce5b86fedd02d7bd99
13073 31 24 1924898972 0 90b67e9f5b13a6b0f1a24e85f148c65b520269ea9ba86cee5ad15ef002f02301
74593 31 24 337353426 0 9a3971a4cf6bc5f0acf9d09c2b2b5c65771207440ba62d2c6a6af167c7ed61ba
55777 33 4 3413426861 0 ae77a316964d18ac3c76d715072dccfd3171e9dd8f4d159c99e2f025367e631b
9809 31 24 2565419942 0 d042d94871fee809e2576c778e5c1a91c41c107edac97dc80414adc7c0e62522
13073 35 12 962449486 0 939b5b5f0681c79ef208d2544d7536d88b80c4a0989a67a70c33a13efd818506
""")
jobs17={key:[] for key in pairs17}
for row in deep17_jobs():
    jobs17[row[:2]].append(row)
assert all(row[-1]<=65536*65537 for rows in jobs17.values() for row in rows)
assert set(expected17)==set(jobs17) and set(expected11)==set(cut11)
assert (sum(len(rows) for rows in jobs17.values()),
        sum(row[-1] for rows in jobs17.values() for row in rows))==(162,22386949596)
assert (sum(len(rows) for rows in cut11.values()),
        sum(row[-1] for rows in cut11.values() for row in rows))==(228,22557164652)
staged=set(jobs17)|set(cut11)
assert len(staged)==18 and not staged&set(after)
assert staged|set(after)=={row[:2] for row in unresolved}
assert len({s for s,i in after})==7
assert all((len(rows),sum(r[-1] for r in rows))==expected17[key][:2] for key,rows in jobs17.items())
assert all((len(rows),sum(r[-1] for r in rows))==expected11[key][:2] for key,rows in cut11.items())

def verify_groups(groups,expected,kind):
    for key,rows in sorted(groups.items(),reverse=True):
        workers=1 if key[1]==35 or "--serial" in sys.argv else 2
        with ThreadPoolExecutor(workers) as pool:
            checked=list(pool.map(check_residue,rows))
        observed=(len(rows),sum(r[-1] for r in rows),sum(len(item[1][-1]) for item in checked),digest(checked))
        assert observed==expected[key],(kind,key,observed)
        print("QP2_COMPLETE_PAIR",kind,*key,observed,flush=True)
wanted=[arg[7:] for arg in sys.argv[3:] if arg.startswith("--pair=")]
assert len(wanted)<=1 and not (wanted and ({"--only17","--only11","--ledger-only"}&set(sys.argv[3:])))
assert not {"--only17","--only11"}.issubset(sys.argv[3:])
if wanted:
    key=tuple(map(int,wanted[0].split(",")))
    assert key in staged
    if key in jobs17:
        verify_groups({key:jobs17[key]},expected17,17)
    else:
        verify_groups({key:cut11[key]},expected11,11)
elif "--ledger-only" not in sys.argv:
    if "--only11" not in sys.argv:
        verify_groups(jobs17,expected17,17)
    if "--only17" not in sys.argv:
        verify_groups(cut11,expected11,11)
    print("QP2_INTERSECTION_REPLAY_OK",0 if "--only11" in sys.argv else len(jobs17),
          0 if "--only17" in sys.argv else len(cut11),len(after),flush=True)
