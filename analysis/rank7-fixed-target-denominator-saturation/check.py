from fractions import Fraction as F
from math import gcd, isqrt, lcm

P, d = 39929, 4881
C, rem = divmod(3**540+5**270+7986363-3**113-5**200, 441*P)
assert rem == 0 and C.bit_length() == 832
a = 68248115439546959849817435571092475379441525015751864585003434745847789594235503208832147887304406718898971078813839167419831
b = 142991727069295733093077558431480169822414060291263111500248325524833351284140893769883117806547903152781318606457660987374980
x = 126486535191847620663967929100395960554098739324243886260240298197442372808914657019468991688747949101449162963713572879118427
y = 95423245000739644803107651060481140277995385197770424227723410472159704702682958594252363190364843574756710858422206648212562
assert a*a+b*b-32*d == x*x+y*y+746**2*d == C
assert gcd(C,2*d*128*746) == 1
rr, ii = a*(x-y)+b*(x+y), a*(x+y)-b*(x-y)
assert (rr*rr+ii*ii+(8*746*d)**2)%C == 0
assert all(gcd(C,t)==1 for t in (a,b,x,y,rr,ii))

def sat(n,k):
    return gcd(n,pow(k,n.bit_length(),n))

def packet(n,X,Z):
    assert n>0 and n%2 and gcd(n,P)==gcd(X,Z)==1 and Z>0
    T = P*n
    G = gcd(X*X,T)
    U,V = X*X//G,T*Z*Z//G
    assert gcd(U,V)==1
    L = gcd(n,U*V)
    deep,shallow = sat(n,U),sat(n,V)
    S = deep*shallow
    H = gcd(X,n//S)
    assert S==sat(n,L) and S*H*H==n and gcd(S,H)==1
    return U,V,L,S,H,deep

def ggcd(z,w):
    while w != (0,0):
        x,y = z
        a,b = w
        n = a*a+b*b
        r = (2*(x*a+y*b)+n)//(2*n)
        s = (2*(y*a-x*b)+n)//(2*n)
        z,w = w,(x-r*a+s*b,y-r*b-s*a)
    return z

def decode(n,a,X,Z,Y0):
    U,V,L,S,H,_ = packet(n,X,Z)
    M = P*n-a*a
    assert gcd(a,n)==1 and (Y0*Y0-M*(U-V)*(U-4*V))%L==0
    if S==1:
        return H,0
    r = Y0*pow(a*(U+2*V),-1,L)%L
    for _ in range(n.bit_length().bit_length()):
        r = (r-(r*r+1)*pow(2*r,-1,S))%S
    assert (r*r+1)%S==0
    A,B = ggcd((S,0),(r,1))
    assert A*A+B*B==S and gcd(A,B)==1
    return H*A,H*B

assert all(packet(C,t,1)[2:] == (C,C,1,1) for t in (a,b,x,y,rr,ii))

# Actual inert-square content, actual odd-inert failure, and strict modulus saving.
assert packet(245,7,1)[2:5] == (5,5,7)
assert sorted(map(abs,decode(245,1,7,1,2))) == [7,14]
U,V,L,S,H,_ = packet(133,7,1)
assert (L,S,H) == (133,133,1)
assert pow((P*133-1)*(U-V)*(U-4*V),3,7) == 6
assert packet(125,5,1)[2:5] == (5,125,1)
r,s = decode(125,1,5,1,2)
assert r*r+s*s == 125 and gcd(r,s)==1

# O3's 245 control, followed by rotations to two fixed rational targets.
def add(z,w): return tuple(a+b for a,b in zip(z,w))
def conj(z): return z[0],-z[1]
def scale(k,z): return tuple(k*t for t in z)
def mult(z,w):
    x,y = z
    a,b = w
    return x*a-y*b,x*b+y*a

def quat(a,b,c,e):
    return ((F(a)+F(c,2),F(b)+F(e,2)),(F(c,2),F(e,2)))

def qmult(u,v):
    A,B = u
    X,Y = v
    return (add(mult(A,X),scale(d,mult(B,conj(Y)))),
            add(mult(A,Y),mult(B,conj(X))))

def norm(u):
    A,B = u
    return sum(t*t for t in A)-d*sum(t*t for t in B)

def den(u):
    A,B = u
    return lcm(*(t.denominator for t in add(A,scale(-1,B))+scale(2,B)))

beta = quat(11,140,4,0)
u = quat(141578,97641,0,-4884)
v = tuple(scale(F(1,7),z) for z in quat(-3357872,-3983659,-103432,-110440))
assert (norm(beta),norm(u),norm(v)) == (245,1,1)
for rot,g,cost in (
    (quat(1,0,0,0),quat(7,14,0,0),7),
    (quat(F(3,5),F(-4,5),0,0),quat(F(77,5),F(14,5),0,0),35),
    (quat(F(5,13),F(12,13),0,0),quat(F(-133,13),F(154,13),0,0),91),
):
    vp = qmult(v,rot)
    assert norm(vp)==1 and norm(g)==245
    assert qmult(qmult(u,beta),vp)==g and den(u)*den(vp)==cost

print("PASS: O3 identities, congruence controls, and exact denominator costs")
