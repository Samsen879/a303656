"""Verify the compact Wave 345 audit, with opt-in GMP regeneration."""
from argparse import ArgumentParser
from hashlib import sha1, sha256
import json
from pathlib import Path
from subprocess import check_output, run
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
OLD = ROOT / "sources" / "wave-344"
BATCH = ROOT / "sources" / "2771"
BUDGET = OLD / "sources" / "2764"
NATIVE = OLD / "sources" / "2757"
PRIOR_MERGE = OLD / "sources" / "2766" / "merged.json"

HEADS = {
    "2770":"942ba2e8df99f6774e4603e9586bac53cd133355",
    "2773":"a4e56267fb257f807531df2977ebb01d36592f57",
    "2771":"bbf9e7016f3a397759890fc625d48800caed34d5",
}
ANTECEDENT = "83e0ff78f573fe75723bbbc1846e0d53f963ce1c"


def data(p):
    return json.loads(p.read_bytes())


def sha(raw):
    return sha256(raw).hexdigest()


def blob(raw):
    return sha1(f"blob {len(raw)}".encode() + b"\0" + raw).hexdigest()


def check_tree():
    manifest = data(ROOT/"manifest.json")
    actual = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
              if p.is_file() and p != ROOT/"manifest.json"}
    assert actual==set(manifest)
    for p,h in manifest.items():
        assert sha((ROOT/p).read_bytes())==h,p
    values = data(ROOT/"indices"/"immutable-pins.json")
    assert len(values)==22
    refs = {**HEADS, "2768":ANTECEDENT}
    for item in values:
        raw=(ROOT/item["file"]).read_bytes()
        assert (sha(raw),blob(raw),len(raw))==(item["sha256"],item["blob"],item["size"])
        assert refs[str(item["pr"])]==item["ref"]
        assert item["file"]==f"sources/{item['pr']}/{Path(item['path']).name}"
    release = data(ROOT/"indices"/"release-readback.json")
    assert release["head"]=="211cece7a66eb151c43eaee5fb4cd3483d9f8506"
    assert release["tree"]=="d1671c9b5a184925ed51cc0102c73f612e6960d3"
    assert release["subtree"]=="2e94e3e8e85c54b6636d69bba12ba4476f264bc2"
    assert release["tree_path_count"]==1328
    old_manifest = data(OLD/"manifest.json")
    assert len(release["covered_paths"])==37
    for p,h in release["covered_paths"].items():
        old=(OLD/p).read_bytes()
        assert blob(old)==h
        if p!="manifest.json":
            assert sha(old)==old_manifest[p]
    assert blob((OLD/"manifest.json").read_bytes())=="2680e07843871d015ba51c659d45506b97c55018"
    for d in (BUDGET,NATIVE,OLD/"sources"/"2765",*(ROOT/"sources"/r for r in refs)):
        for line in (d/"SHA256SUMS").read_text().splitlines():
            h,p=line.split()
            assert sha((d/p).read_bytes())==h, (d,p)
    graph=data(ROOT/"index"/"followup-dependencies-345.json")
    old=data(OLD/"index"/"followup-dependencies-344.json")
    assert graph["heads"]==HEADS
    assert graph["main"]==old["main"]=="21ca85cc4eb2058ea165ceedabeb60425532a54d"
    assert graph["priority_prs"]==old["priority_prs"]==[356,367,693,*range(765,775)]
    assert graph["public_definition"]==old["public_definition"]
    assert graph["preceding_local_seal"]=="bba1ea8df1ce0af3f5c2b614de9bdb2932300b33"
    assert graph["release_side"]==release
    assert graph["upstream_pins"]=={**old["upstream_pins"],**old["heads"],"2768":ANTECEDENT}
    edges=[(2770,2765),(2770,2768),(2773,2765),(2773,2768),(2773,2770),(2773,2748),
           (2771,2757),(2771,2764),(2771,2766)]
    assert [tuple(e[:2]) for e in graph["edges"][:len(edges)]]==edges
    assert graph["edges"][len(edges):]==old["edges"]
    for name in ("best-onsets.json","best-onsets.md"):
        assert (ROOT/"index"/name).read_bytes()==(OLD/"index"/name).read_bytes()
    index=data(ROOT/"index"/"certificates.json")
    wave=index.pop("wave-345")
    assert index==data(OLD/"index"/"certificates.json")
    assert set(wave)==set(HEADS)
    assert wave["2771"]["open_keys"]==[[1,1],[1,17]]
    assert not wave["2773"]["aggregate_inference"]
    print(f"Wave 345 immutable manifest, exact heads and inherited graph verified ({len(actual)} entries)",flush=True)


