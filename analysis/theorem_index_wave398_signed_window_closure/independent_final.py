"""Independent compact fold and final omission. No arithmetic engine calls."""
from argparse import ArgumentParser
from hashlib import sha1, sha256
from json import loads
from math import gcd, prod
from pathlib import Path
from runpy import run_path
import sys

p=ArgumentParser()
p.add_argument("workspace",type=Path)
args=p.parse_args()
root=args.workspace.resolve()
own=Path(__file__).resolve().parent
helper=root/"wave395-audit/independent_paired.py"
assert sha256(helper.read_bytes()).hexdigest()=="749cc7da6affb1658121e8eee7446c68974077bbc8936cb859b5ec9b4e9638d8"
prior_args=sys.argv[:]
try:
    sys.argv=[str(helper),str(root),str(root/"wave393-audit")]
    known=run_path(str(helper))
finally:
    sys.argv=prior_args
sha,canon,data=known["sha"],known["canon"],known["data"]
stock=known["base"]["m"]
lanes=known["lanes"]
W=known["W"]
entries=known["entries"]
rotated=known["rotated"]
prior=known["B"]
clipped=root/"D13_j9_factor33_from_6b6df01"
final=own/"final-public"
assert len(entries)==127
pins=data(own/"public-pins.json")
assert len(pins)==31
for rel,path,blob in pins:
    raw=(root/rel).read_bytes()
    assert sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==blob,path
for directory in (clipped,final):
    for line in (directory/"SHA256SUMS").read_text().splitlines():
        h,relative=line.split(maxsplit=1)
        assert sha((directory/relative).read_bytes())==h

def endpoint_info(x,step,n,d,side):
    groups,tail=divmod(n,d)
    assert (side["groups"],side["tail"])==(groups,tail)
    stops=((0,d),((groups-1)*d,n))
    out=[]
    for lo,hi in stops:
        value=1
        for i in range(lo,hi):
            value=value*(x+i*step)%stock
        out.append(dict(indices=[lo,hi],first=x+lo*step,last=x+(hi-1)*step,
                        product_sha256=sha(format(value,"x").encode())))
    assert out==side["seams"]
    return dict(addresses=n,groups=groups,tail=tail,first=x,last=x+(n-1)*step,seams=out)

def step(lane,lo,hi,i):
    line=lanes[lane]
    stride=line["step"]
    x=line["first"]+lo*stride
    y=line["first"]+(hi-1)*stride
    return dict(tile=i,kind="round_robin",x_mod17=lane,degree=8192,indices=[lo,hi],
                addresses=hi-lo,first=x,last=y,step=stride)

def check(directory,i,slot,ancestry):
    file=directory/f"tile-{i:02d}.json"
    argument=data(file)
    assert argument["tile"]==i
    assert all(argument[key]==v for key,v in slot.items() if key!="kind" or key in argument)
    assert argument["plan_sha256"]==sha((directory/"plan.json").read_bytes())
    assert argument["prior_fold_sha256"]==sha((ancestry/"fold.json").read_bytes())
    r=known["read_compact"](file,slot["x_mod17"],*slot["indices"])
    n=slot["addresses"]
    if n==W:
        return r,None
    x,s=slot["first"],slot["step"]
    parts=[]
    for j,part in enumerate(argument["quarters"]):
        count=len(range(j,n,4))
        side=endpoint_info(x+j*s,4*s,count,4096,part)
        parts.append(dict(index_mod4=j,**side))
    assert sum(p["addresses"] for p in parts)==n
    assert max(p["last"] for p in parts)==slot["last"]
    return r,dict(primary=endpoint_info(x,s,n,8192,argument["primary"]),quarters=parts)

front={r:x["coverage"][0][1] for r,x in ((r,data(prior/"fold.json")["lanes"][str(r)]) for r in rotated)}
plan=data(clipped/"plan.json")
new=[]
short=[]
skips=0
i=0
while len(new)<32:
    r=rotated[i%8]
    lo,cap=front[r],lanes[r]["count"]
    i+=1
    if lo==cap:
        skips+=1
        continue
    slot=step(r,lo,min(lo+W,cap),len(new))
    assert slot==plan["slots"][len(new)]
    a,geom=check(clipped,len(new),slot,prior)
    new.append(a)
    if geom is not None:
        assert slot["addresses"]==63910217
        assert [p["addresses"] for p in geom["quarters"]]==[15977555,15977554,15977554,15977554]
        short.append((slot["tile"],r,slot["indices"]))
    front[r]=slot["indices"][1]
