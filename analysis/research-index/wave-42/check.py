"""Offline Wave 42 fingerprint join, independent p14 replay readback and raw checks."""
import ast
import base64
from collections import Counter
from hashlib import sha1, sha256
import json
from pathlib import Path
import re
import runpy
import zlib

ROOT = Path(__file__).resolve().parent
P = 11
KEY = (5,2,4,9,5)
CENTER = (500,266,48,9,5)
ALPHA = (1,47,9,0)
P13 = "09c72d56f59bf8cad475c495960bf1082383effd80a2c694d503c0f6705830aa"
P13_LIVE = "2fd5d1717bd9d31a76f8b1762d8129729030ba6c4d09d0443b44c92d07d92919"
P14 = "8c28e811900bbd61ef18de9657843e4bacf05a5921d5862af65aa831291fa1a1"
PREVIOUS = "f6e10d3273f85045206e31ce1f9d06315fe1360782f6d978c93ccfcc6b50db25"
NEW = "9e70e39f517170c603b1812529dbf0b2790d497e668485b0cf81b95afa3834fa"
SCALARS = "d7c4b7b3e31c70448a7670c86f833841caba061f70df86eab6f51a689d101287"
FULL = "f60964f13588558edd01130674780ea7e81f737e9f07c5ef14fe6f5c5b0c02dd"
OLD_RAW = "fe79cd53661a7eee1376f95d6b16d48d42d6d8f1bf4696faac39dcaef8c70bc5"
AMBIENT = "700881be52b67a2e2eff81af76ac128e1d464aa11229db7f98d63057501a4125"


def data(path):
    return (ROOT/path).read_text()


def doc(path):
    return json.loads(data(path))


def hex256(path):
    return sha256((ROOT/path).read_bytes()).hexdigest()


def digest(obj):
    return sha256((json.dumps(obj,separators=(",",":"))+"\n").encode()).hexdigest()


def one(text, prefix):
    [line] = [s[len(prefix):] for s in text.splitlines() if s.startswith(prefix)]
    return line


def packed(text, prefix):
    return json.loads(zlib.decompress(base64.b64decode(one(text,prefix))))


def canonical(obj):
    if isinstance(obj, (tuple, list)):
        return tuple(map(canonical,obj))
    return obj


def source_integrity():
    for row in doc("source-map.json"):
        blob = (ROOT/row["file"]).read_bytes()
        prefix = b"blob "+str(len(blob)).encode()+b"\0"
        assert sha1(prefix+blob).hexdigest()==row["blob"],row
    path = ROOT/"manifest.json"
    if path.exists():
        for f, pin in doc(path.name).items():
            assert hex256(f)==pin,f
    for name in ("1134","972-key5","ambient","1106-key5"):
        row = doc(f"receipts/{name}-run.json")
        assert row["exit_code"]==0 and hex256(row["output"])==row["sha256"]
    frozen_run=doc("receipts/1134-run.json")
    if "components" in frozen_run:
        prefix,suffix=[(ROOT/f).read_bytes() for f in frozen_run["components"]]
        assert prefix+suffix==(ROOT/frozen_run["output"]).read_bytes()
        original_resume=[doc(p) for p in frozen_run["stage_receipts"]]
        assert [r["exit_code"] for r in original_resume]==[124,0]
        for r in original_resume:
            assert hex256(r["output"])==r["sha256"]
        assert (ROOT/original_resume[0]["output"]).read_bytes().startswith(prefix)
        assert (ROOT/original_resume[1]["output"]).read_bytes()==suffix
        pre={ast.literal_eval(l[5:].decode())[2] for l in prefix.splitlines() if l.startswith(b"FAST ")}
        post={ast.literal_eval(l[5:].decode())[2] for l in suffix.splitlines() if l.startswith(b"FAST ")}
        assert len(pre)==frozen_run["complete_fast_prefix"] and len(post)==frozen_run["complete_fast_resumed"]
        assert not pre&post and len(pre|post)==189
    prs = doc("pr-metadata.json")
    heads = {x["number"]:x["head_sha"] for x in prs["prs"]}
    for edge in prs["git_compares"]:
        assert edge["base"]==heads[edge["older"]] and edge["head"]==heads[edge["newer"]]
        assert edge["status"]=="diverged"


