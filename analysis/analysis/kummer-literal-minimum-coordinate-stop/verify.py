from math import gcd, isqrt
from hashlib import sha256

C,r = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert r==0 and C.bit_length()==832
assert sha256(str(C).encode()).hexdigest()==(
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2"
)

c = 2370
N = C-c*c
r = pow(2,(N-1)//4,N)
assert r*r%N==N-1
u,a = N,r
while a*a>N:
    u,a = a,u%a
b = isqrt(N-a*a)
assert 0<c<b<a and a*a+b*b+c*c==C

p = 7723838042987812902550615814808732960249502072336981691497209
q = 5518806059006088613220206967881067321737878389755331539167343
D = 2806474385268927406009174775046566925121225297437467744383806
e = abs(q*a-p*b)
assert gcd(p,q)==1 and D<q and D.bit_length()==201
assert D==(b-1)//(e+2*c*q) and D*(e+2*c*q)<b
assert 221**25<=D<221**26 and 39929**13<=D<39929**14

def flip(v,i,j,h,k):
    n = h*h+k*k
    x,y = v[i],v[j]
    # Verify exact Gaussian division before flipping the factor.
    assert (h*x+k*y)%n==(h*y-k*x)%n==0
    A = (h*h-k*k)*x+2*h*k*y
    B = (h*h-k*k)*y-2*h*k*x
    assert A%n==B%n==0
    w = list(v)
    w[i],w[j] = A//n,B//n
    assert sum(z*z for z in w)==sum(z*z for z in v)
    return tuple(w)

def minimum(v):
    return min(map(abs,v))

v = (a,b,c)
w = flip(v,0,2,14,5)
z = flip(w,0,1,4,-1)
assert 2370<minimum(z)<minimum(w)
assert minimum(w).bit_length()==minimum(z).bit_length()==415
assert 221*17==3757<=D

s = (12,21,1)
assert all(isqrt(586-x*x)**2!=586-x*x for x in s)
assert flip(s,1,2,3,2)==(12,9,-19)
assert flip((12,19,9),0,2,2,-1)==(0,19,15)
assert sum(x*x for x in s)==19**2+15**2==586
print("Certified denominator bound:", D)
print("Native minima:", minimum(v), minimum(w), minimum(z))
