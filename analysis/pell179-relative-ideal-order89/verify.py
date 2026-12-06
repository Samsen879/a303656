from math import isqrt

m, n = 613590458955180371844510249, 97878267571257928334499190
D = 90*m*m*n*n - m**4 - 1525*n**4
p = 179
assert D.bit_length() == 355 and D%4 == D%p == 3
g = 20 * pow(-18, -1, p) % p
assert g == 158 and pow(g, 89, p) == 1
assert (1-D)*39**2 % p == 1 and 2*(1-D)*39 % p

a0 = isqrt(D)
assert a0*a0 < D < (a0+1)**2
M, b, a = 0, 1, a0
X0, X, Y0, Y = 0, 1, 1, 0
bits = 0
for j in range(10**6):
    X0, X = X, (a*X+X0)%p
    Y0, Y = Y, (a*Y+Y0)%p
    M = b*a-M
    b, rem = divmod(D-M*M,b)
    assert rem == 0 and b > 1
    a = (a0+M)//b
    bits += a.bit_length()-1
    if j == 27956:
        assert (X,Y) == (39,39)
        assert b == 183372368584551932577532079258055866509376647716221390
assert bits == 1252286
print(bits)

from fractions import Fraction as Q
def add(P,S):
    if P is None: return S
    if S is None: return P
    x,y=P; a,b=S
    if x==a and y==-b:return None
    s=(3*x*x-140*x+1525)/(2*y) if P==S else (b-y)/(a-x)
    u=s*s+70-x-a
    return u,s*(x-u)-y
P=(Q(25),Q(100))
S=None
for _ in range(10): S=add(S,P)
x,y=S
assert x==Q(m,n)**2 and (2*m*n)**2*(5-(y/(2*x))**2)==D
def mul(T,U,d):
    x,y=T; a,b=U
    return x*a+d*y*b,x*b+y*a
T=(1,0)
for j in range(45):
    T=mul(T,(2,1),3)
    assert T[0]**2-3*T[1]**2==1
assert tuple(v%179 for v in T)==(140,140)
a=91*179
d=a*a+182
x=a*179+1
assert (d,x)==(265331703,2915732) and d%4==d%179==3
assert x*x-d*179**2==1 and x%179==1
assert all((a*y)**2<d*y*y+1<(a*y+1)**2 for y in range(1,179))
print("chart and exact positive/negative controls verified")
