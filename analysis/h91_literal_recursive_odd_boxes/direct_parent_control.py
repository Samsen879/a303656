from pathlib import Path
from runpy import run_path
from collections import Counter
from math import prod

source=run_path(str(Path(__file__).with_name('h91_first_joint_odd_veto.py')))
C=4717286425139732128469190532704219488585118928429177585666573404
K=172381131111123415571549830850933107620189991
lo,hi=-374054205127,245603549
primes=(10079,161263,1523)
step=prod(primes[1:])
assert lo % step == hi % step == 0
counts=Counter()
good=[]
for z in range(lo,hi+1,step):
    t=C+K*z
    v=tuple(source['v_unit'](t,p)[0] for p in primes)
    counts[v]+=1
    if v[0]==1 and all(e>=5 and e%2 for e in v[1:]):
        good.append(z)
assert sum(counts.values())==1525 and len(good)==1523
assert (good[0],good[1],good.index(0)+1,good[-1])==(-373562998029,-373317394480,1522,245603549)
assert counts=={(1,5,6):1,(1,6,5):1,(1,5,5):1522,(1,5,7):1}
print("independent direct parent census", sorted(counts.items()), len(good))
