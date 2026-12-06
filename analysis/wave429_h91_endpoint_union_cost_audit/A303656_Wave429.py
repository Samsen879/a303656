#!/usr/bin/env python3
"""Wave 429 | 原 H91 有限宽度带的端点与修补计数独立审计。

python3 -I -B A303656_Wave429.py [已装配工作区根目录]
#3136 cfb49c3cc067d25c1b51e8e0dee102171b81d326
analysis/h91_width_union_cost_certificate
前序 #3131 b7a1d332fe2428778cfe2a72fe3f07d597cee7d7
前序 #3126 9153c89373a5b994d14b859473044cc0e764701c

B=(G OR U)+r=G+(1-G)U+r，其中 r=(1-U)(S_true-G)。深一层
无命中时 r=0；未同步行已否决或稳定奇截断已否决时 r 也为零。
其余边侧分别读真实深估值，按固定素数次序遇奇即停。每个正
修补至少花一次读取，所以 E+R >= F_out+F_in-2|G|。
unmatched 另扣两侧同一步皆有 gated event 的两次计费，故不
继承上述全宽度下界。这里的 unmatched 只在 13 个列明宽度比较。

结果：完整整数宽度带内，端点计数加读取的唯一最优宽度为
1999999996826844，总成本 131533 = 131473 + 60。其余宽度至少
140171。13 个已核宽度中此处的 unmatched 加读取为 123009。
在宽度 1999999996448628 有独立字面正修补，见脚本控制。

独立路线：按原根类的物理地址展开端条中的字面奇估值，逐地址
计重，完整重算所有两侧 / 共闸矩及修补账。扩展入端条的重叠
缺陷最大值用排序坐标和前缀权计算；以真实完整签名逐一套用
逐行截断计数上界。没有重扫长度约 2e15 的窗口或写入任何文件。
"""
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict
from hashlib import sha1, sha256
from itertools import accumulate
from pathlib import Path
from re import finditer
from runpy import run_path
from sys import argv

ROOT = Path(argv[1]).resolve() if len(argv)>1 else Path(__file__).resolve().parent
DRAFT = ROOT/"h91-width-union-pub"
PIN = "37bd727af5fd38f0200b536bdd7d3c902ca120c2b26bd6d43aea2a1dce57e079"
BLOBS = {
    "PROOF.md": "5d1c3c078a299f9d1d58b8b5bbef1f9a4f6583a0",
    "ROOT_REPLAY.txt": "ec91a1e2fa8433e56a803ddc30f7de4937d0dcfd",
    "SHA256SUMS.txt": "868b211e416c38f59d4d9cbd90e3651e7bb2c777",
    "h91_boundary_event_sweep.py": "6ef340e439c972d5a444ac3735c5bc706b697875",
    "h91_compressed_odd_shell_union.py": "050035a8a50b0e43642b89ac410d5481a6dd4872",
    "h91_mixed_synchronization.py": "7dd75eabb90355970e7ede8b046aa595aa77d483",
    "h91_width_lcm_optimum.py": "0ab35aeea914f05ce6ae570820ed8705258e0d52",
    "h91_width_union_certificate.py": "3066fc6cda253544ef5888813000a4988d47e30f"
}
LEFT, SPAN = 1000000003000000,2**20
RIGHT = LEFT+SPAN-1
LOW,HIGH = 1999999990000001,2000000010000001
WIN,A,B = 1999999996826844,2000000003238800,2000000006444778


def starts(a,m,lo,hi):
    return range(lo+(a-lo)%m,hi+1,m)


def count_class(a,m,lo,hi):
    return (hi-a)//m-(lo-1-a)//m


def odd_addresses(orbit,p,lo,hi):
    T,roots=orbit.roots[p]
    for a,(child,_) in roots.items():
        m=p*T
        for k in starts(a,T,lo,hi):
            if (k-child)%m:
                yield k
        for k in starts(child,m,lo,hi):
            if orbit.depth(p,k,2)[0]%2:
                yield k


def true_vector(orbit,primes,lo,hi,save_defects=False):
    values=bytearray(hi-lo+1)
    defects={}
    for p in primes:
        for k in odd_addresses(orbit,p,lo,hi):
            i=k-lo
            old=values[i]
            if old and save_defects:
                defects[k]=old
            values[i]=old+1
    return values,defects


