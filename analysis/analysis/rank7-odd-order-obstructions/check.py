from hashlib import sha256
from math import gcd,isqrt,lcm

def red(C,a,r,b):
    assert a*b-r*r==C
    while True:
        k=(2*r+a)//(2*a)
        r,b=r-k*a,b-2*k*r+k*k*a
        if a<=b:
            return a,abs(r) if a==b or 2*abs(r)==a else r,b
        a,r,b=b,-r,a

def inv(C,F):
    a,r,b=F
    return red(C,a,-r,b)

def form(C,a,r):
    q,d=divmod(r*r+C,a)
    assert not d
    return red(C,a,r,q)

def egcd(a,b):
    x,y,u,v=1,0,0,1
    while b:
        q,r=divmod(a,b)
        a,b=b,r
        x,u=u,x-q*u
        y,v=v,y-q*v
    return a,x,y

def mul(C,F,G):
    a,r,_=F
    b,s,_=G
    if a==1:
        return G
    if b==1:
        return F
    if gcd(a,b)==1:
        t=r+a*((s-r)*pow(a,-1,b)%b)
        out=form(C,a*b,t)
    else:
        cols=((a*b,0),(a*s,a),(b*r,b),(r*s-C,r+s))
        u,d=0,0
        for x,y in cols:
            g,m,n=egcd(d,y)
            if g<0:
                g,m,n=-g,-m,-n
            u,d=m*u+n*x,g
        D=gcd(*(x*v-y*w for i,(x,y) in enumerate(cols)
                for w,v in cols[i+1:]))
        assert d>0 and D%(d*d)==0 and u%d==0
        A=D//(d*d)
        out=form(C,A,(u//d)%A)
    g=gcd(out[0],C)
    assert g==1,("proper factor candidate",g)
    return out

def square(C,F):
    a,r,b=F
    if a==1:
        return F
    if a%2==0:
        a,r,b=b,-r,a
    if gcd(a,2*r)!=1:
        return mul(C,F,F)
    assert gcd(a,C)==1
    t=(r-a*b*pow(2*r,-1,a))%(a*a)
    out=form(C,a*a,t)
    g=gcd(out[0],C)
    assert g==1,("proper factor candidate",g)
    return out

def power(C,F,k):
    R=(1,0,C)
    for b in bin(k)[2:]:
        R=square(C,R)
        if b=="1":
            R=mul(C,R,F)
    return R

def anchors(C,c,ps):
    N=C-c*c
    i=pow(2,(N-1)//4,N)
    assert (i*i+1)%N==0
    return (form(C,N,c*i%N),[
        form(C,p,next(r for r in range(p) if (r*r+C)%p==0))
        for p in ps])

def two_exp(C):
    A=isqrt(4*C//3)
    return (A*(A+3)//2).bit_length()-1

def box(C,g,hs):
    S={g}
    for h in hs:
        h2=square(C,h)
        v=inv(C,h2)
        S|={mul(C,F,J) for F in S for J in (h2,v)}
    return S

def window(C,H,m,targets=()):
    I=(1,0,C)
    assert all(G!=I for G in targets)
    baby=set()
    Q=I
    for _ in range(m):
        assert Q not in baby
        baby.add(Q)
        Q=mul(C,Q,H)
    step=Q
    probes=[I,*targets]
    for _ in range(m):
        probes=[mul(C,P,step) for P in probes]
        assert not any(P in baby for P in probes)
    return m*m

C,r=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert r==0 and C.bit_length()==832 and C%4==1
g,hs=anchors(C,2370,(3,5,13,79,179))
e=two_exp(C)
assert e==831
B=4096
L=lcm(*range(1,B+1,2))
T=box(C,power(C,g,L<<e),[power(C,h,L<<e) for h in hs])
assert len(T)==243 and not T.intersection(inv(C,F) for F in T)
digest=sha256(repr(sorted(T)).encode()).hexdigest()
assert L.bit_length()==5913
assert digest=="1f98f0f2d84a0d38c9ecc36d7c9bbbe7683b3864c632f0587829510b4291fad9"
print("odd common exponent",L.bit_length(),len(T),digest,flush=True)

G,H=power(C,g,1<<e),power(C,hs[0],1<<e)
assert window(C,H,1<<14,(G,inv(C,G)))==1<<28
assert window(C,G,1<<14)==1<<28
print("odd anchor and 3-line bounds",1<<28,flush=True)

M=425
g,_=anchors(M,2,())
assert power(M,g,1<<two_exp(M))!=(1,0,M)
assert power(M,g,3<<two_exp(M))==(1,0,M)
A,R,B=power(M,g,3)
assert (A,R,B)==(21,4,21)
assert (A-R,A+R)==(17,25) and M==17*25==13**2+16**2

M=129
g,_=anchors(M,10,())
assert power(M,g,1<<two_exp(M))!=(1,0,M)
assert power(M,g,3<<two_exp(M))==(1,0,M)
assert power(M,g,3)==(2,1,65) and M%9==3
print("controls: cubing extracts 17*25 at 425, but only the dyadic class at 129")
