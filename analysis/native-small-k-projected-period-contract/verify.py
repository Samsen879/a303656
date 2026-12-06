from math import gcd, lcm, prod

P = 103*127*131*151
G = 72*P*P
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2),C//2-16
Ds = [5**32+G*r*r for r in (46,104)]
L = 2*prod(Ds)
factors = (19,97,211,86104418687354329,
           577,2339,478417,116814309467)
assert Ds==[prod(factors[:4]),prod(factors[4:])]
d = lcm(*(p-1 for p in factors))
assert pow(3,d,L)==1 and d%5==0 and d%25!=0
assert L>4 and gcd(L,5)==1 and pow(3,U,5)!=1

g = 5**4
z0 = (pow(3,U,g*L)-1)%(g*L)
step = pow(3,4*d,g*L)
word,z = [],z0
for _ in range(25):
    word.append(z//g)
    assert z%L==z0%L
    z = z*step%(g*L)
assert z==z0 and word[0]!=word[5]

def dif(m):
    Q = G*m
    h = [(pow(3,a,Q)+pow(5,b,Q))%Q
         for a,b in ((C,C),(K+U,U),(K,U+W))]
    d,t = (h[0]-h[1])%Q,(h[1]-h[2])%Q
    assert d%G==t%G==0
    return d//G,t//G

def fibre(r,m,l,mark,s):
    e = 1
    while r%(l*e)==0:
        e *= l
    R = 2*m if l==2 else m
    M = e*R
    d,t = dif(M)
    p,A = r*pow(5,nu,M)%M,1+s*s
    inv = pow(p//e,-1,R)
    out = set()
    for k in range(M):
        f = (d+t*k+A*k*(k-1))%M
        if f%(2*e if l==2 else e):
            continue
        q = f//e*inv%R
        if l==2:
            if (t-A)%2:
                continue
            V,c = (q-p)//2,(t-A)//2
        else:
            half = pow(2,-1,m)
            V,c = (q-p)*half,(t-A)*half
        if ((c-s*(p+V)+A*k)**2+V*V)%m==mark:
            out.add(k)
    return M,out

def crt(rows,M):
    return sum(v*(M//m)*pow(M//m,-1,m) for m,v in rows)%M

reads = ((64,2,16),(27,3,2),(103,103,0),
         (127,127,73),(131,131,0),(151,151,0))
rows = {
    46: ((2,0),(0,21),(27,94),(0,21),(36,130),(16,101)),
    104:((4,6),(0,6),(2,89),(3,23),(9,96),(17,58)),
}
Ls = []
for r,row in rows.items():
    cells = []
    for (m,l,mark),(s,k) in zip(reads,row):
        M,f = fibre(r,m,l,mark,s)
        assert k in f
        cells.append((M,s,k))
    l,k = (23,4) if r==46 else (13,0)
    d,t = dif(l)
    assert (d+t*k+k*(k-1))%l==0   # s = 0 at the extra prime
    cells.append((l,0,k))

    M = prod(row[0] for row in cells)
    s = crt([(m,u) for m,u,v in cells],M)
    k = crt([(m,v) for m,u,v in cells],M)
    bad = k+M//103
    assert all(bad%m==v for m,u,v in cells if m!=103)
    assert bad%103 not in fibre(r,103,103,0,s)[1]
    s_bad = crt([(m,u if m!=103 else 0) for m,u,v in cells],M)
    assert (s_bad-s)%8==0 and not fibre(r,103,103,0,s_bad)[1]

    D = 5**32+G*r*r
    Ls.append(D*(M//2)//gcd(r//2,M//2))
    print(r,M,s,k)

Lambda = lcm(*Ls)
assert Lambda==2258420651327448641064727228182414167875315954674281572224
assert Lambda.bit_length()==191
print("PASS: exact reduced period and literal six-mark contract")
