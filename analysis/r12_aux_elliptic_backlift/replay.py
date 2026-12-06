from itertools import product
from math import isqrt

def add(u,v): return (u[0]+v[0],u[1]+v[1])
def mul(u,v):
    a,b=u
    c,d=v
    return a*c+222*b*d,a*d+b*c
def scale(n,u): return (n*u[0],n*u[1])
def norm(u): return u[0]**2-222*u[1]**2
def div(u,v):
    a,b=mul(u,(v[0],-v[1]))
    n=norm(v)
    assert a%n==b%n==0
    return a//n,b//n

C,eps,A=(150,10),(149,10),(2960,200)
B,Bd=scale(5600,eps),scale(320,mul(C,C))
assert norm(eps)==1 and norm((15,1))==3 and norm((14,1))==-26
assert (-2)%37 not in {i*i%37 for i in range(37)}
assert all(isqrt(1+222*i*i)**2!=1+222*i*i for i in range(1,10))
assert add(mul(A,A),scale(-4,B))==Bd
assert norm(B)==2**10*5**4*7**2 and norm(Bd)==320**2*300**2

def classes(gens):
    L={(1,0)}
    for g in gens: L|={mul(g,d) for d in L}
    return L
g=(eps,(2,0),(5,0))
L0,L1=classes(g+((7,0),)),classes(g)
def values(a,b,d,t):
    e=div(b,d)
    u=mul(t,t)
    return [add(add(v,mul(a,u)),mul(w,mul(u,u)))
            for v,w in ((d,e),(e,d))]
mod=lambda x,p:tuple(u%p for u in x)
box=list(product(range(3),repeat=2))
sq3={mod(mul(t,t),3) for t in box}
assert {d for d in classes(g+((15,1),))
        if any(mod(v,3) in sq3 for t in box
               for v in values(scale(-2,A),Bd,d,t))}==L1

def local_square(p):
    def step(x):
        a,b=x
        if p in (2,3):
            return (222//p*b,a//p) if a%p==0 else None
        return (a//p,b//p) if a%p==b%p==0 else None
    def red(x):
        if p==2: return x[0]%8,x[1]%4
        return x[0]%3 if p==3 else mod(x,p)
    box=(range(8),range(4)) if p==2 else (range(p),)*2
    sq={red(mul(t,t)) for t in product(*box) if step(t) is None}
    def test(x):
        if x==(0,0): return True
        e=0
        while (v:=step(x)) is not None:
            x=v
            e+=1
        return e%2==0 and red(x) in sq
    return test

probes=((0,0),(1,0),(2,0),(4,0),(0,1),(0,2),(0,4))
for p in (2,3,5,7):
    sq=local_square(p)
    for a,b,L in ((A,B,L0),(scale(-2,A),Bd,L1)):
        assert all(any(sq(v) for t in probes for v in values(a,b,d,t)) for d in L)
assert (len(L0),len(L1))==(16,8)

def group(p,a,b):
    E={None}|{(x,y) for x,y in product(range(p),repeat=2)
              if (y*y-x*(x*x+a*x+b))%p==0}
    def plus(P,Q):
        if P is None: return Q
        if Q is None: return P
        x,y=P
        z,w=Q
        if x==z and (y+w)%p==0: return None
        m=((3*x*x+2*a*x+b)*pow(2*y,-1,p) if x==z
           else (w-y)*pow(z-x,-1,p))%p
        u=(m*m-a-x-z)%p
        return u,(m*(x-u)-y)%p
    def times(n,R):
        P=None
        while n:
            if n%2: P=plus(P,R)
            n//=2
            if n: R=plus(R,R)
        return P
    return E,plus,times

for p,r,count in ((13,1,20),(17,16,16)):
    ev=lambda x:(x[0]+r*x[1])%p
    assert (r*r-222)%p==0
    E,_,times=group(p,ev(A),ev(B))
    assert len(E)==count
    if p==13:
        P=(20%p,20*ev(C)%p)
        assert P in E and times(20,P) is None and times(4,P) is not None

def t_at(p,R):
    if R is None: return None
    x,y=R
    if (x+280)%p:
        return (y+70*x+21000)*pow(x+280,-1,p)%p
    return 79*pow(2,-1,p)%p if (y+1400)%p==0 else None

def B_at(t): return t*t-150*t+5550
def recover(p,R,Y):
    t=t_at(p,R)
    x,y=R
    c=5550%p
    W=2*x-50-(t-70)**2
    assert (Y*Y-B_at(t)*W*W)%p==0
    a=(t+c*pow(t,-1,p))%p
    u,v=Y*pow(t,-1,p)%p,Y*pow(t*t,-1,p)%p
    G=(a-150)*(a*a-280*a+19520)%p
    sq={i*i%p for i in range(p)}
    assert (u*u+c*v*v-a*G)%p==(u*v-G)%p==0
    assert (a*a-4*c)%p in sq and t*t%p!=c and (u-v*t)%p==0
    q=(y+75*(x-70))*pow((x-75)*(x-70),-1,p)%p
    assert (1-5*q*q)%p in sq
    return t,a,(u,v),q

p=127
E,plus,times=group(p,230,-21000)
H={times(12,R) for R in E}
sq={i*i%p for i in range(p)}
assert len(E)==120 and H=={None,(16,36),(16,91),(42,12),(42,115)}
assert sorted((t_at(p,R),B_at(t_at(p,R))%p) for R in H if R)==[
    (31,83),(42,125),(68,101),(80,77)]
assert all(B_at(t_at(p,R))%p not in sq for R in H if R)
assert recover(p,(122,95),21)==(117,70,(36,98),92)
assert (117*80-5550)%p==0 and (36-98*80)%p!=0
assert {R for R in E if t_at(p,R)==117}=={(105,58),(122,95)}
assert not H & {(105,58),(122,95)}

p=131
E,plus,times=group(p,230,-21000)
P,Q=(-4%p,296%p),(-250%p,2000%p)
assert (times(12,P),times(12,Q))==((1,86),(91,97))
assert recover(p,(1,86),51)==(31,41,(27,22),37)
assert recover(p,(91,97),81)==(127,115,(78,46),58)
assert len(E)==144 and {times(180,R) for R in E}=={None,(0,0)}
assert times(12,plus(P,times(5,(Q[0],-Q[1]%p))))==(0,0)
assert t_at(p,(0,0))==75 and B_at(75)%p==56
assert 56 not in {i*i%p for i in range(p)}
assert 5504701*127*131==91581710537
print("PASS")
