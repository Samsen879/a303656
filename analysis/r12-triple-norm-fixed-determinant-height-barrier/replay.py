from math import lcm, prod

ps = (103,127,131,151)
P = prod(ps)
S,R = 6*P,(P+1)//2
U,V = 696150,156026934144900
C0 = 20186395111860173428050
q = 223
period = lcm(8,6,22*23,q-1,*(p*p*(p-1) for p in ps))
beta2 = V*(R-1)
C = C0+max(0,(4*beta2-C0+period-1)//period)*period
assert C >= 4*beta2

def D(i,m):
    x,y = ((R-1,R),(R,R-1))[i]
    assert min(C-U*x,C-V*y)>=2
    a = S*S
    z = (pow(3,C,a*m)+pow(5,C,a*m)
         -pow(3,C-U*x,a*m)-pow(5,C-V*y,a*m))%(a*m)
    assert z%a==0
    return z//a

u,v = 31466579383337,1407878759411241571690141536
r,s = 1869143877471277714072582811,83629298606536660759506598395203743014887
Nw,Nz = u*u+v*v,r*r+s*s
assert u*s-v*r==q and s>2*v and r>2*u
assert (r-2*u)%103==14 and (s-2*v)%103==80
assert D(0,8)==0 and D(1,4)==2
B1 = (D(0,4*q)//4-Nw)%q
B2 = ((D(1,2*q)-Nz)//2)%q
assert (u-r)%q==(v-s)%q==0 and B1==B2 and u%q

def anchor_mod(m):
    b1 = D(0,4*m)//4-Nw
    b2 = (D(1,2*m)-Nz)//2
    inv = pow(q,-1,m)
    return ((s*b1-v*b2)*inv%m,(u*b2-r*b1)*inv%m)

def norm(x,y):
    return x*x+y*y

assert anchor_mod(2)==(1,1) and S*S%9==0
for p,off in zip(ps,(0,127**2,0,0)):
    X,Y = anchor_mod(p)
    assert S*S*norm(X,Y)%p**3==off
    for i,(a,b) in enumerate(((2*u,2*v),(r,s))):
        B = norm((X+a)%p,(Y+b)%p)
        assert B%p and (B-norm(X,Y))%p==D(i,p)

m = 23**2
X,Y = anchor_mod(m)
Xm,Ym = (X+2*P*96*v)%m,(Y-2*P*96*u)%m
assert (Xm,Ym)==(80,3)
assert S*S*(norm(Xm,Ym)+D(1,m))%m==23
print("PASS", C)
# PASS 1745293472601056733263740650

