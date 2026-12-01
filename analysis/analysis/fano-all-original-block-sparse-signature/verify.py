from functools import cache
from itertools import product
from math import gcd, isqrt, prod

b,c = 3**46189,3**11305
A,B = (b*b-c*c)//2,(b*b+c*c)//2
C = (20748,45220,13260,184756,15708,20020,12540)
ds = [d for d in range(1,8722) if 8721%d==0]

@cache
def phi(n):
    x=3**n-1
    for d in range(1,n):
        if n%d==0:
            x,r=divmod(x,phi(d))
            assert r==0
    return x

K={d:8*sum(gcd(j,d)==1 for j in range(1,d+1)) for d in ds}
W={d:phi(16*d)//(phi(16*d)&-phi(16*d)) for d in ds}
assert W[1]==3281 and all(W[d]%16==1 for d in ds)
assert [(d,e,gcd(W[d],W[e])) for d,e in product(ds,repeat=2)
        if d<e and gcd(W[d],W[e])>1]==[(1,17,17)]

def V(d,q):
    return W[d]*pow(pow(3,K[d],q),-1,q)%q

ps=(7,13,73,6481)
assert 3**24-1==32*5*41*prod(ps)
assert A%5==0 and A%25!=0
for p in ps:
    assert all(p%d for d in range(2,isqrt(p)+1))
    assert pow(3,8,p)!=1 and pow(3,24,p)==1
    assert A%p==0 and A%(p*p)
    assert [d for d in ds if V(d,p)!=1]==[1,3,17,51]

assert all(W[d]**2%25==pow(3,K[d],25) for d in ds)
assert all(V(d,41)==1 for d in ds)
assert pow(3,4,25)==6 and pow(3,20,25)==1
assert pow(3,4,41)==40

p,q=73,73**2
assert A//p%p==4 and B%p==9
def qr(x):
    return pow(x%73,36,73)!=72

table=[]
for a,j in product((-1,0,1),repeat=2):
    def rho(p):
        return 9*V(1,p)*pow(V(3,p),a,p)*pow(V(51,p),j,p)%p
    g=40*prod(p for p in ps if rho(p)**2%p==1)
    t=(rho(73)-pow(rho(73),-1,73))*37%73
    table.append((g,(1-81*(1+t*t))%73 if t else None))
assert table==[(520,65),(40,47),(280,25),
               (40,25),(40,47),(280,65),
               (40,72),(40,72),(265720,None)]

assert 9*V(1,q)*V(3,q)*V(51,q)%q==4817
cs={}
for d in ds:
    if d not in (1,3,17,51):
        z=V(d,q)
        assert z%73==1
        cs[d]=(z-1)//73
allowed={u for u in range(1,73) if qr(66-16*pow(u,-2,73))}
assert len(allowed)==36

for j,e,u0,disc,ok in ((57,10,18,29,False),(513,2314,36,2,True)):
    left=(1,3,51)
    assert e==2-sum(K[d] for d in left)+K[j]
    X=3**e*prod(W[d] for d in left)
    Y=W[j]
    r,s=(X*X-Y*Y)//2,X*Y
    assert B%s==0 and gcd(X,Y)==1 and gcd(A,r)==265720
    assert s<3*r<9*s
    assert (r*r+s*s)*(A*A*s*s+B*B*r*r)<=(2*b**4+25)*r*r*s*s
    assert gcd(r,3**24-1)==265720
    assert all(r%d for d in (25,49,169,5329,6481**2))
    rho=X*pow(Y,-1,q)%q
    u=(rho+1)//73
    assert (rho+1)%73==0 and u==u0==(66+cs[j])%73
    assert (66-16*pow(u,-2,73))%73==disc and (u in allowed)==ok
    if ok:
        # A/r is 73-adically integral for this control.
        R=((A//p)*pow(r//p,-1,q))**2+(B*pow(s,-1,q))**2
        H=(r*r+s*s)%q
        d=(1-H*R)%q
        w=next(i for i in range(1,p) if i*i%p==d%p)
        w+=p*((d-w*w)//p*pow(2*w,-1,p)%p)
        G=(1+w)*pow(H,-1,q)%q
        assert G==1055 and (H*G+R*pow(G,-1,q))%q==2
        vals=[(1-pow(3,k,q))%q for k in C]
        assert all(vals)
        assert [i for i,x in enumerate(vals,1) if x%p==0]==[1,3,5,7]
print("PASS")