assert len(short)==7 and short[0]==(18,2,[1275068416,1338978633])
assert [r for r in rotated if front[r]<lanes[r]["count"]]==[14]
assert plan["next_cursor"]=={"x_mod17":14,"index":1275068416,"round_robin_slot":7}
f13,o13=(data(clipped/f) for f in ("fold.json","omit.json"))
assert known["compact_fold"](entries+new,f13)==10647918847
assert f13["covered_product_sha256"]=="2499cdd4bf4fe0a81d39d044df5700a3396063154ecb1baeb3735bbfc971a54d"
assert known["compact_fold"](entries+new[:18]+new[19:],o13)==10647918847-63910217
assert all(f13["lanes"][str(r)]==o13["lanes"][str(r)] for r in rotated if r!=2)
assert o13["lanes"]["2"]["gaps"]==[[1275068416,1338978633]]
assert o13["next_cursor"]==plan["slots"][18]
print("#3013 32 exact tiles, 7 clipped with scalar seams, first-short omission PASS",short)
entries=entries+new
assert len(entries)==159

slot=step(14,front[14],lanes[14]["count"],0)
cfg=data(final/"plan.json")
assert len(cfg["slots"])==1
actual=cfg["slots"][0]
assert all(actual[k]==v for k,v in slot.items() if k!="kind")
assert slot["indices"]==[1275068416,1338978632] and slot["addresses"]==63910216
assert (slot["first"],slot["last"],slot["step"])==(356132621793313,373968173313793,279072)
last,geometry=check(final,0,slot,clipped)
assert geometry["primary"]["groups"]==7801 and geometry["primary"]["tail"]==4424
assert [(p["addresses"],p["groups"],p["tail"]) for p in geometry["quarters"]]==[(15977554,3900,3154)]*4

def independent_fold(items,target,omitted):
    value=prod(item[3] for item in items)%stock
    assert gcd(value,stock)==target["covered_gcd"]==1
    assert target["covered_product_hex"]==format(value,"x")
    assert target["covered_product_sha256"]==sha(format(value,"x").encode())
    seen=set()
    count=0
    for lane in rotated:
        data_rows=sorted((lo,hi,h) for r,lo,hi,_,h in items if r==lane)
        end=0
        for lo,hi,h in data_rows:
            assert end==lo<hi<=lanes[lane]["count"] and h not in seen
            seen.add(h)
            end=hi
        count+=end
        gap=[[end,lanes[lane]["count"]]] if end<lanes[lane]["count"] else []
        expected=dict(lane_count=lanes[lane]["count"],coverage=[[0,end]],gaps=gap,
                      receipts=[dict(indices=[lo,hi],receipt_sha256=h) for lo,hi,h in data_rows])
        assert target["lanes"][str(lane)]==expected
        assert gap==([[1275068416,1338978632]] if omitted and lane==14 else [])
    assert len(seen)==target["receipt_count"]==len(items)
    assert target["covered_count"]==count==10711829063-63910216*omitted
    assert target["whole_branch_gcd"]==(None if omitted else 1)
    assert target["remaining_addresses"]==63910216*omitted

f16,o16=(data(final/f) for f in ("fold.json","omit.json"))
independent_fold(entries+[last],f16,False)
independent_fold(entries,o16,True)
assert f16["shortened"]==geometry and o16["shortened"] is None
assert f16["final_receipt_sha256"]==last[4] and o16["final_receipt_sha256"] is None
assert o16["covered_product_sha256"]==f13["covered_product_sha256"]
assert f16["covered_product_sha256"]=="09579c5fbd561c896859f3711e8b44535e5315dddfdee14518648204244c44df"
print("#3016 160 compact units, all 8 completely covered, exact clipped seams and omission PASS")

