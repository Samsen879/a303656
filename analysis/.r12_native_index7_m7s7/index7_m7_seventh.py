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

def digit(x, level):
    q = p**level
    f = F(x,p*q)
    assert all(a % q == 0 for a in f)
    cols = [tuple((b-a) % (p*q) // q for a,b in zip(f,F(modify(x,j,q),p*q)))
            for j in range(32)]
    return cols, [a//q for a in f]

cols,c = digit(seed,1)
J0 = list(zip(*cols))
piv,solve = frame(J0)
rows,_ = frame(cols)
free = [j for j in range(32) if j not in piv]
out = [i for i in range(33) if i not in rows]
assert len(piv) == 27 and free == [27,28,29,30,31]
assert out == [14,15,28,29,30,31] and not any(J0[15])
y = [(a+p*b) % p**2 for a,b in zip(seed,solve([-a for a in c]))]
assert not any(F(y,p**2))
_,regular = frame([[J0[i][j] for j in piv] for i in rows])

def graph(s, h, level):
    a = (162+20*s,12+2*s,77+9*s,s,14)
    x = y[:]
    for j,b,c in zip(free,a,h):
        x[j] = (y[j]+p*b+p**2*c) % p**level
    for d in range(1,level):
        q = p**d
        f = F(x,p*q)
        assert all(f[i] % q == 0 for i in rows)
        step = regular([-f[i]//q for i in rows])
        for i,b in zip(piv,step):
            x[i] = (x[i]+q*b) % p**level
    f = F(x,p**level)
    assert all(f[i] == 0 for i in rows)
    return tuple(f[i] for i in out), tuple(x)

def normal(s, U, Z, W, T, d):
    u = U-4*(5+3*s+10*s*s)
    v = Z-6*(5+10*s+8*s*s+6*u)-9*W-5*T
    return (u-v+3*T,v,6+7*s+s*s+3*u-2*W+5*T+p*d,W,T)

def normalized(f, q):
    assert all(a % q == 0 for a in f)
    return tuple(a//q for a in f)

def nodes(weights, cut):
    return [a for a in product(*(range(1+cut//w) for w in weights))
            if sum(i*w for i,w in zip(a,weights)) <= cut]

old_nodes = nodes((1,2,2,2,2,2),4)
assert len(old_nodes) == 35
for s,u,v,w,t,e in old_nodes:
    h = (u-v+3*t,v,6+7*s+s*s+3*u-2*w+5*t+e,w,t)
    C = normalized(graph(s,h,5)[0],p**4)
    assert C == (e*(3*e+3*u+5+3*s+10*s*s)%p,8*e*e%p,0,0,0,0)

six_nodes = nodes((1,2,2,2,2,3),5)
assert len(six_nodes) == 49
for s,U,Z,W,T,d in six_nodes:
    C = normalized(graph(s,normal(s,U,Z,W,T,d),6)[0],p**5)
    R = (2*Z*Z+(10+10*s+3*s*s+(5+2*s)*U+5*T)*Z
         +(10+9*s)*U*U+(10+7*s)*U*T+(5+5*s)*U*W+3*U*d)
    assert C == (R%p,(Z*Z+9*U*U)%p,0,0,0,0)
assert pow(-9 % p,(p-1)//2,p) == p-1

def carry(s,A,B,W,T,d):
    L = (5+5*s)*W+(10+7*s)*T+3*d
    M = 10+10*s+3*s*s+5*T
    f = 4*L+(10-s)*M+(10+3*s)*W+4+10*s+9*s*s+8*s**3
    g = (5-4*s)*M+(9-3*s)*W+7+3*s+s*s+3*s**3
    return ((L*(A+f)+M*(B+g))%p,(7*L*L+8*M*M)%p,0,0,0,0)

base_nodes = nodes((1,2,2,3),6)
assert len(base_nodes) == 39
for s,W,T,d in base_nodes:
    C = normalized(graph(s,normal(s,0,0,W,T,d),7)[0],p**6)
    assert C == carry(s,0,0,W,T,d)
assert pow(-8*pow(7,-1,p)%p,(p-1)//2,p) == p-1

def control(s,A,B,W,T,d):
    f,x7 = graph(s,normal(s,p*A,p*B,W,T,d),7)
    C = carry(s,A,B,W,T,d)
    assert normalized(f,p**6) == C
    assert normalized(F(x7,p**7),p**6) == tuple(
        C[out.index(i)] if i in out else 0 for i in range(33))
    q = p**6
    x6 = tuple(a%q for a in x7)
    cols,c = digit(x6,6)
    assert all(col[15] == 0 for col in cols) and c[15] == C[1]
    piv,solve = frame(list(zip(*cols)))
    step = solve([-v for v in c])
    assert len(piv) == 27 and (step is not None) == (not any(C))
    if step is not None:
        assert not any(F(tuple(a+q*b for a,b in zip(x6,step)),p**7))
    return x7,C

yes,c0 = control(0,3,0,0,9,3)
no,c1 = control(0,3,0,0,9,7)
yes_shift,c2 = control(0,4,1,0,9,3)
no_shift,c3 = control(0,4,0,0,9,7)
assert c0 == c2 == (0,)*6
assert c1 == (0,7,0,0,0,0) and c3 == (1,7,0,0,0,0)
points = (yes,no,yes_shift,no_shift)
assert len(set(points)) == 4
assert len({tuple(a%p**3 for a in x) for x in points}) == 1
print("matched seven",c0,yes)
print("matched six only",c1,no)

prior = (411257,1,1096506,1732286,1613503,1496588,211046,900416,
         1421480,1540195,1005298,378354,1000799,40451,1462164,1703724,
         858509,976367,629773,82092,1193609,49344,1621070,1258015,
         987684,141242,1050235,1065,1106,2302,0,154)
assert tuple(a%p**2 for a in prior) == tuple(a%p**2 for a in yes)
cols,c = digit(prior,6)
assert c[15] == 8 and all(col[15] == 0 for col in cols)
print("previous sixth root, raw row15",c[15])

parents = set()
for s in range(p):
    T = -9*(10+10*s+3*s*s)%p
    d = -4*(10+7*s)*T%p
    x,C = control(s,0,0,0,T,d)
    assert not any(C)
    parents.add(tuple(a%p**2 for a in x))
assert len(parents) == p
print("nodes",len(old_nodes),len(six_nodes),len(base_nodes))
print("counts",len(parents),p**17,p**15,p**20,p**21)
