from math import prod

ps = (103,127,131,151)
offs = (0,127**2,0,0)
P = prod(ps)
S,R = 6*P,(P+1)//2
C = 20186395111860173428050
U,V = 696150,156026934144900
labels = ((R-1,R),(R,R-1))

def parts(i,m):
    x,y = labels[i]
    assert min(C-U*x,C-V*y)>=2
    return ((pow(3,C,m)-pow(3,C-U*x,m))%m,
            (pow(5,C,m)-pow(5,C-V*y,m))%m)

for p,off,g,s,roots,ratio in zip(
    ps,offs,(2,1,1,3),(0,7,0,0),
    ((0,20,1),(29,8,20),(0,38,53),(0,13,6)),(1,1,-1,-1)
):
    a,r = [0],[off//p**2]
    for i in (0,1):
        d,e = parts(i,p**3)
        assert d%p==e%p==0 and d%p**2 and e%p**2
        z = (off+d+e)%p**3
        assert z and z%p**2==0
        a.append(d//p%p)
        r.append(z//p**2)
    assert (a[1]+a[2])%p==0 and a[1] and r[1]!=r[2]
    assert pow(r[2]*pow(r[1],-1,p)%p,(p-1)//2,p)==ratio%p
    assert all((g*y-(s+x)**2-z*z)%p==0 for x,y,z in zip(a,r,roots))

def D(i,m):
    z = sum(parts(i,S*S*m))%(S*S*m)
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

def A(m):
    a,b = rhs(m)
    return ((s*a-v*b)*pow(q,-1,m)%m,(u*b-r*a)*pow(q,-1,m)%m)

assert A(2)==(1,1) and S*S%9==0
for p,off in zip(ps,offs):
    x,y = A(p)
    assert S*S*(x*x+y*y)%p**3==off
    assert (x*x+y*y+D(0,p))%p and (x*x+y*y+D(1,p))%p
m = 23**2
x,y = A(m)
x,y = (x+2*P*96*v)%m,(y-2*P*96*u)%m
assert (x,y)==(80,3) and S*S*(x*x+y*y+D(1,m))%m==23
print("PASS: determinant split, pole obstruction, same-panel controls")

