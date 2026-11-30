from math import prod

pr = (103,127,131,151)
P = prod(pr)
G = 72*P*P
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2),C//2-16

def dif(m):
    M = G*m
    H,h1,h2 = [(pow(3,c,M)+pow(5,d,M))%M for c,d in
               ((C,C),(K+U,U),(K,U+W))]
    d,t = (H-h1)%M,(h1-h2)%M
    assert d%G == t%G == 0
    return d//G,t//G

# |delta / (5**C/G) - 1| < 1/100000, using C and C-U > 100.
assert C-U>100 and 0<K+U<=C
assert 100000*3**100 < 5**100 and 100000 < 5**100
assert 100001*4*5**32 < 100000*139**2*G
assert 99999*4*5**32 > 100000*138**2*G

N = {64:16,27:2,103:0,127:73,131:0,151:0}
physical = {64:(512,128),27:(243,198),103:(103**3,0),
            127:(127**3,127**2),131:(131**3,0),151:(151**3,0)}
assert all(G*N[m]%M == target for m,(M,target) in physical.items())

def gate(m,p):
    d,t = dif(2*m)
    roots = [[] for _ in range(m)]
    for x in range(m):
        roots[x*x%m].append(x)
    out = set()
    for s in range(0,m,2 if m==64 else 1):
        A = 1+s*s
        ai = pow(A,-1,m)
        cs = (t-A)//2 if m==64 else (t-A)*pow(2,-1,m)
        for w in roots[(A*(d+N[m])-cs*cs)%m]:
            v = w-p
            for u in roots[(A*N[m]-v*v)%m]:
                out.add((s,(u+s*p-cs)*ai%m,(v+s*u)*ai%m))
    return out

rs = [r for r in range(1,139) if r%5]
counts = [len(rs)]
for m in (103,131,151,64,27,127):
    rs = [r for r in rs if gate(m,r*pow(5,nu,m)%m)]
    counts.append(len(rs))
assert counts == [111,54,22,11,7,7,7]
assert rs == [2,12,14,22,32,46,104]

d,t = dif(1024)
bad = {((t-1-s*s)**2-4*(1+s*s)*d)%1024 for s in range(0,256,2)}
assert bad == {384,432,768,896,944}
assert bad.isdisjoint({x*x%1024 for x in range(1024)})
rs.remove(32)

heads = {2:((2,0),(0,9)),12:((4,2),(0,16)),14:((2,0),(0,4)),
         22:((2,0),(0,22)),46:((2,0),(0,21)),104:((4,6),(0,6))}
extras = {14:(7,0),22:(11,0),46:(23,4),104:(13,0)}

def full(r,m,l,s,k):
    e = 1
    while r%(l*e)==0:
        e *= l
    R = 2*m if l==2 else m
    M = e*R
    d,t = dif(M)
    p = r*pow(5,nu,M)%M
    A = 1+s*s
    F,rem = divmod((d+k*t+k*(k-1)*A)%M,e)
    assert rem==0
    q = F*pow(p//e,-1,R)%R
    if l==2:
        assert (q-p)%2 == (t-A)%2 == 0
        V,cs = (q-p)//2,(t-A)//2
    else:
        i2 = pow(2,-1,m)
        V,cs = (q-p)*i2,(t-A)*i2
    assert ((cs-s*(p+V)+A*k)**2+V*V)%m == N[m]

for r in rs:
    for m,l,(s,k) in zip((64,27),(2,3),heads[r]):
        full(r,m,l,s,k)
    for l in pr:
        s,k,_ = min(gate(l,r*pow(5,nu,l)%l))
        full(r,l,l,s,k)
    if r in extras:
        l,k = extras[r]
        d,t = dif(l)
        assert (d+k*t+k*(k-1))%l==0   # s=0, extra divisor of p

d,t = dif(5)
assert (d,t)==(0,4) and (d+4*t+4*3*2)%5==0
assert (t+7*2)%5==3
print(counts, sorted(bad), rs)
