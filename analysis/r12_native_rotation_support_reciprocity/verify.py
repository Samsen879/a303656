from math import gcd

E,U,W = 20186395111860173428050,696150,156026934144900
K = E-U*(127*103*131*151+1)//2
es = (E//2,(K+U)//2,K//2,U//2,(U+W)//2)

def row(m):
    return [pow(b,e,m) for b,e in zip((3,3,3,5,5),es)]

def bit(a,p):
    t = pow(a%p,(p-1)//2,p)
    assert t in (1,p-1)
    return int(t!=1)

def vu(n,p,k):
    n %= p**k
    assert n
    e = 0
    while n%p==0:
        n //= p
        e += 1
    return e,n%p

for p,i,expected in ((53,27590,(0,1)),
                     (101,296344,(1,0)),
                     (137,931837,(0,0))):
    M = p**3
    assert i*i%M == M-1
    x,u,v,z,w = row(M)
    for sign,want in zip((1,-1),expected):
        vals = [vu((v+sign*t*i*w)*(u-t*i*z),p,3) for t in (1,-1)]
        assert [bit(g,p) for a,g in vals if a%2] == [want]
assert [(bit(p,5),bit(p,67),bit(2,p)) for p in (53,101,137)] == \
       [(1,1,1),(0,1,1),(1,1,0)]
assert bit(101,137)==0

m,n,q = 201631916915,2641583466972,2649267567253
assert q==101**3*137**3 and m*m+n*n==q*q and gcd(gcd(m,n),q)==1

def num(M):
    x,u,v,z,w = row(M)
    return (q*(4*x*x-u*u-v*v-z*z-w*w)
            +2*(m*(u*v-z*w)+n*(u*w+z*v)))%M

for p,g in ((101,4),(137,19)):
    a,b = vu(num(p*p),p,2)
    assert a==1 and b*pow(q//p**3,-1,p)%p==g and bit(g,p)==0
assert [num(p)*pow(q,-1,p)%p for p in (5,67,243)] == [1,64,162]
print("PASS")
