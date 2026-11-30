# check20.py
from fractions import Fraction as F
import sys

n, depth, shift = 20, 170000, 18981
rows = sys.stdin.read().splitlines()
assert len(rows) == n+1 and rows[-1] == f"det=5^{depth}"
D = [list(map(int,row.split())) for row in rows[:-1]]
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
bound = max(sum(map(abs,row[n:])) for row in A)
assert bound < F(1,2**500) and bound/(1-n*bound)<1
print("PASS split lattice",n,depth,shift,"inverse < 2^-500")

C,U,W = 20186395111860173428050,696150,156026934144900
a,b,N = U//2,(U+W)//2,C//2
assert depth < (a+1)//2 and b>3*a+depth and N>3*b+depth
weights = sorted(i*a+j*b for i in range(4) for j in range(4-i))
assert min(y-x for x,y in zip(weights,weights[1:]))>depth
assert 4*84**2*2**(2*shift) < 5**(2*8178)
assert sum(x!=y for x,y in zip((1,0,1),(0,1,0)))==3

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

u,v = (-75,75),(50,0)
D = ((-31,72),(-31,78),(-22,81))
for i in (1,2):
    d = tuple(x-y for x,y in zip(D[i],D[0]))
    assert (2*dot(u,d),2*dot(v,d)) == ((900,0) if i==1 else (0,900))
    assert dot(D[i],D[i])-dot(D[0],D[0]) == 900

def check(h2):
    Y=Y1=5
    T=Y+Y1
    hs=(3**2+5**2,1+5**2,h2)
    c=30*Y1
    x1,x2=(hs[0]-h-T*T for h in hs[1:])
    fs=[tuple(Y1*(x*x1+y*x2+z*T*T) for x,y,z in zip(u,v,w)) for w in D]
    zs=[tuple(F(x,c*T) for x in w) for w in fs]
    ns=[h+dot(z,z) for h,z in zip(hs,zs)]
    assert ns[0]==ns[1]==ns[2] and hs[0]<ns[0]<=2*hs[0]
    return zs,ns[0]

z,n=check(10)
assert z==[(0,1),(0,3),(3,4)] and n==35
assert check(2)[1]==F(331,9)
print("PASS small",n,check(2)[1])
