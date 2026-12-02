#!/usr/bin/env python3
"""Independent read-only verification of original D13 j=10 (1,17) closure."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps, loads
from math import gcd, prod
from pathlib import Path
from runpy import run_path
from zipfile import ZipFile

STREAM=run_path(str(Path(__file__).with_name("stream15704.py")))
CLIPS,START=16001,15704
WIDTH,NATIVE=549755813888,8796306673154234
U0,DU,F=136908315864042726590460840497,334731302496,44207255603145529268429377537
FIRST_E=6052340913597920778347139358395047149397369649583551715889
LAST_E=6182504721181719859612508715470539247832421346645552661905
BLOCK_PIN="380397cb0f38077d82629e5a4682119f398a4444f67d867fa671cebc8e84029c"
COUNT=2797906084
BEFORE=dict(nonempty_excluded=68,empty=5,open=1)


def encoded(q):
    return (dumps(q,sort_keys=True,separators=(",",":"))+"\n").encode()


def geometry(i):
    index=[i*WIDTH,min((i+1)*WIDTH,NATIVE)-1]
    u=[U0+DU*j for j in index]
    e=[F*x for x in u]
    return dict(clip=i,index=index,u=u,e=e,positions=index[1]-index[0]+1)


def missing(ids):
    covered=set(ids)
    bounds=[]
    for i in range(CLIPS):
        if i not in covered:
            if bounds and bounds[-1][1]==i:
                bounds[-1][1]+=1
            else:
                bounds.append([i,i+1])
    return bounds


def verify(args):
    normal_raw=args.normal.read_bytes()
    omitted_raw=args.omission.read_bytes()
    result,control=loads(normal_raw),loads(omitted_raw)
    omit=control["omitted_control_clip"]
    root=args.spools
    blocks=dict(loads((root/"stocks.json").read_bytes()))
    assert sha256(blocks[31].encode()).hexdigest()==BLOCK_PIN
    modulus=int(blocks[31],16)
    route=loads((root/"signed_route.json").read_bytes())
    assert route["stock31_sha256"]==BLOCK_PIN and modulus.bit_length()==3635
    seen=[]
    terminal=0
    packets=[]
    endpoint={}
    prefix_digests=sha256()
    disjoint_digests=sha256()

    def accept(raw,plan_pin,i):
        nonlocal terminal
        seal=loads(raw)
        q=seal["receipt"]
        digest=sha256(raw).hexdigest()
        assert seal["sha256"]==sha256(encoded(q)).hexdigest()
        assert q["plan_sha256"]==plan_pin and q["key"]==[1,17] and i==len(seen)
        p=geometry(i)
        assert all(q[k]==p[k] for k in ("index","u","e","clip"))
        assert q["cover"]==[31] and q["modulus_bits"]==3635
        assert len(q["stream_hashes"])==2 and len(set(q["stream_hashes"]))==1
        [(tag,t,value)]=q["atoms"]
        assert (tag,t,q["terminal_bytes"])==(32,q["terminal"],9*t) and t>0
        r=int(value,16)
        assert 0<=r<modulus and value==format(r,"x") and q["product"]==value
        packets.append((i,r,t))
        seen.append(i)
        terminal+=t
        (prefix_digests if i<START else disjoint_digests).update(bytes.fromhex(digest))
        if i in (0,15703,START,15999,16000,omit,result["verified_clips"]-1):
            endpoint[i]=p|dict(terminal=t,atoms=q["atoms"],stream_hashes=q["stream_hashes"],
                                 packed_reference=q["packed_reference"],receipt_sha256=digest)

    for label,slices in STREAM["SLICES"].items():
        path=getattr(args,label)
        archive_pin,cert_pin=STREAM["PINS"][label]
        assert STREAM["file_sha"](path)==archive_pin
        with ZipFile(path) as z:
            assert sha256(z.read("range_certificate.json")).hexdigest()==cert_pin
            hashes={}
            for line in z.read("SHA256SUMS").decode().splitlines():
                pin,name=line.split("  ",1)
                assert name not in hashes
                hashes[name]=pin
            for folder,lo,hi in slices:
                pin=sha256(z.read(f"{folder}/plan.json")).hexdigest()
                for i in range(lo,hi):
                    name=f"{folder}/clips/whole-1-17-{i:05d}.json"
                    raw=z.read(name)
                    assert sha256(raw).hexdigest()==hashes[name]
                    accept(raw,pin,i)
    assert len(seen)==START and terminal==2746077588
    assert prefix_digests.hexdigest()==result["archive_authentication"]["ordered_receipts_sha256"]
    plan_raw=(root/"plan.json").read_bytes()
    plan=loads(plan_raw)
    plan_pin=sha256(plan_raw).hexdigest()
    assert plan["clip_ranges"]==[[START,CLIPS]] and plan["packed_reference_clips"]==[START,16000]
    row=plan["whole_windows"][0]
    assert row["native"]==[U0,DU,NATIVE] and row["clip_width"]==WIDTH and row["clips"]==CLIPS
    paths=sorted((root/"clips").glob("whole-*.json"))
    assert [p.name for p in paths]==[f"whole-1-17-{i:05d}.json" for i in range(START,START+len(paths))]
    for i,path in enumerate(paths,START):
        accept(path.read_bytes(),plan_pin,i)
    assert disjoint_digests.hexdigest()==result["stage"]["receipts_sha256"]
    assert endpoint[0]["e"][0]==FIRST_E and plan["left_seam"]==geometry(START-1)
    assert endpoint[START-1]["e"][1]+F*DU==endpoint[START]["e"][0]
    assert endpoint[START-1]["index"][1]+1==endpoint[START]["index"][0]
    assert result["original_endpoints"]==[geometry(0),geometry(16000)]
    assert endpoint[START]["packed_reference"] is not None
    complete=len(seen)==CLIPS
    assert omit==(16000 if complete else START)
    if complete:
        assert seen==list(range(CLIPS)) and terminal==row["terminal"]==COUNT
        last=endpoint[16000]
        assert last["positions"]==213650946234 and last["index"]==[16000*WIDTH,NATIVE-1]
        assert last["e"][1]==LAST_E and last["e"][0]==endpoint[15999]["e"][1]+F*DU
        assert last["index"][0]==endpoint[15999]["index"][1]+1
        for i in (START,16000):
            pt=endpoint[i]
            assert pt["packed_reference"]["terminal"]==pt["terminal"]
            assert pt["stream_hashes"]==[pt["packed_reference"]["stream_sha256"]]*2
            assert pt["packed_reference"]["atom_sha256"]==sha256(encoded(pt["atoms"])).hexdigest()
        assert result["stage"]["native_endpoint_receipts"]==[endpoint[START],last]
        assert result["stage"]["end_control"]["receipt_sha256"]==last["receipt_sha256"]

    def residue(values):
        groups=[prod(values[i:i+64])%modulus for i in range(0,len(values),64)]
        return prod(groups)%modulus

    for out,drop in ((result,None),(control,omit)):
        items=[(i,r,t) for i,r,t in packets if i!=drop]
        r=residue([v for _,v,_ in items])
        t=sum(t for _,_,t in items)
        g=gcd(r,modulus)
        candidates=[i for i,_,_ in items]
        holes=missing(candidates)
        assert out["whole_missing_ranges"]==holes and out["verified_clips"]==len(items)
        assert out["verified_terminal"]==t and out["covered_product"]==format(r,"x")
        assert out["per_mask_products"]==[[32,t,format(r,"x")]]
        assert out["covered_product_gcd"]==format(g,"x")
        assert (out["whole_gcd"],out["whole_excluded"],out["omitted_control_clip"])==(
            None if holes else format(g,"x"),not holes and g==1,drop)
    assert control["whole_gcd"] is None and control["j10_ledger"]==BEFORE
    if complete:
        assert control["whole_missing_ranges"]==[[16000,16001]]
        assert result["verified_terminal"]-control["verified_terminal"]==endpoint[16000]["terminal"]

    excluded=result["whole_excluded"]
    after=dict(nonempty_excluded=69,empty=5,open=0) if excluded else BEFORE
    assert result["j10_ledger"]==after
    return dict(phase=10,key=[1,17],whole_clips=CLIPS,verified_clips=len(seen),before=BEFORE,after=after,
                open_keys=[] if excluded else [[1,17]],phase_closed=excluded,whole_gcd=result["whole_gcd"],
                certificate_sha256=sha256(normal_raw).hexdigest(),omission_sha256=sha256(omitted_raw).hexdigest(),
                block31_sha256=BLOCK_PIN)



if __name__=="__main__":
    assert __debug__
    parser=ArgumentParser(description=__doc__)
    for arg in (*STREAM["SLICES"],"normal","omission","spools"):
        parser.add_argument("--"+arg,required=True,type=Path)
    print(encoded(verify(parser.parse_args())).decode(),end="")
