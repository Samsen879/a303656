from fractions import Fraction as F
from math import lcm, prod

P = 103*127*131*151
G = 72*P*P
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2),C//2-16
rows = {
    46: ((2,0),(0,21),(27,94),(0,21),(36,130),(16,101)),
    104:((4,6),(0,6),(2,89),(3,23),(9,96),(17,58)),
}
extra = {46:(23,4),104:(13,0)}

def dif(m):
    M = G*m
    H,h1,h2 = [(pow(3,i,M)+pow(5,j,M))%M
               for i,j in ((C,C),(K+U,U),(K,U+W))]
    d,t = (H-h1)%M,(h1-h2)%M
    assert d%G == t%G == 0
    return d//G,t//G

def slope_cell(r):
    reads = [(25,2)]
    for m,l,N,(s,k) in zip((64,27,103,127,131,151),
                           (2,3,103,127,131,151),
                           (16,2,0,73,0,0),rows[r]):
        e = 1
        while r%(l*e)==0:
            e *= l
        R = 2*m if l==2 else m
        M = e*R
        d,t = dif(M)
        p,A = r*pow(5,nu,M)%M,1+s*s
        f = (d+k*t+k*(k-1)*A)%M
        assert f%e==0
        q = f//e*pow(p//e,-1,R)%R
        if l==2:
            assert q%2 == (t-A)%2 == 0
            v,c = (q-p)//2,(t-A)//2
        else:
            inv = pow(2,-1,m)
            v,c = (q-p)*inv,(t-A)*inv
        assert ((c-s*(p+v)+A*k)**2+v*v)%m==N
        reads.append((M,s))
    l,k = extra[r]
    d,t = dif(l)
    assert (d+k*t+k*(k-1))%l==0     # s = 0 at this prime
    reads.append((l,0))
    M = prod(m for m,s in reads)
    s = sum(v*(M//m)*pow(M//m,-1,m) for m,v in reads)%M
    return M,s

cells = [slope_cell(r) for r in (46,104)]
M = lcm(*(m for m,s in cells))
ss = [s for m,s in cells]
assert M==53476639284556800
assert ss==[121382338912002,1527328729269252]
alpha1,alpha2 = [F(r,5**32+G*r*r) for r in (46,104)]
h = alpha2/alpha1
a,b = h.denominator,h.numerator
assert a>100*M and M*a/alpha1<2**210
assert max(alpha1,alpha2)<F(1,10000)

def nearest(x):
    return (2*x.numerator+x.denominator)//(2*x.denominator)

def control(s1,s2):
    f = F(31,50)
    j = nearest(a*(s2-f-h*(s1-f))/M)*pow(b,-1,a)%a
    u = (s1+j*M-f)/alpha1
    j2 = nearest((alpha2*u+f-s2)/M)
    residuals = (s1+j*M-alpha1*u,s2+j2*M-alpha2*u)
    assert all(F(61,100)<v<F(63,100) for v in residuals)
    return j,j2

print(cells)
print("finite pass:",control(*ss))
print("depth-one fail:",control(0,0))
assert (75*F(3,5)-1)**2+27**2 > F(4900,2)
assert (77*F(16,25)+1)**2+32**2 < F(3,4)*4800
