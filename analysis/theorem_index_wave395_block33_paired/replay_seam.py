from argparse import ArgumentParser
from hashlib import sha256
from json import loads
from math import gcd
from pathlib import Path
from subprocess import run

p=ArgumentParser()
p.add_argument("first",type=Path)
p.add_argument("after3001",type=Path)
p.add_argument("from_0b741ed9",type=Path)
p.add_argument("binary",type=Path)
args=p.parse_args()
M=int(loads((args.first/"arithmetic.json").read_bytes())["stock33_hex"],16)
CAP=384*1024**2

def shahex(value):
    return sha256(format(value,"x").encode()).hexdigest()

def numeric(x,step,n,degree,receipt):
    p=run(["prlimit",f"--as={CAP}:{CAP}","--",str(args.binary.resolve())],
          input=f"{M} {x} {step} {n} {degree}\n",
          text=True,capture_output=True,timeout=120,check=True)
    assert not p.stderr
    a,b,last=p.stdout.splitlines()
    groups,rem=divmod(n,degree)
    tag,L,D,G,R,common,digits=last.split()
    value=int(digits,16)
    assert tag=="END" and tuple(map(int,(L,D,G,R,common)))==(n,degree,groups,rem,1)
    assert 0<value<M and gcd(value,M)==1 and digits==receipt["product_hex"]
    assert shahex(value)==receipt["product_sha256"]
    for line,seam,interval in zip((a,b),receipt["seams"],((0,degree),((groups-1)*degree,n)),strict=True):
        tag,lo,hi,hexnum=line.split()
        lo,hi=int(lo),int(hi)
        assert tag=="SEAM" and (lo,hi)==interval
        scalar=1
        for i in range(lo,hi):
            scalar = scalar*(x+i*step)%M
        assert int(hexnum,16)==scalar and shahex(scalar)==seam["product_sha256"]
        assert (seam["first"],seam["last"])==(x+lo*step,x+(hi-1)*step)
    return value

left=loads((args.after3001/"tile-24.json").read_bytes())
right=loads((args.from_0b741ed9/"tile-00.json").read_bytes())
assert left["x_mod17"]==right["x_mod17"]==3
assert left["indices"][1]==right["indices"][0]==738197504
assert left["last"]+left["step"]==right["first"]
for i,r,label in ((24,left,"3007"),(0,right,"3010")):
    x,step,n,degree=(r[k] for k in ("first","step","addresses","degree"))
    primary=numeric(x,step,n,degree,r["primary"])
    product=1
    for j,v in enumerate(r["quarters"]):
        terms=len(range(j,n,4))
        assert j==v["index_mod4"] and terms==v["addresses"]
        factor=numeric(x+j*step,step*4,terms,degree//2,v)
        product=product*factor%M
        print(label,"tile",i,"retile",j,"gcd",gcd(factor,M),"product",shahex(factor),flush=True)
    assert product==primary
    print(label,"tile",i,"primary=all four retiles","gcd",gcd(primary,M),"product",shahex(primary),flush=True)

