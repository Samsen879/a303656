"""Verify the local Wave 266 source pins and optional full D=13 reproduction."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1,sha256
from json import loads
from pathlib import Path
from subprocess import run
from sys import argv,executable

HERE=Path(__file__).resolve().parent
SRC=HERE/"sources"
REC=HERE/"receipts"
PANELS=[
    ((1181,1,1,4), (366824980356,1638400,6197407,2,0),
     "7f00a66c588332e5297e1d3232e707819548b15982624b928ebc5b592895bd42",
     "4e68427eb6582b84dd2bf92db664a8babca6268b2ed5ab083bc811cd44cedc27"),
    ((5301533,1,1,8),(49154658629480,819200,12820727,0,0),
     "e73fd7918fc515b65cae673c3a402af22bd5a37aa1b5b17e54a41817a1746677",None),
    ((5301533,1,5301533,4),(56589443514342964,819200,3253034,12,0),
     "0bbe202dcadd1bcdcc738aecfa4a0869e39d6bb4743fa0c1188905bf28327b22",
     "a851b95126e385b703847b7e5547a9e1219687149a372291b9cccc4898e233e8"),
    ((5301533,956353,1,2),(12017490992887104,819200,814506,0,0),
     "4614c0f633f46a2e78731efa6a2a8a40f4ab0f3061f4449dd272ea99330223ff",None),
    ((5301533,956353,5301533,2),(27670342819478377866,819200,813201,0,0),
     "a22ef20870c84b278ec5ce4505c1f9bbf598dbedf7dc17dbd1553cbb9a1735e4",None)
]


def panel_receipt(args):
    return REC/("2232-"+"-".join(map(str,args))+".txt")


def hashes():
    manifest=loads((HERE/"manifest.json").read_text())
    assert set(manifest)=={p.relative_to(HERE).as_posix() for p in HERE.rglob("*")
                           if p.is_file() and p.name!="manifest.json"}
    for file,digest in manifest.items():
        assert sha256((HERE/file).read_bytes()).hexdigest()==digest,file
    for e in loads((HERE/"source-map.json").read_text()):
        raw=(HERE/e["file"]).read_bytes()
        assert sha256(raw).hexdigest()==e["sha256"]
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==e["sha"]
    raw=(HERE/"README.md").read_bytes()
    assert all(b>=32 or b in (9,10) for b in raw)
    assert all(s in raw for s in (br"\(",br"\gcd",br"\chi",br"\pi"))
    for args,cnt,full,den in PANELS:
        _,counts,line=panel_receipt(args).read_text().splitlines()
        assert tuple(map(int,counts.split()))==args[:3]+cnt
        assert line.split()==[full,den or sha256(b"").hexdigest()]
    print("PASS seals, literal TeX and all five full D=13 ledger digests",flush=True)


def replay(file,receipt,flags=("-I","-B"),extra=()):
    out=run([executable,*flags,str(file),*map(str,extra)],cwd=HERE,capture_output=True,check=True)
    assert out.stdout==receipt.read_bytes(),receipt
    print("PASS",receipt.name,flush=True)


def core():
    for n,file in ((2228,"verify.py"),(2229,"check.py"),(2234,"check.py"),
                   (2231,"check.py"),(2231,"check_glue.py")):
        label={ "check.py":"trace","check_glue.py":"glue" }[file] if n==2231 else ""
        replay(SRC/str(n)/file,REC/(str(n)+("-"+label if label else "")+".txt"))
    replay(SRC/"2230/lattice_join.py",REC/"2230-lattice.txt",("-I","-B","-O"),
           ("--verify",SRC/"2230/fixtures.json"))
    replay(SRC/"2230/shared_wedge.py",REC/"2230-shared.txt",("-B","-O"),
           ("--verify",SRC/"2230/shared_fixture.json"))
    replay(HERE/"independent.py",REC/"independent.txt")


def panels():
    with ThreadPoolExecutor(max_workers=5) as pool:
        jobs=[pool.submit(replay,SRC/"2232/wider13.py",panel_receipt(args),
                          ("-I","-B"),(SRC/"2224/exchange13.py",*args)) for args,*_ in PANELS]
        for j in jobs:
            j.result()
    replay(HERE/"panel-controls.py",REC/"panel-controls.txt")


if __name__=="__main__":
    hashes()
    if "--full" in argv:
        core()
    if "--panels" in argv:
        panels()
