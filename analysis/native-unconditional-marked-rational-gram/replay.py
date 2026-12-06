from fractions import Fraction as Q
from math import prod

P = (103,127,131,151)
R = (prod(P)+1)//2
C,U,V = 20186395111860173428050,696150,156026934144900
r0 = 2349199168378848088
B = (Q(36583480988743621527728343103506158134432055850749773277896359978846115805661067748540736067,6),
     Q(23122898807311856197945900702290181598183493558190596499394551249552972676533085395907803329,2))
w = (49638263732345081873048739699875000082264244801514623155805228234296522015218813238998360612,
     42846490410616713182768619149478905302062494551910223215854730342255804992475581614522269140)
z = (52498533093778106765765544227648373909789473703246068113105717946370654496206978359702640775,
     2463009727900660324283915010027071907035613776490966491008755029841614080850919965050907919)

def norm(a): return sum(x*x for x in a)
def add(a,b): return tuple(x+y for x,y in zip(a,b))

def gaps(m):
    return [[(pow(b,C,m)-pow(b,C-L*j,m))%m for j in jj]
            for b,L,jj in ((3,U,(R-1,R)),(5,V,(R,R-1)))]

def val(x,p):
    assert x
    x = Q(x)
    def vm(n):
        k = 0
        while n%p == 0:
            n //= p
            k += 1
        return k
    return vm(x.numerator)-vm(x.denominator)

def mod(x,p,k):
    m = p**k
    x = Q(x)
    return x.numerator*pow(x.denominator,-1,m)%m

D = 2*(w[0]*z[1]-w[1]*z[0])
assert D
W = norm(B)
O = 3**8*prod(p**5 for p in P)
def tune(a,b): return a+O*((b-a)*pow(O,-1,2**12)%2**12)
lam,r = tune(-1,15),tune(r0,32)

for p,k,f0,F0,ds in zip(
    (2,3)+P,(9,5,3,3,3,3),(128,198,0,127**2,0,0),
    (Q(1,2),9,2,2,1,3),
    (((4,1),(2,1)),((4,1),(4,1)),((2,91),(2,1)),
     ((2,31),(2,19)),((2,3),(2,58)),((2,18),(2,36)))
):
    (d1,d2),(e1,e2) = gaps(p**40)
    s,t = d2-d1,e1-e2
    f,g = -d1*W-norm(w),s*W-norm(z)
    A = ((f*z[1]-g*w[1])/D,(w[0]*g-z[0]*f)/D)
    assert 40+val(W,p)+min(val(x,p) for x in w+z)-val(D,p)>=30
    assert min(val(x,p) for x in A)>=0 and val(W,p)>=-2
    P0,M,N = map(norm,(A,add(A,w),add(A,z)))
    L = -P0*P0+2*d1*W*P0+d1*s*W*W
    assert [val(x,p) for x in (P0,M,N,L)]==[0]*4
    F = L*L/(4*W*P0*M*N)
    t1,t2 = 1-2*d1*W*N/L,1-2*d2*W*P0/L
    assert t1*t1==1+d1/F and t2*t2==1+d2/F
    assert val(F-F0,p)>=8
    assert mod(F*((1+lam)**2+r*r),p,k)==f0
    for d,e,(j,u) in zip((d1,d2),(e1,e2),ds):
        q = r*r*F*F+(e+(lam*lam+r*r)*d)*F+d*e
        assert val(q,p)==j and mod(q/Q(p)**j,p,3 if p==2 else 1)==u
        assert j%2==0 and (u==1 if p==2 else pow(u,(p-1)//2,p)==1)
    if p in (2,3):
        h = 8 if p==2 else 9
        assert (pow(3,C,h)+pow(5,C,h)+f0)%h==(2 if p==2 else 1)
    else:
        want = {103:(85,40),127:(1,122),131:(15,70),151:(30,36)}[p]
        assert tuple((f0+d+e)%p**3//p**2
                     for d,e in ((d1,e1),(d2,e2)))==want
    if p==2:
        J = d2*(F+d1)*e1-d1*(F+d2)*e2
        eps = (-d1*e1,-d2*e2,-d1*d2*s*J,-e1*e2*t*J,s*t)
        assert [(val(x,2),mod(x/Q(2)**val(x,2),2,3)) for x in eps]==[
            (8,7),(8,3),(16,1),(19,1),(7,5)]
print("PASS: explicit native boundary, six markings, Brauer classes")
