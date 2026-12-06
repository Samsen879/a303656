from math import prod

ps = (103,127,131,151)
offs = (0,127**2,0,0)
P = prod(ps)
S,R = 6*P,(P+1)//2
C = 20186395111860173428050
U,V = 696150,156026934144900
labels = ((R-1,R),(R,R-1))

def gaps(i,m):
    x,y = labels[i]
    assert min(C-U*x,C-V*y)>=2
    return ((pow(3,C,m)-pow(3,C-U*x,m))%m,
            (pow(5,C,m)-pow(5,C-V*y,m))%m)

for p,off,want in zip(ps,offs,(26,126,34,39)):
    alpha,r = [0],[off//p**2]
    for i in (0,1):
        a,b = gaps(i,p**3)
        assert a%p==b%p==0 and a%p**2 and b%p**2
        z = (off+a+b)%p**3
        assert z and z%p**2==0
        alpha.append(a//p%p)
        r.append(z//p**2)
    sq = {x*x%p for x in range(p)}
    good = {g for g in range(1,p) if any(
        all((g*d-(s+b)**2)%p in sq for d,b in zip(r,alpha))
        for s in (range(p) if r[0] else (0,)))}
    assert len(good)==want and (1 in good)==(p in (127,131))
    print(p,alpha[1:],r,len(good))

def D(i,m):
    z = sum(gaps(i,S*S*m))%(S*S*m)
    assert z%(S*S)==0
    return z//(S*S)

u,v = 31466579383337,1407878759411241571690141536
r,s = 1869143877471277714072582811,83629298606536660759506598395203743014887
q = 223
assert u*s-v*r==q and D(0,8)==0 and D(1,4)==2
def rhs(m):
    return D(0,4*m)//4-u*u-v*v,(D(1,2*m)-r*r-s*s)//2

a,b = rhs(q)
assert u%q and (u-r)%q==(v-s)%q==(a-b)%q==0
def anchor(m):
    a,b = rhs(m)
    return ((s*a-v*b)*pow(q,-1,m)%m,
            (u*b-r*a)*pow(q,-1,m)%m)

assert anchor(2)==(1,1) and S*S%9==0
for p,off in zip(ps,offs):
    x,y = anchor(p)
    assert S*S*(x*x+y*y)%p**3==off
    assert (D(0,p)+x*x+y*y)%p and (D(1,p)+x*x+y*y)%p
m = 23**2
x,y = anchor(m)
x,y = (x+2*P*96*v)%m,(y-2*P*96*u)%m
assert (x,y)==(80,3) and S*S*(x*x+y*y+D(1,m))%m==23
print("PASS: native Gram restrictions and same-panel controls")

