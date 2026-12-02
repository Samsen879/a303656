"""Public compact continuation audit. No engine calls in this script."""
from argparse import ArgumentParser
from contextlib import redirect_stdout
from hashlib import sha1, sha256
from io import StringIO
from itertools import combinations, cycle, islice
from json import dumps, loads
from math import gcd, lcm, prod
from pathlib import Path
from runpy import run_path
from tempfile import TemporaryDirectory
from types import SimpleNamespace

cli=ArgumentParser()
cli.add_argument("public_root",type=Path)
cli.add_argument("--lease",action="store_true")
args=cli.parse_args()
root=args.public_root.resolve()
first,six,round24,next32=[root/("D13_j9_factor33_"+n)
                          for n in ("first","six","round24","next32")]
A,B,C,D=first,six,round24,next32
W=8192**2
names=(2,13,12,5,4,15,3,14)

def sha(raw):
    return sha256(raw).hexdigest()
def canon(obj):
    return (dumps(obj,separators=(",",":"),sort_keys=True)+"\n").encode()
def data(p):
    return loads(p.read_bytes())
def fixture(n,i):
    return n/f"tile-{i:02d}.json"
def hexsha(x):
    return sha(format(x,"x").encode())

pins=data(Path(__file__).parent/"public_pins.json")
for local,commit,path,blob in pins:
    raw=(root/local).read_bytes()
    identity=sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
    assert identity==blob,(commit,path)
for directory in (A,B,C,D):
    for line in (directory/"SHA256SUMS").read_text().splitlines():
        h,path=line.split(maxsplit=1)
        assert sha((directory/path).read_bytes())==h
print("26 directly pinned Git blobs and all four transitive public SHA manifests PASS")

# Recover the original integer dividend and lane geometry from the original
# arithmetic and bounds, independently of the continuation drivers.
def factors(n):
    pp=[]
    i=2
    while i*i<=n:
        if n%i==0:
            pp.append(i)
            while n%i==0:n//=i
        i+=1
    return pp+[n] if n>1 else pp
