"""Here: python3 -I -B -S code/lateflat.py 256 768 48 | cmp - code/receipts/lateflat256.txt"""
from pathlib import Path
from fractions import Fraction as F
from math import ceil
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import flatbands as t
from flataudit import sqrtup,schur

def setup(lo,hi,cut):
    assert 256<=lo<hi<=768 and 44<=cut<=54
    t.periods=[(j,a) for j in range(lo,hi) for a in range(t.y(j))]
    t.cuts=(cut,)
def replay(lo,hi,cut):
    setup(lo,hi,cut)
    print('length',len(t.periods),'cuts',cut,'j',lo,hi,flush=True)
    print('high',*t.high(),flush=True)
    for z in ('3/2','5/4','7/4','11/8'):t.run(F(z))
def audit(lo,hi,cut,path):
    setup(lo,hi,cut)
    A,q=t.load(path)
    assert Path(path).read_text().splitlines()[0]==f'length {len(t.periods)} cuts {cut} j {lo} {hi}'
    assert set(A[cut])=={F(s) for s in ('3/2','5/4','7/4','11/8')}
    assert len(q)==27 and all(len(x)==27 for x in A[cut].values())
    r=F()
    for a,u in enumerate(q):
        x,y=t.odd(a)
        r+=sqrtup(F(x*y*(u+min(v[a] for v in A[cut].values())),t.U**3))
    assert r<=schur(cut)
    return ceil(r*10**12)
if __name__=='__main__':replay(*map(int,sys.argv[1:]))
