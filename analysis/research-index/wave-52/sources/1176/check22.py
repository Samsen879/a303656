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

l2, u2 = log_bounds(2)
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

assert 22*18981*l2 > 170000*u5
Astar=(4+129**2)*M
assert N*l5>N*u3+2*b*u5+(8*Astar).bit_length()*u2
assert (3*K//2)*l3>2*N*u5+b*u5+(64*M).bit_length()*u2/2
assert (x:=K//2)+U//2 < N and N*u3<N*l5
n = 22
rows = sys.stdin.read().splitlines()
assert len(rows)==n+1 and rows[-1]=="det=5^210000"
D = [[int(t)>>2400 for t in row.split()] for row in rows[:-1]]
assert all(len(row)==n for row in D)
A = [[F(x) for x in row]+[F(i==j) for j in range(n)]
     for i,row in enumerate(D)]
for k in range(n):
    j = next(j for j in range(k,n) if A[j][k])
    A[k],A[j] = A[j],A[k]
    A[k] = [x/A[k][k] for x in A[k]]
    for j in range(n):
        if j!=k:
            A[j] = [x-A[j][k]*y for x,y in zip(A[j],A[k])]
u = max(sum(map(abs,row[n:])) for row in A)
assert u<F(1,2**500) and u/(1-n*u)<1
print("PASS split lattice; inverse < 2^-500")
