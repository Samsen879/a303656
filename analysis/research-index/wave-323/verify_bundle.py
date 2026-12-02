"""Verify the complete local Wave 323 source and replay receipts."""
from ast import literal_eval
from fractions import Fraction as F
from hashlib import sha1,sha256
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import json
import subprocess
import sys

ROOT=Path(__file__).resolve().parent
MAIN="21ca85cc4eb2058ea165ceedabeb60425532a54d"
HEADS={"2510":"9cc8623a778f512cebb7834e184c819e10aa3291",
       "2511":"7544befb79f8f4c97488541fe8d2d77f41e7905f",
       "2512":"cf441978623a85f920a119e7c4840438c1e2859e"}


def read(path):
    return (ROOT/path).read_bytes()


def load(path):
    return json.loads(read(path))


def digest(path):
    return sha256(read(path)).hexdigest()


def blob(path):
    b=read(path)
    return sha1(f"blob {len(b)}".encode()+b"\0"+b).hexdigest()


def receipt(name):
    return read("receipts/"+name+".txt")


def rerun(job):
    cwd,scripts,out=job
    outputs=[]
    for s in scripts:
        p=subprocess.run([sys.executable,"-IB",s],cwd=ROOT/cwd,check=True,capture_output=True)
        assert p.stderr==b"",p.stderr
        outputs.append(p.stdout)
    assert b"".join(outputs)==receipt(out),out
    return out


def main():
    expected=load("manifest.json")
    actual={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
            if p.is_file() and p!=ROOT/"manifest.json" and ".git" not in p.parts
            and "__pycache__" not in p.parts}
    assert actual==set(expected),(actual-set(expected),set(expected)-actual)
    for p,sha in expected.items():
        assert digest(p)==sha,p
    meta=load("indices/readback.json")
    assert all(r["base_sha"]==MAIN and r["draft"] for r in meta)
    assert {str(r["number"]):r["head_sha"] for r in meta[:3]}==HEADS
    assert meta[3]["number"]==2509 and meta[3]["head_sha"]=="0f080d6ce18fb7edbc9380570bb4479024c2e6aa"
    assert "**Recheck: the original caps at this exact draft head stand.**" in meta[3]["body"]
    assert "15980.622865971853" in meta[3]["body"] and "15973.367278804984" in meta[3]["body"]
    pins=load("indices/blobs.json")
    assert len(pins)==19
    for row in pins:
        assert row["ref"]==HEADS[str(row["pr"])]
        assert blob(row["file"])==row["blob"] and digest(row["file"])==row["sha256"]
    dep=load("index/followup-dependencies-323.json")
    assert dep["heads"]==HEADS and dep["main"]==MAIN
    assert dep["preceding_local_seal"]=="510cbb5896741197ea25fa898ef9d13d9988df13"
    assert dep["priority_prs"]==[356,367,693,*range(765,775)]
    assert dep["priority_prs"]==load("sources/index-787/audit.json")["priority_prs"]
    assert not dep["unpublished_L19_audited"]
    aps=load("indices/antecedent-pins.json")
    assert len(aps)==5
    for row in aps:
        assert row["ref"]==dep["upstream_pins"][str(row["pr"])]
        assert blob(row["file"])==row["blob"] and digest(row["file"])==row["sha256"]
    for p in HEADS:
        sums=["SHA256SUMS"]
        if p=="2511":
            sums.append("ROOT_SHA256SUMS")
        for m in sums:
            for line in read(f"sources/{p}/{m}").decode().splitlines():
                s,f=line.split()
                assert digest(f"sources/{p}/{f}")==s
        assert receipt(p)==read(f"sources/{p}/ROOT_REPLAY.txt")
    archive=load("indices/native-archive.json")
    assert archive["observed_zip_sha256"]!=archive["optional_producer_zip_sha256"]
    assert archive["portable_basis"]=="committed axes"
    assert digest("sources/2511/axes.json")==archive["axes_sha256"]
    for p,s in load("sources/wave-322/manifest.json").items():
        if (ROOT/"sources/wave-322"/p).is_file():
            assert digest("sources/wave-322/"+p)==s,p
    for f in ("README.md","LATEST.md"):
        h,s,r=read("sources/wave-322/index/"+f).partition(b"\n\n")
        assert s and r.startswith(b"**Wave 322.**")
        assert read("index/"+f)==h+s+read("index/addendum.md").rstrip()+s+r
    for w in range(314,323):
        f=f"followup-dependencies-{w}.json"
        assert read("index/"+f)==read("sources/wave-322/index/"+f)
    for p in ("README.md","index/README.md","index/LATEST.md","index/best-onsets.md"):
        assert all(c>=32 or c in (9,10) for c in read(p)),p
    old=load("sources/wave-322/index/best-onsets.json")
    held=old.pop("audited_held")["1/65536"]
    held.pop("reason")
    f=load("index/best-onsets.json")
    assert f["targeted"].pop("1/65536")==dict(held,frontier=True)
    assert f==old
    rendered=read("index/best-onsets.md")
    assert b"15980.622865971853 | 15973.367278804984 | #2509" in rendered
    cf=load("index/certificates.json")
    wave=cf.pop("wave-323")
    assert cf==load("sources/wave-322/index/certificates.json")
    assert wave["heads"]==HEADS and wave["2509_same_head_restored"]
    assert wave["2510"]["classes_per_label"]==15 and not wave["2510"]["full_boolean"]
    assert wave["2512"]["vertical_global_rational_solution"]=="UNKNOWN"
    ind=receipt("independent").decode().splitlines()
    logs=receipt("2511").decode().splitlines()
    for i,s in enumerate(ind[2:4]):
        a=literal_eval(logs[i].split(maxsplit=1)[-1])
        assert int(s.split()[4])==a[0]==wave["2511"]["anchor_tags"][i]
        assert int(s.split()[5])==a[4]==wave["2511"]["e3"][i]
        assert a[5]==wave["2511"]["e3_at_balance"] and a[8][-1]==6660
        assert tuple(s.split()[-2:])==a[-2:]
    assert logs[-1].split()[-1]==wave["2511"]["native_receipt_sha256"]
    assert ind[-1]=="2510 all local prime-square stationary histograms checked, 15 classes per label"
    assert literal_eval(ind[0].split(": ")[-1])[1]==wave["2512"]["minimum_nonintegral_denominator_local_escape"]
    assert b"13 priority claims and 56 typed edges" in receipt("official-index")
    if "--run" in sys.argv:
        jobs=[("sources/2510",["q-prefix-square-support.py","q-same-label-phase.py"],"2510"),
              ("sources/2511",["verify_phase3_determinant.py"],"2511"),
              ("sources/2512",["verify.py"],"2512"),(".",["independent.py"],"independent"),
              (".",["sources/index-787/verify_index.py"],"official-index")]
        with ThreadPoolExecutor(max_workers=4) as pool:
            print("Repeated: "+", ".join(pool.map(rerun,jobs)))
    print("Wave 323 seal verified",len(expected),"files")


if __name__=="__main__":
    main()

