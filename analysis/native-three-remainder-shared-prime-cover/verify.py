from math import isqrt

Q = 103*131*151
P = 127*Q
G = 72*P*P
D = 16*Q*Q
C,U,W = 20186395111860173428050,696150,156026934144900
K = C-U*((P+1)//2)
marks = ((64,16),(27,2),(103,0),(127,73),(131,0),(151,0))

def dif(m):
    M = G*m
    h = [(pow(3,a,M)+pow(5,b,M))%M
         for a,b in ((C,C),(K+U,U),(K,U+W))]
    d,t = (h[0]-h[1])%M,(h[1]-h[2])%M
    assert d%G==t%G==0
    return d//G,t//G

def first_norm(a,b):
    mu = a*a+b*b
    N = D*mu
    assert all(N%m==v for m,v in marks)
    assert 0<G*N<5**100 and C>100
    return mu,N

assert [x for x in range(13716)
        if all(D*x%m==v for m,v in marks)]==[4613]
for p in (11,751):
    assert p%4==3 and all(p%j for j in range(2,isqrt(p)+1))
    assert all(x%p for x in (D,G,13716))

d,t = dif(121)
assert (d,t)==(110,55)
counts = [sum((11*e+a)%121!=0 for a in (0,d,d+t))
          for e in range(11)]
assert sorted(counts)==[2]*3+[3]*8
mu,N = first_norm(1012,1265)
assert mu==2624369 and N%121==0
assert ((N+d)%121,(N+d+t)%121)==(110,44)

p = 751
d,t = dif(p*p)
assert (d,t)==(336368,337950)
assert t==450*p and -d*pow(D,-1,p)%p==460
d,t = dif(p**3)

for i,(a,b) in enumerate((
    (4970960387296,182556407681),
    (2940184528612,182556407681),
)):
    mu,N = first_norm(a,b)
    assert mu%p==460
    early = ((N+d)%p**3,(N+d+t)%p**3)
    assert early[i]==p*p
    assert early[1-i]%p==0 and early[1-i]%(p*p)!=0
    print(early)

mu,N = first_norm(2,179)
assert mu==32045 and (mu%11,mu%751)==(2,503)
assert 751+11-1==761 and 11*751==8261
print("PASS: shared-prime cover, both alternating lifts, later boundary")
