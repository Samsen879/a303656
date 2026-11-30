from hashlib import sha256
from pathlib import Path
from runpy import run_path
path=Path("components.py")
assert sha256(path.read_bytes()).hexdigest()=="7b108656d4e88a1e5e6aa019fe6cd0df460a8617b50cddf96ddc904d3c74c1a2"
globals().update({k:v for k,v in run_path(str(path)).items() if not k.startswith("__")})
import numpy as np
from hashlib import sha256
from itertools import combinations
from math import comb

assert H == 10**12
assert digest(roots_log) == (
    "24f8fbebc48ace5bfd5039f3df403ef8ddb58f1c1a8ad6ce81b346d8da756f3a")
assert digest([(C,sorted(U.items())) for C,U in components]) == (
    "b89395ad4881b092623ffd57f3f6491b3316b164d52c72493d1119daad8d68d3")

root = {p:(T,S) for p,(T,S,_) in roots_log}
I,T,A = np.array([(i,T,s) for i,(C,_) in enumerate(components)
                  for p in C for T,S in [root[p]] for s in S],
                 dtype=np.int64).T
assert int(max(T))**4 < 2**63
inv = np.zeros((len(T),len(T)),dtype=np.int64)
pairs = []
for i,j in combinations(range(len(T)),2):
    if I[i] != I[j]:
        inv[i,j] = pow(int(T[i]),-1,int(T[j]))
        inv[j,i] = pow(int(T[j]),-1,int(T[i]))
        pairs.append((i,j))

X,Y = np.array(pairs,dtype=np.int64).T
starts = np.searchsorted(I[X],np.arange(1,len(components)+1))
runs = []
for i,j in pairs:
    a,m = join(int(A[i]),int(T[i]),int(A[j]),int(T[j]))
    q = starts[I[j]]
    x,y = X[q:],Y[q:]
    tx,ty = T[x],T[y]
    u = (A[x]-a)*(inv[i,x]*inv[j,x]%tx)%tx
    v = (A[y]-a)*(inv[i,y]*inv[j,y]%ty)%ty
    r = a+m*(u+tx*((v-u)*inv[x,y]%ty))
    keep = r < H
    if not np.any(keep):
        continue
    r,step = r[keep],(m*tx*ty)[keep]
    n = (H-1-r)//step+1
    if max(n) == 1:
        runs.append(r)
    else:
        j0 = np.arange(n.sum())-np.repeat(np.cumsum(n)-n,n)
        runs.append(np.repeat(r,n)+j0*np.repeat(step,n))

assert sum(map(len,runs)) == 6809847
xs = np.unique(np.concatenate(runs))
del runs
assert len(xs) == 6308807
assert sha256(xs.astype("<i8").tobytes()).hexdigest() == (
    "1e91a6e975fd49e22b703e48ae759a4b5f7ecf952060044f8a98ad88cc945778")

t = np.zeros(len(xs),dtype=np.int16)
for C,_ in components:
    seen = np.zeros(len(xs),dtype=bool)
    for p in C:
        T,S = root[p]
        lookup = np.zeros(T,dtype=bool)
        lookup[S] = True
        idx = np.flatnonzero(lookup[xs%T]&~seen)
        if not len(idx):
            continue
        z = xs[idx]
        b = np.zeros(len(idx),dtype=np.int16)
        for a,m,c in rows[p]:
            if a < H:
                b += c*((z%m==a) if m<H else (z==a))
        assert b.min() >= 0 and b.max() <= 1
        seen[idx] = b.astype(bool)
    t += seen

h = np.bincount(t).tolist()
assert h == [0,0,3,8636,6180347,118039,1759,22,1]
assert int(xs[t.argmax()]) == 648098657296
assert sum(c*comb(j,4) for j,c in enumerate(h)) == 6797767
D = sum(h[j]*comb(j-1,3) for j in range(4,9))
assert 119400674755-D == 119394004187
print("exact union",119400674755-D,"maximum multiplicity",max(i for i,x in enumerate(h) if x))
