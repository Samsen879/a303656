#!/usr/bin/env python3
"""
One shared owner-31 proof for the three shallow D13 keys in the pinned atlas.

Run from the directory containing the atlas replay and its receipt:
  python3 -I -B d13-j1-owner31-shared-62017.py INPUTS PR3158 PR3285_PROOF PR3038_REPLAY RECEIPT_279089 RECEIPT_148417

INPUTS and the four source/receiver inputs are exactly as in the pinned atlas.
The two prior unit receipts are authenticated by the atlas replay. This only
evaluates the one new interval, twice by independent arithmetic traversals.
The atlas update is metadata-only and is applied only after a unit gcd.
"""
import json
import sys
from hashlib import sha256
from math import gcd, prod
from pathlib import Path

ATLAS_CODE="bb971db70890a74aa97538b81485855b047ec0e191d0dd78851f97c41a47135d"
ATLAS_RECEIPT="5e189dc38853bc299f562b6e804bddefd78a7acd8afad1e23ecc7e8b60474e99"
STOCKS_SHA="4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa"
STOCK31_SHA="380397cb0f38077d82629e5a4682119f398a4444f67d867fa671cebc8e84029c"
KEYS=((1649,17),(55969,1),(74593,17))
R,D=62017,279072
FIRST,LAST,N=1177869763969,1369261248577,685815
BLOCK=509
MID=(N//BLOCK//2)*BLOCK
MID_END=MID+BLOCK
LANES=7

def need(ok,why):
    if not ok:
        raise ValueError(why)

def canon(x):
    return (json.dumps(x,sort_keys=True,separators=(",",":"))+"\n").encode()

def sha(x):
    return sha256(x).hexdigest()

def hexsha(x):
    return sha(format(x,"x").encode())

def pin(path,h):
    b=path.read_bytes()
    need(sha(b)==h,f"wrong pinned bytes for {path}")
    return b

def addr(i):
    return FIRST+D*i

def count(xs):
    return sum((b-a)//D+1 for a,b in xs)

def size(x):
    return sum(count(v) for v in x.values())

def overlap(X,Y):
    return [(max(a,c),min(b,d)) for a,b in X for c,d in Y
            if a%D==c%D and max(a,c)<=min(b,d)]

def subtract(xs,cut):
    out=[]
    lo,hi=cut
    for a,b in xs:
        need(a%D==b%D==R and a<=b,"wrong residue in subtraction")
        if b<lo or a>hi:
            out.append([a,b])
        else:
            if a<lo:
                out.append([a,lo-D])
            if b>hi:
                out.append([hi+D,b])
    return out

def contiguous(M):
    blocks=[]
    rest=1
    last_short=None
    dropped_middle=1
    for a in range(0,N,BLOCK):
        b=min(a+BLOCK,N)
        if b==N:
            penult=prod(range(addr(a),addr(N-1),D))%M
            p=penult*addr(N-1)%M
            last_short=rest*penult%M
        else:
            p=prod(range(addr(a),addr(b),D))%M
        blocks.append([a,b,hexsha(p)])
        rest=rest*p%M
        if a!=MID:
            dropped_middle=dropped_middle*p%M
    need(blocks[0][0]==0 and blocks[-1][1]==N
         and sum(b-a for a,b,_ in blocks)==N
         and all(x[1]==y[0] for x,y in zip(blocks,blocks[1:]))
         and [b for a,b,_ in blocks if a==MID]==[MID_END],
         "contiguous tiles have a coverage error")
    return (rest,last_short,dropped_middle),blocks

def reverse_lane(M,r):
    hi=N-1-(N-1-r)%LANES
    sums=[0,0,0]
    partial=[1,1,1]
    for top in range(hi,r-1,-31*LANES):
        groups=[[],[],[]]
        stop=max(top-31*LANES,r-1)
        for i in range(top,stop,-LANES):
            where=2 if i==N-1 else 1 if MID<=i<MID_END else 0
            groups[where].append(addr(i))
        for j,g in enumerate(groups):
            partial[j]=partial[j]*prod(g)%M
            sums[j]+=len(g)
    k=range(r,hi+1,LANES)
    in_mid=len(range(MID+(r-MID)%LANES,MID_END,LANES))
    final=int((N-1)%LANES==r)
    need(hi<N<=hi+LANES and sums==[len(k)-in_mid-final,in_mid,final],
         "reverse lane coverage or omission classification differs")
    base,middle,tail=partial
    values=(base*middle*tail%M,base*middle%M,base*tail%M)
    return values,dict(residue=r,first=r,last=hi,counts=sums,
                       full=hexsha(values[0]),omit_last=hexsha(values[1]),
                       omit_middle=hexsha(values[2]))

def verify_stock(inputs):
    h=dict(json.loads(pin(inputs/"stocks.json",STOCKS_SHA)))[31]
    M=int(h,16)
    m,rem=divmod((3**2584+1)*(3**8+1),(3**152+1)*(3**136+1)*149873)
    need(rem==0 and M==m and M.bit_length()==3635 and sha(h.encode())==STOCK31_SHA
         and pow(3,5168,M)==1 and all(gcd(pow(3,5168//p,M)-1,M)==1 for p in (2,17,19)),
         "wrong literal owner31 stock or order")
    return M

def patch_atlas(code,args):
    # The old and new residue-62017 intervals are adjacent and share the stock.
    # This raises the floor for either occurrence of owner 31 in those keys.
    marker="    by_key={}\n"
    scan="    for key in live:\n"
    end="    tables=[]\n"
    need(code.count(marker)==code.count(scan)==code.count(end)==1,"unexpected atlas shape")
    code=code.replace(marker,
        f"    carried[{R}]=(carried[{R}][0],{LAST})\n"+marker)
    code=code.replace(scan,f"    for key in {KEYS!r}:\n")
    code=code.split(end)[0]+"    return by_key\n"
    g={"__name__":"shared_projection","__file__":"pinned-atlas"}
    exec(compile(code,"pinned-atlas","exec"),g)
    return g["run"](*args)

def main(args,root):
    atlas=json.loads(pin(root/"d13-j1-owner31-projection-atlas-receipt.json",ATLAS_RECEIPT))
    atlas_code=pin(root/"d13-j1-owner31-projection-atlas.py",ATLAS_CODE).decode()
    joint=atlas["triple_control"]
    old_first,old_last=joint["prior_unit"]
    need(tuple(map(tuple,joint["keys"]))==KEYS and joint["residue"]==R
         and joint["fresh"]==[[FIRST,LAST]] and joint["terms"]==N
         and FIRST%D==LAST%D==old_first%D==old_last%D==R
         and FIRST==old_last+D and addr(N-1)==LAST,
         "wrong signed key cohort or nonadjacent prefix")
    prior={tuple(k):v for k,v in atlas["by_key"]}
    sets=[prior[k]["after"][str(R)] for k in KEYS]
    need(overlap(overlap(sets[0],sets[1]),sets[2])==[(FIRST,LAST)] and
         all(overlap(v,[(FIRST,LAST)])==[(FIRST,LAST)] for v in sets),
         "shared interval is not covered by all three signed projections")

    M=verify_stock(args[0])
    values,tiles=contiguous(M)
    reverse=[reverse_lane(M,j) for j in range(LANES)]
    expected=tuple(prod(v[i] for v,_ in reverse)%M for i in range(3))
    need(expected==values and sum(sum(v["counts"]) for _,v in reverse)==N and
         sum(v["counts"][1] for _,v in reverse)==MID_END-MID
         and sum(v["counts"][2] for _,v in reverse)==1,
         "independently retiled product or coverage differs")
    full,without_last,without_mid=values
    need(full!=without_last and full!=without_mid and without_last*LAST%M==full,
         "omitted folds fail their controls")
    d=gcd(full,M)
    receipt=dict(key_cohort=KEYS,j=1,receiver=atlas["receiver"],owner=31,
        stock_sha256=STOCK31_SHA,atlas_sha256=ATLAS_RECEIPT,
        interval=[FIRST,LAST],stride=D,residue=R,terms=N,
        product_hex=format(full,"x"),product_sha256=hexsha(full),gcd=d,
        unit=d==1,blocks=len(tiles),blocks_sha256=sha(canon(tiles)),
        lane_receipts=[v for _,v in reverse],
        omission=[
            dict(gap=[N-1,N],actual=[LAST,LAST],terms=N-1,
                 product_sha256=hexsha(without_last),partial_gcd=gcd(without_last,M),
                 whole_gcd=None),
            dict(gap=[MID,MID_END],actual=[addr(MID),addr(MID_END-1)],
                 terms=N-(MID_END-MID),product_sha256=hexsha(without_mid),
                 partial_gcd=gcd(without_mid,M),whole_gcd=None)
        ])
    if d!=1:
        receipt.update(applied=[],closed_keys=[],reason="nonunit requires native factor investigation")
        return receipt

    reproject=patch_atlas(atlas_code,args)
    updates=[]
    for k in KEYS:
        original=prior[k]["after"]
        direct={c:list(xs) for c,xs in original.items()}
        direct[str(R)]=subtract(original[str(R)],(FIRST,LAST))
        direct={c:xs for c,xs in direct.items() if xs}
        rr=reproject[k]
        final={str(c):[list(t) for t in xs] for c,xs in rr["after"].items()}
        need(size(original)-size(direct)==N and
             all(overlap(xs,direct.get(c,[]))==[tuple(x) for x in xs] for c,xs in final.items())
             and rr["non31"]==prior[k]["non31"] and rr["rows"]==prior[k]["rows"],
             "subset update loses signed inventory or expands a projection")
        companion=size(direct)-size(final)
        closed=not final and rr["non31"]==0
        updates.append(dict(key=k,direct_removed=N,companion_floor_removed=companion,
            terms_before=size(original),terms_after=size(final),
            residue62017_before=original[str(R)],residue62017_remaining=final.get(str(R),[]),
            all_remaining=final,non31_arms=rr["non31"],
            owner31_arms=rr["rows"],feasible_rectangles_after=rr["after_rects"],closed=closed))
    receipt.update(applied=updates,closed_keys=[v["key"] for v in updates if v["closed"]],
                   removed_key_incidences=sum(v["terms_before"]-v["terms_after"] for v in updates),
                   signed_keys_open=atlas["live_keys"]-sum(v["closed"] for v in updates))
    return receipt

if __name__=="__main__":
    need(len(sys.argv)==7,"see usage in verifier docstring")
    root=Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
    print(canon(main(tuple(map(Path,sys.argv[1:])),root)).decode(),end="")
