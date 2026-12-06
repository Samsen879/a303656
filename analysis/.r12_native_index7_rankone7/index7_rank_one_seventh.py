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
        R[i],R[t] = R[t],R[i]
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

    return piv,solve

def modify(x, j, shift):
    return tuple(a + (shift if i == j else 0) for i,a in enumerate(x))

def digit(x, level):
    q = p**level
    f = F(x,p*q)
    assert all(a % q == 0 for a in f)
    cols = [tuple((b-a) % (p*q) // q for a,b in zip(f,F(modify(x,j,q),p*q)))
            for j in range(32)]
    return cols,[a//q for a in f]

cols,c = digit(seed,1)
J0 = list(zip(*cols))
piv,solve = frame(J0)
rows,_ = frame(cols)
free = [j for j in range(32) if j not in piv]
out = [i for i in range(33) if i not in rows]
assert len(piv) == 27 and free == [27,28,29,30,31]
assert out == [14,15,28,29,30,31]
assert not any(J0[i][j] for i in (15,28,29) for j in range(32))
y = [(a+p*b) % p**2 for a,b in zip(seed,solve([-a for a in c]))]
assert not any(F(y,p**2))
_,regular = frame([[J0[i][j] for j in piv] for i in rows])

def graph(x, s, h, level):
    a = (50-29*x+20*s,5-3*x+2*s,7+3*x+9*s,s,0)
    point = y[:]
    for j,b,c in zip(free,a,h):
        point[j] = (y[j]+p*b+p**2*c) % p**level
    for d in range(1,level):
        q = p**d
        f = F(point,p*q)
        assert all(f[i] % q == 0 for i in rows)
        step = regular([-f[i]//q for i in rows])
        for i,b in zip(piv,step):
            point[i] = (point[i]+q*b) % p**level
    f = F(point,p**level)
    assert all(f[i] == 0 for i in rows)
    return tuple(f[i] for i in out),tuple(point)

def B(x,s):
    return 10+3*x+2*x*x+(2+9*x)*s+8*s*s

def kap(x,s):
    return 1+7*x+5*x*x+(8+6*x)*s+2*s*s

def fourth(x,s,t,v,w,z,d):
    return (5*B(x,s)-t+4*v-3*w+5*z+p*d,t,v,w,z)

def fifth(x,s,v,w,z,b,d):
    return fourth(x,s,-v-5*(3*z+kap(x,s))+p*b,v,w,z,d)

def Q(x,Z):
    return ((6+9*x)*Z*Z+(6+3*x+5*x*x+5*x**3)*Z
            +10+10*x+8*x*x+7*x**3+2*x**4+7*x**5) % p

def P(x,Z):
    return (4*Z**3+(4+9*x+8*x*x)*Z*Z
            +(9+9*x+8*x*x+7*x**3+2*x**4)*Z
            +3+5*x+8*x*x+10*x**3+6*x**4+2*x**5) % p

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

def sixth_packet(x,s,v,w,z,b,d):
    f,_ = graph(x,s,fifth(x,s,v,w,z,b,d),6)
    return quo(f[:1],p**4)+quo(f[1:],p**5)

weights = (1,1,2,2,2,3,3)
n5 = nodes(weights,5)
assert len(n5) == 87
packet = {(r,s,v,w,z,b,d):sixth_packet(r+1,s,v,w,z,b,d)
          for r,s,v,w,z,b,d in n5}
for (r,s,v,w,z,b,d),C in packet.items():
    x = r+1
    A,H,*_ = packet[r,s,v,w,z,0,0]
    assert tuple(a%p for a in C) == ((A+2*x*d)%p,
        (H+9*x*x*b+x*(9+4*s+4*x)*d)%p,Q(x,z-s*s),0,0,0)

n6 = nodes(weights,6)
assert len(n6) == 160
for r,s,v,w,z,b,d in n6:
    x = r+1
    f,_ = graph(x,s,fifth(x,s,v,w,z,b,d),7)
    Z = z-s*s
    assert quo(f[3:],p**6) == ((P(x,Z)+6*s*Q(x,Z))%p,0,0)

def mixed(x,s,v,w,z,b,d):
    f,point = graph(x,s,fifth(x,s,v,w,z,b,d),7)
    return quo(f[:1],p**4)+quo(f[1:3],p**5)+quo(f[3:],p**6),point

def control(x,s,Z,bump=0):
    v = w = 0
    z = (Z+s*s)%p
    (H14,H15,*_),_ = mixed(x,s,v,w,z,0,0)
    a = pow(2*x,-1,p)
    j = pow(9*x*x,-1,p)
    kq = (2*(6+9*x)*Z+6+3*x+5*x*x+5*x**3)%p
    assert kq
    d = -a*H14%p
    b = -j*(H15+x*(9+4*s+4*x)*d)%p
    (g14,g15,g28,*_),_ = mixed(x,s,v,w,z,b,d)
    quo((g14,g15,g28),p)
    z += p*((-g28//p*pow(kq,-1,p))%p+bump)
    (g14,*_),_ = mixed(x,s,v,w,z,b,d)
    d -= p*(a*quo((g14,),p)[0]%p)
    (_,g15,*_),_ = mixed(x,s,v,w,z,b,d)
    b -= p*(j*quo((g15,),p)[0]%p)
    (g14,*_),_ = mixed(x,s,v,w,z,b,d)
    d -= p**2*(a*quo((g14,),p**2)[0]%p)
    C,x7 = mixed(x,s,v,w,z,b,d)
    assert C[0] == C[1] == 0 and C[2] == p*(kq*bump%p)
    assert C[3:] == (P(x,Z),0,0)
    q = p**6
    expected = {28:kq*bump%p,29:P(x,Z)}
    assert quo(F(x7,p*q),q) == tuple(expected.get(i,0) for i in range(33))
    x6 = tuple(a%q for a in x7)
    cols,c = digit(x6,6)
    assert all(col[28] == col[29] == 0 for col in cols)
    assert (c[28],c[29]) == (expected[28],expected[29])
    piv,solve = frame(list(zip(*cols)))
    step = solve([-a for a in c])
    assert len(piv) == 27 and (step is not None) == (not any(expected.values()))
    if step is not None:
        assert not any(F(tuple(a+q*b for a,b in zip(x6,step)),p**7))
    return x7

branches = [(x,Z) for x in range(1,p) for Z in range(p) if Q(x,Z)==0]
assert branches == [(1,0),(1,9),(2,0),(2,8),(3,10),(5,4),(5,10),
                    (6,0),(6,5),(7,1),(7,4),(10,3),(10,9)]
assert [P(x,Z) for x,Z in branches] == [1,5,10,2,4,0,5,3,1,5,3,1,7]
for x,Z in branches:
    control(x,0,Z)
yes,no = control(5,0,4),control(5,0,4,1)
assert yes != no and tuple(a%p**3 for a in yes) == tuple(a%p**3 for a in no)
print("matched seventh root",yes)
print("matched sixth root only",no)
parents = {tuple(a%p**2 for a in control(5,s,4)) for s in range(p)}
assert len(parents) == p

prior = (1144011,1,303725,1548157,232981,1646804,667931,462583,
         821936,1051971,1573778,729463,993165,1712957,934912,448305,
         873854,391684,846319,950102,1499178,484581,628727,742335,
         370221,1043979,627417,1753992,1765561,212,11,121)
cols,c = digit(prior,6)
assert c[29] == 1 and all(col[29] == 0 for col in cols)
print("previous sixth root, raw row29",c[29])
print("nodes",len(n3),len(n4),len(n5),len(n6))
print("counts",p*len(branches),len(parents),p**11,p**16,p**17)
