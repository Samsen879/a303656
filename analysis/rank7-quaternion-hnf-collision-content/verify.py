from itertools import combinations
from math import gcd, isqrt

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def cross(x,y):
    a,b,c = x
    d,e,f = y
    return b*f-c*e, c*d-a*f, a*e-b*d

def conj(q):
    return q[0], *(-x for x in q[1:])

def mul(q,p):
    a,*u = q
    b,*v = p
    return a*b-dot(u,v), *(a*y+b*x+z
                          for x,y,z in zip(u,v,cross(u,v)))

def rot(q,v,N):
    p = mul(mul(q,(0,*v)),conj(q))
    assert p[0] == 0
    inv = pow(dot(q,q),-1,N)
    return tuple(x*inv % N for x in p[1:])

def check(N,v,qs):
    W = [rot(q,v,N) for q in qs]
    S = {}
    for i,j in combinations(range(len(qs)),2):
        s = dot(mul(conj(qs[i]),qs[j])[1:],v)
        S[i,j] = s
        assert gcd(N,*cross(W[i],W[j])) == gcd(N,s)
        assert gcd(N,dot(W[i],W[j])) == gcd(N,s*s)
    for i,j,k in combinations(range(len(qs)),3):
        det = dot(W[i],cross(W[j],W[k]))
        assert gcd(N,det) == gcd(N,S[i,j]*S[i,k]*S[j,k])
    return [gcd(N,s) for s in S.values()]

one = (1,0,0,0)
assert check(65,(5,2,6),[one,(1,1,0,0)]) == [5]
assert 65 == 1**2+8**2
assert check(35,(5,1,3),[one,(1,1,2,0)]) == [7]
assert 35 % 49 == 35

C,rem = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
u = 2370
M = C-u*u
r = pow(2,(M-1)//4,M)
assert not rem and (r*r+1) % M == 0
a,x = M,r
while x*x > M:
    a,x = x,a%x
y = isqrt(M-x*x)
v = x,y,u
assert dot(v,v) == C and all(gcd(C,t)==1 for t in v)

p,q = (1,1,0,0),(1,1,1,1)
assert rot(p,v,C) == (x%C,-u%C,y%C)
assert rot(q,v,C) == (u%C,x%C,y%C)
assert check(C,v,[one,p,q]) == [1,1,1]
print("literal pair contents 1, 1, 1; triple determinant coprime to C")
# Deterministic composite prime-power and ordinary composite controls.
from itertools import product
for N,v in [(27,(1,1,5)),(125,(0,2,11)),(243,(1,11,11)),(35,(5,1,3))]:
    assert dot(v,v)==N and gcd(*v)==1
    qs=[q for q in product(range(3),repeat=4) if gcd(N,dot(q,q))==1]
    n=0
    for j in range(0,len(qs),9):
        check(N,v,[one,*qs[j:j+9]])
        n+=len(qs[j:j+9])
    assert n==len(qs)
print("PASS deterministic unit-norm quaternion controls at 27,125,243,35")
