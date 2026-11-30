from math import gcd, prod

ps = (103, 127, 131, 151)
P = prod(ps)
S = 6*P
G = 2*S*S
R = (P+1)//2
C, U, V = 20186395111860173428050, 696150, 156026934144900
q, r = 1591, 445932687443
root_r = 5198532848

def gaps(i, m):
    j, l = ((R-1,R), (R,R-1))[i]
    return ((pow(3,C,m)-pow(3,C-U*j,m))%m,
            (pow(5,C,m)-pow(5,C-V*l,m))%m)

def delta(i, m):
    z = sum(gaps(i,G*m)) % (G*m)
    assert z % G == 0
    return z//G

def T(m):
    return (delta(1,m)-delta(0,m)) % m

def u1(q, m):
    z = T(2*q*m)
    assert z % q == 0 and (z//q-q) % 2 == 0
    return ((z//q-q)//2) % m

def A(m):
    return (u1(q,m)**2-delta(0,m)) % m

def B(m):
    return 4*r*pow(5,C//2,m) % m

assert C%2 == 0 and C-V*R == U
assert gcd(r,30*P) == 1 and T(2*q) == q
assert 2*(U+V) < C-U*R-1 and 3**100 > q*q*G
assert A(5) == 1 and A(64) == 0
assert root_r**2 % r == A(r) == 165260222398
assert G//8 % 4 == 1 and B(8) == 4
assert (pow(3,C,8)+pow(5,C,8)) % 8 == 2
assert (pow(3,C,9)+pow(5,C,9)) % 9 == 1

rows = ((27,1,1,16), (103,0,0,38), (127,0,33,6),
        (131,0,0,57), (151,0,0,50))
for m,x,y,b in rows:
    assert gcd(2*B(m),m) == 1 and B(m) == b
    assert (x*x-A(m)-b*b-2*b*y) % m == 0
    assert G*(x*x+y*y) % (243 if m==27 else m**3) == \
           {27:198,127:127**2}.get(m,0)

for p,want in zip(ps, ((85,40),(1,122),(15,70),(30,36))):
    _,x,y,b = next(row for row in rows if row[0]==p)
    for i,v in enumerate(want):
        u = u1(q,p)+i*q
        assert G*(u*u+(y+b)**2) % p**3 == v*p*p
        assert G*(u*u+(y+b)**2-x*x-y*y) % p**3 == \
               sum(gaps(i,p**3)) % p**3

# Replay the same doubling lift to a small precision.
xi,k = 1,1
while k < 128:
    k *= 2
    m = 5**k
    xi = (xi+A(m)*pow(xi,-1,m))*pow(2,-1,m) % m
    assert xi*xi % m == A(m)

assert (delta(0,131)-u1(1,131)**2) % 131 == 110
assert pow(110,65,131) == 130

J = 27*P
bound = 2+G*((1+8*r*J)**2+(2*J+8*r*J*J+2*r+1)**2)
assert bound < 10**84 and bound.bit_length() < C
print("PASS: exact factor, six physical markers, 5-adic lift, negative control, height cap")
