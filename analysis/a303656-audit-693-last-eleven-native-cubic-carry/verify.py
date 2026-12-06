from ast import literal_eval
from hashlib import sha1
from pathlib import Path
from sys import argv

pins = ("02c01b7acf71a29916fcf21407b3e48e46b1e25f",
        "52fcfbed273e6c644e9a56e38ca04c03d4725c99",
        "655d13317b407ebea391aa3b2a7b798a0c2d0874",
        "e7cf2d0b92cbce8a11eeb44286c7dff33c37296d")
assert len(argv) == 5
src = [Path(path).read_bytes() for path in argv[1:]]
for blob, pin in zip(src, pins):
    assert sha1(f"blob {len(blob)}\0".encode() + blob).hexdigest() == pin
env = {}
exec(compile(src[0], argv[1], "exec"), env)
p, k = 11, (1740, 1722, 1688, 1362)

def F(x, m, twist=1):
    y = [[a, *x[8*i:8*i+8]] for i, a in enumerate(k)]
    return env["residual"](y, m, twist=twist) + [(x[0]-1) % m]

parents = {(q,a,b): X for q,a,b,X,_,_ in
           (literal_eval(s[7:]) for s in src[1].decode().splitlines())}
W = literal_eval(src[2].decode().splitlines()[0].split("original control ")[1]
                 .split(") ", 1)[0] + ")")
X0, X1 = parents[4,0,4], parents[4,1,7]
assert tuple(w % p**2 for w in W) == X0
assert F(W,p**11) == [4*p**10 if i == 28 else 0 for i in range(33)]
assert F(W,p,11)[1] == 4

base = F(W,p*p)
cols = [F([x+p*(i==j) for i,x in enumerate(W)],p*p) for j in range(32)]
J = [[((col[i]-base[i])//p) % p for col in cols] for i in range(33)]
assert not any(J[28])
rows = [i for i in range(33) if i not in (14,15,26,27,28,29,30,31)]
A = [J[i][:25] + [int(s==j) for j in range(25)] for s,i in enumerate(rows)]
for j in range(25):
    s = next(s for s in range(j,25) if A[s][j] % p)
    A[j], A[s] = A[s], A[j]
    A[j] = [(a*pow(A[j][j],-1,p)) % p for a in A[j]]
    for s in range(25):
        if s != j:
            A[s] = [(a-A[s][j]*b) % p for a,b in zip(A[s],A[j])]

def graph(X, free, level):
    x = [*X[:25], *free]
    for e in range(2,level):
        q = p**e
        f = F(x,p*q)
        assert all(f[i] % q == 0 for i in rows)
        for j in range(25):
            x[j] -= q*(sum(A[j][25+s]*(f[i]//q)
                           for s,i in enumerate(rows)) % p)
    return x

for X, free in ((X0,(978,1021,391,1223,1206,99,231)),
                (X1,(21,812,6,101,73,11,110))):
    assert not any(F(graph(X,free,5),p**5))
    f = [F(graph(X,(free[0]+j*p**3,*free[1:]),11),p**11)[31]
         for j in range(5)]
    assert (f[3]-3*f[2]+3*f[1]-f[0]) % p**11 == p**10
    assert (f[4]-4*f[3]+6*f[2]-4*f[1]+f[0]) % p**11 == 0

line = src[3].decode().splitlines()[1]
free = literal_eval(line.split("witness False ")[1].split(") ",1)[0]+")")
x = graph(X0,free,10)
assert F(x,p**10) == [5*p**9 if i == 14 else 0 for i in range(33)]
print("original twist-one root: row 28 only, carry 4 at modulus 11^11; derivative zero")
print("two inherited parent charts: third difference = 11^10 and fourth = 0 mod 11^11")
print("wrong twist rejects mod 11; prior ninth-layer control carries 5*11^9 in row 14")
