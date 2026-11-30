from math import isqrt

p = 79
def power(D,t,z,n,m):
    a,b = 1,0
    u,v = t*pow(2,-1,m)%m,z*pow(2,-1,m)%m
    for _ in range(n):
        a,b = (a*u+D*b*v)%m,(a*v+b*u)%m
    return a,b

for D,t,z,o in ((93,29,3,5),(77,9,1,8)):
    assert D%8 == 5 and pow(D,39,p) == p-1
    assert t*t-D*z*z == 4
    assert all(isqrt(4+D*j*j)**2 != 4+D*j*j for j in range(1,z))
    assert power(D,t,z,o,p) == (1,0)
    assert all(power(D,t,z,j,p) != (1,0) for j in range(1,o))
    assert power(D,t,z,o,p*p) == (1,70*p)

assert 93%3 == 0 and (-4)%3 == 2
assert 79**2-4 == 77*9**2
assert 127*(-48)-91*(-67) == 1
assert 127**2+91**2+67**2+48**2 == 5*79**2-2
assert 41475**2+5688**2 == 9*79**2*(5*79**2-4)
print("field 93 excluded, field 77 ambient control verified")

