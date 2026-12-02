"""Validate Wave 341 snapshots, scoped receipts and optional full replays."""
from argparse import ArgumentParser
from hashlib import sha1, sha256
from io import BytesIO
import json
import lzma
from math import gcd
from pathlib import Path
from subprocess import check_output, run
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT=Path(__file__).resolve().parent
OLD="sources/wave-340/"
MAIN="21ca85cc4eb2058ea165ceedabeb60425532a54d"
HEADS={
    "2748":"67cb0a88fd9d52148ff432d9dcbb0df08e3117b0",
    "2752":"58f46317fc04c9bb8d73e7a9086c0b9e0000d6ac",
    "2751":"69901c3e507e809d24117ceadfb5caa97124d410",
}
RELEASE={
    "pr":787,"head":"3e8dc90ecb208ab22095091679f884473ee143d6",
    "tree_reported_by_root":"4bf03c48fecd7e7c36e2c2577c2eed50fa20e5c1",
    "subtree_reported_by_root":"367cf27b502472b73dae3a78131ca7f36e78e23b",
    "exact_paths_reported_by_root":986,
    "checked_manifest_json_blob":"6d14ca9ab12472ee969d7a07cee4c5199b7515d7",
    "checked_README_md_blob":"b28cf85e06edd3b9abb0930c388bf7c051f063c9",
}
EDGES=[(2748,2732),(2748,2717),(2752,2748),(2752,2743),(2752,2634),
       (2752,2631),(2752,2623),(2751,2747),(2751,2691),(2751,2719),
       (2747,2742),(2742,2731)]
CAPS="D13_fixed_U_mixed_q_order_caps.zip"
CROSS="qp3_cross_phase_receipt.json"
RECEIPT="full_receipt.json"
RECEIPT_SHA="4943f9d610f0f86871d97812352375494df80f9bcb7371a3c7e8d2f9e7e38288"
LEDGERS={
    "packed_exact.jsonl":"165a9e38d005fe376de084fe6c919efba099e650e6bd5b01d93b095f2f5e412b",
    "paired_checkpoints.jsonl":"0e9683adb4a25aec00afc1571f3266bbd8503a7b410391461e656c3312044c56",
    "wheel_exact.jsonl":"942a46fe1f6ebbd1916f3c0931166051ea11b6a76c29e87f8a6de1abdf95a672",
}


def read(p):
    return (ROOT/p).read_bytes()


def data(p):
    return json.loads(read(p))


def sha(b):
    return sha256(b).hexdigest()


def blob(b):
    return sha1(f"blob {len(b)}".encode()+b"\0"+b).hexdigest()


def manifest():
    m=data("manifest.json")
    files={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
           if p.is_file() and p!=ROOT/"manifest.json" and ".git" not in p.parts}
    assert files==set(m)
    for p,h in m.items():
        assert sha(read(p))==h,p
    for p,h in data(OLD+"manifest.json").items():
        if (ROOT/(OLD+p)).is_file():
            assert sha(read(OLD+p))==h,p
        if p.startswith(("sources/","a303656-stage-L20-ranked/","a303656-codex-audit/")):
            assert sha(read(p))==h,p
    return len(files)


def parent_payloads():
    raw=read("sources/2731/D13_fixed_U_qp3_six_rule_band_products.zip")
    assert sha(raw)=="c90b90cf82cdb75413c82c76a30fd34ce779381dc745257f2174ba7b759cae59"
    with ZipFile(BytesIO(raw)) as z:
        middle=z.read("D13_fixed_U_qp3_cross_phase_compression.zip")
    assert sha(middle)=="008c0c01e07e9a940d2c252018624489d565711eee608882e6ccb44cfc199741"
    with ZipFile(BytesIO(middle)) as z:
        q,cross=(z.read(n) for n in (CAPS,CROSS))
    assert q==read("sources/2711/"+CAPS) and sha(q)=="0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957"
    assert sha(cross)=="82e0ef40d83058c0ca1f12aef98e6fb51f0e816da1769b31df046e119fe7d034"
    return {CAPS:q,CROSS:cross}


