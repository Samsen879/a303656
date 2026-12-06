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
    R = [list(row) + [int(i==j) for j in range(m)] for i,row in enumerate(A)]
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
    cols = [tuple((b-a) % (p*q) // q for a,b in zip(f,F(modify(x,j,q),p*q)))
            for j in range(32)]
    return cols, [a//q for a in f]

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

def graph(x, s, h, L):
    a = (50-29*x+20*s,5-3*x+2*s,7+3*x+9*s,s,0)
    point = y[:]
    for j,b,c in zip(free,a,h):
        point[j] = (y[j]+p*b+p**2*c) % p**L
    for d in range(1,L):
        q = p**d
        f = F(point,p*q)
        assert all(f[i] % q == 0 for i in rows)
        step = regular([-f[i]//q for i in rows])
        for i,b in zip(piv,step):
            point[i] = (point[i]+q*b) % p**L
    f = F(point,p**L)
    assert all(f[i] == 0 for i in rows)
    return tuple(f[i] for i in out), tuple(point)

def B(x,s):
    return 10+3*x+2*x*x+(2+9*x)*s+8*s*s

def kap(x,s):
    return 1+7*x+5*x*x+(8+6*x)*s+2*s*s

def fourth(x,s,t,v,w,z,d):
    return (5*B(x,s)-t+4*v-3*w+5*z+p*d,t,v,w,z)

def fifth(x,s,v,w,z,b,d):
    return fourth(x,s,-v-5*(3*z+kap(x,s))+p*b,v,w,z,d)

def Q(x,Z):
    a = 6+9*x
    b = 6+3*x+5*x*x+5*x**3
    c = 10+10*x+8*x*x+7*x**3+2*x**4+7*x**5
    return (a*Z*Z+b*Z+c) % p

def nodes(weights, cut):
    return [a for a in product(*(range(1+cut//w) for w in weights))
            if sum(a*b for a,b in zip(a,weights)) <= cut]

def quo(vals, q):
    assert all(a % q == 0 for a in vals)
    return tuple(a//q for a in vals)

n3 = nodes((1,1,2,2,2,2,2),3)
assert len(n3) == 25
for r,s,h0,h1,v,w,z in n3:
    x = r+1
    C = quo(graph(x,s,(h0,h1,v,w,z),4)[0],p**3)
    ell = -3*h0-3*h1+v+2*w+4*z
    assert C == (x*(B(x,s)+3*ell)%p,0,0,0,0,0)

n4 = nodes((1,1,2,2,2,2,3),4)
assert len(n4) == 52
for r,s,t,v,w,z,d in n4:
    x = r+1
    C = quo(graph(x,s,fourth(x,s,t,v,w,z,d),5)[0],p**4)
    assert C[1:] == (x*x*(9*(t+v)+3*z+kap(x,s))%p,0,0,0,0)

def carry(x,s,v,w,z,b,d):
    f,_ = graph(x,s,fifth(x,s,v,w,z,b,d),6)
    return quo(f[:1],p**4)+quo(f[1:],p**5)

n5 = nodes((1,1,2,2,2,3,3),5)
assert len(n5) == 87
packet = {(r,s,v,w,z,b,d):carry(r+1,s,v,w,z,b,d)
          for r,s,v,w,z,b,d in n5}
for (r,s,v,w,z,b,d), C in packet.items():
    x = r+1
    A,H,*_ = packet[r,s,v,w,z,0,0]
    assert tuple(a%p for a in C) == ((A+2*x*d)%p,
        (H+9*x*x*b+x*(9+4*s+4*x)*d)%p,Q(x,z-s*s),0,0,0)

def control(x,s,Z):
    v = w = 0
    z = (Z+s*s)%p
    A,H,*_ = carry(x,s,v,w,z,0,0)
    inv = pow(2*x,-1,p)
    d = -A*inv%p
    b = -(H+x*(9+4*s+4*x)*d)*pow(9*x*x,-1,p)%p
    A1,*_ = carry(x,s,v,w,z,b,d)
    assert A1 % p == 0
    d -= p*(A1//p*inv%p)
    f,x6 = graph(x,s,fifth(x,s,v,w,z,b,d),6)
    assert not any(f[:2]+f[3:])
    q = p**5
    assert quo(F(x6,p*q),q) == tuple(Q(x,Z) if i==28 else 0 for i in range(33))
    x5 = tuple(a%q for a in x6)
    cols,c = digit(x5,5)
    piv,solve = frame(list(zip(*cols)))
    assert len(piv) == 27 and all(col[28] == 0 for col in cols)
    step = solve([-a for a in c])
    assert (step is not None) == (Q(x,Z) == 0)
    if step is not None:
        child = tuple(a+q*b for a,b in zip(x5,step))
        assert not any(F(child,p**6))
    print("control",x,s,Z,"row28",c[28],x6)
    return tuple(a%p**2 for a in x6)

matched = control(1,1,0)
assert matched == control(1,1,1)
ref = (27665,1,83142,115638,143199,104417,132627,47311,8695,89416,93222,
       4673,35450,28395,120219,18392,7978,62685,55100,57848,135629,87580,
       138677,112772,157382,111311,65614,11955,1139,212,11,0)
assert tuple(a%p**2 for a in ref) == matched
cols,c = digit(ref,5)
assert c[28] == 7 and all(col[28] == 0 for col in cols)
print("published fifth root, row28",c[28])
control(3,0,10)
control(4,0,0)

roots = [[Z for Z in range(p) if Q(x,Z)==0] for x in range(1,p)]
assert roots == [[0,9],[0,8],[10],[],[4,10],[0,5],[1,4],[],[],[3,9]]
parents = {graph(x,s,(0,)*5,2)[1] for x in range(1,p) for s in range(p)}
assert len(parents) == 110
print("nodes",len(n3),len(n4),len(n5))
print("roots",roots)
print("counts",len(parents),p*sum(bool(z) for z in roots),
      p**15*sum(len(z) for z in roots))
