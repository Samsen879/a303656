from math import lcm, gcd, isqrt

Q=103*131*151
P=127*Q
G,D=72*P*P,16*Q*Q
C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*((P+1)//2)
labels=((C,C),(K+U,U),(K,U+W))
mods=(64,27,103,127,131,151)
L=lcm(*mods)
assert K>3*(U+W+1) and C>512
assert G*D*((2+L)**2+179**2)<2**512

def read(mu,m):
    mm=G*m
    H,*h=[(pow(3,a,mm)+pow(5,b,mm))%mm for a,b in labels]
    ds=[(H-v)%mm for v in h]
    assert all(v%G==0 for v in ds)
    return tuple((D*mu+v//G)%m for v in ds)

def chi(x,p):
    a=pow(x%p,(p-1)//2,p)
    return -1 if a==p-1 else a

def vp5(x):
    e=0
    while x%5==0:
        x//=5
        e+=1
    return e,x

for k in (0,1):
    mu=(2+L*k)**2+179**2
    assert tuple(D*mu%m for m in mods)==(16,2,0,73,0,0)
    assert read(mu,64)==(20,9)
    assert read(mu,25)==((5,9) if k==0 else (19,23))
    rho={}
    for p in (103,131,151):
        a,b=read(mu,p)
        rho[p]=b*pow(a,-1,p)%p
    assert rho=={103:55,131:92,151:122}

    def defect(e,ps):
        v,u=vp5(e)
        return (e%8==1 and v%2==1-k and chi(u,5)==1
                and all(chi(e,p)==chi(rho[p]-1,p) for p in ps))

    def direction(ps):
        for d in range(5,1406,8):
            v,u=vp5(d)
            if v!=1-k or chi(u,5)!=1-2*k:
                continue
            if any(d%a**2==0 for a in range(2,isqrt(d)+1)):
                continue
            if any(chi(d,p)!=chi(rho[p],p) for p in ps):
                continue
            for a in range(1,isqrt(d)+1):
                b=isqrt(d-a*a)
                if a*a+b*b==d:
                    assert gcd(a,b)==1
                    return d,a,b

    panels=((131,151),(103,131,151))
    es=tuple(next(e for e in range(1,1346) if defect(e,ps)) for ps in panels)
    ds=[direction(ps) for ps in panels]
    assert es==((105,1345) if k==0 else (1,321))
    assert ds==([(1405,6,37),(1405,6,37)] if k==0
                else [(157,6,11),(373,7,18)])
    print(k,mu,es,ds)

assert (3**2+4**2)==5**2
assert (3+4j)*(2-1j)==5*(2+1j)
