from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import sys

p = 11
root = Path(sys.argv[1]).resolve()
for name, digest in (
    ("ramified.py", "277f20025fb32d7680c535985fa05588c589bcbc7a845840b0ed08a2f75b0d40"),
    ("final_cpp_canonical.json", "9c630bd0d81a8ca9bcf25b1dc37384b2e4f58d2fcdf0056aee3e14ca3ed4c463"),
):
    assert sha256((root / name).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(root))
from ramified import residual, k

assert tuple(k) == (1740,1722,1688,1362)
cat = json.loads((root / "final_cpp_canonical.json").read_bytes())
seed = tuple(t for row in cat[7][0] for t in row[1:])
assert seed == (0,1,4,6,1,5,0,0,5,8,8,9,8,4,0,0,
                3,7,1,10,10,9,0,0,5,2,10,9,6,3,0,0)

def F(x, mod):
    blocks = [[k[i]] + list(x[8*i:8*i+8]) for i in range(4)]
    return tuple(residual(blocks,mod,twist=1)) + ((x[1]-1) % mod,)

def frame(A):
    n, m = len(A[0]), len(A)
    R = [list(row) + [int(i == j) for j in range(m)] for i,row in enumerate(A)]
    piv = []
    for j in range(n):
        i = len(piv)
        t = next((t for t in range(i,m) if R[t][j] % p), None)
        if t is None:
            continue
        R[i], R[t] = R[t], R[i]
        a = pow(R[i][j],-1,p)
        R[i] = [a*x % p for x in R[i]]
        for t,row in enumerate(R):
            if t != i and row[j] % p:
                R[t] = [(x-row[j]*y) % p for x,y in zip(row,R[i])]
        piv.append(j)

    def solve(b):
        c = [sum(x*y for x,y in zip(row[n:],b)) % p for row in R]
        if any(c[len(piv):]):
            return None
        z = [0]*n
        for j,a in zip(piv,c):
            z[j] = a
        return z

    return piv, solve

def modify(x, j, shift):
    return tuple(a + (shift if i == j else 0) for i,a in enumerate(x))

def digit(x, L):
    q = p**L
    f = F(x,p*q)
    assert all(a % q == 0 for a in f)
    columns = [tuple((b-a) % (p*q) // q for a,b in zip(f,F(modify(x,j,q),p*q)))
               for j in range(32)]
    return columns, [a//q for a in f]

cols, c = digit(seed,1)
J0 = list(zip(*cols))
piv, solve = frame(J0)
rows, _ = frame(cols)
free = [j for j in range(32) if j not in piv]
out = [i for i in range(33) if i not in rows]
assert len(piv) == 27 and free == [27,28,29,30,31]
assert out == [14,15,28,29,30,31]
assert not any(J0[i][j] for i in (15,28) for j in range(32))
y = [(a+p*b) % p**2 for a,b in zip(seed,solve([-a for a in c]))]
assert not any(F(y,p**2))
_, regular = frame([[J0[i][j] for j in piv] for i in rows])

def graph(s, h, L):
    a = (50+20*s,5+2*s,7+9*s,s,0)
    x = y[:]
    for j,b,c in zip(free,a,h):
        x[j] = (y[j]+p*b+p**2*c) % p**L
    for d in range(1,L):
        q = p**d
        f = F(x,p*q)
        assert all(f[i] % q == 0 for i in rows)
        step = regular([-f[i]//q for i in rows])
        for i,b in zip(piv,step):
            x[i] = (x[i]+q*b) % p**L
    f = F(x,p**L)
    assert all(f[i] == 0 for i in rows)
    return tuple(f[i] for i in out), tuple(x)

def section(s, u, w, z, e, t):
    return (u-t-2*w-3*z, t+2*w+6*z, 4+3*s+s*s+3*u-2*w+5*z+e, w, z)

def normal(s, u, w, z, b, d):
    return section(s,u,w,z,p*b,-8*(10*u+1+4*s+6*s*s)+p*d)

def nodes(weights, cut):
    return [a for a in product(*(range(1+cut//w) for w in weights))
            if sum(a*b for a,b in zip(a,weights)) <= cut]

def quotient(f, q):
    assert all(a % q == 0 for a in f)
    return tuple(a//q for a in f)

old_nodes = nodes((1,2,2,2,2,2),4)
assert len(old_nodes) == 35
for s,u,w,z,e,t in old_nodes:
    C = quotient(graph(s,section(s,u,w,z,e,t),5)[0],p**4)
    R = 3*e*e+(3*u+1+4*s+10*s*s)*e+10*u+7*t+1+4*s+6*s*s
    assert C == (R%p,8*e*e%p,0,0,0,0)

new_nodes = nodes((1,2,2,2,3,3),5)
assert len(new_nodes) == 42
for s,u,w,z,b,d in new_nodes:
    C = quotient(graph(s,normal(s,u,w,z,b,d),6)[0],p**5)
    A = 1+8*s+3*s*s+10*s**3+6*s**4+s**5
    B = 7+3*s+s*s+5*s**3
    R = (A+B*u+(9+9*s)*u*u
         +(8+7*s+s*s+2*s**3+(6+5*s)*u)*w
         +(4+6*s+5*s**3+(6+7*s)*u)*z
         +(1+4*s+10*s*s+3*u)*b+7*d)
    assert C == (R%p,(7+5*s*s+6*z)%p,(7+2*s*s+9*z)%p,0,0,0)
    assert (C[2]-7*C[1]) % p == 2

def one_row_control(s, zero_row):
    if zero_row == 15:
        z = -2*(7+5*s*s) % p
        expected = (28,2)
    else:
        z = -5*(7+2*s*s) % p
        expected = (15,6)
    f, _ = graph(s,normal(s,0,0,z,0,0),6)
    d = -8*quotient(f,p**5)[0] % p
    _, x6 = graph(s,normal(s,0,0,z,0,d),6)
    assert [(i,a) for i,a in enumerate(quotient(F(x6,p**6),p**5)) if a] == [expected]
    x5 = tuple(a % p**5 for a in x6)
    cols, c = digit(x5,5)
    piv, solve = frame(list(zip(*cols)))
    assert len(piv) == 27 and solve([-a for a in c]) is None
    assert all(col[15] == col[28] == 0 for col in cols)
    assert (c[28]-7*c[15]) % p == 2
    if s == 0:
        print("control",c[15],c[28],"mod-11^6 representative",x6)
    return tuple(a % p**2 for a in x6)

parents = set()
for s in range(p):
    a = one_row_control(s,15)
    assert a == one_row_control(s,28)
    parents.add(a)
assert len(parents) == 11
print("nodes",len(old_nodes),len(new_nodes))
print("counts",len(parents),p**13,p**14,0,"one-row-relaxed per parent",p**16)
