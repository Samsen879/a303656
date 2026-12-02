"""Verify and optionally replay the portable Wave 331 seal."""
from argparse import ArgumentParser
from ast import literal_eval
from base64 import b64decode
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1, sha256
from pathlib import Path
from subprocess import check_output
from sys import executable
from zipfile import ZipFile
import json

ROOT=Path(__file__).resolve().parent
MAIN="21ca85cc4eb2058ea165ceedabeb60425532a54d"
PREVIOUS="4be98b3fc5d6b26de6bf90b50baff40f60c6d473"
RELEASE="d4e2a02ec2ba95dbb0862670f99da4f692cf74cd"
TREE="65932d08ab60d13d6225053b22c2165b64bb6c8e"
HEADS={
    "2571":"587770ed33e91444e50910330107d05d0123a66a",
    "2565":"51be68500087ab286989bbe6ce79082b4171fc79",
    "2572":"a5e42aaea543c3f60ce631fd156bfad92eccd244",
    "2564":"86c81807287d733f8674ce4cd77e1a486846dd1a",
}
UP={
    "2560":"f325c17cc9fb90c74a129c3ffc346245afd73f85",
    "2558":"ee2d3836eb073a375bb071ed6b11903d15fc1183",
    "2556":"cf7ba210a0b9397fb3a311e0e6f4c9e3b0d9b95c",
    "2559":"6b9f787a0537df6aead63e260c3a18f112a36e0a",
    "2550":"a504a6f23a88e01c62ad47e672f1009bacb872a4",
    "2554":"01a0df01913453e66928a741660418b629c04e9c",
}
MODES={"2571":"CYCLOTOMIC_COFACTOR_","2565":"COFACTOR_EXCLUSION_",
       "2560":"WEIGHTED_HEXAGON_","2558":"NORMALIZED_RECTANGLE_",
       "2556":"ORDER_GAP_","2550":"JOINT_RANK_"}
SCALE=10**18
FIXED=224201585006408+2
OUTPUT={
    "2565":(423372148090689461,2277398855707532,421094749234981929,453173040906427057,
            (82336241266076633,82304123543437603)),
    "2571":(375777805562546620,2086923505597133,373690882056949487,405769173728394615,
            (79173000499723070,79140882777084039)),
}


def read(f):
    return (ROOT/f).read_bytes()


def load(f):
    return json.loads(read(f))


def check_manifest():
    manifest=load("manifest.json")
    names={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
           if p.is_file() and p!=ROOT/"manifest.json" and not set(p.parts)&{".git","__pycache__"}}
    assert names==set(manifest),(names-set(manifest),set(manifest)-names)
    for f,h in manifest.items():
        assert sha256(read(f)).hexdigest()==h,f
    return len(manifest)


def check_pins():
    snapshot=load("indices/readback.json")
    assert all(v["base_sha"]==MAIN and v["draft"] for v in snapshot)
    assert {str(v["number"]):v["head_sha"] for v in snapshot}=={**HEADS,"787":RELEASE}
    deps=load("index/followup-dependencies-331.json")
    assert (deps["main"],deps["heads"],deps["upstream_pins"])==(MAIN,HEADS,UP)
    assert deps["release_side"]=={"pr":787,"head":RELEASE,"tree_reported_by_root":TREE}
    assert deps["preceding_local_seal"]==PREVIOUS
    assert deps["priority_prs"]==load("sources/index-787/audit.json")["priority_prs"]
    assert [(a,b) for a,b,_ in deps["edges"]]==[
        (2571,2565),(2565,2560),(2560,2558),(2560,2556),(2558,2556),
        (2556,2550),(2572,2564),(2564,2559),(2559,2554)]
    note="sources/antecedents/COFACTOR_SELF_CONTAINED.md"
    assert deps["cofactor_note"]["sha256"]==sha256(read(note)).hexdigest()==(
        "6c4eac4a4c8a5447dc6239eda900a7558bdf4d1f6936de966622bae6d271266c")

    for group,count in (("blobs",22),("antecedent-pins",43)):
        pins=load(f"indices/{group}.json")
        assert len(pins)==count
        for p in pins:
            raw=read(p["file"])
            assert {**UP,**HEADS}[str(p["pr"])]==p["ref"]
            if "size" in p:
                assert len(raw)==p["size"]
            assert sha256(raw).hexdigest()==p["sha256"]
            assert sha1(f"blob {len(raw)}".encode()+b"\0"+raw).hexdigest()==p.get("sha",p.get("blob"))
    for pr in (*HEADS,*UP):
        base=f"sources/{pr}/"
        for pair in read(base+MODES.get(pr,"")+"SHA256SUMS").decode().splitlines():
            h,name=pair.split()
            if pr=="2558" and name=="replay_L20_order_gap.py":
                assert sha256(read("sources/2556/"+name)).hexdigest()==h
            else:
                assert sha256(read(base+name)).hexdigest()==h,(pr,name)
    for f in (ROOT/"a303656-stage-L20-ranked").glob("*.py"):
        owner={"replay_L20_hexagon.py":"2560","replay_L20_cofactor_exclusion.py":"2565",
               "replay_L20_cyclotomic_cofactor.py":"2571"}.get(f.name,"2556")
        assert f.read_bytes()==read(f"sources/{owner}/"+f.name)
    for prefix,full in (("sources/wave-330/",False),("a303656-codex-audit/updates/wave-309/",True)):
        for f,h in load(prefix+"manifest.json").items():
            if full or (ROOT/(prefix+f)).is_file():
                assert sha256(read(prefix+f)).hexdigest()==h

    archive_data=load("indices/archives.json")
    for pr,ancestor,program in (("2564","2559","verify_weighted_complement.py"),
                                ("2572","2564","verify_signed_height_phase.py")):
        a=archive_data[pr]
        pin=load(f"sources/{pr}/pinned-parent.json")
        raw=read(a["path"])
        assert Path(a["path"]).name==pin["filename"]
        assert sha256(raw).hexdigest()==a["sha256"]==pin["sha256"]
        assert raw==b64decode("".join(pin["base64"]),validate=True)
        with ZipFile(ROOT/a["path"]) as z:
            assert {n:sha256(z.read(n)).hexdigest() for n in z.namelist()}==a["members"]
            # Archive metadata is older; compare the mathematical bytes.
            for f in ("PROOF.md",program,*(n for n in z.namelist() if n.endswith(".zip"))):
                assert z.read(f)==read(f"sources/{ancestor}/{f}"),(pr,f)


