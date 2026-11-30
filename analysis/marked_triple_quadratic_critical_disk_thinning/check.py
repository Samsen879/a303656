from fractions import Fraction as F

P = 103*127*131*151
G = 72*P*P
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2),C//2-16
a0,a1 = (7*nu+23)//24,13*nu//40
b0,b1 = (nu+2)//3+1,9*nu//25
e0,e1 = nu//50+1,nu//10+1

assert a0<a1<b0<b1 and e1<b0
assert 3*(a1-1)<nu-e0+1-4
assert 2*(b1-1)+e1-1<nu-e1+1-4
assert 3*b0>=nu+3
assert 1000*(K+U)>999*C and 3**999>2*5**680
assert C//1000>300 and 2**300>2*G*5**30
assert 6*126<800 and 3**10<5**7 and 2**16<5**7
assert 2*F(5,3)**2*F(5,2)**3+4*F(5,2)**3+5<155

# Six-mark slope counts and read periods from literal quotient projection.
cells = ((1284096,1788516364032), (1198080,10731098184192),
         (2050048,12519614548224), (7434240,19673680004352),
         (1931776,41135876372736), (31629312,93002850929664))
total = sum(F(l,m) for l,m in cells)
assert total==F(94178,53562339027) and 155*total<F(1,3600)

def jet(s,n):
    M = 5**n
    Q = 625*M*G
    h = [(pow(3,a,Q)+pow(5,b,Q))%Q
         for a,b in ((C,C),(K+U,U),(K,U+W))]
    d,T = (h[0]-h[1])%Q,(h[1]-h[2])%Q
    assert d%(625*G)==T%G==0
    d,T = d//(625*G),T//G
    A,z,j = 1+s*s,0,1
    while j<M:
        j = 5 if j==1 else min(j*j,M)
        z = (z-(d+(T-A)*z+625*A*z*z)
             *pow(T-A+1250*A*z,-1,j))%j
    inv = pow(T-A+1250*A*z,-1,M)
    w = 625*z*z-z
    c1 = -2*s*w*inv%M
    c2 = -(w+2*s*(1250*z-1)*c1+625*A*c1*c1)*inv%M
    c3 = -((1250*z-1)*(c1+2*s*c2)
            +625*(2*A*c1*c2+2*s*c1*c1))*inv%M
    return z,c2,c3

centers = []
for phase,cubic in ((2,2),(3,3)):
    assert jet(phase,1)[1:] == (0,cubic)
    center = phase
    for n in range(2,7):
        lifts = [center+j*5**(n-1) for j in range(5)
                 if jet(center+j*5**(n-1),n)[1]==0]
        assert len(lifts)==1
        center, = lifts
    centers.append(center)

    for e in (1,2,3):
        b = e+1
        s0 = center+5**e
        ss = [s0+i*5**b for i in range(3)]
        zs = [jet(s,2*b+e+1)[0] for s in ss]
        det = ((ss[1]-ss[0])*(zs[2]-zs[0])
               -(ss[2]-ss[0])*(zs[1]-zs[0]))
        assert det%5**(3*b+e)==0 and det%5**(3*b+e+1)!=0

assert centers==[14332,1293]
print("PASS: two critical disks, exact quadratic valuations, combined count")
