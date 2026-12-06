from fractions import Fraction as Q
from math import prod

P = (103,127,131,151)
R = (prod(P)+1)//2
C,U,V = 20186395111860173428050,696150,156026934144900
r0 = 2349199168378848088
w = (343896827709678546822774553514924627907256850946198971152550640962811864293970208412557084712461456703612593188710163504536617032,
     428873255456927436114728973735374560215470804059869743378928086608062616902890728672368464166531375568693174692136334643320242248)
t = 312371329497629621293106030285803624337735361816948691200587953290678630625215401796660707551055721514390132568502234921876489034
s = 212657585382032784938578578114419599612317694121079453213757546841537898892920683029180798365673523334397117225398961390119253455
u,h = Q(1-t*t,1+t*t), Q(2*t,1+t*t)
b = 2*(u+s)/(1-s*s)
z = (b*(u*w[0]-h*w[1]), b*(h*w[0]+u*w[1]))

def norm(a):
    return sum(x*x for x in a)

assert norm(z)==b*b*norm(w)
assert norm(tuple(x-y for x,y in zip(w,z)))==(1+s*b)**2*norm(w)
D = 2*(w[0]*z[1]-w[1]*z[0])
assert D

def gaps(m):
    return [[(pow(b,C,m)-pow(b,C-L*j,m))%m for j in jj]
            for b,L,jj in ((3,U,(R-1,R)),(5,V,(R,R-1)))]

def val(x,p):
    x = Q(x)
    assert x
    def vm(y):
        k = 0
        while y%p==0:
            y //= p
            k += 1
        return k
    return vm(x.numerator)-vm(x.denominator)

def mod(x,p,k):
    m = p**k
    x = Q(x)
    return x.numerator*pow(x.denominator,-1,m)%m

O = 3**8*prod(p**5 for p in P)
def tune(a,b):
    return a+O*((b-a)*pow(O,-1,2**12)%2**12)
lam,r = tune(-1,15),tune(r0,32)

for p,k,f0,F0,ds in zip(
    (2,3)+P,(9,5,3,3,3,3),(128,198,0,127**2,0,0),
    (Q(1,2),9,2,2,1,3),
    (((4,1),(2,1)),((4,1),(4,1)),((2,91),(2,1)),
     ((2,31),(2,19)),((2,3),(2,58)),((2,18),(2,36)))
):
    d,e = gaps(p**40)
    s1,s2 = d[0]-norm(w),d[1]-norm(z)
    a = ((s1*z[1]-s2*w[1])/D,(w[0]*s2-z[0]*s1)/D)
    # Cramer precision loss is included before reading any residues.
    assert 40+min(val(y,p) for y in w+z)-val(D,p)>20
    assert min(val(y,p) for y in a)>=-1
    F = norm(a)
    assert val(F-F0,p)>=10
    assert mod(F*((1+lam)**2+r*r),p,k)==f0
    for i,(j,unit) in enumerate(ds):
        n = r*r*F*F+(e[i]+(lam*lam+r*r)*d[i])*F+d[i]*e[i]
        assert val(n,p)==j and mod(n/Q(p)**j,p,3 if p==2 else 1)==unit
        assert j%2==0 and (unit==1 if p==2 else pow(unit,(p-1)//2,p)==1)
        f = (F+d[i])/F
        assert val(f,p)==0 and mod(f,p,3 if p==2 else 1)==1
    if p in (2,3):
        h = 8 if p==2 else 9
        assert (pow(3,C,h)+pow(5,C,h)+f0)%h==(2 if p==2 else 1)
    else:
        want = {103:(85,40),127:(1,122),131:(15,70),151:(30,36)}[p]
        assert tuple((f0+x+y)%p**3//p**2 for x,y in zip(d,e))==want
    if p==2:
        a1,a2 = d
        b1,b2 = e
        s0,t0 = a2-a1,b1-b2
        L = a2*(F+a1)*b1-a1*(F+a2)*b2
        disc = (-a1*b1,-a2*b2,-a1*a2*s0*L,-b1*b2*t0*L,s0*t0)
        assert [(val(x,2),mod(x/Q(2)**val(x,2),2,3)) for x in disc]==[
            (8,7),(8,3),(16,1),(19,1),(7,5)]
print("PASS: rational triangle, six original marks, local F ratios, Brauer classes")
