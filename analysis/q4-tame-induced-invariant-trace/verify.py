from fractions import Fraction as Q

p = 1009
assert pow(540, 2, p) == p - 1

def mat(n, f):
    return [[Q(f(i, j)) for j in range(n)] for i in range(n)]

def mul(a, b):
    return mat(len(a), lambda i, j:
               sum(a[i][k] * b[k][j] for k in range(len(a))))

def act(a, v):
    return [sum(x*y for x, y in zip(row, v)) for row in a]

def trace(a):
    return sum(row[i] for i, row in enumerate(a))

def M(n):
    return [[Q(1), Q(n)], [Q(0), Q(1)]]

def blocks(bs):
    return mat(2*len(bs), lambda i, j:
               bs[i//2][i%2][j%2] if i//2 == j//2 else 0)

G = [[Q(3), Q(0)], [Q(0), Q(3*p)]]
A = [[Q(1,3), Q(0)], [Q(0), Q(1,3*p)]]
k = (p-1)//4
G4 = blocks([mul(G, M(k*j)) for j in range(4)])
A4 = blocks([mul(M(-k*j), A) for j in range(4)])
assert mul(G4, A4) == mat(8, lambda i,j: i == j)

T = mat(8, lambda i,j: M(int(i//2 == 3))[i%2][j%2]
        if j//2 == (i//2+1)%4 else 0)
# T-fixed vectors have four equal coordinates in ker(M(1)-1).
v = [Q(1), Q(0)] * 4
assert act(T,v) == v
assert act(G4,v) == [3*x for x in v]
assert act(A4,v) == [x/3 for x in v]
assert (G4[0][0]/p, A4[0][0]*p) == (Q(3,p), Q(p,3))

U = [[Q(0),Q(3)],[Q(1),Q(0)]]
assert (trace(U), trace(mul(U,U))/p**2) == (0, Q(6,p**2))

C1 = mat(4, lambda i,j: (j == (i+1)%4) - (i == j))
C2 = mul(C1,C1)
assert all(x % 2 == 0 for row in mul(C2,C2) for x in row)
assert 4 % 2 == 0 != 1 % 2

print("PASS geometric and arithmetic conventions, residue degree, characteristic-two countercontrol")
