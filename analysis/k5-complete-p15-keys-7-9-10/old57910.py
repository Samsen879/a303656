import sys
from hashlib import sha256
from pathlib import Path

path=sys.argv.pop(1)
b=Path(path).read_bytes()
assert sha256(b).hexdigest()=="9b0a7c0a9c7c0d2d42e96ad112fabfbf0b8d39e3e9ac61f61ed0c842bd8fb084"
s=b.decode()
a="    led14.append((anc,q0,h,len(parts),sum(k for q,c,k in chart),"
assert s.count(a)==1
s=s.replace(a,'''    if not isinstance(h,str):
        print("HASHFIX", (anc,q0,h,r.digest(tuple(sorted(P.items())))), flush=True)
'''+a)
exec(compile(s,path,"exec"),{})
