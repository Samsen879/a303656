from math import gcd, isqrt, prod

P = 39929
C, rem = divmod(3**540+5**270+7986363-3**113-5**200,441*P)
T = P*C
M = T-isqrt(T)**2
y = 2072952934635086270894065231365460160524961817344215977440181424
z = -26426022805358889314941679985477414359124970748762360781955655
assert rem == 0 and C.bit_length() == 832 and M == y*y+P*z*z

def data(pair):
    s,t = pair
    U,V,W = s*s-P*t*t,2*s*t,s*s+P*t*t
    Y,Z = y*U-P*z*V,z*U+y*V
    return Y,Z,W,P*Z*Z-3*Y*Y

def check(n,e,f):
    s,t = e
    u,v = f
    B,J = s*u-P*t*v,s*v+t*u
    L = (s*v-t*u,s*u+P*t*v,P*z*J-y*B,z*B+y*J)
    Y,Z,W,D = data(e)
    _,_,W1,D1 = data(f)
    c = D*W1**2-D1*W**2
    assert c == 16*P*prod(L)
    assert gcd(n,2*P*M*Y*Z*W*W1) == 1
    g = tuple(gcd(n,l) for l in L)
    assert prod(g) == gcd(n,c)
    return g,L

bounds = (2,1+P,2*P*abs(z)+(P+1)*abs(y),(P+1)*abs(z)+2*abs(y))
h = isqrt((C-1)//max(bounds))
k = isqrt(isqrt(isqrt((C-1)//(16*P*prod(bounds)))))
assert h.bit_length() == 304 and k == 16491855671947

m = isqrt(C)
v = (C+m-1)//m
u = m*v-C
assert gcd(u,v) == 1
g,L = check(C,(m,1),(u,v))
assert all(L) and g == (C,1,1,1) and max(m,u,v).bit_length() == 416

e = (1,2)
for j,f in enumerate(((-2*P,1),(P*z+2*P*y,y-2*P*z),(-y+2*P*z,z+2*y)),1):
    g,L = check(C,e,f)
    assert L[j] == 0 and g == tuple(C if i == j else 1 for i in range(4))

g,L = check(19**2*23**2,e,(77255,53430))
assert all(L) and g == (361,529,1,1)
print('PASS literal and synthetic exact controls; original C remains UNKNOWN')
