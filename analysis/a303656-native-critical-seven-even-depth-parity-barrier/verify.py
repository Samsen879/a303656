from math import lcm

Q=103*131*151
P=127*Q
G,D=72*P*P,16*Q*Q
C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*((P+1)//2)
labels=((C,C),(K+U,U),(K,U+W))
marks=(64,27,103,127,131,151)
L=lcm(*marks)
p=7
b=179+16*L

def diffs(m):
    M=G*m
    H,*hs=[(pow(3,a,M)+pow(5,b,M))%M for a,b in labels]
    r=[(H-h)%M for h in hs]
    assert all(x%G==0 for x in r)
    return tuple(x//G for x in r)

def endpoint(k):
    return D*((2+L*k)**2+b*b)

def actual(k,m):
    return tuple((endpoint(k)+r)%m for r in diffs(m))

assert b==7154065456307 and b%49==0
assert diffs(7**4)==(2*7**3,48*7**2)
assert D%7==1 and L%7
assert tuple(endpoint(0)%m for m in marks)==(16,2,0,73,0,0)
assert L<2**39 and b<2**43 and G*D<2**110
assert actual(1,7**4)==(686,2352)
assert actual(22,7**4)==(392,2058)

t=17
c=(D*b*b+diffs(p**(t+1))[1])//p**2
r,m=1,p
assert (D*r*r+c)%m==0
while m<p**(t-2):
    r+=m*(-((D*r*r+c)//m)*pow(2*D*r,-1,p)%p)
    m*=p
    assert (D*r*r+c)%m==0
if (D*r*r+c)%(p*m)==0:
    r+=m
k=(p*r-2)*pow(L,-1,p**t)%p**t
x,y=actual(k,p**(t+1))
assert k==153789251275591
assert (x,y)==(974491627778865,930522055948828)
assert x%p**2==0 and x%p**3!=0
assert y%p**t==0 and y!=0
assert all(0<G*endpoint(k)<2**512 for k in (1,22,k))
assert C>512
print("critical 7-adic profiles: (3,2), (2,3), (2,17)")
