from math import gcd

b, c, T = 3**46189, 3**11305, 3**34884
A, B = (b*b-c*c)//2, (b*b+c*c)//2
R, h = (B//153)**2 + (A//104)**2, 185**2
q = 185*(T*T+1)
N1, N2 = (q+306*T)//(26**2*17), (q-306*T)//(8**2*17)
N = N1*N2
assert R == 3**45216*N and gcd(N1, N2) == gcd(R,185) == 1
assert 14_000_000*b**4 > 70000**2*N*3**45220

labels = (20748,45220,13260,184756,15708,20020,12540)
fano = (73,1181,29,5501,53,956353,5301533)
inert = (7,11,19,23,31,101399)
a = 13506064360057516578354416741455993002147487505722043989755827461
M = 102632854584412535934494906647202144350494842304444627319902176640
lo = b*b//30000
d0 = lo+(a-lo)%M
assert gcd(a,M) == 1 and d0*(d0+M) > N

for D, expected in ((d0,771166514),(d0+M,2223399602)):
    def Umod(m):
        return (h*D+R*pow(D,-1,m))*pow(2,-1,m)%m

    assert (h*D+R*pow(D,-1,128))%128 == 54
    assert Umod(3) == 2 and D%185 == 1
    assert b**4*4*D**2 < (h*D*D+R)**2 <= 4*D**2*(2*b**4+25)
    for j,p in enumerate(fano,1):
        m = p*p
        u = Umod(m)
        for i,e in enumerate(labels,1):
            z = (u*u-pow(3,e,m))%m
            assert z and ((z%p == 0) == bool((i&j).bit_count()%2))
    for p in inert:
        assert all(Umod(p)**2%p != pow(3,e,p) for e in labels)
    assert N%D and (N%D)%2**32 == expected
print("PASS: both native-height CRT representatives fail exact divisibility")

def norm(z):
    return z[0]**2+z[1]**2
def mul(z,w):
    x,y=z; a,b=w
    return x*a-y*b,x*b+y*a
def add(z,w):
    return z[0]+w[0],z[1]+w[1]
def scale(z,t):
    return z[0]*t,z[1]*t
def bar(z):
    return z[0],-z[1]
def div(z,w,exact=False):
    x,y=mul(z,bar(w)); m=norm(w)
    if exact:
        assert x%m==y%m==0
        return x//m,y//m
    return (2*x+m)//(2*m),(2*y+m)//(2*m)
def gg(z,w):
    while w!=(0,0):
        z,w=w,add(z,scale(mul(w,div(z,w)),-1))
    return z
D=1093
Xi=(B//153,-A//104)
xi=div(Xi,(0,-3**22608),True)
d=gg(xi,(D,0)); g=bar(d); f=div(Xi,d,True)
assert norm(d)==D and norm(xi)==N and N2%D==0
z=scale(g,153); w=add(z,scale(f,-1))
Z=div(add(mul((0,104),g),scale(w,-1)),(2,0),True)
V0,V1,V2,V3=Z,add(Z,w),add(Z,z),add(add(Z,w),scale(z,-1))
print("rectangle offsets:",tuple((norm(t)-norm(V0))//A for t in (V0,V1)), (norm(V2)-norm(V0))==B,(norm(V3)-norm(V0))==A+B)
U=(h*D+R//D)//2
assert U%3==2 and U%64==27 and U*U>2*b**4+25
assert U==2*norm(V0)+A+B
for L,H,e in ((V0,V3,184756),(V1,V2,45220)):
    p=scale(mul(L,H),2)
    assert norm(p)==U*U-3**e
print("literal D=1093 true separate coordinates verified")
