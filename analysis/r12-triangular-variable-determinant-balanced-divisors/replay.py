from math import lcm, prod

ps = (103,127,131,151)
P = prod(ps)
S,R = 6*P,(P+1)//2
U,V = 696150,156026934144900
a1,a2,b1,b2 = U*(R-1),U*R,V*R,V*(R-1)
q = 223
C0 = 20186395111860173428050
period = lcm(8,6,22*23,q-1,*(p*p*(p-1) for p in ps))
C = C0+max(0,(4*b2-C0+period-1)//period)*period
assert C>=4*b2 and C-a2>5 and C-b1>5

def D(i,m):
    a,b = ((a1,b1),(a2,b2))[i]
    n = S*S*m
    z = (pow(3,C,n)+pow(5,C,n)-pow(3,C-a,n)-pow(5,C-b,n))%n
    assert z%(S*S)==0
    return z//(S*S)

def F(m):
    x = D(0,4*m)
    assert x%4==0
    return x//4

def G(m):
    x = (D(0,2*m)-D(1,2*m))%(2*m)
    assert x%2==0
    return x//2

w = (31466579383337,1407878759411241571690141536)
z = (1869143877471277714072582811,83629298606536660759506598395203743014887)
t = tuple(y-2*x for x,y in zip(w,z))
dot = lambda a,b: sum(x*y for x,y in zip(a,b))
assert min(*w,*t)>0 and w[0]*t[1]-w[1]*t[0]==q
assert dot(t,t)%2==0
assert all((a+b)%q==0 for a,b in zip(w,t)) and w[0]%q

def rhs(m):
    return F(m)-dot(w,w),-G(m)-2*dot(w,t)-dot(t,t)//2

assert sum(rhs(q))%q==0
def anchor(m):
    f,g = rhs(m)
    inv = pow(q,-1,m)
    return ((t[1]*f-w[1]*g)*inv%m,(w[0]*g-t[0]*f)*inv%m)

assert anchor(2)==(1,1) and S*S%9==0
for p,off in zip(ps,(0,127**2,0,0)):
    A = anchor(p)
    assert S*S*dot(A,A)%p**3==off
    for i,disp in enumerate(((2*w[0],2*w[1]),z)):
        B = tuple(a+b for a,b in zip(A,disp))
        assert dot(B,B)%p and (dot(B,B)-dot(A,A))%p==D(i,p)

m=23**2
x,y=anchor(m)
X,Y=(x+2*P*96*w[1])%m,(y-2*P*96*w[0])%m
assert (X,Y)==(80,3) and S*S*(X*X+Y*Y+D(1,m))%m==23
for f,p,e in ((F,3,3),(F,5,4),(G,3,2),(G,5,0)):
    z0=f(p**(e+1))
    assert z0 and z0%p**e==0
print("PASS: same-panel controls; native valuations (3,4) and (2,0)")