def clipped_rows(active):
    values=bytearray(SPAN)
    for row,d in active:
        for j in range(1,d+1,2):
            m=row.periods[j-1]
            for i,a in enumerate(row.residue_layers[j-1]):
                if j==d:
                    cut=None
                else:
                    cut=(row.residue_layers[j][i],row.periods[j])
                    assert cut[0]%m==a
                for k in starts(a,m,LEFT,RIGHT):
                    if cut is None or (k-cut[0])%cut[1]:
                        values[k-LEFT]+=1
    return values


def literal(orbit,k):
    out=[]
    for p,(m,roots) in sorted(orbit.roots.items()):
        if k%m in roots:
            d,digit=orbit.depth(p,k,1)
            out.append((p,d,digit))
    return tuple(out)


def read_repair(orbit,active,w,x,y,g):
    high=defaultdict(lambda:[set(),set()])
    for row,d in active:
        for a in row.residue_layers[d]:
            m=row.periods[d]
            for side in (0,1):
                for k in starts(a-side*w,m,LEFT,RIGHT):
                    high[k-LEFT][side].add(row.prime)
    live=reads=net=0
    signs=Counter()
    side_signed=[0,0]
    shared_side_repairs=[]
    for i,tags in sorted(high.items()):
        k=i+LEFT
        profile0={}
        profile1={}
        for row,d in active:
            for out,offset in ((profile0,0),(profile1,w)):
                depth=max((e for e in range(1,d+1)
                           if (k+offset)%row.periods[e-1] in row.residue_layers[e-1]),default=0)
                out[row.prime]=depth
        assert profile0==profile1 and g[i]==sum(v%2 for v in profile0.values())
        common=bool(g[i])
        old=reads
        repairs=[]
        for side,tag in enumerate(tags):
            non_sync=bool((x,y)[side][i])
            exact_high={p:orbit.depth(p,k+side*w,profile0[p]+1)[0]%2 for p in sorted(tag)}
            stable={p for p,d in profile0.items() if d%2 and p not in tag}
            actual=bool(stable or any(exact_high.values()))
            r=int(actual)-int(common) if not non_sync else 0
            calls=0
            if not (non_sync or stable):
                for odd in exact_high.values():
                    calls+=1
                    if odd:
                        break
            assert abs(r)<=calls and (not r or tag)
            reads+=calls
            signs[r]+=1
            side_signed[side]+=r
            repairs.append(r)
        net+=repairs[0]-repairs[1]
        live+=reads>old
        if reads-old>1:
            shared_side_repairs.append((k,reads-old,tuple(repairs)))
    positive,negative=signs[1],signs[-1]
    assert reads>=positive+negative>=positive
    assert tuple(side_signed)==(side_signed[0],side_signed[0]-net)
    return (len(high),live,reads,net),(positive,negative),tuple(side_signed),shared_side_repairs


def exact_cost(orbit,active,w,leftfull,rightfull):
    synced={row.prime for row,d in active}
    unsynced=set(orbit.roots)-synced
    x,_=true_vector(orbit,unsynced,LEFT,RIGHT)
    y,_=true_vector(orbit,unsynced,LEFT+w,RIGHT+w)
    g=clipped_rows(active)
    ep=[0,0]
    unmatched=coincident=overlaps=0
    moment=[0,0,0]
    triple=None
    first_cancel=None
    high_example=None
    for i,(a,b,c) in enumerate(zip(x,y,g)):
        if a+b>1 or (a+b and c):
            overlaps+=1
            if a+b+c>=4 and high_example is None:
                high_example=(i+LEFT,a,b,c)
        moment[0]+=a*(a-1)//2+b*(b-1)//2
        moment[1]+=a*b
        moment[2]+=(a+b)*c
        r,s=bool(a and not c),bool(b and not c)
        ep[0]+=r
        ep[1]+=s
        unmatched+=r!=s
        coincident+=r and s
        if r and s and first_cancel is None:
            first_cancel=i+LEFT
        if a and b and c and triple is None:
            triple=(i+LEFT,a,b,c)
    work,signs,sides,multireads=read_repair(orbit,active,w,x,y,g)
    _,_,reads,_=work
    gate=SPAN-g.count(0)
    assert sum(ep)-2*coincident==unmatched
    assert (leftfull,rightfull)==tuple(e+gate+r for e,r in zip(ep,sides))
    assert sum(sides)==signs[0]-signs[1]
    assert sum(ep)+reads>=leftfull+rightfull-2*gate
    raw=[sum(x),sum(y)]
    assert sum(ep)>=max(0,sum(raw)-moment[0]-moment[2])
    assert unmatched>=max(0,sum(raw)-moment[0]-2*moment[1]-moment[2])
    return dict(raw=raw,pairs=moment,endpoints=ep,unmatched=unmatched,work=work,
                costs=(sum(ep)+reads,unmatched+reads),overlaps=overlaps,
                signs=signs,sides=sides,gate=gate,coincident=coincident,triple=triple,
                cancel=first_cancel,higher=high_example,multi=multireads)


