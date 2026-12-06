from hashlib import sha256
from math import gcd, isqrt, lcm

s,p = 2370,11
A,B = 1+s*s,1+16*s*s
K = s*A*B
assert (A,B,K) == (5616901,89870401,1196359754236103370)
assert all(gcd(u,v)==1 for u,v in [(s,A),(s,B),(A,B),(K,p)])
assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))

def pol(r):
    return 17*r*r+2*r+B

def lift(r,M):
    v,rem = divmod(pol(r),M)
    assert rem==0 and 0<=r<M
    digit = (-v*pow(34*r+2,-1,p))%p
    lifted = r+M*digit
    assert pol(lifted)%(p*M)==0
    return lifted,p*M

def distance(r,M):
    r %= M
    return min(r,M-r)

def append_residue(y,U,c,V):
    assert gcd(U,V)==1 and 0<=y<U
    return y+U*((c-y)*pow(U,-1,V)%V),U*V

def family(r,M):
    y,U = s//2,s
    for c,V in [(1,A),(0,B),((r+1)*pow(4,-1,M)%M,M)]:
        y,U = append_residue(y,U,c,V)
    assert U==K*M and 0<=y<U and y%2==1
    F = 17*y*y-8*y+A
    assert F%2==0 and 16*F==pol(4*y-1)
    T = F//2
    w = (T-1+4*y,4*T-y)
    gamma = (T,4*T)
    C = 17*T*T
    assert T>0 and T%M==0 and T<=9*K*K*M*M
    assert w[0]%M==r and sum(z*z for z in w)+s*s==C
    assert sum(z*z for z in gamma)==C and C%8==1
    assert gcd(C,s*w[0]*w[1])==1 and isqrt(C)**2!=C
    return T,w,gamma

moduli = (1,5)
den = (p+1)*lcm(*moduli)
r,M = 5,p
out = []
for _ in range(3):
    ds = [distance(Q*r,M) for Q in moduli]
    good = all(den*z>=Q*M for Q,z in zip(moduli,ds))
    T,w,gamma = family(r,M)
    if good:
        # Transposed integer numerator of the (3+4i)/5 rotation.
        v = 3*gamma[0]+4*gamma[1],-4*gamma[0]+3*gamma[1]
        assert all(z%M==0 for z in gamma+v)
        assert abs(gamma[0]-w[0])>=ds[0]
        assert abs(v[0]-5*w[0])>=ds[1]
    out.append((M,r,ds,good))
    r,M = lift(r,M)
assert out == [(11,5,[5,3],True),(121,71,[50,8],False),
               (1331,555,[555,113],True)]
print("simultaneous rotated-center controls:",out)

C,rem = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert rem==0 and C.bit_length()==832
assert sha256(str(C).encode()).hexdigest() == (
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2")
n0 = C-s*s
a,b = n0,pow(2,(n0-1)//4,n0)
assert (b*b+1)%n0==0
while b*b>n0:
    a,b = b,a%b
x,y = b,isqrt(n0-b*b)
assert x*x+y*y+s*s==C and gcd(C,x*y*s)==1

J = 16
raw = 2*isqrt(C)//J-J
chart = 2*isqrt(C)//(J*s*s)-J
assert raw>=1<<412 and chart>=1<<390
print("frozen C: raw-line bounds at least 2^412 and 2^390; UNKNOWN")
