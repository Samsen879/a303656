from math import gcd, isqrt, prod
from hashlib import sha256
from runpy import run_path

v = run_path("verify47.py")
D,d,n,T,pw,raw,rows = (
    v[k] for k in ("D","d","n","T","pw","raw","rows")
)
index = n + 66*(T//67) + 67*T*21513
p = 1009
assert p%4==1 and all(p%i for i in range(2,isqrt(p)+1))
qs = {q:2 for _,_,q,_ in rows}
qs.update({3:4,7:2,11:2,19:2,23:2,31:2,67:3,479:3,3559:3})
assert p not in qs
mods = [(2,7),(5,1),*sorted(qs.items()),(p,2)]
Q = prod(q**a for q,a in mods)
N = 30*Q

s = isqrt(d)
m,h,a = 0,1,s
x0,x,y0,y = 0,1,1,0
for j in range(150878):
    x0,x,y0,y = x,(a*x+x0)%N,y,(a*y+y0)%N
    m = h*a-m
    h,r = divmod(d-m*m,h)
    assert r==0 and h>0
    a = (s+m)//h
    assert ((m,h)==(s,1)) == (j==150877)
x,y = pw((x,y),3,d,N)
assert y%30==0 and D==900*d
tau = raw(pw((x,y//30),index,D,Q),1,0,Q)

def inert_pair(a,q,e):
    a %= q**e
    if a==0:
        return 0,0
    f = 0
    while a%q==0:
        a //= q
        f += 1
    assert f%2==0
    for x in range(q):
        y = pow((a-x*x)%q,(q+1)//4,q)
        if y and (x*x+y*y-a)%q==0:
            break
    else:
        raise AssertionError
    h = q
    for _ in range(1,e-f):
        y += h*((a-x*x-y*y)//h*pow(2*y,-1,q)%q)
        h *= q
    return x*q**(f//2),y*q**(f//2)

def crt(data):
    return sum(a*(Q//h)*pow(Q//h,-1,h) for a,h in data)%Q

def construct():
    xs,ds = [[],[]],[[],[]]
    for q,e in mods:
        h = q**e
        if q==5:
            x,y = (2,0),(-3,0)
        elif q==2:
            x,y = ((next(i for i in range(h) if (i*i-tau-b)%h==0),0)
                   for b in (4,9))
        elif q==p:
            i = next(i for i in range(p) if (i*i+1)%p==0)
            i += p*(-((i*i+1)//p)*pow(2*i,-1,p)%p)
            def pair(a,b):
                return (a+b)*pow(2,-1,h)%h,(a-b)*pow(2*i,-1,h)%h
            a = (tau+4)%h
            a += p*(a*a+5*a)
            b = 1-5*p-p*a
            x,y = pair(a,b),pair(a+5,b+5*p)
        else:
            x,y = inert_pair(tau+4,q,e),inert_pair(tau+9,q,e)
        assert (sum(z*z for z in x)-tau-4)%h==0
        assert (sum(z*z for z in y)-tau-9)%h==0
        d0 = [((b-a)*pow(5,-1,h))%h for a,b in zip(x,y)] if q!=5 else [-1,0]
        for i in range(2):
            xs[i].append((x[i],h))
            ds[i].append((d0[i],h))

    x,y = map(crt,xs)
    a,b = map(crt,ds)
    if a==0:
        a = Q
    while gcd(a,b)!=1:
        b += Q
    E = a*a+b*b
    assert E%2==1
    F = Q//2                     # retains the full required 2^6
    k,r = divmod((1-5*E)//2-a*x-b*y,F)
    assert r==0

    def bezout(a,b):
        if b==0:
            return 1,0
        u,w = bezout(b,a%b)
        return w,u-(a//b)*w

    u,w = bezout(a,b)
    x,y = x+F*k*u,y+F*k*w
    return x*x+y*y-4, E, (x,y), (x+5*a,y+5*b)

t,E,x,y = construct()
assert t>31 and (t-tau)%(Q//2)==0
assert sum(z*z for z in x)==t+4 and sum(z*z for z in y)==t+9
assert E%p**2==p
assert index>max(t.bit_length(),(4*D).bit_length())
assert all((c*t+e)%q**2==q*(1 if q==67 else r) for c,e,q,r in rows)
for c,e in v["static"]:
    a = v["val"](e,2)
    if a+2<=6 and (e//2**a)%4==3:
        h = 2**(a+2)
    else:
        q = next(q for q in v["small"] if v["val"](e,q)%2 and v["val"](e,q)<4)
        h = q**(v["val"](e,q)+1)
    assert (c*t+e)%h==e%h
assert (2*t+73)%4259**2==17108403
assert (t+4)%479**3==102*479**2
assert (t+9)%3559**3==939*3559**2
assert (t+9)%67**3==42*67**2
print(len(str(t)),len(str(E)),E%p**2)
print(sha256(str(t).encode()).hexdigest())