def py(script,*flags):
    return [sys.executable,"-IB",str(script),*(str(x) for x in flags)]


def compact_cmd():
    return py(BATCH/"check_compact.py","--budget",BUDGET,"--plan",BATCH/"plan.json",
              "--selection",BATCH/"selection.json","--compact",BATCH/"compact.json")


def run_math():
    for name,source in [("2765",OLD/"sources"/"2765"),
                        *((n,ROOT/"sources"/n) for n in ("2768","2770","2773"))]:
        out=check_output(py(source/"verify.py"),cwd=source)
        assert out==(source/"ROOT_REPLAY.txt").read_bytes(),name
    assert check_output(py(ROOT/"independent.py"),cwd=ROOT)==(ROOT/"receipts"/"independent.txt").read_bytes()
    assert check_output(compact_cmd(),cwd=ROOT)==(ROOT/"receipts"/"compact.txt").read_bytes()
    print("Four analytic finite controls and independently checked j11 compact coverage passed",flush=True)


def fold(spools,cwd=ROOT):
    run([*compact_cmd(),"--spools",*spools],cwd=cwd,check=True)
    out=check_output(py(ROOT/"independent.py",*spools),cwd=cwd)
    assert out.endswith(b"independent fold verified all 876 clip commitments, whole records and stock gcds\n")
    print(out.decode(),end="",flush=True)


def run_native():
    with TemporaryDirectory(prefix="a303656-wave345-") as d:
        work=Path(d)
        bins={"legacy":NATIVE/"fast_progression.cpp","packed":NATIVE/"packed_binary.cpp",
              "wheel":BUDGET/"quotient_wheel.cpp"}
        for key,src in bins.items():
            run(["c++","-O3","-std=c++17",str(src),"-lgmpxx","-lgmp","-o",key],cwd=work,check=True)
        replay=work/"replay"
        cmd=py(BATCH/"schedule.py","--budget",BUDGET,"--native",NATIVE,"--prior",PRIOR_MERGE,
               "--legacy",work/"legacy","--packed",work/"packed","--wheel",work/"wheel",
               "--expected",BATCH/"compact.json","--out",replay)
        run(cmd,cwd=work,check=True,timeout=710)
        for f in ("plan.json","selection.json","compact.json"):
            assert (replay/f).read_bytes()==(BATCH/f).read_bytes()
        merged_sha=sha((replay/"merged.json").read_bytes())
        assert merged_sha==data(BATCH/"compact.json")["merged_sha256"]
        fold([replay/"spool_0",replay/"spool_1"],cwd=work)
        print("Full native exact ledger",merged_sha,flush=True)


if __name__=="__main__":
    assert __debug__
    parser=ArgumentParser()
    parser.add_argument("--run",action="store_true")
    group=parser.add_mutually_exclusive_group()
    group.add_argument("--j11-native",action="store_true")
    group.add_argument("--spools",nargs="+",type=Path)
    args=parser.parse_args()
    check_tree()
    if args.run:
        run_math()
    if args.j11_native:
        run_native()
    if args.spools:
        fold([p.resolve() for p in args.spools])
