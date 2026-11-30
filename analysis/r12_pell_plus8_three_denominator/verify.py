from math import isqrt

def verify(j,d,coords):
    A,B = 122+533*j,19+83*j
    W = A*A-41*B*B
    x,y,z,w = coords
    assert (x-y)%2==(z-w)%2==0
    assert x*x+z*z+41*(y*y+w*w)==4*d*d*A
    assert x*y+z*w==2*d*d*B
    q = 4*d*d
    r = x*x-z*z-41*(y*y-w*w)
    s = 2*x*z-82*y*w
    assert r%q==s%q==0
    assert (r//q)**2+(s//q)**2==W
    return W,(r//q,s//q)

A,B = 5985,932
assert 4*A//41==583
for H in range(584):
    k = 4*A*H-41*H*H-4*B*B
    assert k<0 or isqrt(k)**2!=k

assert pow(41,6,13)==12 and pow(41,8,17)==16
print(verify(3,1,(30,4,52,8)))
print(verify(11,3,(204,32,244,42)))
