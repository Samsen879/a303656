from functools import cache
from itertools import product
from math import gcd, isqrt, prod

b,c = 3**46189,3**11305
A,B = (b*b-c*c)//2,(b*b+c*c)//2
qs = (17,97,193,577,769)
E = (2,1,1,1,1)
for p,e in zip(qs,E):
    assert all(p%d for d in range(2,isqrt(p)+1))
    assert B%p**e==0 and B%p**(e+1)
assert B%3**22610==0 and B%3**22611

@cache
def phi(d):
    x = 3**d-1
    for j in range(1,d):
        if d%j==0:
            x,r = divmod(x,phi(j))
            assert r==0
    return x

def odd(x):
    return x//(x&-x)

ds = [d for d in range(1,8722) if 8721%d==0]
cycles = {odd(phi(16*d)) for d in ds}
whole = {(3**(8*d)+1)//2 for d in ds}
assert all(B%W==0 for W in cycles|whole)

powers = [9]
for _ in range(5652):
    powers.append(81*powers[-1])
assert powers[-1]==3**22610

def exponent_index(left,right):
    lo,hi = 0,len(powers)
    while lo<hi:
        mid = (lo+hi)//2
        if 7*left*powers[mid]>right:
            hi=mid
        else:
            lo=mid+1
    return lo if lo<len(powers) and left*powers[lo]<7*right else None

small = [prod(p**e for p,e in zip(qs,es))
         for es in product(*(range(e+1) for e in E))]
raw, bounded = set(),set()
nraw, nbound = 0,0
for W1 in cycles|{1}:
    for W2 in cycles|whole:
        if gcd(W1,W2)!=1:
            continue
        for C in small:
            if gcd(C,W1*W2)!=1:
                continue
            j=exponent_index(C*W1,W2)
            if j is None:
                continue
            x,y=powers[j]*C*W1,W2
            r,s=abs(x*x-y*y)//2,x*y
            if not (s<3*r and r<3*s):
                continue
            assert B%s==0 and gcd(r,s)==1 and r%16==8
            raw.add((r,s))
            nraw+=1
            if 1000*(r*r+s*s)<2834*b*b:
                bounded.add((r,s))
                nbound+=1

assert (nraw,len(raw),nbound,len(bounded))==(2831,2682,2829,2680)
assert all(A%r for r,s in bounded)
assert min(cycles|whole)==3281 and A%104==B%153==0

W=3**48-3**24+1
assert W==odd(phi(144))
assert gcd(W,prod(p**e for p,e in zip(qs,E)))==1
x=193*769*3**38
r,s=abs(x*x-W*W)//2,x*W
assert (r,s) in bounded and B%s==0
assert r%31==0 and A%31==23 and gcd(r,A)==4088
assert (r*r+s*s)*(A*A*s*s+B*B*r*r)<=(2*b**4+25)*r*r*s*s

# Literal obstruction in both binomial patterns.
assert pow(3,4,41)==40 and pow(3,8,41)==1
for eps in (1,-1):
    m0,n0=(3**2+1)*(3**6+eps),(3**2-1)*(3**6-eps)
    g=gcd(m0,n0)
    s0=(m0//g)**2-(n0//g)**2
    assert s0%41==0 and B%41
print("PASS",nraw,len(raw),nbound,len(bounded))
