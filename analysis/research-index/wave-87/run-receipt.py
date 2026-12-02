import sys
from hashlib import sha256
from json import dumps
from pathlib import Path
from subprocess import run
from time import perf_counter

def job(name,argv,cwd="."):
    o=Path(f"receipts/{name}.stdout")
    e=Path(f"receipts/{name}.stderr")
    t=perf_counter()
    with o.open("wb") as out,e.open("wb") as err:
        p=run(argv,cwd=cwd,stdout=out,stderr=err)
    row={"id":name,"argv":[Path(x).name if x.startswith("/tmp/") else x for x in argv],
         "cwd":cwd,"wall_seconds":round(perf_counter()-t,6),"exit_code":p.returncode}
    for f in (o,e):
        row[f.suffix[1:]]={"path":str(f),"sha256":sha256(f.read_bytes()).hexdigest()}
    Path(f"receipts/{name}.json").write_text(dumps(row,indent=2)+"\n")
    print(name,p.returncode,row["wall_seconds"],flush=True)
    return p.returncode

if __name__=="__main__":
    name,cwd,*a=sys.argv[1:]
    sys.exit(job(name,a,cwd))