def old_partition():
    run = data("receipts/972-key5.stdout")
    assert one(run,"LEDGER ")==f"1221 {P13}"
    assert one(run,"TOTAL (5, 2, 4, 9, 5) ")==one(data("inputs/remaining20_5.out"),"TOTAL (5, 2, 4, 9, 5) ")
    rows = list(map(canonical,packed(run,"IDENTITY64 5 ")))
    assert len(rows)==211 and digest(rows)==P13_LIVE
    universe = {r[2]:r for r in rows}
    assert len(universe)==211 and all(r[0][0]==CENTER for r in rows)
    prior = {}
    for line in data("inputs/1118-receipts.txt").splitlines():
        if not line.startswith(("CHART (33, 9) ","CHART (40, 25) ")):
            continue
        group,q0,h,bins,n,roots,_=re.fullmatch(
            r"CHART (\([^()]+\)) (\([^()]+\)) (\w+) (\([^()]+\)) (\d+) (\d+) (\w+)",
            line).groups()
        a,u,_,_,_,_=universe[h]
        kind=ast.literal_eval(group)
        assert kind==(a[2][0],a[-1][0]) and ast.literal_eval(q0)==u
        expected = (231,21*P**37) if kind==(33,9) else (0,0)
        assert (int(n),int(roots))==expected and h not in prior
        prior[h]=(kind,*expected)
    assert len(prior)==22 and digest(sorted(prior))==PREVIOUS
    assert Counter(x[0] for x in prior.values())=={(33,9):11,(40,25):11}
    assert digest(sorted(universe.keys()-prior.keys()))==NEW
    return universe,prior


def recount(universe,prior):
    log=data("receipts/1134.stdout")
    assert hex256("receipts/1134.stdout")==FULL
    scans=sorted(ast.literal_eval(line[5:]) for line in log.splitlines() if line.startswith("FAST "))
    assert len(scans)==189 and digest(scans)==SCALARS
    new={r[2]:r for r in scans}
    assert len(new)==189 and digest(sorted(new))==NEW
    assert not (new.keys() & prior.keys()) and new.keys() | prior.keys()==universe.keys()
    p14_log=data("receipts/1106-key5.stdout")
    assert one(p14_log,"TOTAL 5 ").split()[:2]==[str(31*P**36),P14]
    p14=list(map(canonical,packed(p14_log,"LEDGER64 ")))
    keep={h:canonical(qs) for h,qs in packed(p14_log,"BLOCKS64 ").items()}
    assert len(p14)==211 and digest(p14)==P14 and set(keep)==set(universe)
    counts=Counter()
    for a,u,h,s,n,d in p14:
        assert (a,u,h,s)==(*universe[h][:3],universe[h][3][-1])
        qs=keep[h]
        assert len(set(qs))==len(qs) and n==len(qs)*P**11
        if h in prior:
            assert len(qs)==(121 if prior[h][0]==(33,9) else 11)
    for a,u,h,s,n,w,bins,terms,idx in scans:
        [(d,n0)]=bins
        assert (a,u,h,s)==(*universe[h][:3],universe[h][3][-1])
        assert d in (2,6,7,8,10) and terms>1 and w==P**11
        assert n==n0==len(keep[h])
        # #1106 supplies the actual surviving p14 residue-block representatives.
        # Hash them with the scalar printed by #1134 and compare to its full chart receipt.
        assert digest(sorted((q,d) for q in keep[h]))==idx
        counts[d,s]+=1
    assert counts=={(8,121):44,(6,121):33,(7,121):33,(10,121):33,(2,121):11,
                    (6,11):11,(10,11):11,(2,11):11,(7,1331):1,(2,1331):1}
    covered=sum(len(keep[h]) for h in new)
    assert covered==2299 and sum(map(len,keep.values()))==3751
    assert sum(x[-2] for x in prior.values())==2541
    assert sum(x[-1] for x in prior.values())==21*P**38
    assert log.splitlines()[-2:]==[f"NEW 189 {19*P**36} 0",f"FULL_K5_5 211 {31*P**36} {21*P**38}"]
    print("charts old/prior/new; exact p14 block identities",len(universe),len(prior),len(new),covered)
    print("FULL_K5_5",211,31*P**36,21*P**38)
    return new,keep