def peak_defect(defects,low,high):
    coordinates=sorted(defects)
    running=[0]+list(accumulate(defects[k] for k in coordinates))
    def total(start):
        a=bisect_left(coordinates,start)
        b=bisect_right(coordinates,start+SPAN-1)
        return running[b]-running[a]
    # A strict increase occurs only at an entering defect. Also test both
    # closed endpoints, even when there is no entrance there.
    candidates={low,high}
    candidates.update(k-SPAN+1 for k in coordinates if low<=k-SPAN+1<=high)
    peak=max(total(a) for a in candidates)
    return peak,min(a for a in candidates if total(a)==peak)


def direct_site(orbit,active,k,w):
    index={row.prime:d for row,d in active}
    ends=[]
    gate=[]
    labels=[]
    for pos in (k,k+w):
        vals=literal(orbit,pos)
        labels.append(vals)
        ends.append(sum(e%2 for p,e,_ in vals if p not in index))
        gate.append(sum(min(e,index[p])%2 for p,e,_ in vals if p in index))
    assert gate[0]==gate[1]
    return (*ends,gate[0]),labels


def positive_control(orbit,rows):
    w,k=1999999996448628,1000000004019995
    assert LOW<=w<=HIGH and LEFT<=k<=RIGHT
    active=[(row,d) for row in rows if (d:=row.depth(w))]
    caps={row.prime:d for row,d in active}
    counts,labels=direct_site(orbit,active,k,w)
    assert counts==(0,0,0) and caps[823]==2
    assert labels==[((823,2,220),),((823,3,501),)]
    # The genuine right address is a cap+1 hit. Verify the original
    # early-exit rule on this single point without evaluating the width.
    tag=[]
    for row,d in active:
        for side in (0,1):
            if (k+side*w)%row.periods[d] in row.residue_layers[d]:
                tag.append((side,row.prime))
    assert tag==[(1,823)]
    assert (sum(int(any(d%2 for _,d,_ in r)) for r in labels),len(tag))==(1,1)
    print("native positive repair",w,k,k+w,"literal",labels,
          "G,U_out,U_in",counts,"repairs",(0,1),"reads",1)


