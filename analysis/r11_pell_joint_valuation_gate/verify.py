from math import isqrt
import base_213 as base

R,M = base.R,base.M
beta=(39480499,2496966)
def mul(u,v,m):
    a,b=u;c,d=v
    return (a*c+250*b*d)%m,(a*d+b*c)%m
def pow2(u,k,m):
    v=(1,0)
    while k:
        if k&1:v=mul(v,u,m)
        u=mul(u,u,m);k//=2
    return v
def res(k,m):
    y,w=pow2(beta,R+M*k,m)
    z=(2*w*y)%m
    return (500*z**4+180*z**2+9)%m

p=79
assert pow2(beta,M,p)==(1,0)
assert (res(0,p*p),res(1,p*p))==(p*34,p*40)
assert all(res(k,p*p)==p*((34+6*k)%p) for k in range(p))
r=0
for j in range(1,4):
    cand=[r+i*p**(j-1) for i in range(p)]
    hits=[k for k in cand if res(k,p**(j+1))==0]
    assert len(hits)==1
    r=hits[0]
    assert r==(47,3839,272202)[j-1]
    for k in (0,1,r):
        m=p**(j+2)
        assert (res(k+p**j,m)-res(k,m))%m==6*p**(j+1)

q=83
u=pow2(beta,M,q*q)
assert u!=(1,0) and pow2(u,41,q*q)==(1,0)
assert [(i,res(i,q*q)//q) for i in range(41) if res(i,q*q)%q==0]==[(3,51),(31,14)]
assert res(3839,p**4)%(p**3)==0
# Exactly v_p=3 and =4, repro without huge integers.
assert res(3839,p**4)%(p**4) != 0
assert res(272202,p**5)%(p**4)==0 and res(272202,p**5)!=0
assert res(272202,q*q)%q==0 and res(272202,q*q)!=0
print("PASS: unique 79-adic root, 83 cycle, and literal odd-valuation controls")
