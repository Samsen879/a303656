from itertools import product

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
C = (-14, -7, 1, -17)
k = 316926446537731234617742133

def power(e, n):
    def mul(x, y):
        return ((x[0]*y[0]+250*x[1]*y[1]) % n,
                (x[0]*y[1]+x[1]*y[0]) % n)
    a, b = (1, 0), (39480499, 2496966)
    while e:
        if e & 1:
            a = mul(a, b)
        e //= 2
        b = mul(b, b)
    return a

def mat(q):
    a, b, c, d = C
    return q+a, -2*q+b, 2*q+c, q+d

def witnesses(h, p):
    q = pow(79, h, p)
    a, b, c, d = mat(q)
    for x, y in product(range(p), repeat=2):
        u, v = a*x+b*y, c*x+d*y
        if (x*x+y*y-1) % p == 0 and (u*u+v*v-q*q) % p == 0:
            yield x, y, 4*(x*(b*u+d*v)-y*(a*u+c*v)) % p

for p in (11, 19, 31):
    assert power(R,p*p) == power(M,p*p) == (1,0)
periods = {11:10, 19:18, 31:30}
for p, L in periods.items():
    assert [h for h in range(1,L+1) if pow(79,h,p)==1] == [L]
ph = {p:[h for h in range(L) if list(witnesses(h,p))]
      for p,L in periods.items()}
assert ph == {11:[0,1,2,3,6], 19:[2,7], 31:[0,6,7,16,17,18,27,28]}
assert [h for h in range(90)
        if h%18 in ph[19] and h%30 in ph[31]] == [7]
assert pow(79,7,11) == 7
assert tuple(t%11 for t in mat(7)) == (4,1,4,1)
assert pow(21,5,11) == 10

a,b,c,d = C
assert (a+2*c,b+2*d,-2*a+c,-2*b+d) == (-12,-41,29,-3)
assert sum(x*x for x in C) == 535 and a*d-b*c == 245
p = 79**15
Z = power(2*(R+M*k),p)[1]
assert (1+30*(Z*pow(3,-1,p))**2)%p == 54*79**14
assert list(witnesses(7,19)) == [(0,1,0),(0,18,0)]
assert (7,13,11) in list(witnesses(7,31))
assert not list(witnesses(7,11))

h,p = 637,19
q = pow(79,h,p**3)
a,b,c,d = mat(q)
f,g,j = a*a+c*c,a*b+c*d,b*b+d*d
assert g%p == 0 and (j-q*q)%p**2 == 0
r,t,u = (f-j)%p,2*(g//p)%p,((j-q*q)//p**2)%p
assert (r,t,u) == (13,15,16)
assert (r*14**2+t*14+u)%p == 0 and (2*r*14+t)%p == 18
assert (7,13,11) in list(witnesses(h,31))
assert not list(witnesses(h,11))

n,L = 4259**2,1209556
assert R%L == 40 and M%L == 0 and power(L,n) == (1,0)
Z = power(80,n)[1]
assert (2*(500*Z**4+180*Z*Z)+73)%n == 4259*4017
print("PASS: whole-template exclusion, native controls, e=73")
