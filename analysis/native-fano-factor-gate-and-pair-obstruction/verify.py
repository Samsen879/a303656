from math import isqrt, prod

cs = (20748,45220,13260,184756,15708,20020,12540)
ps = (73,1181,29,5501,53,956353,5301533)
alpha = tuple(c//2 for c in cs)
M = prod(p*p for p in ps)
assert all(p%4 == 1 and all(p%d for d in range(2,isqrt(p)+1))
           for p in ps)
for i,p in enumerate(ps,1):
    for j,c in enumerate(cs,1):
        r = (1-pow(3,c,p*p))%(p*p)
        assert r and (r%p == 0) == bool((i&j).bit_count()%2)

a64 = tuple(pow(3,t,64) for t in alpha)
assert set(a64) == {9,25,41,57}

def unit_ok(r, parity):
    r %= 64
    b = r & -r
    return r == 0 or b > 16 or r//b%4 == 1+2*parity

for bits in range(128):
    E = tuple(bits >> j & 1 for j in range(7))
    found = {u for u in range(64) if all(
        unit_ok(u-a,e) and unit_ok(u+a,e) for a,e in zip(a64,E))}
    wanted = ({u for u in range(64) if u%16 == (5 if E[0] else 11)}
              if len(set(E)) == 1 else set())
    assert found == wanted
    assert all((u-a)%8 and (u+a)%8 for u in found for a in a64)

def gate(c,p,d):
    m = p*p
    mask = 0
    for bit,s in enumerate((1,-1)):
        t = (s-pow(3,c//2,m))*pow(d,-1,m)%m
        if t == 0 or pow(t,(p-1)//2,p) == 1:
            mask |= 1 << bit
    return mask

G = {d: [[gate(c,p,d) for p in ps] for c in cs] for d in (1,2,3,6)}
assert G[1] == G[6] and G[2] == G[3]
assert all(0 in row for row in G[1])
assert [j for j,row in enumerate(G[2],1) if all(row)] == [2,4,7]
assert [tuple(G[2][j-1][i] for i in (0,4)) for j in (2,4,7)] == [
    (1,2), (1,1), (1,2)]
T = 3**max(t for j,t in enumerate(alpha,1) if j != 4)
a = 3**alpha[3]
assert 5*T*T < a

def crt(rows):
    z,m = 0,1
    for r,p in rows:
        z += m*((r-z)*pow(m,-1,p)%p)
        m *= p
    return z

k0 = 8732953510580026147810689787569370037240378698023
small = ((1,7),(2,11),(1,19),(2,23),(1,31))
k = crt(((k0,M),(1,2),(1,3),*small))
b = 3**(cs[3]//4)
U = a+2*k*k
H,n = 25+a*a,25+U*U
assert U%M == 1 and U%16 == 11 and U%3 != 0
assert H < n <= 2*H and n-H == (2*k*b)**2+(2*k*k)**2
assert all((U*U-pow(3,c,p))%p for _,p in small for c in cs)
print(k)
print("PASS: dyadic gate, signed pair obstruction, marked endpoint")
