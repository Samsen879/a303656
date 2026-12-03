"""Independent brute care of toy signed arithmetic forests."""
from math import lcm,prod
from runpy import run_path
G=run_path('h91_finite_crt_tree.py')
star=[[(1,0,1),(-1,0,7),(1,0,49)],[(1,0,1),(-1,1,7),(1,1,343)],[(1,0,1),(-1,6,7),(1,13,49)]]
chain=[[(2,0,1),(-1,1,3),(1,1,9)],
       [(1,0,1),(-2,1,15),(1,10,25)],
       [(1,0,1),(-1,1,5),(1,1,125)]]
disconnected=[[(2,0,1),(-1,1,2)],[(1,1,9),(-1,1,27)],[(1,0,1)]]
for t in (star,chain,disconnected):
    expected_m=lcm(*(m for row in t for _,_,m in row))
    expected=sum(prod(sum(c for c,a,m in row if x%m==a%m) for row in t)
                 for x in range(expected_m))
    observed_m,got,operations=G['forest_count'](t)
    assert (observed_m,got)==(expected_m,expected) and operations>0
try:
    G['forest_count']([[(1,0,15),(2,3,15)],[(1,0,15)]])
except AssertionError as e:
    assert 'not a forest' in str(e)
else:
    raise AssertionError('cyclic input cannot use the forest routine')
print('PASS: exact signed star, chain and disconnected CRT, and correct cycle rejection')
