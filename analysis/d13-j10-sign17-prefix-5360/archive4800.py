"""Authenticate the complete disjoint signed receipt prefix ending at 4800."""
from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
from pathlib import Path
from runpy import run_path
from types import SimpleNamespace
from zipfile import ZipFile

# The preceding sources and their full cold output are immutable pins.
THIRD="af2a059f8081094fe9f4c6e418f00639287e5f469d49193a844495b71c9449cc"
CERT="3b7779dd41fb37e4698ba9f25fd64dccedfd009dc780b256f08b8e0cc79c735c"
ADJACENT="f72a79631a7d32e23eb3b0710abc6f8a60a9c62ecb77fc2eb7d56873c138e5b1"
AUDIT="a7bf30d1516dbd5e26b9d33833c2a8efd782b31a7fb91315cdda54ac66b4f440"
RUNNER="d4b21fb36bf5ab31bc7e3e6b6b4bcd83636f12153e1943b8877e6bb02000dffd"
ARCHIVE="05e60bbb2692e5e0de89300084767ec853848da9a12be570bc6b098add294adc"
HERE=Path(__file__).resolve()
def sha(raw): return sha256(raw).hexdigest()
assert sha(HERE.with_name("lease17.py").read_bytes())==RUNNER
assert sha(HERE.with_name("archive3440.py").read_bytes())==ARCHIVE
W=run_path(str(HERE.with_name("lease17.py")))
L,P,R=W["L"],W["P"],W["R"]
decode,canonical=W["decode"],W["canonical"]


def check(a):
    assert sha(a.fourth.read_bytes())==THIRD
    with ZipFile(a.fourth) as z:
        manifest=z.read("SHA256SUMS")
        pairs=[x.split("  ",1) for x in manifest.decode().splitlines()]
        names=[n for _,n in pairs]
        assert len(names)==len(set(names)) and sorted(z.namelist())==sorted([*names,"SHA256SUMS"])
        assert all(sha(z.read(n))==h for h,n in pairs)
        for name,path in (("rank.json",a.rank),("sampled_harness.zip",a.sample),
                          ("baseline_ledger.json",a.ledger),("lease17.py",HERE.with_name("lease17.py")),
                          ("archive3440.py",HERE.with_name("archive3440.py"))):
            assert z.read(name)==path.read_bytes()
        raw,plan,source=(z.read(n) for n in ("range_certificate.json","evidence/plan.json","audit_lease17.py"))
        assert (sha(raw),sha(plan),sha(source))==(CERT,ADJACENT,AUDIT)
        scope={"__name__":"pinned_fourth_fold","__file__":str(HERE.with_name("audit_lease17.py"))}
        exec(compile(source,"<pinned fourth fold>","exec"),scope)
        buf=StringIO()
        with redirect_stdout(buf):
            scope["audit"](SimpleNamespace(rank=a.rank,sample=a.sample,ledger=a.ledger,prior=a.prior,second=a.second,
                third=a.third,spools=L["A"]["ZipView"](z,"evidence"),omit=None,predecessor_only=False))
        assert buf.getvalue().encode()==raw
        old,base=decode(raw),decode(plan)
        stage=old["stage"]
        assert (old["key"],old["sealed_ranges"],old["verified_clips"],old["verified_terminal"],
                old["whole_status"],old["whole_gcd"],old["whole_missing_ranges"])==(
            [1,17],[[0,4800]],4800,839353516,"open",None,[[4800,16001]])
        assert stage["plan_sha256"]==ADJACENT and stage["sealed_ranges"]==[[3440,4800]]
        assert stage["packed_reference_clips"]==[3440,4799] and stage["end_control"]["kind"]=="in_receipt"
        row=base["whole_windows"][0]
        assert old["last_included"]==P["named_bounds"](row,4799)
        proof=list(old["archive_authentication"]["authenticated_plans"])
        assert len(proof)==6
        count=0
        for group in proof:
            lo,hi=group["range"]
            assert lo==count<hi
            count=hi
        assert count==3440
        names=sorted(x for x in z.namelist() if x.startswith("evidence/clips/whole-"))
        assert names==[f"evidence/clips/whole-1-17-{i:05d}.json" for i in range(3440,4800)]
        identities=sha256()
        terms=0
        prev=P["named_bounds"](row,3439)
        for i,name in enumerate(names,3440):
            data=z.read(name)
            q=decode(data)["receipt"]
            assert q["clip"]==i and q["key"]==[1,17] and q["plan_sha256"]==ADJACENT
            assert (q["index"],q["u"],q["e"])==P["bounds"](row,i)
            assert q["index"][0]==prev["index"][1]+1
            assert q["e"][0]==prev["e"][1]+base["route"]["exponent_stride"]
            prev=q
            terms+=q["terminal"]
            identities.update(bytes.fromhex(sha(data)))
        assert terms==stage["verified_terminal"] and identities.hexdigest()==stage["receipts_sha256"]
        proof.append(dict(archive="fourth",plan_sha256=ADJACENT,range=[3440,4800],terminal=terms,
                          receipts_sha256=identities.hexdigest()))
        assert sum(q["terminal"] for q in proof)==839353516
        stock,route=(decode(z.read(f"evidence/{k}.json")) for k in ("stocks","signed_route"))
        times=stage["metrics"]["batch_us"]
        assert len(times)==170
        steady=times[1:-1]
        measured=dict(ordinary_batches=len(steady),max_ordinary_batch_us=max(steady),
                      timings_sha256=sha(canonical(steady)),ordinary_clip_ranges=[[3448,4792]],
                      omitted_packed_batch_clips=[3440,4799])
        report=dict(archive_sha256=THIRD,certificate_sha256=CERT,manifest_sha256=sha(manifest),
                    authenticated_plans=proof,range=[0,4800],terminal=839353516,measured=measured)
    return old,base,stock,route,report
