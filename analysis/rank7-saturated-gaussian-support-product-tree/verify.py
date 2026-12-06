from hashlib import sha256
from itertools import combinations
from math import gcd, lcm

def norm(z):
    return z[0]**2 + z[1]**2

def mul(z, w, m=None):
    a,b = z
    c,d = w
    x,y = a*c-b*d,a*d+b*c
    return (x,y) if m is None else (x%m,y%m)

def power(z, e, m=None):
    w = (1,0)
    while e:
        if e&1:
            w = mul(w,z,m)
        z = mul(z,z,m)
        e //= 2
    return w

def ggcd(z, w):
    while w != (0,0):
        a,b = z
        c,d = w
        m = norm(w)
        q = ((2*(a*c+b*d)+m)//(2*m),
             (2*(b*c-a*d)+m)//(2*m))
        x,y = mul(q,w)
        z,w = w,(a-x,b-y)
        assert norm(w) < norm(z)
    return z

def saturate(n, d):
    while (a := gcd(n,d*d)) != d:
        d = a
    return d

def collect(n, seeds):
    assert n > 1 and n%2 and seeds
    assert all(gcd(n,*z) == 1 for z in seeds)
    L = 1 << (len(seeds)-1).bit_length()
    P = [1]*(2*L)
    for j,z in enumerate(seeds):
        P[L+j] = norm(z)%n
    for j in range(L-1,0,-1):
        P[j] = P[2*j]*P[2*j+1]%n

    S = saturate(n,gcd(n,P[1]))
    R, w, hits, visits = S, (1,0), [], 0

    def visit(j):
        nonlocal R,w,visits
        visits += 1
        if gcd(R,P[j]) == 1:
            return
        if j < L:
            visit(2*j+1)
            if R > 1:
                visit(2*j)
            return
        d = ggcd((R,0),power(seeds[j-L],R.bit_length(),R))
        e = norm(d)
        assert e > 1 and R%e == 0 and gcd(e,R//e) == 1
        hits.append((j-L,e))
        R //= e
        w = mul(w,d)

    if S > 1:
        visit(1)
    assert R == 1 and norm(w) == S and gcd(S,n//S) == 1
    assert gcd(n//S,P[1]) == 1
    assert visits <= 1+2*len(hits)*(L.bit_length()-1)
    return w,n//S,hits,visits

# Only materialize the old weighted quotient on small controls.
def weighted_control(n, seeds):
    B = 1+max(norm(z).bit_length() for z in seeds)
    z = (1,0)
    for j,w in enumerate(seeds):
        z = mul(z,power(w,B**j))
    d = gcd(*z)
    return ggcd((n,0),power(tuple(x//d for x in z),n.bit_length(),n))

Z = [(1,2),(2,1),(3,2)]
assert mul(Z[0],Z[1]) == (0,5)
for n,want in [(15925,49),(52325,161)]:
    w,q,hits,visits = collect(n,Z)
    old = weighted_control(n,Z)
    assert q == want and hits == [(2,13),(1,25)]
    assert norm(ggcd(w,old)) == norm(w) == norm(old)
    if q == 49:
        assert norm(tuple(7*x for x in w)) == n
    else:
        assert q == 7*23 and n%49 != 0
    print(n,w,q,hits,visits)

w,q,_,_ = collect(65,Z[:1])
assert norm(w) == 5 and q == 13 and 65 == 1**2+8**2

W = 7986363
X,Y = 3**427,5**70
U,V = 3**113*(X-1),5**200*(Y-1)
C,rem = divmod(U+V+W,441*39929)
assert rem == 0 and C.bit_length() == 832
assert sha256(str(C).encode()).hexdigest() == (
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2"
)
k = lcm(427,70)//2
assert k == 2135
pairs = list(combinations((U,V,W),2))+[(X,Y),(X*Y,1)]
assert all(gcd(a*b,C) == 1 for a,b in pairs)
seeds = [(pow(a*pow(b,-1,C)%C,k,C),1) for a,b in pairs]
assert collect(C,seeds) == ((1,0),C,[],0)

assert norm((100,173)) == 39929 and gcd(39929,C) == 1
w,q,hits,visits = collect(39929*C,seeds+[(100,173)])
assert norm(w) == 39929 and q == C and hits == [(5,39929)]
print("literal C: no hit; 39929*C control:",w,hits,visits)
