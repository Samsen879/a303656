from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt, prod
from runpy import run_path

v = run_path("base_plane_verify.py")
R, M, pell = (v[key] for key in ("R", "M", "pell"))
rows = [(11027,5513,[2276,4583]), (30119,1369,[1164,1366]),
        (42403,7067,[2571,2993])]

def W(z):
    return 100*z**4 + 36*z*z + 5

def orbit(p):
    base = (u,z) = pell(2*R,p)
    g,h = pell(2*M,p)
    roots = []
    for k in range(p+1):
        if W(z)%p == 0:
            roots.append(k)
        u,z = (u*g+250*z*h)%p, (u*h+z*g)%p
        if (u,z) == base:
            return k+1, roots
    raise AssertionError(p)

def contract(b, defaults, entries):
    root = ({}, [])
    nodes = 1
    for i,a,r,delta in entries:
        node = root
        for _ in range(a):
            r,digit = divmod(r,b)
            if digit not in node[0]:
                node[0][digit] = ({}, [])
                nodes += 1
            node = node[0][digit]
        node[1].append((i,delta))

    values = list(defaults)
    def fold(node, P, zeros, mass):
        children, updates = node
        for i,delta in updates:
            old = values[i]
            new = old+delta
            if old:
                P /= old
            else:
                zeros -= 1
            if new:
                P *= new
            else:
                zeros += 1
            values[i] = new
        child_mass = mass/b
        ans = F(0) if zeros else (b-len(children))*child_mass*P
        for child in children.values():
            ans += fold(child,P,zeros,child_mass)
        for i,delta in reversed(updates):
            values[i] -= delta
        return ans
    return fold(root,prod((x for x in values if x),start=F(1)),
                values.count(0),F(1)), nodes

entries = []
for i,(p,T,S) in enumerate(rows):
    assert orbit(p) == (T,S)
    g,h = pell(2*M*T,p*p)
    assert (g%p,h%p) == (1,0)
    for k in S:
        u,z = pell(2*(R+M*k),p*p)
        assert (400*z**3+72*z)*(((g-1)*z+u*h)//p)%p
    a = 2 if T%37**2 == 0 else 1
    m = T//37**a
    for r,n in Counter(k%37**a for k in S).items():
        entries.append((i,a,r,-F(p*n,m*(p+1))))

B = prod(p*T for p,T,_ in rows)
touching = []
for p in range(3,42404,4):
    if gcd(p*(p-1)*(p+1),B) == 1:
        continue
    if any(p%d == 0 for d in range(2,isqrt(p)+1)):
        continue
    T,S = orbit(p)
    if S and gcd(p*T,B) > 1:
        touching.append((p,T))
assert touching == [(p,T) for p,T,_ in rows]

dense = sum(prod(1+sum(delta for j,a,r,delta in entries
                        if j == i and t%37**a == r)
                 for i in range(3)) for t in range(37**2))/37**2
assert contract(37,[F(1)]*3,entries) == (dense,9)
assert dense == F(5704197376126235521,5716239301363655940)

nested = [(0,1,1,-F(1)), (0,2,4,F(1,2)), (1,1,1,-F(1,3)),
          (1,2,4,F(1,6)), (2,2,7,-F(1,2))]
assert contract(3,[F(1)]*3,nested)[0] == F(77,108)
naive=prod(1-F(len(S)*p,T*(p+1)) for p,T,S in rows)
assert naive-dense==F(98212662498794917,93906379242802139782320)
print(dense,naive-dense)
