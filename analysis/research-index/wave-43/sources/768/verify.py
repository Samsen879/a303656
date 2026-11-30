from math import prod, gcd

ps=(103,127,131,151)
P=prod(ps); S=6*P; G=2*S*S; R=(P+1)//2
C,U,V=20186395111860173428050,696150,156026934144900
K=C-U*R

def H(m):
    return (pow(3,C,m)+pow(5,C,m))%m

def diff(i,m):
    j,l=((R-1,R),(R,R-1))[i]
    return (H(m)-pow(3,C-U*j,m)-pow(5,C-V*l,m))%m

def d(i,m):
    a,b=divmod(diff(i,G*m),G)
    assert b==0
    return a

def T(m):
    return (d(1,m)-d(0,m))%m

# Independent audit of the original q=1591 certificate.
q,r=1591,445932687443
assert T(2*q)==q and gcd(r,30*P)==1 and C%2==0
def first(q,m):
    u,rem=divmod(T(2*q*m),q)
    assert rem==0 and (u-q)%2==0
    return ((u-q)//2)%m
def A(m):
    return (first(q,m)**2-d(0,m))%m
def B(m):
    return 4*r*pow(5,C//2,m)%m

assert A(5)==1 and A(64)==0 and B(8)==4 and (G//8)%4==1
assert 5198532848**2%r==A(r)==165260222398
prior=((27,1,1),(103,0,0),(127,0,33),(131,0,0),(151,0,0))
for m,x,y in prior:
    assert gcd(2*B(m),m)==1
    assert (x*x-A(m)-B(m)**2-2*B(m)*y)%m==0
    assert G*(x*x+y*y)%(243 if m==27 else m**3)== \
           {27:198,127:127**2}.get(m,0)
assert H(8)==2 and H(9)==1
early=((85,40),(1,122),(15,70),(30,36))
for p,want in zip(ps,early):
    _,x,y=next(row for row in prior if row[0]==p)
    for i,w in enumerate(want):
        u=first(q,p)+i*q
        assert G*(u*u+(y+B(p))**2)%p**3==w*p*p
        assert (w*p*p-G*(x*x+y*y))%p**3==diff(i,p**3)
assert 6*K>5*C and C>4200 and 3**100>8*q*q*G
assert 243**2>3*125**2 and 2*(U+V)<K-1
J=27*P
cap=2+G*((1+8*r*J)**2+(2*J+8*r*J*J+2*r+1)**2)
assert cap<10**84 and cap.bit_length()<C

# New ordinary-height pair, with the same L in both 23-adic controls.
M=64*27*P*529
l0,yp,yn=178906780665668,203254117135490,125453655300098
assert M==236531289143232
def xmod(L,Y,m):
    z=(T(2*m)-1-L*L+Y*Y)%(2*m)
    assert z%2==0
    return z//2

low=((64,4,2,52,128),(27,11,11,4,198),(103,1,1,14,0),
     (127,11,11,98,127**2),(131,60,58,98,0),(151,27,26,130,0))
for m,L,Y,X,off in low:
    assert l0%m==L and yp%m==yn%m==Y
    for y in (yp,yn):
        x=xmod(l0,y,m)
        assert x==X
        assert G*(x*x+y*y-d(0,m)) % \
               (512 if m==64 else 243 if m==27 else m**3)==off
for p,want in zip(ps,early):
    for y in (yp,yn):
        x=xmod(l0,y,p)
        assert (G*(x*x+y*y)%p**3,G*((x+1)**2+l0*l0)%p**3)== \
               tuple(t*p*p for t in want)
for y,want in ((yp,262),(yn,276)):
    x=xmod(l0,y,529)
    assert (x*x+y*y-d(0,529))%529==want
assert gcd(G,23)==1 and 276==12*23 and 262%23
assert (d(0,131)-first(1,131)**2)%131==110
assert pow(110,65,131)==130

# Size comparisons from short powers only.
assert K>1000 and C>3000
assert 5**1000>2*10**4*M**6*3**1000
assert 243**1000>32*G*125**1000
assert 3**1000>10**4*M*M*G
assert 15**4*4*G*M**6<10**112
assert 25**250>10**28*3**250
print("PASS: old audit, near-H early norms, six markers, exact 23-adic controls")
