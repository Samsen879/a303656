#!/usr/bin/env python3
"""Audit Wave 23 frozen sources, all p9/p10 shards and optional light replays."""
import argparse
from ast import literal_eval
from collections import Counter
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import q8_resume as q8
import q8_tenth_resume as p10


P = 11
PY = ["python3","-I","-S","-B"]
COMMANDS = {
    "999":["node","sources/999/replay.mjs"],
    "1000":PY+["sources/1000/replay.py"],
    "1001":PY+["sources/1001/replay.py"],
    "1002-reader":PY+["sources/1002/read15.py","../../evidence/771"],
    "1002-raw":PY+["sources/1002/verify_read15.py","../../evidence/771"],
    "1003":["node","sources/1003/replay.mjs"],
    "1004":PY+["sources/1004/replay.py"],
}


def read(file):
    return (ROOT/file).read_bytes()


def load(file):
    return json.loads(read(file))


def verify_sources():
    m=load("source-map.json")
    seen, heads={}, {}
    for x in m["sources"]:
        f=x["file"]
        q8.need(f not in seen and q8.blob(read(f)) == x["blob"],f"wrong or duplicate Git blob: {f}")
        seen[f]=x
        heads.setdefault(x["pr"],set()).add(x["head"])
    base=m["baseline"]
    q8.need(seen[base["file"]] == base and base["pr"] == 787
            and base["head"] == "be9b46b1d7f4e48f2d4d12fb940d3d6a7ff33cfe", "wrong baseline")
    q8.need(all(len(v)==1 for v in heads.values()),"inconsistent source heads")
    q8.need({r["pr"] for r in m["prs"]} == {787,*range(999,1005)},"wrong PR coverage")
    for row in m["prs"]:
        q8.need(heads[row["pr"]] == {row["head"]},f"head differs #{row['pr']}")
    for e in m["edges"]:
        q8.need(e["source"] in heads and e["target"] in heads,f"unpinned edge: {e}")
    return len(seen)


def verify_receipts(replay, python_only):
    runs=load("receipts/light-runs.json")
    q8.need(runs.keys() == COMMANDS.keys(),"light receipts missing")
    n=0
    for key,argv in COMMANDS.items():
        row=runs[key]
        out=read(f"receipts/{key}.stdout")
        q8.need(row["argv"]==argv and row["exit_code"]==0 and row["wall_seconds"]>0
                and q8.digest(out)==row["stdout_sha256"]
                and q8.digest(b"")==row["stderr_sha256"],f"bad receipt #{key}")
        pub = ROOT/("sources/1002/read15.out" if key=="1002-reader"
                    else f"sources/{key}/replay-output.txt")
        if pub.is_file():
            q8.need(pub.read_bytes()==out,f"publisher output differs #{key}")
        if replay or (python_only and argv[0]=="python3"):
            args=[sys.executable,*argv[1:]] if argv[0]=="python3" else argv
            proc=subprocess.run(args,cwd=ROOT,capture_output=True,timeout=45)
            q8.need(proc.returncode==0 and proc.stdout==out and not proc.stderr,f"replay #{key} failed")
            n+=1
    return n


def parents_from_anchor():
    raw=read("sources/345/parent_ledger.txt")
    ledger=[literal_eval(line[7:]) for line in raw.decode().splitlines()]
    q8.need(q8.blob(raw)==q8.LEDGER_PIN and len(ledger)==121
            and q8.digest(q8.packed(ledger))==q8.CANONICAL,"wrong parent anchor")
    parents={a:x for q,a,_,x,_,_ in ledger if q==8}
    q8.need(set(parents)==set(range(P)) and len(set(parents.values()))==P,"wrong parent set")
    return parents


