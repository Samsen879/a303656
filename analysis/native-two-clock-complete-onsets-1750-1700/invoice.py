from pathlib import Path
from hashlib import sha256
import sys

W=Path(sys.argv[1]).resolve()
P=W/"sources/2458/bundle.py"
U=W/"sources/updates"
raw=P.read_bytes()
assert sha256(raw).hexdigest()==(
    "3686a5b169fb06871664b2330dd983adf3eed3f7f34af6cebf322e5c5fc18430")
s=raw.decode().split("\nfor L, Z, i, j, B, safe, tight, ea, ep in cases:",1)[0]

def edit(s,a,b):
    assert s.count(a)==1,a
    return s.replace(a,b,1)

end="    return a, b\n"
s=edit(s,end,r'''    a=edit(a,"    P = [F()]","    R,d=R[I:],d[I:]\n    P = [F()]")
    b=edit(b,"    pools=[]","    Rs,ds=Rs[I:],ds[I:]\n    pools=[]")
    a=edit(a,"1/t**2+1/t","1/t**2+128/t")
    b=edit(b,"1/t**2+1/t","1/t**2+128/t")
    a=edit(a,"    payment = up(","    assert cs<=F(5008291,10**6)\n    assert not EXACT61 or (cs,t)==(F(5008291,10**6),F(41600,45074619))\n    costs[5]+=F(LOW,10**18)\n    payment = up(")
    b=edit(b,"    ticks=[ceilq","    assert cs<=Q(5008291,10**6)\n    assert not EXACT61 or (cs,t)==(Q(5008291,10**6),Q(41600,45074619))\n    ledger[5]+=Q(LOW,10**18)\n    ticks=[ceilq")
'''+end)
s=edit(s,"if ELL == 2**61:","if True:")
s=edit(s,"point = (61 if L == 2048 else 62, Z, i, j, B)",
       "point = (61,Z,i,j,B)")
s=edit(s,'ns["replay"](L == 2048, 0 if L == 2048 else 4096-L)',
       'ns["replay"](True,4096-2*L)')
for before in ("env.update(kernels=kernels,smooth=smooth,prefix=prefix)",
               "kernels=kernels, smooth=smooth, prefix=prefix)"):
    s=edit(s,before,before[:-1]+",I=I,LOW=LOW,EXACT61=EXACT61,SAFE=SAFE)")
tag="'nt.update(smooth=smooth,prefix=prefix)'"
s=edit(s,tag,"'nt.update(smooth=smooth,prefix=prefix,I=I,LOW=LOW,EXACT61=EXACT61)'"
       "+chr(10)+'ns.update(I=I,LOW=LOW,EXACT61=EXACT61)'")

for L,Z,j5,T,I,lows,totals,ea,ep in (
 (1750,35*2**54,12500,2750000000,17,(156131797,100644586),
  (1156957283,943754139),2749764897,2743222589),
 (1700,34*2**54,12500,2800411763,17,(159062551,102533793),
  (1179019571,962281066),2792953735,2800411762),
):
    for ix,(low,total) in enumerate(zip(lows,totals)):
        sys.argv=[str(P),str(U)]
        mark="    line='data = json.loads(read(posterior,"
        filt=("    src=swap(src,'    table = {int(j)',"
              "'    if col.startswith(\"caps_safe\")!="+str(ix==0)
              +": continue'+chr(10)+'    table = {int(j)')\n")
        ss=edit(s,mark,filt+mark)
        ns=dict(__name__="audit",I=I,LOW=low,EXACT61=L==2048,SAFE=ix==0)
        exec(compile(ss,str(P),"exec"),ns)
        ns["window"](L,Z,17500,j5,T,totals[0],totals[1])
