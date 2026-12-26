#!/usr/bin/env python3
"""Replay here, separately: python3 -I -B -S code/twin_replay.py exterior  (also ordinary, excess, check)."""
from fractions import Fraction as F
from hashlib import sha256
import os
from pathlib import Path
import resource
import subprocess as sp
import sys
from time import monotonic
from zipfile import ZipFile

HERE = Path(__file__).resolve().parents[1]
SOURCE = HERE.parent / "n-tail-20261213" / "code"
TMP = HERE / ".work.tmp" / "contrast"
RECEIPTS = SOURCE / "receipts"
ARCHIVE = HERE.parents[1]/"wave4"/"rounds/R01/S1-A-D-CRIT/code/replay.zip"
PIN = "7dbbd952a6e4570be6f6a726dd9fe1d0018d8a50faecf5f91a573a1123d522ec"
JOBS = {
    "exterior": [("whole10",3,10**7),("ex400",10**7,4*10**8)],
    "ordinary": [("ordinary15",15,6,40000,200000000)],
    "excess": [("res1000",400000000,1000000000)],
}


def compare(stem):
    path = TMP/(stem+".txt")
    got = path.read_bytes()
    assert got == (RECEIPTS/path.name).read_bytes()
    print(stem, "exact",sha256(got).hexdigest(),flush=True)


def replay(job):
    start = monotonic()
    program = TMP/job
    cmd = ["g++","-std=c++17","-O3","-Wall","-Wextra",SOURCE/(job+".cpp")]
    if job == "ordinary":
        cmd += ["-lgmpxx","-lgmp"]
    sp.run(cmd+["-o",program],check=True, timeout=120)
    for stem,*params in JOBS[job]:
        print("start",job,params,flush=True)
        with (TMP/(stem+".txt")).open("wb") as fp:
            sp.run([program, *map(str,params)], stdout=fp, check=True,
                   timeout=9000-(monotonic()-start))
        compare(stem)
        print("elapsed",round(monotonic()-start,2),flush=True)
    print("peak KiB",resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss,flush=True)


def check():
    for rows in JOBS.values():
        for stem,*_ in rows:
            compare(stem)
    assert sha256(ARCHIVE.read_bytes()).hexdigest() == PIN
    with ZipFile(ARCHIVE) as z:
        receipt = z.read("receipts/refined_cap.json")
    (TMP/"refined_cap.json").write_bytes(receipt)
    print("refined_cap receipt",sha256(receipt).hexdigest(),flush=True)
    for script,args in [
        ("ordinary_check.py",[TMP/"ordinary",TMP,TMP/"whole10.txt",
                              TMP/"ex400.txt",TMP/"ordinary15.txt"]),
        ("excess_test.py",[RECEIPTS/"native200.csv", TMP/"excess", TMP/"res1000.txt"]),
    ]:
        sp.run([sys.executable,"-I","-B","-S",SOURCE/script,*args],check=True, timeout=900)
    # X >= 1024 in (G4). exp(-X^3/8)<=128/X^6 by the second Taylor term.
    x = 1024
    assert F(25,16)*(F(128,x**6)+F(100,x**4)) < F(1,10**8)
    assert F(976,1000)**2 > F(9522,10000)
    assert (F(976,1000)+F(1,10**4))**2 < F(953,1000)
    print("combined bound <0.953 PASS")


if __name__ == "__main__":
    assert __debug__ and len(sys.argv) == 2
    TMP.mkdir(parents=True,exist_ok=True)
    os.environ.update(TMPDIR=str(TMP),OPENBLAS_NUM_THREADS="1",OMP_NUM_THREADS="1")
    cap = 4600 if sys.argv[1] in ('check','excess') else 3300
    resource.setrlimit(resource.RLIMIT_AS,(cap*2**20,cap*2**20))
    if sys.argv[1] == "check":
        check()
    else:
        assert sys.argv[1] in JOBS
        replay(sys.argv[1])
