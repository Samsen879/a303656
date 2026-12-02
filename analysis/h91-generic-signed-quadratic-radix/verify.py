from itertools import product
from math import gcd

def normalize(c,s,a,b):
    h=c//2
    trace=[]
    while True:
        q,r=divmod(a+h,c)
        a,b=r-h,b+q
        if -h-1<=b<=h:
            return (a,b),trace
        t,r=divmod(b+h,c)
        trace.append(t)
        a,b=a-s*t,r-h

def bounds(c,s,U,V):
    h=c//2
    b=(V+(U+h)//c+h)//c
    while b:
        yield b
        if abs(s)*b<=c:
            break
        b=(abs(s)*b+c*c-1)//(c*c)

def ring(c,s):
    def norm(a,b=0):
        return normalize(c,s,a,b)[0]
    def mul(a,b):
        x,y=a
        u,v=b
        return norm(x*u-s*y*v,x*v+y*u)
    def power(a,e):
        z=(1,0)
        while e:
            if e&1:
                z=mul(z,a)
            e//=2
            if e:
                a=mul(a,a)
        return z
    def one(a,e):
        x,y=power(a,e)
        return norm(x-1,y)==(0,0)
    return norm,mul,power,one

for c in (6,8,10):
    for s in range(-c,c+1):
        for a,b in product((-c**6,-c-1,-1,0,1,c+1,c**6),repeat=2):
            (u,v),ts=normalize(c,s,a,b)
            cap=list(bounds(c,s,abs(a),abs(b)))
            assert len(ts)<=len(cap) and all(abs(t)<=z for t,z in zip(ts,cap))
            Q=c*c+s
            assert (u+c*v-a-c*b)%Q==0
            assert ((u,v)==(0,0))==((a+c*b)%Q==0)

norm,_,_,one=ring(6,-1)
assert one(norm(6),2) and not one(norm(6),1)
norm,_,_,one=ring(6,5)
assert one(norm(9),4) and not one(norm(9),2) and not one(norm(9),6)

j,n=136817663614266234600099,14859089425478202632110960
M=398053948983179311191600000
P=[1,356,49286,356,1]
def literal(t,Q):
    w=pow((7969+2520*t)*pow(31,-1,Q),j,Q)*pow(39480499+12484830*t,n,Q)%Q
    z=w*w%Q
    f=0
    for a in reversed(P):
        f=(f*z+a)%Q
    return z,f

for m,expected,accidental in ((1575,1,False),(1845,1,True),(99,199,True)):
    assert M%m==0
    x,y=1,0
    for _ in range(5*m//3):
        x,y=3*x+10*y,x+3*y
    c=2*x
    norm,mul,power,one=ring(c,3)
    s=norm(-20*y)
    assert mul(s,s)==(10,0)
    B=norm(39480499+12484830*s[0],12484830*s[1])
    p=m//3
    assert one(B,m) and not one(B,2*p)
    assert one(B,2*(n-n%p))==accidental
    k=-pow(((c%31)**2+3)%31,-1,31)%31
    hi,r=divmod(k*c,31)
    lo,r=divmod(r*c+3*k+1,31)
    assert r==0
    A=mul(norm(7969+2520*s[0],2520*s[1]),norm(lo,hi))
    w=mul(power(A,j),power(B,n%m))
    z=mul(w,w)
    f=(0,0)
    for a in reversed(P):
        v,b=mul(f,z)
        f=norm(v+a,b)
    D=abs(f[0]+c*f[1])
    assert gcd(D,pow(c,2,D)+3)==expected
    Q=c*c+3
    t=(s[0]+c*s[1])%Q
    assert (f[0]+c*f[1])%Q==literal(t,Q)[1]

assert t%199==127 and t%991==694 and literal(694,991)[1]==282
s=127
for _ in range(2):
    s=(s-(s*s-10)*pow(2*s,-1,199**3))%199**3
assert literal(s,199)[0]==56
assert gcd(literal(s,199**3)[1],199**3)==199**2
print("PASS signed carries and literal period controls")

# Exhaustively compare normalized products in three independent small rings.
count = 0
for c in (6, 8, 10):
    for s in range(-c,c+1):
        Q = c*c+s
        digits = [normalize(c,s,z,0)[0] for z in range(Q)]
        for i,(x,y) in enumerate(digits):
            for j,(p,q) in enumerate(digits):
                a,b = x*p-s*y*q,x*q+y*p
                (u,v),trace = normalize(c,s,a,b)
                cap = list(bounds(c,s,abs(a),abs(b)))
                assert len(trace)<=len(cap) and all(abs(t)<=n for t,n in zip(trace,cap))
                assert (u+c*v)%Q == i*j%Q
                assert ((u,v)==(0,0))==(i*j%Q==0)
                count += 1
print("independent small-ring products",count)
