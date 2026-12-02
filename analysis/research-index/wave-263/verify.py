"""Check seals, authenticate source archives and replay the Wave 263 receipts."""
from hashlib import sha1, sha256
from json import loads
from pathlib import Path
from subprocess import run
from sys import argv, executable
from tarfile import open as tar_open

HERE=Path(__file__).resolve().parent


def check_sources():
    for name, expected in loads((HERE/"manifest.json").read_text()).items():
        assert sha256((HERE/name).read_bytes()).hexdigest()==expected,name
    for row in loads((HERE/"source-map.json").read_text()):
        raw=(HERE/row["file"]).read_bytes()
        assert sha256(raw).hexdigest()==row["sha256"]
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==row["sha"]
    raw=(HERE/"README.md").read_bytes()
    assert all(b>=32 or b in (9,10) for b in raw)
    assert all(s in raw for s in (br"\(",br"\[",br"\gcd",br"\gamma",br"\parallel"))
    p=HERE/"M6-split-cost.tar.gz"
    assert sha256(p.read_bytes()).hexdigest()=="fc652f5039a94f926efa4a3de4c908c449a1d8496d4258c4240f72aaef3e0b14"
    with tar_open(p, "r:gz") as tar:
        members={Path(m.name).name:m for m in tar.getmembers() if m.isfile()}
        assert set(members)=={"split_cost.py","README.txt","replay.txt","SHA256SUMS"}
        for name,m in members.items():
            assert tar.extractfile(m).read()==(HERE/"sources"/"2220"/name).read_bytes()
    print("PASS sealed blobs, M6 byte identity, and literal TeX")


def replay():
    cases=[(2212,"verify_second_cap.py"),(2217,"literal_five13.py"),
           (2218,"check.py"),(2220,"split_cost.py")]
    for n,file in cases:
        outcome=run([executable,"-I","-B",str(HERE/"sources"/str(n)/file)],
                    capture_output=True,check=True)
        assert outcome.stdout==(HERE/"receipts"/f"{n}-original.txt").read_bytes(),n
        print("PASS original",n,flush=True)
    outcome=run([executable,"-I","-B",str(HERE/"independent.py"),"--full"],
                capture_output=True,check=True)
    assert outcome.stdout==(HERE/"receipts"/"independent.txt").read_bytes()
    print(outcome.stdout.decode(),end="")


if __name__=="__main__":
    check_sources()
    if "--full" in argv:
        replay()
