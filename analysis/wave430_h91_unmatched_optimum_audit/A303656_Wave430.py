#!/usr/bin/env python3
"""Wave 430 | H91 全整数宽度带 unmatched + literal reads 独立复验。

python3 -I -B A303656_Wave430.py [已装配的工作区根目录]
#3141 bffafae837bb4fe4a5339c01d3a1f16ab32454a4
analysis/h91_global_unmatched_dispatch_certificate
沿用 #3136 cfb49c3cc067d25c1b51e8e0dee102171b81d326 的字面端条，
以及 #3131 b7a1d332fe2428778cfe2a72fe3f07d597cee7d7 的冻结根。

端点成本 E+R 与同一步净额 E-2J+R 是两个目标。此处以
E+R >= F-2G（原端点并集下限）给出 E-2J+R >= F-2(Gbar+Jbar)。
每个 J 地址选择一对兼容的未同步父根。非互素对要求 W 与两个
根的差在 gcd 下同余；每对的地址数至多 ceil(n/lcm)。如果该剩余
类为零且 gcd 等于其中一个周期，此行必同步，不可能是 J 见证。
第一阶段中其余非互素对全保留。任意保留前缀内的互素见证由
两向父根乘积计数；落在舍弃尾部的见证由至少一侧的尾行首根
命中计数。后者计的是地址，不要求压住每个尾行父根对的总数。
逐行加入前缀时增长的互素成本等于本行对角项加两倍先前各行
交叉项，扣去移出尾部的双侧容量。每个前缀都合法，取最小。
同期集合由第一层周期决定，公共闸 G 的上界仍读取精确深度。
在整个封闭宽度区间核查完整签名，严守含等号的次高门槛。
13 个最终宽度的精确结果给出全带唯一第一 123009（1999999996826844）
和唯一第二 131370（2000000006444778）。137471 是第一轮幸存者
中第二轮淘汰的最小下界；它不替代第一轮对带内其余宽度的排除。

独立复验通过 Python 整数及有符号 32 位数组重建 290 个相容
余类、以交换前后坐标的 64 位 CRT 重建两阶段筛选，再按
Wave 429 的独立字面计数重算所有 13 个最终宽度。发布方冷复验
所用 NumPy 的 intp 为 64 位；以下同时检查各实际中间值界。
本结论属于冻结面板有限计数目标。无需仓库写入。
"""
from array import array
from collections import Counter
from hashlib import sha1, sha256
from math import gcd,lcm
from pathlib import Path
from re import finditer
from runpy import run_path
from sys import argv

import numpy as np

ROOT = Path(argv[1]).resolve() if len(argv)>1 else Path(__file__).resolve().parent
DRAFT=ROOT/"h91-unmatched-pub"
LEFT,SPAN=1000000003000000,2**20
RIGHT=LEFT+SPAN-1
LOW,HIGH=1999999990000001,2000000010000001
WIN,SECOND=1999999996826844,2000000006444778
GOAL=131370
BLOBS={
    "PROOF.md": "620745f1696ee9eb20c36d6974474864a60ad303",
    "ROOT_REPLAY.txt": "6770bce0303fd9617b2e7b7fa5ff1ff6f8251ede",
    "SHA256SUMS.txt": "a028740f4845d21a94af8fb85e2c8b2f274afc4e",
    "h91_boundary_event_sweep.py": "6ef340e439c972d5a444ac3735c5bc706b697875",
    "h91_compressed_odd_shell_union.py": "050035a8a50b0e43642b89ac410d5481a6dd4872",
    "h91_mixed_synchronization.py": "7dd75eabb90355970e7ede8b046aa595aa77d483",
    "h91_unmatched_global.py": "fb15e5d0071091b482657935872a226efa01f3cf",
    "h91_width_lcm_optimum.py": "0ab35aeea914f05ce6ae570820ed8705258e0d52",
    "h91_width_union_certificate.py": "3066fc6cda253544ef5888813000a4988d47e30f"
}


