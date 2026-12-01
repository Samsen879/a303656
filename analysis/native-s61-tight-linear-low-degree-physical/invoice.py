from pathlib import Path
from hashlib import sha256
import sys

root = Path(sys.argv[1] if len(sys.argv) > 1 else "a303656-codex-audit/updates/wave-309").resolve()
P = root/"sources/2458/bundle.py"
raw = P.read_bytes()
assert sha256(raw).hexdigest() == (
    "3686a5b169fb06871664b2330dd983adf3eed3f7f34af6cebf322e5c5fc18430"
)
s = raw.decode().split("\nfor L, Z, i, j, B, safe, tight, ea, ep in cases:",1)[0]

def edit(s,a,b):
    assert s.count(a) == 1, a
    return s.replace(a,b,1)

k = "    return a, b\n"
s = edit(s,k,'''    a=edit(a,"    P = [F()]","    R,d=R[13:],d[13:]\\n    P = [F()]")
    b=edit(b,"    pools=[]","    Rs,ds=Rs[13:],ds[13:]\\n    pools=[]")
    a=edit(a,"    payment = up(","    costs[5]+=F(72300716,10**18)\\n    payment = up(")
    b=edit(b,"    ticks=[ceilq","    ledger[5]+=Q(72300716,10**18)\\n    ticks=[ceilq")
    a=edit(a,"1/t**2+1/t","1/t**2+128/t")
    b=edit(b,"1/t**2+1/t","1/t**2+128/t")
'''+k)
k = "    line='data = json.loads(read(posterior,'\n"
s = edit(s,k,'''    src=swap(src,"    table = {int(j)", "    if col.startswith('caps_safe'): continue"+chr(10)+"    table = {int(j)")
'''+k)
sys.argv = [str(P),str(root/"sources/updates")]
exec(compile(s+"\nwindow(2048,2**59,27554,15092,2620000000,0,1016160723)\n",
             str(P),"exec"),{"__name__":"audit"})