def raw_checks(prior,new,keep):
    cross=runpy.run_path(str(ROOT/"inputs/raw-stack/cross.py"))
    raw,F,closure,env=cross["chart"](14)
    anchor=cross["head"](ALPHA,closure,env,14)
    def physical(x):
        assert x[0]==1 and cross["key_from_physical"](x,anchor,closure["fc"])==KEY
    def probe(v,digits,pin):
        x,n=cross["probe"](raw,F,ALPHA,v,15,(0,1),digits,pin)
        physical(x)
        return n

    seen=set()
    neg=0
    for line in data("receipts/1134.stdout").splitlines():
        if not line.startswith("NATIVE "):
            continue
        h,meta,q,v,digits,pin=re.fullmatch(
            r"NATIVE (\w+) (.+) (\([^()]+\)) (\([^()]+\)) (\[.*\]) (\w+)",
            line).groups()
        a,u=ast.literal_eval(meta)
        q,v=ast.literal_eval(q),ast.literal_eval(v)
        digits=tuple(ast.literal_eval(digits))
        c=new[h][6][0][0]
        assert q in keep[h] and (a,u)==new[h][:2] and (29,c) in digits
        rr=probe(v,digits,pin)
        assert rr["ranks"]==(27,28) and 29 in rr["zero_gradient_rows"]
        seen.add((c,new[h][3]))
        neg+=1
    assert neg==len(seen)==10
    assert hex256("inputs/1118-key5.stdout")==OLD_RAW
    positives=set()
    raw_positive_digests=set()
    for line in data("inputs/1118-key5.stdout").splitlines():
        if not line.startswith("NATIVE "):
            continue
        m=re.fullmatch(r"NATIVE (\w+) (.+) True (\([^()]+\)) \(27, 27\) \[\] (\w+)",line)
        if not m:
            continue
        h,meta,v,pin=m.groups()
        a,u=ast.literal_eval(meta)
        if (a[2][0],a[-1][0])!=(33,9):
            continue
        assert h in prior and h not in positives
        positives.add(h)
        raw_positive_digests.add(pin)
        rr=probe(ast.literal_eval(v),(),pin)
        assert rr["ranks"]==(27,27)
    assert positives=={h for h,m in prior.items() if m[0]==(33,9)}
    assert "6d982c33b1958f772b75cf807dc4745d69a4794d19576d83f608dd06fdb2b8f4" in raw_positive_digests

    ambient=data("receipts/ambient.stdout")
    a,u,terms,c,v,pin=ast.literal_eval(one(ambient,"AMBIENT "))
    t1,t2,rho,qs=ast.literal_eval(one(ambient,"TANGENT "))
    assert (a,u)==new[AMBIENT][:2] and terms==8 and c==5
    assert all((y-rho*x)%P==0 for x,y in zip(t1,t2))
    assert set(q for q,d in qs)==set(keep[AMBIENT]) and {d for q,d in qs}=={8}
    tail,x=raw(ALPHA,v,15)
    original=cross["original"](x,P**15,(0,1))
    assert original==F(x,P**15) and original[29]==5*P**14 and cross["digest"](x)==pin
    assert [(i,t%P**14) for i,t in enumerate(original) if t%P**14]==[
        (15,335811836309147),(28,310704409295379)]
    physical(x)
    print("raw row29 veto controls",neg,"exceptional original positives",len(positives))
    print("ambient graph 8 terms, origin digit 5; 11 actual p14 block digits 8")


def proposal():
    p=doc("proposals/wave-40-math-lines.json")
    fixed=data("proposals/wave-40-README.md")
    assert hex256("proposals/wave-40-README.md")==p["proposed_sha256"]
    assert fixed.count(r"\(")==fixed.count(r"\)")==90
    assert not any(ord(x)<32 and x!="\n" for x in fixed)
    for i,line in p["lines"].items():
        assert fixed.splitlines()[int(i)-1]==line
    print("Wave 40 Markdown proposal verified",len(p["lines"]),"changed lines")


if __name__=="__main__":
    source_integrity()
    universe,prior=old_partition()
    new,keep=recount(universe,prior)
    raw_checks(prior,new,keep)
    proposal()
