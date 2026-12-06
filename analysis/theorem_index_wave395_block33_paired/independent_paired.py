"""Independently refold the two public continuations and compute a forecast."""
from argparse import ArgumentParser
from hashlib import sha1, sha256
from json import dumps, loads
from pathlib import Path
from runpy import run_path
import sys

parser=ArgumentParser()
parser.add_argument("public_root",type=Path)
parser.add_argument("wave393",type=Path)
args=parser.parse_args()
root=args.public_root.resolve()
helper=args.wave393.resolve()/"independent_fold.py"
assert sha256(helper.read_bytes()).hexdigest()=="0b5362bfd24d47a890b574dbe35fdac59fe2015dd76443c722eeda60dd52b8db"
saved=sys.argv[:]
try:
    sys.argv=[str(helper),str(root)]
    base=run_path(str(helper))
finally:
    sys.argv=saved
sha,canon,data=base["sha"],base["canon"],base["data"]
read_compact,compact_fold=base["read_compact"],base["compact_fold"]
W=8192**2
names=base["names"]
lanes=base["lane"]
assert base["W"]==W and names==(2,13,12,5,4,15,3,14)
total=sum(d["count"] for d in lanes.values())
assert total==10711829063
rotated=names[6:]+names[:6]
assert rotated==(3,14,2,13,12,5,4,15)
pins=loads((Path(__file__).parent/"public_pins.json").read_bytes())
assert len(pins)==25
for rel,head,public,blob in pins:
    raw=(root/rel).read_bytes()
    assert sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==blob,(head,public)

preceding=root/"D13_j9_factor33_next32"
A=root/"D13_j9_factor33_after3001"
B=root/"D13_j9_factor33_from_0b741ed9"
carry=data(preceding/"fold.json")
entries=base["rows"]+base["new"]
assert len(entries)==63
assert carry["covered_product_sha256"]=="87c57eaaea1e1b53526e1e279e4722726fe6258fd8816c40c4e57ee7c28b0b01"
assert sha((preceding/"fold.json").read_bytes())=="0b8d7c53ffbc025756c1ecde0c1657e328bf4f19662b4c934b1cafac6b732443"
assert compact_fold(entries,carry)==4227858432 and carry["remaining_addresses"]==6483970631
print("#3001 bound, full carried product and fold digest PASS")

def verify(current,preceding,entries,expected):
    for line in (current/"SHA256SUMS").read_text().splitlines():
        h,rel=line.split(maxsplit=1)
        assert sha((current/rel).read_bytes())==h
    old=data(preceding/"fold.json")
    old_plan=data(preceding/"plan.json")
    assert old["next_cursor"]==old_plan["next_cursor"]
    assert old["next_cursor"]["x_mod17"]==3 and old["next_cursor"]["round_robin_slot"]==6
    lo_by_lane={}
    for lane in names:
        row=old["lanes"][str(lane)]
        intervals=row["coverage"]
        assert len(intervals)==1 and intervals[0][0]==0
        lo_by_lane[lane]=intervals[0][1]
    predecessor_fold=sha((preceding/"fold.json").read_bytes())
    plan=dict(phase=9,key=[1,17],block=33,degree=8192,pinned_lane_order=list(names),
              carry_covered=old["covered_count"],carry_remaining=old["remaining_addresses"],
              previous_fold_sha256=predecessor_fold,
              previous_manifest_sha256=sha((preceding/"SHA256SUMS").read_bytes()))
    slots,new=[],[]
    for j,lane in enumerate(rotated*4):
        L=lanes[lane]
        i0=lo_by_lane[lane]
        i1=i0+W
        assert i1<=L["count"]
        step=L["step"]
        first=L["first"]+step*i0
        last=L["first"]+step*(i1-1)
        assert first%17==last%17==lane and last<=L["last"]
        slot=dict(tile=j,kind="round_robin",x_mod17=lane,degree=8192,indices=[i0,i1],
                  addresses=W,first=first,last=last,step=step)
        slots.append(slot)
        item=current/f"tile-{j:02d}.json"
        sealed=data(item)
        assert all(sealed[k]==v for k,v in slot.items())
        assert sealed["prior_fold_sha256"]==predecessor_fold
        assert sealed["plan_sha256"]==sha((current/"plan.json").read_bytes())
        new.append(read_compact(item,lane,i0,i1))
        lo_by_lane[lane]=i1
    plan["slots"]=slots
    plan["next_cursor"]=dict(x_mod17=3,index=lo_by_lane[3],round_robin_slot=6)
    assert canon(plan)==(current/"plan.json").read_bytes()
    found=data(current/"fold.json")
    omitted=data(current/"omit.json")
    assert found["tile_sha256"]=={str(i):x[4] for i,x in enumerate(new)}
    assert omitted["tile_sha256"]=={str(i):x[4] for i,x in enumerate(new) if i}
    after=entries+new
    covers=compact_fold(after,found)
    less=compact_fold(entries+new[1:],omitted)
    assert covers-less==W and omitted["remaining_addresses"]-found["remaining_addresses"]==W
    assert all(omitted["lanes"][str(lane)]==found["lanes"][str(lane)] for lane in names if lane!=3)
    gap=set(map(tuple,omitted["lanes"]["3"]["gaps"]))-set(map(tuple,found["lanes"]["3"]["gaps"]))
    assert gap=={tuple(slots[0]["indices"])} and omitted["next_cursor"]==slots[0]
    assert found["next_cursor"]==plan["next_cursor"]
    assert data(current/"cursor.json")=={"sealed_prefix":32,"next_cursor":plan["next_cursor"]}
    ecover,eremain,digest,minimum=expected
    assert (covers,total-covers,found["covered_product_sha256"])==(ecover,eremain,digest)
    assert len({x[4] for x in after})==len(after)
    print(current.name,"32 intervals PASS",len(after),covers,total-covers,"gap omitted",*sorted(gap))

    # Forecast mathematically minimal count for clipped primaries of
    # capacity W. This block does not run an engine or seal any interval.
    count=0
    rescaling=[]
    for lane in names:
        remaining=lanes[lane]["count"]-lo_by_lane[lane]
        intervals=found["lanes"][str(lane)]["gaps"]
        assert intervals==[[lo_by_lane[lane],lanes[lane]["count"]]]
        full,clipped=divmod(remaining,W)
        needed=full+int(clipped>0)
        if clipped:
            assert 2<=clipped//8192<8192
            assert all(2<=len(range(j,clipped,4))//4096<4096 for j in range(4))
        assert (needed-1)*W<remaining<=needed*W
        rescaling.append((lane,remaining,needed,clipped))
        count+=needed
    assert sum(x[1] for x in rescaling)==eremain
    assert count==minimum
    print("forecast lane, remaining addresses, minimal primaries, clipped last length:",rescaling,"total",count)
    return after

expected_A=(6375342080,4336486983,"09fa8d86689c1fd199de67b0f92060ea5a92666be710d06d7f0f7850a29f3a5d",65)
expected_B=(8522825728,2189003335,"74f6f9ad944f1a0862e995ed5657ef36ab2c682037ee21324aae58e468bff3c1",33)
entries=verify(A,preceding,entries,expected_A)
assert sha((A/"fold.json").read_bytes())=="0b741ed9c172a9dd857edbd64e39ec0bd503d3707199e3249e66de6565b2c222"
entries=verify(B,A,entries,expected_B)
assert sha((B/"fold.json").read_bytes())=="6b6df01b17252c0296811923c71f47d381481e26a07e9759f6461efd1042f941"
assert len(entries)==127

