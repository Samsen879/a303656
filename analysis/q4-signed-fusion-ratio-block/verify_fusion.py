from itertools import combinations, product
from math import prod

p, Q, B = 17, 103, 65
z = next(z for z in range(2, Q) if pow(z, p, Q) == 1)
E = [pow(z, j, Q) for j in range(p)]
inv = [0] + [pow(j, -1, p) for j in range(1, p)]
c = -4 * pow(864 * B * B, -2, p) % p
h, hp = 260, 520
A, Ap = c * B * h % p, c * B * hp % p
assert A and Ap and A != Ap and (A + Ap) % p
assert (-4*h) % B == (-4*hp) % B == 0
ds = (2, 3, 5, 6)

def e(x):
    return E[x % p]

def K(x):
    return sum(e(j + x*inv[j]) for j in range(1, p)) % Q

def fuse(t, a, b):
    return 0 if not t else e((a+b)*inv[t])*K(a*b*inv[t]**2) % Q

for a, b in ((A, Ap), (A, A)):
    for t in range(p):
        lhs = sum(K(a*j)*K(b*j)*e(-t*j) for j in range(p))
        lhs *= pow(p, -1, Q)
        assert (lhs-fuse(t,a,b)+1-p*int(t == 0 and a == b)) % Q == 0

F = [fuse(t,A,Ap) for t in range(p)]
assert (sum(F)-K(0)**2) % Q == p % Q
Gamma = {1, 2, p-1}
edges = tuple(combinations(range(4), 2))
rows = [j for j in range(1, 9) if all((j+d) % p for d in ds)]
weight = {j: (-1)**j*(j*j+1) for j in rows}
bplus = [sum(v*e(j*t) for j,v in weight.items()) % Q for t in range(p)]

direct = sum(weight[j]*prod(K(a*(j+d)) for d in ds for a in (A,Ap))
             for j in rows)
total = removed = 0
for t in product(range(1,p), repeat=4):
    term = prod(F[s] for s in t)*e(sum(d*s for d,s in zip(ds,t)))
    term *= bplus[sum(t) % p]
    total += term
    if any(t[j]*inv[t[i]] % p in Gamma for i,j in edges):
        removed += term
assert (total-direct) % Q == 0

def forest_sum(j, selected):
    parent = list(range(4))
    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x
    tree = []
    for a,b in selected:
        if find(a) != find(b):
            parent[find(b)] = find(a)
            tree.append((a,b))
    parts = [tuple(x for x in range(4) if find(x) == k)
             for k in {find(x) for x in range(4)}]
    out = 0
    for ratios in product(Gamma, repeat=len(tree)):
        r = {min(C): 1 for C in parts}
        while len(r) < 4:
            for (a,b),g in zip(tree,ratios):
                if a in r:
                    r[b] = r[a]*g % p
                elif b in r:
                    r[a] = r[b]*inv[g] % p
        if any(r[b]*inv[r[a]] % p not in Gamma for a,b in selected):
            continue
        out += prod(sum(prod(F[r[i]*t % p]*e(r[i]*t*(j+ds[i])) for i in C)
                        for t in range(1,p)) for C in parts)
    return out

check = sum(weight[j]*(-1)**(k+1)*forest_sum(j,M)
            for j in rows for k in range(1,7) for M in combinations(edges,k))
assert (removed-check) % Q == 0

def scalar(r, labels):
    squares = [x*x % p for x in r]
    return (all(squares.count(x) % 2 == 0 for x in squares)
            and sum(inv[x % p] for x in r) % p == 0
            and sum(x*d for x,d in zip(r,labels)) % p == 0)

assert scalar((1,-1,-1,1), ds)
assert scalar((1,-2,2,-1), ds)
assert not scalar((1,-1,-1,1), (2,3,5,7))
print("signed fusion, ratio union, and scalar-resonance controls passed")
