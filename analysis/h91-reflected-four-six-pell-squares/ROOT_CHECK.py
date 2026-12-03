"""Independent integer trace and symmetric offset checks."""
import runpy
from math import isqrt, prod
h = runpy.run_path('h91_reflected_square_products.py')
s = runpy.run_path('h91_first_joint_odd_veto.py')
g = s['GAMMA']
x = 2*(g[0]*g[0]+250*g[1]*g[1])
def traces(k):
    z = [2,x]
    for j in range(2,k+1):
        z.append(x*z[-1]-z[-2])
    return z
for n, offsets in [(13,(-2,0,0,2)),(17,(-3,-1,1,3)),
                   (23,(-3,-2,0,0,2,3)),(37,(-5,-2,0,0,2,5))]:
    T=traces(2*(n+max(offsets)))
    target=prod(T[2*(n+d)]+356*T[n+d]+49286 for d in offsets)
    direct=10000**len(offsets)*prod(s['W'](h['pell'](g,n+d)[1]) for d in offsets)
    assert direct==target
    H=h['trace_grid'](g,n,offsets)
    assert isqrt(target)==H-int(len(offsets)==4)
    assert isqrt(target)**2<target
print("PASS: independent trace recurrence and four signed integer brackets")
