from fractions import Fraction as F
from itertools import combinations_with_replacement as cw
import sys

C, U, W = 20186395111860173428050, 696150, 156026934144900
K = C-U*(127*103*131*151+1)//2
N, a, b = C//2, U//2, (U+W)//2
M = 4*84**2*2**37962
assert all(x % 2 == 0 for x in (C, K, U, W))
assert min(C-K-U, C-U-W)>0 and 8*M < 2**38647
assert 13*M*(1+129**2*(1+256+3*128**2)) < 2**38020

def log_bounds(n):
    x = F(n-1,n+1)
    lo = sum(2*x**(2*j+1)/(2*j+1) for j in range(128))
    return lo, lo+2*x**257/(257*(1-x*x))

_, u2 = log_bounds(2)
l3,u3 = log_bounds(3)
l5,u5 = log_bounds(5)
es = ((0,0),(N,0),(0,N),((K+U)//2,0),(0,a),(K//2,0),(0,b))
values = []
for row in cw(range(7),8):
    i,j = (sum(es[k][h] for k in row) for h in (0,1))
    values.append((i*l3+j*l5,i*u3+j*u5))
values.sort()
assert len(values)==3003
assert min(y[0]-x[1] for x,y in zip(values,values[1:]))>38647*u2
groups = sorted((N*(j*l5+k*l3),N*(j*u5+k*u3))
                for j in range(5) for k in range(5-j))
assert min(y[0]-x[1] for x,y in zip(groups,groups[1:])) > (
    4*(N-K//2)*u3+4*b*u5+38130*u2)
assert N*l5>3*b*u5+38025*u2
assert min(N*l5-b*u5,(K//2)*l3-b*u5,K*l3-(N+b)*u5,
           (3*K//2)*l3-(2*N+b)*u5)>6*u2
assert a//2>170000 and b>3*a+170000 and N>3*b+170000
assert 4*(M*M+36*M)<5**a and 512*M<5**100000 and b-a>100000
print("PASS 3003 monomials; 15 groups; height; split depths")

# New simultaneous pure-X bootstrap. All comparisons have outward log bounds.
S=Astar=(4+129**2)*M
assert 12*Astar < 2**38020
NX2=K//2
#  X0^3 < Y X2^2 / 64
assert 3*N*u3 < N*l5+2*NX2*l3-6*u2
# X0^3 w / Y^2 dominates w^2 and X0*w^2/Y.
assert 3*N*l3 > (2*N+b)*u5
assert 2*N*l3 > (N+b)*u5
# 2^38020 X0^3 w/Y^2 < X2^6/(256Y^4).
assert (38020+8)*u2+3*N*u3+(2*N+b)*u5 < 6*NX2*l3
# Final real-valued error less than one after all pure cubics go.
assert (8*Astar).bit_length()*u2+N*u3+2*b*u5 < N*l5
print("PASS simultaneous cubic bootstrap and original separation")
