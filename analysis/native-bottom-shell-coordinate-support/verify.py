from math import prod

Q = 103*131*151
P = 127*Q
G = 72*P*P
C,U = 20186395111860173428050,696150
K = C-U*((P+1)//2)

mu = 32045
N = 16*Q*Q*mu
assert mu == 2**2 + 179**2
marks = ((64,16),(27,2),(103,0),(127,73),(131,0),(151,0))
assert all(N%m == a for m,a in marks)

def first_early(m):
    M = G*m
    H = (pow(3,C,M)+pow(5,C,M))%M
    h1 = (pow(3,K+U,M)+pow(5,U,M))%M
    d = (H-h1)%M
    assert d%G == 0
    return (N+d//G)%m

mods = (3,25,64,11,17,169)
res = tuple(first_early(m) for m in mods)
assert res == (2,5,20,10,2,26)

def squares(m):
    return {x*x%m for x in range(m)}

assert {(a,b) for a in squares(64) for b in squares(64)
        if (a+b)%64==20} == {(4,16),(16,4)}
assert (10-4)%11 not in squares(11)
assert (2-16)%17 not in squares(17)

M = prod(mods)
def crt(values):
    return sum(x*(M//m)*pow(M//m,-1,m)
               for x,m in zip(values,mods))%M

x = crt((1,1,2,1,1,1))
y = crt((1,2,4,3,1,5))
control = x*x+y*y
assert (x,y) == (40293826,135109252)
assert tuple(control%m for m in mods) == res
print("PASS", res, control)
