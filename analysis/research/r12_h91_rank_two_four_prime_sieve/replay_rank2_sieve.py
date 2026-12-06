from fractions import Fraction as Fr
from itertools import product
from math import isqrt, lcm

class K(tuple):
    def __new__(cls,x=0,y=0): return tuple.__new__(cls,(Fr(x),Fr(y)))
    def __add__(self,v):
        v=v if isinstance(v,K) else K(v)
        return K(self[0]+v[0],self[1]+v[1])
    __radd__=__add__
    def __neg__(self): return K(-self[0],-self[1])
    def __sub__(self,v): return self+-v
    def __rsub__(self,v): return -self+v
    def __mul__(self,v):
        v=v if isinstance(v,K) else K(v)
        x,y=self
        z,t=v
        return K(x*z+y*t,x*t+y*z+y*t)
    __rmul__=__mul__
    def __truediv__(self,v):
        v=v if isinstance(v,K) else K(v)
        z,t=v
        return self*K(z+t,-t)*Fr(1,z*z+z*t-t*t)
    def __pow__(self,n):
        z=K(1)
        for _ in range(n): z*=self
        return z

W=K(0,1)
P=(K(30,45),K(15,30))
Q=(K(-12,6),K(-66,24))
a,b=-60*W,-210*W**2
for x,y in (P,Q): assert y*y==x*(x*x+a*x+b)
assert P[0]==15*W**4 and Q[0]==K(-6)/(W**2)
assert b==(-42)*((2*W-1)*W)**2

def add(P,Q,a,b,p=0):
    if P is None: return Q
    if Q is None: return P
    x,y=P
    z,w=Q
    red=lambda x:x%p if p else x
    if x==z and red(y+w)==(0 if p else K()): return None
    num,den=((3*x*x+2*a*x+b,2*y) if x==z else (w-y,z-x))
    m=num*pow(den,-1,p)%p if p else num/den
    v=red(m*m-a-x-z)
    return v,red(m*(x-v)-y)

def mult(n,P,plus):
    R=None
    while n:
        if n%2: R=plus(R,P)
        n//=2
        if n: P=plus(P,P)
    return R

def orbit(P,plus):
    O=[None]
    while (Q:=plus(O[-1],P)) is not None: O.append(Q)
    return O

def chart(p,r):
    w=(1+r)*pow(2,-1,p)%p
    a,b=-60*w%p,-210*w*w%p
    assert b*(a*a-4*b)%p
    plus=lambda U,V:add(U,V,a,b,p)
    P0=(30+45*w)%p,(15+30*w)%p
    Q0=(-12+6*w)%p,(-66+24*w)%p
    def project(s,t,v):
        A,B=(t+r*s)%p,(t-r*s)%p
        U=A*B%p
        if not U: return None
        x=w*A*pow(B,-1,p)%p
        X=15*w*(x+pow(x,-1,p)+2)%p
        Y=15*w*v*(w*A+B)*pow(U*U,-1,p)%p
        assert (Y*Y-X*(X*X+a*X+b))%p==0
        return X,Y
    assert project(0,1,1)==P0
    group=[None]+[(x,y) for x,y in product(range(p),repeat=2)
                  if (y*y-x*(x*x+a*x+b))%p==0]
    return plus,project,P0,Q0,group

