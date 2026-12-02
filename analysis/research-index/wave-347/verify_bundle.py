"""Offline compact Wave 347 verifier, with optional full external-spool fold."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1,sha256
from pathlib import Path
from subprocess import check_output
import json
import sys

HERE=Path(__file__).resolve().parent
OLD=HERE/"sources/wave-346"
HEADS={"2778":"672e6ac1a2852f451a1a8259c4df73301987ce0c",
       "2780":"cf7fb5fb16099c833336a05df4cc55a6c94533bf",
       "2781":"9ee605ce163fca79b21d8bb7ec344e42651f529c"}
MERGE="c1d423f133ae7951995c0d33ff2d584cd21e16199d31d8c7295298d395fda7dc"


def bytes_(p):
    return (HERE/p).read_bytes()


def read(p):
    return json.loads(bytes_(p))


def digest(b):
    return sha256(b).hexdigest()


def blob(b):
    return sha1(f"blob {len(b)}".encode()+b"\0"+b).hexdigest()


def py(source,flags,*args):
    path=HERE/source
    return check_output([sys.executable,*flags,path.name,*args],cwd=path.parent)


def check():
    m=read("manifest.json")
    paths={p.relative_to(HERE).as_posix() for p in HERE.rglob("*") if p.is_file() and p!=HERE/"manifest.json"}
    assert paths==set(m)
    assert not any(p.endswith(".clip.json") for p in paths)
    for p,h in m.items():
        assert digest(bytes_(p))==h,p
    rows=read("indices/immutable-pins.json")
    assert len(rows)==15
    for r in rows:
        raw=bytes_(r["file"])
        assert (blob(raw),digest(raw),len(raw))==(r["blob"],r["sha256"],r["size"])
        assert HEADS[str(r["pr"])]==r["ref"]
        assert r["file"]==f"sources/{r['pr']}/{Path(r['path']).name}"
    for pr in HEADS:
        for line in bytes_(f"sources/{pr}/SHA256SUMS").decode().splitlines():
            h,p=line.split()
            assert digest(bytes_(f"sources/{pr}/{p}"))==h
    rel=read("indices/release-readback.json")
    assert (rel["head"],rel["tree"],rel["subtree"],rel["tree_path_count"])==(
        "c959d763a9370897a2f8daf59f64424236ef9bfb","fc6469592e2dbfb1f7effeb3f0e0667bf7315968",
        "cb141bcbb5a9bce9d5921107d1d3e81fa2955a8d",61)
    prior=read(OLD/"manifest.json")
    assert blob(bytes_(OLD/"manifest.json"))=="f9ea7b22ec7abbf81e13d585c91b91822bf14a0c"
    assert len(rel["covered_paths"])==9
    for file,h in rel["covered_paths"].items():
        b=bytes_(OLD/file)
        assert blob(b)==h
        if file!="manifest.json":
            assert digest(b)==prior[file]
    old=read(OLD/"index/followup-dependencies-346.json")
    g=read("index/followup-dependencies-347.json")
    assert g["heads"]==HEADS and g["main"]==old["main"]=="21ca85cc4eb2058ea165ceedabeb60425532a54d"
    assert g["preceding_local_seal"]=="394ad70cdd74ce3602959b42ebc94654fc932940"
    assert g["release_side"]==rel
    assert g["priority_prs"]==old["priority_prs"]==[356,367,693,*range(765,775)]
    assert g["public_definition"]==old["public_definition"]
    assert g["upstream_pins"]=={**old["upstream_pins"],**old["heads"]}
    edges=[(2778,2776),(2778,2759),(2778,2743),(2778,2765),(2778,2768),(2778,2770),(2778,2773),
           (2780,2776),(2780,2778),(2780,2759),(2781,2757),(2781,2764),(2781,2766),(2781,2771)]
    assert [tuple(e[:2]) for e in g["edges"][:len(edges)]]==edges and g["edges"][len(edges):]==old["edges"]
    native=read("indices/inherited-inputs.json")
    assert len(native)==8
    for r in native:
        b=bytes_(r["file"])
        assert r["head"]==g["upstream_pins"][str(r["pr"])]
        assert (blob(b),digest(b))==(r["blob"],r["sha256"])
    for n in ("best-onsets.md","best-onsets.json"):
        assert bytes_(f"index/{n}")==bytes_(OLD/f"index/{n}")
    cert=read("index/certificates.json")
    delta=cert.pop("wave-347")
    assert cert==read(OLD/"index/certificates.json") and set(delta)==set(HEADS)
    assert delta["2780"]["explicit_onset"] is None and not delta["2780"]["pointwise"]
    assert delta["2781"]["complete_merge_sha256"]==MERGE
    assert MERGE.encode() in bytes_("receipts/j11-full.txt")
    assert b"[1, 17] 1500 262288748 open None [[1500, 1778]]" in bytes_("receipts/j11-partial.txt")
    print("Wave 347 immutable manifest and frozen frontier verified",len(m),flush=True)


def original_native(spools):
    n=HERE/"sources/native-inputs"
    args=["--budget",str(n),"--batch",str(n/"j11_batch.py")]
    if spools:
        args += ["--spools",*spools]
    got=py("sources/2781/verify_full_s1.py",["-IB"],*args)
    assert got==bytes_("sources/2781/ROOT_REPLAY.txt")


def run():
    checks=(("sources/2778/verify.py",["-B"],"sources/2778/ROOT_REPLAY.txt"),
            ("sources/2780/verify.py",["-IB"],"sources/2780/ROOT_REPLAY.txt"),
            ("independent.py",["-IB"],"receipts/independent.txt"),
            ("fold_j11.py",["-IB"],None))
    def one(info):
        p,args,expected=info
        got=py(p,args)
        assert got==bytes_(expected) if expected else b"5 + 2 + 4 + 61 + 2 = 74 windows" in got
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(one,checks))
    original_native([])
    print("Original and independent mod-6 and allocation arithmetic, native compact ledger passed",flush=True)


if __name__=="__main__":
    assert __debug__
    parser=ArgumentParser()
    parser.add_argument("--run",action="store_true")
    parser.add_argument("--spools",nargs="+",type=Path)
    args=parser.parse_args()
    check()
    if args.run:
        run()
    if args.spools:
        dirs=[str(p.resolve()) for p in args.spools]
        original_native(dirs)
        got=py("fold_j11.py",["-IB"],"--spools",*dirs)
        assert got in bytes_("receipts/j11-full.txt")
        print(got.decode(),end="",flush=True)
