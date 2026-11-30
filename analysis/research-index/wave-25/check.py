#!/usr/bin/env python3
"""Check Wave 25 source pins, frozen component provenance and the reconstructed #345 ledger."""
import argparse
from ast import literal_eval
from collections import Counter
from pathlib import Path
import json
import subprocess
import sys

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))

import q8_resume as q8
import q4_eleventh_resume as q4
import q8_tenth_resume as p10

PY=["python3","-I","-S","-B"]
COMMANDS={
 "1013":["node","sources/1013/replay.mjs"],
 "1014":PY+["sources/1014/raw_k95_p14.py","sources/1014/k95_14.out"],
 "1015":PY+["sources/1015/replay.py"],
 "1016":["node","sources/1016/replay.mjs"],
 "1017-reader":PY+["sources/1017/read2829.py","sources/1002/read15.py","../../evidence/771"],
 "1017-raw":PY+["sources/1017/verify_read2829.py","sources/1017/read2829.out"],
}


def read(path):
    return (ROOT/path).read_bytes()


def load(path):
    return json.loads(read(path))


def source_pins():
    m=load("source-map.json")
    seen,heads={},{}
    for x in m["sources"]:
        p=x["file"]
        q8.need(p not in seen and q8.blob(read(p))==x["blob"],f"bad or duplicate Git blob: {p}")
        seen[p]=x
        heads.setdefault(x["pr"],set()).add(x["head"])
    anchor=m["baseline"]
    q8.need(seen[anchor["file"]]==anchor and anchor["pr"]==787
            and anchor["head"]=="e0028c8bf9f635f677295666339786a913ad25a1", "wrong baseline")
    q8.need(all(len(x)==1 for x in heads.values())
            and {x["pr"] for x in m["prs"]}=={787,*range(1013,1018)}, "wrong PR coverage")
    for row in m["prs"]:
        q8.need(heads[row["pr"]]=={row["head"]},f"head differs #{row['pr']}")
    for e in m["edges"]:
        q8.need(e["source"] in heads and e["target"] in heads,f"unpinned edge {e}")
    return len(seen)


def light_replay(replay,python_only):
    log=load("receipts/light-runs.json")
    q8.need(log.keys()==COMMANDS.keys(),"missing light receipts")
    nr=0
    for key,args in COMMANDS.items():
        out=read(f"receipts/{key}.stdout")
        row=log[key]
        q8.need(row["argv"]==args and row["exit_code"]==0 and row["wall_seconds"]>0
                and row["stdout_sha256"]==q8.digest(out)
                and row["stderr_sha256"]==q8.digest(b""),f"bad receipt #{key}")
        pub=ROOT/("sources/1017/read2829.out" if key=="1017-reader"
                  else f"sources/{key}/replay-output.txt")
        if pub.is_file():
            q8.need(pub.read_bytes()==out,f"publisher receipt differs #{key}")
        if replay or (python_only and args[0]=="python3"):
            argv=[sys.executable,*args[1:]] if args[0]=="python3" else args
            r=subprocess.run(argv,cwd=ROOT,capture_output=True,timeout=60)
            q8.need(r.returncode==0 and r.stdout==out and not r.stderr,f"replay #{key}")
            nr+=1
    receipt=read("sources/1014/k95_14.out").decode()
    q8.need(f"TOTAL14 11 {231*11**38} 9ed87a88bcb5a1a6e472a962a13247262bf78d035f9248db1614567c6f6740a4 PAIRED 121\n" in receipt
            and "TAIL-ZERO 5324\n" in receipt,"#1014 p14 receipt mismatch")
    return nr


def verify_late_components(rows):
    parents={a:x for q,a,b,x,d,k in rows if q==8}
    q4parents={a:x for q,a,b,x,d,k in rows if q==4}
    outputs=[]
    for wave,dest,key,digest in ((22,"p9-inputs","sha256",p10.P9_DIGEST),
                                 (23,"p10-inputs","p10_sha256",p10.P10_DIGEST),
                                 (24,"q4-inputs","sha256",q4.SIGNED_DIGEST)):
        index=f"{dest}/coverage.json"
        q8.need(read(index)==read(f"sources/787/wave-{wave}-coverage.json"),
                f"Wave {wave} copied manifest differs from fixed #787")
        files=load(index)["files"]
        q8.need([x["alpha"] for x in files]==list(range(11)),f"bad Wave {wave} phase set")
        ledger=[]
        for row in files:
            a=row["alpha"]
            f=ROOT/f"{dest}/alpha-{a:02}.json"
            q8.need(q8.digest(f.read_bytes())==row[key],f"bad frozen Wave {wave} shard {a}")
            x=q8.load_checked(f)
            if wave==22:
                q8.validate_phase(x,a,parents[a])
            elif wave==23:
                p10.validate(x,a,parents)
            else:
                q4.validate(x,a,q4parents)
                outputs.append(x)
            ledger.append((a,x["parent"],x["record"]))
        q8.need(q8.digest(q8.packed(ledger))==digest,f"wrong Wave {wave} digest")
    return outputs


