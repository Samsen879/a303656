"""Independent bounded scalar versus Gaussian-norm checks on literal small integers."""
from math import isqrt
from runpy import run_path
source=run_path('h91_oriented_relative_norm.py')
data=run_path('h91_first_joint_odd_veto.py')
found, missed, multiple_five=0,0,0
for z in range(0,42,2):
    W=100*z**4+36*z*z+5
    if W%11==0:
        continue
    values={x*x for x in range(isqrt(W)+1)}
    gaussian=any(W-x in values for x in values)
    A=50*z*z+9
    upper=(isqrt(10000*W)-2*A)//11
    recovered=None
    for R in range(2,upper+1,8):
        delta=11*R*R+4*A*R-16
        D=isqrt(delta)
        if D*D==delta:
            assert (11*R+2*A)**2<=10000*W
            _,_,p=source['recover'](data['W'],z,R,-D)
            assert sum(x*x for x in p)==W
            recovered=R
            multiple_five+=int(R%5==0)
            break
    assert gaussian==(recovered is not None)
    found+=gaussian
    missed+=not gaussian
assert found>2 and missed>2 and multiple_five
for j in range(1,501):
    C=44*j**4+72*j*j-16
    assert 0<C<40*j*(3*j**3)+1
print(f'PASS: {found} positive and {missed} negative literal small cases, {multiple_five} first R divisible by 5')
