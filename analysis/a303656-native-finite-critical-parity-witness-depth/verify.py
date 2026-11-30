from math import gcd,lcm

Q=103*131*151
P=127*Q
G,D=72*P*P,16*Q*Q
C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*((P+1)//2)
labels=((C,C),(K+U,U),(K,U+W))
marks=(64,27,103,127,131,151)
L=lcm(*marks)
v=179+16*L
assert v==7154065456307 and v%(49*11)==0
assert gcd(77,D*L)==1

def diffs(m):
    M=G*m
    H,*h=[(pow(3,a,M)+pow(5,b,M))%M for a,b in labels]
    ds=[(H-x)%M for x in h]
    assert all(x%G==0 for x in ds)
    return tuple(x//G for x in ds)

def endpoint(k):
    return D*((2+L*k)**2+v*v)

def read(k,m):
    return tuple((endpoint(k)+z)%m for z in diffs(m))

assert diffs(7**4)==(2*7**3,48*7**2)
assert diffs(121)==(110,44)
const=(D*v*v+diffs(7**7)[1])//49
z,m=1,7
def f(z):
    return D*z*z+const
assert f(z)%m==0
while m<7**5:
    z+=m*(-(f(z)//m)*pow(2*D*z,-1,7)%7)
    m*=7
    assert f(z)%m==0

root=7*z
assert root==49791 and root%7**4==1771

def crt(a,m,b,n):
    return a+m*((b-a)*pow(m,-1,n)%n)

for h,k0,want in (
    (4,87732,(24745,33614)),
    (5,668774,(226429,235298)),
):
    m=7**(h+1)
    a=crt((root+7**h)%m,m,0,11)
    k=(a-2)*pow(L,-1,11*m)%(11*m)
    assert k==k0
    u=2+L*k
    assert u%7**4==1771 and u%11==0
    x,y=read(k,7**(h+2))
    assert (x,y)==want
    assert x%49==0 and x%343!=0
    assert y%7**(h+1)==0 and y!=0
    assert read(k,121)==(110,44)
    assert tuple(endpoint(k)%m for m in marks)==(16,2,0,73,0,0)
    assert 0<G*endpoint(k)<2**512 and C>512
    print(k,(2,h+1),(1,1))
