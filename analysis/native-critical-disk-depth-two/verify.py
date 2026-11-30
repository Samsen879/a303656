from itertools import product

P = 103*127*131*151
G = 72*P*P
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2),C//2-16

rows = {
    2:   ((2,0),(0,9),(26,55),(0,65),(35,119),(15,75)),
    12:  ((4,2),(0,16),(9,13),(3,68),(51,61),(30,122)),
    14:  ((2,0),(0,4),(48,26),(3,84),(56,116),(19,35)),
    22:  ((2,0),(0,22),(29,39),(5,32),(24,41),(26,55)),
    46:  ((2,0),(0,21),(27,94),(0,21),(36,130),(16,101)),
    104: ((4,6),(0,6),(2,89),(3,23),(9,96),(17,58)),
}
extra = {14:(7,0),22:(11,0),46:(23,4),104:(13,0)}

def dif(m):
    M = G*m
    h = [(pow(3,a,M)+pow(5,b,M))%M
         for a,b in ((C,C),(K+U,U),(K,U+W))]
    d,t = (h[0]-h[1])%M,(h[1]-h[2])%M
    assert d%G==t%G==0
    return d//G,t//G

def lift(M,d,t,A,target=0,leading=1):
    z,j = 0,1
    while j<M:
        j = 5 if j==1 else min(M,j*j)
        z = (z-(d+(t-A)*z+leading*A*z*z-target)
             *pow(t-A+2*leading*A*z,-1,j))%j
    return z

def quadratic(s,M):
    d,t = dif(625*M)
    assert d%625==0
    A = 1+s*s
    z = lift(M,d//625,t,A,leading=625)
    inv = pow(t-A+1250*A*z,-1,M)
    w = 625*z*z-z
    c1 = -2*s*w*inv%M
    return -(w+2*s*(1250*z-1)*c1+625*A*c1*c1)*inv%M

centers = [[s for s in range(125) if s%5==u and quadratic(s,125)==0]
           for u in (2,3)]
assert centers==[[82],[43]]
assert all((1+s*s)%125==100 for s in (82,43))

for r,row in rows.items():
    for m,l,N,(s,k) in zip(
        (64,27,103,127,131,151), (2,3,103,127,131,151),
        (16,2,0,73,0,0), row
    ):
        e = 1
        while r%(e*l)==0:
            e *= l
        R = 2*m if l==2 else m
        M = e*R
        d,t = dif(M)
        p,A = r*pow(5,nu,M)%M,1+s*s
        f = (d+t*k+A*k*(k-1))%M
        assert f%e==0
        q = f//e*pow(p//e,-1,R)%R
        if l==2:
            assert q%2==(t-A)%2==0
            v,c = (q-p)//2,(t-A)//2
        else:
            half = pow(2,-1,m)
            v,c = (q-p)*half,(t-A)*half
        assert ((c-s*(p+v)+A*k)**2+v*v)%m==N
    if r in extra:
        l,k = extra[r]
        d,t = dif(l)
        assert (d+t*k+k*(k-1))%l==0  # s = 0

M = 5**8
d,t = dif(M)
s,A = 82,1+82**2
unit = (t-A)*s*pow(A//25,-1,25)%25
assert unit%5
roots = {}
for r,sign in product(rows,(1,-1)):
    target = 2*r*sign*unit*(M//25)
    k = lift(M,d,t,A,target)
    assert (d+t*k+A*k*(k-1)-target)%M==0
    roots.setdefault(k,[]).append((r,sign))
assert len(roots)==10
assert len({k%(M//25) for k in roots})==1
assert sorted(v for v in roots.values() if len(v)>1)==[
    [(46,-1),(104,1)],[(46,1),(104,-1)]
]
assert len({r*sign%125 for r,sign in product(rows,(1,-1))})==12

def zero_slopes(r):
    l = 103
    d,t = dif(l)
    p = r*pow(5,nu,l)%l
    return {s for s in range(l) for k in range(l)
            if (d+t*k+(1+s*s)*k*(k-1)-p*p)%l==0
            and ((2*k-1)*(1+s*s)-2*p*s+t)%l==0}

assert zero_slopes(46)=={27,76}
assert zero_slopes(104)=={2,4,99,101}
assert not zero_slopes(46)&{-s%103 for s in zero_slopes(104)}
print("PASS: depth two only, six native cells, signed collision veto")
