from math import gcd, isqrt
from hashlib import sha256
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def cross(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def div(v,d):
    assert all(x%d==0 for x in v)
    return tuple(x//d for x in v)
def gate(v,m,J):
    a,b=-v[0]%m,v[2]%m
    assert gcd(m,a*a+b*b)==1
    for _ in range(J): a,b=(a*a-b*b)%m,2*a*b%m
    return gcd(m,b),sha256(f'{a},{b}'.encode()).hexdigest()
C,rem=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert rem==0 and C.bit_length()==832 and (C%16,C%3)==(1,2)
assert sha256(str(C).encode()).hexdigest()=='1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2'
z=2370; M=C-z*z; h,x=M,pow(2,(M-1)//4,M)
assert (x*x+1)%M==0
while x*x>M: h,x=x,h%x
y=isqrt(M-x*x); v=(x,y,z)
assert dot(v,v)==C and gcd(*v)==1
j=-y*pow(x,-1,z)%z
U,V=(z,0,-x),(j,1,-(x*j+y)//z)
while True:
    if dot(V,V)<dot(U,U): U,V=V,U
    k=(2*dot(U,V)+dot(U,U))//(2*dot(U,U))
    if k==0: break
    V=tuple(b-k*a for a,b in zip(U,V))
if dot(U,V)<0: V=tuple(-a for a in V)
A,D,B=dot(U,U),dot(U,V),dot(V,V)
assert cross(U,V)==v and A*B-D*D==C and 0<2*D<A<B
assert A%25==20 and 2*D*pow(A//5,-1,5)%5==2
E=lambda w:(5*w[0],3*w[1]-4*w[2],4*w[1]+3*w[2])
w=div(E(v),5); U1=div(E(U),5)
V1=div(E(tuple(5*b-2*a for a,b in zip(U,V))),25)
r=D-2*A//5; A1,rem=divmod(r*r+C,A)
assert rem==0 and dot(w,w)==C and gcd(*w)==1
assert cross(U1,V1)==w
assert (dot(U1,U1),dot(U1,V1),dot(V1,V1))==(A,r,A1)
assert 0<2*abs(r)<A1<A and A1*A1<C and gcd(C,A1*r)==1
print('original Gram:',A,D,B)
print('R5 reduced Gram:',A1,abs(r),A)
seeds=[v]
for e in (1,-1):
    n=(1,-1,e); t,rem=divmod(dot(v,n),3); assert rem==0
    seeds.append(tuple(a-2*t*b for a,b in zip(v,n)))
seeds.append(w)
for vj in seeds:
    assert dot(vj,vj)==C and gcd(*vj)==1
    g,H=gate(vj,C,832); assert g==1
    print('fixed phase, infinite STOP:',H)
assert gate((-3,14,2),209,8)[0]==1
assert gate((7,4,12),209,8)[0]==19 and gcd(19,209//19)==1
print('original rank 7 UNKNOWN; R5 does not beat the #209 witness record')
