"""Authenticate both signed predecessor archives without changing or rescanning them."""
from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
from pathlib import Path, PurePosixPath
from runpy import run_path
from types import SimpleNamespace
from zipfile import ZipFile

SECOND = "c21ab37df327e94c4cf96954893d7c135ff7d7b14c841c0f446e7a28beb354e9"
CERT = "6ff04fde950745938cd6612b8390a05f84964df3da513a703901a0ca105d6cb2"
PLAN = "e54bd19947d0fefa3040b5444ee968a30cd4d01e63fb49f5bbc03d017ef1a765"
AUDITOR = "e84acfbf1b98793498a5d69df49b6798d6c2a967c369bdf4222e5d6a7f4e963b"
RUNNER = "e85cdbc50573f8c8f119b3370b8547bfeeb60e208cf40cefcd3ae0e185da306f"


def sha(x):
    return sha256(x).hexdigest()


HERE = Path(__file__).resolve()
assert sha(HERE.with_name("continue17.py").read_bytes()) == RUNNER
C = run_path(str(HERE.with_name("continue17.py")))
P = C["P"]
decode,canonical = P["decode"],P["canonical"]


class ZipView:
    def __init__(self,z,path=PurePosixPath(".")):
        self.z,self.path = z,PurePosixPath(path)

    def __truediv__(self,name):
        return ZipView(self.z,self.path/name)

    @property
    def parent(self):
        return ZipView(self.z,self.path.parent)

    @property
    def name(self):
        return self.path.name

    def read_bytes(self):
        return self.z.read(self.path.as_posix())

    def is_file(self):
        return self.path.as_posix() in self.z.namelist()

    def rglob(self,pattern):
        for name in self.z.namelist():
            p=PurePosixPath(name)
            if p.is_relative_to(self.path) and p.name and PurePosixPath(p.name).match(pattern):
                yield ZipView(self.z,p)

    def glob(self,pattern):
        for member in self.rglob(pattern):
            if member.path.parent == self.path:
                yield member


def check(a):
    assert sha(a.second.read_bytes()) == SECOND
    with ZipFile(a.second) as z:
        manifest = z.read("SHA256SUMS")
        entries = [line.split("  ",1) for line in manifest.decode().splitlines()]
        names = [n for _,n in entries]
        assert len(names)==len(set(names)) and sorted(z.namelist())==sorted([*names,"SHA256SUMS"])
        assert all(sha(z.read(n))==h for h,n in entries)
        for archive, local in (("rank.json",a.rank),("sampled_harness.zip",a.sample),("baseline_ledger.json",a.ledger),
                               ("continue17.py",HERE.with_name("continue17.py"))):
            assert z.read(archive)==local.read_bytes()
        raw = z.read("range_certificate.json")
        plan_raw = z.read("evidence/main/plan.json")
        source = z.read("audit_continue17.py")
        assert (sha(raw),sha(plan_raw),sha(source)) == (CERT,PLAN,AUDITOR)
        old, frozen = decode(raw), decode(plan_raw)
        assert old["key"]==[1,17] and old["phase"]==10 and old["sealed_ranges"]==[[0,2336]]
        assert old["verified_clips"]==2336 and old["verified_terminal"]==408487809
        assert old["whole_gcd"] is None and old["whole_missing_ranges"]==[[2336,16001]]
        assert old["main"]["plan_sha256"]==PLAN and old["main"]["sealed_ranges"]==[[960,2336]]
        assert frozen["clip_ranges"]==[[960,2400]] and frozen["packed_reference_clips"]==[960,2399]
        audit = {"__name__":"pinned_second_audit","__file__":str(HERE.with_name("audit_continue17.py"))}
        exec(compile(source,"<pinned second audit>","exec"),audit)
        replay = StringIO()
        with redirect_stdout(replay):
            audit["audit"](SimpleNamespace(rank=a.rank,sample=a.sample,ledger=a.ledger,prior=a.prior,
                                           spools=ZipView(z,"evidence"),omit=None,predecessor_only=False))
        assert replay.getvalue().encode()==raw
        receipt_list = []
        for i in range(960,2336):
            data = z.read(f"evidence/main/clips/whole-1-17-{i:05d}.json")
            assert decode(data)["receipt"]["plan_sha256"]==PLAN
            receipt_list.append([i,sha(data)])
        h=sha256()
        for _,digest in receipt_list:
            h.update(bytes.fromhex(digest))
        assert h.hexdigest()==old["main"]["receipts_sha256"]
        proof = dict(archive_sha256=SECOND,certificate_sha256=CERT,plan_sha256=PLAN,
                     archive_manifest_sha256=sha(manifest),archived_range=[960,2336],
                     archived_receipts=len(receipt_list),archived_terminal=old["main"]["verified_terminal"],
                     archived_receipts_sha256=h.hexdigest(),receipt_index_sha256=sha(canonical(receipt_list)),
                     cumulative_range=[0,2336],cumulative_terminal=408487809)
        stock = decode(z.read("evidence/main/stocks.json"))
        route = decode(z.read("evidence/main/signed_route.json"))
    return old,frozen,proof,route,stock