def verify_coverage(input_root):
    parents=parents_from_anchor()
    if input_root is not None:
        live, actual=q8.pins(input_root.resolve())
        q8.need(len(live)==18 and actual==parents
                and live["q8_tenth.py"].read_bytes()==read("sources/328/q8_tenth.py"),"live inputs differ")
    q8.need(read("p9-inputs/coverage.json")==read("sources/787/published-p9-coverage.json"),
            "p9 coverage copy differs from #787")
    t=load("receipts/p10-interrupt.json")
    q8.need(t["exit_code"]==124 and not t["committed"] and t["argv"][-1]=="1"
            and read("receipts/p10-reuse.stdout")==b"reused p10 alpha=0\n"
            and read("receipts/p10-corrupt-p9.stdout")==b"bad Wave 22 shard digest\n"
            and read("receipts/p10-status.stdout").decode().strip()==
                f"verified p10 alphas={list(range(P))}; pending=[]", "restart controls")
    log=read("sources/328/q8_tenth_root.log").decode().splitlines()
    historic=[line for line in log if re.match(r"^\d+ \d+ 0 Counter\(",line)]
    controls=[line for line in log if line.startswith(("q8 control ","q4 "))]
    q8.need(len(historic)==P and len(controls)==2 and log[-1]==f"digest {p10.P10_DIGEST}",
            "wrong historical p10 log")
    q8.need({f.name for f in (ROOT/"p10-checkpoints").glob("*.json")} ==
            {f"alpha-{a:02}.json" for a in range(P)}, "not exactly eleven p10 shards")
    old,new,files=[],[],[]
    plane_count=0
    physical_addresses=set()
    for a in range(P):
        p9, p9_hash=p10.snapshot(a,parents)
        old.append((a,p9["parent"],p9["record"]))
        f=ROOT/f"p10-checkpoints/alpha-{a:02}.json"
        data=q8.load_checked(f)
        p10.validate(data,a,parents)
        phase=(a,data["parent"],data["record"])
        h=q8.digest(q8.packed([phase]))
        new.append(phase)
        r=load(f"receipts/p10-alpha-{a:02}.json")
        out=read(f"receipts/p10-alpha-{a:02}.stdout")
        err=read(f"receipts/p10-alpha-{a:02}.stderr")
        expected_argv=["python3","-B","-u","q8_tenth_resume.py","--input-root","../../..",
                       "--output","p10-checkpoints","--alpha",str(a)]
        q8.need(r["alpha"]==a and r["argv"]==expected_argv and r["exit_code"]==0
                and 0<r["wall_seconds"]<=r["timeout_seconds"]==85
                and q8.digest(f.read_bytes())==r["checkpoint_sha256"] and q8.digest(out)==r["stdout_sha256"]
                and q8.digest(err)==r["stderr_sha256"]==q8.digest(b""),f"bad p10 execution receipt alpha={a}")
        lines=out.decode().splitlines()
        q8.need([s for s in lines if re.match(r"^\d+ \d+ 0 Counter\(",s)]==[historic[a]]
                and [s for s in lines if s.startswith(("q8 control ","q4 "))]==(controls if a==0 else [])
                and [s for s in lines if s.startswith("digest ")]==[f"digest {h}"],
                f"actual phase digest/count/control differs alpha={a}")
        addresses={tuple(x+P**2*t for x,t in zip(parents[a][25:],point))
                   for plane in data["planes"] for point in plane}
        q8.need(len(addresses)==22*P**2 and physical_addresses.isdisjoint(addresses),"duplicate p10 address")
        physical_addresses.update(addresses)
        plane_count+=len(data["planes"])
        files.append(dict(alpha=a,p9_sha256=p9_hash,p10_sha256=r["checkpoint_sha256"],
                          p10_original_singleton_digest=h,wall_seconds=r["wall_seconds"]))
    new_digest=q8.digest(q8.packed(new))
    q8.need(q8.digest(q8.packed(old))==p10.P9_DIGEST and new_digest==p10.P10_DIGEST,
            "canonical p9/p10 ledger mismatch")
    q8.need(len(physical_addresses)==P*22*P**2 and plane_count==P*22,
            "physical coverage count mismatch")
    return dict(stage="q8_tenth",phases=P,singular_charts=P*P,earlier_vetoes=8*P*P,
                p10_rejected_planes=plane_count,p10_gap_4=P*P,p10_gap_5=P*P,
                distinct_free_addresses_mod_11_4=len(physical_addresses),
                p9_roots=sum(2*P**32 for _ in new),p10_roots=0,
                p9_digest=p10.P9_DIGEST,p10_digest=new_digest,
                wall_sum_seconds=round(sum(x["wall_seconds"] for x in files),6),
                slowest_seconds=max(x["wall_seconds"] for x in files),files=files)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument("--replay-light",action="store_true")
    mode.add_argument("--replay-python",action="store_true")
    parser.add_argument("--input-root",type=Path)
    parser.add_argument("--write-coverage",action="store_true")
    args=parser.parse_args()
    n=verify_sources()
    replayed=verify_receipts(args.replay_light,args.replay_python)
    report=verify_coverage(args.input_root)
    if args.write_coverage:
        (ROOT/"coverage.json").write_text(json.dumps(report,indent=2)+"\n")
    q8.need(report==load("coverage.json"),"coverage file disagrees")
    q8.need(b"2 224885250841757 227577731963248 [23, 131]" in read("sources/367/root.log"),"old #367 bound")
    print(f"{n} fixed blobs; seven receipts verified, {replayed} replayed.")
    print(f"p10: {report['phases']} phases, {report['p10_rejected_planes']} matched planes; zero p10 roots.")
    print(f"All singleton p10 digests checked; canonical #328 digest {report['p10_digest']} matched.")


if __name__=="__main__":
    main()
