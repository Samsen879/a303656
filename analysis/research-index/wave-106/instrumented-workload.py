from hashlib import sha256
from pathlib import Path

def load_prefix(path,stop,edits):
    s=Path(path).read_text()
    s=s[:s.index(stop)]
    for old,new in edits:
        assert s.count(old)==1,old
        s=s.replace(old,new)
    ns={}
    exec(compile(s,path,"exec"),ns)
    return ns

raw = load_prefix("sources/pr-1474/six.py","\nq5,S5 = cut",[
    ("control = d==6 and (i,j,a,t)==(0,5,0,24)","control = False"),
])
raw_q,raw_stats=raw["cut"](raw["marks"],raw["rows"])
assert raw_stats==(88919,82408,7906638)
assert raw_q*10**15//1==5012838197
print("Raw baseline without forced edge",raw_stats,"prefix calls",2*raw_stats[2],flush=True)

signed=load_prefix("sources/pr-1475/signed_six.py","\norders = ",[
    ("counts = [0]*4","counts = [0]*4\n    metered = [0,0,0]"),
    ("                sig[eta,key(C)] += 1",
     "                sig[eta,key(C)] += 1\n                metered[0] += 1"),
    ("        for (eta,state),v in sig.items():",
     "        metered[1] += len(sig)\n        for (eta,state),v in sig.items():"),
    ("            counts[1] += len(D)",
     "            counts[1] += len(D)\n            metered[2] += v*len(D)"),
    ("    return (1-ell/b)*c2/(ell*b*b)+c3/(b**3*U), tuple(counts)",
     "    return (1-ell/b)*c2/(ell*b*b)+c3/(b**3*U), tuple(counts), tuple(metered)"),
])
assert (raw["ell"],raw["V"],raw["b"])==(signed["ell"],signed["second"]-1,signed["b"])
q,stats,metered=signed["cut"](signed["marks"],signed["rows"])
assert stats==(82380,5029716,60561277,3196)
assert raw_q==q
print("Signed original score equals raw Fraction",sha256(str(q).encode()).hexdigest(),flush=True)
print("Signed original workload",stats,"eligible endpoints, signatures, multiplicity-expanded reads",metered)
print("Control-only difference",88862-raw_stats[1],7911736-raw_stats[2])
