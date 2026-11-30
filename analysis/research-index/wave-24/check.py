#!/usr/bin/env python3
"""Verify Wave 24 Git pins, actual signed q4 coverage and light receipts."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import q8_resume as q8
import q4_eleventh_resume as q4


P = 11
PY = ["python3","-I","-S","-B"]
COMMANDS = {str(n):PY+[f"sources/{n}/replay.py"] for n in (1005,1006,1009,1010,1011,1012)}
COMMANDS.update({
 "1007":["node","sources/1007/replay.mjs"],
 "1008-reader":PY+["sources/1008/read1415.py","sources/1002/read15.py","../../evidence/771"],
 "1008-raw":PY+["sources/1008/verify_read1415.py","sources/1008/read1415.out"],
})


def read(f):
    return (ROOT/f).read_bytes()


def load(f):
    return json.loads(read(f))


def verify_pins():
    m=load("source-map.json")
    seen,heads={},{}
    for x in m["sources"]:
        f=x["file"]
        q8.need(f not in seen and q8.blob(read(f))==x["blob"],f"bad or duplicate blob {f}")
        seen[f]=x
        heads.setdefault(x["pr"],set()).add(x["head"])
    base=m["baseline"]
    q8.need(seen[base["file"]]==base and base["pr"]==787
            and base["head"]=="4e52fca3549bb8a7e5e912a21500de8b6286c512", "wrong #787 anchor")
    q8.need(all(len(h)==1 for h in heads.values())
            and {r["pr"] for r in m["prs"]}=={787,*range(1005,1013)}, "wrong PR coverage")
    for x in m["prs"]:
        q8.need(heads[x["pr"]]=={x["head"]},f"wrong head #{x['pr']}")
    for e in m["edges"]:
        q8.need(e["source"] in heads and e["target"] in heads,f"unpinned edge {e}")
    return len(seen)


def verify_receipts(replay,python_only):
    m=load("receipts/light-runs.json")
    q8.need(m.keys()==COMMANDS.keys(),"light receipt coverage")
    count=0
    for key,argv in COMMANDS.items():
        r=m[key]
        out=read(f"receipts/{key}.stdout")
        q8.need(r["argv"]==argv and r["exit_code"]==0 and r["wall_seconds"]>0
                and r["stdout_sha256"]==q8.digest(out) and r["stderr_sha256"]==q8.digest(b""),
                f"wrong light receipt #{key}")
        pub=ROOT/("sources/1008/read1415.out" if key=="1008-reader"
                  else f"sources/{key}/replay-output.txt")
        if pub.is_file():
            q8.need(pub.read_bytes()==out,f"publisher receipt differs #{key}")
        if replay or (python_only and argv[0]=="python3"):
            args=[sys.executable,*argv[1:]] if argv[0]=="python3" else argv
            proc=subprocess.run(args,cwd=ROOT,capture_output=True,timeout=60)
            q8.need(proc.returncode==0 and not proc.stderr and proc.stdout==out,f"replay #{key}")
            count+=1
    return count


def phase(a,parents,old_row,old_controls):
    dest=ROOT/f"q4-checkpoints/alpha-{a:02}.json"
    payload=q8.load_checked(dest)
    q4.validate(payload,a,parents)
    c=f"receipts/q4-alpha-{a:02}"
    receipt=load(c+".json")
    out,err=read(c+".stdout"),read(c+".stderr")
    argv=["python3","-B","-u","q4_eleventh_resume.py","--input-root","../../..","--output",
          "q4-checkpoints","--alpha",str(a)]
    sha=q8.digest(dest.read_bytes())
    q8.need(receipt["alpha"]==a and receipt["argv"]==argv and receipt["exit_code"]==0
            and 0<receipt["wall_seconds"]<=receipt["timeout_seconds"]==120
            and receipt["checkpoint_sha256"]==sha and receipt["stdout_sha256"]==q8.digest(out)
            and receipt["stderr_sha256"]==q8.digest(err)==q8.digest(b""),f"invalid phase receipt {a}")
    ledger=(a,payload["parent"],payload["record"])
    h=q8.digest(q8.packed([ledger]))
    log=out.decode().splitlines()
    q8.need([x for x in log if re.fullmatch(r"\d+ \d+ 0",x)]==[old_row]
            and [x for x in log if x.startswith(("original control ","independent nodes "))]
                ==(old_controls if a==0 else [])
            and [x for x in log if x.startswith("digest ")]==[f"digest {h}"],
            f"phase stdout/digest differs alpha={a}")
    return ledger,dict(alpha=a,sha256=sha,singleton_digest=h,wall_seconds=receipt["wall_seconds"])


def verify_q4(root):
    parents=q4.from_anchor(read("sources/345/parent_ledger.txt"))
    q8.need(set(parents)==set(range(P)) and len(set(parents.values()))==P,"wrong q4 anchor coverage")
    if root is not None:
        paths,_=q8.pins(root.resolve())
        q8.need(len(paths)==18 and all(paths[n].read_bytes()==read(f"sources/{d}/{n}") for d,n in
              [(322,"q4_tenth.py"),(334,"q4_eleventh.py"),(345,"plane_certificate.py")]),
              "live signed inputs differ")
    receipt=load("receipts/q4-interrupt.json")
    q8.need(receipt["exit_code"]==124 and not receipt["committed"]
            and receipt["argv"][-1]=="1"
            and read("receipts/q4-reuse.stdout")==b"reused signed q4 alpha=0\n"
            and read("receipts/q4-status.stdout").decode().strip()==
                f"verified signed q4 alphas={list(range(P))}; pending=[]","q4 restart controls")
    q8.need({x.name for x in (ROOT/"q4-checkpoints").glob("*.json")}==
            {f"alpha-{a:02}.json" for a in range(P)}, "incomplete q4 shard set")
    log=read("sources/334/replay_log.txt").decode().splitlines()
    old_rows=[s for s in log if re.fullmatch(r"\d+ \d+ 0",s)]
    controls=[s for s in log if s.startswith(("original control ","independent nodes "))]
    q8.need(len(old_rows)==P and len(controls)==2 and log[-1]==f"digest {q4.SIGNED_DIGEST}"
            and q4.SIGNED_DIGEST in read("sources/345/plane_certificate.py").decode(),
            "original signed ledger digest")
    data, files=zip(*(phase(a,parents,old_rows[a],controls) for a in range(P)))
    addresses={(tuple(x),tuple(t%P for t in row[1])) for _,x,rows in data for row in rows}
    vetoes=sum(len(row[-1]) for _,_,rows in data for row in rows)
    h=q8.digest(q8.packed(data))
    q8.need(len(addresses)==P**2 and vetoes==12*P**2 and h==q4.SIGNED_DIGEST,
            "q4 cross-phase coverage or signed digest differs")
    catalogue = [
        {"alpha": a, "parent_mod_121": parent, "selected_second_index": q4.LINES[a],
         "addresses": [{"first_index": row[0], "integer_t": row[1],
                        "t_mod_11": [u%P for u in row[1]]} for row in rows]}
        for a,parent,rows in data
    ]
    return dict(stage="signed_q4_eleventh",parents=P,selected_addresses_per_parent=P,
                qualified_mod11_selected_addresses=len(addresses),conditional_branches=vetoes,
                aggregate_n10=12*P**36,aggregate_n11=0,digest=h,
                wall_sum_seconds=round(sum(x["wall_seconds"] for x in files),6),
                slowest_seconds=max(x["wall_seconds"] for x in files),files=list(files),
                address_catalogue_sha256=q8.digest(q8.packed(catalogue)),
                q4_cross_layer_plane_join="not run",full_345_generator="not run"), catalogue


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument("--replay-light",action="store_true")
    mode.add_argument("--replay-python",action="store_true")
    parser.add_argument("--input-root",type=Path)
    parser.add_argument("--write-coverage",action="store_true")
    args=parser.parse_args()
    n=verify_pins()
    r=verify_receipts(args.replay_light,args.replay_python)
    q4_report,catalogue=verify_q4(args.input_root)
    if args.write_coverage:
        (ROOT/"coverage.json").write_text(json.dumps(q4_report,indent=2)+"\n")
        (ROOT/"q4-addresses.json").write_text(json.dumps(catalogue,indent=2)+"\n")
    q8.need(q4_report==load("coverage.json") and catalogue==load("q4-addresses.json"),
            "coverage or exact address catalogue mismatch")
    prior=load("sources/787/wave-23-coverage.json")
    q8.need(prior["p10_roots"]==0 and prior["phases"]==11
            and prior["p10_digest"]=="903e20e3417e6e4f8c5689e238cc9b740c69746a39e6d92384a4a23d697736e5",
            "inherited q8 status")
    q8.need(b"2 224885250841757 227577731963248 [23, 131]" in read("sources/367/root.log"),
            "inherited #367 bound")
    print(f"{n} Git blobs verified; nine light receipts checked, {r} replayed.")
    print("Signed q4: 11 parents, 121 selected addresses, 1452 branches, zero p11 roots.")
    print(f"All singleton digests verified and canonical #334/#345 digest {q4_report['digest']} matched.")


if __name__=="__main__":
    main()
