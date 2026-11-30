from math import gcd, isqrt, lcm
from fractions import Fraction as Fr

Q = 103*131*151
G = 72*(127*Q)**2
C,U,W = 20186395111860173428050,696150,156026934144900
K = C-U*(127*Q+1)//2

def diff(q):
    n = G*q
    h = [(pow(3,a,n)+pow(5,b,n))%n for a,b in
         ((C,C),(K+U,U),(K,U+W))]
    out = [divmod((h[0]-x)%n,G) for x in h[1:]]
    assert all(r==0 for _,r in out)
    return tuple(x for x,_ in out)

def mul(v,w):
    a,b = v
    c,d = w
    return a*c-b*d,a*d+b*c

def N(v):
    return v[0]**2+v[1]**2

def crt(x,m,y,n):
    return x+m*((y-x)*pow(m,-1,n)%n)

M = 675000972338472822528
rho = (23116972699994078524,334106340319952614135)
B = 23*M
a0,b = 17033587109147580385,35119925101210372724
V = a0,b
n0 = N(V)
assert gcd(n0,B)==1 and gcd(a0,b)==1
e = mul((rho[0]-2,rho[1]-1),V)
e = tuple(crt(crt(x%M,M,0,23),B,int(i==0),n0)
          for i,x in enumerate(e))
assert all((x-y)%n0==0 for x,y in zip(e,(1,0)))
assert all(x%23==0 for x in e)
k,l = e[0]-b,e[1]+2*b
j,c = e[1],-b*k

S = lcm(B,b,N(e))
h = abs(k-2*l)
assert h and gcd(gcd(h,a0+l),S)==1
h0 = h
while gcd(h0,S)>1:
    h0 //= gcd(h0,S)
a0 = crt(a0%S,S,1-l,h0)
S *= h0

disc = j*j-4*c
assert j>0 and disc>0 and isqrt(disc)**2!=disc

def coefficients(b,k,l,D,E):
    j,c = l-2*b,-b*k
    p2 = 5*b-2*l
    A = D//2+b*(4*k+2*l)-2*b*b-j*p2-2*(j*j-c)
    B = l*(D//2)-b*E+b*(k*k+l*l)-2*l*b*b-c*p2-2*j*c
    return A,B,B*B-j*A*B+c*A*A

A0,B0,_ = coefficients(b,k,l,0,0)
assert max(abs(A0),abs(B0),S,abs(j),abs(c),abs(l),abs(k),b)<2**1200
assert C>100000 and G<2**64 and max(K+U,U+W)<=C-8

def reconstruct(a,D,E):
    d,f = 2*a+k,a+l
    J = a*a+j*a+c
    L,R = D//4-a*a-b*b,E-d*d-f*f
    return Fr(2*f*L-b*R,2*J),Fr(a*R-2*d*L,2*J)

def residue(q):
    a = a0%(8*q)
    z = reconstruct(a,*diff(8*q))
    return tuple(x.numerator*pow(x.denominator,-1,q)%q for x in z)

qs = (64,27,103,127,131,151)
assert tuple(N(residue(q))%q for q in qs)==(16,2,0,73,0,0)
p = 19427
x,y = residue(p*p)
early = (x+2*(a0%(p*p)),y+2*b)
assert all(x%p==0 for x in early) and any(x%(p*p) for x in early)
assert N(V)%23 and (a0*a0+j*a0+c)%23
assert all(x.denominator%23 for x in reconstruct(a0%92,*diff(92)))

# 同余差值下的完整有理重建与结果式反控。
a = a0+S*2**1000
D0,E0 = diff(8*B)
D = D0+8*B*((a*a-D0)//(8*B))
E = E0+8*B*((D-E0)//(8*B))
z = reconstruct(a,D,E)
assert N((z[0]+2*a,z[1]+2*b))-N(z)==D
assert N((z[0]+2*a+k,z[1]+a+l))-N(z)==E
assert 0<N(z)<D
J = a*a+j*a+c
AA,BB,R = coefficients(b,k,l,D,E)
assert (2*J*z[0]-AA*a-BB)%J==0
assert R%J and any(x.denominator!=1 for x in z)

# 真实整数正控。同一公式此时必须通过。
H,h1,h2 = [3**x+5**y for x,y in ((4,3),(0,0),(2,1))]
assert H<274<=2*H
assert [H+N((-8,-2)),h1+N((-16,4)),h2+N((-16,-2))]==[274]*3
# a=-4, b=3, k=0, l=4 -> phi=(-4,3), beta=(-8,0), J=24.
assert (-4)**2+(4-2*3)*(-4)==24
_,_,R1 = coefficients(3,0,4,H-h1,H-h2)
assert R1 and R1%24==0
print("PASS",S.bit_length(),J.bit_length(),R1)

assert tuple(abs(v).bit_length() for v in (b,k,l,j,c,A0,B0,S))==(65,204,203,203,269,271,473,735)
