from math import gcd, isqrt

d = 4881
C, rem = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert rem == 0 and C.bit_length() == 832
a = 68248115439546959849817435571092475379441525015751864585003434745847789594235503208832147887304406718898971078813839167419831
b = 142991727069295733093077558431480169822414060291263111500248325524833351284140893769883117806547903152781318606457660987374980
x = 126486535191847620663967929100395960554098739324243886260240298197442372808914657019468991688747949101449162963713572879118427
y = 95423245000739644803107651060481140277995385197770424227723410472159704702682958594252363190364843574756710858422206648212562

def norm(z):
    return z[0]**2+z[1]**2

def bar(z):
    return z[0],-z[1]

def mul(v,w,n):
    a,b = v
    c,e = w
    return (a*c-b*e)%n,(a*e+b*c)%n

def div(v,w,n):
    return mul(v,mul((pow(norm(w),-1,n),0),bar(w),n),n)

def anchors(n,ap,bp,am,bm):
    assert gcd(n,2*d*norm(bp)*norm(bm))==1
    assert norm(ap)-d*norm(bp)==norm(am)+d*norm(bm)==n
    qp,qm = div(ap,bp,n),div(am,bm,n)
    assert (norm(qp)-d)%n==(norm(qm)+d)%n==0
    r,s = div(qm,qp,n)
    assert (r*r+s*s+1)%n==0
    return qp,qm,r,s

def lift(n,D,r):
    S = gcd(n,pow(D,n.bit_length(),n))
    assert D>1 and (r*r+1)%D==0
    for _ in range(n.bit_length().bit_length()):
        r = (r-(r*r+1)*pow(2*r,-1,S))%S
    assert (r*r+1)%S==0
    return S,r

def probe(n,r,s,X,Y):
    assert gcd(s,n)==gcd(X,Y,n)==1
    D = gcd(n,(X+r*Y)**2+(s*Y)**2)
    return lift(n,D,(X+r*Y)*pow(s*Y,-1,D)%D) if D>1 else (1,0)

qp,qm,r,s = anchors(C,(a,b),(4,4),(x,y),(746,0))
assert gcd(C,s)==1
assert gcd(C,qp[1])==gcd(C,qm[1])==1
assert all(gcd(C,div(bar(A),B,C)[1])==1
           for A,B in (((a,b),(4,4)),((x,y),(746,0))))

def acts(n,q,v,lam):
    return gcd(n,*v)==1 and mul(q,bar(v),n)==tuple(lam*t%n for t in v)

n = 5345
qp,qm,r,s = anchors(n,(5,101),(1,0),(8,20),(1,0))
assert 4**2+73**2==n and gcd(n,s)==1
assert acts(n,qp,(101,711),716)
assert acts(n,qm,(1316,20),1308)
assert probe(n,r,s,2891,1)==(5345,1318)

n = 5089
qp,qm,r,s = anchors(n,(13,99),(1,0),(8,12),(1,0))
assert n==7*727 and n%49 and gcd(n,s)==1
assert (pow(d,3,7),pow(-d,3,7))==(1,6)

# Modular control: the split block lifts beyond the common-line depth.
n = 875
qp,qm = (0,109),(330,688)
assert (norm(qp)-d)%n==(norm(qm)+d)%n==0
r,s = div(qm,qp,n)
assert (r,s)==(207,5) and lift(n,5,r)==(125,57)

print("PASS: literal signed-module obstruction and exact extraction controls")
