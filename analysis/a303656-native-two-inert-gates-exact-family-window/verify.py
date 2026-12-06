from math import gcd, isqrt, lcm

Q=103*131*151
P=127*Q
G,D=72*P*P,16*Q*Q
C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*((P+1)//2)
labels=((C,C),(K+U,U),(K,U+W))
marks=(64,27,103,127,131,151)
L=lcm(*marks)
mu=lambda k:(2+L*k)**2+179**2
B=1<<100
assert mu(0)==32045==5*13*17*29
assert tuple(D*mu(0)%m for m in marks)==(16,2,0,73,0,0)
assert G*D*mu(B)<2**512 and C>512

def res(k,m):
    M=G*m
    H,*hs=[(pow(3,a,M)+pow(5,b,M))%M for a,b in labels]
    ds=[(H-h)%M for h in hs]
    assert all(d%G==0 for d in ds)
    return tuple((D*mu(k)+d//G)%m for d in ds)

p,q=751,117825508651
for r in (p,q,2851,76631):
    assert r%4==3 and all(r%d for d in range(2,isqrt(r)+1))
A=sum((-1)**i*5**(20-5*i)*3**(5*i) for i in range(5))
assert A==p*q and (U//2)%50==25
assert tuple(gcd(A,z) for z in res(0,A))==(1,1)

def roots(i,r):
    c=res(0,r)[i]-D*mu(0)
    z=(-c*pow(D,-1,r)-179**2)%r
    t=pow(z,(r+1)//4,r)
    if t*t%r!=z:
        return ()
    assert t and gcd(D*L,r)==1
    return tuple(sorted(((x-2)*pow(L,-1,r))%r for x in (t,-t)))

def lift(k,i,r,j):
    m=r**j
    a=res(k,m*r)[i]
    assert a%m==0
    return k+m*(-(a//m)*pow(2*D*L*(2+L*k),-1,r)%r)

P1=(488,546)
assert roots(0,p)==roots(1,p)==P1
a,b=res(0,p*p)
assert (b-a)%(p*p)==450*p
assert roots(0,q)==()
Q1=roots(1,q)
Q2=tuple(lift(k,1,q,1) for k in Q1)
Q3=tuple(lift(k,1,q,2) for k in Q2)
assert Q1==(115189462480,116399368424)
assert Q2==(7793450167201337115328,3344162253799731893047)
assert Q3==(816260999182662698062164914404654,
            158426068924467996232159397303188)
assert all(B<=k<q**3 for k in Q3)

def ct(a,m):
    return (B+m-1-a)//m
def crt(a,m,b,n):
    return a+m*((b-a)*pow(m,-1,n)%n)
def intersection(ts,m):
    return sum(ct(crt(a,p,b,m),p*m) for a in P1 for b in ts)

x=sum(ct(k,p) for k in P1)
y=sum(ct(k,q) for k in Q1)-sum(ct(k,q*q) for k in Q2)
z=intersection(Q1,q)-intersection(Q2,q*q)
assert (x,y,z)==(3375900400075178166435960600,
                  21517422071518669898,57303387673818027)
print(x,y,z,x+y-z,B-x-y+z)

for k,want in ((0,(False,False)),(74698736438563,(True,True)),
               (7643361219043983049005878,(True,False)),
               (36758922652941,(False,True))):
    assert 0<=k<B
    assert (0 in res(k,p),
            res(k,q)[1]==0 and res(k,q*q)[1]!=0)==want
assert res(2741,p*p)==(685*p,384*p)
assert 384*pow(685,-1,p)%p==256**2%p

for r,i,t in ((2851,1,729),(76631,0,59856)):
    a,b=labels[i+1]
    assert sorted((pow(3,C-a,r),pow(5,C-b,r)))==[1,t]
    assert gcd(G*D*mu(0),r)==1
    assert pow(-G*D*mu(0)*(t-1)%r,(r-1)//2,r)==r-1
