from math import gcd

R = 65396421571633785192988665795799908976761183832315208965600461190487137424689259487378897397395758565835217697830340
M = 773907807641020057780009262531832291005138444959113164889440712048735469690575180412179232966502654800735695276005814074240
R0 = 64098844271224292768182906498995100631730400250360817374431206372243434172569654265283474045279803595350999254197040
M0 = 183281618168257783784848912553768458289965175268648548028698265710479339561682118160092121730914621956177173154126561440

def mul(a,b,d=-1):
    x,y=a
    u,v=b
    return x*u+d*y*v,x*v+y*u

def norm(a):
    return sum(x*x for x in a)

def conj(a):
    return a[0],-a[1]

def div(a,b):
    x,y=mul(a,conj(b))
    n=norm(b)
    assert x%n==y%n==0
    return x//n,y//n

def gg(a,b):
    while b!=(0,0):
        n=norm(b)
        x,y=mul(a,conj(b))
        x,y=mul(b,((2*x+n)//(2*n),(2*y+n)//(2*n)))
        a,b=b,(a[0]-x,a[1]-y)
    return a

def integral(a,d):
    h=gcd(*a,d)
    a,d=(a[0]//h,a[1]//h),d//h
    g=gg(a,(d,0))
    assert norm(g)==d
    return div(a,mul(g,g))

def pell(n,q):
    a,g=(1,0),(9801,1820)
    while n:
        if n&1:
            a=tuple(x%q for x in mul(a,g,29))
        g=tuple(x%q for x in mul(g,g,29))
        n//=2
    return a

Y,W=9801,1820
L=W*W
assert Y*Y-29*W*W==1
F=[Y*Y+61*L,13*Y*Y+73*L]
assert gcd(*F)==1
U=[L,13*L]
P=[]
for e,h,s,j,u,f in zip(
    (61,73),(-14796,11466),(13464360,-10434060),
    (2766400,123055660),U,F
):
    T=e*L+h*Y
    assert 2*s==-h*W and s*s+j*j==u*T
    p=(u*Y+s*W,j*W)
    assert norm(p)==u*L*f
    P.append(p)
den=(3*L*U[0],2*L*U[0])
z=integral(mul(mul(*P),conj(den)),norm(den))
x=gg(z,(F[0],0))
assert norm(x)==F[0] and norm(div(z,x))==F[1]
assert norm(z)==40500*W**4+1620*W*W+13
assert 40500*W**4+1620*W*W+36==430672944**2+508808970**2
print(x,div(z,x),z)

assert pell(R,3)==pell(M,3)==(1,0)
def allowed(h):
    return [l for l in range(3) if (l*l+h*l-1)%3 in (0,1)]
assert allowed(1)==[1] and allowed(-1)==[2]

q=23**2
assert pell(M0,q)==(1,0)
y,w=pell(R0,q)
assert (y*y-29*w*w)%q==1 and w%23
for c,e in ((1,61),(13,73)):
    f=c*y*y+e*w*w
    ell=w*(f-c)
    h=y*(f+c)
    l=w*w
    u=c*l+ell*w
    t=e*l+h*y
    s=-(ell*y+h*w)
    assert u==l*f and t==f*(y*y+1)
    assert 4*u*t-s*s==(2*w*f)**2
assert ((1+90*w*w)*(13+450*w*w))%q==9*23

q=4259**2
for r,m in ((R0,M0),(R,M)):
    assert pell(m,q)==(1,0)
    w=pell(r,q)[1]
    assert (2*(40500*w**4+1620*w*w)+73)%q==4259*4017
