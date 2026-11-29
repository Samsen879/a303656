from itertools import product

def forms(s,t):
    u=t*t-5*s*s
    return u,15*(t*t+10*s*t+5*s*s)**2-14*u*u

def Jcounts(p):
    d=next(i for i in range(2,p) if pow(i,(p-1)//2,p)==p-1)
    def mul(a,b):
        x,y=a
        z,w=b
        return (x*z+d*y*w)%p,(x*w+y*z)%p
    def count(F):
        sq={mul(x,x) for x in F}
        values=[(-125%p,0)]
        for x in F:
            v=(0,0)
            for a in [-125,-7500,-8925,0,1785,300,1]:
                u,w=mul(v,x)
                v=(u+a)%p,w
            values.append(v)
        return sum(1 if v==(0,0) else 2*(v in sq) for v in values)
    n=count(list(product(range(p),[0])))
    m=count(list(product(range(p),repeat=2)))
    return n,m,(n*n+m)//2-p

assert [Jcounts(p) for p in (11,13,17)]==[(12,94,108),(14,190,180),(18,326,308)]
assert all((u*f+15*(s*s-9)*(s*s-5*s+1)*(s*s-s+4))%11==0
           for s in range(11) for u,f in [forms(s,1)])
assert all((s*s-5*s+1)*(s*s-s+4)%11 for s in range(11))

def mul(a,b):
    x,y=a
    z,w=b
    return x*z+y*w,x*w+y*z+y*w

def surviving(last,a,b,mods,dual):
    G=[(-1,0),(0,1),(2,0),(3,0),(-1,2),(last,0)]
    D=[]
    for bits in product((0,1),repeat=6):
        d=(1,0)
        for bit,g in zip(bits,G):
            if bit: d=mul(d,g)
        if not dual or bits[0]==0 and bits[1]==bits[4]:
            D.append(d)
    counts=[len(D)]
    for p in mods:
        red=lambda z:tuple(c%p for c in z)
        squares={red(mul(z,z)) for z in product(range(p),repeat=2)}
        def passes(d):
            x,y=d
            e=mul((b,b),(x+y,-y))
            n=x*x+x*y-y*y
            assert all(c%n==0 for c in e)
            e=tuple(c//n for c in e)
            for c,k in [(d,e),(e,d)]:
                for v in squares:
                    u=mul((0,a),v)
                    w=mul(k,mul(v,v))
                    r=tuple((x+y+z)%p for x,y,z in zip(c,u,w))
                    if r in squares: return True
            return False
        D=[d for d in D if passes(d)]
        counts.append(len(D))
    return counts,D

c,D=surviving(7,-60,-210,[8,5],False)
e,R=surviving(37,120,4440,[32],True)
assert c==[64,32,16] and set(D)=={(s*n,0) for s in (-1,1) for n in (1,2,3,6,7,14,21,42)}
assert e==[16,4] and set(R)=={(n,0) for n in (1,6,37,222)}

def chart(p,r):
    o=(1+r)*pow(2,-1,p)%p
    a,b=-60*o%p,-210*o*o%p
    P=(30+45*o)%p,(15+30*o)%p
    def add(P,Q):
        if P is None: return Q
        if Q is None: return P
        x,y=P
        z,w=Q
        if x==z and (y+w)%p==0: return None
        h=(3*x*x+2*a*x+b)*pow(2*y,-1,p) if x==z else (w-y)*pow(z-x,-1,p)
        u=(h*h-a-x-z)%p
        return u,(h*(x-u)-y)%p
    return o,a,b,P,add

def mult(n,P,add):
    R=None
    while n:
        if n%2: R=add(R,P)
        n//=2
        if n: P=add(P,P)
    return R

def controls(p,roots,L,orders):
    charts=[chart(p,r) for r in roots]
    def project(s,t,w,which):
        r=roots[which]
        o,a,b,P,add=charts[which]
        u,v=(t+r*s)%p,(t-r*s)%p
        if u*v%p==0: return None
        x=o*u*pow(v,-1,p)%p
        U=15*o*(x+pow(x,-1,p)+2)%p
        V=15*o*w*(o*u+v)*pow((u*v)**2,-1,p)%p
        assert (V*V-U*(U*U+a*U+b))%p==0
        return U,V
    for (_,a,b,P,add),order in zip(charts,orders):
        pts=[None]+[(x,y) for x,y in product(range(p),repeat=2)
                    if (y*y-x*(x*x+a*x+b))%p==0]
        assert len(pts)==(72 if p==71 else 32)
        assert next(i for i in range(1,order+1) if mult(2*i,P,add) is None)==order
        if p==71: assert all(mult(36,Q,add) is None for Q in pts)
    pts=[(s,t,w) for s,t in [(i,1) for i in range(p)]+[(1,0)] for w in range(p)
         if (w*w-forms(s,t)[0]*forms(s,t)[1])%p==0]
    def image(C,n):
        return tuple(mult(n,project(*C,i),A[-1]) for i,A in enumerate(charts))
    def orbit(k):
        return tuple(mult(k%(2*L),P,add) for _,_,_,P,add in charts)
    assert {C for C in pts if image(C,1) in {orbit(1-2*k) for k in range(L)}} \
           == {(0,1,1),(0,1,p-1)}
    if p==31:
        odd={C for C in pts if image(C,2) in {orbit(2-2*k) for k in range(1,L,2)}}
        assert odd=={(5,1,0),(8,1,5),(8,1,26),(17,1,13),(17,1,18),(26,1,0)}
        assert all(pow(forms(s,t)[1],15,31)==30 for s,t,w in odd)
        print("odd half classes:",sorted(odd))

controls(31,[6,25],8,[8,4])
controls(71,[17,54],18,[9,6])
data=[]
for r in (3567,1474):
    assert (r*r-5)%5041==0
    o,a,b,P,add=chart(5041,r)
    x,y=mult(32,P,add)
    z,w=mult(4,P,add)
    assert (x-z)%71==0 and (y+w)%71==0 and (w-y)%71
    # For the sum of these inverse reductions, -u/v is the inverse
    # secant slope modulo 71^2. Negate it for [-36]P.
    t=-(z-x)*pow(w-y,-1,5041)%5041
    data.append((t,r*pow(o*o,-1,71)%71))
assert data==[(710,23),(4828,43)]
assert (10*43-68*23)%71==2
print("rank sieve, torsion, joint orbits and logarithm certificate: PASS")


# Independent two-sheeted map check over the exact quadratic base field.
from fractions import Fraction as Q
from replay_tower import Rational, Quadratic
K=Quadratic(Rational(),Q(5))
C,A,M,V=K.con,K.add,K.mul,K.inv
rho=K.gen()
omega=M(C(Q(1,2)),A(C(1),rho))
def power(x,n):
    out=C(1)
    for _ in range(n):out=M(out,x)
    return out
for q in (Q(0),Q(1,2),Q(-3,5),Q(2,69),Q(3)):
    t=M(rho,C(q))
    h=M(A(C(1),t),V(A(C(1),K.neg(t))))
    x=M(omega,h); X=A(x,V(x))
    coeff=M(C(Q(1,8)),M(power(omega,2),power(A(h,C(1)),3)))
    u,f=forms(q,1)
    y2=M(power(coeff,2),C(u*f))
    assert y2==M(M(omega,x),A(A(M(C(15),power(x,4)),M(C(-44),power(x,2))),C(15)))
    Z2=M(y2,M(power(A(x,C(1)),2),V(power(x,4))))
    ux=M(M(C(15),omega),A(X,C(2)))
    v2=M(power(M(C(15),omega),2),Z2)
    assert v2==M(ux,A(A(power(ux,2),M(C(-60),M(omega,ux))),M(C(-210),power(omega,2))))
print('Exact quadratic-field identity for both elliptic projections PASS.')