def verify_pins():
    d=data("index/followup-dependencies-341.json")
    old=data(OLD+"index/followup-dependencies-340.json")
    direct=data("indices/readback.json")
    ante=data("indices/antecedent-readback-341.json")
    assert all(x["base_sha"]==MAIN and x["draft"] for x in direct+ante)
    assert {str(x["number"]):x["head_sha"] for x in direct}==HEADS==d["heads"]
    assert d["upstream_pins"]=={**old["upstream_pins"],**old["heads"],
        **{str(x["number"]):x["head_sha"] for x in ante}}
    assert d["main"]==MAIN and d["preceding_local_seal"]=="b8b32cc50b0b3f2228533d2905801944e57223a1"
    assert d["release_side"]==data("indices/wave341-release-readback.json")==RELEASE
    assert blob(read(OLD+"README.md"))==RELEASE["checked_README_md_blob"]
    assert blob(read(OLD+"manifest.json"))==RELEASE["checked_manifest_json_blob"]
    assert d["priority_prs"]==old["priority_prs"]==[356,367,693,*range(765,775)]
    assert [(a,b) for a,b,_ in d["edges"][:len(EDGES)]]==EDGES
    assert d["edges"][len(EDGES):]==old["edges"]
    assert d["public_definition"]==old["public_definition"]
    pins={**d["upstream_pins"],**HEADS}
    lists={"blobs":22,"new-antecedent-pins":16,"wave340-pins":19,"wave340-antecedent-pins":18,
           "wave339-pins":18,"wave339-antecedent-pins":12,"wave338-pins":35,
           "wave338-antecedent-pins":34,"wave337-pins":36,"wave337-antecedent-pins":37,
           "wave336-pins":48,"wave335-pins":45,"wave334-pins":31,"wave333-pins":23,
           "wave332-pins":23,"wave331-pins":22,"antecedent-pins":43,"phase-antecedent-pins":18}
    for group,n in lists.items():
        rows=data(f"indices/{group}.json")
        assert len(rows)==n,group
        for row in rows:
            content=read(row["file"])
            assert pins[str(row["pr"])]==row["ref"]
            assert sha(content)==row["sha256"] and blob(content)==row.get("sha",row.get("blob"))
            if "size" in row:
                assert len(content)==row["size"]
    for pr in ("2748","2752","2751","2743","2747"):
        for line in read(f"sources/{pr}/SHA256SUMS").decode().splitlines():
            h,p=line.split()
            assert sha(read(f"sources/{pr}/{p}"))==h
    assert blob(read("sources/2710/A303656.seq"))==d["public_definition"]["blob"]
    parent_payloads()


def subset_payload():
    raw=lzma.decompress(read("sources/2747/qp3_j13_segments.jsonl.xz"))
    receipt=data("sources/2747/qp3_j13_receipt.json")
    assert sha(raw)==receipt["segment_ledger_sha256"]=="a2785659e672ca188fa5cc245ff4e33e0fd976089993fe12511fa657734a37bb"
    return raw


def verify_status():
    previous=data(OLD+"index/certificates.json")
    current=data("index/certificates.json")
    rows=current.pop("wave-341")
    assert previous==current
    for p in ("best-onsets.json","best-onsets.md"):
        assert read("index/"+p)==read(OLD+"index/"+p)
    r=data("receipts/"+RECEIPT)
    assert read("receipts/"+RECEIPT)==read("sources/2751/"+RECEIPT)
    assert sha(read("receipts/"+RECEIPT))==RECEIPT_SHA==rows["2751"]["receipt_sha256"]
    assert r["ledger_sha256"]==LEDGERS
    assert dict(line.split()[::-1] for line in read("receipts/2751-ledgers.sha256").decode().splitlines())=={
        "replay/"+name:h for name,h in LEDGERS.items()}
    assert not r["actual_full_square_hits"]
    assert [w["key"] for w in r["windows"]]==[[1,1],[1,17]]
    assert [w["count"] for w in r["windows"]]==[3837367,3838845]==rows["2751"]["terminal_counts"]
    assert all(w["blocks"]==703 and w["visited"]==85984210657 and w["gcd"]=="1" for w in r["windows"])
    previous_j14=data("sources/2742/qp3_j14_receipt.json")
    assert previous_j14["native_signs"]==74
    assert sum(w["after_17_19"]==0 for w in previous_j14["verified_windows"])==5
    subset=data("sources/2747/qp3_j13_receipt.json")
    assert subset["native_signs"]==72 and subset["segments"]==122
    included={tuple(w["key"]) for w in subset["verified_windows"]}
    excluded={tuple(w["key"]) for w in r["windows"]}
    assert excluded=={tuple(k) for k in subset["omitted"]} and included.isdisjoint(excluded)
    assert len({(s,p) for s,p in included|excluded if p in (1,17)})==74
    assert previous["wave-340"]["2731"]["remaining_intervals"]-69-67-2==rows["2751"]["remaining_intervals"]==828
    assert rows["2752"]["constant_interval"]==["0.173417618558","0.184361195934"]
    assert rows["2752"]["cs_factor_interval"]==["0.83646977","0.88925549"]
    assert not rows["2752"]["density_limit_proved"] and not rows["2748"]["pointwise_positivity_proved"]
    assert rows["2752"]["integer_denominator"]=="floor(2X)-floor(X)"
    for p in ("2748","2752","2743"):
        assert read(f"receipts/{p}.txt")==read(f"sources/{p}/ROOT_REPLAY.txt")


