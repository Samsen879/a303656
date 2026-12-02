import json, os,sys
from hashlib import sha256
from pathlib import Path
from subprocess import run
from time import perf_counter
name,*argv=sys.argv[1:]
out=Path("receipts")/(name+".stdout")
err=Path("receipts")/(name+".stderr")
start=perf_counter()
with out.open("wb") as f,err.open("wb") as g:
    proc=run(argv,stdout=f,stderr=g,env={**os.environ,"OPENBLAS_NUM_THREADS":"1","OMP_NUM_THREADS":"1"})
row={"argv":argv,"exit_code":proc.returncode,"wall_seconds":round(perf_counter()-start,6)}
for p in (out,err):
    row[p.suffix[1:]]={"path":str(p),"sha256":sha256(p.read_bytes()).hexdigest()}
(Path("receipts")/(name+".json")).write_text(json.dumps(row,indent=2)+"\n")
print(name,proc.returncode,row["wall_seconds"])
sys.exit(proc.returncode)