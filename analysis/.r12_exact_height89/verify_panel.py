from height89 import N, PANEL, verify
from window77 import panel
from cut87 import join
from plan88 import extract, optimize

L,S,D,F,(A,B,Q),visible = verify()
R = panel()
assert len(R)==8059
published = tuple(sorted({p for z in S for p,e in D[z].items()
                          if p%4==3 and e%2 and p in R}))
assert published==visible and all(R[p][0]==p for p in visible)
assert not ({3,59,83,139,383,5231,22943}&R.keys())
w = (1,)*len(F)
r,e,_ = extract(A,B,Q,w)
for b,expect in ((0,12),(1,0)):
    cost,k,P = optimize(r,e,b)
    blocks = tuple(tuple(j for j in range(2) if C>>j&1) for C in P)
    cap,info,_ = join(A,B,Q,w,blocks)
    assert (cap,cost,info[5],len(info[4]))==(10,expect,expect,b)
print('PASS inherited 8059-row parity membership and R87/R88 counts')
