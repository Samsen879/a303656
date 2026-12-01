"""Cross-check the entire class projection with PARI's NUCOMP/NUDUPL."""
from ast import literal_eval
from hashlib import sha256
from pathlib import Path
from subprocess import run

base = Path(__file__).resolve().parent
proc = run(["gp","-fq","-s","64M","class-reference.gp"],cwd=base,
           check=True,capture_output=True,text=True)
assert not proc.stderr, proc.stderr
rows = []
for line in proc.stdout.splitlines():
    a,b,c = literal_eval(line)
    assert b % 2 == 0
    rows.append((a,b//2,c))
assert len(rows) == len(set(rows)) == 243
digest = sha256(repr(sorted(rows)).encode()).hexdigest()
assert digest == "d523e5eda3c3682d159041ff8b3b0907ff4a216e627690d6d38d551a92599b66"
print("PARI exact NUCOMP projection",len(rows),digest)
