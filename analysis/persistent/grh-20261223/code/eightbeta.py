"""Here, after bash code/sign10.sh 7: python3 -I -B -S code/eightbeta.py"""
import sys
from hashlib import sha256
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from sign10 import read,locate,boundary
source=locate(7)
expected=Path('code/receipts/auxcheck7.txt').read_text().splitlines()[0].split()[1]
assert sha256(source.read_bytes()).hexdigest()==expected
lines=Path('code/receipts/aux7.txt').read_text().splitlines()
rr=lines[1].split()[1:]
rate=dict(zip(*[iter(map(int,rr))]*2))
beta=[550]*128
T=0;proof=[]
for p,h,m,L,_ in read(source):
    assert len(L)==128 and rate[boundary(p)]==rate[boundary(h)]
    T+=m*rate[boundary(p)]
    proof.append((T,L))
    if T:beta=[min(x,y*10**6//T) for x,y in zip(beta,L)]
assert len(proof)==1398 and max(beta)==550 and min(beta)>=0
for k,v in enumerate(beta):
    assert all(v*w<=y[k]*10**6 for w,y in proof)
    print(k,v)
