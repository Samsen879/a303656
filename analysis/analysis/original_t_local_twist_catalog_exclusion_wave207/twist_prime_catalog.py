from math import isqrt, prod
import rank7_theta_binomial_joint as b
c = b.c

def H(x):
    return (c.t-x)*b.ev(c.G,x)*b.ev(b.JX,x)

def pgcd(f,g,p):
    f,g = c.trim(f,p),c.trim(g,p)
    while g:
        f,g = g,c.remainder(f,g,p)
    return [a*pow(f[-1],-1,p)%p for a in f]

def common(ks,p):
    s = pgcd(b.R,b.LM,p)
    q = c.power([0,1],p,s,p)
    q += [0]*max(0,2-len(q))
    q[1] -= 1
    f = [1]
    for k in ks:
        f = c.mul(f,[-k,1])
    assert pgcd(s,q,p)==c.trim(f,p)

Phi = {
    13: ([1,3,1],[1,5,1],[1,6,1]),
    17: ([1]*7,),
    173: ([1]*7,),
    2447: ([2446,335,336,1],[2446,2111,2112,1]),
    8761: ([8760,1083,1084,1],[8760,7677,7678,1]),
}

def off_words(p,x):
    out,z = [],[1]
    for f in Phi[p]:
        e = len(f)-1
        assert c.degrees(f,p)==[e]
        z = c.trim(c.mul(z,f),p)
        u = [v*pow(x,e-i,p)%p for i,v in enumerate(f)]
        def red(a):
            return c.remainder(a,u,p)
        h = red(c.mul([c.t,-1],c.mul(red(c.G),red(b.JX))))
        out.append(c.power(h,(p**e-1)//2,u,p))
    assert z==[1]*7
    return out

catalog = {13:[1,12],17:[2],43:[37],173:[142],2447:[1042],
           8761:[3864],39929:[8895]}
for p,ks in catalog.items():
    assert all(p%d for d in range(2,isqrt(p)+1)) and b.D%p==0
    common(ks,p)

for p,k,x,words in (
    (13,12,12,[[12],[1],[1]]),
    (17,2,9,[[16]]),
    (173,142,136,[[1]]),
    (2447,1042,723,[[1],[2446]]),
    (8761,3864,3064,[[8760],[8760]]),
):
    assert pow(x,7,p)==k and (p-1)%7 and off_words(p,x)==words

for p,x,k,h in ((43,3,37,33),(39929,873,8895,10895)):
    assert pow(x,7,p)==k and H(x)%p==h
    assert pow(h,(p-1)//2,p)==p-1

p=13
A=c.G[0]
assert A%169==0 and A//169%p==12 and c.t%p==12
assert b.ev(b.JX,1)%169==78
off=[]
for f in Phi[p]:
    C=c.remainder(c.mul([c.t,-1],b.JX),f,p)
    e=c.power([0,1],6,f,p)
    assert len(e)==2
    off.append((f,C,e))
assert [c.power(C,84,f,p) for f,C,e in off]==[[12],[1],[12]]
assert [u for u in range(1,p) if all(
    c.power(c.mul(C,[12+u*e[0],u*e[1]]),84,f,p)==[1]
    for f,C,e in off)]==[3,9]
assert all((12+u)%p for u in (3,9))

p,x=173,136
der=lambda f:[i*v for i,v in enumerate(f) if i]
def lift(f):
    v=b.ev(f,x)
    assert v%p==0
    return (x-p*(v//p)*pow(b.ev(der(f),x),-1,p))%(p*p)
assert lift(c.G)!=lift(b.JX)
u=(c.t-x)*b.ev(der(c.G),x)*b.ev(der(b.JX),x)%p
assert u==143 and pow(u,86,p)==172
assert pow(x,7,p*p)==20902
assert (b.ev(c.G,x)//p%p,b.ev(b.JX,x)//p%p)==(79,62)
assert pow((c.t-x)*79*62,86,p)==1

P=(2,3,5,173)
sig=lambda d:tuple(pow(d,(p-1)//2,p) for p in (11,29,37,7))
assert [d for mask in range(16)
        if sig(d:=prod(x for i,x in enumerate(P) if mask>>i&1))
           ==(10,1,1,6)]==[173]
assert all(b.ev(b.M,k)%8==1 for k in range(8))
assert b.w%8==1 and 173%8==5
assert {b.ev(b.R,k)%256 for k in range(4,256,8)}=={128}
assert b.ev(b.R,b.w-20)%16==8
assert b.ev(b.R,b.w-80)%32==28
assert b.ev(b.R,b.w)%32==12
print("Prime catalog excluded; aligned 173-adic control verified.")