def phi_3(n):
    ps=factors(n)
    signed=[1,1]
    for k in range(len(ps)+1):
        for p in combinations(ps,k):
            signed[k%2] *= 3**(n//prod(p))-1
    x,r=divmod(*signed)
    assert not r
    return x
def floorto(x,base,step):
    return x-(x-base)%step
def ceilto(x,base,step):
    return x+(base-x)%step
def ceildiv(x,y):
    return (x+y-1)//y

r0=data(A/"arithmetic.json")
bounds=data(A/"bounds.json")
scope=data(A/"scope.json")
f=r0["F"]
m,m31=(int(r0[f"stock{i}_hex"],16) for i in (33,31))
part,e0=divmod(phi_3(139536),5302369)
num,e1=divmod(3**69768+1,2*phi_3(15504)*part)
assert e0==e1==0 and hexsha(num)==scope["original_N_sha256"]
assert num%(f*m*m31)==0 and [gcd(x,y) for x,y in combinations((f,m,m31),2)]==[1,1,1]
assert hexsha(m)=="9bfb99d694adc527e22690d7d92ba50bd6cb4420497ca4741f76d8d117760878"
for order,stock in ((5168,m31),(8208,m)):
    assert pow(3,order,stock)==1
    assert all(gcd(pow(3,order//p,stock)-1,stock)==1 for p in factors(order))
assert all(data(A/f"closed{i}.json")["whole_branch_gcd"]==1 for i in (30,31))
assert r0["key"]==[1,17] and r0["phase"]==9
assert r0["allocation_edges"]==[[30,31],[31,33]]
L,step_u,length=r0["u_native"]
U=L+step_u*(length-1)
xbox=bounds["factor_intervals"]["33"]
ybase,ystep,yfloor=(bounds["block31_"+k] for k in ("residue","step","floor"))
c0=[ybase+j*ystep for j in range(27) if (ybase+j*ystep-L)%27==0]
step_y=lcm(27,ystep)
assert c0 and len({a%step_y for a in c0})==1
cy=c0[0]%step_y
lower_y=ceilto(yfloor,cy,step_y)
assert (lower_y,cy,step_y)==(373968869365265,242897,279072)
sx=lcm(17,xbox["step"])
lane={}
for r in r0["gates17"]:
    bx,=[1+j*xbox["step"] for j in range(17) if (1+j*xbox["step"])%17==r]
    lower_x=ceilto(xbox["first"],bx,sx)
    cap_y=floorto(U//lower_x,cy,step_y)
    lower_x=ceilto(max(lower_x,ceildiv(L,cap_y)),bx,sx)
    end=floorto(min(xbox["last"],U//lower_y),bx,sx)
    lane[r]=dict(x_mod17=r,residue=bx,step=sx,first=lower_x,last=end,
                 count=(end-lower_x)//sx+1,cofactor_upper=cap_y)
assert sorted(lane.values(),key=lambda l:l["first"])==scope["lanes"]
assert tuple(sorted(lane,key=lambda r:lane[r]["first"]))==names
total=sum(x["count"] for x in lane.values())
assert total==10711829063
print("exact inherited dividend, stocks and 8 CRT lane endpoints PASS",total)

def read_compact(path,r,lo,hi):
    raw=path.read_bytes()
    t=loads(raw)
    x,s=lane[r]["first"]+lane[r]["step"]*lo,lane[r]["step"]
    n=hi-lo
    assert raw==canon(t) and (t["phase"],t["key"],t["block"])==(9,[1,17],33)
    assert (t["x_mod17"],t["indices"],t["addresses"])==(r,[lo,hi],n)
    assert (t["first"],t["last"],t["step"],t["degree"])==(x,x+s*(n-1),s,8192)
    if "projection_sha256" in t:
        assert t["projection_sha256"]==r0["projection_sha256"] and t["modulus_sha256"]==hexsha(m)
    if "scope_sha256" in t:
        assert t["scope_sha256"]==sha((A/"scope.json").read_bytes())
    def unit(section):
        v=int(section["product_hex"],16)
        assert 0<v<m and gcd(v,m)==section["gcd"]==1 and section["hits"]==[]
        assert hexsha(v)==section["product_sha256"]
        return v
    v=unit(t["primary"])
    assert [p["index_mod4"] for p in t["quarters"]]==[0,1,2,3]
    assert all(part.get("addresses",part["groups"]*4096+part["tail"])==len(range(j,n,4))
               for j,part in enumerate(t["quarters"]))
    assert prod(unit(q) for q in t["quarters"])%m==v
    return r,lo,hi,v,sha(raw)

front=dict.fromkeys(names,0)
def parse_schedule(paths,order,plan=None):
    out=[]
    for i,(path,r) in enumerate(zip(paths,order,strict=True)):
        lo=front[r]
        hi=min(lo+W,lane[r]["count"])
        assert hi-lo==W
        values=read_compact(path,r,lo,hi)
        if plan:
            spec=plan["slots"][i]
            assert (spec["tile"],spec["x_mod17"],spec["indices"],spec["addresses"])==(i,r,[lo,hi],W)
            assert (spec["first"],spec["last"],spec["step"])==(lane[r]["first"]+lo*sx,lane[r]["first"]+(hi-1)*sx,sx)
        front[r]=hi
        out.append(values)
    return out

rows= parse_schedule([A/"tile.json"],[2])
rows+=parse_schedule([fixture(B,i) for i in range(6)],names[:6])
p24=data(C/"plan.json")
rows+=parse_schedule([fixture(C,i) for i in range(24)],(3,14,*islice(cycle(names),22)),p24)

def compact_fold(entries,claim):
    v=prod(x[3] for x in entries)%m
    assert gcd(v,m)==claim["covered_gcd"]==1
    assert hexsha(v)==claim["covered_product_sha256"]
    assert claim["whole_branch_gcd"] is None and claim["signed_window_status"]=="unresolved"
    coverage=0
    for r in names:
        parts=sorted((a,b,h) for x,a,b,_,h in entries if x==r)
        co,ga=[],[]
        cursor=0
        for a,b,h in parts:
            assert cursor<=a<b<=lane[r]["count"]
            if cursor<a:
                ga.append([cursor,a])
            if co and co[-1][1]==a:
                co[-1][1]=b
            else:
                co.append([a,b])
            cursor=b
        if cursor<lane[r]["count"]:
            ga.append([cursor,lane[r]["count"]])
        actual=dict(coverage=co,gaps=ga,lane_count=lane[r]["count"],
                    receipts=[dict(indices=[a,b],receipt_sha256=h) for a,b,h in parts])
        assert actual==claim["lanes"][str(r)]
        coverage+=sum(hi-lo for lo,hi in co)
    assert (coverage,total-coverage)==(claim["covered_count"],claim["remaining_addresses"])
    return coverage

prior=data(C/"fold.json")
assert compact_fold(rows,prior)==2080374784
assert prior["next_cursor"]=={"x_mod17":3,"index":201326592,"round_robin_slot":6}
assert data(C/"cursor.json")=={"next_cursor":prior["next_cursor"],"sealed_prefix":24}
p=data(D/"plan.json")
assert p["previous_fold_sha256"]==sha((C/"fold.json").read_bytes())
assert p["previous_manifest_sha256"]==sha((C/"SHA256SUMS").read_bytes())
new=parse_schedule([fixture(D,i) for i in range(32)],(names[6:]+names[:6])*4,p)
summary=data(D/"fold.json")
omit=data(D/"omit.json")
assert summary["tile_sha256"]=={str(i):x[4] for i,x in enumerate(new)}
assert omit["tile_sha256"]=={str(i):x[4] for i,x in enumerate(new) if i}
assert compact_fold(rows+new,summary)==4227858432 and summary["remaining_addresses"]==6483970631
assert compact_fold(rows+new[1:],omit)==4160749568
assert set(tuple(x) for x in omit["lanes"]["3"]["gaps"])-set(tuple(x) for x in summary["lanes"]["3"]["gaps"])=={(201326592,268435456)}
assert all(omit["lanes"][str(r)]==summary["lanes"][str(r)] for r in names if r!=3)
assert summary["next_cursor"]=={"x_mod17":3,"index":469762048,"round_robin_slot":6}
assert omit["next_cursor"]==p["slots"][0]
assert data(D/"cursor.json")=={"next_cursor":summary["next_cursor"],"sealed_prefix":32}
print("63 compact units, 32 new intervals, 4227858432 covered, 6483970631 remaining PASS")
print("sole added omission gap lane 3 [201326592,268435456) PASS")

if args.lease:
    v=run_path(str(D/"checkpoint.py"))
    old,state=v["authenticate"](SimpleNamespace(prior=B,round24=C))
    calls=[]
    def prohibit(*a,**kw):
        calls.append(True)
        raise AssertionError("lease should stop before entering evaluator")
    state[0].evaluate=prohibit
    for n in (17,32):
        with TemporaryDirectory(dir=Path(__file__).parent) as td:
            temp=Path(td)
            for i in range(n):
                fixture(temp,i).write_bytes(fixture(D,i).read_bytes())
            lease=temp/"lease.json"
            lease.write_bytes(canon(dict(boot_id=Path("/proc/sys/kernel/random/boot_id").read_text().strip(),
                end_monotonic_ns=1,initial_seconds=900,plan_sha256=sha(canon(state[-1])))))
            def snapshots():
                return {p.name:sha(p.read_bytes()) for p in temp.glob("*.json")}
            before=snapshots()
            buf=StringIO()
            with redirect_stdout(buf):
                old.run_batch(SimpleNamespace(out=temp,lease=900,binary=None),state)
            messages=[loads(line) for line in buf.getvalue().splitlines()]
            assert messages[0]["start"]==n and snapshots()==before
            assert not calls and old.verified_prefix(state,temp)==n
            if n==17:
                assert messages[1:]==[dict(stop="guard",first_unsealed=n,cursor=p["slots"][n])]
                assert (messages[1]["cursor"]["x_mod17"],messages[1]["cursor"]["indices"])==(14,[335544320,402653184])
            else:
                assert len(messages)==1
            print("expired",n,"tile spool: zero evaluations, identical lease and receipts PASS")