def fold(ledger_dir):
    src=ROOT/"sources/2751"
    py=[sys.executable,"-IB"]
    assert check_output(py+[str(src/"verify_full_ledgers.py"),str(src/RECEIPT),
        str(ledger_dir/"packed_exact.jsonl"),str(ledger_dir/"wheel_exact.jsonl")],cwd=ROOT)==read("receipts/2751-ledgers.txt")
    assert sha((ledger_dir/"paired_checkpoints.jsonl").read_bytes())==LEDGERS["paired_checkpoints.jsonl"]
    print("Both complete #2751 ledgers and reconstructed fold match",flush=True)


def run_python():
    py=[sys.executable,"-IB"]
    assert check_output(py+["independent.py"],cwd=ROOT)==read("receipts/independent.txt")
    for p in ("2748","2752","2743"):
        assert check_output(py+[f"sources/{p}/verify.py"],cwd=ROOT)==read(f"receipts/{p}.txt")
    with TemporaryDirectory(prefix="a303656-wave341-antecedent-") as tmp:
        f=Path(tmp)/"segments"
        f.write_bytes(subset_payload())
        assert check_output(py+["sources/2747/verify_segment_conservation.py",
            "sources/2747/qp3_j13_receipt.json",str(f)],cwd=ROOT)==read("receipts/2747-fold.txt")
    print("Original and independent moment checks and the #2747 subset ledger fold passed",flush=True)


def run_d13():
    src=ROOT/"sources/2751"
    with TemporaryDirectory(prefix="a303656-wave341-j13-") as tmp:
        temp=Path(tmp)
        (temp/"parent").mkdir()
        for n,b in parent_payloads().items():
            (temp/"parent"/n).write_bytes(b)
        for name,program in (("legacy","fast_progression"),("selector","index_selector"),
                             ("packed","packed_union"),("wheel","wheel_union")):
            libs=["-lgmpxx","-lgmp"] if name!="selector" else []
            run(["c++","-O3","-std=c++17",str(src/(program+".cpp")),*libs,"-o",name],cwd=temp,check=True)
        cmd=[sys.executable,"-IB","-u",str(src/"verify_qp3_j13_s1_full.py"),"parent",
             "./legacy","./selector","./packed","./wheel","replay","--expect",str(src/RECEIPT),"--receipt",RECEIPT]
        output=check_output(cmd,cwd=temp,timeout=720)
        assert (temp/RECEIPT).read_bytes()==read("receipts/"+RECEIPT)
        assert f"D13_S1_FULL_SHA {RECEIPT_SHA}".encode() in output
        fold(temp/"replay")
    print("Both whole signed #2751 windows regenerated and folded",flush=True)


if __name__=="__main__":
    parser=ArgumentParser()
    parser.add_argument("--run",action="store_true")
    parser.add_argument("--d13",action="store_true")
    parser.add_argument("--fold",type=Path)
    a=parser.parse_args()
    n=manifest()
    verify_pins()
    verify_status()
    print("Wave 341 immutable manifest and scope receipts verified",n,flush=True)
    if a.run:
        run_python()
    if a.fold:
        fold(a.fold.resolve())
    if a.d13:
        run_d13()
