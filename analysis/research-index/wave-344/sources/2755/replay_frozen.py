"""Replay the original frozen workspace scalers read-only, with an audit hook."""
import builtins
import sys
from hashlib import sha256
from math import ceil, floor
from pathlib import Path

root = Path(sys.argv[1]).resolve()
path = root/"a303656-stage-L20-ranked/replay_signed_bonferroni.py"
src = path.read_bytes()
assert sha256(src).hexdigest()=="a6e9f1087eae97fea97db73e15ae2d0d317b23a539aa564f80d2bf7b14c021ab"
seen = set()

def record(rows, cs, t, test):
    v = (floor((sum(rows)-rows[5])*10**24), floor(rows[5]*10**24), ceil(rows[5]*10**18),
         str(cs), str(t), ceil(test*10**9))
    seen.add(v)

compile_original = builtins.compile
def instrument(source, filename, mode, *args, **kw):
    if isinstance(source,str):
        lines = source.splitlines(keepends=True)
        for i,line in enumerate(lines):
            s=line.lstrip()
            for name,prefix in (("costs","costs[5]+=F(LOW+"),("ledger","ledger[5]+=Q(LOW+")):
                if s.startswith(prefix):
                    pre=line[:len(line)-len(s)]
                    call=f"__import__('builtins')._record2646({name},cs,t,Dtest if 'Dtest' in locals() else test)"
                    lines[i]=pre+call+"\n"+line
        source="".join(lines)
    return compile_original(source,filename,mode,*args,**kw)

builtins._record2646 = record
builtins.compile = instrument
try:
    sys.argv = [str(path),str(root),"full","hex"]
    exec(compile_original(src,str(path),"exec"),{"__name__":"__main__","__file__":str(path)})
finally:
    builtins.compile = compile_original
    del builtins._record2646

assert seen == {
    (203071536744564821325954, hraw, ticks, "3526063/1000000", "41600/31734567", 827265635)
    for hraw,ticks in ((42622967564303246700,42622967564304),
                       (32301015126979087605,32301015126980))
}
for item in sorted(seen):
    print("INTERFACE", *item)
