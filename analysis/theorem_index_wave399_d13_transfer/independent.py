"""Independent CRT bands and full-subset audit, using the public proofs only."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import file_digest,sha256
from itertools import combinations_with_replacement
from json import loads
from lzma import decompress
from math import gcd,isqrt,prod
from pathlib import Path

parser=ArgumentParser()
parser.add_argument("--inputs",required=True,type=Path)
parser.add_argument("--scope",required=True,type=Path)
parser.add_argument("--singleton",required=True,type=Path)
args=parser.parse_args()
D=args.inputs
pins={
 "projection.xz":"c8acb8bc6d25649ef675b1440c2492b2682932b04f356320e848098dbe07c144",
 "stocks.json":"4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa",
 "order-caps.zip":"0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957",
 "handoff.json":"06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65",
 "block30-fold.json":"0f96e242d239f9260adeeb20b594ff89efa262d5b597ccc5f29104e6dec55ce6",
 "block30-tail.json":"b445731e5bd79544d4c43b74311eac8edf7ae0e3e932329fd9bbfc8d7f5c8e0b",
 "block31-fold.json":"70b765d6cba439f8b32982845fe764e2158e32fd6ae733776a50d29a289141c7",
 "block33-fold.json":"a0bb357eb751973d1b291b3f405669a180d9ecb7b478993f784d1f035cd7eb37",
 "block33-scope.json":"461e32f9a5433f6ad75f6c8b3988419414116877a7d1f10f1c14494b1f819c6e",
 "signed-bounds.json":"3ae22285b41ccd1cd280a9a6d2657f60447c1a10f927375d51c738ca83cbd0ec",
 "signed-route.json":"761cdef4dfa4e7b2aa87cbc3abd7eb87206a5da7aeb0465cde6451f08f035551",
}
for rel,digest in pins.items():
    with (D/rel).open("rb") as f:
        assert file_digest(f,"sha256").hexdigest()==digest,rel

def data(rel):
    return loads((D/rel).read_bytes())
def sha(raw):
    return sha256(raw).hexdigest()
def cd(n,d):
    return -(n//-d)
def start(lo,r,step):
    return r+cd(lo-r,step)*step
def last(hi,r,step):
    return r+(hi-r)//step*step
def crt(a,m,b,n):
    x=(b*m*pow(m,-1,n)+a*n*pow(n,-1,m))%(m*n)
    assert x%m==a%m and x%n==b%n
    return x
def primes(n):
    return [p for p in range(2,n+1) if n%p==0 and all(p%d for d in range(2,isqrt(p)+1))]
def span(lo,hi,r,step):
    return (cd(lo-r,step),(hi-r)//step)
def add(span):
    return max(0,span[1]-span[0]+1)
def union(intervals):
    count=0
    end=None
    for lo,hi in sorted(intervals):
        if lo>hi:
            continue
        cut=lo if end is None else max(lo,end+1)
        count+=max(0,hi-cut+1)
        end=hi if end is None else max(end,hi)
    return count
def partition(rows,count):
    end=0
    ids=set()
    for row in sorted(rows,key=lambda row:row["indices"]):
        lo,hi=row["indices"]
        assert lo==end<hi<=count and row["receipt_sha256"] not in ids
        end=hi
        ids.add(row["receipt_sha256"])
    assert end==count
    return ids

src=decompress((D/"projection.xz").read_bytes())
assert sha(src)=="82e0ef40d83058c0ca1f12aef98e6fb51f0e816da1769b31df046e119fe7d034"
archive=loads(src)
original=data("handoff.json")
certs={i:data(f"block{i}-fold.json") for i in (30,31,33)}
scope=data("block33-scope.json")
bounds=data("signed-bounds.json")
tail=data("block30-tail.json")
pinned=loads(args.scope.read_bytes())
n0=loads(args.singleton.read_bytes())
assert sha(args.scope.read_bytes())=="0e4aabeae3d58042fdd08a97a90a2c5b8c4ea68edf40ab12944a633838c373a1"
assert sha(args.singleton.read_bytes())=="cb157fc0f301dddc4082d63737f9385b4f173da6b1fd3498f6c6fdba7b62e679"
assert original["key"]==[1,17] and original["phase"]==9 and original["receiver_U_tag"]==1694572635
assert original["signed_window_excluded"] and original["signed_bounds_sha256"]==pins["signed-bounds.json"]
assert original["prime_floor_proof_sha256"]==pins["order-caps.zip"]
B,F=original["prime_floor"],original["denominator"]
EL,EU=original["e_inclusive"]
assert B==296728550909 and F==44207255603145529268429377537
assert F*B**3>EU and F*max(w["s"] for w in archive["windows"])<EL
assert EL==bounds["e_inclusive"][0] and EU==bounds["e_inclusive"][1]
hexstocks=dict(data("stocks.json"))
stocks={i:int(raw,16) for i,raw in hexstocks.items()}
orders={29:2448,30:2736,31:5168,32:7344,33:8208,35:46512}
prodstock=prod(stocks.values())
minp={}
for i,d in orders.items():
    modulus=stocks[i]
    assert gcd(modulus,prodstock//modulus)==1
    assert pow(3,d,modulus)==1 and all(gcd(pow(3,d//p,modulus)-1,modulus)==1 for p in primes(d))
    assert d%32==16 and (i==31 or d%9==0)
    minp[i]=start(B,1,d)
for i,a in certs.items():
    assert (a["phase"],a["key"],a["whole_branch_gcd"])==(9,[1,17],1)
    assert original["blocks"][str(i)]==dict(covered=a["covered_count"],gaps=[],whole_gcd=1,
                                             fold_sha256=pins[f"block{i}-fold.json"])

# Record certified finite APs as (first, last, residue, step).
old30=bounds["factor_intervals"]["30"]
P30=(start(B,1,5472),old30["last"],1,5472)
assert P30[0]==old30["first"] and add(span(*P30))==certs[30]["covered_count"]==old30["count"]
assert partition(certs[30]["interval_receipts"],old30["count"])
assert certs[30]["tile_sha256"]["23"]==pins["block30-tail.json"]
assert tail["block30_sha256"]==sha(hexstocks[30].encode()) and tail["last"]==P30[1]
assert gcd(int(tail["primary"]["product_hex"],16),stocks[30])==1
r31=crt(crt(5,9,17,32),288,1,323)
P31=(start(B,r31,93024),bounds["block31_floor"]-93024,r31,93024)
assert P31[1:]==(373968869086193,56849,93024)
assert P31[1]<=isqrt(EU//F)<P31[1]+93024
assert add(span(*P31))==certs[31]["covered_count"]==4016943376
assert certs[31]["block31_sha256"]==sha(hexstocks[31].encode())
assert partition(certs[31]["interval_receipts"],certs[31]["covered_count"])
all_ids=set()
P33={}
for row in scope["lanes"]:
    r=row["x_mod17"]
    m=279072
    residue=crt(1,16416,r,17)
    first=start(B,residue,m)
    stop=row["last"]
    assert (first,add(span(first,stop,residue,m)),m)==(row["first"],row["count"],row["step"])
    assert stop%m==residue
    rec=certs[33]["lanes"][str(r)]
    assert rec["coverage"]==[[0,row["count"]]] and rec["gaps"]==[]
    ids=partition(rec["receipts"],row["count"])
    assert not all_ids&ids
    all_ids|=ids
    P33[r]=first,stop,residue,m
assert set(P33)=={2,3,4,5,12,13,14,15} and len(all_ids)==160
assert certs[33]["covered_count"]==sum(add(span(*p)) for p in P33.values())==10711829063
whole=int(certs[33]["covered_product_hex"],16)
assert gcd(whole,stocks[33])==1 and sha(format(whole,"x").encode())==certs[33]["covered_product_sha256"]

def contains(cap,cert):
    first,stop,r,step=cert
    assert first==start(B,r,step) and stop%step==r
    # Use the published stricter cap, then check both actual progression endpoints.
    if cap>stop:
        return False
    limit=last(cap,r,step)
    return limit<first or first<=limit<=stop

for cert in (P30,P31,*P33.values()):
    assert contains(cert[1],cert) and not contains(cert[1]+cert[3],cert)
    assert start(B,cert[2],cert[3])==cert[0]
print("exact CRT progressions, prime orders, stock binds and inclusive endpoint controls PASS")

labels=[(i,) for i in orders]+list(combinations_with_replacement(orders,2))
hert={k:(gcd(*(orders[i] for i in k)),prod(minp[i] for i in k)) for k in labels}
Q=32*17*19
M=3**19
S=Q*M
assert Q==archive["period"] and S==12013134522912
assert (archive["root"]["1"]+archive["root"]["17"])%archive["root_modulus"]==0
assert archive["root_modulus"]%M==0 and all(S%d==0 for d,_ in hert.values())

def pair_orient(edge):
    if len(edge)==1 or edge[0]==edge[-1]:
        return [edge]
    return [edge,tuple(reversed(edge))]

def coverage(orient,hi,v9,v32,r17):
    if len(orient)==1:
        roles=[(orient[0],None,hi)]
    else:
        i,j=orient
        roles=[(i,j,min(isqrt(hi),hi//minp[j])),(j,i,hi//minp[i])]
    hit=set()
    for block,other,cap in roles:
        if block==30 and contains(cap,P30):
            hit.add(30)
        if block==31 and other!=31 and (v9,v32)==(5,17) and contains(cap,P31):
            hit.add(31)
        if block==33 and r17 in P33 and (other is None or orders[other]%17==0) and contains(cap,P33[r17]):
            hit.add(33)
    return sorted(hit)

claims={tuple(x["key"]):x for x in pinned["keys"]}
olds={}
narrow=0
removed_total=0
alt=[]
stats=Counter()
keyset=set()
for row in archive["windows"]:
    s,phi=row["s"],row["phase"]
    key=(s,phi)
    assert key not in keyset
    keyset.add(key)
    q=claims[key]
    E=F*s
    lo,hi=cd(EL,E),EU//E
    assert [lo,hi]==row["physical"]
    v32=phi*pow(E,-1,32)%32
    v3=archive["root"][str(phi)]*(1+3**18)*pow(E,-1,M)%M
    counts=[0,0,0,0]
    before_labels,uncovered,removed,r17s=set(),set(),set(),set()
    observed_bases=set()
    witness=None
    for r,base,stop,_,deep,alpha,gamma,archive_counts in row["states"]:
        assert base not in observed_bases and 0<=base<Q
        observed_bases.add(base)
        assert (r,v32,stop)==(base%323,base%32,(hi-base)//Q)
        v=crt(base,Q,v3,M)
        quotient=(v-base)//Q
        assert (quotient-alpha-gamma*3**18)%M==0
        out,after31,after,sorted_only=[],[],[],[]
        tags=[]
        for e in labels:
            order,bottom=hert[e]
            minimum=max(lo,bottom)
            if v%order!=1 or minimum>hi:
                continue
            tags.append((list(e),cd(minimum-base,Q)))
            ints=span(minimum,hi,v,S)
            if add(ints)==0:
                continue
            out.append(ints)
            before_labels.add(e)
            for pos,o in enumerate(pair_orient(e)):
                hits=coverage(o,hi,v3%9,v32,base%17)
                if 31 not in hits:
                    after31.append(ints)
                if hits:
                    removed.add((o,tuple(hits)))
                else:
                    after.append(ints)
                    uncovered.add(o)
                    r17s.add(r%17)
                    if witness is None:
                        u=v+ints[0]*S
                        assert lo<=u<=hi and EL<=E*u<=EU
                        witness=dict(u=u,e=E*u,orientation=list(o))
                    if pos==0:
                        sorted_only.append(ints)
        assert [[l,k] for l,k in tags]==deep[1]
        assert union(out)==archive_counts[8]
        for j,cc in enumerate((out,after31,after,sorted_only)):
            counts[j]+=union(cc)
    assert counts[0]==row["counts"][8]==q["before"]
    if key==(1,17):
        assert counts[0]==1960786626833143 and q["after"]==0
        stats["previously_sealed"]+=1
        continue
    assert counts[1:3]==[q["after31"],q["after"]] and [v3%9,v32]==[q["u_mod9"],q["u_mod32"]]
    assert hi//min(minp.values())==q["max_pair_factor"]
    assert sorted(map(list,before_labels))==q["initial_allocations"]
    assert sorted(map(list,uncovered))==q["remaining_orientations"]
    assert sorted(r17s)==q["surviving_u_mod17"] and witness==q["projected_control"]
    assert [dict(orientation=list(x),cover_blocks=list(y)) for x,y in sorted(removed)]==q["removed_orientations"]
    disposition="empty" if counts[0]==0 else ("transfer_closed" if counts[2]==0 else "open")
    assert disposition==q["status"]
    if disposition=="transfer_closed":
        assert q["reason"]==("block31" if counts[1]==0 else "blocks30_33")
    stats[disposition]+=1
    olds[key]=q
    removed_total+=counts[0]-counts[2]
    narrow+=(disposition=="open" and counts[2]<counts[0])
    if counts[3]!=counts[2]:
        alt.append((key,counts[2],counts[3]))

assert len(keyset)==74 and len({x for x,y in keyset})==37 and {y for _,y in keyset}=={1,17}
assert stats==pinned["status_counts"] and narrow==43
assert removed_total==pinned["projection_removed_in_new_keys"]==74837153510987
assert (olds[6529,1]["before"],olds[6529,1]["after"])==(4204474310867,0)
assert (olds[55777,1]["before"],olds[55777,1]["after"],olds[55777,1]["surviving_u_mod17"])==(492156494172,246078247088,[7,8,9,10])
assert (olds[1,1]["u_mod9"],olds[1,1]["u_mod32"])==(4,1)
assert olds[1,1]["before"]==olds[1,1]["after"]
ways31=[k for k,v in olds.items() if v["reason"]=="block31"]
ways30_33=[k for k,v in olds.items() if v["reason"]=="blocks30_33"]
assert len(ways31)==len(ways30_33)==7
print("all 74 signed bands, all labels, both orientations and all projections PASS",dict(stats))
print("seven closures via 31",ways31)
print("seven closures via 30/33",ways30_33)
print("open narrowed",narrow,"removed",removed_total)
assert alt==[((17,1),273933425807570,201845682173999),((289,17),14417548726714,11873275421999)]
assert sum(r["before"] for r in claims.values())==4939057114990542
assert sum(r["after"] for r in claims.values())==2903433334646412
print("sorted-orientation-only undercount controls",alt)

target=pinned["controls"]["paired_and_singleton"]
s,phi=target["key"]
lo,hi=cd(EL,F*s),EU//(F*s)
primes9=(1,2,4,5,7,8)
# Enumerate actual CRT classes without reusing the producer's pair table.
classmap={r%9:r for r in range(1,93024,323)
          if gcd(r,9)==1 and r%32==(1 if r%3==1 else 17)}
good=[]
lost=[]
for x in primes9:
    for y in primes9:
        if x*y%9!=5:
            continue
        rx,ry=classmap[x],classmap[y]
        assert rx*ry%32==17
        cap=min(isqrt(hi),hi//start(B,ry,93024))
        point=start(B,rx,93024)
        entries=add(span(B,cap,rx,93024))
        row=dict(smaller_mod9=x,larger_mod9=y,smaller_mod93024=rx,
                 first=point,upper=cap,addresses=entries)
        if 5 in (x,y):
            assert contains(hi//B,P31)
            lost.append(entries)
        else:
            good.append(row)
assert sorted(good,key=lambda row:row["smaller_mod93024"])==sorted(target["paired_roles"],key=lambda row:row["smaller_mod93024"])
assert sum(r["addresses"] for r in good)==7447280 and sum(lost)==3723640
assert 15668194388==(hi-lo)//B==target["maximum_cofactor_width"]<12013134522912
assert all(r*r%32==1 for r in (1,17)) and target["key"]==[633313,17]
# Count the singleton's own u progression, before applying optional gates.
E=F*s
v3=archive["root"][str(phi)]*(1+3**18)*pow(E,-1,M)%M
v32=phi*pow(E,-1,32)%32
r=crt(crt(v32,32,1,323),Q,v3,M)
first=start(lo,r,S)
count=add(span(lo,hi,r,S))
assert count==387009786 and target["singleton_progression"]==dict(first=first,stride=S,addresses=count)
gates={p:set(a) for p,a in data("signed-route.json")["gate_data"]}
assert gcd(E*S,11*41)==1
res=[j for j in range(451) if all(s*(first+S*j)%p in gates[p] for p in (11,41))]
assert len(res)==80 and res==n0["joint_index_classes"]
after=sum(add(span(0,count-1,j,451)) for j in res)
only11=[j for j in range(11) if s*(first+S*j)%11 in gates[11]]
assert sum(add(span(0,count-1,j,11)) for j in only11)==140730832
assert after==n0["after11_and41"]==68649185
print("separate 633313,17 singleton 387009786, gated 68649185, and four paired classes 7447280 PASS")

