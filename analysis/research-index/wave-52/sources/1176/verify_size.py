from fractions import Fraction as F
from itertools import combinations_with_replacement as cw

C, U, W = 20186395111860173428050, 696150, 156026934144900
K = C-U*(127*103*131*151+1)//2
N, a, b = C//2, U//2, (U+W)//2
B = 2**18981
M = 4*84**2*B**2
A = (4+129**2)*M

assert all(x % 2 == 0 for x in (C,K,U,W))
assert 0<K<K+U<C and 170000<a//2 and 210000<a
assert b>3*a+170000 and N>3*b+170000
assert max(8*M,A)<2**38647 and M+8*A<2**38020

def logs(n):
    x = F(n-1,n+1)
    lo = sum(2*x**(2*j+1)/(2*j+1) for j in range(128))
    return lo, lo+2*x**257/(257*(1-x*x))

_,u2 = logs(2)
l3,u3 = logs(3)
l5,u5 = logs(5)
assert N*l3>b*u5 and N>b+8
assert N*l5>N*u3+2*b*u5+38020*u2
assert 3*N*l3>(2*N+b)*u5
assert 2*N*l3>(N+b)*u5
assert (3*K-3*N)*l3>(2*N+b)*u5+38028*u2
assert N*l5+K*l3>3*N*u3+6*u2
assert (2*K-2*N)*l3>(N+b)*u5+38028*u2

assert N*l5>N*u3+10*u2
assert 128*1000<5**8 and a>=4
assert 168*B*1000<2**38647
alpha, upper = F(7,5), F(1001,1000)
assert (alpha*upper**2+F(1,1000))**2<2
assert 2/upper**2-F(1,256)>alpha**2
assert 4*alpha<32

exps = ((0,0),(N,0),(0,N),((K+U)//2,0),(0,a),(K//2,0),(0,b))
def interval(row):
    i,j = (sum(exps[k][h] for k in row) for h in (0,1))
    return i*l3+j*l5, i*u3+j*u5

v = sorted(map(interval,cw(range(7),8)))
assert len(v)==3003
assert min(y[0]-x[1] for x,y in zip(v,v[1:]))>38647*u2
print("PASS full-X and first-Y bounds; separation")
