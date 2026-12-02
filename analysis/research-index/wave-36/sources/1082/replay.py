from fractions import Fraction as F
from itertools import combinations_with_replacement as cw, product

C, U, W = 20186395111860173428050, 696150, 156026934144900
K = C - U*(127*103*131*151 + 1)//2
assert all(n % 2 == 0 for n in (C, K, U, W))
assert C > 100 and C-(K+U) >= 2 and 2*(U+W) < C-1
assert F(3, 5)**100 < F(1, 10**6)

def log_bounds(n):
    x = F(n-1, n+1)
    lo = sum(2*x**(2*j+1)/(2*j+1) for j in range(128))
    return lo, lo + 2*x**257/(257*(1-x*x))

_, u2 = log_bounds(2)
l3, u3 = log_bounds(3)
l5, u5 = log_bounds(5)
exps = ((0,0), (C//2,0), (0,C//2), ((K+U)//2,0),
        (0,U//2), (K//2,0), (0,(U+W)//2))
rows = []
for ix in cw(range(7), 6):
    a = sum(exps[i][0] for i in ix)
    b = sum(exps[i][1] for i in ix)
    rows.append((a*l3+b*l5, a*u3+b*u5))
rows.sort()
assert len(rows) == 924
assert min(y[0]-x[1] for x,y in zip(rows, rows[1:])) > 38000*u2

def norm_coeffs(real, imag):
    c = [0]*7
    for p in (real, imag):
        for i,x in enumerate(p):
            for j,y in enumerate(p):
                c[i+j] += x*y
    return c

# Exact interpolation in q1,q2,R. Separate degrees at most 2,2,6.
for q1,q2,R in product(range(3), range(3), range(7)):
    Q = F(R*R,4) + F(3,8)*(3*q1-q2)
    V = R*R + F(3,4)*(3*q1+q2)
    vals = [norm_coeffs((R*Q,V,0,-t), (0,Q,t*R,F(4,t)))
            for t in (2,1,-1)]
    for i,q in enumerate((q1,q2),1):
        assert [x-y for x,y in zip(vals[i],vals[0])] == [0]*4+[9*q,0,9]

h = [(pow(3,a,5)+pow(5,b,5)) % 5
     for a,b in ((C,C),(K+U,U),(K,U+W))]
q1,q2 = (h[0]-h[1]) % 5, (h[0]-h[2]) % 5
assert (q1,q2) == (0,3)
assert (2*pow(3,C,5)+9*q1-3*q2)*pow(8,-1,5) % 5
assert F(8,9) < F(19,20)**2

# At Y=5, R=Y1-4=1 and L=(X0-4)+i(X2-3)=5.
labels = [3**a+5**b for a,b in ((4,2),(0,2),(2,0))]
L, R, Y = complex(5,0), 1, 5
poles = (R*L**2, R*L*L.conjugate(), R*L*L.conjugate())
for h,pole,(x,y) in zip(labels,poles,((0,1),(0,9),(4,9))):
    a,b = int(pole.real), int(pole.imag)
    assert a % Y**2 == b % Y**2 == 0
    c,d = x-a//Y**2, y-b//Y**2
    assert (a+Y**2*c,b+Y**2*d) == (Y**2*x,Y**2*y)
    assert h+x*x+y*y == 107
assert labels == [106,26,10] and labels[0] < 107 <= 2*labels[0]
print("PASS",len(rows),(q1,q2),-2*C,labels,107)