def panel(p,order):
    C=[chart(p,r) for r in range(p) if (r*r-5)%p==0]
    assert [len(g) for _,_,_,_,g in C]==[order,order]
    if p==61:
        for ell in (3,5):
            kernels=[]
            for plus,_,P0,Q0,group in C:
                eG={mult(ell,R,plus) for R in group}
                kernels.append({
                    (i,j) for i,j in product(range(ell),repeat=2)
                    if plus(mult(i,P0,plus),mult(j,Q0,plus)) in eG})
            assert kernels[0]&kernels[1]=={(0,0)}
    O=[(plus,f,P0,orbit(plus(P0,P0),plus),orbit(plus(Q0,Q0),plus))
       for plus,f,P0,Q0,_ in C]
    M,N=(lcm(*(len(c[k]) for c in O)) for k in (3,4))
    sq={x*x%p for x in range(p)}
    lookup={}
    nloc=0
    for s,t in [(i,1) for i in range(p)]+[(1,0)]:
        U=(t*t-5*s*s)%p
        F=(15*(t*t+10*s*t+5*s*s)**2-14*U*U)%p
        if U not in sq or F not in sq: continue
        for w in range(p):
            if (w*w-U*F)%p==0:
                nloc+=1
                key=tuple(f(s,t,w) for _,f,_,_,_ in O)
                lookup.setdefault(key,[]).append((s,t,w))
    S={}
    for m,n in product(range(M),range(N)):
        key=tuple(plus(P0,plus(Ps[m%len(Ps)],Qs[n%len(Qs)]))
                  for plus,_,P0,Ps,Qs in O)
        if key in lookup: S[m,n]=lookup[key]
    return M,N,S,nloc

D={p:panel(p,s) for p,s in [(31,32),(41,40),(61,60),(71,72)]}
assert [(M,N,len(S),c) for M,N,S,c in D.values()]==[
    (8,4,4,12),(20,20,32,16),(15,15,9,22),(18,18,24,40)]

def join(primes):
    M=lcm(*(D[p][0] for p in primes))
    N=lcm(*(D[p][1] for p in primes))
    return [(m,n) for m,n in product(range(M),range(N))
            if all((m%D[p][0],n%D[p][1]) in D[p][2] for p in primes)]

def options(p,m,n):
    M,N,S,_=D[p]
    return S[m%M,n%N]

pair=join((61,71))
assert len(pair)==12
assert {C for m,n in pair for C in options(71,m,n)}=={(0,1,1),(0,1,70)}
assert options(71,0,4)==[(14,1,40)]
assert all((14,1,40) not in options(71,m,n) for m,n in pair)
all4=join(tuple(D))
assert all4==[(0,0),(119,120),(120,120),(239,60),(240,60),(359,0)]
for m,n in all4:
    for p in D:
        assert options(p,m,n)==[(0,1,p-1 if m%2 else 1)]
assert 31*41*61*71==5504701
assert isqrt(5*5504701**2)+1==12308886
print("61/71:",len(pair),"four primes:",all4)

def evaluate(t,p,r):
    d=lcm(*(x.denominator for x in t))
    x,y=(int(c*d) for c in t)
    e=0
    while d%p==0:
        d//=p
        e+=1
    M=p
    for _ in range(e+1):
        r=next(r+j*M for j in range(p) if ((r+j*M)**2-5)%(M*p)==0)
        M*=p
    w=(1+r)*pow(2,-1,M)%M
    u=(x+y*w)%M
    assert u%p**e==0
    return (u//p**e)*pow(d,-1,p*p)%(p*p)

for p,L,rr,expected in [
    (61,30,(26,35),((3050,305),(183,1220),9,11,50)),
    (71,36,(17,54),((4331,213),(2201,0),49,45,21)),
]:
    cols=[]
    for T in (P,Q):
        x,y=mult(L,T,lambda U,V:add(U,V,a,b))
        cols.append(tuple(evaluate((-x)/y,p,r) for r in rr))
    assert all(x%p==0 for c in cols for x in c)
    (u,v),(s,t)=[tuple(x//p for x in c) for c in cols]
    det=(u*t-v*s)%p
    c,d=[r*pow(((r+1)*pow(2,-1,p))**2,-1,p)%p for r in rr]
    k=L*pow(2*det,-1,p)%p
    mm,nn=k*(t*c-s*d)%p,k*(u*d-v*c)%p
    assert (*cols,det,mm,nn)==expected
    print(p,cols,det,(mm,nn))

