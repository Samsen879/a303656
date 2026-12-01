"""Verify the exact Wave 265 source and receipt bundle."""
from hashlib import sha1,sha256
from json import loads
from pathlib import Path
from subprocess import run
from sys import argv,executable

HERE=Path(__file__).resolve().parent


def hashes():
    m=loads((HERE/"manifest.json").read_text())
    assert set(m)=={p.relative_to(HERE).as_posix() for p in HERE.rglob("*")
                    if p.is_file() and p.name!="manifest.json"}
    for p,digest in m.items():
        assert sha256((HERE/p).read_bytes()).hexdigest()==digest,p
    for row in loads((HERE/"source-map.json").read_text()):
        raw=(HERE/row["file"]).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==row["sha"]
        assert sha256(raw).hexdigest()==row["sha256"]
    raw=(HERE/"README.md").read_bytes()
    assert all(b>=32 or b in (9,10) for b in raw)
    assert all(s in raw for s in (br"\(",br"\mathbb",br"\theta",br"\sqrt"))
    print("PASS source blobs, seals and literal TeX",flush=True)


def replay():
    jobs=[("sources/2225/check.py","2225-original.txt",()),
          ("sources/2226/check.py","2226-original.txt",()),
          ("sources/2227/rank_runs.py","2227-original.txt",("-O",)),
          ("sources/2223/verify.py","2223-original.txt",()),
          ("independent.py","independent.txt",())]
    for p,receipt,extra in jobs:
        cmd=[executable,"-I","-B",*extra,str(HERE/p)]
        got=run(cmd,cwd=HERE,capture_output=True,check=True).stdout
        assert got==(HERE/"receipts"/receipt).read_bytes(),receipt
        print("PASS",receipt,flush=True)
    assert (HERE/"receipts/2227-original.txt").read_bytes()==(HERE/"sources/2227/replay.txt").read_bytes()


if __name__=="__main__":
    hashes()
    if "--full" in argv:
        replay()
