"""Independent coefficient recurrence and uniform constant checks."""
from runpy import run_path
from math import prod, isqrt
src=run_path('h91_first_joint_odd_veto.py')
tools=run_path('h91_reflected_square_products.py')
main=run_path('h91_reflective_squareclass_rank.py')
# f=A+2u, A*u+u*u=4400*x^2. This independently proves each coefficient is integral.
u=[0]
for j in range(1,81):
    u.append(4400*int(j==2)-178*(u[j-1] if j>=1 else 0)
             -(u[j-2] if j>=2 else 0)-sum(u[i]*u[j-i] for i in range(1,j)))
f=[(1,178,1)[j] if j<3 else 0 for j in range(81)]
assert [x+2*y for x,y in zip(f,u)] == tools['coefficients'](80)
for m in range(1,101):
    k0=(19*m+63)//52
    assert 52*k0 >= 19*m+12
    for k in range(m+1,2*m+1):
        assert (k-m)*52*k0 >= m+2+9*k
        assert (k-m)*(2*m+1)>=k
    if m%2==0:
        assert k0<=m//2
for ds in [(0,),(-2,0,2),(-4,-1,1,4),(-3,-2,-1,0,1,2,3)]:
    n=main['uniform_onset'](ds)
    k,d=main['first_error'](tools,src['GAMMA'],ds)
    assert len(ds)<k<=2*len(ds)
    H=tools['trace_grid'](src['GAMMA'],n,ds)
    K=10000**len(ds)*prod(src['W'](tools['pell'](src['GAMMA'],n+j)[1]) for j in ds)
    assert isqrt(K)==H-int(d<0) and isqrt(K)**2<K
print('PASS: integer series via a separate recurrence, uniform constants, odd and singleton supports')
