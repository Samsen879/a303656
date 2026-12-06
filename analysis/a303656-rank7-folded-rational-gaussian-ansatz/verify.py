from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations_with_replacement

A,B,S,T,K = 3**270,5**135,3**113,5**100,7986363
den = 441*39929
C,rem = divmod(A*A+B*B-T*T-S+K, den)
assert rem == 0 and C.bit_length() == 832
assert sha256(str(C).encode()).hexdigest() == (
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2"
)

grid = []
for x,y in combinations_with_replacement((1,B,S,T),2):
    w = F(x*y)
    while w >= A:
        w /= A
    grid.append(w)
grid.sort()
assert len(set(grid)) == 10 and grid[0] == 1
gap = min(y//x for x,y in zip(grid,grid[1:]+[A]))
assert gap == 102573
assert F(100000,gap-1)+F(2*K*25000,T*T) < 1
assert F(25000*A*A,A*A-1) < 225**2

x,y = A-2*S-12,B+S-32
u,r = divmod(100*x+173*y,21*39929)
v,s = divmod(100*y-173*x,21*39929)
assert r == s == 0
positive = u*u+v*v
assert positive.bit_length() == 832 and den*positive == x*x+y*y
px,py = A*x-y,A*y+x
assert px*px+py*py == (A*A+1)*den*positive
assert 4*(1+1+2**2+1+12**2+32**2)+4*2 < 100000

negative = C+188
assert negative.bit_length() == 832 and negative%49 == 7
print("folded gap", gap, "positive bits", positive.bit_length(), "negative v7=1")
