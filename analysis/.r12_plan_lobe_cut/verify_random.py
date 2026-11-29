from random import Random
from plan88 import optimize, by_deletion, partitions, evaluate

rng = Random(88)
for _ in range(400):
    k = rng.randrange(7)
    r = tuple(rng.randrange(1,5) for _ in range(k))
    live = sum(1<<j for j,t in enumerate(r) if t>1)
    E = tuple(tuple(rng.randrange(1<<k)&live for i in range(rng.randrange(12)))
              for j in range(2))
    b = rng.randrange(5)
    z = min(evaluate(r,E,P) for P in partitions(k) if evaluate(r,E,P)[1]<=b)
    assert optimize(r,E,b)[:2]==by_deletion(r,E,b)[:2]==z
assert optimize((3,3),((3,3,1,2),(1,2)),1)[:2]==(9,0)
assert optimize((3,3,3),((7,1,2,4),(1,2,4)),1)[:2]==(9,1)
print('PASS 400 exhaustive partition comparisons and multiplicity controls')
