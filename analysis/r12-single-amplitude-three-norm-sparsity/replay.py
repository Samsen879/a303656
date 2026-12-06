from math import lcm, prod

ps = (103,127,131,151)
P = prod(ps)
S,R = 6*P,(P+1)//2
U,V = 696150,156026934144900
C0 = 20186395111860173428050
q,m23 = 223,23**2
L = 2*P*m23*q
phase = lcm(8,6,22*23,q-1,*(p*p*(p-1) for p in ps))
E = lcm(phase,22*23*(q-1)*prod(p-1 for p in ps))
w0 = (31466579383337,1407878759411241571690141536)
z0 = (1869143877471277714072582811,83629298606536660759506598395203743014887)
assert w0[0]*z0[1]-w0[1]*z0[0]==q and pow(5,E,L)==1

def D(t,i,m):
    C = C0+2*t
    x,y = ((R-1,R),(R,R-1))[i]
    assert min(C-U*x,C-V*y)>=2
    a = S*S
    n = (pow(3,C,a*m)+pow(5,C,a*m)
         -pow(3,C-U*x,a*m)-pow(5,C-V*y,a*m))%(a*m)
    assert n%a==0
    return n//a

def rows(t,m):
    x = pow(5,t,m)
    return [((a*x)%m,(b*x+a*L*(x-1))%m) for a,b in (w0,z0)]

def norm(v):
    return sum(z*z for z in v)

def rhs(t,m):
    w,z = rows(t,2*m)
    a,b = D(t,0,4*m),D(t,1,2*m)-norm(z)
    assert a%4==b%2==0
    return (a//4-norm(w))%m,b//2%m

def anchor(t,m):
    (u,v),(r,s) = rows(t,m)
    a,b = rhs(t,m)
    h = pow((u*s-v*r)%m,-1,m)
    return (s*a-v*b)*h%m,(u*b-r*a)*h%m

assert rhs(0,q)[0]==rhs(0,q)[1] and w0[0]%q
assert tuple(x%q for x in w0)==tuple(x%q for x in z0)
for t in (0,E):
    assert rows(t,L)==rows(0,L)
    assert anchor(t,2)==(1,1) and S*S%9==0
    for p,off in zip(ps,(0,127**2,0,0)):
        a = anchor(t,p)
        assert S*S*norm(a)%p**3==off
        w,z = rows(t,p)
        for i,b in enumerate(((2*w[0],2*w[1]),z)):
            assert (norm(tuple(x+y for x,y in zip(a,b)))
                    -norm(a))%p==D(t,i,p)

X,Y = anchor(0,m23)
bad = ((X+2*P*96*w0[1])%m23,(Y-2*P*96*w0[0])%m23)
assert bad==(80,3) and S*S*(norm(bad)+D(0,1,m23))%m23==23
assert rows(E,5)==[(0,2),(0,1)] and rhs(E,5)==(1,1)
assert not any(2*y%5==y%5==1 for y in range(5))
print("PASS: native controls and variable-determinant obstruction")

