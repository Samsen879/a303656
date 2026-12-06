from math import gcd

W = ((1,1,1), (1,1,-1), (1,1,1), (1,-1,1))

def dot(u, v):
    return sum(x*y for x, y in zip(u, v))

def qm(q, r):
    a,x,y,z = q
    b,u,v,w = r
    return (a*b-x*u-y*v-z*w, a*u+x*b+y*w-z*v,
            a*v+y*b+z*u-x*w, a*w+z*b+x*v-y*u)

q = (1,0,0,0)
for h in W:
    q = qm((0,*h), q)
assert q == (5,4,6,2)

def step(a, b):
    return 5*a-28*b, 2*a+5*b

C, rem = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
assert rem == 0 and C.bit_length() == 832 and gcd(C, 6) == 1
assert 81**131 <= 14*C < 81**132
a,b,S,F = 1,0,1,1
for m in range(1,132):
    a,b = step(a,b)
    a,b = a%C,b%C
    S = S*a%C
    F = F*(a*a+10*b*b)%C
assert gcd(C,S) == gcd(C,F) == 1
print("literal", 131, gcd(C,S), gcd(C,F))

a,b = step(5,2)
assert (a,b) == (-31,20) and a*a+10*b*b == 11**2*41
for v,D,p in (((7513,-73984,4488),5550219569,41),
              ((538529,244,192),290013580241,11)):
    assert dot(v,v) == D and gcd(*v) == 1 and D%24 == 17
    u = v
    for h in W+W:
        k,r = divmod(dot(u,h),3)
        assert r == 0
        u = tuple(x-2*k*y for x,y in zip(u,h))
    assert dot(u,u) == D
    assert gcd(D,v[1]+u[1],v[2]+u[2]) == p
    assert (a*b)%p and D%(p*p)
    print("control", D, p, D%(p*p))

assert 5550219569 == 7513**2+74120**2
assert 290013580241%121 == 33