def checked_run(path,pin):
    assert sha256(path.read_bytes()).hexdigest()==pin
    return run_path(str(path))


def occ(r,m,lo=LEFT,hi=RIGHT):
    return (hi-r)//m-(lo-1-r)//m


def rows_and_weights(orbit):
    ordered=sorted(((p,t,tuple(sorted(roots))) for p,(t,roots) in orbit.roots.items()),
                   key=lambda x:x[1])
    clauses=Counter()
    omitted=0
    weighted={}
    maxperiod=0
    for p,t,A in ordered:
        for q,s,B in ordered:
            g=gcd(t,s)
            m=lcm(t,s)
            maxperiod=max(maxperiod,m)
            cap=-(-SPAN//m)
            if g==1:
                weighted[p,q]=cap*len(A)*len(B)
            else:
                diffcounts=Counter((b-a)%g for a in A for b in B)
                if g in (t,s):
                    omitted+=diffcounts.pop(0,0)
                for r,n in diffcounts.items():
                    clauses[g,r]+=n*cap
    tail={p:sum(occ(a,t) for a in A)+len(A)*(-(-SPAN//t)) for p,t,A in ordered}
    return ordered,clauses,weighted,tail,maxperiod,omitted


def resonance_vector(clauses):
    assert array("i").itemsize==4
    total=sum(clauses.values())
    assert total==189114<2**31
    r=array("i",[0])*(HIGH-LOW+1)
    # Reversed clause order, exact scalar arithmetic and independent storage.
    for (m,a),value in sorted(clauses.items(),reverse=True):
        start=(a-LOW)%m
        for j in range(start,len(r),m):
            r[j]+=value
    assert max(r)==26321
    return r


def prefix_bound(remaining,weighted,tail):
    # Direct minimization over all prefixes. The charged pairs stay in
    # the retained prefix; the tail can be covered by either side's hits.
    value=sum(tail[p] for p in remaining)
    best=value
    for i,p in enumerate(remaining):
        value+=weighted.get((p,p),0)-tail[p]
        value+=2*sum(weighted.get((p,q),0) for q in remaining[:i])
        best=min(best,value)
    assert best>=0
    return best


def stage_one(ordered,helper,rows,weighted,tail,resonance,F):
    periods={m for row in rows for m in row.periods[:-1]}
    states=helper["lattice"](periods,LOW,HIGH)
    assert len(periods)==134 and len(states)==3407
    cache={}
    need={}
    candidates=set()
    fired=0
    peak=max(resonance)
    threshold=-(-(F-GOAL)//2)
    for m in states:
        assert (LOW+(-LOW)%m)<=HIGH and helper["color"](m,periods)==m
        active=tuple((row.prime,d,row.clipped[d]) for row in rows if (d:=row.depth(m)))
        sync=tuple(p for p,_,_ in active)
        if sync not in cache:
            cache[sync]=prefix_bound([p for p,_,_ in ordered if p not in sync],weighted,tail)
        limit=threshold-sum(g for _,_,g in active)-cache[sync]
        need[m]=limit
        if limit>peak:
            continue
        off=(-LOW)%m
        hits={LOW+j for j in range(off,len(resonance),m) if resonance[j]>=limit}
        assert hits<=set(range(LOW+off,HIGH+1,m))
        if hits:
            fired+=1
            candidates|=hits
    assert (len(candidates),fired)==(12975,313)
    # Nonzero resonance classes can hit even an empty complete
    # synchronization signature. Check those widths explicitly.
    empty={w for w in candidates if resonance[w-LOW]>=need[1]
           and helper["color"](w,periods)==1}
    native=set()
    actual=set(empty)
    for w,m in helper["width_colors"](periods,LOW,HIGH):
        native.add(m)
        if resonance[w-LOW]>=need[m]:
            actual.add(w)
    assert actual==candidates and len(empty)==198 and len(native|{1})==3288
    print("stage one",len(states),"fired",fired,"candidate",len(candidates),
          "true signature candidate",len(actual),"empty signature passing",len(empty),"cache groups",len(cache))
    return sorted(candidates),actual


def reversed_crt(ordered,widths,lo=LEFT,hi=RIGHT):
    # All CRT addresses are constructed in incoming coordinates first:
    # y=b mod s, y=a+W mod t; return to x=y-W only after the CRT.
    ww=np.array(widths,dtype=np.int64)
    mod={t:ww%t for _,t,_ in ordered}
    out=np.zeros(len(ww),dtype=np.int64)
    for _,t,A in ordered:
        wt=mod[t]
        for _,s,B in ordered:
            ix=np.nonzero((wt!=0)&(mod[s]!=0))[0]
            if not ix.size:
                continue
            g=gcd(t,s)
            v=t//g
            period=s*v
            inverse=pow(s//g,-1,v) if v>1 else 0
            offset=ww[ix]%period
            wti=wt[ix]
            for a in A:
                q=(wti+a)%t
                for b in B:
                    diff=q-b
                    ok=diff%g==0
                    if not ok.any():
                        continue
                    sel=ix[ok]
                    y=b+s*(((diff[ok]//g)*inverse)%v)
                    x=(y-offset[ok])%period
                    out[sel]+=(hi-x)//period-(lo-1-x)//period
    return out.tolist()


def scalar_crt(ordered,w,lo=LEFT,hi=RIGHT):
    count=0
    reading=[(t,A) for _,t,A in ordered if w%t]
    for t,A in reading:
        for s,B in reading:
            g=gcd(t,s)
            m=s//g
            inv=pow(t//g,-1,m) if m>1 else 0
            for a in A:
                for b in B:
                    d=b-w-a
                    if d%g==0:
                        r=a+t*((d//g*inv)%m)
                        count+=occ(r,t*m,lo,hi)
    return count


def integer_range(ordered,clauses,maxperiod):
    T=max(t for _,t,_ in ordered)
    roots=sum(len(A) for _,_,A in ordered)
    assert (T,roots,maxperiod)==(32033,221,1003241527)
    # Published CRT uses W % s rather than absolute W in its product.
    # |b-a-W%s| <= 2T-2, inverse < T, and a+m*reduced stays below lcm.
    delta_product=(2*T-2)*(T-1)
    pair_total=SPAN*roots**2
    tail_total=2*SPAN*roots
    assert sum(clauses.values())<2**31
    # The published comparison only reaches an int32 array when the
    # Python scalar threshold is nonnegative. Both subtractands are
    # nonnegative, so its largest possible value is the empty offset.
    threshold_hi=(250017-GOAL-1)//2
    assert 0<=threshold_hi==59323<2**31
    assert np.iinfo(np.intp).bits==64 and np.result_type(np.int64,np.intp)==np.int64
    assert max(delta_product,maxperiod,pair_total+tail_total,RIGHT+HIGH,
               LOW+HIGH,HIGH-LOW+1)<np.iinfo(np.int64).max
    print("integer guards numpy",np.__version__,"intp",np.iinfo(np.intp).bits,
          "resonance sum",sum(clauses.values()),"largest int32 threshold",threshold_hi,
          "CRT product bound",delta_product,
          "largest period lcm",maxperiod,"pair+tail bound",pair_total+tail_total)


def main():
    for name,h in BLOBS.items():
        raw=(DRAFT/name).read_bytes()
        assert sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==h,name
    previous=checked_run(ROOT/"A303656_Wave429.py",
              "b0d72317933e865aeea19477db5eb85d8c2f786f96c2763ce191ebce6677359e")
    helper=checked_run(ROOT/"wave427-input"/"independent.py",
              "37bd727af5fd38f0200b536bdd7d3c902ca120c2b26bd6d43aea2a1dce57e079")
    orbit=helper["load_orbit"]()
    rows=helper["row_tables"](orbit)
    ordered,clauses,weighted,tail,maxperiod,omitted=rows_and_weights(orbit)
    assert len(clauses)==290 and omitted==221
    print("CRT compatible clauses",len(clauses),"omitted necessarily synchronized root pairs",omitted)
    integer_range(ordered,clauses,maxperiod)
    res=resonance_vector(clauses)
    left,_=previous["true_vector"](orbit,orbit.roots,LEFT,RIGHT)
    right,defects=previous["true_vector"](orbit,orbit.roots,LEFT+LOW,RIGHT+HIGH,True)
    f0=SPAN-left.count(0)
    rawfloor=sum(len(roots)*(SPAN//t-(-(-SPAN//(p*t))))
                 for p,t,roots in ordered)
    peak,_=previous["peak_defect"](defects,LEFT+LOW,LEFT+HIGH)
    F=f0+rawfloor-peak
    assert (F,f0,rawfloor,peak)==(250017,125240,132388,7611)
    print("independent endpoint floor",F,"components",(f0,rawfloor,peak))
    candidates,actual=stage_one(ordered,helper,rows,weighted,tail,res,F)
    del res

    controls=[1,13,72,103,197,246131,SECOND,LOW,HIGH]
    k=1000000003002698
    observed=reversed_crt(ordered,controls,k-16,k+16)
    for w,v in zip(controls,observed,strict=True):
        rr=[(t,roots) for _,t,roots in ordered if w%t]
        expect=sum(sum(x%t in roots for t,roots in rr)*sum((x+w)%t in roots for t,roots in rr)
                   for x in range(k-16,k+17))
        assert expect==v==scalar_crt(ordered,w,k-16,k+16)
    print("independent direct parent checks",list(zip(controls,observed)))
    counts=reversed_crt(ordered,candidates)
    book=(DRAFT/"ROOT_REPLAY.txt").read_text()
    pattern=(r"literal survivor (\d+) parent pairs (\d+) gate upper (\d+) lower (\d+) "
             r"unmatched, reads \((\d+), (\d+)\) cost (\d+)")
    expected={w:tuple(vals) for w,*vals in (tuple(map(int,m.groups())) for m in finditer(pattern,book))}
    actuals={}
    above=[]
    for w,pairs in zip(candidates,counts,strict=True):
        active=[(r,d) for r in rows if (d:=r.depth(w))]
        G=sum(r.clipped[d] for r,d in active)
        lower=F-2*(G+pairs)
        if lower>GOAL:
            above.append(lower)
            continue
        assert pairs==scalar_crt(ordered,w)
        assert w in actual
        high=SPAN-right.count(0,w-LOW,w-LOW+SPAN)
        v=previous["exact_cost"](orbit,active,w,f0,high)
        reads=v["work"][2]
        cost=v["unmatched"]+reads
        placed={r.prime for r,d in active}
        cp=prefix_bound([p for p,_,_ in ordered if p not in placed],weighted,tail)
        noncp=sum(n for (m,a),n in clauses.items() if w%m==a)
        assert cost>=lower and v["coincident"]<=min(pairs,cp+noncp)
        receipt=(pairs,G,lower,v["unmatched"],reads,cost)
        actuals[w]=receipt
        print("recomputed survivor",w,"pairs/Gbar/lower/unmatched/reads/cost",receipt)
    assert actuals==expected and len(actuals)==13 and min(above)==137471
    rank=sorted((row[-1],w) for w,row in actuals.items())
    assert rank[:2]==[(123009,WIN),(GOAL,SECOND)] and rank[2][0]==132430>GOAL
    print("stage-two rejection floor among stage-one widths",min(above),"exact first and second",rank[:2])
    print("full-band proof for unmatched+reads, distinct from endpoint+reads")


if __name__=="__main__":
    main()