def verify_rebuild(root):
    clean=read("sources/345/parent_ledger.txt")
    regenerated=read("receipts/parent_ledger.txt")
    q8.need(clean==regenerated and q8.blob(clean)==q8.LEDGER_PIN,"wrong regenerated 121 rows")
    rows=[literal_eval(s[7:]) for s in regenerated.decode().splitlines()]
    q8.need([(q,a) for q,a,*_ in rows]==[(q,a) for q in range(11) for a in range(11)]
            and all(b==(q+3*a)%11 for q,a,b,*_ in rows)
            and len({x for q,a,b,x,d,n in rows})==121
            and q8.digest(q8.packed(rows))==q8.CANONICAL,"wrong address/canonical ledger")
    frozen=verify_late_components(rows)
    earlier=load("sources/787/wave-24-q4-addresses.json")
    actual=load("receipts/q4-join.json")
    q8.need([item["alpha"] for item in actual]==list(range(11)),"q4 join coverage")
    for a,item in enumerate(actual):
        x=tuple(item["parent"])
        tags=["4-eight","4-nine","4-ten","4-eleven"]
        q8.need(set(item["stages"])==set(tags),"wrong q4 stages")
        addresses=item["stages"][tags[0]]
        report=earlier[a]
        q8.need(report["alpha"]==a and report["parent_mod_121"]==item["parent"]
                and x==rows[44+a][3] and item["first_failure"]==rows[44+a][4]==11
                and item["last_nonzero"]==rows[44+a][5]==12*11**35 and item["n11"]==0,
                "wrong q4 parent, failure depth or root count")
        q8.need(len({tuple(t) for t in addresses})==len(addresses)==11
                and all(item["stages"][tag]==addresses for tag in tags)
                and sorted([row["t_mod_11"] for row in report["addresses"]])==addresses
                and sorted([list(map(lambda x:x%11,r[1])) for r in frozen[a]["record"]])==addresses,
                f"q4 physical address alignment alpha={a}")
    blob=read("receipts/tail.stdout")
    expected=read("sources/345/replay_summary.txt").splitlines()
    lines=blob.splitlines()
    q8.need(b"".join(l for l in blob.splitlines(keepends=True) if l.startswith(b"parent "))==regenerated,
            "tail differs from regenerated rows")
    for p in (b"fail10 ",b"aggregate ",b"index1 terminal ",b"transfer digest ",b"index1 positive "):
        q8.need([x for x in lines if x.startswith(p)]==[x for x in expected if x.startswith(p)],
                f"original #345 summary differs {p!r}")
    meta=load("receipts/coverage.json")
    q8.need(meta["first_failure_distribution"]=={str(d):n for d,n in Counter(r[4] for r in rows).items()}
            and meta["rows"]==121 and meta["q4_qualified_addresses"]==121
            and meta["canonical_digest"]==q8.CANONICAL and meta["index1_original_assertions_passed"]
            and meta["final_ledger_sha256"]==q8.digest(regenerated)
            and not read("receipts/rebuild.stderr"),"wrong reconstructed coverage")
    if root is not None:
        paths,_=q8.pins(root.resolve())
        q8.need(len(paths)==18 and paths["plane_certificate.py"].read_bytes()==read("sources/345/plane_certificate.py"),
                "live input stack differs")
    return meta


def main():
    p=argparse.ArgumentParser(description=__doc__)
    g=p.add_mutually_exclusive_group()
    g.add_argument("--replay-python",action="store_true")
    g.add_argument("--replay-light",action="store_true")
    p.add_argument("--input-root",type=Path)
    args=p.parse_args()
    n=source_pins()
    r=light_replay(args.replay_light,args.replay_python)
    meta=verify_rebuild(args.input_root)
    q8.need(b"2 224885250841757 227577731963248 [23, 131]" in read("sources/367/root.log"),"inherited #367")
    print(f"{n} Git blobs and six receipts verified; {r} light controls replayed.")
    print("q4: 11 actual parents, 121 qualified addresses, four layer sets identical.")
    print(f"#345 full 121-row ledger byte-identical; canonical {meta['canonical_digest']}.")


if __name__=="__main__":
    main()