def main():
    for name,h in BLOBS.items():
        raw=(DRAFT/name).read_bytes()
        assert sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==h,name
    source=ROOT/"wave427-input"/"independent.py"
    assert sha256(source.read_bytes()).hexdigest()==PIN
    ns=run_path(str(source))
    orbit=ns["load_orbit"]()
    rows=ns["row_tables"](orbit)
    positive_control(orbit,rows)
    assert (len(orbit.roots),sum(len(r) for _,r in orbit.roots.values()))==(103,221)
    left,_=true_vector(orbit,orbit.roots,LEFT,RIGHT)
    right,defects=true_vector(orbit,orbit.roots,LEFT+LOW,RIGHT+HIGH,True)
    full_left=SPAN-left.count(0)
    peak,k=peak_defect(defects,LEFT+LOW,LEFT+HIGH)
    row_floor=sum(len(roots)*(SPAN//m-(-(-SPAN//(p*m)))) for p,(m,roots) in orbit.roots.items())
    assert (full_left,row_floor,peak,len(defects))==(125240,132388,7611,145266)
    incoming_floor=row_floor-peak
    print("literal outgoing",full_left,"incoming floor",incoming_floor,
          "row floor",row_floor,"peak defect",peak,"at left",k,"overlap sites",len(defects))

    periods={m for row in rows for m in row.periods[:-1]}
    states=ns["lattice"](periods,LOW,HIGH)
    assert len(periods)==134 and len(states)==3407
    bounds={}
    for m in states:
        assert ns["color"](m,periods)==m
        chosen=[(row,d) for row in rows if (d:=row.depth(m))]
        gate_upper=sum(row.clipped[d] for row,d in chosen)
        bounds[m]=full_left+incoming_floor-2*gate_upper
    native={1}
    survivors=[]
    for w,m in ns["width_colors"](periods,LOW,HIGH):
        native.add(m)
        if bounds[m]<=131533:
            survivors.append(w)
    assert len(native)==3288 and survivors==[WIN]
    outside=min(bounds[m] for m in native if m!=ns["color"](WIN,periods))
    coarse=min(v for v in bounds.values() if v>131533)
    assert outside==coarse==140171
    print("true signature lower bound",len(states),len(native),
          "one survivor",survivors,"others",outside,"winner lower",bounds[ns["color"](WIN,periods)])

    proof=(DRAFT/"ROOT_REPLAY.txt").read_text()
    pattern=(r"width (\d+) old credit (\d+) raw \[(\d+), (\d+)\] pairs "
             r"\[(\d+), (\d+), (\d+)\] moment lower \((\d+), (\d+)\) gated endpoints "
             r"\[(\d+), (\d+)\] gated unmatched (\d+) high steps, live, probes, net repair "
             r"\((\d+), (\d+), (\d+), (-?\d+)\) cost \((\d+), (\d+)\) overlap sites (\d+)")
    checked={}
    for hit in finditer(pattern,proof):
        w,old,x0,y0,p0,p1,p2,joint_lower,un_lower,e0,e1,un,h,live,reads,net,primary,secondary,n=map(int,hit.groups())
        assert (joint_lower,un_lower)==(max(0,x0+y0-p0-p2),max(0,x0+y0-p0-p2-2*p1))
        active=[(row,d) for row in rows if (d:=row.depth(w))]
        offset=w-LOW
        full_right=SPAN-right.count(0,offset,offset+SPAN)
        v=exact_cost(orbit,active,w,full_left,full_right)
        assert v["raw"]==[x0,y0] and v["pairs"]==[p0,p1,p2] and v["endpoints"]==[e0,e1]
        assert v["unmatched"]==un and v["work"]==(h,live,reads,net)
        assert v["costs"]==(primary,secondary) and v["overlaps"]==n
        assert w not in checked
        checked[w]=(old,primary,secondary)
        print("exact width",w,"row/endpoint/unmatched",checked[w],
              "repair high/live/reads/net",v["work"],"positive/negative",v["signs"],
              "signed sides",v["sides"],"full right",full_right,"common union",v["gate"],"coincident",v["coincident"])
        if w==WIN:
            print("winner native multi-read",v["multi"])
            assert (e0+e1,reads,secondary)==(131473,60,123009)
        if w==A:
            triple=v["triple"]
            assert triple==(1000000003002698,1,1,1)
            found,labels=direct_site(orbit,active,triple[0],w)
            assert found==triple[1:]
            assert labels==[((6163,1,6096),(25799,1,14997)),((6163,1,4345),(15139,1,2913))]
            print("native triple",triple,labels)
            for control in (v["higher"],(v["cancel"],1,1,0)):
                assert control
                found,labels=direct_site(orbit,active,control[0],w)
                if control[3]>0:
                    assert found==control[1:] and sum(found)>=4
                else:
                    assert found[0]>0 and found[1]>0 and found[2]==0
                print("native overlap control",control[0],found,labels)
    assert len(checked)==13 and checked[WIN]==(121375,131533,123009)
    assert checked[A]==(109728,142627,132725) and checked[B]==(109722,142596,131370)
    assert [(r.prime,r.depth(A)) for r in rows if r.depth(A)]==[(r.prime,r.depth(B)) for r in rows if r.depth(B)]
    assert sorted(checked,key=lambda w:checked[w][2])[:2]==[WIN,B]
    print("verified primary all-width optimum; unmatched comparison among 13 only")


if __name__=="__main__":
    main()
