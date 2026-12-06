"""Replay the 26 sextic examples using the independently frozen third-lift inputs."""
from hashlib import sha256
from json import loads
from pathlib import Path
import sys

from fourth_lift import fourth_lift

def run(src):
    src=Path(src).resolve()
    for name,digest in (
        ("ramified.py","277f20025fb32d7680c535985fa05588c589bcbc7a845840b0ed08a2f75b0d40"),
        ("final_cpp_canonical.json","9c630bd0d81a8ca9bcf25b1dc37384b2e4f58d2fcdf0056aee3e14ca3ed4c463"),
    ):
        assert sha256((src/name).read_bytes()).hexdigest()==digest,name
    sys.path.insert(0,str(src))
    from ramified import residual,k
    rows_catalog=loads((src/"final_cpp_canonical.json").read_text())
    ids=[i for i,(rows,_) in enumerate(rows_catalog)
         if max(j for row in rows for j,x in enumerate(row) if x)==6]
    assert len(ids)==26
    n2=n3=n4=m4=0
    for i in ids:
        rows,_=rows_catalog[i]
        flat=[x for y in rows for x in y[1:]]
        z=next(j for j,x in enumerate(flat) if x)
        def F(t,m):
            x=[[k[j]]+t[8*j:8*j+8] for j in range(4)]
            return residual(x,m,twist=1)+[(t[z]-flat[z])%m]
        a,b,c,ranks=fourth_lift(F,flat,11)
        n2+=a;n3+=b;n4+=c;m4+=sum(ranks.values())
        print(i,a,b,c,ranks,flush=True)
    result=(n2,n3,n4,m4)
    assert result==(2085556,35147568282046,1008159733697150122,22912),result
    print("PASS",result)

if __name__=="__main__":
    run(sys.argv[1])