def check_ledger():
    stock=(2801378708131500,6874886269932490,22402026693381137)
    cert=load("index/certificates.json")
    old=load("sources/wave-330/index/certificates.json")
    new=cert.pop("wave-331")
    assert old==cert
    for pr,(gross,credit,net,tail,caps) in OUTPUT.items():
        receipt=read(f"receipts/{pr}.txt")
        assert receipt==read(f"sources/{pr}/"+MODES[pr]+"ROOT_REPLAY.txt")
        lines=receipt.decode().splitlines()
        raw=next(x[len("lower-order directed tail "):] for x in lines if x.startswith("lower-order directed tail "))
        row=literal_eval(raw)
        credits=literal_eval(lines[0].split("rebates ")[1])
        assert sum(credits)==credit and gross-credit==net
        assert row== (stock[0],net,stock[1],stock[2],tail-2)
        assert net+sum(stock)+1==tail
        for line,cap in zip(lines[-2:],caps):
            _,_,actual_tail,payment,_=line.split(" ",4)
            assert int(actual_tail)==tail and int(payment)+FIXED==cap
            line_head,last=line.rsplit(" ",1)
            assert int(last)==cap and len(literal_eval(line_head[line_head.index("["):]))==7
        record=new[pr]
        assert [(record["safe"],record["physical"]),record["gross_off"],record["credit"],
                record["net_off"],record["full_tail"]]==[caps,gross,credit,net,tail]
        assert record["integer_denominator"]=="floor(2X)-floor(X)"
        assert record["endpoints"]==["X-sigma","2X-sigma"] and record["moduli"]==["Q","Q_I"]
        assert record["tail_scale"]==10**24 and record["probability_scale"]==SCALE
    best=load("index/best-onsets.json")
    old=load("sources/wave-330/index/best-onsets.json")
    win=best["targeted"].pop("1/1048576")
    old["targeted"].pop("1/1048576")
    assert old==best
    assert [win[k] for k in ("pr","safe","physical","frontier")]==[2571,*OUTPUT["2571"][4],True]
    for pr in ("2564","2572"):
        assert read(f"receipts/{pr}.txt")==read(f"sources/{pr}/ROOT_REPLAY.txt")
    s=read("receipts/2564.txt").decode().splitlines()
    counts=[literal_eval(l.partition(" ")[2])[2] for l in s if l.startswith("EXACT_PHASE_SHEET ")]
    assert sum(counts)==7015559==new["2564"]["excluded_integer_addresses"]
    s=read("receipts/2572.txt").decode().splitlines()
    assert "FULL_SIGNED_PHASE_RANGE 49 23582 23630" in s
    assert sum(l.startswith("LITERAL_LOCAL_POSITIVE_AXIS_NEGATIVE ") for l in s)==2
    text=read("README.md").decode()
    assert all(ord(c)>=32 or c=="\n" for c in text)
    assert r"\lfloor2X\rfloor-\lfloor X\rfloor" in text


def run():
    ways=[
      ("independent",ROOT,"independent.py"),
      ("2571",ROOT,"a303656-stage-L20-ranked/replay_L20_cyclotomic_cofactor.py",".","full","hex"),
      ("2565",ROOT,"a303656-stage-L20-ranked/replay_L20_cofactor_exclusion.py",".","full","hex"),
      ("2564",ROOT/"sources/2564","verify_signed_height_phase.py","D13_fixed_U_weighted_complement.zip"),
      ("2572",ROOT/"sources/2572","verify_inverse_square_axis.py","D13_fixed_U_signed_height_phase.zip"),
    ]
    def exact(case):
        key,cwd,*cmd=case
        assert check_output([executable,"-IB",*cmd],cwd=cwd)==read(f"receipts/{key}.txt"),key
        return key
    with ThreadPoolExecutor(max_workers=4) as pool:
        for key in pool.map(exact,ways):
            print("exact replay",key,flush=True)


if __name__=="__main__":
    args=ArgumentParser()
    args.add_argument("--run",action="store_true")
    options=args.parse_args()
    count=check_manifest()
    check_pins()
    check_ledger()
    print("Wave 331 manifest and pinned receipts verified",count,flush=True)
    if options.run:
        run()
