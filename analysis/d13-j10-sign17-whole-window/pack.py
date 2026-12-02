#!/usr/bin/env python3
"""Package only this wave's receipts and the read-only cumulative auditor."""
from hashlib import sha256
from json import loads
from pathlib import Path
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED

ROOT=Path(__file__).resolve().parent
BASE=ROOT.parent
COLD=ROOT/"cold_input"
E=COLD/"evidence"

def digest(raw):
    return sha256(raw).hexdigest()

def package(name,files):
    path=BASE/name
    manifest="".join(f"{digest(src.read_bytes())}  {rel}\n" for rel,src in sorted(files.items())).encode()
    with ZipFile(path,"x",compression=ZIP_DEFLATED,compresslevel=9) as z:
        for name in sorted([*files,"SHA256SUMS"]):
            i=ZipInfo(name,(1980,1,1,0,0,0))
            i.compress_type=ZIP_DEFLATED
            i.external_attr=0o100644<<16
            z.writestr(i,manifest if name=="SHA256SUMS" else files[name].read_bytes(),compresslevel=9)
    print(path,path.stat().st_size,digest(path.read_bytes()),len(files)+1,flush=True)

def main():
    names=("README.md","RESULT.md","PUBLIC_INPUTS.txt","lease15704.py","stream15704.py","audit_lease15704.py","verify_close.py",
           "sign17.py","native_compare.py","quotient_wheel.cpp",
           "baseline_ledger.json","replay.sh","range_certificate.json","local.sh","pack.py")
    shared={n:ROOT/n for n in names}
    pinned=BASE/"D13_fixed_U_qp3_j10_s1_sign17_sixteenth/cold_raw"
    shared["rank.json"]=pinned/"rank.json"
    shared["sampled_harness.zip"]=pinned/"sampled_harness.zip"
    for p in sorted(E.glob("*.json")):
        shared[str(p.relative_to(COLD))]=p
    raw=dict(shared)
    files=sorted(E.rglob("whole-*.json"))
    result=loads((ROOT/"range_certificate.json").read_bytes())
    assert len(files)==result["verified_clips"]-15704
    for p in files+sorted(E.rglob("*.log")):
        raw[str(p.relative_to(COLD))]=p
    source_names={"README.md","PUBLIC_INPUTS.txt","lease15704.py","stream15704.py","audit_lease15704.py","verify_close.py",
                  "sign17.py","native_compare.py","quotient_wheel.cpp","replay.sh","local.sh","pack.py"}
    package("D13_fixed_U_qp3_j10_s1_sign17_seventeenth_source.zip",{n:shared[n] for n in source_names})
    package("D13_fixed_U_qp3_j10_s1_sign17_seventeenth_raw.zip",raw)


if __name__=="__main__":
    main()
