"""Cold-authenticate the six original signed receipt ranges ending at 3440."""
from contextlib import ExitStack, redirect_stdout
from hashlib import sha256
from io import StringIO
from pathlib import Path
from runpy import run_path
from types import SimpleNamespace
from zipfile import ZipFile

THIRD="dada96fc56e315f3b5f30ab61ff264f88fc3478769f28cd3d32f655b3539c316"
CERT="06882cbe34eabca0f1462ad70fda1637eef91b24ec071d63e19611dfbdc8f75b"
ADJACENT="6dfb924bfccea6b19ecc329c7c7b4d3ef1eb488f18f112490eefdc1b1c85ea08"
AUDIT="d45472e573da99834ff2a45b100252c0690ebbd5235c63cd425af098b95d3acb"
RUNNER="b032e35db37449e8673c80203cf3819ac584f1a6cabe481ffaab3d721588256e"
ARCHIVE="b57e69210b79346d4693aee09f093991095485f328d50e3009832a709b16a5ea"
HERE=Path(__file__).resolve()
def sha(x): return sha256(x).hexdigest()
assert sha(HERE.with_name("resume17.py").read_bytes())==RUNNER
assert sha(HERE.with_name("archive17.py").read_bytes())==ARCHIVE
R=run_path(str(HERE.with_name("resume17.py")))
A,P=R["A"],R["P"]
decode,canonical=A["decode"],A["canonical"]
SLICES=(
    ("prior","evidence",0,960),
    ("second","evidence/main",960,1000),
    ("second","evidence/main",1000,1040),
    ("second","evidence/main",1040,2336),
    ("third","evidence/tail",2336,2400),
    ("third","evidence/next",2400,3440),
)


def check(a):
    assert sha(a.third.read_bytes())==THIRD
    with ExitStack() as stack:
        z={k:stack.enter_context(ZipFile(getattr(a,k))) for k in ("prior","second","third")}
        latest=z["third"]
        manifest=latest.read("SHA256SUMS")
        pairs=[x.split("  ",1) for x in manifest.decode().splitlines()]
        names=[n for _,n in pairs]
        assert len(names)==len(set(names)) and sorted(latest.namelist())==sorted([*names,"SHA256SUMS"])
        assert all(sha(latest.read(n))==digest for digest,n in pairs)
        for name,path in (("rank.json",a.rank),("sampled_harness.zip",a.sample),("baseline_ledger.json",a.ledger),
                          ("resume17.py",HERE.with_name("resume17.py")),("archive17.py",HERE.with_name("archive17.py"))):
            assert latest.read(name)==path.read_bytes()
        source=latest.read("audit_resume17.py")
        raw=latest.read("range_certificate.json")
        plan=latest.read("evidence/next/plan.json")
        assert (sha(source),sha(raw),sha(plan))==(AUDIT,CERT,ADJACENT)
        scope={"__name__":"pinned_third_fold","__file__":str(HERE.with_name("audit_resume17.py"))}
        exec(compile(source,"<pinned third fold>","exec"),scope)
        buf=StringIO()
        with redirect_stdout(buf):
            scope["audit"](SimpleNamespace(rank=a.rank,sample=a.sample,ledger=a.ledger,prior=a.prior,second=a.second,
                                           spools=A["ZipView"](latest,"evidence"),omit=None,predecessor_only=False))
        assert buf.getvalue().encode()==raw
        old,base=decode(raw),decode(plan)
        assert (old["key"],old["sealed_ranges"],old["verified_clips"],old["verified_terminal"],
                old["whole_status"],old["whole_gcd"],old["whole_missing_ranges"])==(
            [1,17],[[0,3440]],3440,601539270,"open",None,[[3440,16001]])
        assert old["last_included"]==P["named_bounds"](base["whole_windows"][0],3439)
        second_result=decode(z["second"].read("range_certificate.json"))
        assert second_result["retained_seed_clips"]==40
        assert second_result["main"]["calibration"]["range"]==[1000,1040]
        proof=[]
        count=0
        prev=None
        row=base["whole_windows"][0]
        for owner,folder,lo,hi in SLICES:
            assert lo==count
            raw_plan=z[owner].read(f"{folder}/plan.json")
            ph=sha(raw_plan)
            assert decode(raw_plan)["whole_windows"]==[row]
            identities=sha256()
            terms=0
            for i in range(lo,hi):
                data=z[owner].read(f"{folder}/clips/whole-1-17-{i:05d}.json")
                q=decode(data)["receipt"]
                assert q["clip"]==i and q["key"]==[1,17] and q["plan_sha256"]==ph
                assert (q["index"],q["u"],q["e"])==P["bounds"](row,i)
                if prev:
                    assert prev["index"][1]+1==q["index"][0]
                    assert prev["e"][1]+base["route"]["exponent_stride"]==q["e"][0]
                prev=q
                terms+=q["terminal"]
                identities.update(bytes.fromhex(sha(data)))
            proof.append(dict(archive=owner,plan_sha256=ph,range=[lo,hi],terminal=terms,
                              receipts_sha256=identities.hexdigest()))
            count=hi
        assert count==3440 and sum(q["terminal"] for q in proof)==601539270
        stock,route=(decode(latest.read(f"evidence/{k}.json")) for k in ("stocks","signed_route"))
        tail=old["tail"]["metrics"]["batch_us"]
        recent=old["next"]["metrics"]["batch_us"]
        assert len(tail)==8 and len(recent)==130
        steady=tail[:-1]+recent[1:-1]
        measured=dict(ordinary_batches=len(steady),max_ordinary_batch_us=max(steady),
                      timings_sha256=sha(canonical(steady)),
                      ordinary_clip_ranges=[[2336,2392],[2408,3432]],
                      omitted_packed_batch_clips=[2399,2400,3439])
        report=dict(archive_sha256=THIRD,certificate_sha256=CERT,manifest_sha256=sha(manifest),
                    authenticated_plans=proof,range=[0,3440],terminal=601539270,measured=measured)
    return old,base,stock,route,report
