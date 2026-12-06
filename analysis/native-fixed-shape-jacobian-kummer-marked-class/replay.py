from math import prod

ps = (103, 127, 131, 151)
R = (prod(ps) + 1)//2
C, U, V = 20186395111860173428050, 696150, 156026934144900
r = 2349199168378848088
labels = ((R-1, R), (R, R-1))

def coeff(m):
    d = [(pow(3,C,m)-pow(3,C-U*x,m)) % m for x,y in labels]
    e = [(pow(5,C,m)-pow(5,C-V*y,m)) % m for x,y in labels]
    a = [(e[i]+(1+r*r)*d[i]) % m for i in range(2)]
    b = [d[i]*e[i] % m for i in range(2)]
    c = [(4*r*r*b[i]-a[i]**2) % m for i in range(2)]
    j = (sum(c)+(a[0]-a[1])**2) % m
    k = prod(c) % m
    h = (j*j-4*k) % m
    assert h == 16*r*r*(r*r*(b[0]-b[1])**2 +
                         (a[0]-a[1])*(a[0]*b[1]-a[1]*b[0])) % m
    return d,e,a,b,c,j,k,h

def vu(n,p):
    assert n
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v,n % (8 if p == 2 else p)

def char(a,p):
    return {1:1,p-1:-1}[pow(a%p,(p-1)//2,p)]

def q(i,F,m):
    _,_,a,b,*_ = coeff(m)
    return (r*r*F*F+a[i]*F+b[i]) % m

data = ((0,2,(20,1),(64,39),(0,85,40)),
        (127**2,2,(44,20),(112,15),(1,1,122)),
        (0,1,(38,53),(76,55),(0,15,70)),
        (0,3,(13,6),(125,26),(0,30,36)))
for p,(off,F,roots,alpha,read) in zip(ps,data):
    d,e,a,b,c,j,k,h = coeff(p**12)
    assert vu(r,p)[0] == (1 if p == 127 else 2)
    assert tuple(vu(z,p)[1] for z in d) == alpha
    assert all(vu(z,p)[0] == 1 for z in d+e)
    assert F*r*r % p**3 == off
    assert tuple(z%p**3//p**2 for z in [off]+
                 [off+d[i]+e[i] for i in range(2)]) == read
    for i,s in enumerate(roots):
        assert q(i,F,p**3) == p*p*(s*s%p) and s%p
    assert [vu(z,p)[0] for z in (j,k,h)] == [4,8,8 if p==127 else 10]
    if p != 127:
        x0 = (a[0]//p**2)*(a[1]//p**2)%p
        assert (x0,char(x0,p)) == {103:(1,1),131:(2,-1),151:(23,-1)}[p]

d,e,a,b,c,j,k,h = coeff(2**29)
assert vu(r,2)[0] == 3
assert [vu(z,2) for z in d+e+a+b] == [
    (4,1),(3,5),(4,1),(5,1),(5,1),(3,1),(8,1),(8,5)]
assert [vu(z,2)[0] for z in (j,k,h)] == [9,16,24]
passes = []
for depth in range(-3,10):
    for unit in (1,5):
        z = unit << (depth+3)
        if all(v%2 == 0 and odd == 1 for v,odd in
               (vu(r*r*z*z+8*a[i]*z+64*b[i],2) for i in range(2))):
            passes.append((depth,unit))
assert passes == [(1,1),(7,1),(7,5)]

b1,b2 = (C-U*x for x,y in labels)
assert b1 == b2+U and b2>20 and b1%2 == b2%2 == 0
d,e,a,b,c,j,k,h = coeff(3**21)
assert r%3 == 1 and [vu(z,3) for z in e+a] == [(5,1),(4,2)]*2
assert [vu(z,3)[0] for z in (j,k)] == [9,18]
assert [vu(q(i,F,3**16),3) for F in (9,81) for i in range(2)] == [
    (4,1),(4,1),(8,1),(10,1)]
assert vu(27,3)[0] == 3
assert all(vu(q(i,27,3**16),3) == (6,1) for i in range(2))

def signs(p):
    return tuple(char(-vu(z,p)[1],p) for z in coeff(p**8)[4])

assert signs(23)[0] == -1
assert signs(127) == (1,-1)
assert signs(131) == signs(151) == (1,1)
print("PASS: native six local tests; Kummer obstruction; rank >= 2 if Gram")
print("v3(J^2-4K) =", b2+13)
