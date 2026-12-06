from gate import detect_jac, solver, addcols, enumerate_gate
from pathlib import Path
from hashlib import sha256
from json import loads
import sys

def main(src):
    src=Path(src).resolve()
    for n,h in [('ramified.py','277f20025fb32d7680c535985fa05588c589bcbc7a845840b0ed08a2f75b0d40'),
                ('final_cpp_canonical.json','9c630bd0d81a8ca9bcf25b1dc37384b2e4f58d2fcdf0056aee3e14ca3ed4c463')]:
        assert sha256((src/n).read_bytes()).hexdigest()==h
    sys.path.insert(0,str(src))
    from ramified import residual,k
    rows,_=loads((src/'final_cpp_canonical.json').read_text())[7]
    flat=[x for row in rows for x in row[1:]]
    idx=next(i for i,x in enumerate(flat) if x)
    def F(t,m):
        x=[[k[j]]+t[8*j:8*j+8] for j in range(4)]
        return residual(x,m,twist=1)+[(t[idx]-flat[idx])%m]
    p=11
    J=detect_jac(F,flat,p)
    S,K,W,r=solver(J,len(flat),p)
    one=S([-q//p for q in F(flat,p**2)])
    assert one is not None and len(K)==5
    start=[x+p*y for x,y in zip(flat,one)]
    for t in ((3,0,1,0,1),(0,0,7,0,0)):
        x=addcols(start,K,t,p)
        cnt,info=enumerate_gate(F,x,p)
        print(t,cnt,info,flush=True)
        if t[0]==3: assert cnt==0 and info[:3]==(5,0,5) and any(c and not l and not h for _,c,l,h in info[-1])
        else: assert cnt==0 and info is None
    print("PASS original two parent controls, no wider lifting claim")
if __name__=='__main__':main(sys.argv[1])
