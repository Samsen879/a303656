from math import gcd, isqrt

labels = (20748,45220,13260,184756,15708,20020,12540)
F = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)
K = ((-153,104),(153,104))
h = 185**2
T = 3**34884

def mul(z,w):
    a,b = z
    c,d = w
    return a*c-b*d,a*d+b*c

def cj(z):
    return z[0],-z[1]

def sub(z,w):
    return z[0]-w[0],z[1]-w[1]

def norm(z):
    return z[0]**2+z[1]**2

def div(z,w):
    a,b = mul(z,cj(w))
    n = norm(w)
    assert a%n==b%n==0
    return a//n,b//n

def gg(z,w):
    while w!=(0,0):
        a,b = mul(z,cj(w))
        n = norm(w)
        t = ((2*a+n)//(2*n),(2*b+n)//(2*n))
        z,w = w,sub(z,mul(w,t))
    return z

L1 = div((13*(T+1),4*(T-1)),(104,-26))
L2 = div((13*(T-1),4*(T+1)),(32,8))
Q = mul((0,-1),mul(L1,L2))
C1,r = divmod(norm(L1),2956614893)
C2,s = divmod(norm(L2),353*1093*3557)
assert r==s==0 and gcd(*Q)==1
assert gcd(norm(Q),3*h)==1
assert all(norm(k)==h and gcd(*k)==1 for k in K)
assert all(norm(gg(k,(5**i*37**j,0)))==5**i*37**j
           for k in K for i in range(3) for j in range(3))

def native(l):
    b,c = 3**(34884+l),3**l
    A,B = (b*b-c*c)//2,(b*b+c*c)//2
    assert A%104==B%153==0
    Xi = (B//153,-(A//104))
    scale = 3**(2*l-2)
    assert Xi==mul((scale,0),Q) and gcd(*Xi)==scale
    return b,c,Xi,norm(Xi)

def decode(U,R):
    assert U>0 and U*U>=h*R and gcd(h,R)==1
    v = isqrt(U*U-h*R)
    assert v*v==U*U-h*R
    A,B = U-v,U+v
    a = gcd(A,h)
    b = h//a
    assert A*B==h*R and B%b==0
    D = A//a
    assert D*(B//b)==R
    return a,D,v

def lift(Xi,D):
    scale = gcd(*Xi)
    assert norm(Xi)%D==0
    p3 = gcd(D,scale**2)
    d = D//p3
    t = isqrt(p3)
    assert t*t==p3
    gbar = mul((t,0),gg(Q,(d,0)))
    assert norm(gbar)==D
    return cj(gbar),div(Xi,gbar)

def coordinates(Xi,a,D):
    g,f = lift(Xi,D)
    assert mul(cj(g),f)==Xi
    result = []
    for k in K:
        d = gg(k,(a,0))
        assert norm(d)==a
        e = cj(div(k,d))
        assert norm(e)==h//a and mul(d,cj(e))==k
        P,Q0 = mul(d,g),mul(e,f)
        assert mul(P,cj(Q0))==mul(k,cj(Xi))
        result.append(div(sub(mul(P,P),mul(Q0,Q0)),(2,0)))
    return result

def test(l,a,D,head3):
    b,c,Xi,R = native(l)
    assert R%D==0
    A,B = a*D,(h//a)*(R//D)
    assert (A+B)%2==0
    U = (A+B)//2
    assert b**4<U*U<=2*b**4+25
    assert U%64==27 and U%3==head3
    a0,D0,v = decode(U,R)
    assert U*U-v*v==h*R
    assert (a0,D0) in ((a,D),(h//a,R//D))
    # The old placement rejects both signs.
    assert A%h and B%h
    # Both reciprocal placements give genuine coordinates.
    for aa,dd in ((a,D),(h//a,R//D)):
        ws = coordinates(Xi,aa,dd)
        assert [norm(w) for w in ws]==[U*U-b**4,U*U-c**4]

    def passed(j,p):
        return all((r%p==0)==bool((i&j).bit_count()%2) and r!=0
                   for i,e in enumerate(labels,1)
                   for r in [(U*U-pow(3,e,p*p))%(p*p)])

    rows = tuple(p for j,p in enumerate(F,1) if passed(j,p))
    inert = tuple(p for p in I
                  if all((U*U-pow(3,e,p))%p for e in labels))
    assert rows==() and inert==I
    print("paired height control",l,a,D.bit_length(),U%3,U%64,rows,inert)

assert norm(L2)%353==0
test(11305,25,3**22614*(norm(L2)//353),0)
test(1,25,2956614893*C2,2)

# At unit 3 the norm D has either none or all of the 3-content.
# The remaining known atoms are the four primes and the two whole blocks.
b,_,_,R = native(11305)
P = 353*1093*3557*2956614893
S = 3**45216
assert 4*b*b*max(P*max(C1,C2),S*P)<R
assert min(C1*C2,S*min(C1,C2))>4*b*b
print("all nine weights require a proper residual split")
